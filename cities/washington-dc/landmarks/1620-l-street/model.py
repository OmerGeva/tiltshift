"""1620 L Street NW: a gabled granite front with ribbon glazing and a third-floor terrace."""
from math import sin, pi
from art import ashlar, glass, metal, pavers, rectangle, warm
from details import roundel

PLACE = dict(
    name='1620 L Street',
    at=[-77.0376014, 38.90341],
    angle=0,
    group='building',
    order=640,
    detail=60,
    # Survey volumes 2675 (the tower) and 2674 (its street terrace).
    replace=[[-1, 0, 5, 5], [-15.5, 17.3, 3, 3]],
    view=[1, 14, 19, 18.35, 50, 126],
)

# Surveyed plan. The north front faces L Street.
WEST, EAST, FRONT = -9.58, 19.14, 23.72
AXIS = (WEST+EAST)/2
HALF = (EAST-WEST)/2
SHOULDER_LINE = 17.0        # the flat roof ends here, away from the gable
ROOF, TOP = 39.4, 45.4      # survey median and maximum
BASE = 10.4                 # cornice over the three-storey base
FLOOR = (ROOF-BASE)/9
EAVE = BASE+6*FLOOR
FLAT, RUN, RISE = 5.5, 4.6, ROOF-EAVE
DEEP = 4.8                  # run of the slope that faces the street

stone = ashlar("bfb8b4")
pale = "d2cbc5"
shade = "a39c99"
plinth = "4a4344"
pane = glass("5f919f")
deep = glass("3f5f6c")
room = [warm("6d8b8c"), warm("7d8a80"), warm("64858c")]
steel = metal("9fb0b5")
white = "d0cec8"


def face(m, points, tint, normal):
    """A planar polygon, wound to match its outward direction."""
    a, b, c = points[:3]
    u, v = [q-p for p, q in zip(a, b)], [q-p for p, q in zip(a, c)]
    n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
    if sum(p*q for p, q in zip(n, normal)) < 0:
        points = points[::-1]
    for i in range(1, len(points)-1):
        m.tri(points[0], points[i], points[i+1], tint)


def occupied(floor, bay, side):
    k = (floor*37+bay*61+side*89+floor*bay*17) % 101
    return k < 20


def ribbon(w, z, h, a, b, floor, side, *, a2=None, b2=None, bay=1.55):
    """Strip glazing, with a few individual rooms lit. a2 and b2 are the
    upper ends where a strip meets the slope of the gable."""
    a2, b2 = a if a2 is None else a2, b if b2 is None else b2
    lo, hi = max(a, a2), min(b, b2)
    m = w.model
    if hi > lo:
        n = max(1, round((hi-lo)/bay))
        step = (hi-lo)/n
        start = 0
        for i in range(n+1):
            on = i < n and occupied(floor, i, side)
            if i < n and not on:
                continue
            if i > start:
                w.panel(lo+(start+i)*step/2, z, (i-start)*step, h, pane, .06)
            if on:
                w.panel(lo+(i+.5)*step, z, step, h, room[(i+floor) % 3], .06)
            start = i+1
        if m.detail:
            for i in range(1, n):
                w.panel(lo+i*step, z, .07, h, deep, .085)
    for low, high, edge in ((a, a2, lo), (b, b2, hi)):
        if abs(low-high) > .05:
            tip = z if (low < high) == (edge == lo) else z+h
            other = z+h if tip == z else z
            out = low if tip == z else high
            normal = (w.sn, -w.cs, 0)
            face(m, [w.pt(edge, z, .06), w.pt(edge, z+h, .06), w.pt(out, tip, .06)],
                 pane, normal)


def level(j):
    return BASE+j*FLOOR+.72, 1.96


def reach(z):
    """Half width of the front gable at this elevation."""
    return FLAT+RUN*(ROOF-z)/RISE


