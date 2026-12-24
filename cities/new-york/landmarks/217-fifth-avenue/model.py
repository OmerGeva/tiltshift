"""Five-story brownstone-fronted walk-up over a shop on Fifth Avenue in Park Slope."""
from art import ashlar, glass, metal, window

PLACE = dict(name="217 Fifth Avenue", at=[-73.98047738, 40.67599286],
             angle=63.2, group="building", view=[0, 4, 9.5, 20.25, 57, 101],
             detail=52, replace=[[0, 0, 4.7, 18]])

# +Y faces the avenue, +X the lower neighbor at 215.
HALF, REAR, FRONT = 3.31, -9.89, 9.89
WALL = 9.65                       # back of the stone facing
BACK, EAVE = 17.2, 18.0           # the roof drains to the yard
CREST = 18.85
BAYS = (-2.05, 0, 2.05)
SILLS = (4.62, 7.88, 11.14, 14.40)
STREET_LIT = {(0, 2), (1, 0), (3, 1)}
YARD_LIT = {(0, 1), (2, 2), (3, 0)}

STONE = ashlar("8d695d")
TRIM = "745247"
BRICK = "8b6356"                  # plain, since fine courses shimmer on a wall this large
WHITE = "bdbcb7"
SHOP = "c3c2b7"
SHOP_TRIM = "d3d2c8"
SASH = metal("4a4541")
PANE = glass("5d7178")
LIT = window("8d8570")


def deck(y):
    return BACK + (EAVE - BACK) * (y - REAR) / (8.2 - REAR)


def wedge(m, x0, x1, y0, y1, low, high, wall, top,
          ends=(True, True), tuck=0):
    """A block with separate floor and roof heights at its rear and front.

    `tuck` stops the top short of the +X wall, under a parapet that covers it.
    """
    a, b = low
    c, d = high
    m.quad((x1, y0, a), (x1, y1, b), (x1, y1, d), (x1, y0, c), wall)
    m.quad((x0, y1, b), (x0, y0, a), (x0, y0, c), (x0, y1, d), wall)
    if ends[0]:
        m.quad((x0, y0, a), (x1, y0, a), (x1, y0, c), (x0, y0, c), wall)
    if ends[1]:
        m.quad((x1, y1, b), (x0, y1, b), (x0, y1, d), (x1, y1, d), wall)
    x1 -= tuck
    m.quad((x0, y0, c), (x1, y0, c), (x1, y1, d), (x0, y1, d), top)


def roof(m):
    # Party parapet stands well above the deck on the exposed side.
    for y0, y1, z0, z1 in ((REAR, -1.3, 18.15, 18.5), (4.5, WALL, 18.75, CREST)):
        wedge(m, HALF - .28, HALF, y0, y1, (deck(y0) - .2, deck(min(y1, 8.2)) - .2),
              (z0, z1), BRICK, WHITE)
    wedge(m, -HALF, -HALF + .2, REAR, 8.2, (BACK, EAVE),
          (BACK + .2, EAVE + .2), WHITE, WHITE)
    # Stair bulkhead, level over the landing and sloping down with the flight.
    wedge(m, .45, HALF, 1.6, 4.5, (deck(1.6) - .2, deck(4.5) - .2), (20.3, 20.42),
          BRICK, "aaa89e", (False, True))
    wedge(m, .45, HALF, -1.3, 1.6, (deck(-1.3) - .2, deck(1.6) - .2), (18.95, 20.3),
          BRICK, "aaa89e", (True, False))
    # Skylight beside the south party line and a flue near the yard.
    m.box(-2.45, .1, deck(-.9), 1.0, 2.0, .42, SASH, top=glass("596a70"), bottom=False)
    m.box(-2.8, -8.3, deck(-8.8), .6, .95, 1.4, BRICK, bottom=False)
    if m.detail:
        m.box(-2.8, -8.3, deck(-8.8) + 1.4, .74, 1.09, .1, WHITE)
        # Door out of the bulkhead's street end.
        m.box(1.55, 4.53, deck(4.5) + .1, .86, .06, 1.95, SASH, bottom=False)


