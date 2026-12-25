"""91 Leonard Street, a charcoal terracotta grid stepping back from Broadway."""
from art import glass, leaf, metal, pavers, rectangle, warm, water, window

# Local +X faces Broadway and +Y runs north along it.
PLACE = dict(name="91 Leonard", at=[-74.0042259, 40.7172958], angle=-31.1,
             group="building", detail=75, view=[8, 0, 30, 18.35, 50, -146],
             anchor=[14, 0, 70], replace=[[0, 0, 14, 14]])

CLAY = "5b5f66"
GROOVE = "484c53"
FIN = "7c838c"
PANEL = "6c747e"
FRAME = "303339"
BRONZE = metal("8a6448")
PAVING = pavers("cbc5b8")
GRAVEL = "aaa69d"
HEDGE = leaf("5f7846")
PANES = [glass(c) for c in ("52687a", "5d7486", "495d6e")]

# Nineteen storeys. Shop, tall second floor, then equal floors.
Z = [0, 5] + [9+3.2*i for i in range(18)]
SETBACK, WING, ROOF = Z[13], Z[15], Z[19]

# The surveyed Broadway front holds six bays. Unsurveyed interior extents are
# whole-bay design estimates: an 18 m deep slab, a two-bay north leg and a rear wing.
BAY = 27.8/6
BACK = 26.5-18
LEG, SPINE = BACK-2*BAY, BACK-BAY
MID = 13.9-3*BAY
STEP = 3.05  # nominal 10 ft terrace
LOWER = [(BACK, -13.9), (26.1, -13.9), (27, 13.9), (LEG, 13.9), (LEG, MID), (BACK, MID)]
MIDDLE = [(BACK, -13.4), (26.1-STEP, -13.4), (27-STEP, 13.4), (LEG, 13.4), (LEG, MID), (BACK, MID)]
UPPER = MIDDLE[:3] + [(SPINE, 13.4), (SPINE, MID), (BACK, MID)]
EAST = LEG-BAY
WEST = EAST-2*BAY
REAR = [(WEST, -BAY), (EAST, -BAY), (EAST, 2*BAY), (WEST, 2*BAY)]


def pane(side, bay, floor):
    n = (floor*131 + bay*67 + side*239 + floor*bay*29) % 997
    n = (n*n + 41*n + 17) % 103
    return warm("6f7b84") if n < 11 else window("66747f") if n < 17 else PANES[n % 3]


def facade(m, wall, side, first, last, bays, blind=0, fine=True):
    """Framed bays: projecting fins and floor lines around paired windows."""
    bottom, top = Z[first], Z[last]
    pitch = wall.length/bays
    for i in range(bays+1):
        s = min(max(i*pitch, .12), wall.length-.12)
        if m.detail:
            wall.box(s, bottom, .16, .3, top-bottom, FIN, .1)
        else:
            wall.panel(s, bottom, .2, top-bottom, FIN, .12)
    for f in range(first, last):
        z, h = Z[f], Z[f+1]-Z[f]
        if m.detail:
            wall.box(wall.length/2, z, wall.length, .24, .16, FIN, .07)
            if fine:
                for k in (.5, 1.35, 2.2):
                    wall.panel(wall.length/2, z+k, wall.length, .13, GROOVE, .03)
        if f < blind:
            continue
        width = min(3.3, pitch*.7)
        for i in range(bays):
            s = (i+.5)*pitch
            if m.detail:
                wall.panel(s, z+.42, width+.26, h-.72, FRAME, .07)
                wall.panel(s, z+h-.55, width, .14, BRONZE, .15)
                for j in (-1, 1):
                    wall.panel(s+j*width/4, z+.54, width/2-.12, h-1.14,
                               pane(side, i, f), .12)
            else:
                wall.panel(s, z+.54, width, h-1.14, pane(side, i, f), .12)


