"""The Madison Parq, a 1910 brick block running from Madison Avenue to East 27th."""
from math import cos, pi, sin

from art import ashlar, brick, glass, metal, warm, window

# Local +X faces Madison Avenue. Local -Y faces East 27th Street.
E, W, N, S = 21.89, -22.25, 13.52, -17.06
LOT = -8.94                    # shared line with 62 Madison
MID = -7.22                    # rear wing meets the Madison block
WELL = (1.4, 6.2, 5.2)         # west, east and north sides of the light court
NOTCH = (-17.76, -8.9, .66)    # small yard on the west lot line
WING_N = 8.48
OUTLINE = [(W, S), (MID, S), (MID, LOT), (E, LOT), (E, N), (MID, N), (MID, WING_N),
           (W, WING_N), (W, NOTCH[2]), (NOTCH[0], NOTCH[2]), (NOTCH[0], NOTCH[1]),
           (W, NOTCH[1])]

FRONT, REAR = 43.1, 44.5       # surveyed roof decks
BASE, STORY = 8.5, 3.145       # stone base, then eleven brick floors

PLACE = dict(name="The Madison Parq · 66 Madison Avenue", at=[-73.9863453, 40.743747],
             angle=-29.4, group="building", view=[10, 0, 27, 19.05, 48, -28],
             detail=86, replace=[OUTLINE])

BRICK = brick("988475")
COMMON = brick("a39484")
STONE = ashlar("cdc6b8")
TRIM = brick("84705f")
COPING = metal("74867e")
FRAME = metal("2f4640")
PANE = glass("4d616b")
LAMP = window("b3a58c")
SHOP = glass("35444b")
GLOW = warm("a98d62")
DECK = "746c65"
PALE = "c6c6c0"
WOOD = "9a7554"
STEEL = metal("5b5d5d")
SKY = glass("66767b")

# Centre and width of each opening as a share of the Madison front.
MADISON = [(.07, 2.15), (.205, 2.15), (.34, 2.15), (.458, 1.02), (.542, 1.02),
           (.66, 2.15), (.795, 2.15), (.93, 2.15)]
STREET = [(.11, 2.0), (.305, 2.0), (.5, 2.0), (.695, 2.0), (.89, 2.0)]


def occupied(bay, floor, side):
    return (bay * 37 + floor * 23 + side * 11 + bay * floor * 7) % 19 < 4


def opening(m, wall, s, z, w, h, pane, seed, stone=False):
    wall.panel(s, z, w, h, pane, .05)
    if not m.detail:
        return
    wall.box(s, z - .17, w + .24, .3, .17, STONE if stone else TRIM)
    # Dark surrounds, a centre mullion on the wide bays and one meeting rail.
    for t in (-w / 2 + .05, w / 2 - .05):
        wall.panel(s + t, z, .1, h, FRAME, .085)
    if w > 1.5:
        wall.panel(s, z, .2, h, FRAME, .085)
    wall.panel(s, z + h * .5, w, .08, FRAME, .1)
    if not stone and seed % 7 == 2:
        wall.box(s + (w * .24 if w > 1.5 else 0), z + .02, .62, .5, .4, metal("a9aaa5"))


def front(m, wall, bays, side):
    L = wall.length
    mid = L / 2
    wall.panel(mid, 0, L, BASE, STONE, 0)
    wall.panel(mid, BASE, L, FRONT - BASE if side == 0 else REAR - BASE, BRICK, 0)
    # Ledge over the stone base and the paired string courses under the top floors.
    wall.box(mid, 8.2, L, .5, .3, STONE)
    band = BASE + 9 * STORY
    wall.box(mid, band - .12, L, .42, .22, TRIM)
    if m.detail:
        wall.box(mid, band + .3, L, .26, .13, TRIM)
        wall.box(mid, 4.45, L, .3, .24, STONE)
    for i, (t, w) in enumerate(bays):
        s = t * L
        opening(m, wall, s, 5.35, w, 2.1, LAMP if occupied(i, 0, side) else PANE, i, True)
        for floor in range(11):
            z = BASE + floor * STORY + .78
            opening(m, wall, s, z, w, 1.78,
                    LAMP if occupied(i, floor + 1, side) else PANE, i * 5 + floor * 3)


def shops(m, wall, plan):
    """Shopfronts as (start, end, awning colour, lit). Signs are left blank."""
    L = wall.length
    for a, b, awning, on in plan:
        s, w = (a + b) / 2 * L, (b - a) * L - .55
        wall.panel(s, .55, w, 3.2, GLOW if on else SHOP, .05)
        wall.panel(s, 0, w, .55, FRAME, .05)
        wall.panel(s, 3.75, w, .55, FRAME, .07)
        if awning:
            p = [wall.pt(s - w / 2, 3.75, .1), wall.pt(s - w / 2, 2.95, 1.35),
                 wall.pt(s + w / 2, 2.95, 1.35), wall.pt(s + w / 2, 3.75, .1)]
            m.quad(*p, awning)
            m.quad(*p[::-1], awning)
            wall.panel(s, 2.7, w, .25, awning, 1.35)
        if m.detail:
            n = max(2, round(w / 1.5))
            for i in range(1, n):
                wall.panel(s - w / 2 + w * i / n, .55, .09, 3.2, FRAME, .09)


