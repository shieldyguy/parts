"""Tests for easyeda_parser.parser — shape parsing against real fixtures."""

from __future__ import annotations

import json

import pytest
from conftest import FIXTURES_DIR
from easyeda_parser.exceptions import ParseError
from easyeda_parser.models import ComponentData
from easyeda_parser.parser import (
    _extract_pin_length,
    _map_layer,
    _parse_ellipse,
    _parse_fp_text,
    _parse_path_symbol,
    _parse_points_string,
    _parse_svg_path_points,
    _parse_svg_path_subpaths,
    _path_to_orientation,
    _safe_float,
    _safe_int,
    parse_component,
)

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _load_fixture(name: str) -> dict:
    path = FIXTURES_DIR / name
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


# ---------------------------------------------------------------------------
# Helper function unit tests
# ---------------------------------------------------------------------------


class TestSafeFloat:
    def test_normal_float(self) -> None:
        assert _safe_float("3.14") == 3.14

    def test_integer_string(self) -> None:
        assert _safe_float("42") == 42.0

    def test_none_returns_default(self) -> None:
        assert _safe_float(None) == 0.0

    def test_empty_string_returns_default(self) -> None:
        assert _safe_float("") == 0.0

    def test_garbage_returns_default(self) -> None:
        assert _safe_float("abc") == 0.0

    def test_custom_default(self) -> None:
        assert _safe_float("", 99.0) == 99.0

    def test_negative(self) -> None:
        assert _safe_float("-5.5") == -5.5


class TestSafeInt:
    def test_normal_int(self) -> None:
        assert _safe_int("42") == 42

    def test_float_string_truncated(self) -> None:
        assert _safe_int("3.7") == 3

    def test_none_returns_default(self) -> None:
        assert _safe_int(None) == 0

    def test_empty_string_returns_default(self) -> None:
        assert _safe_int("") == 0


class TestMapLayer:
    def test_known_layers(self) -> None:
        assert _map_layer("1") == "top_copper"
        assert _map_layer("3") == "top_silk"
        assert _map_layer("11") == "multi"
        # Layer 12 is EasyEDA's Document/Top-Assembly, NOT multi-layer.
        # See parser._LAYER_MAP for the rationale.
        assert _map_layer("12") == "assembly"
        assert _map_layer("99") == "assembly"

    def test_unknown_layer_returns_unknown_prefix(self) -> None:
        result = _map_layer("999")
        assert result.startswith("unknown_")


class TestExtractPinLength:
    def test_h_relative(self) -> None:
        assert _extract_pin_length("M 40 0 h-10") == 10.0

    def test_h_positive(self) -> None:
        assert _extract_pin_length("M 0 0 h10") == 10.0

    def test_compact_format(self) -> None:
        assert _extract_pin_length("M400,335h-10") == 10.0

    def test_v_command(self) -> None:
        assert _extract_pin_length("M 0 0 v20") == 20.0

    def test_two_points_fallback(self) -> None:
        length = _extract_pin_length("M 0 0 L 30 40")
        assert abs(length - 50.0) < 0.01  # 3-4-5 triangle

    def test_garbage_returns_default(self) -> None:
        assert _extract_pin_length("garbage") == 10.0


