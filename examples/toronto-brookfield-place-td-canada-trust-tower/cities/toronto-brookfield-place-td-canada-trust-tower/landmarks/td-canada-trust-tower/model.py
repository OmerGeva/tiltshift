"""TD Canada Trust Tower, 161 Bay Street. A star-shaped granite shaft that
steps back six times below a white lattice mast."""
from math import cos, hypot, pi, sin, tau
from art import (ashlar, clear_glass, edges, floodlit, glass, lit, metal,
                 pavers, rectangle, standing_seam, warm, washed)

BASE = [-30.5, -28.95, 30.5, 45.7]
PLACE = dict(name="TD Canada Trust Tower", at=[-79.3787334, 43.6465002], angle=16.7,
             group="tower", detail=44, view=[0, 2, 120, 16.88, 60, 28], anchor=[0, 0, 261],
             replace=[[(-30.5, -28.95), (30.5, -28.95), (30.5, 45.7), (-30.5, 45.7)]],
             lot=dict(ground=[-31.5, -29.95, 31.5, 46.7], surface="plaza"))

GRANITE = ashlar("dbc9b7")
COPING = ashlar("e6d9ca")
DECK = pavers("b5a899")
PANE = glass("5a8783")
BLIND = glass("97c2b9")
ROOM = warm("6a8a85")
BLEND = "9ba79c"  # a narrow facet seen from far away: stone and glass together
MULLION = metal("a3aeaa")
LOUVRE = metal("a59d93")
STEEL = metal("5b625f")
WHITE = floodlit("e6ebea")
PANEL = washed("5d8f50")
BLACK = metal("2f3835")
REVEAL = .3
STOREY = 4.0


def star(*quarter):
    """Mirror one quarter, listed from the east tip to the north tip."""
    q = list(quarter)
    left = [(-x, y) for x, y in q[::-1] if x > .01]
    top = q+left
    return top+[(x, -y) for x, y in top[::-1] if y > .01]


# Outlines from the City survey, in metres about the centre of the shaft.
SHAFT = star((27.43, 0), (25.95, 1.5), (25.95, 16.85), (23.97, 18.8), (21.88, 18.8),
             (21.88, 20.95), (19.88, 22.88), (1.5, 22.88), (0, 24.39))
STEP1 = star((24.4, 0), (25.95, 1.5), (25.95, 12.5), (21.85, 16.6), (21.85, 18.8),
             (19.6, 18.8), (15.55, 22.88), (1.5, 22.88), (0, 21.35))
STEP2 = star((24.4, 0), (25.95, 1.5), (25.95, 9.1), (21.85, 13.2), (21.85, 18.8),
             (16.2, 18.8), (12.1, 22.88), (1.5, 22.88), (0, 21.35))
STEP3 = star((24.4, 0), (25.95, 1.5), (25.95, 5.65), (21.85, 9.75), (21.85, 18.8),
             (12.7, 18.8), (8.6, 22.88), (1.5, 22.88), (0, 21.35))
STEP4 = star((21.34, 0), (15.1, 6.2), (15.1, 15.08), (6.2, 15.08), (0, 21.32))
STEP5 = star((17.9, 0), (12.65, 5.2), (12.65, 12.64), (5.2, 12.64), (0, 17.9))
STEP6 = star((14.35, 0), (10.21, 4.18), (10.21, 10.21), (4.18, 10.21), (0, 14.38))
# Deck heights are counted storeys. The survey gives only the overall height.
TIERS = [(SHAFT, 10.2, 154.2), (STEP1, 154.2, 166.2), (STEP2, 166.2, 178.2),
         (STEP3, 178.2, 190.2), (STEP4, 190.2, 202.2), (STEP5, 202.2, 214.2),
         (STEP6, 214.2, 226.2)]


def inset(ring, d):
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % len(ring)]
        u, v = (x-a, y-b), (c-x, e-y)
        lu, lv = hypot(*u), hypot(*v)
        n, k = (-u[1]/lu, u[0]/lu), (-v[1]/lv, v[0]/lv)
        s = d/(1+n[0]*k[0]+n[1]*k[1])
        out.append((x+(n[0]+k[0])*s, y+(n[1]+k[1])*s))
    return out


