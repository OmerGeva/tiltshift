"""Westbank Building, 800-830 Market Street at Ellis.

East and north metres from the survey point. Heights are above a 12.3 m street
datum. See source.json for what was measured and what was judged by eye.
"""
from math import acos, cos, radians, sin
import mapbox_earcut as earcut
import numpy as np
from art import glass, metal, warm, window

SITE = [(-11.6, -21.1), (-9.3, -20.9), (16.5, 5.0), (19.5, 5.6), (21.5, 7.6), (22.2, 10.3),
        (21.5, 13.0), (19.5, 14.9), (16.8, 15.7), (14.1, 14.9), (11.9, 12.0), (-15.8, 7.5)]
PLACE = dict(name="Westbank Building", at=[-122.4066086, 37.7854815], angle=0,
             group="building", view=[3, -1, 13, 19.1, 57, -142], detail=56, replace=[SITE])

WALL, PIER, SPANDREL, SHADE = "a7a296", "b1ac9f", "b7b2a5", "7b776d"
CAP, BASE, PARTY, ROOF = "bfbaac", "cbc6b9", "c6bbaf", "dad7cf"
BRONZE, FRAME = metal("625c54"), "45423e"
PANE, LAMP = glass("465961"), window("6a6f6b")
SHOP, OPEN = glass("33444a"), warm("5c6462")
SHEET = glass("b9d3d6")
STEEL = metal("a2a7a6")

DECK, TOP = 29.4, 31.75
SILL, HEAD, PITCH = 7.45, 2.05, 3.15           # seven office floors over the shops

# Street lines from the footprint. The laser survey puts the walls inside them.
MARKET, ALONG = (-9.3, -20.9), (.7057, .7085)
ELLIS, UP = (-15.7, 7.5), (.9873, .1592)
PARTY_AT, NORTH = (-11.7, -21.3), (-.1477, .9890)
DRUM, R = (16.8, 9.6), 3.05
AXIS = 27.1                                      # degrees, the way the corner looks


def spot(origin, d, u, v):
    """Along a street line by u and out from the building by v, for either front."""
    n = (d[1], -d[0]) if d is ALONG else (-d[1], d[0])
    return origin[0]+u*d[0]+v*n[0], origin[1]+u*d[1]+v*n[1]


def cross(p, d, q, e):
    t = ((q[0]-p[0])*e[1]-(q[1]-p[1])*e[0])/(d[0]*e[1]-d[1]*e[0])
    return p[0]+t*d[0], p[1]+t*d[1]


def street(q=0, n=22):
    """Market front, corner drum and Ellis front, all offset outward by q."""
    party = spot(PARTY_AT, NORTH, 0, 0)
    a = spot(MARKET, ALONG, 0, q-1.0)
    b = spot(ELLIS, UP, 0, q-.9)
    r = R+q
    lo = radians(-44.9)-acos((2.03+q)/r)
    hi = radians(99.15)+acos((2.2+q)/r)
    arc = [(DRUM[0]+r*cos(lo+(hi-lo)*i/n), DRUM[1]+r*sin(lo+(hi-lo)*i/n)) for i in range(n+1)]
    return [cross(a, ALONG, party, NORTH)]+arc+[cross(b, UP, party, NORTH)]


def sweep(m, profile, tint, n, tints=()):
    """Carry a closed moulding section round the street side of the building."""
    rows = [street(q, n) for q, _ in profile]
    for i, ((_, z), (_, y)) in enumerate(zip(profile, profile[1:])):
        for a, b, c, d in zip(rows[i], rows[i][1:], rows[i+1], rows[i+1][1:]):
            m.quad((*a, z), (*b, z), (*d, y), (*c, y), dict(tints).get(i, tint))
    flat = np.array(profile, dtype=np.float64)
    cells = earcut.triangulate_float64(flat, np.array([len(profile)], dtype=np.uint32))
    for end in (0, -1):
        for i, j, k in cells.reshape(-1, 3):
            p, q, r = ((*rows[t][end], profile[t][1]) for t in (i, j, k))
            m.tri(*((p, q, r) if end else (r, q, p)), tint)


def lights(face, bay, row):
    """Rooms in use after dark. Both levels of detail share them."""
    k = (bay*31+row*47+face*13+bay*row*5+row*row*7) % 19
    return {2: (1,), 5: (0, 1), 9: (2,), 13: (0, 1, 2), 16: (1, 2)}.get(k, ())


