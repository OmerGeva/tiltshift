"""Fitzpatrick Grand Central, 141 East 44th Street. Local south faces 44th."""
from math import cos, pi, sin, tau
from art import brick, glass, metal, warm, window

PLACE = dict(name="Fitzpatrick Grand Central", at=[-73.9744591, 40.7527070],
             angle=-29.1, group="building", view=[0, -6, 15, 19.43, 30, 12],
             detail=62, replace=[[-.6, 0, 10, 10]])

BRICK = brick("b9a184")
STONE = "c6b79d"
SHADE = "a4957d"
ROOF = "77736c"
CREAM = "cfc7b7"
DECK = "918c82"
SHOP = "2b3645"
SASH = metal("3e3934")
PANE = glass("4d5c66")
LIT = (warm("746c60"), window("69747a"))
RED = "9c2433"
BRASS = metal("c39a4e")

GROUND, FLOOR, FLOORS, TOP = 4.3, 3.0, 8, 28.4
SOUTH = -12.65
# The broad middle of each wing stands slightly forward of its edges.
WEST = [(-14.95, -12.47), (-13.1, -12.47), (-13.1, SOUTH), (-4.4, SOUTH),
        (-4.4, -12.47), (-2.7, -12.47)]
EAST = [(2.2, -12.47), (3.9, -12.47), (3.9, SOUTH), (13.1, SOUTH),
        (13.1, -12.47), (14.95, -12.47)]
PLAN = WEST + [(-2.7, -6.85), (2.2, -6.85)] + EAST + [
    (14.95, -3.95), (9.9, -3.95), (9.9, 3.75), (14.95, 3.75), (14.95, 12.65),
    (2.2, 12.65), (2.2, 6.9), (-3.2, 6.9), (-3.2, 12.65), (-14.95, 12.65)]


def occupied(face, floor, bay):
    n = face*53 + floor*37 + bay*61 + floor*bay*17 + face*floor*5
    n = (n ^ (n >> 3)) % 23
    return LIT[n & 1] if n < 4 else PANE


def opening(m, wall, s, z, w, h, paint, sashes=1):
    if m.detail:
        wall.panel(s, z-.12, w+.24, h+.24, SASH, .03)
        wall.panel(s, z-.2, w+.4, .13, SHADE, .09)
    wall.panel(s, z, w, h, paint, .07)
    if m.detail:
        wall.panel(s, z+h*.5-.04, w, .08, SASH, .1)
        for i in range(1, sashes):
            wall.panel(s-w/2+w*i/sashes, z, .14, h, SASH, .12)


def oval(m, wall, s, z, paint):
    n = 14 if m.detail else 8
    for rx, rz, tint, out in ((.78, 1.04, STONE, .03), (.62, .88, SASH, .05), (.5, .74, paint, .08)):
        if out < .08 and not m.detail:
            continue
        ring = [wall.pt(s+rx*cos(tau*i/n), z+rz*sin(tau*i/n), out) for i in range(n)]
        for i in range(1, n-1):
            m.tri(ring[0], ring[i], ring[i+1], tint)
    if m.detail:
        wall.panel(s, z-.66, .07, 1.32, SASH, .1)
        wall.panel(s, z-.035, .86, .07, SASH, .1)


def front(m, face, bays):
    """Small edge room, triple window, bathroom, triple window."""
    edge, first, middle, second = bays
    core = m.wall((-20, SOUTH), (20, SOUTH))
    side = m.wall((-20, -12.47), (20, -12.47))
    for floor in range(FLOORS):
        z = GROUND + floor*FLOOR + .82
        wide = 2.75 if floor == 0 else 2.15
        for j, x in enumerate((first, second)):
            opening(m, core, x+20, z, wide, 1.72, occupied(face, floor, j), 3)
        paint = occupied(face, floor, 2)
        if floor == FLOORS-1:
            oval(m, core, middle+20, z+.95, paint)
        else:
            opening(m, core, middle+20, z+.12, .66, 1.5, paint)
        opening(m, side, edge+20, z+.12, .7, 1.5, occupied(face, floor, 3))


def rows(m, wall, face, places, width, sashes, start=0):
    for floor in range(start, FLOORS):
        z = GROUND + floor*FLOOR + .86
        for bay, s in enumerate(places):
            opening(m, wall, s, z, width, 1.65, occupied(face, floor, bay), sashes)


def band(m, z, height, depth, tint):
    """Masonry course across both wings, returning into the street court."""
    y = SOUTH-depth
    m.prism([(-14.95, y), (-2.7+depth, y), (-2.7+depth, -6.85),
             (-2.7, -6.85), (-2.7, -12.47), (-14.95, -12.47)],
            z, z+height, tint, bottom=True)
    m.prism([(14.95, y), (14.95, -12.47), (2.2, -12.47), (2.2, -6.85),
             (2.2-depth, -6.85), (2.2-depth, y)], z, z+height, tint, bottom=True)


