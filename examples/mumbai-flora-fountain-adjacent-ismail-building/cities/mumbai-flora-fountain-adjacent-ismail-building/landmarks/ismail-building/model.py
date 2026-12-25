"""Ismail Building beside Flora Fountain, Fort, Mumbai. Original simplified geometry.

Local -Y faces Veer Nariman Road and -X faces the fountain. Only the plan comes
from the cited footprint. Heights and ornament are estimates by eye.
"""
from math import cos, pi, sin

from art import ashlar, glass, metal, warm, washed

BODY = [(-11.2, -13.6), (15.2, -13.6), (15.2, 13.6), (-15.2, 13.6), (-15.2, -9.6)]

PLACE = dict(name="Ismail Building", at=[72.8322452, 18.9325638], angle=-11.9,
             group="attraction", view=[0, 0, 11, 19.2, 57, 36], detail=54,
             replace=[BODY],
             lot=dict(ground=[-16.4, -14.8, 16.4, 14.8], surface="plaza"))

BASALT = ashlar("7f8880")
RUSTIC = ashlar("6c756f")
PLAIN = ashlar("99998a")
STONE = washed("e9dfc8")
SHADE = washed("cfc3a8")
ROOF = washed("969287")
PENT = washed("b9b3a2")
IRON = metal("38352f")
WOOD = washed("6a4129")
DARK = glass("35434a")
LAMP = warm("8c7a5e")
PLANT = metal("9ba19f")

# Floor lines, all estimated: ground, three main floors, attic, roof.
F1, F2, F3, ATTIC, TOP, RAIL = 5.4, 9.9, 14.3, 18.9, 23.0, 24.15


def grow(ring, d):
    """Offset a convex counterclockwise ring by d metres."""
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        def normal(q, r):
            x, y = r[0]-q[0], r[1]-q[1]
            k = (x*x+y*y)**.5
            return y/k, -x/k
        n, k = normal(a, p), normal(p, b)
        s = d/(1+n[0]*k[0]+n[1]*k[1])
        out.append((p[0]+(n[0]+k[0])*s, p[1]+(n[1]+k[1])*s))
    return out


def occupied(*key):
    a, b, c = key
    return (a*7+b*11+c*5+a*b*3+b*c) % 13 < 4


def opening(m, w, s, z, width, h, on, arched=False):
    pane = LAMP if on else DARK
    if arched and m.detail:
        w.arch(s, z-.12, width+.5, h+.4, STONE, .07, 6)
        w.arch(s, z, width, h, pane, .13, 6)
    else:
        if m.detail:
            w.panel(s, z-.12, width+.44, h+.34, STONE, .07)
        w.panel(s, z, width, h, pane, .13)
    if m.detail:
        w.panel(s, z, .1, h-.1, WOOD, .17)
        w.panel(s, z+h*.62, width, .1, WOOD, .17)


def balcony(m, w, s, z, width, depth=1.05):
    w.box(s, z-.28, width, depth, .28, STONE, depth/2)
    if m.detail:
        for t in (-width*.36, width*.36):
            w.box(s+t, z-1.0, .3, .7, .72, SHADE, .35)
        w.box(s, z+.93, width, .09, .09, IRON, depth-.06)
        n = max(4, round(width/.42))
        for i in range(n+1):
            t = s-width/2+width*i/n
            m.wire(w.pt(t, z, depth-.06), w.pt(t, z+.95, depth-.06), .03, IRON)
        for t in (-width/2, width/2):
            m.wire(w.pt(s+t, z+.95, .05), w.pt(s+t, z+.95, depth-.06), .045, IRON)
    else:
        w.panel(s, z+.05, width, .8, IRON, depth-.05)


def balustrade(m, w, a, b, z, h, out):
    """Stone rail between two distances along a wall."""
    s, width = (a+b)/2, b-a
    if m.detail:
        w.box(s, z, width, .3, .16, STONE, out)
        w.box(s, z+h-.17, width, .34, .17, STONE, out)
        n = max(2, round(width/.62))
        for i in range(n):
            w.box(a+width*(i+.5)/n, z+.16, .2, .2, h-.33, STONE, out, top=False)
    else:
        w.box(s, z, width, .3, h, STONE, out)


