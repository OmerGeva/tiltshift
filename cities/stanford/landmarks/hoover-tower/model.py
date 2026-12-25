"""Hoover Tower. A stucco shaft with paired arches, an open octagonal belfry
and a red tiled dome, over a two-step library base with a domed entry hall.

Heights are elevations in the lidar survey, less the local street level.
"""
from math import cos, sin, tan, pi, tau
from art import Model, circle, rectangle, edges, glass, warm, shingle, washed

PLACE = dict(name='Hoover Tower', at=[-122.16697662, 37.42761364], angle=-15,
             group="landmark", view=[0, 2, 41, 18.2, 60, 212],
             anchor=[0, 0, 87], detail=62, replace=[])

G = 25.2                      # survey elevation of the ground at the centre
STONE = "d9c9a8"
SHADE = "cbb995"              # recessed stucco
TRIM = "e6d9bd"
CROWN = "ddceae"
GROOVE = "a8977a"
ROOF = "93655a"
TILE = shingle("9a5040")
DARK = glass("2f3337")
VOID = "38332d"
OCT = tan(pi/8)


def half(z):
    """Half width of the shaft. The walls lean in slightly."""
    return 8.47-(z-42)*.0062


class Face:
    """An upright or leaning wall seen from outside. S runs to the right."""

    def __init__(self, m, turn, depth, centre=(0, 0)):
        self.m, self.c = m, centre
        self.n = cos(turn), sin(turn)
        self.depth = depth if callable(depth) else lambda z: depth

    def pt(self, s, z, out=0):
        d = self.depth(z)+out
        (a, b), (x, y) = self.n, self.c
        return x+a*d-b*s, y+b*d+a*s, z-G

    def sheet(self, ring, paint, holes=(), out=0):
        flat = Model()
        flat.cap(ring, 0, paint, holes)
        for a, b, c, _ in flat.faces:
            self.m.tri(*[self.pt(p[0], p[1], out) for p in (a, b, c)], paint)

    def panel(self, s, z, w, h, paint, out=.05):
        self.m.quad(self.pt(s-w/2, z, out), self.pt(s+w/2, z, out),
                    self.pt(s+w/2, z+h, out), self.pt(s-w/2, z+h, out), paint)

    def reveal(self, ring, back, paint, out=0):
        """The thickness of an opening. A counterclockwise ring faces inward."""
        for a, b in edges(ring):
            self.m.quad(self.pt(*b, out), self.pt(*a, out),
                        self.pt(*a, back), self.pt(*b, back), paint)

    def block(self, s, z, w, h, depth, paint, out=0):
        x, y, _ = self.pt(s, z, out)
        self.m.box(x, y, z-G, depth, w, h, paint, _angle(self.n))


def _angle(n):
    from math import atan2
    return atan2(n[1], n[0])


def arch(s, z, w, crown, n):
    r = w/2
    return [(s-r, z), (s+r, z)]+[(s+r*cos(pi*i/n), crown-r+r*sin(pi*i/n))
                                 for i in range(n+1)]


def octagon(a):
    return circle(0, 0, a/cos(pi/8), 8, pi/8)


def coping(m, x0, y0, x1, y1, z, paint=TRIM, open_north=0):
    """A pale parapet around a flat roof, split where the hall meets it."""
    w, h = .42, .34
    xm, ym = (x0+x1)/2, (y0+y1)/2
    m.box(xm, y0+w/2, z-G, x1-x0, w, h, paint, bottom=False)
    for x in (x0+w/2, x1-w/2):
        m.box(x, ym, z-G, w, y1-y0-2*w, h, paint, bottom=False)
    if open_north:
        for s in (-1, 1):
            a, b = open_north, x1
            m.box(s*(a+b)/2, y1-w/2, z-G, b-a, w, h, paint, bottom=False)
    else:
        m.box(xm, y1-w/2, z-G, x1-x0, w, h, paint, bottom=False)


