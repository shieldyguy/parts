"""lcsc-part ID [-o DIR] [--no-3d] [--no-cache] [--no-enrich] — file one LCSC part as part.json and its STEP, no EDA involved

    lcsc-part C7427                 ./NE556DR/part.json and ./NE556DR/NE556DR.step
    lcsc-part C7427 -o /tmp/x       under /tmp/x instead
    lcsc-part C7427 --no-3d         skip the STEP; part.json then says seated=false

part.json is easyeda_parser.models.ComponentData after
easyeda_parser.pipeline.file_part: fetched, parsed, enriched from
pcbparts.dev, its STEP downloaded and seated. The `parts` tool files
parts with this; lcsc2diptrace --from-json and lcsc2altium --from-json
write EDA libraries from the result. Every guess taken is printed.
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

from easyeda_parser.exceptions import EasyEdaError
from easyeda_parser.pipeline import file_part


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="lcsc-part", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("lcsc_id", help="an LCSC id, e.g. C7427")
    ap.add_argument("-o", "--output-dir", type=Path, default=Path("."), help="where the <MPN>/ folder goes (default: here)")
    ap.add_argument("--no-3d", action="store_true", help="skip the STEP download")
    ap.add_argument("--no-cache", action="store_true", help="bypass the response cache")
    ap.add_argument("--no-enrich", action="store_true", help="skip pcbparts.dev metadata")
    a = ap.parse_args(argv)
    try:
        filed = file_part(a.lcsc_id, no_3d=a.no_3d, no_cache=a.no_cache, enrich=not a.no_enrich)
    except EasyEdaError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    part_dir = a.output_dir / filed.safe_name
    part_dir.mkdir(parents=True, exist_ok=True)
    model = filed.component.model_3d
    if model is not None and model.step_file_path and Path(model.step_file_path).exists():
        dst = part_dir / f"{filed.safe_name}.step"
        shutil.copy2(model.step_file_path, dst)
        model.step_file_path = str(dst)
    out = part_dir / "part.json"
    out.write_text(filed.component.model_dump_json(indent=1), encoding="utf-8")
    for n in filed.notes:
        print("  " + n)
    if model is not None and model.seat_note:
        print("  " + model.seat_note)
    print(out)
    if model is not None and model.step_file_path:
        print(model.step_file_path + ("" if model.seated else "  (not seated)"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
