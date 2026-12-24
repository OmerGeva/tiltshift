"""Moontower, 2204 San Antonio Street, Austin.

Local +X faces San Antonio Street. The plan, heading and overall height come
from the municipal survey. Storeys, setbacks and openings are drawn by eye.
"""
from zlib import crc32
from art import (clear_glass, curtain, glass, leaf, lit, metal, pavers, rectangle,
                 turf, washed, water, window)

PLACE = dict(name="Moontower", at=[-97.7431344, 30.2856676], angle=-4.8,
             group="building", view=[2, 0, 27, 18.7, 57, -55], detail=60,
             replace=[[0, 0, 4, 4]], clear=[[0, 0, 35.0, 45.2]],
             anchor=[0, 0, 57.6])

WHITE, DARK, GREY = "ebe8e1", "54565e", "94959a"
CMU, CONCRETE = "b39f84", "bdb9b0"
FRAME = metal("454850")
TEAL = curtain("3f7f8c")
PANES = [glass("4d8288"), glass("5b9293"), glass("3f7079")]
ROOMS = [window("ffd59a"), window("ffe3b8"), window("f7c98c")]

W, D, T = 17.65, 22.7, 15.7        # half width, half depth, tower's east face
S1, N0, COURT = -5.3, 3.3, 7.0     # the courtyard slot and its back wall
F, ROOF, TOP = 2.93, 54.88, 56.8   # storey, main roof slab, surveyed top


def level(n):
    """Floor height. A tall lobby and mezzanine sit under 16 equal storeys."""
    return 8 + F*(n-3)