def base(m):
    lower, upper, foot = 18.55, 12.6, 9.1
    m.prism(rectangle(0, 0, 2*lower, 2*lower), -3, 32.2-G, STONE, ROOF)
    m.prism(rectangle(0, 0, 2*upper, 2*upper), 32.2-G, 35.35-G, STONE, ROOF)
    coping(m, -lower, -lower, lower, lower, 32.2, open_north=6.75)
    coping(m, -upper, -upper, upper, upper, 35.35, open_north=6.75)
    m.prism(rectangle(0, 0, 2*foot, 2*foot), 35.35-G, 39.6-G, STONE, False)
    top = half(41.8)
    m.sides(rectangle(0, 0, 2*foot, 2*foot), 39.6-G,
            rectangle(0, 0, 2*top, 2*top), 41.8-G, TRIM)
    for k in range(4):
        turn = k*pi/2
        north = k == 1
        wall = Face(m, turn, lower)
        for i in range(9):
            s = (i-4)*3.98
            if north and abs(s) < 8.4:
                continue
            pane = warm("5a5145") if (i*5+k*3) % 11 == 2 else DARK
            wall.panel(s, 27.9, 2.55, 2.55, pane)
            if m.detail:
                wall.block(s, 27.62, 2.95, .26, .3, TRIM, .1)
                wall.panel(s, 29.55, 2.55, .1, GROOVE, .08)
                for j in (-1, 1):
                    wall.panel(s+j*.44, 27.9, .08, 2.55, GROOVE, .08)
        wall = Face(m, turn, upper)
        for i in range(10):
            s = (i-4.5)*2.42
            if north and abs(s) < 7.6:
                continue
            wall.panel(s, 33.35, 1.12, 1.12, DARK)
        if m.detail:
            wall = Face(m, turn, foot)
            wall.block(0, 39.42, 2*foot+.2, .2, .2, TRIM, .02)
            if not north:
                wall.panel(0, 36.5, .95, 1.1, DARK)


def shaft(m):
    n = 10 if m.detail else 5
    bays = ((-4.85, 2.5), (0, 2.6), (4.85, 2.5))
    z0, z1 = 41.8, 82.2
    for k in range(4):
        wall = Face(m, k*pi/2, half)
        holes = [arch(s, z0, w, 78.0, n) for s, w in bays]
        a, b = half(z0), half(z1)
        wall.sheet([(-a, z0), (a, z0), (b, z1), (-b, z1)], STONE, holes)
        for i, ((s, w), hole) in enumerate(zip(bays, holes)):
            wall.reveal(hole, -.34, SHADE)
            wall.sheet(hole, SHADE, out=-.34)
            for j in (-1, 1):
                on = (i*3+j+k*5) % 9 == 1
                pane = warm("6a5a42") if on else DARK
                wall.sheet(arch(s+j*.6, 74.3, .92, 76.95, 6 if m.detail else 3), pane, out=-.28)
            if m.detail:
                wall.block(s, 74.3, .2, 1.95, .2, TRIM, -.24)
                wall.block(s, 74.02, 2.3, .24, .2, TRIM, -.24)
        for z in (46.0, 52.3, 58.6, 64.9, 71.1):
            wall.panel(0, z, .72, 1.35, DARK, -.28)
        for j in (-1, 1):
            wall.panel(j*.52, 79.5, .58, 1.3, DARK)
        if m.detail:
            # A string course joins the springing of the three hood arches.
            for p, q in ((-half(76.7), -6.1), (-3.6, -1.3), (1.3, 3.6), (6.1, half(76.7))):
                wall.block((p+q)/2, 76.55, q-p, .2, .14, TRIM, .02)
    r = half(z1)
    m.cap(rectangle(0, 0, 2*r, 2*r), z1-G, SHADE)


