"""Target Field, Minneapolis. Bowl, canopy and outfield from the USGS survey.

Plan points are written in the city pack's own east/north frame, then moved
to the model origin in shallow centre field. Heights start at the playing
surface, about eight metres below the surrounding promenade.
"""
from math import cos, sin, pi, tau, hypot, radians
from art import (along, circle, rectangle, ashlar, clay, clear_glass, display, glass, glow,
                 lit, metal, pavers, seats, standing_seam, turf, warm, washed, window)

CX, CY = -125, 80
PLACE = dict(name="Target Field", at=[-93.27758482, 44.98171987], angle=0, group="sport",
             view=[2, -4, 14, 17.1, 52, 28], detail=130, replace=[], anchor=[-60, 0, 48])


def S(*points):
    return [(x-CX, y-CY) for x, y in points]


Z = .42            # playing surface
STREET = 9.1       # promenade and main concourse
GREEN = "35604f"
DEEP = "294a40"
VOID = "26343a"
CONCRETE = "cfc7b6"
TAN = "d2ab6b"
STONE = ashlar("dfbd83")
WHITE = "f6f4ec"
STEEL = metal("d9dcda")
ROOF = standing_seam("f3f2ec")
PANEL = "d5cdbf"
GLASS = glass("5f8d97")
YELLOW = glow("ffd23c")

# The wall around the playing surface, anticlockwise from the right field corner.
FIELD = S((-110.5, 8.5), (-98, 20.5), (-90, 26.5), (-80, 32.5), (-73, 44.5), (-65.5, 56), (-60, 64),
          (-59, 78), (-57, 90), (-58.5, 98), (-65.5, 109.5), (-72, 119.5), (-80, 127), (-100, 145),
          (-107.5, 150.8), (-119, 141.5), (-128, 137.5), (-140, 133), (-152, 126.5), (-166, 112),
          (-180, 99.5), (-190, 90), (-193, 84), (-193.4, 74), (-190, 67), (-180, 57.5), (-170, 48),
          (-160, 39), (-148, 32), (-138, 28.5), (-126, 22), (-116, 12.5))
GRASS = S((-110.8, 15.5), (-98, 27.5), (-89.5, 32.5), (-83.5, 38), (-77, 48), (-69.5, 59.5),
          (-64.6, 66), (-63.8, 78), (-62, 90), (-63, 96), (-70, 107.5), (-76, 116.5), (-84, 123.5),
          (-101, 139), (-108, 144), (-118, 137), (-138, 128.5), (-150, 121.5), (-164, 107.5),
          (-178, 94), (-184, 86), (-184, 72), (-178, 63), (-160, 45.5), (-147, 38), (-126, 28.5))

# Survey radii about the origin, every seven degrees from north to south.
# club front, upper deck front, canopy front, canopy back, outer wall
RADII = {
    96: (82, 87, 101, 111, 119), 103: (82, 87, 97, 113, 121), 110: (82, 88, 94, 114, 119),
    117: (80, 86, 91, 114, 117.5), 124: (79, 85, 90, 114, 117), 131: (78, 84, 90, 113, 118),
    138: (78, 84, 90, 113.5, 118.5), 145: (79, 85, 91, 115, 120), 152: (81.5, 88, 94, 118, 122.5),
    159: (85.5, 92, 96.5, 122, 126), 166: (90, 96, 100.5, 126, 130), 173: (94, 99.5, 104, 127.5, 132.5),
    180: (96, 101.5, 105.5, 128, 133), 187: (94.5, 100, 104, 127.5, 132), 194: (91, 97.5, 102.5, 125, 129.5),
    201: (87.5, 94, 99.5, 122, 126), 208: (84, 90, 95, 119, 122.5), 215: (81, 87, 92, 116.5, 120),
    222: (79, 85, 91, 114, 118), 229: (79, 85, 90, 112.5, 117), 236: (80, 85, 90, 112, 119),
    243: (81, 86, 90, 113, 121), 250: (80, 85, 91, 113, 121), 257: (80, 85.5, 92, 113, 120),
    264: (82, 87, 95, 113, 119), 271: (84, 89.5, 100, 113, 118), 278: (87, 93, 106, 112.5, 119)}


def ray(deg, r):
    a = radians(deg)
    return r*cos(a), r*sin(a)


def field_edge(deg):
    a = radians(deg)
    c, s = cos(a), sin(a)
    for (x, y), (u, v) in zip(FIELD, FIELD[1:]+FIELD[:1]):
        dx, dy = u-x, v-y
        k = c*dy-s*dx
        if abs(k) > 1e-9:
            r = (x*dy-y*dx)/k
            t = (x*s-y*c)/k
            if r > 0 and -1e-6 <= t <= 1+1e-6:
                return x+t*dx, y+t*dy


def station(deg):
    club, deck, front, back, wall = RADII[deg]
    return dict(F=field_edge(deg), L=ray(deg, club-1), K=ray(deg, club), U=ray(deg, deck),
                G=ray(deg, deck+3), M=ray(deg, deck+9), N=ray(deg, deck+10.4),
                T=ray(deg, min(back-3.5, deck+21)), I=ray(deg, front), O=ray(deg, back), W=ray(deg, wall))


def special(**points):
    return {k: S(p)[0] for k, p in points.items()}