def plain(m, a, b, top, count, z=0):
    """Common-brick yard walls with simple dark windows."""
    wall = m.wall(a, b)
    wall.panel(wall.length / 2, z, wall.length, top - z, COMMON, 0)
    for floor in range(1, 13):
        low = 5.35 if floor == 1 else BASE + (floor - 2) * STORY + .8
        for i in range(count):
            if not m.detail and (i + floor) % 2:
                continue
            lamp = occupied(i + count, floor, 3) and (i + floor) % 2 == 0
            wall.panel(wall.length * (i + .5) / count, low, 1.15, 1.7, LAMP if lamp else PANE, .04)


def tank(m, x, y, deck, base, top, r):
    n = 14 if m.detail else 8
    if m.detail:
        k = r * .66
        for u in (-k, k):
            for v in (-k, k):
                m.box(x + u, y + v, deck, .18, .18, base - deck, STEEL, top=False, bottom=False)
        for z in (base - .2,):
            m.box(x, y, z, r * 1.9, r * 1.9, .2, STEEL)
        for z in (.25, .55, .85):
            m.column(x, y, base + (top - 1 - base) * z, r + .035, .07, STEEL, n, cap=False)
    else:
        m.box(x, y, deck, r * 1.2, r * 1.2, base - deck, STEEL, top=False, bottom=False)
    m.column(x, y, base, r, top - 1 - base, WOOD, n, cap=False)
    m.column(x, y, top - 1, r + .12, 1, "a98058", n, upper=0)


def skylight(m, x, y, z, w, d, h, paint=None):
    m.box(x, y, z, w, d, h, paint or metal("8b8a85"), top=SKY if paint is None else None, bottom=False)


def parapet(m, a, b, z, h, coping=COPING, thick=.36):
    wall = m.wall(a, b)
    paint = BRICK if coping is COPING else COMMON
    wall.box(wall.length / 2, z, wall.length, thick, h, paint, -thick / 2, top=coping)
    if coping is COPING:
        wall.box(wall.length / 2, z + h, wall.length + .1, .62, .16, coping, -.12)


