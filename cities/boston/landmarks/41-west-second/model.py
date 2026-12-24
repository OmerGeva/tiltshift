"""41 West Second Street. A four-storey brick infill building between a skewed
street front and Athens Street. Nine flats share a light well, balconies and
three roof decks with stair headhouses.

Local X runs from Athens Street to West Second Street. Local Y points at the
taller neighbour. Zero is the survey's ground elevation for this building.
"""
from art import brick, glass, metal, warm, rectangle

PLACE = dict(name="41 West Second Street", at=[-71.0559525, 42.3430104], angle=48.7,
             group="building", view=[5, -1, 6.5, 19.55, 54, -106], detail=60,
             replace=[[(-11.7, -9.2), (.9, -9.2), (.9, -.6), (17.6, -.6), (16, 6), (-11.7, 6)]])

BRICK = brick("b0705a")
BAND = "4e4344"
PALE = "ded8d1"
TAUPE = "a59c95"
SLATE = "6d676b"
CLAD = "655d60"
ROOF = "74787b"
COPING = "d3d0cc"
DECK = "8d8078"
TIMBER = "b08f6f"
RAIL = metal("3b3e43")
FRAME = "e8e4de"
PANE = glass("4a5966")
ROOM = warm("8c7a62")
DOOR = "4d5054"

ROOF_Z = 13.2
HEAD_Z = 16.22
FLOORS = (3.35, 6.6, 9.85)

PLAN = [(-12.25, -9.85), (1.55, -9.85), (1.55, -7.9), (.65, -7.9), (.65, -4.75),
        (1.55, -4.75), (1.55, -1.05), (19.15, -1.05), (16.35, 6.7), (3.2, 6.7),
        (3.2, 2.3), (1.1, 2.3), (1.1, 6.7), (-12.25, 6.7)]

# Headhouse, its deck (x, y, width, depth, height) and the side with the door.
HEADS = [(-8.1, .65, 4.6, 5.0), (-1.65, -.55, 4.5, 5.0), (11.35, 2.8, 5.1, 4.7)]
DECKS = [(-8.1, -3.65, 4.2, 3.55, .35), (-1.65, 3.65, 4.1, 3.35, .95), (7.2, 2.6, 3.15, 4.1, .35)]
UNITS = [(-9.8, 4.2), (-8.6, 4.2), (-7.4, 4.2), (-3.0, -3.8), (-1.8, -3.8), (-.6, -3.8),
         (9.3, 5.85), (12.8, 5.85), (14.1, 5.85)]


def opening(m, w, s, z, width, h, on=False, leaves=2, out=0):
    """One room. The same rooms are lit at both levels of detail."""
    if m.detail:
        w.box(s, z-.1, width+.24, .12, h+.2, FRAME, out)
        w.panel(s, z, width, h, ROOM if on else PANE, out+.09)
        for i in range(1, leaves):
            w.panel(s-width/2+width*i/leaves, z, .08, h, FRAME, out+.12)
    else:
        w.panel(s, z, width, h, ROOM if on else PANE, out+.09)


def balcony(m, w, s, z, width, depth, out=0):
    w.box(s, z-.16, width, depth, .16, SLATE, out+depth/2)
    front = out+depth-.03
    if not m.detail:
        w.panel(s, z+.96, width, .1, RAIL, front)
        return
    a, b = s-width/2+.03, s+width/2-.03
    path = [w.pt(a, z+1.05, out), w.pt(a, z+1.05, front), w.pt(b, z+1.05, front), w.pt(b, z+1.05, out)]
    m.rail(path, .035, RAIL, 4)
    n = round(width/.24)
    for i in range(n+1):
        w.panel(a+(b-a)*i/n, z, .035, 1.05, RAIL, front)


def street_front(m):
    """The skewed West Second Street wall, with its pale projecting frame."""
    w = m.wall(PLAN[7], PLAN[8])
    mid, wide = 5.75, 4.7
    w.box(mid, 3.05, wide, .42, ROOF_Z+.12-3.05, PALE, .16)
    for k, z in enumerate(FLOORS):
        w.panel(mid, z+.05, 2.7, 1.12, TAUPE, .43)
        opening(m, w, mid, z+1.2, 2.7, 1.5, k == 1, 3, .37)
        opening(m, w, 1.65, z+.85, 1.25, 1.75, k == 2)
    # Garage and glazed entrance, both set below the projecting frame.
    w.panel(4.75, .1, 2.55, 2.55, DOOR, .06)
    w.panel(7.05, .1, 1.3, 2.6, ROOM, .06)
    w.panel(1.65, .1, 1.9, 2.55, DOOR, .06)
    if m.detail:
        for s, width in ((4.75, 2.55), (1.65, 1.9)):
            for i in range(1, 4):
                w.panel(s, .1+i*.64, width, .05, BAND, .09)
        w.panel(7.05, .1, .07, 2.6, RAIL, .09)
        w.box(6.02, -.4, .3, .22, 3.45, PALE, .1)
        m.light(*w.xy(7.05, .9), 2.8, 4.2, "ffc58a")


