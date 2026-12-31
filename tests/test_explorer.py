"""Keep the GitHub Pages wheel in sync with the Python package."""
import csv
from hashlib import sha256
import json
from pathlib import Path
import unicodedata
import unittest

import plumaplot as pp


DOCS = Path(__file__).resolve().parents[1] / "docs"


class PaletteNames(unittest.TestCase):
    def test_spanish_titles_without_accents(self):
        for bird in pp.catalog():
            title = unicodedata.normalize("NFD", bird["name"])
            plain = "".join(c for c in title if not unicodedata.combining(c))
            with self.subTest(name=plain):
                self.assertEqual(pp.palette(plain), pp.palette(bird["id"]))
                self.assertEqual([r["id"] for r in pp.search(plain)], [bird["id"]])


@unittest.skipUnless((DOCS / "index.html").is_file(), "The website is only in the Git checkout")
class Explorer(unittest.TestCase):
    def test_wheel_images_match_the_explorer_revision(self):
        inputs = {"index.html", "explorer.js", "explorer.css", "feather.svg", "habitats.svg",
                  "palettes.json", "export-wheel.cjs", "wheel.png", "wheel-dark.png"}
        lines = (DOCS / "wheel.sha256").read_text(encoding="utf-8").splitlines()
        recorded = {name: digest for digest, name in (line.split() for line in lines)}
        self.assertEqual(set(recorded), inputs)
        for name in sorted(inputs):
            with self.subTest(file=name):
                data = (DOCS / name).read_bytes()
                if not name.endswith(".png"):
                    data = data.replace(b"\r\n", b"\n")
                self.assertEqual(sha256(data).hexdigest(), recorded[name],
                                 "Rebuild the wheel images with node docs/export-wheel.cjs")

    def test_spokes_match_the_catalog(self):
        rows = json.loads((DOCS / "palettes.json").read_bytes())
        aliases = json.loads((Path(pp.__file__).parent / "names.json").read_bytes())
        terms = {r["id"]: r.get("search_terms", []) for r in aliases.values()}
        with (DOCS / "wheel.csv").open(encoding="utf-8", newline="") as stream:
            spokes = list(csv.DictReader(stream))
        self.assertEqual(len(spokes), len(rows))
        self.assertCountEqual([b["id"] for b in pp.catalog()], [r["id"] for r in rows])
        for pos, (row, spoke) in enumerate(zip(rows, spokes), 1):
            code = row["id"]
            with self.subTest(bird=code):
                bird = pp.info(code)
                self.assertEqual(int(spoke["position"]), pos)
                self.assertEqual(code, spoke["id"])
                self.assertEqual(row["names"][1], spoke["english"])
                for field in ("names", "species", "key", "family", "native_range"):
                    self.assertEqual(row[field], bird[field])
                self.assertEqual(row["search_terms"], terms[code])
                self.assertEqual(row["colors"], list(pp.palette(code)))
                self.assertEqual(row["rim"], int(spoke["rim_band"]) - 1)
                self.assertEqual(row["colors"][row["rim"]], spoke["rim_hex"])
