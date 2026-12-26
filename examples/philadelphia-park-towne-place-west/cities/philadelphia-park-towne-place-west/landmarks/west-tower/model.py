"""Park Towne Place, West Tower. Northwest slab of the four on the Parkway, 1959.

The origin is under the middle of the roof. The street is on the negative Y
side, so -X is the southeast end with the entrance canopy and +Y the car court.
Walls, roof levels and balcony slabs follow federal lidar.
"""
from zlib import crc32

from art import ashlar, brick, glass, metal, pavers, rectangle, warm

PLACE = dict(
    name="Park Towne Place West Tower",
    at=[-75.1777728, 39.9616884],
    angle=143.8,
    group="attraction",
    view=[0, 0, 25, 18.35, 60, 12],
    detail=70,
    replace=[[-30.7, -10.5, 30.7, 10.5]],
    lot=dict(ground=[-38.8, -17.5, 34.5, 14.2], surface="lawn"),
)

BRICK = brick("e0cba6")
PIER = brick("dbc6a1")
SHADE = brick("b7a283")
CONCRETE = ashlar("ddd8ca")
UNDER = ashlar("aaa598")
ALUMINUM = metal("bcc4c5")
DARK = metal("44484a")
ROOF = "e6e6e1"
CURB = "d3d2cb"
PANE = glass("4d6b74")
DRAPED = glass("93a9a7")
DOOR = glass("385059")
RAIL = glass("84a8b0")
OPENING = glass("272c2f")
LAMP = warm("93a9a7")
PAVING = pavers("cfc4b0")
SHRUB = "66774c"

HALF, DEPTH = 30.7, 10.5
FLOORS = 18
PITCH = 2.637                    # from the measured balcony slabs
SLAB = 48.1                      # top of the slab over the highest floor
ROOFTOP = 48.85
PIER_W = .75                     # brick returns at the ends of the long faces
SILL, HEAD = .74, .32            # window sill above and head below each slab
BAY = 1.196                      # one sash; 50 fit between the brick returns
BAYS = 50
# Balcony stacks: center X, width, reach from the wall.
STACKS = {-1: [(-22.45, 6.3, 1.45), (19.95, 6.3, 1.75)],
          1: [(-22.2, 6.0, 1.75), (19.85, 6.0, 1.5)]}


def slab(k):
    """Top of the floor slab, counted down from the roof slab."""
    return SLAB - PITCH * k


def pick(*key):
    return crc32("/".join(map(str, key)).encode()) % 997


def bands(m):
    """Brick spandrels stand proud of continuous window ribbons."""
    width = 2 * (HALF - PIER_W)
    m.box(0, 0, 0, width, 2 * DEPTH - .36, ROOFTOP - .2, PANE, top=False, bottom=False)
    for s in (-1, 1):
        m.box(s * (HALF - PIER_W / 2), 0, 0, PIER_W, 2 * DEPTH, ROOFTOP, PIER, top=False, bottom=False)
    for k in range(FLOORS + 1):
        low = slab(k) - HEAD if k < FLOORS else 0
        high = slab(k) + SILL if k else ROOFTOP
        for s in (-1, 1):
            m.box(0, s * (DEPTH - .12), low, width, .24, high - low, BRICK, top=CURB if k else False)
            if m.detail:
                for z in (low - .015, high - .055) if 0 < k < FLOORS else (low - .015,):
                    if z > 0:
                        m.box(0, s * (DEPTH - .04), z, width, .14, .07, ALUMINUM, bottom=False)


