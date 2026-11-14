"""Parse EasyEDA API responses into structured Pydantic models.

Handles tilde-delimited shape strings from EasyEDA Standard format,
normalizing coordinates relative to each component's origin.
"""

from __future__ import annotations

import json
import logging
import math
import re
from typing import Any, Literal

from easyeda_parser.exceptions import ParseError
from easyeda_parser.models import (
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

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# RefDes prefix -> Altium Component Type
# ---------------------------------------------------------------------------
# Altium uses these strings in the SchLib and IntLib Parameters.bin to
# classify components.  The mapping is based on IEEE 315 / IEC 60617
# reference designator conventions.

_REFDES_TO_COMPONENT_TYPE: dict[str, str] = {
    # Single-char prefixes
    "R":   "Resistors",
    "C":   "Capacitors",
    "L":   "Inductors",
    "D":   "Diodes",
    "Q":   "Transistors",
    "J":   "Connectors",
    "P":   "Connectors",
    "U":   "Integrated Circuits",
    "K":   "Relays",
    "Y":   "Crystal Oscillators",
    "X":   "Crystal Oscillators",   # alt crystal prefix
    "F":   "Fuses",
    "T":   "Transformers",
    # Multi-char prefixes  -  must be present before the single-char fallback
    # would otherwise route them somewhere unrelated (e.g. "USBC" -> "U" -> ICs).
    "SW":   "Switches",
    "LED":  "Diodes",
    "FB":   "Inductors",            # ferrite bead
    "USB":  "Connectors",
    "USBC": "Connectors",
    "CN":   "Connectors",
    "HDR":  "Connectors",
    "JP":   "Connectors",           # jumper / 2-pin header
    "RV":   "Resistors",            # variable resistor / potentiometer
}


def _svg_arc_center(
    x1: float, y1: float,
    x2: float, y2: float,
    rx: float, ry: float,
    large_arc: bool, sweep: bool,
) -> tuple[float, float]:
    """Compute the center of an SVG arc using the F.6.5 algorithm.

    Returns (cx, cy) in the same coordinate space as the input points.
    Used for converting near-full-circle arcs to proper circles.
    """
    # F.6.5.1: rotated midpoint (xRotation = 0 for EasyEDA)
    x1p = (x1 - x2) / 2.0
    y1p = (y1 - y2) / 2.0

    # F.6.6.2: ensure radii are large enough
    lam = (x1p * x1p) / (rx * rx) + (y1p * y1p) / (ry * ry)
    if lam > 1.0:
        s = math.sqrt(lam)
        rx *= s
        ry *= s

    # F.6.5.2: compute (cx', cy')
    rx2, ry2 = rx * rx, ry * ry
    x1p2, y1p2 = x1p * x1p, y1p * y1p
    denom = rx2 * y1p2 + ry2 * x1p2
    if denom < 1e-20:
        return ((x1 + x2) / 2.0, (y1 + y2) / 2.0)

    num = rx2 * ry2 - rx2 * y1p2 - ry2 * x1p2
    sq = math.sqrt(max(0.0, num / denom))
    if large_arc == sweep:
        sq = -sq

    cxp = sq * rx * y1p / ry
    cyp = -sq * ry * x1p / rx

    # F.6.5.3: un-rotate and translate
    cx = cxp + (x1 + x2) / 2.0
    cy = cyp + (y1 + y2) / 2.0
    return (cx, cy)


def _ref_des_to_component_type(ref_des: str) -> str:
    """Map a reference designator prefix to an Altium component type string."""
    upper = ref_des.upper()
    if upper in _REFDES_TO_COMPONENT_TYPE:
        return _REFDES_TO_COMPONENT_TYPE[upper]
    # Try single-letter prefix for multi-char prefixes like "RN" (resistor network)
    if len(upper) > 1 and upper[0] in _REFDES_TO_COMPONENT_TYPE:
        return _REFDES_TO_COMPONENT_TYPE[upper[0]]
    return "Standard"


# ---------------------------------------------------------------------------
# EasyEDA layer ID -> intermediate JSON layer string
# ---------------------------------------------------------------------------

_LAYER_MAP: dict[int, str] = {
    1: "top_copper",
    2: "bottom_copper",
    3: "top_silk",
    4: "bottom_silk",
    5: "top_paste",
    6: "bottom_paste",
    7: "top_mask",
    8: "bottom_mask",
    10: "board_outline",
    11: "multi",
    # EasyEDA layer 12 is the Document/Top-Assembly layer  -  used for tiny
    # pin-1 indicators and fab metadata, NOT through-hole pad geometry.
    # Earlier versions mapped this to "multi", which routed the dot to
    # Altium's Multi Layer (74) and made it appear on every copper layer.
    12: "assembly",
    13: "document",
    15: "courtyard",
    19: "3d_model",
    99: "assembly",
    100: "lead_shape",
    101: "component_polarity",
}

# Pin electrical type mapping: EasyEDA int -> model string
_ElecType = Literal["unspecified", "input", "output", "bidirectional", "passive"]
_ELEC_TYPE_MAP: dict[int, _ElecType] = {
    0: "unspecified",
    1: "input",
    2: "output",
    3: "bidirectional",
    4: "passive",
}

# Component types whose pins are always passive, regardless of what EasyEDA
# reports.  EasyEDA's elecType field is frequently wrong for passives  -  e.g.
# resistor pins come back as elecType=1 ("input").  We override based on the
# refdes prefix, which is reliable.
_PASSIVE_COMPONENT_TYPES: frozenset[str] = frozenset({
    "Resistors",
    "Capacitors",
    "Inductors",
    "Fuses",
    "Crystal Oscillators",
})

# 3D model STEP base URL
_STEP_BASE_URL = "https://modules.easyeda.com/qAxj6KHrDKw4blvCG8QJPs7Y"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _safe_float(val: Any, default: float = 0.0) -> float:
    """Parse a value as float, returning *default* on failure."""
    if val is None or val == "":
        return default
    try:
        return float(val)
    except (ValueError, TypeError):
        return default


def _safe_int(val: Any, default: int = 0) -> int:
    """Parse a value as int, returning *default* on failure."""
    if val is None or val == "":
        return default
    try:
        return int(float(val))
    except (ValueError, TypeError):
        return default


def _map_layer(layer_id_str: str) -> str:
    """Map an EasyEDA layer ID string to an intermediate layer name."""
    lid = _safe_int(layer_id_str, -1)
    layer = _LAYER_MAP.get(lid)
    if layer is None:
        logger.warning("Unmapped EasyEDA layer %s, using 'unknown_%s'", layer_id_str, layer_id_str)
        return f"unknown_{layer_id_str}"
    return layer


def _ensure_dict(data: Any) -> dict[str, Any]:
    """If *data* is a JSON string, parse it; otherwise return it as a dict."""
    if isinstance(data, str):
        result: dict[str, Any] = json.loads(data)
        return result
    if isinstance(data, dict):
        return data
    raise ParseError(f"Expected dict or JSON string, got {type(data).__name__}")


def extract_mpn(raw_result: dict[str, Any]) -> str | None:
    """Pull the manufacturer part number from a raw EasyEDA component result dict.

    The EasyEDA API returns ``{"success": ..., "code": ..., "result": {...}}``;
    pass the inner ``result`` dict here. Mirrors the same fallback chain
    ``parse_component`` uses (``Manufacturer Part`` → ``name`` → ``title``)
    so the cache keys and the parsed component identity stay in sync.

    Returns the MPN string, or ``None`` when every fallback is empty.
    Never raises  -  non-dict input or missing keys all collapse to ``None``.
    """
    if not isinstance(raw_result, dict):
        return None
    title = raw_result.get("title") or ""
    data_str = raw_result.get("dataStr")
    if isinstance(data_str, str):
        try:
            data_str = json.loads(data_str)
        except (ValueError, TypeError):
            data_str = {}
    if not isinstance(data_str, dict):
        data_str = {}
    head = data_str.get("head") or {}
    if not isinstance(head, dict):
        head = {}
    c_para = head.get("c_para") or {}
    if not isinstance(c_para, dict):
        c_para = {}
    mpn = c_para.get("Manufacturer Part") or c_para.get("name") or title
    return mpn or None


def _extract_pin_length(path_data: str) -> float:
    """Extract pin length from SVG path data like ``M 40 0 h-10`` or ``M400,335h-10``.

    The pin path is always a single horizontal or vertical segment.
    Returns length in EasyEDA units.
    """
    # Normalise whitespace / commas so we can split easily
    path = path_data.strip()

    # h / H commands
    h_match = re.search(r"[hH]\s*(-?[\d.]+)", path)
    if h_match:
        return abs(float(h_match.group(1)))

    # v / V commands
    v_match = re.search(r"[vV]\s*(-?[\d.]+)", path)
    if v_match:
        return abs(float(v_match.group(1)))

    # Fallback: two explicit points (M x1 y1 L x2 y2)
    coords = re.findall(r"(-?[\d.]+)", path)
    if len(coords) >= 4:
        x1, y1, x2, y2 = (float(c) for c in coords[:4])
        return math.hypot(x2 - x1, y2 - y1)

    logger.warning("Could not extract pin length from path '%s', defaulting to 10", path_data)
    return 10.0


def _path_to_orientation(
    path_data: str, rotation: float, pin_x: float = 0.0, pin_y: float = 0.0
) -> Literal["left", "right", "up", "down"]:
    """Determine Altium pin orientation from EasyEDA pin path + rotation.

    EasyEDA's pin position (pin_x, pin_y) is the wire-tip (connection
    point). The SVG path draws a line between the wire-tip and the body
    end, but some components draw wire→body while others draw body→wire.
    We use the pin position to identify which path endpoint is the wire-tip,
    then derive orientation as the direction from body toward wire-tip.

    We only fall back to ``rotation`` when no ``h``/``v`` token is present.
    """
    m_match = re.match(r"M\s*(-?[\d.]+)\s+(-?[\d.]+)", path_data)
    h_match = re.search(r"[hH]\s*(-?[\d.]+)", path_data)
    if h_match and m_match:
        mx = float(m_match.group(1))
        dx = float(h_match.group(1))
        endpoint_x = mx + dx
        if abs(endpoint_x - pin_x) <= abs(mx - pin_x):
            direction = endpoint_x - mx
        else:
            direction = mx - endpoint_x
        if direction != 0:
            return "right" if direction > 0 else "left"
    v_match = re.search(r"[vV]\s*(-?[\d.]+)", path_data)
    if v_match and m_match:
        my = float(m_match.group(2))
        dy = float(v_match.group(1))
        endpoint_y = my + dy
        if abs(endpoint_y - pin_y) <= abs(my - pin_y):
            direction = endpoint_y - my
        else:
            direction = my - endpoint_y
        if direction != 0:
            # EasyEDA Y+ is screen-down; positive direction = downward = Altium "down"
            return "down" if direction > 0 else "up"
    # No clear path direction  -  fall back to rotation field.
    r = int(rotation) % 360
    if r == 0:
        return "right"
    if r == 90:
        return "up"
    if r == 180:
        return "left"
    if r == 270:
        return "down"
    logger.warning("Non-orthogonal pin rotation %s and unparseable path %r", rotation, path_data[:80])
    nearest = round(r / 90) * 90 % 360
    _ORIENTATION_MAP: dict[int, Literal["left", "right", "up", "down"]] = {
        0: "right", 90: "up", 180: "left", 270: "down",
    }
    return _ORIENTATION_MAP[nearest]


def _parse_points_string(points_str: str) -> list[tuple[float, float]]:
    """Parse space-separated ``x1 y1 x2 y2 ...`` into coordinate tuples."""
    tokens = points_str.split()
    pts: list[tuple[float, float]] = []
    for i in range(0, len(tokens) - 1, 2):
        pts.append((_safe_float(tokens[i]), _safe_float(tokens[i + 1])))
    return pts


def _parse_svg_path_points(path_str: str) -> list[tuple[float, float]]:
    """Extract (x, y) coordinates from an SVG path that uses only M and L commands.

    Used for SOLIDREGION paths like ``M x1 y1 L x2 y2 L ... Z``.
    """
    pts: list[tuple[float, float]] = []
    # Find all number pairs after M or L commands
    for match in re.finditer(r"[MLml]\s*(-?[\d.]+)[\s,]+(-?[\d.]+)", path_str):
        pts.append((float(match.group(1)), float(match.group(2))))
    return pts


# ---------------------------------------------------------------------------
# Individual shape parsers  -  Symbol
# ---------------------------------------------------------------------------


def _parse_pin(
    raw: str,
    origin_x: float,
    origin_y: float,
) -> Pin | None:
    """Parse a P (pin) shape string into a Pin model.

    Pin format (fields separated by ^^):
      Part 0 (header):   P~show~elecType~pinNumber~x~y~rotation~id~locked
      Part 1 (position):  x~y
      Part 2 (path):      M ... h/v ...~color
      Part 3 (name):      visible~nameX~nameY~rotation~pinName~anchor~font~size~color
      Part 4 (number):    visible~numX~numY~rotation~pinNumber~anchor~font~size~color
      Part 5 (dot pos):   dotVisible~dotX~dotY
      Part 6 (decoration): clockVisible~M ...
    """
    parts = raw.split("^^")
    if len(parts) < 3:
        logger.warning("Pin shape has fewer than 3 ^^ sub-parts, skipping: %s", raw[:80])
        return None

    # --- Header (part 0) ---
    header_fields = parts[0].split("~")
    # header_fields[0] == "P"
    # header_fields[1] == "show" / visibility
    elec_type_raw = _safe_int(header_fields[2] if len(header_fields) > 2 else "0")
    pin_number = header_fields[3] if len(header_fields) > 3 else ""
    pin_x = _safe_float(header_fields[4] if len(header_fields) > 4 else "")
    pin_y = _safe_float(header_fields[5] if len(header_fields) > 5 else "")
    rotation = _safe_float(header_fields[6] if len(header_fields) > 6 else "0")

    # --- Path (part 2)  -  extract pin length ---
    path_fields = parts[2].split("~")
    path_data = path_fields[0] if path_fields else ""
    pin_length = _extract_pin_length(path_data)

    # --- Pin name (part 3, if present) ---
    pin_name = ""
    is_hidden = False
    show_name = True
    if len(parts) > 3:
        name_fields = parts[3].split("~")
        # name_fields[0] = name visibility flag (0=hidden, 1=visible).
        # This controls name *label* visibility, NOT pin visibility.
        # Pins themselves are never hidden in EasyEDA Standard format.
        if name_fields and name_fields[0]:
            show_name = name_fields[0] != "0"
        if len(name_fields) > 4:
            pin_name = name_fields[4]

    # --- Pin number (part 4, if present)  -  may override header ---
    show_number = True
    if len(parts) > 4:
        num_fields = parts[4].split("~")
        # num_fields[0] = number visibility flag (0=hidden, 1=visible).
        # Mirrors the name-visibility flag in part 3.
        if num_fields and num_fields[0]:
            show_number = num_fields[0] != "0"
        if len(num_fields) > 4 and num_fields[4]:
            pin_number = num_fields[4]

    # Normalize coordinates relative to origin
    adj_x = pin_x - origin_x
    adj_y = pin_y - origin_y

    _default_elec: _ElecType = "unspecified"
    electrical_type = _ELEC_TYPE_MAP.get(elec_type_raw, _default_elec)

    return Pin(
        number=str(pin_number),
        name=pin_name,
        x=adj_x,
        y=adj_y,
        length=pin_length,
        orientation=_path_to_orientation(path_data, rotation, pin_x, pin_y),
        electrical_type=electrical_type,
        is_hidden=is_hidden,
        show_name=show_name,
        show_number=show_number,
    )


def _parse_rectangle(
    fields: list[str],
    origin_x: float,
    origin_y: float,
) -> Rectangle:
    """Parse an R (rectangle) shape: R~x~y~rx~ry~width~height~color~lineWidth~style~fill~id~locked."""
    x = _safe_float(fields[1] if len(fields) > 1 else "")
    y = _safe_float(fields[2] if len(fields) > 2 else "")
    # fields[3], fields[4] are rx, ry (corner rounding)  -  not used in Altium
    width = _safe_float(fields[5] if len(fields) > 5 else "")
    height = _safe_float(fields[6] if len(fields) > 6 else "")
    line_width = _safe_float(fields[8] if len(fields) > 8 else "1") * 10  # EasyEDA uses px, store in units

    return Rectangle(
        x=x - origin_x,
        y=y - origin_y,
        width=width,
        height=height,
        line_width=line_width,
    )


def _parse_ellipse(
    fields: list[str],
    origin_x: float,
    origin_y: float,
) -> Circle | None:
    """Parse an E (ellipse) shape: E~cx~cy~rx~ry~color~lineWidth~style~fill~id~locked.

    Returns ``None`` for *filled* ellipses (non-empty, non-"none" fillColor).
    Filled ellipses in EasyEDA symbols are typically pin-1 indicator dots
    or other decorations; rendering them in DipTrace as outlined arcs (the
    only circle representation we have) clutters the body geometry.
    Outlined ellipses come through as a normal :class:`Circle`.

    If rx == ry we emit a Circle; otherwise we approximate as circle using
    average radius.
    """
    cx = _safe_float(fields[1] if len(fields) > 1 else "")
    cy = _safe_float(fields[2] if len(fields) > 2 else "")
    rx = _safe_float(fields[3] if len(fields) > 3 else "")
    ry = _safe_float(fields[4] if len(fields) > 4 else "")
    line_width = _safe_float(fields[6] if len(fields) > 6 else "1") * 10
    fill_raw = fields[8] if len(fields) > 8 else ""
    fill = fill_raw.strip().lower()
    if fill and fill != "none":
        logger.debug(
            "Skipping filled ellipse at (%s, %s)  -  treating as decorative marker",
            cx,
            cy,
        )
        return None

    if rx != ry:
        logger.warning("Ellipse with rx=%s ry=%s approximated as circle", rx, ry)
    radius = (rx + ry) / 2.0

    return Circle(
        cx=cx - origin_x,
        cy=cy - origin_y,
        radius=radius,
        line_width=line_width,
    )


def _parse_polyline(
    fields: list[str],
    origin_x: float,
    origin_y: float,
) -> Polyline:
    """Parse a PL (polyline) shape: PL~points~color~lineWidth~style~fill~id~locked."""
    points_str = fields[1] if len(fields) > 1 else ""
    line_width = _safe_float(fields[3] if len(fields) > 3 else "1") * 10
    raw_pts = _parse_points_string(points_str)
    adjusted = [(px - origin_x, py - origin_y) for px, py in raw_pts]

    return Polyline(points=adjusted, line_width=line_width)


def _parse_polygon_symbol(
    fields: list[str],
    origin_x: float,
    origin_y: float,
) -> Polyline:
    """Parse a PG (polygon) shape  -  same layout as PL. Stored as a closed Polyline."""
    return _parse_polyline(fields, origin_x, origin_y)


_SVG_PATH_TOKEN_RE = re.compile(
    r"([MmLlHhVvZzAaCcQqSsTt])|(-?\d*\.?\d+(?:[eE][-+]?\d+)?)"
)


def _parse_svg_path_subpaths(path_str: str) -> list[list[tuple[float, float]]] | None:
    """Parse an SVG path supporting M/L/H/V/Z (absolute + relative + implicit-L).

    Returns a list of subpaths (each a list of points). A `Z`/`z` close command
    appends the subpath start point to close the loop.

    Returns ``None`` if the path contains unsupported commands (A/C/Q/S/T)  -  the
    caller should skip the shape rather than emit partial geometry. A warning
    is logged with the offending command so we can collect frequencies of
    unsupported commands in the wild.
    """
    tokens: list[tuple[str | None, float | None]] = []
    for m in _SVG_PATH_TOKEN_RE.finditer(path_str):
        cmd, num = m.group(1), m.group(2)
        if cmd is not None:
            tokens.append((cmd, None))
        else:
            tokens.append((None, float(num)))

    subpaths: list[list[tuple[float, float]]] = []
    current: list[tuple[float, float]] = []
    sub_start: tuple[float, float] | None = None
    cur_x = cur_y = 0.0
    cmd: str | None = None
    i = 0

    def _need(n: int) -> list[float] | None:
        nums: list[float] = []
        j = i
        while len(nums) < n and j < len(tokens):
            c, v = tokens[j]
            if c is not None:
                return None
            nums.append(v)  # type: ignore[arg-type]
            j += 1
        return nums if len(nums) == n else None

    while i < len(tokens):
        tok_cmd, tok_num = tokens[i]
        if tok_cmd is not None:
            cmd = tok_cmd
            i += 1
            if cmd in ("Z", "z"):
                if current and sub_start is not None:
                    current.append(sub_start)
                if current:
                    subpaths.append(current)
                current = []
                sub_start = None
            continue

        if cmd is None:
            logger.warning("SVG path '%s' has numbers before any command", path_str[:80])
            return None

        if cmd in ("M", "m"):
            args = _need(2)
            if args is None:
                return None
            if cmd == "m" and current:
                cur_x += args[0]; cur_y += args[1]
            else:
                cur_x = args[0]; cur_y = args[1]
            if current:
                subpaths.append(current)
            current = [(cur_x, cur_y)]
            sub_start = (cur_x, cur_y)
            i += 2
            cmd = "L" if cmd == "M" else "l"  # implicit-L after M

        elif cmd in ("L", "l"):
            args = _need(2)
            if args is None:
                return None
            if cmd == "l":
                cur_x += args[0]; cur_y += args[1]
            else:
                cur_x = args[0]; cur_y = args[1]
            current.append((cur_x, cur_y))
            i += 2

        elif cmd in ("H", "h"):
            args = _need(1)
            if args is None:
                return None
            cur_x = cur_x + args[0] if cmd == "h" else args[0]
            current.append((cur_x, cur_y))
            i += 1

        elif cmd in ("V", "v"):
            args = _need(1)
            if args is None:
                return None
            cur_y = cur_y + args[0] if cmd == "v" else args[0]
            current.append((cur_x, cur_y))
            i += 1

        else:
            logger.warning(
                "SVG path command '%s' not yet supported, skipping shape: '%s'",
                cmd, path_str[:80],
            )
            return None

    if current:
        subpaths.append(current)
    return subpaths


def _parse_path_symbol(
    fields: list[str],
    origin_x: float,
    origin_y: float,
) -> list[Polyline]:
    """Parse a PT (path) shape: PT~pathData~color~lineWidth~style~fill~id~locked.

    Supports straight-line subset of SVG paths (M/L/H/V/Z, absolute and
    relative). Unsupported commands (arcs, Béziers) cause the shape to be
    skipped with a warning. Each subpath becomes one Polyline; a Z command
    closes the subpath by appending its start point.
    """
    path_data = fields[1] if len(fields) > 1 else ""
    line_width = _safe_float(fields[3] if len(fields) > 3 else "1") * 10

    subpaths = _parse_svg_path_subpaths(path_data)
    if subpaths is None:
        return []

    polylines: list[Polyline] = []
    for sp in subpaths:
        if len(sp) < 2:
            continue
        adjusted = [(px - origin_x, py - origin_y) for px, py in sp]
        polylines.append(Polyline(points=adjusted, line_width=line_width))
    return polylines


def _parse_arc_symbol(
    fields: list[str],
    origin_x: float,
    origin_y: float,
) -> Arc | Circle | None:
    """Parse an A (arc) shape containing SVG path data.

    Format: A~pathData~color~lineWidth~style~fill~id~locked
    pathData contains SVG ``M x y A rx ry xrot largeArc sweep ex ey``.

    Near-full-circle arcs (``large_arc=1`` with nearly-coincident endpoints)
    are returned as :class:`Circle` to avoid the degenerate SVG arc problem.
    """
    path_data = fields[1] if len(fields) > 1 else ""
    line_width = _safe_float(fields[3] if len(fields) > 3 else "1") * 10

    # Extract M and A from path
    m_match = re.search(r"M\s*(-?[\d.]+)[\s,]+(-?[\d.]+)", path_data)
    a_match = re.search(
        r"A\s*(-?[\d.]+)[\s,]+(-?[\d.]+)[\s,]+(-?[\d.]+)[\s,]+([01])[\s,]+([01])[\s,]+(-?[\d.]+)[\s,]+(-?[\d.]+)",
        path_data,
    )

    if not m_match or not a_match:
        logger.warning("Could not parse SVG arc from '%s'", path_data[:80])
        return None

    start_x = float(m_match.group(1)) - origin_x
    start_y = float(m_match.group(2)) - origin_y
    rx = float(a_match.group(1))
    large_arc = a_match.group(4) == "1"
    sweep = a_match.group(5) == "1"
    end_x = float(a_match.group(6)) - origin_x
    end_y = float(a_match.group(7)) - origin_y

    # Detect near-full-circle: large_arc=1 with nearly-coincident endpoints.
    if large_arc:
        gap = math.hypot(end_x - start_x, end_y - start_y)
        if rx > 0 and gap / rx < 0.05:
            cx, cy = _svg_arc_center(
                start_x, start_y, end_x, end_y, rx, rx, large_arc, sweep,
            )
            logger.debug(
                "Symbol arc with near-coincident endpoints (gap=%.4f, r=%.4f) -> Circle at (%.2f, %.2f)",
                gap, rx, cx, cy,
            )
            return Circle(cx=cx, cy=cy, radius=rx, line_width=line_width)

    return Arc(
        start_x=start_x,
        start_y=start_y,
        end_x=end_x,
        end_y=end_y,
        radius=rx,
        large_arc=large_arc,
        sweep=sweep,
        line_width=line_width,
    )


def _parse_text_symbol(
    fields: list[str],
    origin_x: float,
    origin_y: float,
) -> TextItem | None:
    """Parse a T (text) shape.

    Observed format: T~type~x~y~rotation~color~fontFamily~fontSize~fontWeight~fontStyle~text~textAnchor~id~locked
    Alternate format: T~L~x~y~rotation~color~fontFamily~fontSize~...~text~...~id~locked~pinpart

    The format varies; we extract what we can.
    """
    if len(fields) < 5:
        logger.warning("Text shape has too few fields, skipping: %s", "~".join(fields)[:80])
        return None

    # Fields vary. We look for the text content  -  it's typically at index 12
    # or we scan for a non-metadata field that looks like component text.
    #
    # Observed: T~L~400~290~0~#0000FF~Tahoma~11.5pt~0.1~~middle~comment~RP2040~1~middle~gge860~0~pinpart
    #   [0]=T, [1]=type, [2]=x, [3]=y, [4]=rotation, [5]=color, [6]=font, [7]=fontSize,
    #   [8]=fontWeight, [9]=fontStyle, [10]=textAnchor, [11]=comment/name, [12]=text,
    #   [13]=?, [14]=textAnchor2, [15]=id, [16]=locked, [17]=pinpart

    x = _safe_float(fields[2] if len(fields) > 2 else "")
    y = _safe_float(fields[3] if len(fields) > 3 else "")
    rotation = _safe_float(fields[4] if len(fields) > 4 else "0")

    # Font size: try to extract numeric from e.g. "11.5pt"
    font_size_raw = fields[7] if len(fields) > 7 else "10"
    font_size_num = _safe_float(re.sub(r"[a-zA-Z]+", "", font_size_raw), 10.0)
    # Convert pt to EasyEDA units (approximate: 1pt ~ 10 units at 10mil per unit)
    size = font_size_num * 10.0

    # Text content  -  the actual text is at index 12 for the observed format
    text = ""
    if len(fields) > 12:
        text = fields[12]
    elif len(fields) > 10:
        text = fields[10]

    if not text:
        logger.debug("Text shape has empty text, skipping")
        return None

    return TextItem(
        text=text,
        x=x - origin_x,
        y=y - origin_y,
        size=size,
        rotation=rotation,
    )


# ---------------------------------------------------------------------------
# Individual shape parsers  -  Footprint
# ---------------------------------------------------------------------------


def _parse_pad(
    fields: list[str],
    origin_x: float,
    origin_y: float,
) -> Pad | None:
    """Parse a PAD shape.

    PAD~shape~x~y~width~height~layer~net~number~holeDia~points~rotation~id~holeLength~holePoints~plated~locked
    Indices:  0    1     2 3  4      5     6    7    8       9      10      11   12    13          14      15    16
    """
    if len(fields) < 9:
        logger.warning("PAD shape has too few fields, skipping: %s", "~".join(fields)[:80])
        return None

    shape_raw = (fields[1] if len(fields) > 1 else "RECT").upper()
    x = _safe_float(fields[2] if len(fields) > 2 else "")
    y = _safe_float(fields[3] if len(fields) > 3 else "")
    width = _safe_float(fields[4] if len(fields) > 4 else "")
    height = _safe_float(fields[5] if len(fields) > 5 else "")
    layer_id = fields[6] if len(fields) > 6 else ""
    # fields[7] = net (unused)
    number = fields[8] if len(fields) > 8 else ""
    # EasyEDA holeDia field is a radius, not diameter  -  multiply by 2
    hole_dia = _safe_float(fields[9] if len(fields) > 9 else "0") * 2
    points_str = fields[10] if len(fields) > 10 else ""
    rotation = _safe_float(fields[11] if len(fields) > 11 else "0")
    # fields[12] = id
    # holeLength: slot/obround hole length (0 = round hole)
    # Unlike holeDia, holeLength is the actual length (not a radius)
    hole_length = _safe_float(fields[13] if len(fields) > 13 else "0")
    # fields[14] = holePoints
    plated_raw = fields[15] if len(fields) > 15 else "Y"

    # Map shape name
    shape_map = {
        "RECT": "rect",
        "OVAL": "oval",
        "ELLIPSE": "oval",
        "CIRCLE": "circle",
        "POLYGON": "polygon",
    }
    shape = shape_map.get(shape_raw, "rect")

    # Determine pad layer category
    lid = _safe_int(layer_id, 1)
    pad_layer = "tht" if hole_dia > 0 or lid in (11, 12) else "smd"

    plated = plated_raw.upper() != "N"

    # Parse polygon points if present and pad is polygon-shaped
    poly_pts: list[tuple[float, float]] | None = None
    if shape == "polygon" and points_str:
        raw_pts = _parse_points_string(points_str)
        poly_pts = [(px - origin_x, py - origin_y) for px, py in raw_pts]

    return Pad(
        number=str(number),
        x=x - origin_x,
        y=y - origin_y,
        width=width,
        height=height,
        shape=shape,  # type: ignore[arg-type]
        hole_diameter=hole_dia,
        hole_length=hole_length,
        rotation=rotation,
        layer=pad_layer,  # type: ignore[arg-type]
        plated=plated,
        polygon_points=poly_pts,
    )


def _parse_track(
    fields: list[str],
    origin_x: float,
    origin_y: float,
) -> list[FootprintLine]:
    """Parse a TRACK shape into one or more FootprintLine segments.

    TRACK~width~layer~net~points~id~locked
    """
    width = _safe_float(fields[1] if len(fields) > 1 else "")
    layer = _map_layer(fields[2] if len(fields) > 2 else "")
    # fields[3] = net
    points_str = fields[4] if len(fields) > 4 else ""
    raw_pts = _parse_points_string(points_str)

    if len(raw_pts) < 2:
        logger.warning("TRACK has fewer than 2 points, skipping")
        return []

    lines: list[FootprintLine] = []
    for i in range(len(raw_pts) - 1):
        p1 = raw_pts[i]
        p2 = raw_pts[i + 1]
        lines.append(
            FootprintLine(
                x1=p1[0] - origin_x,
                y1=p1[1] - origin_y,
                x2=p2[0] - origin_x,
                y2=p2[1] - origin_y,
                layer=layer,
                width=width,
            )
        )
    return lines


def _parse_fp_arc(
    fields: list[str],
    origin_x: float,
    origin_y: float,
) -> FootprintArc | FootprintCircle | None:
    """Parse an ARC shape: ARC~width~layer~net~pathData~helper~id~locked.

    EasyEDA encodes full circles as SVG arcs with nearly-coincident start/end
    points (differing by ~0.01-0.02 units).  When ``large_arc=1`` and the
    endpoint gap is less than 5% of the radius, we return a
    :class:`FootprintCircle` instead so downstream writers don't have to deal
    with the degenerate-arc edge case.
    """
    width = _safe_float(fields[1] if len(fields) > 1 else "")
    layer = _map_layer(fields[2] if len(fields) > 2 else "")
    path_data = fields[4] if len(fields) > 4 else ""

    m_match = re.search(r"M\s*(-?[\d.]+)[\s,]+(-?[\d.]+)", path_data)
    a_match = re.search(
        r"A\s*(-?[\d.]+)[\s,]+(-?[\d.]+)[\s,]+(-?[\d.]+)[\s,]+([01])[\s,]+([01])[\s,]+(-?[\d.]+)[\s,]+(-?[\d.]+)",
        path_data,
    )

    if not m_match or not a_match:
        logger.warning("Could not parse footprint arc path '%s'", path_data[:80])
        return None

    start_x = float(m_match.group(1)) - origin_x
    start_y = float(m_match.group(2)) - origin_y
    rx = float(a_match.group(1))
    large_arc = a_match.group(4) == "1"
    sweep = a_match.group(5) == "1"
    end_x = float(a_match.group(6)) - origin_x
    end_y = float(a_match.group(7)) - origin_y

    # Detect near-full-circle: large_arc=1 with nearly-coincident endpoints.
    # EasyEDA encodes circles this way since SVG arcs can't represent a true
    # full circle (coincident endpoints are degenerate).  Observed gaps are
    # 0.01-0.02 units on radii of ~1-100, giving gap/rx ratios of 0.0001-0.02.
    # The 5% threshold provides ~50x headroom over observed data.
    if large_arc:
        gap = math.hypot(end_x - start_x, end_y - start_y)
        if rx > 0 and gap / rx < 0.05:
            # Compute true arc center via SVG F.6.5  -  endpoints are on the
            # circumference, NOT at the center.
            cx, cy = _svg_arc_center(
                start_x, start_y, end_x, end_y, rx, rx, large_arc, sweep,
            )
            logger.debug(
                "ARC with near-coincident endpoints (gap=%.4f, r=%.4f) -> CIRCLE at (%.2f, %.2f)",
                gap, rx, cx, cy,
            )
            return FootprintCircle(cx=cx, cy=cy, radius=rx, layer=layer, line_width=width)

    return FootprintArc(
        start_x=start_x,
        start_y=start_y,
        end_x=end_x,
        end_y=end_y,
        radius=rx,
        large_arc=large_arc,
        sweep=sweep,
        layer=layer,
        line_width=width,
    )


def _parse_fp_circle(
    fields: list[str],
    origin_x: float,
    origin_y: float,
) -> FootprintCircle:
    """Parse a CIRCLE shape: CIRCLE~cx~cy~radius~width~layer~id~locked~net~..."""
    cx = _safe_float(fields[1] if len(fields) > 1 else "")
    cy = _safe_float(fields[2] if len(fields) > 2 else "")
    radius = _safe_float(fields[3] if len(fields) > 3 else "")
    width = _safe_float(fields[4] if len(fields) > 4 else "")
    layer = _map_layer(fields[5] if len(fields) > 5 else "")

    return FootprintCircle(
        cx=cx - origin_x,
        cy=cy - origin_y,
        radius=radius,
        layer=layer,
        line_width=width,
    )


def _parse_fp_rect(
    fields: list[str],
    origin_x: float,
    origin_y: float,
) -> list[FootprintLine]:
    """Parse a RECT shape into 4 FootprintLine segments.

    RECT~x~y~width~height~layer~id~locked

    The EasyEDA RECT carries the rectangle's *dimensions* (width/height) but no
    stroke width  -  EasyEDA draws the outline at the editor's standard silk line
    width. We must pass an explicit stroke width here; otherwise the resulting
    FootprintLine falls back to its model default of 10.0 EasyEDA units, which
    the .NET writer scales by 10 into a 100 mil silk line (confirmed on
    C2685127's body outline). Use 1.0 unit = 10 mil, matching typical silk and
    the TRACK-drawn outlines on other parts.
    """
    x = _safe_float(fields[1] if len(fields) > 1 else "")
    y = _safe_float(fields[2] if len(fields) > 2 else "")
    w = _safe_float(fields[3] if len(fields) > 3 else "")
    h = _safe_float(fields[4] if len(fields) > 4 else "")
    layer = _map_layer(fields[5] if len(fields) > 5 else "")

    _SILK_LINE_WIDTH = 1.0  # EasyEDA units -> 10 mil after the .NET *10 scale

    ax = x - origin_x
    ay = y - origin_y
    corners = [
        (ax, ay),
        (ax + w, ay),
        (ax + w, ay + h),
        (ax, ay + h),
    ]
    lines: list[FootprintLine] = []
    for i in range(4):
        p1 = corners[i]
        p2 = corners[(i + 1) % 4]
        lines.append(
            FootprintLine(
                x1=p1[0],
                y1=p1[1],
                x2=p2[0],
                y2=p2[1],
                layer=layer,
                width=_SILK_LINE_WIDTH,
            )
        )
    return lines


def _parse_fp_text(
    fields: list[str],
    origin_x: float,
    origin_y: float,
) -> FootprintText | None:
    """Parse a TEXT shape.

    Format: TEXT~type~x~y~strokeWidth~rotation~mirror~layer~net~fontSize~string~path~display~id~font~locked.
    `path` is the string already set in strokes, absolute coordinates; until
    10/8 it was read as the string and printed as silk text.
    """
    if len(fields) < 11:
        logger.warning("Footprint TEXT has too few fields, skipping: %s", "~".join(fields)[:80])
        return None

    x = _safe_float(fields[2])
    y = _safe_float(fields[3])
    stroke = _safe_float(fields[4])
    rotation = _safe_float(fields[5] or "0")
    layer = _map_layer(fields[7])
    font_size = _safe_float(fields[9] or "10")
    text = fields[10]
    display = fields[12] if len(fields) > 12 else ""

    if not text or display == "none":
        return None

    strokes = _parse_svg_path_subpaths(fields[11]) if len(fields) > 11 and fields[11].strip() else None
    path = [[(px - origin_x, py - origin_y) for px, py in sp] for sp in strokes if len(sp) >= 2] if strokes else None

    return FootprintText(
        text=text,
        x=x - origin_x,
        y=y - origin_y,
        layer=layer,
        size=font_size,
        rotation=rotation,
        path=path or None,
        stroke_width=stroke,
    )


def _parse_solid_region(
    fields: list[str],
    origin_x: float,
    origin_y: float,
) -> Polygon | None:
    """Parse a SOLIDREGION shape.

    SOLIDREGION~layer~net~points~type~id~locked
    points = SVG path like ``M x y L x y ... Z``
    type = ``solid`` | ``cutout`` | ``npth``
    """
    layer = _map_layer(fields[1] if len(fields) > 1 else "")
    # fields[2] = net
    path_str = fields[3] if len(fields) > 3 else ""
    raw_type = (fields[4] if len(fields) > 4 else "solid").strip().lower()
    region_type: Literal["solid", "cutout", "npth"]
    if raw_type in ("solid", "cutout", "npth"):
        region_type = raw_type  # type: ignore[assignment]
    else:
        logger.warning("Unknown SOLIDREGION type %r, defaulting to 'solid'", raw_type)
        region_type = "solid"

    raw_pts = _parse_svg_path_points(path_str)
    if len(raw_pts) < 3:
        logger.debug("SOLIDREGION with fewer than 3 points, skipping")
        return None

    adjusted = [(px - origin_x, py - origin_y) for px, py in raw_pts]

    return Polygon(points=adjusted, layer=layer, region_type=region_type)


def _parse_hole(
    fields: list[str],
    origin_x: float,
    origin_y: float,
) -> Pad:
    """Parse a HOLE shape as an NPTH pad: HOLE~x~y~diameter~id~locked.

    Like PAD holeDia, the HOLE diameter field is actually a radius  -  multiply by 2.
    """
    x = _safe_float(fields[1] if len(fields) > 1 else "")
    y = _safe_float(fields[2] if len(fields) > 2 else "")
    # EasyEDA HOLE "diameter" field is a radius, same as PAD holeDia
    diameter = _safe_float(fields[3] if len(fields) > 3 else "") * 2

    return Pad(
        number="",
        x=x - origin_x,
        y=y - origin_y,
        width=diameter,
        height=diameter,
        shape="circle",
        hole_diameter=diameter,
        rotation=0.0,
        layer="npth",
        plated=False,
    )


def _parse_svgnode(
    raw_json_str: str,
    origin_x: float,
    origin_y: float,
) -> Model3D | None:
    """Parse an SVGNODE JSON to extract 3D model reference.

    We only care about SVGNODE entries where ``c_etype == "outline3D"``
    on layer 19.

    ``origin_x`` / ``origin_y`` are the footprint's ``head.x`` / ``head.y``
    in EasyEDA units.  The SVGNODE contains a 2D outline polyline whose
    bounding-box center (relative to head, Y-inverted) gives the correct
    placement offset.  We prefer that over ``c_origin`` because c_origin
    uses a different coordinate frame on older editor versions.
    """
    try:
        node = json.loads(raw_json_str)
    except json.JSONDecodeError:
        logger.warning("SVGNODE contains invalid JSON: %s", raw_json_str[:80])
        return None

    attrs = node.get("attrs", {})
    if attrs.get("c_etype") != "outline3D":
        return None

    uuid = attrs.get("uuid", "")
    if not uuid:
        logger.debug("outline3D SVGNODE has no uuid")
        return None

    step_url = f"{_STEP_BASE_URL}/{uuid}"

    # Parse rotation if available (format: "x,y,z")
    rotation_dict = {"x": 0.0, "y": 0.0, "z": 0.0}
    rot_str = attrs.get("c_rotation", "")
    if rot_str:
        rot_parts = rot_str.split(",")
        if len(rot_parts) >= 3:
            rotation_dict = {
                "x": _safe_float(rot_parts[0]),
                "y": _safe_float(rot_parts[1]),
                "z": _safe_float(rot_parts[2]),
            }

    _MM_PER_UNIT = 0.254

    # Compute offset from the 2D outline polyline center.  The childNodes
    # contain polyline points in the same canvas coordinate system as
    # head.x/head.y, so we get an accurate offset even for parts authored
    # in older editor versions where c_origin is unreliable.
    offset_x_mm, offset_y_mm = _outline_centre_mm(node, origin_x, origin_y)

    # Vertical reference: EasyEDA stores attrs["z"] in the same 10-mil canvas
    # units as x/y (confirmed against EasyEDA's own 3D-model UI, which shows
    # Z = attrs["z"] * 0.254 mm  -  e.g. C2685127 z=-12.5984 -> -3.2mm). This is
    # NOT the board standoff: it is where the model's LOWEST point sits relative
    # to the board (negative => below the board, e.g. through-hole pin tips /
    # connector mounting pegs). The final Altium standoff also needs the STEP's
    # visible Z-min: DZ = z*0.254 - z_min. We only have the STEP in the pipeline,
    # so we emit z*0.254 here and the pipeline subtracts z_min (mirrors how the
    # x/y offset is corrected by the STEP visible-bbox centre). Flat SMD parts
    # have z=0 and z_min≈0, so DZ≈0.
    z_mm = _safe_float(attrs.get("z", "")) * _MM_PER_UNIT

    offset_dict = {"x": offset_x_mm, "y": offset_y_mm, "z": z_mm}

    # c_width / c_height are the body extents in the MODEL's frame, not the
    # placed footprint's: a c_rotation of 0,0,90 leaves them swapped relative
    # to the outline polyline on canvas (C21190: c_w/h 3.19x6.38, drawn
    # 6.38x3.19). Consumers must rotate them by rotation.z.
    width_mm: float | None = None
    height_mm: float | None = None
    cw = attrs.get("c_width", "")
    ch = attrs.get("c_height", "")
    if cw:
        width_mm = abs(_safe_float(cw)) * _MM_PER_UNIT
    if ch:
        height_mm = abs(_safe_float(ch)) * _MM_PER_UNIT

    return Model3D(
        step_url=step_url,
        rotation=rotation_dict,
        offset=offset_dict,
        bbox_center={"x": offset_x_mm, "y": offset_y_mm},
        width=width_mm,
        height=height_mm,
    )


def _outline_centre_mm(
    node: dict[str, Any],
    origin_x: float,
    origin_y: float,
) -> tuple[float, float]:
    """Compute the 2D outline polyline bbox centre in mm, relative to head.

    Falls back to c_origin if no polyline childNodes are present.
    """
    _MM_PER_UNIT = 0.254
    xs: list[float] = []
    ys: list[float] = []

    for child in node.get("childNodes", []):
        pts = child.get("attrs", {}).get("points", "").split()
        for i in range(0, len(pts) - 1, 2):
            xs.append((_safe_float(pts[i]) - origin_x) * _MM_PER_UNIT)
            ys.append(-(_safe_float(pts[i + 1]) - origin_y) * _MM_PER_UNIT)

    if xs:
        return ((min(xs) + max(xs)) / 2.0, (min(ys) + max(ys)) / 2.0)

    # Fallback: use c_origin (works for most parts on editor ≥6.5).
    # Some parts ship a malformed c_origin in a different/unscaled frame
    # (e.g. C8205's resolves to ~900 mm off head while the outline centre is
    # correct), so reject any c_origin that lands further than a real footprint
    # could plausibly extend and default to (0, 0). This guard is load-bearing,
    # not cosmetic  -  relaxing it regresses malformed-c_origin parts.
    _MAX_PLAUSIBLE_C_ORIGIN_MM = 50.0
    attrs = node.get("attrs", {})
    co_str = attrs.get("c_origin", "")
    if co_str:
        co_parts = co_str.split(",")
        if len(co_parts) >= 2:
            cox = _safe_float(co_parts[0])
            coy = _safe_float(co_parts[1])
            ox = (cox - origin_x) * _MM_PER_UNIT
            oy = -(coy - origin_y) * _MM_PER_UNIT
            if (
                abs(ox) <= _MAX_PLAUSIBLE_C_ORIGIN_MM
                and abs(oy) <= _MAX_PLAUSIBLE_C_ORIGIN_MM
            ):
                return (ox, oy)
            logger.warning(
                "SVGNODE c_origin %s vs head (%s, %s) yields implausible "
                "offset (%.2f, %.2f) mm  -  defaulting to (0, 0)",
                co_str, origin_x, origin_y, ox, oy,
            )

    return (0.0, 0.0)


# ---------------------------------------------------------------------------
# Mid-level: parse all shapes for a symbol or footprint
# ---------------------------------------------------------------------------


def _merge_subpart_symbols(subparts: list[dict]) -> tuple[Symbol, int]:
    """Parse multi-subpart components into a multi-part Symbol.

    Each EasyEDA subpart becomes an Altium part (OwnerPartId = 1-based index).
    Pins appearing in multiple subparts use last-subpart-wins: EasyEDA puts
    the power/shared unit last, so duplicated power pins land in the
    dedicated power part.

    Returns (symbol, part_count).
    """
    part_count = 0
    pin_to_subpart: dict[str, int] = {}
    parsed_parts: list[tuple[int, Symbol]] = []

    for sp in subparts:
        sp_data = _ensure_dict(sp.get("dataStr", {}))
        sp_shapes = sp_data.get("shape", [])
        if not sp_shapes:
            continue
        part_count += 1
        part_id = part_count

        sp_head = sp_data.get("head", {})
        sp_ox = _safe_float(sp_head.get("x"))
        sp_oy = _safe_float(sp_head.get("y"))

        part = _parse_symbol_shapes(sp_shapes, sp_ox, sp_oy)
        parsed_parts.append((part_id, part))

        for pin in part.pins:
            pin_to_subpart[pin.number] = part_id

    merged = Symbol(pins=[], rectangles=[], lines=[], arcs=[], circles=[], polylines=[], text=[])

    for part_id, part in parsed_parts:
        for pin in part.pins:
            if pin_to_subpart[pin.number] == part_id:
                pin.owner_part_id = part_id
                merged.pins.append(pin)
            else:
                logger.debug(
                    "Pin %s in subpart %d superseded by subpart %d",
                    pin.number, part_id, pin_to_subpart[pin.number],
                )
        for r in part.rectangles:
            r.owner_part_id = part_id
        for ln in part.lines:
            ln.owner_part_id = part_id
        for a in part.arcs:
            a.owner_part_id = part_id
        for c in part.circles:
            c.owner_part_id = part_id
        for pl in part.polylines:
            pl.owner_part_id = part_id
        for t in part.text:
            t.owner_part_id = part_id
        merged.rectangles.extend(part.rectangles)
        merged.lines.extend(part.lines)
        merged.arcs.extend(part.arcs)
        merged.circles.extend(part.circles)
        merged.polylines.extend(part.polylines)
        merged.text.extend(part.text)

    if not merged.pins and not merged.rectangles and not merged.polylines:
        raise ParseError("Component subparts contain no parseable symbol shapes")

    logger.info(
        "Parsed %d subparts as multi-part symbol (%d pins, %d parts)",
        len(subparts), len(merged.pins), part_count,
    )
    return merged, part_count


def _parse_symbol_shapes(
    shapes: list[str],
    origin_x: float,
    origin_y: float,
) -> Symbol:
    """Parse all symbol shape strings into a Symbol model."""
    pins: list[Pin] = []
    rectangles: list[Rectangle] = []
    lines: list[Line] = []
    arcs: list[Arc] = []
    circles: list[Circle] = []
    polylines: list[Polyline] = []
    text_items: list[TextItem] = []

    for raw_shape in _iter_shapes(shapes):
        fields = raw_shape.split("~")
        shape_type = fields[0] if fields else ""

        try:
            if shape_type == "P":
                pin = _parse_pin(raw_shape, origin_x, origin_y)
                if pin is not None:
                    pins.append(pin)

            elif shape_type == "R":
                rectangles.append(_parse_rectangle(fields, origin_x, origin_y))

            elif shape_type == "E":
                ellipse = _parse_ellipse(fields, origin_x, origin_y)
                if ellipse is not None:
                    circles.append(ellipse)

            elif shape_type == "PL":
                polylines.append(_parse_polyline(fields, origin_x, origin_y))

            elif shape_type == "PG":
                polylines.append(_parse_polygon_symbol(fields, origin_x, origin_y))

            elif shape_type == "A":
                arc_or_circle = _parse_arc_symbol(fields, origin_x, origin_y)
                if isinstance(arc_or_circle, Circle):
                    circles.append(arc_or_circle)
                elif arc_or_circle is not None:
                    arcs.append(arc_or_circle)

            elif shape_type == "PT":
                polylines.extend(_parse_path_symbol(fields, origin_x, origin_y))

            elif shape_type == "T":
                item = _parse_text_symbol(fields, origin_x, origin_y)
                if item is not None:
                    text_items.append(item)

            else:
                logger.debug("Unknown symbol shape type '%s', skipping", shape_type)

        except Exception:
            logger.warning("Failed to parse symbol shape '%s'", raw_shape[:80], exc_info=True)

    return Symbol(
        pins=pins,
        rectangles=rectangles,
        lines=lines,
        arcs=arcs,
        circles=circles,
        polylines=polylines,
        text=text_items,
    )


def _parse_footprint_shapes(
    shapes: list[str],
    origin_x: float,
    origin_y: float,
) -> tuple[Footprint, Model3D | None]:
    """Parse all footprint shape strings into a Footprint model and optional 3D model."""
    pads: list[Pad] = []
    fp_lines: list[FootprintLine] = []
    fp_arcs: list[FootprintArc] = []
    fp_circles: list[FootprintCircle] = []
    polygons: list[Polygon] = []
    fp_texts: list[FootprintText] = []
    model_3d: Model3D | None = None

    for raw_shape in _iter_shapes(shapes):
        fields = raw_shape.split("~")
        shape_type = fields[0] if fields else ""

        try:
            if shape_type == "PAD":
                pad = _parse_pad(fields, origin_x, origin_y)
                if pad is not None:
                    pads.append(pad)

            elif shape_type == "TRACK":
                fp_lines.extend(_parse_track(fields, origin_x, origin_y))

            elif shape_type == "ARC":
                arc_or_circle = _parse_fp_arc(fields, origin_x, origin_y)
                if isinstance(arc_or_circle, FootprintCircle):
                    fp_circles.append(arc_or_circle)
                elif arc_or_circle is not None:
                    fp_arcs.append(arc_or_circle)

            elif shape_type == "CIRCLE":
                fp_circles.append(_parse_fp_circle(fields, origin_x, origin_y))

            elif shape_type == "RECT":
                fp_lines.extend(_parse_fp_rect(fields, origin_x, origin_y))

            elif shape_type == "TEXT":
                item = _parse_fp_text(fields, origin_x, origin_y)
                if item is not None:
                    fp_texts.append(item)

            elif shape_type == "SVGNODE":
                # The JSON payload is everything after "SVGNODE~"
                json_str = raw_shape[len("SVGNODE~"):]
                m = _parse_svgnode(json_str, origin_x, origin_y)
                if m is not None:
                    model_3d = m

            elif shape_type == "SOLIDREGION":
                poly = _parse_solid_region(fields, origin_x, origin_y)
                if poly is not None:
                    polygons.append(poly)

            elif shape_type == "HOLE":
                pads.append(_parse_hole(fields, origin_x, origin_y))

            elif shape_type == "VIA":
                # VIA~x~y~diameter~net~holeDia~id~locked  -  rare in library footprints
                logger.debug("VIA shape encountered in footprint, skipping (not needed for library)")

            else:
                logger.debug("Unknown footprint shape type '%s', skipping", shape_type)

        except Exception:
            logger.warning("Failed to parse footprint shape '%s'", raw_shape[:80], exc_info=True)

    # Build footprint with empty name  -  caller fills it in
    footprint = Footprint(
        name="",
        pads=pads,
        lines=fp_lines,
        arcs=fp_arcs,
        circles=fp_circles,
        polygons=polygons,
        text=fp_texts,
    )

    return footprint, model_3d


def _iter_shapes(shapes: list[str]) -> list[str]:
    """Expand shape list, splitting on ``@$`` delimiters within entries."""
    result: list[str] = []
    for entry in shapes:
        if "@$" in entry:
            result.extend(entry.split("@$"))
        else:
            result.append(entry)
    return result


# ---------------------------------------------------------------------------
# Top-level entry point
# ---------------------------------------------------------------------------


def parse_component(raw_response: dict[str, Any]) -> ComponentData:
    """Parse a raw EasyEDA API response into structured ``ComponentData``.

    Parameters
    ----------
    raw_response:
        The full JSON response from the EasyEDA component API.
        Expected keys: ``success``, ``code``, ``result``.

    Returns
    -------
    ComponentData
        Structured, origin-normalised component data ready for
        serialization to intermediate JSON.

    Raises
    ------
    ParseError
        If the response is missing critical data (no shapes, no footprint, etc.).
    """
    # --- Validate top-level response ---
    if not raw_response.get("success"):
        code = raw_response.get("code", "unknown")
        raise ParseError(f"EasyEDA API returned unsuccessful response (code={code})")

    result = raw_response.get("result")
    if not isinstance(result, dict):
        raise ParseError("Response 'result' is missing or not a dict")

    # --- Extract title / description ---
    title = result.get("title", "")
    description = result.get("description") or title

    # --- Extract top-level category from EasyEDA tags ---
    # JLC's own taxonomy (e.g. "Schottky Barrier Diodes (SBD)", "Resistors").
    # The pipeline may overwrite this if pcbparts provides a richer category,
    # but EasyEDA's tag is the canonical source per project rules.
    tags = result.get("tags") or []
    category = tags[0].strip() if (isinstance(tags, list) and tags and isinstance(tags[0], str)) else ""

    # --- Parse dataStr (symbol) ---
    data_str = _ensure_dict(result.get("dataStr", {}))
    head = data_str.get("head", {})
    symbol_shapes = data_str.get("shape", [])

    part_count = 1
    if not symbol_shapes:
        subparts = result.get("subparts")
        if isinstance(subparts, list) and subparts:
            symbol, part_count = _merge_subpart_symbols(subparts)
        else:
            raise ParseError("Component has no symbol shapes in dataStr")
    else:
        sym_origin_x = _safe_float(head.get("x"))
        sym_origin_y = _safe_float(head.get("y"))
        symbol = _parse_symbol_shapes(symbol_shapes, sym_origin_x, sym_origin_y)

    if not symbol.pins:
        logger.warning("Parsed symbol has zero pins  -  component may be incomplete")

    # --- Extract parametric data ---
    c_para = head.get("c_para", {})
    manufacturer = c_para.get("Manufacturer", "")
    # Strip non-ASCII (CJK etc.) from MPN  -  the SchLib and IntLib encode names
    # as Windows-1252 / ASCII, so unmapped chars become literal '?' in Altium.
    mpn = (extract_mpn(result) or "").encode("ascii", errors="ignore").decode("ascii").strip()
    package = c_para.get("package", "")
    supplier_part = c_para.get("Supplier Part", "")
    jlcpcb_class = c_para.get("JLCPCB Part Class", "")
    ref_des_raw = c_para.get("pre", "U?")
    ref_des = ref_des_raw.rstrip("?").strip() or "U"
    component_type = _ref_des_to_component_type(ref_des)
    value = c_para.get("Value", "")
    is_basic = jlcpcb_class.lower() == "basic part"

    # --- Override pin electrical types for passive components ---
    # EasyEDA's elecType is unreliable for passives (e.g. resistor pins
    # marked as "input").  The refdes prefix is the trustworthy signal.
    if component_type in _PASSIVE_COMPONENT_TYPES:
        for pin in symbol.pins:
            if pin.electrical_type != "passive":
                logger.debug(
                    "Overriding pin %s electrical_type %r -> 'passive' "
                    "(component_type=%s)",
                    pin.number, pin.electrical_type, component_type,
                )
                pin.electrical_type = "passive"

    # --- Parse packageDetail (footprint) ---
    pkg_detail = result.get("packageDetail")
    if not isinstance(pkg_detail, dict):
        raise ParseError("Response has no 'packageDetail' for footprint data")

    pkg_data_str = _ensure_dict(pkg_detail.get("dataStr", {}))
    fp_head = pkg_data_str.get("head", {})
    fp_shapes = pkg_data_str.get("shape", [])
    fp_name = fp_head.get("c_para", {}).get("package", "") or pkg_detail.get("title", package)

    if not fp_shapes:
        raise ParseError("Component has no footprint shapes in packageDetail.dataStr")

    fp_origin_x = _safe_float(fp_head.get("x"))
    fp_origin_y = _safe_float(fp_head.get("y"))

    footprint, model_3d = _parse_footprint_shapes(fp_shapes, fp_origin_x, fp_origin_y)
    footprint.name = fp_name

    if not footprint.pads:
        logger.warning("Parsed footprint '%s' has zero pads", fp_name)

    # --- Check for duplicate pad numbers (thermal pads) ---
    pad_numbers = [p.number for p in footprint.pads if p.number]
    unique_numbers = set(pad_numbers)
    if len(pad_numbers) != len(unique_numbers):
        dups = {n for n in pad_numbers if pad_numbers.count(n) > 1}
        logger.info(
            "Footprint '%s' has duplicate pad numbers (thermal/exposed pads): %s",
            fp_name,
            ", ".join(sorted(dups)),
        )

    # --- Assemble component ---
    return ComponentData(
        lcsc_id=supplier_part,
        manufacturer=manufacturer,
        mpn=mpn,
        description=description,
        jlcpcb_part_number=supplier_part,
        jlcpcb_basic_part=is_basic,
        package=package,
        ref_des=ref_des,
        component_type=component_type,
        category=category,
        value=value,
        part_count=part_count,
        symbol=symbol,
        footprint=footprint,
        model_3d=model_3d,
    )
