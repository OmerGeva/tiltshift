"""Bridgestone Arena, Nashville. An egg-shaped shell that tilts up toward
Broadway, a lower south disc, the arched Fifth Avenue wing and a lattice mast
on a glass drum. Outlines and levels are read from the 2022 USGS lidar.

S(x,y) and Z(e) turn survey east/north and elevation into model metres.
"""
from math import cos, sin, pi, tau, radians
from art import (along, circle, curtain, display, edges, glass,
                 metal, pavers, standing_seam, warm, window)

EAST, NORTH, DATUM = -42., 12., 135.05  # Map terrain at the anchor
PLACE = dict(name="Bridgestone Arena", at=[-86.77846676, 36.15910815], angle=0,
             group="attraction", order=1, view=[0, 8, 14, 17.42, 58, 206],
             detail=110, anchor=[-13, 104, 90], replace=[])

ROOF = "dfe2e2"
RIM = metal("d3d8da")
HULL = metal("adb2b3")
SEAM = "8f9698"
WHITE = "e2e3df"
STONE = "c3c4bf"
JOINT = "a3a6a3"
DARK = "3c464e"
DECK = "b0b1ac"
PANE = curtain("3f6c8c")
MULL = metal("c5d1d6")
STEEL = metal("b9c0c4")
LOW = 127.5    # Below the lowest street edge. Terrain hides the rest.

# Shell edge, counterclockwise from the southeast corner, then the south arc.
EDGE = [(21,-28),(21,-10),(20.7,10),(20,28),(18,40),(14.5,50),(9,62),(2.4,72.5),
        (-5,81),(-14,88.5),(-24,94.5),(-33,98.5),(-43,100.5),(-53,100.5),(-64,97.8),
        (-74.5,92),(-83,85),(-90,76.5),(-96,68),(-101,58),(-104.5,48),(-106.2,38),
        (-106.4,24),(-105.3,12),(-102.3,-3),(-98.8,-19),(-95.6,-33),(-92.8,-43)]
ARC = [(-79,-36.5),(-67,-31),(-55,-27),(-43,-24.5),(-31,-23.3),(-19,-23.5),(-7,-25),(7,-27)]
DISC = [(-83,-39),(-79,-45),(-73,-50),(-67,-52.5),(-61,-55.5),(-55,-57),(-49,-58),(-43,-58.4),
        (-37,-58.3),(-31,-57.5),(-25,-56),(-19,-54),(-13,-51),(-7,-47.7),(-1,-43.5),(5,-38),(11,-29)]
VISOR = [(-88,-43),(-83,-49.5),(-76.5,-56),(-69.5,-61),(-62,-65),(-55.5,-67.4),(-49,-68.6),(-43,-69.1),
         (-37,-69),(-31,-68.5),(-24.5,-67.4),(-17.5,-65.5),(-10.5,-62.5),(-4,-58),(2.5,-51.5),(10,-43),(17,-32)]


def S(x, y): return x-EAST, y-NORTH
def Z(e): return e-DATUM
def P(x, y, e): return x-EAST, y-NORTH, e-DATUM


def quadratic(c):
    def level(x, y):
        u, v = (x+42)/60, (y-14)/80
        return c[0]+c[1]*u+c[2]*v+c[3]*u*u+c[4]*u*v+c[5]*v*v
    return level


# Least-squares surfaces through the lidar roof returns.
shell = quadratic((165.0, -.54, 4.28, -8.25, -2.88, -.07))
disc = quadratic((158.68, .34, -5.80, -11.96, -3.94, -1.40))
visor = quadratic((160.04, -6.09, -3.93, -9.83, -9.66, -3.79))


def smooth(points):
    """One Catmull-Rom point between each pair on an open path."""
    out = []
    for i, (b, c) in enumerate(zip(points, points[1:])):
        a, d = points[max(0, i-1)], points[min(len(points)-1, i+2)]
        out += [b, tuple((9*(q+r)-p-s)/16 for p, q, r, s in zip(a, b, c, d))]
    return out+[points[-1]]


def block(m, ring, top, tint, cap=DECK, low=LOW):
    m.prism([S(*p) for p in ring], Z(low), Z(top), tint, cap)


