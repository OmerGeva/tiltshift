"""The Apolline, a 1963 apartment block folded around a Dupont Circle corner."""
from math import atan2, cos, sin, pi
from art import brick, glass, warm, metal, water, pavers

PLACE = dict(
    name='The Apolline',
    at=[-77.0452698, 38.9081684],
    angle=0,
    group='landmark',
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[3, -3, 13, 18.75, 55, -58],
)

TAN = brick("b5a284")
CREAM = "ddd6c6"
COPING = "d8d2c4"
FRAME = "4a4743"
DARK = glass("4c5a61")
DRAWN = ("8f9a9c", "a8aba5", "66757b")
GRAVEL = "ae9174"
DECK = pavers("cfcbc1")
STEEL = metal("e3e5e2")
BLUE = "2350a4"
ROOF = 27.5
GROUND = 3.3
STOREY = (ROOF-GROUND)/9

# Each run is one survey edge, with its facade type. The entrance canopy that
# the survey merges into the roof outline is drawn separately.
# P projecting cream bay, R recessed tan bay, B rear, X blank return or party wall.
OUTLINE = [
    ((-7.54, 21.48), "X"), ((-7.56, 27.36), "X"), ((-9.34, 27.35), "X"), ((-9.36, 32.46), "R"),
    ((-5.9, 32.47), "X"), ((-5.9, 33.66), "P"), ((-.37, 33.66), "X"), ((-.37, 32.51), "R"),
    ((4.33, 32.53), "X"), ((4.36, 33.6), "P"), ((9.35, 33.62), "X"), ((9.35, 32.42), "R"),
    ((15.3, 32.44), "X"), ((15.3, 33.6), "P"), ((20.59, 33.61), "P"), ((20.62, 23.68), "X"),
    ((19.26, 23.66), "R"), ((19.45, 10.54), "X"), ((20.61, 10.56), "P"), ((20.67, 6.4), "X"),
    ((19.38, 6.41), "X"), ((18.83, 5.23), "X"), ((19.86, 4.48), "P"), ((17.57, 1.31), "X"),
    ((17.86, .99), "R"), ((12.58, -6.17), "X"), ((12.22, -5.92), "P"), ((8.82, -10.49), "X"),
    ((7.86, -9.78), "R"), ((4.6, -14.17), "X"), ((5.38, -14.75), "P"), ((2.03, -19.31), "X"),
    ((1.03, -18.57), "R"), ((-2.38, -23.2), "X"), ((-1.34, -23.97), "P"), ((-9.33, -34.84), "X"),
    ((-11.59, -33.17), "G"), ((-15.67, -38.71), "X"), ((-28.45, -29.29), "B"), ((-23.11, -22.02), "X"),
    ((-24.31, -21.23), "B"), ((-.09, 11.71), "B"), ((-.13, 21.5), "B"),
]
# Survey order is clockwise. Walls need the outside on their right.
PLAN = [p for p, _ in OUTLINE][::-1]
KINDS = [k for _, k in OUTLINE]
KINDS = [KINDS[(len(KINDS)-2-i) % len(KINDS)] for i in range(len(KINDS))]

# The south-west wing has its own axes, s along New Hampshire Avenue and
# t towards the street.
TURN = atan2(.805, .593)


def wing(s, t):
    return (.593*s+.805*t, .805*s-.593*t)


def slab(m, s, t, z, length, width, height, paint, top=None):
    m.box(*wing(s, t), z, length, width, height, paint, TURN, top, False)


def inset(ring, d):
    """Offset a counterclockwise outline inwards with mitred corners."""
    out = []
    for i, (x, y) in enumerate(ring):
        (px, py), (qx, qy) = ring[i-1], ring[(i+1) % len(ring)]
        a, b = atan2(y-py, x-px), atan2(qy-y, qx-x)
        ux, uy, vx, vy = -sin(a), cos(a), -sin(b), cos(b)
        k = d/max(.4, 1+ux*vx+uy*vy)
        out.append((x+(ux+vx)*k, y+(uy+vy)*k))
    return out


