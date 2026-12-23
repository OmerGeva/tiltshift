"""San Francisco Museum of Modern Art. Local measurements in metres. See source.json."""
from math import hypot
from art import brick, edges, glass, lit, metal, window, alabaster

PLACE = {'name': 'San Francisco Museum of Modern Art',
 'at': [-122.4005816, 37.7857974],
 'angle': 134.587,
 'group': 'attraction',
 'order': 11,
 'view': [0, 0, 28.9, 17.73, 44, 60],
 'detail': 54,
 'replace': [[[53.95, 42.02], [-8.27, 41.76], [-8.25, 40.35], [-11.59, 40.21], [-11.61, -7.43],
              [-54.21, -7.2], [-53.88, -33.78], [37.75, -36.36], [38.08, -41.89], [41.53, -42.02],
              [41.64, -35.88], [54.21, -35.2], [54.15, -7.59], [47.32, -7.26], [47.48, -2.02],
              [54.14, -1.84]]]}
LEVELS = [[0, 24.2,
  [[53.95, 42.02], [-8.27, 41.76], [-8.25, 40.35], [-11.59, 40.21], [-11.61, -7.43], [-54.21, -7.2],
   [-53.88, -33.78], [37.75, -36.36], [38.08, -41.89], [41.53, -42.02], [41.64, -35.88], [54.21, -35.2],
   [54.15, -7.59], [47.32, -7.26], [47.48, -2.02], [54.14, -1.84]],
  []],
 [24.2, 40,
  [[41.63, -36.34], [53.9, -32.65], [53.9, -8.6], [47.32, -7.26], [46.4, 6.4], [43.9, 8.9], [34.48, 9.03],
   [30.15, 16.4], [14.85, 17.65], [10.7, 9.15], [-0.15, 6.4], [-2.08, -6.02], [-54.2, -7.65],
   [-52.74, -33.81]],
  []]]


def build(m):
    trim = metal('d7d5c9')
    wall = brick('bd8064')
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
            rows = max(1, round((height - 4) / 3.51))
            for row in range(rows):
                z = lo + 4.5 + row * (height - 4) / rows
                for col in range(cols):
                    pane((col + 0.2) / cols, (col + 0.8) / cols, z, (height - 5) / rows * 0.63, window('536772'))
    m.column(-11, 19, 27, 15, 16, brick('a16a55'), 32)
    for i in range(8):
        m.column(-11, 19, 43 + i * 1.2, 12, 1.2, trim if i % 2 else metal('47494a'), 32)
    m.column(-11, 19, 52.6, 10, 0.6, glass('85aabb'), 32)
    for i in range(6):
        m.box(-15, -21, 39 + i * 2, 62 - i * 2, 28 - i, 2, alabaster('e5e6df'))
