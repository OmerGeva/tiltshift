"""Russ Building. Local measurements in metres. See source.json."""
from math import hypot
from art import ashlar, edges, glass, lit, metal, window

PLACE = {'name': 'Russ Building',
 'at': [-122.40291293, 37.79139913],
 'angle': 99.396,
 'group': 'building',
 'order': 81,
 'view': [0, 0, 73.7, 17.29, 44, 300],
 'detail': 54,
 'replace': [[[40.55, -27.05], [41.49, 28.14], [-0.34, 28.13], [-0.58, 13.8], [-29.37, 14.2],
              [-41.65, 13.32], [-41.23, -27.25], [-16.35, -27.19], [-16.34, -24.95], [-13.82, -24.99],
              [-14.1, -28.07], [10.28, -28.14], [11.72, -26.73], [11.57, -23.77], [14.26, -23.91],
              [14.24, -26.94]]]}
LEVELS = [[0, 14.2,
  [[40.55, -27.05], [41.49, 28.14], [-0.34, 28.13], [-0.58, 13.8], [-41.65, 13.32], [-41.23, -27.25],
   [-16.35, -27.19], [-16.34, -24.95], [-13.82, -24.99], [-14.1, -28.07], [10.28, -28.14],
   [11.57, -23.77], [14.26, -23.91], [14.24, -26.94]],
  []],
 [14.2, 66.4,
  [[-14.07, -27.65], [10.78, -27.65], [11.57, -23.77], [14.26, -23.91], [14.24, -26.94], [39.52, -27.03],
   [41.32, 20.17], [32.35, 22.65], [24.85, 18.9], [26.09, -1.36], [22.61, -8.59], [6.59, -4.36],
   [7.65, 12.65], [5.15, 18.75], [21.4, 21.1], [25.15, 26.1], [24.28, 28.04], [0.33, 28.13],
   [-0.58, 13.8], [-10.15, 12.65], [-9.09, -3.11], [-24.79, -8.58], [-27.27, -7.92], [-28.59, -0.11],
   [-27.35, 12.65], [-28.89, 14.19], [-41.65, 13.32], [-41.61, -26.19], [-16.35, -27.19],
   [-16.34, -24.95], [-13.82, -24.99]],
  []],
 [66.4, 133,
  [[-18.9, -25.15], [-16.35, -27.19], [-16.34, -24.95], [-13.82, -24.99], [-14.07, -27.65],
   [10.78, -27.65], [11.57, -23.77], [14.26, -23.91], [14.58, -26.97], [16.4, -25.15], [16.4, -8.6],
   [0.15, -4.85], [-16.4, -6.1], [-18.9, -8.6]],
  []]]


def build(m):
    wall = ashlar('dfcfb1')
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
            rows = max(1, round((height - 4) / 3.51))
            for row in range(rows):
                z = lo + 4.5 + row * (height - 4) / rows
                for col in range(cols):
                    pane((col + 0.2) / cols, (col + 0.8) / cols, z, (height - 5) / rows * 0.63, window('536772'))
            for col in range(cols):
                pane(col / cols, (col + 0.12) / cols, lo + 3.9, height - 4.7, edge, 0.34)
            pane(0, 1, hi - 2, 0.55, edge, 0.31)