def side(m, a, b):
    return m.wall(S(*a), S(*b))


def drum(p):
    """Glass bowl below the shell. Its inset is hidden from above, so estimated."""
    x, y = p
    return -42.5+(x+42.5)*.88, 14+(y-14)*(.77 if y > 14 else .9)


def strips(m, ring, level, cuts):
    """Roof strips run north to south, where these surfaces are nearly straight."""
    xs = sorted({round(x, 2) for x, y in ring})
    xs = [x for i, x in enumerate(xs) if i == 0 or x-xs[i-1] > .05]
    def ends(x, middle):
        hits = []
        for (a, b), (c, d) in edges(ring):
            if min(a, c) <= middle <= max(a, c) and a != c:
                hits.append(b+(d-b)*(x-a)/(c-a))
        return min(hits), max(hits)
    for l, r in zip(xs, xs[1:]):
        (a, d), (b, c) = ends(l, (l+r)/2), ends(r, (l+r)/2)
        for i in range(cuts):
            s, t = i/cuts, (i+1)/cuts
            q = ((l, a+(d-a)*s), (r, b+(c-b)*s), (r, b+(c-b)*t), (l, a+(d-a)*t))
            m.quad(*[P(x, y, level(x, y)) for x, y in q], ROOF)


def shell_roof(m):
    outer = smooth(EDGE)
    ring = outer+ARC
    strips(m, ring, shell, 3)
    # Bright edge, then the boat-like soffit falling to the glass drum.
    def hull(p, t):
        q = drum(p)
        e = shell(*p)-1.25
        x, y = along(p, q, t)
        return P(x, y, e+(150.9-e)*(t+.52*t*(1-t)))
    levels = (0, .5, 1) if not m.detail else (0, .25, .5, .75, 1)
    for a, b in edges(ring):
        m.quad(P(*a, shell(*a)-1.25), P(*b, shell(*b)-1.25), P(*b, shell(*b)), P(*a, shell(*a)), RIM)
    for a, b in zip(outer, outer[1:]):
        for s, t in zip(levels, levels[1:]):
            m.quad(hull(a, t), hull(b, t), hull(b, s), hull(a, s), HULL)
    if m.detail:
        for a in outer[1:-1]:
            pts = [hull(a, t) for t in levels]
            for p, q in zip(pts, pts[1:]):
                m.wire((p[0], p[1], p[2]-.05), (q[0], q[1], q[2]-.05), .06, SEAM)
        # Standing seams follow the long axis of the membrane.
        for x in range(-90, 16, 15):
            ys = [y/2 for y in range(-60, 200, 24)]
            line = [(x, y) for y in ys if inside(x, y, ring)]
            for p, q in zip(line, line[1:]):
                m.wire(P(*p, shell(*p)+.06), P(*q, shell(*q)+.06), .07, "c4c9ca")
    # Louvred air slots in the soffit, one pair toward the plaza, one west.
    for i, t in ((15, .38), (16, .38), (17, .38), (20, .83), (21, .83), (31, .4), (32, .4), (33, .4)):
        a, b = outer[i], outer[i+1]
        v = [hull(a, t+.07), hull(b, t+.07), hull(b, t), hull(a, t)]
        m.quad(*[(x, y, z-.16) for x, y, z in v], DARK)
    return outer


def inside(x, y, ring):
    odd = False
    for (a, b), (c, d) in edges(ring):
        if (b > y) != (d > y) and x < (c-a)*(y-b)/(d-b)+a:
            odd = not odd
    return odd


def glazing(m, a, b, low, top, rows, bays, cornice=1.9):
    """Curtain wall on one facade. All mullions stop below the white cornice."""
    w = side(m, a, b)
    L = w.length
    w.panel(L/2, Z(low), L, top-cornice-low, PANE, .04)
    w.panel(L/2, Z(top-cornice), L, cornice, WHITE, .12)
    if m.detail:
        for i in range(1, rows):
            w.panel(L/2, Z(low+(top-cornice-low)*i/rows)-.09, L, .18, MULL, .1)
        for i in range(bays):
            w.panel((i+.5)*L/bays, Z(low), .13, top-cornice-low, MULL, .13)
    return w


