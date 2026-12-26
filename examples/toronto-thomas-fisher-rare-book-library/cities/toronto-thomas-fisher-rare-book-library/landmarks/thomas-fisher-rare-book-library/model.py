"""Thomas Fisher Rare Book Library, the southeast wing of the Robarts complex.

Local frame: +X northeast along the wing, -Y southeast toward Harbord Street.
Outline, 28.8 m roof and 40.8 m tower come from the City massing survey.
Storey divisions, corbel, facade rhythm and roof fittings are estimates.
"""
from math import hypot
from art import edges, glass, metal, warm

ROOF, TOP = 28.8, 40.8

# Oversailing gallery. A stretched hexagon, convex, counterclockwise.
HALL = [(-14, -9.5), (14, -9.5), (19.4, 0), (15.2, 7.1), (-15.2, 7.1), (-19.4, 0)]
# Service towers on the Robarts side.
EAST = [(4.6, 6.5), (12.9, 6.5), (13.3, 8.5), (12.5, 10.1), (7.7, 10.1), (5.6, 13.5), (2.7, 13.5), (1.8, 11.6)]
WEST = [(-x, y) for x, y in reversed(EAST)]
CORE = [(-1.8, 11.6), (1.8, 11.6), (2.5, 14.8), (1.8, 16.3), (-1.8, 16.3), (-2.5, 14.8)]
LINK = [(-4.6, 6.5), (4.6, 6.5), (1.8, 11.9), (-1.8, 11.9)]

SITE = [(-14, -9.5), (-5.1, -9.5), (-2.9, -11.9), (2.9, -11.9), (5.1, -9.5), (14, -9.5),
        (19.4, 0), (15.2, 7.1), (12.5, 10.1), (7.7, 10.1), (5.6, 13.5), (1.8, 16.3),
        (-1.8, 16.3), (-5.6, 13.5), (-7.7, 10.1), (-12.5, 10.1), (-15.2, 7.1), (-19.4, 0)]

PLACE = dict(name="Thomas Fisher Rare Book Library", at=[-79.398982, 43.664061],
             group="attraction", angle=46.4, view=[0, -1, 20, 18.6, 58, -72],
             detail=54, replace=[SITE],
             lot=dict(ground=[(-14.6, -10.6), (-5.6, -10.6), (-3.4, -13), (3.4, -13), (5.6, -10.6),
                              (14.6, -10.6), (20.6, 0), (15.8, 8.1), (13, 11.2), (8.3, 11.2), (6.2, 14.5),
                              (2.3, 17.3), (-2.3, 17.3), (-6.2, 14.5), (-8.3, 11.2), (-13, 11.2),
                              (-15.8, 8.1), (-20.6, 0)], surface="plaza"))

PANEL = "cbc5b7"
PLINTH = "aba598"
CONCRETE = "bcb3a1"
SOFFIT = "a59d8d"
JOINT = "8b8578"
COURSE = "978f80"
RIBBED = "918c81"
RIB = "a8a296"
SHADOW = "403f3d"
GRAVEL = "6c6d69"
PALE = "cbc5b7"
PANE = glass("20272b")
ROOM = warm("6d6250")


def inset(ring, d):
    """Offset a convex counterclockwise ring inward."""
    lines = []
    for (ax, ay), (bx, by) in edges(ring):
        n = hypot(bx-ax, by-ay)
        ux, uy = (bx-ax)/n, (by-ay)/n
        lines.append((ax-uy*d, ay+ux*d, ux, uy))
    out = []
    for i, (x2, y2, u2, v2) in enumerate(lines):
        x1, y1, u1, v1 = lines[i-1]
        t = ((x2-x1)*v2-(y2-y1)*u2)/(u1*v2-v1*u2)
        out.append((x1+u1*t, y1+v1*t))
    return out


def skin(m, low, z, high, top, tint):
    """Loft between two matching rings."""
    for (a, b), (c, d) in zip(edges(low), edges(high)):
        m.quad((*a, z), (*b, z), (*d, top), (*c, top), tint)


def courses(m, ring, z, top, step, tint=COURSE):
    while z < top:
        for w in m.walls(ring):
            if w.length > 1:
                w.panel(w.length/2, z, w.length, .09, tint, .03)
        z += step


def parapet(m, ring, z, top, width, tint, floor, drop):
    """An upstand with a visible roof set below its rim."""
    inner = inset(ring, width)
    m.sides(ring, z, ring, top, tint)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), PALE)
        m.quad((*d, top-drop), (*c, top-drop), (*c, top), (*d, top), tint)
    m.cap(inner, top-drop, floor)


