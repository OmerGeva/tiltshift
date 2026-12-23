"""Four Embarcadero Center. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal

PLACE = {'name': 'Four Embarcadero Center',
 'at': [-122.3962219, 37.79530629],
 'angle': 9.227,
 'group': 'building',
 'order': 57,
 'view': [0, 0, 76.6, 17.11, 54, 23],
 'detail': 54,
 'replace': [[[33.96, 23.78], [-29.14, 24.64], [-29.13, 6.66], [-29.55, 5.68], [-34.38, 5.63],
              [-34.56, -0.08], [-33.22, -0.08], [-33.26, -7.21], [-29.11, -7.38], [-29.1, -24.64],
              [32.1, -24.64], [32.55, -17.48], [34.56, -17.36]]]}
LEVELS = [[0, 117.6,
  [[33.96, 23.78], [-29.14, 24.64], [-29.13, 6.66], [-29.55, 5.68], [-34.38, 5.63], [-34.56, -0.08],
   [-33.22, -0.08], [-33.26, -7.21], [-29.11, -7.38], [-29.1, -24.64], [32.1, -24.64], [32.55, -17.48],
   [34.56, -17.36]],
  []],
 [117.6, 174,
  [[-23.6, 16.4], [-29.1, 10.62], [-30.15, -5.15], [-26.4, -8.9], [32.65, -7.65], [34.4, -5.9],
   [34.34, -2.4], [31.4, 7.65], [-25.21, 6.42], [-27.33, 10.21], [-22.35, 13.6]],
  []]]


def build(m):
    H = 174
    wall = curtain('788993')
    roof = metal('afaaa0')
    edge = metal('d5cbb7')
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
    m.box(1.69, 2.01, H, 6.19, 3.84, 3, metal('828b8d'))
    if m.detail:
        for i in (-1, 1):
            m.column(1.69 + i * 1.55, 2.01, H + 3, 0.93, 0.85, metal('586569'))
