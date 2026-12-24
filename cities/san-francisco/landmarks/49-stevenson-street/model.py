"""49 Stevenson Street. Local metres, +X along Stevenson toward Ecker, +Y to Stevenson.

The north corner descends in a 3 m staircase of cells. Each step ends in a fluted
pier with a pinnacle, and glass meets glass at the inner corners. See source.json.
"""
from zlib import crc32
from art import circle, edges, glass, metal, warm, window

PLACE = {'name': '49 Stevenson Street',
 'at': [-122.3993845, 37.7897296],
 'angle': 44.5,
 'group': 'building',
 'order': 95,
 'view': [3, 2, 34, 19.05, 29, 210],
 'detail': 54,
 'replace': [[[-19.5, -10.2], [-13.4, -10.2], [-13.4, -11.8], [11.2, -12], [11.2, -10],
              [20.3, -10], [20.3, 5.8], [14.2, 11.7], [-19.5, 11.7]]]}

W, S = -20.3, -10.5
X = [1.75, 4.7, 7.75, 10.8, 13.8, 16.8, 19.8]
Y = [11.45, 8.7, 5.7, 2.7, -.3, -3.25]
DECK = [58.6, 54.6, 47.1, 39.5, 28.1, 17.35]
FLOORS = [54.6, 50.85, 47.1, 43.3, 39.5, 35.7, 31.9, 28.1, 24.4, 20.6, 16.8]
CORE = (-14.9, 10.95, -12.95)
NORTH = [-17.15, -14.15, -11.1, -8.1, -5.1, -2.1]
WEST = [7.8, 4.8, 1.6, -1.5, -4.5, -7.4]
MINOR = {-14.15, -5.1, 4.8, -4.5}
ARCADE = 6.2

STONE = 'd0c6b3'
PALE = 'dbd2c0'
SHADE = 'b3a996'
FRAME = '4b4d4c'
ROOF = 'a8a59b'
PANE = glass('3d5262')


def staircase(k):
    """Plan of the storeys below deck k, counterclockwise."""
    ring = [(W, S)]
    last = 5 if k == 0 else 6-k
    ring.append((X[k+last], S))
    for i in range(last, -1, -1):
        ring.append((X[k+i], Y[i]))
        if i:
            ring.append((X[k+i-1], Y[i]))
    return ring+[(W, Y[0])]


def inset(ring, d):
    """Offset a rectilinear counterclockwise ring inward."""
    out = []
    for (px, py), (x, y), (nx, ny) in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        sign = lambda v: (v > .001)-(v < -.001)
        out.append((x-d*(sign(y-py)+sign(ny-y)), y+d*(sign(x-px)+sign(nx-x))))
    return out


