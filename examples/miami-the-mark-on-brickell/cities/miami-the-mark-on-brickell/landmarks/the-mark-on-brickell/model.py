"""The Mark on Brickell, a bayfront tower and garage in Miami.

Metres from the tower's centre. The street front faces -Y, the bay is on +X.
Both long fronts and both ends repeat, so one recipe draws each pair.
"""
from zlib import crc32

from art import clay, clear_glass, curtain, glass, metal, turf, warm, water

TOWER = [(-32.95, -10.25), (32.95, -10.25), (32.95, 10.25), (-32.95, 10.25)]
GARAGE = [(-29.5, 10.25), (24.3, 10.25), (24.3, 15), (29.4, 15), (29.4, 48), (28.4, 48), (28.4, 52),
          (24.5, 52), (24.5, 53.7), (-35.5, 53.7), (-35.5, 52), (-39.6, 52), (-39.3, 48),
          (-33.6, 15.5), (-29.5, 15.5)]
# The shared drop-off drive in front of the entrance stays with the live map.
GROUND = [(-41.6, -17.6), (-15.5, -17.6), (-15.5, -12.2), (15.5, -12.2), (15.5, -17.6), (42.8, -17.6), (42.8, 4), (39, 55.6), (-41.6, 55.6)]

PLACE = dict(name="The Mark on Brickell", at=[-80.189186756, 25.761992962], angle=-13.3,
             group="attraction", view=[0, 6, 50, 18.0, 60, -42], detail=60,
             replace=[[list(p) for p in TOWER], [list(p) for p in GARAGE]],
             lot=dict(ground=[list(p) for p in GROUND], surface="plaza"))

CREAM = "ecdfc0"
SAND = "e6d0a6"
RED = "b04a40"
SLAB = "f4f1e8"
RAIL = clear_glass("8fc3c6")
PANE = glass("3f5a66")
DOOR = glass("35494f")
ROOF = clay("b9604d")
DECK = "d9d2c3"
WHITE = metal("eceae2")
DARK = "3a3d42"
MECH = metal("b9bcba")
ROOM = (warm("a08f72"), warm("8d8a80"), warm("ab9a7c"))

DECK_Z = 19.7
# Slab tops. A regular 2.71 m storey above the garage deck, taller at each end.
LEVELS = [7.6, 10.9, 13.7, 16.5] + [DECK_Z+2.714*k for k in range(29)] + [98.75, 102.0]
WIDE = {4+k for k in (11, 12, 13, 25, 26, 27, 28)}
RED_TOP = LEVELS[5]
WINDOWS = ((27.7, 1.25), (24.9, 1.25), (22.1, 1.6), (18.9, 2.1), (10.5, 1.7))


def room(side, bay, floor):
    """The same few occupied rooms at both scales."""
    k = crc32(f"{side}/{bay}/{floor}".encode()) % 36
    return ROOM[k] if k < 3 else None


def ledge(face, a, b, depth, z, detail):
    """A balcony on one wall. Its hidden back and underside stay out."""
    deep = .26 if detail else .5
    m = face.model
    if detail or depth > 1:
        m.quad(face.pt(a, z, depth), face.pt(b, z, depth), face.pt(b, z), face.pt(a, z), SLAB)
    parts = [(z-.26, deep, SLAB)] + ([(z, 1.05, RAIL)] if detail else [])
    for low, h, tint in parts:
        face.panel((a+b)/2, low, b-a, h, tint, depth)
        if detail:
            m.quad(face.pt(a, low), face.pt(a, low, depth), face.pt(a, low+h, depth), face.pt(a, low+h), tint)
            m.quad(face.pt(b, low, depth), face.pt(b, low), face.pt(b, low+h), face.pt(b, low+h, depth), tint)


def corner(m, sx, sy, z, start, stop):
    """A balcony that wraps one corner of the tower."""
    path = [(start, 10.25), (start, 11.55), (34.4, 11.55), (34.4, stop), (32.95, stop)]
    flip = sx*sy > 0

    def face(points, tint):
        pts = [(x*sx, y*sy, h) for x, y, h in points]
        m.quad(*(pts[::-1] if flip else pts), tint)

    face([(start, 10.25, z), (32.95, 10.25, z), (32.95, 11.55, z), (start, 11.55, z)][::-1], SLAB)
    face([(32.95, stop, z), (34.4, stop, z), (34.4, 11.55, z), (32.95, 11.55, z)][::-1], SLAB)
    parts = [(z-.26, z, SLAB), (z, z+1.05, RAIL)] if m.detail else [(z-.26, z+.24, SLAB)]
    for low, high, tint in parts:
        for i, (a, b) in enumerate(zip(path, path[1:])):
            if m.detail or i in (1, 2):
                face([(*b, low), (*a, low), (*a, high), (*b, high)], tint)


