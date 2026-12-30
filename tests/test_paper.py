"""Offline checks for the paper and survey correction."""
import csv
import io
import json
from pathlib import Path
import struct
import sys
import tempfile
import unittest
from unittest.mock import patch
import zlib

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_bib
import extract_so_survey as so
import extract_survey_all_countries as survey
import render


def table(p):
    with p.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


class Paper(unittest.TestCase):
    def test_aliases_pool_people_before_median(self):
        rows = ["Country,MainBranch,Employment,ConvertedCompYearly\n"]
        for country,pay in [("South Korea",1000),("South Korea",1100),("Republic of Korea",100000)]:
            rows.append(f"{country},I am a developer by profession,Employed,{pay}\n")
        _,_,_,countries = so.tabulate(2025,rows)
        self.assertEqual(countries["South Korea"][0], [1000,1100,100000])
        self.assertNotIn("Republic of Korea",countries)

    def test_verified_sample(self):
        data = ROOT/"data"
        wages = {r["country_so"]:r for r in table(data/"raw/dev_all_countries.csv")}
        for name,expected in [("South Korea",[82,41994,31,8,36,3]), ("Moldova",[17,41058,7,4,8,1])]:
            self.assertEqual([int(x) for x in list(wages[name].values())[1:7]],expected)
        self.assertFalse(set(so.ALIASES) & wages.keys())
        self.assertIn("Côte d'Ivoire", {r["country"] for r in table(data/"raw/survey_story_all_countries.csv")})
        res=json.loads((data/"results.json").read_text(encoding="utf-8"))
        self.assertTrue(all(res["sanity"].values()))
        for outcome in ("E6_chinese_vendor","E6_switched_for_cost"):
            self.assertEqual(res[outcome]["n_countries"],54)
        self.assertAlmostEqual(res["E6_chinese_vendor"]["partial_given_gdp"], .3567310305757041,places=10)

    def test_truncated_survey_is_rejected(self):
        body=zlib.compress(b'{"test":true}\n')[2:-6]
        header=struct.pack("<IHHHHHIIIHH",0x04034b50,20,0,8,0,0,0,0,0,0,0)
        with patch.object(survey.urllib.request,"urlopen",return_value=io.BytesIO(header+body)):
            with self.assertRaises(EOFError):
                list(survey.lines())
        with tempfile.TemporaryDirectory() as td:
            (Path(td)/"r24.csv").write_bytes(b"Country\n")
            with self.assertRaisesRegex(ValueError,"SHA-256"):
                so.year((2024,td))

    def test_missing_governance_fails_before_rendering(self):
        with self.assertRaisesRegex(ValueError,"E7"):
            render.run(ROOT,{}, {}, [])

    def test_standalone_bibliography(self):
        with tempfile.TemporaryDirectory() as td:
            d=Path(td)
            (d/"data").mkdir()
            for source in (ROOT/"data").glob("*.json"):
                (d/"data"/source.name).write_bytes(source.read_bytes())
            refs=build_bib.run(str(d))
            self.assertIn("anthropic2026prospectus",refs)
            self.assertEqual((d/"paper/BUI_WP001.bib").read_bytes(),(ROOT/"paper/BUI_WP001.bib").read_bytes())