def ornament(m):
    for x in (-13.1, -4.4, 3.9, 13.1):
        for z in (7.18, 13.2):
            m.box(x, -12.93, z-.15, .62, .3, 1.02, STONE)
            m.column(x, -13.03, z+.05, .2, .62, SHADE, 8)
    for a, b in ((-14.7, -2.6), (2.1, 14.7)):
        n = round((b-a)/.6)
        for i in range(n):
            x = a+(b-a)*(i+.5)/n
            m.box(x, -13.05, 28.47, .27, .36, .24, SHADE, top=False)
            if i % 2:
                m.box(x, -12.97, 7.36, .62, .1, .24, SHADE)


def shops(m):
    for face, (a, b) in enumerate(((-14.9, -3.1), (2.6, 14.9))):
        mid, length = (a+b)/2, b-a
        m.box(mid, -12.8, 0, length, .5, 3.95, SHOP, bottom=False)
        m.box(mid, -12.88, 3.95, length+.1, .72, .2, SHOP)
        wall = m.wall((a, -13.05), (b, -13.05))
        step = length/5
        for i in range(5):
            s = (i+.5)*step
            door = i == (1 if face else 3)
            lit = i in ((2, 3) if face else (1, 4))
            low = .12 if door else .72
            wall.panel(s, low, step-(1.1 if door else .5), 2.85-low,
                       warm("a48658") if lit else PANE, .05)
            if m.detail:
                wall.box(s-step/2+.13, 0, .26, .16, 3.1, "3b485a", .08)
                wall.panel(s, 2.35, step-.5, .07, SHOP, .08)
                if door:
                    wall.panel(s, .12, .08, 2.23, SHOP, .08)
        if m.detail:
            wall.panel(length/2, 3.18, length-.5, .55, "151a21", .05)


def entrance(m):
    m.box(-.25, -9.45, 0, 4.9, 5.2, 3.85, "26262a", top=ROOF, bottom=False)
    wall = m.wall((-2.7, -12.05), (2.2, -12.05))
    wall.panel(2.45, .1, 3.7, 3.0, warm("b99860"), .05)
    if m.detail:
        for s in (.62, 1.55, 2.45, 3.35, 4.28):
            wall.panel(s, .1, .09, 3.0, SASH, .09)
        wall.panel(2.45, 2.35, 3.7, .1, SASH, .09)
        m.box(-.25, -9.2, 3.86, 2.8, 2.8, .22, glass("718890"))

    # Segmental red awning carried over the pavement on brass posts.
    n = 10 if m.detail else 5
    near, far = -16.15, -12.05
    arc = [(-.25-1.75*cos(pi*i/n), 3.05+.85*sin(pi*i/n)) for i in range(n+1)]
    for (x, z), (u, v) in zip(arc, arc[1:]):
        m.quad((x, near, z), (u, near, v), (u, far, v), (x, far, z), RED)
        m.quad((x, far, z-.03), (u, far, v-.03), (u, near, v-.03),
               (x, near, z-.03), "b9a58a")
        m.quad((x, near, max(2.75, z-.38)), (u, near, max(2.75, v-.38)),
               (u, near, v), (x, near, z), RED)
    for x in (-2.0, 1.5):
        m.box(x, (near+far)/2, 2.7, .08, far-near, .38, RED)
        m.column(x, near+.12, 0, .055, 2.7, BRASS, 6, cap=False)
    m.light(-.25, -14, 2.65, 4, "ffc67c")


def flag(m, x):
    a, b = (x, -12.7, 8.6), (x+.1, -15.1, 11.0)
    m.beam(a, b, .045, BRASS, 5)
    for i, tint in enumerate(("3d8a5b", "ece8dc", "d9813f")):
        def at(t):
            return x+.05+.12*sin(t*5), -13.3-1.65*t, 9.2+1.65*t
        p, q = at(i/3), at((i+1)/3)
        lower = [(u+.1, v, z-1.55) for u, v, z in (p, q)]
        m.quad(p, lower[0], lower[1], q, tint)
        m.quad(q, lower[1], lower[0], p, tint)


