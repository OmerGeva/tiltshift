"""One Sansome Street. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal

PLACE = {'name': 'One Sansome Street',
 'at': [-122.40129097, 37.79042276],
 'angle': 9.044,
 'group': 'building',
 'order': 61,
 'view': [0, 0, 93.1, 17.34, 44, 0],
 'detail': 54,
 'replace': [[[19.66, -18.07], [19.68, 18.15], [-16.79, 18.07], [-18.88, 17.09], [-19.58, 14.74],
              [-19.68, -12.81], [-18.61, -17.37], [-16.7, -18.15]]]}
LEVELS = [[0, 168,
  [[19.66, -18.07], [19.68, 18.15], [-16.79, 18.07], [-18.88, 17.09], [-19.68, -12.81], [-18.61, -17.37],
   [-16.7, -18.15]],
  []]]


def build(m):
    H = 168
    wall = curtain('7294a2')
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
            if length > 8:
                floors = max(1, round(height / 3.51))
                for f in range(1, floors, 1):
                    pane(0, 1, lo + f * height / floors, 0.42, band, 0.18)
    m.box(0.2, 2.14, H, 19.8, 12.28, 3, metal('828b8d'))
    if m.detail:
        for i in (-1, 1):
            m.column(0.2 + i * 4.95, 2.14, H + 3, 2.97, 0.85, metal('586569'))
