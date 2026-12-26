"""Eros Cinema in the Cambata Building, Churchgate, 1938.

The origin is the tower axis. The entrance faces the junction on the negative
Y side. Two office wings spread back from it, one along Jamshedji Tata Road
(positive X) and one along Maharshi Karve Road, with the auditorium between.
"""
from math import cos, pi, sin, tau

from art import circle, glass, metal, shingle, warm, washed

# Wings: outer front corner, axis, depth and length.
CX, CY = 15.5, -1.0
UX, UY = .312, .950
DEPTH = 9.5
LENGTH = {1: 59.5, -1: 43.5}


def at(side, s, t):
    """Metres along a wing from its front, and in from its street face."""
    return side*(CX+s*UX-t*UY), CY+s*UY+t*UX


def turn(side, ring):
    ring = [at(side, *p) for p in ring]
    return ring if side > 0 else ring[::-1]


PLACE = dict(
    name="Eros Cinema", at=[72.827995, 18.9321934], angle=160,
    group="attraction", view=[2, 12, 13, 19.05, 60, 168], detail=60,
    replace=[[(-6.2, -9.3), (6.2, -9.3), at(1, 0, 0), at(1, LENGTH[1], 0),
              at(1, LENGTH[1], DEPTH), (17.1, 34.8), (-17.1, 34.8), at(-1, LENGTH[-1], DEPTH),
              at(-1, LENGTH[-1], 0), at(-1, 0, 0)]],
    lot=dict(ground=[(-7.6, -12.6), (7.6, -12.6), at(1, -1.6, -1.6), at(1, LENGTH[1]+.2, -1.6),
                     at(1, LENGTH[1]+.2, DEPTH+.2), (17.3, 35.8), (-17.3, 35.8),
                     at(-1, LENGTH[-1]+.2, DEPTH+.2), at(-1, LENGTH[-1]+.2, -1.6), at(-1, -1.6, -1.6)], surface="plaza"),
)

CREAM = washed("e9dcae")
PALE = washed("f3e9c8")
GLOW = washed("efe2b4")
RED = washed("7d2c2f")
BAND = washed("93393a")
DEEP = washed("5f2326")
FRAME = "e8e8e0"
ROOF = shingle("5d5852")
DECK = "a7a294"
SILVER = metal("b9bdbd")
IRON = metal("3b3a3a")
DARK = glass("394853")
ROOM = warm("4b5761")
SHUTTER = "8d8a82"
BLANK = "d9d6cb"

BASE, FLOOR, TOP = 5.6, 3.45, 19.4
EAVE, RIDGE = 22.15, 23.5
TIERS = (25.9, 31.0, 35.8, 39.7, 43.8)
TURN = -pi/2-pi/8                  # puts one octagon face on the entrance


def busy(*key):
    """The same few occupied rooms at both detail levels."""
    n = 17
    for k in key:
        n = (n*31+k*7+11) % 9973
    return n % 100 < 17


def pane(m, w, s, z, width, h, on, out=.05, bars=1):
    if m.detail:
        w.panel(s, z-.07, width+.16, h+.14, FRAME, out)
        w.panel(s, z, width, h, ROOM if on else DARK, out+.03)
        for i in range(1, bars+1):
            w.panel(s-width/2+width*i/(bars+1), z, .07, h, FRAME, out+.05)
        w.panel(s, z-.3, width+.2, .22, BAND, out+.02)
    else:
        w.panel(s, z, width, h, ROOM if on else DARK, out+.03)


def outline(e, length, n, back=0):
    """Wing outline grown by e, with its rounded street corner."""
    r = 3.2+e
    arc = [(r-e-r*cos(a), r-e-r*sin(a)) for a in (pi/2*i/n for i in range(n+1))]
    return [(-e, DEPTH+back)]+arc+[(length+e, -e), (length+e, DEPTH+back)]


def bow(s, reach, width, n):
    """A shallow projecting bay with rounded ends."""
    r = reach
    left = [(s-width/2+r*(1-cos(a)), -r*sin(a)) for a in (pi/2*i/n for i in range(n+1))]
    right = [(2*s-x, y) for x, y in left[::-1]]
    return left+right