def pane(face, u, z, w, h, out, side, bay, floor, tint=PANE):
    lit = room(side, bay, floor)
    # Far away, only the lit rooms sit in front of the merged dark recess.
    merged = tint is DOOR and not face.model.detail
    if lit or not merged:
        face.panel(u, z, w, h, lit or tint, out+(.03 if merged else 0))


def long_front(m, face, side):
    c = face.length/2
    north = side == 1
    if not m.detail:
        # One dark recess behind each balcony stack. The slabs divide it.
        base = DECK_Z if north else 7.6
        for u, w, top in ((-4.6, 7.6, 98.5), (4.6, 7.6, 98.5), (-14.3, 3.7, 98.5), (14.3, 3.7, 98.5)):
            face.panel(c+u, base, w, top-base, DOOR, .07)
        for u in (-30.9, 30.9):
            face.panel(c+u, 7.6, 3.2, 90.9, DOOR, .07)
    for f, z in enumerate(LEVELS):
        covered = north and z < DECK_Z-1
        for s in (-1, 1):
            tag = 0 if s < 0 else 9
            for i, (u, w) in enumerate(WINDOWS):
                if covered or (z > 101 and i < 3):
                    continue
                if not m.detail and i == 1:
                    continue
                recessed = f in WIDE and i < 2
                if not m.detail and i == 0:
                    u, w = 26.3, 3.2
                if z > 101:
                    h = 2.5
                elif z > 98:
                    h = 2.2
                else:
                    h = 2.25 if recessed else 1.5
                low = z+.05 if recessed else z+.72
                pane(face, c+s*u, low, w, h, .08, side, i+tag, f)
                if m.detail and not recessed:
                    face.panel(c+s*u, low-.13, w+.2, .13, SLAB, .11)
                    if i > 1:
                        face.panel(c+s*u, low, .09, h, WHITE, .11)
            if not covered:
                if z < 101:
                    for j, u in enumerate((2.4, 6.7)):
                        pane(face, c+s*u, z, 3.4, 2.25, .07, side, 5+j+tag, f, DOOR)
                    pane(face, c+s*14.3, z, 3.5, 2.25, .07, side, 7+tag, f, DOOR)
            if z < 98:
                pane(face, c+s*30.9, z, 3.1, 2.25, .07, side, 8+tag, f, DOOR)
        if covered:
            continue
        if 10 < z < 101:
            if z < 98:
                ledge(face, c-8.85, c+8.85, 1.3, z, m.detail)
                if m.detail:
                    for u in (-4.5, 0, 4.5):
                        face.box(c+u, z, .14, 1.2, 2.45, SAND, .62, top=False)
            else:
                ledge(face, c-4.4, c+4.4, 1.3, z, m.detail)
            for u in (-14.32, 14.32):
                ledge(face, c+u-2.28, c+u+2.28, .8, z, m.detail)
        elif z > 101:
            for u in (-6.65, 6.65):
                ledge(face, c+u-2.2, c+u+2.2, 1.3, z, m.detail)


def end_front(m, face, side):
    c = face.length/2
    if not m.detail:
        for u in (-7.9, 7.9):
            face.panel(c+u, 7.6, 3.7, 90.9, DOOR, .07)
    for f, z in enumerate(LEVELS[:-1]):
        pane(face, c, z+.6, 2.7, 1.7, .56, side, 0, f)
        for s in (-1, 1):
            if m.detail or room(side, 2+s, f):
                pane(face, c+s*3.9, z+.6, 1.5, 1.7, .08, side, 2+s, f)
            if z < 98:
                pane(face, c+s*7.9, z, 3.6, 2.25, .07, side, 5+s, f, DOOR)
        if m.detail:
            face.panel(c, z+.6, .09, 1.7, WHITE, .59)


