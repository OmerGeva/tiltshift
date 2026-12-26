"""Holland Road Shopping Centre, 211 Holland Avenue, Singapore.

A crescent of eighteen bays, convex to the street, with a red-roofed
penthouse over the older half and an open terrace over the extension.
"""
from math import atan2, cos, hypot, radians, sin

from art import clear_glass, glass, lit, metal, standing_seam, warm, window

BAYS = 18
FRONT = 97.7            # radius that turns a 75 m frontage through 44 degrees
DEPTH = 18.
HALF = radians(22)
CENTRE = FRONT-11.5     # puts the middle of the footprint on `at`
RECESS = 2.3            # depth of the covered walk along the shops
PENT = 10               # bays below the penthouse


def at(bay, inset=0., out=0.):
    """A point on the crescent. Bays count from the south-west end."""
    a = -HALF+2*HALF*bay/BAYS
    r = FRONT-inset+out
    return (round(r*sin(a), 3), round(CENTRE-r*cos(a), 3))


def crescent(first, last, front=0., back=DEPTH, step=1):
    stops = list(range(first, last, step))+[last]
    return [at(i, front) for i in stops]+[at(i, back) for i in stops[::-1]]


def grown(d):
    """The outline moved out by d metres on every side."""
    e = d/(2*HALF*FRONT/BAYS)
    stops = [-e]+list(range(2, BAYS, 2))+[BAYS+e]
    return [at(i, 0, d) for i in stops]+[at(i, DEPTH+d) for i in stops[::-1]]


PLACE = dict(name="Holland Road Shopping Centre", at=[103.79530961, 1.31024302],
             group="attraction", angle=54, view=[0, 0, 7, 19.3, 58, -50],
             detail=60, replace=[crescent(0, BAYS, step=2)],
             lot=dict(ground=grown(.4), surface="plaza"))

CREAM = "e9e0cc"
PALE = "f3ecdc"
SHADE = "cfc5b0"
OCHRE = "d8b161"
BLUE = "2f62a0"
RED = standing_seam("ae4a4c")
EAVE = "e3d8c6"
DARK = glass("2c3940")
TEAL = glass("356273")
FRAME = metal("c9c8c0")
STEEL = metal("9da3a3")
ROOF = "bdb9ae"
SOFFIT = "d5ccb9"
# Blank panels in the muted colours of the shop signs. No lettering.
SIGNS = ("d6d9d2", "7a3a46", "b9c7c9", "6d3340", "d9cfb4", "62808a")

FLOOR2, PARAPET, TOP = 3.8, 12.5, 16.3


def occupied(i, floor, side=0):
    return (i*7+floor*5+side*3+i*floor*2) % 11 < 3


