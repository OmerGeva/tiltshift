"""Seattle Municipal Tower, 700 Fifth Avenue. Fifth Avenue lies on the -Y side."""
from math import hypot
from art import (ashlar, brass, clear_glass, edges, glass, metal, rectangle,
                 standing_seam, warm, window)

PLACE = dict(name="Seattle Municipal Tower", at=[-122.32966497, 47.6051557], angle=-58.16,
             group="attraction", view=[4, -2, 104, 16.75, 58, 4],
             replace=[[(-20.4, -5.5), (-20.4, -20.8), (-7, -34.5), (-4.6, -45.6), (43.6, -45.6),
                       (53.4, -37), (53.7, -5.5)],
                      [(-20.4, -5.4), (53.7, -5.4), (53.7, 33.3), (-20.4, 33.3)]],
             lot=dict(ground=[-21.5, -46.6, 54.7, 34.4], surface="plaza"))

GRANITE = ashlar("caa899")
PIER = ashlar("b08c7f")
POLISHED = ashlar("85736d")
LEDGE = ashlar("d9cdc2")
PAVING = ashlar("b7a99d")
CONCRETE = ashlar("a39c94")
PANE = glass("35424a")
MULLION = metal("5c5653")
SHELL = glass("3b5b5f")
PALE = glass("7f9f9c")
SKY = glass("6690a3")
RIB = metal("35494a")
GUTTER = metal("c3c8c4")
RAIL = metal("78a9ad")
ROOF = standing_seam("c9ced0")
DARK = metal("34373a")
STEEL = metal("9ba2a3")
ROOMS = (warm("e3bd85"), window("d9cba6"), warm("c9a878"))

W = 19.4                      # half width of the shaft
FLOOR, FIRST = 3.6, 23.1      # the terraces fix this rhythm
EAVE, SOFFIT = 188.3, 17.5
CUTS = [-33.2, -31.3, -28.2, -25, -22]
PROFILE = [(0, 212.3), (3.9, 212.2), (7.1, 209.6), (20.5, 186.4)]


def crown(x):
    x = abs(x)
    for (a, p), (b, q) in zip(PROFILE, PROFILE[1:]):
        if x <= b:
            return p+(q-p)*(x-a)/(b-a)
    return PROFILE[-1][1]


def reach(z):
    """Half width under the glass at a given height."""
    for (a, p), (b, q) in zip(PROFILE, PROFILE[1:]):
        if q <= z <= p:
            return a+(b-a)*(z-p)/(q-p)
    return W if z < EAVE else 0


def shaft(step, detail):
    """Octagon with a folded Fifth Avenue end, cut back by each terrace.

    The overview joins the folds into one bay. None gives the plain octagon.
    """
    y = CUTS[step]
    half = W-1.016*(-20.6-y)
    front = [(-half, y), (half, y)]
    if detail:
        n = (3, 3, 4, 5, 5)[step]
        pitch = 2*half/n
        front = []
        for i in range(n):
            s = -half+i*pitch
            front += [(s, y), (s+pitch*.27, y-1.1), (s+pitch*.73, y-1.1)]
        front.append((half, y))
    elif detail is False:
        front = [(-half, y), (-half+.8, y-1.1), (half-.8, y-1.1), (half, y)]
    return front+[(W, -20.6), (W, 20.6), (7, 31.3), (5.9, 33.1), (-5.9, 33.1), (-7, 31.3), (-W, 20.6), (-W, -20.6)]


def pushed(a, b, out):
    k = hypot(b[0]-a[0], b[1]-a[1])
    dx, dy = (b[1]-a[1])/k*out, (a[0]-b[0])/k*out
    return (a[0]+dx, a[1]+dy), (b[0]+dx, b[1]+dy)


def clipped(a, b, limit):
    """Part of a wall segment with |x| below the limit."""
    lo, hi = 0., 1.
    d = b[0]-a[0]
    if abs(d) < 1e-6:
        return (a, b) if abs(a[0]) <= limit else None
    u, v = sorted(((-limit-a[0])/d, (limit-a[0])/d))
    lo, hi = max(lo, u), min(hi, v)
    if hi-lo < .02:
        return None
    at = lambda t: (a[0]+d*t, a[1]+(b[1]-a[1])*t)
    return at(lo), at(hi)


