"""Broad Contemporary Art Museum at LACMA, Renzo Piano Building Workshop, 2008.

Two blank travertine wings flank a glazed core. Wilshire Boulevard lies on the
negative Y side, the red escalator and stairs on the positive Y side. The
origin is midway between the wings. Plan and heights follow the federal lidar.
"""
from math import hypot

from art import (ashlar, clear_glass, glass, metal, standing_seam, warm)

WEST = (-31.5, -7.15)              # wing walls
EAST = (7.15, 31.5)
SOUTH, NORTH = -21.3, 16.1
CORE_S, CORE_N = -16.2, 9.75

PLACE = dict(
    name="Broad Contemporary Art Museum",
    at=[-118.35989040, 34.06322025],
    angle=-7.75,
    group="attraction",
    view=[1, 7, 10, 18.85, 57, 207],
    detail=66,
    replace=[[(-31.5, -21.3), (-7.15, -21.3), (-7.15, -16.2), (7.15, -16.2), (7.15, -21.3),
              (31.5, -21.3), (31.5, 16.1), (7.15, 16.1), (7.15, 9.75), (-7.15, 9.75),
              (-7.15, 16.1), (-31.5, 16.1)],
             # The steel in the garden: bridge, escalator, stairs and covered walk.
             [(-2.3, 9.9), (2.3, 9.9), (2.3, 19.3), (34.4, 19.3), (34.4, 22.7), (2.3, 22.7),
              (2.3, 25.2), (44.9, 25.2), (44.9, 30.9), (-39.2, 30.9), (-39.2, 25.2),
              (-15.1, 25.2), (-15.1, 19.3), (-2.3, 19.3)]],
    lot=dict(ground=[[-35.6, -24.6], [35.6, -24.6], [35.6, 24.4], [45.6, 24.4], [45.6, 31.6],
                     [-39.9, 31.6], [-39.9, 24.4], [-35.6, 24.4]],
             surface="lawn"),
)

STONE = ashlar("e0d6c5")
COPING = "e6dfd2"
ROOF = "d9dbd9"
WHITE = standing_seam("eef0ee")
SHADE = "c9cdcd"
CLERE = glass("5d6d78")
RED = metal("cf2430")
SOFFIT = "e4e2da"
GREY = metal("aeb4b6")
DECK = "a9a9a4"
LOUVER = metal("3e4b60")
SLAT = metal("5b6980")
PANE = glass("4f6a7c")
LIT = warm("6d8290")
DARK = glass("2c343b")
DUCT = metal("c5cacb")
PATH = "b9b5aa"

PITCH = 3.062                      # tooth spacing, ten to a wing
TIP = -14.12
L2, L3 = 8.2, 15.5                 # upper gallery floors


def ramp(m, p, q, width, thick, tint, top=None):
    """A straight slab between two centre points, given at its upper face."""
    (x, y, z), (u, v, w) = p, q
    n = hypot(u-x, v-y)
    a, b = -(v-y)/n*width/2, (u-x)/n*width/2
    up = [(x-a, y-b, z), (u-a, v-b, w), (u+a, v+b, w), (x+a, y+b, z)]
    low = [(i, j, k-thick) for i, j, k in up]
    m.quad(*up, top or tint)
    m.quad(*low[::-1], tint)
    for i in range(4):
        j = (i+1) % 4
        m.quad(low[i], low[j], up[j], up[i], tint)


def shift(p, q, d, lift=0):
    """The same run moved sideways to its left by d and raised by lift."""
    n = hypot(q[0]-p[0], q[1]-p[1])
    a, b = -(q[1]-p[1])/n*d, (q[0]-p[0])/n*d
    return (p[0]+a, p[1]+b, p[2]+lift), (q[0]+a, q[1]+b, q[2]+lift)


