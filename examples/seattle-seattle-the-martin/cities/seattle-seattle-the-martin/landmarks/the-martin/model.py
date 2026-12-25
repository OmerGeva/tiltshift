"""The Martin, 5th Avenue and Lenora Street, Seattle.

Local frame: -Y faces 5th Avenue, -X faces Lenora Street, +Y the alley.
"""
from zlib import crc32

from art import clear_glass, glass, metal, pavers, warm

PLACE = dict(name="The Martin", at=[-122.34101187, 47.61445574], angle=138.6,
             group="attraction", view=[0, 0, 41, 18.15, 48, -92], detail=60,
             replace=[[-17.5, -16.5, 18.9, 15.7]],
             lot=dict(ground=[-19, -18, 19.1, 15.8], surface="plaza"))

PANEL = metal("bfc6c8")
PALE = metal("d6dad8")
TRIM = metal("8f999e")
DARK = metal("4a4b4a")
SCREEN = metal("655e56")
MESH = metal("81786d")
CONCRETE = "c6bfb1"
VOID = "3b3d3f"
RED = metal("c9283a")
BALCONY = metal("a94a4c")
SHOP = glass("50727a")
PANES = [glass("3f6478"), glass("4d7886"), glass("648d94")]
ROOM = [warm("8f8b7c"), warm("989180"), warm("858679")]
DECK = pavers("cbc8c0")
WOOD = "a8815d"
HEDGE = "64804f"

BASE = 17.35          # top of the parking podium, first apartment slab
RISE = 2.93           # spacing of the balcony returns in the survey
FLOORS = 19
ROOF = BASE + RISE*FLOORS
LOW = ROOF - RISE     # terrace on the northwest wing

BODY = [(-17.5, -16.5), (-4, -16.5), (-4, -14.6), (-1, -14.6), (-1, -16.5),
        (11.3, -16.5), (11.3, -12.6), (17.6, -12.6), (17.6, 5.1), (11.3, 5.1),
        (11.3, 16.5), (-16.2, 16.5), (-16.2, 11.4), (-17.5, 11.4),
        (-17.5, 3.8), (-15.8, 3.8), (-15.8, .4), (-17.5, .4)]


def even(length, n, width, panes=2):
    return [(length*(i+.5)/n, width, panes) for i in range(n)]


# start, end, bays as (centre, width, panes), first floor, last floor
FACADES = [
    ((-17.5, -16.5), (-4, -16.5), [(2, 3.75, 3), (6.35, 3.1, 3), (11.2, 4, 3)], 0, 19),
    ((-4, -14.6), (-1, -14.6), [(1.5, 2.4, 2)], 0, 19),
    ((-1, -16.5), (11.3, -16.5), [(2.2, 3.6, 3), (6.6, 3.3, 3), (9.95, 1.7, 1)], 0, 19),
    ((11.3, -12.6), (17.6, -12.6), even(6.3, 2, 2.5), 0, 19),
    ((17.6, -12.6), (17.6, 5.1), even(17.7, 5, 2.85, 3), 0, 19),
    ((17.6, 5.1), (17.6, 12.6), even(7.5, 2, 2.3), 0, 18),
    ((17.6, 12.6), (11.3, 12.6), even(6.3, 2, 2.2), 0, 18),
    ((17.6, 5.1), (11.3, 5.1), even(6.3, 2, 2.4), 18, 19),
    ((11.3, 5.1), (11.3, 12.6), even(7.5, 2, 2.4), 18, 19),
    ((11.3, 12.6), (11.3, 16.5), [(1.95, 2.3, 2)], 0, 19),
    ((11.3, 16.5), (-16.2, 16.5), even(27.5, 8, 2.75, 3), 0, 19),
    ((-16.2, 16.5), (-16.2, 11.4), even(5.1, 2, 2), 0, 19),
    ((-17.5, 11.4), (-17.5, 3.8), [(2.45, 2.2, 2), (5.8, 2.4, 2)], 0, 19),
    ((-15.8, 3.8), (-15.8, .4), [(1.7, 2.7, 2)], 0, 19),
    ((-17.5, .4), (-17.5, -16.5), even(16.9, 5, 2.7, 3), 0, 19),
]


def occupied(wall, bay, floor):
    """The same scattered rooms at both levels of detail."""
    n = crc32(f"martin/{wall}/{bay}/{floor}".encode())
    return n % 100 < 17, n >> 9


