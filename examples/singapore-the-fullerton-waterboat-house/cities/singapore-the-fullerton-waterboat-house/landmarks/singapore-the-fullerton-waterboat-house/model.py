"""The Fullerton Waterboat House. The street is on the negative Y side, the river on positive Y.

Original geometry. All sizes are estimates made by eye from public photographs.
"""
from math import cos, pi, sin

from art import ashlar, glass, leaf, metal, pavers, warm

# Building envelope at ground level: the plaster house, then its glass annexe.
HOUSE = [[-12, 1.5], [-12, -6.6], [-9, -6.6], [-5.5, -7.3], [1.5, -7], [6.9, -6.4],
         [8.2, -7.7], [9.4, -8], [12, -7], [12, 1.5]]
ANNEXE = [[-11, 1.5], [6.5, 1.5], [6, 4.4], [2.5, 7.2], [-2, 8.3], [-6.5, 7.2], [-10.2, 4.6]]

PLACE = dict(
    name="The Fullerton Waterboat House",
    at=[103.8535, 1.28711111],
    angle=-65,
    group="attraction",
    view=[0, -1, 5.5, 20.75, 62, 36],
    detail=30,
    replace=[HOUSE, ANNEXE],
    lot=dict(ground=[[-14.4, 9.4], [-14.4, -8.4], [-3, -9.4], [11, -9.4], [13, -8.4], [13, 9.4]],
             surface="plaza"),
)

PLASTER = ashlar("c9c5b8")
SMOOTH = "d3cfc3"
LEDGE = "dedacd"
SOFFIT = "b4b0a4"
FRAME = "f0ece0"
PANE = glass("3b4a55")
DARK = "4a4c4c"
RAIL = metal("eceae2")
MULLION = metal("8b979d")
SKIN = glass("587886")
SHOP = glass("38505c")
DECK = "9d7a58"

RIVER = 1.5
PARAPET = 8.1
TOWER = 10.5
LOOKOUT = 11.15


def arc(x, y, r, start, stop, n):
    """Points around a centre, angles in degrees counterclockwise."""
    return [(x + r * cos((start + (stop - start) * i / n) * pi / 180),
             y + r * sin((start + (stop - start) * i / n) * pi / 180)) for i in range(n + 1)]


def curve(points, n):
    """A smooth line through sparse design points."""
    p = [points[0]] + points + [points[-1]]
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(n):
            t = i / n
            out.append(tuple(.5 * (2 * v + (w - u) * t + (2 * u - 5 * v + 4 * w - q) * t * t +
                                   (3 * v - u - 3 * w + q) * t ** 3)
                             for u, v, w, q in zip(a, b, c, d)))
    return out + [points[-1]]


def slab(m, ring, z, h, tint=LEDGE):
    m.prism(ring, z, z + h, tint)
    m.cap(ring[::-1], z, SOFFIT)


def railing(m, path, z, h=1.0):
    """Horizontal ship rails. The far view keeps the top and one middle line."""
    for t in (.28, .52, .76, 1) if m.detail else (.55, 1):
        for a, b in zip(path, path[1:]):
            m.wire((*a, z + h * t), (*b, z + h * t), .035 if t == 1 else .024, RAIL)
    for p in path[::1 if m.detail else 3]:
        m.wire((*p, z), (*p, z + h), .035, RAIL)


def casement(m, wall, s, z, w, h, parts, lit=()):
    """Cream frame, dark panes, and the occasional occupied room."""
    wall.panel(s, z, w, h, FRAME, .05)
    each = (w - .1) / parts
    if not m.detail and not lit:
        wall.panel(s, z + .1, w - .2, h - .2, PANE, .09)
        return
    for i in range(parts):
        wall.panel(s - w / 2 + .05 + each * (i + .5), z + .1, each - .1, h - .2,
                   warm("8d8777") if i in lit else PANE, .09)


