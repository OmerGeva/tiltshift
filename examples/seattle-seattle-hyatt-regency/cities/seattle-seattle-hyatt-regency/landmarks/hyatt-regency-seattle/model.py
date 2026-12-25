"""Hyatt Regency Seattle, 808 Howell Street.

A white guest slab floats over a wider podium, joined across the alley to the
ballroom block. Howell Street is on the negative Y side, 8th Avenue is on the
negative X side and Stewart Street is on the positive Y side.
"""
from art import clear_glass, glass, metal, pavers, standing_seam, warm, window

TOWER = [(-16.78, -26.95), (16.78, -26.95), (16.78, 26.95), (4.1, 26.95), (4.1, 24.75),
         (-3.9, 24.75), (-3.9, 26.95), (-16.78, 26.95)]
PODIUM = [(-25.65, -31.65), (17.05, -31.65), (19.9, 27.2), (-19.9, 27.2)]
LINK = [(-17.8, 27.2), (19.9, 27.2), (20.1, 41.9), (-17.8, 41.9)]
HALL = [(-18.1, 41.9), (25.1, 41.9), (25.1, 37.3), (64.4, 37.3), (64.4, 76), (-14.9, 76)]

PLACE = dict(
    name="Hyatt Regency Seattle", at=[-122.3342037, 47.6145906], angle=48.8,
    group="building", view=[8, 12, 62, 17.05, 62, -72], detail=60, anchor=[0, 0, 157],
    replace=[PODIUM, LINK, HALL],
    lot=dict(surface="plaza", ground=[
        (-26.9, -32.7), (18.1, -32.7), (21.1, 36.3), (65.5, 36.3), (65.5, 77.1),
        (-15.9, 77.1), (-19.2, 41.9), (-20.9, 27.2)]),
)

WHITE = "f1f1ee"
SOFFIT = "c9c8c3"
ROOF = "d8d8d3"
GRAVEL = "a9aaa6"
JOINT = "cfd0ce"
SHADE = "2b3338"
PANE = glass("51626b")
DARK_PANE = glass("39464d")
BRONZE = metal("4b423c")
LOUVER = metal("555a5e")
FRAME = metal("34383b")
STEEL = metal("b9bfc2")
UNIT = metal("c2c6c6")
ROOMS = [window(c) for c in ("f7dcb0", "f2d2a0", "f8e4c4")]
LOBBY = [warm(c) for c in ("e8bd7a", "d9a964", "c99a58")]

ROWS, PITCH, SILL = 37, 2.93, 41.25
SOFFIT_Z, PARAPET = 40.2, 151.0

HALL_UNITS = [(-6.2, 71.1, 11.6, 2.2, 3.1), (-7, 66.1, 10.1, 3.5, 3), (5.6, 60.8, 11.6, 2.5, 3),
              (4.3, 54.5, 11.9, 3.5, 3), (3.6, 46.1, 11.1, 3.1, 3.7), (47, 70.9, 11.9, 3.1, 3.2),
              (51.1, 62.5, 3.8, 7.5, 2.8), (46.2, 58.1, 5.2, 2.1, 3.1),
              (44.6, 51.3, 6.6, 2.2, 3), (41.6, 41.8, 12.8, 3.8, 3.1)]
TOWER_UNITS = [(9.5, 7.6, 6.9, 2.2), (9.7, .9, 7.2, 1.9), (9.4, -3, 7.9, 2.1),
               (-7.9, -2.9, 2.5, 8.1), (-9.1, -7.7, 8, 1.6)]


def occupied(floor, bay, face, share):
    """The same rooms are lit at both detail levels."""
    k = (floor*floor*31 + bay*47 + face*61 + floor*bay*17 + bay*bay*13) % 101
    return ROOMS[k % 3] if k < share else None


def soffit(m, ring, z, tint=SOFFIT):
    m.quad(*[(*p, z) for p in ring[::-1]], tint)


