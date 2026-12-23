"""345 California Center. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal

PLACE = {'name': '345 California Center',
 'at': [-122.40045137, 37.79259264],
 'angle': 9.099,
 'group': 'building',
 'order': 51,
 'view': [0, 0, 93.3, 16.83, 54, 23],
 'detail': 54,
 'replace': [[[42.38, -22.17], [42.38, 22.14], [-38.5, 22.5], [-38.51, 20.81], [-42.38, 20.81],
              [-41.42, -21.68], [-16.78, -22.5]]]}
LEVELS = [[0, 19.8,
  [[42.38, -22.17], [42.38, 22.14], [-38.5, 22.5], [-38.51, 20.81], [-42.38, 20.81], [-41.42, -21.68]],
  [[[35.7, 1.19], [32.51, 4.4], [40.08, 11.24], [40.13, -9.37], [32.39, -2.11]],
   [[-39.21, -9.34], [-39.22, 12.31], [-30.84, 4.01], [-33.83, 1.03], [-29.94, -2.89]]]],
 [19.8, 105.7,
  [[-7.18, -16.45], [0.77, -22.4], [10.24, -22.35], [11.98, -16.53], [23.9, -15.15], [33.71, -3.38],
   [32.39, -2.11], [35.48, 0.98], [23.9, 15.15], [20.34, 15.64], [20.16, 22.12], [12.82, 17.7],
   [1.25, 17.65], [-3.23, 22.27], [-9.43, 22.31], [-33.51, 6.66], [-30.84, 4.01], [-33.01, 1.85],
   [-29.94, -2.89], [-31.4, -6.4], [-22.65, -15.15]],
  []],
 [105.7, 189,
  [[3.75, -2.65], [19.85, -15.15], [35.43, 0.93], [22.65, 15.15], [5.42, 3.98], [-3.75, 3.9],
   [-20.91, 14.84], [-33.01, 1.85], [-23.9, -13.9], [-18.6, -13.9], [-2.92, -2.73]],
  []]]


def build(m):
    trim = metal('d7d5c9')
    wall = curtain('74878d')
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
            count = max(1, round(length / 2.95))
            for u in range(count):
                pane(u / count, (u + 0.3) / count, lo + 4, height - 4.7, edge, 0.26)
            if length > 8:
                floors = max(1, round(height / 3.51))
                for f in range(1, floors, 4):
                    pane(0, 1, lo + f * height / floors, 0.42, band, 0.18)
    for s in (-1, 1):
        m.column(s * 21, 0, 151, 6, 44, metal('a7adb2'), 8)
        m.column(s * 21, 0, 195, 1, 17, trim, 8, 0.25)
        m.light(s * 21, 0, 212, 8, 'ff6432', True)
