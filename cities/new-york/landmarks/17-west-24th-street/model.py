"""An 1852 rowhouse, now slate grey, over a dark two-storey shopfront."""
from art import ashlar, brick, glass, metal, warm, washed, window

# Local axes: +x east-southeast along the street, +y north into the lot.
PLACE = dict(name="17 West 24th Street", at=[-73.9903417, 40.7429562], angle=-29.02,
             group="tower", view=[0, -8.5, 11.5, 20.8, 40, 22], anchor=[0, 0, 21],
             replace=[[0, 0, 5, 12]])

WALL, TRIM, DARK = "9a9c9f", "76797f", "45474c"
FRAME, ROOF, REAR = metal("23272d"), "b9b8b2", "8d8983"
# West wall, east wall, street face, yard face. The east side reaches 0.5 m past the
# footprint to close a sliver beside the neighbour as the city tiles draw it.
W, E, F, B = -4.12, 4.64, -9.94, 9.94
HIGH, LOW = 17.7, 16.7               # the roof drains from street to yard
BAYS = (1.45, 4.33, 7.21)            # three windows, from the west party wall
# Sill and head of each upper storey. Openings shorten toward the cornice.
UPPER = ((7.95, 10.35), (11.35, 13.4), (14.25, 15.75))
LIT = {(1, 2), (2, 0)}               # storey, bay
REAR_LIT = {(1, 0), (3, 2)}


def deck(y):
    """Roof height at a distance from the street."""
    return HIGH+(LOW-HIGH)*(y-F)/(B-F)


def sash(m, wall, s, z, top, wide, lit, trim):
    pane = window("8d8674") if lit else glass("4e5a66")
    if m.detail:
        wall.panel(s, z-.07, wide+.16, top-z+.14, FRAME, .03)
    wall.panel(s, z, wide, top-z, pane, .06)
    if m.detail:
        wall.panel(s, (z+top)/2-.035, wide, .07, FRAME, .085)
    wall.box(s, z-.2, wide+.36, .16, .14, trim, out=.08)


def front(m):
    wall = m.wall((W, F), (E, F))
    mid = wall.length/2
    # Three storeys of the old house, each opening under a flat projecting hood.
    for floor, (z, top) in enumerate(UPPER):
        for bay, s in enumerate(BAYS):
            sash(m, wall, s, z, top, 1.15, (floor, bay) in LIT, TRIM)
            wall.box(s, top+.18, 1.72, .34, .16, TRIM, out=.17)
            if m.detail:
                wall.box(s, top+.07, 1.46, .2, .11, TRIM, out=.1)

    # Shopfront: a charcoal ground storey and a broad window on the second.
    wall.panel(mid, 0, wall.length, 4, DARK, .04)
    wall.panel(mid, 4.35, 7.5, 2.4, FRAME, .04)
    for s, wide, pane in ((1.7, 2.1, glass("53616b")), (3.5, 1.4, warm("8b7a63")),
                          (6.18, 3.7, glass("53616b"))):
        wall.panel(s, 4.43, wide, 2.2, pane, .08)
    if m.detail:
        wall.panel(4.26, 4.35, .12, 2.4, FRAME, .1)
    wall.box(mid, 4, wall.length, .16, .14, TRIM, out=.08)
    wall.box(mid, 6.98, wall.length, .3, .2, TRIM, out=.15)
    wall.box(mid, 7.18, wall.length, .46, .14, TRIM, out=.23)

    # House door by the west wall, shop door and display windows to the east.
    wall.panel(1.07, .08, 1.35, 3, "191c20", .07)
    wall.panel(1.07, .14, .95, 2.35, glass("49525a"), .1)
    wall.panel(1.07, 2.6, .95, .38, warm("a8845e"), .1)
    wall.panel(5.3, .08, 5.8, 2.9, "191c20", .07)
    for s, wide, pane in ((3.1, 1.05, glass("4a555e")), (4.88, 2.2, glass("4a555e")),
                          (7.05, 1.85, warm("80705d"))):
        wall.panel(s, .45, wide, 2.4, pane, .1)
    if m.detail:
        wall.panel(3.1, .12, 1.05, .28, FRAME, .1)
        wall.panel(4.88, 2.2, 2.2, .07, FRAME, .12)
        for s in (.2, 2.0):
            wall.box(s, 2.15, .12, .13, .4, metal("17191c"), out=.12)
        wall.box(1.07, 0, 1.5, .35, .07, "8b8c8c", out=.17)
    for s in (.2, 2.0):
        m.light(*wall.pt(s, 2.35, .24), 1.5, "ffc58a", True)

    # Frieze, small blocks and the deep flat cornice.
    wall.box(mid, 16.2, wall.length, .2, .16, TRIM, out=.1)
    wall.box(mid, 16.98, wall.length, .16, .5, TRIM, out=.08)
    if m.detail:
        for i in range(14):
            wall.box(wall.length*(i+.5)/14, 17.2, .17, .5, .24, TRIM, out=.25)
    wall.box(mid, 17.48, wall.length, .8, .22, TRIM, out=.4)
    wall.box(mid, 17.7, wall.length, 1.35, .38, TRIM, out=.275, top="676f7b")


