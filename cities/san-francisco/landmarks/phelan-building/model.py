"""Phelan Building, 760 Market Street, with the low corner store sharing its survey outline.

East and north metres from the survey point inside the light court. Heights are
above a 13.3 m street datum. See source.json for measurements and estimates.
"""
from math import cos, sin, pi, radians
from art import ashlar, clay, glass, metal, warm, window
from details import flag

SITE = [(-47.4, -10.8), (-39.9, -56.8), (-39.2, -57.3), (-34.0, -59.0), (-33.0, -58.6),
        (-7.4, -34.5), (63.8, 36.2), (65.5, 38.6), (64.7, 41.5), (61.5, 42.8),
        (-26.1, 28.8), (-22.8, 8.7), (-20.1, 7.8), (-16.2, 9.9), (-13.8, 5.2),
        (-12.6, -2.1), (-24.8, -4.3), (-24.5, -6.5)]
PLACE = dict(name="Phelan Building", at=[-122.4056806, 37.7863555], angle=0,
             group="building", order=65, view=[19, 8, 24, 18.25, 54, -132],
             detail=58, replace=[SITE])

CREAM, PALE, SHADE = "eadcbd", "f5ead0", "cbb990"
STONE = ashlar(CREAM)
IRON, IRON2 = "2d333c", "434b55"
PANE = glass("50616a")
SHOP = warm("5a6a70")
ROOF = "d9d5c9"

A, B = (-7.4, -34.5), (-26.1, 28.8)      # Market and O'Farrell party corners
T1, T2 = (64.05, 36.45), (61.45, 42.8)   # where the rounded prow begins and ends
CENTRE, R = (61.75, 39.4), 3.4
# Remaining party walls, anticlockwise from B back towards A.
WEST = [(-22.8, 8.7), (-20.1, 7.8), (-16.2, 9.9), (-15.4, 4.9), (-13.8, 5.2), (-12.6, -2.1)]
COURT = [(-9.1, 15.6), (-8.8, 10.6), (-7.5, 9.0), (-7.8, 6.3), (-6.4, 3.9), (-6.8, .6),
         (-5.7, -2.1), (-6.3, -4.7), (-2.6, -8.75), (24.6, 18.1), (22.1, 20.0)]
FLOOR, PITCH = 12.2, 4.0                 # third floor, then eight equal storeys
TOP = 48.6


def street(q=0, n=9):
    """Both street fronts and the prow, offset outward by q."""
    a0, a1 = radians(-44.8), radians(99.1)
    path = [(A[0]+q*cos(a0), A[1]+q*sin(a0))]
    for i in range(n+1):
        a = a0+(a1-a0)*i/n
        path.append((CENTRE[0]+(R+q)*cos(a), CENTRE[1]+(R+q)*sin(a)))
    return path+[(B[0]+q*cos(a1), B[1]+q*sin(a1))]


def band(m, z, h, q, tint, inner=0, under=True, n=9):
    """A moulding along the street, open at the two party walls."""
    out, back = street(q, n), street(inner, n)
    for a, b, c, d in zip(out, out[1:], back, back[1:]):
        m.quad((*a, z), (*b, z), (*b, z+h), (*a, z+h), tint)
        m.quad((*a, z+h), (*b, z+h), (*d, z+h), (*c, z+h), tint)
        if under:
            m.quad((*c, z), (*d, z), (*b, z), (*a, z), tint)
    for a, c in ((back[0], out[0]), (out[-1], back[-1])):
        m.quad((*a, z), (*c, z), (*c, z+h), (*a, z+h), tint)


def occupied(face, bay, row, k):
    """The same sparse rooms at both levels of detail."""
    return (bay*37+row*53+k*19+face*71+bay*row*7+row*row*3) % 17 < 4