def athens_front(m):
    """Two stacks of shallow balconies, above garage doors."""
    w = m.wall(PLAN[13], PLAN[0])
    for j, s in enumerate((4.15, 12.65)):
        w.box(s, 3.05, 4.1, .16, ROOF_Z-3.05, TAUPE, .06, top=COPING)
        for k, z in enumerate(FLOORS):
            opening(m, w, s, z+.08, 2.65, 2.3, (j, k) in ((0, 0), (1, 2)), 3, .13)
            balcony(m, w, s, z, 3.8, .62, .1)
        w.panel(s, .45, 3.6, 2.35, DOOR, .06)
        if m.detail:
            for i in range(1, 4):
                w.panel(s, .45+i*.59, 3.6, .05, BAND, .09)
    for k, z in enumerate(FLOORS):
        opening(m, w, 8.4, z+.85, 1.5, 1.6, k == 1)
    w.panel(8.4, .45, 1.25, 2.35, PANE, .06)


def lot_side(m):
    """Brick walls and recessed balconies above the open lot."""
    south = m.wall(PLAN[0], PLAN[1])
    for j, s in enumerate((2.5, 6.9, 11.3)):
        for k, z in enumerate(FLOORS):
            opening(m, south, s, z+.85, 1.7, 1.6, (j, k) in ((0, 1), (2, 0)))
    recess = m.wall(PLAN[3], PLAN[4])
    for k, z in enumerate(FLOORS):
        opening(m, recess, 1.575, z+.08, 2.3, 2.3, k == 1, 3)
        balcony(m, recess, 1.575, z, 3.13, .88)
    inner = m.wall(PLAN[5], PLAN[6])
    for k, z in enumerate(FLOORS):
        opening(m, inner, 1.85, z+.85, 1.3, 1.6)
    east = m.wall(PLAN[6], PLAN[7])
    for j, s in enumerate((2.3, 6.55, 10.8, 15.05)):
        # Muted vertical panels tie the paired windows together.
        if j in (1, 2):
            east.panel(s, 3.05, 2.5, ROOF_Z-3.05, TAUPE if j == 1 else SLATE, .04)
        for k, z in enumerate(FLOORS):
            opening(m, east, s, z+.85, 1.75, 1.6, (j, k) in ((0, 2), (2, 1), (3, 0)), 2, .04 if j in (1, 2) else 0)


def neighbour_side(m):
    """The exposed end wall. Its joints and grey fields sit beside brick."""
    w = m.wall(PLAN[8], PLAN[9])
    fields = [(-.3, 1.6), (1.6, 3.7), (3.7, 6.7), (6.7, 8.7), (8.7, 11.6), (11.6, ROOF_Z)]
    for i, (a, b) in enumerate(fields):
        w.panel(4.75, a, 2.9, b-a, SLATE if i % 2 else TAUPE, .05)
        if i:
            w.panel(3.1, a-.07, 6.2, .14, BAND, .09)
    if m.detail:
        for a, b in ((PLAN[9], PLAN[10]), (PLAN[11], PLAN[12])):
            well = m.wall(a, b)
            for z in FLOORS:
                opening(m, well, 2.2, z+.85, 1.2, 1.5)


def roof(m):
    for i, (x, y, w, d) in enumerate(HEADS):
        m.box(x, y, ROOF_Z, w, d, HEAD_Z-ROOF_Z-.14, CLAD, top=False, bottom=False)
        m.box(x, y, HEAD_Z-.14, w+.14, d+.14, .14, SLATE, bottom=m.detail)
        # Glazed door facing the matching deck.
        ring = rectangle(x, y, w, d)
        wall = m.wall(*{0: (ring[0], ring[1]), 1: (ring[2], ring[3]), 2: (ring[3], ring[0])}[i])
        wall.panel(wall.length/2, ROOF_Z+DECKS[i][4]+.05, 1.5, 1.95, PANE, .07)
        if m.detail:
            wall.panel(wall.length/2, ROOF_Z+DECKS[i][4]+.05, .07, 1.95, FRAME, .1)
            for k in range(1, 5):
                for side in m.walls(ring):
                    side.panel(side.length/2, ROOF_Z+k*.58, side.length, .045, SLATE, .03)
    for i, (x, y, w, d, h) in enumerate(DECKS):
        m.box(x, y, ROOF_Z, w, d, h, SLATE, top=TIMBER if i == 1 else DECK, bottom=False)
        if not m.detail:
            continue
        z = ROOF_Z+h
        ring = rectangle(x, y, w-.1, d-.1)
        m.edge(ring, z+1.02, .03, RAIL, 4)
        for a, b in zip(ring, ring[1:]+ring[:1]):
            for t in (0, .33, .67):
                m.box(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, z, .05, .05, 1.02, RAIL, bottom=False)
        # A low table with two benches.
        m.box(x, y, z, 1.1, .7, .42, TIMBER, bottom=False)
        for side in (-1, 1):
            m.box(x, y+side*.95, z, 1.7, .55, .45, "c9c2b8", bottom=False)
    for x, y in UNITS:
        m.box(x, y, ROOF_Z+.08, .82, .82, .72, "c3c6c5", bottom=False)
        if m.detail:
            m.column(x, y, ROOF_Z+.805, .3, .03, "50565a", 10)


def build(m):
    m.prism(PLAN, -1.2, ROOF_Z, BRICK, ROOF)
    # The lidar shows a nearly flush roof edge, so the coping stays low.
    for i, w in enumerate(m.walls(PLAN)):
        if m.detail or w.length > 3:
            w.box(w.length/2, ROOF_Z-.12, w.length+.08, .3, .26, COPING, -.1)
    street_front(m)
    athens_front(m)
    lot_side(m)
    neighbour_side(m)
    roof(m)
