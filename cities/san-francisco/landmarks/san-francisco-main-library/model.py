"""San Francisco Main Library. Local measurements in metres. See source.json."""
from math import hypot
from art import ashlar, edges, glass, lit, metal, window

PLACE = {'name': 'San Francisco Main Library',
 'at': [-122.41575803, 37.77917874],
 'angle': 9.035,
 'group': 'attraction',
 'order': 26,
 'view': [0, 0, 13.6, 17.95, 54, 23],
 'detail': 54,
 'replace': [[[23.75, 33.92], [52.94, 33.76], [52.95, 34.76], [13.66, 34.92], [13.76, 21.49],
              [-53.08, 21.82], [-53.01, -34.84], [-41.47, -34.92], [-40.54, -33.89], [-36.71, -33.88],
              [53.16, -34.92], [52.6, 24.82], [23.82, 25.0]]]}
LEVELS = [[0, 31,
  [[23.75, 33.92], [52.95, 34.76], [13.66, 34.92], [13.76, 21.49], [-53.08, 21.82], [-53.01, -34.84],
   [53.16, -34.92], [52.6, 24.82], [23.82, 25.0]],
  []]]


def build(m):
    wall = ashlar('d8c6a9')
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
            rows = max(1, round((height - 4) / 3.51))
            for row in range(rows):
                z = lo + 4.5 + row * (height - 4) / rows
                for col in range(cols):
                    pane((col + 0.2) / cols, (col + 0.8) / cols, z, (height - 5) / rows * 0.63, window('536772'))
            for col in range(cols):
                pane(col / cols, (col + 0.12) / cols, lo + 3.9, height - 4.7, edge, 0.34)
            pane(0, 1, hi - 2, 0.55, edge, 0.31)