def front(m, w, face, bays):
    step = w.length/bays
    fine = m.detail
    for j in range(bays):
        mid = (j+.5)*step
        # Dark iron storefronts, transoms and second-floor windows.
        w.panel(mid, .5, step-1.0, 3.5, SHOP if (j*5+face) % 7 < 4 else PANE, .06)
        if fine:
            w.panel(mid, 4.15, step-1.0, 1.05, PANE, .06)
            for k in (-1, 0, 1):
                w.panel(mid+k*1.88, 6.75, 1.62, 3.3,
                        window("62717a") if occupied(face+5, j, 9, k) else PANE, .07)
            for k in (-1, 1):
                w.panel(mid+k*step*.155, .5, .13, 3.5, IRON2, .11)
        else:
            w.panel(mid, 6.75, 5.3, 3.3, PANE, .07)
        # Seven rows of triple windows between full-height piers.
        for row in range(7):
            z = FLOOR+row*PITCH+.85
            if fine:
                for k in (-1, 0, 1):
                    w.panel(mid+k*1.62, z, 1.18, 2.55,
                            window("5e6d73") if occupied(face, j, row, k) else PANE, .06)
            else:
                w.panel(mid, z, 4.42, 2.55, PANE, .06)
                for k in (-1, 0, 1):
                    if occupied(face, j, row, k):
                        w.panel(mid+k*1.62, z, 1.18, 2.55, window("5e6d73"), .16)
        # The broad arch over the top-floor triplet.
        z = FLOOR+7*PITCH+.55
        w.arch(mid, z, 4.9, 3.75, PANE, .06, 8 if fine else 5)
        for k in (-1, 0, 1):
            if occupied(face, j, 7, k):
                w.panel(mid+k*1.5, z+.1, 1.05, 1.95, window("5e6d73"), .16)
        if fine:
            for k in (-1, 1):
                w.panel(mid+k*.76, z, .32, 3.55, CREAM, .19)
            for i in range(8):
                def at(t, r):
                    return w.pt(mid+r*cos(pi*t/8), z+1.3+r*sin(pi*t/8), .3)
                m.quad(at(i, 2.4), at(i, 2.85), at(i+1, 2.85), at(i+1, 2.4), PALE)
            w.box(mid, z+3.62, .5, .5, .75, PALE, .22)
            w.box(mid, FLOOR+PITCH-.5, 3.6, .7, .34, PALE, .3)    # third-floor hood
            w.box(mid, z-.62, 2.3, .6, .42, SHADE, .34)
    for j in range(bays+1):
        s = min(max(j*step, .55), w.length-.55)
        w.box(s, .0, .95, .5, 10.7, IRON, .1, top=False)
        w.box(s, FLOOR, 1.12, .56, 24.0, PALE, .12, top=False)
        w.box(s, FLOOR+24.7, 1.0, .44, 3.5, PALE, .1)
        if fine:
            for i in range(4):
                w.box(s, FLOOR+.25+i*.95, 1.42, .72, .56, CREAM, .13)
            w.box(s, 35.1, .85, .8, 1.05, SHADE, .24)
            w.box(s, 42.7, .55, .42, 1.6, SHADE, .16)
            w.box(s, 47.5, .62, .5, .72, PALE, 1.02)               # cornice crest
            w.box(s, 48.0, .5, .3, 1.9, PALE, .06)
    if fine:
        count = bays*4
        for i in range(count):
            w.box((i+.5)*w.length/count, 45.72, .52, 1.0, .72, SHADE, .55, top=False)


def prow(m):
    """Three windows on each floor of the rounded corner."""
    fine = m.detail
    for k, angle in enumerate((-9, 27, 63)):
        a = radians(angle)
        half = .23 if k == 1 else .18
        def pane(z, h, tint, q=.09, spread=half):
            # Two chords hug the curved drum.
            pts = [(CENTRE[0]+(R+q)*cos(a+t*spread), CENTRE[1]+(R+q)*sin(a+t*spread))
                   for t in (-1, 0, 1)]
            for p, r in zip(pts, pts[1:]):
                m.quad((*p, z), (*r, z), (*r, z+h), (*p, z+h), tint)
        pane(.5, 3.5, SHOP)
        pane(6.75, 3.3, window("6b777d") if k == 1 else PANE)
        for row in range(8):
            tint = window("5e6d73") if occupied(3, k, row, 1) else PANE
            pane(FLOOR+row*PITCH+.85, 2.55, tint)
            if fine and row == 7:
                pane(FLOOR+row*PITCH+3.4, .42, tint, spread=half*.62)
        if fine:
            for t in (-1, 1):
                q = a+t*(half+.05)
                m.box(CENTRE[0]+(R+.1)*cos(q), CENTRE[1]+(R+.1)*sin(q), FLOOR, .22, .26,
                      31.6, PALE, q+pi/2, top=False, bottom=False)
    if fine:
        for i in range(9):
            a = radians(-38+i*16.3)
            m.box(CENTRE[0]+(R+.55)*cos(a), CENTRE[1]+(R+.55)*sin(a), 45.72, .52, 1.0, .72,
                  SHADE, a+pi/2, top=False)
    # Plain cartouche and raised parapet below the flagpole.
    a = radians(27)
    m.box(CENTRE[0]+(R+.1)*cos(a), CENTRE[1]+(R+.1)*sin(a), 47.5, 1.7, .8, 3.7, PALE, a+pi/2)


