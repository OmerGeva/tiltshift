"""Gas Company Tower. Stepped granite slabs around a blue lens of glass."""
from math import asin, cos, sin
from art import ashlar, glass, metal, rectangle, warm, window

SITE = [(-36.6, -22.2), (60.8, -22.2), (60.8, 8.2), (36.6, 8.2), (36.6, 17.4), (-36.6, 17.4)]
PLACE = dict(name="Gas Company Tower", at=[-118.25323845, 34.05015805], angle=-38.1,
             group="tower", detail=64, view=[4, 0, 108, 17.02, 60, 12], anchor=[0, -4, 230],
             replace=[SITE],
             lot=dict(ground=[(-39.2, -23.2), (61.8, -23.2), (61.8, 9.2), (37.6, 9.2),
                              (37.6, 18.4), (-39.2, 18.4)], surface="plaza"))

PALE = metal("ccd4da")       # aluminium and light granite on the long fronts
GREY = ashlar("8f98a3")      # punched granite on the narrow ends
DARK = ashlar("565f6b")
TRIM = metal("d3dce3")
PANE = glass("3e6487")
SHADE = glass("2b3b4c")
BLUE = glass("4585c0")
CREST = glass("7fb4e0")
ROOF = metal("8d949a")
LAMPS = [warm("68788a"), window("6f8596"), warm("6c7a88")]

FLOOR, STEP = 15.5, 4.0
CX = -4.55                   # axis of the lens, a little south of centre


def lens(inset=0, n=16):
    """Two equal arcs. 73 m between the tips and 25.6 m across."""
    half, sag = 36.5, 12.8
    r = (half*half+sag*sag)/(2*sag)
    rise, r = r-sag, r-inset
    t = asin((r*r-rise*rise)**.5/r)
    lower = [(r*sin(-t+2*t*i/n), CX+rise-r*cos(-t+2*t*i/n)) for i in range(n)]
    return lower+[(-x, 2*CX-y) for x, y in lower]


def occupied(side, floor, bay):
    key = (side*43+floor*29+bay*17+floor*bay*7+bay*bay*5+side*floor*11) % 101
    late = floor in (9, 10, 22, 31, 32)
    return key < (27 if late else 9)


def lamp(side, floor, bay):
    return LAMPS[(side+floor*2+bay) % 3]