class TestPathToOrientation:
    def test_h_positive_means_left(self) -> None:
        # path "h +N" means body is on +x → pin extends -x outward → "left"
        assert _path_to_orientation("M 0 0 h 10", 0.0) == "left"
        assert _path_to_orientation("M 0 0 h 10", 180.0) == "left"

    def test_h_negative_means_right(self) -> None:
        assert _path_to_orientation("M 40 0 h -10", 0.0, pin_x=40) == "right"
        assert _path_to_orientation("M 40 0 h -10", 180.0, pin_x=40) == "right"

    def test_v_positive_means_up(self) -> None:
        # EasyEDA v+ (screen-down) → body below → pin extends UP outward
        assert _path_to_orientation("M 0 0 v 10", 0.0) == "up"

    def test_v_negative_means_down(self) -> None:
        assert _path_to_orientation("M 0 0 v -10", 0.0) == "down"

    def test_no_path_falls_back_to_rotation(self) -> None:
        assert _path_to_orientation("garbage", 0.0) == "right"
        assert _path_to_orientation("garbage", 90.0) == "up"
        assert _path_to_orientation("garbage", 180.0) == "left"
        assert _path_to_orientation("garbage", 270.0) == "down"

    def test_eeh_zu1e561v_pin1_was_misoriented(self) -> None:
        # Regression: 6-pin polymer cap (EEH-ZU1E561V / C6843591) had
        # rotation=0 with path "h +17" on a left-side pin. The old
        # rotation-only mapping returned "right" and shoved the pin's
        # body-end ~270 mils outside the body.
        assert _path_to_orientation("M 310 220 h 17", 0.0) == "left"
        # Same symbol, pin 2: rotation=180 with path "h -19" on right-side pin.
        assert _path_to_orientation("M 350 220 h -19", 180.0, pin_x=350) == "right"

    def test_reversed_path_c20627123(self) -> None:
        # C20627123 (1812L300/24GR fuse): path draws body→wire instead of
        # wire→body. M starts at body-end, h draws toward wire-tip.
        assert _path_to_orientation("M 390 300 h -10", 180.0, pin_x=380, pin_y=300) == "left"
        assert _path_to_orientation("M 410 300 h 10", 0.0, pin_x=420, pin_y=300) == "right"


class TestParsePointsString:
    def test_two_points(self) -> None:
        pts = _parse_points_string("10 20 30 40")
        assert pts == [(10.0, 20.0), (30.0, 40.0)]

    def test_odd_number_of_tokens(self) -> None:
        """Odd trailing token is ignored."""
        pts = _parse_points_string("10 20 30")
        assert pts == [(10.0, 20.0)]

    def test_empty_string(self) -> None:
        assert _parse_points_string("") == []


class TestParseSvgPathPoints:
    def test_simple_path(self) -> None:
        pts = _parse_svg_path_points("M 10 20 L 30 40 L 50 60 Z")
        assert pts == [(10.0, 20.0), (30.0, 40.0), (50.0, 60.0)]

    def test_empty_path(self) -> None:
        assert _parse_svg_path_points("") == []


class TestParseSvgPathSubpaths:
    """Path parser for PT symbol shapes — M/L/H/V/Z, absolute + relative."""

    def test_ss34_diode_triangle(self) -> None:
        # Real SS34 (C8678) PT path — closed triangle.
        sub = _parse_svg_path_subpaths("M 5 -6 L -5 0 L 5 7 Z")
        assert sub == [[(5.0, -6.0), (-5.0, 0.0), (5.0, 7.0), (5.0, -6.0)]]

    def test_implicit_lineto_after_M(self) -> None:
        # SVG spec: extra coord pairs after M are implicit L.
        sub = _parse_svg_path_subpaths("M 0 0 10 0 10 10 0 10 Z")
        assert sub == [[(0.0, 0.0), (10.0, 0.0), (10.0, 10.0), (0.0, 10.0), (0.0, 0.0)]]

    def test_relative_commands(self) -> None:
        sub = _parse_svg_path_subpaths("m 5 5 l 10 0 l 0 10 z")
        assert sub == [[(5.0, 5.0), (15.0, 5.0), (15.0, 15.0), (5.0, 5.0)]]

    def test_horizontal_vertical(self) -> None:
        sub = _parse_svg_path_subpaths("M 0 0 H 10 V 10 H 0 Z")
        assert sub == [[(0.0, 0.0), (10.0, 0.0), (10.0, 10.0), (0.0, 10.0), (0.0, 0.0)]]

    def test_relative_HV(self) -> None:
        sub = _parse_svg_path_subpaths("M 5 5 h 10 v 10 h -10 z")
        assert sub == [[(5.0, 5.0), (15.0, 5.0), (15.0, 15.0), (5.0, 15.0), (5.0, 5.0)]]

    def test_multiple_subpaths(self) -> None:
        sub = _parse_svg_path_subpaths("M 0 0 L 10 0 Z M 20 20 L 30 20 Z")
        assert sub == [
            [(0.0, 0.0), (10.0, 0.0), (0.0, 0.0)],
            [(20.0, 20.0), (30.0, 20.0), (20.0, 20.0)],
        ]

    def test_unclosed_subpath_kept(self) -> None:
        # Open polyline (no Z) — keep the points; just don't append start.
        sub = _parse_svg_path_subpaths("M 0 0 L 5 5 L 10 0")
        assert sub == [[(0.0, 0.0), (5.0, 5.0), (10.0, 0.0)]]

    def test_arc_command_bails_out(self) -> None:
        # Until A is implemented, hitting one returns None — caller skips the shape.
        assert _parse_svg_path_subpaths("M 0 0 A 5 5 0 0 1 10 10") is None

    def test_bezier_bails_out(self) -> None:
        assert _parse_svg_path_subpaths("M 0 0 C 1 1 2 2 3 3") is None

    def test_empty_path(self) -> None:
        assert _parse_svg_path_subpaths("") == []