def gable(m):
    y0, y1 = SHOULDER_LINE, FRONT
    # Front and side planes, including the vertical parts of each gable.
    f = [(AXIS+s*u, y1, z) for s, u, z in (
        (-1, HALF, -2.5), (1, HALF, -2.5), (1, HALF, EAVE), (1, FLAT+RUN, EAVE),
        (1, FLAT, ROOF), (-1, FLAT, ROOF), (-1, FLAT+RUN, EAVE), (-1, HALF, EAVE))]
    face(m, [f[0], f[1], f[2], f[7]], stone, (0, 1, 0))
    face(m, [f[6], f[3], f[4], f[5]], stone, (0, 1, 0))
    m.quad((AXIS-FLAT, y0, ROOF), (AXIS+FLAT, y0, ROOF),
           (AXIS+FLAT, y1, ROOF), (AXIS-FLAT, y1, ROOF), white)
    slate, rib = metal("53656f"), metal("8b9ca3")
    for s in (-1, 1):
        def p(u, y, z, s=s):
            return (AXIS+s*u, y, z)
        valley = p(FLAT+RUN, y0+DEEP, EAVE)
        inner = p(FLAT, y0, ROOF)
        face(m, [inner, valley, p(FLAT+RUN, y1, EAVE), p(FLAT, y1, ROOF)], slate, (s, 0, 1))
        face(m, [inner, valley, p(HALF, y0+DEEP, EAVE), p(HALF, y0, ROOF)], slate, (0, 1, 1))
        face(m, [valley, p(HALF, y0+DEEP, EAVE), p(HALF, y1, EAVE), p(FLAT+RUN, y1, EAVE)],
             shade, (0, 0, 1))
        face(m, [p(HALF, y0, -2.5), p(HALF, y1, -2.5), p(HALF, y1, EAVE),
                 p(HALF, y0+DEEP, EAVE), p(HALF, y0, ROOF)], stone, (s, 0, 0))
        # Copings trace the zigzag in both scales.
        n = 5 if m.detail else 4
        path = [p(HALF, y0, ROOF), p(HALF, y0+DEEP, EAVE), p(HALF, y1, EAVE),
                p(FLAT+RUN, y1, EAVE), p(FLAT, y1, ROOF)]
        m.rail(path, .24, pale, n)
        if m.detail:
            # Raised seams meet on the diagonal valley.
            for i in range(1, 7):
                t = i/7
                u, y, z = FLAT+RUN*t, y0+DEEP*t, ROOF-RISE*t+.17
                m.beam(p(u, y, z), p(u, y0, ROOF+.17), .055, rib, 3)
                m.beam(p(u, y, z), p(FLAT, y, ROOF+.17), .055, rib, 3)
            for u in (11.3, 12.5, 13.6):
                m.beam(p(u, y0+DEEP, EAVE+.17), p(u, y0, ROOF+.17), .055, rib, 3)
    m.beam((AXIS-FLAT, y1, ROOF), (AXIS+FLAT, y1, ROOF), .26, pale, 5 if m.detail else 4)


def street_front(m):
    w = m.wall((EAST, FRONT), (WEST, FRONT))
    c = HALF
    for j in range(6):
        z, h = level(j)
        for s in (-1, 1):
            for k, (a, b) in enumerate(((4.35, 9.85), (10.4, 14.05))):
                lo, hi = sorted((c+s*a, c+s*b))
                ribbon(w, z, h, lo, hi, j, 2*k+(s > 0))
            if j < 5:
                w.panel(c+s*2.95, z, 1.3, h, deep, .06)
        if j < 5:
            if occupied(j, 3, 7):
                w.panel(c-.85, z, 1.7, h, room[j % 3], .06)
                w.panel(c+.85, z, 1.7, h, pane, .06)
            else:
                w.panel(c, z, 3.4, h, pane, .06)
    # The slanting ends of the upper strips follow the gable.
    for j in (6, 7, 8):
        z, h = level(j)
        start = 2.25 if j == 8 else 4.35
        a, b = reach(z)-.75, reach(z+h)-.75
        ribbon(w, z, h, c+start, c+a, j, 8, b2=c+b)
        ribbon(w, z, h, c-a, c-start, j, 9, a2=c-b)
    # Segmental loggia below the bowed sixth-storey balcony.
    z, h = level(5)
    n = 10 if m.detail else 6
    arc = [w.pt(c-3.8+7.6*i/n, z+1.15+.95*sin(pi*i/n), .07) for i in range(n+1)]
    face(m, [w.pt(c-3.8, z, .07), w.pt(c+3.8, z, .07)]+arc[::-1], deep, (0, 1, 0))
    for s in (-1, 1):
        w.box(c+s*1.95, z, .48, .3, 1.8, pale, .2)
    bow = [w.xy(c-4.1+8.2*i/n, .06+.95*sin(pi*i/n)) for i in range(n+1)]
    deck = EAVE+.06
    m.prism(bow[::-1] if _area(bow) < 0 else bow, deck, deck+.4, pale, bottom=True)
    if m.detail:
        m.rail([(*p, deck+1.25) for p in bow], .05, plinth, 4)
        for p in bow[1:-1]:
            m.beam((*p, deck+.4), (*p, deck+1.25), .035, plinth, 3)
    # Tall window, small flanking openings and the round window at the crown.
    w.panel(c, deck+.55, 2.7, 4.7, pane, .06)
    for s in (-1, 1):
        w.panel(c+s*2.95, level(6)[0], 1.2, 1.9, deep, .06)
    roundel(w, c, 36.75, 1.42, deep, pale, .09, .3, 20 if m.detail else 10)
    if m.detail:
        for x in (-.45, .45):
            w.panel(c+x, deck+.55, .08, 4.7, plinth, .1)
        for k in (1, 2, 3):
            w.panel(c, deck+.55+k*1.17, 2.7, .08, plinth, .11)
        # Thin joints distinguish the corner bays and vertical piers.
        for s in (-1, 1):
            w.panel(c+s*10.12, BASE, .13, EAVE-BASE, plinth, .05)
            for x in (2.05, 3.85):
                w.panel(c+s*x, BASE+.3, .28, 5*FLOOR-.3, pale, .1)
        for j in range(1, 9):
            z = BASE+j*FLOOR
            r = HALF if j <= 6 else reach(z)-.35
            for a, b in ((-r, -4.35), (4.35, r)):
                w.panel(c+(a+b)/2, z-.04, b-a, .1, shade, .05)