def bowl(m, outer):
    ring = [drum(p) for p in outer]
    for i, (a, b) in enumerate(zip(ring, ring[1:])):
        x, y = along(a, b, .5)
        m.quad(P(*a, LOW), P(*b, LOW), P(*b, 151), P(*a, 151), WHITE)
        if x > -52 and y > 28:      # Open to the plaza and Fifth Avenue.
            w = glazing(m, a, b, 131.6, 151, 7, 3)
            if y > 48:
                w.panel(w.length/2, Z(132.2), w.length*.86, 2.6, warm("5b6670") if i%3 == 1 else DARK, .17)
                if m.detail:
                    for k in range(1, 4):
                        w.panel(w.length*k/4, Z(132.2), .16, 2.6, WHITE, .2)
    # Clerestory slots between white piers where the shell meets the podium.
    for i, (a, b) in enumerate(zip(ring, ring[1:])):
        x, y = along(a, b, .5)
        if x < -52 and y > 26:
            w = side(m, a, b)
            w.panel(w.length/2, Z(148.5), w.length*.72, 1.45,
                    window("ffd9a0") if i%4 == 1 else glass("35506a"), .08)


def south_disc(m):
    north = [(9,-20),(-19,-17),(-43,-17),(-67,-24),(-80,-31)]
    ring = DISC+north
    strips(m, ring, disc, 2)
    for a, b in zip(DISC, DISC[1:]):
        m.quad(P(*a, 143), P(*b, 143), P(*b, disc(*b)), P(*a, disc(*a)), WHITE)
        # Rain edge just proud of the drum.
        m.beam(P(*a, disc(*a)), P(*b, disc(*b)), .2, RIM, 4)
    # The visor rides 2.4 m lower, outside the drum, on tapered brackets.
    high = [min(visor(*p), disc(*q)-1.4) for p, q in zip(VISOR, DISC)]
    n = len(VISOR)
    for i in range(n-1):
        a, b, c, d = VISOR[i], VISOR[i+1], DISC[i+1], DISC[i]
        u, v = high[i], high[i+1]
        m.quad(P(*a, u), P(*b, v), P(*c, v), P(*d, u), "d2d6d6")
        m.quad(P(*b, v-.75), P(*a, u-.75), P(*d, u-.75), P(*c, v-.75), HULL)
        m.quad(P(*a, u-.75), P(*b, v-.75), P(*b, v), P(*a, u), RIM)
    for i in range(1, n-1):
        a, b, e = VISOR[i], DISC[i], high[i]
        o, k = along(a, b, .12), along(a, b, .98)
        for f in ((P(*o, e-.8), P(*k, e-.8), P(*k, e-4.6)), (P(*k, e-4.6), P(*k, e-.8), P(*o, e-.8))):
            m.tri(*f, WHITE)
        if m.detail:
            m.beam(P(*o, e-.95), P(*k, e-4.6), .2, STEEL, 4)