# Kind, centre along the wing, width. The sequence follows the street front.
FRONT = [("pair", 4.7, 0), ("pair", 8.3, 0), ("pair", 11.7, 0), ("bow", 16.0, 5.0),
         ("pair", 20.2, 0), ("flat", 26.0, 7.6), ("pair", 31.8, 0), ("flat", 37.6, 7.6),
         ("pair", 43.4, 0), ("bow", 47.6, 5.0), ("pair", 51.8, 0), ("flat", 55.9, 4.6)]
SHORT = FRONT[:7]+[("bow", 36.0, 5.0), ("pair", 40.4, 0)]


def wing(m, side):
    length, n = LENGTH[side], 6 if m.detail else 2
    k = 0 if side > 0 else 40
    ring = lambda e, back=0: turn(side, outline(e, length, n, back))
    street = [at(side, 0, 0), at(side, length, 0)]
    rear = [at(side, length, DEPTH), at(side, 0, DEPTH)]
    if side < 0:
        street, rear = street[::-1], rear[::-1]
    face, back = m.wall(*street), m.wall(*rear)
    S = (lambda s: s) if side > 0 else (lambda s: length-s)

    m.prism(ring(0), 0, 4.65, RED, cap=False)
    m.prism(ring(1.5), 4.65, BASE, PALE, bottom=True)
    if m.detail:
        m.prism(ring(1.56), 5.28, 5.45, BAND, cap=False)
    m.prism(ring(0), BASE, TOP, CREAM, cap=False)
    m.prism(ring(.09), TOP, TOP+.95, BAND, PALE)
    m.prism(ring(-.35), TOP+.95, EAVE, DARK, cap=False)
    m.prism(ring(1.25), EAVE, EAVE+.28, PALE, bottom=True, cap=False)
    eave, ridge = outline(1.25, length, n), []
    for s, t in eave:
        ridge.append((min(max(s, 4.2), length-4.2), 4.75+(t-4.75)*.06))
    m.prism(turn(side, eave), EAVE+.28, RIDGE, ROOF, roof=turn(side, ridge))

    # Mullions and occupied rooms in the set-back top storey.
    bays = int((length-5)/2.9)
    for i in range(bays):
        s = 5+2.9*i
        if m.detail:
            face.box(S(s), TOP+.95, .42 if i % 3 else .8, .3, EAVE-TOP-.95, CREAM, -.3, top=False)
        if busy(k, i, 9):
            face.panel(S(s+1.45), TOP+1.1, 1.8, .92, ROOM, -.3)

    for j, (kind, s, width) in enumerate(FRONT if side > 0 else SHORT):
        if kind == "bow":
            shape = lambda e: turn(side, bow(s, 1.45+e, width+2*e, 4 if m.detail else 2))
            m.prism(shape(-.12), BASE, TOP-.1, DARK, cap=False)
            for f in range(5):
                z = BASE+f*FLOOR
                m.prism(shape(0), z-(.25 if f else 0), z+(1.0 if f < 4 else .1), CREAM, bottom=f > 0)
                if m.detail:
                    if f:
                        m.prism(shape(.4), z-.55, z-.35, BAND, PALE, bottom=True)
                    if f < 4:
                        for u in (-1.6, -.8, 0, .8, 1.6):
                            face.panel(S(s+u), z+1, .09, 2.1, FRAME, 1.4)
                        face.panel(S(s), z+2.35, 3.2, .09, FRAME, 1.41)
                if f < 4 and busy(k, j, f):
                    face.panel(S(s-.8), z+1.1, 1.42, 1.7, ROOM, 1.38)
            continue
        for f in range(4):
            z = BASE+f*FLOOR
            if kind == "pair":
                for i, u in enumerate((-.72, .72)):
                    on = busy(k, j, f, i)
                    if m.detail or on:
                        pane(m, face, S(s+u), z+1, .84, 1.75, on)
                if not m.detail and not (busy(k, j, f, 0) or busy(k, j, f, 1)):
                    face.panel(S(s), z+1, 2.1, 1.75, DARK, .06)
            else:
                face.panel(S(s), z+1, width-.7, 1.75, DARK, .07)
                parts = round(width/1.5)
                step = (width-.7)/parts
                for i in range(parts):
                    u = -(width-.7)/2+step*(i+.5)
                    if busy(k, j, f, i):
                        face.panel(S(s+u), z+1.05, step-.14, 1.62, ROOM, .1)
                    if m.detail:
                        face.panel(S(s+u-step/2), z+1, .1, 1.75, FRAME, .12)
                if m.detail:
                    face.box(S(s), z-.1, width, .95, 1.05, CREAM, .47)
                else:
                    face.panel(S(s), z-.1, width, 1.05, CREAM, .9)
                    m.quad(face.pt(S(s)-width/2, z+.95, .9), face.pt(S(s)+width/2, z+.95, .9),
                           face.pt(S(s)+width/2, z+.95), face.pt(S(s)-width/2, z+.95), PALE)
                if m.detail:
                    face.box(S(s), z+2.86, width+.3, .8, .14, BAND, .4, top=PALE)
        if kind == "pair" and m.detail:
            for u in (-1.42, 0, 1.42):
                face.box(S(s+u), BASE, .3, .3, TOP-BASE, PALE, .06, top=False)

    # Shops below the long ledge. A few are open at night.
    shops = int((length-5)/5.4)
    for i in range(shops):
        s = 6.6+5.4*i
        open_ = busy(k, i, 21) or i % 4 == 1
        face.panel(S(s), .35, 4.1, 3.3, (warm("7b6d58") if open_ else SHUTTER), .05)
        if m.detail:
            face.box(S(s-2.7), 0, .75, .5, 4.6, DEEP, .15, top=False)
            face.panel(S(s), 3.7, 4.3, .55, BLANK, .1)
            for z in (1.1, 1.9, 2.7):
                face.panel(S(s), z, 4.1, .06, IRON, .08)
        if open_:
            m.light(*face.xy(S(s), 1.8), 2.6, 5.5, "ffc98a")

    # The yard side is plainer.
    for i in range(int((length-6)/5.2)):
        for f in range(4):
            on = busy(k, i, f, 33)
            if m.detail or on:
                back.panel(length-S(5+5.2*i), BASE+f*FLOOR+1, 2.3, 1.6, ROOM if on else DARK, .05)

    # The angled end beside the tower, and the plain end by the next lot.
    end = m.wall(*turn(side, [(0, DEPTH), (0, 3.2)]))
    stop = m.wall(*turn(side, [(length, 0), (length, DEPTH)]))
    for f in range(4):
        z = BASE+f*FLOOR+1
        pane(m, end, end.length/2+side*1.6, z, .95, 1.75, busy(k, f, 41))
        if m.detail:
            for s in (2.8, 6.7):
                pane(m, stop, s, z, 1.2, 1.7, busy(k, f, int(s), 43))

    # Stair head and mast over the first bay window.
    a = m.wall(at(side, 0, 0), at(side, length, 0)).angle
    x, y = at(side, 21, 4.75)
    m.box(x, y, 22.4, 4.6, 5.2, 2.5, CREAM, a)
    m.box(x, y, 24.9, 5.4, 6, .28, BAND, a, top=DECK)
    x, y = at(side, 27, 4.75)
    m.beam((x, y, 23.2), (x, y, 27), .07, IRON, 4)
    for s in (34, 40) if side > 0 else (33,):
        x, y = at(side, s, 7.4)
        m.column(x, y, 22.6, 1.0, 1.9, "4a4d4d", 8)


