"""Inspire on 22nd, 2200 Nueces Street · Austin, Texas."""
from math import cos, sin, tau
from art import curtain, glass, lit, metal, pavers, rectangle, warm, water, window

PLACE = dict(name="Inspire on 22nd", at=[-97.7441782, 30.2854162], angle=-4.25,
             group="building", view=[0, -1, 25, 18.35, 50, -62], detail=60,
             anchor=[0, 0, 58], replace=[[0, 0, 4, 4]])

# Survey outline, turned square to the street grid.
W, E, S, N = -18.35, 18.25, -17.55, 17.3
SW = -16.06                  # the street podium stops short of the west lot line
TE, TS = 15.2, -13.9         # tower faces behind the podium terrace
NX, NY = 3.2, 1.1            # inner corner of the pool terrace
SOFFIT, DECK1, RISE = 6.3, 18.7, 2.95
POOL = DECK1+11*RISE
ROOF = POOL+RISE

WHITE, FROST = "e0e3e3", "c9cfd1"
SCREEN, RIB = "8b9397", "a2a9ac"
GREY, BROWN = "6b6e72", "594f4b"
PALE, SEAM = "b1b4b3", "808387"
DARK, TEAL = glass("33444f"), glass("41646c")
LAMPS = [window("565650"), warm("50565a"), window("4d4f50")]

# Strips run left to right as seen from the street. n is a stack of windows.
SOUTH = [("g", 2.2), ("w", .7), ("n", 1), ("g", 2.4), ("n", 1), ("b", 1.6), ("w", .8),
         ("g", 2.6), ("n", 1), ("b", 1.5), ("g", 1.9), ("n", 1), ("b", 2), ("n", 1), ("g", .8)]
EAST = [("b", 1), ("g", 1.4), ("n", .9), ("w", .8), ("g", 3), ("n", .9), ("b", 1.7),
        ("n", .9), ("g", 1.4), ("w", 1.1), ("g", 3)]
NORTH = [("g", 2.8), ("w", .9), ("n", 1), ("b", 1.8), ("g", 2.7), ("n", 1), ("g", 2.4),
         ("w", .8), ("b", 1.9), ("n", 1), ("g", 3.2), ("n", 1), ("w", .8), ("g", 2.6),
         ("n", 1), ("b", 1.9), ("g", 2.9), ("w", .9), ("n", 1), ("g", 1.9)]
WEST = [("g", 2.6), ("w", .8), ("n", 1), ("g", 2.7), ("b", 1.8), ("n", 1), ("g", 2.4),
        ("w", 1.1), ("g", 2.8), ("n", 1), ("b", 2), ("g", 2.5), ("n", 1), ("w", .8),
        ("b", 1.8), ("n", 1), ("g", 2.6), ("w", .8), ("g", 1.4)]
SOUTH_WHITE = [(.65, .95), (2.7, .5), (4.9, .75), (7.4, .5), (9.2, 1.35), (11.2, .45)]
EAST_WHITE = [(.85, 1), (2.3, .45), (4.2, 1.25), (5.9, .45), (7.3, .7), (9, 1.15),
              (10.7, .45), (12.3, .7), (14.1, 1)]
# x is a window, o a blank white panel in the perforated screen.
PUNCH = {"s": "xooxoxxoxoxxxoxxoxxoxx", "e": "xoxxoxoxoxxxxoxxoxxxxox"}


def pane(face, column, floor):
    """The same scattered rooms at both levels of detail."""
    k = (face*41+column*67+floor*29+column*floor*13+floor*floor*7) % 53
    if k < 12:
        return LAMPS[k % 3]
    return TEAL if k % 4 == 0 else DARK


def ribs(m, w, a, b, z, top, tint, step, out):
    if m.detail:
        n = max(1, round((b-a)/step))
        for i in range(n):
            w.panel(a+(i+.5)*(b-a)/n, z, .13, top-z, tint, out)