def podium(m):
    """Broadway block, its raised lobby link and the Sixth Avenue side."""
    nw = [(-144,86),(-117,25),(-90,25),(-60,52),(-50,62),(-50,103),(-66,103),(-66,126.5)]
    block(m, nw, 147.7, STONE, "8f8874")
    front = side(m, nw[7], nw[0])
    west = side(m, nw[0], nw[1])
    # Terrain climbs nine metres from Fifth to Sixth, so bays keep one datum.
    for i in range(5):
        s = 9+i*8.1
        front.panel(s, Z(139.9), 5.7, 5.1, DARK, .06)
        front.panel(s, Z(140.1), 4.3, 4.3, warm("7a6a4c") if i in (1, 3) else "59636a", .12)
        if m.detail:
            front.box(s-3.35, Z(139.6), .75, .5, 5.7, WHITE, .2)
            for k in (-1.2, 0, 1.2):
                front.panel(s+k, Z(146), .5, .5, DARK, .07)
    front.box(9+4*8.1+3.35, Z(139.6), .75, .5, 5.7, WHITE, .2)
    for i in range(7):
        s = 8+i*8.4
        west.panel(s, Z(140.9), 6.3, 4.4, glass("3b5970"), .07)
        if i in (1, 4): west.panel(s+1.4, Z(141), 2.2, 2.6, window("ffd49a"), .12)
        west.box(s+4.2, Z(139), 1.2, .7, 8.7, WHITE, .2)
        if m.detail:
            for k in (1, 2): west.panel(s, Z(140.9+k*1.47), 6.3, .14, MULL, .14)
    for w in (front, west):
        w.panel(w.length/2, Z(147.15), w.length, .55, WHITE, .14)
        if m.detail and w is front:
            for e in (138.4, 145.6): w.panel(w.length/2, Z(e), w.length, .13, JOINT, .045)
    # Lobby link between the tower and drum. Its plaza side is glass.
    link = [(-66,84),(-49.6,72),(-49.6,112),(-66,112)]
    block(m, link, 150.7, WHITE)
    w = glazing(m, link[1], link[2], 131.6, 150.7, 7, 20, 2.1)
    # Entry portals below a tilted steel canopy.
    for i in range(6):
        s = 15+i*4.1
        w.box(s, Z(131), 1.15, 1.3, 5, STONE, .5)
        if i < 5: w.panel(s+2.05, Z(133), 2.35, 3, warm("736a5c"), .2)
    m.quad(w.pt(12.5, Z(136.9), .2), w.pt(38, Z(136.9), .2), w.pt(38, Z(137.8), 4.6), w.pt(12.5, Z(137.8), 4.6), STEEL)
    m.quad(w.pt(12.5, Z(137.65), 4.6), w.pt(38, Z(137.65), 4.6), w.pt(38, Z(136.75), .2), w.pt(12.5, Z(136.75), .2), HULL)
    if m.detail:
        for i in range(7):
            m.beam(w.pt(13.5+i*4, Z(137.7), 4.2), w.pt(13.5+i*4, Z(141.2), .2), .07, STEEL, 4)
    m.light(*w.xy(25, 4), Z(136), 14, "ffd3a0")
    # Recessed west side with buttresses rising to the shell.
    block(m, [(-119.5,25),(-102,-11),(-88,-40),(-80.5,-46),(-60,-46),(-60,25)], 150.8, STONE)
    w = side(m, (-119.5,25), (-102,-11))
    for i in range(4):
        w.panel(5+i*9.6, Z(141.5), 6.8, 7.4, glass("3f5d74"), .06)
        if i == 2: w.panel(5+i*9.6, Z(144.5), 3.1, 2.4, window("ffd49a"), .12)
        if m.detail:
            for k in range(1, 5): w.panel(5+i*9.6, Z(141.5+k*1.48), 6.8, .13, MULL, .12)
    for y, x in ((20.5,-117.5), (11,-113), (2.7,-109), (-5.7,-105)):
        inner = -103 if y > 0 else -99
        a, b = P(x, y, 0), P(inner, y, 0)
        lo, hi, base = Z(153), Z(155.4), Z(139)
        l, r = a[1]-1, a[1]+1
        m.quad((a[0],l,lo), (b[0],l,hi), (b[0],r,hi), (a[0],r,lo), WHITE)
        m.quad((a[0],l,base), (b[0],l,base), (b[0],l,hi), (a[0],l,lo), WHITE)
        m.quad((b[0],r,base), (a[0],r,base), (a[0],r,lo), (b[0],r,hi), WHITE)
        m.quad((a[0],r,base), (a[0],l,base), (a[0],l,lo), (a[0],r,lo), WHITE)


