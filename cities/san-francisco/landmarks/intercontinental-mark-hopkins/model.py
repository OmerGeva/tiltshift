"""InterContinental Mark Hopkins. Local measurements in metres. See source.json."""
from math import hypot
from art import ashlar, edges, glass, lit, metal, window

PLACE = {'name': 'InterContinental Mark Hopkins',
 'at': [-122.41024727, 37.79147471],
 'angle': 98.992,
 'group': 'attraction',
 'order': 33,
 'view': [0, 0, 41.4, 17.74, 54, -67],
 'detail': 54,
 'replace': [[[31.18, -29.55], [31.93, 8.23], [25.86, 8.33], [22.82, 11.39], [24.5, 13.18],
              [23.87, 15.91], [21.09, 17.26], [20.94, 18.76], [19.41, 18.97], [18.0, 21.78],
              [15.58, 22.13], [13.7, 20.55], [10.23, 24.04], [10.18, 29.44], [-15.14, 29.59],
              [-19.11, 29.34], [-20.82, 28.33], [-30.68, 28.34], [-30.72, 13.66], [-31.93, 13.66],
              [-31.93, -29.59]]]}
LEVELS = [[0, 22.6,
  [[31.18, -29.55], [31.93, 8.23], [25.86, 8.33], [22.82, 11.39], [24.5, 13.18], [23.87, 15.91],
   [21.09, 17.26], [20.94, 18.76], [19.41, 18.97], [18.0, 21.78], [15.58, 22.13], [13.7, 20.55],
   [10.23, 24.04], [10.18, 29.44], [-15.14, 29.59], [-20.82, 28.33], [-30.68, 28.34], [-30.72, 13.66],
   [-31.93, 13.66], [-31.93, -29.59]],
  []],
 [22.6, 63.8,
  [[-22.85, 26.88], [-22.85, 15.62], [-16.4, 7.35], [-4.22, 7.03], [-3.9, -1.4], [10.85, -10.55],
   [13.6, -22.65], [23.9, -23.9], [31.86, -20.49], [31.92, 4.57], [27.89, 8.26], [25.86, 8.33],
   [22.82, 11.39], [23.59, 12.21], [10.23, 24.04], [7.99, 29.44], [-19.11, 29.34]],
  []],
 [63.8, 94,
  [[9.41, -9.66], [12.35, -10.15], [27.85, 6.88], [6.1, 28.9], [2.1, 20.55], [-5.15, 16.4], [-3.9, -1.4]],
  []]]


def build(m):
    wall = ashlar('cec5b3')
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
            for col in range(cols):
                pane(col / cols, (col + 0.12) / cols, lo + 3.9, height - 4.7, edge, 0.34)
            pane(0, 1, hi - 2, 0.55, edge, 0.31)
