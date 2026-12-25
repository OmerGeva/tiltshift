"""530 Sansome Street, San Francisco Fire Station 13. Metres, +x toward Battery, +y toward Washington.
See source.json for the survey inputs, counted details and estimates."""
from math import cos, pi, sin
from art import glass, lit, metal, window

X0, X1, Y0, Y1 = -13.75, 13.45, -15.1, 15.1
PLAN = [(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)]
PLACE = dict(name="530 Sansome Street", at=[-122.4013645, 37.795534], angle=9.326,
             group="building", view=[-3, 0, 5, 19.7, 42, 111], detail=60,
             replace=[[list(p) for p in PLAN]])

BASE, SOFFIT, DECK, TOP = -1.2, 5.65, 10.45, 10.6   # laser roof and underside of the concrete
IN = .5                                             # metal-clad lower floors sit behind the concrete
COURT, FLOOR = (-7.1, 7.25, -1.45, 10.7), 7.0        # open roof court, laser survey
CONCRETE, EDGE, STAIN, JOINT = "aca598", "b8b2a6", "a69f92", "9b9488"
NAVY, RIB, FASCIA, VOID = "2d343e", "3d4651", "363e49", "20252b"
RED, TRIM, YELLOW = "c8452f", "8e3b30", "e0b52c"
ROOF, COURT_ROOF, DUCT, UNIT = "bfc0bd", "cbccc8", metal("aeb4b6"), metal("c0c4c4")
DARK = [glass(c) for c in ("27323b", "2d3943", "222c35")]
ROOM = [window(c) for c in ("4d5558", "545b5a")]
DOORS = ((2.05, 10.15), (11.0, 19.1))               # the two Sansome apparatus bays
HEAD = 4.45


def pane(side, band, k):
    """The same rooms are occupied at both detail levels."""
    n = (side*29+band*17+k*k*5+k*11) % 19
    return ROOM[k % 2] if n in (2, 7, 13) else DARK[(side+band+k) % 3]


def clad(m, w, side, a, b, bays, door=False):
    """Vertical metal panels with a window band on each of the two lower levels."""
    mid, run = (a+b)/2, b-a
    pitch = run/bays
    w.panel(mid, BASE, run, SOFFIT-BASE, NAVY, 0)
    bands = ((1.95, .68), (4.5, .7))
    for band, (z, h) in enumerate(bands):
        for k in range(bays):
            if door and not band and k == 1:
                continue
            w.panel(a+pitch*(k+.5), z, pitch-.12, h, pane(side, band, k), .05)
        if m.detail:
            for e in (z-.08, z+h):
                w.panel(mid, e, run, .08, RIB, .07)
    if m.detail:
        for k in range(bays+1):
            s = min(max(a+pitch*k, a+.05), b-.05)
            w.box(s, 0, .1, .14, SOFFIT-.2, RIB, .07)
        w.box(mid, -.4, run, .12, .62, VOID, .06)


def disc(m, w, s, z=8.35, r=1.15):
    """Blank round emblem panel. The lettering is deliberately omitted."""
    n = 28 if m.detail else 14
    ring = [(s+r*cos(2*pi*i/n), z+r*sin(2*pi*i/n)) for i in range(n)]
    for (a, b), (c, d) in zip(ring, ring[1:]+ring[:1]):
        m.tri(w.pt(s, z, .16), w.pt(a, b, .16), w.pt(c, d, .16), RED)
        m.quad(w.pt(a, b, 0), w.pt(c, d, 0), w.pt(c, d, .16), w.pt(a, b, .16), TRIM)
    if m.detail:
        w.panel(s, z-r, .05, 2*r, TRIM, .2)


def engine(m, y, front, length):
    """An original, unmarked fire engine, nose toward Sansome."""
    x, z = front, .12
    m.box(x+1.15, y, z+.5, 2.3, 2.4, 1.2, "a92f29")
    m.box(x+1.15, y, z+1.7, 2.3, 2.3, .85, glass("33434d"), top="e8e6df")
    m.box(x+1.15, y, z+2.55, 2.3, 2.4, .14, "e8e6df")
    m.box(x+2.4+(length-2.4)/2, y, z+.5, length-2.4, 2.4, 1.95, "a92f29", top="8b9296")
    m.box(x-.12, y, z+.42, .3, 2.45, .35, metal("c9cccd"))
    m.box(x+.55, y, z+2.69, .3, 1.7, .16, "d8432f")
    for s in (-1, 1):
        m.quad((x-.02, y+s*.85+.2, z+.95), (x-.02, y+s*.85-.2, z+.95),
               (x-.02, y+s*.85-.2, z+1.2), (x-.02, y+s*.85+.2, z+1.2), "f3efdf")
        if m.detail:
            m.box(x+length/2, y+s*1.215, z+1.2, length-.4, .03, .16, "e8e6df")
            for q in (1.1, length-1.6):
                m.beam((x+q, y+s*.95, z+.45), (x+q, y+s*1.24, z+.45), .48, "24272a", 10)
                m.tri(*[(x+q+.48*cos(t*s), y+s*1.24, z+.45-.48*s*sin(t*s)*s) for t in (0, 2.09, 4.19)], "8f9699")
            m.beam((x+2.6, y+s*.5, z+2.62), (x+length-.2, y+s*.5, z+2.62), .06, "c4c8c9", 4)
    if m.detail:
        m.box(x-.03, y, z+.92, .05, .95, .6, metal("b9bec0"))