def fifth_avenue(m):
    """East buttresses and the fan-shaped barrel wing."""
    block(m, [(10,37.5),(-10,20),(-10,-30),(26,-30),(26,-8),(42.5,-5),(20.5,40)], 147.8, STONE)
    w = glazing(m, (42.5,-5), (20.5,40), 132.6, 147.8, 6, 18, 1.2)
    for y in (33.5, 25.5, 17.3, 9.2, 1, -7):
        end = 40.1-.489*y
        a, b = P(17, y, 0), P(end+.8, y, 0)
        l, r = a[1]-.75, a[1]+.75
        hi, lo, base = Z(155.4), Z(146.8), Z(LOW)
        m.quad((a[0],l,hi), (b[0],l,lo), (b[0],r,lo), (a[0],r,hi), WHITE)
        m.quad((a[0],l,Z(147)), (b[0],l,Z(145)), (b[0],l,lo), (a[0],l,hi), WHITE)
        m.quad((b[0],r,Z(145)), (a[0],r,Z(147)), (a[0],r,hi), (b[0],r,lo), WHITE)
        m.box(b[0]-.6, a[1], base, 1.2, 1.5, Z(146.8)-base, WHITE, bottom=False)

    n = 20 if m.detail else 12
    def point(s, t, lift=0.):
        """s crosses the barrel west to east; t runs north to the Demonbreun arch."""
        x0, y0 = along((26.5,-6), (42.8,-6), s)
        x1, y1 = along((26.8,-63.5), (68,-51.5), s)
        y1 -= 17*s*(1-s)
        x1 += 3*s*(1-s)
        x, y = along((x0, y0), (x1, y1), t)
        arch = max(0, sin(pi*s))**.62
        # Low springing and a gently rising crown, both fitted to the returns.
        return P(x, y, 144.2+(6.6+4.9*t)*arch+lift)
    wall = .91
    stops = (0, .5, wall)
    for t, u in zip(stops, stops[1:]):
        for i in range(n):
            a, b = i/n, (i+1)/n
            m.quad(point(a, u), point(b, u), point(b, t), point(a, t), standing_seam("d5dadb"))
    foot = lambda s, t, e: (*point(s, t)[:2], Z(e))
    for t, flip in ((0, 1), (wall, 0)):
        for i in range(n):
            a, b = (i+1)/n if flip else i/n, i/n if flip else (i+1)/n
            m.quad(foot(a, t, LOW), foot(b, t, LOW), point(b, t), point(a, t), metal("a9b2b8"))
    for s, flip in ((0, 0), (1, 1)):
        p, q = (wall, 0) if flip else (0, wall)
        m.quad(foot(s, p, LOW), foot(s, q, LOW), point(s, q), point(s, p), STONE)
    w = m.wall(foot(1, wall, 0)[:2], foot(1, 0, 0)[:2])
    w.panel(w.length*.5, Z(139.4), w.length*.93, 3.2, glass("41647d"), .08)
    for i in range(9):
        if i in (1, 4, 5, 8): w.panel(w.length*(i+.6)/9.4, Z(139.6), 2.2, 2.7, window("ffd39a"), .13)
        if m.detail: w.box(w.length*(i+.1)/9.4, Z(138.6), .5, .35, 5, WHITE, .15)
    # Free arch, held off the end wall by steel struts.
    for i in range(n):
        a, b = i/n, (i+1)/n
        ao, bo = point(a, 1.0), point(b, 1.0)
        ai, bi = point(a, .97), point(b, .97)
        drop = 1.7
        lo = lambda p: (p[0], p[1], p[2]-drop)
        m.quad(lo(ao), lo(bo), bo, ao, STEEL)
        m.quad(ao, bo, bi, ai, STEEL)
        m.quad(lo(bi), lo(ai), ai, bi, STEEL)
        m.quad(lo(ai), lo(bi), lo(bo), lo(ao), HULL)
    for s in (0, 1):
        x, y, z = point(s, .985)
        m.box(x, y, Z(LOW), 1.6, 1.8, z-Z(LOW), STEEL, bottom=False)
    for i in range(1, 12):
        s = i/12
        a, b = point(s, .975, -.8), point(s, wall, -1.7)
        m.beam(a, b, .19, WHITE, 4)
    # Stone base closing the foot of the arch along the sloping street.
    for i in range(6):
        a, b = i/6, (i+1)/6
        m.quad(foot(a, .985, LOW), foot(b, .985, LOW), foot(b, .985, 137.4), foot(a, .985, 137.4), STONE)
        m.quad(foot(a, .985, 137.4), foot(b, .985, 137.4), foot(b, wall, 139), foot(a, wall, 139), DECK)
        if m.detail:
            for e in (133.6, 135.5):
                p, q = foot(a, .986, e), foot(b, .986, e)
                m.quad((p[0]+.03,p[1]-.06,p[2]), (q[0]+.03,q[1]-.06,q[2]), (q[0]+.03,q[1]-.06,q[2]+.12), (p[0]+.03,p[1]-.06,p[2]+.12), JOINT)
    # Blank screen and air louvres on the metal end wall.
    a, b = foot(.36, wall, 0), foot(.64, wall, 0)
    w = m.wall(a[:2], b[:2])
    L = w.length
    w.box(L/2, Z(140.6), 11.6, .7, 8.2, DARK, 1.1)
    w.panel(L/2, Z(141.2), 10.4, 7, display("38649a"), 1.5)
    for s, wide, e, h in ((.2, 3.6, 144.2, 3), (.75, 3.8, 144.6, 3.8), (.85, 2.8, 143.4, 2.6)):
        a, b = foot(s-.04, wall, 0), foot(s+.04, wall, 0)
        w = m.wall(a[:2], b[:2])
        w.panel(w.length/2, Z(e), wide, h, DARK, .3)
        if m.detail:
            for j in range(1, 5): w.panel(w.length/2, Z(e+h*j/5), wide, .16, STEEL, .36)


