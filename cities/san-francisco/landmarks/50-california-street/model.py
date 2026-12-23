"""50 California Street. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal

PLACE = {'name': '50 California Street',
 'at': [-122.3973671, 37.7940914],
 'angle': 99.174,
 'group': 'building',
 'order': 71,
 'view': [0, 0, 65.1, 17.33, 54, -67],
 'detail': 54,
 'replace': [[[30.77, -11.2], [30.96, 20.86], [-30.96, 20.85], [-30.92, -11.32], [-22.46, -11.28],
              [-22.44, -20.86], [13.15, -20.68], [13.13, -11.2]]]}
LEVELS = [[0, 148,
  [[30.77, -11.2], [30.96, 20.86], [-30.96, 20.85], [-30.92, -11.32], [-22.46, -11.28], [-22.44, -20.86],
   [13.15, -20.68], [13.13, -11.2]],
  []]]


def build(m):
    H = 148
    wall = curtain('9e897d')
    roof = metal('afaaa0')
    edge = metal('c3a58d')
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
    m.box(-0.04, 4.83, H, 19.88, 12.32, 5, metal('828b8d'))
    if m.detail:
        for i in (-1, 1):
            m.column(-0.04 + i * 4.97, 4.83, H + 5, 2.98, 0.85, metal('586569'))
