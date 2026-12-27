"""Local checks. Run with python3 -m unittest discover -s tests from the repository root."""
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from download import ROOT, fetch
from tools.wiktionary import select


class Extraction(unittest.TestCase):
    def test_languages_and_source(self):
        entry = dict(word="ice tea", lang_code="en", pos="noun",
                     senses=[{"glosses": ["tea served with ice"]}, {"tags": ["no-gloss"]}],
                     translations=[dict(lang_code="zh", word="冰茶"), dict(lang_code="es", word="té")])
        records = dict(select(entry, "en"))
        self.assertEqual(set(records), {"wiki-en-en", "wiki-en-zh-translations"})
        self.assertEqual(len(records["wiki-en-en"]["senses"]), 1)
        self.assertEqual(records["wiki-en-en"]["source"], "https://en.wiktionary.org/wiki/ice_tea")
        self.assertEqual(records["wiki-en-zh-translations"]["translations"], [{"word": "冰茶"}])
        self.assertEqual(list(select(dict(entry, lang_code="fr"), "en")), [])

    def test_edition_direction(self):
        entry = dict(word="ice", lang_code="en", senses=[{"glosses": ["冰"]}])
        self.assertEqual(list(dict(select(entry, "zh"))), ["wiki-en-zh"])
        self.assertEqual(list(select(dict(entry, senses=[]), "zh")), [])


class Catalog(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))

    def test_release_consistency(self):
        packages = self.data["packages"]
        hashes = {name: digest for digest, name in (line.split() for line in
                  (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines())}
        self.assertEqual(len({row["id"] for row in packages}), len(packages))
        self.assertEqual({row["pair"] for row in packages}, {"zh-en", "en-zh", "en-en", "zh-zh"})
        self.assertEqual(set(hashes), {row["filename"] for row in packages} | {"all-dictionaries.zip"})
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for row in packages:
            self.assertEqual(row["sha256"], hashes[row["filename"]])
            self.assertTrue(row["sources"] and row["credit"] and row["license"])
            self.assertIn(row["url"], readme)
            self.assertTrue(row["url"].endswith("/" + self.data["release"] + "/" + row["filename"]))

    def test_term_aliases(self):
        terms = json.loads((ROOT / "terms.json").read_text(encoding="utf-8"))
        files = {}
        for record in terms["items"]:
            self.assertEqual(files.setdefault(record["file"], record)["sha256"], record["sha256"])
        self.assertEqual(len(files), terms["stats"]["files"])
        self.assertEqual(len({f["sha256"] for f in files.values()}), len(files))
        for field in ["rows", "both_fields", "irregular_columns"]:
            self.assertEqual(sum(f[field] for f in files.values()), terms["stats"][field])

    def test_no_overwrite_or_network_on_mismatch(self):
        with TemporaryDirectory() as tmp, patch("download.subprocess.run") as runner:
            package = self.data["packages"][0]
            dest = Path(tmp) / package["filename"]
            dest.write_bytes(b"wrong")
            with self.assertRaises(ValueError):
                fetch(package, Path(tmp))
            self.assertEqual(dest.read_bytes(), b"wrong")
            runner.assert_not_called()


if __name__ == "__main__":
    unittest.main()