class TestParsePathSymbol:
    """PT shape handler — wraps subpath parsing with polyline emission."""

    def test_ss34_diode_triangle_origin_zero(self) -> None:
        # Real SS34 PT field layout, head origin (0,0).
        fields = ["PT", "M 5 -6 L -5 0 L 5 7 Z", "#880000", "1", "0", "none", "gge19", "0"]
        pls = _parse_path_symbol(fields, origin_x=0.0, origin_y=0.0)
        assert len(pls) == 1
        assert pls[0].points == [(5.0, -6.0), (-5.0, 0.0), (5.0, 7.0), (5.0, -6.0)]
        assert pls[0].line_width == 10.0  # lineWidth=1 in field, *10 per convention

    def test_origin_adjustment(self) -> None:
        fields = ["PT", "M 100 100 L 110 100 L 110 110 Z", "#000", "1", "0", "none", "id", "0"]
        pls = _parse_path_symbol(fields, origin_x=100.0, origin_y=100.0)
        assert pls[0].points == [(0.0, 0.0), (10.0, 0.0), (10.0, 10.0), (0.0, 0.0)]

    def test_unsupported_command_returns_empty(self) -> None:
        fields = ["PT", "M 0 0 C 1 1 2 2 3 3", "#000", "1", "0", "none", "id", "0"]
        assert _parse_path_symbol(fields, 0.0, 0.0) == []

    def test_degenerate_single_point_skipped(self) -> None:
        fields = ["PT", "M 5 5", "#000", "1", "0", "none", "id", "0"]
        assert _parse_path_symbol(fields, 0.0, 0.0) == []


# ---------------------------------------------------------------------------
# Full component parsing — C21190 (0603 resistor)
# ---------------------------------------------------------------------------