def south_block(m):
    """Demonbreun Street service and restaurant block, with a sunken roof court."""
    ring = [(-81,-45),(-66,-80),(-50,-114),(15,-82),(15,-58),(25.5,-58),(25.5,-30),(-60,-30)]
    court = [(-49,-64),(-13,-64),(-21,-77),(-36,-87),(-49,-80)]
    path = [S(*p) for p in ring]
    pit = [S(*p) for p in court]
    m.prism(path, Z(LOW), Z(147.2), STONE, cap=False)
    m.cap(path, Z(147.2), DECK, holes=[pit])
    m.sides(pit, Z(144.6), pit, Z(147.2), JOINT)
    m.cap(pit[::-1], Z(144.6), "8e918e")
    block(m, [(-80,-52),(-66.5,-78),(-56,-73),(-54,-60)], 151.4, WHITE, low=147)
    block(m, [(-71,-66),(-67,-74),(-58,-70),(-60,-62)], 155.6, WHITE, low=151)
    block(m, [(12,-48),(26,-48),(26,-29),(12,-29)], 151.7, WHITE, low=147)
    west, south = side(m, ring[1], ring[2]), side(m, ring[2], ring[3])
    metalwork = "8a9196"
    south.panel(south.length/2, Z(140.8), south.length-1.5, 5.6, metalwork, .07)
    # Restaurant bays at the street, irregularly occupied.
    for i in range(8):
        s = 5+i*8.7
        south.panel(s, Z(137.4), 7, 2.9, warm("8a765a") if i in (1, 2, 5) else glass("33485a"), .1)
        if m.detail: south.box(s+4.35, Z(135), .7, .4, 5.7, WHITE, .15)
    south.box(26, Z(140.4), 30, 2.4, .28, STEEL, 1.2)
    for z in (138.9, 141.6, 144.3):
        for i in range(4):
            west.panel(5.2+i*9, Z(z), 6.4, 1.35, DARK, .08)
    if m.detail:
        for e in (142.6, 144.5): south.panel(south.length/2, Z(e), south.length-1.5, .12, "727a80", .11)
    for w in (west, south):
        w.panel(w.length/2, Z(146.65), w.length, .55, WHITE, .12)
    # Rooftop units seen in the returns around the court.
    for x, y, a in ((-42,-91,.46), (-28,-85,.46), (-8,-74,.46), (4,-77,.46)):
        m.box(*S(x, y), Z(147.2), 4.6, 2.8, 1.5, STEEL, a, bottom=False)


