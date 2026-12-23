"""Saint Ignatius Church. Local measurements in metres. See source.json."""
from math import hypot
from art import ashlar, edges, glass, lit, metal, window

PLACE = {'name': 'Saint Ignatius Church',
 'at': [-122.45247371, 37.77553709],
 'angle': 99.079,
 'group': 'attraction',
 'order': 40,
 'view': [0, 0, 28.6, 17.86, 54, 24],
 'detail': 54,
 'replace': [[[40.68, -8.68], [40.68, 12.01], [36.31, 12.01], [36.31, 24.03], [20.01, 25.1],
              [20.01, 23.96], [18.6, 23.96], [18.6, 26.05], [-32.33, 26.05], [-32.33, 21.93],
              [-40.42, 21.93], [-40.68, 11.65], [-39.45, 11.65], [-39.45, -8.59], [-40.5, -8.59],
              [-40.5, -18.1], [-31.46, -18.1], [-31.46, -21.93], [20.38, -21.93], [20.41, -26.05],
              [27.67, -26.0], [27.64, -21.93], [28.51, -21.93], [28.51, -20.64], [36.24, -20.64],
              [36.24, -8.68]]]}
LEVELS = [[0, 29,
  [[40.68, -8.68], [40.68, 12.01], [36.31, 12.01], [36.31, 24.03], [18.6, 23.96], [18.6, 26.05],
   [-32.33, 26.05], [-32.33, 21.93], [-40.42, 21.93], [-40.5, -18.1], [-31.46, -18.1], [-31.46, -21.93],
   [20.38, -21.93], [20.41, -26.05], [27.67, -26.0], [28.51, -20.64], [36.24, -20.64], [36.24, -8.68]],
  []]]


def build(m):
    stone = ashlar('e4d6bb')
    trim = metal('d7d5c9')
    H = 65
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
            cols = max(1, round(length / 4.8))
            rows = max(1, round((height - 4) / 3.3))
            for row in range(rows):
                z = lo + 4.5 + row * (height - 4) / rows
                for col in range(cols):
                    pane((col + 0.2) / cols, (col + 0.8) / cols, z, (height - 5) / rows * 0.63, window('536772'))
    for s in (-1, 1):
        x, y, r = (-33, 1 + s * 13, 5)
        m.box(x, y, 0, 2 * r, 2 * r, H - 12, stone)
        for u in (-1, 1):
            m.box(x + u * r, y, H - 22, 0.32, r, 7, glass('55585a'))
        m.box(x, y, H - 12, 2 * r + 1, 2 * r + 1, 1, trim)
        m.column(x, y, H - 11, r, 10, metal('688480'), 8, 0.25)
        m.column(x, y, H - 1, 0.18, 2, trim)
    m.dome(4, 0, 29, 10, 9, metal('859184'))
