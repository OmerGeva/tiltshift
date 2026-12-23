"""The Harrison. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal

PLACE = {'name': 'The Harrison',
 'at': [-122.39205035, 37.78639815],
 'angle': 135.367,
 'group': 'building',
 'order': 62,
 'view': [0, 0, 72.6, 17.37, 54, -103],
 'detail': 54,
 'replace': [[[-18.91, 11.74], [-19.23, -13.13], [-13.61, -13.19], [-13.62, -14.97], [-2.59, -16.08],
              [6.72, -15.91], [19.23, -12.67], [19.23, 7.11], [16.71, 7.97], [16.86, 16.02],
              [-12.29, 14.6], [-12.48, 12.3]]]}
LEVELS = [[0, 106.9,
  [[-18.91, 11.74], [-19.23, -13.13], [-13.61, -13.19], [-13.62, -14.97], [-2.59, -16.08], [6.72, -15.91],
   [19.23, -12.67], [19.23, 7.11], [16.71, 7.97], [16.86, 16.02], [-12.29, 14.6], [-12.48, 12.3]],
  []],
 [106.9, 165,
  [[-13.9, -12.65], [-10.37, -15.3], [-3.6, -15.15], [-6.1, -11.25], [-3.86, -6.41], [5.85, -8.05],
   [2.35, -13.6], [3.41, -15.97], [13.9, -13.9], [17.65, -10.15], [19.23, 4.64], [13.9, 8.9],
   [-0.15, 10.15], [-8.9, 7.65], [-16.4, 0.15], [-16.4, -5.15]],
  []]]


def build(m):
    H = 165
    wall = curtain('6795ac')
    roof = metal('afaaa0')
    edge = metal('b6d1dc')
    lobby = glass('435968')
    band = metal('637581')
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
            if length > 8:
                floors = max(1, round(height / 3.72))
                for f in range(1, floors, 1):
                    pane(0, 1, lo + f * height / floors, 0.42, band, 0.18)
    m.box(1.03, -2.5, H, 5.79, 3.59, 4, metal('828b8d'))
    if m.detail:
        for i in (-1, 1):
            m.column(1.03 + i * 1.45, -2.5, H + 4, 0.87, 0.85, metal('586569'))
