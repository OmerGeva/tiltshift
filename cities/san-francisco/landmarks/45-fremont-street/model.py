"""45 Fremont Street. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal

PLACE = {'name': '45 Fremont Street',
 'at': [-122.39715467, 37.79124615],
 'angle': 134.721,
 'group': 'building',
 'order': 75,
 'view': [0, 0, 80.4, 17.45, 44, 60],
 'detail': 54,
 'replace': [[[-23.45, -18.88], [23.37, -18.84], [23.45, 18.88], [-23.39, 18.89]]]}
LEVELS = [[0, 90.0, [[-23.45, -18.88], [23.37, -18.84], [23.45, 18.88], [-23.39, 18.89]], []],
 [90.0, 145,
  [[-18.86, 8.91], [-23.4, 10.03], [-23.44, -16.86], [-21.41, -18.89], [6.39, -18.86], [5.17, -9.79],
   [8.64, -6.41], [19.8, -8.43], [18.2, -14.6], [11.1, -16.1], [12.33, -18.85], [21.46, -18.84],
   [23.37, -16.93], [23.44, 16.86], [21.41, 18.89], [18.4, 16.88], [18.96, 8.92], [8.14, 9.09],
   [5.11, 18.89], [1.1, 17.65], [2.33, 13.54], [-0.93, 8.95]],
  []]]


def build(m):
    H = 145
    wall = curtain('a6b6ba')
    roof = metal('afaaa0')
    edge = metal('dbd7c9')
    lobby = glass('435968')
    band = metal('c3c6bb')
    for lo, hi, plan, holes in LEVELS:
        m.sides(plan, lo if lo else -3, plan, hi, wall)
        for hole in holes:
            m.sides(hole, lo, hole, hi, wall)
        m.cap(plan, hi, roof, holes)
        height = hi - lo
        for a, b in edges(plan):
            x, y = a
            dx, dy = (b[0] - x, b[1] - y)
            length = hypot(dx, dy)
            if length < 2:
                continue
            nx, ny = (dy / length, -dx / length)

            def pane(start, end, z, h, c, offset=0.14):

                def point(t, v):
                    return (x + t * dx + offset * nx, y + t * dy + offset * ny, v)
                m.quad(point(start, z), point(end, z), point(end, z + h), point(start, z + h), c)
            pane(0, 1, hi - 0.69, 0.72, edge, 0.23)
            if not lo and height > 5 and (length > 6):
                pane(0.05, 0.95, 0.55, 3.3, lobby)
                if length > 22:
                    pane(0.38, 0.62, 3.92, 0.47, lit('ffda99'), 0.37)
            if length < 3 or height < 5:
                continue
            if False and length > 20:
                for level in range(3):
                    z = lo + level * height / 3
                    for s in (0, 1):
                        m.beam((x + dx * s + nx * 0.4, y + dy * s + ny * 0.4, z), (x + dx * (1 - s) + nx * 0.4, y + dy * (1 - s) + ny * 0.4, z + height / 3), 0.53, edge)
            if not m.detail:
                continue
            count = max(1, round(length / 2.5))
            for u in range(count):
                pane(u / count, (u + 0.3) / count, lo + 4, height - 4.7, edge, 0.26)
            if length > 8:
                floors = max(1, round(height / 3.3))
                for f in range(1, floors, 4):
                    pane(0, 1, lo + f * height / floors, 0.42, band, 0.18)
    m.box(-0.0, 1.25, H, 9.62, 5.96, 5, metal('828b8d'))
    if m.detail:
        for i in (-1, 1):
            m.column(-0.0 + i * 2.4, 1.25, H + 5, 1.44, 0.85, metal('586569'))
