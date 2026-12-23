"""275 Battery Street. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal

PLACE = {'name': '275 Battery Street',
 'at': [-122.40045557, 37.7938713],
 'angle': 9.194,
 'group': 'building',
 'order': 89,
 'view': [0, 0, 68.2, 17.68, 44, 185],
 'detail': 54,
 'replace': [[[20.65, 18.79], [-20.73, 18.72], [-20.69, -18.48], [20.76, -18.79]]]}
LEVELS = [[0, 93.8, [[20.65, 18.79], [-20.73, 18.72], [-20.69, -18.48], [20.76, -18.79]], []],
 [93.8, 123,
  [[-13.23, -7.78], [-6.4, -15.15], [7.65, -15.15], [13.14, -7.84], [18.9, -7.65], [20.77, -5.78],
   [20.78, 4.08], [11.89, 6.59], [8.9, 12.65], [-8.9, 12.65], [-13.14, 6.59], [-18.9, 6.4],
   [-20.73, 4.57], [-20.7, -7.1], [-18.9, -8.9]],
  []]]


def build(m):
    H = 123
    wall = curtain('9e897d')
    roof = metal('afaaa0')
    edge = metal('c3a58d')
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
            count = max(1, round(length / 4.3))
            for u in range(count):
                pane(u / count, (u + 0.18) / count, lo + 4, height - 4.7, edge, 0.26)
            if length > 8:
                floors = max(1, round(height / 4.14))
                for f in range(1, floors, 4):
                    pane(0, 1, lo + f * height / floors, 0.42, band, 0.18)
    m.box(0.03, -0.85, H, 16.74, 10.38, 3, metal('828b8d'))
    if m.detail:
        for i in (-1, 1):
            m.column(0.03 + i * 4.18, -0.85, H + 3, 2.51, 0.85, metal('586569'))
