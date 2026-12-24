"""222 East 46th Street, a painted brick commercial building of 1940."""
from art import brick, glass, metal, warm, window

PLACE = dict(name="222 East 46th Street", at=[-73.9717307, 40.7527126],
             angle=-28.8, group="building", view=[0, 6, 9, 20, 40, -151],
             detail=62, replace=[[0, 0, 5, 5]])

# Local +Y faces the street. Survey rectangles, squared to the street grid.
W, FRONT, STEP, REAR = 9.2, 15.13, -.8, -15.1
ROOF, WING, BULKHEAD = 17.3, 5.3, 22.5
MAIN = [(-W, STEP), (W, STEP), (W, FRONT), (-W, FRONT)]
LOW = [(-W, REAR), (W, REAR), (W, STEP), (-W, STEP)]

PAINTED = brick("a4b0a9")
SIDE = brick("a07562")
TRIM = "bcc5bf"
COPING = "cbc6b8"
FRAME = metal("414a49")
PANE = glass("46565e")
LIT = window("6d6a5c")
FLOORS = [4.75 + 3.13 * i for i in range(4)]


def occupied(face, floor, bay):
    return (face * 5 + floor * 7 + bay * 11 + floor * bay * 3) % 9 == 1


def openings(m, wall, face, bays, width, height, sill, floors=range(4)):
    step = wall.length / bays
    for f in floors:
        z = FLOORS[f] + .72
        for b in range(bays):
            s = step * (b + .5)
            lit = occupied(face, f, b)
            if m.detail:
                wall.panel(s, z - .08, width + .18, height + .16, FRAME, .03)
            wall.panel(s, z, width, height, LIT if lit else PANE, .06)
            if m.detail:
                wall.panel(s, z + height * .52, width, .07, FRAME, .085)
                wall.panel(s, z, .07, height, FRAME, .085)
                wall.box(s, z - .2, width + .36, .24, .14, sill, .08)


def roof(m, ring, inner, z, rim, tint):
    """Roof deck inside a low parapet with a pale coping."""
    m.cap(inner, z, tint)
    m.sides(inner[::-1], z, inner[::-1], rim, "877468")
    m.cap(ring, rim, COPING, holes=[inner])


def inset(ring, d):
    (x, y), _, (u, v), _ = ring
    return [(x+d, y+d), (u-d, y+d), (u-d, v-d), (x+d, v-d)]


def storefront(m, wall):
    """Wide show window to the east, then door, gate and second shop."""
    for s, w, z, h, paint in ((3.3, 4.5, 1.0, 2.55, warm("9a8262")),
                              (15.1, 4.9, .55, 2.85, PANE)):
        wall.panel(s, z-.14, w+.5, h+.32, TRIM, .05)
        wall.panel(s, z, w, h, paint, .1)
        if m.detail:
            wall.box(s, z+h, w+.6, .22, .16, COPING, .1)
            wall.box(s, z-.3, w+.5, .2, .18, "6f7a76", .08)
    if m.detail:
        for s in (13.47, 16.73):
            wall.panel(s, .55, .09, 2.85, FRAME, .13)
        wall.panel(15.1, 2.65, 4.9, .08, FRAME, .13)

    # Recessed-looking door in a classical surround.
    door = 7.67
    wall.panel(door, 0, 1.75, 3.0, FRAME, .06)
    wall.box(door, 3.08, 2.75, .3, .72, TRIM, .14)
    if m.detail:
        wall.panel(door, .3, 1.1, 1.95, PANE, .1)
        wall.panel(door, 2.4, 1.5, .48, PANE, .1)
        wall.box(door, 0, 1.8, .5, .16, "b5b0a5", .24)
        wall.box(door, 3.8, 3.05, .5, .15, TRIM, .23)
        for d in (-1.13, 1.13):
            wall.box(door+d, 0, .48, .34, .3, TRIM, .17)
            wall.box(door+d, .3, .36, .24, 2.52, TRIM, .12)
            wall.box(door+d, 2.82, .48, .34, .26, TRIM, .17)
        for d in (-.72, 0, .72):                 # plain relief blocks
            wall.panel(door+d, 3.28, .44, .24, "bcc4be", .31)
        m.light(*wall.xy(door, .9), 2.9, 3.2, "ffd09a", True)

    # Narrow service gate.
    wall.panel(10.95, 0, 1.5, 2.75, FRAME, .06)
    if m.detail:
        for i in range(5):
            wall.panel(10.45+.25*i, .05, .045, 2.6, "777f7d", .09)


def build(m):
    # Five-storey street block. Each visible elevation has one wall face.
    rear, east, front, west = m.walls(MAIN)
    rim = ROOF + .65
    for wall, low, paint in ((rear, WING, SIDE), (east, 0, SIDE),
                             (front, 0, PAINTED), (west, 0, SIDE)):
        wall.panel(wall.length/2, low, wall.length, rim-low, paint, 0)
    roof(m, MAIN, inset(MAIN, .32), ROOF, rim, "858b8c")

    storefront(m, front)
    openings(m, front, 0, 6, 1.75, 1.85, TRIM)
    openings(m, rear, 1, 5, 1.55, 1.7, "a59688")
    if m.detail:
        front.box(front.length/2, 4.3, front.length, .2, .22, TRIM, .1)
        front.box(front.length/2, rim-.3, front.length, .22, .3, COPING, .1)

    # One-storey wing across the rear of the lot.
    walls = m.walls(LOW)
    for i in (0, 1, 3):
        wall = walls[i]
        wall.panel(wall.length/2, 0, wall.length, WING+.35, SIDE, 0)
    # Parapet stops against the taller block.
    inner = [(-W+.3, REAR+.3), (W-.3, REAR+.3), (W-.3, STEP), (-W+.3, STEP)]
    m.cap(inner, WING, "74797a")
    for a, b in ((0, 1), (1, 2), (3, 0)):
        p, q = inner[a], inner[b]
        m.quad((*q, WING), (*p, WING), (*p, WING+.35), (*q, WING+.35), "877468")
        m.quad((*LOW[a], WING+.35), (*LOW[b], WING+.35),
               (*q, WING+.35), (*p, WING+.35), COPING)

    # Surveyed roof bulkhead with the gridded skylight seen from above.
    m.box(.45, 11.4, ROOF, 6.44, 3.45, BULKHEAD-ROOF, SIDE,
          top="8a6c60", bottom=False)
    m.box(1.95, 11.4, BULKHEAD, 3.1, 2.9, .28, metal("a3aaa3"),
          top=glass("65706a"), bottom=False)
    if m.detail:
        for i in range(1, 5):
            m.box(.4+.62*i, 11.4, BULKHEAD+.28, .06, 2.9, .05,
                  "b9beb4", bottom=False)
        for i in range(1, 4):
            m.box(1.95, 9.95+.725*i, BULKHEAD+.28, 3.1, .06, .07,
                  "b9beb4", bottom=False)
        for x in (-1.4, .45, 2.3):
            m.box(x, 9.64, ROOF+1.9, .95, .08, 1.3, PANE)
        m.box(-1.9, 9.63, ROOF, .95, .1, 1.8, FRAME, bottom=False)
        m.column(2.9, 4, ROOF, .28, .75, metal("c4c8c5"), 8)
