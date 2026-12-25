"""10 West 28th Street, a five-story Italianate row house with a black shopfront.

Local +y faces West 28th Street. The survey origin sits inside the rear half.
Along the street wall, s runs left to right as seen from the sidewalk.
"""
from art import ashlar, brick, glass, metal, warm, window

WEST, EAST, WING, SHAFT = -3.83, 3.58, -1.67, 2.2
FRONT, BACK, NOTCH, REAR = 12.28, -6.73, -11.31, -14.66
RING = [(WEST, BACK), (WING, BACK), (WING, REAR), (SHAFT, REAR),
        (SHAFT, NOTCH), (EAST, NOTCH), (EAST, FRONT), (WEST, FRONT)]

PLACE = dict(name="10 West 28th Street", at=[-73.9882492, 40.7448748],
             angle=-29, group="building", view=[0, 11, 9.5, 20.9, 46, 236],
             detail=52, replace=[[(-3.3, -6.2), (-1.2, -6.2), (-1.2, -14.1), (1.7, -14.1),
                                  (1.7, -10.8), (3.0, -10.8), (3.0, 11.7), (-3.3, 11.7)]])

BRICK = brick("a78673")
SIDE = brick("8f6a59")
STONE = ashlar("b09a86")
BLACK = metal("25282b")
TRIM = metal("3a3e41")
IRON = metal("202428")
CORNICE = metal("5b4a42")
ROOF = "b3b4b1"
GRANITE = ashlar("9c9b98")
PANE = glass("3c4c55")
SHOP = glass("344850")
LAMP = window("b8a184")

# sill, opening height. The windows get shorter toward the cornice.
FLOORS = ((7.45, 2.2), (10.95, 1.95), (14.15, 1.6))
BAYS = (1.3, 3.72, 6.12)
LIT = {(0, 0), (1, 2)}


def deck(y):
    """Laser returns fall about a metre from the street to the rear."""
    return max(16.6, 17.55 + (y-FRONT)*.044)


def shell(m):
    for (a, b), (c, d) in zip(RING, RING[1:]+RING[:1]):
        paint = BRICK if b == d == FRONT else SIDE
        m.quad((a, b, 0), (c, d, 0), (c, d, deck(d)), (a, b, deck(b)), paint)
    knee = FRONT + (16.6-17.55)/.044
    for x0, x1, y0, y1 in ((WEST, EAST, BACK, FRONT), (WING, EAST, knee, BACK),
                           (WING, EAST, NOTCH, knee), (WING, SHAFT, REAR, NOTCH)):
        m.quad((x0, y0, deck(y0)), (x1, y0, deck(y0)),
               (x1, y1, deck(y1)), (x0, y1, deck(y1)), ROOF)


def coping(m, x, y0, y1):
    """Sloping curb above a party wall."""
    a, b, h = x-.13, x+.13, .32
    z0, z1 = deck(y0), deck(y1)
    m.quad((a, y0, z0+h), (b, y0, z0+h), (b, y1, z1+h), (a, y1, z1+h), STONE)
    m.quad((b, y0, z0), (b, y1, z1), (b, y1, z1+h), (b, y0, z0+h), STONE)
    m.quad((a, y1, z1), (a, y0, z0), (a, y0, z0+h), (a, y1, z1+h), STONE)
    m.quad((a, y0, z0), (b, y0, z0), (b, y0, z0+h), (a, y0, z0+h), STONE)


