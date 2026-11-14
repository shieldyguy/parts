"""Tests for 3D-placement helpers: STEP visible-geometry extents and the
SVGNODE outline-centre / c_origin fallback guard.

These back the pipeline's X/Y centroid correction and Z seating, which had no
coverage before. The STEP helpers filter CARTESIAN_POINTs to those referenced
by VERTEX_POINT entities (real visible geometry), excluding construction points.
"""

from __future__ import annotations

from easyeda_parser.models import Model3D
from easyeda_parser.parser import _outline_centre_mm
from easyeda_parser.utils import (
    seat_model_3d,
    step_visible_bbox_center,
    step_visible_extents,
    step_visible_z_min,
)

# Two visible vertices at (1,2,3) and (-1,-2,-3); #5 is a construction point
# NOT referenced by any VERTEX_POINT, so it must be excluded from the extents.
_STEP_WITH_VERTICES = """
ISO-10303-21;
DATA;
#1 = CARTESIAN_POINT('',(1.0,2.0,3.0));
#2 = VERTEX_POINT('',#1);
#3 = CARTESIAN_POINT('',(-1.0,-2.0,-3.0));
#4 = VERTEX_POINT('',#3);
#5 = CARTESIAN_POINT('',(100.0,100.0,100.0));
ENDSEC;
END-ISO-10303-21;
"""

# CARTESIAN_POINTs present but nothing references them via VERTEX_POINT.
_STEP_NO_VERTICES = """
ISO-10303-21;
DATA;
#1 = CARTESIAN_POINT('',(1.0,2.0,3.0));
#2 = DIRECTION('',(0.0,0.0,1.0));
ENDSEC;
END-ISO-10303-21;
"""


class TestStepVisibleExtents:
    def test_extents_use_only_vertex_referenced_points(self) -> None:
        # Construction point (100,100,100) must be excluded.
        assert step_visible_extents(_STEP_WITH_VERTICES) == (
            -1.0, 1.0, -1.0 * 2, 2.0, -3.0, 3.0,
        )

    def test_wrappers_match_single_extents_call(self) -> None:
        ext = step_visible_extents(_STEP_WITH_VERTICES)
        assert ext is not None
        min_x, max_x, min_y, max_y, min_z, _ = ext
        assert step_visible_bbox_center(_STEP_WITH_VERTICES) == (
            (min_x + max_x) / 2.0,
            (min_y + max_y) / 2.0,
        )
        assert step_visible_z_min(_STEP_WITH_VERTICES) == min_z

    def test_centre_and_zmin_values(self) -> None:
        assert step_visible_bbox_center(_STEP_WITH_VERTICES) == (0.0, 0.0)
        assert step_visible_z_min(_STEP_WITH_VERTICES) == -3.0

    def test_none_when_no_vertex_geometry(self) -> None:
        assert step_visible_extents(_STEP_NO_VERTICES) is None
        assert step_visible_bbox_center(_STEP_NO_VERTICES) is None
        assert step_visible_z_min(_STEP_NO_VERTICES) is None


class TestOutlineCentreFallback:
    def test_uses_outline_polyline_centre_when_present(self) -> None:
        # points "x y x y" relative to head (100,100); Y is inverted.
        node = {"childNodes": [{"attrs": {"points": "100 100 200 200"}}]}
        assert _outline_centre_mm(node, 100.0, 100.0) == (12.7, -12.7)

    def test_falls_back_to_plausible_c_origin(self) -> None:
        node = {"childNodes": [], "attrs": {"c_origin": "150,150"}}
        assert _outline_centre_mm(node, 100.0, 100.0) == (12.7, -12.7)

    def test_rejects_malformed_c_origin(self) -> None:
        # ~2500 mm off head — far beyond any real footprint; must default to 0.
        node = {"childNodes": [], "attrs": {"c_origin": "10000,100"}}
        assert _outline_centre_mm(node, 100.0, 100.0) == (0.0, 0.0)

    def test_no_outline_no_c_origin_defaults_to_origin(self) -> None:
        assert _outline_centre_mm({"childNodes": [], "attrs": {}}, 0.0, 0.0) == (
            0.0,
            0.0,
        )