def rail(m, p, q):
    """Grey tube guard: four lines and posts close up, the top line far away."""
    at = lambda t, h: tuple(i+(j-i)*t for i, j in zip(p, q))[:2] + (p[2]+(q[2]-p[2])*t+h,)
    for h in ((1.08, .82, .56, .3) if m.detail else (1.08,)):
        m.wire(at(0, h), at(1, h), .035 if h > 1 else .018, GREY)
    if m.detail:
        k = max(1, round(hypot(q[0]-p[0], q[1]-p[1])/1.7))
        for i in range(k+1):
            m.wire(at(i/k, -.05), at(i/k, 1.08), .028, GREY)


def flight(m, p, q, width=1.7):
    ramp(m, p, q, width-.3, .16, DECK)
    for d in (-width/2+.08, width/2-.08):
        ramp(m, *shift(p, q, d, .1), .15, .46, RED)
        rail(m, *shift(p, q, d))
    if m.detail:                   # tread edges
        n = max(2, round(abs(q[2]-p[2])/.36))
        dx, dy = (q[0]-p[0])/n, (q[1]-p[1])/n
        for i in range(n):
            t = (i+.5)/n
            x, y, z = (a+(b-a)*t for a, b in zip(p, q))
            w, d = (.09, width-.36) if abs(dx) > abs(dy) else (width-.36, .09)
            m.box(x, y, z+.01, w, d, .05, "d2d2cc", bottom=False)


def landing(m, w, s, e, n, z, guards=""):
    """A steel deck with a red rim. Guards name the railed sides."""
    x, y = (w+e)/2, (s+n)/2
    m.box(x, y, z-.42, e-w, n-s, .42, RED, top=DECK)
    line = dict(S=((w, s), (e, s)), N=((w, n), (e, n)), W=((w, s), (w, n)), E=((e, s), (e, n)))
    for g in guards:
        a, b = line[g]
        rail(m, (*a, z), (*b, z))


def post(m, x, y, top, z=0, size=.34):
    m.box(x, y, z, size, size, top-z, RED, bottom=False)


def canopy(m, p, q, width):
    """A thin pale sheet edged in red."""
    ramp(m, p, q, width-.24, .16, SOFFIT)
    for d in (-width/2+.06, width/2-.06):
        ramp(m, *shift(p, q, d, .05), .12, .28, RED)


def wing(m, w, e):
    x, wide = (w+e)/2, e-w
    mid, deep = (SOUTH+NORTH)/2, NORTH-SOUTH
    m.box(x, mid, 0, wide, deep, 22.86, STONE, top=ROOF, bottom=False)
    # Shallow coping, open in the middle so the roof stays recessed.
    for y in (SOUTH+.25, NORTH-.25):
        m.box(x, y, 22.86, wide, .5, .2, COPING, bottom=False)
    for i in (w+.25, e-.25):
        m.box(i, mid, 22.86, .5, deep-1, .2, COPING, bottom=False)
    # The clerestory band under the sunshades.
    s, n = -16.6, 13.0
    m.box(x, (s+n)/2, 22.86, wide-1.3, n-s, 1.5, metal("8c9699"), top=ROOF, bottom=False)
    a, b = w-1.1, e+1.1            # shades reach past both side walls
    for i in range(10):
        tip = TIP+i*PITCH
        if i:
            foot, z = tip-PITCH+.12, 24.5
        else:
            foot, z = tip-4.65, 23.02
        heel = tip-1.55
        # Section: long sunny slope, blunt tip, then the sloping underside.
        cut = [(foot, z), (tip, 27.4), (tip, 26.95), (heel, 24.36), (foot+.18, z-.14)]
        for (y, h), (v, k), tint in zip(cut[:3], cut[1:4], (WHITE, SHADE, SHADE)):
            m.quad((a, y, h), (b, y, h), (b, v, k), (a, v, k), tint)
        for u, flip in ((a, 1), (b, 0)):
            ring = [(u, y, h) for y, h in cut]
            for j in range(1, 4):
                t = (ring[0], ring[j], ring[j+1])
                m.tri(*(t if flip == 0 else t[::-1]), "f2f3f1")
        # North light behind the tip, with a few galleries left on.
        y = tip-.62
        m.quad((e-.7, y, 24.36), (w+.7, y, 24.36), (w+.7, y, 26.3), (e-.7, y, 26.3), CLERE)
        for j in range(8):
            u = w+.7+(wide-1.4)*(j+.5)/8
            if (i*7+j*5+(w > 0)*3) % 13 < 2:
                m.quad((u+1.1, y+.05, 24.6), (u-1.1, y+.05, 24.6),
                       (u-1.1, y+.05, 25.7), (u+1.1, y+.05, 25.7), LIT)
            if m.detail:
                m.box(u-1.44, y+.06, 24.36, .1, .1, 1.9, "e2e5e4", bottom=False)


