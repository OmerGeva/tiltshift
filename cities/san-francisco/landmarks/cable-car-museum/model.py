"""Cable Car Museum. Local measurements in metres. See source.json."""
from math import hypot
from art import brick, edges, glass, lit, metal, window

PLACE = {'name': 'Cable Car Museum',
 'at': [-122.41193011, 37.79491922],
 'angle': 99.099,
 'group': 'attraction',
 'order': 34,
 'view': [0, 0, 8.8, 18.36, 54, -67],
 'detail': 54,
 'replace': [[[41.88, 17.65], [40.89, 31.43], [0.56, 31.12], [0.56, 25.43], [-41.18, 25.46],
              [-40.47, 10.54], [-41.31, 7.6], [-42.02, 7.6], [-42.03, -31.43], [-0.25, -31.43],
              [-0.25, -29.6], [13.81, -29.59], [13.28, 10.44], [18.57, 10.44], [18.17, 18.0]]]}
LEVELS = [[0, 15.1,
  [[41.88, 17.65], [40.89, 31.43], [0.56, 31.12], [0.56, 25.43], [-41.18, 25.46], [-42.03, -31.43],
   [-0.25, -31.43], [-0.25, -29.6], [13.81, -29.59], [13.28, 10.44], [18.57, 10.44], [18.17, 18.0]],
  []],
 [15.1, 20,
  [[-42.02, -6.38], [-39.38, -11.6], [-37.35, -9.85], [-39.8, -5.93], [-36.57, -2.7], [-26.88, -5.35],
   [-23.86, -2.66], [-4.85, -3.9], [0.42, -1.48], [4.8, -4.68], [4.85, -18.9], [7.34, -21.14],
   [3.6, -28.9], [9.22, -29.6], [13.82, -21.55], [12.65, 10.15], [-0.52, 11.53], [-3.6, 18.9],
   [-27.65, 18.9], [-30.15, 16.4], [-28.05, 10.4], [-38.9, 11.4], [-41.3, 9.0]],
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
            cols = max(1, round(length / 4.8))
            rows = max(1, round((height - 4) / 4.14))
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