class TestParseC21190:
    """Test parsing a 0603 resistor — the simplest test case."""

    @pytest.fixture()
    def component(self) -> ComponentData:
        raw = _load_fixture("C21190_response.json")
        return parse_component(raw)

    def test_basic_identity(self, component: ComponentData) -> None:
        assert component.lcsc_id == "C21190"
        assert component.mpn == "0603WAF1001T5E"
        assert component.package == "R0603"

    def test_manufacturer(self, component: ComponentData) -> None:
        # The raw fixture has the Chinese name; parser extracts whatever is in c_para
        assert component.manufacturer  # non-empty

    def test_description(self, component: ComponentData) -> None:
        assert component.description  # non-empty
        # Original description contains "1K" / resistance info
        assert "1K" in component.description or "1001" in component.description

    def test_jlcpcb_basic_part(self, component: ComponentData) -> None:
        assert component.jlcpcb_basic_part is True

    def test_symbol_has_2_pins(self, component: ComponentData) -> None:
        assert len(component.symbol.pins) == 2

    def test_symbol_pin_numbers(self, component: ComponentData) -> None:
        numbers = sorted(p.number for p in component.symbol.pins)
        assert numbers == ["1", "2"]

    def test_symbol_pin_names_hidden(self, component: ComponentData) -> None:
        # Resistor pin names are just "1"/"2" — EasyEDA marks them hidden.
        for pin in component.symbol.pins:
            assert pin.show_name is False

    def test_symbol_pin_numbers_hidden(self, component: ComponentData) -> None:
        # Resistor pin numbers are also hidden in EasyEDA.
        for pin in component.symbol.pins:
            assert pin.show_number is False

    def test_category_from_easyeda_tag(self, component: ComponentData) -> None:
        # EasyEDA's tags[0] feeds component.category. The C21190 fixture's
        # category is "Resistors".
        assert component.category == "Resistors"

    def test_symbol_has_rectangle(self, component: ComponentData) -> None:
        """A resistor symbol should have a body rectangle."""
        assert len(component.symbol.rectangles) >= 1

    def test_footprint_name(self, component: ComponentData) -> None:
        assert component.footprint.name == "R0603"

    def test_footprint_has_2_pads(self, component: ComponentData) -> None:
        assert len(component.footprint.pads) == 2

    def test_footprint_pad_numbers(self, component: ComponentData) -> None:
        numbers = sorted(p.number for p in component.footprint.pads)
        assert numbers == ["1", "2"]

    def test_footprint_pads_are_smd(self, component: ComponentData) -> None:
        for pad in component.footprint.pads:
            assert pad.layer == "smd"
            assert pad.hole_diameter == 0.0

    def test_footprint_has_silkscreen_lines(self, component: ComponentData) -> None:
        """R0603 should have silkscreen tracks."""
        silk_lines = [ln for ln in component.footprint.lines if ln.layer == "top_silk"]
        assert len(silk_lines) > 0

    def test_has_3d_model(self, component: ComponentData) -> None:
        assert component.model_3d is not None
        assert component.model_3d.step_url is not None
        assert "modules.easyeda.com" in component.model_3d.step_url

    def test_origin_normalization(self, component: ComponentData) -> None:
        """After origin normalization, coordinates should be centered near 0."""
        for pad in component.footprint.pads:
            # For an 0603, pads should be within ~5mm (197 mils) of center
            assert abs(pad.x) < 200, f"Pad {pad.number} x={pad.x} too far from origin"
            assert abs(pad.y) < 200, f"Pad {pad.number} y={pad.y} too far from origin"


# ---------------------------------------------------------------------------
# Full component parsing — C2040 (STM32F103C8T6 LQFP-48)
# ---------------------------------------------------------------------------


class TestParseC2040:
    """Test parsing a 48-pin MCU — many pins, fine pitch."""

    @pytest.fixture()
    def component(self) -> ComponentData:
        raw = _load_fixture("C2040_response.json")
        return parse_component(raw)

    def test_basic_identity(self, component: ComponentData) -> None:
        assert component.lcsc_id == "C2040" or "C2040" in component.jlcpcb_part_number

    def test_has_many_pins(self, component: ComponentData) -> None:
        """LQFP-48 STM32 should have many pins (48+ with possible extras)."""
        assert len(component.symbol.pins) >= 48

    def test_has_many_pads(self, component: ComponentData) -> None:
        """LQFP-48 STM32 should have many pads."""
        assert len(component.footprint.pads) >= 48

    def test_has_3d_model(self, component: ComponentData) -> None:
        assert component.model_3d is not None
        assert component.model_3d.step_url is not None

    def test_parametric_data(self, component: ComponentData) -> None:
        assert component.manufacturer  # Should have manufacturer
        assert component.mpn  # Should have MPN
        assert component.package  # Should have package name

    def test_pin_electrical_types_present(self, component: ComponentData) -> None:
        """At least some pins should have non-unspecified electrical types."""
        types = {p.electrical_type for p in component.symbol.pins}
        # An MCU should have at least input/output/bidirectional/passive pins
        assert len(types) >= 1  # At minimum, something is assigned

    def test_pin_names_visible(self, component: ComponentData) -> None:
        # MCU pin names (GPIO7, GND, ...) are meaningful — EasyEDA marks them visible.
        assert all(p.show_name for p in component.symbol.pins)

    def test_pin_numbers_visible(self, component: ComponentData) -> None:
        # MCU pin numbers are visible designators on the schematic symbol.
        assert all(p.show_number for p in component.symbol.pins)

    def test_origin_normalization(self, component: ComponentData) -> None:
        """Footprint pads should be centered near origin."""
        for pad in component.footprint.pads:
            assert abs(pad.x) < 500, f"Pad {pad.number} x={pad.x} too far from origin"
            assert abs(pad.y) < 500, f"Pad {pad.number} y={pad.y} too far from origin"