def tower(m):
    m.prism(BODY, BASE, ROOF, PANEL, cap=DECK, bottom=True)
    m.prism([(11.3, 5.1), (17.6, 5.1), (17.6, 12.6), (11.3, 12.6)], BASE, LOW, PANEL, cap=DECK)
    for w, (a, b, bays, first, last) in enumerate(FACADES):
        face = m.wall(a, b)
        for k, (s, width, panes) in enumerate(bays):
            pane = width/panes
            if not m.detail:
                face.panel(s, BASE+first*RISE+.4, width, (last-first)*RISE-.6, PANES[(w+k) % 2], .05)
            for f in range(first, last):
                z = BASE+f*RISE
                on, seed = occupied(w, k, f)
                which = seed % panes
                for i in range(panes):
                    t = s-width/2+pane*(i+.5)
                    lamp = on and i == which
                    if m.detail:
                        tint = ROOM[seed % 3] if lamp else PANES[(seed+i*(seed % 2)) % 3]
                        face.panel(t, z+.42, pane-.11, .68, PANES[2] if not lamp else tint, .06)
                        face.panel(t, z+1.2, pane-.11, 1.5, tint, .06)
                    elif lamp:
                        face.panel(t, z+1.2, pane-.11, 1.5, ROOM[seed % 3], .14)
        if not m.detail:
            for f in range(first+1, last):
                face.panel(face.length/2, BASE+f*RISE-.23, face.length-.02, .62, PANEL, .1)
        elif face.length > 6:
            for f in range(first, last):
                face.panel(face.length/2, BASE+f*RISE-.09, face.length-.04, .18, TRIM, .09)


def balconies(m):
    for f in range(FLOORS):
        z = BASE+f*RISE
        for x, y, w, d in ((-2.5, -15.6, 2.96, 1.94), (-16.7, 2.1, 1.74, 3.36), (-17, 14.35, 1.56, 5.5)):
            m.box(x, y, z-.12, w, d, .22, BALCONY, bottom=m.detail)
        if m.detail:
            pane = clear_glass("9cc0c6")
            m.wall((-4, -16.52), (-1, -16.52)).panel(1.5, z+.15, 2.9, .95, pane, 0)
            m.wall((-17.53, 3.8), (-17.53, .4)).panel(1.7, z+.15, 3.3, .95, pane, 0)
            m.wall((-17.74, 17.05), (-17.74, 11.6)).panel(2.72, z+.15, 5.4, .95, pane, 0)
            for a, b in (((-4, -16.53), (-1, -16.53)), ((-17.54, 3.8), (-17.54, .4)),
                         ((-17.75, 17.05), (-17.75, 11.6)), ((-16.3, 17.08), (-17.75, 17.08))):
                m.wire((*a, z+1.13), (*b, z+1.13), .04, RED)


def fins(m):
    # Red blades run from the pavement to well above the roof.
    m.box(10.95, -13.35, -.4, .84, 7.4, 77.1, RED, bottom=False)
    m.box(-15.25, 11.1, -.4, 5.5, .9, 77.1, RED, bottom=False)


def podium(m):
    main = [(-17.5, -16.5), (11.3, -16.5), (11.3, 15.7), (-17.5, 15.7)]
    m.prism(main, -.5, 5.1, PALE, cap=False)
    m.prism(main, 5.1, BASE-.55, SCREEN, cap=False)
    m.prism(main, BASE-.55, BASE, PALE, cap=DECK)
    # Concrete garage bay beside the northern fin, with open decks.
    m.prism([(11.3, -16.3), (18.9, -16.3), (18.9, 15.7), (11.3, 15.7)], -.5, 17, CONCRETE, cap=DECK)
    m.box(18.72, -.3, 17, .36, 32, 1.03, CONCRETE, bottom=False)
    m.box(15, -16.12, 17, 7.4, .36, .85, CONCRETE, bottom=False)
    garage = m.wall((11.4, -16.3), (18.9, -16.3))
    for f in range(4):
        garage.panel(3.75, 5.7+f*2.9, 6.2, 1.25, VOID, .05)
    garage.panel(3.75, .1, 5.2, 3.7, VOID, .05)
    # Shop windows, blank canopies and mesh on the two streets.
    for side, (a, b, gap) in enumerate((((-17.5, -16.5), (10.5, -16.5), None),
                                        ((-17.5, 10.6), (-17.5, -16.5), None))):
        face = m.wall(a, b)
        n = 7
        step = face.length/n
        for i in range(n):
            s = step*(i+.5)
            on = (i*3+side) % 5 < 2
            face.panel(s, .35, step-.7, 3.75, warm("8f8d80") if on else SHOP, .05)
            if m.detail:
                for t in (-step/6, step/6):
                    face.panel(s+t, .35, .09, 3.75, DARK, .1)
                face.panel(s, 3.12, step-.7, .1, DARK, .1)
        face.box(face.length/2, 4.35, face.length-1, 1.3, .2, DARK, .66)
        face.panel(face.length/2, 5.25, face.length, .75, TRIM, .06)
        if m.detail:
            rows, columns = 9, 28
            for i in range(columns+1):
                face.panel(.15+(face.length-.3)*i/columns, 6.1, .16, 10.6, MESH, .07)
            for i in range(rows):
                face.panel(face.length/2, 6.3+i*1.2, face.length-.1, .2, MESH, .1)
        for s in (.22, .78):
            m.light(*face.xy(face.length*s, 1.1), 2.6, 5.5, "ffd29b")
    if m.detail:
        rear = m.wall((11.3, 15.7), (-17.5, 15.7))
        for i in range(4):
            rear.panel(14.4, 6.2+i*2.7, 28, .28, MESH, .07)
        rear.panel(6, .1, 5.6, 3.6, VOID, .06)
        rear.panel(16, .1, 2.2, 2.6, VOID, .06)


