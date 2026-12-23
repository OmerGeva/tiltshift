"""Mission Dolores Basilica. Local measurements in metres. See source.json."""
from math import hypot
from art import ashlar, edges, glass, lit, metal, window

PLACE = {'name': 'Mission Dolores Basilica',
 'at': [-122.42691828, 37.76434837],
 'angle': 4.412,
 'group': 'attraction',
 'order': 19,
 'view': [0, 0, 17.2, 18.36, 54, -75],
 'detail': 54,
 'replace': [[[-23.98, 17.11], [-24.15, 16.27], [-29.3, 16.27], [-29.28, 8.61], [-31.45, 4.99],
              [-31.98, 1.21], [-29.24, -3.51], [-29.04, -17.11], [-18.9, -16.98], [-18.8, -11.11],
              [3.48, -11.79], [6.16, -11.27], [6.37, -8.05], [20.25, -7.77], [20.24, -9.76],
              [31.98, -9.73], [31.98, 14.24], [20.52, 14.89], [20.47, 12.97], [6.51, 13.16],
              [6.44, 16.62]]]}
LEVELS = [[0, 20,
  [[-23.98, 17.11], [-24.15, 16.27], [-29.3, 16.27], [-29.28, 8.61], [-31.45, 4.99], [-31.98, 1.21],
   [-29.24, -3.51], [-29.04, -17.11], [-18.9, -16.98], [-18.8, -11.11], [3.48, -11.79], [6.16, -11.27],
   [6.37, -8.05], [20.25, -7.77], [20.24, -9.76], [31.98, -9.73], [31.98, 14.24], [20.52, 14.89],
   [20.47, 12.97], [6.51, 13.16], [6.44, 16.62]],
  []]]


def build(m):
    stone = ashlar('e4d6bb')
    trim = metal('d7d5c9')
    H = 39
    wall = ashlar('eddbba')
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
            cols = max(1, round(length / 4.8))
            rows = max(1, round((height - 4) / 4.14))
            for row in range(rows):
                z = lo + 4.5 + row * (height - 4) / rows
                for col in range(cols):
                    pane((col + 0.2) / cols, (col + 0.8) / cols, z, (height - 5) / rows * 0.63, window('536772'))
    for s in (-1, 1):
        x, y, r = (23, 0 + s * 10, 4)
        m.box(x, y, 0, 2 * r, 2 * r, H - 12, stone)
        for u in (-1, 1):
            m.box(x + u * r, y, H - 22, 0.32, r, 7, glass('55585a'))
        m.box(x, y, H - 12, 2 * r + 1, 2 * r + 1, 1, trim)
        m.column(x, y, H - 11, r, 10, metal('688480'), 8, 0.25)
        m.column(x, y, H - 1, 0.18, 2, trim)
    m.dome(4, 0, 20, 10, 9, metal('859184'))