NORTH = special(F=(-107.5, 150.8), L=(-124, 165.5), K=(-125, 166.5), U=(-129.5, 170.5), G=(-130.2, 173.3),
                M=(-131, 178.6), N=(-131.2, 180), T=(-131.5, 186), I=(-124.3, 185.7), O=(-124.6, 187.2), W=(-131, 199))
SOUTH = special(F=(-110.5, 8.5), L=(-113, 5), K=(-104, -11.5), U=(-103, -14.5), G=(-102.6, -17.2),
                M=(-102, -21), N=(-101.7, -22.2), T=(-101, -27), I=(-105.4, -28), O=(-105.8, -29.4), W=(-105, -37))
ANGLES = list(RADII)
BOWL = [NORTH]+[station(a) for a in ANGLES]+[SOUTH]


# --- small helpers ---------------------------------------------------------

def tread(m, a, b, c, d, z, t, paint):
    """A raked or level surface. a-b is the front, c-d the back, both anticlockwise."""
    m.quad((*c, t), (*d, t), (*b, z), (*a, z), paint)


def inward(m, a, b, z, t, paint):
    m.quad((*b, z), (*a, z), (*a, t), (*b, t), paint)


def outward(m, a, b, z, t, paint, lean=None):
    c, d = lean or (a, b)
    m.quad((*a, z), (*b, z), (*d, t), (*c, t), paint)


def under(m, a, b, c, d, z, t, paint):
    m.quad((*a, z), (*b, z), (*d, t), (*c, t), paint)


def aisles(m, a, b, c, d, z, t, pitch, tint="d8d1c1", width=1.15, lift=.14):
    if not m.detail:
        return
    n = max(1, round(hypot(d[0]-c[0], d[1]-c[1])/pitch))
    for i in range(n):
        u = (i+.5)/n
        e, f = width/2/max(1, hypot(a[0]-b[0], a[1]-b[1])), width/2/hypot(d[0]-c[0], d[1]-c[1])
        tread(m, along(a, b, u-e), along(a, b, u+e), along(c, d, u-f), along(c, d, u+f), z+lift, t+lift, tint)


def bar(w, s, z, width, h, paint, out):
    """A flat mullion. It reads as a frame without five hidden sides."""
    w.panel(s, z, width, h, paint, out)


def clip(poly, y, sign):
    out = []
    for a, b in zip(poly, poly[1:]+poly[:1]):
        u, v = (a[1]-y)*sign, (b[1]-y)*sign
        if u >= 0:
            out.append(a)
        if u*v < 0:
            out.append(along(a, b, u/(u-v)))
    return out


# --- playing surface -------------------------------------------------------

def field(m):
    with m.drape():
        ground(m)
    for x, y in S((-110.4, 9.6), (-107.6, 150.4)):
        m.beam((x, y, 0), (x, y, 27), .23, YELLOW, 5 if m.detail else 3)


def ground(m):
    """Draped, because the pack's coarse relief climbs toward left centre."""
    m.cap(FIELD, Z, clay("bd7c58"))
    m.cap(GRASS, Z+.05, turf("4f9a4c"))
    if m.detail:
        for i in range(-7, 7, 2):
            band = clip(clip(GRASS, i*9.4, 1), (i+1)*9.4, -1)
            if len(band) > 2:
                m.cap(band, Z+.09, turf("66ad57"))
    hx, hy = S((-179.8, 78.6))[0]
    k = 2**-.5

    def at(u, v):       # u toward first base, v toward third
        return hx+(u+v)*k, hy+(v-u)*k
    base, dirt = 27.43, clay("cf8a62")
    mound = at(13.04, 13.04)
    n = 30 if m.detail else 12
    arc = [(mound[0]+28.96*cos(radians(-64.5+129*i/n)), mound[1]+28.96*sin(radians(-64.5+129*i/n)))
           for i in range(n+1)]
    m.cap(arc+[at(-1.5, 27.2), at(-1.5, -1.5), at(27.2, -1.5)], Z+.13, dirt)
    m.cap([at(1.6, 1.6), at(base-.6, 1.6), at(base-.6, base-.6), at(1.6, base-.6)], Z+.17, turf("5aa450"))
    m.cap(circle(hx, hy, 4.1, 20 if m.detail else 10), Z+.21, dirt)
    m.cap(circle(*mound, 2.75, 16 if m.detail else 8), Z+.24, dirt)
    chalk = washed("fffaf0")
    for a, b in ((at(1.4, 0), S((-110.4, 9.6))[0]), (at(0, 1.4), S((-107.6, 150.4))[0])):
        w = m.wall(a, b)
        tread(m, w.xy(0, .16), w.xy(w.length, .16), w.xy(0, -.16), w.xy(w.length, -.16), Z+.27, Z+.27, chalk)
    if m.detail:
        for u, v in ((base, 0), (base, base), (0, base)):
            m.cap(circle(*at(u, v), 2.4, 12), Z+.21, dirt)
            m.box(*at(u, v), Z+.25, .6, .6, .14, chalk, pi/4)
        m.box(*mound, Z+.3, .2, .7, .06, chalk)


def dugouts(m):
    for a, b in (((-154, 121), (-176, 99.5)), ((-176, 57), (-154, 38))):
        w = m.wall(*S(a, b)) if a[1] > 80 else m.wall(*S(a, b))
        w.box(w.length/2, Z, w.length, 4.2, 1.35, DEEP, -1.4, top=TAN)


