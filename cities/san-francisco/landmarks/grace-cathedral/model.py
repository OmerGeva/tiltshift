"""Grace Cathedral. Local measurements in metres. See source.json."""
from math import hypot
from art import ashlar, edges, glass, lit, metal, window

PLACE = {'name': 'Grace Cathedral',
 'at': [-122.4135482, 37.79193191],
 'angle': 17.983,
 'group': 'attraction',
 'order': 18,
 'view': [0, 0, 29.4, 17.78, 44, 240],
 'detail': 54,
 'replace': [[[11.93, 31.51], [8.81, 31.99], [4.55, 4.21], [-3.76, 5.47], [-1.69, 13.59], [-2.45, 14.7],
              [-3.78, 14.94], [-5.04, 13.32], [-13.49, 14.63], [-14.06, 16.51], [-15.31, 16.74],
              [-16.56, 14.95], [-34.59, 17.06], [-33.24, 25.66], [-42.03, 27.04], [-45.48, 9.82],
              [-29.37, 7.1], [-29.87, 3.81], [-35.7, 4.7], [-36.03, 6.27], [-42.23, 6.05], [-47.23, 1.69],
              [-48.49, -5.37], [-45.13, -10.8], [-42.89, -10.55], [-43.57, -14.84], [-47.12, -14.28],
              [-50.23, -16.74], [-50.88, -20.93], [-48.73, -24.19], [-27.7, -27.49], [-27.51, -26.35],
              [-22.55, -27.14], [-23.39, -28.84], [-22.64, -29.93], [-21.34, -30.17], [-20.08, -28.47],
              [-11.69, -29.78], [-11.09, -31.74], [-9.78, -31.99], [-8.43, -29.91], [-9.11, -28.92],
              [-8.09, -22.38], [35.21, -28.95], [34.92, -30.78], [42.71, -31.98], [43.97, -23.87],
              [42.72, -23.67], [42.94, -22.2], [49.18, -23.15], [49.63, -20.2], [48.78, -20.07],
              [50.88, -11.75], [44.67, -10.81], [45.02, -8.55], [46.52, -8.77], [47.67, -1.04],
              [39.87, 0.13], [39.67, -1.12], [7.68, 3.74]]]}
LEVELS = [[0, 32,
  [[11.72, 30.18], [8.81, 31.99], [4.55, 4.21], [-3.76, 5.47], [-2.45, 14.7], [-5.04, 13.32],
   [-13.49, 14.63], [-15.31, 16.74], [-16.56, 14.95], [-34.59, 17.06], [-33.24, 25.66], [-42.03, 27.04],
   [-45.48, 9.82], [-29.37, 7.1], [-29.87, 3.81], [-35.7, 4.7], [-36.03, 6.27], [-42.23, 6.05],
   [-47.23, 1.69], [-48.49, -5.37], [-45.13, -10.8], [-42.89, -10.55], [-43.57, -14.84], [-47.12, -14.28],
   [-50.23, -16.74], [-50.88, -20.93], [-48.73, -24.19], [-22.55, -27.14], [-22.64, -29.93],
   [-20.08, -28.47], [-11.69, -29.78], [-9.78, -31.99], [-8.09, -22.38], [35.21, -28.95], [34.92, -30.78],
   [42.71, -31.98], [42.94, -22.2], [49.18, -23.15], [50.88, -11.75], [44.67, -10.81], [47.67, -1.04],
   [7.68, 3.74]],
  []]]


def build(m):
    stone = ashlar('e4d6bb')
    trim = metal('d7d5c9')
    H = 53
    wall = ashlar('b4ac96')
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
            rows = max(1, round((height - 4) / 3.93))
            for row in range(rows):
                z = lo + 4.5 + row * (height - 4) / rows
                for col in range(cols):
                    pane((col + 0.2) / cols, (col + 0.8) / cols, z, (height - 5) / rows * 0.63, window('536772'))
    for s in (-1, 1):
        x, y, r = (38, -15 + s * 10, 5)
        m.box(x, y, 0, 2 * r, 2 * r, H - 12, stone)
        for u in (-1, 1):
            m.box(x + u * r, y, H - 22, 0.32, r, 7, glass('55585a'))
        m.box(x, y, H - 12, 2 * r + 1, 2 * r + 1, 1, trim)
        for u in (-1, 1):
            for v in (-1, 1):
                m.column(x + u * r, y + v * r, H - 11, 0.88, 10, stone, 5, 0.1)

    m.prism([(-41,-8),(33,-20),(35,-6),(-39,6)],32,43,metal('778383'),roof=[(-40,-1),(34,-13.5),(34,-12),(-40,.5)])
    for x in range(-32,32,8):
        y = -7-x*.16
        for side in (-1,1):
            m.beam((x,y+side*15,19),(x,y+side*7,34),.94,stone)
    for r,c in [(5,stone),(4,glass('546985'))]:
        m.beam((43,-15,24),(46-r*.25,-15,24),r,c,24)
