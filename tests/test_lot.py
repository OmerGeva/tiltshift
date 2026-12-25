"""Checks for buildings on their own lots. They need no network and no tiles."""
import json, math, sys, tempfile, unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/"compiler"))
import common
from landmarks import recipe
from lot import describe, text

GOOD = """
PLACE = dict(name="Home", at=[0, 0], angle=90, view=[0, 0, 3, 20, 60, 0], replace=[[-5, -5, 5, 5]],
    lot=dict(ground=[-10, -15, 10, 12], driveway=dict(path=[[3, -5], [3, -14]], width=4, color="C8C2B6")))
def build(m): m.box(3, -10, 0, 4, 9, .1, "c8c2b6")
"""


class LotTest(unittest.TestCase):
    def test_reviewed_scale_survives_platform_rounding(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "model.py"
            path.write_text(GOOD)
            city = SimpleNamespace(id="home", origin=(0, 0), scale=(1e5, 1e5), config={"name": "Home"},
                                   xy=lambda x, y: (x*1e5, y*1e5), ll=lambda x, y: (x/1e5, y/1e5))
            saved = describe(city, path)
            path.with_name("lot.json").write_text(json.dumps(saved))
            city.scale = (math.nextafter(1e5, math.inf), 1e5)
            self.assertEqual(describe(city, path), saved)
            city.scale = (1e5 + 0.001, 1e5)
            self.assertNotEqual(describe(city, path)["scale"], saved["scale"])

    def lot(self, source):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/"home/model.py"
            path.parent.mkdir()
            path.write_text(source)
            city = SimpleNamespace(id="home", origin=(0, 0), scale=(1e5, 1e5), config=dict(name="Home"),
                                   xy=lambda x, y: (x*1e5, y*1e5), ll=lambda x, y: (x/1e5, y/1e5))
            return describe(city, path)

    def test_every_checked_in_lot_matches_its_recipe(self):
        found = 0
        for project in sorted((ROOT/"examples").glob("*/cities/*")):
            old, common.ROOT = common.ROOT, project.parents[1]
            try:
                city = common.City(project.name)
            finally:
                common.ROOT = old
            for folder in sorted(p.parent for p in project.glob("landmarks/*/source.json")):
                lot = describe(city, recipe(folder))
                self.assertIsNotNone(lot, f"{folder} needs a lot in PLACE")
                self.assertEqual((folder/"lot.json").read_text(), text(lot), f"Run the model check for {folder} again")
                found += 1
        self.assertGreater(found, 0)

    def test_points_turn_with_the_model(self):
        lot = self.lot(GOOD)
        self.assertEqual(lot["driveway"]["path"], [[5, 3], [14, 3]])
        self.assertEqual(lot["driveway"]["color"], "#c8c2b6")

    def test_mistakes_are_reported(self):
        for old, new, message in (
            ("replace=[[-5, -5, 5, 5]]", "replace=[]", "outline"),
            ("[-5, -5, 5, 5]", "[-5, -5, 25, 5]", "outside"),
            ("[3, -14]", "[3, -24]", "edge of"),
            ('"c8c2b6"', '"111111"', "no part of the model"),
            ("width=4", "width=40", "width"),
        ):
            with self.subTest(message), self.assertRaisesRegex(ValueError, message):
                self.lot(GOOD.replace(old, new))
        self.assertIsNone(self.lot(GOOD.replace("lot=", "other=")))


if __name__ == "__main__":
    unittest.main()