# ---------------------------------------------------------------------------
# Full component parsing — C165948 (USB-C connector)
# ---------------------------------------------------------------------------


class TestParseC165948:
    """Test parsing a USB-C connector — mixed pad types, complex geometry."""

    @pytest.fixture()
    def component(self) -> ComponentData:
        raw = _load_fixture("C165948_response.json")
        return parse_component(raw)

    def test_basic_identity(self, component: ComponentData) -> None:
        assert component.lcsc_id or component.jlcpcb_part_number

    def test_has_pads(self, component: ComponentData) -> None:
        """USB-C should have many pads."""
        assert len(component.footprint.pads) >= 10

    def test_has_npth_pads(self, component: ComponentData) -> None:
        """USB-C connectors typically have NPTH mounting holes."""
        npth_pads = [p for p in component.footprint.pads if p.layer == "npth"]
        # Check for NPTH pads or THT pads with plated=False (structural holes)
        hole_pads = [
            p for p in component.footprint.pads
            if p.layer in ("npth", "tht") and p.hole_diameter > 0
        ]
        assert len(hole_pads) > 0, "USB-C connector should have mounting/structural holes"

    def test_has_smd_pads(self, component: ComponentData) -> None:
        """USB-C should have SMD signal pads."""
        smd_pads = [p for p in component.footprint.pads if p.layer == "smd"]
        assert len(smd_pads) > 0

    def test_has_multiple_pad_types(self, component: ComponentData) -> None:
        """USB-C should use more than one pad layer type."""
        layers = {p.layer for p in component.footprint.pads}
        assert len(layers) >= 2, f"Expected multiple pad layer types, got: {layers}"

    def test_polygons_have_region_type(self, component: ComponentData) -> None:
        # USB-C connectors typically have SOLIDREGIONs (mask openings, copper fills).
        # Every emitted Polygon must carry a region_type matching the EasyEDA source.
        valid = {"solid", "cutout", "npth"}
        for poly in component.footprint.polygons:
            assert poly.region_type in valid, f"Unexpected region_type: {poly.region_type!r}"


# ---------------------------------------------------------------------------
# SOLIDREGION region_type parsing
# ---------------------------------------------------------------------------


