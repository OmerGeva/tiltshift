"""One Park Drive, the round residential tower at Wood Wharf, London."""
from math import cos, sin, sqrt, tau
from zlib import crc32

from art import circle, clear_glass, glass, metal, pavers, warm

PLACE = dict(name="One Park Drive", at=[-0.0150653, 51.5022496], angle=0, group="attraction",
             view=[0, 0, 98, 16.95, 58, 38], detail=62,
             replace=[circle(0, 0, 21.3, 24)],
             lot=dict(ground=circle(0, 0, 22.3, 32), surface="plaza"))

STONE = "ece7dd"
EDGE = "f7f3ea"
SOFFIT = "cfc8bb"
DECK = "a9a49a"
PANE = glass("6d8997")
LOFT_GLASS = glass("546771")
DEEP = glass("35454f")
RAIL = clear_glass("b9d3d8")
ROOM = warm("8b9190")
RECESS = glass("84929a")
DARK = metal("3d4347")
BRONZE = metal("77695a")

# Floor levels are designed within the published 205 m and 58 storeys.
# Repeats land on the 7 mm export grid, so equal floors compress well.
LOFT_H, UPPER_H = 3.598, 3.3005
LOFT = 11.0
CLUSTER = LOFT+8*LOFT_H
BAY = CLUSTER+23*UPPER_H
PENT = BAY+23*UPPER_H
BAYS, BOXES = 10, 14
R_BAY, R_BOX, BOX_W, BOX_IN = 18.1, 20.1, 2.36, 17.45


def storey(m, rooms, z, h, roof, recess=RECESS):
    """Stone sides around each room, with a dark glazed recess between rooms."""
    ring = [p for room in rooms for p in room]
    size = len(rooms[0])
    for i, a in enumerate(ring):
        b = ring[(i+1) % len(ring)]
        m.quad((*a, z), (*b, z), (*b, z+h), (*a, z+h), recess if i % size == size-1 else STONE)
    m.cap(ring[::-1], z, SOFFIT)
    if roof:
        m.cap(ring, z+h, DECK)


def occupied(zone, floor, i):
    return crc32(f"{zone}/{floor}/{i}".encode()) % 100 < 15


def polar(r, a):
    return r*cos(a), r*sin(a)


def panel(m, a, b, z, h, tint, out=.05, trim=0.):
    face = m.wall(a, b)
    face.panel(face.length/2, z, face.length-2*trim, h, tint, out)


def annulus(m, outer, inner, z, tint, down=False):
    n = len(outer)
    for i in range(n):
        j = (i+1) % n
        p = [(*outer[i], z), (*outer[j], z), (*inner[j], z), (*inner[i], z)]
        m.quad(*(p[::-1] if down else p), tint)


def balcony(m, r, inner, z, h, n):
    """Pale round slab edge around a recessed floor."""
    ring, hole = circle(0, 0, r, n), circle(0, 0, inner, n)
    m.prism(ring, z, z+h, EDGE, cap=False)
    annulus(m, ring, hole, z+h, DECK)
    annulus(m, ring, hole, z, SOFFIT, down=True)


def base(m):
    n = 40 if m.detail else 20
    m.prism(circle(0, 0, 18.2, n), 0, 5.1, DEEP, cap=False)
    balcony(m, 21, 17.4, 4.75, 1.25, n)
    if m.detail:
        folds = 72
        zigzag = [polar(19.75 if i % 2 else 19.05, tau*i/folds) for i in range(folds)]
        m.prism(zigzag, 6, 10, glass("668795"), cap=False)
        m.prism(circle(0, 0, 20.8, n), 6, 7.05, RAIL, cap=False)
        m.prism(circle(0, 0, 18.75, n), 0, .1, pavers("b8b1a5"))
        for i in range(20):
            x, y = polar(18.75, tau*(i+.5)/20)
            m.box(x, y, 0, .5, .72, 4.8, STONE, tau*(i+.5)/20+tau/4, top=False, bottom=False)
    else:
        m.prism(circle(0, 0, 19.4, n), 6, 10, glass("668795"), cap=False)
    for i in range(20):
        if occupied(0, 0, i):
            a, b = polar(18.2, tau*i/20), polar(18.2, tau*(i+1)/20)
            panel(m, a, b, .5, 3.7, ROOM, .1 if m.detail else .3, .7)
    balcony(m, 21, 16.6, 10, 1, n)
    for i in range(8):
        m.light(*polar(19.6, tau*(i+.5)/8), 3.6, 5.2, "ffd6a0")


