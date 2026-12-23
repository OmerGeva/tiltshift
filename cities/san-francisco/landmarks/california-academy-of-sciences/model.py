"""California Academy of Sciences. Local measurements in metres. See source.json."""
from math import cos, sin, hypot, pi
from art import ashlar, edges, glass, lit, metal, turf, window

PLACE = {'name': 'California Academy of Sciences',
 'at': [-122.4659756, 37.76972589],
 'angle': 41.905,
 'group': 'attraction',
 'order': 13,
 'view': [0, 0, 10.6, 17.53, 54, -10],
 'detail': 54,
 'replace': [[[77.48, 63.05], [77.48, 66.17], [-77.55, 66.17], [-77.55, 63.26], [-80.49, 63.26],
              [-80.49, -33.06], [-77.4, -33.05], [-77.4, -36.22], [-2.87, -36.22], [-3.1, -66.13],
              [2.44, -66.17], [2.68, -36.22], [77.41, -36.21], [77.41, -33.03], [80.49, -33.03],
              [80.49, 63.05]]]}
LEVELS = [[0, 15,
  [[77.48, 63.05], [77.48, 66.17], [-77.55, 66.17], [-77.55, 63.26], [-80.49, 63.26], [-80.49, -33.06],
   [-77.4, -33.05], [-77.4, -36.22], [-2.87, -36.22], [-3.1, -66.13], [2.44, -66.17], [2.68, -36.22],
   [77.41, -36.21], [77.41, -33.03], [80.49, -33.03], [80.49, 63.05]],
  []]]


def build(m):
    wall = ashlar('c4bc9f')
    roof = turf('76984e')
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
    for x, y, r in [(-42, 14, 23), (38, 10, 25), (-13, -33, 14), (12, -38, 12), (15, 39, 12), (-47, -26, 9), (48, -26, 11)]:
        m.dome(x, y, 15, r, r * 0.38, turf('87a95a'), 16, 5)
        if m.detail:
            for i in range(8):
                m.column(x + r * 0.55 * cos(i * pi / 4), y + r * 0.55 * sin(i * pi / 4), 15 + r * 0.28, 1.25, r * 0.064, glass('91b6b7'), 8)
