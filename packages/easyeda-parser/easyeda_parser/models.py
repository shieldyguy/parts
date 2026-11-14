"""Pydantic v2 models for the intermediate JSON schema.

All coordinates are in EasyEDA native units (10 units = 1 mil).
These models define the boundary between the Python fetcher/parser
and the .NET AltiumSharp writer.
"""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

# ---------------------------------------------------------------------------
# Symbol primitives
# ---------------------------------------------------------------------------


class Pin(BaseModel):
    """Schematic symbol pin."""

    model_config = ConfigDict(populate_by_name=True)

    number: str
    name: str
    x: float
    y: float
    length: float
    orientation: Literal["left", "right", "up", "down"]
    electrical_type: Literal["unspecified", "input", "output", "bidirectional", "passive"] = "unspecified"
    is_hidden: bool = False
    show_name: bool = True
    show_number: bool = True
    owner_part_id: int = 1
    number_size: float | None = None  # mm, the number's text where it is smaller than the writer's 1.27 (parts sides)


class Rectangle(BaseModel):
    """Schematic rectangle primitive."""

    model_config = ConfigDict(populate_by_name=True)

    x: float
    y: float
    width: float
    height: float
    line_width: float = 10.0
    owner_part_id: int = 1


class Line(BaseModel):
    """Schematic line segment."""

    model_config = ConfigDict(populate_by_name=True)

    x1: float
    y1: float
    x2: float
    y2: float
    line_width: float = 10.0
    owner_part_id: int = 1


class Arc(BaseModel):
    """Schematic arc (SVG endpoint parameterization).

    start_x/start_y and end_x/end_y are the arc endpoints.
    radius, large_arc, and sweep define the arc shape per SVG spec.
    """

    model_config = ConfigDict(populate_by_name=True)

    start_x: float
    start_y: float
    end_x: float
    end_y: float
    radius: float
    large_arc: bool
    sweep: bool
    line_width: float = 10.0
    owner_part_id: int = 1


class Circle(BaseModel):
    """Schematic circle primitive."""

    model_config = ConfigDict(populate_by_name=True)

    cx: float
    cy: float
    radius: float
    line_width: float = 10.0
    owner_part_id: int = 1


class Polyline(BaseModel):
    """Schematic polyline (connected line segments)."""

    model_config = ConfigDict(populate_by_name=True)

    points: list[tuple[float, float]]
    line_width: float = 10.0
    owner_part_id: int = 1


class TextItem(BaseModel):
    """Schematic text annotation."""

    model_config = ConfigDict(populate_by_name=True)

    text: str
    x: float
    y: float
    size: float = 50.0
    rotation: float = 0.0
    owner_part_id: int = 1


class Symbol(BaseModel):
    """Complete schematic symbol composed of primitives."""

    model_config = ConfigDict(populate_by_name=True)

    pins: list[Pin] = Field(default_factory=list)
    rectangles: list[Rectangle] = Field(default_factory=list)
    lines: list[Line] = Field(default_factory=list)
    arcs: list[Arc] = Field(default_factory=list)
    circles: list[Circle] = Field(default_factory=list)
    polylines: list[Polyline] = Field(default_factory=list)
    text: list[TextItem] = Field(default_factory=list)


# ---------------------------------------------------------------------------
# Footprint primitives
# ---------------------------------------------------------------------------


class Pad(BaseModel):
    """PCB footprint pad."""

    model_config = ConfigDict(populate_by_name=True)

    number: str
    x: float
    y: float
    width: float
    height: float
    shape: Literal["rect", "oval", "circle", "polygon"]
    hole_diameter: float = 0.0
    hole_length: float = 0.0  # >0 for slot/obround holes (length of slot)
    rotation: float = 0.0
    layer: Literal["smd", "tht", "npth"] = "smd"
    plated: bool = True
    polygon_points: list[tuple[float, float]] | None = None
    paste_expansion: float | None = None
    mask_expansion: float | None = None


class FootprintLine(BaseModel):
    """PCB footprint line/track segment."""

    model_config = ConfigDict(populate_by_name=True)

    x1: float
    y1: float
    x2: float
    y2: float
    layer: str
    width: float = 10.0


class FootprintArc(BaseModel):
    """PCB footprint arc (SVG endpoint parameterization)."""

    model_config = ConfigDict(populate_by_name=True)

    start_x: float
    start_y: float
    end_x: float
    end_y: float
    radius: float
    large_arc: bool
    sweep: bool
    layer: str
    line_width: float = 10.0


