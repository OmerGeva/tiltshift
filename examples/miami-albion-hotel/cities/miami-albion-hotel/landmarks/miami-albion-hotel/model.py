"""The Albion Hotel, James Avenue at Lincoln Road. Lincoln Road is on -Y."""
from math import atan2, cos, hypot, pi, sin, tau
from art import circle, edges, glass, metal, rectangle, warm

PLACE = dict(
    name="Albion Hotel", at=[-80.131111114, 25.791038072], angle=1.6,
    group="attraction", view=[3, -3, 10, 18.95, 60, -38], detail=50,
    replace=[[-30.2, -23.2, 28.7, 22.9]],
    lot=dict(ground=[-30.5, -24.5, 30.3, 23.1], surface="plaza"),
)

WHITE = "f5f2ea"
TRIM = "e6e4dc"
SHADE = "d5d2ca"
ROOF = "9a968e"
PALE_ROOF = "dedbd2"
TERRACE = "bdb5a6"
GLASS = glass("3b7376")
SHOP = glass("36464d")
FRAME = "c3d0d3"
DARK = "4b4c4d"
STEEL = metal("a9adad")

STOREY = 3.23
SILLS = [7.36 + i*STOREY for i in range(4)]       # hotel floors two to five
CORNER = (24.6, -18.05)                            # centre of the rounded corner


def arc(r, n, a=-pi/2, b=0, c=CORNER):
    return [(c[0]+r*cos(a+(b-a)*i/n), c[1]+r*sin(a+(b-a)*i/n)) for i in range(n+1)]


def inset(ring, d):
    """Mitred inset of a counterclockwise ring."""
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        u, v = (p[0]-a[0], p[1]-a[1]), (b[0]-p[0], b[1]-p[1])
        lu, lv = hypot(*u), hypot(*v)
        n, k = (-u[1]/lu, u[0]/lu), (-v[1]/lv, v[0]/lv)
        s = d/(1+n[0]*k[0]+n[1]*k[1])
        out.append((p[0]+(n[0]+k[0])*s, p[1]+(n[1]+k[1])*s))
    return out


def box(m, w, s, e, n, z, top, tint, cap=None, bottom=False):
    m.box((w+e)/2, (s+n)/2, z, e-w, n-s, top-z, tint, top=cap, bottom=bottom)


def underside(m, ring, z, tint, holes=()):
    start = len(m.faces)
    m.cap(ring, z, tint, holes)
    m.faces[start:] = [(a, c, b, t) for a, b, c, t in m.faces[start:]]


def flat_roof(m, ring, z, top, wall, roof, lip=.32):
    """Walls with a parapet standing above a recessed roof."""
    inner = inset(ring, lip)
    m.prism(ring, z, top, wall, cap=False)
    m.cap(ring, top, wall, [inner])
    m.sides(inner[::-1], top-.2, inner[::-1], top, wall)
    m.cap(inner, top-.2, roof)


def occupied(*key):
    n = 17
    for k in key:
        n = (n*31 + int(k)*47 + 11) % 1009
    return n % 13 < 3


def window(m, face, s, z, w, h, lights, *key, out=.05):
    """One room. A single light burns in an occupied one."""
    face.panel(s, z, w, h, GLASS, out)
    pane = w/lights
    if occupied(*key):
        i = sum(map(int, key)) % lights
        face.panel(s-w/2+pane*(i+.5), z+.06, pane-.12, h-.12, warm("d9b98a"), out+.03)
    if m.detail:
        for i in range(lights+1):
            face.panel(s-w/2+pane*i, z, .09, h, FRAME, out+.06)
        face.panel(s, z+h*.5, w, .055, FRAME, out+.05)


def porthole(m, face, s, z, r=.43):
    n = 12 if m.detail else 6
    for radius, tint, out in ((r+.13, SHADE, .04), (r, GLASS, .07)):
        ring = [face.pt(s+radius*cos(tau*i/n), z+radius*sin(tau*i/n), out) for i in range(n)]
        for i in range(1, n-1):
            m.tri(ring[0], ring[i], ring[i+1], tint)


# Hotel block -------------------------------------------------------------

