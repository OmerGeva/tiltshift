"""West 47th Street hotel, with the street along local -Y."""
from random import Random

from art import glass, metal, rectangle, warm, window

PLACE = dict(name="Hotel Riu Plaza Manhattan Times Square",
             at=[-73.98339089, 40.75894675], angle=-29, group="building",
             view=[0, 0, 81, 17.64, 59, 7], detail=80,
             replace=[[0, 0, 36.5, 30.9]])

SILVER = "d3d9da"                # plain paint stays quiet at night
SEAM = "a9b1b5"
SLATE = metal("465361")
LOUVER = "6d767d"
SPANDREL = glass("b3c5c5")
PANE = glass("5a7592")
PANE_2 = glass("7590a6")
LIT = window("819ba8")
CONCRETE = "b3b0a8"
PAVERS = "bcb2a0"
ROOF = "c9c5bb"

BASE = 23                       # podium roof
FLOOR = 128/42                  # 42 guest floors between podium and crown
# Surveyed lot half-sizes, with an assumed 20 ft setback at the street and rear.
W = 18.3-.4
B = 15.55-6.1
F = -B
ROOM = 2*W/11
JOG = -W/2                      # the rear steps in west of the quarter point
NOTCH = W-3*ROOM                # southeast corner drops away below the crown
CROWN = BASE+42*FLOOR


def level(floor):
    return BASE+floor*FLOOR


def plan(notch=0, grow=0):
    """Tower outline. `notch` cuts the southeast corner, `grow` offsets it."""
    g = grow
    front = [(-W-g, F-g), (W+g, F-g)]
    if notch:
        front = [(-W-g, F-g), (NOTCH+g, F-g), (NOTCH+g, F+notch-g), (W+g, F+notch-g)]
    return front + [(W+g, B+g), (JOG-g, B+g), (JOG-g, B-3+g), (-W-g, B-3+g)]


def slab_edges(m, ring, first, last):
    """Projecting metal floor edges, the strongest line on the tower."""
    for i in range(first, last):
        z = level(i)
        m.prism(ring, z-.27, z+.33, SILVER, cap=None if m.detail else False)


def windows(m, wall, s, width, first, last, seed, share=11):
    """One column of dark panes with a few occupied rooms."""
    wall.panel(s, level(first), width, (last-first)*FLOOR, PANE, .05)
    rooms = Random(seed)
    for i in range(first, last):
        key = rooms.randrange(100)
        if key < share:
            wall.panel(s, level(i)+.3, width-.1, FLOOR-.6, LIT, .1)
        elif m.detail and key > 62:
            wall.panel(s, level(i)+.24, width, FLOOR-.44, PANE_2, .08)
    if m.detail:
        for edge in (-width/2, width/2):
            wall.panel(s+edge, level(first), .09, (last-first)*FLOOR, SEAM, .14)


def podium(m):
    # Recessed infill inside a deep metal frame.
    m.box(0, .2, 0, 36.6, 30.7, BASE, SILVER, top=PAVERS, bottom=False)
    street = m.wall((-18.3, -15.15), (18.3, -15.15))
    for s in (.75, 35.5):
        width = 1.5 if s < 9 else 2.2
        street.box(s, 0, width, .5, 23.7, SILVER, .23)
    street.box(18, 20.8, 33, .5, 2.9, SILVER, .23)
    for x, y, w, d in ((0, 15.3, 36.6, .4), (-18.1, 0, .4, 30.2), (18.1, 0, .4, 30.2)):
        m.box(x, y, BASE, w, d, .7, SILVER, bottom=False)
    left, span = 1.5, 32.9
    middle = left+span/2
    pitch = span/14
    street.panel(middle, 0, span, 5.4, SLATE)
    street.panel(middle, 5.4, span, 9.1, "bcc3c6", .12)
    street.panel(left+span*.1, 5.4, span*.2, 9.1, "5b4248", .17)
    street.panel(middle, 14.5, span, 3.4, PANE)
    street.panel(middle, 18.1, span, 2.7, LOUVER)
    street.box(middle, 14.4, span, .4, .24, SILVER, .15)
    street.box(middle, 17.9, span, .4, .26, SILVER, .15)
    for i in range(14):
        s = left+(i+.5)*pitch
        street.panel(s, .2, pitch-.2, 4.7, warm("927b65") if 5 <= i <= 8 else PANE, .12)
        if i in (2, 5, 6, 10):
            street.panel(s, 14.8, pitch-.3, 2.9, LIT, .1)
        if i in (1, 2, 5, 6, 8, 9):
            street.panel(s, 18.16, pitch-.16, 2.64, SPANDREL, .1)
        if m.detail and i:
            street.panel(left+i*pitch, 14.6, .13, 6.2, SILVER, .16)
    street.box(18.3, 4.35, 11, 1.5, .48, SLATE, .55)
    if m.detail:
        street.panel(18.3, 4.42, 10.7, .16, warm("ffe2af"), 1.34)
        for z in (8.4, 11.4):
            street.panel(middle, z, span, .07, SEAM, .27)
        for i in range(1, 10):
            street.panel(left+i*span/10, 5.4, .07, 9.1, SEAM, .27)