def bays(m, w):
    """Two open apparatus bays with a shared hall behind them."""
    lo, hi = DOORS[0][0]-.9, DOORS[1][1]+.4
    back, z0, z1 = 11.2, .12, 5.2
    P = w.pt
    m.quad(P(lo, z0, .45), P(hi, z0, .45), P(hi, z0, -back), P(lo, z0, -back), "8d8f8d")
    m.quad(P(lo, z1, -back), P(hi, z1, -back), P(hi, z1, -.3), P(lo, z1, -.3), "777a79")
    m.quad(P(lo, z0, -back), P(hi, z0, -back), P(hi, z1, -back), P(lo, z1, -back), "b9b3a4")
    m.quad(P(lo, z0, 0), P(lo, z0, -back), P(lo, z1, -back), P(lo, z1, 0), "aaa495")
    m.quad(P(hi, z0, -back), P(hi, z0, 0), P(hi, z1, 0), P(hi, z1, -back), "aaa495")
    # Front frame: corner, centre pier and the continuous dark fascia.
    for a, b in ((0, DOORS[0][0]), (DOORS[0][1], DOORS[1][0])):
        w.box((a+b)/2, BASE, b-a, .4, HEAD-BASE, NAVY, -.2)
    w.box(DOORS[1][1]/2, HEAD, DOORS[1][1], .4, SOFFIT-HEAD, FASCIA, -.2)
    w.panel(DOORS[1][1]/2, 5.25, DOORS[1][1], .1, "a9adad", .04)
    w.panel(1.02, 1.95, 1.6, .68, DARK[0], .04)
    w.panel(1.02, 4.5, 1.6, .7, DARK[1], .04)
    for i, (a, b) in enumerate(DOORS):
        c = (a+b)/2
        w.box(c, HEAD-.24, b-a, .3, .24, TRIM, -.25)
        w.box(c, HEAD-.5, b-a-.3, .5, .34, "6f7475", -.75)    # rolled-up door
        for s in (a+.1, b-.1):
            w.box(s, 0, .2, .3, HEAD-.24, TRIM, -.25)
        w.panel(c, BASE, b-a, .12-BASE, "85857f", .45)
        for s in ((c-1.6, c+1.6) if m.detail else (c,)):
            for d in (3, 7):
                m.quad(P(s-.7, 5.1, -d-.2), P(s+.7, 5.1, -d-.2), P(s+.7, 5.1, -d+.2), P(s-.7, 5.1, -d+.2),
                       lit("ffe9c4"))
        m.light(*P(c, 3.4, -2.5), 6.5, "ffdca6")
        if m.detail:
            for s in (a+.3, b-.3):
                w_x, w_y = w.xy(s, .3)
                m.column(w_x, w_y, .1, .11, 1.0, YELLOW, 8)
    if m.detail:
        for k in range(5):
            w.box(lo+2+k*4, z0, .45, .45, z1-z0, "c3bdaf", -back+.3)
        w.box(1.0, 1.2, .42, .05, .5, "6d5240", .03)          # blank plaque
    engine(m, w.xy(6.1, 0)[1], X0+IN+1.2, 8.6)
    engine(m, w.xy(15.0, 0)[1], X0+IN+1.5, 8.2)


def west(m, w):
    bays(m, w)
    a, b = DOORS[1][1], w.length
    clad(m, w, 3, a, b, 7, door=True)
    pitch = (b-a)/7
    c = a+1.5*pitch                                           # glazed entrance with sidelight
    w.panel(c, 0, pitch*1.35, 2.72, RIB, .09)
    w.panel(c-.24, .1, .92, 2.45, window("715f45"), .12)
    w.panel(c+.56, .1, .45, 2.45, DARK[0], .12)