def hotel(m):
    body = [(11.4, -22.1), *arc(4.05, 8), (28.65, 22.65), (10.8, 22.65), (10.8, 10.2),
            (11.4, 10.2), (11.4, 6.9), (17, 6.9), (17, -12.1), (11.4, -12.1)]
    m.prism(body, 0, 20.3, WHITE, TERRACE)
    # Setback terrace over the courtyard side, then the attached stair.
    box(m, 11.4, -12.1, 17, 6.9, 0, 20, WHITE, TERRACE)
    box(m, 11.4, -12.1, 11.66, 6.9, 20, 20.75, WHITE)
    box(m, 11.66, -.7, 17, -.45, 20, 20.75, WHITE)
    box(m, 9.15, -17.9, 11.4, -12.1, 0, 22.7, WHITE)

    east = m.wall((28.65, -14), (28.65, 22.65))
    for f, z in enumerate([4.13, *SILLS]):
        eyebrow(m, z+1.82, f)
        for i, dv in enumerate((-12, -8.2, -4.4, 0, 4.4, 8.2, 12)):
            if f == 0 and dv in (0, -4.4):
                continue                             # tall lobby portal
            window(m, east, 14.45+dv, z, 3.1 if dv == 0 else 1.7, 1.45, 4 if dv == 0 else 2, 1, f, i)
        window(m, east, 33.6, z, 1.7, 1.45, 2, 2, f, 3)
        porthole(m, east, 29.5, z+.75)
        if f:
            porthole(m, m.wall((28.65, -18), (28.65, -10)), 3.4, z+.75)
    portal(m, east)

    # A ribbon of panes follows the round corner.
    curve = arc(4.05, 8)
    for f, z in enumerate(SILLS):
        for i, (a, b) in enumerate(zip(curve, curve[1:])):
            face = m.wall(a, b)
            face.panel(face.length/2, z, face.length+.02, 1.6, GLASS, .05)
            if occupied(3, f, i//2):
                face.panel(face.length/2, z+.06, face.length-.12, 1.48, warm("d9b98a"), .08)
            if m.detail:
                face.panel(.05, z, .1, 1.6, FRAME, .11)
                face.panel(face.length/2, z+.75, face.length, .06, FRAME, .1)

    south = m.wall((11.4, -22.1), (24.6, -22.1))
    for f, z in enumerate(SILLS):
        window(m, south, 10.65, z, 1.7, 1.5, 2, 4, f, 1)

    # Shallow projecting bay on Lincoln Road. Its glass turns the corner.
    box(m, 11.4, -23.4, 20.4, -22.1, 3.9, 18.85, WHITE, bottom=True)
    bay, side = m.wall((11.4, -23.4), (20.4, -23.4)), m.wall((20.4, -23.4), (20.4, -22.1))
    for f, z in enumerate(SILLS):
        for i in range(3):
            window(m, bay, 1.75+i*2.82, z, 2.76, 1.5, 3, 5, f, i)
        window(m, side, .62, z, 1.05, 1.5, 1, 5, f, 7)

    north = m.wall((28.65, 22.65), (10.8, 22.65))
    west = m.wall((10.8, 22.65), (10.8, 10.2))
    court = m.wall((11.4, 10.2), (11.4, -12.1))
    for f, z in enumerate([4.13, *SILLS, 20.55]):
        for i, s in enumerate((2.2, 6.4, 11.4, 15.6)):
            window(m, north, s, z, 1.7, 1.45, 2, 6, f, i)
        for i, s in enumerate((1.6, 10.2)):
            window(m, west, s, z, 1.7, 1.45, 2, 7, f, i)
        porthole(m, west, 5.8, z+.75)
        if f < 5:
            for i in range(6):
                window(m, court, 2+i*3.65, z, 2.2, 1.45, 2, 8, f, i)
            if f:
                box(m, 10.95, -12.05, 11.4, 10.1, z+1.5, z+1.75, WHITE, bottom=True)


def eyebrow(m, top, f):
    """Deep sunshade with a dropped cheek at each end."""
    box(m, 28.6, -12.7, 29.6, 13.6, top-.46, top, WHITE, bottom=True)
    for v in (-12.7, 13.38):
        box(m, 28.6, v, 29.6, v+.22, top-1.75, top-.46, WHITE, bottom=True)


def portal(m, east):
    east.panel(12.25, .05, 5.2, 5.2, DARK, .05)
    for i in range(4):
        east.panel(10.4+i*1.25, .2, 1.12, 2.5, warm("c9a778") if i == 2 else SHOP, .09)
    for s in (9.35, 15.15):
        east.box(s, .1, .42, .7, 5.1, WHITE, .34)
        if m.detail:                                # plain banners
            east.panel(s, 1.75, .62, 3.1, "3568a8", .74)
            for j in range(9):
                east.panel(s+(.55 if s < 12 else -.55), .5+j*.5, .55, .2, WHITE, .1)
    for s in (2.8, 5.4, 19.5, 23, 33.6):
        east.panel(s, 1.15, 1.5, 1.25, GLASS, .05)
    if m.detail:
        for a, b in ((-12.4, -5.6), (3.2, 12.8)):
            box(m, 28.95, a, 29.9, b, .02, 1.15, "5d7a4a")
    m.light(30.2, -1.7, 2.6, 6.5, "ffc98d")


def storefront(m):
    canopy = [(0, -25.1), *arc(5.75, 6, c=(24.6, -19.35)), (30.35, -14), (28.6, -14),
              *arc(4.05, 6)[::-1], (0, -22.1)]
    m.prism(canopy, 2.74, 2.98, "777977", SHADE, bottom=True)
    lincoln = m.wall((-30.2, -23.15), (11.4, -23.15))
    for i in range(12):
        shop(m, lincoln, 1.9+i*3.43, 3.05, i)
    south = m.wall((11.4, -22.1), (24.6, -22.1))
    for i in range(4):
        shop(m, south, 1.7+i*3.3, 3.1, i+13)
    for i, (a, b) in enumerate(zip(arc(4.05, 4), arc(4.05, 4)[1:])):
        face = m.wall(a, b)
        shop(m, face, face.length/2, face.length-.12, i+20)
    m.light(27.8, -21.8, 2.3, 7, "ffd39f")
    m.light(6, -24.2, 2.3, 7, "ffd39f")


def shop(m, face, s, w, i):
    face.panel(s, .35, w, 2.3, SHOP, .05)
    if i % 4 == 1:
        face.panel(s, .5, w*.42, 1.9, warm("d6b184"), .08)
    if m.detail:
        for t in (-.5, 0, .5):
            face.panel(s+t*w, .35, .08, 2.3, TRIM, .11)
        face.panel(s, 2.05, w, .07, TRIM, .1)


# Penthouse, roof slab and the two sculptural signs -------------------------

PATIOS = [(24.2, -15.9, -12.9), (26.6, -7.6, -3.8), (26.6, 5.5, 9.2), (24, 14.4, 17.6)]


def penthouse(m):
    wall = [(14, -21.5), *arc(3.5, 8)]
    for u, a, b in PATIOS:
        wall += [(28.1, a), (u, a), (u, b), (28.1, b)]
    wall += [(28.1, 22.6), (10.8, 22.6), (10.8, 10.2), (11.4, 10.2), (11.4, 6.9), (17, 6.9), (17, -3),
             (15.8, -3), (15.8, -7.3), (17, -7.3), (17, -12.1), (11.4, -12.1), (11.4, -17.9), (14, -17.9)]
    m.prism(wall, 20.3, 22.7, WHITE, cap=False)

    slab = [(11, -22.5), *arc(4.45, 8), (29.05, -16.4), (29.5, -16.4), (29.5, 23.2), (10.6, 23.2), (10.6, 10.2),
            (11.1, 10.2), (11.1, 6.7), (16.9, 6.7), (16.9, -2.9), (15.7, -2.9), (15.7, -7.4), (16.9, -7.4),
            (16.9, -12.1), (9.1, -12.1), (9.1, -17.9), (11, -17.9)]
    holes = [rectangle((u+28)/2, (a+b)/2, 28-u, b-a) for u, a, b in PATIOS]
    # Round openings in the outer strip shade the four roof patios.
    discs = [circle(28.76, a+(b-a)*(i+.5)/5, .24, 8) for _, a, b in PATIOS for i in range(5)] if m.detail else []
    m.sides(slab, 22.7, slab, 23.1, WHITE)
    m.cap(slab, 23.1, WHITE, holes+discs)
    underside(m, slab, 22.7, TRIM, holes+discs)
    for hole in holes+discs:
        m.sides(hole[::-1], 22.7, hole[::-1], 23.1, WHITE)
    deck = [(11.4, -22.1), (24.6, -22.1), *arc(4.05, 8)[1:], (28.2, -17.6), (28.2, 22.8), (11, 22.8), (11, 10.2),
            (11.5, 10.2), (11.5, 7.1), (17.3, 7.1), (17.3, -3.2), (16.1, -3.2), (16.1, -7.1), (17.3, -7.1),
            (17.3, -12.5), (9.5, -12.5), (9.5, -17.5), (11.4, -17.5)]
    deck = [p for i, p in enumerate(deck) if not (p[0] > 28.2)]
    m.cap(deck, 23.14, ROOF, [rectangle((u+27.98)/2-.13, (a+b)/2, 28.28-u, b-a+.5) for u, a, b in PATIOS])

    east = m.wall((28.1, -20), (28.1, 22.6))
    for i, (a, b) in enumerate(((-12.6, -7.9), (-3.5, 5.2), (9.5, 14.1), (17.9, 22.2))):
        n = round((b-a)/2.2)
        for j in range(n):
            w = (b-a)/n
            window(m, east, 20+a+w*(j+.5), 20.55, w-.12, 1.95, 2, 9, i, j)
    south = m.wall((14, -21.5), (24.6, -21.5))
    for i in range(4):
        window(m, south, 1.45+i*2.6, 20.55, 2.4, 1.95, 2, 10, i, 2)
    curve = arc(3.5, 8)
    for i, (a, b) in enumerate(zip(curve, curve[1:])):
        face = m.wall(a, b)
        face.panel(face.length/2, 20.55, face.length+.01, 1.95, GLASS, .05)
        if occupied(11, i//2, 1):
            face.panel(face.length/2, 20.62, face.length-.1, 1.8, warm("d9b98a"), .08)
        if m.detail:
            face.panel(.04, 20.55, .09, 1.95, FRAME, .1)
    if m.detail:
        for u in (11.8, 13, 14.2, 15.4):
            m.beam((u, -22.15, 20.3), (u, -22.15, 22.7), .05, STEEL)
        for _, a, b in PATIOS:
            for t in (.25, .5, .75):
                m.beam((28.45, a+(b-a)*t, 20.3), (28.45, a+(b-a)*t, 22.7), .05, STEEL, 4)
            m.wire((28.45, a, 21.2), (28.45, b, 21.2), .025, STEEL)
        terrace = m.wall((17, 6.9), (17, -12.1))
        for i, s in enumerate((2.4, 5.4, 8.1, 16.5)):
            window(m, terrace, s, 20.2, 2, 2.1, 2, 12, i, 0)


# Outer and inner ends of six upright fins over the rounded corner.
FINS = [((23.4, -22.55), (23.4, -20.7)), ((25.05, -22.6), (25.05, -20.6)), ((27, -21.85), (26.35, -20.35)),
        ((28.65, -20.5), (27.25, -19.45)), ((29.15, -18.1), (27.4, -18.0)), ((29.15, -16.65), (27.4, -16.65))]


def corner_sign(m):
    box(m, 25.6, -17.9, 27.6, -16.8, 23.1, 25.7, WHITE)
    for a, b in FINS:
        x, y = (a[0]+b[0])/2, (a[1]+b[1])/2
        dx, dy = b[0]-a[0], b[1]-a[1]
        n = hypot(dx, dy)
        turn = atan2(dy, dx)
        m.box(x, y, 23.1, n, .36, 4.9, WHITE, turn)
        # Its foot laps down over the eyebrow to the wall below.
        m.box(a[0]+dx/n*.25, a[1]+dy/n*.25, 19.5, .5, .34, 3.6, WHITE, turn)
    # Open bracket rails, with no letters.
    for z in (26.1, 26.75, 27.4):
        for (a, _), (b, _) in zip(FINS, FINS[1:]):
            m.wire((*a, z), (*b, z), .045, STEEL)
    m.light(26.2, -19.6, 24.2, 5.5, "ffe1b5")


def crown(m):
    """Lift housing with a ribbed drum and its ring of pointed vanes."""
    box(m, 17.7, 18, 22.1, 22.7, 23.1, 26.5, WHITE, ROOF)
    box(m, 21.8, 14.6, 22.1, 18, 23.1, 26.5, WHITE)
    box(m, 10.7, 14.2, 17.7, 17.9, 23.1, 25.6, WHITE, ROOF)
    box(m, 10.7, 17.6, 12.1, 17.9, 25.6, 26.5, WHITE)
    box(m, 18, 9.7, 22.1, 14.6, 23.1, 27.6, WHITE)
    x, y = 20, 12.2
    m.column(x, y, 27.6, 1.72, 4.55, WHITE, 20 if m.detail else 10, cap=SHADE)
    for i in range(10):
        a = tau*(i+.5)/10
        c, s = cos(a), sin(a)
        m.box(x+1.93*c, y+1.93*s, 27.6, .74, .2, 4.55, WHITE, a, bottom=False)
        # Vane rises from the drum to a point at its outer edge.
        p = [(x+r*c, y+r*s) for r in (1.2, 2.3)]
        for q in (.1, -.1):
            v = [(px-q*s, py+q*c, z) for (px, py), z in zip(p, (32.15, 32.15))]
            tip = (p[1][0]-q*s, p[1][1]+q*c, 32.8)
            m.tri(*((v[1], v[0], tip) if q > 0 else (v[0], v[1], tip)), WHITE)
        if m.detail:
            b = tau*i/10
            face = m.wall((x+1.74*cos(b-.1), y+1.74*sin(b-.1)), (x+1.74*cos(b+.1), y+1.74*sin(b+.1)))
            face.panel(face.length/2, 28.6, .3, 2.7, DARK, .03)
    for z in (29.7, 31.6):
        m.wire((16.7, 14.8, z), (22.9, 14.8, z), .05, STEEL)
    for u in (16.7, 18.7, 21, 22.9):
        m.wire((u, 14.8, 27.6 if 18 < u < 22 else 29.7), (u, 14.8, 31.6), .05, STEEL)
    box(m, 18, -2.6, 20.5, 1, 23.1, 24.85, WHITE, SHADE)
    m.light(20, 9.2, 28.6, 5, "ffe1b5")
    if m.detail:
        for v in (19.4, 21.2):
            m.column(19.8, v, 26.5, .7, .35, STEEL, 10, cap=DARK)
        for u, v in ((19.6, 4.3), (21.8, -8.5)):
            m.box(u, v, 23.14, 1.2, .9, .8, SHADE, bottom=False)


def mast(m):
    box(m, 10.85, -23.55, 11.45, -21.6, 3, 20.4, WHITE)
    for i in range(3):
        m.column(11.1, -23.62, 18.1+i*.62, .5, .36, WHITE, 12 if m.detail else 6)
    m.beam((11.1, -23.62, 17.6), (11.1, -23.62, 26.2), .085, TRIM, 6, .035)


# Lincoln Road wing, courtyard and mezzanine decks ---------------------------

def wing(m):
    ring = [(-30.2, -23.15), (11.4, -23.15), (11.4, -12.1), (9.9, -12.1), *arc(3.6, 6, 0, pi/2, (6.3, -8.1)),
            (-17.4, -4.5), (-17.4, -2.95), (-29.7, -2.95), (-29.7, -4.5), (-30.2, -4.5)]
    flat_roof(m, ring, 0, 13.2, WHITE, ROOF)
    m.cap([(-29.85, -22.8), (-15.8, -22.8), (-15.8, -4.9), (-29.85, -4.9)], 13.03, PALE_ROOF)
    front = m.wall((-30.2, -23.15), (10.85, -23.15))
    back = m.wall((5.9, -4.5), (-17.4, -4.5))
    for f, z in enumerate((6.95, 10.3)):
        for i in range(10):
            window(m, front, 2.35+i*4.04, z, 3.98, 1.6, 4, 13, f, i)
        for i in range(6):
            window(m, back, 2+i*3.86, z, 3.7, 1.55, 4, 14, f, i)
        for low in (z-.13, z+1.6):
            box(m, -30.2, -23.45, 10.85, -23.15, low, low+.13, WHITE, bottom=True)
        box(m, -17.4, -4.5, 6.3, -4.1, z+1.58, z+1.75, WHITE, bottom=True)
        bend = arc(3.6, 6, 0, pi/2, (6.3, -8.1))
        for a, b in zip(bend, bend[1:]):
            face = m.wall(a, b)
            face.panel(face.length/2, z, face.length+.01, 1.55, GLASS, .05)
            if m.detail:
                face.panel(.05, z, .09, 1.55, FRAME, .1)
    for i in range(10):
        front.panel(2.35+i*4.04, 3.95, 3.3, .5, GLASS, .05)
    for i in range(6):
        back.panel(2+i*3.86, .3, 3.3, 2.7, SHOP, .05)

    # Roof plant: two cooling towers, a hatch and four jogged ducts.
    box(m, -21.9, -14.6, -13.4, -9.6, 14.1, 14.4, STEEL, bottom=True)
    for u in (-20.1, -15.1):
        m.column(u, -12, 14.4, 1.4, 2.5, "b9ad92", 14 if m.detail else 8, cap=DARK)
    box(m, -6.8, -7.9, -3.1, -5.7, 13, 16.55, WHITE, SHADE)
    for i in range(4):
        a, b = (3.4, -11.9-i*1.05), (8.4, -16.3-i*.75)
        mid = (4.9, a[1])
        m.rail([(*a, 14.5), (*mid, 14.5), (*b, 14.5)], .3, "b5714c", 5 if m.detail else 3)
    if m.detail:
        for u in (-21.5, -17.6, -13.8):
            for v in (-14.3, -9.9):
                m.box(u, v, 13, .2, .2, 1.1, STEEL, top=False, bottom=False)
        for u, v in ((-9, -17), (-1.5, -16), (-24, -8), (1.8, -10.6)):
            m.box(u, v, 13, 1.1, .9, .75, SHADE, bottom=False)


def courtyard(m):
    # Low west gallery with its open roof terrace, and rooms at the north end.
    flat_roof(m, [(-29.4, -2.95), (-17.5, -2.95), (-17.5, 18.7), (-29.4, 18.7)], 0, 4.12, WHITE, TERRACE, .3)
    flat_roof(m, [(-29.6, 18.7), (-17.5, 18.7), (-17.5, 22.85), (-29.6, 22.85)], 0, 6.95, WHITE, ROOF, .3)
    gallery = m.wall((-17.5, -2.95), (-17.5, 18.7))
    for i in range(5):
        gallery.panel(2.6+i*4.1, .3, 3.4, 2.7, GLASS, .05)
        if m.detail:
            for t in (-1.7, -.85, 0, .85, 1.7):
                gallery.panel(2.6+i*4.1+t, .3, .09, 2.7, FRAME, .1)
    # The former pool deck still wraps two sides of the open basin.
    deck = [(-16, 7.4), (-11.4, 7.4), (-11.4, 17.3), (10.8, 17.3), (10.8, 22.4), (-16, 22.4)]
    m.prism(deck, 0, 3.1, WHITE, "d8d1c2")
    box(m, -17.5, 22.4, 10.8, 22.85, 0, 4.65, WHITE)
    m.cap([(-17.5, -4.5), (11.4, -4.5), (11.4, 8.6), (-17.5, 8.6)], .06, "c4b59b")
    m.cap([(-11.4, 8.6), (10.8, 8.6), (10.8, 17.3), (-11.4, 17.3)], .06, "aaa296")
    box(m, -11.4, 8.4, 10.8, 8.7, .05, .55, WHITE)
    for i in range(5 if m.detail else 0):
        porthole(m, m.wall((-11.4, 17.3), (10.8, 17.3)), 2.4+i*4.3, 1.75)
        m.wire((-11+i*4.3, 17.4, 4.1), (-11+(i+1)*4.3, 17.4, 4.1), .03, STEEL)
        m.wire((-11+i*4.3, 17.4, 3.1), (-11+i*4.3, 17.4, 4.1), .03, STEEL)
    for u, v, h in ((-12.4, 6.2, 8.2), (-7.4, 6.6, 8.3), (-11, -.6, 8.4), (-5, 0, 7.4),
                    (.2, 6.2, 7.6), (6.3, 6, 10.2), (4.2, -.6, 9.8), (7.6, 1.2, 10.4)):
        m.tree(u, v, .05, h)
    m.light(-3, 2.6, 2.4, 9, "ffcf95")


def build(m):
    hotel(m)
    storefront(m)
    penthouse(m)
    corner_sign(m)
    crown(m)
    mast(m)
    wing(m)
    courtyard(m)