def inset(ring, d):
    """Shrink a convex, nearly rectangular ring."""
    (a, b), (c, e), (f, g), (h, i) = ring
    return [(a+d, b+d), (c-d, e+d), (f-d, g-d), (h+d, i-d)]


def tray(m, ring, inner, base, deck, top, tint, floor):
    """Walls, parapet and a sunken roof."""
    m.sides(ring, base, ring, top, tint)
    m.cap(ring, top, tint, holes=[inner[::-1]])
    m.sides(inner[::-1], deck, inner[::-1], top, tint)
    m.cap(inner, deck, floor)


def opening(m, w, s, z, wide, high, tint, cross=False):
    w.panel(s, z, wide, high, tint, .05)
    if m.detail:
        w.panel(s, z+high-.2, wide, .2, SHADE, .075)
        if cross:
            w.panel(s, z, .09, high-.2, FRAME, .085)
            w.panel(s, z+high*.46, wide, .09, FRAME, .09)


def guestrooms(m, w, face, count, start, end):
    step = (end-start)/count
    for floor in range(ROWS):
        z = SILL+floor*PITCH
        for bay in range(count):
            opening(m, w, start+step*(bay+.5), z, 1.85, 1.95,
                    occupied(floor, bay, face, 13) or PANE)
        if m.detail and floor % 2 == 0:
            w.panel(w.length/2, z-.52, w.length, .05, JOINT, .025)


def tower(m):
    inner = [(-16.3, -26.47), (16.3, -26.47), (16.3, 26.47), (4.58, 26.47), (4.58, 24.27),
             (-4.38, 24.27), (-4.38, 26.47), (-16.3, 26.47)]
    tray(m, TOWER, inner, SOFFIT_Z, 148.4, PARAPET, WHITE, ROOF)
    soffit(m, [(-16.78, -26.95), (16.78, -26.95), (16.78, 24.75), (-16.78, 24.75)], SOFFIT_Z, SHADE)
    south, east, north_a, _, notch, _, north_b, west = m.walls(TOWER)
    guestrooms(m, south, 0, 9, .8, south.length-.8)
    guestrooms(m, east, 1, 13, 6.3, east.length-.7)
    guestrooms(m, north_a, 2, 3, .9, north_a.length-.9)
    guestrooms(m, north_b, 3, 3, .9, north_b.length-.9)
    guestrooms(m, west, 4, 13, .7, west.length-6.3)
    notch.panel(4, SOFFIT_Z, 5.6, PARAPET-SOFFIT_Z-2.6, DARK_PANE, .06)

    # Core penthouse. The south part is solid, the north part screens open plant.
    m.box(-.05, -5.6, 148.4, 10.2, 18.7, 7.4, UNIT, top=ROOF, bottom=False)
    screen = [(-5.15, 3.75), (5.05, 3.75), (5.05, 24.2), (-5.15, 24.2)]
    tray(m, screen, inset(screen, .3), 148.4, 151.4, 155.6, UNIT, GRAVEL)
    for x, y, w, d in TOWER_UNITS:
        m.box(x, y, 148.4, w, d, 2.8, UNIT, bottom=False)
    if m.detail:
        m.box(.1, 20.4, 151.4, 7.4, 6.6, 1.8, LOUVER, bottom=False)
        m.box(.1, 6.4, 151.4, 7.4, 4.2, 1.8, LOUVER, bottom=False)
        for y in (18.8, 22, 6.4):
            for x in (-1.7, 1.9):
                m.column(x, y, 153.2, 1.25, .35, STEEL, 12, cap=SHADE)
        for x in (-14.4, 14.4):
            m.box(x, 0, 148.4, .5, 47, .55, STEEL, bottom=False)
        m.box(0, -24.4, 148.4, 28, .5, .55, STEEL, bottom=False)


