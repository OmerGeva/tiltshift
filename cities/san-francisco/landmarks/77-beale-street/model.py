"""77 Beale Street. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal

PLACE = {'name': '77 Beale Street',
 'at': [-122.39574038, 37.79178835],
 'angle': 44.676,
 'group': 'building',
 'order': 70,
 'view': [0, 0, 66.0, 17.33, 54, -13],
 'detail': 54,
 'replace': [[[29.31, 19.23], [23.38, 19.17], [23.37, 21.54], [-23.73, 21.82], [-23.68, 19.04],
              [-29.54, 19.02], [-29.36, -19.01], [-23.48, -19.0], [-23.48, -21.82], [22.38, -21.82],
              [23.6, -21.81], [23.68, -19.02], [29.54, -18.98]]]}
LEVELS = [[0, 150,
  [[29.31, 19.23], [23.38, 19.17], [23.37, 21.54], [-23.73, 21.82], [-23.68, 19.04], [-29.54, 19.02],
   [-29.36, -19.01], [-23.48, -19.0], [-23.48, -21.82], [22.38, -21.82], [23.6, -21.81], [23.68, -19.02],
   [29.54, -18.98]],
  []]]


def build(m):
    H = 150
    wall = curtain('554c48')
    roof = metal('afaaa0')
    edge = metal('745343')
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
            count = max(1, round(length / 2.5))
            for u in range(count):
                pane(u / count, (u + 0.24) / count, lo + 4, height - 4.7, edge, 0.26)
            if length > 8:
                floors = max(1, round(height / 3.3))
                for f in range(1, floors, 4):
                    pane(0, 1, lo + f * height / floors, 0.42, band, 0.18)
    m.box(-0.01, 0.02, H, 20.0, 12.4, 4, metal('828b8d'))
    if m.detail:
        for i in (-1, 1):
            m.column(-0.01 + i * 5.0, 0.02, H + 4, 3.0, 0.85, metal('586569'))
