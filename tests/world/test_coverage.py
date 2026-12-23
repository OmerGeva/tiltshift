"""Run with python -m unittest discover -s tests/world."""
import base64
import gzip
from pathlib import Path
import struct
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'compiler'))
from world import preserve_roofs, trim


class SurveyTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.city = SimpleNamespace(id='sample', bounds=(-2048, -2048, 2048, 2048), out=Path(tmp.name))
        self.tiles = self.city.out/'3'
        self.tiles.mkdir()
        self.raw = np.full((16, 16), 255, np.uint8)
        # A ring of surveyed blocks around an empty park. The other
        # half of the catalog is just padding around an opposite shore.
        for j in range(-4, 4):
            for i in range(-4, 4):
                data = struct.pack('<4sBhh', b'BK01', 3, i, j)
                for dy in (0, 1):
                    for dx in (0, 1):
                        x, y = 2*i+dx+8, 2*j+dy+8
                        if 1 <= x <= 7 and 3 <= y <= 11 and (x in (1, 7) or y in (3, 11)):
                            data += struct.pack('<BBBBHhhH', 3, 0, 0, 1, 70,
                                                (2*dx-1)*2048, (2*dy-1)*2048, 0)
                (self.tiles/f'{i}_{j}.bkt').write_bytes(gzip.compress(data))

    def coverage(self):
        source = dict(width=16, height=16, values=base64.b64encode(self.raw).decode())
        models = [dict(position=[1408, 1408, 0], radius=360)]
        corrected = trim(self.city, source, models)
        self.assertEqual(corrected, trim(self.city, corrected, models))
        return np.frombuffer(base64.b64decode(corrected['values']), np.uint8).reshape(self.raw.shape)

    def test_enclosed_park_and_landmark_stay_but_empty_bank_opens(self):
        self.raw[4, 1] = 0
        field = self.coverage()
        self.assertTrue((field <= self.raw).all())
        self.assertGreater(field[7, 7], 95)
        self.assertGreater(field[7, 4], 95)
        self.assertGreater(field[13, 14], 95)
        self.assertEqual(field[7, 10], 0)

    def test_partial_build_is_not_a_survey_gap(self):
        (self.tiles/'-2_0.bkt').unlink()
        with self.assertRaises(FileNotFoundError):
            self.coverage()

    def test_shoreline_survives_but_does_not_enclose_missing_land(self):
        # A strip of water at the far edge of the empty bank. Coordinates
        # are delta encoded in four-metre units as in atlas.Packet.shape.
        header = struct.pack('<4sIII', b'BA01', 1, 0, 0)
        water = struct.pack('<BBHH8h', 1, 0, 1, 4, 256, -512, 256, 0, 0, 1024, -256, 0)
        (self.city.out/'overview.bka').write_bytes(gzip.compress(header+water))
        field = self.coverage()
        self.assertGreater(field[6, 13], 95)
        self.assertEqual(field[6, 10], 0)

    def test_roof_near_a_cell_corner_keeps_its_four_samples(self):
        old = np.full((4, 4), 255, np.uint8)
        field = np.zeros_like(old)
        field[1, 1] = 128
        corrected = preserve_roofs(old, field, np.array([[1.98], [1.98]]))
        self.assertTrue((corrected[1:3, 1:3] == 255).all())
        self.assertEqual(np.count_nonzero(corrected), 4)


if __name__ == '__main__':
    unittest.main()