def pane(w, s, z, width, height, key, out=.12):
    h = crc32(f"{key}/{s:.1f}/{z:.1f}".encode())
    paint = ROOMS[h//7 % 3] if h % 100 < 19 else PANES[h//11 % 3]
    w.panel(s, z, width, height, paint, out)
    if w.model.detail and width > 1.2:
        w.panel(s+width*.17, z, .07, height, FRAME, out+.04)


def strip(w, a, b, low, high, key, first=0):
    """A dark vertical ribbon through the white wall, one window per storey."""
    w.panel((a+b)/2, level(low), b-a, level(high+1)-level(low), DARK, .06)
    for n in range(low+first, high+1):
        pane(w, (a+b)/2, level(n)+.78, b-a-.08, 1.55, key)


def banded(w, a, b, low, high, columns, key):
    """Grey field, dark slab bands and windows between them in a white border."""
    c, width = (a+b)/2, b-a
    w.panel(c, level(low), width, level(high+1)-level(low)-.55, GREY, .05)
    for n in range(low, high+1):
        w.panel(c, level(n)-.32, width, 1.2, DARK, .09)
        for s, size in columns:
            pane(w, a+s, level(n)+.9, size, 1.68, key, .13)


def bay(m, x0, x1, y0, y1, low, top):
    """Projecting corner bay of continuous glass inside a dark metal frame."""
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    z = level(low)
    ring = rectangle(x, y, w, d)
    m.sides(ring, z, ring, top, TEAL)
    m.box(x, y, z-.3, w+.3, d+.3, .5, FRAME)
    m.box(x, y, top-.15, w+.3, d+.3, .45, FRAME)
    for wall in m.walls(ring):
        n = low+1
        while level(n) < top-1:
            wall.panel(wall.length/2, level(n)-.16, wall.length, .32, FRAME, .06)
            n += 1
        if m.detail:
            for i in (1, 2):
                wall.panel(wall.length*i/3, z, .08, top-z, FRAME, .09)
        for s in (.12, wall.length-.12):
            wall.panel(s, z, .24, top-z, FRAME, .1)


def storefront(m, w, z, h, step, paint, out=.05):
    w.panel(w.length/2, z, w.length, h, paint, out)
    count = max(1, round(w.length/step))
    if m.detail:
        for i in range(count+1):
            w.panel(.06+(w.length-.12)*i/count, z, .12, h, FRAME, out+.05)


def parapet(m, a, b, z, h, paint=WHITE, cap=DARK, thick=.36):
    w = m.wall(a, b)
    w.box(w.length/2, z, w.length, thick, h, paint, -thick/2, top=cap)


def base(m):
    # The lobby is set behind the mezzanine on San Antonio Street.
    lobby = [(-W, -D), (16.3, -D), (16.3, D), (-W, D)]
    m.prism(lobby, -3, 4.4, CMU, cap=False)
    full = rectangle(0, 0, 2*W, 2*D)
    m.sides(full, 4.4, full, 8, DARK)
    m.quad((16.3, D, 4.4), (W, D, 4.4), (W, -D, 4.4), (16.3, -D, 4.4), "a87f56")
    front = m.wall((16.3, -D), (16.3, D))
    storefront(m, front, .35, 4.0, 2.4, curtain("4d6468"))
    upper = m.wall((W, -D), (W, D))
    storefront(m, upper, 4.95, 2.6, 2.1, curtain("447078"))
    upper.panel(D, 4.4, 2*D, .5, FRAME, .12)
    upper.panel(D, 7.6, 2*D, .5, FRAME, .12)
    for y in (-D+.45, -15.4, -8.2, -2.7, 2.7, 9.2, 16, D-.45):
        m.box(17.0, y, -3, .7, .7, 7.4, CONCRETE, bottom=False)
    # Raised concrete planters either side of the entrance.
    for y, d in ((-12.7, 19), (12.7, 19)):
        m.box(17.15, y, -3, 1.0, d, 3.75, CONCRETE, top=leaf("71875a"), bottom=False)
    m.box(16.95, 0, -3, 1.3, 5.4, 3.18, CONCRETE, bottom=False)
    front.panel(D, .3, 2.6, 3.0, glass("2d4449"), .16)
    if m.detail:
        for s in (-1.3, 0, 1.3):
            front.panel(D+s, .3, .11, 3.0, FRAME, .2)
    m.light(17.5, 0, 3.7, 7.5, "ffd29a", True)
    for y in (-14, 14):
        m.light(17.3, y, 3.8, 6, "ffd8a8")

    south = m.wall((-W, -D), (W, -D))
    south.panel(8.4, -.4, 5.8, 3.7, glass("2b2e31"), .06)       # garage door
    south.panel(17.2, -.1, 1.3, 2.5, DARK, .06)
    if m.detail:
        for z in (.5, 1.4, 2.3):
            south.panel(8.4, z, 5.8, .08, GREY, .1)
    # Glass turns the corner on the first three levels.
    for z, h in ((.35, 3.8), (4.95, 2.6), (8.35, 2.25)):
        south.panel(31.7 if z > 1 else 31.1, z, 7.0 if z > 1 else 5.6, h, curtain("447078"), .07)
        if m.detail:
            for i in range(3):
                south.panel(29.9+i*1.8, z, .1, h, FRAME, .11)


def podium_sides(m):
    """Vertical ribbons on the lower south, north and west elevations."""
    low, high = 4.4, level(6)
    south = m.wall((-W, -D), (W, -D))
    north = m.wall((W, D), (-W, D))
    west = m.wall((-W, D), (-W, -D))
    ribbons = [(south, 28.1, [(1.3, .8), (4.0, 1.1), (7.6, .8), (10.1, .8), (13.2, 1.1),
                              (16.0, .8), (19.0, 1.1), (22.1, .8), (25.4, 1.4)]),
               (north, 35.3, [(3.0, 1.4), (7.2, .8), (10.5, 1.1), (14.2, .8), (17.4, .8),
                              (21.1, 1.1), (24.8, .8), (28.3, 1.1), (32.6, .8)]),
               (west, 45.4, [(2.6+i*3.35, (.8, 1.1, .8, 1.4)[i % 4]) for i in range(13)])]
    for k, (w, end, columns) in enumerate(ribbons):
        w.panel(end/2, low, end, 8-low, WHITE, .035)
        for s, size in columns:
            w.panel(s, low, size, high-low, DARK, .06)
            for z in (5.3, *(level(n)+.78 for n in (3, 4, 5))):
                pane(w, s, z, size-.08, 1.5, f"p{k}")


def body(m):
    # L3-L5 podium wings either side of the courtyard.
    z, y6 = 8, level(6)
    outer = [(-W, -D), (W, -D), (W, S1), (COURT, S1), (COURT, N0), (W, N0), (W, D), (-W, D)]
    for i, (a, b) in enumerate(zip(outer, outer[1:]+outer[:1])):
        m.quad((*a, z), (*b, z), (*b, y6), (*a, y6), DARK if i in (2, 3) else WHITE)
    for y0, y1 in ((-D, S1), (N0, D)):
        m.quad((T, y0, y6), (W, y0, y6), (W, y1, y6), (T, y1, y6), pavers("aaa69d"))
        # Terrace parapets continue the podium wall.
        parapet(m, (W, y0), (W, y1), y6, 1.05)
    parapet(m, (T, -D), (W-.36, -D), y6, 1.05)
    parapet(m, (W-.36, S1), (T, S1), y6, 1.05)
    parapet(m, (T, N0), (W-.36, N0), y6, 1.05)
    parapet(m, (W-.36, D), (T, D), y6, 1.05)

    # Main tower, stepped around the lower pool deck.
    deck = level(18)
    main = [(-W, -D), (.9, -D), (.9, -13), (4.5, -13), (4.5, S1), (COURT, S1),
            (COURT, N0), (T, N0), (T, D), (-W, D)]
    for i, (a, b) in enumerate(zip(main, main[1:]+main[:1])):
        low = deck if i in (1, 2, 3) else y6
        paint = DARK if i == 5 else WHITE
        m.quad((*a, low), (*b, low), (*b, ROOF), (*a, ROOF), paint)
    m.quad((4.5, S1, deck), (COURT, S1, deck), (COURT, S1, ROOF), (4.5, S1, ROOF), WHITE)
    m.cap(main, ROOF, "d8d5cd")
    wing = [(.9, -D), (T, -D), (T, S1), (COURT, S1)]
    for i, (a, b) in enumerate(zip(wing, wing[1:])):
        m.quad((*a, y6), (*b, y6), (*b, deck), (*a, deck), DARK if i == 2 else WHITE)
    m.cap([(.9, -D), (T, -D), (T, S1), (4.5, S1), (4.5, -13), (.9, -13)], deck, pavers("b4afa6"))
    # A shallow parapet with the dark coping seen on every roof edge.
    for a, b in (((-W, D), (-W, -D)), ((-W+.36, -D), (.9, -D)), ((COURT, S1), (COURT, N0)),
                 ((COURT, N0), (T, N0)), ((T, N0+.36), (T, D)), ((T-.36, D), (-W+.36, D))):
        parapet(m, a, b, ROOF, .95, DARK if a == (COURT, S1) else WHITE)


def east(m):
    south = m.wall((T, -D), (T, S1))
    a = [(4.9, 6.6), (8.7, 10.4), (13.6, 14.4), (15.4, 17.2)]
    b = [(5.8, 7.5), (9.7, 11.4), (14.4, 15.2), (16.3, 17.1)]
    for low, high, ribbons in ((15, 17, a), (12, 14, b), (9, 11, a), (7, 8, b)):
        for p, q in ribbons:
            strip(south, p, q, low, high, "es")
    north = m.wall((T, N0), (T, D))
    a = [(5.7, 7.4), (10.2, 11.9), (13.5, 14.3)]
    b = [(.9, 1.7), (3.4, 4.2), (6.6, 8.3), (11.2, 12.9), (14.4, 15.2)]
    for low, high, ribbons in ((15, 18, a), (12, 14, b), (9, 11, [(.6, 2.3)]+a), (7, 8, b)):
        for p, q in ribbons:
            strip(north, p, q, low, high, "en")
    # A dark recessed-looking storey separates tower and podium.
    for w, doors in ((south, (2.4, 9.5, 14)), (north, (2.2, 10.5, 16.8))):
        w.panel(w.length/2, level(6), w.length, F, DARK, .04)
        for i, s in enumerate(doors):
            pane(w, s, level(6)+.1, 1.0 if i else 2.8, 2.2, "door")

    south = m.wall((W, -D), (W, S1))
    south.panel(8.7, 8, 17.4, F, DARK, .04)
    storefront(m, m.wall((W, -D), (W, S1)), 8.4, 2.2, 2.2, curtain("37545b"), .08)
    for p, q in ((1.0, 1.8), (6.0, 7.6), (10.1, 11.7), (15.2, 16.0)):
        strip(south, p, q, 4, 5, "ps")
    north = m.wall((W, N0), (W, D))
    for p, q in ((1.0, 1.8), (6.2, 7.8), (11.0, 13.6), (17.4, 19.2)):
        strip(north, p, q, 3, 5, "pn")

    bay(m, 11.9, T+.35, -D-.35, -19.1, 7, level(18)-.35)
    bay(m, 12.0, T+.35, 19.1, D+.35, 7, ROOF-.5)
    bay(m, 11.8, T+.35, N0-.35, 7.3, 15, ROOF-.5)


def courtyard(m):
    back = m.wall((COURT, S1), (COURT, N0))
    for n in range(3, 18):
        for i in range(4):
            pane(back, 1.15+i*2.1, level(n)+.8, .95, 1.5, "back", .06)
    back.panel(4.3, level(18)+.35, 8.0, 2.0, TEAL, .06)
    if m.detail:
        for i in range(1, 6):
            back.panel(.3+i*8/6, level(18)+.35, .08, 2.0, FRAME, .1)
    side = m.wall((COURT, N0), (T, N0))          # south face of the north wing
    for low, high, p in ((12, 14, 5.4), (9, 11, 6.2), (7, 8, 5.4)):
        strip(side, p, p+.9, low, high, "cn")
    side = m.wall((T, S1), (COURT, S1))
    for n in range(7, 18):
        pane(side, 2.2, level(n)+.78, .9, 1.5, "cs", .06)
    # Third-floor terrace.
    m.quad((COURT, S1, 8), (W, S1, 8), (W, N0, 8), (COURT, N0, 8), turf("7b955e"))
    m.box(8.0, -1, 8.02, 1.6, 7.6, .7, DARK, top=leaf("58784a"), bottom=False)
    m.box(12.6, 2.2, 8.02, 8.0, 1.5, .5, CONCRETE, top=leaf("7a915a"), bottom=False)
    m.quad((W-.1, S1, 8), (W-.1, N0, 8), (W-.1, N0, 9.1), (W-.1, S1, 9.1), clear_glass("a9cfd2"))
    if m.detail:
        for x, y in ((11.5, -3.6), (13.6, -1.2), (15.4, -3.4)):
            m.box(x, y, 8.02, 1.5, .9, .7, "d8d2c4", bottom=False)
            for dy in (-.85, .85):
                m.box(x, y+dy, 8.02, 1.3, .45, .42, "b8573c", bottom=False)
    m.light(12.5, -1, 10.2, 7, "ffcf95")


def elevations(m):
    south = m.wall((-W, -D), (T, -D))
    south.panel(9.0, level(6), 18, .95, DARK, .05)
    south.panel(25.95, level(6), 14.8, F, DARK, .05)
    banded(south, 0, 16.9, 7, 18,
           [(1.5, .8), (3.8, .8), (6.9, .8), (9.7, 1.6), (13.4, .8), (15.8, .8)], "s")
    # The narrow service recess between the grey field and the white corner.
    south.panel(18.4, level(6), .8, ROOF-level(6)+.5, "3d3f45", .06)
    for p, q, low, high in ((19.5, 21.2, 7, 17), (23.7, 24.6, 7, 17)):
        strip(south, p, q, low, high, "sw")

    north = m.wall((T, D), (-W, D))
    north.panel(16.7, level(6), 33.35, .95, DARK, .05)
    strip(north, 4.6, 5.5, 7, 18, "nw")
    banded(north, 7.0, 33.35, 7, 18,
           [(2.0+i*2.75, 1.6 if i % 4 == 2 else .8) for i in range(9)], "n")

    west = m.wall((-W, D), (-W, -D))
    west.panel(22.7, level(6), 45.4, .95, DARK, .05)
    banded(west, 0, 33.2, 7, 18,
           [(1.6+i*2.7, 1.6 if i % 3 == 1 else .8) for i in range(12)], "w")
    banded(west, 35.0, 45.4, 7, 18, [(1.5, .8), (4.2, 1.6), (6.9, .8), (9.2, .8)], "w2")


def pool(m):
    z = level(18)
    # White picture frame around the deck. The south-east corner stays open.
    h = TOP-ROOF
    low = ROOF
    t = .75
    for a, b in (((.9, -D), (T, -D)), ((T, -D+t), (T, S1)), ((T-t, S1), (4.5, S1))):
        w = m.wall(a, b)
        w.box(w.length/2, low, w.length, t, h, WHITE, -t/2, top=DARK)
    # The solid wall behind the deck reaches the same height.
    m.box(.72, -17.9, ROOF, .36, 9.6, h, WHITE, top=DARK, bottom=False)
    m.box(2.7, -12.82, ROOF, 3.6, .36, h, WHITE, top=DARK, bottom=False)
    m.box(4.32, -9.15, ROOF, .36, 7.0, h, WHITE, top=DARK, bottom=False)
    south = m.wall((.9, -D), (T, -D))
    for a, b in ((0, .7), (2.7, 4.7), (6.2, 10.6)):
        south.box((a+b)/2, z, b-a, t, low-z, WHITE, -t/2)
    front = m.wall((T, -D), (T, S1))
    for a, b in ((3.4, 5.0), (6.9, 9.0)):
        front.box((a+b)/2, z, b-a, t, low-z, WHITE, -t/2)
        m.box(T-t-.09, -D+(a+b)/2, z+.1, .16, b-a-.2, 2.3, leaf("4f7142"), bottom=False)
    m.box(4.9, S1-t/2, z, .8, t, low-z, WHITE, bottom=False)
    m.box(T-.2, S1-.2, z, .4, .4, low-z, WHITE, bottom=False)
    rail = clear_glass("a9cfd2")
    for w, spans in ((south, ((.7, 2.7), (4.7, 6.2), (10.6, 14.8))),
                     (front, ((0, 3.4), (5.0, 6.9), (9.0, 17.0)))):
        for a, b in spans:
            w.panel((a+b)/2, z+.08, b-a, 1.1, rail, -.12)
            if m.detail:
                w.box((a+b)/2, z+1.18, b-a, .07, .07, FRAME, -.12)
    m.wall((T-.4, S1), (5.3, S1)).panel(5, z+.08, 10, 1.1, rail, -.12)
    # Blank, coloured band in place of the name on the street side.
    front.box(5.9, TOP-1.25, 10.4, .22, .8, lit("f2622e"), .2)

    m.box(11.9, -12.9, z+.02, 4.2, 12.4, .3, "e6e1d6", bottom=False)
    m.quad((10.2, -15.6, z+.36), (13.6, -15.6, z+.36), (13.6, -7.1, z+.36),
           (10.2, -7.1, z+.36), water("3fb0bd"))
    m.quad((10.2, -18.7, z+.36), (13.6, -18.7, z+.36), (13.6, -15.6, z+.36),
           (10.2, -15.6, z+.36), water("9ad9d5"))
    m.box(8.0, -15.8, z+.02, 3.4, 4.2, .34, "9a6b45", bottom=False)
    m.tree(8.0, -15.8, z+.3, 5.2, "oak")
    m.box(5.6, -9.2, z+.02, .9, 6.6, .65, DARK, top=leaf("6f8c50"), bottom=False)
    if m.detail:
        for i in range(5):
            y = -12.6+i*1.35
            m.box(8.1, y, z+.25, 1.7, .62, .14, "a9d3b2")
            m.box(7.15, y, z+.36, .5, .62, .5, "a9d3b2")
        for y in (-18, -16.8):
            m.box(11.9, y, z+.38, 1.7, .6, .22, "f4f2ec")
        for x, y in ((3, -20.5), (5.6, -20.3)):
            m.column(x, y, z, .55, .72, "d9d2c5", 8)
    m.light(11.9, -12.9, z+1.2, 9, "79dbe2")
    m.light(6, -19, z+2.4, 6, "ffd39b")


def roof(m):
    # Low lift and corridor overrun, kept beneath the surveyed high point.
    m.box(-.9, -2.6, ROOF, 6.6, 18.6, 1.62, DARK, top="e6e3dc", bottom=False)
    m.box(-.6, 8.4, ROOF, 3.4, 3.0, 1.2, GREY, top="cfccc5", bottom=False)
    unit, lid = metal("777a7d"), metal("4a4d50")
    # Condenser rows: x, y, columns, rows.
    for x, y, nx, ny in ((-12.4, 5.6, 4, 6), (-9.6, 17.6, 5, 3), (4.6, 14.2, 4, 6),
                         (-14.0, -14.2, 4, 6), (-6.8, -17.6, 3, 4), (11.8, 12.2, 2, 5)):
        if not m.detail:
            m.box(x, y, ROOF, nx*1.55-.6, ny*1.45-.5, .85, unit, top=lid, bottom=False)
            continue
        for i in range(nx):
            px = x+(i-(nx-1)/2)*1.55
            for j in range(ny):
                m.box(px, y+(j-(ny-1)/2)*1.45, ROOF, .9, .9, .85, unit, top=lid, bottom=False)
    duct = metal("a9adaf")
    m.beam((3.4, -4.6, ROOF+.75), (3.4, 5.4, ROOF+.75), .5, duct, 8 if m.detail else 4)
    if m.detail:
        for x, y in ((-15.8, 12), (-15.6, -4), (9.2, 19.8), (-3, 20.6), (-7.2, 1)):
            m.column(x, y, ROOF, .16, .9, duct, 6)
        m.box(-7.2, 9.4, ROOF, 1.3, 1.3, .6, GREY, bottom=False)


def build(m):
    base(m)
    body(m)
    podium_sides(m)
    elevations(m)
    east(m)
    courtyard(m)
    pool(m)
    roof(m)