class FootprintCircle(BaseModel):
    """PCB footprint circle."""

    model_config = ConfigDict(populate_by_name=True)

    cx: float
    cy: float
    radius: float
    layer: str
    line_width: float = 10.0


class Polygon(BaseModel):
    """PCB footprint filled polygon (e.g., copper pour, courtyard, mask opening).

    ``region_type`` mirrors EasyEDA's SOLIDREGION type field and routes to
    AltiumSharp's ``PcbRegion.Kind``: ``solid`` becomes a filled region
    (copper or layer fill), ``cutout`` and ``npth`` become Kind=Cutout
    (subtractive  -  keepout from polygon fill, board cutout, etc.).
    """

    model_config = ConfigDict(populate_by_name=True)

    points: list[tuple[float, float]]
    layer: str
    region_type: Literal["solid", "cutout", "npth"] = "solid"


class FootprintText(BaseModel):
    """PCB footprint text (designator, value, fab notes)."""

    model_config = ConfigDict(populate_by_name=True)

    text: str
    x: float
    y: float
    layer: str
    size: float = 50.0
    rotation: float = 0.0
    # EasyEDA's own strokes for the string, origin-relative, one list of
    # points per stroke; a writer draws these rather than set the string in
    # its own font. None in a part filed before 10/8.
    path: list[list[tuple[float, float]]] | None = None
    stroke_width: float = 0.0


class Footprint(BaseModel):
    """Complete PCB footprint composed of primitives."""

    model_config = ConfigDict(populate_by_name=True)

    name: str
    pads: list[Pad] = Field(default_factory=list)
    lines: list[FootprintLine] = Field(default_factory=list)
    arcs: list[FootprintArc] = Field(default_factory=list)
    circles: list[FootprintCircle] = Field(default_factory=list)
    polygons: list[Polygon] = Field(default_factory=list)
    text: list[FootprintText] = Field(default_factory=list)


# ---------------------------------------------------------------------------
# 3D model reference
# ---------------------------------------------------------------------------


class Model3D(BaseModel):
    """Optional 3D STEP model reference."""

    model_config = ConfigDict(populate_by_name=True)

    step_url: str | None = None
    step_file_path: str | None = None
    rotation: dict[str, float] = Field(default_factory=lambda: {"x": 0.0, "y": 0.0, "z": 0.0})
    offset: dict[str, float] = Field(default_factory=lambda: {"x": 0.0, "y": 0.0, "z": 0.0})
    # The 2D body-outline centre (mm, footprint space), captured BEFORE
    # seat_model_3d mutates `offset`. The writer draws the body bounding box
    # here: `offset` ends up pointing at the STEP file's origin (so the visible
    # body lands on this centre), so it cannot double as the box centre.
    bbox_center: dict[str, float] | None = None
    # Body extents in the model's OWN frame, before `rotation.z` is applied.
    # A 90-degree part has these swapped relative to the placed footprint.
    width: float | None = None
    height: float | None = None
    # True once seat_model_3d has rewritten `offset` from the STEP's own
    # geometry (offset then positions the STEP origin, not the visible
    # centre). A part filed --no-3d and given a STEP later has False here
    # and a raw offset; a writer that sees False with a step_file_path
    # is looking at an unseated model (8/30).
    seated: bool = False
    # Advisory set by seat_model_3d when its computed anchor disagrees with
    # EasyEDA's own declared numbers, or by a human doing a manual seat.
    # Presence means: the offset below is the best automatic guess, and
    # pin/pad alignment needs eyeballing before fab.
    seat_note: str | None = None


# ---------------------------------------------------------------------------
# Top-level component
# ---------------------------------------------------------------------------


class ComponentData(BaseModel):
    """Complete component data for one LCSC part.

    This is the intermediate JSON schema serialized to disk and consumed
    by the .NET AltiumSharp writer.
    """

    model_config = ConfigDict(populate_by_name=True)

    lcsc_id: str
    manufacturer: str
    mpn: str
    description: str
    datasheet_url: str = ""
    jlcpcb_part_number: str = ""
    jlcpcb_basic_part: bool = False
    package: str
    ref_des: str = "U"
    component_type: str = "Standard"
    # JLC-sourced top-level category (e.g. "Connectors", "Resistors",
    # "Embedded Processors & Controllers"). Populated from pcbparts.dev when
    # available; left empty otherwise. Informational only  -  Altium's library
    # importer keyword-scans the *description* for category, not this field.
    category: str = ""
    value: str = ""
    part_count: int = 1
    symbol: Symbol
    footprint: Footprint
    model_3d: Model3D | None = None
