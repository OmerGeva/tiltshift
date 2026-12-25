"""Grand Central Hotel, the Squire-Latimer Building of 1890, Pioneer Square.

First Avenue South is on the negative Y side and South Main Street on the
positive X side. The rear wall looks on to Occidental Square. The north end
is a party wall. Outline, roof and equipment follow the 2021 federal lidar.
"""
from math import cos, pi, sin

from art import ashlar, brick, glass, leaf, metal, rectangle, warm

HX, HY = 22.87, 17.0

PLACE = dict(
    name="Grand Central Hotel",
    at=[-122.33378723, 47.60033869],
    angle=-90,
    group="attraction",
    view=[2, -2, 8.5, 18.95, 60, 48],
    detail=70,
    replace=[[-HX, -HY, HX, HY]],
    lot=dict(ground=[-22.95, -18, 23.9, 18], surface="plaza"),
)

BRICK = brick("a9664f")
PIER = brick("9f5d48")
REAR = brick("a0705f")
STONE = ashlar("a1967a")
BASE = ashlar("807d69")
DEEP = ashlar("6c6a59")
FRAME = "5f5c4c"
IRON = metal("2d3532")
ROOF = "b7b4aa"
CURB = "8f8c83"
UNIT = metal("a3a8a8")
PANE = glass("4a5a64")
DARK = glass("26302f")
ROOM = warm("566067")
SHOP = warm("5d574b")
AWNING = "694447"
GREEN = "2f5a4a"
IVY = (leaf("58713f"), leaf("4c6538"), leaf("667d48"))

PARAPET = 19.7
BELT = 5.45


def lit(face, floor, i):
    """The same scattered rooms glow at both levels of detail."""
    return (face*7 + floor*11 + i*5 + floor*i*3) % 17 < 3


def slope(y):
    """Roof height. It falls from First Avenue to the square."""
    return 18.95 - (y+HY)*.87/(2*HY)


def opening(m, w, s, z, width, h, on, round_=False, transom=False, frame=True):
    pane = ROOM if on else PANE
    if round_:
        if m.detail and frame:
            w.arch(s, z-.05, width+.42, h+.26, STONE, .04, 6)
        w.arch(s, z, width, h, pane, .08, 6 if m.detail else 3)
    else:
        if m.detail and frame:
            w.panel(s, z-.06, width+.2, h+.16, FRAME, .04)
        w.panel(s, z, width, h, pane, .08)
    if m.detail:
        w.panel(s, z+h*.46, width, .09, FRAME, .11)
        if transom:
            w.panel(s, z+h*.76, width, .11, FRAME, .11)


def trio(m, w, face, floor, s, z, step, width, h, n=3, **kw):
    for i in range(n):
        opening(m, w, s+(i-(n-1)/2)*step, z, width, h, lit(face, floor, i+int(s)), **kw)


def upper_bay(m, w, face, a, b, arched, n=3):
    """Three storeys of windows between two brick piers."""
    # The corner piers are wider and stand wholly inside the end bays.
    a, b = max(a, .48), min(b, w.length-.48)
    s, room = (a+b)/2, b-a-1.0
    step = room/n
    width = step*.68
    trio(m, w, face, 0, s, 6.55, step, width, 3.05, n, transom=True)
    trio(m, w, face, 1, s, 10.95, step, width, 2.45, n, round_=arched)
    trio(m, w, face, 2, s, 14.85, step, width*.92, 2.0, n, round_=arched)
    # Continuous sandstone lintels and sills tie the bay together.
    for z, h, out in ((9.68, .3, .09), (10.62, .26, .12), (14.52, .24, .12), (6.24, .24, .12)):
        w.panel(s, z, room+.35, h, STONE, out)
    if arched and m.detail:
        # Shallow relieving arch over the third-floor windows.
        k = 6
        half = room/2+.1
        def rise(i, lift):
            t = -1+2*i/k
            return w.pt(s+half*t, 13.5+lift+.42*(1-t*t), .1)
        for i in range(k):
            m.quad(rise(i, 0), rise(i+1, 0), rise(i+1, .3), rise(i, .3), STONE)