def roof(m):
    m.cap(PLAN, TOP, ROOF)
    # Low coping around the exposed edges and light courts.
    for i, wall in enumerate(m.walls(PLAN)):
        street = wall.a[1] < -12 and wall.b[1] < -12
        if not street:
            wall.box(wall.length/2, TOP, wall.length, .28, .72, BRICK, -.14, STONE)
    main = [(-6.8, -5), (8.8, -5), (8.8, 8.5), (3.6, 8.5), (3.6, 5.8), (-6.8, 5.8)]
    m.prism(main, TOP, 32.5, CREAM, DECK)
    m.prism([(4.2, -8.2), (9.6, -8.2), (9.6, -6.2), (8.8, -6.2), (8.8, -5),
             (4.2, -5)], TOP, 32.1, CREAM, DECK)
    m.box(-7.2, -3.25, TOP, .8, 1.7, 5.1, BRICK, top="4d4a47")
    # Bulkheads are centred between surveyed walls: west range, then southwest wing.
    m.box(-10.9, 0, TOP, 3.2, 4.0, 3.0, BRICK, top="96928a")
    m.box(-8.8, -8.8, TOP, 2.8, 2.0, 2.5, CREAM, top="96928a")
    south = m.wall((-6.8, -5), (8.8, -5))
    for bay, s in enumerate((1.6, 4.5, 7.4, 9.7)):
        opening(m, south, s, TOP+.35, 1.8, 2.25, occupied(9, 1, bay), 2)
    # Water tank inset from the west wall, on the penthouse north line.
    n = 14 if m.detail else 8
    m.column(-12.4, 5.8, 31.8, 1.8, 3.5, "846b50", n, cap=False)
    m.column(-12.4, 5.8, 35.3, 1.98, 1.05, "a08e78", n, upper=0)
    m.box(-12.4, 5.8, 31.5, 3.5, 3.5, .3, SASH)
    for x in (-13.7, -11.1):
        for y in (4.5, 7.1):
            m.box(x, y, TOP, .2, .2, 3.1, SASH, top=False)
    if m.detail:
        for wall in m.walls(main):
            wall.box(wall.length/2, 32.5, wall.length, .24, .32, STONE, -.12)
        for z in (32.3, 33.1, 34.0, 34.8):
            m.column(-12.4, 5.8, z, 1.84, .07, SASH, n, cap=False)
        m.box(-12.4, -8.8, TOP+.03, 4.0, 6.0, .1, "a39179")
        for x in (-.6, 2.6):
            m.box(x, .4, 32.5, 2.4, 2.4, 1.1, "aaa9a3")
            m.column(x, .4, 33.61, .85, .08, SASH, 10)
        for x, y in ((6, 11), (11.7, 6.6), (11.8, -8.6), (-6, 9.3)):
            m.box(x, y, TOP, 1.2, 1.0, .85, "9d9b94")


def build(m):
    m.prism(PLAN, 0, TOP, BRICK, cap=False)
    front(m, 0, (-14.02, -11.45, -8.75, -6.05))
    front(m, 1, (14.02, 5.55, 8.5, 11.45))

    # Street court, rear rooms and the narrow court to the east.
    rows(m, m.wall((-2.7, -6.85), (2.2, -6.85)), 2, (1.25, 3.65), 1.65, 2)
    rows(m, m.wall((-2.7, -12.47), (-2.7, -6.85)), 3, (1.8, 4.1), .8, 1)
    rows(m, m.wall((2.2, -6.85), (2.2, -12.47)), 4, (1.5, 3.8), .8, 1)
    rows(m, m.wall((14.95, 12.65), (2.2, 12.65)), 5, (2.2, 6.4, 10.5), 1.6, 2)
    rows(m, m.wall((-3.2, 12.65), (-14.95, 12.65)), 6, (2, 5.9, 9.8), 1.6, 2)
    rows(m, m.wall((2.2, 6.9), (-3.2, 6.9)), 7, (1.4, 4), 1.4, 2)
    rows(m, m.wall((9.9, -3.95), (9.9, 3.75)), 8, (1.6, 3.85, 6.1), 1.2, 1)

    # Belts divide two, two, four and one upper storeys under the cornice.
    band(m, 7.12, .16, .3, STONE)
    band(m, 7.28, .4, .18, STONE)
    band(m, 7.68, .14, .34, STONE)
    band(m, 13.18, .42, .24, STONE)
    band(m, 25.18, .3, .18, STONE)
    band(m, 28.0, .45, .2, STONE)
    band(m, 28.72, .3, .62, STONE)
    band(m, 28.45, .27, .26, STONE)
    band(m, 29.02, .4, .25, STONE)
    m.box(-.25, -6.98, 28.35, 4.4, .26, .85, STONE)

    shops(m)
    entrance(m)
    roof(m)
    # Warm uplights on the brick above the shopfronts, seen in dusk photos.
    for x in (-13.1, -4, 3.5, 13.1):
        m.light(x, -13.25, 4.8, 2.6, "ffb35c")
    if m.detail:
        ornament(m)
        flag(m, -4.4)
