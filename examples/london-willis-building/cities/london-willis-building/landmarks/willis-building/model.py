"""Three overlapping shells step up behind a concave front on Lime Street.

+X runs from the hollow front toward the rounded east nose.
"""
from math import hypot
from zlib import crc32
from art import edges, glass, metal, silvered, warm, window

# Plan points follow one generalized Ordnance Survey outline, smoothed by hand.
# Side ends tuck just inside the next front.
# Each shell has a south side, a north side and a hollow front between the tips.
SOUTH = [[(-28.7, -25.4), (-20.6, -24.6), (-12.2, -23.1)],
         [(-12.7, -24.7), (-5.1, -22.9), (3.2, -20.4)],
         [(2.6, -21.7), (10.2, -18.5), (16.6, -14.4), (21.3, -9.9)]]
NORTH = [[(-28.1, 28.1), (-21, 27.6), (-12.9, 26.4)],
         [(-13.5, 28), (-6.2, 26.6), (2.05, 24.4)],
         [(1.4, 25.7), (9.2, 22.8), (16.4, 19.3), (21.6, 15.3)]]
NOSE = [(21.3, -9.9), (24, -4.7), (25.2, .2), (25.4, 3.2), (24.6, 8.8), (21.6, 15.3)]
TOPS = (68.1, 96.6, 124.3)
BAYS = (8, 8, 11)
SOFFIT, FLOOR, OFFICE = 7.9, 3.95, 97.1

OUTLINE = [(-29.6, -26.3), (-12.7, -24.7), (2.6, -21.7), (10.2, -18.8), (16.9, -14.6),
           (21.9, -10), (24.5, -4.7), (25.8, .2), (25.9, 3.5), (25.1, 9), (22.2, 15.6),
           (16.7, 19.8), (9.2, 23.4), (1.4, 26.3), (-13.5, 28.6), (-28.9, 28.9),
           (-26, 18), (-24.3, 9), (-23.9, 1), (-24.7, -8), (-26.6, -17)]
LOT = [(-30.6, -27.4), (-12.6, -25.8), (3, -22.8), (10.8, -19.8), (17.7, -15.4),
       (22.8, -10.6), (25.5, -5.1), (26.9, 0), (27, 3.8), (26.1, 9.4), (23, 16.4),
       (17.3, 20.8), (9.6, 24.5), (1.7, 27.4), (-13.4, 29.7), (-30.2, 30.1),
       (-27.1, 18), (-25.4, 9), (-25, 1), (-25.8, -8), (-27.7, -17)]

PLACE = dict(name="Willis Building", at=[-.0815, 51.5128], angle=-20.4,
             group="attraction", view=[0, 0, 60, 17.55, 56, 38], detail=95,
             replace=[OUTLINE], lot=dict(ground=LOT, surface="plaza"))

FRONT = glass("3f5a69")
SIDE = glass("47616f")
PALE = glass("7f9ca8")
DEEP = glass("2b3b46")
LOUVRE = metal("71818b")
SOLID = metal("8b969d")
FIN = silvered("e2e7ea")
LINE = metal("a9b5bb")
DECK = "a8a59c"
CORE = metal("59636a")
STONE = "cbc7bd"


def front(i, n=14):
    """Hollow curve between two tips, from south to north."""
    (ax, ay), (bx, by) = SOUTH[i][0], NORTH[i][0]
    depth = 4.7
    return [(ax+(bx-ax)*t+depth*4*t*(1-t), ay+(by-ay)*t)
            for t in (k/n for k in range(n+1))]


def spaced(path, n):
    """Equal steps along a polyline."""
    legs = [hypot(c-a, d-b) for (a, b), (c, d) in zip(path, path[1:])]
    out = []
    for k in range(n+1):
        s = sum(legs)*k/n
        for j, leg in enumerate(legs):
            if s <= leg or j == len(legs)-1:
                t = min(1, s/leg)
                (a, b), (c, d) = path[j], path[j+1]
                out.append((a+(c-a)*t, b+(d-b)*t))
                break
            s -= leg
    return out


def busy(*key):
    """Occupied rooms, identical at both levels of detail."""
    return crc32(repr(key).encode()) % 100 < 12


def occupied(i, f):
    return warm("c9c5b0") if (i*3+f) % 4 else window("b9cbd0")


