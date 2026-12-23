"""Cathedral of Saint Mary of the Assumption. Local measurements in metres. See source.json."""
from math import cos, sin, pi
from art import ashlar, glass, metal, alabaster

PLACE = {'name': 'Cathedral of Saint Mary of the Assumption',
 'at': [-122.42536804, 37.78423887],
 'angle': 9.187,
 'group': 'attraction',
 'order': 28,
 'view': [0, 0, 33.9, 17.35, 54, 23],
 'detail': 54,
 'replace': [[[37.37, -38.12], [38.25, -9.84], [65.51, -9.82], [65.38, 8.63], [38.24, 8.79],
              [38.4, 38.61], [-39.62, 38.61], [-39.75, 8.76], [-65.51, 8.73], [-65.33, -9.6],
              [-38.78, -8.35], [-38.8, -37.82]]]}


def build(m):
    stone = ashlar('e4d6bb')
    trim = metal('d7d5c9')
    m.box(0, 0, -2, 74, 74, 14, stone)
    count = 14 if m.detail else 6
    for i in range(4):
        a = pi * i / 2

        def point(u, v):
            x, y = (u * 36, v * 36)
            return (x * cos(a) - y * sin(a), x * sin(a) + y * cos(a), 12 + 52 * (1 - u) * (1 - v) + 22 * u * v)
        for u in range(count):
            for v in range(count):
                m.quad(*[point((u + x) / count, (v + y) / count) for x, y in [(0, 0), (1, 0), (1, 1), (0, 1)]], alabaster('ece7d9'))
        m.beam(point(0, 0), point(1, 0), 1, glass('709bb1'))
        for j in range(count):
            p = point(1,j/count)
            q = point(1,(j+1)/count)
            m.quad((*p[:2],12),(*q[:2],12),q,p,stone)
            p = point(j/count,1)
            q = point((j+1)/count,1)
            m.quad((*q[:2],12),(*p[:2],12),p,q,stone)
    m.column(0, 0, 64, 0.56, 13, trim)
    m.box(0, 0, 73, 7, 1, 1, trim)