def scrim(m, bays):
    """Slender masts and outriggers for the Wilshire scrims, shown bare."""
    for x in bays:
        m.box(x, SOUTH-.26, 2.6, .13, .13, 17.8, GREY)
        for z in ((19.5, 14.5, 9.5, 4.5) if m.detail else (19.5,)):
            m.beam((x, SOUTH, z-.35), (x, SOUTH-2.75, z+.12), .06, GREY, 4)
        if m.detail:
            for z in (19.5, 14.5, 9.5):
                m.wire((x, SOUTH-2.7, z+.1), (x, SOUTH-.2, z-3.1), .018, GREY)


def side(m, k):
    """One flank: the escape stair climbs north below red outriggers."""
    x, wall = 33.55*k, 31.5*k
    for y in (-18, -14.9, -8.6, -5.6, .5, 3.5, 9.7, 12.8):
        m.box((wall+34.62*k)/2, y, 21.82, abs(34.62*k-wall), .24, .34, RED)
        if m.detail:
            m.wire((34.5*k, y, 21.82), (34.5*k, y, 16.7 if y > 8 else 2.5), .018, GREY)
    out, a, b = "E" if k > 0 else "W", min(wall, 34.4*k), max(wall, 34.4*k)
    for s, n, z, ends in ((-18.1, -15, 4.6, "S"), (-9, -6.8, L2, ""),
                          (0, 2.9, 11.9, ""), (9, 12.9, L3, "N")):
        landing(m, a, s, b, n, z, out+ends)
        post(m, 34.2*k, (s+n)/2, z-.42, size=.26)
        m.box(wall+.03*k, (s+n)/2, z, .1, 1.1, 2.2, metal("8e9191"), bottom=False)
    flight(m, (32.25*k, -8.4, .1), (32.25*k, -15, 4.6), 1.3)
    flight(m, (x, -15, 4.6), (x, -9, L2))
    flight(m, (x, -6.8, L2), (x, 0, 11.9))
    flight(m, (x, 2.9, 11.9), (x, 9, L3))