def cladding(m, w, start, strips, key):
    s, column = start, 0
    end = start+sum(width for _, width in strips)
    for kind, width in strips:
        c = s+width/2
        if kind == "n":
            w.panel(c, DECK1, width, ROOF-DECK1, PALE, .04)
            for j in range(12):
                w.panel(c, DECK1+j*RISE+.62, width-.14, 1.78, pane(key, column, j), .1)
            column += 1
        elif kind == "w":
            w.panel(c, DECK1, width, ROOF-DECK1+.7, WHITE, .16)
        else:
            w.panel(c, DECK1, width, ROOF-DECK1, GREY if kind == "g" else BROWN, .04)
            ribs(m, w, s, s+width, DECK1, ROOF, SEAM if kind == "g" else "6d625d", .5, .1)
        s += width
    # White belts bracket four storeys at a time, with fine joints between.
    for j in range(12):
        if j % 4 == 0:
            w.panel((start+end)/2, DECK1+j*RISE, end-start, .3, WHITE, .2)
        elif m.detail:
            w.panel((start+end)/2, DECK1+j*RISE, end-start, .09, PALE, .13)


def white_bay(m, w, start, length, openings, key):
    ribs(m, w, start, start+length, DECK1, POOL, FROST, .75, .05)
    for i, (s, width) in enumerate(openings):
        for j in range(11):
            w.panel(start+s, DECK1+j*RISE+.3, width, 2.36, pane(key, i, j), .1)
    if m.detail:
        for j in range(12):
            w.panel(start+length/2, DECK1+j*RISE, length, .17, WHITE, .15)


def screen(m, w, pattern, key, a=0):
    """Perforated metal over four residential floors."""
    ribs(m, w, a, w.length, SOFFIT, DECK1, RIB, .56, .04)
    step = (w.length-a-.7)/len(pattern)
    for i, kind in enumerate(pattern):
        c = a+.35+(i+.5)*step
        for j in range(4):
            z = SOFFIT+1.02+j*RISE
            if kind == "x":
                if m.detail:
                    w.panel(c, z-.1, .99, 2.02, WHITE, .09)
                w.panel(c, z, .8, 1.82, pane(key, i, j), .14)
            else:
                w.panel(c, z, .92, 1.82, WHITE, .09)
    if m.detail:
        for j in range(1, 5):
            w.panel((a+w.length)/2, SOFFIT-.12+j*RISE, w.length-a, .07, RIB, .075)


def shopfront(m, w, a, b, lean, count, glow=()):
    """Two-storey glazing in an opening with one canted white jamb."""
    z, top, out = .2, SOFFIT-.25, .1
    p, q = a+max(0, lean), b+min(0, lean)
    m.quad(w.pt(a, z, out), w.pt(b, z, out), w.pt(q, top, out), w.pt(p, top, out), TEAL)
    step = (q-p)/count
    for i in range(count):
        c = p+(i+.5)*step
        for j in (0, 1):
            if (i, j) in glow:
                w.panel(c, z+.12+j*2.95, step-.14, 2.62, window("6f6a5c"), .16)
        if m.detail and i:
            w.panel(p+i*step, z, .1, top-z, WHITE, .21)
    if m.detail:
        w.panel((p+q)/2, z+2.86, q-p, .18, FROST, .21)
    for u, v in ((a, p), (b, q)):
        m.beam(w.pt(u, 0, .16), w.pt(v, top, .16), .13, WHITE, 4)
    w.box((p+q)/2, top, q-p+.3, .3, .2, WHITE, .12)