def facade(m, w, kind, n):
    """Ribbon windows between spandrels, with the same lit rooms at both scales."""
    cream = kind == "P"
    pier = .62 if cream else .34
    if kind == "B":
        pier = .8
    span = w.length-2*pier
    panes = max(2, round(span/1.28))
    step = span/panes
    for j in range(10):
        floor = 0 if j == 0 else GROUND+(j-1)*STOREY
        sill = floor+(.95 if j else .8)
        h = 1.46 if j else 1.95
        if kind == "G" and j == 0:
            w.panel(w.length/2, 0, w.length-1.2, 2.75, "34383a", .06)
            continue
        w.panel(w.length/2, sill, span, h, DARK, .05)
        for k in range(panes):
            s = pier+step*(k+.5)
            pick = (n*31+j*17+(k//2)*23+j*(k//2)*7) % 19
            if pick in (3, 11) and j:
                w.panel(s, sill+.09, step-.12, h-.18, warm("66696a"), .09)
            elif m.detail and pick % 3 == 0:
                w.panel(s, sill+.09, step-.12, h-.18, glass(DRAWN[(pick+k) % 3]), .09)
            if m.detail and k:
                w.panel(pier+step*k, sill, .075, h, FRAME, .125)
        if m.detail:
            w.panel(w.length/2, sill+h, span, .09, FRAME, .07)
        if cream and j:
            low = floor-(STOREY-.95-1.46 if j > 1 else .55)
            top = sill-.03
            if m.detail:
                w.box(w.length/2, low+.1, span, .16, top-low-.1, CREAM, .08)
            else:
                w.panel(w.length/2, low+.1, span, top-low-.1, CREAM, .12)
    if cream:
        for s in (pier/2, w.length-pier/2):
            if m.detail:
                w.box(s, -2.5, pier, .3, ROOF+2.5, TAN, .15)
        w.panel(w.length/2, ROOF-.23, span, .23, CREAM, .1)


def canopy(m):
    """The blue barrel vault over the walk to the corner entrance."""
    a, b, half = 13.8, 21.4, 2.02
    s0 = 5.75
    n = 8 if m.detail else 5
    arc = [(half*cos(pi*i/n), 2.75+1.35*sin(pi*i/n)) for i in range(n+1)]
    for (p, z), (q, y) in zip(arc, arc[1:]):
        r = [(*wing(s0+p, a), z), (*wing(s0+p, b), z), (*wing(s0+q, b), y), (*wing(s0+q, a), y)]
        m.quad(*r[::-1], BLUE)
        m.quad(*r, BLUE)
        m.tri((*wing(s0, b), 2.75), (*wing(s0+q, b), y), (*wing(s0+p, b), z), BLUE)
        m.tri((*wing(s0, b), 2.75), (*wing(s0+p, b), z), (*wing(s0+q, b), y), BLUE)
    for u in (-1, 1):
        slab(m, s0+u*half, (a+b)/2, 2.4, .08, b-a, .38, BLUE)
        for t in (15.6, 18.2, 20.9):
            m.column(*wing(s0+u*1.85, t), -1.5, .08, 4.3, STEEL, 6)
    m.light(*wing(s0, 17.5), 2.5, 5, "ffcf94")


def roofscape(m):
    # Pale walking pavers edge a gravel roof behind a low parapet.
    inner = inset(PLAN, .32)
    m.cap(inner, ROOF, pavers("c3b9a7"))
    m.cap(inset(PLAN, 1.55), ROOF+.06, GRAVEL)
    m.sides(PLAN, ROOF, PLAN, ROOF+.45, COPING)
    m.sides(inner[::-1], ROOF, inner[::-1], ROOF+.45, COPING)
    for i in range(len(PLAN)):
        j = (i+1) % len(PLAN)
        m.quad((*PLAN[i], ROOF+.45), (*PLAN[j], ROOF+.45),
               (*inner[j], ROOF+.45), (*inner[i], ROOF+.45), COPING)

    # Swimming terrace on the courtyard side.
    z = ROOF+.5
    slab(m, -11.8, -.35, ROOF, 37.4, 12.7, .5, "bdb8ad", DECK)
    m.box(3, 15.6, ROOF, 5.5, 10.6, .5, "bdb8ad", top=DECK, bottom=False)
    slab(m, -7, -1, z, 15, 6.6, .12, "eeeae0")
    slab(m, -7, -1, z+.12, 14, 5.6, .06, water("4aa7bd"))
    a, b = wing(-30.3, -6.5), wing(6.7, -6.5)
    m.beam((*a, z+1.05), (*b, z+1.05), .045, STEEL, 4)
    if m.detail:
        for i in range(20):
            p = wing(-30.3+37*i/19, -6.5)
            m.beam((*p, z), (*p, z+1.05), .03, STEEL, 3)
        for i in range(8):
            if i != 4:
                slab(m, -22.5+i*1.35, -4.9, z+.28, .62, 1.75, .12, "7d8a8c")
        for i in range(5):
            slab(m, -17.2-i*1.25, .6, z+.28, .62, 1.75, .12, "7d8a8c")

    # White steel pergola along the street side of the terrace.
    for t in (3, 5.8):
        m.beam((*wing(-22.5, t), z+2.7), (*wing(4.5, t), z+2.7), .1, STEEL, 4)
        for i in range(7):
            p = wing(-22.5+4.5*i, t)
            m.beam((*p, z), (*p, z+2.7), .075, STEEL, 4)
    for i in range(7):
        s = -22.5+4.5*i
        m.beam((*wing(s, 3), z+2.7), (*wing(s, 5.8), z+2.7), .08, STEEL, 4)
        if m.detail and i < 6:
            m.beam((*wing(s, 3 if i % 2 else 5.8), z+2.7),
                   (*wing(s+4.5, 5.8 if i % 2 else 3), z+2.7), .055, STEEL, 4)

    # South-west stair house, then the lift house with an open cooling well.
    wall = brick("c0b096")
    slab(m, -28.3, 4.4, ROOF, 10, 4.4, 3.6, wall, "8f918c")
    slab(m, 9.8, 1.8, ROOF, 4.8, 5.2, 3.5, wall, "a5a59f")
    m.box(9.7, 11.6, ROOF, 7.2, 9.4, 6.4, wall, top="b9b5ab", bottom=False)
    m.box(9.7, 26.6, ROOF, 7.2, 2.8, 6.4, wall, top="8f918c", bottom=False)
    for x in (6.25, 13.15):
        m.box(x, 20.75, ROOF, .3, 8.9, 6.4, wall, top=COPING, bottom=False)
    m.box(9.7, 20.75, ROOF, 6.6, 8.9, 2.6, "62686a", bottom=False)
    m.box(9.7, 18.9, ROOF+2.6, 4.6, 4.2, 2.7, metal("aab0af"), bottom=False)
    m.column(9.7, 18.9, ROOF+5.3, 1.65, .4, metal("7f8788"), 16 if m.detail else 8, cap="454c4f")
    m.box(9.7, 23.5, ROOF+2.6, 3.6, 1.7, 1.5, metal("7995a5"), bottom=False)
    if m.detail:
        for i in range(4):
            a = pi*i/4
            m.box(9.7, 18.9, ROOF+5.74, 3.1, .2, .05, metal("c3c8c6"), a)
        m.column(9.7, 18.9, ROOF+5.7, .3, .2, metal("c3c8c6"), 8)
        # Exhaust fans scattered across the gravel.
        for x, y in ((-2.5, 29.2), (1.3, 25), (2.8, 25.8), (12.6, 30.4), (14.8, 11.4)):
            m.column(x, y, ROOF+.06, .38, .75, metal("c6cac8"), 8, .5)
        for s, t in ((.5, 8.3), (-6.5, 8.6), (-15.5, 8.4), (-25, 8.8), (-37, 1.5)):
            m.column(*wing(s, t), ROOF+.06, .38, .75, metal("c6cac8"), 8, .5)


def build(m):
    m.prism(PLAN, -3, ROOF, TAN, cap=False)
    for i, w in enumerate(m.walls(PLAN)):
        if KINDS[i] != "X":
            facade(m, w, KINDS[i], i)
    canopy(m)
    roofscape(m)