def flag(m, x, y, z, colors, wide=2.0, high=1.2):
    """Cloth falls from a pole on the Sansome wall."""
    n = 4 if m.detail else 2
    at = lambda t, v: (x-.12-t*.34-.1*sin(t*5), y+t*wide*.62, z+v*high-t*.55)
    for k, tint in enumerate(colors):
        lo, hi = 1-(k+1)/len(colors), 1-k/len(colors)
        for i in range(n):
            a, b = i/n, (i+1)/n
            q = (at(a, lo), at(b, lo), at(b, hi), at(a, hi))
            m.quad(*q, tint)
            m.quad(*q[::-1], tint)


def poles(m):
    x = X0-.28
    for y in (-8.7, -12.5):
        m.beam((x, y, 8.4), (x, y, 14.4), .065, "dcdcd6", 6 if m.detail else 4, .045)
        m.column(x, y, 14.36, .1, .12, metal("c5a65b"), 6)
        for z in (8.7, 10.1):
            m.box(x+.15, y, z, .34, .12, .12, JOINT)
    stripes = ["b7474a" if k % 2 == 0 else "ece9e1" for k in range(7 if m.detail else 5)]
    flag(m, x, -8.7, 12.9, stripes)
    for s in (-1, 1):                                         # canton on both faces
        p = lambda t, v: (x-.12-t*.34-.1*sin(t*5)+s*.03, -8.7+t*2*.62, 12.9+v*1.2-t*.55)
        q = (p(0, .46), p(.42, .46), p(.42, 1), p(0, 1))
        m.quad(*(q if s < 0 else q[::-1]), "34476c")
    flag(m, x, -12.5, 12.9, ["ece9e1", "ece9e1", "ece9e1", "ece9e1", "b7474a"])


def court(m):
    a, b, c, d = COURT
    ring = [(a, c), (b, c), (b, d), (a, d)]
    m.sides(ring[::-1], FLOOR, ring[::-1], DECK, CONCRETE)
    m.cap(ring, FLOOR, COURT_ROOF)
    # Upstairs rooms look into the court. The openings are estimated.
    inner = m.walls(ring[::-1])
    for i, w in enumerate(inner):
        n = 7 if w.length > 13 else 6
        pitch = (w.length-.8)/n
        for k in range(n):
            w.panel(.4+pitch*(k+.5), FLOOR+.85, pitch-.28, 1.55, pane(5+i, 2, k), .05)
            if m.detail:
                w.panel(.4+pitch*(k+.5), FLOOR+.85, .06, 1.55, RIB, .09)
        if m.detail:
            w.box(w.length/2, FLOOR+.72, w.length-.8, .12, .1, EDGE, .06)
    # Guard rail around the opening, laser height 11.4 m.
    e = .14
    guard = [(a-e, c-e), (b+e, c-e), (b+e, d+e), (a-e, d+e)]
    for p, q in zip(guard, guard[1:]+guard[:1]):
        for z in (DECK+.5, DECK+.96):
            m.wire((*p, z), (*q, z), .035, "8d9291")
        n = 8 if m.detail else 3
        for k in range(n):
            t = k/n
            s = (p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t)
            m.wire((*s, DECK), (*s, DECK+.96), .03, "8d9291")
    return ring


def duct(m, x0, x1, y0, y1, top, tint=DUCT, lift=.35):
    """Roof duct. Plan and top come from laser returns, supports are estimated."""
    z = DECK+lift
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint)
    if m.detail:
        long_x = x1-x0 > y1-y0
        run = (x1-x0) if long_x else (y1-y0)
        for k in range(max(2, round(run/3))):
            t = (k+.5)/max(2, round(run/3))
            x = x0+(x1-x0)*t if long_x else (x0+x1)/2
            y = (y0+y1)/2 if long_x else y0+(y1-y0)*t
            across = (.09, y1-y0+.08) if long_x else (x1-x0+.08, .09)
            m.box(x, y, DECK, *across, top-DECK+.03, "a3a9ab", bottom=False)