def bay_floors(m, w, face, j, s, width):
    fine, glazed = m.detail, width-.86
    third = glazed/3
    for row in range(7):
        z, on = SILL+row*PITCH, lights(face, j, row)
        out = .05
        if row == 0:                            # projecting glass boxes above the shops
            out = .47
            w.box(s, 7.0, glazed+.16, .42, 2.72, FRAME, .22)
        if fine:
            for k in range(3):
                w.panel(s+(k-1)*third, z-(.3 if row == 0 else 0), third-.1,
                        2.42 if row == 0 else HEAD, LAMP if k in on else PANE, out)
        else:
            w.panel(s, z, glazed-.1, HEAD, PANE, out)
            for k in on:
                w.panel(s+(k-1)*third, z, third-.1, HEAD, LAMP, out+.1)
        if row == 0 or not fine:
            continue
        # Three swelling, ribbed panels below each window.
        low, high = z-1.0, z-.16
        w.box(s, high, glazed, .3, .13, CAP, .13)
        for k in range(3):
            c, h = s+(k-1)*third, third/2-.03
            edge = [(c-h, .03), (c-h*.45, .2), (c+h*.45, .2), (c+h, .03)]
            for (p, a), (q, b) in zip(edge, edge[1:]):
                m.quad(w.pt(p, low, a), w.pt(q, low, b), w.pt(q, high, b), w.pt(p, high, a), SPANDREL)
            for t in (-.3, 0, .3):
                w.panel(c+t*third, low+.14, .07, .56, SHADE, .225)


def shop(m, w, s, width, on, plain=False):
    """Pale base piers, a glazed shopfront, bronze lintel and a glass awning."""
    clear = width-.95
    w.panel(s, .35, clear, 3.95, OPEN if on else SHOP, .06)
    w.panel(s, 4.55, clear, .8, SHOP, .06)
    w.box(s, 5.4, clear+.1, .34, 1.55, BRONZE, .17)
    slab = [w.xy(s-clear/2, .08), w.xy(s+clear/2, .08), w.xy(s+clear/2, 1.45), w.xy(s-clear/2, 1.45)]
    m.quad(*[(*p, 4.42) for p in slab[::-1]], SHEET)
    m.quad(*[(*p, 4.36) for p in slab], SHEET)
    if m.detail:
        w.box(s, 6.55, clear+.1, .16, .4, BRONZE, .4)
        w.box(s, .0, clear, .1, .35, FRAME, .07)
        for k in (-1, 1):
            w.panel(s+k*clear/6, .35, .09, 3.95, FRAME, .1)
            w.box(s+k*clear*.36, 4.2, .09, 1.3, .15, FRAME, .75)


def front(m, w, face, piers):
    """A street front. Pier centres are distances along the wall."""
    for j, (a, b) in enumerate(zip(piers, piers[1:])):
        bay_floors(m, w, face, j, (a+b)/2, b-a)
        shop(m, w, (a+b)/2, b-a, (j*5+face*2) % 7 < 3)
        w.panel((a+b)/2, 29.95, b-a-.75, .98, SHADE if not m.detail else PIER, .49)
    for s in piers:
        s = min(max(s, .43), w.length-.43)
        w.box(s, 7, .76, .3, 21.75, PIER, .15, top=False)
        w.box(s, -1, .95, .55, 7.95, BASE, .27, top=CAP)
        if m.detail:
            w.box(s, 7.1, .3, .16, 21.4, CAP, .36, top=False)
            w.box(s, 29.72, .5, .12, 1.4, CAP, .5)
    if m.detail:
        for a, b in zip(piers, piers[1:]):
            for i in range(9):
                w.panel((a+b)/2+(i-4)*(b-a-.9)/9, 30.0, .2, .9, SHADE, .515)


