"""Individual survey records stay attached to the correct encoded command."""
import gzip
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import unittest

from common import ROOT
from provenance import digest, read, register
from records import append, audit_archives, block, commands, describe, document, writer
from tile import Tile
from wire import encode


class SurveyRecords(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.city = root/"boston"
        self.city.mkdir()
        self.out = root/"tiles"/"boston"
        (self.out/"3").mkdir(parents=True)
        self.directory = root/"records"
        self.directory.mkdir()
        shutil.copyfile(ROOT/"cities"/"boston"/"source.json", self.city/"source.json")
        self.datasets = register(self.city)
        self.day = read(self.city/"source.json")["checked"]
        self.tile = Tile(3,-2,0)
        self.tile.label("Wall",self.tile.x,self.tile.y,1,0)
        self.building = []
        for i in range(2):
            x,y = self.tile.x + i*35, self.tile.y
            ring = [[(x,y), (x+7,y), (x+7,y+3), (x,y+3)]]
            start = len(self.tile.data)
            self.tile.building((x,y),3,i*9,4,12,[(12,ring)])
            self.building.append(bytes(self.tile.data[start:]))
        self.tile.point("tree",self.tile.x+4,self.tile.y-4,4,7)
        self.file = self.out/"3"/"-2_0.bkt"
        self.file.write_bytes(gzip.compress(encode(self.tile.data),mtime=0))
        (self.city/"coverage.json").write_text('{"footprints":2}')
        self.tar = self.directory/"-1_0.tar.gz"

    def manifest(self, count=2, names=(0,1)):
        with writer(self.tar) as stream:
            for i in names:
                doc = document("boston",self.datasets,self.day,"-2_0",i,("flat",True),f"BOS-{i}")
                append(stream,"-2_0",i,doc)
        entry = dict(sha256=digest(self.tar),tiles={"-2_0":dict(count=count,sha256=digest(self.file))})
        index = dict(version=1,city="boston",count=count,archives={"-1_0":entry},
                     registerSha256=digest(self.city/"source.json"))
        (self.directory/"index.json").write_text(json.dumps(index))

    def audit(self, deep=True):
        return audit_archives(self.city,self.out,self.directory,deep=deep)

    def test_same_order_and_bytes_both_transports(self):
        self.assertEqual(block("-2_0"),"-1_0")
        self.assertEqual(commands(gzip.compress(self.tile.data),"-2_0"),self.building)
        self.assertEqual(commands(self.file.read_bytes(),"-2_0"),self.building)
        with self.assertRaisesRegex(ValueError,"Unexpected tile"):
            commands(self.file.read_bytes(),"2_0")

    def test_repeatable_and_mismatch_is_detected(self):
        self.manifest()
        original = digest(self.tar)
        self.manifest()
        self.assertEqual(original,digest(self.tar))
        self.assertEqual(self.audit(),2)
        self.assertEqual(self.audit(False),2)
        self.file.write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError,"Stale source"):
            self.audit(False)

    def test_missing_duplicate_extra_and_altered(self):
        for names in ((0,), (0,0), (0,1,2), (1,0)):
            self.manifest(names=names)
            with self.assertRaises(ValueError):
                self.audit()
        self.manifest()
        self.tar.write_bytes(self.tar.read_bytes()+b"x")
        with self.assertRaisesRegex(ValueError,"changed survey"):
            self.audit(False)

    def test_distinguish_terrain_roof_and_fallback_sources(self):
        keys=lambda *a:[row[0] for row in describe(*a,"-2_0")]
        self.assertEqual(keys("new-york","survey",True,["1000000","12","1000001111"]),
                         ["nyc-footprints","nyc-pluto","nyc-model"])
        self.assertEqual(keys("new-york","hudson",True,"3DEP/2014:K6D9+K6D10/6"),
                         ["hudson","hudson-2014","tiger","nyc-boro"])
        self.assertEqual(keys("boston","gable",False,"123"),["mass-buildings","usgs-lidar"])
        self.assertEqual(keys("san-francisco","flat",True,"42"),["sf-footprints"])
        with self.assertRaises(ValueError):
            keys("new-york","flat",True,"1000000")
        with self.assertRaises(ValueError):
            keys("boston","unknown",True,"BOS-42")

    def test_district_height_evidence_requires_an_observation(self):
        flat = describe("washington-dc", "flat", True, "3216", "-1_1")
        self.assertEqual([s[:2] for s in flat],
                         [("dc-footprints","OBJECTID 3216"), ("dc-heights","OID_ORIG 3216")])
        self.assertEqual(describe("washington-dc", "assumed", True, "3216", "-1_1"), flat[:1])
        for source, municipal in (("height", True), ("flat", False)):
            with self.assertRaisesRegex(ValueError, "Unexpected District building"):
                describe("washington-dc", source, municipal, "3216", "-1_1")