# --- seating bowl and canopy -----------------------------------------------

def bowl(m):
    last = len(BOWL)-2
    for i, (a, b) in enumerate(zip(BOWL, BOWL[1:])):
        def pair(k):
            return a[k], b[k]
        deg = 92.5+7*i
        gold = 118 < deg < 236
        # Lower bowl. A single break marks the mid-level cross aisle.
        fa, fb = pair("F")
        la, lb = pair("L")
        inward(m, fa, fb, -1, Z+1.05, DEEP)
        if not m.detail:
            tread(m, fa, fb, la, lb, Z+1.05, 6.7, seats(GREEN))
        ma, mb = along(fa, la, .52), along(fb, lb, .52)
        na, nb = along(fa, la, .58), along(fb, lb, .58)
        if m.detail:
            tread(m, fa, fb, ma, mb, Z+1.05, 3.5, seats(GREEN))
            tread(m, ma, mb, na, nb, 3.55, 3.55, CONCRETE)
            tread(m, na, nb, la, lb, 3.7, 6.7, seats(GREEN))
        aisles(m, fa, fb, ma, mb, Z+1.05, 3.5, 7.5)
        aisles(m, na, nb, la, lb, 3.7, 6.7, 7.5)
        inward(m, la, lb, 6.7, 10.7, VOID)
        # Club tier and the glazed suites behind it.
        ka, kb = pair("K")
        ua, ub = pair("U")
        ga, gb = pair("G")
        inward(m, ka, kb, 10.7, 12.2, TAN if gold else PANEL)
        under(m, la, lb, ka, kb, 10.7, 10.7, VOID)
        tread(m, ka, kb, ga, gb, 12.2, 15.3, seats(TAN if gold else GREEN))
        inward(m, ga, gb, 15.3, 20.6, glass("3a525b"))
        # Upper deck in two rakes, terrace then view level.
        inward(m, ua, ub, 20.6, 23.1, PANEL)
        under(m, ua, ub, ga, gb, 20.6, 20.6, VOID)
        qa, qb = pair("M")
        ra, rb = pair("N")
        ta, tb = pair("T")
        tread(m, ua, ub, qa, qb, 23.1, 28.6, seats(GREEN))
        tread(m, qa, qb, ra, rb, 28.65, 28.65, CONCRETE)
        inward(m, ra, rb, 28.65, 29.9, PANEL)
        tread(m, ra, rb, ta, tb, 29.9, 36.6, seats(GREEN))
        aisles(m, ua, ub, qa, qb, 23.1, 28.6, 9)
        aisles(m, ra, rb, ta, tb, 29.9, 36.6, 9)
        # Rear of the deck and the roof over the outer concourse.
        wa, wb = pair("W")
        outward(m, ta, tb, 30, 37.6, "b9b8b0")
        inward(m, ta, tb, 36.6, 37.6, PANEL)
        tread(m, ta, tb, wa, wb, 30, 30, "e7e3d8")
        # Suites keep the same small group of occupied rooms at every scale.
        for j in range(4):
            if (i*7+j*5+i*j) % 6 in (0, 3):
                p, q = along(ga, gb, (j+.16)/4), along(ga, gb, (j+.84)/4)
                p, q = along(p, (0, 0), .003), along(q, (0, 0), .003)
                inward(m, p, q, 16, 19.4, warm("6b6656"))
        if m.detail:
            for z, k in ((12.2, "K"), (23.1, "U")):
                p, q = pair(k)
                m.beam((*p, z+.85), (*q, z+.85), .07, STEEL, 3)
            inward(m, *[along(p, (0, 0), .002) for p in (ua, ub)], 21.4, 21.95, display("5d93b4"))
    for s, flip in ((BOWL[0], False), (BOWL[-1], True)):
        shape = [("F", Z+1.05), ("L", 6.7), ("K", 12.2), ("U", 23.1), ("M", 28.6), ("N", 29.9), ("T", 36.6), ("W", 30)]
        for (p, u), (q, v) in zip(shape, shape[1:]):
            c = [(*s[p], 0), (*s[q], 0), (*s[q], v), (*s[p], u)]
            m.quad(*(c if flip else c[::-1]), PANEL)