def skylight(m, x, y, w, d, angle, z=TOP):
    c, s = cos(angle), sin(angle)
    def at(u, v, h):
        return (x+u*c-v*s, y+u*s+v*c, h)
    ring = [(-w/2, -d/2), (w/2, -d/2), (w/2, d/2), (-w/2, d/2)]
    low = [at(*p, z+.35) for p in ring]
    r = max(0, (w-d)/2)
    e, f = at(-r, 0, z+1.2), at(r, 0, z+1.2)
    pane = glass("8298a0")
    m.sides([p[:2] for p in low], z, [p[:2] for p in low], z+.35, PALE)
    if r:
        m.quad(low[0], low[1], f, e, pane)
        m.quad(low[2], low[3], e, f, pane)
    else:
        m.tri(low[0], low[1], e, pane)
        m.tri(low[2], low[3], e, pane)
    m.tri(low[1], low[2], f, pane)
    m.tri(low[3], low[0], e, pane)
    if m.detail:
        for a, b in ((low[0], e), (low[1], f), (low[2], f), (low[3], e)):
            m.beam(a, b, .07, PALE, 3)


def roof(m):
    ofarrell, market = radians(9.1), radians(44.8)
    for x, y in [(51.5, 36), (44.7, 34.8), (38.1, 33.8), (31.4, 32.7), (24.8, 31.7),
                 (11.8, 27.4), (5.2, 26.4), (-1.5, 25.4), (-8.1, 24.3)]:
        skylight(m, x, y, 4.6, 2.3, ofarrell)
    for x, y in [(53.2, 32.6), (48.9, 27.8), (44.1, 23.1), (39.5, 18.4), (28.5, 10.8),
                 (23.9, 6.2), (19.1, 1.4), (14.5, -3.2), (9.9, -7.8), (5.2, -12.4)]:
        skylight(m, x, y, 4.6, 2.3, market)
    skylight(m, -21.4, 23.6, 4.5, 4.5, ofarrell)
    skylight(m, -3.4, -22.5, 4, 4, market)
    skylight(m, -7.3, -18.6, 2.6, 2.6, market)
    # Tall plant room, the lower link and Phelan's eight-sided pavilion.
    m.prism([(22.1, 25.6), (23.7, 19.7), (28.7, 14.9), (35.8, 21.9), (32.4, 27.5)],
            TOP, 56.4, "c5b291", cap="d6cbb8")
    m.prism([(30.0, 27.3), (32.5, 27.4), (35.8, 21.9), (37.7, 20.6), (40.5, 24.5),
             (38.0, 30.2), (29.5, 30.0)], TOP, 52.1, "d3ab86", cap="cfc4b0")
    octagon = [(38.4, 31.25), (37.75, 29.4), (39.3, 25.3), (41.5, 24.4), (44.3, 25.6),
               (44.9, 27.5), (43.4, 31.75), (40.9, 32.2)]
    cx, cy = 41.3, 28.3
    def grow(k):
        return [(cx+(x-cx)*k, cy+(y-cy)*k) for x, y in octagon]
    m.prism(octagon, TOP, 52.4, "dcb48f", cap=False)
    m.prism(grow(1.12), 52.4, 53.3, clay("ad7a5c"), cap="d8cfbf", roof=grow(.72), bottom=True)
    face = m.wall(octagon[5], octagon[6])
    for s in (.3, .7):
        face.arch(face.length*s, TOP+.3, 1.45, 3.0, warm("596466"), .06, 6 if m.detail else 3)
    # Western lift rooms and boiler stack.
    m.box(-21.6, 17.4, TOP, 7.3, 8.2, 5.3, "cfc2a7", ofarrell, "ddd6c8")
    m.box(-11.9, 20.0, TOP, 3.2, 4.6, 5.7, "b9b5aa", ofarrell, "cac7bf")
    m.box(-15.8, 19.4, TOP, 2.1, 5.6, 2.9, metal("9ba1a1"), ofarrell)
    m.column(-22.4, 12.5, TOP, 1.05, 10.1, "5d5148", 10, cap="302d2b")
    if not m.detail:
        return
    for corners in ([(22, 26.3), (29, 27.5), (28.6, 30.1), (21.6, 29)],
                    [(29.3, 15), (30.6, 13.2), (35.6, 18.3), (34.2, 20)]):
        for i, p in enumerate(corners):
            q = corners[(i+1) % 4]
            m.beam((*p, TOP), (*p, 54), .17, "76563f", 4)
            m.beam((*p, 54), (*q, 54), .17, "76563f", 4)
        m.beam((*corners[0], TOP), (*corners[1], 54), .13, "76563f", 4)
        m.beam((*corners[2], TOP), (*corners[3], 54), .13, "76563f", 4)
    for x, y, w, h in [(24.6, 12.9, 2.2, 1.9), (21, 11.6, 1.7, 1.4), (15.4, 9.1, 2.3, 1.4),
                       (4.4, -6.4, 1.7, 1), (-3.8, 19.8, 1.8, 1.1), (9.6, 22.1, 1.8, 1.2),
                       (8, 29.6, 1.6, 1.3), (-5.3, 27.4, 1.6, 1.3), (46.6, 31.8, 1.5, 1.4)]:
        m.box(x, y, TOP, w, w*.8, h, metal("a6aaa7"), market, bottom=False)