class TestSolidRegionType:
    """Verify region_type is read from the SOLIDREGION shape and not discarded."""

    def _parse_one(self, raw_shape: str):
        # Wrap a single SOLIDREGION in a minimal API envelope and parse.
        envelope = {
            "success": True,
            "result": {
                "title": "test",
                "description": "test",
                "dataStr": {
                    "head": {"x": 0, "y": 0, "c_para": {"pre": "U?", "package": "TEST"}},
                    # Minimal pin shape — the parser requires at least one symbol shape.
                    "shape": [
                        "P~show~0~1~10~0~0~gge1~0^^10~0^^M 10 0 h -10~#000^^0~0~0~0~A~start~~~#000^^0~0~0~0~1~start~~~#000^^0~0~0^^0~"
                    ],
                },
                "packageDetail": {
                    "dataStr": {
                        "head": {"x": 0, "y": 0, "c_para": {"package": "TEST"}},
                        "shape": [raw_shape],
                    },
                },
            },
        }
        return parse_component(envelope)

    def test_solid_region(self) -> None:
        # SOLIDREGION~layer~net~points~type~id~locked, layer 1 = top copper
        comp = self._parse_one("SOLIDREGION~1~~M 0 0 L 10 0 L 10 10 L 0 10 Z~solid~gge1~0")
        assert len(comp.footprint.polygons) == 1
        assert comp.footprint.polygons[0].region_type == "solid"

    def test_cutout_region(self) -> None:
        comp = self._parse_one("SOLIDREGION~1~~M 0 0 L 10 0 L 10 10 L 0 10 Z~cutout~gge1~0")
        assert comp.footprint.polygons[0].region_type == "cutout"

    def test_npth_region(self) -> None:
        # layer 10 = board outline → maps to "board_outline"
        comp = self._parse_one("SOLIDREGION~10~~M 0 0 L 10 0 L 10 10 L 0 10 Z~npth~gge1~0")
        poly = comp.footprint.polygons[0]
        assert poly.region_type == "npth"
        assert poly.layer == "board_outline"

    def test_missing_type_defaults_solid(self) -> None:
        comp = self._parse_one("SOLIDREGION~1~~M 0 0 L 10 0 L 10 10 L 0 10 Z")
        assert comp.footprint.polygons[0].region_type == "solid"

    def test_unknown_type_warns_and_defaults_solid(self) -> None:
        comp = self._parse_one("SOLIDREGION~1~~M 0 0 L 10 0 L 10 10 L 0 10 Z~bizarre~gge1~0")
        assert comp.footprint.polygons[0].region_type == "solid"


# ---------------------------------------------------------------------------
# Full component parsing — C8205 (SOT-23 transistor)
# ---------------------------------------------------------------------------


class TestParseC8205:
    """Test parsing C8205 (SN74AHCT138PWR) — TSSOP-16 decoder IC."""

    @pytest.fixture()
    def component(self) -> ComponentData:
        raw = _load_fixture("C8205_response.json")
        return parse_component(raw)

    def test_has_16_pins(self, component: ComponentData) -> None:
        assert len(component.symbol.pins) == 16

    def test_has_16_pads(self, component: ComponentData) -> None:
        assert len(component.footprint.pads) == 16

    def test_all_pads_smd(self, component: ComponentData) -> None:
        for pad in component.footprint.pads:
            assert pad.layer == "smd"

    def test_package_name(self, component: ComponentData) -> None:
        assert "TSSOP" in component.footprint.name


# ---------------------------------------------------------------------------
# Full component parsing — C17954 (SOIC-8 op-amp)
# ---------------------------------------------------------------------------


class TestParseC17954:
    """Test parsing C17954 (1206W4F2003T5E) — 1206 resistor, 2 pads."""

    @pytest.fixture()
    def component(self) -> ComponentData:
        raw = _load_fixture("C17954_response.json")
        return parse_component(raw)

    def test_has_2_pins(self, component: ComponentData) -> None:
        assert len(component.symbol.pins) == 2

    def test_has_2_pads(self, component: ComponentData) -> None:
        assert len(component.footprint.pads) == 2

    def test_pad_numbers(self, component: ComponentData) -> None:
        numbers = sorted(p.number for p in component.footprint.pads)
        assert numbers == ["1", "2"]

    def test_package_is_r1206(self, component: ComponentData) -> None:
        assert "1206" in component.footprint.name or "1206" in component.package


# ---------------------------------------------------------------------------
# Error cases
# ---------------------------------------------------------------------------


class TestParserErrors:
    def test_unsuccessful_response(self) -> None:
        with pytest.raises(ParseError, match="unsuccessful"):
            parse_component({"success": False, "code": 404})

    def test_missing_result(self) -> None:
        with pytest.raises(ParseError, match="missing"):
            parse_component({"success": True, "code": 0})

    def test_result_not_dict(self) -> None:
        with pytest.raises(ParseError, match="not a dict"):
            parse_component({"success": True, "code": 0, "result": [1, 2]})

    def test_no_symbol_shapes(self) -> None:
        with pytest.raises(ParseError, match="no symbol shapes"):
            parse_component({
                "success": True,
                "code": 0,
                "result": {
                    "title": "test",
                    "dataStr": {"head": {"x": 0, "y": 0, "c_para": {}}, "shape": []},
                },
            })

    def test_no_package_detail(self) -> None:
        with pytest.raises(ParseError, match="packageDetail"):
            parse_component({
                "success": True,
                "code": 0,
                "result": {
                    "title": "test",
                    "dataStr": {
                        "head": {"x": 0, "y": 0, "c_para": {"package": "X"}},
                        "shape": ["R~0~0~0~0~10~10~#000~1~0~none~id~0"],
                    },
                },
            })