def hall(m):
    wall, neck = inset(HALL, 1.4), inset(HALL, 1.75)
    m.prism(wall, 0, 17.6, PANEL, cap=SOFFIT)
    m.prism(neck, 17.6, 18.1, SHADOW, cap=False)
    under = inset(HALL, 1.3)
    m.cap(list(reversed(under)), 18.1, SOFFIT)  # visible from the street
    skin(m, under, 18.1, HALL, 21.3, SOFFIT)
    band = inset(HALL, .55)
    m.prism(HALL, 21.3, 22.6, CONCRETE, cap=PALE)
    m.prism(band, 22.6, 27.1, RIBBED, cap=False)
    m.cap(list(reversed(HALL)), 27.1, SOFFIT)
    parapet(m, HALL, 27.1, ROOF, .5, CONCRETE, GRAVEL, .55)

    faces = m.walls(wall)
    for i, w in enumerate(faces):
        w.panel(w.length/2, 0, w.length, 3.1, PLINTH, .04)
        if m.detail:
            for z in (3.1, 6.7, 10.3, 13.9):
                w.panel(w.length/2, z, w.length, .1, JOINT, .06)
            n = round(w.length/3.3)
            for j in range(1, n):
                w.panel(w.length*j/n, 3.1, .08, 14.4, JOINT, .05)
    # Glazed ground floor bays on the two end faces beside the main corners.
    for i, s in ((1, .60), (5, .40)):
        w = faces[i]
        w.panel(w.length*s, .15, 5.4, 2.7, PANE, .08)
        w.panel(w.length*s+(1.35 if i == 1 else -1.35), .2, 1.2, 2.5, ROOM, .11)
        if m.detail:
            for u in (-2.7, -1.35, 0, 1.35, 2.7):
                w.panel(w.length*s+u, .15, .13, 2.7, SHADOW, .13)
    if m.detail:
        for s in (7.6, 9.1, 18.3, 19.8):
            faces[0].panel(s, 1.35, .8, .75, PANE, .08)

    slits(m, band)


def slits(m, band):
    """Narrow paired windows between broad ribbed panels."""
    for i, w in enumerate(m.walls(band)):
        n = w.length
        if i == 0:       # Harbord Street, split by the vent tower
            half = [4.7, 6.3, 7.1, 8.9, 9.7, 11.5, 12.3]
            marks = [n/2-t for t in reversed(half)]+[n/2+t for t in half]
        elif i == 3:     # Behind the service towers
            continue
        else:
            count = 4 if n > 9 else 3
            marks = [n*(j+.5)/count+u for j in range(count) for u in (-.4, .4)]
        for j, s in enumerate(marks):
            lit = (i*7+j*5+i*j) % 11 < 2
            w.panel(s, 22.75, .36, 4.2, ROOM if lit else PANE, .05)
        if m.detail:
            s = .3
            while s < n:
                if all(abs(s-t) > .3 for t in marks):
                    w.panel(s, 22.65, .1, 4.4, RIB, .035)
                s += .42


def service(m):
    for ring in (EAST, WEST, CORE):
        parapet(m, ring, 0, ROOF+1.5, .35, CONCRETE, GRAVEL, .4)
        if m.detail:
            courses(m, ring, 1.5, ROOF+1.2, 1.5)
    m.prism(LINK, 0, ROOF-.55, CONCRETE, cap=GRAVEL)