def _area(ring):
    return sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(ring, ring[1:]+ring[:1]))


def base(m):
    w = m.wall((EAST, FRONT), (WEST, FRONT))
    c = HALF
    # Broad glazed openings occupy the space between flared granite piers.
    w.panel(c, .5, 3.9, 5.7, deep, .06)
    for s in (-1, 1):
        w.panel(c+s*7.9, .5, 7.8, 5.7, pane if s < 0 else deep, .06)
    # The lobby is on the west side of the front.
    x = c+7.9
    w.panel(x-1.9, .2, 3.2, 3.05, warm("c79a68"), .1)
    w.box(x, 3.25, 7.8, .5, .22, steel, .25)
    w.panel(x+1.9, .2, 3.2, 3.05, glass("9bcac7"), .1)
    m.light(*w.xy(x-1.9, 1.4), 2.7, 4.2, "ffc98d")
    for u in (-12.95, -2.95, 2.95, 12.95):
        s = c+u
        w.box(s, .55, 1.9, .5, 5.95, stone, .16)
        w.box(s, -2.5, 2.7, .8, 3.05, plinth, .2)
        a = [w.pt(s-1.3, .55, .55), w.pt(s+1.3, .55, .55),
             w.pt(s+.95, 1.75, .42), w.pt(s-.95, 1.75, .42)]
        m.quad(*a, pale)
        for i, k in ((0, 3), (2, 1)):
            q = [a[i], a[k], w.pt(s+(-.95 if i == 0 else .95), 1.75, .0),
                 w.pt(s+(-1.3 if i == 0 else 1.3), .55, .0)]
            side = -1 if i == 0 else 1
            face(m, q, stone, (side*w.cs, side*w.sn, 0))
        w.panel(s, 1.9, .2, 3.8, plinth, .43)
    # Third-floor medallions alternate with nearly square windows.
    for u in (-12.95, -8.85, -2.95, 2.95, 8.85, 12.95):
        roundel(w, c+u, 8.35, .8, ashlar("b49b7c"), plinth, .07, .13, 16 if m.detail else 8)
    for i, u in enumerate((-10.95, -6.65, -5.1, -.75, .75, 5.1, 6.65, 10.95)):
        w.panel(c+u, 7.55, 1.15, 1.6, room[1] if i in (2, 6) else deep, .06)
    w.box(c, 6.5, 2*c, .3, .28, pale, .15)
    w.box(c, BASE-.72, 2*c+.3, .5, .32, pale, .15)
    w.box(c, BASE-.4, 2*c+.5, .7, .42, pale, .2)
    if m.detail:
        for u in (-7.9, 0, 7.9):
            half = 1.95 if u == 0 else 3.9
            for k in range(-2 if u else -1, 3 if u else 2):
                w.panel(c+u+k*half*.4, .5 if u <= 0 else 3.5, .09,
                        5.7 if u <= 0 else 2.7, plinth, .13)
            if u <= 0:
                w.panel(c+u, 3.3, 2*half, .16, plinth, .14)
        for u in (-5.87, 5.87):
            for z in (7.2, 9.45):
                for d in (-1.7, 1.7):
                    roundel(w, c+u+d, z, .15, plinth, plinth, .07, .04, 6)


