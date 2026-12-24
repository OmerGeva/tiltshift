"""40 St. Botolph Street, a five-level brick apartment house of bays.

Local -Y faces St. Botolph Street and -X faces Harcourt Street. The Boston
survey gives the plan, every projection, the roof and the stair head. Storey
heights, openings, ironwork and small roof fixtures are drawn by eye.
"""
from math import hypot
from art import brick, ashlar, metal, glass, warm

PLACE = dict(name="40 St. Botolph Street", at=[-71.0788433, 42.346204], angle=-131.9,
             group="building", view=[-1, -3, 7.4, 19.75, 56, 140], detail=64,
             replace=[[0, 0, 9, 9]])

BRICK = brick("a5523f")
ENTRY = brick("ba6644")
STONE = ashlar("94796a")
SILL = "8f7667"
PAINT = metal("38413f")
PANEL = "4c5754"
FRAME = "2b2f31"
IRON = "292d30"
ROOF = "646b6e"
DARK = glass("4b5c68")
LIT = warm("6b6d69")

ROOFLINE = 16.4
FLOOR = 3.2
LEFT, RIGHT, FRONT, BACK = -8.63, 9.1, -11.95, 12.5
BOWS = (-6.52, 6.98)


def bow(m, x):
    """One round bay. The flat middle facet carries the broad window."""
    half = ([(2.12, 0), (2.0, .5), (1.72, .9), (1.3, 1.18), (.8, 1.35)] if m.detail
            else [(2.12, 0), (1.72, .9), (.8, 1.35)])
    return ([(x-u, FRONT-v) for u, v in half] +
            [(x+u, FRONT-v) for u, v in half[::-1]])


def side_bays():
    """Harcourt Street, from the rear corner toward St. Botolph Street."""
    path = []
    for a, b, c, d in ((12.5, 11.1, 9.6, 9.0), (6.84, 5.6, 4.35, 3.67),
                       (1.4, .04, -1.15, -1.65), (-2.62, -3.92, -5.56, -6.07)):
        path += [(LEFT, a), (LEFT-1, b), (LEFT-1, c), (LEFT, d)]
    return path


def plan(m):
    # The left bow ends on the Harcourt Street corner itself.
    return bow(m, BOWS[0]) + bow(m, BOWS[1]) + [(RIGHT, BACK)] + side_bays()


def grow(ring, d):
    """Offset a counterclockwise outline with mitred corners."""
    out = []
    n = len(ring)
    for i in range(n):
        a, b, c = ring[i-1], ring[i], ring[(i+1) % n]
        u = (b[0]-a[0], b[1]-a[1])
        v = (c[0]-b[0], c[1]-b[1])
        p, q = hypot(*u), hypot(*v)
        s, t = (u[1]/p, -u[0]/p), (v[1]/q, -v[0]/q)
        k = d/max(.45, 1+s[0]*t[0]+s[1]*t[1])
        out.append((b[0]+(s[0]+t[0])*k, b[1]+(s[1]+t[1])*k))
    return out


def occupied(side, floor, bay):
    return (side*37+floor*floor*11+floor*23+bay*bay*7+bay*29) % 17 < 4


def opening(w, s, z, width, h, on, head=True, pair=False):
    m = w.model
    pane = LIT if on else DARK
    if not m.detail:
        w.panel(s, z, width, h, pane, .06)
        return
    w.panel(s, z, width, h, FRAME, .035)
    parts = ((s-width/4, width/2-.13), (s+width/4, width/2-.13)) if pair else ((s, width-.18),)
    for x, span in parts:
        w.panel(x, z+.09, span, h/2-.12, pane, .065)
        w.panel(x, z+h/2+.03, span, h/2-.12, pane, .065)
    if head:
        w.box(s, z+h, width+.3, .16, .27, SILL, .04)
        w.box(s, z-.13, width+.2, .22, .13, SILL, .06)


def level(floor):
    """Sill and height of a normal window. Garden and top floors are shorter."""
    return floor*FLOOR+(.55 if floor == 0 else .72), (1.45, 1.95, 1.9, 1.85, 1.6)[floor]


