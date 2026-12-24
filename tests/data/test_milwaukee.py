"""Check the local preview's elevation attribution without running any recipes."""
from datetime import date
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'compiler'))
from provenance import register, data_source, validate


class MilwaukeeSurvey(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.city = Path(tmp.name)/'milwaukee-arena'
        self.city.mkdir()
        self.item = {
            'name': '2020 SEWRPC lidar, Milwaukee County',
            'url': 'https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/entwine/geoid18/9842/ept.json',
            'terms': 'NOAA-9842',
            'termsUrl': 'https://www.fisheries.noaa.gov/inport/item/70056',
            'distribution': 'https://github.com/awslabs/open-data-registry/blob/main/datasets/noaa-coastal-lidar.yaml',
            'credit': 'Ayres Associates, Southeastern Wisconsin Regional Planning Commission (SEWRPC), distributed by NOAA Office for Coastal Management.',
            'use': 'Measure roof heights and site buildings.',
            'sha256': {'ept.json': 'a'*64},
        }

    def register(self, key='noaa-lidar', **changes):
        doc = dict(version=1, city=self.city.name, checked=str(date.today()), scope='Local survey of the downtown arena.',
                   datasets={key: {**self.item, **changes}})
        (self.city/'source.json').write_text(json.dumps(doc))
        return register(self.city)

    def test_credit_is_preserved(self):
        datasets = self.register()
        source = data_source(datasets, 'noaa-lidar', 'Bowl', 'Roof height above grade.')
        self.assertEqual(source['credit'], self.item['credit'])
        name = 'milwaukee-arena/test'
        model = dict(version=1, id=name, checked=str(date.today()), license='MIT', origin='survey',
                     description='A local model for the Milwaukee preview.', sources=[source])
        validate(model, name, datasets)
        del source['credit']
        with self.assertRaises(ValueError):
            validate(model, name, datasets)

    def test_only_this_survey(self):
        for changes in [dict(credit=''), dict(distribution=''), dict(key='usgs-lidar'),
                        dict(url=self.item['url'].replace('9842', '9306')),
                        dict(termsUrl=self.item['termsUrl'].replace('70056', '64728'))]:
            with self.subTest(**changes), self.assertRaises(ValueError):
                self.register(**changes)
        self.city = self.city.with_name('other')
        self.city.mkdir()
        with self.assertRaises(ValueError):
            self.register()


if __name__ == '__main__':
    unittest.main()
