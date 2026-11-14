"""Shared utilities: coordinate math, logging helpers, constants."""

from __future__ import annotations

import math
import re
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .models import Model3D


def step_visible_extents(
    step_text: str,
) -> tuple[float, float, float, float, float, float] | None:
    """Bounding box of a STEP file's visible shell geometry, in mm.

    Filters to CARTESIAN_POINTs referenced by VERTEX_POINT entities, which
    are the endpoints of visible edges.  This excludes B-spline control
    points, axis placements, and other construction geometry that can skew
    a naive all-points bounding box.

    Returns ``(min_x, max_x, min_y, max_y, min_z, max_z)`` or ``None`` if no
    vertex points are found.
    """
    # Pass 1: index every entity definition  #N = BODY ;
    entity_body: dict[int, str] = {}
    for m in re.finditer(r"#(\d+)\s*=\s*(\S.*?);", step_text, re.DOTALL):
        entity_body[int(m.group(1))] = m.group(2)

    # Pass 2: collect CARTESIAN_POINT ids referenced by VERTEX_POINTs
    vertex_cp_ids: set[int] = set()
    for eid, body in entity_body.items():
        if body.startswith("VERTEX_POINT"):
            for ref in re.findall(r"#(\d+)", body):
                vertex_cp_ids.add(int(ref))

    # Pass 3: read coordinates from those points (3D points only)
    cp_re = re.compile(
        r"CARTESIAN_POINT\s*\(\s*'[^']*'\s*,\s*\("
        r"\s*(-?[\d.eE+\-]+)\s*,\s*(-?[\d.eE+\-]+)\s*,\s*(-?[\d.eE+\-]+)"
    )
    min_x = min_y = min_z = float("inf")
    max_x = max_y = max_z = float("-inf")
    count = 0

    for eid in vertex_cp_ids:
        body = entity_body.get(eid, "")
        m = cp_re.match(body)
        if m:
            x, y, z = float(m.group(1)), float(m.group(2)), float(m.group(3))
            min_x, max_x = min(min_x, x), max(max_x, x)
            min_y, max_y = min(min_y, y), max(max_y, y)
            min_z, max_z = min(min_z, z), max(max_z, z)
            count += 1

    if count == 0:
        return None
    return (min_x, max_x, min_y, max_y, min_z, max_z)


def step_visible_bbox_center(step_text: str) -> tuple[float, float] | None:
    """XY bbox center of a STEP file's visible shell geometry, in mm.

    Returns ``(center_x_mm, center_y_mm)`` or ``None`` if no vertex points
    are found.  See :func:`step_visible_extents`.
    """
    ext = step_visible_extents(step_text)
    if ext is None:
        return None
    min_x, max_x, min_y, max_y, _, _ = ext
    return ((min_x + max_x) / 2.0, (min_y + max_y) / 2.0)


def step_visible_z_min(step_text: str) -> float | None:
    """Lowest Z of a STEP file's visible shell geometry, in mm.

    This is the reference point for EasyEDA's ``z`` attribute: when the part
    is correctly seated, this lowest point sits at ``z * 0.254`` mm relative
    to the board (negative ``z`` => below the board, e.g. through-hole pin
    tips or connector mounting pegs).  The board-standoff is therefore
    ``DZ = z * 0.254 - z_min``.  Returns ``None`` if no vertex points exist.
    """
    ext = step_visible_extents(step_text)
    return None if ext is None else ext[4]


_DECLARED_SIZE_TOLERANCE_MM = 0.10
"""Max disagreement (mm, over W,H) between the STEP's vertex-filtered bbox
size and EasyEDA's declared c_width x c_height before the computed XY anchor
is untrusted. Calibrated against all 56 filed parts (8/31): 53 known-good
anchors cluster under 0.04 mm; the three wrong-or-unverified ones
(MT-0-102-A101-M200-RS's spline-modeled lever, INA180A1IDBVR,
LP5907MFX-3.3_NOPB) sit at 0.16-0.18 mm. A clean 4x gap, no overlap.
Re-derive if the filed library's population changes meaningfully."""