def corner_store(m):
    """The four-storey neighbour at 2 Stockton, part of the same survey outline."""
    white, trim = "ded8ca", "eee8da"
    ring = [(-47.4, -10.8), (-39.9, -56.8), (-39.2, -57.3), (-34.0, -59.0), (-33.0, -58.6),
            (-7.75, -34.2), (-12.75, -2.15), (-24.8, -4.3), (-24.5, -6.5)]
    m.prism(ring, -3, 17.2, white, cap=ROOF)
    m.prism([(-39.9, -10.6), (-31.2, -54.7), (-18.9, -42.8), (-19.2, -35.8), (-9.6, -31.0),
             (-13.2, -3.0), (-24.4, -5.2), (-24.7, -8.0)], 17.2, 21.1, "c9c4b8", cap="c5c3bb")
    m.box(-12.6, -19.2, 21.1, 3.6, 6.6, 4.9, "bdb9ae", radians(9.1), bottom=False)
    fronts = [(m.wall(ring[0], ring[1]), 8), (m.wall(ring[4], ring[5]), 6)]
    for face, (w, bays) in enumerate(fronts):
        step = w.length/bays
        w.box(w.length/2, 16.3, w.length, .9, 1.0, trim, .3)
        w.box(w.length/2, 17.3, w.length, .3, 1.0, white, -.2)
        w.box(w.length/2, 4.8, w.length, .5, .55, trim, .2)
        for j in range(bays):
            mid = (j+.5)*step
            w.panel(mid, .4, step*.82, 4.0, SHOP if (j+face) % 3 else PANE, .06)
            w.arch(mid, 6.0, step*.6, 9.2, PANE, .06, 8 if m.detail else 5)
            if (j*3+face) % 5 == 1:
                w.panel(mid, 6.3, step*.27, 2.6, window("65747a"), .16)
            if m.detail:
                w.panel(mid, 9.4, step*.6, .28, trim, .19)
                w.panel(mid, 6.0, .2, 8.9, trim, .19)
                w.box(mid, 15.05, .55, .4, .8, trim, .15)
    chamfer = m.wall(ring[2], ring[3])
    chamfer.panel(chamfer.length/2, .4, 3.9, 4.0, SHOP, .06)
    chamfer.arch(chamfer.length/2, 6, 3.2, 9.2, PANE, .06, 8 if m.detail else 5)
    chamfer.box(chamfer.length/2, 16.3, chamfer.length+.8, .9, 1.0, trim, .3)
    if m.detail:
        for x, y in [(-22, -20), (-20, -23), (-18.6, -19.5)]:
            m.box(x, y, 21.1, 2.4, 2.4, 1.4, metal("9ba19f"), radians(9.1), bottom=False)
        m.box(-28, -34, 21.1, 1.6, 2.4, 1.1, metal("a9aca7"), radians(9.1), bottom=False)


