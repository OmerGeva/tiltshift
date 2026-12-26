"""The Rittenhouse Hotel, a stair-stepped tower on the west side of the square.

Local axes follow the street grid. +X faces the square, +Y faces Walnut Street.
The long facades climb a 2.533 m grid, so each room gets a corner window.
"""
from math import cos, hypot, sin, tau
from art import (ashlar, circle, edges, glass, leaf, metal, pavers,
                 rectangle, warm, water)

G = 2.533
# Outline of the whole joined building: the tower stands inside its base.
BASE = [(-51, -22.5), (-23.9, -22.5), (-23.9, -36.2), (-5, -36.2), (-5, -24.4),
        (-4.5, -24.4), (26.7, 6.8), (26.7, 24.4), (-3.1, 24.4), (-18.1, 8.8),
        (-21, 8.8), (-21, 17.5), (-51, 17.5)]
COURT = [(-4.8, -33), (26.9, -33), (26.9, 6.6), (26.4, 6.4), (-4.8, -24.8)]

PLACE = dict(name="The Rittenhouse Hotel", at=[-75.17326397, 39.9498991], angle=-9.6,
             group="attraction", view=[0, -2, 50, 17.95, 58, -76], detail=95,
             replace=[BASE],
             lot=dict(ground=[(-51.6, -23.1), (-24.5, -23.1), (-24.5, -40.4), (-9.4, -40.4),
                              (-9.4, -36.8), (-4.4, -36.8), (-4.4, -33.4), (27.4, -33.4),
                              (27.4, 25), (-3.4, 25), (-18.4, 18.1), (-51.6, 18.1)],
                      surface="plaza"))

WHITE = ashlar("e3e0d8")
EDGE = ashlar("f1eee5")
SHADE = ashlar("bdbbb4")
GLASS = glass("55697a")
DARK = glass("2d3a45")
BRONZE = metal("514a44")
GRANITE = ashlar("6d5c54")
GRANITE_DARK = ashlar("4e3f3b")
# Plain tints: the map fades paving toward the lot line, so roofs avoid it.
ROOF = "8b8174"
GRAVEL = "a19a8c"
STEEL = metal("a5abad")
ROOMS = [warm("d8a566"), warm("c99a68"), warm("e2bd84")]

# Slab levels above the forecourt.
LOW = [21.1, 23.9, 26.6, 29.4, 32.1, 34.8, 37.6, 40.4, 43.2, 45.9, 48.6, 51.4, 54.2, 57.0]
HIGH = [62.1, 65.1, 68.1, 71.1, 74.0, 76.8, 79.7, 82.6, 85.6]
TOP = [88.7, 91.6, 94.6, 97.6, 100.6]
ROOF_Z = 103.6
PARAPET = 104.25


def stairs():
    """Lower floors. Twelve equal steps on both long sides."""
    p = [(-23.9, -24.4), (-2*G, -24.4)]
    x, y = -2*G, -21.05
    p.append((x, y))
    for i in range(12):
        x += G
        p.append((x, y))
        y += G
        p.append((x, y))
    p[-1] = (x, 7.9)
    p += [(26.7, 7.9), (26.7, 24.3), (4.4, 24.3), (4.4, 20.7)]
    x, y = 1.65, 20.7
    p.append((x, y))
    for i in range(11):
        y -= G
        p.append((x, y))
        x -= G
        p.append((x, y))
    p += [(x, y-G), (-27.3, y-G), (-27.3, -21.4), (-23.9, -21.4)]
    return p


def crown():
    """Upper floors. Straight edges bridge the small steps and leave balconies."""
    e = .22
    x, y = -2*G+e, -21.05-e
    p = [(-23.9-e, -24.4-e), (x, -24.4-e), (x, y)]
    for i in range(3):
        p += [(x+G, y), (x+4*G, y+3*G), (x+4*G, y+4*G)]
        x, y = x+4*G, y+4*G
    # The last bay turns the corner toward the square.
    p[-1] = (27, 9.4)
    p += [(27.5, 13), (27.5, 21.2), (27, 21.2), (27, 24.3+e), (4.4-e, 24.3+e), (4.4-e, 20.7+e)]
    for first, last in ((0, 3), (4, 5), (6, 9), (10, 11)):
        p += [(1.65-e-G*k, 20.7+e-G*k) for k in (first, last)]
        p.append((1.65-e-G*last, 20.7+e-G*(last+1)))
    p += [(-28.2, -12), (-28.2, -19.1), (-27.3-e, -21.4-e), (-23.9-e, -21.4-e)]
    return p