def openings(wall, tier):
    """Window spans along one wall. Paired punched windows fill the broad
    planes. Ribbons turn the diagonals and the smaller upper floors."""
    w = wall.length
    broad = tier < 4 and w > 3.7 and (abs(wall.cs) > .99 or abs(wall.sn) > .99)
    broad = broad and (abs(wall.a[0]) > 25 or abs(wall.a[1]) > 22) and \
        (abs(wall.b[0]) > 25 or abs(wall.b[1]) > 22)
    if not broad:
        m = .28 if w < 3 else .55
        return [(m, w-m)]
    n = max(1, int((w-1)/3.7)+(tier == 0))
    near = abs(wall.a[0]) < 2 or abs(wall.a[1]) < 2
    spans = []
    for i in range(n):
        c = 2.02+3.68*i
        c = c if near else w-c
        spans.append((c-1.18, c+1.18))
    return sorted(spans)


def storeys(m, ring, z, top, tier, deck=True):
    """Glass set back behind granite piers and floor bands."""
    core = inset(ring, REVEAL)
    for (a, b), (p, q) in zip(edges(ring), edges(core)):
        if m.detail or hypot(b[0]-a[0], b[1]-a[1]) >= 3:
            m.quad((*p, z), (*q, z), (*q, top), (*p, top), PANE)
    rim = top+.8
    m.cap(ring, top if m.detail or tier == 6 else rim, DECK if tier < 6 else STEEL)
    for j, wall in enumerate(m.walls(ring)):
        mid = wall.xy(wall.length/2)
        low = 26.2 if tier == 0 and mid[1] > 13.7 else z
        spans = openings(wall, tier)
        plain = not m.detail and wall.length < 3
        floors = round((top-low)/STOREY)
        if plain:
            wall.panel(wall.length/2, low, wall.length, top-.7-low, BLEND, 0)
            wall.panel(wall.length/2, top-.7, wall.length, 1.5, GRANITE, 0)
        # Piers run the full tier, bands sit a hair behind them.
        s = 0
        for a, b in [] if plain else spans+[(wall.length, wall.length)]:
            if a-s > .02:
                wall.panel((a+s)/2, low, a-s, rim-low, GRANITE, 0)
            s = b
        a, b = spans[0][0]-.05, spans[-1][1]+.05
        for f in range(0 if plain else floors+1):
            line = top-f*STOREY
            lo, hi = max(low, line-.7), min(rim, line+.95)
            if f == 0:
                hi = rim
            wall.panel((a+b)/2, lo, b-a, hi-lo, GRANITE, -.02)
        for i, (a, b) in enumerate(spans):
            wide = b-a
            if m.detail:
                parts = 2 if wide < 3 else round(wide/1.55)
                for k in range(1, parts):
                    wall.panel(a+wide*k/parts, low, .12, top-low, MULLION, -.12)
            for f in range(floors):
                base = top-(f+1)*STOREY+.95
                if tier == 6 and f == 2:
                    wall.panel((a+b)/2, base-.6, wide, 2.95, LOUVRE, -.1)
                    continue
                code = (j*37+i*53+f*29+tier*17+j*f*7+i*f*11) % 101
                parts = max(1, round(wide/2.4))
                k = code % parts
                c, half = a+wide*(k+.5)/parts, wide/parts
                if code < 13:
                    wall.panel(c, base, half, 2.35, ROOM, .03 if plain else -REVEAL+.06)
                elif m.detail and code < 21:
                    wall.panel(c, base+.75, half, 1.6, BLIND, -REVEAL+.06)
    # A raised granite parapet around each terrace.
    if not m.detail and tier < 6:
        return
    inner = inset(ring, .5)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, rim), (*b, rim), (*d, rim), (*c, rim), COPING)
        if m.detail:
            m.quad((*d, top), (*c, top), (*c, rim), (*d, rim), GRANITE)


def lobby(m):
    """The glazed foot of the shaft on the three open sides."""
    m.prism(inset(SHAFT, .55), 0, 10.2, glass("3e5c5b"), cap=False)
    for j, wall in enumerate(m.walls(SHAFT)):
        if wall.xy(wall.length/2)[1] > 13.7:
            continue
        w = wall.length
        if not m.detail and w < 3:
            wall.panel(w/2, 0, w, 10.2, BLEND, 0)
            continue
        for s in (.4, w-.4) if w > 1.5 else (w/2,):
            wall.panel(s, 0, .8, 10.2, GRANITE, 0)
        wall.panel(w/2, 9.1, w, 1.1, GRANITE, -.02)
        if w > 8:
            for i in range(3):
                wall.panel(w*(i+.5)/3, .4, 2.6, 3.1, warm("8f8a70"), -.5)
            if m.detail:
                for i in range(1, 6):
                    wall.panel(w*i/6, 0, .2, 9.1, MULLION, -.4)