def canopy(m):
    """White steel blade, high at the field edge, with its lighting tucked inside."""
    lamp = glow("fff3cf")
    for i, (a, b) in enumerate(zip(BOWL, BOWL[1:])):
        ia, ib, oa, ob = a["I"], b["I"], a["O"], b["O"]
        end = i == 0 or i == len(BOWL)-2
        z = {id(a): 45.2, id(b): 45.2}
        back = {id(a): 43.3, id(b): 43.3}
        for s in (BOWL[0], BOWL[-1]):
            if id(s) in z:
                z[id(s)], back[id(s)] = 44.4, 43.8
        za, zb, ya, yb = z[id(a)], z[id(b)], back[id(a)], back[id(b)]
        m.quad((*oa, ya), (*ob, yb), (*ib, zb), (*ia, za), ROOF)
        m.quad((*ib, zb-.7), (*ia, za-.7), (*ia, za), (*ib, zb), WHITE)
        va, vb = along(ia, oa, .28), along(ib, ob, .28)
        drop = 43.6 if end else 42.5
        ca, cb = (drop if i else 43.5), (drop if i < len(BOWL)-2 else 43.5)
        lip = .7 if end else 2.1
        if not end:
            inward(m, ia, ib, zb-lip, zb-.7, "5d6667")
        m.quad((*ia, za-lip), (*ib, zb-lip), (*vb, cb), (*va, ca), "c9ccc7")
        m.quad((*va, ca), (*vb, cb), (*ob, yb-.6), (*oa, ya-.6), "dddcd4")
        m.quad((*oa, ya-.6), (*ob, yb-.6), (*ob, yb), (*oa, ya), WHITE)
        if not end:
            # Floodlights sit in the slot under the white lip, seen across the field.
            for j in range(4):
                p, q = (along(along(ia, ib, (j+t)/4), (0, 0), .0015) for t in (.1, .9))
                inward(m, p, q, 43.35, 44.25, lamp)
                if m.detail:
                    u, v = (along(along(ia, ib, (j+t)/4), along(oa, ob, (j+t)/4), .14) for t in (.12, .88))
                    r, s = (along(along(ia, ib, (j+t)/4), along(oa, ob, (j+t)/4), .2) for t in (.12, .88))
                    under(m, u, v, r, s, 42.72, 42.6, lamp)
        # Splayed columns rise from the back row to the underside.
        if 0 < i < len(BOWL)-1:
            foot = (*a["T"], 36.6)
            n = 4 if m.detail else 3
            for q, r in ((along(a["I"], a["O"], .4), .27), (along(a["I"], a["O"], .95), .22))[:2 if m.detail else 1]:
                m.beam(foot, (*q, 42.7), r, STEEL, n)
            if m.detail:
                m.beam((*along(a["T"], b["T"], .5), 36.6), (*along(va, vb, .5), 42.6), .2, STEEL, 4)
                m.beam((*along(a["T"], b["T"], .5), 36.6), (*along(oa, ob, .5), 42.7), .2, STEEL, 4)


def facade(m):
    """Quarried stone above the promenade, with narrow slots and an open top concourse."""
    tints = ("c98f55", "e9d3a6", "b98352", "d9b57c", "eddcb8", "c7a06b")
    for i, (a, b) in enumerate(zip(BOWL, BOWL[1:])):
        p, q = a["W"], b["W"]
        w = m.wall(p, q)
        n = w.length
        outward(m, p, q, STREET, 23, STONE)
        outward(m, p, q, 23, 27.2, glass("475a5e"))
        outward(m, p, q, 27.2, 30, PANEL)
        glazed = i % 5 == 2
        if glazed:
            w.panel(n/2, 13.5, n*.74, 8.2, GLASS, .06)
        w.panel(n*.5, STREET, n*.62, 3, glass("33464c"), .07)
        for j in range(3):
            if (i*5+j*7) % 8 < 2:
                w.panel(n*(j+.5)/3, 23.5, n/3-.9, 2.7, warm("7b6d52"), .08)
        if glazed:
            for j in (0, 1, 2):
                if (i+j*2) % 3 == 0:
                    w.panel(n*(.23+.27*j), 14.2+2.7*(j % 2), n*.2, 2, warm("807459"), .12)
        if m.detail:
            w.box(n/2, 23, n, .55, .35, "ece2cb", .12)
            w.box(n/2, 29.6, n, .7, .45, WHITE, .2)
            for j in range(4):
                bar(w, n*(j+.5)/4, 23.3, .32, 3.9, STEEL, .14)
            for j in range(6):
                s, z = n*((j*5+i*3) % 11+.7)/12, 12.7+((j*7+i*5) % 9)*1.08
                if not glazed:
                    w.panel(s, z, min(3.1, 1.7+(i+j) % 3), 1.05, ashlar(tints[(i+2*j) % 6]), .05)
            if not glazed:
                w.panel(n*(.3+.13*(i % 4)), 18.6+(i % 3)*1.1, 4.2, .5, glass("3c5258"), .09)
            else:
                for j in range(1, 6):
                    bar(w, n*(.13+.148*(j-.5)), 13.5, .2, 8.2, STEEL, .18)
                bar(w, n/2, 17.5, n*.74, .25, STEEL, .2)


# --- promenade, gates and pointed canopies ---------------------------------

def podium(m):
    outer = S((-203, 175), (-292, 74), (-211, -17), (-190, -41), (-164, -51), (-138, -50), (-95, -49),
              (-66, -36), (-58, -26), (-58, 13), (-73, 23))
    front = S((-80, 32.5), (-90, 26.5), (-98, 20.5), (-110.5, 8.5))
    ring = [s["L"] for s in BOWL]
    north = S((-104, 170), (-86, 180), (-100, 208), (-140, 212), (-165, 204), (-188, 190))
    m.cap(outer+front+ring[::-1]+north, STREET, pavers("cfc3ad"))
    edge = north[1:]+outer
    for a, b in zip(edge, edge[1:]):
        outward(m, a, b, -3, STREET, "bdb3a0")
        outward(m, a, b, STREET, STREET+1, "8f9a97")
        inward(m, a, b, STREET, STREET+1, "8f9a97")
    # Low terrace seats behind the right field corner.
    pts = [(-110.5, 8.5), (-98, 20.5), (-90, 26.5), (-80, 32.5)]
    rear = [(-105, 2.5), (-93, 14.5), (-85.5, 20.5), (-77, 25)]
    for a, b, c, d in zip(S(*pts), S(*pts[1:]), S(*rear), S(*rear[1:])):
        # The pairs run anticlockwise around the field.
        inward(m, a, b, 0, 7.2, DEEP)
        tread(m, a, b, c, d, 7.2, 10, seats(GREEN))
        outward(m, c, d, STREET, 10, PANEL)
        aisles(m, a, b, c, d, 7.2, 10, 6, lift=.25)


