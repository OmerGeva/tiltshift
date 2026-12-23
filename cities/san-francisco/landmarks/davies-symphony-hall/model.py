"""Davies Symphony Hall. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal

PLACE = {'name': 'Davies Symphony Hall',
 'at': [-122.42065498, 37.77766101],
 'angle': 8.968,
 'group': 'attraction',
 'order': 23,
 'view': [0, 0, 13.6, 17.83, 54, 23],
 'detail': 54,
 'replace': [[[-28.24, 34.43], [-28.26, 33.46], [-23.29, 33.65], [-23.41, -8.37], [-57.79, -8.43],
              [-59.13, -9.88], [-59.13, -40.6], [-58.01, -41.96], [58.13, -41.71], [58.06, -26.87],
              [59.01, -21.67], [56.4, -18.36], [52.78, -17.52], [52.1, 5.23], [50.14, 11.84],
              [46.33, 18.77], [41.43, 24.26], [36.09, 28.74], [27.7, 32.52], [16.65, 33.93],
              [1.32, 33.77], [0.37, 37.5], [-3.47, 40.13], [-3.47, 42.04], [-28.12, 42.04],
              [-28.12, 38.14], [-25.29, 38.14], [-25.33, 34.7]]]}
LEVELS = [[0, 12.6,
  [[-28.24, 34.43], [-23.29, 33.65], [-23.41, -8.37], [-57.79, -8.43], [-59.13, -9.88], [-58.01, -41.96],
   [58.13, -41.71], [59.01, -21.67], [56.4, -18.36], [52.78, -17.52], [52.1, 5.23], [46.33, 18.77],
   [41.43, 24.26], [27.7, 32.52], [1.32, 33.77], [-3.47, 42.04], [-28.12, 42.04], [-28.12, 38.14],
   [-25.29, 38.14], [-25.33, 34.7]],
  []],
 [12.6, 18.0,
  [[-22.35, -7.35], [-57.79, -8.43], [-59.13, -9.88], [-58.01, -41.96], [-21.73, -42.03],
   [-19.85, -40.15], [-18.86, -23.91], [-13.05, -25.4], [-2.65, -36.4], [14.89, -30.16], [56.4, -30.15],
   [59.11, -23.61], [58.03, -19.82], [52.78, -17.52], [52.9, -1.63], [50.14, 11.84], [41.43, 24.26],
   [27.7, 32.52], [1.32, 33.77], [-3.47, 41.19], [-8.9, 40.15], [-11.4, 37.65], [-11.41, -5.11],
   [-15.28, -15.52], [-19.6, -15.7]],
  []],
 [18.0, 31,
  [[-17.65, -21.4], [-2.65, -36.4], [14.89, -30.16], [51.4, -30.15], [53.9, -27.65], [52.9, -1.63],
   [50.14, 11.84], [46.33, 18.77], [36.09, 28.74], [27.7, 32.52], [-8.9, 33.9], [-11.4, 31.4],
   [-11.41, -5.11]],
  []]]


def build(m):
    H = 31
    wall = curtain('7b939a')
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
            count = max(1, round(length / 3.85))
            for u in range(count):
                pane(u / count, (u + 0.3) / count, lo + 4, height - 4.7, edge, 0.26)
            if length > 8:
                floors = max(1, round(height / 3.93))
                for f in range(1, floors, 4):
                    pane(0, 1, lo + f * height / floors, 0.42, band, 0.18)
    m.box(20.06, 5.11, H, 20.0, 12.4, 5, metal('828b8d'))
    if m.detail:
        for i in (-1, 1):
            m.column(20.06 + i * 5.0, 5.11, H + 5, 3.0, 0.85, metal('586569'))