def offset(ring, d):
    """Move every edge outward by d metres, keeping the corners square."""
    out = []
    for a, b, c in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        l1, l2 = hypot(b[0]-a[0], b[1]-a[1]), hypot(c[0]-b[0], c[1]-b[1])
        n1 = ((b[1]-a[1])/l1, (a[0]-b[0])/l1)
        n2 = ((c[1]-b[1])/l2, (b[0]-c[0])/l2)
        k = d/max(.35, 1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((b[0]+(n1[0]+n2[0])*k, b[1]+(n1[1]+n2[1])*k))
    return out


STAIRS, CROWN = stairs(), crown()


def band(m, ring, z, h, out, tint, ledge=True):
    """A white spandrel. The glass closes the back, so only thin ledges are drawn."""
    outer = offset(ring, out)
    m.sides(outer, z, outer, z+h, tint)
    if ledge and m.detail:
        inner = offset(ring, -.02)
        for (a, b), (c, d) in zip(edges(outer), edges(inner)):
            m.quad((*a, z+h), (*b, z+h), (*d, z+h), (*c, z+h), EDGE)
            m.quad((*c, z), (*d, z), (*b, z), (*a, z), SHADE)


def chance(*key):
    """A stable number from 0 to 1 for a floor, side and bay."""
    return sin(sum(k*w for k, w in zip(key, (17.23, 12.9898, 78.233, 37.719))))*43758.5453 % 1


def rooms(m, ring, levels, height, salt, rate):
    """The same occupied rooms at both scales. Most windows stay dark."""
    for f, z in enumerate(levels):
        for i, wall in enumerate(m.walls(ring)):
            n = max(1, round(wall.length/2.6))
            for j in range(n):
                if wall.length > 1.8 and chance(salt, f, i, j) < rate:
                    w = wall.length/n
                    wide = min(w-.5, 1.7)
                    m.wall(wall.a, wall.b).panel(w*(j+.5), z+.86, wide, height,
                                                 ROOMS[(i+f+j) % 3], .05)


def tower(m):
    # Recessed level above the base, then fourteen hotel and residence floors.
    m.prism(offset(STAIRS, -1.9), 15.2, 20.3, DARK, cap=False)
    under = offset(STAIRS, .22)
    soffit(m, under, 20.3, SHADE)
    m.prism(STAIRS, 20.3, 58.3, GLASS, cap=SHADE)
    # An open service floor breaks the pattern halfway up.
    m.prism(offset(STAIRS, -1.7), 58.3, 61.3, DARK, cap=False)
    soffit(m, under, 61.3, SHADE)
    m.prism(STAIRS, 61.3, ROOF_Z-.4, GLASS, cap=False)

    for z in LOW:
        band(m, STAIRS, z-.32 if z > 22 else 20.3, .98 if z > 22 else 1.4, .22, WHITE)
    band(m, STAIRS, 57.9, 1.15, .24, WHITE)
    for z in HIGH:
        band(m, STAIRS, z-.32 if z > 63 else 61.3, .98 if z > 63 else 1.4, .22, WHITE)

    for z in TOP:
        m.prism(CROWN, z-.35, z+.62, WHITE, cap=EDGE)
        if m.detail:
            soffit(m, CROWN, z-.35, SHADE)
            rail = offset(CROWN, -.12)
            for a, b in edges(rail):
                if hypot(b[0]-a[0], b[1]-a[1]) > 4:
                    m.wire((*a, z+1.05), (*b, z+1.05), .035, STEEL)
    m.prism(CROWN, ROOF_Z-.4, PARAPET, WHITE, cap=False)
    soffit(m, CROWN, ROOF_Z-.4, SHADE)
    inner = offset(CROWN, -.42)
    m.cap(inner, ROOF_Z+.05, ROOF)
    for (a, b), (c, d) in zip(edges(CROWN), edges(inner)):
        m.quad((*a, PARAPET), (*b, PARAPET), (*d, PARAPET), (*c, PARAPET), EDGE)
        if m.detail:
            m.quad((*d, ROOF_Z), (*c, ROOF_Z), (*c, PARAPET), (*d, PARAPET), SHADE)

    # Window frames run behind the white bands.
    if m.detail:
        for z0, z1 in ((20.3, 58.3), (61.3, ROOF_Z-.4)):
            for wall in m.walls(STAIRS):
                n = max(1, round(wall.length/2.53))
                for j in range(n):
                    w = wall.length/n
                    if wall.length > 1.8:
                        wall.panel(w*(j+.5), z0, .1, z1-z0, BRONZE, .035)
                    if j:
                        wall.panel(w*j, z0, .3, z1-z0, SHADE, .06)
                wall.panel(.1, z0, .2, z1-z0, BRONZE, .04)
                wall.panel(wall.length-.1, z0, .2, z1-z0, BRONZE, .04)
    rooms(m, STAIRS, LOW, 1.5, 3, .085)
    rooms(m, STAIRS, HIGH+TOP, 1.6, 8, .08)

    # White columns in the two recessed levels.
    ring = offset(STAIRS, -.55)
    for k, (x, y) in enumerate(ring):
        # Outer corners only.
        a, c = ring[k-1], ring[(k+1) % len(ring)]
        convex = (x-a[0])*(c[1]-y)-(y-a[1])*(c[0]-x) > 0
        if convex and (m.detail or k % 4 == 1):
            for z, h in ((15.2, 5.1), (59, 2.3)):
                m.column(x, y, z, .42, h, WHITE, 8 if m.detail else 4, cap=False)


def soffit(m, ring, z, tint):
    """A ceiling, facing down."""
    start = len(m.faces)
    m.cap(ring, z, tint)
    m.faces[start:] = [(a, c, b, t) for a, b, c, t in m.faces[start:]]


def penthouse(m):
    house = [(-20.1, -13.2), (-14.8, -19.6), (-12.9, -19.6), (5.1, -1.6), (5.1, .4), (.1, 5.2), (-1.9, 5.2),
             (-20.1, -11.9)]
    m.prism(house, ROOF_Z, 109.35, WHITE, cap=GRAVEL)
    # A cooling yard open to the sky sits between two flat roofs.
    if m.detail:
        ring = offset(house, .07)
        m.sides(ring, 108.55, ring, 109.55, EDGE)
        inside = offset(house, -.3)
        for (a, b), (c, d) in zip(edges(ring), edges(inside)):
            m.quad((*a, 109.55), (*b, 109.55), (*d, 109.55), (*c, 109.55), EDGE)
    a = tau/8
    m.box(-6.6, -6.6, 109.37, 8.2, 9.8, .07, DARK, a, bottom=False)
    for t in (-2.2, 2.2):
        x, y = -7.2-t*sin(a), -6.0+t*cos(a)
        m.column(x, y, 109.44, 1.75, .5, STEEL, 16 if m.detail else 6, cap=BRONZE)
        if m.detail:
            m.column(x, y, 109.94, .42, .12, STEEL, 8)
            for i in range(4):
                q = i*tau/4+.3
                m.box(x+.86*cos(q), y+.86*sin(q), 109.95, 1.5, .22, .05, STEEL, q, bottom=False)
    for x, y, w, d, h in ((9.7, .8, 4.8, 1.9, 1.55), (12.3, 16.4, 2, 1.8, 1.3), (13.6, 10.2, 2, 1.8, 1.3),
                          (21.1, 14.4, 1.9, 1, .9), (4.6, 15.6, 1.4, 1.6, 1), (-22.9, -13.8, 2.1, 1.1, .8)):
        m.box(x, y, ROOF_Z+.05, w, d, h, STEEL, a if w > 4 else 0, bottom=False)
    if m.detail:
        for x, y in ((-15.4, -4.7), (-17.4, -7.5), (-5.1, -15.4), (.6, -10.2), (3.4, -6.1), (16.8, 20.1),
                     (8.9, 12.8), (-11, -21.7), (-21.4, -19.6)):
            m.box(x, y, ROOF_Z+.05, .95, .95, .42, EDGE, bottom=False)


def base(m):
    def solid(ring, z, top, tint, cap=False):
        m.prism(ring, z, top, tint, cap=cap)

    # Ground floor: west block, set-back lobby and the drive below the south wing.
    solid([(-47, -22.5), (-23.9, -22.5), (-23.9, -24.2), (-5, -24.2), (-5, -23.4), (-10.6, -20.3), (17.6, 7.9),
           (26.7, 7.9), (26.7, 24.4), (-3.1, 24.4), (-18.1, 8.8), (-25, 8.8), (-25, 17.5), (-47, 17.5)],
          0, 4.6, GRANITE)
    solid(rectangle(-14.45, -32.7, 18.9, 7), 0, 4.6, SHADE)
    upper = [(-47, -22.5), (-23.9, -22.5), (-23.9, -36.2), (-5, -36.2), (-5, -24.4), (-4.5, -24.4),
             (26.7, 6.8), (26.7, 24.4), (-3.1, 24.4), (-18.1, 8.8), (-25, 8.8), (-25, 17.5), (-47, 17.5)]
    solid(upper, 4.6, 15.2, WHITE, GRAVEL)
    soffit(m, upper, 4.6, SHADE)
    m.box(-49, -2.5, 0, 4, 40, 11.3, WHITE, top=GRAVEL, bottom=False)
    m.box(-23, 13.15, 0, 4, 8.7, 8.4, SHADE, top=GRAVEL, bottom=False)
    m.box(-17, -37.95, 0, 13.8, 3.5, 12.7, SHADE, top=GRAVEL, bottom=False)

    # Tall public rooms along the diagonal, facing the forecourt.
    front = m.wall((-4.5, -24.4), (26.7, 6.8))
    s = front.length/2
    front.panel(s, 6.5, front.length-1.3, 4.7, DARK, .06)
    front.panel(s, 12.2, front.length-1.3, 2, DARK, .06)
    for i in range(16):
        t = 1.7+i*(front.length-3.4)/15
        if i in (1, 4, 5, 9, 10, 14):
            front.panel(t+1.32, 6.75, 2.25, 2.1, ROOMS[i % 3], .1)
        if m.detail:
            front.panel(t, 6.5, .13, 4.7, STEEL, .14)
            if i % 2:
                front.panel(t, 12.2, .8, 2, WHITE, .16)
    if m.detail:
        front.panel(s, 8.95, front.length-1.3, .11, STEEL, .15)
        front.box(s, 11.25, front.length, .5, .32, EDGE, .2)
        front.box(s, 14.4, front.length, .5, .8, EDGE, .2)

    # Porte cochere: blank fascia and downlights, granite columns below.
    canopy = [(1.2, -18.7), (6.2, -18.7), (16, -8.9), (16, -3.9)]
    m.prism(canopy, 3.55, 4.85, EDGE, cap=GRAVEL)
    soffit(m, canopy, 3.55, SHADE)
    if m.detail:
        for z in (3.6, 4.67):
            trim = offset(canopy, .07)
            m.sides(trim, z, trim, z+.12, STEEL)
    for i in range(8):
        d = -1.2+i*3.55
        x, y = d-2.4, d-20.9
        m.column(x, y, 0, .52, 4.6, GRANITE_DARK, 8 if m.detail else 4, cap=False)
    lobby = m.wall((-10.6, -20.3), (17.6, 7.9))
    for i in range(6):
        t = 9+i*4.6
        lobby.panel(t, .15, 2.1, 2.75, ROOMS[0] if i in (1, 3, 4) else DARK, .07)
        if m.detail:
            lobby.panel(t, .15, .1, 2.75, metal("b79a64"), .12)
            lobby.panel(t, 2.92, 2.3, .16, metal("b79a64"), .12)
    for d in (1.5, 8, 14.5):
        m.light(d+1.5, d-18, 3.2, 5.2, "ffc27a")

    # South wing: glazed end with a sloping pane, and the mouth of the drive.
    end = m.wall((-5, -36.2), (-5, -24.4))
    end.panel(6.2, 6.2, 8.6, 3.1, DARK, .06)
    end.panel(6.2, 11.7, 8.6, 2.3, DARK, .06)
    end.panel(4.4, 6.5, 1.9, 1.7, ROOMS[1], .1)
    if m.detail:
        m.quad(end.pt(1.9, 9.3, .75), end.pt(10.5, 9.3, .75), end.pt(10.5, 10.9, .07), end.pt(1.9, 10.9, .07), GLASS)
        for i in range(5):
            end.panel(1.9+i*2.15, 6.2, .12, 3.1, STEEL, .13)
        for t in (3.6, 8.8):
            end.panel(t, 11.7, .7, 2.3, WHITE, .14)

    # Windows on the low block and the plain north side.
    outer = [((-51, 17.5), (-51, -22.5), 11), ((-47, -22.5), (-23.9, -22.5), 6), ((-25, 17.5), (-47, 17.5), 6),
             ((26.7, 7.9), (26.7, 24.4), 6), ((26.7, 24.4), (-3.1, 24.4), 8), ((-3.1, 24.4), (-18.1, 8.8), 6),
             ((-23.9, -36.2), (-5, -36.2), 0)]
    for q, (a, b, n) in enumerate(outer):
        wall = m.wall(a, b)
        for f, z in enumerate((1, 6.1, 10.9)):
            if q == 0 and f == 2 or not n:
                continue
            for i in range(n):
                w = wall.length/n
                on = (q*7+f*5+i*3) % 8 == 0
                if on or m.detail:
                    wall.panel(w*(i+.5), z, w*.62, 2.5, ROOMS[(i+q) % 3] if on else DARK, .06)

    # Podium roof: two long skylights and equipment near the service corner.
    for x in (-37.3, -31.8):
        m.prism(rectangle(x, -16.6, 4.7, 9.8), 15.2, 15.65, STEEL, cap=DARK)
        if m.detail:
            for i in range(1, 7):
                m.box(x, -21.5+i*1.4, 15.66, 4.7, .1, .07, STEEL, bottom=False)
            m.box(x, -16.6, 15.66, .1, 9.8, .08, STEEL, bottom=False)
    for x, y, w, d, h in ((-43, 11.6, 4, 9.5, 1.7), (-36.6, 8.4, 5.2, 1.6, 1.4), (-42.4, -1.4, 3, 3.3, 1.7),
                          (-37.8, -1.9, 2.4, 2, 1.3), (-43.4, -13.2, 2.4, 3.3, 1.6), (-17.6, -30.4, 3.8, 2.1, 1.5)):
        m.box(x, y, 15.2, w, d, h, STEEL, bottom=False)
        if m.detail and w >= 3:
            m.box(x, y, 15.2+h, w*.7, d*.7, .12, BRONZE, bottom=False)
    if m.detail:
        for a, b in ((upper[0], upper[-1]), (upper[-2], upper[-1]), (upper[0], upper[1]), (upper[2], upper[3])):
            x, y = (a[0]+b[0])/2, (a[1]+b[1])/2
            m.box(x, y, 15.2, abs(a[0]-b[0])+.3, abs(a[1]-b[1])+.3, .45, EDGE, bottom=False)


def forecourt(m):
    m.cap(COURT, .05, pavers("8c6a60"))
    x, y = 13.9, -16.2
    if m.detail:
        for i in range(10):
            a = tau*i/10
            m.box(x+6.3*cos(a), y+6.3*sin(a), .02, 5.2, .42, .06, pavers("c3a796"), a, bottom=False)
        for r in (3.7, 8.9):
            pts = circle(x, y, r, 40)
            for a, b in edges(pts):
                k = (r+.4)/r
                far = [(x+(p[0]-x)*k, y+(p[1]-y)*k) for p in (a, b)]
                m.quad((*a, .085), (*far[0], .085), (*far[1], .085), (*b, .085), pavers("c3a796"))
    n = 28 if m.detail else 10
    # The basin holds water and shrubs. The sculpture there is left out.
    m.column(x, y, .05, 3.25, .4, ashlar("ad8278"), n)
    m.column(x, y, .45, 1.85, .5, ashlar("9d7168"), n, cap=water("6c9aa5"))
    if m.detail:
        for i in range(8):
            a = tau*(i+.5)/8
            px, py = x+2.55*cos(a), y+2.55*sin(a)
            m.column(px, py, .45, .25, .5, EDGE, 7, .34)
            m.ellipsoid(px, py, 1.2, .43, .43, .42, leaf("4c6e42"), 6, 4)
    bed = [(22.6, -21.5), (25.9, -21.5), (25.9, -3.6), (24.2, -5.2), (22.2, -10), (21.8, -16)]
    m.prism(bed, .05, .5, ashlar("ad8278"), cap=leaf("58794a"))
    m.tree(24.2, -8.3, .45, 11.5)
    m.tree(24, -16.6, .45, 12.2)
    if m.detail:
        for i in range(9):
            m.ellipsoid(24.3+.7*sin(i*2.3), -20.4+i*1.75, .85, .75, .85, .55, leaf("4f7044"), 6, 4)
    m.light(x, y, 1.1, 5, "ffcf94")


def build(m):
    base(m)
    tower(m)
    penthouse(m)
    forecourt(m)