def build(m):
    def occupied(*key):
        floor = key[-1]
        n = crc32(repr(key).encode()) % 100
        busy = crc32(f'floor {floor}'.encode()) % 3 == 0
        return n < (30 if busy else 12)

    def pane(wall, s, z, w, h, key):
        lights = occupied(*key)
        tint = (warm('8c8371') if crc32(repr(key).encode()) % 3 else window('7d8b90')) if lights else PANE
        wall.panel(s, z, w, h, tint, .05)
        if m.detail:
            wall.panel(s, z, .075, h, FRAME, .085)
            wall.box(s, z-.16, w+.12, .16, .16, PALE, .08)

    def bay(wall, s, w, k, key, tall=False):
        for f, z in enumerate(FLOORS):
            if DECK[k+1]-.6 <= z < DECK[k]:
                pane(wall, s, z+.9, w, 2.2, (*key, f))
        if tall:
            for j, z in enumerate((6.75, 9.95, 13.15)):
                on = occupied(*key, 20+j)
                wall.panel(s, z, w, 3.2, warm('7b7362') if on else glass('324552'), .05)
            if m.detail:
                for z in (9.88, 13.08):
                    wall.panel(s, z, w, .13, FRAME, .085)
                wall.panel(s, 6.75, .09, 9.6, FRAME, .095)

    def flat_pier(wall, s, low, high):
        """Stepped shoulders and a taller central rib, all standing on the facade."""
        shoulder = high-.85
        wall.box(s, low, 1.12, .8, shoulder-low, STONE, -.18)
        wall.box(s, low, .58, .8, high-low, PALE, -.04)
        if m.detail:
            for d in (-.42, .42):
                wall.panel(s+d, low, .07, shoulder-low, SHADE, .235)
            wall.panel(s, low, .06, high-low-.35, SHADE, .375)

    def corner_pier(x, y, low, high, sx=1, sy=1):
        """A fluted corner shaft. x and y are the two spandrel planes."""
        a, b, c = .32, 1.12, .42
        plan = [(-b, -b), (a, -b), (a, a-c), (a-c, a), (-b, a)]
        plan = [(x+sx*u, y+sy*v) for u, v in plan]
        if sx*sy < 0:
            plan.reverse()
        m.prism(plan, low, high-.95, STONE, cap=PALE)
        cx, cy = x-.36*sx, y-.36*sy
        m.prism(circle(cx, cy, .62, 8, .3927), low, high-.32, PALE)
        m.column(cx, cy, high-.32, .4, .32, PALE, 6)
        if m.detail:
            for p, q in edges(plan):
                wall = m.wall(p, q)
                if .9 < wall.length < 1.1:
                    for t in (.3, .74):
                        wall.panel(t, low, .08, high-1.1-low, SHADE, .03)

    # Main body, one prism for every group of storeys between two terraces.
    for k in range(5):
        ring = staircase(k)
        low = DECK[k+1] if k < 4 else ARCADE
        m.prism(ring, low, DECK[k], STONE, cap=ROOF)
        last = 5 if k == 0 else 6-k
        # Glazed zigzag. The outer end of each run is covered by its corner pier.
        for i in range(last+1):
            x, y = X[k+i], Y[i]
            if i < last:
                wall = m.wall((x, Y[i+1]), (x, y))
                bay(wall, (wall.length-1.12)/2+.02, wall.length-1.26, k, ('e', k, i))
            if i:
                wall = m.wall((x, y), (X[k+i-1], y))
                bay(wall, (wall.length+1.12)/2-.02, wall.length-1.26, k, ('n', k, i))
            if k:
                # Low stone parapets edge the exposed three-metre terrace.
                x0, y0 = X[k+i-1], Y[i+1] if i < 5 else S
                m.box(x-.15, (y0+y)/2, DECK[k], .3, y-y0, 1.05, STONE, bottom=False)
                m.box((x0+x)/2-.15, y-.15, DECK[k], x-x0-.3, .3, 1.05, STONE, bottom=False)
        # Stevenson Street face.
        wall = m.wall((X[k], Y[0]), (W, Y[0]))
        piers = [W+.4]+NORTH+[x-.4 for x in X[:k+1]]
        for j, (a, b) in enumerate(zip(piers, piers[1:])):
            bay(wall, X[k]-(a+b)/2, b-a-1.28, k, ('N', j), k == 4)
            if m.detail and k == 4:
                for level, h in ((16.35, 2.1), (20.55, 1.3), (24.35, .9)):
                    wall.box(X[k]-(a+b)/2, level-.35, .34, .2, h, PALE, .06)
        # Ecker Street face. The topmost storey stands one bay back.
        x = X[k+last]
        wall = m.wall((x, S), (x, Y[last]))
        piers = [S+.4, -7.1]+[y-.4 for y in Y[last:][::-1]]
        for j, (a, b) in enumerate(zip(piers, piers[1:])):
            bay(wall, (a+b)/2-S, b-a-1.28, k, ('E', j), k == 4)
        # Rear wing beside the service core.
        wall = m.wall((CORE[1], S), (x, S))
        piers = [CORE[1]-.3, 13.2, X[5]-.4]+([X[6]-.4] if k else [])
        for j, (a, b) in enumerate(zip(piers, piers[1:])):
            bay(wall, (a+b)/2-CORE[1], b-a-1.28, k, ('S', j))
        # Party wall side, open above the lower neighbours.
        wall = m.wall((W, Y[0]), (W, S))
        piers = [Y[0]-.4]+WEST+[S+.4]
        for j, (a, b) in enumerate(zip(piers, piers[1:])):
            bay(wall, Y[0]-(a+b)/2, a-b-1.28, k, ('W', j))
        wall = m.wall((W, S), (CORE[0], S))
        bay(wall, 1.75, 1.62, k, ('s', 0))
        bay(wall, 4.42, 1.05, k, ('s', 1))

    # Roof parapet, pinnacles and the free-standing piers.
    ring = staircase(0)
    inner = inset(ring, .3)
    top = DECK[0]+1.08
    m.sides(ring, DECK[0], ring, top, STONE)
    m.sides(inner[::-1], DECK[0], inner[::-1], top, SHADE)
    m.cap(ring, top, PALE, [inner])
    for a in range(7):
        for b in range(6):
            k = a-b
            if 0 <= k <= 4:
                ground = b == 0 or a == 6 or k == 4
                corner_pier(X[a], Y[b], -1.5 if ground else DECK[k+1], DECK[k]+(2.4 if k == 0 else 1.5))
    wall = m.wall((X[0], Y[0]), (W, Y[0]))
    for x in NORTH:
        flat_pier(wall, X[0]-x, -1.5, 60.1 if x in MINOR else 61)
    wall = m.wall((W, Y[0]), (W, S))
    for y in WEST:
        flat_pier(wall, Y[0]-y, 12, 60.1 if y in MINOR else 61)
    flat_pier(m.wall((X[6], S), (X[6], Y[5])), -7.1-S, -1.5, 56.1)
    flat_pier(m.wall((X[5], S), (X[5], Y[5])), -7.1-S, DECK[1], 60.1)
    flat_pier(m.wall((W, S), (CORE[0], S)), 3.2, 12, 60.1)
    flat_pier(m.wall((CORE[1], S), (X[5], S)), 13.2-CORE[1], 12, 60.1)
    corner_pier(W, Y[0], -1.5, 61, -1, 1)
    corner_pier(W, S, 12, 61, -1, -1)
    corner_pier(X[5], S, 12, 61, 1, -1)
    corner_pier(X[6], S, -1.5, 56.1, 1, -1)
    # Parapet on the one-bay step above Ecker Street, behind the zigzag's last cell.
    m.box((X[5]+X[6])/2, S+.15, DECK[1], X[6]-X[5]-.3, .3, 1.05, STONE, bottom=False)

    # Three-storey glass oriels hang between the three corner shafts.
    for n, (x0, x1, y0, y1) in enumerate(((X[4], X[5], Y[1], Y[0]), (X[5], X[6], Y[2], Y[1]))):
        cut = 1.05
        plan = [(x0, y0), (x1, y0), (x1, y1-cut), (x1-cut, y1), (x0, y1)]
        m.prism(plan, 5.7, DECK[5]-.55, glass('48697b'), cap=metal('566870'))
        base = [(x0, y0), (x1+.1, y0), (x1+.1, y1-cut+.04), (x1-cut+.04, y1+.1), (x0, y1+.1)]
        for z, h in ((5.45, .4), (9.35, .14), (13.05, .14), (DECK[5]-.65, .25)):
            if h > .2 or m.detail:
                m.prism(base, z, z+h, metal('3e4849'), bottom=True)
        for e, (p, q) in enumerate(list(edges(plan))[1:4]):
            wall = m.wall(p, q)
            if e == 1:
                wall.panel(wall.length/2, 9.65, wall.length-.25, 3.2, warm('8f8268'))
            if m.detail:
                count = 3 if e != 1 else 2
                for j in range(count+1):
                    wall.panel(.05+(wall.length-.1)*j/count, 5.8, .085, 10.7, metal('3e4849'), .06)

    # Recessed ground floor behind the public arcade.
    ground = [(W, S), (19.45, S), (19.45, 2.4), (15.9, 2.4), (10.4, 7.9), (-17.2, 7.9), (-17.2, Y[0]), (W, Y[0])]
    m.sides(ground, -3, ground, ARCADE, SHADE)
    first = len(m.faces)
    m.cap(staircase(4), ARCADE, 'c4b9a5')
    m.faces[first:] = [(a, c, b, t) for a, b, c, t in m.faces[first:]]
    for e, (count, lit) in {2: (1, ()), 3: (3, (1,)), 4: (9, (1, 2, 5, 8))}.items():
        wall = m.wall(ground[e], ground[e+1])
        for j in range(count):
            step = wall.length/count
            wall.panel((j+.5)*step, .5, step-.35, 4.9, warm('b79a6d') if j in lit else glass('344048'), .06)
            if m.detail:
                wall.panel((j+.5)*step, 3.35, step-.35, .12, metal('8b908c'), .1)
                wall.panel((j+.5)*step, .5, .09, 4.9, metal('8b908c'), .11)
    wall = m.wall((19.45, S), (19.45, 2.4))
    for s in (1.8, 5.2, 8.7, 11.6):
        wall.panel(s, .5, 1.9, 4.6, glass('344048'), .06)
    for x in (-12.6, -3.6, 5.4, 14.6):
        m.light(x, 9.4, 4.7, 4.6, 'ffc98c')

    # Plain service core on the Jessie Street side.
    x0, x1, y0 = CORE
    core = [(x0, y0), (x1, y0), (x1, S), (x0, S)]
    m.prism(core, -3, DECK[0], STONE, cap=ROOF)
    if m.detail:
        wall = m.wall((x0, y0), (x1, y0))
        for z in FLOORS[:8]:
            wall.panel(wall.length/2, z, wall.length, .07, SHADE)
        for j in range(1, 9):
            wall.panel(wall.length*j/9, 26, .07, 38, SHADE, .05)

    # The rooftop screen repeats the diagonal steps around open equipment wells.
    screen = [(x0, y0), (x1, y0), (x1, -6), (8, -6), (8, -3), (5, -3), (5, 0), (2, 0), (2, 3),
              (-1.05, 3), (-1.05, 5.9), (-17.6, 5.9), (-17.6, -7.9), (x0, -7.9)]
    inner = inset(screen, .38)
    m.sides(screen, DECK[0], screen, 64.65, STONE)
    m.sides(inner[::-1], DECK[0], inner[::-1], 64.65, SHADE)
    m.cap(screen, 64.65, PALE, [inner])
    for x, y in ((x1, -6), (8, -3), (5, 0), (2, 3), (-1.05, 5.9), (-17.6, 5.9)):
        m.box(x+(-.35 if x > -10 else .35), y-.35, DECK[0], .9, .9, 6.4, PALE, bottom=False)
    lid = [(-14.52, -12.57), (3, -12.57), (3, -5.3), (-10.9, -5.3), (-10.9, 3.8), (-17.22, 3.8),
           (-17.22, -7.52), (-14.52, -7.52)]
    m.prism(lid, DECK[0], 64.0, STONE, cap=ROOF)
    m.box(-15.4, 4.75, DECK[0], 2.2, .8, 7.1, metal('9da39f'), bottom=False)
    # Cooling tower, ducts and air handlers measured as separate low masses.
    m.box(-4.35, .25, DECK[0], 7.1, 2.8, 5.2, metal('b9bdb8'), bottom=False)
    for i in range(3):
        m.column(-6.65+i*2.3, .25, 63.8, .95, .3, metal('697174'), 14 if m.detail else 8)
    unit = metal('9da39f')
    for x, y, w, d, h in ((-5.9, 4.9, 9.2, 1.1, 2.6), (-10.2, -2, 1.1, 6, 2.6), (6.9, -9.4, 5.2, 3, 1.7),
                          (5.9, -4.3, 1.5, 2.1, 2.5), (.6, -4, 4.8, 1.1, 2.4)):
        m.box(x, y, DECK[0], w, d, h, unit, bottom=False)
        if m.detail:
            m.box(x, y, DECK[0]+h, w*.7, d*.6, .16, metal('737b7b'), bottom=False)