def plate(m, points, z, depth, paint=ROOF, edge=WHITE):
    ring = S(*points)
    m.prism(ring, z-depth, z, edge, cap=paint, bottom=True)
    return ring


def gate(m, a, b, z=STREET, height=4.4, bays=5):
    w = m.wall(*S(a, b))
    w.box(w.length/2, z+height, w.length+1, 1.4, 1.1, "e6dcc4")
    for i in range(bays+1):
        p = w.length*i/bays
        m.beam(w.pt(p, z), w.pt(p, z+height), .25, STEEL, 4 if m.detail else 3)
    if m.detail:
        for i in range(bays):
            for j in (1, 2, 3):
                m.beam(w.pt(w.length*(i+j/4)/bays, z), w.pt(w.length*(i+j/4)/bays, z+2.9), .06, "7c8987", 3)
    m.light(*w.xy(w.length/2, 1), z+3.8, 12, "ffd9a0")


def entries(m):
    # Home plate gate, under a long raised blade.
    blade = [(-282, 70), (-273.5, 64), (-251, 87), (-248.5, 113)]
    plate(m, blade, 26.1, 1)
    for x, y in ((-271, 72), (-262, 81), (-261, 90)):
        m.beam((*S((x, y))[0], STREET), (*S((x, y))[0], 25.2), .42, STEEL, 6 if m.detail else 3)
    gate(m, (-259, 95), (-260, 70), bays=6)
    # The southwest stair tower, its bridge and the second pointed canopy.
    tower = S((-181, -28), (-161, -46.5), (-154, -37), (-151, -31.5), (-166, -20))
    m.prism(tower, STREET, 34.2, STONE, cap="ddd9ce")
    w = m.wall(tower[0], tower[1])
    w.panel(w.length*.5, 13, w.length*.55, 17, GLASS, .08)
    for i, z in enumerate((14, 19.4, 24.8)):
        w.panel(w.length*(.36+.14*i), z, 3, 2.6, warm("867859"), .14)
    if m.detail:
        for i in range(6):
            bar(w, w.length*(.225+.11*i), 13, .22, 17, STEEL, .2)
        for z in (17.8, 23.2, 28.6):
            bar(w, w.length*.5, z, w.length*.55, .4, WHITE, .22)
        m.box(*S((-167, -31))[0], 34.2, 6, 4, 1.3, "b9bbb6", -.7)
    link = [(-178, -33.5), (-199, -54.5), (-190, -62), (-167.5, -42)]
    plate(m, link, 19.1, .7)
    plate(m, link, 14.8, .8, "b9b4a6", PANEL)
    a, b = S((-199, -54.5), (-178, -33.5))
    c, d = S((-167.5, -42), (-190, -62))
    for p, q in ((b, a), (d, c)):
        outward(m, p, q, 14.8, 18.4, clear_glass("9fc4c8"))
    m.beam((*S((-186, -49.5))[0], 0), (*S((-186, -49.5))[0], 14), .8, CONCRETE, 6 if m.detail else 4)
    plate(m, [(-160.5, -46.5), (-137.5, -70), (-128.5, -65), (-142.5, -36.5), (-153, -36.5)], 16.2, .8)
    for x, y in ((-136, -64), (-148, -52), (-142, -47)):
        m.beam((*S((x, y))[0], 0), (*S((x, y))[0], 15.5), .4, STEEL, 6 if m.detail else 3)
    gate(m, (-153, -45), (-137, -44), bays=5)
    # Plaza gate in right field.
    gate(m, (-60, -21), (-60, 7), height=5, bays=8)


def club_wing(m):
    """Glass restaurant wing below the southern canopy tip."""
    prow = [(-123, -38.5), (-104, -42), (-85, -42), (-70, -30.5), (-71.5, -28.3), (-86, -23.5), (-97, -19), (-104, -15.5)]
    body = S((-123, -36.5), (-104, -39.5), (-88, -39.5), (-77, -31), (-86, -25.5), (-97, -21), (-103, -18))
    m.prism(body, STREET, 13.6, STONE, cap=False)
    m.prism(body, 13.6, 24.3, GLASS, cap=False)
    plate(m, prow, 25.3, 1)
    strip = S((-122, -36.5), (-104, -39.8), (-84, -39.8), (-84, -37.6), (-104, -37.4), (-121, -34.4))
    m.prism(strip, 25.3, 27.6, PANEL, cap=ROOF)
    lights = {0: (1, 4), 1: (0, 3), 2: (2,), 4: (1,), 5: (1,)}
    for i, w in enumerate(m.walls(body)[:-1]):
        n = max(2, round(w.length/3.2))
        for j in lights.get(i, ()):
            if j < n:
                w.panel(w.length*(j+.5)/n, 14.3+(j % 3)*3.55, w.length/n-.4, 2.8, warm("8f8265"), .07)
        if m.detail:
            for j in range(n+1):
                bar(w, w.length*j/n, 13.6, .18, 10.7, STEEL, .12)
            for z in (17.2, 20.8):
                bar(w, w.length/2, z, w.length, .4, WHITE, .16)


