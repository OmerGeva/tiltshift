"""War Memorial Veterans Building. Local measurements in metres. See source.json."""
from math import hypot
from art import ashlar, edges, glass, lit, metal, window

PLACE = {'name': 'War Memorial Veterans Building',
 'at': [-122.42102011, 37.77954576],
 'angle': 8.898,
 'group': 'attraction',
 'order': 29,
 'view': [0, 0, 16.7, 18.08, 54, 23],
 'detail': 54,
 'replace': [[[33.63, 36.41], [20.74, 36.03], [19.35, 34.49], [19.59, 30.31], [16.78, 27.88],
              [-39.21, 27.66], [-42.72, 26.67], [-42.73, 23.38], [-43.75, 21.95], [-42.73, -27.69],
              [-39.06, -28.49], [16.95, -28.26], [19.7, -30.8], [19.68, -34.81], [20.99, -36.09],
              [35.27, -36.3], [36.76, -34.93], [37.01, -30.04], [40.7, -28.24], [40.89, -26.16],
              [42.4, -26.04], [42.49, -24.61], [43.75, -24.62], [43.75, 24.4], [42.13, 24.44],
              [42.1, 25.75], [40.62, 25.98], [40.39, 28.02], [36.58, 29.67], [36.49, 34.42]]]}
LEVELS = [[0, 28.4,
  [[33.63, 36.41], [20.74, 36.03], [19.59, 30.31], [16.78, 27.88], [-42.72, 26.67], [-42.73, -27.69],
   [16.95, -28.26], [19.7, -30.8], [20.99, -36.09], [35.27, -36.3], [37.01, -30.04], [43.75, -24.62],
   [43.75, 24.4], [36.58, 29.67], [36.49, 34.42]],
  []],
 [28.4, 38,
  [[-33.6, 22.65], [-39.1, 21.88], [-33.91, 17.61], [-38.9, -1.1], [-36.4, -11.4], [-17.65, -17.5],
   [-18.64, -21.09], [-38.9, -18.6], [-41.4, -21.4], [-38.9, -23.9], [21.36, -25.16], [25.15, -31.4],
   [28.9, -27.65], [29.22, -19.22], [40.15, -17.65], [40.15, 10.15], [33.9, 17.65], [18.86, 13.91],
   [7.35, 15.15], [-2.61, 11.41], [-11.1, 16.4], [-20.97, 15.73], [-20.61, 19.66], [-13.6, 19.85],
   [-9.85, 23.6], [-11.1, 26.4], [-27.65, 22.65], [-28.54, 15.17], [-33.41, 15.64]],
  [[[8.9, 2.5], [9.58, 12.27], [27.27, 9.17], [26.67, 1.48]],
   [[13.9, -17.5], [7.7, -9.07], [9.3, -2.9], [27.1, -6.8], [25.78, -12.03], [18.6, -14.85],
    [19.45, -18.35]],
   [[-31.1, -6.25], [-30.91, 9.36], [-27.39, 11.09], [-24.38, 8.4], [-21.86, 12.16], [-18.14, 12.16],
    [-20.34, -5.61]]]]]


def build(m):
    wall = ashlar('cec5b3')
    roof = metal('afaaa0')
    edge = metal('dbd7c9')
    lobby = glass('435968')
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
            cols = max(1, round(length / 5.6))
            rows = max(1, round((height - 4) / 4.14))
            for row in range(rows):
                z = lo + 4.5 + row * (height - 4) / rows
                for col in range(cols):
                    pane((col + 0.2) / cols, (col + 0.8) / cols, z, (height - 5) / rows * 0.63, window('536772'))
            for col in range(cols):
                pane(col / cols, (col + 0.12) / cols, lo + 3.9, height - 4.7, edge, 0.34)
            pane(0, 1, hi - 2, 0.55, edge, 0.31)