def tower(m):
    n = 12 if m.detail else 7
    prow = arc(9.4, -5.4, 2.6, 180, 270, n)
    # The street prow turns into a flat, almost blank end wall.
    corner = arc(11.4, -7.4, .6, 270, 360, 3)
    ring = [(6.8, -4)] + prow + corner + [(12, RIVER), (3, RIVER), (3, -4)]
    m.prism(ring, 0, TOWER, PLASTER, cap=SMOOTH)
    # The upper end wall rises to meet the lookout roof.
    m.box(7.5, -.35, TOWER, 9, 3.7, LOOKOUT - TOWER, PLASTER, top=False, bottom=False)

    lip = [(6.35, -3.8)] + arc(9.4, -5.4, 3.05, 180, 270, n) + arc(11.55, -7.55, .9, 270, 360, 3)
    slab(m, lip + [(12.45, -1.5), (3, -1.5), (3, -3.8)], TOWER, .22)
    end = m.wall((12, -6.8), (12, RIVER))
    for level, z in enumerate((2.35, 5.2, 7.65)):
        shelf = lip[1:] + [(12.45, -2.5), (12, -2.5), (12, -6)] + [(9.4, -5.4), (6.8, -5)]
        slab(m, shelf, z + 1.0, .15)
        for i, (a, b) in enumerate(zip(prow, prow[1:])):
            bay = m.wall(a, b)
            bay.panel(bay.length / 2, z, bay.length, .86, FRAME, .05)
            lit = level == 1 and i in ((7, 8) if m.detail else (4,))
            bay.panel(bay.length / 2, z + .1, bay.length - .09, .66,
                      warm("8d8777") if lit else PANE, .09)
        casement(m, end, 2.35, z, 3.1, .86, 4, (2,) if level == 2 else ())
        if m.detail:
            end.box(2.35, z - .12, 3.25, .22, .1, LEDGE, .08)
    if m.detail:
        for z in (.75, 4.45, 6.62, 9.0):
            for x, y in ((8.1, -7.75), (12.1, -4.4)):
                m.ellipsoid(x, y, z, .27, .27, .13, DARK, 6, 4)
    # Three collars hold the tall mast against the back of the prow.
    x, y = 6.55, -5.9
    for z in (8.95, 9.4, 9.85):
        m.column(x, y, z, .34, .13, LEDGE, 8)
    m.column(x, y, 8.7, .15, 6.3, SMOOTH, 8)
    m.column(x, y, 15, .21, .12, LEDGE, 8)


def lookout(m):
    """A ship's bridge cantilevered toward the river, under a rounded roof."""
    n = 5 if m.detail else 3
    y = RIVER + 1.2
    front = arc(11, y - 1, 1, 0, 90, n)
    back = arc(4.1, y - 1.2, 1.2, 90, 180, n)
    bay = [(12, .1)] + front + back + [(2.9, .1)]
    m.prism(bay, 8.2, 9.45, PLASTER, cap=False)
    m.cap(bay[::-1], 8.2, SOFFIT)
    m.prism(bay, 9.45, LOOKOUT, PANE, cap=False)
    m.prism(bay, 9.4, 9.52, FRAME, cap=False)
    # Close, regular mullions make the long strip read as a bridge.
    strip = m.wall(front[-1], back[0])
    count = 11
    for i in range(count + 1):
        s = strip.length * i / count
        strip.box(s, 9.45, .09, .09, LOOKOUT - 9.45, FRAME, .03, top=False)
        if i in (2, 3, 7):
            strip.panel(s + strip.length / count / 2, 9.62, .48, 1.32, warm("938b78"), .04)
    for p in front[:-1] + back[1:]:
        m.box(*p, 9.45, .09, .09, LOOKOUT - 9.45, FRAME, top=False, bottom=False)
    roof = ([(12.6, -2.3)] + arc(11.1, y - .9, 1.5, 0, 90, n) +
            arc(3.9, y - 1.1, 1.7, 90, 180, n) + [(2.2, -2.3)])
    slab(m, roof, LOOKOUT, .26)
    # Plant louvres inside a low guard rail.
    top = LOOKOUT + .26
    m.box(9, -.2, top, 3.6, 2, .8, metal("a5a9a7"), top=metal("858b8b"), bottom=False)
    if m.detail:
        for i in range(4):
            m.box(9, -.2, top + .12 + i * .17, 3.68, 2.08, .05, DARK, bottom=False)
    guard = [(6.6, -1.7), (11.6, -1.7), (11.6, 1.4), (6.6, 1.4), (6.6, -1.7)]
    railing(m, guard, top, 1.0)
    if m.detail:
        for i in range(6):
            strip.box(strip.length * (i + .5) / 6, 9.1, .34, .3, .14, DARK, .16)
    for x, y, z in ((8.2, -6.2, TOWER), (9.9, -4.2, TOWER), (6.1, .9, top)):
        height = 15 - z if y < -5 else 14.4 - z
        m.column(x, y, z, .075, height, SMOOTH, 6)
        m.column(x, y, z + height, .22, .12, LEDGE, 8)
    # A plain green pennant, no emblem.
    a, b, c, d = (8.2, -6.2, 14.7), (9.6, -6.0, 14.2), (9.5, -6.0, 13.5), (8.2, -6.2, 13.7)
    m.quad(a, d, c, b, "3f7257")
    m.quad(a, b, c, d, "3f7257")