def terrace(m):
    """Open-air court behind the third-floor street screen."""
    a, b, y0, y1 = -21.45, WEST, 10.98, 23.5
    # Sides and deck below the open level.
    m.prism([(a, y0), (b, y0), (b, y1), (a, y1)], -2.5, 7.0, stone, pavers("aaa79f"))
    w = m.wall((b, y1), (a, y1))
    n = w.length
    w.panel(n/2, .25, n-1.1, 2.75, deep, .06)
    w.panel(n/2, 3.75, n-1.1, 2.3, pane, .06)
    w.box(n/2, -2.5, n, .24, 3.0, plinth, .1)
    if m.detail:
        for i in range(1, 6):
            w.panel(i*n/6, .5, .16 if i % 2 else .4, 5.55, shade, .1)
    for i in range(5):
        x = .4+(n-.8)*i/4
        w.box(x, 7.0, .8, .5, 2.55, stone, -.25)
    w.box(n/2, 9.55, n, .5, .85, stone, -.25, top=pale)
    w.box(n/2, 6.62, n, .3, .24, pale, .15)
    w.box(n/2, BASE-.4, n, .35, .42, pale, .17)
    if m.detail:
        for i in range(4):
            x = .4+(n-.8)*(i+.5)/4
            w.box(x, 7.95, 2.1, .06, .07, steel, -.12)
    # Timber pergola, open to the sky, with simple seating.
    wood = "b98b56"
    for y in (18.7, 22.4):
        m.box(-15.5, y, 9.35, 10.2, .22, .32, wood)
        for x in (-20.2, -15.5, -10.8):
            m.box(x, y, 7.0, .2, .2, 2.35, "443f3c", bottom=False)
    for i in range(11 if m.detail else 5):
        x = -20.3+i*9.6/(10 if m.detail else 4)
        m.box(x, 20.55, 9.67, .14, 4.7, .18, wood)
    if m.detail:
        m.box(-17.8, 14.1, 7.0, 4.2, 1.0, .5, "777a80", bottom=False)
        m.box(-17.8, 13.65, 7.5, 4.2, .24, .45, "8a8d93", bottom=False)
        m.box(-13.2, 14.6, 7.0, 1.4, 1.4, .45, "514d4b", bottom=False)
        m.box(-15.5, 20.6, 7.6, 4.0, .9, .13, wood)
        for x in (-17, -14):
            m.box(x, 20.6, 7.0, .2, .7, .6, "443f3c", bottom=False)
        for y in (12.0, 16.8):
            m.box(-20.7, y, 7.0, .8, 2.2, .75, "6e8f56", bottom=False)
    m.light(-15.5, 19, 9.2, 5.5, "ffc98d")


def walls(m):
    """Ribbon glazing around the inner corner and the plainer alley sides."""
    side = m.wall((WEST, FRONT), (WEST, 10.98))
    court = m.wall((WEST, 10.98), (-21.46, 10.98))
    for j in range(9):
        z, h = level(j)
        def depth(h):
            return FRONT-SHOULDER_LINE-DEEP*(ROOF-h)/RISE+.7
        if j < 6:
            ribbon(side, z, h, .55, side.length-.06, j, 11)
        else:
            ribbon(side, z, h, depth(z), side.length-.06, j, 11, a2=depth(z+h))
        ribbon(court, z, h, .06, court.length-.5, j, 12)
    for w, z in ((side, 7.35), (court, 7.35)):
        w.panel(w.length/2, z, w.length-1.4, 2.2, pane, .06)
    alley = [m.wall((-21.46, 8.1), (-21.46, -3.92)),
             m.wall((-22.15, -3.92), (-22.15, -20.7)),
             m.wall((-22.15, -20.7), (19.13, -20.7))]
    for i, w in enumerate(alley):
        for j in range(-2, 9):
            z, h = level(j)
            if i == 2:
                for a, b in ((.9, 13.4), (14.4, 26.9), (27.9, 40.4)):
                    ribbon(w, z, h, a, b, j+3, 20+int(a))
            else:
                ribbon(w, z, h, .8, w.length-.8, j+3, 15+i)
        w.box(w.length/2, BASE-.2, w.length, .16, .3, pale, .08)
    back = alley[2]
    for x in (6.5, 11.2, 30):
        back.panel(x, -.05, 3.6, 3.2, metal("667078"), .08)
    if m.detail:
        for w in (side, court):
            for j in range(1, 9):
                start = 0 if w is court or j <= 6 else depth(BASE+j*FLOOR)-.4
                w.panel((start+w.length)/2, BASE+j*FLOOR-.04, w.length-start, .1, shade, .05)
        party = m.wall((EAST, -20.7), (EAST, 17))
        for k in range(3):
            party.panel(party.length/2, 34.4+k*1.7, party.length, .08, shade, .04)


