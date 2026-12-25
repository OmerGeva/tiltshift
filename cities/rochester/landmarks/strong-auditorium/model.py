"""Strong Auditorium, measured from USGS laser returns.

+X runs along the entrance front and +Y runs back towards the stage. Zero is the
forecourt at the foot of the steps (NAVD88 170.3 m). The site falls about 5 m to
the rear, so the walls continue below zero.
"""
from math import cos, sin, tau

from art import ashlar, brick, glass, metal, pavers, shingle, warm, window

PLACE = dict(name="Strong Auditorium", at=[-77.63132278, 43.12758709], angle=26.5,
             group="attraction", view=[0, 19, 4, 19.2, 60, -60],
             anchor=[0, 24, 17.5], detail=60, replace=[])

BRICK = brick("98594a")
STONE = ashlar("d9d1bf")
TRIM = "ddd6c6"
SLATE = shingle("6b7780")
DECK = "94928c"
DARK = glass("43525a")
STAINED = glass("5b6a62")
FRAME = "ece9e0"
WOOD = "8f4d2c"

# Surveyed levels
FLOOR, EAVE, ROOF, STACK = 1.15, 10.35, 14.2, 17.1
BOTTOM = -7.5
SOFFIT, FRIEZE = 7.7, 8.8


def outline(d=0.):
    """Outer walls, or the eaves when d is .6. Counterclockwise from the front."""
    f, m, r, t = 12.35+d, 11.6+d, 12.5+d, 10.5+d
    y0, y1, y2, y3, y4 = 2.3-d, 15.4-.6+d, 32.9+.6-d, 46.5-.6+d, 50.1+d
    p = 5.3+d*.35
    return [(-f, y0), (-p, y0), (-p, y0-.2), (p, y0-.2), (p, y0), (f, y0), (f, y1), (m, y1),
            (m, y2), (r, y2), (r, y3), (t, y3), (t, y4), (-t, y4), (-t, y3), (-r, y3),
            (-r, y2), (-m, y2), (-m, y1), (-f, y1)]


def opening(m, w, s, z, wide, high, cols=2, rows=4, tint=DARK, lintel=True):
    """One sash window with a limestone head and sill."""
    if m.detail:
        w.panel(s, z, wide, high, FRAME, .03)
        gap = .055
        cw, ch = (wide-.1)/cols, (high-.1)/rows
        for i in range(cols):
            for j in range(rows):
                w.panel(s-wide/2+.05+cw*(i+.5), z+.05+ch*j+gap/2, cw-gap, ch-gap, tint, .055)
        w.box(s, z-.16, wide+.3, .22, .16, TRIM, .11)
        if lintel:
            w.box(s, z+high, wide+.36, .14, .3, TRIM, .07)
            w.box(s, z+high+.3, wide*.62, .14, .14, TRIM, .07)
            w.box(s, z+high+.02, .26, .22, .5, TRIM, .11)
    else:
        w.panel(s, z, wide, high, tint, .06)
        if lintel:
            w.panel(s, z+high, wide+.36, .4, TRIM, .06)