def cornice(m):
    m.box(0, 9.86, 17.32, 2 * HALF, .42, .2, TRIM)
    m.box(0, 9.83, 17.52, 2 * HALF, .36, .85, TRIM, bottom=False)
    m.box(0, 9.98, 18.37, 2 * HALF, .74, CREST - 18.37, TRIM)
    if m.detail:
        for x in (-3.05, -1.02, 1.02, 3.05):
            m.box(x, 10.13, 17.42, .24, .28, .95, STONE)
        for i in range(12):
            x = -2.75 + .5 * i
            if min(abs(x - b) for b in (-3.05, -1.02, 1.02, 3.05)) > .2:
                m.box(x, 10.08, 18.17, .16, .18, .2, STONE)


def street(m):
    m.box(0, 9.77, 4.2, 2 * HALF, .24, 13.12, STONE, top=False, bottom=False)
    for floor, sill in enumerate(SILLS):
        for bay, x in enumerate(BAYS):
            pane = LIT if (floor, bay) in STREET_LIT else PANE
            m.box(x, 9.905, sill, 1.08, .05, 1.98, pane, bottom=False)
            if m.detail:
                for side in (-1, 1):
                    m.box(x + side * .56, 9.93, sill, .09, .1, 1.98, SASH)
                m.box(x, 9.93, sill + .98, 1.03, .1, .07, SASH)
                m.box(x, 9.95, sill + 1.98, 1.3, .14, .2, TRIM)
                m.box(x, 9.98, sill - .13, 1.3, .2, .13, TRIM)
        if m.detail and floor:
            m.box(0, 9.92, sill - .52, 2 * HALF, .08, .12, TRIM)


def shop(m):
    """Pale paneled timber front. House door left, shop door, twin display panes."""
    m.box(0, 9.77, 0, 2 * HALF, .24, 4.2, SHOP, top=False, bottom=False)
    m.box(0, 9.99, 4.05, 2 * HALF, .4, .17, SHOP_TRIM)
    m.box(0, 9.96, 3.28, 2 * HALF, .24, .12, SHOP_TRIM)
    for x, width, low, high, paint in (
            (-2.24, 1.42, .72, 2.72, PANE), (-.68, 1.42, .72, 2.72, LIT),
            (.74, .86, .12, 2.72, PANE), (2.42, .92, .12, 2.72, "78523c")):
        m.box(x, 9.905, low, width, .05, high - low, paint, bottom=False)
    if m.detail:
        for x in (-3.13, .16, 1.32, 1.78, 3.1):
            m.box(x, 9.95, 0, .22, .14, 3.28, SHOP_TRIM, bottom=False)
        m.box(-1.46, 9.94, .72, .13, .1, 2.0, SHOP_TRIM)
        m.box(-1.46, 9.96, .6, 3.02, .16, .12, SHOP_TRIM)
        for x, width in ((-1.46, 2.7), (.74, .8), (2.44, .9)):
            m.box(x, 9.92, 2.86, width, .07, .32, SHOP_TRIM)
        for x in (-2.2, 0, 2.2):
            m.box(x, 9.92, 3.52, 1.85, .07, .42, SHOP_TRIM)


def yard(m):
    for floor, sill in enumerate(SILLS):
        for bay, x in enumerate(BAYS):
            pane = LIT if (floor, bay) in YARD_LIT else PANE
            m.box(x, REAR - .02, sill, 1.0, .06, 1.8, pane, bottom=False)
            if m.detail:
                m.box(x, REAR - .05, sill + .87, 1.0, .06, .07, SHOP_TRIM)
                m.box(x, REAR - .06, sill - .12, 1.2, .16, .12, TRIM)
                m.box(x, REAR - .04, sill + 1.8, 1.2, .1, .17, TRIM)


def build(m):
    wedge(m, -HALF, HALF, REAR, 8.2, (0, 0), (BACK, EAVE), BRICK, WHITE,
          (True, False), .12)
    wedge(m, -HALF, HALF, 8.2, WALL, (0, 0), (EAVE, 18.6), BRICK, WHITE,
          (False, False), .12)
    roof(m)
    street(m)
    cornice(m)
    shop(m)
    yard(m)