def pinnacles(m):
    tiers = ((82.2, 85.6, 1.02), (85.6, 86.5, .92), (86.5, 87.2, .74),
             (87.2, 87.9, .56), (87.9, 88.6, .38))
    for x in (-6.83, 6.83):
        for y in (-6.83, 6.83):
            for z, top, r in tiers:
                lean = 0 if r > 1 else .14
                a, b = rectangle(x, y, 2*r, 2*r), rectangle(x, y, 2*r-lean, 2*r-lean)
                m.prism(a, z-G, top-G, STONE, TRIM, b)
            m.column(x, y, 88.6-G, .3, .62, TRIM, 4, 0, phase=pi/4)
            if m.detail:
                for k in range(4):
                    side = Face(m, k*pi/2, 1.02, (x, y))
                    for s, w, c in ((-.5, .1, GROOVE), (0, .24, VOID), (.5, .1, GROOVE)):
                        side.panel(s, 82.7, w, 2.35, c, .03)


def belfry(m):
    n = 8 if m.detail else 4
    deck, ledge, cornice = 85.2, 93.1, 95.4
    m.prism(octagon(8.2), 82.2-G, deck-G, STONE, SHADE, octagon(7.98))
    outer, panel, gap = 7.8, 7.25, 1.5
    corner = outer*OCT
    ring = []
    for k in range(8):
        turn = k*pi/4
        face = Face(m, turn, outer)
        a, b = panel-outer, 0
        for s, out in ((-gap, b), (-gap, a), (gap, a), (gap, b), (corner, b)):
            ring.append(face.pt(s, 0, out)[:2])
        for s in (-1, 1):
            mid = s*(gap+corner)/2
            face.panel(mid, deck, corner-gap, ledge-deck, CROWN, 0)
            inner = [face.pt(s*gap, z, d) for z, d in ((deck, 0), (deck, a), (ledge, a), (ledge, 0))]
            m.quad(*(inner if s > 0 else inner[::-1]), SHADE)
            if m.detail:
                for j in (-1.5, -.5, .5, 1.5):
                    face.panel(mid+j*.36, 87.1, .09, 5.5, GROOVE, .03)
                face.block(mid, 86.6, corner-gap, .3, .16, TRIM, .02)
        # A real opening through the wall, with the carillon room behind it.
        hole = arch(0, 86.1, 2.1, 90.45, n)
        wall = Face(m, turn, panel)
        wall.sheet([(-gap, deck), (gap, deck), (gap, ledge), (-gap, ledge)], CROWN, [hole])
        wall.reveal(hole, -.85, SHADE)
        back = Face(m, turn+pi, -(panel-.85))
        r = (panel-.85)*OCT
        back.sheet([(-r, deck), (r, deck), (r, ledge), (-r, ledge)], SHADE, [hole])
        if m.detail:
            for s in (-.63, -.21, .21, .63):
                wall.panel(s, 86.1, .06, 4.0, VOID, -.2)
            for z in (87.4, 88.8):
                wall.panel(0, z, 2.1, .06, VOID, -.2)
            wall.block(0, 91.55, .5, .55, .2, TRIM, .06)
    m.cap(ring, ledge-G, TRIM, [octagon(7.0)[::-1]])
    m.cap(octagon(panel-.85)[::-1], 92.6-G, SHADE)
    m.prism(octagon(3.1), deck-G, 92.6-G, washed("a08b68"), False)
    m.prism(octagon(7.0), ledge-G, cornice-G, CROWN, TRIM)


def crown(m):
    n = 32 if m.detail else 18
    dome = [(6.82, 95.4), (6.6, 96.35), (6.25, 97.75), (5.75, 99.15), (5.25, 100.1),
            (4.5, 101.05), (3.5, 101.9), (2.3, 102.6)]
    if not m.detail:
        dome = dome[::2]+dome[-1:]
    m.lathe(0, 0, [(r, z-G) for r, z in dome], TILE, n)
    k = 16 if m.detail else 8
    base = [(2.45, 102.45), (2.4, 102.75), (1.95, 103.0), (1.62, 103.75)]
    m.lathe(0, 0, [(r, z-G) for r, z in base], TRIM, k)
    m.cap(circle(0, 0, 1.62, k), 103.75-G, TRIM)
    m.column(0, 0, 103.75-G, .98, 3.05, VOID, 8, cap=False)
    for i in range(8):
        a = tau*(i+.5)/8
        m.box(1.17*cos(a), 1.17*sin(a), 103.75-G, .56, .52, 3.05, TRIM, a, False, False)
    cap = [(1.48, 106.8), (1.48, 107.05), (1.26, 107.5), (1.0, 108.05), (.6, 108.6), (.26, 109.1)]
    m.cap(circle(0, 0, 1.48, k)[::-1], 106.8-G, TRIM)
    m.lathe(0, 0, [(r, z-G) for r, z in cap], TRIM, k)
    m.ellipsoid(0, 0, 109.55-G, .46, .46, .46, TRIM, 8 if m.detail else 5, 5 if m.detail else 3)


