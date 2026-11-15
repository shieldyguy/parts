"""The part record lives in tools: lcsc2kicad.part (github.com/shieldyguy/tools, packages/lcsc2kicad).

A re-export, so `from easyeda_parser.models import ComponentData` keeps working for the code
that names this module (the filer here, lcsc2altium and lcsc2diptrace, tools' `parts model
--fetch`); there is one copy of the models, tools', and part.json is the contract (11/14).
"""

from lcsc2kicad.part import (  # noqa: F401
    Arc,
    Circle,
    ComponentData,
    Footprint,
    FootprintArc,
    FootprintCircle,
    FootprintLine,
    FootprintText,
    Line,
    Model3D,
    Pad,
    Pin,
    Polygon,
    Polyline,
    Rectangle,
    Symbol,
    TextItem,
)