def front(m, w, side, bays, flip):
    """A street front, counted from the chamfered corner outwards."""
    L = w.length
    def at(t):
        return L-t if flip else t
    first, last = 3.15, L-4.85
    step = (last-first)/bays

    # Narrow upright bay beside the corner and the end pavilion.
    for i, (t, width) in enumerate(((1.65, 1.25), (L-2.35, 1.7))):
        s = at(t)
        opening(m, w, s, .95, width+.25, 3.75, i == 0 or side == 1, True)
        for f, (z, h) in enumerate(((F1+.35, 3.15), (F2+.75, 2.25), (F3+.75, 2.4), (ATTIC+.75, 2.35))):
            opening(m, w, s, z, width, h, occupied(side+1, i+6, f), f in (0, 3))
    balcony(m, w, at(L-2.35), F1, 2.9)
    w.box(at(L-4.65), F2, .55, .5, ATTIC-.75-F2, STONE, .2)
    w.box(at(L-.35), F2, .6, .5, ATTIC-.75-F2, STONE, .15)

    for b in range(bays):
        mid = first+step*(b+.5)
        for j, d in enumerate((-step*.215, step*.215)):
            s, k = at(mid+d), b*2+j
            opening(m, w, s, .7, step*.36, 4.15, (b+j+side) % 3 != 1, True)
            for f, (z, h, arched) in enumerate(((F1+.2, 3.25, True), (F2+.75, 2.25, False),
                                               (F3+.75, 2.4, False), (ATTIC+.75, 2.3, False))):
                opening(m, w, s, z, 1.18, h, occupied(side+1, k, f), arched)
        balcony(m, w, at(mid), F1, step*.78)
        balcony(m, w, at(mid), F2, step*.7, .75)
        if m.detail:                       # shallow hoods over the second floor windows
            for d in (-step*.215, step*.215):
                s = at(mid+d)
                w.box(s, F2+3.2, 1.8, .4, .16, STONE, .2)
                m.tri(w.pt(s-.85, F2+3.36, .3), w.pt(s+.85, F2+3.36, .3), w.pt(s, F2+3.82, .3), STONE)

    # Giant half columns carry the main cornice, with paired pilasters above.
    for b in range(bays+1):
        s = at(first+step*b)
        w.box(s, F2-.15, 1.05, 1.0, .75, STONE, .3)
        x, y = w.xy(s, .3)
        m.column(x, y, F2+.6, .4, 6.9, STONE, 10 if m.detail else 5, .34, cap=False)
        w.box(s, 17.4, 1.0, 1.0, .75, STONE, .3)
        w.box(s, ATTIC, .95, .6, TOP-ATTIC-.4, STONE, .22)
        w.box(s, TOP+.3, .95, .75, 1.15, STONE, -.1)
        w.box(s, .9, .7, .5, 4.0, RUSTIC, .1)
        if m.detail:
            for z in (ATTIC+1.1, ATTIC+2.0, ATTIC+2.9):
                w.box(s, z, 1.1, .74, .26, SHADE, .22)
        if b < bays:
            u, v = sorted((at(first+step*b+.5), at(first+step*(b+1)-.5)))
            balustrade(m, w, u, v, ATTIC, .85, .62)
            balustrade(m, w, u, v, TOP+.3, .85, -.1)
    for t0, t1 in ((.25, first-.5), (last+.5, L-.1)):
        u, v = sorted((at(t0), at(t1)))
        balustrade(m, w, u, v, TOP+.3, .85, -.1)


def corner(m, w):
    """Chamfered entrance corner, blank medallion and crest."""
    s = w.length/2
    w.arch(s, .25, 2.85, 4.75, STONE, .1, 10 if m.detail else 4)
    w.arch(s, .4, 1.85, 4.1, LAMP, .2, 10 if m.detail else 4)
    if m.detail:
        w.panel(s, 3.05, 1.85, .2, WOOD, .25)
        for t in (-.86, 0, .86):
            w.panel(s+t, .4, .18, 2.75, WOOD, .25)
        for z in (.4, 1.35, 2.2):
            w.panel(s, z, 1.8, .17, WOOD, .26)
        w.box(s, 0, 2.7, .7, .3, SHADE, .3)
    balcony(m, w, s, F1, 3.1, 1.15)
    opening(m, w, s, F1+.15, 1.95, 3.35, True, True)
    for t in (-1.6, 1.6):                  # scrolled brackets, reduced to stepped blocks
        w.box(s+t, F1+1.0, .5, .5, 1.9, STONE, .22)
        w.box(s+t, F1+2.9, .62, .85, .85, STONE, .38)
    if m.detail:
        m.ellipsoid(*w.pt(s, F1+3.95, .35), .55, .4, .42, STONE, 8, 4, w.angle)
    balcony(m, w, s, F2, 4.3, 1.0)
    opening(m, w, s, F2+.4, 1.85, 2.7, False)
    balcony(m, w, s, F3-.15, 2.5, .8)
    w.arch(s, F3+.1, 3.1, 3.75, STONE, .1, 10 if m.detail else 4)
    w.arch(s, F3+.3, 2.3, 3.05, LAMP, .2, 10 if m.detail else 4)
    if m.detail:
        for t in (-.42, .42):
            w.panel(s+t, F3+.3, .1, 2.6, WOOD, .25)
        w.panel(s, F3+1.95, 2.3, .11, WOOD, .25)

    # Attic aedicule. The disc is left blank.
    for t in (-1.85, 1.85):
        w.box(s+t, ATTIC, .75, .75, TOP-ATTIC, STONE, .3)
    n = 20 if m.detail else 8
    def disc(r, z, out, tint):
        c = w.pt(s, z, out)
        ring = [w.pt(s+r*cos(2*pi*i/n), z+r*sin(2*pi*i/n), out) for i in range(n)]
        for i in range(n):
            m.tri(c, ring[i], ring[(i+1) % n], tint)
    disc(1.34, ATTIC+2.15, .15, SHADE)
    disc(1.02, ATTIC+2.15, .22, STONE)
    # Segmental crest, solid from front to back.
    w.box(s, TOP+.3, 4.4, 1.3, .75, STONE, -.25)
    k = 8 if m.detail else 5
    arc = [(-1.75*cos(pi*i/k), 1.25*sin(pi*i/k)) for i in range(k+1)]
    z = TOP+1.05
    for (a, h), (b, g) in zip(arc, arc[1:]):
        p, q = w.pt(s+a, z+h, .3), w.pt(s+b, z+g, .3)
        r, t = w.pt(s+b, z+g, -.75), w.pt(s+a, z+h, -.75)
        m.quad(p, q, r, t, STONE)
        m.tri(w.pt(s, z, .3), q, p, STONE)
        m.tri(w.pt(s, z, -.75), t, r, STONE)
    m.ellipsoid(*w.pt(s, z+1.6, -.2), .62, .62, .55, STONE, 10 if m.detail else 6, 6 if m.detail else 4)


