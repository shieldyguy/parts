"""Tests for easyeda_parser.models — Pydantic model validation and serialization."""

from __future__ import annotations

import pytest
from easyeda_parser.models import (
    Circle,
    ComponentData,
    Footprint,
    FootprintLine,
    FootprintText,
    Line,
    Model3D,
    Pad,
    Pin,
    Polyline,
    Rectangle,
    Symbol,
    TextItem,
)
from pydantic import ValidationError

# ---------------------------------------------------------------------------
# Helpers — minimal valid data
# ---------------------------------------------------------------------------


def _minimal_pin(**overrides: object) -> dict:
    base = {
        "number": "1",
        "name": "VCC",
        "x": 0.0,
        "y": 0.0,
        "length": 10.0,
        "orientation": "left",
    }
    base.update(overrides)
    return base


def _minimal_pad(**overrides: object) -> dict:
    base = {
        "number": "1",
        "x": 0.0,
        "y": 0.0,
        "width": 5.0,
        "height": 5.0,
        "shape": "rect",
    }
    base.update(overrides)
    return base


def _minimal_component(**overrides: object) -> dict:
    base = {
        "lcsc_id": "C21190",
        "manufacturer": "UNI-ROYAL",
        "mpn": "0603WAF1001T5E",
        "description": "1K Resistor",
        "package": "R0603",
        "symbol": {"pins": [_minimal_pin()], "rectangles": [], "lines": []},
        "footprint": {
            "name": "R0603",
            "pads": [_minimal_pad()],
        },
    }
    base.update(overrides)
    return base


# ---------------------------------------------------------------------------
# Pin model
# ---------------------------------------------------------------------------


class TestPin:
    def test_valid_pin(self) -> None:
        pin = Pin(**_minimal_pin())
        assert pin.number == "1"
        assert pin.name == "VCC"
        assert pin.orientation == "left"

    def test_default_electrical_type(self) -> None:
        pin = Pin(**_minimal_pin())
        assert pin.electrical_type == "unspecified"
        assert pin.is_hidden is False

    def test_all_electrical_types(self) -> None:
        for et in ("unspecified", "input", "output", "bidirectional", "passive"):
            pin = Pin(**_minimal_pin(electrical_type=et))
            assert pin.electrical_type == et

    def test_invalid_orientation_rejected(self) -> None:
        with pytest.raises(ValidationError):
            Pin(**_minimal_pin(orientation="diagonal"))

    def test_invalid_electrical_type_rejected(self) -> None:
        with pytest.raises(ValidationError):
            Pin(**_minimal_pin(electrical_type="power"))

    def test_all_orientations(self) -> None:
        for o in ("left", "right", "up", "down"):
            pin = Pin(**_minimal_pin(orientation=o))
            assert pin.orientation == o


# ---------------------------------------------------------------------------
# Pad model
# ---------------------------------------------------------------------------


class TestPad:
    def test_valid_pad(self) -> None:
        pad = Pad(**_minimal_pad())
        assert pad.number == "1"
        assert pad.shape == "rect"

    def test_default_values(self) -> None:
        pad = Pad(**_minimal_pad())
        assert pad.hole_diameter == 0.0
        assert pad.rotation == 0.0
        assert pad.layer == "smd"
        assert pad.plated is True
        assert pad.polygon_points is None
        assert pad.paste_expansion is None
        assert pad.mask_expansion is None

    def test_all_pad_shapes(self) -> None:
        for shape in ("rect", "oval", "circle", "polygon"):
            pad = Pad(**_minimal_pad(shape=shape))
            assert pad.shape == shape

    def test_invalid_pad_shape_rejected(self) -> None:
        with pytest.raises(ValidationError):
            Pad(**_minimal_pad(shape="hexagon"))

    def test_invalid_pad_layer_rejected(self) -> None:
        with pytest.raises(ValidationError):
            Pad(**_minimal_pad(layer="internal"))

    def test_tht_pad(self) -> None:
        pad = Pad(**_minimal_pad(layer="tht", hole_diameter=0.8))
        assert pad.layer == "tht"
        assert pad.hole_diameter == 0.8

    def test_npth_pad(self) -> None:
        pad = Pad(**_minimal_pad(layer="npth", plated=False))
        assert pad.layer == "npth"
        assert pad.plated is False

    def test_polygon_points(self) -> None:
        pts = [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0)]
        pad = Pad(**_minimal_pad(shape="polygon", polygon_points=pts))
        assert pad.polygon_points == pts


# ---------------------------------------------------------------------------
# Symbol model
# ---------------------------------------------------------------------------


class TestSymbol:
    def test_empty_symbol(self) -> None:
        sym = Symbol()
        assert sym.pins == []
        assert sym.rectangles == []
        assert sym.lines == []
        assert sym.arcs == []
        assert sym.circles == []
        assert sym.polylines == []
        assert sym.text == []

    def test_symbol_with_primitives(self) -> None:
        sym = Symbol(
            pins=[Pin(**_minimal_pin())],
            rectangles=[Rectangle(x=0, y=0, width=10, height=20)],
        )
        assert len(sym.pins) == 1
        assert len(sym.rectangles) == 1