def roof(m):
    a, b, w = 8.6, 44.2, 5.2          # flat deck
    e = outline(.6)
    f, mid, r, t = e[5][0], e[7][0], e[9][0], e[11][0]
    y0, y1, y2, y3, y4 = e[0][1], e[6][1], e[8][1], e[10][1], e[12][1]
    k = (y4-y3)/(y4-b)
    hx, hz = t+(w-t)*k, EAVE+(ROOF-EAVE)*k

    def face(points, side):
        pts = [(side*x, y, z) for x, y, z in points]
        if side < 0:
            pts.reverse()
        for i in range(1, len(pts)-1):
            m.tri(pts[0], pts[i], pts[i+1], SLATE)

    for s in (-1, 1):
        face([(w, a, ROOF), (f, y0, EAVE), (f, y1, EAVE), (w, y1, ROOF)], s)
        face([(f, y1, EAVE), (mid, y1, EAVE), (w, y1, ROOF)], s)
        face([(w, y1, ROOF), (mid, y1, EAVE), (mid, y2, EAVE), (w, y2, ROOF)], s)
        face([(mid, y2, EAVE), (r, y2, EAVE), (w, y2, ROOF)], s)
        face([(hx, y3, hz), (w, b, ROOF), (w, y2, ROOF), (r, y2, EAVE), (r, y3, EAVE)], s)
        face([(r, y3, EAVE), (t, y3, EAVE), (hx, y3, hz)], s)
        face([(hx, y3, hz), (t, y3, EAVE), (t, y4, EAVE)], s)
    m.quad((-f, y0, EAVE), (f, y0, EAVE), (w, a, ROOF), (-w, a, ROOF), SLATE)
    m.quad((t, y4, EAVE), (-t, y4, EAVE), (-w, b, ROOF), (w, b, ROOF), SLATE)
    m.cap([e[1], e[2], e[3], e[4]], EAVE, TRIM)

    # The sunken well keeps its low pale rooflight below the deck.
    well = [(-3.85, 38.9), (3.75, 38.9), (3.75, 43.8), (-3.85, 43.8)]
    m.cap([(-w, a), (w, a), (w, b), (-w, b)], ROOF, DECK, [well[::-1]])
    m.sides(well[::-1], 12., well[::-1], ROOF, "b9b6ac")
    m.cap(well, 12., "77766f")
    x0, x1, v0, v1 = -3.1, 2.8, 39.6, 43.1
    c = (v0+v1)/2
    m.sides([(x0, v0), (x1, v0), (x1, v1), (x0, v1)], 12., [(x0, v0), (x1, v0), (x1, v1), (x0, v1)], 13., "d7d9d4")
    m.quad((x0, v0, 13.), (x1, v0, 13.), (x1, c, 13.9), (x0, c, 13.9), "e6e8e3")
    m.quad((x1, v1, 13.), (x0, v1, 13.), (x0, c, 13.9), (x1, c, 13.9), "e6e8e3")
    m.tri((x1, v0, 13.), (x1, v1, 13.), (x1, c, 13.9), "d7d9d4")
    m.tri((x0, v1, 13.), (x0, v0, 13.), (x0, c, 13.9), "d7d9d4")

    # Two front chimneys and the wider ventilation stack.
    for x, y, wide, deep, base in ((-4.45, 8.5, 1.25, 2.95, 12.9), (4.75, 8.5, 1.25, 2.95, 12.9),
                                   (0, 28.3, 2.35, 2.95, ROOF)):
        m.box(x, y, base, wide, deep, 16.3-base, BRICK, top=False, bottom=False)
        m.box(x, y, 16.3, wide+.06, deep+.06, .62, TRIM, top=False)
        m.box(x, y, 16.92, wide+.26, deep+.26, STACK-16.92, TRIM)
        if m.detail:
            m.box(x, y, base, wide+.1, deep+.1, .5 if base == ROOF else 1.45, metal("8d8f8b"), top=False, bottom=False)
            for s in (-1, 1):
                for q in (-.9, 0, .9):
                    m.box(x+s*(wide/2+.03), y+q, 16.42, .05, .5, .36, "3d3a38")


def portico(m):
    # Broad flight, solid cheeks and recessed porch.
    n = 7 if m.detail else 3
    for i in range(n):
        y, z, rise = .1+1.8*i/n, FLOOR*i/n, FLOOR/n
        low = -1.6 if i == 0 else z
        m.quad((-4.3, y, low), (4.3, y, low), (4.3, y, z+rise), (-4.3, y, z+rise), "cfc8b8")
        m.quad((-4.3, y, z+rise), (4.3, y, z+rise), (4.3, y+1.8/n, z+rise), (-4.3, y+1.8/n, z+rise), "ddd7c9")
    m.cap([(-4.3, 1.9), (4.3, 1.9), (4.3, 5.6), (-4.3, 5.6)], FLOOR, "d3ccbd")
    for s in (-1, 1):
        m.box(s*4.95, 1.2, -1.6, 1.3, 1.8, FLOOR+1.6, STONE, bottom=False)
        # Square end pier, then a freestanding tapered Greek Doric shaft.
        m.box(s*4.8, 2.65, FLOOR, 1.04, 1.14, SOFFIT-FLOOR, TRIM, top=False, bottom=False)
        x, y = s*1.5, 2.68
        m.column(x, y, FLOOR, .56, SOFFIT-FLOOR-.42, TRIM, 20 if m.detail else 9, .46, cap=False)
        if m.detail:
            for i in range(20):
                c, d = cos(tau*(i+.5)/20), sin(tau*(i+.5)/20)
                m.beam((x+.555*c, y+.555*d, FLOOR), (x+.457*c, y+.457*d, SOFFIT-.42), .022, "bdb5a4", 3)
            m.column(x, y, SOFFIT-.42, .46, .2, TRIM, 20, .6, cap=False)
        m.box(x, y, SOFFIT-.22, 1.22, 1.1, .22, TRIM, top=False)
        m.box(s*4.8, 2.63, SOFFIT-.22, 1.1, 1.2, .22, TRIM, top=False)
    # Continuous beam and ceiling, left without the donor's name.
    m.box(0, 3.85, SOFFIT, 10.6, 3.5, FRIEZE-SOFFIT, STONE, top=False)

    back = m.wall((-4.3, 5.6), (4.3, 5.6))
    for s, wide, high in ((1.25, 1.35, 2.9), (4.3, 1.7, 3.2), (7.35, 1.35, 2.9)):
        if m.detail:
            back.panel(s, FLOOR, wide+.5, high+.3, TRIM, .04)
            for q in (-1, 1):
                back.panel(s+q*wide/4, FLOOR, wide/2-.05, high-.75, WOOD, .07)
                back.panel(s+q*wide/4, FLOOR+1.2, wide/2-.32, .8, DARK, .09)
            back.panel(s, FLOOR+high-.68, wide, .62, warm("d9aa6c"), .07)
        else:
            back.panel(s, FLOOR, wide, high-.72, WOOD, .06)
            back.panel(s, FLOOR+high-.68, wide, .62, warm("d9aa6c"), .06)
    back.panel(4.3, 5.4, 1.5, 1.25, TRIM, .05)
    if m.detail:
        back.box(4.3, FLOOR+3.5, 2.7, .22, .2, TRIM, .11)
    m.light(0, 3.6, 6.8, 6.5, "ffc487")

    # Stepped stone parapet above the entrance.
    m.box(0, 2.6, EAVE, 11.2, .75, .85, STONE, bottom=False)
    m.box(0, 2.6, EAVE+.85, 5.2, .75, .43, STONE, bottom=False)