def tower(m):
    m.prism(TOWER, 0, RED_TOP, RED, cap=False)
    m.prism(TOWER, RED_TOP, 98.75, CREAM, cap=DECK)
    m.box(0, 0, 98.75, 59, 20.5, 3.35, CREAM, top=DECK, bottom=False)
    m.box(0, 0, 102.1, 41.8, 20.5, 3.65, CREAM, top=DECK, bottom=False)
    for s in (-1, 1):
        m.box(s*31.25, 0, 98.75, 3.5, 13.8, 3.35, CREAM, top=DECK, bottom=False)
        m.box(s*33.2, 0, 0, .5, 4, RED_TOP, RED, top=False, bottom=False)
        m.box(s*33.2, 0, RED_TOP, .5, 4, 103.4-RED_TOP, CREAM, top=SLAB, bottom=False)
    fronts = m.walls(TOWER)
    # The warmer centre of each long front.
    for i, face in ((0, fronts[0]), (1, fronts[2])):
        c = face.length/2
        for u, w in ((-10.45, 2.9), (10.45, 2.9), (0, 17.7)):
            face.panel(c+u, RED_TOP, w, 105.75-RED_TOP, SAND, .03)
        long_front(m, face, i)
    end_front(m, fronts[1], 2)
    end_front(m, fronts[3], 3)
    for sx in (-1, 1):
        for sy in (-1, 1):
            for f, z in enumerate(LEVELS):
                # The bayside room's roof takes the place of one low balcony.
                if z < 98 and not (f == 0 and sx > 0 > sy):
                    wide = f in WIDE
                    # The garage meets the north wall below its deck.
                    start = 23.6 if wide else 29.55 if z < DECK_Z else 28.9
                    corner(m, sx, sy, z, start, 2.02 if wide else 5.7)


def parapet(m, a, b, z, h, tint=CREAM):
    """A thin upstand between two corners. It sits just inside the wall."""
    (x, y), (u, v) = a, b
    w, d = abs(u-x)+.3, abs(v-y)+.3
    m.box((x+u)/2, (y+v)/2, z, w, d, h, tint, top=SLAB, bottom=False)


def gable(m, x0, x1, half, eave, ridge, flat=0):
    """A tiled roof along X, with an optional narrow walkway on the ridge."""
    m.quad((x0, -half, eave), (x1, -half, eave), (x1, -flat, ridge), (x0, -flat, ridge), ROOF)
    m.quad((x1, half, eave), (x0, half, eave), (x0, flat, ridge), (x1, flat, ridge), ROOF)
    if flat:
        m.quad((x0, -flat, ridge-.4), (x1, -flat, ridge-.4), (x1, flat, ridge-.4), (x0, flat, ridge-.4), DECK)
        m.quad((x1, -flat, ridge), (x1, -flat, ridge-.4), (x0, -flat, ridge-.4), (x0, -flat, ridge), CREAM)
        m.quad((x0, flat, ridge), (x0, flat, ridge-.4), (x1, flat, ridge-.4), (x1, flat, ridge), CREAM)
    for x, turn in ((x0, 1), (x1, -1)):
        ring = [(x, half, eave), (x, -half, eave), (x, -flat, ridge), (x, flat, ridge)][::turn]
        m.quad(*ring, CREAM)


