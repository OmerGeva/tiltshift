"""One Boston Wharf Road (Seaport Square Block L5). An original rendering.

Three terracotta storeys, a recessed terrace floor and thirteen office floors
whose diagonal fins straighten as they climb. City survey levels and outlines
set the size. Fold positions, floor spacing and roof plant are judged by eye.
"""
from math import hypot
from art import along, edges, glass, metal, warm, window

# Outer survey outline of the generated building, padded by about 30 cm.
SITE = [(-43.5, -27.5), (-42.5, -30.2), (-40.3, -32.6), (-28, -39.1), (-17.3, -42.9),
        (13.6, -48.8), (29.1, -16.4), (37, 26.3), (2.6, 62.9), (-26.4, 11.4), (-43.1, -24.1)]
PLACE = dict(name="One Boston Wharf Road", at=[-71.0463919, 42.3499254], angle=0,
             group="tower", view=[-3, 0, 37, 17.55, 60, -38], detail=62,
             anchor=[-5, 2, 80], replace=[SITE])

# Survey outline of the podium above the street, counterclockwise.
PODIUM = [(-40.1, -32.26), (-27.9, -38.8), (-17.24, -42.51), (9.33, -47.53),
          (31.73, 26.95), (1.08, 59.42), (-26.08, 11.33), (-42.84, -24.17), (-43.2, -27.36)]
# Tower corners at the soffit and the crown: SW, SE, east fold, NE, north, west fold.
# The folds sit lower on the plan at the bottom, so both long faces twist.
LOW = [(-39.3, -29.5), (6, -45.3), (19, -9.5), (28.8, 28.5), (-1, 51.5), (-30.5, -1)]
HIGH = [(-36, -31), (-2, -40.5), (21, 11), (27, 29.5), (-1, 50), (-22.5, 9)]

L2, L3, L4, SOFFIT, OFFICE = 5.9, 11.85, 17.75, 21.1, 22.1
FLOOR, FLOORS, TOP = 3.95, 13, 79.84
LOUVER = OFFICE+FLOOR*FLOORS
DECK, ROOF = 75.42, 79.1

GLASS = glass("5b8ab4")
SHOP = glass("26323c")
PANE = glass("37536d")
FIN = metal("a09379")
SHELF = metal("4b4641")
LOUVRE = metal("45433e")
CLAY = "a3967a"
CLAY_DARK = "756c57"
FRAME = "2f3130"
WHITE = "dcded9"
GREY = "8c9293"
STEEL = metal("b3b9ba")


def at(z):
    t = (z-SOFFIT)/(TOP-SOFFIT)
    return [along(a, b, t) for a, b in zip(LOW, HIGH)]


def chance(*key):
    """A repeatable value from 0 to 1, shared by both detail levels."""
    n = 2166136261
    for k in key:
        n = ((n ^ (k+101))*16777619) & 0xffffffff
        n ^= n >> 13
    return (n*2654435761 & 0xffffffff)/2**32


def inset(ring, d):
    """Move every wall of a convex ring inward."""
    lines = []
    for a, b in edges(ring):
        n = hypot(b[0]-a[0], b[1]-a[1])
        u, v = (b[0]-a[0])/n, (b[1]-a[1])/n
        lines.append((a[0]-v*d, a[1]+u*d, u, v))
    out = []
    for (x, y, u, v), (p, q, s, t) in zip(lines[-1:]+lines[:-1], lines):
        k = ((p-x)*t-(q-y)*s)/(u*t-v*s)
        out.append((x+u*k, y+v*k))
    return out


def band(m, ring, z, top, out, tint, under=True):
    """A projecting course: face, upper shelf and soffit."""
    outer = inset(ring, -out)
    m.sides(outer, z, outer, top, tint)
    for (a, b), (c, d) in zip(edges(ring), edges(outer)):
        m.quad((*c, top), (*d, top), (*b, top), (*a, top), tint)
        if under:
            m.quad((*a, z), (*b, z), (*d, z), (*c, z), tint)