def parapet(m, ring, z, top, tint, thick=.28):
    """Upright rim around a counterclockwise edge."""
    for a, b in zip(ring, ring[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, z, w.length, thick, top-z, tint, -thick/2+.04)


def roof(m):
    parapet(m, [(-4.9, -16.5), (-17.5, -16.5)][::-1], ROOF, 74.2, PALE)
    parapet(m, [(6.9, -16.5), (10.5, -16.5)], ROOF, 74.2, PALE)
    parapet(m, [(11.4, -12.6), (17.6, -12.6), (17.6, 5.1), (11.3, 5.1)], ROOF, 73.65, PALE)
    parapet(m, [(11.3, 5.1), (11.3, 16.5), (-16.2, 16.5), (-16.2, 11.6)], ROOF, 74.3, PALE)
    parapet(m, [(-17.5, 10.6), (-17.5, -16.5)], ROOF, 74.3, PALE)
    parapet(m, [(17.6, 5.1), (17.6, 12.6), (11.3, 12.6)], LOW, 71.25, PALE)
    # Penthouse flush with 5th Avenue, elevator core and lower service rooms.
    m.box(.95, -12.78, ROOF, 12.1, 7.56, 77.15-ROOF, TRIM, top="d5d5cf", bottom=False)
    m.box(2.32, -.15, ROOF, 9.05, 7.9, 83.9-ROOF, PALE, top="cfd0cc", bottom=False)
    m.box(-3.75, -.15, ROOF, 3.05, 7.6, 77.5-ROOF, TRIM, top="c6c8c5", bottom=False)
    m.box(-.3, -6.55, ROOF, 1.7, 4.9, 76.4-ROOF, TRIM, bottom=False)
    m.box(9.3, -.7, ROOF, 2.6, 5.3, 76.5-ROOF, TRIM, top="b6bab9", bottom=False)
    # An open screen around a roof unit.
    ring = [(10.75, -1.3), (13.5, -1.3), (13.5, 1.7), (10.75, 1.7)]
    parapet(m, ring+ring[:1], ROOF, 79.7, TRIM, .18)
    m.box(12.12, .2, ROOF, 1.9, 2.1, 3.3, DARK, bottom=False)
    # Glazed lounge below a thin roof, beside the deck.
    m.box(-8.15, -10.15, 77.35, 3, 5.7, .25, PALE)
    m.box(-7.75, -10.15, ROOF, 1.9, 4.9, 77.35-ROOF, glass("8caeb0"), top=False, bottom=False)
    m.light(-9.3, -10.1, 75.8, 4, "ffcb8c")
    if m.detail:
        for y in (-12.8, -7.5):
            m.beam((-9.45, y, ROOF), (-9.45, y, 77.35), .07, TRIM)
        for f in range(6):
            m.wall((-5.1, -16.56), (7, -16.56)).panel(6.05, 73.35+f*.62, 12, .09, DARK, .03)
        core = [(-2.205, -4.1), (6.845, -4.1), (6.845, 3.8), (-2.205, 3.8)]
        for face in m.walls(core):
            for i in range(1, 5):
                face.panel(face.length*i/5, 77.6, .07, 6.1, TRIM, .04)
    # The garden follows Lenora Street and the alley in an L.
    z = ROOF
    m.box(-14.1, -7, z, 5.4, 17.6, .12, WOOD, bottom=False)
    m.box(-11.12, -7, z, .16, 18, 2.2, TRIM, bottom=False)
    m.box(-16.55, -7, z, .9, 17.4, .85, HEDGE, bottom=False)
    m.box(-14.4, 6.3, z, 4, 1.6, 1.1, HEDGE, bottom=False)
    m.box(-7.3, 8.5, z, 4.2, 3.8, .55, HEDGE, bottom=False)
    m.box(-6.3, 14.4, z, 9, 2.1, .7, HEDGE, bottom=False)
    m.box(3.1, 10.2, z, 4, 8.6, .55, HEDGE, bottom=False)
    for x, y, h in ((-7.6, 8.8, 2.8), (-6.3, 14.3, 2.6), (-14.6, 6.3, 2.7), (3.2, 13.3, 3),
                    (2.6, 7.3, 2.8), (4, 10.2, 2.6), (7.7, 8.6, 2.3)):
        m.tree(x, y, z+.3, h)
    if m.detail:
        for y in (-13, -9.5, -4.5, -1):
            m.box(-13.6, y, z+.12, 1.8, .8, .5, "cc4650", bottom=False)
            m.box(-13.6, y+1.3, z+.12, .8, .8, .4, "8d9a55", bottom=False)
        for x, y in ((8.8, 12.6), (8.9, -9), (14.5, -6), (14.5, -9.5)):
            m.box(x, y, z, 1.4, 1.2, 1, TRIM, bottom=False)


def build(m):
    podium(m)
    tower(m)
    balconies(m)
    fins(m)
    roof(m)
