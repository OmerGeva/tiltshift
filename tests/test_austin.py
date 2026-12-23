"""The reviewed planimetry layers and only those layers have a municipal grant."""
from pathlib import Path
import json
import tempfile
import unittest

from provenance import AUSTIN_INPUTS, AUSTIN_TERMS, register
from records import describe


class Austin(unittest.TestCase):
    def test_municipal_grant_is_dataset_specific(self):
        with tempfile.TemporaryDirectory() as tmp:
            city = Path(tmp) / 'austin'
            city.mkdir()
            doc = dict(version=1, city='austin', checked='2026-12-23',
                       scope='Individual open datasets reviewed for geographic use.',
                       datasets={key:dict(name=key, url=url, terms='Austin-Open-Data',
                                          termsUrl=AUSTIN_TERMS, use='Geographic placement',
                                          sha256={'snapshot':'0'*64}) for key,url in AUSTIN_INPUTS.items()})
            def check():
                (city/'source.json').write_text(json.dumps(doc))
                return register(city)
            self.assertEqual(set(check()),set(AUSTIN_INPUTS))
            doc['datasets']['atx-buildings']['url']=AUSTIN_INPUTS['atx-surfaces']
            with self.assertRaisesRegex(ValueError, 'Unreviewed grant'):
                check()

    def test_building_reference(self):
        self.assertEqual(describe('austin','flat',True,17,'0_0')[0][:2],
                         ('atx-buildings','2023 OBJECTID 17'))
        for official, ref in [(False,17), (True,0), (True,None)]:
            with self.assertRaisesRegex(ValueError,'OBJECTID'):
                describe('austin','flat',official,ref,'0_0')

    def test_canopy_ground_avoids_mapped_features(self):
        import numpy as np
        import shapely as sh
        from austin_canopy import Cloud, undergrowth

        x, y = np.mgrid[-30:130, -30:130]
        data = np.column_stack((x.ravel()*100, y.ravel()*100,
                                np.zeros(x.size), np.full(x.size, 5))).astype('int32')
        house = sh.box(70, 60, 100, 80)
        lake = sh.box(40, 20, 60, 50)
        features = [('water', [], lake)]
        cover = sh.union_all(list(undergrowth(Cloud(data, 0, 0), [house], features)))
        self.assertTrue(cover.contains(sh.Point(20, 70)))
        self.assertEqual(cover.intersection(lake.union(house)).area, 0)
        self.assertGreaterEqual(min(cover.bounds), 0)
        data[:, 3] = 2
        self.assertEqual(list(undergrowth(Cloud(data, 0, 0), [], [])), [])

    def test_river_refinement_needs_observations(self):
        import numpy as np
        import shapely as sh
        from austin_banks import refine

        bounds = 0,0,240,200
        channel = sh.box(-20,60,260,140)
        layers = np.zeros((2,100,120),dtype=bool)
        # A missing swath in the centre must never erase a span of river.
        layers[0, :39, 11:46] = True
        self.assertTrue(refine(channel,bounds,layers).equals(channel))
        layers[1, 39:82, 11:46] = True
        layers[1, 1:10, 91:114] = True
        fixed = refine(channel,bounds,layers)
        self.assertTrue(fixed.is_valid)
        self.assertFalse(fixed.contains(sh.Point(55,66)))
        self.assertTrue(fixed.contains(sh.Point(55,150)))
        self.assertTrue(fixed.contains(sh.Point(140,79)))
        self.assertFalse(fixed.contains(sh.Point(205,12)))

    def test_joined_circuit_has_white_edge_and_infield(self):
        import shapely as sh
        from austin import circuit_ground

        track = sh.box(0,0,320,140).difference(sh.box(24,24,296,116))
        seam = sh.box(149,-1,162,25)
        ground = list(circuit_ground([track.difference(seam),track.intersection(seam)]))
        asphalt = sh.union_all([p for k,p in ground if k=='curb'])
        line = sh.union_all([p for k,p in ground if k=='paint'])
        grass = sh.union_all([p for k,p in ground if k=='lawn'])
        self.assertTrue(asphalt.contains(sh.Point(152,12)))
        self.assertTrue(grass.contains(sh.Point(152,70)))
        self.assertTrue(asphalt.covers(line))
        self.assertLess(asphalt.intersection(grass).area, .1)

    def test_airport_apron_does_not_overlap_green_infield(self):
        import shapely as sh
        from austin import airport_lawns

        field = sh.box(-200, -220, 300, 150)
        apron = sh.box(-120, -30, 76, 30)
        taxiway = sh.box(-10, -230, 10, -29)
        [(key, grass)] = airport_lawns([(341, field)], [apron, taxiway])
        self.assertEqual(key, 341)
        self.assertTrue(grass.contains(sh.Point(100, -10)))
        self.assertFalse(grass.intersects(taxiway.union(apron)))
        self.assertTrue(field.covers(grass))