def declared_size_error_mm(width_mm, height_mm, declared_w, declared_h):
    """Compare a computed bbox size against EasyEDA's declared model box.

    declared_w/h (Model3D.width/height) are in the model's OWN frame,
    before rotation.z -- a 90/270-degree part has them swapped relative to
    the placed bbox, so this returns the smaller of the straight and
    swapped comparisons. None when EasyEDA declared no size.
    """
    if declared_w is None or declared_h is None:
        return None
    straight = math.hypot(width_mm - declared_w, height_mm - declared_h)
    swapped = math.hypot(width_mm - declared_h, height_mm - declared_w)
    return min(straight, swapped)


def seat_model_3d(model_3d: Model3D, step_text: str) -> bool:
    """Seat a 3D model on the board using the STEP's own visible geometry.

    EasyEDA anchors a model's visible CENTRE in X/Y (at ``c_origin``, which
    the parser has already written into ``offset["x"/"y"]`` in mm) and its
    LOWEST point in Z (``z * 0.254``, already in ``offset["z"]``).  But the
    target EDA's offset positions the STEP file's ORIGIN, not its centre /
    lowest point, so we shift the origin by the STEP's own visible extents:

    ::

        offset.xy -= R_z * visible_centre   (visible centre lands on c_origin)
        offset.z  -= visible_z_min          (lowest point lands on z * 0.254)

    "visible" means vertex-referenced points only — :func:`step_visible_extents`
    filters out construction / B-spline control geometry that would skew a
    naive bounding box.  This mirrors the proven Altium seating exactly so
    Altium and DipTrace place STEP models identically.

    The ``rot_z`` term is load-bearing for rotated-and-off-centre parts
    (e.g. USB-C with ``c_rotation`` 0,0,180); it is rot_z-ONLY and valid
    while rot_x == rot_y == 0.  A future out-of-plane tilt would need the
    full rotation here AND in each writer's model-rotation fields.

    Mutates ``model_3d.offset`` in place.  Returns ``True`` when seated from
    real geometry; ``False`` for a degenerate STEP with no vertex geometry,
    in which case ``offset["z"]`` is forced to 0 (no standoff is better than
    driving the model below the board) and X/Y are left uncorrected — the
    caller should surface this.
    """
    ext = step_visible_extents(step_text)
    if ext is None:
        model_3d.offset["z"] = 0.0
        model_3d.seated = False
        return False
    min_x, max_x, min_y, max_y, min_z, _ = ext
    vx, vy = (min_x + max_x) / 2.0, (min_y + max_y) / 2.0
    width_mm, height_mm = max_x - min_x, max_y - min_y
    rot_z = math.radians(model_3d.rotation.get("z", 0.0))
    cos_z, sin_z = math.cos(rot_z), math.sin(rot_z)
    model_3d.offset["x"] -= vx * cos_z - vy * sin_z
    model_3d.offset["y"] -= vx * sin_z + vy * cos_z
    model_3d.offset["z"] -= min_z
    model_3d.seated = True

    # Flag-only sanity gates: the numbers above stand either way, seat_note
    # says a human verifies pin/pad alignment before fab.
    flags = []
    size_err = declared_size_error_mm(width_mm, height_mm, model_3d.width, model_3d.height)
    if size_err is not None and size_err > _DECLARED_SIZE_TOLERANCE_MM:
        flags.append(
            f"vertex-filtered bbox {width_mm:.3f}x{height_mm:.3f} mm disagrees with "
            f"EasyEDA's declared {model_3d.width:.3f}x{model_3d.height:.3f} mm by "
            f"{size_err:.3f} mm (tolerance {_DECLARED_SIZE_TOLERANCE_MM})")
    if flags:
        model_3d.seat_note = "AUTO-FLAG: " + "; ".join(flags) + ". Offset is the best automatic guess."
    return True


def safe_filename(name: str) -> str:
    """Sanitize a string for use as a filename/directory name.

    Strips to printable ASCII, replaces path separators and other
    filesystem-hostile characters with underscores, and collapses runs
    of underscores.  Falls back to "unnamed" if nothing survives.
    """
    # Keep only printable ASCII (0x20–0x7E)
    ascii_only = name.encode("ascii", errors="ignore").decode("ascii")
    # Replace characters that are problematic on any OS
    cleaned = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", ascii_only)
    # Collapse repeated underscores and strip leading/trailing
    cleaned = re.sub(r"_+", "_", cleaned).strip("_. ")
    return cleaned or "unnamed"
