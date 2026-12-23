"""The Infinity II. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal

PLACE = {'name': 'The Infinity II',
 'at': [-122.3906231, 37.78942794],
 'angle': 134.563,
 'group': 'building',
 'order': 82,
 'view': [0, 0, 56.3, 17.68, 54, -103],
 'detail': 54,
 'replace': [[[18.21, -13.08], [18.16, -10.89], [16.57, -10.91], [17.29, -5.84], [15.55, 0.75],
              [17.24, 5.53], [17.15, 8.38], [18.23, 8.39], [18.16, 10.58], [16.6, 10.58], [12.15, 15.87],
              [7.39, 17.31], [0.45, 15.6], [-4.78, 17.0], [-9.35, 16.82], [-14.07, 14.36],
              [-16.59, 10.44], [-18.18, 10.43], [-15.28, -2.45], [-17.33, -6.49], [-16.33, -11.3],
              [-18.23, -11.32], [-18.16, -13.52], [-14.96, -13.48], [-8.65, -17.27], [0.51, -15.61],
              [6.32, -17.27], [11.46, -16.23], [15.31, -13.12]]]}
LEVELS = [[0, 128,
  [[18.21, -13.08], [18.16, -10.89], [16.57, -10.91], [17.29, -5.84], [15.55, 0.75], [18.16, 10.58],
   [16.6, 10.58], [12.15, 15.87], [7.39, 17.31], [0.45, 15.6], [-4.78, 17.0], [-9.35, 16.82],
   [-14.07, 14.36], [-16.59, 10.44], [-18.18, 10.43], [-15.28, -2.45], [-17.33, -6.49], [-16.33, -11.3],
   [-18.23, -11.32], [-18.16, -13.52], [-14.96, -13.48], [-8.65, -17.27], [0.51, -15.61], [6.32, -17.27],
   [11.46, -16.23], [15.31, -13.12]],
  []]]


def build(m):
    H = 128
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
    m.box(0.17, -0.85, H, 18.31, 11.35, 4, metal('828b8d'))
    if m.detail:
        for i in (-1, 1):
            m.column(0.17 + i * 4.58, -0.85, H + 4, 2.75, 0.85, metal('586569'))