def build(m):
    walls = outline()
    # Turn into the porch between the two end piers.
    brickwork = [walls[0], (-4.3, 2.3), (-4.3, 5.6), (4.3, 5.6), (4.3, 2.3)] + walls[5:]
    m.prism(brickwork, BOTTOM, FRIEZE, BRICK, cap=False)
    m.sides(walls, FRIEZE, walls, 9.65, STONE)
    inner = outline(.42)
    eaves = outline(.6)
    m.sides(walls, 9.65, inner, 9.88, TRIM)
    m.sides(inner, 9.88, inner, 10.08, TRIM)
    m.sides(inner, 10.08, eaves, 10.12, "c9c1b0")
    m.sides(eaves, 10.12, eaves, EAVE, TRIM)

    # Each segment as (wall, foot of the visible limestone course).
    sides = m.walls(walls)
    for i, w in enumerate(sides):
        if i in (1, 2, 3):
            continue
        front = i in (0, 4, 5, 19)
        low = -4. if front else .7
        run = w.length
        w.box(run/2, low, run+(.18 if front else .1), .1, 1.25-low, STONE, .05)
        w.box(run/2, FRIEZE-.05, run+.1, .12, .2, TRIM, .06)

    # Entrance front: two floors, two bays either side of the porch.
    for i, bays in ((0, (1.85, 4.75)), (4, (2.3, 5.2))):
        for j, s in enumerate(bays):
            for k, (z, high) in enumerate(((2.1, 2.15), (5.6, 1.9))):
                on = (i, j, k) in ((0, 1, 0), (4, 0, 1))
                opening(m, sides[i], s, z, 1.3, high, tint=window("6f6a5b") if on else DARK)
            sides[i].panel(s, .1, 1.2, .55, "4a4a47", .13)

    # Shorter front pavilion on the flanks. The east side has the grade door.
    for i, east in ((5, True), (19, False)):
        w = sides[i]
        at = (lambda s: s) if east else (lambda s: w.length-s)
        for n, s in enumerate((2.5, 6.4, 10.3)):
            w.panel(at(s), 7.05, 1.05, 1., TRIM, .05)
            if n == 1 and east:
                continue
            opening(m, w, at(s), 2.1, 1.3, 2.15, tint=window("6f6a5b") if (n == 2 and east) else DARK)
        if east:
            w.box(6.4, -4, 2.5, .26, 7.0, STONE, .13)
            w.panel(6.4, -.2, 1.55, 2.5, WOOD, .28)
            w.panel(6.4, -.2+2.05, 1.55, .5, warm("d9aa6c"), .3)
            w.box(6.4, 3.0, 3., .5, .25, TRIM, .25)
            if m.detail:
                w.box(6.4, 3.25, 1.9, .16, 2.35, TRIM, .08)
                for c in (-.27, .27):
                    w.panel(6.4+c, 3.6, .48, 1.55, DARK, .18)
                w.box(6.4, 5.6, 2.2, .34, .2, TRIM, .17)
            else:
                w.panel(6.4, 3.6, 1.05, 1.55, DARK, .06)

    # Three original auditorium windows a side, 8 ft by 18 ft 10 in.
    for i in (7, 17):
        w = sides[i]
        for n in range(3):
            s = w.length/2+(n-1)*5.25
            opening(m, w, s, 2.65, 2.44, 5.74, 3, 5, STAINED, lintel=False)
            # Occupied hall: a few quiet panes, repeated at both scales.
            for col, row in (((0, 0), (1, 0), (2, 0)) if n == 1 else ()):
                w.panel(s-1.17+.78*(col+.5), 2.72+1.128*row, .68, 1.02, window("6c6a55"), .075)
            w.panel(s, 8.39, 2.7, .3, TRIM, .06)
            opening(m, w, s, -1.35, 1.6, 1.15, 3, 1, DARK, lintel=False)

    # Plainer stage end.
    for i in (9, 15):
        w = sides[i]
        for s in (3.2, w.length-3.2):
            opening(m, w, s, 5.6, 1.3, 1.9)
            opening(m, w, s, 2.1, 1.3, 2.15)
    rear = sides[12]
    for s in (4., 8.35, 12.65, 17.):
        opening(m, rear, s, 2.1, 1.3, 2.15, tint=window("6f6a5b") if s == 12.65 else DARK)

    portico(m)
    roof(m)
    with m.drape():
        m.cap([(-4.9, -5.6), (4.9, -5.6), (4.9, .25), (-4.9, .25)], .1, pavers("cbc5b8"))