def sky_level(m):
    """The recessed storey between the podium roof and the guest floors."""
    ring = [(-15.5, -25.7), (15.6, -25.7), (15.6, 26.6), (-15.5, 26.6)]
    m.sides(ring, 34.9, ring, SOFFIT_Z, DARK_PANE)
    south, east, _, west = m.walls(ring)
    # Restaurant and lounge around the south corner, plant toward the alley.
    for w, bays, start, end, seed in ((south, 8, 0, south.length, 0), (east, 4, 0, 14, 3),
                                      (west, 4, west.length-14, west.length, 1)):
        step = (end-start)/bays
        for i in range(bays):
            if (i+seed) % 4 != 1:
                w.panel(start+step*(i+.5), 35.4, step*.86, 3.5, LOBBY[(i+seed) % 3], .05)
        if m.detail:
            for i in range(bays+1):
                w.panel(start+step*i, 34.9, .1, 5.3, FRAME, .08)
    east.panel(33.2, 34.9, 38, 5.1, LOUVER, .05)
    if m.detail:
        for i in range(12):
            east.panel(27, 35.4+i*.36, 20, .07, SHADE, .08)
        # Planted corner terrace behind a low glass guard.
        m.quad((-24.6, -30.9, 34.94), (-4, -30.9, 34.94), (-4, -26, 34.94), (-24.2, -26, 34.94),
               pavers("b9ada0"))
        m.quad((-24.2, -26, 34.94), (-16, -26, 34.94), (-16, -9, 34.94), (-22.5, -9, 34.94),
               pavers("b9ada0"))
        for x, y, w, d in ((-14, -30.3, 14, .8), (-21.7, -13, .8, 6), (-17, -9.6, 4, .8)):
            m.box(x, y, 34.94, w, d, .65, FRAME, top="65824b", bottom=False)
        for x, y in ((-22.4, -28.4), (-20.6, -23), (-19.8, -18), (-15, -28.2), (-9, -28.2)):
            m.column(x, y, 34.94, .75, .7, "716154", 8)
        for a, b in ((PODIUM[3], PODIUM[0]), (PODIUM[0], PODIUM[1])):
            w = m.wall(a, b)
            w.panel(w.length/2, 35.9, w.length, .75, clear_glass("b9d6da"), -.25)


def podium(m):
    # The white box hovers over a glass lobby.
    tray(m, PODIUM, inset(PODIUM, .45), 8.3, 34.9, 35.9, WHITE, GRAVEL)
    soffit(m, PODIUM, 8.3)
    south, east, _, west = m.walls(PODIUM)
    plans = ((south, 5, 7, 2.9, 2.2), (east, 6, 10, 1.4, 4.6), (west, 7, 11, .9, 1.3))
    for w, face, count, start, end in plans:
        step = (w.length-start-end)/count
        for row in range(5):
            z = 10.3+row*5
            for i in range(count):
                opening(m, w, start+step*(i+.5), z, 2.75, 2.9,
                        occupied(row, i, face, 20) or DARK_PANE, True)
            if m.detail:
                w.panel(w.length/2, z-1.05, w.length, .055, JOINT, .025)

    # On 8th Avenue the white wall steps down toward the alley.
    drop = [(-22.65, -1), (-17, -1), (-15, 27.2), (-19.9, 27.2)]
    m.sides(drop, 4.2, drop, 8.3, WHITE)
    soffit(m, drop, 4.2)
    w = m.wall(drop[3], drop[0])
    for i in range(5):
        opening(m, w, 3.2+5.2*i, 5.1, 2.75, 2.7, occupied(9, i, 7, 20) or DARK_PANE, True)

    lobby = [(-21.6, -28.2), (13.6, -28.2), (16.3, 27.2), (-16.6, 27.2)]
    m.sides(lobby, -.6, lobby, 8.3, DARK_PANE)
    for w, bays, seed in zip(m.walls(lobby), (8, 12, 0, 12), (0, 2, 0, 1)):
        step = w.length/bays if bays else 0
        for i in range(bays):
            s = step*(i+.5)
            if (i*5+seed) % 7 != 3:
                w.panel(s, .5, step*.9, 7.4, LOBBY[(i*2+seed) % 3], .05)
            if m.detail:
                w.panel(step*i, 0, .16, 8.3, FRAME, .1)
                w.panel(s, 4.2, step, .1, FRAME, .09)
                w.panel(s, 6.3, step, .1, FRAME, .09)
                if i % 2:
                    w.panel(step*i, 0, .95, 8.3, "6c5c50", .075)
    entries(m)