def panels(m, wall, first, last, bays):
    """The windowless lot-line wall is a flat grid of ribbed metal panels."""
    pitch = wall.length/bays
    for i in range(bays):
        for f in range(first, last):
            wall.panel((i+.5)*pitch, Z[f]+.12, pitch-.22, 2.96, PANEL, .05)
            if m.detail:
                for k in (.8, 1.6, 2.4):
                    wall.panel((i+.5)*pitch, Z[f]+k, pitch-.22, .07, CLAY, .08)


def parapet(m, ring, z, h=.65):
    for wall in m.walls(ring):
        wall.box(wall.length/2, z, wall.length, .3, h, CLAY, -.15, top=FIN)


def shops(m, wall):
    pitch = wall.length/6
    for i in range(6):
        s = (i+.5)*pitch
        wall.panel(s, .3, 3.5, 4.1, FRAME, .07)
        wall.panel(s, 3.55, 3.3, .7, metal("4b4038"), .12)
        if i == 2:
            for j in (-1, 1):
                wall.panel(s+j*.8, .4, 1.4, 3, PANES[0], .12)
        else:
            wall.panel(s, .5, 3.3, 2.9, window("9a9080") if i % 2 else warm("9a8c74"), .12)
        if m.detail:
            for j in (-.55, .55):
                wall.panel(s+j, .5, .08, 2.9, FRAME, .17)
            wall.box(s-pitch/2+.14, 0, .28, .3, 5, FIN, .1)
            for k in range(8):
                wall.panel(s-pitch/2+.55, .5+k*.55, .62, .1, GROOVE, .05)


def tower(m):
    m.prism(LOWER, 0, SETBACK, CLAY, cap=PAVING)
    w = m.walls(LOWER)
    shops(m, w[1])
    facade(m, w[1], 1, 1, 13, 6)
    facade(m, w[2], 2, 7, 13, 6)
    facade(m, w[3], 3, 6, 13, 3)
    facade(m, w[4], 4, 2, 13, 2)
    facade(m, w[5], 5, 2, 13, 3)

    m.prism(MIDDLE, SETBACK, WING, CLAY, cap=GRAVEL)
    w = m.walls(MIDDLE)
    panels(m, w[0], 13, 15, 4)
    facade(m, w[1], 1, 13, 15, 6)
    facade(m, w[2], 2, 13, 15, 6)
    facade(m, w[3], 3, 13, 15, 3)
    facade(m, w[4], 4, 13, 15, 2)
    facade(m, w[5], 5, 13, 15, 3)

    m.prism(UPPER, WING, ROOF, CLAY, cap=PAVING)
    w = m.walls(UPPER)
    panels(m, w[0], 15, 19, 4)
    facade(m, w[1], 1, 15, 19, 6)
    facade(m, w[2], 2, 15, 19, 5)
    facade(m, w[3], 3, 15, 19, 3)
    facade(m, w[4], 4, 15, 19, 1)
    facade(m, w[5], 5, 15, 19, 3)
    parapet(m, UPPER, ROOF, .6)
    parapet(m, LOWER, SETBACK, .55)


