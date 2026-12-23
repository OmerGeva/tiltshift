"""Fort Point. Local measurements in metres. See source.json."""
from math import hypot
from art import brick, edges, glass, lit, metal, window

PLACE = {'name': 'Fort Point',
 'at': [-122.47706369, 37.81055867],
 'angle': 22.74,
 'group': 'attraction',
 'order': 37,
 'view': [0, 0, 7.5, 18.28, 54, 189],
 'detail': 54,
 'replace': [[[44.62, 18.1], [41.22, 20.22], [30.71, 18.12], [22.22, 27.94], [18.32, 29.43],
              [-24.05, 20.99], [-30.13, 29.01], [-34.31, 29.43], [-40.18, 24.07], [-40.64, 20.03],
              [-33.71, 12.19], [-46.32, -25.02], [-42.37, -29.43], [26.81, -16.05], [33.52, 4.42],
              [44.03, 6.54], [46.32, 9.88]]]}
LEVELS = [[0, 16,
  [[44.62, 18.1], [41.22, 20.22], [30.71, 18.12], [22.22, 27.94], [18.32, 29.43], [-24.05, 20.99],
   [-30.13, 29.01], [-34.31, 29.43], [-40.18, 24.07], [-40.64, 20.03], [-33.71, 12.19], [-46.32, -25.02],
   [-42.37, -29.43], [26.81, -16.05], [33.52, 4.42], [44.03, 6.54], [46.32, 9.88]],
  [[[18.44, 11.24], [16.71, 9.18], [19.39, 6.22], [21.02, -2.4], [-25.92, -11.76], [-26.46, -8.96],
    [-28.95, -8.07], [-30.14, -1.61], [-21.74, 5.33], [-17.98, 5.22], [-17.92, 8.48], [-10.92, 14.26],
    [16.88, 19.5]]]]]


def build(m):
    wall = brick('a25e47')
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
    for y in (-1, 1):
        for x in range(-24, 25, 6):
            m.box(x, y * 24, 16, 3, 1.2, 1.7, brick('9b6453'))

    m.column(28,-16,16,3.7,4,metal('373b3c'),8)
    m.column(28,-16,20,2.6,4,lit('ffda88'),8)
    m.column(28,-16,24,3,2,metal('525050'),8,.3)