def roof(m):
    y0 = SHOULDER_LINE
    plan = [(-22.15, -20.7), (EAST, -20.7), (EAST, y0), (WEST, y0), (WEST, 10.98),
            (-21.46, 10.98), (-21.46, -3.92), (-22.15, -3.92)]
    m.prism(plan, -2.5, ROOF, stone, white)
    # Low coping along the exposed flat edge. It stops at the penthouse.
    n = 5 if m.detail else 4
    m.rail([(*p, ROOF) for p in ((-21.46, 4.4), (-21.46, -3.92), (-22.15, -3.92),
            (-22.15, -20.7), (EAST, -20.7), (EAST, y0))], .24, pale, n)
    # Penthouse, with an open plant well in its southeast quarter.
    house = [(-20.8, 4.5), (-16, 4.5), (-16, -14.2), (2.8, -14.2), (2.8, 10.88), (-20.8, 10.88)]
    well = [(-9.1, -13.7), (2.3, -13.7), (2.3, -7.8), (-9.1, -7.8)]
    top = TOP-.45
    m.prism(house, ROOF, top, stone, cap=False)
    m.cap(house, top, white, [well[::-1]])
    m.sides(well[::-1], ROOF+.7, well[::-1], top, shade)
    m.cap(well, ROOF+.7, "646b6e")
    m.box(-4.1, -10.8, ROOF+.7, 7.6, 3.7, 3.5, metal("85949a"), top="4f5a60", bottom=False)
    for x in (-6.1, -2.1):
        m.column(x, -10.8, ROOF+4.2, 1.25, .3, steel, 14 if m.detail else 8, cap="39434a")
    m.box(1.1, -10.7, ROOF+.7, 1.4, 4.2, 2.4, metal("9ba5a7"), bottom=False)
    for x, y in ((-17.3, 7.9), (-6.6, 2.7), (-12.7, -10.4)):
        m.box(x, y, top, 1.6, 1.8, .45, metal("c5cccd"), bottom=False)
    if m.detail:
        m.edge(house, top, .12, pale, 4)
        # Paver path traces two sides of the roof before cutting diagonally.
        for a, b in (((-4.8, 12.3), (11.3, 12.3)), ((11.3, 12.3), (4.7, -2.8)),
                     ((4.7, -2.8), (4.7, -15.2)), ((4.7, -15.2), (-17.4, -15.2)),
                     ((-17.4, -15.2), (-17.4, .4))):
            w = m.wall(a, b)
            count = max(2, round(w.length/2.7))
            for i in range(count):
                s = (i+.5)*w.length/count
                size = w.length/count-.18
                m.cap(rectangle(*w.xy(s), size, .72, float(w.angle)), ROOF+.05, "a5a7a3")
        for y in (5.9, 3.6, -2.5, -5.2):
            m.box(3.35, y, ROOF, .8, 1.3, .9, metal("aeb8ba"), bottom=False)
        for x, y in ((-10.5, -3.6), (-3.7, 6.2), (-15, 1.5)):
            m.box(x, y, top, .9, .8, .25, metal("89969a"), bottom=False)
        for x, y in ((12.2, 1.2), (11.9, -11.8), (8.6, 9.9)):
            m.column(x, y, ROOF, .18, .6, steel, 6)


def build(m):
    roof(m)
    gable(m)
    street_front(m)
    base(m)
    terrace(m)
    walls(m)