def drum(m):
    fine = m.detail

    def ring(a, r):
        t = radians(AXIS+a)
        return DRUM[0]+r*cos(t), DRUM[1]+r*sin(t)

    def bent(a, half, z, h, tint, out=.06, n=2):
        pts = [ring(a-half+2*half*i/n, R+out) for i in range(n+1)]
        for p, q in zip(pts, pts[1:]):
            m.quad((*p, z), (*q, z), (*q, z+h), (*p, z+h), tint)

    def post(a, z, h, wide, deep, tint, r=R):
        m.box(*ring(a, r), z, deep, wide, h, tint, radians(AXIS+a), top=False, bottom=False)

    for k, (a, half) in enumerate([(-64, 6), (-40, 10), (0, 16.5), (40, 10), (64, 6)]):
        for row in range(7):
            z = SILL+row*PITCH
            on = (k*5+row*7+k*row*3) % 11 in (1, 6)
            bent(a, half, z, HEAD, LAMP if on else PANE, n=4 if k == 2 and fine else 2)
            if fine and row:
                bent(a, half, z-.93, .72, SPANDREL, .16)
                bent(a, half, z-.17, .13, CAP, .2)
                for t in ((-.75, -.45, -.15, .15, .45, .75) if k == 2 else (-.5, 0, .5)):
                    bent(a+t*half, .6, z-.8, .5, SHADE, .19, 1)
    # Paired round shafts either side of the widest window, flat folds beyond.
    for side in (-1, 1):
        for a in (22, 26.5):
            m.column(*ring(side*a, R+.05), 7.1, .17, 21.6, CAP, 8 if fine else 5, cap=False)
        for a, wide in ((52.5, .32), (74, .4), (92, .5)):
            post(side*a, 7.1, 21.6, wide, .34, PIER)
            if fine:
                post(side*a, 7.1, 21.6, wide*.4, .5, CAP)
    if fine:
        for i in range(-24, 25):                 # frieze slots and panels
            if i % 6:
                bent(i*4.3, 1.25, 30.0, .9, SHADE, .56, 1)
            else:
                post(i*4.3, 29.72, 1.4, .46, .12, CAP, R+.53)
    else:
        for i in range(-2, 3):
            bent(i*42, 18, 29.95, .98, SHADE, .56, 3)
    # Dark curved lintel, the glass shop corner below it and the round canopy.
    n = 16 if fine else 8
    span = [-116+232*i/n for i in range(n+1)]
    for p, q in zip(span, span[1:]):
        a, b, c, d = ring(p, 3.75), ring(q, 3.75), ring(q, 2.6), ring(p, 2.6)
        m.quad((*a, 4.95), (*b, 4.95), (*b, 7.0), (*a, 7.0), BRONZE)
        m.quad((*a, 7.0), (*b, 7.0), (*c, 7.0), (*d, 7.0), BRONZE)
        m.quad((*d, 4.95), (*c, 4.95), (*b, 4.95), (*a, 4.95), FRAME)
        a, b, c, d = ring(p, 5.4), ring(q, 5.4), ring(q, 3.2), ring(p, 3.2)
        m.quad((*a, 7.25), (*b, 7.25), (*c, 7.25), (*d, 7.25), SHEET)
        m.quad((*d, 7.18), (*c, 7.18), (*b, 7.18), (*a, 7.18), SHEET)
    for k in range(-3, 4):
        bent(k*30, 14, .35, 4.6, OPEN if k in (-2, 0, 1) else SHOP, .06, 2)
        if fine:
            post(k*30+15, 0, 4.95, .12, .14, metal("56797c"), R+.05)
    if fine:
        for k in range(-5, 6):
            a = k*19
            m.beam((*ring(a, 3.7), 7.05), (*ring(a, 5.15), 7.1), .08, FRAME, 4)
        for z, h, out in ((6.35, .2, .77), (6.72, .28, .85)):
            for p, q in zip(span, span[1:]):
                a, b = ring(p, R+out), ring(q, R+out)
                m.quad((*a, z), (*b, z), (*b, z+h), (*a, z+h), BRONZE)


