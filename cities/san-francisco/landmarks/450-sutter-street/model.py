"""450 Sutter Street. Local measurements in metres. See source.json."""
from math import hypot
from art import ashlar, edges, glass, lit, metal, window

PLACE = {'name': '450 Sutter Street',
 'at': [-122.40786185, 37.78968424],
 'angle': 99.432,
 'group': 'building',
 'order': 98,
 'view': [0, 0, 56.6, 17.73, 44, 240],
 'detail': 54,
 'replace': [[[28.59, -20.93], [28.59, -2.77], [20.46, -2.88], [20.47, 20.93], [-28.59, 20.93],
              [-28.59, -20.93]]]}
LEVELS = [[0, 32.7,
  [[28.59, -20.93], [28.59, -2.77], [20.46, -2.88], [20.47, 20.93], [-28.59, 20.93], [-28.59, -20.93]],
  []],
 [32.7, 102,
  [[-22.66, 6.14], [-27.85, 4.38], [-23.05, 3.35], [-22.66, -0.11], [-27.65, -1.1], [-28.59, -5.23],
   [-23.14, -6.59], [-20.16, -11.14], [-21.98, -15.97], [-28.59, -16.09], [-26.62, -20.93],
   [-12.35, -20.15], [-8.02, -15.28], [-0.21, -13.92], [11.4, -15.15], [22.85, -4.38], [20.46, -2.88],
   [20.16, -1.36], [20.47, 16.32], [16.78, 20.93], [-26.4, 20.15], [-28.59, 14.76], [-22.84, 13.11]],
  []]]


def build(m):
    wall = ashlar('dfcfb1')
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
            cols = max(1, round(length / 5.6))
            rows = max(1, round((height - 4) / 3.93))
            for row in range(rows):
                z = lo + 4.5 + row * (height - 4) / rows
                for col in range(cols):
                    pane((col + 0.2) / cols, (col + 0.8) / cols, z, (height - 5) / rows * 0.63, window('536772'))
            for col in range(cols):
                pane(col / cols, (col + 0.12) / cols, lo + 3.9, height - 4.7, edge, 0.34)
            pane(0, 1, hi - 2, 0.55, edge, 0.31)