def crown(m):
    for s in (-1, 1):
        for y in (-10.08, 10.08):
            parapet(m, (s*21.1, y), (s*29.3, y), 102.1, 1.1)
            parapet(m, (s*29.7, y), (s*32.78, y), 98.75, 1.1)
            parapet(m, (s*16.7, y), (s*20.7, y), 105.75, 1.15)
            parapet(m, (s*9, y), (s*12.5, y), 105.75, 3.05)
        for t in (-1, 1):
            parapet(m, (s*32.78, t*7.2), (s*32.78, t*9.7), 98.75, 1.1)
        # Lower and upper tiled roofs step down toward the bay and the street.
        x = sorted((s*23, s*33.15))
        m.box(s*28.075, 0, 102.1, 10.15, 10, 1, CREAM, top=False, bottom=False)
        gable(m, *x, 5, 103.1, 105.9, 1.1)
        m.box(s*28, 0, 105.5, 1.5, 1.5, 1.3, CREAM, top=SLAB, bottom=False)
        x = sorted((s*18.9, s*23))
        m.box(s*20.95, 0, 102.1, 4.1, 10, 4.8, CREAM, top=False, bottom=False)
        gable(m, *x, 5, 106.9, 110.5)
        # A screened yard with one cooling tower.
        for y in (-5.2, 5.2):
            m.box(s*13.8, y, 105.75, 10, .35, 5.7, CREAM, top=SLAB, bottom=False)
        m.box(s*18.65, 0, 105.75, .4, 10.1, 5.7, CREAM, top=SLAB, bottom=False)
        m.box(s*13.5, .6, 105.75, 5.8, 4.4, 6.1, MECH, bottom=False)
        if m.detail:
            for x in (12.1, 14.9):
                m.column(s*x, .6, 111.85, 1.12, .35, MECH, 12, cap=DARK)
            m.box(s*13.5, -2.9, 105.75, 2.2, 1.6, 2.1, MECH, bottom=False)
            m.box(s*13.5, 7.6, 105.75, 3.1, 2.2, 1.6, MECH, bottom=False)
            m.box(s*17, -7.4, 105.75, 1.8, 1.8, 1.9, MECH, bottom=False)
    # The central tiled roof with one street gable and one garden gable.
    m.box(0, 0, 105.75, 17.6, 17.7, 6.25, RED, top=ROOF, bottom=False)
    h = 8.5
    base = [(-h, -h), (h, -h), (h, h), (-h, h)]
    for (x, y), (u, v) in zip(base, base[1:]+base[:1]):
        m.tri((x, y, 112), (u, v, 112), (0, 0, 118.1), ROOF)
    for s in (-1, 1):
        def at(x, y, z):
            return (x*-s, y*s, z)
        m.box(0, s*9.54, 105.75, 8.8, 1.4, 6.25, RED, top=SLAB, bottom=False)
        m.tri(at(-3.8, 10.24, 112), at(3.8, 10.24, 112), at(0, 10.24, 114.8), RED)
        m.quad(at(3.8, 10.24, 112), at(3.8, 8.5, 112), at(0, 4.58, 114.8), at(0, 10.24, 114.8), ROOF)
        m.quad(at(-3.8, 8.5, 112), at(-3.8, 10.24, 112), at(0, 10.24, 114.8), at(0, 4.58, 114.8), ROOF)
        face = m.walls(TOWER)[0 if s < 0 else 2]
        face.panel(32.95, 108.9, 1.3, 2.3, PANE, .04)
        if m.detail:
            face.panel(32.95, 112.4, .8, 1, PANE, .04)
            face.panel(32.95, 108.7, 1.7, .2, SLAB, .07)
            for u in (-3.3, 3.3):
                face.panel(32.95+u, 106.9, 1.2, 1.9, PANE, .04)
    m.beam((0, -.3, 117.9), (0, -.3, 119.3), .07, WHITE, 4)