def rear(m):
    wall = m.wall((E, B), (W, B))
    for floor in range(5):
        z = 1+floor*3.2
        for bay, s in enumerate(BAYS):
            sash(m, wall, s, z, z+1.75, 1.1, (floor, bay) in REAR_LIT, "a19d95")


def shed(m, x0, x1, y0, y1, top, slope=0):
    """A stair or lift head, optionally with the stair roof running down north."""
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, deck(y1)-.1, top, "8b8e91", cap="b4b5b2")
    if slope:
        y2, a, b = y1+slope, deck(y1), deck(y1+slope)
        m.quad((x0, y1, top-.9), (x1, y1, top-.9), (x1, y2, b+.12), (x0, y2, b+.12), "b4b5b2")
        m.quad((x1, y1, a), (x1, y2, b), (x1, y2, b+.12), (x1, y1, top-.9), "8b8e91")
        m.quad((x0, y2, b), (x0, y1, a), (x0, y1, top-.9), (x0, y2, b+.12), "8b8e91")
        m.quad((x1, y2, b), (x0, y2, b), (x0, y2, b+.12), (x1, y2, b+.12), "8b8e91")


def roof(m):
    # Low copings against the taller neighbours and along the yard.
    m.box((W+E)/2, B-.14, LOW, E-W, .28, .3, "b3b1aa")
    for x in (W+.1, E-.1):
        m.quad((x-.1, F+.4, HIGH+.16), (x+.1, F+.4, HIGH+.16),
               (x+.1, B-.28, LOW+.16), (x-.1, B-.28, LOW+.16), "b3b1aa")
        t = -.1 if x > 0 else .1
        a, b = (F+.4, B-.28) if x > 0 else (B-.28, F+.4)
        m.quad((x+t, b, deck(b)), (x+t, a, deck(a)),
               (x+t, a, deck(a)+.17), (x+t, b, deck(b)+.17), "b3b1aa")
    # Lift head near the middle of the roof with a sloping stair roof behind it.
    shed(m, -3.7, -.7, -.4, 1.6, 19.5, 1.7)
    # Chimney breast on the west party wall.
    m.box(-3.3, -3.4, 17.1, .8, 2.7, 2.25, brick("8f7468"), top="77716b", bottom=False)
    # A pale raised walkway leads down the middle, plant stands to its east.
    y0, y1 = .2, 8
    a, b = deck(y0)+.28, deck(y1)+.28
    m.quad((-.35, y0, a), (.85, y0, a), (.85, y1, b), (-.35, y1, b), "c4c5c1")
    m.quad((.85, y0, a-.28), (.85, y1, b-.28), (.85, y1, b), (.85, y0, a), "8e9090")
    m.quad((-.35, y1, b-.28), (-.35, y0, a-.28), (-.35, y0, a), (-.35, y1, b), "8e9090")
    for i, y in enumerate((-.9, .5, 2.0, 3.5)):
        z = deck(y)
        m.box(2.3, y, z+.2, 1.0, .75, .95, metal("b9bdbe"), top=metal("8f9598"))
        if m.detail:
            m.column(2.3, y, z+1.16, .29, .05, metal("4d5357"), 10)
            for x in (1.9, 2.7):
                m.box(x, y, z-.05, .09, .75, .25, metal("6d7274"), bottom=False)
    if m.detail:
        for x, y in ((1.6, -5.6), (-1.2, 5.8), (2.9, 6.6)):
            m.column(x, y, deck(y)-.05, .1, .75, metal("83898c"), 8)


def build(m):
    z = -.3
    m.quad((W, F, z), (E, F, z), (E, F, HIGH), (W, F, HIGH), ashlar(WALL))
    m.quad((E, B, z), (W, B, z), (W, B, LOW), (E, B, LOW), brick(REAR))
    m.quad((E, F, z), (E, B, z), (E, B, LOW), (E, F, HIGH), brick(REAR))
    m.quad((W, B, z), (W, F, z), (W, F, HIGH), (W, B, LOW), brick(REAR))
    m.quad((W, F, HIGH), (E, F, HIGH), (E, B, LOW), (W, B, LOW), ROOF)
    front(m)
    rear(m)
    roof(m)
