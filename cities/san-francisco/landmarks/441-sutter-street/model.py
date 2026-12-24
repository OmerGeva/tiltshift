"""441-443 Sutter Street, a two-storey commercial building of 1909.

Local metres: +Y faces Sutter Street, +X runs east along it. The object is
turned 9.42 degrees to the block grid. See source.json for evidence.
"""
from art import ashlar, glass, metal, window

# DataSF footprint, counterclockwise. The front runs from east to west.
PLAN = [(4.31, -19.86), (4.54, 19.88), (-4.48, 19.80), (-4.36, 7.30), (-4.46, -14.63), (-4.54, -19.96)]
INNER = [(3.98, -19.54), (4.20, 19.42), (-4.13, 19.34), (-4.03, 7.30), (-4.13, -14.63), (-4.20, -19.63)]

PLACE = dict(name="441 Sutter Street", at=[-122.4076592, 37.7890781], angle=9.42,
             group="building", view=[0, 14, 6, 20.65, 43, 221], detail=52, replace=[PLAN])

ROOF, TOP = 10.5, 11.2
STONE, TRIM, PLASTER = ashlar("cdc8bb"), "ddd8ca", "c9c6bd"
JOINT, DARK, FRAME = "aaa598", "30343a", "3d4247"

# x, y, width, depth, top. Rooftop units, from laser returns.
UNITS = [(.5, -7.75, 1., .95, 11.8), (.5, -9.15, 1., .95, 11.85), (-1.25, -9.45, 1.5, 1.5, 11.65),
         (-1.2, -11.35, 1.7, 1.75, 11.8), (1.25, -11.2, 1.5, 1.4, 11.55),
         (1.4, -12.95, 1.8, 1.5, 11.7), (-3.45, -10.75, 1., .95, 11.45)]


def shell(m):
    faces = list(zip(PLAN, PLAN[1:] + PLAN[:1]))
    for i, (a, b) in enumerate(faces):
        paint = STONE if i == 1 else PLASTER
        m.quad((*a, -3), (*b, -3), (*b, TOP), (*a, TOP), paint)
    m.sides(INNER[::-1], ROOF, INNER[::-1], TOP, PLASTER)
    m.cap(PLAN, TOP, TRIM, [INNER])
    m.cap(INNER, ROOF, "c8c9c6")


def front(m):
    w = m.wall(PLAN[1], PLAN[2])
    L, pier = w.length, .95
    mid, open_ = L / 2, L - 2 * pier
    # End piers and the horizontal divisions carry the street rhythm.
    for s in (pier / 2, L - pier / 2):
        w.box(s, -1, pier, .28, 11.4, "cdc8bb", .02)
        if m.detail:
            for k in range(13):
                w.panel(s, .9 + k * .75, pier, .05, JOINT, .175)
    w.box(mid, 4.25, L, .36, .28, TRIM, .06)
    w.box(mid, 8.72, open_, .28, .2, TRIM, .03)
    w.box(mid, 10.42, L, .44, .22, TRIM, .06)
    w.box(mid, 10.84, L, .62, .36, TRIM, .06)

    # Glazed shopfront below a dark, blank fascia.
    w.panel(mid, -1, open_, 1.45, DARK, .05)
    bay = open_ / 3
    for i in range(3):
        s = pier + bay * (i + .5)
        w.panel(s, .45, bay - .16, 2.75, glass("35444d"), .05)
        # Only two small interior glimpses, the same at both detail levels.
        if i != 1:
            w.panel(s + (.45 if i else -.4), 1.2, .8, 1.5, window("6b6251"), .085)
    w.box(mid, 3.25, open_, .3, .95, DARK, .08)
    # The central sign has no lettering or emblem.
    w.box(mid, 4.6, 2.8, .5, 1.4, "555b60", .3)

    # Three upper bays, each a pair of tall sashes.
    for i in range(3):
        s = pier + bay * (i + .5)
        w.panel(s, 6.15, bay - .38, 2.4, glass("46545c"), .05)
        if i == 0:
            w.panel(s - .44, 6.25, .78, 1.5, window("6e6757"), .085)
        w.box(s, 5.98, bay - .2, .26, .17, TRIM, .06)
        if m.detail:
            w.box(s, 6.15, .1, .1, 2.4, FRAME, .08)
            w.panel(s, 7.78, bay - .38, .08, FRAME, .11)
            w.panel(s, 9.16, bay - .4, 1., TRIM, .04)
            w.panel(s, 9.27, bay - .62, .78, STONE, .065)
        if i:
            w.box(pier + bay * i, 5.98, .34, .22, 2.74, STONE, .03)
    if m.detail:
        for i in range(4):
            w.box(pier + bay * i, .3, .13, .12, 2.95, FRAME, .07)
        for i in (0, 2):
            w.panel(pier + bay * (i + .5), 2.68, bay - .2, .07, FRAME, .1)
        # Central pair of doors.
        w.panel(mid, .1, .06, 2.55, FRAME, .1)
        w.panel(mid, 2.64, bay - .2, .09, FRAME, .1)
        for ds in (-.14, .14):
            w.box(mid + ds, 1.05, .04, .07, .6, metal("b9bdbd"), .12)

    # A blank blade panel, held off the west pier.
    s = L - .32
    w.box(s, 4.75, .16, .7, 5.45, DARK, .72)
    for z in (5.35, 9.45):
        w.box(s, z, .08, .3, .08, FRAME, .26)


def rooftop(m):
    for x, y, w, d, top in UNITS:
        m.box(x, y, ROOF, w, d, top - ROOF, metal("a9afb0"), top="bbc0c0", bottom=False)
        if m.detail:
            m.column(x, y, top, min(w, d) * .33, .06, metal("596166"), 10)
            for z in (.3, .55, .8):
                m.box(x, y, ROOF + z, w + .05, d + .05, .05, metal("7e8789"), bottom=False)
    m.box(-2.9, 3.6, ROOF, .45, .4, 1.65, metal("8e9696"), bottom=False)
    if m.detail:
        # Raised roof seams and a low duct joining the main units.
        for y in (-15, -5, 5, 14):
            m.box(0, y, ROOF, 8, .1, .04, "b1b3b0", bottom=False)
        m.box(.1, -10.2, ROOF, .35, 1.1, .45, metal("9aa1a2"), bottom=False)


def build(m):
    shell(m)
    front(m)
    rooftop(m)
