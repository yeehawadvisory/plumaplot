"""Check exact palette selection and broader searches."""
import json
import pickle
from pathlib import Path
import unittest
import warnings

import plumaplot as pp


class Discovery(unittest.TestCase):
    def test_public_identifiers_round_trip(self):
        records = pp.catalog()
        keys = pp.list_palettes()
        self.assertEqual(pp.available(), keys)
        self.assertEqual(tuple(sorted(b["key"] for b in records)), keys)
        self.assertEqual(len(set(keys)), len(records))
        self.assertEqual([b["id"] for b in records],
                         [f"FP{i:03}" for i in range(1, len(records) + 1)])
        self.assertNotIn("macaw", keys)
        self.assertEqual(pp.info("Anna's Hummingbird")["key"], "annas_hummingbird")
        for row in records:
            with self.subTest(bird=row["id"]):
                self.assertRegex(row["key"], r"^[a-z]+(?:_[a-z]+)*$")
                self.assertEqual(pp.info(row["english"])["key"], row["key"])
                self.assertEqual(pp.info(row["species"])["key"], row["key"])
                self.assertEqual(pp.palette(row["key"]), pp.palette(row["id"]))
                self.assertEqual(pp.names(row["key"]), tuple(row["names"]))
                self.assertTrue(row["family"] and row["native_range"])

    def test_each_name_selects_one_palette(self):
        for bird in pp.catalog():
            code = bird["id"]
            for label in (code, bird["key"], bird["species"], *bird["names"]):
                with self.subTest(label=label, expected=code):
                    self.assertEqual(pp.info(label)["id"], code)
                    self.assertEqual(pp.palette(label), pp.palette(code))
                    self.assertEqual([r["id"] for r in pp.search(label)], [code])

    def test_spanish_titles_and_regional_spellings(self):
        for label, code in [
            ("Barranquero", "FP076"),
            ("Barranquero andino", "FP076"),
            ("Relojero Andino", "FP076"),
            ("Tángara sietecolores", "FP116"),
            ("TANGARA SIETECOLORES", "FP116"),
            ("Colibrí colirrojo", "FP126"),
            ("colibri-colirrojo", "FP126"),
            ("Tángara del paraíso", "FP115"),
            ("Amazilia colirrufa", "FP063"),
        ]:
            with self.subTest(label=label):
                self.assertEqual(pp.info(label)["id"], code)
                self.assertEqual([r["id"] for r in pp.search(label)], [code])

    def test_search_terms_cannot_select_a_palette(self):
        for term, expected in (
            ("Azulejo", {"FP020", "FP094"}),
            ("Flamenco", {"FP071", "FP137"}),
            ("Guacamayo rojo", {"FP066", "FP108"}),
            ("Guacamaya roja", {"FP066", "FP108"}),
            ("Gallito de las rocas", {"FP097", "FP112"}),
            ("Sietecolores", {"FP019", "FP086", "FP099", "FP115", "FP116", "FP140"}),
            ("Siete Colores", {"FP019", "FP086", "FP099", "FP115", "FP116", "FP140"}),
            ("macaw", {"FP066", "FP106", "FP107", "FP108", "FP109"}),
        ):
            with self.subTest(term=term):
                found = {bird["id"] for bird in pp.search(term)}
                self.assertTrue(expected.issubset(found))
                with self.assertRaises(pp.AmbiguousNameError) as err:
                    pp.palette(term)
                self.assertIsInstance(err.exception, KeyError)
                self.assertEqual(set(err.exception.ids), found)
                self.assertEqual([pp.info(k)["id"] for k in err.exception.candidates],
                                 list(err.exception.ids))

    def test_ambiguous_name_survives_serialization(self):
        for label in ("Flamenco", "macaw"):
            with self.subTest(label=label):
                with self.assertRaises(pp.AmbiguousNameError) as caught:
                    pp.palette(label)
                original = caught.exception
                restored = pickle.loads(pickle.dumps(original))
                self.assertIsInstance(restored, pp.AmbiguousNameError)
                self.assertEqual(restored.ids, original.ids)
                self.assertEqual(restored.candidates, original.candidates)
                self.assertEqual(str(restored), str(original))

    def test_no_old_key_silently_resolves_to_another_bird(self):
        prior = json.loads((Path(pp.__file__).parent / "names.json").read_bytes())
        for key, record in prior.items():
            with self.subTest(key=key), warnings.catch_warnings():
                warnings.simplefilter("ignore", FutureWarning)
                try:
                    self.assertEqual(pp.info(key)["id"], record["id"])
                except pp.AmbiguousNameError as error:
                    self.assertIn(record["id"], error.ids)
        with self.assertWarnsRegex(FutureWarning, "bee_hummingbird"):
            self.assertEqual(pp.info("bee")["id"], "FP056")
        with warnings.catch_warnings():
            warnings.simplefilter("error", FutureWarning)
            self.assertEqual(pp.info("Barranquero")["key"], "andean_motmot")
            self.assertEqual(pp.info("Relojero Andino")["id"], "FP076")

    def test_search_and_machine_readable_results(self):
        self.assertEqual(len(pp.search("macaw")), 5)
        self.assertEqual(len(pp.search("hummingbird")), 45)
        self.assertIn("blue_jay", {r["key"] for r in pp.search("blue")})
        places = pp.search("Colombia")
        self.assertIn("FP076", {r["id"] for r in places})
        for row in places:
            self.assertIn("native_range", row["matched_on"])
            self.assertIn("colombia", row["native_range"].casefold())
        for result in (pp.catalog(), pp.info("FP066"), places):
            self.assertEqual(result, json.loads(json.dumps(result)))
        self.assertEqual(pp.search("  ... "), [])
        self.assertEqual(pp.search("unlistedbirdxyz"), [])
        with self.assertRaises(TypeError):
            pp.search(None)
        for name in ("fp66", "FP 066", "FP-066", "scarlet_macaw", "Ara macao"):
            self.assertEqual(pp.info(name)["key"], "scarlet_macaw")
        with self.assertRaisesRegex(KeyError, "scarlet_macaw"):
            pp.info("Scarlet Mcaw")

    def test_mutating_results_cannot_change_the_catalog(self):
        before = pp.catalog()
        pp.search("macaw")[0]["names"].clear()
        pp.catalog()[0]["names"].append("made up")
        pp.info("FP066")["names"].clear()
        self.assertEqual(pp.catalog(), before)
