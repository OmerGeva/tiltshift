"""Curran Theatre. Local measurements in metres. See source.json."""
from math import hypot
from art import ashlar, edges, glass, lit, metal, window

PLACE = {'name': 'Curran Theatre',
 'at': [-122.41058947, 37.78678654],
 'angle': 99.12,
 'group': 'attraction',
 'order': 30,
 'view': [8, 0, 15.5, 18.91, 44, 177],
 'detail': 54,
 'replace': [[[-10.45, -16.17], [-10.46, -13.62], [14.88, -13.6], [14.89, -14.74], [20.78, -14.68],
              [20.88, 14.45], [-10.49, 13.9], [-10.5, 16.17], [-21.38, 16.16], [-21.38, -15.8]]]}
LEVELS = [[0, 22.3,
  [[-10.45, -16.17], [-10.46, -13.62], [14.88, -13.6], [14.89, -14.74], [20.78, -14.68], [20.88, 14.45],
   [-10.49, 13.9], [-10.5, 16.17], [-21.38, 16.16], [-21.38, -15.8]],
  []],
 [22.3, 28,
  [[-21.38, -15.17], [-18.14, -15.91], [-9.85, -13.62], [-9.85, 13.9], [-12.12, 16.17], [-21.38, 14.21]],
  []]]


def build(m):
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
            cols = max(1, round(length / 4.0))
            rows = max(1, round((height - 4) / 3.3))
            for row in range(rows):
                z = lo + 4.5 + row * (height - 4) / rows
                for col in range(cols):
                    pane((col + 0.2) / cols, (col + 0.8) / cols, z, (height - 5) / rows * 0.63, window('536772'))
            for col in range(cols):
                pane(col / cols, (col + 0.12) / cols, lo + 3.9, height - 4.7, edge, 0.34)
            pane(0, 1, hi - 2, 0.55, edge, 0.31)

    m.box(22.5,0,4,4,16,1.6,metal('84433c'))
    for z in (4.1,5.3):
        m.box(24.6,0,z,.3,16,.22,lit('ffca76'))
    for y in (-12,-8,-4,0,4,8,12):
        m.box(21.1,y,5.7,.7,.64,15,edge)
    m.box(21,0,21,1.4,30,1.2,edge)
