"""Source checks for lots. No recipe execution or network access."""
from copy import deepcopy
from datetime import date
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'compiler'))
from provenance import LOT_SURVEYS, register, data_source


class LotSurveys(unittest.TestCase):
    def check_register(self, city, key, item):
        root = Path(self.tmp.name)/city
        root.mkdir(exist_ok=True)
        doc = dict(version=1, city=city, checked=date.today().isoformat(),
                   scope="Placement for a single public building.",
                   datasets={key: dict(item, use="Position and footprint")})
        (root/'source.json').write_text(json.dumps(doc))
        return register(root)

    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def test_credit_and_snapshot(self):
        for key, (city, item) in LOT_SURVEYS.items():
            with self.subTest(key=key):
                datasets = self.check_register(city+'-tower', key, item)
                entry = data_source(datasets, key, "Record 125", "Position")
                self.assertEqual(entry['credit'], item['credit'])
                self.assertEqual(entry['termsUrl'], item['termsUrl'])
                for field in item:
                    bad = deepcopy(item)
                    bad[field] = {'other': '0'*64} if field == 'sha256' else 'https://wrong.org'
                    with self.assertRaises(ValueError):
                        self.check_register(city+'-tower', key, bad)
                with self.assertRaises(ValueError):
                    self.check_register('elsewhere', key, item)
                with self.assertRaises(ValueError):
                    self.check_register(city+'-tower', key+'-unknown', item)