def podium(m):
    m.prism([(SW, S), (13.7, S), (13.7, S+1.1), (E-1.1, S+1.1), (E-1.1, -13), (E, -13),
             (E, N), (W, N), (W, TS), (SW, TS)], -2.6, SOFFIT, SCREEN, cap=False)
    body = [(SW, S), (E, S), (E, N), (W, N), (W, TS), (SW, TS)]
    m.prism(body, SOFFIT, DECK1, SCREEN, cap="d9dad6", bottom=True)
    south, east, north, west = [m.wall(a, b) for a, b in
        (((SW, S), (E, S)), ((E, S), (E, N)), ((E, N), (W, N)), ((W, N), (W, TS)))]
    screen(m, south, PUNCH["s"], 1)
    screen(m, east, PUNCH["e"], 2)
    # Openings toward the side lots are fewer and are an estimate.
    screen(m, north, "xoxoxxoxxoxoxxox", 3)
    screen(m, west, "xoxxoxoxxoxxox", 4)
    # Parapet with the lit cove on the two street fronts.
    for w in (south, east):
        c = w.length/2
        w.box(c, DECK1, w.length, .3, .5, WHITE, -.15)
        w.panel(c, DECK1+.31, w.length, .13, lit("ffdfa8"), .06)
        w.panel(c, SOFFIT-.02, w.length, .13, lit("ffd592"), .1)

    # 22nd Street: broad worship hall windows, then the numbered door.
    shopfront(m, south, 2.4, 10.7, .55, 6, {(1, 0), (2, 0), (4, 1)})
    shopfront(m, south, 14.8, 19.7, 0, 3, {(0, 0), (1, 1)})
    shopfront(m, south, 21.8, 25.2, .5, 2, {(1, 0)})
    shopfront(m, south, 26.8, 28.9, -.4, 1)
    # Glass lobby tucked below the corner.
    for w, n, glow in ((m.wall((13.7, S+1.1), (E-1.1, S+1.1)), 3, {(0, 0), (2, 1)}),
                       (m.wall((E-1.1, S+1.1), (E-1.1, -13)), 3, {(1, 0), (2, 0), (0, 1)})):
        shopfront(m, w, .12, w.length-.12, 0, n, glow)
    # Nueces Street: entry hall in the middle, garage at the north end.
    shopfront(m, east, 6.2, 9, .4, 2, {(0, 1)})
    shopfront(m, east, 11.2, 21.2, .6, 7, {(0, 0), (1, 0), (3, 0), (4, 0), (5, 1), (2, 1)})
    shopfront(m, east, 31, 33.2, -.35, 1)
    east.panel(26, .1, 7.2, SOFFIT-.4, FROST, .08)
    east.panel(26, .1, 6.4, 3.3, glass("292e31"), .13)
    east.panel(26, 3.75, 6.4, 1.7, TEAL, .13)
    if m.detail:
        for i in range(1, 9):
            east.panel(22.8+i*.71, 3.75, .1, 1.7, WHITE, .18)
        for x in (23.85, 24.95):
            south.panel(x, .15, .92, 2.35, WHITE, .24)
            south.panel(x, .32, .7, 2, DARK, .29)
        for x in (15.4, 16.6):
            east.panel(x, .15, 1.05, 2.45, WHITE, .24)
            east.panel(x, .32, .82, 2.05, TEAL, .29)
    # A blank round sign marks the residents' door.
    hub, n = 12.7, 18 if m.detail else 8
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        m.tri(east.pt(hub, 4.6, .75), east.pt(hub+.85*cos(a), 4.6+.85*sin(a), .75),
              east.pt(hub+.85*cos(b), 4.6+.85*sin(b), .75), lit("fff4df"))
    m.light(*south.xy(6.5, 1.2), 3.2, 6.5, "ffcf8f")
    m.light(*south.xy(23.5, 1.2), 3, 5, "ffcf8f")
    m.light(*east.xy(16, 1.2), 3.2, 7.5, "ffcf8f")
    m.light(*east.xy(26, 1.2), 3, 4.5, "fff0d2")


def tower(m):
    m.prism([(W, TS), (TE, TS), (TE, N), (W, N)], DECK1, POOL, WHITE, cap=False)
    upper = [(W, TS), (NX, TS), (NX, NY), (TE, NY), (TE, N), (W, N)]
    m.prism(upper, POOL, ROOF, WHITE, cap="dedfdb")
    south, east, north, west = [m.wall(a, b) for a, b in
        (((W, TS), (TE, TS)), ((TE, TS), (TE, N)), ((TE, N), (W, N)), ((W, N), (W, TS)))]
    cladding(m, south, 0, SOUTH, 5)
    white_bay(m, south, NX-W, TE-NX, SOUTH_WHITE, 6)
    white_bay(m, east, 0, NY-TS, EAST_WHITE, 7)
    cladding(m, east, NY-TS, EAST, 8)
    cladding(m, north, 0, NORTH, 9)
    cladding(m, west, 0, WEST, 10)
    for w in m.walls(upper):
        w.box(w.length/2, ROOF, w.length, .3, .7, WHITE, -.15)


