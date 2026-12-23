"""Orpheum Theatre. Local measurements in metres. See source.json."""
from math import hypot
from art import ashlar, edges, glass, lit, metal, window

PLACE = {'name': 'Orpheum Theatre',
 'at': [-122.41457858, 37.77932619],
 'angle': 99.081,
 'group': 'building',
 'order': 99,
 'view': [0, 0, 13.9, 18.5, 44, 225],
 'detail': 54,
 'replace': [[[29.3, -19.82], [34.6, -16.15], [34.65, 18.55], [29.77, 23.03], [27.85, 29.57],
              [-34.59, 29.36], [-34.65, 17.64], [-29.15, 9.67], [-29.56, 8.75], [-27.81, 6.55],
              [-29.05, 5.47], [-28.6, 4.83], [-27.24, 5.71], [-23.67, 2.27], [-0.76, -29.71],
              [22.85, -12.08]]]}
LEVELS = [[0, 17.3,
  [[29.3, -19.82], [34.6, -16.15], [34.65, 18.55], [29.77, 23.03], [27.85, 29.57], [-34.59, 29.36],
   [-34.65, 17.64], [-29.15, 9.67], [-29.56, 8.75], [-27.81, 6.55], [-29.05, 5.47], [-28.6, 4.83],
   [-27.24, 5.71], [-23.67, 2.27], [-0.76, -29.71], [22.85, -12.08]],
  []],
 [17.3, 22.3,
  [[-24.27, 6.53], [-26.1, 12.65], [-32.85, 16.88], [-27.81, 6.55], [-29.05, 5.47], [-28.61, 4.83],
   [-27.24, 5.71], [-20.4, -0.55], [-1.1, -26.4], [-2.35, -21.1], [-17.27, -2.92], [-12.35, 3.6],
   [-13.6, 6.4], [-17.35, 10.15]],
  []],
 [17.3, 22.3,
  [[-2.65, -12.65], [4.45, -11.65], [10.85, -21.04], [22.85, -12.08], [29.26, -19.77], [34.6, -16.15],
   [34.65, 18.55], [29.77, 23.03], [26.85, 29.57], [-6.55, 29.71], [-8.35, 29.45], [-10.15, 27.65],
   [-7.65, 20.0], [-10.15, 12.35], [-2.65, 0.0], [-7.65, -6.4]],
  []],
 [22.3, 25,
  [[-6.08, -4.38], [-2.65, -12.65], [5.7, -11.65], [10.89, -21.01], [22.85, -12.08], [29.81, -19.46],
   [34.6, -16.15], [34.65, 1.58], [20.47, 6.72], [15.15, 22.65], [9.85, 25.15], [7.35, 18.6],
   [12.27, 4.58], [7.71, 0.17], [-0.15, 2.65]],
  []]]


def build(m):
    wall = ashlar('d2bb9e')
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
            rows = max(1, round((height - 4) / 4.14))
            for row in range(rows):
                z = lo + 4.5 + row * (height - 4) / rows
                for col in range(cols):
                    pane((col + 0.2) / cols, (col + 0.8) / cols, z, (height - 5) / rows * 0.63, window('536772'))
            for col in range(cols):
                pane(col / cols, (col + 0.12) / cols, lo + 3.9, height - 4.7, edge, 0.34)
            pane(0, 1, hi - 2, 0.55, edge, 0.31)