def facade(m):
    for i in range(BAYS):
        w = m.wall(at(i), at(i+1))
        s, n = w.length/2, w.length
        # Upper windows, blue band and the ochre fins that pass them.
        if m.detail:
            for k, t in enumerate((-n/4+.05, n/4-.05)):
                bright = occupied(i, 3) and k == i % 2
                w.panel(s+t, 9.55, n/2-.42, 1.05, warm("a58f6a") if bright else DARK, .05)
            w.panel(s, 9.5, .07, 1.1, FRAME, .08)
            w.panel(s, 9.47, n-.75, .08, SHADE, .09)
        else:
            w.panel(s, 9.55, n-.5, 1.05, DARK, .05)
            if occupied(i, 3):
                w.panel(s+(n/4-.05)*(1 if i % 2 else -1), 9.55, n/2-.42, 1.05, warm("a58f6a"), .1)
        a, b = .24, n-.24
        m.quad(w.pt(a, 10.6, .42), w.pt(b, 10.6, .42), w.pt(b, 11.45, .1), w.pt(a, 11.45, .1), BLUE)
        # Shop display boxes with a sloping hood over a blank panel.
        w.panel(s, 7.32, n-.62, .6, DARK, .05)
        if occupied(i, 2, 1):
            w.panel(s+(.95 if i % 2 else -.95), 7.32, 1.5, .6, warm("a58f6a"), .1)
        lo, hi = .4, n-.4
        m.quad(w.pt(lo, 6.82, .75), w.pt(hi, 6.82, .75), w.pt(hi-.25, 7.3, .1), w.pt(lo+.25, 7.3, .1), PALE)
        if m.detail:
            w.box(s, 6.7, hi-lo, .72, .12, PALE, .39)
            w.box(s, 4.75, hi-lo, .5, .2, PALE, .25)
            for t in (lo+.11, hi-.11):
                w.box(t, 4.95, .22, .6, 1.75, PALE, .3)
            w.panel(s, 4.95, hi-lo-.5, 1.75, SIGNS[(i*5+i//3) % 6], .16)
            w.panel(s, 7.32, .07, .6, FRAME, .13)
        else:
            m.quad(w.pt(lo, 4.75, .6), w.pt(hi, 4.75, .6), w.pt(hi, 6.82, .75), w.pt(lo, 6.82, .75), PALE)
            w.panel(s, 4.95, hi-lo-.5, 1.75, SIGNS[(i*5+i//3) % 6], .8)
    for i in range(BAYS+1):
        # Fins stand on the joints, each square to the curve.
        a = -HALF+2*HALF*i/BAYS
        x, y = at(i, 0, .3)
        m.box(x, y, 8.25, .24, .75, 3.95, OCHRE, a)
        if m.detail:
            x, y = at(i, 0, .2)
            m.box(x, y, 3.95, .22, .55, 2.6, OCHRE, a)
            for side in (-1, 1):
                x, y = at(i+side*.055, 0, .05)
                m.box(x, y, 6.55, .16, .12, 2.9, DARK, a, bottom=False)


def shops(m):
    """The set-back ground floor, main entrance and basement ramp mouth."""
    for i in range(BAYS):
        w = m.wall(at(i, RECESS), at(i+1, RECESS))
        s, n = w.length/2, w.length
        if i in (8, 9):
            # Car park mouth, with a long blank board above.
            w.panel(s, .02, n, 2.45, "23272a", .04)
            w.panel(s, 2.55, n, 1.1, "8fb0c0", .5)
            if m.detail:
                w.box(s, 2.42, n, .12, .14, "b23b3c", .5)
                w.box(s, 0, .16, .3, .95, "d9b23d", .4)
            continue
        entry = i in (6, 7)
        w.panel(s, .25, n-.3, 2.35, lit("d9b77c") if entry else
                window("b79a6d") if occupied(i, 1) else DARK, .05)
        w.panel(s, 2.75, n-.1, .8, "4d4a48" if entry else SIGNS[(i*5+2) % 6], .12)
        if m.detail:
            for t in (-n/4, 0, n/4):
                w.panel(s+t, .25, .07, 2.35, FRAME, .1)
            w.panel(s, .02, n, .2, SHADE, .06)
    for i in range(0, BAYS+1, 2):
        if i == 0 or i == BAYS or m.detail:
            x, y = at(i, .75)
            if i != 9:
                m.box(x, y, 0, .45, .45, FLOOR2, CREAM, -HALF+2*HALF*i/BAYS, top=False, bottom=False)
    for i in (3, 7, 13, 16):
        x, y = at(i, .6)
        m.light(x, y, 3.2, 6.5, "ffd29a")
    if m.detail:
        # Raised walk and rail beside the older wing.
        for i in range(1, 6):
            p, q = at(i, .25), at(i+1, .25)
            for z in (.55, 1.05):
                m.wire((*p, z), (*q, z), .03, STEEL)
            m.wire((*p, 0), (*p, 1.05), .035, STEEL)


def rear(m):
    """Plain concave wall on the service lane."""
    for i in range(BAYS):
        w = m.wall(at(i+1, DEPTH), at(i, DEPTH))
        s, n = w.length/2, w.length
        for floor, z in enumerate((5.3, 9.2), 2):
            on = occupied(i, floor, 2)
            w.panel(s, z, n-.7, .95, DARK, .05)
            if on:
                w.panel(s-.7, z, 1.3, .95, warm("9c8a69"), .1)
            if m.detail:
                w.panel(s, z-.1, n-.6, .1, SHADE, .09)
        if i >= PENT:
            w.panel(s, .02, n-.6, 2.7, "33383a", .05)
            if m.detail:
                w.box(s-.6, 3.25, .95, .45, .85, FRAME, .3)
                if i % 2:
                    w.box(s+.7, 3.25, .95, .45, .85, FRAME, .3)
        elif m.detail:
            w.panel(s, .02, 1.1, 2.2, "8a8980", .05)
            if i % 3 == 0:
                w.box(n-.2, .1, .16, .16, 12.1, SHADE, .1)
    for i in (2, 9, 15):
        x, y = at(i, DEPTH+.4)
        m.light(x, y, 3.4, 5, "ffd7a6")


def ends(m):
    for a, b in ((at(0, DEPTH), at(0)), (at(BAYS), at(BAYS, DEPTH))):
        w = m.wall(a, b)
        for z in (5.3, 9.2):
            for t in (.3, .62):
                w.panel(w.length*t, z, 2.6, .95, DARK, .05)
        if m.detail:
            w.panel(w.length*.5, 11.35, w.length-.4, .12, SHADE, .05)


def penthouse(m):
    """Continuous glass below a flared red metal roof."""
    first, last, front, back = .25, PENT-.15, 2.1, 16.4

    def ring(d, z=None):
        e = d/(2*HALF*FRONT/BAYS)
        stops = [first-e]+list(range(1, PENT))+[last+e]
        return [at(i, front-d) for i in stops]+[at(i, back+d) for i in stops[::-1]]

    wall, drip, crown = ring(0), ring(1.05), ring(-.35)
    m.prism(wall, PARAPET-.6, 14.55, CREAM, cap=False)
    m.prism(drip, 14.5, 14.68, EAVE, cap=False, bottom=True)
    m.prism(drip, 14.68, TOP, RED, cap=ROOF, roof=crown)
    count = PENT+1
    for k in range(count-1):
        w = m.wall(wall[k], wall[k+1])
        s = w.length/2
        w.panel(s, 12.75, w.length-.12, 1.6, TEAL, .05)
        on = k in (2, 3, 6, 8)
        if on:
            w.panel(s+(.6 if k % 2 else -.6), 12.85, 1.55, 1.35, warm("a58f6a"), .1)
        if m.detail:
            for t in (.25, .5, .75):
                w.panel(w.length*t, 12.75, .07, 1.6, "27444f", .13)
            w.panel(s, 13.5, w.length-.12, .08, "27444f", .13)
        v = m.wall(wall[count+k], wall[count+k+1])
        v.panel(v.length/2, 12.9, v.length-.5, 1.1, DARK, .05)
    end = m.wall(wall[count-1], wall[count])
    end.panel(end.length*.4, 12.75, 6.4, 1.6, TEAL, .05)
    end.panel(end.length*.78, 12.6, 1.1, 1.85, warm("a58f6a"), .05)
    if m.detail:
        m.rail([(*p, TOP) for p in crown], .07, EAVE, 4, True)


def rooftop(m):
    # The body cap is the terrace and the upstand around it is thin.
    lip = .28
    stops = list(range(BAYS+1))
    for inner, outer in ((lip, 0), (DEPTH, DEPTH-lip)):
        for i, j in zip(stops, stops[1:]):
            m.quad((*at(i, outer), PARAPET), (*at(j, outer), PARAPET),
                   (*at(j, inner), PARAPET), (*at(i, inner), PARAPET), PALE)
    # Lift and stair heads, tank enclosure and chillers.
    def block(bay, inset, z, w, d, h, tint, top=None):
        a = -HALF+2*HALF*bay/BAYS
        m.box(*at(bay, inset), z, w, d, h, tint, a, top, False)

    base = PARAPET-.6
    block(11.2, 12.8, base, 4.4, 4.6, 3.3, CREAM, ROOF)
    block(16.9, 13.9, base, 3.2, 3.8, 2.9, CREAM, ROOF)
    block(6.2, 13.6, TOP-.05, 5.4, 2.8, 1.35, metal("485157"))
    for bay in (13.2, 14.1, 15):
        block(bay, 14.6, base, 2, 1.5, 1.35, FRAME, "8f9594")
    # Terrace rail along the front of the extension.
    for z in (13.05, 13.55):
        if m.detail or z > 13.2:
            for i in range(PENT, BAYS):
                m.wire((*at(i, .5), z), (*at(i+1, .5), z), .045, STEEL)
            m.wire((*at(BAYS-.12, .5), z), (*at(BAYS-.12, DEPTH-.5), z), .045, STEEL)
    for k in range(PENT*2 if m.detail else PENT, BAYS*2+1 if m.detail else BAYS+1):
        i = min(k/2 if m.detail else k, BAYS-.12)
        m.wire((*at(i, .5), 12.4), (*at(i, .5), 13.55), .045, STEEL)
    # The two television aerials.
    for bay, inset, h in ((9.4, 4.6, 2.9), (3.7, 5.4, 1.7)):
        x, y = at(bay, inset)
        m.wire((x, y, TOP), (x, y, TOP+h), .05, STEEL)
        m.wire((x-.9, y, TOP+h-.15), (x+.9, y, TOP+h-.15), .04, STEEL)
        if m.detail:
            for t in (-.75, -.4, 0, .4, .75):
                m.wire((x+t, y-.4, TOP+h-.15), (x+t, y+.4, TOP+h-.15), .025, STEEL)
    if m.detail:
        for bay in (12.4, 13.6, 14.8, 16):
            x, y = at(bay, 4.6)
            m.column(x, y, base, .06, 2.3, STEEL, 5, cap=False)
            m.column(x, y, base+2.05, 1.35, .5, "eee6d2", 8, upper=.05, cap=False)
            m.column(x, y, base, .5, .72, "8c7558", 8)


def build(m):
    # The body starts at the second floor over the covered walk.
    body = crescent(0, BAYS)
    m.sides(body, FLOOR2, body, PARAPET, CREAM)
    m.cap(body, PARAPET-.6, ROOF)
    inner = crescent(0, BAYS, .28, DEPTH-.28)
    m.sides(inner[::-1], PARAPET-.6, inner[::-1], PARAPET, SHADE)
    for i in range(BAYS):
        m.quad((*at(i, RECESS), FLOOR2), (*at(i+1, RECESS), FLOOR2),
               (*at(i+1), FLOOR2), (*at(i), FLOOR2), SOFFIT)
    m.prism(crescent(0, BAYS, RECESS), 0, FLOOR2, CREAM, cap=False)
    facade(m)
    shops(m)
    rear(m)
    ends(m)
    penthouse(m)
    rooftop(m)