def rear(m, w, side, bays, floors, margin=1.2):
    for f in range(floors):
        z = (1.3, F1+.9, F2+.8, F3+.8, ATTIC+.8)[f]
        for i in range(bays):
            s = margin+(w.length-2*margin)*(i+.5)/bays
            on = occupied(side+2, i+3, f)
            if m.detail:
                w.panel(s, z-.12, 1.5, 2.3, STONE, .05)
            w.panel(s, z, 1.15, 2.05, LAMP if on else DARK, .1)


def roof(m):
    # Setback rooftop room, stair block and screen, by eye from street photographs.
    m.box(1.2, 4.6, TOP, 20.5, 10.2, 3.0, PENT, top=ROOF, bottom=False)
    m.box(1.2, 4.6, TOP+3.0, 21.1, 10.8, .22, SHADE, top=ROOF)
    m.box(-11.2, 8.9, TOP, 4.3, 5.8, 3.9, BASALT, top=ROOF, bottom=False)
    for y in (6.2, 11.6):
        for x in (-13.1, -9.3):
            m.box(x, y, TOP+3.9, .16, .16, 1.6, PLANT, bottom=False)
        m.box(-11.2, y, TOP+5.4, 4.0, .16, .16, PLANT)
    for x in (-13.1, -9.3):
        m.box(x, 8.9, TOP+5.4, .16, 5.4, .16, PLANT)
    walls = m.walls([(-9.05, -.5), (11.45, -.5), (11.45, 9.7), (-9.05, 9.7)])
    for j, count in ((0, 7), (3, 3)):
        for i in range(count):
            s = walls[j].length*(i+.5)/count
            walls[j].panel(s, TOP+.95, 1.5, 1.35, LAMP if (i*3+j) % 7 == 1 else DARK, .06)
    for x, y, a, b, h in ((-4, 5.6, 2.4, 1.7, 1.3), (0, 6.4, 2.4, 1.7, 1.3), (6.8, 5, 3.1, 2.3, 1.7)):
        m.box(x, y, TOP+3.22, a, b, h, PLANT, bottom=False)
    if m.detail:
        for x, y in ((5, -7), (7.2, -7), (9.4, -7), (-6, -6.5)):
            m.box(x, y, TOP, 1.2, .9, 1.0, PLANT, bottom=False)
            m.column(x, y, TOP+1.0, .34, .1, IRON, 8)


def build(m):
    m.prism(grow(BODY, .22), 0, .7, SHADE)
    m.prism(BODY, .7, F1-.45, RUSTIC, cap=False)
    m.prism(BODY, F1-.45, TOP, BASALT, cap=ROOF)
    # Continuous courses turn the corner. The deep one carries the attic balustrade.
    for z, h, d in ((F1-.45, .4, .28), (F2-.4, .35, .3), (18.15, .4, .5), (18.55, .35, .85), (TOP-.4, .7, .5)):
        ring = grow(BODY, d)
        m.sides(ring, z, ring, z+h, STONE)
        m.cap(ring, z+h, STONE, [BODY[::-1]] if z+h < TOP else [grow(BODY, -.45)[::-1]])
        m.cap(ring[::-1], z, SHADE, [BODY])
    inner = grow(BODY, -.45)
    m.sides(inner[::-1], TOP, inner[::-1], TOP+.3, STONE)

    south, east, north, west, angle = m.walls(BODY)
    front(m, south, 0, 4, False)
    front(m, west, 1, 3, True)
    corner(m, angle)
    rear(m, east, 0, 5, 5)
    rear(m, north, 1, 5, 5)
    for w, a, b in ((east, .1, east.length-.1), (north, .1, north.length-.1)):
        w.box((a+b)/2, TOP+.3, b-a, .3, .85, PLAIN, -.2)

    roof(m)

    for w, t in ((south, 5), (south, 14), (south, 23), (west, 6), (west, 16)):
        m.light(*w.xy(t, 1.3), 2.6, 5.5, "ffcf94")
    m.light(*angle.xy(angle.length/2, 1.4), 2.8, 5.5, "ffcf94")