def pier(m, w, s, width=.72, base=True):
    w.box(s, BELT, width, .5, 19.98-BELT, PIER, .02)
    if base:
        w.box(s, 0, width+.12, .62, BELT, BASE, .02)
        if m.detail:
            w.box(s, 0, width+.3, .8, .5, DEEP, .02)
            w.box(s, 4.95, width+.3, .78, .3, DEEP, .02)


def awning(m, w, a, b, z, tint, drop=1.35, reach=1.15):
    n = 3 if m.detail else 1
    for i in range(n):
        c, d = a+(b-a)*i/n+.05, a+(b-a)*(i+1)/n-.05
        p = [w.pt(c, z, reach), w.pt(d, z, reach), w.pt(d, z+drop, .1), w.pt(c, z+drop, .1)]
        m.quad(*p, tint)
        m.quad(*p[::-1], tint)
        if m.detail:
            m.quad(w.pt(c, z-.22, reach), w.pt(d, z-.22, reach), p[1], p[0], tint)


def shop(m, w, a, b, shade=True, glow=True):
    """Deep iron-framed storefront under a steel beam."""
    s, width = (a+b)/2, b-a
    w.panel(s, 0, width, 4.75, DARK, .03)
    w.panel(s, 4.55, width, .38, IRON, .16)
    n = 3
    for i in range(n):
        c = a+width*(i+.5)/n
        if glow and i != 1:
            w.panel(c, .75, width/n-.35, 2.15, SHOP, .07)
        elif m.detail:
            w.panel(c, .1, width/n-.5, 2.6, FRAME, .07)
            w.panel(c, .45, width/n-.85, 1.95, DARK, .1)
    if m.detail:
        w.panel(s, 0, width, .55, FRAME, .06)
        w.panel(s, 3.05, width, .14, IRON, .1)
        for i in range(1, n):
            w.box(a+width*i/n, 0, .16, .2, 4.55, IRON, .08)
    if shade:
        awning(m, w, a+.05, b-.05, 3.05, AWNING)


def gate(m, w, a, b):
    """Open corner and arcade bays behind tall iron grilles and fanlights."""
    s, width = (a+b)/2, b-a
    w.panel(s, 0, width, 4.75, DARK, .03)
    w.panel(s, 4.55, width, .38, IRON, .16)
    n = max(1, round(width/2.7))
    for i in range(n):
        c = a+width*(i+.5)/n
        r = width/n/2-.18
        if i % 2 == 0:
            w.panel(c, .3, r*1.5, 2.3, SHOP, .05)
        if m.detail:
            for k in range(5):
                m.wire(w.pt(c-r+2*r*k/4, .1, .16), w.pt(c-r+2*r*k/4, 3.05, .16), .025, IRON)
            for k in range(6):
                t, u = pi*k/6, pi*(k+1)/6
                m.wire(w.pt(c+r*cos(t), 3.1+r*sin(t), .16), w.pt(c+r*cos(u), 3.1+r*sin(u), .16), .04, IRON)
                m.wire(w.pt(c, 3.1, .16), w.pt(c+r*cos(t), 3.1+r*sin(t), .16), .025, IRON)
            w.panel(c, 3.02, 2*r, .1, IRON, .15)
    if m.detail:
        for i in range(1, n):
            w.box(a+width*i/n, 0, .18, .22, 4.55, IRON, .08)


