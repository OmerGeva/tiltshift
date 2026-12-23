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
