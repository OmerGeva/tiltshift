"""Palace Hotel. Local measurements in metres. See source.json."""
from math import hypot
from art import ashlar, edges, glass, lit, metal, window

PLACE = {'name': 'Palace Hotel',
 'at': [-122.40192613, 37.78796385],
 'angle': 134.759,
 'group': 'building',
 'order': 48,
 'view': [0, 0, 26.1, 17.8, 44, 0],
 'detail': 54,
 'replace': [[[50.69, -40.69], [52.81, -39.15], [52.4, 40.55], [-51.91, 40.13], [-52.6, 37.93],
              [-52.81, -22.85], [-52.78, -38.85], [-51.81, -39.94], [-50.41, -40.69]]]}
LEVELS = [[0, 17.3, [[50.69, -40.69], [52.81, -39.15], [52.4, 40.55], [-51.91, 40.13], [-51.81, -39.94]],
  [[[29.54, -22.41], [29.66, 23.21], [38.84, 23.18], [39.04, -22.61]]]],
 [17.3, 47,
  [[10.97, -19.27], [-51.4, -21.1], [-52.81, -22.85], [-52.78, -38.85], [-50.41, -40.69], [51.02, -40.53],
   [52.81, -38.74], [52.41, 39.14], [51.0, 40.55], [-10.04, 40.21], [-8.91, 27.39], [-11.4, 24.85],
   [-8.9, 22.35], [11.05, 20.32]],
  [[[38.84, 23.18], [39.04, -22.61], [29.54, -22.41], [29.66, 23.21]]]],
 [17.3, 47,
  [[-52.61, 37.3], [-52.68, 26.13], [-50.15, 23.6], [-26.1, 23.6], [-26.08, 35.21], [-22.35, 40.15],
   [-50.79, 40.33]],
  []]]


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
            rows = max(1, round((height - 4) / 3.93))
            for row in range(rows):
                z = lo + 4.5 + row * (height - 4) / rows
                for col in range(cols):
                    pane((col + 0.2) / cols, (col + 0.8) / cols, z, (height - 5) / rows * 0.63, window('536772'))
            for col in range(cols):
                pane(col / cols, (col + 0.12) / cols, lo + 3.9, height - 4.7, edge, 0.34)
            pane(0, 1, hi - 2, 0.55, edge, 0.31)
