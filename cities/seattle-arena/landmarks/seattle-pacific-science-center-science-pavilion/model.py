"""Pacific Science Center, the former United States Science Pavilion of 1962.

Six white precast halls ring two reflecting pools and five open arch towers.
Local zero is the lower courtyard walk, 44.5 m NAVD88.
"""
from math import cos, pi, sin
from art import (clear_glass, glass, metal, pavers,
                 scale, warm, washed, water)


def block(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


HOUSE = block(-78.8, 38.75, -46.8, 75.2)    # Building 5
WEST = block(-90.5, -14.75, -64.5, 38.75)   # Building 4
DOME = block(-57.75, -35.25, -25.25, -4.5)  # Laser Dome hall
SOUTH = block(-25.25, -39.75, 14.25, -20.75)  # Building 3
EAST = block(13.75, -30.25, 48.8, 38.25)    # Building 2
NORTH = block(1.25, 38.25, 33.2, 74.75)     # Building 1
TENT = block(1, -19.8, 10.6, -7.2)          # Fabric awning in the court
LAB = block(-79, 75.2, -49.75, 92.4)        # 1996 wing
LINK = block(-64.5, -14.75, -57.75, -6.5)
TOWERS = [(-16.7, 75.7), (-10.7, 63.6), (-22.8, 57.5), (-35, 51.6), (-29, 39.3)]
HALF = 6.08
DECK = 4.05
DECKS = [block(x-HALF, y-HALF, x+HALF, y+HALF) for x, y in TOWERS] + [
    block(-46.8, 47.9, -35-HALF, 55), block(-10.7+HALF, 59.8, 1.25, 67)]

PLACE = dict(name="Pacific Science Center", at=[-122.3513, 47.6192], angle=0,
             group="attraction", view=[-21, 30, 7, 18, 56, 197], detail=90,
             replace=[HOUSE, WEST, DOME, SOUTH, EAST, NORTH, LAB, TENT]
             + [block(x-HALF, y-HALF, x+HALF, y+HALF) for x, y in TOWERS])

WHITE = "efece3"
RIB = "faf7ef"
SHADE = "b9b3a4"
FLUTE = "e4e0d5"
SHADOW = "5a5753"
ROOF = "a8a499"
COPING = "e6e2d8"
PAVE = pavers("d6d0c2")
SLAB = "dedad0"
SHELL = washed("e2ded2")
LATTICE = washed("d8d4c8")
GLASS = glass("46636d")
WATER = water("4d6a68")
STEEL = metal("dcdcd6")
PANEL = glass("26364b")
UNIT = metal("c5c7c4")


def shape(face, s, points, tint, out):
    p = [face.pt(s+u, z, out) for u, z in points]
    for i in range(1, len(p)-1):
        face.model.tri(p[0], p[i], p[i+1], tint)


def pointed(m, w, low, high):
    """An arch with a sharp crown."""
    rise = min((high-low)*.55, w*3.4)
    side = [(w, low), (w, high-rise), (w*.72, high-rise*.45)] if m.detail else [(w, low), (w, high-rise)]
    left = [(-u, z) for u, z in side[::-1]]
    return side + [(0, high)] + left


def lens(m, w, low, high):
    """Two curves which meet at both ends."""
    c, h = (low+high)/2, (high-low)/2
    if not m.detail:
        return [(0, low), (w, c), (0, high), (-w, c)]
    return [(0, low), (w*.78, c-h*.5), (w, c), (w*.78, c+h*.5),
            (0, high), (-w*.78, c+h*.5), (-w, c), (-w*.78, c-h*.5)]


def rib(m, face, s, low, high):
    if not m.detail:
        face.panel(s, low, .3, high-low, RIB, .26)
        return
    a, b, d = s-.13, s+.13, .38
    for (u, o), (v, q) in (((a, 0), (a, d)), ((a, d), (b, d)), ((b, d), (b, 0))):
        m.quad(face.pt(u, low, o), face.pt(v, low, q), face.pt(v, high, q), face.pt(u, high, o), RIB)
    m.quad(face.pt(a, high, 0), face.pt(a, high, d), face.pt(b, high, d), face.pt(b, high, 0), RIB)


def bays(m, face, top, kind, low=lambda s: 0, seed=0):
    """Five foot precast panels. Ribs stand two feet above the parapet."""
    n = round(face.length/1.524)
    step = face.length/n
    tall = top > 12
    for i in range(n+1):
        z = max(low(max(.2, i*step-.2)), low(min(face.length-.2, i*step+.2)))
        if z < top and (m.detail or kind != "scallop" or i % 2 == 0):
            rib(m, face, min(max(i*step, .13), face.length-.13), z, top+.6)
    for i in range(n):
        s, w = (i+.5)*step, step*.39
        z = low(s)
        if z >= top:
            continue
        if kind == "scallop":
            if m.detail:
                a, b = s-step/2+.13, s+step/2-.13
                m.quad(face.pt(a, z, .02), face.pt(s, z, .24), face.pt(s, top, .24), face.pt(a, top, .02), FLUTE)
                m.quad(face.pt(s, z, .24), face.pt(b, z, .02), face.pt(b, top, .02), face.pt(s, top, .24), WHITE)
            continue
        if kind == "glazed":
            on = (i*7+seed) % 11 < 3
            shape(face, s, pointed(m, w, .15, 7.7), warm("a4916e") if on else GLASS, .06)
            if m.detail:
                shape(face, s, lens(m, w*.8, 7.7, top-.2), SHADE, .06)
                face.panel(s, 3.6, w*2, .13, RIB, .1)
        elif kind == "clerestory":
            shape(face, s, pointed(m, w*.85, 6.4, top-.5), warm("a4916e") if (i*5+seed) % 13 < 2 else GLASS, .06)
            if m.detail:
                shape(face, s, pointed(m, w, .2, 6), SHADE, .06)
        elif tall:
            if z < 1 and kind in ("open", "porch"):
                shape(face, s, pointed(m, w, .1, 3.6), SHADOW, .06)
            if kind == "porch":
                # The upper porch is open for almost its whole height.
                shape(face, s, pointed(m, w, DECK, 11.6), SHADOW, .06)
                if m.detail:
                    shape(face, s, lens(m, w*.8, 11.6, top-.3), SHADE, .06)
            else:
                base = DECK if kind == "open" else .3
                if z < 4:
                    shape(face, s, lens(m, w, base, 9.5), SHADE, .06)
                shape(face, s, lens(m, w, 9.5, top-.3), SHADE, .06)
        else:
            shape(face, s, pointed(m, w, .2, 6.2) if m.detail else lens(m, w, .2, 9), SHADE, .06)
            if m.detail:
                shape(face, s, lens(m, w*.85, 6.2, top-.2), SHADE, .06)


def hall(m, ring, top):
    m.sides(ring, 0, ring, top, WHITE)
    xs, ys = [p[0] for p in ring], [p[1] for p in ring]
    inner = block(min(xs)+.55, min(ys)+.55, max(xs)-.55, max(ys)-.55)
    m.cap(inner, top, ROOF)
    m.cap(ring, top, COPING, holes=[inner[::-1]])
    return m.walls(ring)


def roof_unit(m, w, s, e, n, z, top):
    m.box((w+e)/2, (s+n)/2, z, e-w, n-s, top-z, UNIT, bottom=False)


def solar(m, w, s, e, n, z, rows):
    pitch = (n-s)/rows
    for i in range(rows):
        y = s+i*pitch
        m.quad((w, y, z+.12), (e, y, z+.12), (e, y+pitch*.72, z+.5), (w, y+pitch*.72, z+.5), PANEL)


def halls(m):
    # South, east, north and west faces, in that order.
    f = hall(m, HOUSE, 15.75)
    bays(m, f[0], 15.75, "scallop", lambda s: 9.75 if s < 14.3 else 0)
    bays(m, f[1], 15.75, "porch")
    bays(m, f[2], 15.75, "scallop", lambda s: 5.65 if s > 2.95 else 0)
    bays(m, f[3], 15.75, "arch")
    solar(m, -74, 43.5, -53.2, 69, 15.75, 10 if m.detail else 4)

    f = hall(m, WEST, 9.75)
    bays(m, f[0], 9.75, "scallop")
    bays(m, f[1], 9.75, "arch", lambda s: 0 if s > 8.25 else 99)
    bays(m, f[2], 9.75, "scallop", lambda s: 0 if s > 14.3 else 99)
    bays(m, f[3], 9.75, "arch")
    roof_unit(m, -89.2, 24.2, -86.3, 26.5, 9.75, 11)

    f = hall(m, DOME, 15.25)
    bays(m, f[0], 15.25, "arch")
    bays(m, f[1], 15.25, "scallop", lambda s: 9.95 if s < 14.5 else 0)
    bays(m, f[2], 15.25, "arch")
    bays(m, f[3], 15.25, "scallop", lambda s: 9.6 if 2 < s < 10.25 else 0)

    f = hall(m, SOUTH, 9.95)
    bays(m, f[0], 9.95, "clerestory", lambda s: 99 if 11.5 < s < 27.3 else 0, 3)
    bays(m, f[1], 9.95, "scallop", lambda s: 0 if s < 9.5 else 99)
    bays(m, f[2], 9.95, "glazed", seed=1)
    bays(m, f[3], 9.95, "scallop", lambda s: 0 if s > 14.5 else 99)
    m.box(-5.85, -41.5, 0, 15.8, 3.5, 9.8, WHITE, top=ROOF, bottom=False)
    face = m.wall((-13.75, -43.25), (2.05, -43.25))
    face.panel(7.9, 3.7, 12.6, 4.2, SHADE, .08)
    face.panel(7.9, .15, 12.6, 2.9, GLASS, .08)
    for i in range(6 if m.detail else 0):
        face.box(1.6+i*2.52, .15, .14, .16, 2.9, STEEL, .1)

    f = hall(m, EAST, 9.75)
    bays(m, f[0], 9.75, "scallop", lambda s: 0 if s > .6 else 99)
    bays(m, f[3], 9.75, "arch", lambda s: 0 if s < 59 else 99)
    for w, s, e, n, top in ((14.8, -29, 20, -22.1, 11.7), (18.8, 20.3, 22.3, 22.9, 11.1),
                            (23, 25.1, 25.3, 29.4, 11.1), (42.3, -29.2, 48.1, -21, 12),
                            (42.2, 30.8, 48.1, 36, 13.9)):
        roof_unit(m, w, s, e, n, 9.75, top)
    solar(m, 24.2, -3.4, 40.6, 35, 9.75, 16 if m.detail else 5)

    f = hall(m, NORTH, 15.9)
    bays(m, f[0], 15.9, "scallop", lambda s: 9.75 if s > 12.5 else 0)
    if m.detail:
        bays(m, f[1], 15.9, "arch", lambda s: 7.6)
    bays(m, f[2], 15.9, "scallop")
    bays(m, f[3], 15.9, "open")
    roof_unit(m, 15.2, 59.1, 18, 62.9, 15.9, 16.6)

    m.prism(LINK, 0, 9.6, WHITE, ROOF)
    m.box(-61.1, -6.46, 0, 3.4, .08, 2.6, GLASS, bottom=False)

    # The later wing on the north-west corner is plain and low.
    m.prism(LAB, 0, 5.65, "d5d0c4", ROOF)
    m.box(-72.4, 78.2, 5.65, 12.5, 5, 2.5, UNIT, bottom=False)
    for i, face in enumerate(m.walls(LAB)):
        if i in (1, 2, 3):
            face.panel(face.length/2, 1, face.length-2, 3.3, glass("53696e"), .06)
            n = int(face.length/2.5)
            for j in range(n if m.detail else 0):
                face.box(1+(j+.5)*(face.length-2)/n, 1, .14, .16, 3.3, STEEL, .08)


def tower(m, x, y):
    spring, side, crown = 19.5, 9.6, 11.75
    corner = [(HALF, 0), (0, HALF), (-HALF, 0), (0, -HALF)]
    k = 10 if m.detail else 5

    def bar(a, b, r, tint):
        if m.detail:
            m.beam(a, b, r, tint, 4)
        else:
            m.wire(a, b, r, tint)

    def rim(a, b, i):
        t = i*pi/(2*k)
        u = (1-cos(t))/2
        return (x+a[0]+(b[0]-a[0])*u, y+a[1]+(b[1]-a[1])*u, spring+side*sin(t))

    def groin(a, i):
        t = i*pi/(2*k)
        return (x+a[0]*cos(t), y+a[1]*cos(t), spring+crown*sin(t))

    for j, a in enumerate(corner):
        b, c = corner[(j+1) % 4], corner[j-1]
        p = (x+a[0], y+a[1])
        # A folded leg, one blade in the plane of each neighbouring arch.
        if m.detail:
            def arm(q, l):
                d = ((q[0]-a[0])/(HALF*2**.5), (q[1]-a[1])/(HALF*2**.5))
                return p[0]+d[0]*l, p[1]+d[1]*l
            r = (p[0]-a[0]/HALF*.42, p[1]-a[1]/HALF*.42)
            slim = (p[0]-a[0]/HALF*.3, p[1]-a[1]/HALF*.3)
            m.prism([p, arm(b, .74), r, arm(c, .74)], 0, spring-3, SHELL, cap=False)
            m.prism([p, arm(b, .74), r, arm(c, .74)], spring-3, spring+.6, SHELL,
                    roof=[p, arm(b, .3), slim, arm(c, .3)])
            m.prism(scale([p, arm(b, .74), r, arm(c, .74)], 1.5, *r), 0, .5, SLAB)
        else:
            m.beam((p[0]*.98+x*.02, p[1]*.98+y*.02, 0), (p[0]*.98+x*.02, p[1]*.98+y*.02, spring), .42, SHELL, 3)
        for q in (b, c):
            for i in range(k):
                bar(rim(a, q, i), rim(a, q, i+1), .27, SHELL)
                if i and not m.detail and i % 2 == 0:
                    m.wire(rim(a, q, i), groin(a, i), .085, LATTICE)
            if m.detail:
                # Triangular webs share a line of nodes between rim and groin.
                def node(i):
                    return tuple((u+v)/2 for u, v in zip(rim(a, q, i), groin(a, i)))
                for i in range(1, k, 2):
                    here = node(i)
                    for p2 in (rim(a, q, i-1), rim(a, q, i+1), groin(a, i-1), groin(a, i+1)):
                        m.wire(here, p2, .085, LATTICE)
                    if i+2 < k+1:
                        m.wire(here, node(i+2), .085, LATTICE)
        for i in range(k):
            bar(groin(a, i), groin(a, i+1), .2, SHELL)
        for o in ((-.25, .25) if m.detail else (0,)):
            m.wire((p[0], p[1], 18.5+o), (x, y, 18.3+o*.4), .03, STEEL)
    # The hanging lamp in the middle of each tower.
    drum = [(.18, 18.35), (.5, 18.7), (.66, 19.3), (.6, 19.95), (.2, 20.35), (0, 20.4)]
    m.lathe(x, y, drum if m.detail else drum[::2]+drum[-1:], warm("d9d3c4"), 10 if m.detail else 4)
    m.wire((x, y, 16.9), (x, y, 18.4), .09, metal("77756f"))
    m.light(x, y, 19.4, 9, "ffe2b5")
    m.light(x, y, DECK+.4, 8, "ffd9a3")


def railing(m, a, b, z):
    dx, dy = b[0]-a[0], b[1]-a[1]
    length = (dx*dx+dy*dy)**.5
    m.wire((*a, z+1.05), (*b, z+1.05), .045, STEEL)
    n = max(1, round(length/.75))
    for i in range(n+1):
        p = (a[0]+dx*i/n, a[1]+dy*i/n)
        m.wire((*p, z), (*p, z+1.05), .03, STEEL)


def decks(m):
    for j, ring in enumerate(DECKS):
        m.prism(ring, DECK-.6, DECK, SLAB, PAVE, bottom=True)
        for a, b in zip(ring, ring[1:]+ring[:1]):
            # Rail only the edges that do not meet another deck, a hall or the stair.
            n = 8
            free = []
            for i in range(n):
                t = (i+.5)/n
                px, py = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
                px += (b[1]-a[1])/abs((b[1]-a[1]) or 1)*.3
                py -= (b[0]-a[0])/abs((b[0]-a[0]) or 1)*.3
                shut = any(r[0][0] < px < r[2][0] and r[0][1] < py < r[2][1]
                           for r in DECKS+[HOUSE, NORTH]) or py > 81.8
                free.append(not shut)
            i = 0
            while i < n:
                if not free[i]:
                    i += 1
                    continue
                e = i
                while e < n and free[e]:
                    e += 1
                at = [(a[0]+(b[0]-a[0])*t/n, a[1]+(b[1]-a[1])*t/n) for t in (i, e)]
                if m.detail:
                    railing(m, *at, DECK)
                i = e
    # The broad north stair. Its real foot is about 2 m higher than this flat lot.
    n = 13 if m.detail else 4
    for i in range(n):
        h = DECK*(1-(i+.5)/n)
        m.box(-16.7, 81.78+(i+.5)*9.6/n, 0, 12, 9.6/n, h, SLAB, bottom=False)
    for x in (-22.6, -10.8) if m.detail else ():
        m.wire((x, 81.8, DECK+1.05), (x, 91.4, 1.1), .045, STEEL)
    # Glazed lift beside the western bridge.
    m.box(-44.4, 46.5, 0, 2.7, 2.6, 8.8, clear_glass("8ec4c4"), bottom=False)
    for x in (-45.75, -43.05):
        for y in (45.2, 47.8):
            m.wire((x, y, 0), (x, y, 8.85), .07, metal("5f8583"))


def fountain(m, x, y, z):
    n = 12 if m.detail else 4
    if m.detail:
        m.column(x, y, z, .5, .5, "b9ae99", 6, cap=False)
    m.column(x, y, z+.45, .55, .65, "c5baa4", n, upper=2.1, cap=False)
    m.cap([(x+2.0*cos(2*pi*i/n), y+2.0*sin(2*pi*i/n)) for i in range(n)], z+1.06, "cfc6b3")
    if m.detail:
        for i in range(n):
            a, b = 2*pi*i/n, 2*pi*(i+1)/n
            m.beam((x+2.08*cos(a), y+2.08*sin(a), z+1.1), (x+2.08*cos(b), y+2.08*sin(b), z+1.1), .09, "d3c9b4", 3)
        m.wire((x, y, z+1), (x, y, z+4.2), .06, "e4eff0")


def courtyard(m):
    lower = [(-58.2, -.3), (7.2, -.3), (7.2, 34), (1.8, 34), (1.8, 28.2), (-47.5, 28.2), (-47.5, 36), (-58.2, 36)]
    upper = block(-46, 28.7, 1, 89.5)
    m.cap([(-64.5, -20.75), (13.75, -20.75), (13.75, 38.25), (1.25, 38.25), (1.25, 92.8), (-49.75, 92.8),
           (-49.75, 75.2), (-46.8, 75.2), (-46.8, 38.75), (-64.5, 38.75)], .14, PAVE,
          holes=[lower[::-1], upper[::-1]])
    m.cap(lower, .1, WATER)
    m.cap(upper, .12, WATER)
    m.box(-22.85, 28.45, 0, 49.3, .5, .55, SLAB, bottom=False)
    for x, y in TOWERS:
        m.box(x, y, 0, 2*HALF, 2*HALF, .3, SLAB, top=PAVE, bottom=False)
    m.prism([(-29, -.3), (-22.7, -.3), (-22.7, 10), (-16, 15.5), (-22.7, 21), (-22.7, 33.2), (-29, 33.2)], 0, .29, SLAB, PAVE)
    # Raised stage at the south edge of the lower pool.
    m.box(-10.4, -1.2, 0, 10.6, 10.6, .85, SHADOW, top=False, bottom=False)
    m.box(-10.4, -1.2, .85, 12.5, 12.4, .45, SLAB, top=PAVE)
    for a, b in (((-16.4, 4.8), (-16.4, -7.2)), ((-4.4, -7.2), (-4.4, 4.8)), ((-4.4, 4.8), (-16.4, 4.8))):
        if m.detail:
            railing(m, a, b, 1.3)
    for i in range(3):
        m.box(-10.4, -7.6-i*.4, 0, 3.6, .4, 1-i*.32, SLAB, bottom=False)
    for x, y in ((-13.6, 44), (-38, 71.5), (-29, 79)):
        fountain(m, x, y, .12)
    for x, y in ((-49.7, 11), (-34.6, 9), (-40.3, 20.5), (-7, 13.8), (1, 20.5)):
        fountain(m, x, y, .1)
    # Planted edges of the lower pool.
    spots = [(-58.7, y) for y in (32.5, 26.2, 19.7, 14.2, 8, 2.2)]
    spots += [(8.2, y) for y in (32.5, 26.2, 19.7, 14.2, 8, 2.2)]
    spots += [(x, -1.4) for x in (-56, -49.5, -43.7, -37.5, -31.5, -19.5, -1.5, 5)]
    for x, y in spots:
        m.tree(x, y, .1, 3.7, "maple")
        if m.detail:
            m.column(x, y, 0, .7, .5, "cfc8b9", 8)
    # Awnings along the two sides, and the planted court north of Building 1.
    m.box(-62.4, 18, 2.9, 4.1, 36, .12, "d9e4e2")
    for i in range(9 if m.detail else 0):
        m.box(-60.55, .6+i*4.35, .1, .13, .13, 2.8, STEEL, top=False, bottom=False)
    tent = TENT
    m.prism(tent, 2.9, 3.7, "6fb4cf", roof=scale(tent, .12, 5.8, -13.5))
    for x, y in tent:
        m.box(x*.97+5.8*.03, y*.97-13.5*.03, .1, .13, .13, 2.85, STEEL, top=False, bottom=False)
    m.cap(block(2, 76.4, 33, 90), .12, "7d8a62")
    for x, y in ((5.5, 86), (10, 80), (14, 87), (21, 81), (27, 87)):
        m.tree(x, y, .1, 5, "maple")
    for x, y in ((-61, 6), (-61, 28), (11, 8), (11, 26), (-14, -14), (-46, -2.4), (-32, -2.4)):
        m.light(x, y, 1, 7, "ffd59c")


def build(m):
    courtyard(m)
    halls(m)
    decks(m)
    for x, y in TOWERS:
        tower(m, x, y)
