"""W San Francisco. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal

PLACE = {'name': 'W San Francisco',
 'at': [-122.40043995, 37.78545719],
 'angle': 45.052,
 'group': 'building',
 'order': 47,
 'view': [0, 0, 53.2, 17.85, 44, 183],
 'detail': 54,
 'replace': [[[24.89, 19.3], [7.42, 19.45], [7.37, 17.89], [0.88, 17.82], [0.93, 19.37], [-22.48, 19.31],
              [-22.44, 16.21], [-24.7, 16.27], [-24.81, -0.86], [-22.27, -0.67], [-22.4, -3.49],
              [-24.77, -5.78], [-24.89, -13.78], [-19.22, -19.45], [-11.91, -19.45], [-11.88, -18.57],
              [24.68, -19.28]]]}
LEVELS = [[0, 17.8,
  [[24.89, 19.3], [7.42, 19.45], [7.37, 17.89], [0.88, 17.82], [0.93, 19.37], [-22.48, 19.31],
   [-22.44, 16.21], [-24.7, 16.27], [-24.81, -0.86], [-22.27, -0.67], [-22.4, -3.49], [-24.77, -5.78],
   [-24.89, -13.78], [-19.22, -19.45], [-11.91, -19.45], [-11.88, -18.57], [24.68, -19.28]],
  []],
 [17.8, 68.8,
  [[-18.9, -8.6], [-14.2, -19.45], [-11.91, -19.45], [-11.88, -18.57], [9.67, -19.37], [23.9, -13.9],
   [24.84, 13.98], [19.39, 15.34], [16.88, 19.37], [7.42, 19.45], [7.37, 17.89], [0.88, 17.82],
   [0.93, 19.37], [-2.72, 19.36], [-3.98, 5.83], [-10.15, 2.65]],
  []],
 [68.8, 96,
  [[-15.93, -15.46], [-10.88, -18.83], [6.85, -19.24], [13.74, -17.81], [18.9, -12.65], [17.65, -8.6],
   [13.75, -11.1], [8.92, -8.96], [8.23, 2.22], [13.28, 2.03], [16.1, -5.15], [18.9, -3.9], [21.4, 12.65],
   [14.66, 19.39], [7.42, 19.45], [7.37, 17.89], [0.88, 17.82], [0.91, 18.71], [-3.16, 14.64],
   [-4.03, 4.48], [-17.65, -11.1]],
  []]]


def build(m):
    H = 96
    wall = curtain('a6b6ba')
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
            count = max(1, round(length / 3.4))
            for u in range(count):
                pane(u / count, (u + 0.3) / count, lo + 4, height - 4.7, edge, 0.26)
            if length > 8:
                floors = max(1, round(height / 3.72))
                for f in range(1, floors, 4):
                    pane(0, 1, lo + f * height / floors, 0.42, band, 0.18)
    m.box(-0.17, -0.94, H, 8.02, 4.97, 5, metal('828b8d'))
    if m.detail:
        for i in (-1, 1):
            m.column(-0.17 + i * 2.01, -0.94, H + 5, 1.2, 0.85, metal('586569'))