def build(m):
    madison = m.wall((E, LOT), (E, N))
    street = m.wall((W, S), (MID, S))
    front(m, madison, MADISON, 0)
    front(m, street, STREET, 1)
    green, blue = "2b4b41", "53646c"
    shops(m, madison, [(.015, .2, green, True), (.2, .4, green, False), (.4, .625, None, True),
                       (.625, .8, None, False), (.8, .985, blue, True)])
    shops(m, street, [(.02, .36, None, True), (.36, .64, green, False), (.64, .98, None, False)])
    # Barrel canopy over the residential door, north of centre.
    door = .7125 * madison.length
    n = 8 if m.detail else 4
    arc = [(door - 1.25 * cos(pi * i / n), 2.75 + 1.0 * sin(pi * i / n)) for i in range(n + 1)]
    for (s, z), (t, y) in zip(arc, arc[1:]):
        q = [madison.pt(s, z, .1), madison.pt(s, z, 2.7), madison.pt(t, y, 2.7), madison.pt(t, y, .1)]
        m.quad(*q, "6d2f35")
        m.quad(*q[::-1], "6d2f35")
        m.tri(madison.pt(door, 2.75, 2.7), madison.pt(t, y, 2.7), madison.pt(s, z, 2.7), "6d2f35")
    if m.detail:
        for s in (door - 1.2, door + 1.2):
            m.beam(madison.pt(s, 0, 2.6), madison.pt(s, 2.75, 2.6), .045, metal("a58d58"), 5)

    # Lot-line walls and the open court in the middle of the block.
    west, east, north = WELL
    for a, b, top, z in [((east, LOT), (E, LOT), FRONT, 0), ((E, N), (MID, N), FRONT, 0),
                         ((MID, N), (MID, WING_N), FRONT, 0), ((MID, S), (MID, LOT), REAR, 0),
                         ((W, WING_N), (W, NOTCH[2]), REAR, 0), ((W, NOTCH[1]), (W, S), REAR, 0),
                         ((MID, north), (MID, WING_N), REAR, FRONT)]:
        wall = m.wall(a, b)
        wall.panel(wall.length / 2, z, wall.length, top - z, COMMON, 0)
    plain(m, (east, north), (east, LOT), FRONT, 4)
    plain(m, (west, LOT), (west, north), 44.95, 4)
    plain(m, (west, north), (east, north), FRONT, 1)
    plain(m, (MID, WING_N), (W, WING_N), REAR, 5)
    plain(m, (NOTCH[0], NOTCH[2]), (NOTCH[0], NOTCH[1]), REAR, 3)
    plain(m, (W, NOTCH[2]), (NOTCH[0], NOTCH[2]), REAR, 1)
    plain(m, (NOTCH[0], NOTCH[1]), (W, NOTCH[1]), REAR, 1)
    m.cap([(west, LOT), (east, LOT), (east, north), (west, north)], 4.8, "77736c")

    # Front deck, rear deck and the pale low gable between them.
    m.cap([(east, LOT), (E, LOT), (E, N), (MID, N), (MID, north), (east, north)], FRONT, DECK)
    m.cap([(W, S), (MID, S), (MID, WING_N), (W, WING_N), (W, NOTCH[2]), (NOTCH[0], NOTCH[2]),
           (NOTCH[0], NOTCH[1]), (W, NOTCH[1])], REAR, "6d655f")
    gable = [(MID, 45.35), (-5.2, 45.55), (-2.4, 46.95), (west, 44.95)]
    for (x, z), (u, v) in zip(gable, gable[1:]):
        m.quad((x, LOT, z), (u, LOT, v), (u, north, v), (x, north, z), PALE)
        m.quad((x, LOT, 0), (u, LOT, 0), (u, LOT, v), (x, LOT, z), COMMON)
        m.quad((u, north, FRONT), (x, north, FRONT), (x, north, z), (u, north, v), COMMON)
    m.quad((MID, north, REAR), (MID, LOT, REAR), (MID, LOT, 45.35), (MID, north, 45.35), COMMON)

    # Main stair and lift bulkhead with its ribbed roof.
    m.box(-.65, 9.05, FRONT, 10.5, 7.68, 52.15 - FRONT, COMMON, top="67635e", bottom=False)
    # Low roof rooms on the rear wing.
    m.box(-15.9, 4.1, REAR, 2.6, 6.6, 2.7, COMMON, top="6a625c", bottom=False)
    m.box(-10.6, -1.1, REAR, 5.4, 10.2, 2.35, COMMON, top="67605b", bottom=False)
    tank(m, 8.9, 11.1, FRONT, 47.2, 52.3, 1.75)
    tank(m, 8.9, 7.2, FRONT, 47.2, 52.3, 1.75)
    tank(m, -10, -1.3, REAR + 2.35, 47.5, 50.1, 1.45)

    parapet(m, (E, LOT), (E, N), FRONT, 1.15)
    parapet(m, (W, S), (MID, S), REAR, .6)
    parapet(m, (east, LOT), (E - .36, LOT), FRONT, .7, STONE)
    for y in (-5, 1, 7.4):
        for x in (13.1, 17.2):
            skylight(m, x, y, FRONT, 2.3, 1.35, 1.1)
    for x, y in [(-20, -13.3), (-16, -11.6), (-18.6, -15.4), (-12.8, -14.4)]:
        skylight(m, x, y, REAR, 1.3, 1.3, .55)

    if m.detail:
        for x in (-4.2, -1.9, .4):
            m.box(x, 9.05, 52.15, .5, 6.2, .35, "7d7871", bottom=False)
        m.box(3.3, 7.2, 52.15, 1.8, 2.2, .9, metal("7b7f7f"), bottom=False)
        # Flush lights in the pale gable, three to a slope.
        for y in (-6.4, -2.2, 2):
            for x, z in ((-4.1, 46.1), (-.5, 45.95)):
                m.box(x, y, z - .35, .95, .95, .75, metal("8b8a85"), top=SKY, bottom=False)
        # Checkered terrace along the north edge of the rear wing.
        for i in range(12):
            for j in range(2):
                x, y = -21.7 + i, 6.35 + j
                if not (-17.3 < x + .5 < -14.5 and y < 7.5):
                    m.quad((x, y, REAR + .05), (x + 1, y, REAR + .05), (x + 1, y + 1, REAR + .05),
                           (x, y + 1, REAR + .05), "ded9cc" if (i + j) % 2 else "454542")
        for a, b in [((W + .2, WING_N - .1), (MID - .2, WING_N - .1)),
                     ((W + .1, NOTCH[2] + .2), (W + .1, WING_N - .1))]:
            for z in (.55, 1.05):
                m.beam((*a, REAR + z), (*b, REAR + z), .035, STEEL, 4)
        # Vents beside the light court.
        for y in (-5.8, -.4):
            m.box(7, y, FRONT, .9, .7, 1.2, metal("a5a7a3"), bottom=False)