def portal(m, w, s, width):
    """Rusticated sandstone entrance with a round arch, set proud of the wall."""
    out, half, r, spring, top = .75, width/2, 1.75, 2.75, 5.75
    n = 12 if m.detail else 6
    for side in (-1, 1):
        c = s+side*(half+r)/2
        w.box(c, 0, half-r, out*2, spring, BASE)
    arc = [(s-r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.quad(w.pt(a, za, out), w.pt(b, zb, out), w.pt(b, top, out), w.pt(a, top, out), BASE)
        m.quad(w.pt(a, za, .1), w.pt(b, zb, .1), w.pt(b, zb, out), w.pt(a, za, out), DEEP)
    for side in (-1, 1):
        a, b = sorted((s+side*r, s+side*half))
        m.quad(w.pt(a, spring, out), w.pt(b, spring, out), w.pt(b, top, out), w.pt(a, top, out), BASE)
        e = s+side*half
        p = [w.pt(e, spring, 0), w.pt(e, spring, out), w.pt(e, top, out), w.pt(e, top, 0)]
        m.quad(*(p if side < 0 else p[::-1]), BASE)
    w.box(s, top, width+.3, 2*out+.3, .3, STONE)
    w.arch(s, 0, 2*r, spring+r, DARK, .1, n)
    w.panel(s, .1, 2.3, 2.3, SHOP, .16)
    if m.detail:
        for k in range(n):
            (a, za), (b, zb) = arc[k], arc[k+1]
            def far(x, z, f): return w.pt(s+(x-s)*f, spring+(z-spring)*f, out+.07)
            m.quad(far(a, za, 1.04), far(b, zb, 1.04), far(b, zb, 1.24), far(a, za, 1.24), STONE)
        for side in (-1, 1):
            w.box(s+side*(half+r)/2, spring-.45, half-r+.22, 2*out+.3, .42, STONE)
            for t in (.18, .55):
                m.column(*w.xy(s+side*(r+t), out+.1), 0, .15, spring-.45, BASE, 8)
            for k in range(5):
                w.panel(s+side*(half-.42), 3.0+.52*k, .72, .05, DEEP, out+.02)
        for t in (-1.15, 0, 1.15):
            w.panel(s+t, 0, .14, 2.55, FRAME, .2)
        w.panel(s, 2.45, 3.4, .16, FRAME, .2)
        for k in range(1, 5):
            t = pi*k/5
            m.wire(w.pt(s, spring, .2), w.pt(s+r*cos(t), spring+r*sin(t), .2), .035, FRAME)
    m.light(*w.xy(s, 1.2), 2.9, 4.6, "ffcb8a")


def centre_bay(m, w, a, b):
    s = (a+b)/2
    for i, (d, width) in enumerate(((-1.32, .8), (0, 1.55), (1.32, .8))):
        opening(m, w, s+d, 6.55, width, 3.05, i == 1, transom=True)
        opening(m, w, s+d, 14.85, width*.9, 2.25 if i == 1 else 1.7, i == 2, round_=i == 1)
    # Blank sandstone tablet between the second and third floors.
    w.panel(s, 9.72, b-a-.9, 1.05, STONE, .1)
    w.panel(s, 14.45, b-a-.9, .26, STONE, .12)
    # Great round-headed window in a stone spandrel.
    w.panel(s, 12.35, b-a-.9, 2.1, STONE, .05)
    w.arch(s, 10.8, 3.9, 3.42, PIER, .08, 10 if m.detail else 5)
    w.arch(s, 10.85, 3.3, 3.05, PANE, .11, 10 if m.detail else 5)
    if m.detail:
        for d in (-.85, .85):
            w.panel(s+d, 10.85, .16, 1.9, FRAME, .14)
        w.panel(s, 12.0, 3.3, .1, FRAME, .14)
        arc = [(s+.85*cos(pi*k/6), 12.4+.85*sin(pi*k/6)) for k in range(7)]
        for p, q in zip(arc, arc[1:]):
            m.wire(w.pt(*p, .15), w.pt(*q, .15), .06, FRAME)
        for k in (1, 2, 3):
            t = pi*k/4
            m.wire(w.pt(s+.85*cos(t), 12.4+.85*sin(t), .15),
                   w.pt(s+1.6*cos(t), 12.4+1.4*sin(t), .15), .045, FRAME)


def bands(m, w):
    s, n = w.length/2, w.length
    w.box(s, BELT, n+.3, .44, .3, STONE)
    w.panel(s, 18.05, n, .16, PIER, .06)
    if m.detail:
        for z in (17.5, 18.75):
            w.panel(s, z, n, .1, PIER, .05)


def first_avenue(m, w):
    cuts = [0, 6.9, 13.1, 20.0, 26.3, 32.4, 38.6, w.length]
    for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
        if i == 3:
            centre_bay(m, w, a, b)
            continue
        upper_bay(m, w, 0, a, b, arched=i not in (0, 6))
        if i in (2, 6):
            gate(m, w, a+.42, b-.42)
        else:
            shop(m, w, a+.42, b-.42, glow=i != 1)
    for i, s in enumerate(cuts):
        s = min(max(s, .42), w.length-.42)
        pier(m, w, s, .84 if i in (0, 7) else .72, base=i not in (3, 4))
    portal(m, w, (cuts[3]+cuts[4])/2, 6.5)
    for s in (9.9, 35.5):
        m.light(*w.xy(s, 1.0), 2.6, 4.2, "ffc27c")


def main_street(m, w):
    cuts = [0, 6.7, 12.5, 21.0, 26.8, w.length]
    for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
        s = (a+b)/2
        if i == 2:
            # Five narrow windows, with one broad arched window between two on the third floor.
            step = (b-a-1)/5
            trio(m, w, 1, 0, s, 6.55, step, step*.68, 3.05, 5, transom=True)
            trio(m, w, 1, 2, s, 14.85, step, step*.62, 2.0, 5, round_=True)
            for d in (-3.0, 3.0):
                opening(m, w, s+d, 10.95, 1.05, 2.3, False, round_=True)
            w.panel(s, 10.95, 3.7, 1.9, PANE, .08)
            k = 8 if m.detail else 4
            top = [(s-1.85+3.7*j/k, 12.85+.75*(1-(2*j/k-1)**2)) for j in range(k+1)]
            for p, q in zip(top, top[1:]):
                m.quad(w.pt(p[0], 12.85, .08), w.pt(q[0], 12.85, .08), w.pt(*q, .08), w.pt(*p, .08), PANE)
                if m.detail:
                    m.quad(w.pt(*p, .1), w.pt(*q, .1), w.pt(q[0], q[1]+.26, .1), w.pt(p[0], p[1]+.26, .1), STONE)
            if m.detail:
                for d in (-.75, .75):
                    w.panel(s+d, 10.95, .12, 2.4, FRAME, .11)
                w.panel(s, 12.1, 3.7, .1, FRAME, .11)
            for z, h in ((9.68, .3), (10.62, .26), (14.52, .24), (6.24, .24)):
                w.panel(s, z, b-a-.65, h, STONE, .11)
        else:
            upper_bay(m, w, 1, a, b, arched=i in (1, 3))
    # The front half of the ground floor is mostly plain brick.
    gate(m, w, .85, 2.75)
    for s, z, width, h in ((9.6, .1, 1.15, 3.45), (15.3, 2.35, .95, 1.35), (15.3, .1, 1.05, 1.95), (18.7, 2.35, .95, 1.35)):
        if h == 1.95:
            w.panel(s, z, width, h, DARK, .06)
        else:
            if m.detail:
                w.arch(s, z-.05, width+.36, h+.22, PIER, .05, 6)
            w.arch(s, z, width, h, SHOP if h > 3 else DARK, .08, 6 if m.detail else 3)
    if m.detail:
        w.panel(4.9, 1.75, 1.7, .85, FRAME, .07)      # blank sign board
        w.panel(4.9, 1.83, 1.54, .69, STONE, .09)
        for s in (6.7, 12.5):
            for k in range(8):
                w.box(s, .25+.62*k, 1.08 if k % 2 else .86, .66, .3, STONE, .03)
    shop(m, w, 21.42, 26.4)
    shop(m, w, 27.2, w.length-.85, glow=False)
    for i, s in enumerate(cuts):
        s = min(max(s, .42), w.length-.42)
        pier(m, w, s, .84 if i in (0, 5) else .72)
    m.light(*w.xy(24, 1.0), 2.6, 4.2, "ffc27c")


def square(m, w):
    """Twenty plain openings on three floors, over a mixed row of arched doors."""
    n, margin = 20, 2.5
    step = (w.length-2*margin)/n
    at = [margin+step*(i+.5) for i in range(n)]
    for floor, (z, h) in enumerate(((6.7, 2.6), (10.85, 2.3), (14.7, 1.95))):
        for i, s in enumerate(at):
            on = lit(2, floor, i) and i % 4 != 3
            width = 1.5 if i == 13 else 1.05
            opening(m, w, s, z, width, h, on, frame=False)
            if m.detail:
                w.panel(s, z-.2, width+.25, .17, STONE, .1)
    w.panel(w.length/2, 5.6, w.length, .2, PIER, .04)
    for s, width, h, kind in ((9.7, 1.5, 3.2, 0), (13.6, 1.5, 3.2, 0), (17.4, 1.35, 3.2, 1), (20.4, 2.9, 3.75, 2),
                              (23.4, 1.35, 3.2, 1), (26.3, 1.4, 3.3, 1), (28.4, 1.4, 3.3, 1), (32.7, 1.3, 3.3, 0),
                              (36.4, 2.5, 3.0, 3), (39.3, 1.5, 3.3, 1), (42.6, 2.6, 3.0, 3)):
        if kind == 3:
            w.panel(s, .3, width, 2.7, SHOP if s < 40 else DARK, .06)
            awning(m, w, s-width/2-.1, s+width/2+.1, 2.75, GREEN, 1.0, .95)
        else:
            if m.detail:
                w.arch(s, 0, width+.4, h+.25, PIER, .04, 6)
            w.arch(s, .1, width, h, (FRAME, SHOP, DARK)[kind], .08, 6 if m.detail else 3)
        if m.detail and kind in (1, 3):
            w.panel(s, .1, .09, 2.6, FRAME, .12)
        if kind == 2:
            m.light(*w.xy(s, .9), 3.4, 4.4, "ffcb8a")
            if m.detail:
                for k in range(4):
                    w.panel(s-1.05+.7*k, .1, .07, 2.5, IRON, .13)
    # Climbing ivy grows behind the window line, with a ragged foot and north edge.
    foot = [2.2, 2.9, 4.3, 3.7, 4.6, 5.3, 4.9, 4.2, 4.8, 5.4, 5.0, 4.4, 4.9, 6.0, 7.4, 6.6, 8.8, 10.4, 13.6]
    top = [17.9, 17.9, 17.8, 17.9, 17.7, 17.9, 17.9, 17.6, 17.9, 17.8, 17.9, 17.9, 17.5, 17.8, 17.3, 17.6, 16.9, 17.2, 16.4]
    ends = [0] + [margin+step*i for i in range(1, len(foot)+1)]
    for i in range(len(foot)):
        a, b = ends[i], ends[i+1]
        # Sloping feet make one mass. Neighbors share their corner heights.
        za, zb = foot[i], foot[min(i+1, len(foot)-1)]
        ta, tb = top[i], top[min(i+1, len(top)-1)]
        m.quad(w.pt(a, za, .045), w.pt(b, zb, .045), w.pt(b, tb, .045), w.pt(a, ta, .045), IVY[(i*5//3) % 2])
        if m.detail and i % 3 != 1 and i < 14:
            c = (a+b)/2
            w.panel(c, 13.5, (b-a)*.86, .62, IVY[2], .06)


def roof(m):
    e = .32
    wells = [(-22.2, -12.6, -1.4, .4), (-7.6, -5.4, -1.4, .4), (-3.8, 1.4, -1.4, .4)]
    # Three strips keep one slope and leave clean openings for the light wells.
    def deck(x0, x1, y0, y1):
        m.quad((x0, y0, slope(y0)), (x1, y0, slope(y0)), (x1, y1, slope(y1)), (x0, y1, slope(y1)), ROOF)
    x0, x1 = -HX, HX-e
    deck(x0, x1, -HY+e, -1.4)
    deck(x0, x1, .4, HY-e)
    at = x0
    for a, b, c, d in wells:
        deck(at, a, c, d)
        at = b
        ring = [(a, c), (b, c), (b, d), (a, d)]
        for (p, q), (r, s) in zip(ring, ring[1:]+ring[:1]):
            m.quad((r, s, 5.7), (p, q, 5.7), (p, q, slope(q)), (r, s, slope(s)), REAR)
        m.quad((a, c, 5.7), (b, c, 5.7), (b, d, 5.7), (a, d, 5.7), DARK)
        if m.detail:
            for y in (c-.08, d+.08):
                m.box((a+b)/2, y, slope(y)-.02, b-a+.32, .16, .3, CURB, bottom=False)
    deck(at, x1, -1.4, .4)
    # Parapets: high on the two streets, a low curb over the square.
    m.box(0, -HY+e/2, 18.6, 2*HX, e, PARAPET-18.6, BRICK, top=STONE)
    m.box(HX-e/2, 0, 18.0, e, 2*HY-2*e, 19.55-18.0, BRICK, top=STONE)
    m.box(0, HY-e/2, 17.9, 2*HX, e, .5, REAR, top=STONE)
    # Two low party walls divide the roof into three.
    for x, w in ((4.75, .4), (-10.9, .7)):
        for y0, y1 in ((-HY+e, -1.9), (.9, HY-e)):
            a, b = slope(y0), slope(y1)
            ring = [(x-w/2, y0), (x+w/2, y0), (x+w/2, y1), (x-w/2, y1)]
            z = (a+.34, a+.34, b+.34, b+.34)
            top = [(*p, h) for p, h in zip(ring, z)]
            low = [(*p, h-.36) for p, h in zip(ring, z)]
            m.quad(*top, CURB)
            for i in range(4):
                j = (i+1) % 4
                m.quad(low[i], low[j], top[j], top[i], CURB)
    # Mechanical group beside the party wall, all heights from the survey.
    m.box(6.55, -5.2, 18.5, 2.1, 4.7, 2.3, UNIT, bottom=False)
    m.box(4.2, -6.8, 18.5, 2.2, 1.9, 3.6, UNIT, bottom=False)
    m.box(4.4, -3.1, 18.5, 1.9, 1.2, 3.4, UNIT, bottom=False)
    if m.detail:
        m.box(5.0, -4.9, 19.7, .7, 2.2, .6, UNIT)
        m.column(6.5, -4.2, 20.8, .55, .22, IRON, 10)
        m.column(6.5, -6.1, 20.8, .55, .22, IRON, 10)
        m.box(-20.3, -4.2, 18.55, 3.4, .5, .7, UNIT, bottom=False)
        for x, y in ((14.5, 5.5), (17.8, -8.5), (11, 9), (-15.5, 9.5), (-4, -9.8), (-3.2, 8.2)):
            m.column(x, y, slope(y)-.05, .16, .6, IRON, 6)


def build(m):
    ring = rectangle(0, 0, 2*HX, 2*HY)
    walls = m.walls(ring)
    for i, w in enumerate(walls):
        top = (18.6, 18.0, 17.9, 18.05)[i]
        w.panel(w.length/2, 0, w.length, top, REAR if i > 1 else BRICK, 0)
    # The party wall steps up with the roof toward First Avenue.
    m.quad((-HX, HY, 18.05), (-HX, -HY, 18.05), (-HX, -HY, 18.95), (-HX, HY, 18.08), REAR)
    first_avenue(m, walls[0])
    main_street(m, walls[1])
    square(m, walls[2])
    bands(m, walls[0])
    bands(m, walls[1])
    roof(m)
