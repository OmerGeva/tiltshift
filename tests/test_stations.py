import json
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'compiler'))
from stations import AGENCIES, merge, nearby, pick, served  # noqa: E402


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
        out = merge([('23 St', -73.9928, 40.7429, '', {'eb6800'}), ('23 St', -73.9930, 40.7429, '', {'f6bc26'}),
                     ('23 St', -73.9924, 40.7429, '', {'f6bc26'}), ('23 St', -73.9969, 40.7450, '', {'0062cf'})])
        self.assertEqual(out, [['23 St', -73.9969, 40.745, {'0062cf'}],
                               ['23 St', -73.9928, 40.7429, {'eb6800', 'f6bc26'}]],
                         'a real platform marks the station, not the average')

    def test_neighbors_with_one_name_stay_apart(self):
        # Rector St on the R and on the 1 are 49 m apart, without a transfer.
        out = merge([('Rector St', -74.0130, 40.7072, '22', {'f6bc26'}), ('Rector St', -74.0135, 40.7075, '329', {'d82233'})])
        self.assertEqual(len(out), 2)

    def test_colors_come_from_the_lines_that_stop(self):
        lines = {'2': ('d82233', []), 'Q': ('f6bc26', []), 'GS': ('7c858c', [])}
        self.assertEqual(served('902N', lines, {'902': ('611', ['S'])}), ('611', {'7c858c'}))
        self.assertEqual(served('R01', lines, {'R01': ('1', ['Q'])}), ('1', {'f6bc26'}))
        tracks = {'RED': ('c80f2d', [[[-77, 38.9], [-77.1, 38.9]]]), 'BLUE': ('009cde', [[[-77, 38.91], [-77.1, 38.91]]])}
        self.assertEqual(nearby('stations', -77.05, 38.9005, tracks), {'c80f2d'})

    def test_the_file_covers_every_city(self):
        cities = json.loads((ROOT/'site/ui/stations.json').read_text())
        self.assertEqual(set(cities), set(AGENCIES))
        for stops in cities.values():
            self.assertTrue(stops)
            self.assertEqual(len({tuple(s) for s in stops}), len(stops))
            for stop in stops:
                self.assertTrue(stop[3:], stop[0]+' has no line')
                self.assertTrue(all(re.fullmatch('[0-9a-f]{6}', c) for c in stop[3:]), stop)
        # Two stations a block apart, each with its own line.
        colors = [s[3:] for s in cities['new-york'] if s[0] == '23 St']
        self.assertIn(['d82233'], colors)
        self.assertIn(['0062cf'], colors)


if __name__ == '__main__':
    unittest.main()
