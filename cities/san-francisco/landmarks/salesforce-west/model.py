"""Salesforce West. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal

PLACE = {'name': 'Salesforce West',
 'at': [-122.3972556, 37.79051471],
 'angle': 135.065,
 'group': 'building',
 'order': 55,
 'view': [0, 0, 101.4, 17.16, 44, 240],
 'detail': 54,
 'replace': [[[22.69, -18.52], [22.66, -16.92], [25.01, -16.18], [24.97, -14.64], [25.77, -14.68],
              [26.0, -10.16], [26.13, 14.5], [25.28, 14.51], [25.27, 16.06], [23.03, 16.81],
              [23.07, 18.44], [21.51, 18.4], [21.49, 19.13], [-21.29, 19.09], [-21.31, 18.36],
              [-22.87, 18.42], [-23.58, 16.11], [-25.1, 16.06], [-25.12, 14.51], [-26.13, 14.51],
              [-26.07, -14.65], [-25.1, -14.62], [-25.15, -16.15], [-22.81, -16.91], [-22.86, -18.5],
              [-21.27, -18.47], [-21.27, -19.23], [21.11, -19.23], [21.1, -18.46]]]}
LEVELS = [[0, 183,
  [[22.69, -18.52], [22.66, -16.92], [25.01, -16.18], [24.97, -14.64], [25.77, -14.68], [26.0, -10.16],
   [26.13, 14.5], [25.28, 14.51], [25.27, 16.06], [23.03, 16.81], [23.07, 18.44], [21.51, 18.4],
   [21.49, 19.13], [-21.29, 19.09], [-21.31, 18.36], [-22.87, 18.42], [-23.58, 16.11], [-25.1, 16.06],
   [-25.12, 14.51], [-26.13, 14.51], [-26.07, -14.65], [-25.1, -14.62], [-25.15, -16.15],
   [-22.81, -16.91], [-22.86, -18.5], [-21.27, -18.47], [-21.27, -19.23], [21.11, -19.23],
   [21.1, -18.46]],
  []]]


def build(m):
    H = 183
    wall = curtain('7294a2')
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
            if length > 8:
                floors = max(1, round(height / 3.3))
                for f in range(1, floors, 1):
                    pane(0, 1, lo + f * height / floors, 0.42, band, 0.18)
    m.box(-0.02, 2.17, H, 20.0, 12.4, 5, metal('828b8d'))
    if m.detail:
        for i in (-1, 1):
            m.column(-0.02 + i * 5.0, 2.17, H + 5, 3.0, 0.85, metal('586569'))