def facades(m, ring):
    front = m.wall((LEFT, FRONT), (RIGHT, FRONT))
    for floor in range(5):
        z, h = level(floor)
        for i, x in enumerate((-3.02, 3.24)):
            opening(front, x-LEFT, z, .98, h, occupied(1, floor, i))
        for i, x in enumerate(BOWS):
            facet = m.wall((x-.8, FRONT-1.35), (x+.8, FRONT-1.35))
            opening(facet, .8, z, 1.32, h, occupied(2, floor, i))
        # Three lights to each canted bay, with a narrow window in the longer
        # stretches of wall between them.
        for i, w in enumerate(m.walls(side_bays())[:-1]):
            if i % 4 == 3:
                if w.length > 2:
                    opening(w, w.length/2, z, .82, h, occupied(3, floor, i))
            else:
                opening(w, w.length/2, z, .98 if i % 4 == 1 else min(.8, w.length-.42) if w.length > 1.18 else .5,
                        h, occupied(3, floor, i))
        corner = m.wall((LEFT, -6.07), (LEFT, FRONT))
        for i, s in enumerate((1.75, 4.15)):
            opening(corner, s, z, 1, h, occupied(4, floor, i))
        alley = m.wall((RIGHT, FRONT), (RIGHT, BACK))
        for i, s in enumerate((3.1, 7.4, 12.2, 17, 21.3)):
            opening(alley, s, z, .96, h, occupied(5, floor, i))
        rear = m.wall((RIGHT, BACK), (LEFT, BACK))
        for i, s in enumerate((2.3, 6.5, 11.2, 15.4)):
            opening(rear, s, z, 1.02, h, occupied(6, floor, i))


def oriel(m):
    """Painted metal bay over the entrance, three storeys tall."""
    ring = [(1.62, FRONT+.05), (-1.62, FRONT+.05), (-1.62, FRONT), (-.98, FRONT-1.25),
            (.98, FRONT-1.25), (1.62, FRONT)]
    m.prism(ring, 6.95, ROOFLINE-.5, PAINT, cap=False, bottom=True)
    faces = m.walls(ring)[2:5]
    for floor in (2, 3, 4):
        z, h = level(floor)
        for i, w in enumerate(faces):
            broad = i == 1
            opening(w, w.length/2, z, 1.66 if broad else .92, h,
                    occupied(7, floor, i), head=False, pair=broad)
            if m.detail:
                w.panel(w.length/2, z-1.02, w.length-.34, .62, PANEL, .035)
                w.box(w.length/2, z-.2, w.length+.06, .15, .13, PAINT, .06)
                w.box(w.length/2, z+h+.04, w.length+.08, .2, .17, PAINT, .08)


def entrance(m):
    w = m.wall((LEFT, FRONT), (RIGHT, FRONT))
    s = -LEFT
    w.panel(s, 0, 3.0, 6.02, ENTRY, .025)
    opening(w, s, 3.75, 1.9, 1.95, True, head=False, pair=True)
    # Paired columns stand on brick piers either side of the garden door.
    for x in (-1.72, 1.72):
        m.box(x, FRONT-.72, -.4, .78, 1.42, 3.1, ENTRY, bottom=False)
        m.box(x, FRONT-.72, 2.7, .84, 1.48, .72, STONE, bottom=False)
        m.column(x, FRONT-1.08, 3.42, .27, 2.6, STONE, 10 if m.detail else 5, .22, cap=False)
        if m.detail:
            m.column(x, FRONT-1.08, 3.42, .35, .14, STONE, 10)
            m.column(x, FRONT-1.08, 5.84, .23, .18, STONE, 10, .36)
            m.box(x, FRONT-.14, 3.42, .42, .28, 2.6, STONE, bottom=False)
    m.box(0, FRONT-.76, 6.02, 4.3, 1.52, .5, STONE)
    m.box(0, FRONT-.82, 6.52, 4.72, 1.74, .3, STONE)
    # A plain black hipped awning, without the house number.
    y, z = FRONT-2.35, 2.42
    a, b = (-1.62, y, z), (1.62, y, z)
    top, back = (0, y+.75, 3.72), (0, FRONT-.05, 3.72)
    black = "202326"
    m.tri(a, b, top, black)
    m.quad(b, (1.62, FRONT-.05, z), back, top, black)
    m.quad((-1.62, FRONT-.05, z), a, top, back, black)
    w.panel(s, .1, 2.1, 2.25, "573a2b", .05)
    if m.detail:
        w.panel(s, .2, .74, 1.95, warm("806d50"), .08)
        for x in (-.76, .76):
            w.panel(s+x, .2, .4, 1.95, DARK, .08)
        m.light(0, FRONT-1.1, 2.2, 3.2, "ffc98c")
        for x in (-2.7, 2.7):
            m.box(x, FRONT-1.5, 0, .9, 1.7, .72, STONE, top="51643f", bottom=False)


