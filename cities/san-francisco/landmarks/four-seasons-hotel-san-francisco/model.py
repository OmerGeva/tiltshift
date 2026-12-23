"""Four Seasons Hotel San Francisco. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal

PLACE = {'name': 'Four Seasons Hotel San Francisco',
 'at': [-122.40427536, 37.78624142],
 'angle': 136.715,
 'group': 'building',
 'order': 92,
 'view': [0, 0, 53.2, 17.35, 54, -105],
 'detail': 54,
 'replace': [[[27.11, -25.41], [26.97, -29.18], [41.02, -29.72], [41.2, -30.39], [43.21, 17.0],
              [38.31, 17.16], [36.08, 32.37], [27.41, 33.73], [27.15, 30.85], [13.72, 33.21],
              [7.83, -3.84], [-2.95, -4.73], [-1.91, 31.76], [-28.68, 32.51], [-28.65, 33.31],
              [-40.86, 33.73], [-43.21, -33.04], [-21.62, -33.73], [-21.37, -25.82], [12.36, -26.39],
              [12.42, -24.86]]]}
LEVELS = [[0, 26.4,
  [[27.11, -25.41], [26.97, -29.18], [41.2, -30.39], [43.21, 17.0], [38.31, 17.16], [36.08, 32.37],
   [27.41, 33.73], [27.15, 30.85], [13.72, 33.21], [7.83, -3.84], [-2.95, -4.73], [-1.91, 31.76],
   [-40.86, 33.73], [-43.21, -33.04], [-21.62, -33.73], [-21.37, -25.82]],
  []],
 [26.4, 121,
  [[-6.72, -19.22], [-4.13, -25.82], [27.11, -25.41], [26.97, -29.18], [33.9, -27.65], [35.16, 2.61],
   [38.9, 15.15], [32.65, 32.65], [27.34, 33.02], [27.15, 30.85], [13.64, 32.69], [7.83, -3.84],
   [-2.95, -4.73], [-2.87, -2.13], [-11.4, -2.35], [-15.15, -15.15]],
  []]]


def build(m):
    H = 121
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
    m.box(21.77, 0.24, H, 16.28, 10.09, 2, metal('828b8d'))
    if m.detail:
        for i in (-1, 1):
            m.column(21.77 + i * 4.07, 0.24, H + 2, 2.44, 0.85, metal('586569'))