def entries(m):
    """Glass entrance canopies, blank fascias and plain flags."""
    for a, b, s, flag in ((PODIUM[0], PODIUM[1], 23.5, 12.5), (PODIUM[1], PODIUM[2], 31, 22)):
        w = m.wall(a, b)
        w.box(s, 4.15, 11, 4.4, .2, STEEL, -1.4)
        w.box(s, 4.35, 8, .12, .75, FRAME, .7)
        w.panel(s, .1, 4.6, 3.6, SHADE, -2.75 if a == PODIUM[0] else -2.5)
        for i, tint in enumerate(("a34a4c", "3f7a58", "56476f", "3f6fa5")):
            t = flag+i*1.25
            root, tip = w.pt(t, 9, 0), w.pt(t, 11.1, 2.1)
            m.wire(root, tip, .055, STEEL)
            m.quad(w.pt(t, 10.95, 1.95), w.pt(t, 9.7, .75), w.pt(t+.3, 8.1, .85),
                   w.pt(t+.3, 9.3, 1.9), tint)
        if m.detail:
            for d in (-4.6, -1.5, 1.5, 4.6):
                m.beam(w.pt(s+d, 8.3, -2.6), w.pt(s+d, 4.35, .3), .05, STEEL, 4)
        m.light(*w.xy(s, -.6), 3.9, 8, "ffd293")
    if m.detail:
        for i in range(9):
            m.column(18.9+i*.13, -12+i*3.2, 0, .13, .95, STEEL, 8)


def link(m):
    """Bronze metal and glass rooms bridge the open alley."""
    m.box(1.1, 34.55, 5.6, 30, 14.7, 35.4, BRONZE, top=standing_seam("cfd2cf"), bottom=False)
    east = [(16.1, 27.2), (19.9, 27.2), (20.1, 41.9), (16.1, 41.9)]
    west = [(-17.8, 27.2), (-13.9, 27.2), (-13.9, 41.9), (-17.8, 41.9)]
    m.prism(east, 5.6, 35, BRONZE, GRAVEL)
    m.prism(west, 5.6, 30, DARK_PANE, GRAVEL)
    soffit(m, LINK, 5.6)
    e, w = m.wall(east[1], east[2]), m.wall(west[3], west[0])
    upper = m.wall((-13.9, 41.9), (-13.9, 27.2))
    e.panel(7.35, 30.4, 14.4, 2.9, DARK_PANE, .04)
    for i in (0, 2, 3, 5):
        e.panel(1.35+2.4*i, 30.4, 2.2, 2.9, LOBBY[i % 3], .05)
    for row in range(5):
        for i in range(4):
            if (row*3+i*5) % 7 < 2:
                w.panel(1.85+3.67*i, 6.4+4.7*row, 3.4, 3.6, LOBBY[(row+i) % 3], .05)
    if m.detail:
        for i in range(9):
            w.panel(1.84*i, 5.6, .11, 24.4, FRAME, .08)
        for row in range(1, 6):
            w.panel(7.35, 5.6+4.7*row, 14.7, .22, STEEL, .09)
        for i in range(5):
            upper.panel(3.67*i, 30, .1, 11, FRAME, .05)
        for i in range(1, 12):
            e.panel(7.35, 5.6+2.05*i, 14.7, .05, "3b332f", .04)
    upper.panel(7.35, 30.4, 14.7, 9.6, DARK_PANE, .03)
    m.light(1, 34.5, 5.2, 9, "ffd6a0")


