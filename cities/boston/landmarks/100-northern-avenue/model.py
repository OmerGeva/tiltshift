"""100 Northern Avenue, a 17-storey office slab on Fan Pier.

A dark, trapezoidal slab rises between two paler glass bays. The bays widen
toward the harbor and stop at terraces below the slab's blank crown. Outline
and levels come from the city survey and airborne lidar. The facade grid,
storefronts and rooftop machinery are an original simplification.
"""
from art import glass, lit, metal, warm, window

# The slab, counterclockwise from its south corner on Northern Avenue.
S, E, N, W = (6.3, -39.4), (31.8, 20.3), (8.5, 34.7), (-36.7, -12.4)
# The harbor face of the slab stands slightly proud of the glass under it.
E1, N1 = (31.98, 20.6), (8.68, 35.0)
# East bay, west bay. The first and last points touch the slab.
EAST = [(9.25, -32.5), (10.4, -33.0), (38.0, 16.5), E]
WEST = [N, (2.7, 38.3), (-31.5, -5.3), (-30.7, -6.2)]
FOOT = [S, *EAST[:3], *WEST[1:], W]

PLACE = dict(name="100 Northern Avenue", at=[-71.0435122, 42.3523229], angle=0,
             group="tower", order=60, view=[0, 0, 35, 17.35, 62, 168], detail=60,
             replace=[[(5.6, -37.6), (30.4, 19.8), (8.4, 33.2), (-35, -12)]])

STREET, STOREY, FRAME, TERRACE = 6.0, 3.87, 21.48, 64.05
ROOF, CROWN = 68.95, 74.2
FLOORS = [STREET+STOREY*i for i in range(15)]

DARK = glass("3f5775")
PALE = glass("7093ae")
BLANK = glass("34465f")
SHOP = glass("33454f")
PANE = glass("a3bfd0")
SLATE = glass("546d8a")
# Daytime tints match the wall. Rooms only stand out after dark.
DARK_ROOMS = (warm("455d7b"), lit("4a6484"), window("455d7b"), warm("455d7b"))
PALE_ROOMS = (lit("5f7f9b"), warm("6d8fa9"), lit("5f7f9b"), window("6d8fa9"))
SILL = metal("8b9cad")
LINE = metal("31475c")
TRIM = metal("a9b7c2")
STEEL = metal("9fa7aa")
FASCIA = metal("4a555e")
DECK = "8f918d"
MEMBRANE = "d2d4d0"


def rooms(i, j, seed):
    """A fixed pattern of occupied offices, two window modules wide."""
    k = ((i+3)*7919 ^ (j+5)*10473 ^ (seed+2)*15013)*2654435761 >> 7
    # Teams tend to work late together, so some floors are busier.
    busy = 30 if (j*5+seed*3) % 7 in (1, 4) else 13
    return k % 101 < busy, (k >> 9) % 4