def build(m):
    corner_store(m)
    line = street()
    shape = line+WEST
    # One continuous shell, dark iron below and glazed terra cotta above.
    for i, (a, b) in enumerate(zip(shape, shape[1:]+shape[:1])):
        public = i < len(line)-1
        for z, top, tint in ((-3, 11.2, IRON), (11.2, TOP, STONE)) if public else ((-3, TOP, "ddd2bb"),):
            m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)
    m.cap(shape, TOP, ROOF, [COURT])
    well = COURT[::-1]
    m.sides(well, 8, well, TOP, "ded5c2")
    m.cap(COURT, 8, "8c8f8c")
    m.prism([(-2.6, 1.3), (-2.6, -8.0), (16.7, 10.8), (11.4, 14.7)], 8, 12.2, "a5a49b")
    # Street mouldings. Only the strongest survive at a distance.
    band(m, 11.2, 1.0, .38, PALE)
    band(m, 35.95, .6, .55, PALE)
    band(m, 45.0, .7, .35, PALE)
    band(m, 46.45, 1.05, 1.3, PALE)
    band(m, 47.5, 2.4, .05, CREAM, -.45, False)
    if m.detail:
        band(m, 5.45, .8, .3, IRON2)
        band(m, 10.45, .3, .26, IRON2)
        band(m, 39.95, .4, .33, PALE)
        for row in range(1, 6):
            band(m, FLOOR+row*PITCH+.5, .26, .24, PALE, under=False)
        band(m, 49.75, .22, .2, PALE, -.5)
    # Inner face of the parapet and low copings on the party walls and court.
    inside = street(-.45)
    for a, b in zip(inside, inside[1:]):
        m.quad((*b, TOP), (*a, TOP), (*a, 49.9), (*b, 49.9), CREAM)
    front(m, m.wall(line[0], line[1]), 0, 14)
    front(m, m.wall(line[-2], line[-1]), 1, 13)
    prow(m)
    roof(m)
    flag(m, 61.5, 39.2, TOP, 13.6, 1.35)
    if m.detail:
        path = [B]+WEST+[A]
        for a, b in zip(path, path[1:]):
            w = m.wall(a, b)
            w.box(w.length/2, TOP, w.length, .4, .8, CREAM, -.22)
        for a, b in zip(well, well[1:]+well[:1]):
            w = m.wall(a, b)
            w.box(w.length/2, TOP, w.length, .3, .6, CREAM, -.17)
    # Small punched windows on the party walls and the court's long sides.
    for face, (a, b, low, n) in enumerate([(WEST[-1], A, 6, 9), (B, WEST[0], 8, 5)]):
        w = m.wall(a, b)
        for row in range(low-3, 9):
            for j in range(n):
                on = occupied(face+7, j, row, 0)
                if m.detail or on:
                    w.panel((j+.5)*w.length/n, FLOOR+(row-1)*PITCH+1.1, 1.15, 1.8,
                            window("5e6d73") if on else PANE, .06)
    for face, (a, b, n) in enumerate([((22.1, 20), (-9.1, 15.6), 10), ((-2.6, -8.75), (24.6, 18.1), 12)]):
        w = m.wall(b, a)
        for row in range(1, 9):
            for j in range(n):
                on = occupied(face+9, j, row, 1)
                if on or (m.detail and row > 3):
                    w.panel((j+.5)*w.length/n, FLOOR+(row-1)*PITCH+.9, 1.4, 2.1,
                            window("5e6d73") if on else PANE, .06)
    # One stack of windows in each shallow bay on the court's west side.
    for i in (0, 2, 4, 6):
        w = m.wall(COURT[i+1], COURT[i])
        for row in range(1, 9):
            on = occupied(11, i, row, 0)
            if on or (m.detail and row > 3):
                w.panel(w.length/2, FLOOR+(row-1)*PITCH+.9, 1.8, 2.1,
                        window("5e6d73") if on else PANE, .06)
