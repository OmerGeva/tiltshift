"""Moscone West. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal

PLACE = {'name': 'Moscone West',
 'at': [-122.40308307, 37.78421565],
 'angle': 134.862,
 'group': 'attraction',
 'order': 45,
 'view': [0, 0, 20.5, 17.4, 44, 0],
 'detail': 54,
 'replace': [[[59.09, -30.27], [59.1, -37.4], [60.18, -37.43], [60.19, -38.55], [82.43, -38.65],
              [82.3, 31.4], [74.42, 38.66], [49.9, 37.74], [49.65, 35.93], [22.96, 34.67], [22.95, 38.61],
              [-54.1, 38.63], [-54.1, 17.68], [-80.24, 17.64], [-79.71, 11.32], [-82.43, -19.85],
              [-42.63, -19.9], [-42.65, -22.54], [-20.65, -22.59], [-20.52, -17.18], [-17.11, -17.19],
              [-17.1, -19.24], [28.49, -20.95], [46.78, -26.0], [56.58, -34.07], [57.21, -30.23]]]}
LEVELS = [[0, 23.6,
  [[59.09, -30.27], [60.19, -38.55], [82.43, -38.65], [82.3, 31.4], [74.42, 38.66], [22.96, 34.67],
   [22.95, 38.61], [-54.1, 38.63], [-54.1, 17.68], [-80.24, 17.64], [-82.43, -19.85], [-42.63, -19.9],
   [-42.65, -22.54], [-20.65, -22.59], [-20.52, -17.18], [-17.11, -17.19], [-17.1, -19.24],
   [28.49, -20.95], [46.78, -26.0], [56.58, -34.07], [57.21, -30.23]],
  []],
 [23.6, 29.8,
  [[-78.9, -9.85], [-76.4, -12.65], [-38.6, -10.15], [-28.75, -6.4], [61.4, -6.4], [65.73, 0.97],
   [77.65, 1.1], [80.15, 3.6], [82.3, 31.4], [74.42, 38.66], [50.04, 37.75], [49.65, 35.93],
   [46.74, 35.79], [43.6, 32.65], [43.41, 26.89], [37.15, 21.88], [44.72, 18.02], [46.05, 5.93],
   [36.25, 3.9], [31.4, 12.65], [25.15, 13.9], [-29.17, 12.73], [-29.27, 19.72], [-17.39, 21.09],
   [-12.35, 18.6], [-11.1, 21.4], [-19.36, 21.59], [-22.3, 24.68], [-21.1, 27.65], [-23.6, 30.15],
   [-28.2, 29.15], [-32.35, 36.4], [-45.15, 36.4], [-47.65, 33.9], [-46.41, 22.39], [-50.15, 18.9],
   [-50.47, 11.72], [-61.4, 12.65], [-73.9, 8.9]],
  []],
 [29.8, 37,
  [[46.1, 6.1], [49.85, 1.1], [77.65, 1.1], [80.15, 3.6], [82.3, 31.4], [74.42, 38.66], [50.77, 37.77],
   [43.6, 32.65]],
  []]]


def build(m):
    H = 37
    wall = curtain('7295a5')
    roof = metal('afaaa0')
    edge = metal('dbd7c9')
    lobby = glass('435968')
    band = metal('a9a39a')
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
            count = max(1, round(length / 2.5))
            for u in range(count):
                pane(u / count, (u + 0.18) / count, lo + 4, height - 4.7, edge, 0.26)
            if length > 8:
                floors = max(1, round(height / 3.3))
                for f in range(1, floors, 4):
                    pane(0, 1, lo + f * height / floors, 0.42, band, 0.18)
    m.box(63.12, 18.75, H, 20.0, 12.4, 3, metal('828b8d'))
    if m.detail:
        for i in (-1, 1):
            m.column(63.12 + i * 5.0, 18.75, H + 3, 3.0, 0.85, metal('586569'))