def wing(m):
    n = 4 if m.detail else 2
    street = curve([(-12, -6.6), (-8, -5.3), (-3, -4.4), (2, -4.1), (6.8, -4.7)], n)
    ring = street + [(6.8, RIVER), (-12, RIVER)]
    m.prism(ring, 0, PARAPET, PLASTER, cap=False)
    m.cap(ring, PARAPET - .9, DECK)
    inner = [(x, y + .22) for x, y in street]
    for a, b, c, d in zip(street, street[1:], inner, inner[1:]):
        m.quad((*a, PARAPET), (*b, PARAPET), (*d, PARAPET), (*c, PARAPET), LEDGE)
        m.quad((*d, PARAPET - .9), (*c, PARAPET - .9), (*c, PARAPET), (*d, PARAPET), SMOOTH)
    m.box(-4.5, RIVER - .12, PARAPET - .9, 15, .22, .9, SMOOTH, top=LEDGE, bottom=False)
    m.box(-11.88, -2.6, PARAPET - .9, .22, 8, .9, SMOOTH, top=LEDGE, bottom=False)

    # Long sun shade over the first floor, both sides.
    shade = [(x, y - .75) for x, y in street if x < 6.8] + [(6.8, -5.4)]
    slab(m, [(-12.5, RIVER)] + [(-12.5, -7.3)] + shade + [(6.8, -3), (-11.9, -3), (-11.9, RIVER)], 6.4, .16)
    slab(m, [(-12, RIVER), (9.6, RIVER), (9.2, RIVER + .85), (-12, RIVER + .85)], 6.4, .16)

    # First floor rooms behind the balcony.
    for i, (a, b) in enumerate(((-11, -9), (-8.2, -6.2), (-5.4, -3.4), (-2.6, -.6), (.2, 2.2), (3, 5))):
        def at(x):
            for p, q in zip(street, street[1:]):
                if p[0] <= x <= q[0]:
                    return x, p[1] + (q[1] - p[1]) * (x - p[0]) / (q[0] - p[0])
        bay = m.wall(at(a), at(b))
        casement(m, bay, bay.length / 2, 4.25, 1.7, 1.95, 3, (1,) if i in (1, 4) else ())
        if m.detail:
            for j in range(5):
                bay.panel(bay.length / 2 - .7 + j * .35, 7.0, .24, .1, DARK, .1)

    # The river gallery with narrow doors. Two round windows sit by the corner.
    river = m.wall((12, RIVER), (-12, RIVER))
    for i, s in enumerate((5.2, 7.6, 10, 12.4, 14.8, 17.2, 19.6, 22)):
        casement(m, river, s, 4.25, 1.15, 1.95, 2, (0,) if i in (2, 6) else ())
        if m.detail:
            for j in range(4):
                river.panel(s - .5 + j * .33, 7.35, .22, .1, DARK, .05)
    for z in (2.2, 6.9):
        k = 14 if m.detail else 8
        for r, tint, out in ((.56, FRAME, .05), (.42, PANE, .09)):
            centre = river.pt(1.3, z, out)
            for i in range(k):
                p, q = (river.pt(1.3 + r * cos(2 * pi * j / k), z + r * sin(2 * pi * j / k), out)
                        for j in (i, i + 1))
                m.tri(centre, p, q, tint)

    # Far end: a door to the small rounded balcony and two plain windows.
    west = m.wall((-12, RIVER), (-12, -6.6))
    casement(m, west, 1.8, 4.25, 1.5, 1.95, 2)
    casement(m, west, 5.6, 4.25, 1.3, 1.95, 2, (0,))
    casement(m, west, 2.2, 1.2, 1.2, 1.7, 2)
    balcony = arc(-12, -.2, 1.7, 90, 270, 8 if m.detail else 5)
    slab(m, balcony, 3.75, .3)
    railing(m, balcony, 4.05, 1.05)

    # Roof garden behind the parapet.
    floor = PARAPET - .9
    for i in range(7):
        m.box(-10.6 + i * 1.95, RIVER - .75, floor, 1.6, .55, .45, "8a8c86", bottom=False)
        m.ellipsoid(-10.6 + i * 1.95, RIVER - .75, floor + .8, .75, .36, .55,
                    leaf("5d7f43" if i % 2 else "6d8c4d"), 7 if m.detail else 5, 4 if m.detail else 3)
    for x, y in ((-9, -2.6), (-5, -1.8), (-1, -1.6)):
        if m.detail:
            m.beam((x, y, floor), (x, y, floor + 2.3), .04, SMOOTH, 5)
        m.column(x, y, floor + 1.95, 1.25, .6, "e6d8ae", 8, .05)
        m.cap(arc(x, y, 1.25, 360, 45, 7), floor + 1.95, SOFFIT)


