"""One Embarcadero Center. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal

PLACE = {'name': 'One Embarcadero Center',
 'at': [-122.39961386, 37.79453113],
 'angle': 9.463,
 'group': 'building',
 'order': 58,
 'view': [0, 0, 76.1, 17.07, 54, 23],
 'detail': 54,
 'replace': [[[38.59, 20.89], [-8.61, 20.32], [-8.74, 21.14], [-9.39, 18.39], [-13.04, 17.97],
              [-37.7, 18.22], [-38.59, 1.28], [-37.34, 1.16], [-37.41, -3.11], [-31.13, -3.29],
              [-31.09, -4.85], [-32.38, -4.78], [-32.37, -9.25], [-29.77, -9.39], [-29.94, -10.89],
              [-31.19, -10.9], [-31.39, -14.8], [-18.91, -14.9], [-19.17, -16.59], [-20.46, -16.62],
              [-20.38, -21.14], [17.7, -21.14], [17.94, -16.37], [16.24, -16.24], [16.28, -15.17],
              [36.11, -15.32], [36.39, -10.86], [33.6, -10.84], [33.65, -9.55], [35.34, -9.56],
              [35.18, -5.0], [33.72, -4.96], [33.82, -2.14], [38.52, -2.22]]]}
LEVELS = [[0, 11.1,
  [[38.58, 19.76], [-8.74, 21.14], [-9.39, 18.39], [-13.04, 17.97], [-37.7, 18.22], [-37.41, -3.11],
   [-31.13, -3.29], [-32.37, -9.25], [-29.77, -9.39], [-31.39, -14.8], [-18.91, -14.9], [-20.38, -21.14],
   [17.7, -21.14], [17.94, -16.37], [16.28, -15.17], [36.11, -15.32], [36.39, -10.86], [33.6, -10.84],
   [35.34, -9.56], [33.82, -2.14], [38.52, -2.22]],
  [[[22.96, 6.75], [16.1, 6.76], [17.58, 12.24], [-26.1, 12.36], [-25.28, 6.82], [-32.11, 6.82],
    [-31.77, 16.6], [23.26, 15.99]]]],
 [11.1, 131.8,
  [[-20.42, -19.23], [-19.08, -21.14], [16.64, -21.14], [17.94, -16.37], [16.28, -15.17], [35.66, -15.31],
   [36.39, -10.86], [33.6, -10.84], [35.29, -7.95], [31.45, -2.82], [32.65, 3.9], [16.1, 6.76],
   [17.65, 8.49], [16.66, 12.24], [-24.19, 12.35], [-26.23, 10.22], [-25.28, 6.82], [-32.11, 6.82],
   [-32.65, 11.4], [-38.49, 5.56], [-38.59, 1.28], [-35.57, -3.16], [-31.13, -3.29], [-32.09, -9.26],
   [-29.77, -9.39], [-31.28, -12.69], [-18.91, -14.9]],
  []],
 [131.8, 173,
  [[-28.9, -12.65], [33.9, -11.4], [35.29, -7.95], [23.9, 3.9], [16.25, 1.4], [-35.15, 1.4],
   [-37.39, -1.52], [-31.13, -3.29], [-32.38, -7.89], [-29.77, -9.39]],
  []]]


def build(m):
    H = 173
    wall = curtain('788993')
    roof = metal('afaaa0')
    edge = metal('d5cbb7')
    lobby = glass('435968')
    band = metal('637581')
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
                pane(u / count, (u + 0.24) / count, lo + 4, height - 4.7, edge, 0.26)
            if length > 8:
                floors = max(1, round(height / 3.93))
                for f in range(1, floors, 4):
                    pane(0, 1, lo + f * height / floors, 0.42, band, 0.18)
    m.box(0.63, -5.59, H, 8.02, 4.97, 4, metal('828b8d'))
    if m.detail:
        for i in (-1, 1):
            m.column(0.63 + i * 2.01, -5.59, H + 4, 1.2, 0.85, metal('586569'))
