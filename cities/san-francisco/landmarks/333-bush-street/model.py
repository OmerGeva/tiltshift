"""333 Bush Street. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal

PLACE = {'name': '333 Bush Street',
 'at': [-122.40306925, 37.7906118],
 'angle': 9.375,
 'group': 'building',
 'order': 68,
 'view': [0, 0, 83.7, 17.41, 44, 60],
 'detail': 54,
 'replace': [[[13.8, 20.82], [-13.6, 20.67], [-13.96, 16.39], [-18.13, 16.22], [-18.36, 11.74],
              [-22.91, 11.7], [-22.84, -11.33], [-18.31, -11.43], [-18.45, -15.78], [-13.82, -16.08],
              [-13.64, -20.54], [13.75, -20.85], [13.72, -16.18], [18.43, -16.14], [18.39, -11.76],
              [23.09, -11.72], [23.0, 11.25], [18.44, 11.32], [18.51, 15.79], [13.83, 15.87]]]}
LEVELS = [[0, 102.0,
  [[13.8, 20.82], [-13.6, 20.67], [-13.96, 16.39], [-18.13, 16.22], [-18.36, 11.74], [-22.91, 11.7],
   [-22.84, -11.33], [-18.31, -11.43], [-18.45, -15.78], [-13.82, -16.08], [-13.64, -20.54],
   [13.75, -20.85], [13.72, -16.18], [18.43, -16.14], [18.39, -11.76], [23.09, -11.72], [23.0, 11.25],
   [18.44, 11.32], [18.51, 15.79], [13.83, 15.87]],
  []],
 [102.0, 151,
  [[-18.9, -7.65], [-4.66, -20.71], [6.4, -20.15], [18.9, -7.65], [18.9, 5.15], [5.59, 20.88],
   [-3.42, 20.69], [-18.9, 6.4]],
  []]]


def build(m):
    H = 151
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
            if length > 8:
                floors = max(1, round(height / 3.93))
                for f in range(1, floors, 1):
                    pane(0, 1, lo + f * height / floors, 0.42, band, 0.18)
    m.box(0.0, -1.25, H, 20.0, 12.4, 2, metal('828b8d'))
    if m.detail:
        for i in (-1, 1):
            m.column(0.0 + i * 5.0, -1.25, H + 2, 3.0, 0.85, metal('586569'))
