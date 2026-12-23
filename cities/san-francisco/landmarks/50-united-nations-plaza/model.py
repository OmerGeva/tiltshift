"""50 United Nations Plaza. Local measurements in metres. See source.json."""
from math import hypot
from art import ashlar, edges, glass, lit, metal, window

PLACE = {'name': '50 United Nations Plaza',
 'at': [-122.41446439, 37.78042236],
 'angle': 9.081,
 'group': 'attraction',
 'order': 25,
 'view': [0, 0, 15.4, 17.83, 54, 23],
 'detail': 54,
 'replace': [[[56.38, 34.62], [37.2, 34.55], [37.35, 32.79], [-37.31, 32.83], [-37.27, 34.59],
              [-56.47, 34.62], [-56.42, 30.13], [-55.54, 30.1], [-57.12, 30.1], [-57.02, -20.39],
              [-56.34, -25.87], [-51.99, -27.83], [-50.39, -29.62], [-49.41, -32.82], [-43.88, -33.05],
              [-42.9, -34.62], [43.06, -34.42], [43.92, -33.03], [49.3, -32.88], [51.2, -28.13],
              [56.26, -25.86], [56.39, -20.4], [57.1, -20.3], [57.12, 29.94]]]}
LEVELS = [[0, 25.3,
  [[56.38, 34.62], [37.2, 34.55], [37.35, 32.79], [-37.31, 32.83], [-37.27, 34.59], [-56.47, 34.62],
   [-56.34, -25.87], [-51.99, -27.83], [-49.41, -32.82], [-42.9, -34.62], [43.06, -34.42], [49.3, -32.88],
   [51.2, -28.13], [56.26, -25.86], [57.1, -20.3]],
  [[[6.31, 13.51], [38.09, 13.53], [37.58, -9.73], [33.45, -14.13], [-34.18, -14.35], [-38.0, -10.34],
    [-37.85, 13.68], [5.78, 12.09]]]],
 [25.3, 29.5,
  [[-55.15, -23.9], [-41.4, -33.9], [40.15, -33.9], [47.65, -31.4], [55.15, -23.9], [55.15, 30.15],
   [52.65, 32.65], [38.6, 32.65], [36.1, 30.15], [36.63, 13.49], [38.09, 13.53], [37.58, -9.73],
   [33.45, -14.13], [-34.18, -14.35], [-38.0, -10.34], [-36.1, 30.15], [-38.6, 32.65], [-52.65, 32.65],
   [-56.4, 27.65]],
  []],
 [29.5, 35,
  [[-2.5, -28.9], [-0.15, -31.4], [2.39, -28.91], [43.9, -27.65], [50.15, -22.65], [50.15, 26.4],
   [43.6, 28.9], [37.35, 22.65], [39.84, 18.86], [37.99, 1.08], [39.84, -2.61], [33.02, -17.22],
   [18.6, -14.85], [14.89, -17.34], [6.32, -13.52], [-6.32, -13.55], [-9.79, -16.08], [-27.65, -14.85],
   [-33.75, -17.35], [-39.77, -10.42], [-38.6, -4.85], [-41.1, -1.25], [-38.6, 2.35], [-39.8, 16.57],
   [-36.44, 19.0], [-36.37, 21.48], [-44.85, 28.9], [-48.9, 28.9], [-51.4, 26.4], [-50.15, -22.65],
   [-45.15, -27.65], [-31.4, -30.15]],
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
            cols = max(1, round(length / 4.8))
            rows = max(1, round((height - 4) / 3.3))
            for row in range(rows):
                z = lo + 4.5 + row * (height - 4) / rows
                for col in range(cols):
                    pane((col + 0.2) / cols, (col + 0.8) / cols, z, (height - 5) / rows * 0.63, window('536772'))
            for col in range(cols):
                pane(col / cols, (col + 0.12) / cols, lo + 3.9, height - 4.7, edge, 0.34)
            pane(0, 1, hi - 2, 0.55, edge, 0.31)