def teeth(m, shell, side, path):
    """Broad glass faces turn west. Narrow pressed metal returns face east."""
    top, n = TOPS[shell], BAYS[shell]
    pts = spaced(path, n)
    sign = -1 if side == 0 else 1
    ring = []
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        L = hypot(b[0]-a[0], b[1]-a[1])
        nx, ny = -(b[1]-a[1])/L*sign, (b[0]-a[0])/L*sign
        tip = (b[0]+nx*.72, b[1]+ny*.72)
        ring += [a, tip]
        wall = m.wall(a, tip) if side == 0 else m.wall(tip, a)
        z = min(top, OFFICE)
        m.quad((*a, SOFFIT), (*tip, SOFFIT), (*tip, z), (*a, z), SIDE)
        if top > z:
            m.quad((*a, z), (*tip, z), (*tip, top), (*a, top), DEEP)
        m.quad((*tip, SOFFIT), (*b, SOFFIT), (*b, top), (*tip, top), SOLID)
        s = wall.length/2
        floors = int((z-SOFFIT-1)/FLOOR)
        for f in range(floors):
            base = SOFFIT+f*FLOOR
            on = busy(shell*2+side+1, i, f)
            if on:
                wall.panel(s, base+.95, wall.length*.8, 2.25, occupied(i, f), .06)
            if m.detail:
                # Lighter spandrels alternate from bay to bay.
                wall.panel(s, base, wall.length, .72, PALE if (i*5+f*3) % 7 < 3 else DEEP, .04)
        if m.detail:
            # A bright edge and a small crest give the roofline its teeth.
            m.wire((*tip, SOFFIT), (*tip, top+.35), .085, metal("dde3e6"))
            m.quad((*tip, top), (*b, top), (*b, top+.35), (*tip, top+.35), FIN)
    ring.append(pts[-1])
    return ring


def curved(m, key, path, low, top, start=0):
    """Smooth glazing for the hollow fronts and the rounded nose."""
    for i, (a, b) in enumerate(zip(path, path[1:])):
        w = m.wall(a, b)
        z = min(top, OFFICE)
        if z > low:
            m.quad((*a, low), (*b, low), (*b, z), (*a, z), FRONT)
        if top > max(z, low):
            m.quad((*a, max(z, low)), (*b, max(z, low)), (*b, top), (*a, top), LOUVRE)
        n = 2
        first = max(0, round((low-SOFFIT)/FLOOR))
        for f in range(first, int((z-SOFFIT-1)/FLOOR)):
            base = SOFFIT+f*FLOOR
            for k in range(n):
                if busy(key, i*n+k, f):
                    w.panel(w.length*(k+.5)/n, base+.7, w.length/n*.86, 2.55, occupied(i+k, f), .07)
        if m.detail:
            z = SOFFIT+FLOOR*(first+1)
            while z < top-1:
                w.panel(w.length/2, z, w.length, .2, LINE, .09)
                z += FLOOR
            for k in range(n):
                w.panel(w.length*k/n, low, .1, top-low, DEEP, .1)


def fin(m, p, away, top):
    """Pale corner blade reaching from the pavement to above the roof."""
    x, y = p
    L = hypot(*away)
    u, v = away[0]/L, away[1]/L
    wall = m.wall((x, y), (x+u, y+v))
    wall.box(-.3, 0, 1.55, .62, top, FIN)
    if m.detail:
        for k in range(1, int(top/7.9)+1):
            wall.box(-.3, k*7.9, 1.59, .66, .09, LOUVRE, top=False)


