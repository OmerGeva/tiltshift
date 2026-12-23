"""Castro Theatre. Local measurements in metres. See source.json."""
from math import hypot
from art import ashlar, edges, glass, lit, metal, window

PLACE = {'name': 'Castro Theatre',
 'at': [-122.43473784, 37.76201744],
 'angle': 179.836,
 'group': 'attraction',
 'order': 21,
 'view': [0, 0, 11.6, 18.88, 44, 60],
 'detail': 54,
 'replace': [[[-3.9, 15.3], [-3.68, 12.56], [-13.66, 11.74], [-13.86, 14.08], [-19.0, 13.73],
              [-19.27, 11.49], [-19.55, 17.05], [-25.44, 16.74], [-23.37, 0.3], [-25.63, 0.13],
              [-25.39, -3.27], [-23.09, -3.1], [-22.18, -14.11], [-16.93, -13.85], [-16.57, -15.59],
              [-11.75, -15.34], [-11.26, -13.28], [7.48, -11.73], [7.68, -14.29], [0.16, -14.87],
              [0.32, -17.05], [7.93, -16.46], [7.78, -14.45], [23.03, -13.05], [22.18, -11.18],
              [23.05, -10.91], [22.55, -4.58], [24.7, -4.37], [23.34, -3.94], [25.63, -2.06],
              [24.96, 7.01], [21.58, 8.73], [22.48, 8.79], [22.13, 13.68], [21.12, 13.61],
              [20.08, 17.05]]]}
LEVELS = [[0, 18.0,
  [[-3.9, 15.3], [-3.68, 12.56], [-13.66, 11.74], [-13.86, 14.08], [-19.0, 13.73], [-19.27, 11.49],
   [-19.55, 17.05], [-25.44, 16.74], [-23.37, 0.3], [-25.63, 0.13], [-25.39, -3.27], [-23.09, -3.1],
   [-22.18, -14.11], [-16.93, -13.85], [-16.57, -15.59], [-11.75, -15.34], [-11.26, -13.28],
   [7.48, -11.73], [7.68, -14.29], [0.16, -14.87], [0.32, -17.05], [7.93, -16.46], [7.78, -14.45],
   [23.03, -13.05], [22.18, -11.18], [23.05, -10.91], [22.55, -4.58], [24.7, -4.37], [23.34, -3.94],
   [25.63, -2.06], [24.96, 7.01], [21.58, 8.73], [22.48, 8.79], [22.13, 13.68], [21.12, 13.61],
   [20.08, 17.05]],
  []],
 [18.0, 21, [[-11.4, 5.15], [-15.15, 0.15], [-12.65, -3.9], [1.4, -2.65], [3.9, 0.15]], []],
 [18.0, 21,
  [[18.47, 11.77], [17.27, 2.08], [12.15, -4.38], [19.6, -8.05], [19.83, -13.39], [22.69, -11.14],
   [22.55, -4.58], [23.62, -4.39], [23.9, -2.35], [19.07, 16.98], [2.35, 13.9], [6.1, 9.85],
   [11.04, 13.58]],
  []]]


def build(m):
    wall = ashlar('dfad86')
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
            rows = max(1, round((height - 4) / 3.51))
            for row in range(rows):
                z = lo + 4.5 + row * (height - 4) / rows
                for col in range(cols):
                    pane((col + 0.2) / cols, (col + 0.8) / cols, z, (height - 5) / rows * 0.63, window('536772'))
    m.box(25, 0, 5, 4, 15, 2, metal('8d4240'))
    m.box(26, 0, 7, 2, 2, 15, lit('f6ac69'))
    m.box(27.1, 0, 7.3, 0.24, 1.5, 14.3, metal('973e31'))
