"""Asian Art Museum. Local measurements in metres. See source.json."""
from math import hypot
from art import ashlar, edges, glass, lit, metal, window

PLACE = {'name': 'Asian Art Museum',
 'at': [-122.41598449, 37.7802871],
 'angle': 9.203,
 'group': 'attraction',
 'order': 24,
 'view': [0, 0, 13.2, 17.97, 54, 23],
 'detail': 54,
 'replace': [[[10.77, 27.2], [-37.96, 27.29], [-38.69, 29.2], [-52.65, 28.44], [-52.58, -28.89],
              [-15.18, -28.19], [40.74, -29.2], [41.7, -28.43], [53.02, -28.46], [52.96, 10.72],
              [14.93, 10.82], [14.89, 16.05], [10.75, 16.01]]]}
LEVELS = [[0, 14.1,
  [[10.77, 27.2], [-52.65, 28.44], [-52.58, -28.89], [53.02, -28.46], [52.96, 10.72], [14.93, 10.82],
   [14.89, 16.05], [10.75, 16.01]],
  [[[52.7, -16.56], [52.67, -28.11], [41.7, -28.08], [41.68, -17.32]]]],
 [14.1, 24.5,
  [[-50.37, 28.93], [-52.66, 27.03], [-53.12, -10.6], [-52.71, -26.73], [-50.88, -29.17], [38.96, -29.17],
   [41.69, -27.12], [42.62, -17.32], [40.15, -14.85], [11.59, -13.11], [11.44, 16.02], [9.35, 27.2],
   [-37.96, 27.29], [-38.69, 29.2]],
  [[[-33.6, -13.75], [-32.61, -8.91], [-14.89, -8.91], [-12.66, -11.14], [-13.64, -14.84]],
   [[-31.1, 8.75], [-33.59, 11.14], [-31.57, 14.8], [-12.7, 14.07], [-14.68, 7.7]]]],
 [24.5, 30,
  [[-47.65, -26.4], [36.4, -27.65], [38.9, -19.85], [28.9, -16.1], [1.59, -15.61], [2.97, -10.47],
   [10.15, -7.65], [10.15, 6.4], [1.41, 11.14], [2.97, 17.03], [8.9, 18.6], [6.4, 26.4], [-47.65, 26.4],
   [-51.4, 17.65], [-51.4, -18.9]],
  [[[-33.02, -17.22], [-34.77, -10.83], [-29.17, -3.98], [-17.35, -3.9], [-14.85, 1.4], [-17.35, 3.9],
    [-29.36, 4.09], [-34.66, 14.36], [-18.86, 18.59], [-3.14, 15.91], [-2.84, 10.64], [-10.15, 6.4],
    [-10.15, -7.65], [-2.97, -11.72], [-2.84, -15.61]]]]]


def build(m):
    wall = ashlar('e7dcc6')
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
            cols = max(1, round(length / 4.0))
            rows = max(1, round((height - 4) / 4.14))
            for row in range(rows):
                z = lo + 4.5 + row * (height - 4) / rows
                for col in range(cols):
                    pane((col + 0.2) / cols, (col + 0.8) / cols, z, (height - 5) / rows * 0.63, window('536772'))
            for col in range(cols):
                pane(col / cols, (col + 0.12) / cols, lo + 3.9, height - 4.7, edge, 0.34)
            pane(0, 1, hi - 2, 0.55, edge, 0.31)
