"""de Young Museum. Local measurements in metres. See source.json."""
from math import hypot
from art import ashlar, edges, glass, lit, metal, rectangle, window

PLACE = {'name': 'de Young Museum',
 'at': [-122.46869145, 37.77149861],
 'angle': 41.968,
 'group': 'attraction',
 'order': 12,
 'view': [0, 0, 19.4, 17.43, 54, -10],
 'detail': 54,
 'replace': [[[76.75, 37.6], [-23.54, 38.41], [-76.4, 37.62], [-76.29, -38.41], [-60.46, -38.32],
              [-60.46, -28.8], [-60.39, -38.36], [-27.15, -37.72], [68.65, -38.41], [68.62, -14.31],
              [52.76, -14.03], [30.76, -22.53], [15.21, -19.39], [15.22, -8.71], [30.2, -6.18],
              [52.76, -13.98], [68.62, -14.26], [68.61, 2.99], [30.75, 2.96], [-2.33, 9.03],
              [68.59, 9.49], [68.53, 23.35]]]}
LEVELS = [[0, 20,
  [[76.75, 37.6], [-76.4, 37.62], [-76.29, -38.41], [-60.46, -38.32], [-60.46, -28.8], [-60.39, -38.36],
   [68.65, -38.41], [68.62, -14.31], [52.76, -14.03], [30.76, -22.53], [15.21, -19.39], [15.22, -8.71],
   [30.2, -6.18], [52.76, -13.98], [68.62, -14.26], [68.61, 2.99], [30.75, 2.96], [-2.33, 9.03],
   [68.59, 9.49], [68.53, 23.35]],
  [[[-29.16, -14.04], [-60.8, -19.63], [-60.33, -8.37]],
   [[-60.41, 8.68], [-71.94, 14.81], [-25.63, 14.79], [-10.56, 9.33]]]]]


def build(m):
    wall = ashlar('996f50')
    roof = metal('afaaa0')
    edge = metal('9e795a')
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
            rows = max(1, round((height - 4) / 3.72))
            for row in range(rows):
                z = lo + 4.5 + row * (height - 4) / rows
                for col in range(cols):
                    pane((col + 0.2) / cols, (col + 0.8) / cols, z, (height - 5) / rows * 0.63, window('536772'))
    for i in range(12):
        a, b = (i / 12, (i + 1) / 12)
        m.sides(rectangle(60, 18, 24, 17, a * 0.62), 20 + 2 * i, rectangle(60, 18, 24, 17, b * 0.62), 22 + 2 * i, metal('956647') if i < 10 else glass('698183'))
    m.box(60, 18, 44, 25, 18, 1, metal('946549'), 0.62)