def ribbons(m, w, z, top, side, s0=0, s1=None, unit=4.05, skin=PALE):
    """Horizontal glazing across a wall, with single rooms lit behind it."""
    s1 = w.length if s1 is None else s1
    span, mid = s1-s0, (s0+s1)/2
    n = max(1, round(span/unit))
    k = round((z-FLOOR)/STEP+.49)
    if side == 7:
        k = max(k, 2)
    while FLOOR+k*STEP+3.3 <= top:
        f = FLOOR+k*STEP
        w.panel(mid, f+1.0, span-.24, 2.25, PANE, .12)
        for b in range(n):
            if occupied(side, k, b):
                w.panel(s0+span*(b+.5)/n, f+1.12, span/n-.42, 2.0, lamp(side, k, b), .24)
        if m.detail and span > 9:
            w.panel(mid, f+.66, span, .16, TRIM, .2)
        k += 1
    if m.detail and span > 9:
        # Flush joints split the long fronts into eight fields.
        for i in range(n//2+1):
            w.panel(min(max(s0+2*span*i/n, s0+.16), s1-.16), z, .3, top-z, TRIM, .3)


def punched(m, w, z, top, side, centers, width=2.25):
    k = round((z-FLOOR)/STEP+.49)
    if side == 1:
        k = max(k, 2)            # the annex covers the first two floors
    while FLOOR+k*STEP+3.3 <= top:
        f = FLOOR+k*STEP
        for b, s in enumerate(centers):
            on = occupied(side, k, b)
            if m.detail:
                w.panel(s, f+.88, width+.24, 2.4, TRIM, .08)
            w.panel(s, f+1.0, width, 2.16, lamp(side, k, b) if on else PANE, .16)
        k += 1


def plan(z):
    """The outline changes as corners open and the setbacks take over."""
    ring = []
    south = z < 195.5
    if south:
        ring += [(-36, -21.8)] if z < 43.5 else [(-36, -16.8), (-32.5, -16.8), (-32.5, -21.8)]
        if z >= 147.5:
            ring += [(-8.4, -21.8), (-8.4, -15), (8.4, -15), (8.4, -21.8)]
        ring += [(36, -21.8)] if z < 51.5 else [(32.5, -21.8), (32.5, -16.8), (36, -16.8)]
    else:
        ring += [(-36, -16.8), (-8.4, -16.8), (-8.4, -15), (8.4, -15), (8.4, -16.8), (36, -16.8)]
    if z >= 187.5:
        ring += [(36, -8.4), (32.8, -8.4), (32.8, -.7), (36, -.7)]
    ring += [(36, 7.9), (32.5, 7.9), (32.5, 17.1)]
    if z >= 127.5:
        ring += [(7.6, 17.1), (7.6, 14.8), (-8.4, 14.8), (-8.4, 17.1)]
    ring += [(-32.5, 17.1), (-32.5, 7.9), (-36, 7.9)]
    if z >= 187.5:
        ring += [(-36, -.7), (-32.8, -.7), (-32.8, -8.4), (-36, -8.4)]
    return ring


def tower(m):
    levels = [12.5, 43.5, 51.5, 127.5, 147.5, 187.5, 195.5, 211.5]
    for z, top in zip(levels, levels[1:]):
        ring = plan(z)
        for w in m.walls(ring):
            (x, y), (u, v), L = w.a, w.b, w.length
            end = abs(x) == 36 and x == u
            shoulder = z == 195.5 and y == v == -16.8
            behind = y == v == -15
            w.panel(L/2, z, L, top-z, GREY if end or shoulder else BLUE if behind else PALE, 0)
            if behind:
                continue
            side = (0 if y == v and y < 0 else 2 if y == v else 1 if x > 0 else 3)
            if shoulder:
                centers = [L*(i+.5)/7 for i in range(7)]
                punched(m, w, z, 208, 4+(x > 0), centers, 2.35)
            elif end:
                # Five square windows in the middle, ribbons toward the corners.
                lo, hi = min(y, v), max(y, v)
                def at(q):
                    return q-y if v > y else y-q
                limit = 208 if z == 195.5 else top
                punched(m, w, z, limit, side, [at(CX+3.42*i) for i in range(-2, 3)
                                               if lo+.9 < CX+3.42*i < hi-.9])
                for q0, q1 in ((lo, CX-8.7), (CX+8.7, hi)):
                    if q1-q0 > 2:
                        a, b = sorted((at(q0), at(q1)))
                        ribbons(m, w, z, limit, side+6, a+.2, b-.1)
            elif L > 3 and abs(x) != 32.8 and not (x == u and abs(x) < 9):
                ribbons(m, w, z, top, side+(10 if L < 6 else 0))
            elif L > 6 and x == u:
                ribbons(m, w, z, top, side+14)
    m.cap(plan(200), 211.5, ROOF)
    # Only the exposed ledge at each setback needs a roof.
    for x0, x1, y0, y1, z in ((-36, -32.5, -21.8, -16.8, 43.5), (32.5, 36, -21.8, -16.8, 51.5),
                              (-8.4, 7.6, 14.8, 17.1, 127.5), (-8.4, 8.4, -21.8, -15, 147.5),
                              (32.8, 36, -8.4, -.7, 187.5), (-36, -32.8, -8.4, -.7, 187.5),
                              (-32.5, -8.4, -21.8, -16.8, 195.5), (8.4, 32.5, -21.8, -16.8, 195.5)):
        m.cap([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z, ROOF)
    # Raised parapets on the central band.
    for x, wide in ((-22.2, 27.6), (22.2, 27.6)):
        m.box(x, -16.55, 211.5, wide, .5, 2.5, GREY, top=TRIM, bottom=False)
    for x in (-24.6, 24.6):
        m.box(x, 7.65, 211.5, 22.8, .5, 2.5, GREY, top=TRIM, bottom=False)
    for x in (-35.75, 35.75):
        m.box(x, -12.35, 211.5, .5, 7.9, 2.5, GREY, top=TRIM, bottom=False)
        m.box(x, 3.35, 211.5, .5, 8.1, 2.5, GREY, top=TRIM, bottom=False)


def crown(m):
    n = 16 if m.detail else 10
    outer, inner = lens(0, n), lens(2.1, n)
    m.sides(outer, 174, outer, 222.5, BLUE)
    m.sides(outer, 222.5, outer, 228, CREST)
    m.cap(outer, 228, TRIM, holes=[inner])
    m.sides(inner[::-1], 219.4, inner[::-1], 228, SHADE)
    m.cap(inner, 219.4, ROOF)
    # The lens continues down into the tall slot on Fifth Street.
    r = (36.5**2+12.8**2)/25.6
    slot = [(x, CX-12.8+r-(r*r-x*x)**.5) for x in ((-8.4, -4.2, 0, 4.2, 8.4) if m.detail else (-8.4, 0, 8.4))]
    for a, b in zip(slot, slot[1:]):
        w = m.wall(a, b)
        w.panel(w.length/2, 147.5, w.length, 26.5, BLUE, 0)
        for k in range(12 if m.detail else 0):
            w.panel(w.length/2, 147.6+k*4, w.length, .18, TRIM, .2)
    if m.detail:
        for w in m.walls(outer):
            for z in (195.6, 199.5, 203.5, 207.5, 211.6, 215.5, 219.5, 222.4, 225.2, 227.7):
                w.panel(w.length/2, z, w.length, .2, TRIM, .1)
            w.panel(.08, 174, .16, 54, TRIM, .12)
    # Aviation platform across the lens. Plain target, no letters or numbers.
    m.box(.2, CX, 219.4, 16.8, 19.2, 8.75, PALE, top=metal("d9dcda"), bottom=False)
    red = metal("c4564f")
    for x, y, w, d in ((.2, CX-7.9, 16, .7), (.2, CX+7.9, 16, .7),
                       (-7.45, CX, .7, 15.1), (7.85, CX, .7, 15.1)):
        m.quad(*[(*p, 228.24) for p in rectangle(x, y, w, d)], red)
    if m.detail:
        for i in range(20):
            p = [(.2+q*cos(j*.314159), CX+q*sin(j*.314159))
                 for q, j in ((3.4, i), (4, i), (4, i+1), (3.4, i+1))]
            m.quad(*[(*a, 228.24) for a in p], red)
    # Cooling plant west of the platform, smaller cabins east of it.
    m.box(-17.4, -5, 219.4, 17.2, 8.6, 5.7, ROOF, bottom=False)
    for x in (-23, -18.2, -13.4):
        m.column(x, -4.6, 225.1, 2.15, 2.8, TRIM, 14 if m.detail else 6, cap=SHADE)
    for x, y, w, d, h in ((13.6, -4.5, 4.4, 2.4, 5), (12, -8, 3, 2.6, 4), (20, -1.4, 3.4, 2.6, 3.1)):
        m.box(x, y, 219.4, w, d, h, ROOF, bottom=False)


def street(m):
    """Granite colonnade, corner entry and the finned intake on Grand Avenue."""
    m.cap(plan(13), 12.5, DARK)
    hall = [(-24, -17.4), (36, -17.4), (36, 7.9), (32, 7.9), (32, 12.8), (-31.6, 12.8),
            (-31.6, -8.6), (-24, -8.6)]
    m.prism(hall, 0, 12.5, SHADE, cap=False)
    for k, w in enumerate(m.walls(hall)):
        if w.length < 9 or k == 1:
            continue
        n = round(w.length/7.6)
        for i in range(n):
            s = w.length*(i+.5)/n
            if (i*2+k) % 5 < 3:
                w.panel(s, .5, w.length/n-1.1, 5.4, warm("80796f"), .12)
            if m.detail:
                w.panel(s, 6.2, w.length/n-.5, .3, TRIM, .2)
                w.panel(s-w.length/n/2+.2, 0, .3, 12.4, TRIM, .22)
    for w in m.walls(plan(13)):                       # deep beam over the colonnade
        w.panel(w.length/2, 12.5, w.length, 2.9, DARK, .3)
    for x in (-35, -27, -19, -11, -3, 5, 13, 21, 29, 35):
        m.box(x, -20.9, 0, 1.7, 1.7, 12.5, DARK, top=False, bottom=False)
        if abs(x) < 32 and (m.detail or x in (-27, -11, 5, 21)):
            m.box(x, 16.2, 0, 1.7, 1.7, 12.5, DARK, top=False, bottom=False)
    for y in (-14, 7):
        m.box(-35.1, y, 0, 1.7, 1.7, 12.5, DARK, top=False, bottom=False)
    m.box(-34, -3.2, 0, 4, 11, 12.5, DARK, top=False, bottom=False)
    m.prism([(-36, -6.2), (-36, -2.9), (-38.3, CX)], 0, 23, metal("a39c94"))
    if m.detail:
        for w in (m.wall((-36, -2.9), (-38.3, CX)), m.wall((-38.3, CX), (-36, -6.2))):
            for i in range(30):
                w.panel(w.length/2, .8+i*.74, w.length-.1, .2, DARK, .06)
    m.column(-29.6, -14.6, 0, 3.7, 4.6, glass("5f7c8c"), 20 if m.detail else 10)
    m.column(-29.6, -14.6, 4.6, 4.0, 3.4, TRIM, 20 if m.detail else 10)
    for x in (8.9, 16.9, 24.9):                       # framed bays lower on Fifth
        m.box(x, -20.4, .8, 6.6, 2.2, 9.6, DARK, bottom=False)
        w = m.wall((x-3.3, -21.5), (x+3.3, -21.5))
        w.panel(3.3, 1.4, 5.9, 8.4, PANE, .1)
        if m.detail:
            for i in range(1, 4):
                w.panel(3.3, 1.4+i*2.1, 5.9, .16, TRIM, .16)
                w.panel(.35+i*1.475, 1.4, .16, 8.4, TRIM, .17)
    for x, y in ((-29.6, -19), (-7, -19.4), (17, -20), (-12, 15), (12, 15)):
        m.light(x, y, 3.2, 8, "ffd195")


def annex(m):
    """Low corner building toward Olive Street."""
    x, y, wide, deep = 48.25, -7.05, 24.5, 29.9
    ring = rectangle(x, y, wide, deep)
    m.prism(ring, 0, 21.6, DARK, cap=ROOF)
    for k, w in enumerate(m.walls(ring)):
        if k == 3:
            continue
        w.box(w.length/2, 21.6, w.length, .45, 1, DARK, -.24, top=TRIM)
        n = 4
        for row, z in enumerate((2.0, 9.0)):
            for i in range(n):
                s = w.length*(i+.5)/n
                on = (i*3+row*2+k) % 7 == 0
                if m.detail:
                    w.panel(s, z-.15, 4.3, 5.1, TRIM, .08)
                w.panel(s, z, 4.0, 4.8, lamp(k, row, i) if on else PANE, .16)
        w.panel(w.length/2, 15.9, w.length-1.4, 4.0, PANE, .16)
        for i in range(8):
            if (i*5+k*3) % 11 < 2:
                w.panel(.7+(w.length-1.4)*(i+.5)/8, 16.1, 2.5, 3.6, lamp(k, 3, i), .24)
            if m.detail:
                w.panel(.7+(w.length-1.4)*i/8, 15.9, .16, 4.0, TRIM, .28)
    m.box(42.4, -7.9, 21.6, 12.2, 10.2, 2.6, ROOF, bottom=False)
    if m.detail:
        for i in range(3):
            m.column(39+i*3.4, -7.9, 24.2, 1.1, .35, TRIM, 10, cap=SHADE)


def build(m):
    street(m)
    tower(m)
    crown(m)
    annex(m)