def entrance(m):
    """A bowed ground floor, below a balcony that sweeps around to the prow."""
    n = 5 if m.detail else 3
    bow = curve([(-9, -5.4), (-8.3, -6.4), (-5.5, -7.2), (-2, -7.3), (1.5, -6.9), (3.2, -6), (3.6, -4.2)], n)
    m.prism(bow + [(-9, -4.2)], 0, 3.75, PLASTER, cap=False)
    outer = curve([(-9.8, -5.6), (-9, -7), (-5.5, -7.85), (-1.5, -7.9), (3, -7.4), (6.6, -8),
                   (9.4, -8.85), (10.8, -8.5), (11.1, -7.9)], n)
    slab(m, outer + [(9.4, -5.4), (6.8, -4), (-3, -4), (-9.8, -5)], 3.75, .3)
    railing(m, outer, 4.05, 1.05)

    # Entrance recess with veined stone reveals, a blank panel, and bowed windows.
    door = m.wall((-3.9, -7.32), (-1.5, -7.32))
    door.box(1.2, 0, 2.5, .3, 2.85, "b9b19c", 0)
    door.panel(1.2, .12, 1.9, 2.55, DARK, .17)
    door.panel(1.45, .12, 1.0, 2.25, warm("b78f4e"), .2)
    if m.detail:
        for s in (.13, 2.27):
            door.box(s, 0, .3, .45, 2.85, "d5cbb2", .05)
            door.box(s, 0, .34, .5, .4, "6c7276", .05)
        door.box(1.2, 0, 2.0, .5, .1, LEDGE, .35)
        door.panel(3.0, 1.3, .5, 1.1, "566f62", .1)
    for a, b, lit in (((-8.1, -6.5), (-5.6, -7.18), (2,)), ((-.6, -7.2), (1.6, -6.87), ())):
        bay = m.wall(a, b)
        casement(m, bay, bay.length / 2, 1.2, 2.15, 1.75, 4, lit)
        if m.detail:
            bay.box(bay.length / 2, 1.08, 2.4, .25, .12, LEDGE, .1)
    # Service louvres at the far end of the street front.
    vent = m.wall((-11.7, -6.55), (-9.3, -5.8))
    vent.panel(vent.length / 2, .2, 2.1, 2.7, "dcd9cf", .1)
    if m.detail:
        for i in range(9):
            vent.panel(vent.length / 2, .4 + i * .27, 2.0, .06, "9c9b95", .13)
    m.light(-2.7, -8.0, 3.2, 4.2, "ffd093", False)


