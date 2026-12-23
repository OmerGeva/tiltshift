"""Phillip Burton Federal Building. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal

PLACE = {'name': 'Phillip Burton Federal Building',
 'at': [-122.41809519, 37.78192164],
 'angle': 9.151,
 'group': 'building',
 'order': 97,
 'view': [0, 0, 45.3, 17.23, 54, 23],
 'detail': 54,
 'replace': [[[15.57, -19.07], [61.25, -19.05], [61.26, 27.41], [-61.25, 27.4], [-61.26, -19.06],
              [-15.52, -19.07], [-15.5, -27.41], [15.59, -27.32]]]}
LEVELS = [[0, 93.3,
  [[15.57, -19.07], [61.25, -19.05], [61.26, 27.41], [-61.25, 27.4], [-61.26, -19.06], [-15.52, -19.07],
   [-15.5, -27.41], [15.59, -27.32]],
  []],
 [93.3, 103,
  [[-33.9, -8.9], [-20.62, -6.6], [-3.9, -10.15], [31.25, -7.65], [33.9, -10.15], [36.4, -7.65],
   [36.4, 12.65], [33.9, 15.15], [-33.9, 15.15], [-36.4, 12.65], [-36.4, -6.4]],
  [[[17.65, -3.75], [16.48, 10.42], [24.17, 12.27], [26.02, -2.92]]]]]


def build(m):
    H = 103
    wall = curtain('918f87')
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
            count = max(1, round(length / 3.4))
            for u in range(count):
                pane(u / count, (u + 0.18) / count, lo + 4, height - 4.7, edge, 0.26)
            if length > 8:
                floors = max(1, round(height / 3.72))
                for f in range(1, floors, 4):
                    pane(0, 1, lo + f * height / floors, 0.42, band, 0.18)
    m.box(0.0, 3.12, H, 14.91, 9.24, 3, metal('828b8d'))
    if m.detail:
        for i in (-1, 1):
            m.column(0.0 + i * 3.73, 3.12, H + 3, 2.24, 0.85, metal('586569'))