def shopfront(m, w):
    # Painted timber screen rising through the mezzanine.
    w.box(w.length/2, 0, w.length-.04, .16, 6.55, BLACK, .06)
    w.box(w.length/2, 6.5, w.length, .5, .3, TRIM, .2)
    for s in (2.4, 7.1):
        w.box(s, .5, .44, .2, 6.0, TRIM, .22)
        w.box(s, 0, .54, .3, .5, GRANITE, .24)
        if m.detail:
            for d in (-.13, 0, .13):
                w.box(s+d, .72, .045, .05, 5.5, BLACK, .34)
            w.box(s, 6.2, .54, .3, .14, TRIM, .24)
    w.box(4.05, 0, 2.7, .16, .22, GRANITE, .2)

    # Display panes, recessed bar door and the separate apartment door.
    for i, s in enumerate((3.38, 4.76)):
        w.panel(s, .32, 1.27, 2.28, SHOP, .16)
        if i:
            w.panel(s, 2.18, 1.27, .42, warm("a87948"), .18)
    w.panel(6.17, .08, .86, 2.42, glass("1d2527"), .16)
    w.panel(6.17, 2.12, .7, .28, LAMP, .18)
    w.panel(1.15, .08, 1.0, 2.3, TRIM, .16)
    if m.detail:
        w.box(4.07, .25, .09, .1, 2.45, TRIM, .19)
        w.box(5.55, .1, .16, .12, 2.6, TRIM, .19)
        for d in (-.48, .48):
            w.box(6.17+d, .08, .08, .1, 2.5, TRIM, .19)
        for z in (.35, 1.35):
            w.panel(1.15, z, .72, .78, BLACK, .18)
        w.panel(1.15, 2.52, .3, .13, warm("ffc37d"), .2)
    # Plain awning. No lettering.
    a, b = .3, 1.25
    left, right = 2.12, 7.38
    ends = [w.pt(left, 3.38, a), w.pt(right, 3.38, a), w.pt(right, 3.18, b), w.pt(left, 3.18, b)]
    m.quad(ends[3], ends[2], ends[1], ends[0], BLACK)
    m.quad(*ends, BLACK)
    w.box(4.75, 2.93, right-left, .05, .27, metal("33383b"), b)

    # Three-sided mezzanine bay, with a flat window over the apartment door.
    foot = [w.xy(6.82, .14), w.xy(6.38, .62), w.xy(3.12, .62), w.xy(2.68, .14)]
    # Counterclockwise from the west shoulder, outward to the street.
    m.prism(foot, 3.45, 6.2, BLACK)
    m.cap(foot[::-1], 3.45, BLACK)
    front = m.wall(w.xy(3.12, .62), w.xy(6.38, .62))
    for i, (s, wide) in enumerate(((.56, .9), (1.63, 1.1), (2.7, .9))):
        front.panel(s, 3.8, wide, 2.12, SHOP, .035)
        if i != 1:
            front.panel(s, 5.35, wide, .55, warm("a87948"), .055)
    if m.detail:
        for p, q in ((w.xy(2.68, .14), w.xy(3.12, .62)), (w.xy(6.38, .62), w.xy(6.82, .14))):
            side = m.wall(p, q)
            side.panel(side.length/2, 3.8, .45, 2.12, SHOP, .035)
        front.box(front.length/2, 3.62, front.length, .1, .1, TRIM, .04)
        front.box(front.length/2, 6.02, front.length+.1, .16, .14, TRIM, .05)
    for s in (.68, 1.56):
        w.panel(s, 3.75, .78, 2.2, SHOP, .16)


def upper(m, w):
    for row, (z, h) in enumerate(FLOORS):
        for bay, s in enumerate(BAYS):
            wide = 1.1-.06*row
            on = (row, bay) in LIT
            w.panel(s, z, wide, h, PANE, .04)
            if on:
                w.panel(s, z+.05, wide-.12, h/2-.08, LAMP, .06)
            w.box(s, z-.17, wide+.26, .24, .17, STONE, .1)
            w.box(s, z+h, wide+.34, .3, .24, STONE, .13)
            if m.detail:
                w.box(s, z+h+.24, wide+.46, .4, .08, STONE, .18)
                w.box(s, z+h/2-.035, wide, .06, .07, BLACK, .08)
                w.panel(s, z, .045, h, BLACK, .085)
                for d in (-wide/2, wide/2):
                    w.box(s+d, z, .07, .07, h, BLACK, .06)


def cornice(m, w):
    n = w.length
    w.box(n/2, 16.5, n-.25, .18, .16, CORNICE, .1)
    w.box(n/2, 16.66, n-.12, .12, .72, CORNICE, .07)
    w.box(n/2, 17.38, n, .72, .17, CORNICE, .34)
    w.box(n/2, 17.55, n+.04, .92, .25, CORNICE, .4)
    count = 9 if m.detail else 5
    for i in range(count):
        s = .42 + i*(n-.84)/(count-1)
        w.box(s, 16.82, .18, .48, .56, CORNICE, .34)