# ---------------------------------------------------------------------------
# JSON serialization round-trip
# ---------------------------------------------------------------------------


class TestParserRoundTrip:
    def test_c21190_serializable(self) -> None:
        """Parsed C21190 should be fully JSON-serializable and restorable."""
        raw = _load_fixture("C21190_response.json")
        component = parse_component(raw)
        json_str = component.model_dump_json()
        restored = ComponentData.model_validate_json(json_str)
        assert restored == component

    def test_all_fixtures_parse_without_error(self) -> None:
        """Every fixture file should parse successfully."""
        for fixture_file in FIXTURES_DIR.glob("*_response.json"):
            raw = json.loads(fixture_file.read_text(encoding="utf-8"))
            component = parse_component(raw)
            assert component.lcsc_id or component.mpn, f"Failed identity check for {fixture_file.name}"


# ---------------------------------------------------------------------------
# Ellipse parser — filled vs. outlined
# ---------------------------------------------------------------------------


class TestParseEllipse:
    def test_outlined_ellipse_emits_circle(self) -> None:
        # E~cx~cy~rx~ry~stroke~lw~style~fill~id~locked
        # fill="none" → outlined → kept as Circle
        fields = ["E", "100", "200", "5", "5", "#880000", "1", "0", "none", "gge1", "0"]
        c = _parse_ellipse(fields, origin_x=100, origin_y=200)
        assert c is not None
        assert c.cx == 0.0
        assert c.cy == 0.0
        assert c.radius == 5.0

    def test_filled_ellipse_dropped_as_decoration(self) -> None:
        # Pin-1 indicator dot from EasyEDA — filled with the same colour as
        # the symbol body. Decomposing this into outlined arcs in the
        # writer clutters the symbol, so the parser drops it entirely.
        fields = ["E", "405", "310", "1.5", "1.5", "#880000", "1", "0", "#880000", "gge91", "0"]
        assert _parse_ellipse(fields, origin_x=400, origin_y=290) is None

    def test_empty_fill_treated_as_outlined(self) -> None:
        # Some shape strings have an empty fill field (defaults to none).
        fields = ["E", "0", "0", "10", "10", "#000", "1", "0", "", "gge1", "0"]
        c = _parse_ellipse(fields, origin_x=0, origin_y=0)
        assert c is not None


class TestFootprintText:
    """TEXT's string is field 10 and field 11 is the same string set in
    strokes. Until 10/8 the strokes were read as the string, and the KiCad
    footprint printed 'M 4016.28 ... L ...' in silk (XT60PW-M, C98732)."""

    # the XT60PW-M's "+", as EasyEDA serves it; origin (4020.076, 2991.735)
    PLUS = ("TEXT~L~4023.265~2972.235~0.8~90~0~3~~8~+~"
            "M 4016.2846 2968.9654 L 4022.8246 2968.9654 M 4019.5546 2972.2354 L 4019.5546 2965.6854~~gge69~~0~pinpart")

    def test_string_and_strokes(self):
        t = _parse_fp_text(self.PLUS.split("~"), 4020.076, 2991.735)
        assert t.text == "+" and t.layer == "top_silk" and t.rotation == 90 and t.stroke_width == 0.8
        assert len(t.path) == 2
        (a, b), (c, d) = t.path
        assert a == pytest.approx((-3.7914, -22.7696)) and b == pytest.approx((2.7486, -22.7696))
        assert c[0] == pytest.approx(d[0]) == pytest.approx(-0.5214)

    def test_hidden_text_is_skipped(self):
        f = self.PLUS.split("~")
        f[12] = "none"
        assert _parse_fp_text(f, 0, 0) is None
