"""Small synthetic scenes for the offline Hudson River compiler."""
import unittest
from types import SimpleNamespace

import numpy as np
import shapely as sh

from hudson import VOID, on_transport, plateaus, stitch, wall
from hudson_2014 import planar
from streets import Shoreline


class Waterfront(unittest.TestCase):
    def test_land_and_pier_survive_submerged_park(self):
        water = sh.box(-20,-20,0,20)
        pier = sh.box(-7,-2,1,2)
        rows = [("sea",[],water),("pier",[],pier)]
        db = SimpleNamespace(city=SimpleNamespace(bounds=(-20,-20,20,20)),
                             nearby=lambda b,k:iter(rows))
        coast = Shoreline(db)
        bank = coast.ground(sh.box(-15,-6,15,6))
        self.assertAlmostEqual(bank.area,15*12 + 7*4)
        self.assertTrue(bank.contains(sh.Point(-4,0)))
        self.assertFalse(bank.contains(sh.Point(-4,4)))
        self.assertTrue(coast.ground(sh.box(-18,5,-10,12)).is_empty)
        interior = sh.box(3,2,10,4)
        self.assertIs(coast.ground(interior),interior)

    def test_roof_terraces_keep_separate_heights(self):
        z = np.zeros((110,100),dtype=np.int16)
        z[14:98,11:88] = 70
        z[24:64,35:69] = 508
        z[30:58,38:58:5] = 0
        z[68,43] = 180
        ids = plateaus(z)
        self.assertTrue(ids[22,16] and ids[46,45])
        self.assertNotEqual(ids[22,16],ids[46,45])
        self.assertEqual(ids[21,16],ids[74,65])
        self.assertFalse(ids[5,5])

    def test_merge_across_survey_cuts_only_when_tiers_match(self):
        a = (sh.box(0,0,20,20),205,"A",True)
        b = (sh.box(20,0,40,20),202,"B",True)
        c = (sh.box(40,0,60,20),498,"C",True)
        d = (sh.box(60,20,80,40),497,"D",True)
        result = list(stitch([a,b,c,d]))
        self.assertEqual(len(result),3)
        self.assertEqual([(p.area,k) for p,z,k in result if k=="A+B"],[(800,"A+B")])
        self.assertEqual(sum(p.area for p,z,k in result),1600)

    def test_legacy_extraction_rejects_sparse_returns_and_overpasses(self):
        z = np.full((96,96), VOID, np.int16)
        z[16:70,16:70] = 134
        z[80::2,80::2] = 980
        out = planar(z,np.full_like(z,VOID))
        self.assertEqual(out[45,32],134)
        self.assertEqual(out[84,84],VOID)
        blocked = sh.STRtree([sh.box(-5,-20,5,20)])
        self.assertTrue(on_transport(sh.box(-3,-12,3,12),blocked))
        self.assertFalse(on_transport(sh.box(4,0,23,19),blocked))

    def test_wall_respects_a_courtyard(self):
        p = sh.box(0,0,100,100).difference(sh.box(30,30,70,70))
        shape, = wall(p)
        self.assertEqual(len(shape.interiors),1)
