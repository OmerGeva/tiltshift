"""St Regis Museum Tower. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal

PLACE = {'name': 'St Regis Museum Tower',
 'at': [-122.40138851, 37.78629749],
 'angle': 45.063,
 'group': 'building',
 'order': 73,
 'view': [0, 0, 82.0, 17.32, 44, 234],
 'detail': 54,
 'replace': [[[-6.06, 23.62], [-6.03, 24.65], [-31.44, 24.9], [-30.04, -19.22], [-6.19, -21.09],
              [-0.02, -19.71], [0.1, -24.9], [25.3, -22.7], [25.26, -17.3], [31.44, -17.19],
              [31.44, 23.29]]]}
LEVELS = [[0, 27.3,
  [[-6.06, 23.62], [-6.03, 24.65], [-31.44, 24.9], [-30.04, -19.22], [-6.19, -21.09], [-0.02, -19.71],
   [0.1, -24.9], [25.3, -22.7], [25.26, -17.3], [31.44, -17.19], [31.44, 23.29]],
  []],
 [27.3, 109.5,
  [[0.09, -24.41], [23.66, -22.89], [25.3, -21.25], [25.26, -17.3], [29.32, -17.23], [31.4, -15.15],
   [26.41, -5.11], [30.15, 2.35], [28.9, 13.9], [18.9, 22.65], [-5.15, 22.65], [-13.9, 13.9],
   [-12.65, -15.15], [-4.88, -20.8], [-0.02, -19.71]],
  []],
 [109.5, 148,
  [[-13.48, 4.19], [-10.62, -0.35], [-7.03, 5.78], [-4.22, 5.78], [-5.17, -12.71], [-7.65, -14.85],
   [-5.15, -17.65], [20.15, -17.65], [22.65, -7.35], [18.91, -2.39], [22.65, 1.1], [22.65, 15.15],
   [20.15, 17.65], [-1.4, 17.65], [-5.0, 13.9], [-11.4, 16.4]],
  []]]


def build(m):
    H = 148
    wall = curtain('97acb6')
    roof = metal('afaaa0')
    edge = metal('dbd7c9')
    lobby = glass('435968')
    band = metal('a9a39a')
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
            count = max(1, round(length / 3.85))
            for u in range(count):
                pane(u / count, (u + 0.18) / count, lo + 4, height - 4.7, edge, 0.26)
            if length > 8:
                floors = max(1, round(height / 3.93))
                for f in range(1, floors, 1):
                    pane(0, 1, lo + f * height / floors, 0.42, band, 0.18)
    m.box(8.69, 0.38, H, 13.13, 8.14, 3, metal('828b8d'))
    if m.detail:
        for i in (-1, 1):
            m.column(8.69 + i * 3.28, 0.38, H + 3, 1.97, 0.85, metal('586569'))
