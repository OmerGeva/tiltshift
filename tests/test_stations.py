import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'compiler'))
from stations import AGENCIES, merge, pick  # noqa: E402


def row(name, stop_type, location_type=''):
    return dict(stop_name=name, stop_type=stop_type, location_type=location_type)


class Stations(unittest.TestCase):
    def test_only_stations_are_selected(self):
        self.assertEqual(pick('stations', row('Park Street', '0;1', '1')), 'Park Street')
        self.assertIsNone(pick('stations', row('Park Street', '0', '0')))
        self.assertIsNone(pick('stations', row('Walnut St', '2', '1')))
        self.assertEqual(pick('platforms', row('34 St-Penn Station', '1')), '34 St-Penn Station')
        self.assertIsNone(pick('platforms', row('Elevator', '1', '2')))
        self.assertIsNone(pick('platforms', row('Broadway', '3')))
        self.assertEqual(pick('short', row('Downtown Station', '0', '0')), 'Downtown')

    def test_muni_keeps_the_underground(self):
        for name, want in (('Metro Castro Station/Outbound', 'Castro'), ('West Portal Station', 'West Portal'),
                           ('Yerba Buena/Moscone Station Northbound', 'Yerba Buena/Moscone'),
                           ('San Jose Ave/Glen Park Station', None), ('17th St & Noe St', None)):
            self.assertEqual(pick('muni', row(name, '0')), want)

    def test_platforms_merge_only_nearby(self):
        out = merge([('23 St', -73.9928, 40.7429), ('23 St', -73.9930, 40.7429), ('23 St', -73.9969, 40.7450)])
        self.assertEqual(out, [['23 St', -73.9969, 40.745], ['23 St', -73.9929, 40.7429]])

    def test_the_file_covers_every_city(self):
        cities = json.loads((ROOT/'site/ui/stations.json').read_text())
        self.assertEqual(set(cities), set(AGENCIES))
        for stops in cities.values():
            self.assertTrue(stops)
            self.assertEqual(len({tuple(s) for s in stops}), len(stops))


if __name__ == '__main__':
    unittest.main()