def tower(m):
    """A splayed, folded shaft under a periscope hood facing the street."""
    foot = [(-5.1, -7), (-5.1, -9.5), (-2.9, -11.9), (0, -10.9), (2.9, -11.9), (5.1, -9.5), (5.1, -7)]
    neck = [(-3.4, -5.8), (-3.4, -9.1), (-1.9, -10.9), (0, -10.0), (1.9, -10.9), (3.4, -9.1), (3.4, -5.8)]
    bend, hood = 19.0, 31.2

    def ring(z):
        t = min(z/bend, 1)
        return [(a+(c-a)*t, b+(d-b)*t) for (a, b), (c, d) in zip(foot, neck)]

    skin(m, foot, 0, neck, bend, CONCRETE)
    m.sides(neck, bend, neck, 34.2, CONCRETE)
    m.cap(neck, 34.2, SHADOW)
    if m.detail:
        z = 1.2
        while z < 33:
            low, high = ring(z), ring(z+.09)
            for a, b, c, d in zip(low[1:-2], low[2:-1], high[1:-2], high[2:-1]):
                m.quad(*[(x*1.015, y-.08, h) for (x, y), h in ((a, z), (b, z), (d, z+.09), (c, z+.09))], COURSE)
            for k, (p, q) in enumerate(((0, 1), (5, 6))):
                x = -.03 if k == 0 else .03
                m.quad(*[(u+x, v, h) for (u, v), h in
                         ((low[p], z), (low[q], z), (high[q], z+.09), (high[p], z+.09))], COURSE)
            z += 1.2

    # Hood. The street face folds inward to a tall dark intake.
    front = TOP-.7
    fold = TOP-.7*.9/2.5  # intake head, on the plane of the sloping roof
    for s in (-1, 1):
        def face(*pts, tint=CONCRETE):
            pts = [(s*x, y, z) for x, y, z in pts]
            m.quad(*(pts if s > 0 else reversed(pts)), tint)
        face((3.6, -9.6, hood), (3.6, -5.9, hood), (3.6, -5.9, TOP), (3.6, -9.6, TOP))
        face((2.9, -12.1, 33.4), (3.6, -9.6, hood), (3.6, -9.6, TOP), (2.9, -12.1, front))
        face((.75, -10.5, 34.9), (2.9, -12.1, 33.4), (2.9, -12.1, front), (.75, -10.5, fold), tint=SOFFIT)
        face((2.9, -12.1, 33.4), (.75, -10.5, 34.9), (.75, -9, 34.2), (3.4, -9.1, hood), tint=SOFFIT)
        face((2.9, -12.1, 33.4), (3.4, -9.1, hood), (3.4, -9.1, hood), (3.6, -9.6, hood), tint=SOFFIT)
        face((3.4, -9.6, hood), (3.4, -5.9, hood), (3.6, -5.9, hood), (3.6, -9.6, hood), tint=SOFFIT)
        face((.75, -10.5, 34.2), (.75, -10.5, fold), (.75, -9.4, fold), (.75, -9.4, 34.2), tint=SHADOW)
        face((3.6, -5.9, hood), (2.5, -4.6, hood), (2.5, -4.6, TOP), (3.6, -5.9, TOP))
        face((0, -9.6, TOP), (.75, -10.5, fold), (2.9, -12.1, front), (3.6, -9.6, TOP), tint=PALE)
        if m.detail:
            z = 34.8
            while z < 40:
                face((3.63, -9.6, z), (3.63, -5.9, z), (3.63, -5.9, z+.09), (3.63, -9.6, z+.09), tint=COURSE)
                face((2.93, -12.1, z), (3.63, -9.6, z), (3.63, -9.6, z+.09), (2.93, -12.1, z+.09), tint=COURSE)
                z += 1.2
    m.quad((-.75, -9.4, 34.2), (.75, -9.4, 34.2), (.75, -9.4, fold), (-.75, -9.4, fold), glass("1f2528"))
    m.tri((0, -9.6, TOP), (-.75, -10.5, fold), (.75, -10.5, fold), PALE)
    m.quad((2.5, -4.6, hood), (-2.5, -4.6, hood), (-2.5, -4.6, TOP), (2.5, -4.6, TOP), CONCRETE)
    m.cap([(-3.6, -9.6), (3.6, -9.6), (3.6, -5.9), (2.5, -4.6), (-2.5, -4.6), (-3.6, -5.9)], TOP, PALE)
    m.cap(list(reversed([(-3.4, -5.9), (3.4, -5.9), (2.5, -4.6), (-2.5, -4.6)])), hood, SOFFIT)


def roof(m):
    """Two raised clerestory strips meet in a V behind the tower."""
    z = ROOF-.55
    for s in (-1, 1):
        a, b = (s*1.2, -3.2), (s*8.6, 5.6)
        n = hypot(b[0]-a[0], b[1]-a[1])
        ux, uy = (b[0]-a[0])/n, (b[1]-a[1])/n
        ring = [(a[0]+uy*.6, a[1]-ux*.6), (b[0]+uy*.6, b[1]-ux*.6),
                (b[0]-uy*.6, b[1]+ux*.6), (a[0]-uy*.6, a[1]+ux*.6)]
        m.prism(ring, z, z+.85, metal("5d615f"), cap=PANE)
        if m.detail:
            for j in range(12):
                t = n*(j+.5)/12
                x, y = a[0]+ux*t, a[1]+uy*t
                m.quad(*[(x+ux*p+uy*q, y+uy*p-ux*q, z+.9) for p, q in
                         ((-.09, .62), (.09, .62), (.09, -.62), (-.09, -.62))], "a3a49e")
    if m.detail:
        for x, y in ((-13.2, -4.6), (-9.6, -1.2), (-15.4, .8), (9.8, -4.8), (13.6, -1.5), (0, 3.4)):
            m.column(x, y, z, .22, .55, metal("a5a7a2"), 6)


def build(m):
    hall(m)
    service(m)
    tower(m)
    roof(m)
