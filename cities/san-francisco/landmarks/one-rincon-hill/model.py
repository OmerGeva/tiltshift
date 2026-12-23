"""One Rincon Hill. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal

PLACE = {'name': 'One Rincon Hill',
 'at': [-122.39215966, 37.78598407],
 'angle': 134.422,
 'group': 'building',
 'order': 53,
 'view': [0, 0, 81.0, 16.98, 54, -102],
 'detail': 54,
 'replace': [[[13.41, -26.95], [13.55, -24.65], [38.56, -22.76], [38.29, 17.2], [41.16, 17.23],
              [40.96, 27.62], [30.63, 27.49], [30.7, 23.77], [15.6, 23.99], [15.61, 23.06], [4.06, 22.94],
              [4.07, 21.44], [-0.56, 21.46], [-0.56, 24.79], [-5.78, 24.49], [-5.25, 26.37],
              [-8.42, 27.22], [-19.77, 27.53], [-31.83, 24.48], [-35.4, 22.74], [-34.06, 22.64],
              [-34.02, 21.63], [-41.16, 21.66], [-40.63, -13.91], [1.49, -13.45], [1.68, -27.48]]]}
LEVELS = [[0, 18.4,
  [[13.41, -26.95], [13.55, -24.65], [38.56, -22.76], [38.29, 17.2], [41.16, 17.23], [40.96, 27.62],
   [30.63, 27.49], [30.7, 23.77], [15.6, 23.99], [4.06, 22.94], [4.07, 21.44], [-0.56, 21.46],
   [-0.56, 24.79], [-5.78, 24.49], [-5.25, 26.37], [-8.42, 27.22], [-19.77, 27.53], [-31.83, 24.48],
   [-35.4, 22.74], [-34.02, 21.63], [-41.16, 21.66], [-40.63, -13.91], [1.49, -13.45], [1.68, -27.48]],
  []],
 [18.4, 184,
  [[-38.9, 2.35], [-30.15, -3.9], [-4.85, -1.4], [2.65, 4.85], [1.48, 21.45], [-8.46, 27.22],
   [-19.77, 27.53], [-31.83, 24.48], [-37.65, 18.9], [-36.41, 8.64]],
  []]]


def build(m):
    H = 184
    wall = curtain('6795ac')
    roof = metal('afaaa0')
    edge = metal('b6d1dc')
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
            if length > 8:
                floors = max(1, round(height / 3.93))
                for f in range(1, floors, 1):
                    pane(0, 1, lo + f * height / floors, 0.42, band, 0.18)
    m.box(-17.5, 13.77, H, 16.98, 10.53, 3, metal('828b8d'))
    if m.detail:
        for i in (-1, 1):
            m.column(-17.5 + i * 4.24, 13.77, H + 3, 2.55, 0.85, metal('586569'))
