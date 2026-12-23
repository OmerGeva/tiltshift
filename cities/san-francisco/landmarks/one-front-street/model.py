"""One Front Street. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal

PLACE = {'name': 'One Front Street',
 'at': [-122.39892739, 37.79176862],
 'angle': 9.387,
 'group': 'building',
 'order': 63,
 'view': [0, 0, 91.0, 17.23, 44, 300],
 'detail': 54,
 'replace': [[[17.39, -11.96], [22.45, -11.79], [23.62, -10.46], [23.58, -7.44], [28.76, -7.44],
              [29.5, -6.73], [29.78, 27.74], [-12.16, 27.74], [-11.82, -0.13], [-29.03, 0.04],
              [-29.78, -27.74], [-26.04, -24.5], [-25.92, -18.02], [-12.21, -8.59], [-10.31, -11.26],
              [-12.59, -14.61], [-12.12, -17.68], [-8.46, -20.38], [-4.56, -19.32], [-0.76, -24.64],
              [4.26, -24.59], [5.02, -20.47], [10.33, -20.47], [11.27, -19.35], [11.28, -16.05],
              [17.0, -15.82]]]}
LEVELS = [[0, 136.6,
  [[17.39, -11.96], [22.45, -11.79], [23.62, -10.46], [23.58, -7.44], [29.5, -6.73], [29.78, 27.74],
   [-12.16, 27.74], [-11.82, -0.13], [-29.03, 0.04], [-29.78, -27.74], [-26.04, -24.5], [-25.92, -18.02],
   [-12.21, -8.59], [-10.31, -11.26], [-12.59, -14.61], [-12.12, -17.68], [-8.46, -20.38],
   [-4.56, -19.32], [-0.76, -24.64], [4.26, -24.59], [5.02, -20.47], [10.33, -20.47], [11.27, -19.35],
   [11.28, -16.05], [17.0, -15.82]],
  []],
 [136.6, 164,
  [[-12.49, -16.51], [-6.95, -20.39], [-4.56, -19.32], [-0.76, -24.64], [5.01, -22.36], [5.02, -20.47],
   [8.5, -20.47], [11.27, -18.97], [12.65, 25.15], [10.15, 27.65], [-11.31, 27.74], [-12.15, 26.9],
   [-11.82, -0.13], [-13.56, -0.11], [-13.89, -9.74], [-12.21, -8.59], [-10.31, -11.26],
   [-12.09, -13.13]],
  []]]


def build(m):
    H = 164
    wall = curtain('97acb6')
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
            count = max(1, round(length / 3.85))
            for u in range(count):
                pane(u / count, (u + 0.3) / count, lo + 4, height - 4.7, edge, 0.26)
            if length > 8:
                floors = max(1, round(height / 3.93))
                for f in range(1, floors, 1):
                    pane(0, 1, lo + f * height / floors, 0.42, band, 0.18)
    m.box(0.14, 12.52, H, 15.01, 9.31, 5, metal('828b8d'))
    if m.detail:
        for i in (-1, 1):
            m.column(0.14 + i * 3.75, 12.52, H + 5, 2.25, 0.85, metal('586569'))