def corner_building(m):
    """Stone, glass and roof deck block between the bowl and the left field stands."""
    foot = S((-107.5, 150.8), (-88.5, 169.5), (-85.5, 175), (-89, 182), (-99.5, 195), (-121, 200), (-133, 199), (-131, 173))
    m.prism(foot, 0, 14.5, STONE, cap=False)
    m.prism(foot, 14.5, 27.6, GLASS, cap=False)
    plate(m, [(-107.6, 150.4), (-86.5, 170.5), (-84.5, 176), (-88, 182.5), (-98, 197), (-106, 207), (-139.5, 201), (-139, 190), (-131.5, 173.5)],
          28.6, 1, "e4e1d8")
    m.prism(S((-109.5, 160.5), (-103.5, 166.5), (-102, 176), (-109, 185), (-118, 188.5), (-127, 180)), 28.6, 33, PANEL, cap=ROOF)
    m.prism(S((-98.5, 165.5), (-88.5, 171), (-90, 178), (-99.5, 179)), 28.6, 36.4, PANEL, cap="d6d5cc")
    # Blank roof sign. The real frame carries a sponsor name, left out here.
    sign = m.wall(*S((-121, 180.5), (-106.5, 166.5)))
    n = sign.length
    sign.box(n/2, 36.6, n*.94, .3, 1.7, glow("f0745c"))
    for i in range(6):
        sign.box(n*(i+.5)/6, 33 if 0 < i < 5 else 28.6, .22, .3, 6 if 0 < i < 5 else 10.4, STEEL)
    walls = m.walls(foot)
    for k, rooms in ((0, (1, 4)), (1, (0,)), (2, (1,)), (3, (0, 3)), (4, (2,)), (5, (1,)), (7, (2, 5))):
        w = walls[k]
        c = max(2, round(w.length/3.6))
        for j in rooms:
            if j < c:
                w.panel(w.length*(j+.5)/c, 15.2+(j+k) % 3*4.2, w.length/c-.5, 3, warm("8c8066"), .07)
        if m.detail:
            for j in range(c+1):
                bar(w, w.length*j/c, 14.5, .2, 13.1, STEEL, .12)
            for z in (14.4, 18.7, 22.9):
                bar(w, w.length/2, z, w.length, .5, WHITE, .16)
    # Balconies overlook the left field corner.
    w = walls[7]
    for z in (14.2, 19.6, 24.6):
        w.box(w.length*.55, z, w.length*.78, 3, .4, PANEL, 1.3)
    if m.detail:
        for i in range(7):
            w.box(w.length*(.18+.12*i), 28.6, .08, .08, 1.1, STEEL, -.3)
        for i in range(4):
            x, y = along((-124, 176), (-112, 163), i/3)
            m.box(*S((x+2, y-2))[0], 28.7, 1.4, 1.4, .8, DEEP, pi/4)
    # The round white pavilion roof beside the north gate.
    disc = S((-124, 207.5))[0]
    k = 20 if m.detail else 12
    ring = [(disc[0]-11+13*cos(tau*i/k), disc[1]+3+11*sin(tau*i/k)) for i in range(k)]
    m.prism(ring, 13.2, 14.2, WHITE, cap=ROOF, bottom=True)
    m.prism([(disc[0]-11+10*cos(tau*i/8), disc[1]+3+8*sin(tau*i/8)) for i in range(8)], 0, 13.2, GLASS, cap=False)
    gate(m, (-152, 205), (-170, 199), bays=4)


# --- outfield --------------------------------------------------------------

LEFT = S((-59.5, 99), (-65.5, 109.5), (-72, 119.5), (-80, 127), (-104, 148.3))
LEFT_BACK = S((-42, 101), (-47.5, 111.5), (-55.5, 126), (-65.5, 142), (-88.5, 164.5))
RIGHT = S((-80, 32.5), (-73, 44.5), (-65.5, 56), (-60, 64))
RIGHT_BACK = S((-73.5, 25), (-61.5, 37), (-50.5, 48.5), (-41.5, 58.5))


def stands(m, front, back, tiers, wall):
    ends = len(front)-2
    for i, (a, b, c, d) in enumerate(zip(front, front[1:], back, back[1:])):
        def pos(t):
            return along(a, c, t), along(b, d, t)
        inward(m, a, b, 0, wall, DEEP)
        # Seats under the overhang.
        p = pos(.36)
        tread(m, a, b, *p, wall, 8.6, seats(DEEP))
        inward(m, *p, 8.6, 13, VOID)
        for (s, t, z, h) in tiers:
            f, g = pos(s), pos(t)
            inward(m, *f, z-1.7, z, PANEL)
            tread(m, *f, *g, z, h, seats(GREEN))
            aisles(m, *f, *g, z, h, 7, lift=.42)
            if m.detail:
                m.beam((*f[0], z+.8), (*f[1], z+.8), .07, STEEL, 3)
        inward(m, *[along(x, (0, 0), .002) for x in pos(tiers[0][0])], 11.75, 12.5, display("5588a8"))
        s, t = tiers[0][0], tiers[1][0]
        under(m, *pos(s), *pos(t+.02), 11.3, 11.3, VOID)
        top = tiers[-1][3]
        outward(m, c, d, 0, top+1, PANEL)
        inward(m, c, d, top, top+1, PANEL)
        for k, (p, q) in enumerate(((a, c), (b, d))):
            if (k == 0 and i == 0) or (k == 1 and i == ends):
                for (s, t, z, h) in tiers:
                    x, y = along(p, q, s), along(p, q, t)
                    pts = [(*x, 11), (*y, 11), (*y, h), (*x, z)]
                    m.quad(*(pts if k else pts[::-1]), PANEL)