def lofts(m):
    n = 36 if m.detail else 20
    bays = 20
    wall = circle(0, 0, 16.9, bays)
    m.prism(wall, LOFT, CLUSTER, LOFT_GLASS, cap=False)
    for f in range(8):
        z = LOFT+f*LOFT_H
        if f:
            balcony(m, 19.25, 16.6, z-.72, .72, n)
        for i, face in enumerate(m.walls(wall)):
            if occupied(1, f, i):
                face.panel(face.length/2, z+.15, face.length-1.5, 2.55, ROOM, .06)
            if m.detail:
                face.panel(0, z, 1.05, 2.88, STONE, .2)
        if m.detail:
            m.prism(circle(0, 0, 20.6 if not f else 19.1, n), z, z+1.05, RAIL, cap=False)


def boxes(m, f):
    """Rooms on one middle floor. They step sideways on every other level."""
    front = sqrt(R_BOX**2-BOX_W**2)
    result = []
    for i in range(BOXES):
        a = tau*(i+(f % 2)*.5)/BOXES
        c, s = cos(a), sin(a)
        result.append([(d*c-v*s, d*s+v*c) for d, v in
                       ((BOX_IN, -BOX_W), (front, -BOX_W), (front, BOX_W), (BOX_IN, BOX_W))])
    return result


def clusters(m):
    if not m.detail:
        m.prism(circle(0, 0, 19.75, 28), CLUSTER, BAY, STONE, cap=DECK, bottom=True)
    for f in range(23):
        z = CLUSTER+f*UPPER_H
        rooms = boxes(m, f)
        if m.detail:
            storey(m, rooms, z, UPPER_H, True)
        for i, room in enumerate(rooms):
            after = rooms[(i+1) % BOXES]
            tint = ROOM if occupied(2, f, i) else PANE
            panel(m, room[1], room[2], z+.55, 2.25, tint, .05 if m.detail else .2, .48)
            if m.detail:
                panel(m, room[2], after[1], z, 1.08, RAIL, -.18)
            else:
                panel(m, room[2], after[1], z+.75, 2.0, RECESS, .38, .3)


def bay_points(f, i):
    pitch = tau/BAYS
    a = pitch*(i+(f % 2)*.5)
    crown = f == 23
    span, inner = pitch*(.86 if crown else .66), 16.2 if crown else 14.9
    return [polar(R_BAY, a+span*j/3) for j in range(4)] + [polar(inner, a+span+.02)]


def bays(m):
    if not m.detail:
        m.prism(circle(0, 0, 18.0, 30), BAY, 204.2, STONE, cap=False)
    for f in range(24):
        top = f == 23
        z = BAY+f*UPPER_H
        h = 204.2-PENT if top else UPPER_H
        rooms = [bay_points(f, i) for i in range(BAYS)]
        if m.detail:
            storey(m, rooms, z, h, not top, STONE if top else RECESS)
        for i, room in enumerate(rooms):
            after = rooms[(i+1) % BAYS]
            stages = ((.65, 3.75), (5.0, 4.0)) if top else ((.62, 2.08),)
            for k, (low, height) in enumerate(stages):
                tint = ROOM if occupied(3, f+k, i) else PANE
                if m.detail:
                    for j in range(3):
                        face = m.wall(room[j], room[j+1])
                        left, right = (.45 if j == 0 else .04), (.45 if j == 2 else .04)
                        face.panel((left+face.length-right)/2, z+low,
                                   face.length-left-right, height, tint, .05)
                else:
                    panel(m, room[0], room[3], z+low, height, tint, .72 if top else .42, .35)
                    panel(m, room[3], after[0], z+low+.15, height-.2, RECESS, .24, .3)
            if m.detail and not top:
                panel(m, room[3], after[0], z, 1.08, RAIL, -.12)


def roof(m):
    """Open crown around a dark plant deck, with a parked cleaning cradle."""
    n = 30
    inner = circle(0, 0, 15.7, n)
    if m.detail:
        crown = [p for i in range(BAYS) for p in bay_points(23, i)]
    else:
        crown = circle(0, 0, 18, n)
    m.cap(crown, 204.2, EDGE, holes=[inner])
    m.prism(inner[::-1], 201.7, 204.2, SOFFIT, cap=False)
    m.cap(inner, 201.7, "5e6264")
    m.column(0, 0, 201.7, 7.6, 2.3, DARK, 20 if m.detail else 12, cap="70767a")
    m.box(1.2, -.6, 204, 4.6, 2.2, .55, BRONZE, .5, bottom=False)
    m.beam((-2, -2.2, 204.55), (8.8, 5.6, 204.7), .28, DARK, 4)
    if m.detail:
        for i in range(6):
            x, y = polar(11, tau*(i+.3)/6)
            m.box(x, y, 201.7, 2.4, 1.7, 1.4, "8b9193", tau*(i+.3)/6, bottom=False)


def build(m):
    base(m)
    lofts(m)
    clusters(m)
    bays(m)
    roof(m)
