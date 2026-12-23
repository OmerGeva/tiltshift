"""Exploratorium. Local measurements in metres. See source.json."""
from math import hypot
from art import ashlar, edges, glass, lit, metal, window

PLACE = {'name': 'Exploratorium',
 'at': [-122.397808, 37.80179295],
 'angle': 35.374,
 'group': 'attraction',
 'order': 17,
 'view': [0, 0, 6.2, 17.0, 54, -3],
 'detail': 54,
 'replace': [[[123.12, 43.17], [126.1, 43.17], [126.48, 72.89], [-111.9, 72.89], [-112.35, 43.25],
              [-111.63, 25.74], [98.3, 24.36], [98.46, -10.3], [-97.02, -9.83], [-97.03, -13.87],
              [-98.33, -13.86], [-98.39, -26.53], [-118.44, -18.29], [-118.47, -17.35], [-125.48, -17.14],
              [-125.55, -35.97], [-126.48, -35.98], [-125.75, -72.89], [-115.12, -72.79],
              [-114.99, -67.43], [-97.05, -67.45], [-97.06, -59.69], [-85.33, -62.72], [-67.02, -64.51],
              [125.61, -65.32], [125.4, -27.41], [121.35, -27.4], [121.41, -14.94], [123.23, -14.89]]]}
LEVELS = [[0, 10.2,
  [[123.12, 43.17], [126.1, 43.17], [126.48, 72.89], [-111.9, 72.89], [-111.63, 25.74], [98.3, 24.36],
   [98.46, -10.3], [-97.02, -9.83], [-98.39, -26.53], [-118.47, -17.35], [-125.48, -17.14],
   [-125.75, -72.89], [-115.12, -72.79], [-114.99, -67.43], [-97.05, -67.45], [-97.06, -59.69],
   [-67.02, -64.51], [125.61, -65.32], [125.4, -27.41], [121.35, -27.4], [121.41, -14.94],
   [123.23, -14.89]],
  []],
 [10.2, 14,
  [[-113.6, -21.1], [-118.6, -18.6], [-125.35, -20.62], [-126.38, -54.24], [-125.73, -70.82],
   [-123.9, -72.65], [-117.35, -72.65], [-113.96, -65.17], [-97.35, -66.4], [-97.06, -59.69],
   [-95.18, -60.18], [-93.86, -56.41], [-63.6, -56.4], [-60.0, -53.9], [56.25, -53.9], [60.15, -57.65],
   [63.64, -53.91], [93.86, -53.91], [97.65, -56.4], [101.14, -53.91], [125.55, -53.9], [125.84, -41.89],
   [123.12, -39.65], [20.0, -41.1], [16.1, -37.35], [12.5, -41.1], [-13.86, -41.09], [-17.35, -38.6],
   [-21.25, -41.1], [-107.61, -39.84], [-114.53, -37.03], [-118.55, -29.07], [-118.41, -24.39]],
  []],
 [10.2, 14,
  [[-112.01, 65.79], [-110.62, 45.9], [123.9, 44.85], [126.15, 47.1], [126.38, 65.15], [-110.15, 67.65]],
  []]]


def build(m):
    wall = ashlar('c59b76')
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
            rows = max(1, round((height - 4) / 3.72))
            for row in range(rows):
                z = lo + 4.5 + row * (height - 4) / rows
                for col in range(cols):
                    pane((col + 0.2) / cols, (col + 0.8) / cols, z, (height - 5) / rows * 0.63, window('536772'))
    for lo, hi, plan, holes in LEVELS:
        if hi < 10:
            continue
        for a, b in edges(plan):
            if hypot(a[0] - b[0], a[1] - b[1]) > 28:
                m.wire((*a, hi + 0.24), (*b, hi + 0.24), 0.15, lit('ffd698'))

    for lo,hi,plan,holes in LEVELS:
        if hi<9 or holes:
            continue
        for a,b in edges(plan):
            length = hypot(b[0]-a[0],b[1]-a[1])
            if m.detail and length>20:
                for i in range(1,int(length/6)):
                    t = i/int(length/6)
                    m.box(a[0]*(1-t)+b[0]*t,a[1]*(1-t)+b[1]*t,hi-.8,.8,.8,1.1,edge)
