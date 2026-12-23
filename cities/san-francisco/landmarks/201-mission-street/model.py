"""201 Mission Street. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal

PLACE = {'name': '201 Mission Street',
 'at': [-122.39443214, 37.79183414],
 'angle': 135.483,
 'group': 'building',
 'order': 84,
 'view': [0, 0, 70.4, 17.64, 44, 244],
 'detail': 54,
 'replace': [[[-20.58, -10.53], [-13.11, -10.53], [-13.1, -16.83], [20.6, -16.83], [20.56, 16.83],
              [-13.26, 16.83], [-13.25, 10.94], [-20.6, 10.94]]]}
LEVELS = [[0, 111.2,
  [[-20.58, -10.53], [-13.11, -10.53], [-13.1, -16.83], [20.6, -16.83], [20.56, 16.83], [-13.26, 16.83],
   [-13.25, 10.94], [-20.6, 10.94]],
  []],
 [111.2, 127,
  [[-8.9, -7.65], [-6.4, -10.15], [11.4, -10.15], [13.9, -7.65], [15.15, 10.15], [12.65, 12.65],
   [-6.4, 12.65], [-8.9, 10.15]],
  []]]


def build(m):
    H = 127
    wall = curtain('7294a2')
    roof = metal('afaaa0')
    edge = metal('dbd7c9')
    lobby = glass('435968')
    band = metal('afbbc1')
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
            count = max(1, round(length / 4.3))
            for u in range(count):
                pane(u / count, (u + 0.12) / count, lo + 4, height - 4.7, edge, 0.26)
            if length > 8:
                floors = max(1, round(height / 4.14))
                for f in range(1, floors, 1):
                    pane(0, 1, lo + f * height / floors, 0.42, band, 0.18)
    m.box(2.81, 1.25, H, 14.14, 8.76, 2, metal('828b8d'))
    if m.detail:
        for i in (-1, 1):
            m.column(2.81 + i * 3.53, 1.25, H + 2, 2.12, 0.85, metal('586569'))