def ribbons(m):
    """Pale drapes, dark glass and a few occupied rooms behind each ribbon."""
    walls = {-1: m.wall((-HALF, -DEPTH), (HALF, -DEPTH)), 1: m.wall((HALF, DEPTH), (-HALF, DEPTH))}
    for side, wall in walls.items():
        for k in range(1, FLOORS + 1):
            z = slab(k) + SILL
            h = slab(k - 1) - HEAD - z
            i = 0
            while i < BAYS:
                n = 2 + pick("run", side, k, i) % 3
                n = min(n, BAYS - i)
                s = PIER_W + BAY * (i + n / 2)
                tone = pick("room", side, k, i)
                # Balcony doors hide the ribbon, so keep those bays dark at both levels.
                x = side * (HALF - s)
                door = k < 15 and k % 4 in (1, 2) and any(abs(x - c) < w / 2 + BAY for c, w, _ in STACKS[side])
                if tone % 100 < 9 and not door:
                    wall.panel(s, z, BAY * min(n, 2) - .08, h, LAMP, -.15)
                elif m.detail and tone % 100 < 46:
                    wall.panel(s, z, BAY * n - .08, h, DRAPED, -.15)
                i += n
            if m.detail:
                for i in range(1, BAYS):
                    wall.panel(PIER_W + BAY * i, z, .15 if i % 5 == 0 else .075, h, ALUMINUM, -.09)
            else:
                for i in range(5, BAYS, 5):
                    wall.panel(PIER_W + BAY * i, z, .16, h, ALUMINUM, -.1)


def balconies(m):
    """Two balconies and a cover slab, then an open floor, four times down."""
    for side, stacks in STACKS.items():
        for x, w, reach in stacks:
            y = side * (DEPTH + reach / 2 - .05)
            edge = side * (DEPTH + reach - .1)
            for k in range(15):
                if k % 4 == 3:
                    continue
                m.box(x, y, slab(k) - .24, w, reach + .1, .24, CONCRETE)
                if k % 4 == 0:
                    continue
                z = slab(k)
                for t in (-1, 1):
                    m.box(x + t * (w / 2 - .09), y, z, .18, reach + .1, 1.02, CONCRETE, bottom=False)
                m.box(x, edge, z + .1, w - .36, .06, .9, RAIL, bottom=False)
                if m.detail:
                    m.box(x, edge, z + 1.0, w - .36, .1, .06, ALUMINUM)
                    # Full-height sliding doors interrupt the brick band.
                    m.box(x, side * (DEPTH + .03), z, w - .5, .1, PITCH - .26, DOOR, top=False, bottom=False)
                    for j in range(5):
                        m.box(x + (j - 2) * (w - .6) / 4, side * (DEPTH + .1), z, .08, .06, PITCH - .26,
                              ALUMINUM, top=False, bottom=False)


def ends(m):
    """Two window columns in each otherwise plain brick end."""
    for e, wall in ((-1, m.wall((-HALF, DEPTH), (-HALF, -DEPTH))), (1, m.wall((HALF, -DEPTH), (HALF, DEPTH)))):
        for k in range(1, FLOORS + (e > 0)):
            z = slab(k) + .7
            for c, s in enumerate((9.0, 12.6)):
                lamp = pick("end", e, k, c) % 100 < 9
                if m.detail:
                    wall.panel(s, z - .08, 2.12, 1.76, ALUMINUM, .03)
                    wall.panel(s, z, 1.96, 1.6, LAMP if lamp else DRAPED if pick(e, c, k) % 3 == 0 else PANE, .06)
                    wall.panel(s, z, .08, 1.6, ALUMINUM, .09)
                    wall.panel(s, z - .2, 2.2, .12, CONCRETE, .06)
                else:
                    wall.panel(s, z, 2.0, 1.6, LAMP if lamp else PANE, .05)