def left_field(m):
    stands(m, LEFT, LEFT_BACK, ((.04, .34, 13, 16), (.36, 1, 19, 27)), 3.4)
    # Brick service range along the light rail street.
    deck = S((-36, 102.5), (-33, 116), (-49, 138), (-59, 147), (-83.5, 170), (-88.5, 164.5), (-65.5, 142),
             (-55.5, 126), (-47.5, 111.5), (-42, 101))
    m.prism(deck, 0, 19.8, ashlar("a9775a"), cap="d8d3c6")
    for a, b in list(zip(deck, deck[1:]))[:4]:
        w = m.wall(a, b)
        w.panel(w.length/2, 9.6, w.length*.8, 2.8, VOID, .06)
        if m.detail:
            w.box(w.length/2, 13.4, w.length, .3, .5, "d9c8a8", .08)
            for j in range(3):
                w.panel(w.length*(j+.5)/3, 15, w.length/4, 2.4, "8f634b", .06)
    # A line of flagpoles over the upper seats. The pennants are plain.
    for i in range(10):
        x, y = along(LEFT_BACK[4], LEFT_BACK[3], (i+.4)/10)
        m.beam((x, y, 27), (x, y, 34.6), .1, WHITE, 4 if m.detail else 3)
        tint = ("d95a50", "4f78a5", "efe7d5")[i % 3]
        for q in ((0, 1, 2, 3), (3, 2, 1, 0)):
            c = [(x, y, 34.3), (x+1.7, y-.7, 34.1), (x+1.7, y-.7, 33.1), (x, y, 33.2)]
            m.quad(*[c[k] for k in q], tint)


def board(m, a, b, z, h, paint, depth=1.2):
    """Screen on the field side of a cabinet, with metal siding on the street."""
    w = m.wall(*S(a, b))
    w.box(w.length/2, z, w.length, depth, h, metal("c9c4ba"))
    w.panel(w.length/2, z+.6, w.length-1.2, h-1.2, paint, depth/2+.06)
    return w


def scoreboard(m):
    # Field side is to the right of each wall, walking north to south reversed.
    p, q = (-58.3, 139), (-43.3, 109)
    w = board(m, p, q, 31.2, 17.3, display("2d5570"), 1.8)
    n = w.length
    for r, s in (((-65.8, 146.2), (-59, 140.4)), ((-42.8, 107.4), (-38, 99.6))):
        side = board(m, r, s, 31, 17.4, display("7b4652"), 1.4)
        side.panel(side.length/2, 39.6, side.length-1.2, .5, metal("c9c4ba"), .86)
    # Abstract blocks stand in for line scores and replay video.
    w.panel(n*.33, 36.2, n*.5, 10.6, display("86b6a4"), 1.05)
    w.panel(n*.33, 36.2, n*.17, 7, display("e8c48f"), 1.12)
    for i in range(6):
        w.panel(n*.79, 45.3-i*1.75, n*.31, 1.05, display("d9e4df" if i % 2 else "71a7c9"), 1.05)
    for i in range(9):
        w.panel(n*(.1+.1*i), 33, n*.07, 1.6, display("f0d58d" if i % 4 == 0 else "b8cbd0"), 1.05)
    # Exposed frame, lighting truss and service masts.
    k = 5 if m.detail else 3
    for i in range(4):
        s = n*(.02+.32*i)
        m.beam(w.pt(s, 19.8, -1.7), w.pt(s, 62.2, -1.7), .5, STEEL, k)
        for t in (-1, 1):
            if 0 <= s+t*3.2 <= n:
                m.beam(w.pt(s+t*3.2, 48.5, -1.7), w.pt(s, 56.2, -1.7), .24, STEEL, k)
        m.beam(w.pt(s, 20, -6.3), w.pt(s, 44, -1.8), .34, STEEL, k)
    for z in (56.2, 59.4):
        w.box(n/2, z, n*1.03, 2, .4, STEEL, -1)
        for i in range(16):
            w.panel(n*(i+.5)/16, z+.65, n/16*.68, 1.9, glow("fff6db"), -.1)
        w.box(n/2, z+.5, n, .3, 2.2, "87908f", -.35)
    w.box(n/2, 61.9, n*1.03, .3, .3, STEEL, -.4)
    m.beam((*S((-45, 119))[0], 48), (*S((-45, 119))[0], 64.8), .13, STEEL, 4 if m.detail else 3)
    # Blank stand-in for the team script.
    w.box(n*.5, 50.2, 13, .5, 4.4, glow("d8685e"), -.8)
    w.panel(n*.5, 50.7, 12, 3.4, washed("f7efe0"), -.5)
    if m.detail:
        back = m.wall(*S(q, p))
        for i in range(1, 9):
            bar(back, n/2, 31.2+i*1.9, n, .14, "b2ada3", .96)
        for i in range(12):
            u, v = n*i/12, n*(i+1)/12
            m.beam(w.pt(u, 56.6, -1.7), w.pt(v, 59.4, -1.7), .1, STEEL, 3)
            m.beam(w.pt(u, 59.8, -1.7), w.pt(v, 61.9, -1.7), .1, STEEL, 3)