def low_block(m, west, south, east, north, height, sides, floors):
    """Ribbon-windowed base over a set-back shopfront."""
    ring = [(west, south), (east, south), (east, north), (west, north)]
    m.prism(inset(ring, 1.9), 0, 6.8, glass("3e5553"), cap=False)
    m.cap(ring[::-1], 6.8, GRANITE)
    m.prism(inset(ring, REVEAL), 6.8, height-1, PANE, cap=False)
    m.cap(ring, height-.8, DECK)
    pitch = (height-1.2-6.8)/floors
    for j, wall in enumerate(m.walls(ring)):
        w = wall.length
        n = max(1, round(w/9.5))
        if j not in sides:
            wall.panel(w/2, 6.8, w, height-6.8, GRANITE, 0)
            continue
        for i in range(n+1):
            s = .6+(w-1.2)*i/n
            wall.panel(s, 6.8, 1.2, height-6.8, GRANITE, 0)
            post = rectangle(*wall.xy(s, -.6), 1, 1, wall.angle)
            m.sides(post, 0, post, 6.8, GRANITE)
        for f in range(floors+1):
            lo = 6.8+f*pitch-(.55 if f else 0)
            hi = 6.8+f*pitch+1.15 if f < floors else height
            wall.panel(w/2, lo, w, hi-lo, GRANITE, -.02)
        for f in range(floors):
            for i in range(n):
                c = .6+(w-1.2)*(i+.5)/n
                span = (w-1.2)/n-1.2
                k = (j*5+f*7+i*11+f*i*3) % 9
                if k < 2:
                    wall.panel(c+(k-.5)*span/2, 6.8+f*pitch+1.15, span/2, pitch-1.7, ROOM, -REVEAL+.06)
                if m.detail:
                    for q in range(1, 3):
                        wall.panel(c-span/2+span*q/3, 6.8+f*pitch+1.1, .12, pitch-1.6, MULLION, -.12)
        for i in range(n):
            c = .6+(w-1.2)*(i+.5)/n
            if (i+j) % 2 == 0:
                wall.panel(c, .5, 3.4, 2.9, warm("8f8a70"), -1.84)
    inner = inset(ring, .55)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, height), (*b, height), (*d, height), (*c, height), COPING)
        if m.detail:
            m.quad((*d, height-.8), (*c, height-.8), (*c, height), (*d, height), GRANITE)


def canopy(m, side, a, b, inner, outer):
    """Sloping glass between the corner blocks. The beam hangs at the edge."""
    def p(s, out, z):
        return (s, -out, z) if side == "s" else (out if side == "e" else -out, s, z)
    q = [p(a, outer, 8.4), p(b, outer, 8.4), p(b, inner, 10.7), p(a, inner, 10.7)]
    if side == "w":
        q = q[::-1]
    m.quad(*q, clear_glass("8fb9b2"))
    m.beam(p(a, outer-.3, 8.2), p(b, outer-.3, 8.2), .42, GRANITE, 4)
    n = 9
    for i in range(n+1):
        s = a+(b-a)*i/n
        if m.detail or i in (0, n):
            m.beam(p(s, outer, 8.35), p(s, inner, 10.65), .13, MULLION, 4)
    if m.detail:
        mid = (inner+outer)/2
        m.beam(p(a, mid, 9.6), p(b, mid, 9.6), .09, MULLION, 4)


def podium(m):
    west, south, east, north = BASE
    m.box(0, (south+north)/2, 0, 62, 75.6, .1, pavers("b9b0a4"), bottom=False)
    low_block(m, west, 13.72, east, north, 26, (1, 2, 3), 5)
    low_block(m, west, south, -15.25, -13.83, 26, (0, 1, 2, 3), 5)
    low_block(m, 15.35, south, east, -13.83, 26, (0, 1, 2, 3), 5)
    canopy(m, "s", -15.25, 15.35, 22.8, 28.8)
    canopy(m, "e", -13.83, 13.72, 25.9, 30.3)
    canopy(m, "w", -13.83, 13.72, 25.9, 30.3)
    # Two low roof wells with pale sloping metal skirts.
    for x, y, w, d, t in ((-12.6, 33.3, 25.5, 13.5, 1.5), (11.6, 35.4, 21, 15.5, 2.3)):
        a = rectangle(x, y, w, d)
        b = rectangle(x, y, w-4.2, d-4.2)
        m.prism(a, 25.2, 25.2+t, standing_seam("b7c0c1"), DECK, b)
    if m.detail:
        for x in (10.2, 12.2, 14.2):
            m.box(x, 40.2, 27.5, 1.2, 2.5, .12, glass("3c4b4b"), bottom=False)
        m.box(-2.2, 29.3, 25.2, 3.2, 3, 2.7, GRANITE, bottom=False)