def roof(m):
    m.box(0, 0, ROOFTOP - .02, 2 * HALF, 2 * DEPTH, .02, ROOF, bottom=False)
    for s in (-1, 1):
        m.box(0, s * (DEPTH - .16), ROOFTOP, 2 * HALF, .32, .24, CURB, bottom=False)
        m.box(s * (HALF - .16), 0, ROOFTOP, .32, 2 * DEPTH - .64, .24, CURB, bottom=False)
    # Brick plant room with an open cooling well.
    base, top = ROOFTOP, 54.6
    outer = rectangle(-2.05, -.05, 31.3, 8.2)
    well = rectangle(2, -.15, 12, 6.3)
    m.sides(outer, base, outer, top, BRICK)
    m.cap(outer, top, ROOF, [well[::-1]])
    back = well[::-1]
    m.sides(back, base + .1, back, top, SHADE)
    m.cap(well, base + .1, DARK)
    # Cooling tower and its fan, set down inside the well.
    m.box(1.3, 0, base + .1, 3.9, 3.9, 4.0, metal("a6a9a5"), bottom=False)
    n = 16 if m.detail else 8
    m.column(1.3, 0, base + 4.1, 1.75, .75, metal("c2c5c0"), n, cap=OPENING)
    if m.detail:
        z = base + 4.89
        for i in range(3):
            m.box(1.3, 0, z, 3.2, .3, .04, metal("d5d7d2"), angle=i * 1.0472, bottom=False)
        m.column(1.3, 0, z + .04, .34, .12, DARK, 8)
    m.box(7, 1, top - .2, 1.9, 1.9, 1.6, SHADE, top=DARK, bottom=False)
    m.box(-5, 1, top, 1.7, 1.4, .95, CURB, bottom=False)
    m.box(-12.4, 1, top, 1.7, 1.4, .95, CURB, bottom=False)
    # Louvered openings on both long sides of the plant room.
    for y, s in ((-4.15, -1), (4.05, 1)):
        for x, w in ((7.2, 1.7), (-2.9, 1.5)):
            m.box(x, y + s * .02, base + .9, w, .08, 4.1, OPENING, bottom=False)
            if m.detail:
                for i in range(6):
                    m.box(x, y + s * .08, base + 1.2 + i * .62, w, .07, .09, DARK, bottom=False)
    if m.detail:
        for x in (-16.2, -9.2, -.2, 12.2):
            m.box(x, 4.05, base + .1, .16, .18, top - base - .1, PIER, bottom=False)
            m.box(x, -4.15, base + .1, .16, .18, top - base - .1, PIER, bottom=False)
        for i, x in enumerate((-9, -11, -15)):
            m.box(x, -1.6 + .7 * i, top, .9, .9, .55, metal("c9ccc8"), bottom=False)
        for x in (-26, -20, 18, 23, 27.5):
            for y in (-6.6, 6.6):
                m.box(x, y, base, .55, .55, .4, metal("9ea3a2"), bottom=False)
        for x in (-10, -3, 5, 12):
            m.box(x, -7.4, base, .7, .7, .35, metal("9ea3a2"), bottom=False)
            m.box(x, 7.4, base, .5, .5, .45, metal("9ea3a2"), bottom=False)


def entrance(m):
    """Glazed lobby front and thin canopy at the southeast end."""
    m.box(-34.45, .4, 2.75, 7.5, 5.6, .3, CONCRETE, top=CURB)
    m.box(-HALF - .05, .4, .1, .12, 8.2, 2.62, warm("9db0ad"), top=False, bottom=False)
    m.light(-33.5, .4, 2.4, 7, "ffd9a0")
    for y in (-1.9, 2.7):
        m.box(-37.6, y, .06, .26, .26, 2.69, ALUMINUM, top=False, bottom=False)
        if m.detail:
            m.box(-34.2, y, .06, .26, .26, 2.69, ALUMINUM, top=False, bottom=False)
    if m.detail:
        for i in range(8):
            m.box(-HALF - .13, .4 + (i - 3.5) * 1.17, .1, .06, .09, 2.62, ALUMINUM, top=False, bottom=False)


def grounds(m):
    """Terrace at the door, a walk along the car court and planted beds."""
    m.box(-34.7, 0, 0, 8, 20, .06, PAVING, bottom=False)
    m.box(4, 13.1, 0, 53, 1.8, .06, PAVING, bottom=False)
    for y in (-6.4, 7.2):
        m.box(-35, y, .06, 4.6, 3.4, .45, CONCRETE, top="77694f", bottom=False)
        if m.detail:
            for i in range(4):
                m.ellipsoid(-36.5 + i, y + (.5 if i % 2 else -.5), .75, .75, .7, .6, SHRUB, 6, 4)
    if m.detail:
        for i in range(9):
            m.ellipsoid(-10 + i * 2.6, -12.2, .3, 1.1, .7, .65, SHRUB, 6, 4)
    for x, y, h in ((-26, -15.6, 11), (-15.5, -15.8, 9.5), (31.5, -14.4, 8.5)):
        m.tree(x, y, 0, h)


def build(m):
    bands(m)
    ribbons(m)
    balconies(m)
    ends(m)
    roof(m)
    entrance(m)
    grounds(m)