def rooftop(m):
    # Main exhaust run south and east of the court, stepping up to a cowl.
    duct(m, -.6, 8.2, -9.2, -7.95, 11.9)
    duct(m, 7.0, 8.2, -7.95, -3.4, 11.9)
    duct(m, 7.5, 8.55, -3.4, .5, 11.95)
    duct(m, 7.9, 8.9, 3.2, 6.55, 11.6)
    m.box(.4, -9.95, DECK+.35, .95, 1.5, 1.45, DUCT)
    m.column(.4, -10.75, DECK, .52, 3.05, DUCT, 12 if m.detail else 6)
    # Return loop beside the eastern wall and its larger end box.
    duct(m, 8.9, 12.3, 5.95, 6.75, 11.4)
    duct(m, 11.6, 12.3, 2.5, 5.95, 11.4)
    duct(m, 11.4, 12.5, -.45, 2.5, 11.9)
    # Slim branches near Merchant Street.
    duct(m, 2.65, 7.0, -7.7, -6.95, 11.3)
    duct(m, 1.75, 8.15, -10.55, -9.8, 11.1)
    duct(m, 8.2, 9.85, -8.95, -8.4, 11.2)
    duct(m, 9.85, 10.35, -13.4, -8.4, 11.3)
    duct(m, 5.65, 10.9, -14.1, -13.45, 11.3)
    # Raised air handler and the low eastern condenser.
    m.box(4.35, -4.55, DECK+.75, 3.9, 1.55, 1.9, UNIT)
    for x in (2.7, 6.0):
        m.box(x, -4.55, DECK, .16, 1.4, .75, "777e80", bottom=False)
    m.box(11.9, -6.45, DECK+.12, 2, 2.25, .75, UNIT)
    if m.detail:
        for k in range(6):
            m.box(4.35, -4.55, DECK+1.0+k*.26, 3.96, 1.61, .07, "8f9698", top=False, bottom=False)
        for y in (-7.0, -5.9):
            m.column(11.9, y, DECK+.87, .42, .1, "596166", 10)
        for x, y in ((-9.6, 7.6), (-9.6, 1), (-9.7, -.3), (9.2, 1.0), (-1.2, -2.8), (-12.2, 4.4), (8.8, -5.6), (8.8, -11.2)):
            m.column(x, y, DECK, .16, .5, "9a9f9e", 8)
    # North-east flues, corner aerials and the western mast.
    n = 8 if m.detail else 5
    m.beam((8.5, 9.2, 11.5), (10.35, 11.45, 11.65), .22, DUCT, n)
    m.beam((10.35, 11.45, 11.65), (8.55, 12.2, 12.0), .24, DUCT, n)
    m.column(8.55, 12.2, DECK, .24, 3.2, DUCT, n)
    m.beam((-7.45, 11.2, DECK), (-7.45, 11.2, 13.65), .07, "8e9594", 5)
    for x, y, z in ((-7.95, 11.45, 12.75), (-6.95, 11.3, 12.6)):
        m.box(x, y, z, .28, .22, .85, "d5d4cd")
        m.beam((-7.45, 11.2, z+.4), (x, y, z+.4), .035, "8e9594", 4)
    m.beam((-9.05, -6.1, DECK), (-9.05, -6.1, 14.55), .055, "9fa5a4", 5, .035)
    m.box(-9.0, -6.05, DECK+.95, .7, .5, .4, UNIT)


def build(m):
    low = [(X0+IN, Y0+IN), (X1, Y0+IN), (X1, Y1-IN), (X0+IN, Y1-IN)]
    # Second floor: windowless cast concrete overhanging the metal-clad base.
    m.sides(PLAN, SOFFIT, PLAN, TOP, CONCRETE)
    m.quad(*[(*p, SOFFIT) for p in PLAN[::-1]], VOID)
    rim = [(X0+.3, Y0+.3), (X1-.3, Y0+.3), (X1-.3, Y1-.3), (X0+.3, Y1-.3)]
    m.cap(PLAN, TOP, EDGE, [rim])
    m.sides(rim[::-1], DECK, rim[::-1], TOP, EDGE)
    m.cap(rim, DECK, ROOF, [court(m)])
    south, east, north, front = m.walls(PLAN)
    lo_s, lo_e, lo_n, lo_w = m.walls(low)
    lo_e.panel(lo_e.length/2, BASE, lo_e.length, SOFFIT-BASE, CONCRETE, 0)
    clad(m, lo_n, 2, 0, lo_n.length, 21)
    clad(m, lo_s, 0, 0, lo_s.length, 21)
    west(m, lo_w)
    # Merchant service door and the exhaust riser that passes the roofline.
    s = lo_s.length-2.4
    lo_s.panel(s, BASE, 3.5, 3.5-BASE, "7c8285", .16)
    if m.detail:
        for k in range(9):
            lo_s.panel(s, .1+k*.36, 3.3, .05, "666c70", .19)
    south.box(8.85-X0, 0, .62, .5, 11.2, DUCT, .27)
    if m.detail:
        for k in range(1, 7):
            south.box(8.85-X0, k*1.6, .72, .58, .09, "8b9193", .27)
    for w in (south, north, front):
        # Casting joints, a darker base line and a pale metal cap.
        w.panel(w.length/2, TOP-.12, w.length, .12, "c4c1b8", .04)
        w.panel(w.length/2, SOFFIT, w.length, .16, STAIN, .03)
        if m.detail:
            n = round(w.length/3.4)
            for k in range(1, n):
                w.panel(w.length*k/n, SOFFIT+.16, .09, TOP-SOFFIT-.28, JOINT, .05)
    disc(m, front, 2.35)
    disc(m, north, 2.35)
    disc(m, south, 2.35)
    poles(m)
    rooftop(m)