def entry(m):
    """The north hall and its low tiled dome."""
    top, front, wide, bay = 37.35, 22.85, 6.75, 4.62
    plan = [(-wide, 8.6), (wide, 8.6), (wide, 20.9), (bay, 20.9), (bay, front),
            (-bay, front), (-bay, 20.9), (-wide, 20.9)]
    for i, (a, b) in enumerate(edges(plan)):
        if i != 4:
            m.quad((*a, -3), (*b, -3), (*b, top-G), (*a, top-G), STONE)
    m.cap(plan, top-G, ROOF)
    wall = Face(m, pi/2, front)
    hole = arch(0, 26.1, 5.0, 33.4, 14 if m.detail else 7)
    foot = G-3
    wall.sheet([(-bay, foot), (bay, foot), (bay, top), (-bay, top)], STONE, [hole])
    wall.reveal(hole, -1.3, SHADE)
    wall.sheet(hole, glass("353a3c"), out=-1.3)
    # The lobby glows through the doors, below a dark fanlight.
    for s in (-1.5, 0, 1.5):
        wall.panel(s, 26.15, 1.15, 2.65, warm("6b5840"), -1.22)
    for s in (-1, 1):
        wall.block(s*(bay-.2), top, .4, .42, .4, TRIM, -.2)
    wall.block(0, top, 2*bay-.8, .42, .4, TRIM, -.2)
    for s in (-1, 1):
        m.box(s*(wide-.2), 15.2, top-G, .4, 11.4, .34, TRIM, bottom=False)
        m.box(s*(wide+bay)/2, 20.7, top-G, wide-bay, .4, .34, TRIM, bottom=False)
    if m.detail:
        wall.block(0, 28.95, 4.95, .22, .2, TRIM, -1.15)
        for s in (-.75, .75):
            wall.panel(s, 29.1, .12, 3.3, TRIM, -1.18)
        wall.block(0, 36.15, 2*bay+.16, .24, .16, TRIM, .02)
        ring, wide_ring = hole[2:], arch(0, 26.1, 5.7, 33.75, 14)[2:]
        for (a, b), (c, d) in zip(zip(ring, ring[1:]), zip(wide_ring, wide_ring[1:])):
            m.quad(wall.pt(*a, .06), wall.pt(*c, .06), wall.pt(*d, .06), wall.pt(*b, .06), TRIM)
        for s in (-1, 1):
            wall.panel(s*2.675, 26.1, .35, 4.8, TRIM, .06)
    n = 24 if m.detail else 12
    m.column(0, 14.3, top-G, 4.0, 2.0, STONE, n, cap=False)
    m.column(0, 14.3, 39.35-G, 4.25, .001+.16, TRIM, n, cap=False)
    m.lathe(0, 14.3, [(4.25, 39.51-G), (2.6, 40.45-G), (1.1, 41.05-G), (0, 41.2-G)], TILE, n)
    # Low landing and steps, following the survey down to the walk.
    for j in range(3):
        wall.block(0, G-2, 7.2+j*.7, 2+.85-j*.3, 1.5+j*.8, "c9bda5", .75+j*.4)
    m.light(0, front+2, 27.6-G, 7, "ffbf84")


def build(m):
    base(m)
    shaft(m)
    pinnacles(m)
    belfry(m)
    crown(m)
    entry(m)
