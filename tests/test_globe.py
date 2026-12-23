import unittest

import numpy as np

import globe


class GlobeTest(unittest.TestCase):
    def test_pixel_centers(self):
        rows = globe.latitude(np.arange(256), 256)
        self.assertTrue((np.diff(rows) < 0).all())
        # The first row samples the center, half a pixel below 85.051129°.
        self.assertAlmostEqual(rows[0], 84.99010018, places=7)
        np.testing.assert_allclose(rows, -rows[::-1])

    def test_measurement_pyramid(self):
        # Both snow and deep water would overflow a narrow accumulator.
        for dtype, value in [(np.uint8, 255), (np.int16, -10800), (np.int16, 8800)]:
            reduced = globe.halve(np.full((4, 6), value, dtype))
            self.assertEqual(reduced.dtype, dtype)
            np.testing.assert_array_equal(reduced, np.full((2, 3), value))
        values = np.array([[-12, -8, 0, 40], [0, 0, 20, 20]], dtype=np.int16)
        np.testing.assert_array_equal(globe.halve(values), [[-5, 20]])

    def test_directional_relief(self):
        y, x = np.mgrid[-20:21, -20:21]
        slope, ridge = globe.shade((4000 - 8*(x*x + y*y)).astype('float32'), 1)
        self.assertGreater(slope[14, 14], 0)
        self.assertAlmostEqual(slope[14, 14], -slope[26, 26], places=5)
        self.assertGreater(ridge[20, 20], 0)

    def test_no_tile_seams(self):
        n = 128
        rng = np.random.default_rng(9)
        data = {k: rng.integers(0, 256, (n, n), dtype=np.uint8)
                for k in ('r', 'g', 'b', 'lights', 'land')}
        data['height'] = rng.integers(-8000, 7000, (n, n), dtype=np.int16)
        full = globe.paint(data, 0, 0, n)
        # Changing tile cuts cannot change slopes, light halos or coastlines.
        for y in range(2):
            for x in range(2):
                for tile, expected in zip(globe.paint(data, x, y, n//2), full):
                    np.testing.assert_array_equal(
                        tile, expected[:, y*64:(y+1)*64, x*64:(x+1)*64])
        # Rotate the dateline through the middle of a tile.
        shifted = {k: np.roll(a, 37, axis=1) for k, a in data.items()}
        for expected, actual in zip(full, globe.paint(shifted, 0, 0, n)):
            np.testing.assert_array_equal(actual, np.roll(expected, 37, axis=2))

    def test_water_and_observed_lights(self):
        n = 96
        data = {k: np.zeros((n, n), dtype=np.uint8) for k in ('r', 'g', 'b', 'lights', 'land')}
        data['height'] = np.full((n, n), -5200, dtype=np.int16)
        data['height'][:, :48] = -20
        data['lights'][48, 15] = 208
        day, night = globe.paint(data, 0, 0, n)
        self.assertGreater(day[1, 48, 15], day[1, 48, 78])
        self.assertGreater(night[0, 48, 15], 180)
        # The offshore water stays dark blue, well below the city glow.
        self.assertLess(night[0, 48, 78], 20)
        self.assertGreater(night[2, 48, 78], night[0, 48, 78]+40)

    def test_illustrated_palette(self):
        n = 96
        data = {k: np.zeros((n, n), dtype=np.uint8) for k in ('r', 'g', 'b', 'lights')}
        data['land'] = np.full((n, n), 255, dtype=np.uint8)
        data['height'] = np.zeros((n, n), dtype=np.int16)
        # Dark vegetation, warm dry land and polar ice from the source image.
        for key, colors in zip('rgb', [(20, 186, 235), (54, 134, 240), (22, 80, 246)]):
            data[key][:] = np.repeat(colors, n//3)
        day, night = globe.paint(data, 0, 0, n)
        self.assertGreater(day[1, 48, 16], day[0, 48, 16]+55)
        self.assertGreater(day[0, 48, 48], day[2, 48, 48]+75)
        self.assertGreater(day[:, 48, 80].min(), 230)
        self.assertGreater(night[2, 48, 80], night[2, 48, 16]+60)


if __name__ == '__main__':
    unittest.main()