def fins(m, z, top, lean, pitch, depth, width, tint):
    """Slanted blades on the twisting faces. All rise to the viewer's right."""
    lower, upper = at(z), at(top)
    for (a, b), (c, d) in zip(edges(lower), edges(upper)):
        lo, hi = hypot(b[0]-a[0], b[1]-a[1]), hypot(d[0]-c[0], d[1]-c[1])
        ex, ey = (b[0]-a[0])/lo, (b[1]-a[1])/lo
        nx, ny = ey, -ex
        n = max(1, round(lo/pitch))
        for i in range(n):
            u = (i+.12)/n
            v = u+lean/hi
            if v > .995:
                continue
            p, q = along(a, b, u), along(c, d, v)

            def point(base, height, side, out):
                return tuple(round(c, 2) for c in (base[0]+ex*side+nx*out, base[1]+ey*side+ny*out, height))
            h = width/2
            if m.detail:
                # A tapered blade: two faces meeting at the leading edge.
                tip, end = point(p, z, 0, depth), point(q, top, 0, depth)
                m.quad(point(p, z, -h, 0), tip, end, point(q, top, -h, 0), tint)
                m.quad(tip, point(p, z, h, 0), point(q, top, h, 0), end, tint)
            else:
                m.quad(point(p, z, -h, .12), point(p, z, h, .12), point(q, top, h, .12), point(q, top, -h, .12), tint)