def inset(ring, d):
    """Move each edge inward. Input runs counterclockwise."""
    out = []
    for i in range(len(ring)):
        a, b, c = ring[i-1], ring[i], ring[(i+1) % len(ring)]
        l1, l2 = hypot(b[0]-a[0], b[1]-a[1]), hypot(c[0]-b[0], c[1]-b[1])
        n1 = (-(b[1]-a[1])/l1, (b[0]-a[0])/l1)
        n2 = (-(c[1]-b[1])/l2, (c[0]-b[0])/l2)
        k = d/max(.45, 1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((b[0]+(n1[0]+n2[0])*k, b[1]+(n1[1]+n2[1])*k))
    return out


def roof(m, rim, clean, top, drop, floor):
    """A sunken deck behind a parapet, so terraces read from above."""
    inner = inset(clean, 1.05)
    m.cap(rim, top, LINE, [inner[::-1]])
    m.cap(inner, top-drop, floor)
    for a, b in edges(inner):
        m.quad((*b, top-drop), (*a, top-drop), (*a, top), (*b, top), LOUVRE)


def base(m):
    """Glazed hall set back below the shells, with round columns around it."""
    hall = [(-15.5, -17.5), (-8, -18.2), (1, -15.7), (9.5, -11.8), (15.6, -6.6), (18.6, 0),
            (18.4, 6.5), (14.8, 12), (7.6, 16.4), (-1, 19.4), (-9.5, 21.2), (-16.5, 20.2),
            (-18.6, 15), (-17.1, 8), (-16.5, 1), (-17.3, -6), (-18.4, -13)]
    for i, (a, b) in enumerate(edges(hall)):
        w = m.wall(a, b)
        w.panel(w.length/2, .12, w.length, SOFFIT-.12, FRONT, 0)
        if i % 3 != 1:
            w.panel(w.length/2, .5, w.length*.8, 3.3, warm("d4c7a6"), .08)
        if m.detail:
            w.panel(w.length/2, 4.1, w.length, .22, LINE, .12)
            for k in range(3):
                w.panel(w.length*k/3, .12, .14, SOFFIT-.12, LINE, .13)
    # A blank transom marks the entrance beneath the hollow front.
    m.box(-18.4, 1, 3.5, 3.2, 7.4, .32, FIN)
    posts = [(-24.2, -20.5), (-22.7, -11), (-21, -1), (-21, 8.5), (-22.4, 18), (-23.6, 25),
             (-9, -21.2), (6, -17.4), (17.6, -10.2), (22.4, 1), (21.8, 9), (12, 18.6),
             (-3, 23), (-16.5, 24.2)]
    for x, y in posts:
        m.column(x, y, 0, .48, SOFFIT, metal("68747b"), 10 if m.detail else 5, cap=False)
    for x, y in ((-21, 1), (-17, -20), (-12, 23), (8, 18.5), (20, 1), (10, -14.5)):
        m.light(x, y, 3.6, 7, "ffd9a3")


def build(m):
    fronts = [front(i) for i in range(3)]
    nose = spaced(NOSE, 7)
    base(m)
    for i in range(3):
        south = teeth(m, i, 0, SOUTH[i])
        north = teeth(m, i, 1, NORTH[i])
        # Close each shell on the front of the taller one behind it.
        back = nose if i == 2 else fronts[i+1]
        plain_back = back[1:-1]
        clean = SOUTH[i] + plain_back + NORTH[i][::-1] + fronts[i][1:-1][::-1]
        rim = south + plain_back + north[::-1] + fronts[i][1:-1][::-1]
        m.cap(rim, SOFFIT, LOUVRE)
        curved(m, 11+i, fronts[i][::-1], SOFFIT if i == 0 else TOPS[i-1]-1.3, TOPS[i])
        roof(m, rim, clean, TOPS[i], 3 if i == 2 else 1.3, DECK if i < 2 else CORE)
        crest = TOPS[i]+.5
        for path in (SOUTH[i], NORTH[i]):
            (a, b), (c, d) = path[:2]
            fin(m, path[0], (c-a, d-b), crest)
    curved(m, 17, nose, SOFFIT, TOPS[2])
    for path in (SOUTH[2], NORTH[2]):
        (a, b), (c, d) = path[-2:]
        fin(m, path[-1], (a-c, b-d), TOPS[2]+.5)
    rooftop(m)


def rooftop(m):
    deck = TOPS[2]-3
    # Low plant and a parked cleaning cradle stay below the parapet.
    m.box(12, 1.5, deck, 8.6, 15.5, 2.1, LOUVRE, top=SOLID)
    m.box(19.2, 3, deck, 3, 7, 1.5, SOLID)
    m.box(11, 15.6, deck, 5.4, 3, 1.9, LINE)
    m.beam((11, 15.6, deck+2), (17.2, 13.4, deck+2.5), .22, FIN, 4)
    if m.detail:
        for y in (-3.4, .1, 3.6, 7.1):
            m.column(12, y, deck+2.1, 1.2, .35, CORE, 10)
        # Benches and planting boxes on the two office terraces.
        for x, z in ((-16.4, TOPS[0]-1.3), (-1.4, TOPS[1]-1.3)):
            for y in (-12, -4, 4, 12):
                m.box(x, y, z, 1.1, 4.6, .55, STONE, top="6e8060")
