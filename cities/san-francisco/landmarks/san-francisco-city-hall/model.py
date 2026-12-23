"""San Francisco City Hall. Local measurements in metres. See source.json."""
from math import cos, sin, pi, tau
from art import ashlar, brass, glass, lit, lit_stone, metal

PLACE = {'name': 'San Francisco City Hall',
 'at': [-122.41924033, 37.77927574],
 'angle': 99.232,
 'group': 'attraction',
 'order': 5,
 'view': [0, 0, 40.0, 17.28, 54, -67],
 'detail': 54,
 'replace': [[[60.11, -44.95], [60.42, -43.02], [63.38, -41.27], [63.49, -23.69], [61.66, -23.54],
              [61.88, 19.82], [63.68, 19.9], [63.62, 38.0], [60.21, 39.33], [60.18, 41.62],
              [58.31, 41.65], [58.31, 42.46], [48.01, 42.52], [48.0, 41.63], [15.5, 41.73],
              [15.53, 43.47], [14.44, 43.44], [12.23, 46.06], [12.22, 49.09], [-12.28, 49.07],
              [-12.8, 44.74], [-15.48, 43.42], [-15.48, 41.82], [-58.39, 42.7], [-58.39, 41.94],
              [-60.18, 41.94], [-60.23, 40.48], [-62.23, 38.51], [-63.62, 38.49], [-63.68, 20.5],
              [-62.18, 20.43], [-62.01, -22.8], [-63.65, -22.88], [-63.68, -41.35], [-60.41, -43.16],
              [-60.33, -44.62], [-15.69, -44.8], [-15.7, -46.26], [-12.44, -46.29], [-12.44, -49.02],
              [7.96, -49.08], [12.15, -49.09], [12.15, -46.45], [15.16, -46.47], [15.17, -44.87]]]}


def build(m):
    stone = ashlar('e4d6bb')
    trim = metal('d7d5c9')
    for s in (-1, 1):
        m.box(s * 47, 0, -2, 32, 86, 29, stone)
        m.box(s * 47, 0, 27, 33, 87, 2, trim)
        m.box(0, s * 32, -2, 62, 23, 29, stone)
        m.box(0, s * 32, 27, 62, 24, 2, trim)
        for x in range(-57, 60, 5):
            for z in (5, 14):
                m.box(x, s * 43.62, z, 2.5, 0.28, 7, glass('646c73'))
        m.box(0, s * 36, 0, 44, 22, 5, trim)
        for x in range(-18, 19, 4):
            m.column(x, s * 46, 5, 1.1, 20, stone, 10)
        m.box(0, s * 44, 25, 45, 9, 3, stone)
        m.tri((-22, s * 48.6, 28), (22, s * 48.6, 28), (0, s * 48.6, 35), stone)
    m.box(0, 0, -2, 42, 44, 34, stone)
    for z, r, h, c in [(32, 21, 4, trim), (36, 17, 15, stone), (51, 19, 2, trim), (53, 16, 5, stone)]:
        m.column(0, 0, z, r, h, c, 32)
    for i in range(32):
        a = i * tau / 32
        m.column(18 * cos(a), 18 * sin(a), 36, 0.85, 15, lit_stone('ead8b4'), 8)
    m.dome(0, 0, 58, 16, 21, metal('65817c'), 32 if m.detail else 20)
    m.column(0, 0, 78, 3, 7, brass('d8ad57'))
    m.dome(0, 0, 85, 3, 3, brass('edc266'))
    m.column(0, 0, 88, 0.5, 4, lit('ffd775'))
    if m.detail:
        for i in range(16):
            a = i * tau / 16
            m.rail([(16.2 * cos(t) * cos(a), 16.2 * cos(t) * sin(a), 58 + 21.2 * sin(t)) for t in [k * pi / 18 for k in range(10)]], 0.18, brass('d0ab64'))
