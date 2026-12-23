"""Fairmont San Francisco. Local measurements in metres. See source.json."""
from math import hypot
from art import ashlar, edges, glass, lit, metal, window

PLACE = {'name': 'Fairmont San Francisco',
 'at': [-122.41030653, 37.79241825],
 'angle': 98.732,
 'group': 'attraction',
 'order': 32,
 'view': [0, 0, 24.2, 17.9, 54, -67],
 'detail': 54,
 'replace': [[[43.58, -35.96], [43.38, -17.79], [41.55, -17.55], [40.78, 12.86], [42.65, 12.88],
              [42.28, 31.22], [23.7, 31.01], [23.57, 29.03], [10.48, 28.9], [10.9, 31.11], [7.28, 31.16],
              [7.11, 36.69], [-9.64, 37.17], [-9.64, 31.37], [-11.35, 31.39], [-11.34, 28.45],
              [-25.35, 28.45], [-25.54, 31.01], [-43.58, 30.87], [-43.42, 12.96], [-42.08, 13.05],
              [-41.81, -18.09], [-43.58, -18.39], [-43.47, -36.69], [17.45, -37.17], [17.01, -34.45],
              [23.88, -34.02], [23.88, -36.02]]]}
LEVELS = [[0, 43.3,
  [[43.58, -35.96], [40.78, 12.86], [42.65, 12.88], [42.28, 31.22], [10.48, 28.9], [10.9, 31.11],
   [7.28, 31.16], [7.11, 36.69], [-9.64, 37.17], [-11.34, 28.45], [-25.35, 28.45], [-25.54, 31.01],
   [-43.58, 30.87], [-41.81, -18.09], [-43.58, -18.39], [-43.47, -36.69], [17.45, -37.17],
   [17.01, -34.45], [23.88, -34.02], [23.88, -36.02]],
  []],
 [43.3, 55,
  [[-41.4, -32.65], [-38.9, -35.15], [-27.35, -35.15], [-24.36, -30.34], [-20.0, -30.15],
   [-15.15, -35.15], [3.9, -35.15], [6.4, -24.85], [0.15, -16.1], [-20.32, -16.05], [-24.85, -4.85],
   [-37.65, -3.6], [-41.4, -8.6]],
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
            cols = max(1, round(length / 5.6))
            rows = max(1, round((height - 4) / 3.72))
            for row in range(rows):
                z = lo + 4.5 + row * (height - 4) / rows
                for col in range(cols):
                    pane((col + 0.2) / cols, (col + 0.8) / cols, z, (height - 5) / rows * 0.63, window('536772'))
            for col in range(cols):
                pane(col / cols, (col + 0.12) / cols, lo + 3.9, height - 4.7, edge, 0.34)
            pane(0, 1, hi - 2, 0.55, edge, 0.31)
