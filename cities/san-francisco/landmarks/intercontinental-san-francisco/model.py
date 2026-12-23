"""InterContinental San Francisco. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal

PLACE = {'name': 'InterContinental San Francisco',
 'at': [-122.40477527, 37.78206039],
 'angle': 45.041,
 'group': 'building',
 'order': 96,
 'view': [0, 0, 46.6, 17.46, 54, -13],
 'detail': 54,
 'replace': [[[-40.34, 10.77], [-41.38, 7.93], [-40.85, 1.15], [-42.13, 1.13], [-42.94, -1.82],
              [-42.22, -12.7], [-42.99, -15.42], [-40.66, -20.4], [-32.81, -18.95], [-6.74, -18.97],
              [-6.77, -20.42], [0.32, -20.56], [0.36, -18.97], [1.61, -18.97], [1.58, -20.44],
              [8.66, -20.58], [8.7, -18.97], [9.97, -18.73], [9.94, -20.49], [18.83, -20.67],
              [18.89, -18.63], [22.28, -20.59], [23.14, -18.96], [25.92, -20.55], [26.89, -19.04],
              [29.8, -20.61], [30.78, -19.05], [33.67, -20.66], [34.55, -18.99], [37.37, -20.61],
              [38.3, -18.96], [41.18, -20.67], [42.4, -18.81], [42.99, 8.28], [42.27, 8.3],
              [42.26, 20.67], [-32.05, 19.94], [-31.19, 10.62]]]}
LEVELS = [[0, 24.1,
  [[-40.34, 10.77], [-40.85, 1.15], [-42.94, -1.82], [-42.99, -15.42], [-40.66, -20.4], [-6.74, -18.97],
   [-6.77, -20.42], [0.32, -20.56], [1.61, -18.97], [1.58, -20.44], [8.66, -20.58], [9.97, -18.73],
   [9.94, -20.49], [18.83, -20.67], [18.89, -18.63], [22.28, -20.59], [23.14, -18.96], [33.67, -20.66],
   [34.55, -18.99], [37.37, -20.61], [38.3, -18.96], [41.18, -20.67], [42.4, -18.81], [42.26, 20.67],
   [-32.05, 19.94], [-31.19, 10.62]],
  []],
 [24.1, 89.2,
  [[-22.29, 7.67], [-31.37, 12.57], [-31.19, 10.62], [-38.1, 10.73], [-42.65, -0.1], [-42.65, -16.4],
   [-40.15, -18.9], [-6.74, -18.97], [-6.77, -20.42], [0.32, -20.56], [1.61, -18.97], [1.58, -20.44],
   [8.66, -20.58], [9.52, -18.73], [11.53, -20.52], [20.15, -17.65], [22.85, -4.38], [20.15, 3.9],
   [3.14, 10.34], [-2.35, 18.9], [-8.9, 20.15], [-12.65, 16.4], [-12.97, 10.47]],
  []],
 [89.2, 106,
  [[-27.35, 10.15], [-37.85, 6.88], [-33.92, 3.96], [-33.91, -13.86], [-36.4, -16.4], [-33.7, -19.1],
   [-28.75, -17.65], [8.9, -18.9], [10.23, -5.83], [16.6, -0.62], [10.47, 2.97], [8.9, 7.65],
   [-1.77, 2.78], [-2.35, 10.15], [-17.65, 7.65], [-24.89, 0.16], [-28.58, 2.29], [-24.85, 7.35]],
  []]]


def build(m):
    H = 106
    wall = curtain('6795ac')
    roof = metal('afaaa0')
    edge = metal('b6d1dc')
    lobby = glass('435968')
    band = metal('afbbc1')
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
            count = max(1, round(length / 2.95))
            for u in range(count):
                pane(u / count, (u + 0.12) / count, lo + 4, height - 4.7, edge, 0.26)
            if length > 8:
                floors = max(1, round(height / 3.51))
                for f in range(1, floors, 1):
                    pane(0, 1, lo + f * height / floors, 0.42, band, 0.18)
    m.box(-10.25, -3.23, H, 12.89, 7.99, 2, metal('828b8d'))
    if m.detail:
        for i in (-1, 1):
            m.column(-10.25 + i * 3.22, -3.23, H + 2, 1.93, 0.85, metal('586569'))
