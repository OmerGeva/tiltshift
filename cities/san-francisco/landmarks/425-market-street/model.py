"""425 Market Street. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal

PLACE = {'name': '425 Market Street',
 'at': [-122.39815612, 37.79120755],
 'angle': 134.879,
 'group': 'building',
 'order': 66,
 'view': [0, 0, 88.7, 17.24, 44, 60],
 'detail': 54,
 'replace': [[[-31.34, 19.92], [-31.34, -20.01], [-30.57, -20.77], [30.39, -20.66], [31.27, -19.72],
              [31.34, 19.9], [30.49, 20.7], [-30.51, 20.78]]]}
LEVELS = [[0, 160,
  [[-31.34, 19.92], [-31.34, -20.01], [-30.57, -20.77], [30.39, -20.66], [31.27, -19.72], [31.34, 19.9],
   [30.49, 20.7], [-30.51, 20.78]],
  []]]


def build(m):
    H = 160
    wall = curtain('97acb6')
    roof = metal('afaaa0')
    edge = metal('dbd7c9')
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
            count = max(1, round(length / 2.95))
            for u in range(count):
                pane(u / count, (u + 0.24) / count, lo + 4, height - 4.7, edge, 0.26)
            if length > 8:
                floors = max(1, round(height / 3.51))
                for f in range(1, floors, 1):
                    pane(0, 1, lo + f * height / floors, 0.42, band, 0.18)
    m.box(-0.02, 0.09, H, 20.0, 12.4, 4, metal('828b8d'))
    if m.detail:
        for i in (-1, 1):
            m.column(-0.02 + i * 5.0, 0.09, H + 4, 3.0, 0.85, metal('586569'))
