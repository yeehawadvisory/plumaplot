"""Build the interactive wheel's catalog from the Python package and wheel.csv."""
import csv
import json
from pathlib import Path
import sys

DOCS = Path(__file__).resolve().parent
sys.path.insert(0, str(DOCS.parent))
import plumaplot as pp


def catalog():
    records = {row["id"]: row for row in pp.catalog()}
    aliases = json.loads((DOCS.parent / "plumaplot/names.json").read_text(encoding="utf-8"))
    terms = {r["id"]: r.get("search_terms", []) for r in aliases.values()}
    with (DOCS / "wheel.csv").open(encoding="utf-8", newline="") as stream:
        for pos, spoke in enumerate(csv.DictReader(stream), 1):
            code = spoke["id"]
            row = records.pop(code)
            colors = pp.palette(code)
            rim = int(spoke["rim_band"]) - 1
            if (pos != int(spoke["position"]) or row["english"] != spoke["english"]
                    or not 0 <= rim < 7 or colors[rim] != spoke["rim_hex"]):
                raise ValueError(f"Rebuild wheel.csv before exporting {code}")
            yield dict(id=code, names=row["names"], species=row["species"], key=row["key"],
                       family=row["family"], native_range=row["native_range"],
                       search_terms=terms[code], colors=colors, rim=rim)
    if records:
        raise ValueError(f"Missing spokes for {sorted(records)}")


if __name__ == "__main__":
    rows = [json.dumps(row, ensure_ascii=False, separators=(",", ":")) for row in catalog()]
    with (DOCS / "palettes.json").open("w", newline="\n", encoding="utf-8") as output:
        output.write("[\n" + ",\n".join(rows) + "\n]\n")
