"""Verify palette data, names and Matplotlib behavior."""
import hashlib
import json
from pathlib import Path
import re
import unittest

import plumaplot as pp

PACKAGE = Path(pp.__file__).parent
ROWS = json.loads((PACKAGE / 'colors.json').read_bytes())
NAMES = json.loads((PACKAGE / 'names.json').read_bytes())


def lightness(code):
    def linear(x):
        x /= 255
        return x/12.92 if x <= 0.04045 else ((x+0.055)/1.055)**2.4
    return sum(a * linear(x) for a,x in zip((.2126,.7152,.0722), bytes.fromhex(code[1:])))


class Catalog(unittest.TestCase):
    def test_integrity(self):
        package = Path(pp.__file__).parent
        meta = json.loads((package / "catalog.json").read_bytes())
        for name, signature in meta["sha256"].items():
            self.assertEqual(hashlib.sha256((package / name).read_bytes()).hexdigest(),signature)
        self.assertEqual(meta["birds"], 150)
        self.assertEqual(set(ROWS), set(NAMES))
        self.assertEqual({r["id"] for r in ROWS.values()}, {f"FP{i:03}" for i in range(1,151)})

    def test_names(self):
        for key, record in NAMES.items():
            self.assertEqual(record["id"], ROWS[key]["id"])
            self.assertEqual(record["species"], ROWS[key]["species"])
            self.assertEqual(pp.names(record["id"]), tuple(record["names"]))
            self.assertEqual(pp.info(record["id"])["id"], record["id"])

    def test_spanish_names(self):
        for row in ROWS.values():
            with self.subTest(bird=row["id"]):
                actual = pp.info(row["id"])
                self.assertEqual(actual["name"], row["name"])
                self.assertEqual(pp.names(row["id"])[:2], (row["name"], row["english"]))
        for code, title, alias in [
            ("FP005", "Mirlo cinchado", "Zorzal pinto"),
            ("FP076", "Barranquero andino", "Relojero Andino"),
            ("FP105", "Barranquero coronado", "Momoto amazónico"),
        ]:
            with self.subTest(bird=code):
                self.assertEqual(pp.info(alias)["name"], title)
                self.assertEqual(pp.info(title)["id"], code)
                self.assertEqual(pp.palette(alias), pp.palette(code))

    def test_reviewed_colors(self):
        self.assertEqual(len(pp.available()),150)
        stops, accents, sequences = set(),set(),set()
        for key, r in ROWS.items():
            code = r["id"]
            self.assertEqual(pp.palette(code),tuple(r["scales"]["7"]))
            self.assertEqual(pp.palette(r["species"]),pp.palette(code))
            self.assertEqual(pp.info(code)["id"],code)
            self.assertEqual(pp.accent(code),r['accent'])
            self.assertNotIn(pp.accent(code),pp.palette(code,33))
            stops.update(pp.palette(code))
            accents.add(pp.accent(code))
            for n in (5,7,33):
                seq = pp.palette(code,n)
                self.assertEqual(len(set(seq)),n)
                self.assertEqual(seq[::-1],pp.palette(code,n,reverse=True))
                self.assertTrue(all(re.fullmatch('#[A-F0-9]{6}',c) for c in seq))
                self.assertTrue(all(lightness(x)<lightness(y) for x,y in zip(seq,seq[1:])))
                sequences.add(seq)
            self.assertEqual(pp.palette(code,5),pp.palette(code,33)[::8])
        self.assertEqual(len(sequences),450)
        self.assertEqual(len(stops|accents),1200)

    def test_input_errors_and_mutation(self):
        self.assertEqual(pp.names("FP 043"),pp.names("White-eared Hummingbird"))
        self.assertEqual(pp.palette("Relojero Andino"),pp.palette("FP076"))
        self.assertEqual(pp.palette("Mirlo cinchado"),pp.palette("FP005"))
        with self.assertRaisesRegex(KeyError, "Ambiguous"):
            pp.info('Sietecolores')
        for code in ('peacock','FP151',''):
            with self.assertRaises(KeyError): pp.palette(code)
        for n in (True,5.0,None,0,6,"7"):
            with self.assertRaises(ValueError): pp.palette("FP001",n)
        with self.assertRaises(TypeError): pp.names(43)
        pp.info("FP043")["scales"]["7"].clear()
        self.assertEqual(len(pp.palette("FP043")),7)


class Maps(unittest.TestCase):
    def test_revised_palettes_after_rgb_rounding(self):
        """The revised gradients can tie at 8 bits, but must keep lightness order."""
        import numpy as np
        from matplotlib.colors import to_hex

        for code in ("FP066", "FP080", "FP138", "FP150"):
            for factory in (pp.cmap, pp.balanced):
                with self.subTest(bird=code, gradient=factory.__name__):
                    cmap = factory(code)
                    values = [lightness(to_hex(rgb)) for rgb in cmap(np.arange(cmap.N))]
                    self.assertTrue(all(x <= y for x, y in zip(values, values[1:])))

    def test_all_renderings(self):
        import numpy as np
        from matplotlib.colors import to_hex, LinearSegmentedColormap
        continuous,balanced=set(),set()
        for key in pp.available():
            for n in (5,7,33):
                cm=pp.cmap(key,n)
                self.assertEqual(cm.N,n)
                self.assertEqual(tuple(to_hex(cm(i)).upper() for i in range(n)),pp.palette(key,n))
                np.testing.assert_array_equal(cm(np.arange(n))[::-1],pp.cmap(key,n,reverse=True)(np.arange(n)))
            u=np.linspace(0,1,257)
            for ctor,bucket in [(pp.cmap,continuous),(pp.balanced,balanced)]:
                cm=ctor(key)
                self.assertEqual(cm.N,257)
                a=cm(u)
                self.assertTrue(np.isfinite(a).all() and (a>=0).all() and (a<=1).all())
                np.testing.assert_allclose(a[::-1],ctor(key,reverse=True)(u),atol=1e-10)
                self.assertEqual(tuple(to_hex(v).upper() for v in a[[0,-1]]),pp.palette(key,7)[::6])
                bucket.add(a.tobytes())
            self.assertIsInstance(pp.cmap(key),LinearSegmentedColormap)
        self.assertEqual(len(continuous),150)
        self.assertEqual(len(balanced),150)