# ---------------------------------------------------------------------------
# Footprint model
# ---------------------------------------------------------------------------


class TestFootprint:
    def test_footprint_requires_name(self) -> None:
        fp = Footprint(name="R0603")
        assert fp.name == "R0603"
        assert fp.pads == []

    def test_footprint_with_pads(self) -> None:
        fp = Footprint(name="R0603", pads=[Pad(**_minimal_pad())])
        assert len(fp.pads) == 1


# ---------------------------------------------------------------------------
# Model3D
# ---------------------------------------------------------------------------


class TestModel3D:
    def test_default_values(self) -> None:
        m = Model3D()
        assert m.step_url is None
        assert m.step_file_path is None
        assert m.rotation == {"x": 0.0, "y": 0.0, "z": 0.0}
        assert m.offset == {"x": 0.0, "y": 0.0, "z": 0.0}

    def test_with_url(self) -> None:
        m = Model3D(step_url="https://example.com/model.step")
        assert m.step_url == "https://example.com/model.step"


# ---------------------------------------------------------------------------
# ComponentData
# ---------------------------------------------------------------------------


class TestComponentData:
    def test_minimal_valid(self) -> None:
        c = ComponentData(**_minimal_component())
        assert c.lcsc_id == "C21190"
        assert c.manufacturer == "UNI-ROYAL"
        assert c.mpn == "0603WAF1001T5E"
        assert c.package == "R0603"
        assert c.footprint.name == "R0603"

    def test_default_values(self) -> None:
        c = ComponentData(**_minimal_component())
        assert c.datasheet_url == ""
        assert c.jlcpcb_part_number == ""
        assert c.jlcpcb_basic_part is False
        assert c.model_3d is None

    def test_missing_required_field_rejected(self) -> None:
        data = _minimal_component()
        del data["manufacturer"]
        with pytest.raises(ValidationError):
            ComponentData(**data)

    def test_missing_symbol_rejected(self) -> None:
        data = _minimal_component()
        del data["symbol"]
        with pytest.raises(ValidationError):
            ComponentData(**data)

    def test_missing_footprint_rejected(self) -> None:
        data = _minimal_component()
        del data["footprint"]
        with pytest.raises(ValidationError):
            ComponentData(**data)

    def test_json_round_trip(self) -> None:
        """Create model -> JSON -> model -> assert equality."""
        original = ComponentData(**_minimal_component())
        json_str = original.model_dump_json()
        restored = ComponentData.model_validate_json(json_str)
        assert restored == original

    def test_dict_round_trip(self) -> None:
        """Create model -> dict -> model -> assert equality."""
        original = ComponentData(**_minimal_component())
        d = original.model_dump()
        restored = ComponentData.model_validate(d)
        assert restored == original

    def test_json_round_trip_with_3d_model(self) -> None:
        data = _minimal_component(
            model_3d={
                "step_url": "https://example.com/model.step",
                "rotation": {"x": 0.0, "y": 90.0, "z": 0.0},
                "offset": {"x": 0.0, "y": 0.0, "z": 1.5},
            }
        )
        original = ComponentData(**data)
        json_str = original.model_dump_json()
        restored = ComponentData.model_validate_json(json_str)
        assert restored == original
        assert restored.model_3d is not None
        assert restored.model_3d.step_url == "https://example.com/model.step"


# ---------------------------------------------------------------------------
# Primitive default values
# ---------------------------------------------------------------------------


class TestPrimitiveDefaults:
    def test_rectangle_defaults(self) -> None:
        r = Rectangle(x=0, y=0, width=10, height=20)
        assert r.line_width == 10.0

    def test_line_defaults(self) -> None:
        ln = Line(x1=0, y1=0, x2=10, y2=10)
        assert ln.line_width == 10.0

    def test_circle_defaults(self) -> None:
        c = Circle(cx=0, cy=0, radius=5)
        assert c.line_width == 10.0

    def test_polyline_defaults(self) -> None:
        pl = Polyline(points=[(0, 0), (1, 1)])
        assert pl.line_width == 10.0

    def test_text_defaults(self) -> None:
        t = TextItem(text="hello", x=0, y=0)
        assert t.size == 50.0
        assert t.rotation == 0.0

    def test_footprint_line_defaults(self) -> None:
        fl = FootprintLine(x1=0, y1=0, x2=10, y2=10, layer="top_silk")
        assert fl.width == 10.0

    def test_footprint_text_defaults(self) -> None:
        ft = FootprintText(text="R1", x=0, y=0, layer="top_silk")
        assert ft.size == 50.0
        assert ft.rotation == 0.0
