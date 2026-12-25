"""Kohinoor Square's office tower. One corner facet pinches, then opens to the sky."""
from math import hypot
from art import curtain, glass, glow, metal, rectangle, warm

W, D = 50, 40            # five and four 9.5 m column bays, plus slab edges
BASE, ROOF, TOP = 28, 197, 203
FLOORS = 43
STOREY = (ROOF-BASE)/FLOORS
BAND = 22                # plant and refuge storey at mid height
CUT = 1.7                # the three plain corners
# Height, then how far the southwest facet runs along the south and west fronts.
FACET = [(0, 6.6, 6.6), (BASE, 6.6, 6.6), (62, 3.4, 3.4), (104, 3.9, 4.3), (TOP, 9.4, 11.2)]

PLACE = dict(name="Kohinoor Square", at=[72.84154, 19.02514], group="tower", angle=-7,
             view=[0, 0, 92, 17.25, 63, 38], detail=42,
             replace=[[(-W/2, -D/2), (W/2, -D/2), (W/2, D/2), (-W/2, D/2)]],
             lot=dict(ground=[-W/2-.6, -D/2-.6, W/2+.6, D/2+.6], surface="plaza"))

BLUE = curtain("6f93a8")
LOBBY = curtain("4a6470")
CORNER = glass("527890")
SILVER = glass("b4c6d0")
DEEP = glass("49687c")
SPANDREL = metal("a9bac3")
FRAME = metal("e3e9ea")
EDGE = glow("dbe8ec")
LOUVRE = metal("4b5960")
DECK = "a5a8a5"


def ring(z, inset=0):
    for (a, s0, w0), (b, s1, w1) in zip(FACET, FACET[1:]):
        if z <= b:
            t = (z-a)/(b-a)
            s, w = s0+(s1-s0)*t, w0+(w1-w0)*t
            break
    x, y, c = W/2-inset, D/2-inset, CUT
    return [(-x+s, -y), (x-c, -y), (x, -y+c), (x, y-c), (x-c, y), (-x+c, y), (-x, y-c), (-x, -y+w)]


def on(face, t, z, out):
    """A point on a facet, t from 0 to 1 across it."""
    r = ring(z)
    (ax, ay), (bx, by) = r[face], r[(face+1) % 8]
    n = hypot(bx-ax, by-ay)
    return (ax+(bx-ax)*t+(by-ay)/n*out, ay+(by-ay)*t-(bx-ax)/n*out, z)


def pane(m, face, a, b, lo, hi, tint, out):
    m.quad(on(face, a, lo, out), on(face, b, lo, out), on(face, b, hi, out), on(face, a, hi, out), tint)


def skin(m):
    levels = [z for z, *_ in FACET]
    for lo, hi in zip(levels, levels[1:]):
        a, b = ring(lo), ring(hi)
        for f in range(8):
            g = (f+1) % 8
            # Rooms light the four broad fronts. Corner facets stay dark glass.
            tint = CORNER if f % 2 else LOBBY if hi == BASE else BLUE
            m.quad((*a[f], lo), (*a[g], lo), (*b[g], hi), (*b[f], hi), tint)
    for k in range(1, FLOORS):
        q = (k*7+k*k) % 17
        if q < 5 and k != BAND:
            t = .06 if q % 2 else .53
            pane(m, 7, t, t+.4, BASE+k*STOREY+.8, BASE+(k+1)*STOREY-.2, warm("63849a"), .09)
    z = BASE+BAND*STOREY
    for f in range(8):
        pane(m, f, 0, 1, z, z+STOREY, LOUVRE, .16)
    # White lines trace every fold, the bent southwest pair most strongly.
    for i in range(8):
        for lo, hi in zip(levels[1:], levels[2:]):
            a, b = ring(lo, -.12)[i], ring(hi, -.12)[i]
            m.beam((*a, lo), (*b, hi), .42 if i in (0, 7) else .24, EDGE if i in (0, 7) else FRAME, 4)