def step_of(k):
    return min(4, max(0, k-41))


def shell_walls(m):
    for i, z0 in enumerate([SOFFIT]+[FIRST+FLOOR*k for k in range(41, 45)]):
        z1 = FIRST+FLOOR*(41+i) if i < 4 else EAVE
        ring = shaft(i, m.detail)
        m.prism(ring, z0, z1, PANE, cap=LEDGE if i < 4 else False, bottom=i == 0)
    knots = [-7.1, -3.9, 0, 3.9, 7.1]
    for a, b in edges(shaft(4, m.detail)):
        if a[0] == b[0]:
            continue
        cuts = [0, 1]+[(k-a[0])/(b[0]-a[0]) for k in knots]
        cuts = sorted(t for t in cuts if 0 <= t <= 1)
        for t, u in zip(cuts, cuts[1:]):
            if u-t < 1e-5:
                continue
            p, q = [(a[0]+(b[0]-a[0])*s, a[1]+(b[1]-a[1])*s) for s in (t, u)]
            m.quad((*p, EAVE), (*q, EAVE), (*q, max(EAVE, crown(q[0])-.2)), (*p, max(EAVE, crown(p[0])-.2)), PANE)


def spandrels(m):
    for k in range(52):
        z0, z1 = FIRST+FLOOR*k-.9, FIRST+FLOOR*k+.7
        limit = 99 if z1 < EAVE else reach(z1)-.25
        for a, b in edges(shaft(step_of(k), m.detail)):
            if z1 < 34 and a[1] > -5 and b[1] > -5:
                continue
            if limit < 99 and a[0] == b[0]:
                continue
            part = clipped(a, b, limit) if limit < 99 else (a, b)
            if not part:
                continue
            c, d = part
            e, f = pushed(c, d, .24)
            m.quad((*e, z0), (*f, z0), (*f, z1), (*e, z1), GRANITE)
            if m.detail:
                m.quad((*e, z1), (*f, z1), (*d, z1), (*c, z1), LEDGE)
                m.quad((*c, z0), (*d, z0), (*f, z0), (*e, z0), PIER)
    for a, b in edges(shaft(0, m.detail)):
        e, f = pushed(a, b, .3)
        m.quad((*e, SOFFIT-.5), (*f, SOFFIT-.5), (*f, SOFFIT+.6), (*e, SOFFIT+.6), PIER)


def faces():
    """Long walls, diagonals and both ends, with their window counts."""
    r = shaft(0, None)
    yield 0, r[1], r[2], 8, None
    yield 1, r[2], r[3], 28, None
    yield 2, r[3], r[4], 10, None
    yield 3, r[7], r[8], 10, None
    yield 4, r[8], r[9], 28, None
    yield 5, r[9], r[0], 8, None