def core(m):
    y, deep = (CORE_S+CORE_N)/2, CORE_N-CORE_S
    m.box(0, y, 0, 14.3, deep, 19.5, "b9bcba", top="b5b8b7", bottom=False)
    m.box(0, 3.7, 19.5, 14.3, 12.1, 3.7, DUCT, top=ROOF, bottom=False)
    m.box(0, 5, 23.2, 3, 3, 1, DUCT, bottom=False)
    # Two rows of air handlers in the south well, with ducts beside the wings.
    for k in (-1, 1):
        m.box(5.85*k, -8.6, 19.5, 2.5, 12.6, 2.5, DUCT, bottom=False)
        for i in range(3):
            v = -12.55+i*3.95
            m.box(2.95*k, v, 19.5, 3.1, 3.7, 3.8, metal("d4d8d8"), bottom=False)
            if m.detail:
                m.column(2.95*k, v, 23.3, 1.05, .16, metal("8f979a"), 12, cap=metal("50585c"))
        ramp(m, (2.95*k, -15.7, 20.3), (2.95*k, -14.35, 22.9), 2.8, .8, metal("d4d8d8"))

    # Wilshire side: dark louvres between red beams, over a glazed gallery.
    f = m.wall((-7.15, CORE_S), (7.15, CORE_S))
    c = f.length/2
    f.panel(c, .3, 14.3, 4.2, DARK, .05)
    f.panel(c, 4.9, 14.3, 14.4, LOUVER, .05)
    for z in (4.5, 19.3):
        f.box(c, z, 14.2, .34, .36, RED, .1)
    for i in range(1, 11):
        f.panel(i*1.3, 4.9, .07, 14.4, SLAT, .16)
    if m.detail:
        for i in range(36):
            f.panel(c, 5.1+i*.39, 14.2, .13, SLAT, .1)
        for i in range(1, 8):
            f.panel(i*14.3/8, .3, .09, 4.2, GREY, .1)
    for i in (1, 5, 6):
        f.panel((i+.5)*14.3/8, .5, 1.35, 3.1, LIT, .08)

    # Garden side: pale panels at the door, clear lobby glass above.
    f = m.wall((7.15, CORE_N), (-7.15, CORE_N))
    f.panel(c, .02, 14.3, 4.5, "dcdcd6", .04)
    f.panel(c, 4.6, 14.3, 18.2, PANE, .04)
    for z in (4.45, L2-.4, L3-.4, 22.78):
        f.box(c, z, 14.2, .3, .38, RED, .1)
    f.panel(c, .05, 2.7, 3.9, DARK, .08)
    f.panel(c, .1, 2.3, 2.3, LIT, .11)
    rows = ((4.95, 2.6), (8.75, 2.9), (11.85, 3.0), (16.0, 3.0), (19.3, 3.2))
    for r, (z, h) in enumerate(rows):
        for i in range(8):
            if (r*5+i*3+r*i) % 11 < 3:
                f.panel((i+.5)*14.3/8, z, 1.5, h, LIT, .08)
        if m.detail:
            f.panel(c, z+h+.08, 14.2, .07, GREY, .12)
    for i in range(1, 8):
        f.panel(i*14.3/8, 4.6, .09, 18.1, GREY, .13)
        if m.detail and i not in (3, 4, 5):
            for t in (-.13, .13):
                f.panel(i*14.3/8+t, .4, .1, 3.7, "3b3f42", .07)
    if m.detail:
        for t in (-1.2, 0, 1.2):
            f.panel(c+t, .05, .09, 3.9, "eeeeea", .15)
        f.panel(c, 2.45, 2.6, .1, "eeeeea", .15)