def plant(m):
    """Rooftop rooms and equipment at the levels returned by the laser survey."""
    m.prism([(-12.85, -12.5), (-10.4, -12.3), (-12.0, 6.7), (-15.2, 6.5)], DECK, 32.05,
            "b9b7b0", cap="c9c8c2")
    m.prism([(-9.4, -7.7), (-5.9, -7.5), (-6.8, -1.2), (-9.9, -1.5)], DECK, 32.1, STEEL)
    m.prism([(-10.0, -.6), (-7.3, -.3), (-8.0, 6.0), (-10.8, 5.7)], DECK, 32.45,
            metal("8a9f95"), cap=metal("9aada3"))
    m.prism([(-4.7, -9.5), (-1.9, -9.2), (-4.1, 5.8), (-6.8, 5.4)], DECK, 32.55,
            "cfc4ae", cap="e0d8c6")
    m.box(-7.4, -8.7, DECK, 4.2, 1.6, 2.1, STEEL, .15, bottom=False)
    m.box(-5.9, -11.0, DECK, 3.2, 1.5, 1.6, STEEL, .15, bottom=False)
    m.box(-4.9, -13.2, DECK, 1.7, 2.6, 1.2, STEEL, .15, bottom=False)
    if not m.detail:
        return
    for x, y, w, d, h in [(-7.5, -13.1, 2.3, 2.0, .75), (-10.8, -15.4, 1.6, 1.8, .8),
                          (-9.2, -18.6, 1.2, 1.2, .45), (2.0, .7, .9, 1.4, .95),
                          (1.1, 2.9, 2.0, .6, .6), (-1.7, 2.0, .9, .9, 1.1)]:
        m.box(x, y, DECK, w, d, h, STEEL, .15, bottom=False)
    for i in (0, .7):
        m.beam((-1.6+i, -4.6, DECK+1.1), (2.6+i, -.7, DECK+1.1), .16, metal("b9bdbb"), 5)
    for i in range(4):
        m.column(-9.2+i*.35, 1.0+i*-.05+i*1.2, 32.45, .42, .16, FRAME, 8)
        m.box(-13.0-i*.25, -8.4+i*3.6, 32.05, 1.5, 1.9, .5, STEEL, .15, bottom=False)


def build(m):
    n = 22 if m.detail else 12
    line = street(0, n)
    a, b = line[0], line[-1]
    for p, q in zip(line, line[1:]):
        m.quad((*p, -1), (*q, -1), (*q, 28.7), (*p, 28.7), WALL)
    m.quad((*b, -1), (*a, -1), (*a, 31.6), (*b, 31.6), PARTY)
    inner = street(-.9, n)
    m.cap(inner, DECK, ROOF)
    # Coved cornice, panelled frieze and sloping coping, back down to the roof.
    if m.detail:
        cornice = [(0, 28.5), (.24, 28.62), (.5, 29.05), (.75, 29.12), (.75, 29.45), (.47, 29.62),
                   (.47, 31.12), (.78, 31.2), (.78, 31.45), (.35, TOP), (-.15, TOP), (-.15, 30.1),
                   (-.9, 30.1), (-.9, DECK), (0, DECK)]
    else:
        cornice = [(0, 28.5), (.75, 29.12), (.75, 29.45), (.47, 29.62), (.47, 31.12), (.78, 31.2),
                   (.35, TOP), (-.15, TOP), (-.15, 30.1), (-.9, 30.1), (-.9, DECK), (0, DECK)]
    sweep(m, cornice, PIER, n, {0: WALL})
    # Party wall parapet.
    w = m.wall(b, a)
    w.box(w.length/2, DECK, w.length-.4, .3, 2.2, PARTY, -.16, top=CAP)

    market, ellis = m.wall(line[0], line[1]), m.wall(line[-2], line[-1])
    ua = (line[0][0]-MARKET[0])*ALONG[0]+(line[0][1]-MARKET[1])*ALONG[1]
    ue = (line[-2][0]-ELLIS[0])*UP[0]+(line[-2][1]-ELLIS[1])*UP[1]
    front(m, market, 0, [3.2+i*4.88-ua for i in range(8)])
    front(m, ellis, 1, [ue-29.75+i*4.88 for i in range(7)])
    # A plain broad pier closes the Market front, with an entrance below.
    broad = 3.2-ua-.38
    market.box(broad/2, 7, broad, .36, 21.7, PIER, .18, top=False)
    shop(m, market, broad/2+.3, broad+.2, True)
    market.box(.45, -1, .8, .55, 7.95, BASE, .27, top=CAP)
    # Blank vertical blade sign.
    s = 3.24-ua
    market.box(s, 8.7, .42, 1.45, 15.2, "d5d1c4", 1.12)
    if m.detail:
        for z in (8.6, 23.85):
            market.box(s, z, .54, 1.6, .16, FRAME, 1.12)
        for z in (10.5, 16.3, 22.1):
            market.box(s, z, .16, .5, .16, FRAME, .5)
    drum(m)
    plant(m)
