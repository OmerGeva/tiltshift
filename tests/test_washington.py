"""Washington-specific cartography can be tested without a network or private data."""
import unittest
from unittest.mock import patch
from shapely.geometry import LineString, MultiLineString, box

from washington import GROUNDS, lawns, pier_decks


class DistrictCartography(unittest.TestCase):
    def test_join_split_dock_and_close_at_the_bank(self):
        deck = MultiLineString([[(0,0), (9,0)], [(9,3), (9,0)], [(9,3), (0,3)]])
        dock, = pier_decks(deck)
        self.assertTrue(dock.equals(box(0,0,9,3)))

    def test_skip_fragments_small_objects_and_crossings(self):
        for coords in [[(0,0),(1,0)], [(0,0),(3,0),(6,1)],
                       [(0,0),(1,0),(1,1),(0,1)], [(0,0),(8,2),(8,0),(0,2)]]:
            with self.subTest(points=coords):
                self.assertFalse(list(pier_decks(LineString(coords))))

    def test_confirm_each_selected_estate_exactly_once(self):
        geom = box(0,0,10,20)
        data = [(geom, {"SSL":lot.replace(" ", "   ")}) for lot in GROUNDS]
        with patch("washington.rows", return_value=data + [(geom, {"SSL":None})]):
            self.assertEqual(list(lawns(None)), [geom] * len(data))
        for records in (data[1:], data + data[:1]):
            with patch("washington.rows", return_value=records), self.assertRaises(ValueError):
                list(lawns(None))


class DistrictBuild(unittest.TestCase):
    def test_live_grant_needs_the_exact_publisher_item_and_terms(self):
        from dc_sources import SURVEYS
        layer = SURVEYS["dc-footprints"]
        grant = ("This work is licensed under a <a>Creative Commons Attribution "
                 "4.0 International License</a>.")
        item = {"id":layer.item, "owner":"DCGISopendata", "licenseInfo":grant}
        layer.check_metadata(item)
        for key, value in (("id", "other"), ("owner", "other"), ("licenseInfo", ""),
                           ("licenseInfo", "No commercial use. "+grant),
                           ("licenseInfo", grant.replace("<a>", '<a href="https://creativecommons.org/licenses/by-nc/4.0/">')),
                           ("licenseInfo", grant.replace("Attribution", "Attribution-NonCommercial"))):
            with self.subTest(field=key), self.assertRaises(ValueError):
                layer.check_metadata({**item, key:value})

    def test_changed_survey_stops_before_writing_terrain_or_buildings(self):
        from washington import prepare
        with patch("washington.verify", side_effect=ValueError("Changed survey")), \
             patch("elevation.generate") as terrain, patch("washington.structures") as survey:
            with self.assertRaisesRegex(ValueError, "Changed survey"):
                prepare(None)
            terrain.assert_not_called()
            survey.assert_not_called()

    def test_catalog_preserves_other_packs_and_works_standalone(self):
        import json
        from pathlib import Path
        from tempfile import TemporaryDirectory
        from types import SimpleNamespace
        from washington import catalog

        with TemporaryDirectory() as directory:
            path = Path(directory)
            dc = SimpleNamespace(id="washington-dc", bounds=(-1024, -1024, 1024, 1024),
                                 out=path / "washington-dc", config={"coastBuffer": 480})
            dc.out.mkdir()
            doc = dict(id=dc.id, name="Washington, DC", origin=[-77.03, 38.89], bounds=dc.bounds,
                       scale=[86000, 111000], home={}, attribution=[], overview="overview.bka",
                       terrain="terrain.bkh", landmarks=[])
            (dc.out / "city.json").write_text(json.dumps(doc))
            catalog_path = path / "catalog.json"
            with patch("washington.rows", return_value=[(box(-360,-360,360,360), {})]):
                catalog(dc)
                data = json.loads(catalog_path.read_bytes())
                self.assertEqual([c["id"] for c in data["cities"]], [dc.id])
                first = data["cities"][0]
                self.assertEqual(first["coverage"]["width"], 8)
                self.assertEqual(first["coverage"]["height"], 8)
                other = {"id":"boston", "release":"previous", "coverage":{"values":"unchanged"}}
                data["cities"].append(other)
                catalog_path.write_text(json.dumps(data))
                catalog(dc)
                updated = json.loads(catalog_path.read_bytes())
                self.assertEqual(updated["cities"], [other, first])