def tower(m):
    # Pale spandrel glass is the base colour. Dark panes sit on top of it.
    m.prism(plan(), BASE, level(37), SPANDREL, cap=PAVERS)
    m.prism(plan(2.1), level(37), level(38), SPANDREL, cap=PAVERS)
    m.prism(plan(4.2), level(38), CROWN, SPANDREL, cap=False)
    slab_edges(m, plan(0, .16), 1, 38)
    slab_edges(m, plan(2.1, .16), 38, 39)
    slab_edges(m, plan(4.2, .16), 39, 42)

    south = m.wall((-W, F), (W, F))
    for i in range(11):
        first = 0 if i in (0, 1, 9, 10) else 20
        windows(m, south, (i+.42)*ROOM, 1.62, first, 37 if i > 7 else 42, 40+i)
    for depth, first, last in ((2.1, 37, 38), (4.2, 38, 42)):
        back = m.wall((NOTCH, F+depth), (W, F+depth))
        for i in range(3):
            windows(m, back, (i+.42)*ROOM, 1.62, first, last, 60+i+first)

    # The lower 20 guest floors step forward between the outer rooms.
    a, b, out = -W+2*ROOM, W-2*ROOM, 1.3
    x, wide = (a+b)/2, b-a
    m.box(x, F-out/2, BASE, wide, out, 20*FLOOR, SPANDREL, top=SILVER, bottom=False)
    bay = rectangle(x, F-out/2, wide+.32, out+.32)
    slab_edges(m, bay, 1, 21)
    front = m.wall((a, F-out), (b, F-out))
    for i in range(7):
        windows(m, front, (i+.42)*ROOM, 1.62, 0, 20, 80+i)

    # Metal lot-line wall on the front half of the east side.
    m.box(W+.1, F+4.25, BASE, .5, 8.5, 29*FLOOR, SILVER, bottom=False)
    east = m.wall((W, F), (W, B))
    windows(m, east, 9.8, 1.4, 0, 42, 101)
    windows(m, east, 17.4, 1.4, 0, 42, 102)
    if m.detail:
        blind = m.wall((W+.35, F), (W+.35, F+8.5))
        for i in range(1, 5):
            blind.panel(i*1.7, BASE, .06, 29*FLOOR, SEAM, .09)
        for i in range(2, 29, 2):
            blind.panel(4.25, level(i), 8.5, .07, SEAM, .09)

    west = m.wall((-W, B-3), (-W, F))
    windows(m, west, 1.9, 1.3, 0, 42, 111)
    m.box(-W-.1, B-3.45, BASE, .4, .9, CROWN-BASE, CONCRETE, bottom=False)
    if m.detail:
        for s in (5.8, 9.1, 12.4):
            west.panel(s, BASE, .11, CROWN-BASE, SILVER, .12)

    # Rear: exposed concrete core between glazed rooms.
    m.box(-3.6, B+.05, BASE, 10.8, .5, CROWN-BASE, CONCRETE, bottom=False)
    north = m.wall((W, B), (JOG, B))
    for i in range(5):
        windows(m, north, (i+.5)*ROOM, 1.62, 0, 42, 121+i)
    rear = m.wall((JOG, B-3), (-W, B-3))
    for i in range(2):
        windows(m, rear, (i+.6)*ROOM, 1.62, 0, 42, 131+i)


def crown(m):
    top, deck, well = 158.2, 156.7, 153.4
    ring = plan(4.2, .1)
    m.prism(ring, CROWN-.2, top, SILVER, cap=False)
    # Rooftop pieces are placed on the guest room grid, not on photo positions.
    edge = -W+1+4*ROOM
    pit = [(-W+1, F+1), (edge, F+1), (edge, B-4), (-W+1, B-4)]
    y = F+5.2
    roof = [(edge+1, F+1), (NOTCH-.9, F+1), (NOTCH-.9, y), (W-1, y), (W-1, B-1), (edge+1, B-1)]
    m.cap(ring, top, SILVER, [pit[::-1], roof[::-1]])
    for hole, z, paint in ((pit, well, LOUVER), (roof, deck, ROOF)):
        m.prism(hole[::-1], z, top, SEAM, cap=False)
        m.cap(hole, z, paint)
    # Cooling units in the open west well, then the raised rooftop rooms.
    for x in (-W+1+(i+1)*ROOM for i in range(3)):
        m.box(x, F/2, well, 2.4, 6, 3.3, metal("a9b1b5"), top=metal("4b555c"), bottom=False)
        if m.detail:
            for j in range(3):
                m.column(x, F/2-1.9+1.9*j, well+3.3, .75, .16, SILVER, 10, cap=SLATE)
    m.box(-W+1+ROOM, B-6, well, 2*ROOM, 4, 1.8, ROOF, bottom=False)
    m.box(-ROOM, B/2, well, 2.5*ROOM, 7, 5, CONCRETE, top=ROOF, bottom=False)
    m.box(2*ROOM, B/2, deck, 2.5*ROOM, 7, 1.8, CONCRETE, top=ROOF, bottom=False)
    if m.detail:
        for j in range(4):
            m.box(4.25*ROOM, B/2-3+2*j, deck, 2.4, .9, .9, SILVER, top=SLATE, bottom=False)
        for depth, floor in ((1.05, 37), (3.15, 38)):
            for j in (-.45, .45):
                m.box((NOTCH+W)/2, F+depth+j, level(floor)+.26, 3*ROOM-1.2, .3, .12,
                      metal("8f8a83"), bottom=False)
    # Blank framed recess on the west face. No lettering.
    side = m.wall((-W-.1, B-3), (-W-.1, F))
    side.panel(8.3, CROWN+1.3, 12.6, 4.7, LOUVER, .05)
    if m.detail:
        for z in (CROWN+1.1, CROWN+5.8):
            side.box(8.3, z, 13, .3, .3, SILVER, .15)
        face = m.wall((-W, F-.1), (NOTCH, F-.1))
        for i in range(1, 8):
            face.panel(i*ROOM, CROWN+.3, .07, top-CROWN-.3, SEAM)


def build(m):
    podium(m)
    tower(m)
    crown(m)