def garage(m):
    m.prism(GARAGE, 0, DECK_Z, RED, cap=DECK)
    inset = [(x+(.3 if x < 0 else -.3), y) for x, y in GARAGE]
    for i in (3, 8, 12):
        (x, y), (u, v) = GARAGE[i], GARAGE[i+1]
        face = m.wall((x, y), (u, v))
        m.quad((x, y, DECK_Z), (u, v, DECK_Z), (u, v, DECK_Z+1), (x, y, DECK_Z+1), RED)
        m.quad((*inset[i+1], DECK_Z), (*inset[i], DECK_Z), (*inset[i], DECK_Z+1), (*inset[i+1], DECK_Z+1), CREAM)
        m.quad((x, y, DECK_Z+1), (u, v, DECK_Z+1), (*inset[i+1], DECK_Z+1), (*inset[i], DECK_Z+1), SLAB)
        n = round(face.length/4.2)
        for z in (1.6, 5, 8.4, 11.8, 15.2):
            face.row(n if m.detail else max(2, n//3), z, 1.75, 2.7 if m.detail else 9.6, DARK, .5, .05)
            if m.detail:
                face.panel(face.length/2, z-.5, face.length, .18, SAND, .07)
    # Corner pavilions with small tiled roofs.
    for x, y in ((-37.5, 50), (26.4, 50)):
        m.box(x, y, DECK_Z, 3.9, 3.9, 2.9, CREAM, top=False, bottom=False)
        w = 2.25
        ring = [(x-w, y-w), (x+w, y-w), (x+w, y+w), (x-w, y+w)]
        for a, b in zip(ring, ring[1:]+ring[:1]):
            m.tri((*a, 22.6), (*b, 22.6), (x, y, 24.3), ROOF)
    amenity(m)


def amenity(m):
    z = DECK_Z
    m.box(-21.7, 34, z, 18, 33.4, .06, "8b4b43", bottom=False)
    m.box(-21.7, 34, z+.06, 10.97, 23.77, .05, "3f6c93", bottom=False)
    m.box(12.3, 31.8, z, 25.4, 20.4, .06, "ece4d3", bottom=False)
    pool = [(3.8, 28.6), (17.1, 28.6), (17.1, 23.9), (23.9, 23.9), (23.9, 39.7), (17.1, 39.7), (17.1, 35), (3.8, 35)]
    m.cap(pool, z+.12, water("45adc4"))
    # Garden pavilion between the court and the pool.
    m.box(-9.1, 32.4, z, 4.6, 10.4, 3.2, CREAM, top=False, bottom=False)
    eaves = [(-11.9, 26.6), (-6.3, 26.6), (-6.3, 38.2), (-11.9, 38.2)]
    m.sides(eaves, z+3.2, [(-9.1, 29.6), (-9.1, 29.6), (-9.1, 35.2), (-9.1, 35.2)], z+5.5, ROOF)
    # Red trellis over the west walk.
    n = 12 if m.detail else 4
    for i in range(n):
        y = 18+29*i/(n-1)
        m.box(-33.2-.166*(y-18), y, z+1.2, 4, 1.5 if m.detail else 4.2, .16, RED, bottom=False)
    for x, y in ((-30.2, 25.6), (-13.2, 25.6), (-30.2, 43.5), (-13.2, 43.5)):
        m.beam((x, y, z), (x, y, z+7.2), .09, WHITE, 4)
        if m.detail:
            m.box(x+(.7 if x < -20 else -.7), y, z+7.1, 1.4, .4, .2, WHITE)
    if m.detail:
        q = z+.13
        for x in (-5.485, -4.115, 4.115, 5.485):
            m.box(-21.7+x, 34, q, .1, 23.77, .02, "eef0ec", bottom=False)
        for y in (-11.88, -6.4, 6.4, 11.88):
            m.box(-21.7, 34+y, q, 10.97 if abs(y) > 7 else 8.23, .1, .02, "eef0ec", bottom=False)
        m.box(-21.7, 34, q, .1, 12.8, .02, "eef0ec", bottom=False)
        m.box(-21.7, 34, q, 12.8, .06, .95, "dde3e4", bottom=False)
        for a, b in zip(pool, pool[1:]+pool[:1]):
            m.beam((*a, z+.12), (*b, z+.12), .17, SLAB, 4)
        for i in range(8):
            m.box(5.2+1.5*i, 37.1, z+.06, .7, 1.9, .35, "f3efe6", bottom=False)
            m.box(5.2+1.5*i, 26.3, z+.06, .7, 1.9, .35, "f3efe6", bottom=False)
            m.box(25.9, 24.6+2*i, z+.06, 1.9, .7, .35, "f3efe6", bottom=False)
    for x, y, h in ((11.5, 15.8, 5.3), (-2.5, 20.5, 4.4), (14.5, 19.5, 4.6), (-.5, 24.5, 5.4), (27.4, 23.5, 5.4),
                    (10.5, 25.5, 5.4), (27.4, 39.5, 5.5), (10.5, 38.6, 5.4), (-3.5, 28.5, 5.3), (-2.5, 36.5, 5.4),
                    (-1, 41, 5.3), (-32.4, 17, 5.6), (-8.5, 46, 4.4), (15.5, 45.5, 4.4)):
        m.tree(x, y, z, h, "palm")
    m.box(-5, 52.4, z, 57, 1.6, .8, turf("5d7d49"), bottom=False)
    for i in range(12):
        m.tree(-21+4*i, 52.4, z+.6, 5.4+(i*5 % 3)*.4, "tree")
    m.light(20.5, 31.8, z+1, 9, "79d4e6")
    m.light(-9, 24.5, z+3, 7, "ffcf96")


def entrance(m):
    # Slate plinth and tall ground storey.
    m.box(0, 0, -.3, 66.5, 21.1, 1.5, "555d66", top="6c747c", bottom=False)
    faces = m.walls(TOWER)
    for i, face in enumerate(faces):
        if i == 2:
            continue
        n = 14 if i == 0 else 4
        for j in range(n):
            u = face.length*(j+.5)/n
            if i == 0 and abs(u-face.length/2) < 11:
                continue
            if i == 1 and u < 8:
                continue
            face.panel(u, 1.6, 2.9, 4.4, ROOM[0] if (i*3+j*5) % 11 == 0 else PANE, .09 if i == 0 else .58)
            if m.detail:
                face.panel(u, 1.6, .1, 4.4, WHITE, .13 if i == 0 else .62)
                face.panel(u, 3.7, 2.9, .1, WHITE, .13 if i == 0 else .62)
    front = faces[0]
    front.panel(32.95, 1.25, 18.6, 7, curtain("5d8d98"), .09)
    if m.detail:
        for j in range(9):
            front.panel(32.95-9.2+2.3*j, 1.25, .12, 7, WHITE, .14)
        for z in (3.5, 5.8):
            front.panel(32.95, z, 18.6, .12, WHITE, .14)
    # Bowed glass canopy over the drop-off.
    rib = [(-9, 8.6), (-7, 9.35), (-4.9, 10.05), (-2.6, 10.65), (0, 10.88), (2.6, 10.65), (4.9, 10.05), (7, 9.35), (9, 8.6)]
    y0, y1 = -11.6, -17.7
    sheet = clear_glass("a9d3d6")
    for (a, p), (b, q) in zip(rib, rib[1:]):
        m.quad((a, y1, p), (b, y1, q), (b, y0, q), (a, y0, p), sheet)
        if m.detail:
            for y in (y0, (y0+y1)/2, y1):
                m.beam((a, y, p), (b, y, q), .13, WHITE, 4)
    for x, z in rib if m.detail else rib[::8]:
        m.beam((x, y0, z), (x, y1, z), .1, WHITE, 4)
    for s in (-1, 1):
        m.box(s*9.9, (y0+y1)/2, 8.35, 1.9, 6.1, .25, WHITE)
        m.column(s*9.4, -17, 0, .35, 8.4, SLAB, 10 if m.detail else 5, cap=False)
        m.light(s*4.5, -14.5, 6.5, 8, "ffd09a")
    # Glazed fitness room beside the bay walk.
    m.box(37.35, -7, 0, 7.4, 7.6, 7.2, glass("587b84"), top=False, bottom=False)
    m.prism([(33.4, -11.3), (41.6, -11.3), (41.6, -2.5), (33.4, -2.5)], 7.2, 7.5, WHITE, cap=SLAB)
    if m.detail:
        for j in range(5):
            m.box(34.4+1.6*j, -10.84, 0, .16, .12, 7.2, WHITE, top=False, bottom=False)
            m.box(41.1, -10.3+1.65*j, 0, .12, .16, 7.2, WHITE, top=False, bottom=False)


def garden(m):
    for x, y, w, d in ((-25, -13.8, 18, 4.6), (24, -14.4, 16.4, 5.2), (-38.2, 1, 5, 17), (36, 24, 7, 36), (39.4, .8, 5, 5)):
        m.box(x, y, 0, w, d, .12, turf("6d8f55"), bottom=False)
    for x, y, h in ((16.5, -16.3, 15.5), (22.5, -16.5, 16), (30, -15.4, 12), (-16.5, -14.4, 12.5), (-24, -14.5, 12),
                    (-31.5, -14.5, 14.5), (-37.8, -4.5, 13.4), (-38.3, 5, 11), (38.6, .8, 13), (-28, -14, 9)):
        m.tree(x, y, .1, h, "palm")
    for y in (17, 24.5, 32, 39):
        m.tree(35.4, y, .1, 11.5, "tree")
    # The corner fountain keeps a plain, unlettered panel.
    m.box(-37.2, -14, 0, 7, .5, 1.5, "4a525b", angle=-.75, bottom=False)
    m.box(-36.8, -13.4, 0, 4, .5, 2.5, "3e464f", angle=-.75, bottom=False)


def build(m):
    tower(m)
    crown(m)
    garage(m)
    entrance(m)
    garden(m)
