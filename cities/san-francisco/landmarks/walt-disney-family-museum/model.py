"""Walt Disney Family Museum. Local measurements in metres. See source.json."""
from math import hypot
from art import brick, edges, glass, lit, metal, window

PLACE = {'name': 'Walt Disney Family Museum',
 'at': [-122.45872575, 37.80137946],
 'angle': 58.707,
 'group': 'attraction',
 'order': 38,
 'view': [0, 0, 7.0, 19.07, 54, -27],
 'detail': 54,
 'replace': [[[20.35, 8.18], [21.64, 8.18], [21.64, 19.09], [9.33, 19.08], [9.33, 17.33], [5.75, 17.29],
              [5.74, 18.03], [-9.36, 17.24], [-9.37, 19.09], [-21.68, 19.07], [-21.66, 8.16],
              [-20.37, 8.16], [-20.35, -0.76], [-23.56, -0.76], [-23.55, -16.57], [-22.77, -16.58],
              [-22.78, -18.97], [-6.9, -19.05], [-6.9, -18.12], [22.65, -19.09], [22.66, -16.54],
              [23.56, -16.54], [23.55, -0.74], [20.34, -0.74]]]}
LEVELS = [[0, 10.6,
  [[20.35, 8.18], [21.64, 8.18], [21.64, 19.09], [9.33, 19.08], [9.33, 17.33], [5.75, 17.29],
   [5.74, 18.03], [-9.36, 17.24], [-9.37, 19.09], [-21.68, 19.07], [-21.66, 8.16], [-20.37, 8.16],
   [-20.35, -0.76], [-23.56, -0.76], [-23.55, -16.57], [-22.77, -16.58], [-22.78, -18.97], [-6.9, -19.05],
   [-6.9, -18.12], [22.65, -19.09], [22.66, -16.54], [23.56, -16.54], [23.55, -0.74], [20.34, -0.74]],
  []],
 [10.6, 16,
  [[-20.15, -17.65], [21.4, -17.65], [23.56, -15.49], [23.55, -3.11], [21.85, -0.73], [20.34, -0.74],
   [21.4, 15.15], [12.35, 17.65], [9.85, 15.15], [9.6, -0.7], [-3.86, -2.34], [-8.55, 3.43],
   [-8.6, 15.15], [-18.9, 17.65], [-21.4, 15.15], [-20.35, -0.76], [-23.52, -0.76]],
  []]]


def build(m):
    wall = brick('a65f48')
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

    for lo,hi,plan,holes in LEVELS:
        if hi<9 or holes:
            continue
        for a,b in edges(plan):
            length = hypot(b[0]-a[0],b[1]-a[1])
            if m.detail and length>20:
                for i in range(1,int(length/6)):
                    t = i/int(length/6)
                    m.box(a[0]*(1-t)+b[0]*t,a[1]*(1-t)+b[1]*t,hi-.8,.8,.8,1.1,edge)