def centre_field(m):
    foot = S((-59, 78), (-60, 64.8), (-38.5, 65), (-38, 80), (-22, 94.5), (-21.5, 103), (-31, 106), (-41.5, 101), (-58.5, 98.3), (-57, 90))
    # Black hitters' background, a planted sill and the bars above it.
    m.prism(foot, 0, 16.6, "33403c", cap=pavers("c5bba7"))
    m.prism(S((-52, 66), (-38.6, 66), (-38.2, 80), (-26, 91.5), (-32, 101), (-41, 99.5), (-50, 90)), 16.6, 19.8, STONE, cap="ddd8cb")
    for a, b in ((foot[2], foot[3]), (foot[3], foot[4]), (foot[4], foot[5]), (foot[5], foot[6])):
        w = m.wall(a, b)
        w.panel(w.length/2, 0, w.length, 16.6, STONE, .05)
        w.panel(w.length/2, 9.4, w.length*.6, 3.2, glass("3b5055"), .1)
        w.panel(w.length*.35, 13.6, w.length*.2, 1.6, warm("8a7d62"), .1)
    m.prism(S((-31, 97.5), (-24, 97.5), (-21.8, 102.5), (-29.5, 105)), 16.6, 24.2, STONE, cap="d9d5ca")
    # Outline sign frame. The licensed cartoon is replaced by a plain shield.
    x, y = S((-43.5, 77))[0]
    for t in (-6, -2, 2, 6):
        m.beam((x+2.2, y+t, 19.8), (x+2.2, y+t*.8, 34), .2, STEEL, 4 if m.detail else 3)
    shield = [(-6.6, 23), (6.6, 23), (7, 29), (5.4, 34.2), (0, 36.4), (-5.4, 34.2), (-7, 29)]
    for off, k, tint in ((0, 1, glow("d5574f")), (.18, .88, washed("f3eee2"))):
        pts = [(x-off, y-u*k, 29.6+(z-29.6)*k) for u, z in shield]
        for i in range(1, len(pts)-1):
            m.tri(pts[0], pts[i], pts[i+1], tint)
    pts = [(x+.3, y+u, z) for u, z in shield]
    for i in range(1, len(pts)-1):
        m.tri(pts[0], pts[i], pts[i+1], "9ea6a4")
    if m.detail:
        for z in (21.5, 25.5, 29.5, 33):
            m.beam((x+2.2, y-6, z), (x+2.2, y+6, z), .13, STEEL, 4)
        for i in range(7):
            m.box(*S((-54.7+.3*i, 68+3.4*i))[0], 16.6, 1.5, 2.3, .8, DEEP)
    gate(m, (-37, 82), (-24, 93.5), z=9.1, bays=4)


def right_field(m):
    stands(m, RIGHT, RIGHT_BACK, ((.04, .36, 13, 16), (.38, 1, 17.4, 23)), 7)
    w = m.wall(RIGHT[3], RIGHT[2])
    for i, (p, q) in enumerate(zip(RIGHT[::-1], RIGHT[::-1][1:])):
        if i < 2:
            w = m.wall(p, q)
            w.panel(w.length/2, 2.6, w.length*.86, 3, display("416b75"), .08)
    # Signs and the second screen follow the back of the bleachers.
    w = m.wall(*S((-41, 59.5), (-73.5, 24.5)))
    n = w.length
    w.box(n*.47, 23.8, n*.9, 1.3, 9.5, "9b5c48", -.7)
    w.panel(n*.29, 27.5, n*.46, 4.6, "38464c", .02)
    for i in range(4):
        w.panel(n*(.115+.116*i), 27.9, n*.1, 3.8, display(("4a7290", "8b4a48", "51708e", "6b7f8c")[i]), .06)
    w.panel(n*.72, 24.8, n*.32, 8, display("39688a"), .03)
    for i in range(7):
        w.panel(n*.72, 25.5+i, n*.28, .5, display("b7d3df"), .08)
    # Tall illuminated corner beacon, without its lettering.
    x, y = S((-73, 21.8))[0]
    m.box(x, y, STREET, 2.6, 2.6, 30, metal("4a5358"), -pi/4)
    face = m.wall((x+.5, y+3), (x-3, y-.5))
    for i in range(9):
        m.box(x, y, 14+i*2.7, 2.75, 2.75, 1.9, display("5d8fd0" if i % 2 else "cfe0ee"), -pi/4)


def build(m):
    podium(m)
    field(m)
    dugouts(m)
    bowl(m)
    canopy(m)
    facade(m)
    entries(m)
    club_wing(m)
    corner_building(m)
    left_field(m)
    scoreboard(m)
    centre_field(m)
    right_field(m)
    for x, y, r in ((-150, 78, 46), (-120, 110, 42), (-120, 48, 42), (-86, 80, 44)):
        m.light(*S((x, y))[0], 9, r, "e9efd8")
    for i in range(3, len(BOWL)-2, 5):
        w = BOWL[i]["W"]
        m.light(w[0]*1.04, w[1]*1.04, STREET+4, 13, "ffc98a")
    # Shared 24 mm steps keep the file small and stay below the smallest gap.
    m.faces = [(*(tuple(round(q/.024)*.024 for q in p) for p in f[:3]), f[3]) for f in m.faces]