def ziggurat(m):
    def tier(r, z, top, tint, cap=PALE):
        m.prism(circle(0, 0, r, 8, TURN), z, top, tint, cap)

    def fins(count, r, z, top, w, d, tint=GLOW, skip=0):
        for i in range(count):
            a = TURN+tau*i/count
            if skip and i % skip == 0:
                continue
            m.box(r*cos(a), r*sin(a), z, d, w, top-z, tint, a, bottom=False)

    # Lower tier with three windows in each street face.
    r = 8.2
    tier(r, 0, TIERS[0]-.45, GLOW)
    faces = m.walls(circle(0, 0, r, 8, TURN))
    for i, w in enumerate(faces):
        mid = w.length/2
        w.panel(mid, 23.95, w.length-1.2, 1.15, BAND, .06)
        for u in (-.95, .95):
            w.box(mid+u, 12.4, .42, .5, 13.2, GLOW, .1)
        if m.detail:
            for z in (24.25, 24.65):
                w.panel(mid, z, w.length-1.2, .09, DEEP, .08)
        if i in (3, 4, 5):
            continue
        for f in range(2, 5):
            for j, u in enumerate((-1.9, 0, 1.9)):
                on = busy(i, f, j, 51)
                pane(m, w, mid+u, BASE+f*FLOOR+1, 1.05, 1.85, on)
    fins(8, r-.25, 5.6, TIERS[0]+.35, 1.75, .95)

    # Hexagon tier.
    r = 5.55
    tier(r, TIERS[0]-.45, TIERS[1]-.35, GLOW)
    for i, w in enumerate(m.walls(circle(0, 0, r, 8, TURN))):
        mid = w.length/2
        w.panel(mid, 29.45, w.length-1, 1.05, BAND, .06)
        for grow, tint, out in ((1, BAND, .07), (.7, PALE, .1)):
            ring = [w.pt(mid+a*grow, 28.05+b*grow, out) for a, b in
                    ((-.3, -.78), (.3, -.78), (.52, 0), (.3, .78), (-.3, .78), (-.52, 0))]
            for p, q in zip(ring[1:], ring[2:]):
                m.tri(ring[0], p, q, tint)
        if m.detail:
            w.panel(mid, 25.65, 1.0, .95, ROOM if busy(i, 61) else DARK, .06)
    fins(8, r-.15, TIERS[0]-.45, TIERS[1]+.4, 1.25, .85)

    # Ribbed tiers and the banded drum.
    r = 3.4
    tier(r, TIERS[1]-.35, TIERS[2]-.4, GLOW)
    for i, w in enumerate(m.walls(circle(0, 0, r, 8, TURN))):
        w.panel(w.length/2, 34.1, w.length, 1.0, BAND, .05)
        if m.detail:
            w.panel(w.length/2+.6, 31.75, .6, .6, DARK, .05)
    fins(16 if m.detail else 8, r-.12, TIERS[1]-.35, TIERS[2]+.2, .62, .6)
    r = 2.25
    n = 16 if m.detail else 8
    m.column(0, 0, TIERS[2]-.4, r, TIERS[3]-TIERS[2]+.4, GLOW, n, cap=PALE)
    fins(12 if m.detail else 8, r, TIERS[2]-.4, TIERS[3]-.05, .5, .55)
    levels = [(39.65, 2.2, BAND), (40.75, 2.02, GLOW), (41.6, 2.0, BAND),
              (42.2, 1.88, GLOW), (43.0, 1.8, BAND), (TIERS[4], 1.62, None)]
    n = 20 if m.detail else 8
    for (z, r, tint), (top, upper, _) in zip(levels, levels[1:]):
        m.column(0, 0, z, r, top-z, tint, n, upper=upper, cap=False)
        if m.detail and tint is BAND:
            m.column(0, 0, z+.18, r+.1, .16, BAND, n)
    m.cap(circle(0, 0, 1.62, n), TIERS[4], BAND)
    m.beam((0, 0, TIERS[4]), (0, 0, 46.2), .06, IRON, 4)
    for x, y in ((0, -9), (8, -5), (-8, -5)):
        m.light(x, y, 15, 9, "ffdb92")