def offices(m):
    for k in range(FLOORS):
        z, top = OFFICE+k*FLOOR, OFFICE+(k+1)*FLOOR
        lower, upper = at(z), at(top)
        m.sides(lower, z, upper, top, GLASS)
        # Rooms are paired 1.5 m panes. Occupied ones cluster in short runs.
        for e, ((a, b), (c, d)) in enumerate(zip(edges(lower), edges(upper))):
            length = hypot(b[0]-a[0], b[1]-a[1])
            nx, ny = (b[1]-a[1])/length, -(b[0]-a[0])/length
            n = round(length/3.05)
            for i in range(n):
                if chance(k, e, i//3) > .27 or chance(e, i, k, 7) > .5:
                    continue
                u, v = (i+.05)/n, (i+.95)/n
                f, g = .06, .74

                def spot(s, t):
                    x, y = along(along(a, b, s), along(c, d, s), t)
                    return (x+nx*.06, y+ny*.06, z+FLOOR*t)
                m.quad(spot(u, f), spot(v, f), spot(v, g), spot(u, g),
                       window("78a5cf") if chance(i, k, e) > .4 else warm("78a5cf"))
            if m.detail:
                # The transom that crosses every pane near the ceiling.
                p, q = [(*along(along(a, b, s), along(c, d, s), .78), z+FLOOR*.78) for s in (0, 1)]
                m.quad((p[0]+nx*.05, p[1]+ny*.05, p[2]), (q[0]+nx*.05, q[1]+ny*.05, q[2]),
                       (q[0]+nx*.05, q[1]+ny*.05, q[2]+.09), (p[0]+nx*.05, p[1]+ny*.05, p[2]+.09), "2c4257")
        t = k/(FLOORS-1)
        fins(m, z+.12, top-.12, 2.6-1.75*t, 3.4-.6*t, .42, .34, FIN)
        band(m, lower, z-.17, z+.17, .5, SHELF, m.detail)


def podium(m):
    # Shop windows sit behind the piers, with a deeper cutaway at Congress Street.
    base = inset(PODIUM, 1.1)
    base[0], base[-1], base[-2] = (-33.6, -31.6), (-36.6, -27), (-38.2, -21.5)
    m.prism(base, -.6, L2, SHOP, cap=False)
    upper = inset(PODIUM, .7)
    for ring, z, top in ((PODIUM, L2, L3), (upper, L3, L4)):
        m.prism(inset(ring, .55), z, top, PANE, cap=False)
        if m.detail:
            band(m, inset(ring, .55), top-1.05, top-.3, .2, CLAY_DARK, False)
    for ring, z in ((PODIUM, L2), (PODIUM, L3), (upper, L4)):
        m.cap(ring[::-1], z-.42, CLAY_DARK)
        m.prism(ring, z-.42, z, CLAY, cap="a9a698" if z == L4 else CLAY)

    for level, (ring, z, top) in enumerate(((PODIUM, -.3, L2), (PODIUM, L2, L3), (upper, L3, L4))):
        for e, w in enumerate(m.walls(ring)):
            n = max(1, round(w.length/4.65))
            shift = .5 if level == 1 else .02
            for i in range(n):
                s = w.length*(i+shift)/n
                corner = e in (0, 7, 8)
                if level == 0 and corner and not (e == 0 and i == n-1) and not (e == 7 and i == 0):
                    continue
                if s < .4:
                    s = .4
                if m.detail:
                    w.box(s, z, .75, .8, top-z-.4, CLAY, -.42, False)
                else:
                    w.panel(s, z, .75, top-z-.4, CLAY, -.02)
                mid = s+w.length/n/2
                if m.detail and mid < w.length-.4 and level:
                    w.panel(mid, z+.05, .11, top-z-1.1, FRAME, -.47)
                if mid > w.length-1.6 or w.length < 4:
                    continue
                if level and chance(level, e, i, 3) < .27:
                    w.panel(mid, z+.35, w.length/n-1.15, top-z-1.6, warm("4d5f6c"), -.5)
        if level == 0:
            for e, w in enumerate(m.walls(base)):
                n = max(1, round(w.length/4.65))
                for i in range(n):
                    s, wide = w.length*(i+.5)/n, w.length/n-.9
                    if wide < 2:
                        continue
                    if chance(e, i, 19) < .42:
                        w.panel(s, .5, wide, 3.1, warm("5a5547"), .05)
                    if m.detail:
                        w.panel(s, 3.85, wide+.4, .2, FRAME, .07)
                        w.panel(s, -.2, .12, 4.05, FRAME, .08)

    # Terrace floor, its rail and the dark skirt that carries the tower.
    recess = inset(LOW, 1.7)
    m.prism(recess, L4, SOFFIT, PANE, cap=False)
    for e, w in enumerate(m.walls(recess)):
        n = round(w.length/3.05)
        for i in range(n):
            if chance(e, i, 41) < .16:
                w.panel(w.length*(i+.5)/n, L4+.1, w.length/n-.2, 2.7, warm("546a7c"), .05)
    m.cap(LOW[::-1], SOFFIT, "55524c")
    m.sides(LOW, SOFFIT, at(OFFICE), OFFICE, metal("393836"))
    rail = inset(upper, .22)
    for w in m.walls(rail):
        w.box(w.length/2, L4+1.04, w.length, .09, .08, FRAME)
        if m.detail:
            n = round(w.length/1.9)
            for i in range(n):
                w.panel(w.length*(i+.5)/n, L4, .06, 1.05, FRAME, .02)
    if m.detail:
        for w in m.walls(inset(LOW, .9)):
            n = round(w.length/9)
            for i in range(n):
                x, y = w.xy(w.length*(i+.5)/n)
                m.light(x, y, SOFFIT-.12, 3.6, "ffd9a0")
        for e in (2, 3, 6):
            w = m.wall(PODIUM[e], PODIUM[(e+1) % 9])
            n = round(w.length/11)
            for i in range(n):
                m.light(*w.xy(w.length*(i+.5)/n, .7), 4.6, 5.5, "ffcf94")


def crown(m):
    ring = at(LOUVER)
    m.sides(ring, LOUVER, HIGH, TOP, LOUVRE)
    band(m, ring, LOUVER-.2, LOUVER+.2, .5, SHELF, m.detail)
    fins(m, LOUVER+.2, TOP, .6, 2.8, .42, .34, FIN)
    inner = inset(HIGH, .55)
    for (a, b), (c, d) in zip(edges(HIGH), edges(inner)):
        m.quad((*a, TOP), (*b, TOP), (*d, TOP), (*c, TOP), SHELF)
        m.quad((*d, DECK), (*c, DECK), (*c, TOP), (*d, TOP), "5b5d5b")
    m.cap(inner, DECK, GREY)

    # The pale upper roof stops short of two open plant wells.
    sw, se, east, ne, north, west = inset(HIGH, .6)
    roof = [along(sw, west, .47), (-8, -22.5), along(sw, se, .7), se, east,
            (-1, 20.5), (3, 29.5), along(west, north, .62), west]
    m.prism(roof, DECK, ROOF, "b9bcb8", cap=WHITE)

    # South-west well: a bank of heat pumps beside three large fans.
    a = -.4
    m.box(-17, -26.3, DECK, 5.2, 11.4, 3, "d3d6d4", a)
    for i in range(3):
        x, y = -17+(i-1)*3.6*.389, -26.3+(i-1)*3.6*.921
        m.column(x, y, DECK+3, 1.45, .4, STEEL, 14 if m.detail else 8, cap="4c5355")
        if m.detail:
            m.column(x, y, DECK+3.42, .42, .12, STEEL, 8)
    m.box(-26, -22.5, DECK, 7.4, 13, 2.2, "6d7475", a)
    if m.detail:
        for i in range(4):
            for j in range(7):
                u, v = (i-1.5)*1.75, (j-3)*1.8
                m.column(-26+u*.921+v*.389, -22.5-u*.389+v*.921, DECK+2.2, .62, .28, STEEL, 8, cap="343a3c")

    # North well: one long air handler, ducts and the braced parapet.
    b = -.42
    m.box(10.5, 22.6, DECK, 10.4, 3.7, 3.3, "dcdedb", b)
    m.box(9.4, 17.8, DECK, 13, 1.1, 1.5, STEEL, b)
    if m.detail:
        for i in range(5):
            u = 2.9+i*.45
            m.box(10.5+u*.913, 22.6-u*.408, DECK+3.3, .2, 2.9, .12, GREY, b)
        out, back = inset(HIGH, .7), inset(HIGH, 4.4)
        for i in range(6):
            p, q = along(out[2], out[3], i/6), along(back[2], back[3], i/6)
            r = along(out[2], out[3], (i+1)/6)
            m.beam((*p, TOP-.45), (*q, TOP-.45), .13, STEEL, 4)
            m.beam((*q, TOP-.45), (*r, TOP-.45), .1, STEEL, 4)
        for i in range(3):
            m.box(-4+i*7, 5-i*9, ROOF, 1.2, .8, .5, "c3c6c3", b)

    # Window-washing track around the parapet.
    outer, track = inset(HIGH, 1.5), inset(HIGH, 3.1)
    if m.detail:
        for path in (outer, track):
            for w in m.walls(path):
                w.box(w.length/2, ROOF+.3, w.length, .26, .18, STEEL)
        for p, q in zip(m.walls(outer), m.walls(track)):
            n = round(p.length/2.7)
            for i in range(n):
                s = (i+.5)/n
                m.beam((*along(p.a, p.b, s), ROOF+.38), (*along(q.a, q.b, s), ROOF+.38), .1, STEEL, 4)
    else:
        for (a1, b1), (a2, b2) in zip(edges(outer), edges(inset(HIGH, 1.9))):
            m.quad((*a1, ROOF+.4), (*b1, ROOF+.4), (*b2, ROOF+.4), (*a2, ROOF+.4), STEEL)


def build(m):
    podium(m)
    offices(m)
    crown(m)