def spider(m):
    """The red steel in the garden: bridges, escalator and folding stairs."""
    # Stacked bridges to the second and third floors, and the top canopy.
    for z in (L2, L3):
        m.box(0, 18.66, z-.45, 4.3, 17.7, .45, SOFFIT, top=DECK)
        for k in (-1, 1):
            m.box(2.2*k, 18.66, z-.5, .16, 17.74, .54, RED)
            rail(m, (2.1*k, CORE_N+.2, z), (2.1*k, 19.2, z))
            rail(m, (2.1*k, 25.4, z), (2.1*k, 27.45, z))
        m.box(0, 27.5, z-.5, 4.5, .14, .54, RED)
        rail(m, (-2.1, 27.4, z), (2.1, 27.4, z))
    m.box(0, 18.66, 18.34, 4.2, 17.6, .16, SOFFIT)
    for k in (-1, 1):
        m.box(2.16*k, 18.66, 18.28, .13, 17.72, .28, RED)
        for y in (12.4, 15.7, 19.05, 23.0):
            post(m, 2.5*k, y, 22.3)
    m.box(0, 27.5, 18.28, 4.45, .13, .28, RED)

    # Escalator under one long tilted sheet, which carries on over the bridge.
    lane = 21.0
    a, b = (31.5, lane, .25), (5.3, lane, L3)
    ramp(m, a, b, 1.5, .5, metal("4d5255"))
    for d in (-.95, .95):
        ramp(m, *shift(a, b, d, .12), .2, .95, RED)
        ramp(m, *shift(a, b, d*.88, 1.02), .05, .9, clear_glass("b9d5dd"))
        m.wire(*shift(a, b, d*.88, 1.06), .05, "2b2d2e")
    landing(m, 2.2, 19.6, 5.4, 22.4, L3, "SN")
    canopy(m, (34.4, lane, 3.1), (-5.6, lane, 26.0), 3.4)
    for x in (6.3, 13.8, 21.4, 28.6):
        for y in (19.05, 22.95):
            post(m, x, y, min(22.95-.573*x+(.9 if x < 20 else .1), 21.2), size=.32)
        z = 18.4-.582*x-.8
        m.box(x, lane, z-.35, .26, 3.9, .35, RED)

    # West: third floor down to a landing, then back to the second floor.
    landing(m, -5.5, 22.85, -2.2, 25.2, L3, "SN")
    flight(m, (-11.9, 24.02, 11.9), (-5.5, 24.02, L3), 2.35)
    landing(m, -15.1, 19.3, -11.6, 25.3, 11.9, "SWN")
    flight(m, (-11.6, 20.6, 11.9), (-5.3, 20.6, L2), 2.35)
    landing(m, -5.3, 19.4, -2.2, 21.8, L2, "SN")
    for x, y, top in ((-6, 19.05, 22.3), (-6, 22.4, 16.4), (-13.3, 22.3, 11.5),
                      (-15.1, 25.2, 12.6), (-15.1, 19.4, 12.6)):
        post(m, x, y, top, size=.32)

    # East: second floor down to a landing below the escalator, then ground.
    landing(m, 2.2, 19.5, 6.3, 21.8, L2, "SN")
    flight(m, (13.2, 20.65, 4.6), (6.3, 20.65, L2), 2.2)
    landing(m, 13.2, 16.65, 16.6, 21.8, 4.6, "SEN")
    flight(m, (6.2, 17.75, .75), (13.2, 17.75, 4.6), 2.0)
    m.box(5.2, 17.75, 0, 2, 2.1, .72, DECK, bottom=False)
    post(m, 16.4, 16.9, 4.2, size=.28)


def walk(m):
    """The open covered walk that passes under the bridges."""
    canopy(m, (-39.2, 28.05, 5.5), (44.9, 28.05, 5.5), 5.7)
    xs = [-36.6+6.1*i for i in range(14)]
    for i, x in enumerate(xs):
        for y in (25.75, 30.35):
            m.box(x, y, 0, .2, .2, 5.34, RED, top=False, bottom=False)
            if m.detail and i in (2, 9):
                m.wire((x, y, .2), (x+6.1, y, 5.2), .025, RED)
                m.wire((x, y, 5.2), (x+6.1, y, .2), .025, RED)
        if i % 4 == 1:
            m.light(x+3, 28.05, 1.3, 3.7, "ffd9a6")


def build(m):
    m.box(0, 17.6, 0, 5.6, 15.6, .06, PATH, bottom=False)
    m.box(2.85, 28.05, 0, 84.1, 5.2, .06, PATH, bottom=False)
    m.box(19, 21, 0, 33.4, 3.6, .05, PATH, bottom=False)
    wing(m, *WEST)
    wing(m, *EAST)
    core(m)
    scrim(m, (-27.4, -24.6, -21.9, -19.2, -16.4, -13.7, -11.1))
    scrim(m, (11.3, 14.0, 16.7, 19.5, 22.2, 24.9, 27.7))
    for k in (-1, 1):
        side(m, k)
    spider(m)
    walk(m)
    for y in (13, 24):
        m.light(0, y, 1.3, 3.7, "ffd9a6")
    m.light(30, 21, 1, 3, "ffd9a6")
    m.light(0, 15, 16.1, 2, "ffd9a6")
    for x in (-19.3, 19.4):
        m.light(x, SOUTH-2, 2, 9, "ffdcae")
