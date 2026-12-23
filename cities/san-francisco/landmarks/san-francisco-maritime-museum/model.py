"""San Francisco Maritime Museum. Local measurements in metres. See source.json."""
from math import hypot
from art import ashlar, edges, glass, lit, metal, window

PLACE = {'name': 'San Francisco Maritime Museum',
 'at': [-122.42389724, 37.80640466],
 'angle': 9.184,
 'group': 'attraction',
 'order': 36,
 'view': [0, 0, 6.2, 18.54, 54, 23],
 'detail': 54,
 'replace': [[[6.03, -9.16], [6.37, -7.57], [31.8, -7.56], [36.4, -5.46], [38.75, -0.8], [37.58, 5.24],
              [35.49, 7.95], [32.8, 9.13], [-31.48, 9.28], [-34.26, 8.41], [-37.09, 5.76], [-38.82, 2.05],
              [-38.46, -1.61], [-36.31, -5.22], [-32.6, -7.34], [-6.83, -7.58], [-6.28, -9.14]]]}
LEVELS = [[0, 10.9,
  [[6.03, -9.16], [6.37, -7.57], [31.8, -7.56], [36.4, -5.46], [38.75, -0.8], [37.58, 5.24], [32.8, 9.13],
   [-31.48, 9.28], [-37.09, 5.76], [-38.82, 2.05], [-36.31, -5.22], [-32.6, -7.34]],
  []],
 [10.9, 14,
  [[-15.15, -6.4], [-6.8, -8.79], [21.4, -5.15], [26.4, -1.4], [26.4, 2.65], [15.15, 7.65],
   [-12.65, 7.65], [-17.65, 3.9], [-18.9, -1.4]],
  []]]


def build(m):
    wall = ashlar('e5e6da')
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
            cols = max(1, round(length / 4.0))
            rows = max(1, round((height - 4) / 3.51))
            for row in range(rows):
                z = lo + 4.5 + row * (height - 4) / rows
                for col in range(cols):
                    pane((col + 0.2) / cols, (col + 0.8) / cols, z, (height - 5) / rows * 0.63, window('536772'))