def annexe(m):
    """The 2003 glass addition. A drum of tall panes with an open deck above."""
    n = 4 if m.detail else 2
    front = curve([(6.5, 1.5), (6, 4.4), (2.5, 7.2), (-2, 8.3), (-6.5, 7.2), (-10.2, 4.6), (-11, 1.5)], n)
    m.prism(front, 0, .35, "8d8f8c", cap=False)
    m.cap(front, 4.0, DECK)
    for i, (a, b) in enumerate(zip(front, front[1:])):
        bay = m.wall(a, b)
        s, w = bay.length / 2, bay.length
        bay.panel(s, .35, w, 2.75, SHOP, 0)
        bay.panel(s, 3.1, w, 2.2, SKIN, 0)
        # Back of the glass guard, seen from the deck.
        back = m.wall(b, a)
        back.panel(s, 4.0, w, 1.3, SKIN, 0)
        lit = (i in (6, 9, 10, 15, 19)) if m.detail else (i in (3, 5, 7))
        if lit:
            width = w - .22 if m.detail else w * .5
            bay.panel(s, .55, width, 2.3, warm("8f8a78"), .03)
        for z in (3.05, 5.27):
            m.beam((*a, z), (*b, z), .045, MULLION, 4)
        if m.detail:
            m.beam((*a, .3), (*a, 5.3), .045, MULLION, 4)
    # Bridge deck, curved stair guard and the freestanding mast at the upstream end.
    m.box(8.6, 2.9, 3.0, 4.2, 2.8, .2, DECK)
    for x in (6.8, 10.4):
        m.box(x, 4.1, 0, .16, .16, 3.0, MULLION, bottom=False)
    drum = arc(8.6, 4.2, 1.9, -20, 200, 10 if m.detail else 6)
    for a, b in zip(drum, drum[1:]):
        for p, q in ((a, b), (b, a)):
            m.quad((*p, 3.0), (*q, 3.0), (*q, 4.5), (*p, 4.5), metal("aaa594"))
        m.wire((*a, 4.62), (*b, 4.62), .05, RAIL)
    m.cap(drum, 3.0, DECK)
    m.cap(drum[::-1], 2.98, SOFFIT)
    m.column(9.4, 5.2, 0, .17, 14.2, SMOOTH, 8, .12)
    # Steps between the bridge deck and the roof deck.
    for i in range(4):
        m.box(6.9 - i * .32, 2.6, 3.2 + i * .2, .34, 1.5, .2, "8b8d8a")


def grounds(m):
    m.cap([(-14.2, 9.2), (-14.2, -8.2), (-3, -9.2), (11, -9.2), (12.8, -8.2), (12.8, 9.2)],
          .04, pavers("c4b4a2"))
    for x, y in ((12.4, 7.6), (-12.2, 7.4)):
        m.column(x, y, 0, .38, .6, "a9623f", 8, .5)
        m.ellipsoid(x, y, 1.05, .6, .6, .6, leaf("648346"), 7, 4)


def build(m):
    wing(m)
    tower(m)
    lookout(m)
    entrance(m)
    annexe(m)
    grounds(m)
