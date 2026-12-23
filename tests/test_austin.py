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