def tower(m):
    cx, cy = S(-55.2, 116)
    n = 24 if m.detail else 16
    def ring(r, sweep=0):
        # A glass skirt swings out toward Broadway at the northeast.
        return [(cx+(r+sweep*max(0, cos(a-radians(88)))**5)*cos(a),
                 cy+(r+sweep*max(0, cos(a-radians(88)))**5)*sin(a))
                for a in (tau*i/n for i in range(n))]
    base, top = ring(9.7, 9.2), ring(8.9, .3)
    m.prism(base, Z(LOW+3), Z(157), PANE, cap=False, roof=top)
    rows = 7 if m.detail else 0
    for j in range(1, rows):
        t = j/rows
        lap = [along(p, q, t) for p, q in zip(base, top)]
        m.edge(lap, Z(LOW+3)+t*(157-LOW-3), .1, MULL, 3)
    if m.detail:
        for p, q in zip(base, top):
            m.beam((*p, Z(LOW+3)), (*q, Z(157)), .11, MULL, 3)
    # Four polished collars alternate with dark reveals.
    N = 28 if m.detail else 16
    m.column(cx, cy, Z(157), 8.5, 6, DARK, N, cap=STEEL)
    for i in range(4):
        r = 9.35-.28*i
        m.column(cx, cy, Z(157.1+1.55*i), r, .95, metal("d4d9dc"), N)
    m.column(cx, cy, Z(163), 7.7, 1.5, metal("d4d9dc"), N, upper=6.4)
    m.light(cx, cy, Z(164.8), 11, "9fd0ff")
    # Open observation ring.
    outer, inner = circle(cx, cy, 6.35, N), circle(cx, cy, 4.7, N)
    lo, hi = Z(171.1), Z(171.75)
    m.sides(outer, lo, outer, hi, STEEL)
    m.sides(inner[::-1], lo, inner[::-1], hi, STEEL)
    for (a, b), (c, d) in zip(edges(outer), edges(inner)):
        m.quad((*a, hi), (*b, hi), (*d, hi), (*c, hi), DECK)
        m.quad((*b, lo), (*a, lo), (*c, lo), (*d, lo), HULL)
    m.edge(outer, Z(172.9), .09, STEEL, 3)
    # Tapering square lattice.
    def leg(k, e):
        r = 4.7+(1.25-4.7)*(e-164)/(211.6-164)
        a = pi/4+k*pi/2+.46
        return (cx+r*cos(a), cy+r*sin(a), Z(e))
    levels = [164, 171.4, 178, 184, 189.5, 194.5, 199, 203.2, 207.4, 211.6]
    for k in range(4):
        m.beam(leg(k, 164), leg(k, 211.6), .27, STEEL, 4, r2=.18)
        m.beam(leg(k, 171.4), P(-55.2+6*cos(pi/4+k*pi/2+.46), 116+6*sin(pi/4+k*pi/2+.46), 171.2), .16, STEEL, 3)
        for a, b in zip(levels, levels[1:]):
            m.beam(leg(k, a), leg((k+1)%4, b), .12, STEEL, 3)
            if m.detail:
                m.beam(leg((k+1)%4, a), leg(k, b), .12, STEEL, 3)
                m.beam(leg(k, b), leg((k+1)%4, b), .1, STEEL, 3)
    for e, r in ((211.2, 2.1), (212.1, 2.5), (213, 2.2)):
        m.column(cx, cy, Z(e), r, .5, metal("8d969c"), 12)
    for k in range(3):
        a = tau*k/3
        m.beam((cx+.85*cos(a), cy+.85*sin(a), Z(213.4)), (cx+.35*cos(a), cy+.35*sin(a), Z(221.5)), .1, STEEL, 3)
        if m.detail:
            for j in range(5):
                f = lambda i, q: (cx+(.85-.1*q)*cos(tau*i/3), cy+(.85-.1*q)*sin(tau*i/3), Z(213.4+1.62*q))
                m.beam(f(k, j), f(k+1, j+1), .06, STEEL, 3)
    m.column(cx, cy, Z(221.3), .75, .7, DARK, 8)
    m.column(cx, cy, Z(222), .13, 2.8, STEEL, 5)
    m.light(cx, cy, Z(222.4), 5, "ff4a3c", True)


def plaza(m):
    ring = [(-50,80),(-26,75),(-4,54),(11,38),(20,41),(-6,87),(-32,137),(-62,132.5),(-66,127),(-50,112)]
    with m.drape():
        m.cap([S(*p) for p in ring], .06, pavers("c9c1b3"))
    for x, y in ((-32,104), (-14,96), (0,72)):
        m.light(*S(x, y), Z(137), 9, "ffd9a8")


def build(m):
    outer = shell_roof(m)
    bowl(m, outer)
    south_disc(m)
    podium(m)
    fifth_avenue(m)
    south_block(m)
    tower(m)
    plaza(m)