def ballrooms(m):
    # Street base, a deep-set window wall along Stewart, then plain white boxes.
    base = [(-17.1, 41.9), (25.1, 41.9), (25.1, 37.3), (64.4, 37.3), (64.4, 74), (-13.8, 74)]
    m.sides(base, -.6, base, 8.6, "6e6a66")
    m.prism(HALL, 8.6, 16.6, WHITE, SOFFIT)
    m.quad((-14.9, 76, 8.6), (64.4, 76, 8.6), (64.4, 74, 8.6), (-13.8, 74, 8.6), SOFFIT)
    recess = [(-18, 42.8), (25.1, 42.8), (25.1, 37.3), (64.4, 37.3), (64.4, 73.4), (-15.2, 73.4)]
    m.sides(recess, 16.6, recess, 22.6, WHITE)
    inner = [(-17.6, 42.35), (25.55, 42.35), (25.55, 37.75), (63.95, 37.75), (63.95, 75.55),
             (-14.45, 75.55)]
    tray(m, HALL, inner, 22.6, 42.9, 43.6, WHITE, ROOF)
    m.quad((-14.9, 76, 22.6), (64.4, 76, 22.6), (64.4, 73.4, 22.6), (-15.2, 73.4, 22.6), SOFFIT)

    street = m.wall(recess[4], recess[5])
    street.panel(street.length/2, 16.7, street.length, 5.9, DARK_PANE, .04)
    shop = m.wall(base[4], base[5])
    avenue = m.wall(base[5], base[0])
    for i in range(20):
        s = street.length*(i+.5)/20
        if (i*7) % 11 < 5:
            street.panel(s, 17.2, 3.4, 4.6, LOBBY[i % 3], .07)
        if m.detail:
            street.panel(s-street.length/40, 16.6, .13, 6, FRAME, .1)
    for w, bays in ((shop, 14), (avenue, 5)):
        w.panel(w.length/2, .4, w.length-.8, 5.2, DARK_PANE, .04)
        for i in range(bays):
            if (i*5) % 7 < 3:
                w.panel(w.length*(i+.5)/bays, .4, 4.7, 5.2, LOBBY[i % 3], .06)
            if m.detail:
                w.panel(w.length*i/bays+.4, .4, .5, 5.2, "6e6a66", .09)
    shop.box(shop.length/2, 6.1, shop.length-1, 2.2, .18, STEEL, 1.1)

    court = m.wall(HALL[2], HALL[3])
    court.panel(20, .3, 9, 4.6, LOUVER, .05)
    court.panel(33, .3, 5, 4.6, DARK_PANE, .05)
    if m.detail:
        for w in m.walls(HALL):
            for z in (12.6, 27.8, 33, 38.2):
                w.panel(w.length/2, z, w.length, .06, JOINT, .03)
            n = max(1, round(w.length/8.6))
            for i in range(1, n):
                w.panel(w.length*i/n, 22.6, .05, 20.4, JOINT, .028)
        for x in range(-10, 62, 9):
            m.light(x, 74.8, 5.8, 3.4, "ffd6a0")

    # Rooftop plant follows the survey positions.
    for x, y, w, d, h in HALL_UNITS:
        m.box(x, y, 42.9, w, d, h, UNIT, bottom=False)
        if m.detail:
            m.box(x, y, 42.9+h, w*.9, d*.55, .18, STEEL, bottom=False)
    m.box(56.3, 47.1, 42.9, 8.5, 13.1, 7.3, WHITE, top=ROOF, bottom=False)
    m.box(25.9, 58.7, 42.9, 7.2, 11.8, 6.5, UNIT, bottom=False)
    if m.detail:
        for i in range(3):
            m.column(25.9, 54.8+3.9*i, 49.4, 1.7, .55, STEEL, 16, cap=SHADE)
    else:
        m.quad((24.4, 53.3, 49.5), (27.4, 53.3, 49.5), (27.4, 64.1, 49.5), (24.4, 64.1, 49.5), SHADE)


def build(m):
    tower(m)
    sky_level(m)
    podium(m)
    link(m)
    ballrooms(m)