def bays(m):
    """Alternating clear and silvered units, with a pale line at each slab."""
    for k in range(FLOORS):
        z = BASE+k*STOREY
        if k == BAND:
            continue
        for f in range(8):
            pane(m, f, 0, 1, z, z+.62, SPANDREL, .07)
        for f in (0, 2, 4, 6):
            n = 28 if f in (0, 4) else 22
            for i in range(n):
                q = (i*7+k*11+(i*k) % 5+f*3) % 13
                if q < 4:
                    pane(m, f, i/n+.004, (i+1)/n-.004, z+.72, z+STOREY-.12, SILVER if q < 3 else DEEP, .06)
    for f in (0, 2, 4, 6):
        n = 14 if f in (0, 4) else 11
        for i in range(1, n):
            for lo, hi in ((BASE, 62), (62, 104), (104, TOP)):
                m.wire(on(f, i/n, lo, .1), on(f, i/n, hi, .1), .07, SPANDREL)


def base(m):
    for z in (5.6, 11.2, 16.8, 22.4, BASE):
        for f in range(8):
            pane(m, f, 0, 1, z-.45, z+.35, SPANDREL, .14)
    for f in (0, 2, 4, 6):
        n = 10 if f in (0, 4) else 8
        for i in range(n+1):
            x, y, _ = on(f, i/n, 0, .1)
            if m.detail:
                m.box(x, y, 0, .34, .34, BASE, FRAME, bottom=False)
    m.box(4, -D/2-.35, 5.1, 17, 1.1, .5, FRAME)
    if m.detail:
        for i in range(5):
            pane(m, 0, .36+i*.075, .425+i*.075, .3, 4.7, warm("83827a"), .12)


def crown(m):
    """A glazed screen stands above the roof deck and hides most of the plant."""
    m.cap(ring(ROOF, .5), ROOF, DECK)
    inner_lo, inner_hi, outer = ring(ROOF, .5), ring(TOP, .5), ring(TOP)
    for i in range(8):
        j = (i+1) % 8
        m.quad((*inner_lo[j], ROOF), (*inner_lo[i], ROOF), (*inner_hi[i], TOP), (*inner_hi[j], TOP), LOUVRE)
        m.quad((*outer[i], TOP), (*outer[j], TOP), (*inner_hi[j], TOP), (*inner_hi[i], TOP), FRAME)
        pane(m, i, 0, 1, TOP-.7, TOP, EDGE, .13)
    m.box(1, 1, ROOF, 27, 15, 3.6, "8f9695", top="b4b7b3", bottom=False)
    m.box(-5, 1, ROOF+3.6, 9, 8, 1.4, "7b8586", bottom=False)
    if m.detail:
        for x in (4, 8.4, 12.8):
            m.column(x, 1, ROOF+3.6, 1.6, 1, LOUVRE, 12)
        for x in (-12, 0, 12):
            m.box(x, -13, ROOF, 5, 3, 2, "9ba3a3", bottom=False)
        m.box(17, 13, ROOF, 3, 2.4, 2.4, FRAME, bottom=False)
        m.beam((17, 13, ROOF+2.4), (9, 14.5, ROOF+4.6), .22, FRAME, 4)


def build(m):
    skin(m)
    base(m)
    crown(m)
    if m.detail:
        bays(m)
    else:
        for k in range(0, FLOORS, 3):
            if k != 21:
                for f in range(8):
                    z = BASE+k*STOREY
                    pane(m, f, 0, 1, z, z+.9, SPANDREL, .07)
                # Merged dark glass keeps the night brightness close to the full version.
                for j in range(3):
                    if k+j < FLOORS:
                        for f in (0, 2, 4, 6):
                            pane(m, f, 0, 1, z+j*STOREY+1, z+j*STOREY+2.3, DEEP, .05)
