"""War Memorial Opera House. Local measurements in metres. See source.json."""
from math import hypot
from art import ashlar, edges, glass, lit, metal, window

PLACE = {'name': 'War Memorial Opera House',
 'at': [-122.42091705, 37.77856837],
 'angle': 9.156,
 'group': 'attraction',
 'order': 22,
 'view': [0, 0, 20.2, 17.84, 54, -75],
 'detail': 54,
 'replace': [[[41.12, 35.63], [30.02, 35.01], [28.58, 33.48], [28.67, 29.81], [26.0, 28.11],
              [26.0, 27.09], [-30.03, 27.43], [-33.58, 26.49], [-33.5, 22.92], [-49.52, 23.5],
              [-50.75, 22.84], [-50.95, -22.76], [-37.47, -23.37], [-34.1, -22.69], [-33.79, -26.38],
              [-30.02, -27.2], [25.85, -27.24], [28.64, -29.81], [28.66, -33.59], [30.03, -34.93],
              [41.13, -35.63], [42.71, -34.95], [44.04, -33.65], [44.64, -29.0], [48.02, -27.25],
              [48.1, -25.2], [49.71, -25.19], [49.71, -23.73], [51.23, -23.69], [51.23, 23.54],
              [49.82, 23.61], [49.73, 25.06], [48.03, 25.03], [47.95, 27.14], [44.1, 30.16],
              [44.26, 33.8]]]}
LEVELS = [[0, 30.2,
  [[41.12, 35.63], [30.02, 35.01], [26.0, 27.09], [-30.03, 27.43], [-33.58, 26.49], [-33.5, 22.92],
   [-50.75, 22.84], [-50.95, -22.76], [-34.1, -22.69], [-33.79, -26.38], [-30.02, -27.2], [25.85, -27.24],
   [30.03, -34.93], [42.71, -34.95], [44.64, -29.0], [51.23, -23.69], [51.23, 23.54], [48.03, 25.03],
   [44.1, 30.16], [44.26, 33.8]],
  []],
 [30.2, 39.9,
  [[-31.4, -17.65], [-27.65, -22.65], [-7.35, -22.65], [-4.85, -20.15], [-4.85, 20.15], [-7.35, 22.65],
   [-27.65, 22.65], [-31.4, 17.65]],
  []],
 [39.9, 46,
  [[-28.9, -17.65], [-26.4, -20.15], [-9.85, -20.15], [-7.35, -17.65], [-7.35, 17.65], [-9.85, 20.15],
   [-26.4, 20.15], [-28.9, 17.65]],
  []]]


def build(m):
    stone = ashlar('e4d6bb')
    trim = metal('d7d5c9')
    wall = ashlar('d8c6a9')
    roof = metal('afaaa0')
    edge = metal('dbd7c9')
    lobby = glass('435968')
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
            cols = max(1, round(length / 4.8))
            rows = max(1, round((height - 4) / 3.72))
            for row in range(rows):
                z = lo + 4.5 + row * (height - 4) / rows
                for col in range(cols):
                    pane((col + 0.2) / cols, (col + 0.8) / cols, z, (height - 5) / rows * 0.63, window('536772'))
            for col in range(cols):
                pane(col / cols, (col + 0.12) / cols, lo + 3.9, height - 4.7, edge, 0.34)
            pane(0, 1, hi - 2, 0.55, edge, 0.31)
    for t in range(-6, 7):
        m.column(50, t * 4, 6, 1, 19, stone)
    m.box(50, 0, 25, 5, 55, 2, trim)
