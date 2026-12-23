"""Emporium Dome. Local measurements in metres. See source.json."""
from math import cos, sin, hypot, tau
from art import ashlar, edges, glass, lit, metal, window

PLACE = {'name': 'Emporium Dome',
 'at': [-122.40621868, 37.78416868],
 'angle': 135.096,
 'group': 'attraction',
 'order': 44,
 'view': [0, 0, 21.6, 17.29, 54, -103],
 'detail': 54,
 'replace': [[[83.87, -52.5], [84.02, 31.54], [64.02, 31.58], [63.77, 29.97], [52.53, 29.96],
              [52.53, 33.25], [0.82, 33.23], [0.45, 62.47], [-36.51, 62.45], [-36.51, 66.24],
              [-72.03, 66.23], [-72.03, 64.83], [-84.02, 64.82], [-84.02, -66.14], [-37.04, -66.19],
              [-36.92, -50.52], [4.65, -51.13], [53.55, -50.19], [63.86, -50.73], [63.86, -52.47]]]}
LEVELS = [[0, 39,
  [[66.63, -52.47], [83.87, -52.5], [84.02, 31.54], [52.53, 29.96], [52.53, 33.25], [0.82, 33.23],
   [0.45, 62.47], [-36.51, 62.45], [-36.51, 66.24], [-84.02, 64.82], [-84.02, -66.14], [-37.04, -66.19],
   [-36.92, -50.52], [53.55, -50.19]],
  []]]


def build(m):
    trim = metal('d7d5c9')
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
            cols = max(1, round(length / 5.6))
            rows = max(1, round((height - 4) / 4.14))
            for row in range(rows):
                z = lo + 4.5 + row * (height - 4) / rows
                for col in range(cols):
                    pane((col + 0.2) / cols, (col + 0.8) / cols, z, (height - 5) / rows * 0.63, window('536772'))
    m.dome(31, -35, 39, 17, 11, glass('a1bcc4'), 24)
    for i in range(16):
        a = tau * i / 16
        m.beam((31 + 17 * cos(a), -35 + 17 * sin(a), 39), (31, -35, 51), 0.24, trim)
