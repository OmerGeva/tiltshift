"""Millennium Tower. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal

PLACE = {'name': 'Millennium Tower',
 'at': [-122.39617431, 37.79041474],
 'angle': 134.944,
 'group': 'building',
 'order': 52,
 'view': [0, 0, 86.7, 17.1, 54, -103],
 'detail': 54,
 'replace': [[[22.89, -14.78], [23.91, 13.34], [13.61, 13.22], [11.86, 16.51], [-23.91, 16.51],
              [-23.88, -14.77], [-10.0, -14.67], [-8.62, -16.51], [11.66, -16.49], [12.71, -14.66]]]}
LEVELS = [[0, 197,
  [[22.89, -14.78], [23.91, 13.34], [13.61, 13.22], [11.86, 16.51], [-23.91, 16.51], [-23.88, -14.77],
   [-10.0, -14.67], [-8.62, -16.51], [11.66, -16.49], [12.71, -14.66]],
  []]]


def build(m):
    H = 197
    wall = curtain('6795ac')
    roof = metal('afaaa0')
    edge = metal('b6d1dc')
    lobby = glass('435968')
    band = metal('afbbc1')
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
                floors = max(1, round(height / 3.72))
                for f in range(1, floors, 1):
                    pane(0, 1, lo + f * height / floors, 0.42, band, 0.18)
    m.box(-0.25, -0.72, H, 19.57, 12.13, 2, metal('828b8d'))
    if m.detail:
        for i in (-1, 1):
            m.column(-0.25 + i * 4.89, -0.72, H + 2, 2.94, 0.85, metal('586569'))