def ironwork(m):
    """Fire balconies wrap from the flat wall across the right-hand bow."""
    w = m.wall((LEFT, FRONT), (RIGHT, FRONT))
    path = [(2.45, FRONT-1.05), (4.55, FRONT-1.05), (5.65, FRONT-2.25), (8.05, FRONT-2.25)]
    inner = [(8.05, FRONT-1.05), (7.78, FRONT-1.35), (6.18, FRONT-1.35),
             (5.26, FRONT-.9), (4.86, FRONT), (2.45, FRONT)]
    deck = path+inner
    levels = [f*FLOOR+.36 for f in (1, 2, 3, 4)]
    for j, z in enumerate(levels):
        m.prism(deck, z, z+.08, IRON, bottom=True)
        if not m.detail:
            continue
        rail = [(2.45, FRONT)]+path+[(8.05, FRONT-1.05)]
        for a, b in zip(rail, rail[1:]):
            for h in (.2, .98):
                m.wire((*a, z+h), (*b, z+h), .024, IRON)
            n = max(2, round(hypot(b[0]-a[0], b[1]-a[1])/.24))
            for i in range(n):
                p = (a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n)
                m.wire((*p, z+.08), (*p, z+.98), .013, IRON)
        for x, y in ((2.7, -1.0), (4.4, -1.0)):
            m.beam((x, FRONT, z-.7), (x, FRONT+y, z), .035, IRON, 4)
        if j:
            low = levels[j-1]
            for y in (-.42, -.92):
                m.beam((2.75, FRONT+y, low+.1), (4.75, FRONT+y, z), .04, IRON, 4)
            for i in range(1, 11):
                f = i/11
                m.box(2.75+2*f, FRONT-.67, low+(z-low)*f, .2, .5, .04, IRON)


def roof(m, ring):
    m.cap(ring, ROOFLINE-.32, ROOF)
    m.cap([(1.62, FRONT), (-1.62, FRONT), (-.98, FRONT-1.25), (.98, FRONT-1.25)], ROOFLINE-.32, ROOF)
    # The painted cornice follows the two street fronts, brick copes the alleys.
    cornice = bow(m, BOWS[0])
    oriel_top = [(-1.62, FRONT), (-.98, FRONT-1.25), (.98, FRONT-1.25), (1.62, FRONT)]
    path = side_bays()+cornice+oriel_top+bow(m, BOWS[1])
    run(m, path, ((ROOFLINE-.62, .16), (ROOFLINE-.3, .24), (ROOFLINE-.12, .42), (ROOFLINE, .42)), PAINT)
    run(m, [(RIGHT, FRONT), (RIGHT, BACK), (LEFT, BACK)],
        ((ROOFLINE-.22, .09), (ROOFLINE, .09)), SILL)
    # Surveyed stair head. The low lantern, flues and hatch are estimates.
    m.box(.16, -3.14, ROOFLINE-.32, 2.85, 2.85, 3.52, "8b908e", top="7b8284", bottom=False)
    m.box(.3, .55, ROOFLINE-.32, 2.2, 3.6, .95, "7e8584", bottom=False)
    for x, y in ((7.6, -7.8), (7.6, -.9), (7.6, 7.2), (2.0, -.2), (.5, -5.3)):
        m.box(x, y, ROOFLINE-.32, .8, .62, 1.25, BRICK, top="4b4a48", bottom=False)
    if m.detail:
        m.box(.3, .55, ROOFLINE+.63, 1.5, 2.8, .14, glass("52646d"), bottom=False)
        m.box(1.2, 6.6, ROOFLINE-.32, 1, 1.3, .45, "8c9391", bottom=False)
        m.box(.16, -1.68, ROOFLINE+.7, .9, .06, 1.95, FRAME)
        for x, y in ((-5.5, -6.2), (-5.2, 2.2), (4.2, 3.5), (-3.6, 8.4)):
            m.column(x, y, ROOFLINE-.32, .1, .7, "93999a", 7)


def run(m, path, profile, paint):
    """A moulding along an open path. Heights rise and offsets are outward."""
    closed = path+[(RIGHT-1, BACK-1)] if path[0][0] < RIGHT else path+[(0, 0)]
    rings = [(z, grow(closed, d)[:len(path)]) for z, d in profile]
    for (z, a), (t, b) in zip(rings, rings[1:]):
        for i in range(len(path)-1):
            m.quad((*a[i], z), (*a[i+1], z), (*b[i+1], t), (*b[i], t), paint)
    t, top = rings[-1]
    back = grow(closed, -.28)[:len(path)]
    for i in range(len(path)-1):
        m.quad((*top[i], t), (*top[i+1], t), (*back[i+1], t), (*back[i], t), paint)
        m.quad((*back[i], t), (*back[i+1], t), (*back[i+1], t-.32), (*back[i], t-.32), paint)


def build(m):
    ring = plan(m)
    m.prism(ring, -1, ROOFLINE-.32, BRICK, cap=False)
    facades(m, ring)
    # The brownstone belt breaks at the portico.
    street = side_bays()+bow(m, BOWS[0])
    for path in (street+[(-2.2, FRONT)], [(2.2, FRONT)]+bow(m, BOWS[1])):
        for a, b in zip(path, path[1:]):
            w = m.wall(a, b)
            if m.detail:
                w.box(w.length/2, 6.1, w.length+.05, .14, .34, STONE, .03)
            else:
                w.panel(w.length/2, 6.1, w.length, .34, STONE, .05)
    entrance(m)
    oriel(m)
    ironwork(m)
    roof(m, ring)