def equipment(m):
    # Window-cleaning cradle parked on the north terrace, and its curved track.
    if m.detail:
        a, b = inset(STEP5, -1.15), inset(STEP5, -1.5)
        for (p, q), (r, s) in zip(edges(a), edges(b)):
            m.quad((*r, 202.27), (*s, 202.27), (*q, 202.27), (*p, 202.27), metal("857f76"))
    m.box(8.8, 13.9, 202.3, 2.8, 1.4, 2.1, metal("dfe2de"), bottom=False)
    m.beam((8.4, 13.9, 204.7), (1.8, 16.2, 206.6), .24, STEEL, 4)
    # Open steel grillage over the plant room.
    for x, y, w, d in ((0, 10.4, 3.8, 3), (0, -10.4, 3.8, 3), (10.4, 0, 3, 3.8), (-10.4, 0, 3, 3.8)):
        m.box(x, y, 226.2, w, d, .14, BLACK, bottom=False)
    if m.detail:
        for t in (-7.6, -5.4, 5.4, 7.6):
            m.box(t, 0, 226.2, .3, 18.6, .3, LOUVRE, bottom=False)
            m.box(0, t, 226.2, 18.6, .3, .3, LOUVRE, bottom=False)
    m.box(0, 0, 226.2, 8.8, 8.8, 1.0, LOUVRE, top=STEEL, bottom=False)


def mast(m):
    def ring(r):
        return [(r*cos(tau*(i+.5)/8), r*sin(tau*(i+.5)/8)) for i in range(8)]
    foot, tube = ring(4.32), ring(2.43)
    bays = [229.6+(251.6-229.6)*i/6 for i in range(7)]
    for i in range(8):
        k = (i+1) % 8
        m.beam((*foot[i], 227.2), (*tube[i], 229.6), .19, WHITE, 4 if m.detail else 3)
        m.beam((*tube[i], 229.6), (*tube[i], 251.6), .19, WHITE, 4 if m.detail else 3)
        m.wire((*foot[i], 227.2), (*tube[k], 229.6), .1, WHITE)
        m.wire((*foot[k], 227.2), (*tube[i], 229.6), .1, WHITE)
        for a, b in zip(bays, bays[1:]):
            m.wire((*tube[i], a), (*tube[k], b), .1, WHITE)
            m.wire((*tube[k], a), (*tube[i], b), .1, WHITE)
            m.wire((*tube[i], b), (*tube[k], b), .1, WHITE)
    m.column(0, 0, 227.2, .55, 24.4, metal("b9c2c0"), 6, cap=False)
    # Four blank square panels. No lettering or symbol.
    low, high, half = 243.2, 250.6, 3.55
    for i in range(4):
        a = i*pi/2
        x, y = half*sin(a), -half*cos(a)
        m.box(x, y, low, 6.9, .36, high-low, BLACK, a)
        w = m.wall((x+3.3*-cos(a)+.2*sin(a), y+3.3*-sin(a)-.2*cos(a)),
                   (x+3.3*cos(a)+.2*sin(a), y+3.3*sin(a)-.2*cos(a)))
        w.panel(3.3, low+.15, 6.6, high-low-.3, PANEL, .02)
    m.box(0, 0, low+.2, 6.6, 6.6, .2, STEEL)
    m.column(0, 0, 251.6, 2.75, .3, WHITE, 8, phase=pi/8)
    m.column(0, 0, 251.9, 1.55, 1.7, WHITE, 8, phase=pi/8)
    m.column(0, 0, 253.6, .95, 1.1, WHITE, 8, phase=pi/8)
    m.column(0, 0, 254.7, 1.05, .3, WHITE, 8, .2, phase=pi/8)
    for i in range(8 if m.detail else 0):
        x, y = tube[i]
        m.column(x, y, 251.9, .2, .95, WHITE, 6, .1)
    for x, y in ((1.05, 0), (-1.05, 0), (0, 1.05), (0, -1.05)):
        m.box(x, y, 253.75, .3, .3, .45, lit("ff4637"))
    # The survey stops at the lantern, 255 m. The thin rod is estimated.
    m.beam((0, 0, 254.9), (0, 0, 260.9), .11, WHITE, 5, .05)


def build(m):
    podium(m)
    lobby(m)
    for i, (ring, z, top) in enumerate(TIERS):
        storeys(m, ring, z, top, i)
    equipment(m)
    mast(m)
    for x, y in ((0, -26.5), (28, 0), (-28, 0)):
        m.light(x, y, 4, 9, "ffcf95")
    m.light(0, 0, 238, 14, "e4f0ff")