def entrance(m):
    # Low shoulders fill the corners between the red bay and both wings.
    front = [(-12.2, -2.6), (-10.2, -5.9), (-6.6, -8.2), (6.6, -8.2), (10.2, -5.9), (12.2, -2.6),
             (9, 3), (-9, 3)]
    # The shop front and ledge run on around the angle to the wings.
    ground = [(-14.2, -1.9), (-10.4, -5.9), (-6.6, -8.2), (6.6, -8.2), (10.4, -5.9),
                        (14.2, -1.9), (12, 3), (-12, 3)]
    m.prism(ground, 0, 4.65, RED, cap=False)
    m.prism(front, BASE, 12.5, CREAM, DECK)
    grown = [(x*1.012, y*1.02) for x, y in front]
    m.prism(grown, 12.3, 12.62, BAND, DECK, bottom=m.detail)
    ledge = [(x*1.1, y*1.13) for x, y in ground]
    m.prism(ledge, 4.65, BASE, PALE, bottom=True)
    for side in (-1, 1):
        a, b = (side*6.6, -8.2), (side*10.2, -5.9)
        w = m.wall(a, b) if side > 0 else m.wall(b, a)
        for f in range(2):
            for i, u in enumerate((-.95, .95)):
                pane(m, w, w.length/2+u, BASE+f*FLOOR+1, .95, 1.8, busy(side+3, f, i, 71))
        w.panel(w.length/2, .5, 2.3, 3.2, warm("83735a"), .06)
        if m.detail:
            w.panel(w.length/2, 3.75, 2.6, .4, BLANK, .1)

    # Stepped sandstone frontispiece.
    for half, y, top in ((6.0, -8.5, 8.6), (5.25, -8.75, 11.1), (4.5, -9.0, 13.7), (3.75, -9.3, 16.6)):
        m.box(0, (y-6)/2, BASE-.9, 2*half, -6-y, top-BASE+.9, RED, bottom=False)
        if m.detail:
            m.box(0, (y-6)/2, top-.35, 2*half+.18, -5.82-y, .2, DEEP, top=False)
    w = m.wall((-3.75, -9.3), (3.75, -9.3))
    for f, z in enumerate((9.4, 12.6)):
        for i, u in enumerate((-1.85, 0, 1.85)):
            pane(m, w, 3.75+u, z, 1.05, 1.8 if f else 1.1, busy(f, i, 82))
    for u in (-2.8, -.93, .93, 2.8):
        m.box(u, -9.35, 8.9, .5, .42, 8.3, RED, bottom=False)
    # Blank panels where the letters and the film poster hang.
    w.box(3.75, 15.05, 6.5, .22, 1.25, BLANK, .42)
    w.box(3.75, 6.15, 8.4, .3, 2.75, IRON, .3)
    w.panel(3.75, 6.35, 8, 2.35, "c6c3b8", .48)

    # Ribbed silver canopy with rounded ends on two banded columns.
    n = 6 if m.detail else 3
    def canopy(e):
        r = 2.6+e
        right = [(4.6+r*sin(a), -9.8-r*cos(a)) for a in (pi/2*i/n for i in range(n+1))]
        return [(-x, y) for x, y in right[::-1]]+right+[(7.2+e, -7), (-7.2-e, -7)]
    for i in range(4):
        z = 4.5+.37*i
        m.prism(canopy(-.66+.22*i), z, z+.37, SILVER, DECK if i == 3 else False, bottom=True)
    for x in (-4.7, 4.7):
        m.column(x, -10.3, 0, .72, 4.5, RED, 14 if m.detail else 6, cap=False)
        if m.detail:
            for z in (.7, 1.0, 1.3, 2.1, 2.4, 2.7, 3.5, 3.8, 4.1):
                m.column(x, -10.3, z, .77, .12, PALE, 14)
    door = m.wall((-3.9, -8.35), (3.9, -8.35))
    door.panel(3.9, .3, 7.6, 3.9, DARK, .04)
    for i in range(4):
        door.panel(1.05+1.9*i, .4, 1.65, 2.9, warm("9b7c4e"), .1)
        if m.detail:
            door.box(2+1.9*i, .3, .1, .12, 3.9, metal("b08d55"), .14)
    if m.detail:
        for i in range(2):
            m.box(0, -9.4+.25*i, .02+.13*i, 7.6, 2-.5*i, .13, "dcdad2", bottom=False)
    m.light(0, -10.2, 3.6, 9, "ffcf8f")


def auditorium(m):
    """Simple estimated roof in the yard, mostly hidden by the wings."""
    hall = [(-9.5, 4), (9.5, 4), (17.1, 34.5), (-17.1, 34.5)]
    m.prism(hall, 0, 16.4, CREAM, DECK)
    if m.detail:
        for a, b in zip(hall, hall[1:]+hall[:1]):
            m.beam((*a, 16.55), (*b, 16.55), .2, PALE, 4)
    m.prism([(-8.5, 11), (8.5, 11), (13, 31), (-13, 31)], 16.4, 18.2, "8f8d86", "9a978f",
            roof=[(-3, 13), (3, 13), (4.5, 29), (-4.5, 29)])
    for x, y in ((-11.2, 28), (11.2, 28), (-8, 14.5)):
        m.box(x, y, 16.4, 2.2, 3, 1.5, metal("a5a8a8"), bottom=False)


def build(m):
    auditorium(m)
    for side in (1, -1):
        wing(m, side)
    ziggurat(m)
    entrance(m)