def roof(m):
    # Open plant enclosure two bays deep on the west half, stair and lift block north.
    z = ROOF
    w, x = 2*BAY, BACK+BAY+.3
    y0, y1, y2 = -13.1, -13.1+BAY/2, BAY/2
    m.box(x, y2+BAY/2, z, w, BAY, 5, PANEL, top=GRAVEL, bottom=False)
    for side in (-1, 1):
        m.box(x+side*(w/2-.2), (y1+y2)/2, z, .4, y2-y1, 5, PANEL, top=FIN, bottom=False)
    m.box(x, (y0+y1)/2, z, w, y1-y0, 5, PANEL, top=GRAVEL, bottom=False)
    m.box(x, (y1+y2)/2, z, w-.8, y2-y1, .06, "5a5d61", bottom=False)
    m.box(x, -1.4, z+.1, 6.4, 5, 3.6, metal("8f959a"), bottom=False)
    m.box(x, -7.6, z+.1, 6, 2.2, 2.7, metal("a9aeb0"), bottom=False)
    for y in (-2.6, -.2):
        for dx in (-1.6, 1.6):
            m.column(x+dx, y, z+3.7, .98, .3, metal("555b61"), 10 if m.detail else 6)
    # Planting follows both Broadway edges.
    skew = -.0324
    m.box(26.55-STEP-.8, 0, z, .8, 25.2, 1.2, HEDGE, angle=skew, bottom=False)
    m.box(26.55-.8, 0, SETBACK, .8, 26.4, 1.1, HEDGE, angle=skew, bottom=False)
    m.box((SPINE+22)/2, 12.6, z, 16, .7, 1.1, HEDGE, bottom=False)
    if not m.detail:
        return
    for i, (x, y) in enumerate(((20.3, -10), (20.3, -6.5), (20.3, -3), (20.3, .5),
                                (20.3, 4), (17.5, 9), (14, 9), (10.5, 9), (7, 9))):
        m.box(x, y, z, 1.5, 1.5, .5, "6d5b4b" if i % 3 else "4e5254", bottom=False)
        if i % 2:
            m.box(x+1.3, y+1.2, z, .7, .7, 1.2, HEDGE, bottom=False)
    for k in range(6):
        m.box(24.5, -9+k*BAY*.88, SETBACK, .8, 1.5, .5, "6d5b4b", bottom=False)
    for y in (3, 7, 11):
        m.box((LEG+SPINE)/2, y, WING, 1.4, 1.6, .7, "6b7075", bottom=False)


def rear(m):
    # Low lobby roofs surround the garden. The narrow slot reaches Leonard Street.
    m.prism([(-12.9, -3), (LEG, -3), (LEG, 13.9), (-18.2, 14), (-27.4, 13.5),
             (-25.6, -3)], 0, 5, CLAY, cap=GRAVEL)
    slot = [(-23.6, -22.8), (-20.5, -22.8), (-21.7, -12), (-12.9, -12),
            (-12.9, -3), (-25.6, -3), (-24.3, -18.8)]
    m.prism(slot, 0, 9, CLAY, cap=GRAVEL)
    m.quad((-12.9, -13.9, .12), (BACK, -13.9, .12), (BACK, MID, .12),
           (-12.9, MID, .12), pavers("a39f94"))
    m.box(-3, -8.5, .12, 10, 2.2, .18, water("405962"), bottom=False)
    for y in (-12.7, -4.2):
        m.box(-3, y, .12, 14, 1.4, .8, HEDGE, bottom=False)
    for x in (-9, -3, 3):
        m.tree(x, -11.4, .3, 5.5)

    m.prism(REAR, 5, Z[6], CLAY, cap="d5d0c4")
    for side, wall in enumerate(m.walls(REAR)):
        facade(m, wall, side+6, 2, 6, 3 if side % 2 else 2)
    parapet(m, REAR, Z[6], .5)
    m.box((WEST+EAST)/2, 2*BAY-2, Z[6], 6, 2.4, 1.5, metal("777d80"), bottom=False)

    door = m.wall(slot[0], slot[1])
    s = door.length/2
    door.panel(s, .1, 1.95, 8.2, FRAME, .06)
    door.panel(s, .3, 1.75, 4.5, warm("a98f63"), .11)
    door.panel(s, 6.1, 1.75, .8, PANES[1], .11)
    door.box(s, 5.1, 2.2, 1.5, .28, BRONZE, .8)
    if m.detail:
        door.panel(s, .3, .1, 2.2, FRAME, .16)
        door.panel(s, 2.45, 1.75, .12, FRAME, .16)
        for j in (.1, door.length-.1):
            door.box(j, 0, .14, .24, 9, BRONZE, .08)
        for k in range(16):
            for j in (.38, door.length-.38):
                door.panel(j, .4+k*.54, .38, .16, FIN, .05)


def build(m):
    tower(m)
    roof(m)
    rear(m)