class TestSeatModel3D:
    """The shared STEP-seating helper used by BOTH the Altium and DipTrace
    pipelines. The parser leaves c_origin in offset.x/y and z*0.254 in
    offset.z; seating subtracts the STEP's own visible centre (X/Y) and
    lowest point (Z) so the model's centre lands on c_origin and its lowest
    point at z*0.254 — placing tall / through-hole parts above the board."""

    def test_subtracts_visible_centre_and_zmin(self) -> None:
        # _STEP_WITH_VERTICES: centre (0, 0), z_min -3.
        m = Model3D(offset={"x": 5.0, "y": 7.0, "z": 10.0})
        assert seat_model_3d(m, _STEP_WITH_VERTICES) is True
        # centre is (0,0) so X/Y unchanged; z -= (-3) -> 13.
        assert m.offset == {"x": 5.0, "y": 7.0, "z": 13.0}

    def test_zero_rotation_centre_offset(self) -> None:
        # Vertices at (2,0,0) and (4,0,0): centre (3,0), z_min 0.
        step = (
            "DATA;\n"
            "#1 = CARTESIAN_POINT('',(2.0,0.0,0.0));\n"
            "#2 = VERTEX_POINT('',#1);\n"
            "#3 = CARTESIAN_POINT('',(4.0,0.0,0.0));\n"
            "#4 = VERTEX_POINT('',#3);\n"
            "ENDSEC;\n"
        )
        m = Model3D(offset={"x": 5.0, "y": 7.0, "z": 1.0})
        assert seat_model_3d(m, step) is True
        # rot_z=0: x -= 3, y -= 0, z -= 0.
        assert m.offset == {"x": 2.0, "y": 7.0, "z": 1.0}

    def test_rotation_rotates_the_visible_centre(self) -> None:
        # Same centre (3,0); rot_z=90° rotates it to (0,3) before subtraction.
        step = (
            "DATA;\n"
            "#1 = CARTESIAN_POINT('',(2.0,0.0,0.0));\n"
            "#2 = VERTEX_POINT('',#1);\n"
            "#3 = CARTESIAN_POINT('',(4.0,0.0,0.0));\n"
            "#4 = VERTEX_POINT('',#3);\n"
            "ENDSEC;\n"
        )
        m = Model3D(offset={"x": 5.0, "y": 7.0, "z": 1.0}, rotation={"z": 90.0})
        assert seat_model_3d(m, step) is True
        # x -= (3*cos90 - 0*sin90)=0; y -= (3*sin90 + 0*cos90)=3.
        assert abs(m.offset["x"] - 5.0) < 1e-9
        assert abs(m.offset["y"] - 4.0) < 1e-9

    def test_degenerate_step_forces_zero_standoff(self) -> None:
        m = Model3D(offset={"x": 5.0, "y": 7.0, "z": 10.0})
        assert seat_model_3d(m, _STEP_NO_VERTICES) is False
        # No geometry: Z forced to 0 (no standoff), X/Y left untouched.
        assert m.offset == {"x": 5.0, "y": 7.0, "z": 0.0}


# --- seated flag (8/30) -------------------------------------------------

_TINY_STEP = """ISO-10303-21;
DATA;
#1=CARTESIAN_POINT('',(0.,0.,-1.));
#2=VERTEX_POINT('',#1);
#3=CARTESIAN_POINT('',(10.,4.,3.));
#4=VERTEX_POINT('',#3);
#5=CARTESIAN_POINT('',(999.,999.,999.));
ENDSEC;
END-ISO-10303-21;
"""


def test_seat_model_3d_marks_seated_and_shifts_origin():
    from easyeda_parser.models import Model3D
    from easyeda_parser.utils import seat_model_3d

    m = Model3D(offset={"x": 1.0, "y": 2.0, "z": 0.5})
    assert m.seated is False
    assert seat_model_3d(m, _TINY_STEP) is True
    assert m.seated is True
    # visible centre (5, 2) and lowest z (-1), from the two vertex points; #5 is not a vertex
    assert (round(m.offset["x"], 6), round(m.offset["y"], 6), round(m.offset["z"], 6)) == (-4.0, 0.0, 1.5)


def test_seat_model_3d_degenerate_step_is_not_seated():
    from easyeda_parser.models import Model3D
    from easyeda_parser.utils import seat_model_3d

    m = Model3D(offset={"x": 1.0, "y": 2.0, "z": 0.5})
    assert seat_model_3d(m, "no geometry here") is False
    assert m.seated is False and m.offset["z"] == 0.0