def terrace(m):
    cx, cy = (NX+TE)/2, (NY+TS)/2
    m.cap([(NX, TS), (TE, TS), (TE, NY), (NX, NY)], POOL, pavers("d8cdb9"))
    m.box(10, -8.6, POOL, 7.6, 6.2, .42, "ece9df", top=water("55bfcf"), bottom=False)
    # Club room and gym doors open onto the deck.
    for w, bays, on in ((m.wall((NX, TS), (NX, NY)), 5, (1, 3)),
                        (m.wall((NX, NY), (TE, NY)), 4, (0, 2))):
        # Reversed walls face the terrace.
        step = w.length/bays
        for i in range(bays):
            w.panel((i+.5)*step, POOL+.1, step-.7, 2.4,
                    window("6f6a5c") if i in on else TEAL, .07)
    for a, b in (((NX, TS), (TE, TS)), ((TE, TS), (TE, NY))):
        w = m.wall(a, b)
        w.box(w.length/2, POOL, w.length, .18, 1.1, glass("9fc0c6"), -.12)
        w.panel(w.length/2, POOL-.12, w.length, .24, WHITE, .2)
        w.panel(w.length/2, POOL+.02, w.length, .1, lit("ffe2b0"), .24)
    # Open white steel canopy with slats set on the diagonal.
    z = 56.1
    x0, x1, y0, y1 = NX+.2, TE-.2, TS+.2, NY-.2
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for i in range(4):
        m.beam((*ring[i], z), (*ring[(i+1) % 4], z), .13, WHITE, 4)
    for x, y in ((x0, y0), (cx, y0), (x1, y0), (x1, cy), (x1, y1)):
        m.beam((x, y, POOL), (x, y, z), .1, WHITE, 4)
    count = 13 if m.detail else 7
    for i in range(1, count):
        # Clip x + y = constant to the canopy rectangle.
        q = x0+y0+(x1-x0+y1-y0)*i/count
        a = (min(x1, q-y0), q-min(x1, q-y0))
        b = (max(x0, q-y1), q-max(x0, q-y1))
        m.beam((*a, z), (*b, z), .07, WHITE, 4)
    for x, y in ((x0, y0), (cx, y0), (x1, y0), (x1, cy), (x1, y1)):
        m.light(x, y, z-.2, 1.3, "ffe4b4", True)
    m.light(cx, cy, POOL+2, 8, "ffdca4")
    m.light(10, -8.6, POOL+.9, 5, "7fe3ee")
    if m.detail:
        for i in range(5):
            m.box(5, TS+2+i*1.5, POOL, 1.9, .65, .38, "4b5157", bottom=False)
        for i in range(4):
            m.box(7+i*1.9, TS+1.05, POOL, .6, .95, .5, "e4c65b", bottom=False)
        m.box(12.6, NY-1.5, POOL, 3.6, .8, 1, "c9c3b7", bottom=False)


def rooftop(m):
    """Lift core, screened plant and ranks of small condensers."""
    m.box(2.2, 6.2, ROOF, 11.5, 9, 56.9-ROOF, "e8e8e4", top="d3d4d0", bottom=False)
    m.box(-.6, -4.1, ROOF, 6.2, 5.2, 1.9, metal("c9cdce"), top="a4a9aa", bottom=False)
    fans = metal("3b4147")
    ranks = [(-15.3, -9.5, 3, 7), (-10.4, -9.5, 3, 7), (-15.3, 4, 3, 8), (-10.4, 5, 3, 7),
             (11.6, 5.5, 3, 3), (11.6, 12.3, 3, 4)]
    for x, y, nx, ny in ranks:
        if m.detail:
            for i in range(nx):
                for j in range(ny):
                    m.box(x+(i-(nx-1)/2)*1.25, y+(j-(ny-1)/2)*1.3, ROOF+.25, .92, .92, 1.05,
                          fans, bottom=False)
        else:
            m.box(x, y, ROOF, nx*1.25-.3, ny*1.3-.3, 1.2, metal("666c70"), bottom=False)
    if m.detail:
        for x in (-1, 2, 5):
            m.column(x, 8, 56.9, .4, .45, "b9bdbe", 8)
        for x in (-2.1, .9):
            m.column(x, -4.1, ROOF+1.9, .95, .25, "555d61", 10)
        for y in (3.4, 8.8):
            m.box(9.3, y, ROOF, .8, 2.6, .8, metal("aeb5b7"), bottom=False)


def street(m):
    """Four planters along 22nd and two young trees on Nueces."""
    for x in (-12.9, -5.1, 3.1, 11.1):
        m.box(x, S-2.85, -.6, 2.7, 2, 1.35, "c5c0b6", top="6a5846", bottom=False)
        m.tree(x, S-2.85, .7, 4.8, "oak")
    for y in (-9.5, -3.2):
        m.tree(E+2.2, y, 0, 4.4, "oak")


def build(m):
    podium(m)
    tower(m)
    terrace(m)
    rooftop(m)
    street(m)
