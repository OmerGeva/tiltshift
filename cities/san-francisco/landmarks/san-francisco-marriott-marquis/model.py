"""San Francisco Marriott Marquis. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal

PLACE = {'name': 'San Francisco Marriott Marquis',
 'at': [-122.40454587, 37.78538943],
 'angle': 134.996,
 'group': 'building',
 'order': 79,
 'view': [0, 0, 58.5, 16.89, 54, -103],
 'detail': 54,
 'replace': [[[75.64, -24.64], [75.86, -13.94], [57.9, -13.56], [57.81, -18.14], [30.21, -17.48],
              [30.39, 28.25], [29.63, 28.25], [29.65, 37.63], [-29.97, 37.21], [-29.98, 37.97],
              [-67.97, 37.96], [-67.97, 34.35], [-72.02, 34.29], [-71.96, 30.19], [-75.6, 30.15],
              [-75.86, -37.97], [-17.71, -37.97], [-17.6, -35.78], [-3.17, -36.39], [-3.11, -34.87],
              [8.08, -35.03], [8.05, -36.17], [52.7, -36.0], [52.69, -36.71], [59.13, -36.85],
              [59.26, -30.78], [67.19, -30.95], [67.33, -24.47]]]}
LEVELS = [[0, 35.9,
  [[75.64, -24.64], [75.86, -13.94], [57.9, -13.56], [57.81, -18.14], [30.21, -17.48], [29.65, 37.63],
   [-67.97, 37.96], [-67.97, 34.35], [-72.02, 34.29], [-71.96, 30.19], [-75.6, 30.15], [-75.86, -37.97],
   [-17.71, -37.97], [-17.6, -35.78], [-3.17, -36.39], [-3.11, -34.87], [59.13, -36.85], [59.26, -30.78],
   [67.19, -30.95], [67.33, -24.47]],
  [[[-64.52, -27.18], [-64.14, -15.48], [-43.16, -15.93], [-43.14, -11.32], [-34.25, -11.34],
    [-34.27, -27.22]]]],
 [35.9, 70.3,
  [[-57.65, 3.9], [-66.6, -6.88], [-55.93, -15.37], [-44.43, -15.93], [-43.14, -11.32], [-34.25, -11.34],
   [-34.26, -26.99], [-20.15, -36.4], [-3.17, -36.39], [-3.11, -34.87], [25.22, -36.33], [28.9, -32.65],
   [26.4, -22.35], [20.15, -13.6], [9.48, -10.97], [-7.35, 2.65], [-13.02, -0.97], [-16.1, 5.15]],
  []],
 [70.3, 120,
  [[-48.45, 4.18], [-50.35, 1.88], [-47.67, -1.04], [-47.65, -13.9], [-44.43, -15.93], [-43.14, -11.32],
   [-34.25, -11.34], [-34.21, -25.93], [-27.65, -31.4], [-12.18, -28.95], [-8.35, -36.3], [-3.79, -36.37],
   [-3.11, -34.87], [11.61, -36.19], [13.9, -33.9], [13.9, -14.85], [4.3, -9.6], [-7.35, 2.65],
   [-15.11, -1.09], [-23.92, 4.91]],
  []]]


def build(m):
    trim = metal('d7d5c9')
    wall = curtain('708fa5')
    roof = metal('afaaa0')
    edge = metal('dbd7c9')
    lobby = glass('435968')
    band = metal('c3c6bb')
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
            count = max(1, round(length / 4.3))
            for u in range(count):
                pane(u / count, (u + 0.3) / count, lo + 4, height - 4.7, edge, 0.26)
            if length > 8:
                floors = max(1, round(height / 4.14))
                for f in range(1, floors, 4):
                    pane(0, 1, lo + f * height / floors, 0.42, band, 0.18)
    for i in range(-5, 6):
        m.box(i * 5, 0, 100, 4.8, 25, 33 - abs(i) * 2, glass('76858e'))
        m.box(i * 5, 0, 133 - abs(i) * 2, 4.8, 25, 1, trim)
