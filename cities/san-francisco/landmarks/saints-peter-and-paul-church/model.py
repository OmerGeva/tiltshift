"""Saints Peter and Paul Church. Local measurements in metres. See source.json."""
from math import hypot
from art import ashlar, edges, glass, lit, metal, window

PLACE = {'name': 'Saints Peter and Paul Church',
 'at': [-122.41030263, 37.80158548],
 'angle': 98.763,
 'group': 'attraction',
 'order': 35,
 'view': [0, 0, 25.5, 18.3, 54, 12],
 'detail': 54,
 'replace': [[[24.45, -23.88], [24.36, 18.09], [14.3, 18.09], [14.3, 9.47], [-0.07, 9.47], [-0.07, 7.85],
              [-5.76, 7.89], [-5.35, 23.88], [-24.46, 23.8], [-24.39, 6.33], [-23.44, 6.33],
              [-23.49, -23.08]]]}
LEVELS = [[0, 24,
  [[24.45, -23.88], [24.36, 18.09], [14.3, 18.09], [14.3, 9.47], [-0.07, 9.47], [-0.07, 7.85],
   [-5.76, 7.89], [-5.35, 23.88], [-24.46, 23.8], [-24.39, 6.33], [-23.44, 6.33], [-23.49, -23.08]],
  []]]


def build(m):
    stone = ashlar('e4d6bb')
    trim = metal('d7d5c9')
    H = 58
    wall = ashlar('dfcda8')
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
            rows = max(1, round((height - 4) / 3.3))
            for row in range(rows):
                z = lo + 4.5 + row * (height - 4) / rows
                for col in range(cols):
                    pane((col + 0.2) / cols, (col + 0.8) / cols, z, (height - 5) / rows * 0.63, window('536772'))
    for s in (-1, 1):
        x, y, r = (-19, -7 + s * 11, 4)
        m.box(x, y, 0, 2 * r, 2 * r, H - 12, stone)
        for u in (-1, 1):
            m.box(x + u * r, y, H - 22, 0.32, r, 7, glass('55585a'))
        m.box(x, y, H - 12, 2 * r + 1, 2 * r + 1, 1, trim)
        m.column(x, y, H - 11, r, 10, metal('688480'), 8, 0.25)
        m.column(x, y, H - 1, 0.18, 2, trim)
    m.dome(4, 0, 24, 10, 9, metal('859184'))