def grid(m, a, b, z, top, sill, line, pane, lights, step, seed, tall=.3):
    """Floor lines and occupied rooms at both scales, fine panes up close."""
    w = m.wall(a, b)
    levels = [f for f in [*FLOORS, TERRACE] if z-.01 <= f < top-.5]
    for f in levels:
        w.panel(w.length/2, f, w.length, tall, sill, .085)
    count = max(2, 2*round(w.length/step/2))
    if w.length < 2:
        return
    pitch = w.length/count
    for j, f in enumerate(levels):
        for i in range(count//2):
            on, tint = rooms(i, j, seed)
            if on:
                w.panel((2*i+1)*pitch, f+tall+.25, 2*pitch-.3, STOREY-tall-.75, lights[tint], .035)
        if not m.detail:
            continue
        # One narrow pale pane per second module drifts from floor to floor.
        for i in range((j+seed) % 2, count, 2):
            if rooms(i//2, j, seed)[0]:
                continue
            s = (i+(.24, .7, .47)[(j*2+i+seed) % 3])*pitch
            w.panel(s, f+tall, .42, min(STOREY, top-f)-tall, pane, .035)
    if m.detail:
        for i in range(1, count):
            w.panel(i*pitch, z, .1, top-z, line, .06)


def glazing(m):
    base = [S, E, N, W]
    upper = [S, E1, N1, W]
    for i, (a, b) in enumerate(zip(base, base[1:]+base[:1])):
        w = m.wall(a, b)
        z = FRAME if i == 1 else STREET
        if i == 1:
            w.panel(w.length/2, STREET, w.length, FRAME-STREET, PALE, 0)
            grid(m, a, b, STREET, FRAME, LINE, LINE, PANE, PALE_ROOMS, 1.55, 1, .2)
        a, b = upper[i], upper[(i+1) % 4]
        w = m.wall(a, b)
        # The bays cover most of the long sides, up to the terrace.
        for low, high, u, v in {
                0: ((STREET, TERRACE, 0, 7.45), (TERRACE, ROOF, 0, w.length)),
                3: ((STREET, ROOF, 0, w.length),),
                1: ((FRAME, ROOF, 0, w.length),),
                2: ((STREET, TERRACE, w.length-8.6, w.length),
                    (TERRACE, ROOF, 0, w.length))}[i]:
            w.panel((u+v)/2, low, v-u, high-low, DARK, 0)
            grid(m, w.xy(u), w.xy(v), low, high, SILL, LINE, SLATE, DARK_ROOMS, 1.85, i)
        w.panel(w.length/2, ROOF, w.length, CROWN-ROOF, BLANK, 0)
        w.panel(w.length/2, ROOF, w.length, .16, LINE, .06)
        w.panel(w.length/2, 71.55, w.length, .1, LINE, .06)
        if m.detail:
            n = round(w.length/3.1)
            for j in range(1, n):
                w.panel(w.length*j/n, ROOF, .09, CROWN-ROOF, LINE, .05)
    # A bright reveal outlines the foot and edges of the harbor frame.
    m.quad((*N, FRAME), (*N1, FRAME), (*E1, FRAME), (*E, FRAME), FASCIA)
    w = m.wall(E1, N1)
    w.panel(w.length/2, FRAME-.12, w.length, .34, TRIM, .1)
    for s in (.12, w.length-.12):
        w.panel(s, FRAME, .24, TERRACE-FRAME, TRIM, .1)


def bays(m):
    for k, ring in enumerate((EAST, WEST)):
        for i, (a, b) in enumerate(zip(ring, ring[1:])):
            w = m.wall(a, b)
            w.panel(w.length/2, STREET, w.length, TERRACE-STREET, PALE, 0)
            grid(m, a, b, STREET, TERRACE, LINE, LINE, PANE, PALE_ROOMS, 1.55, 3*k+i+4, .2)
            w.box(w.length/2, TERRACE, w.length, .3, .22, TRIM, -.15)
            if m.detail:
                m.beam(w.pt(0, TERRACE+1.15, -.15), w.pt(w.length, TERRACE+1.15, -.15), .045, TRIM, 4)
                n = max(1, round(w.length/2.9))
                for j in range(n+1):
                    w.box(w.length*j/n, TERRACE+.22, .07, .07, .93, TRIM, -.15)
        m.cap(ring, TERRACE, DECK)
    if m.detail:
        # Long planting beds sit against the slab on the eastern terrace.
        for s, length in ((35, 17), (54.5, 13)):
            w = m.wall(S, E)
            w.box(s, TERRACE+.02, length, .95, .34, "786c55", .75, "7b7c57")


def street(m):
    for k, (a, b) in enumerate(zip(FOOT, FOOT[1:]+FOOT[:1])):
        w = m.wall(a, b)
        w.panel(w.length/2, -1.5, w.length, STREET+1.5, SHOP, 0)
        w.box(w.length/2, 5.05, w.length+.1, .3, .95, FASCIA, .08)
        if w.length < 4:
            continue
        n = max(1, round(w.length/5.8))
        pitch = w.length/n
        for i in range(n+1):
            w.box(i*pitch, -1.5, .5, .24, 6.55, FASCIA, .06)
        for i in range(n):
            if (i*3+k*2) % 7 in (0, 3):
                w.panel((i+.5)*pitch, .75, 2.1, 3.1, warm("8a7a62"), .06)
            if m.detail:
                w.panel((i+.5)*pitch, 0, .09, 5.05, TRIM, .09)
                w.panel((i+.5)*pitch, 3.95, pitch-.5, .1, TRIM, .09)
    # Main door on Northern Avenue, below a thin canopy.
    w = m.wall(W, S)
    w.box(w.length*.5, 4.2, 9.4, 2.1, .24, TRIM, 1.1)


def roof(m):
    inner = [(5.9, -38.2), (30.8, 20.0), (8.5, 33.7), (-35.2, -12.1)]
    rim = [S, E1, N1, W]
    m.cap(inner, ROOF, "c9cbc6")
    for (a, b), (c, d) in zip(zip(rim, rim[1:]+rim[:1]), zip(inner, inner[1:]+inner[:1])):
        m.quad((*a, CROWN), (*b, CROWN), (*d, CROWN), (*c, CROWN), STEEL)
        m.quad((*d, ROOF), (*c, ROOF), (*c, CROWN), (*d, CROWN), "8d979e")
    # The white mechanical penthouse spans between the two long parapets.
    m.prism([(-23.4, .3), (3.3, -16.5), (7.9, -8.8), (16.2, -14), (24.1, 4.4), (-3.3, 21.3)],
            ROOF, 73.8, "b9c0c2", MEMBRANE)
    angle = -.545
    # Harbor-side air handler and two banks of condensers.
    m.box(12.05, 23.25, ROOF, 12.75, 7.05, 4.75, STEEL, angle, "bdc5c8")
    for x, y, d in ((24.5, 15.45, 6.55), (21.1, 18.6, 5.9)):
        m.box(x, y, ROOF+.45, 2.15, d, 2.7, "b2b9ba", -.465, "cbd0cf")
        if m.detail:
            # Follow the unit's long axis, two fans abreast.
            for i in range(6):
                t = (i-2.5)*d/6.2
                for r in (-.52, .52):
                    u, v = r*.894+t*.448, t*.894-r*.448
                    m.column(x+u, y+v, ROOF+3.15, .4, .12, "4f5859", 8)
    # Four paired cooling cells face Northern Avenue.
    for x, y in ((-23.5, -9.55), (-17.55, -13.4), (-11.3, -17.45), (-5.0, -21.4)):
        m.box(x, y, ROOF, 5.2, 4.45, 4.35, STEEL, angle, "87959f")
        if m.detail:
            for r in (-1.27, 1.27):
                m.box(x+r*.855, y-r*.518, 73.3, 2.2, 3.75, .13, "56636d", angle, bottom=False)
    for x, y, w, d, h, tint in ((-8.75, -10.6, 6.25, 2.8, 3.65, "c5c9c6"),
                                (7.8, -15.2, 3.4, 9.35, 2.85, STEEL),
                                (9.8, 14.85, 7.7, 2.7, 2.85, "c5c9c6"),
                                (4.5, 19.65, 3.2, 5.0, 2.05, "aeb5b5")):
        m.box(x, y, ROOF, w, d, h, tint, -.55 if w > d else -.5)
    if m.detail:
        m.box(4.5, -24, ROOF, 1.9, 1.9, 1.1, "6d6355", angle)
        for x, y in ((12.2, -2.4), (15.3, -4.2), (13.7, 1.5), (17, -.4)):
            m.column(x, y, 73.8, .22, .75, STEEL, 7)
        # Low ducts crossing the penthouse roof.
        m.box(2.6, 5.2, 73.8, 8.6, .8, .5, "aeb4b2", angle)
        m.box(5.5, .2, 73.8, .8, 7.6, .5, "aeb4b2", angle)


def build(m):
    street(m)
    glazing(m)
    bays(m)
    roof(m)