def rooms(m):
    """The same occupied offices appear at both scales."""
    for j, a, b, n, _ in faces():
        wall = m.wall(a, b)
        w = wall.length/n
        for k in range(50):
            z = FIRST+FLOOR*k+.78
            if z < 40 and j in (1, 2, 3, 4):
                continue
            top = z+1.75
            for i in range(n):
                x, y = wall.xy((i+.5)*w)
                if y < CUTS[step_of(k+1)]+.8 or (top > EAVE and (j in (1, 4) or abs(x)+w/2 > reach(top)-.3)):
                    continue
                seed = (i//2*37+k*53+j*71+(i//2)*k*7+k*k*3) % 97
                if seed < 8 or (seed < 13 and i % 2):
                    wall.panel((i+.5)*w, z, w*.84, 1.72, ROOMS[(seed+k) % 3], .06)
    for k in range(51):
        z = FIRST+FLOOR*k+.78
        step = step_of(k+1)
        half = W-1.016*(-20.6-CUTS[step])
        n = (3, 3, 4, 5, 5)[step]
        pitch = 2*half/n
        for i in range(n):
            x = -half+(i+.5)*pitch
            if (i*29+k*31+i*k*11) % 23 < 3 and abs(x)+1 < reach(z+2)-.4:
                m.wall((x-1, CUTS[step]-1.1), (x+1, CUTS[step]-1.1)).panel(1, z, 1.7, 1.72, ROOMS[(i+k) % 3], .06)


def piers(m):
    for j, a, b, n, _ in faces():
        wall = m.wall(a, b)
        long = j in (1, 4)
        bays = 7 if long else 2
        base = 34 if j in (1, 2, 3, 4) else SOFFIT
        for i in range(bays+1):
            s = wall.length*i/bays
            if long and i in (0, bays):
                continue
            x, y = wall.xy(s)
            top = EAVE-.8 if long else crown(x)-.6
            if j in (0, 5):
                top = next((FIRST+FLOOR*(41+q)+.7 for q in range(4) if y < CUTS[q+1]-.05), top)
            low = SOFFIT if long and y < -5 else base
            wall.box(s, low, .75, .7, top-low, PIER, .12)
        if m.detail:
            for i in range(1, n):
                x, y = wall.xy(wall.length*i/n)
                top = EAVE if long else crown(x)-.5
                if j in (0, 5):
                    top = next((FIRST+FLOOR*(41+q) for q in range(4) if y < CUTS[q+1]), top)
                wall.panel(wall.length*i/n, SOFFIT if y < -5 else 34, .13, top-(SOFFIT if y < -5 else 34), MULLION, .1)
    # Round stone shafts frame both long walls.
    for x in (-W, W):
        for y in (-19.2, 19.2):
            base = 8 if y < 0 else 34
            sides = 10 if m.detail else 6
            m.column(x, y, base, 1.05, EAVE-.8-base, GRANITE, sides, cap=False)
            if m.detail:
                for k in range(2, 46, 3):
                    z = FIRST+FLOOR*k-.9
                    if z > base:
                        m.column(x, y, z, 1.1, 1.6, POLISHED, sides, cap=False)
    # Sixth Avenue spine and its mechanical break.
    back = m.wall((5.9, 33.1), (-5.9, 33.1))
    back.box(5.9, 34, 4.4, 1.1, 170.5, PIER, .15)
    back.box(5.9, 121.6, 12.4, 1.5, 9.4, GRANITE, .1)
    for s in (2.2, 9.6):
        back.panel(s, 122.4, 2.6, 3.2, DARK, .89)
    back.panel(5.9, 126.7, 1.4, 2.8, DARK, .89)


def back_edge(x, off=.6):
    return min(33.8, 20.6+off+(W-abs(x))*.863+.25)


def roof(m):
    y0 = -23.2
    for side in (-1, 1):
        def strip(xa, xb, tint, lift=0., ya=None):
            p = [(xa, y0 if ya is None else ya), (xb, y0 if ya is None else ya), (xb, back_edge(xb)), (xa, back_edge(xa))]
            q = [(side*x, y, crown(x)+lift) for x, y in p]
            m.quad(*(q if side > 0 else q[::-1]), tint)
        strip(0, 3.9, SHELL)
        strip(3.9, 7.1, SKY)
        strip(7.1, 20.1, SHELL)
        # Pale sun panels alternate with the clear rows of the sloping offices.
        for i in range(6):
            x = 8.05+i*2.05
            strip(x, x+.95, PALE, .07)
        for i in range(13):
            for r in range(6):
                if (i*17+r*29+i*r*5+(side > 0)*13) % 31 < 3:
                    x, y = 9.02+r*2.05, y0+1.2+i*4.1
                    if y+1.8 < back_edge(x+.95)-.4:
                        q = [(side*u, v, crown(u)+.09) for u, v in ((x, y), (x+.95, y), (x+.95, y+1.8), (x, y+1.8))]
                        m.quad(*(q if side > 0 else q[::-1]), ROOMS[(i+r) % 3])
        if m.detail:
            for i in range(15):
                y = y0+.2+i*4.03
                for xa, xb in ((0, 3.9), (3.9, 7.1), (7.1, 20.1)):
                    if xa == 0 and -11.5 < y < 13:
                        continue
                    while xb > xa and y+.3 > back_edge(xb):
                        xb -= .25
                    if xb-xa < .5:
                        continue
                    q = [(side*u, v, crown(u)+.14) for u, v in ((xa, y), (xb, y), (xb, y+.28), (xa, y+.28))]
                    m.quad(*(q if side > 0 else q[::-1]), RIB)
            for x in (3.9, 7.1, 11.2, 15.3):
                m.wire((side*x, y0, crown(x)+.16), (side*x, back_edge(x), crown(x)+.16), .1, RIB)
        # Pale gutters cantilever over the long walls.
        m.box(side*20.05, -1, 187.5, 1.5, 43.6, .9, GUTTER)
    rim = [(x, crown(x)) for x in (-20.1, -7.1, -3.9, 3.9, 7.1, 20.1)]
    for (a, za), (b, zb) in zip(rim, rim[1:]):
        m.beam((a, y0, za-.25), (b, y0, zb-.25), .42, RIB, 4)
        m.beam((a, back_edge(a), za-.25), (b, back_edge(b), zb-.25), .42, RIB, 4)
    # Open machinery well with its window cleaning rig.
    m.box(0, 1, 211.8, 6.4, 24, .75, DARK, bottom=False)
    for x in (-3.1, 3.1):
        m.box(x, 1, 211.9, .4, 24, 3, STEEL, bottom=False)
    for y in (-11, 13):
        m.box(0, y, 211.9, 6.2, .4, 2.2, STEEL, bottom=False)
    m.box(0, -5.5, 212.5, 3.6, 4.6, 2.4, STEEL, bottom=False)
    m.box(-.6, 4.5, 214.1, 1.1, 14, .9, GUTTER)
    m.box(-.2, 10.6, 212.5, 4, 1.8, 2.6, GUTTER, bottom=False)
    if m.detail:
        m.box(1.4, 1.4, 212.5, 1.6, 3.5, 1.3, CONCRETE, bottom=False)
        for y in (-2, 2, 6):
            m.box(0, y, 214.3, 6, .22, .22, STEEL)
    m.beam((0, -20.8, 212.2), (0, -20.8, 219.3), .16, GUTTER, 4)
    m.beam((0, -18.5, 212.2), (2.4, -18.2, 227.5), .15, GUTTER, 4)
    if m.detail:
        m.box(0, -20.8, 217.6, 1.1, .09, .09, GUTTER)
        for x in (-4.8, 4.8):
            for y in (-6, 8):
                m.wire((x, y, crown(x)), (x, y, crown(x)+2.8), .05, STEEL)


def terraces(m):
    if not m.detail:
        return
    for i in range(4):
        z = FIRST+FLOOR*(41+i)+.7
        ring = shaft(i, True)
        count = 3*(3, 3, 4, 5)[i]
        points = ring[:count+1]
        for h in (.35, .7):
            for a, b in zip(points, points[1:]):
                m.wire((*a, z+h), (*b, z+h), .045, RAIL)


def garage(m):
    low, high = (16.8, 13.8, 73.6, 38.8), 34
    m.box(low[0], low[1], 0, low[2], low[3], high, GRANITE, top=CONCRETE, bottom=False)
    m.box(36.4, 13.8, high, 33.6, 38.4, 5, GRANITE, top=CONCRETE, bottom=False)
    ring = rectangle(*low)
    for j, wall in enumerate(m.walls(ring)):
        # Fifth Avenue side opens above the plaza, only beyond the tower.
        begin, n = (40.5, 5) if j == 0 else (0, 6 if j in (1, 3) else 11)
        width = (wall.length-begin)/n
        for k in range(10):
            z = 1.6+k*3.2
            if j == 0 and z < 8.5:
                continue
            if m.detail:
                for i in range(n):
                    if k == 0 and i % 3 == 1:
                        continue
                    wall.panel(begin+(i+.5)*width, z, width-1.1, 1.75, DARK, .07)
                    if (i*13+k*7+j*5) % 9 < 2:
                        wall.panel(begin+(i+.5)*width, z+1.35, width*.3, .2, warm("e0c79d"), .1)
            else:
                wall.panel(begin+(wall.length-begin)/2, z, wall.length-begin-1.1, 1.75, DARK, .07)
        if m.detail:
            for i in range(n+1):
                s = min(wall.length-.4, max(.4, begin+i*width))
                wall.box(s, 0, .8, .5, 34.3, PIER, .1)
            if j:
                for i in range(1, n, 3):
                    # Street doors under shallow canopies.
                    s = (i+.5)*width
                    wall.panel(s, .1, width-1.6, 3.7, POLISHED, .09)
                    wall.panel(s, .1, width-2.6, 3, PANE, .13)
                    wall.panel(s, 2.5, width-2.8, .5, warm("efcd96"), .16)
                    wall.box(s, 3.7, width-1.2, 1, .25, DARK, .4)
    if m.detail:
        for wall in m.walls(rectangle(36.4, 13.8, 33.6, 38.4)):
            wall.panel(wall.length/2, 35.2, wall.length-1.6, 1.5, DARK, .06)
    # Screened cooling plant above Cherry Street.
    m.box(47, 21, 39, 12.6, 20.4, 4, CONCRETE, top=DARK, bottom=False)
    for wall in m.walls(rectangle(47, 21, 12.6, 20.4)):
        wall.box(wall.length/2, 43, wall.length, .5, 4, LEDGE, -.25)
    m.box(45, 21.4, 43, 3.2, 14, 3.2, GUTTER, bottom=False)
    for i in range(4):
        y = 13.8+i*4.7
        m.box(49.9, y+.1, 43, 4.3, 4.3, 2.2, STEEL, bottom=False)
        if m.detail:
            m.column(49.9, y+.1, 45.2, 1.85, .6, GUTTER, 12, cap=DARK)
            m.box(49.9, y+.1, 45.81, 3.3, .3, .06, STEEL, .5)
    m.box(36, 21, 39, 3.2, 15, 1, CONCRETE, bottom=False)
    for y in (16.5, 23.5):
        m.box(36, y, 40, 3.6, 4.4, 4.6, STEEL, bottom=False)
        if m.detail:
            m.column(36, y, 44.6, 1.5, .5, GUTTER, 10, cap=DARK)
    if m.detail:
        for i in range(3):
            m.column(41.5, .5+i*3.2, 39, .5, 1.1, GUTTER, 8)
        for i in range(5):
            m.box(27, 13+i*3.4, 39.4, 11, .3, .5, STEEL)
    m.light(54.6, 6, 3, 10, "ffd09a")
    m.light(20, 34, 3, 10, "ffd09a")


def pyramid(m, x, y, z, half, h, turn=.7854):
    ring = rectangle(x, y, half*2, half*2, turn)
    m.sides(ring, z, [(x, y)]*4, z+h, SKY)
    if m.detail:
        for a in ring:
            m.wire((*a, z+.05), (x, y, z+h+.05), .08, RIB)


def plaza(m):
    deck = [(-4.5, -43.4), (37.5, -43.4), (37.5, -5.6), (-19.6, -5.6), (-19.6, -22), (-13.3, -32.5)]
    m.prism(deck, 0, 8, GRANITE, cap=PAVING)
    court = [(37.5, -43.4), (46, -43.4), (52.8, -37), (52.8, -5.6), (37.5, -5.6)]
    m.prism(court, 0, 4, GRANITE, cap=PAVING)
    for i in range(8 if m.detail else 3):
        n = 8 if m.detail else 3
        m.box(38+i*4.8/n, -17, 4, 4.8/n, 11, 4-i*4/n-.2, LEDGE, bottom=False)
    # Fifth Avenue shopfronts below the terrace.
    front = m.wall((-4.5, -43.4), (46, -43.4))
    for i in range(8):
        s = 3.4+i*6.2
        if i < 7 or m.detail:
            front.panel(s, .3, 4.9, 3.2 if i == 7 else 4.3, PANE, .06)
        if i % 3 != 1:
            front.panel(s-(.9 if i % 2 else -.9), .5, 1.7, 2.7, ROOMS[i % 3], .1)
        if m.detail:
            front.box(s-3.1, 0, .8, .5, 7.8 if i < 7 else 4, PIER, .15)
            for t in (-1.6, 0, 1.6):
                front.box(s+t, .3, .09, .1, 3.1, MULLION, .13)
            if i < 7:
                front.box(s, 4.8, 5.2, 1, .2, DARK, .45)
    # Triangular roof. Its open canopy sits above the avenue wall.
    tri = [(12.4, -45.5), (43.6, -45.5), (27.9, -30.6)]
    m.prism([(14.6, -44.6), (41.4, -44.6), (27.9, -31.8)], 8, 15.4, PANE, cap=False)
    m.prism(tri, 15.4, 16.6, ROOF, bottom=True)
    m.prism([(22, -43.4), (34, -43.4), (28, -34.4)], 16.6, 18, ROOF, roof=[(26.8, -40), (29.2, -40), (28, -38.2)])
    if m.detail:
        for a, b in edges([(14.6, -44.6), (41.4, -44.6), (27.9, -31.8)]):
            w = m.wall(a, b)
            for i in range(1, 9):
                w.box(w.length*i/9, 8, .16, .16, 7.4, MULLION, .06)
            for i in (2, 5):
                w.panel(w.length*(i+.5)/9, 8.4, 1.4, 2.8, ROOMS[i % 3], .05)
    # Corner pavilion and small glass pyramids.
    oct_ = [(44.5+x, -34.8+y) for x, y in ((-3.4, -8.2), (3.2, -8.2), (7.9, -3.4), (7.9, 3.4), (3.4, 8.2), (-3.4, 8.2), (-7.4, 3.4), (-7.4, -3.4))]
    m.prism(oct_, 4, 11, PANE, cap=False)
    m.prism(oct_, 11, 14, ROOF, roof=[(44.5+(x-44.5)*.06, -34.8+(y+34.8)*.06) for x, y in oct_])
    if m.detail:
        for a, b in edges(oct_):
            w = m.wall(a, b)
            w.box(.2, 4, .5, .5, 7, PIER)
            w.box(w.length/2, 10.4, w.length, .4, .7, GRANITE, .1)
    pyramid(m, 13.2, -35.2, 8, 3.7, 5.8)
    pyramid(m, 32, -22.5, 8, 2.6, 4)
    # Stepped conservatory against the garage.
    a = [(21, -11.5), (37, -11.5), (37, -5.7), (21, -5.7)]
    m.quad((*a[0], 12.5), (*a[1], 12.5), (*a[2], 21), (*a[3], 21), SKY)
    m.quad((*a[0], 8), (*a[1], 8), (*a[1], 12.5), (*a[0], 12.5), PANE)
    for x, flip in ((21, 1), (37, 0)):
        p = [(x, -11.5, 8), (x, -5.7, 8), (x, -5.7, 21), (x, -11.5, 12.5)]
        m.quad(*(p[::-1] if flip else p), PANE)
    if m.detail:
        for i in range(9):
            m.wire((21+i*2, -11.5, 12.6), (21+i*2, -5.7, 21.1), .09, GUTTER)
        for t in (.25, .5, .75):
            m.wire((21, -11.5+5.8*t, 12.6+8.5*t), (37, -11.5+5.8*t, 12.6+8.5*t), .07, GUTTER)
    # Tall lobby and columns carry the overhanging octagon.
    lobby = [(-10, -27.5), (10, -27.5), (16, -20), (16, -5.7), (-16, -5.7), (-16, -20)]
    m.prism(lobby, 8, SOFFIT, PANE, cap=False)
    for j, w in enumerate(m.walls(lobby)):
        if j == 3:
            continue
        n = max(3, round(w.length/3))
        for i in range(n):
            if (i*5+j*3) % 4 == 0:
                w.panel((i+.5)*w.length/n, 8.5, w.length/n-.5, 3.5, ROOMS[(i+j) % 3], .06)
            if m.detail:
                w.box(i*w.length/n, 8, .2, .2, SOFFIT-8, MULLION, .08)
    for x, y in ((-6, -32), (6, -32), (-13.4, -25.3), (13.4, -25.3), (-18.4, -12), (18.4, -12)):
        m.column(x, y, 8, .95, SOFFIT-8, GRANITE, 10 if m.detail else 6, cap=False)
    if m.detail:
        for a, b in ((deck[5], deck[0]), (deck[4], deck[5])):
            m.wire((*a, 9), (*b, 9), .05, RAIL)
            m.wire((*a, 8.5), (*b, 8.5), .04, RAIL)
        for x, y in ((25, -27), (30, -14.5), (21, -18), (45, -23)):
            z = 4 if x > 37 else 8
            m.box(x, y, z, 2.6, 2.6, .55, PIER, bottom=False)
            m.tree(x, y, z+.5, 5.5)
    m.light(0, -30, 10, 13, "ffcf96")
    m.light(20, -46, 3, 12, "ffcf96")
    m.light(28, -20, 10, 10, "ffd7a6")


def build(m):
    shell_walls(m)
    spandrels(m)
    rooms(m)
    piers(m)
    roof(m)
    terraces(m)
    garage(m)
    plaza(m)