def fire_escape(m, w):
    left, right, out = 2.75, 6.95, 1.12
    mid, wide = (left+right)/2, right-left
    heights = [z-.27 for z, _ in FLOORS]
    for z in heights:
        w.box(mid, z, wide, .94, .07, IRON, .65)
        w.box(mid, z+.94, wide, .05, .05, IRON, out)
        if m.detail:
            w.box(mid, z+.5, wide, .035, .035, IRON, out)
            for i in range(15):
                w.box(left+i*wide/14, z+.07, .03, .03, .88, IRON, out)
            for s in (left, right):
                w.box(s, z+.94, .05, .94, .05, IRON, .65)
                w.box(s, z+.5, .035, .94, .035, IRON, .65)
                m.beam(w.pt(s, z-.55, .08), w.pt(s, z, 1.05), .03, IRON, 4)
    # Two flights descend to the right.
    for low, high in zip(heights, heights[1:]):
        for o in ((.55, .98) if m.detail else (.76,)):
            m.beam(w.pt(3.65, high+.05, o), w.pt(5.85, low+.08, o),
                   .045 if m.detail else .1, IRON, 4)
        if m.detail:
            for i in range(1, 12):
                t = i/12
                w.box(3.65+2.2*t, high+(low-high)*t, .22, .42, .035, IRON, .765)
            m.beam(w.pt(3.65, high+.9, .98), w.pt(5.85, low+.95, .98), .025, IRON, 4)


def rear(m):
    # Openings facing the two light courts and the yard. Layout estimated.
    yard = m.wall((WING, REAR), (SHAFT, REAR))
    court = m.wall((WEST, BACK), (WING, BACK))
    side = m.wall((WING, BACK), (WING, REAR))
    for k, wall, places in ((0, yard, (1.05, 2.8)), (1, court, (1.08,)), (2, side, (2.1, 5.6))):
        for row in range(4):
            z = 4.2+3.15*row
            for j, s in enumerate(places):
                wall.panel(s, z, .85, 1.6, PANE, .04)
                if (row, k, j) in {(1, 0, 1), (3, 1, 0)}:
                    wall.panel(s, z+.06, .72, .72, LAMP, .06)
                if m.detail:
                    wall.box(s, z-.12, 1.02, .14, .12, STONE, .06)
                    wall.panel(s, z+.78, .85, .05, BLACK, .08)


def roof(m):
    for x, y0, y1 in ((WEST+.13, BACK, FRONT-.1), (EAST-.13, NOTCH, FRONT-.1)):
        coping(m, x, y0, y1)
    pale, grey = "aaa9a2", metal("7d8385")
    # Later stair enclosure near the west wall and the older one at the rear.
    m.box(-1.5, 4.4, 17, 3.0, 3.5, 2.3, "b5afa2", top="b2afa5", bottom=False)
    m.box(.12, -13.6, 16.5, 3.3, 1.85, 2.55, SIDE, top=ROOF, bottom=False)
    m.box(2.9, 2.8, 16.9, .8, 3.3, 1.35, pale, bottom=False)
    for y in (7.8, .2):
        m.box(3.18, y, 16.8, .6, .75, 1.9, SIDE, top=STONE, bottom=False)
    m.box(1.0, .1, 16.85, 1.15, 1.2, .5, grey, top=glass("6d8084"), bottom=False)
    m.column(1.0, -7.7, 16.6, .55, .85, grey, 12 if m.detail else 8)
    if m.detail:
        m.box(-1.5, 4.4, 19.3, 3.15, 3.65, .08, pale)
        m.box(-1.1, 2.6, 17.15, .85, .08, 1.85, TRIM)
        m.box(.12, -13.6, 19.05, 3.42, 1.97, .08, STONE)
        m.box(.5, -12.62, 16.6, .85, .08, 1.9, TRIM)
        m.box(-2.7, .2, 16.95, .7, .7, .6, pale, bottom=False)
        m.column(1.0, -7.7, 17.45, .38, .1, BLACK, 12)
        for y in (7.8, .2):
            for d in (-.17, .17):
                m.column(3.18, y+d, 18.7, .1, .28, "a9694c", 8)


def build(m):
    shell(m)
    street = m.wall((EAST, FRONT), (WEST, FRONT))
    shopfront(m, street)
    upper(m, street)
    cornice(m, street)
    fire_escape(m, street)
    rear(m)
    roof(m)
    if m.detail:
        x, y = street.xy(4.8, 1.4)
        m.light(x, y, .15, 3.2, "ffb878")
