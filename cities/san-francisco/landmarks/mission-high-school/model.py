"""Mission High School. Local measurements in metres. See source.json."""
from math import hypot
from art import ashlar, clay, edges, glass, lit, metal, window

PLACE = {'name': 'Mission High School',
 'at': [-122.42729865, 37.76175931],
 'angle': 4.324,
 'group': 'attraction',
 'order': 43,
 'view': [0, 0, 18.0, 17.33, 54, 28],
 'detail': 54,
 'replace': [[[85.17, 24.03], [-85.64, 35.1], [-85.43, -16.73], [-69.55, -16.67], [-69.54, -18.17],
              [-85.47, -18.19], [-85.45, -35.1], [-36.18, -35.03], [-36.19, -27.48], [31.14, -28.54],
              [33.62, -28.12], [33.77, -26.21], [36.92, -26.31], [36.92, -35.04], [85.44, -35.03],
              [85.44, -17.83], [83.89, -17.83], [83.89, -15.93], [85.47, -15.9]]]}
LEVELS = [[0, 21,
  [[85.17, 24.03], [-85.64, 35.1], [-85.43, -16.73], [-69.55, -16.67], [-69.54, -18.17], [-85.47, -18.19],
   [-85.45, -35.1], [-36.18, -35.03], [-36.19, -27.48], [31.14, -28.54], [33.62, -28.12], [33.77, -26.21],
   [36.92, -26.31], [36.92, -35.04], [85.44, -35.03], [85.44, -17.83], [83.89, -17.83], [85.47, -15.9]],
  [[[64.64, 5.33], [64.51, -14.68], [37.77, -14.8], [33.67, -12.59], [33.72, 7.31]],
   [[-63.07, -14.96], [-62.73, -10.28], [-66.78, -9.81], [-66.75, 13.72], [-33.27, 11.57],
    [-33.19, -14.49]]]]]


def build(m):
    stone = ashlar('e4d6bb')
    wall = ashlar('d2bb9e')
    roof = clay('b56148')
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
            cols = max(1, round(length / 4.8))
            rows = max(1, round((height - 4) / 3.93))
            for row in range(rows):
                z = lo + 4.5 + row * (height - 4) / rows
                for col in range(cols):
                    pane((col + 0.2) / cols, (col + 0.8) / cols, z, (height - 5) / rows * 0.63, window('536772'))
            for col in range(cols):
                pane(col / cols, (col + 0.12) / cols, lo + 3.9, height - 4.7, edge, 0.34)
            pane(0, 1, hi - 2, 0.55, edge, 0.31)
    m.box(35, -17, 21, 17, 17, 13, stone)
    m.column(35, -17, 34, 8, 5, stone, 8)
    m.dome(35, -17, 39, 7, 6, clay('b95d47'))
