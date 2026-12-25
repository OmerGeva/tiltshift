"""The Epic, looking along the cross streets of Midtown."""
from math import sin, pi
from art import ashlar, brick, glass, leaf, lit_stone, metal, pavers, warm, window

PLACE = dict(name="The Epic", at=[-73.99014, 40.7487236], angle=-29,
             group="building", view=[-2, 1, 98, 17.42, 55, -38],
             detail=52, replace=[[-1, 1, 8, 8]])

trim = "ddd2c2"
bright = "f0e9dc"
stone = "dccfba"
joint = "b9ac98"
crown = lit_stone("e2d5be")   # washed with warm light after dark
granite = ashlar("b3afab")
buff = brick("d2c1a2")
cream = "e6dcc8"
steel = metal("aab0b5")
frame = metal("7f8791")
slate = metal("596674")
blue = glass("6d8799")
dark = glass("3d4f61")
tones = [glass(c) for c in ("5c7690", "8aa3ae", "61798f", "b3c8c8", "7990a0")]
hedge = leaf("5f8650")

BASE, STEP, TOP = 25.6, 153.9/51, 51   # floor 9 starts at 25.6 m
LEDGE = 3                                # the tower steps out at floor 12


def mix(*values):
    key = 0
    for v in values:
        key = (key*374761393 + v*668265263 + 2246822519) & 0xffffffff
        key = ((key ^ (key >> 13))*1274126177) & 0xffffffff
    return key ^ (key >> 16)


def facade(m, a, b, first, last, bays, seed, heavy=False):
    """Glazed bays between the pale bands that ring every floor."""
    wall = m.wall(a, b)
    dx = wall.length/bays
    for j in range(first, last):
        z = BASE+j*STEP
        strong = heavy and j % 2 == 0
        wall.panel(wall.length/2, z, wall.length+.2, .72 if strong else .5,
                   bright if strong else trim, .13)
        # Rooms are two bays wide. The same ones are occupied at any distance.
        for r in range(0, bays, 2):
            n = min(2, bays-r)
            key = mix(seed, j, r)
            if key % 100 < 10:
                wall.panel((r+n/2)*dx, z+.72, n*dx-.16, 2.1,
                           window("91a7b0") if key % 3 else warm("a5aaa8"), .05)
            elif m.detail:
                for i in range(r, r+n):
                    k = mix(seed, j, i, 7)
                    if k % 9 < 5:
                        wall.panel((i+.5)*dx, z+.72, dx-.12, 2.1, tones[k % 5], .05)
    if m.detail:
        z, h = BASE+first*STEP, (last-first)*STEP
        for i in range(bays+1):
            wall.panel(i*dx, z, .1, h, frame, .09)


def opening(m, wall, s, z, w, h, seed, arched=False, sill=True):
    """A friary window with a pale surround and a shallow segmental head."""
    lights = mix(seed) % 7 == 0
    if m.detail:
        wall.panel(s, z-.28, w+.5, .28, cream, .16)
        if arched:
            top = [(s+w*(i/6-.5), z+h+.5*sin(pi*i/6)) for i in range(7)]
            for (p, u), (q, v) in zip(top, top[1:]):
                m.quad(wall.pt(p, z+h, .06), wall.pt(q, z+h, .06),
                       wall.pt(q, v, .06), wall.pt(p, u, .06), dark)
                m.quad(wall.pt(p, u, .12), wall.pt(q, v, .12),
                       wall.pt(q, v+.3, .12), wall.pt(p, u+.3, .12), cream)
        elif sill:
            wall.panel(s, z+h, w+.4, .25, cream, .12)
    wall.panel(s, z, w, h, window("8a9696") if lights else dark, .06)
    if m.detail:
        for t in (-w/6, w/6):
            wall.panel(s+t, z, .1, h, frame, .1)


def friary(m):
    m.box(-5.85, -19.1, 0, 14.7, 27.8, 20.3, buff, bottom=False, top=pavers("b9ada0"))
    south = m.wall((-13.2, -33), (1.5, -33))
    east = m.wall((1.5, -33), (1.5, -5.2))
    for wall in (south, east):
        for z, h, d in ((4.75, .35, .14), (20.05, 1.05, .2)):
            wall.box(wall.length/2, z, wall.length+.3, .4, h, cream if z < 9 else buff, d-.1)
    dx = south.length/4
    for i in range(4):
        s = (i+.5)*dx
        opening(m, south, s, 5.9, 2.1, 2.3, i, sill=True)
        opening(m, south, s, 9.7, 2.35, 2.3, i+10, True)
        opening(m, south, s, 13.7, 2.35, 2.15, i+20, False, False)
        opening(m, south, s, 16.4, 2.35, 2.1, i+30, True)
        if i < 2:
            south.panel(s, .2, 2.2, 3.3, dark, .06)
    # The wide entrance and its shallow bowed canopy.
    south.panel(3*dx, .2, 5.4, 3.3, warm("8d6a4c"), .06)
    south.box(3*dx, 3.65, 6.2, 1.5, .2, slate, .75)
    if m.detail:
        for i in range(5):
            south.panel(i*dx if 0 < i < 4 else (.22 if i == 0 else south.length-.22),
                        5.1, .1, 14.9, cream, .04)
        for i in range(1, 6):
            south.panel(3*dx-2.7+.9*i, .2, .14, 3.3, "76543c", .1)
    for i in range(6):
        s = 2+(i+.5)*(east.length-3)/6
        opening(m, east, s, 13.7, 2.35, 2.15, i+40, False, False)
        opening(m, east, s, 16.4, 2.35, 2.1, i+50, True)
    # Setback upper floor, planted margins and the long louvred plant unit.
    m.box(-7.4, -17.2, 20.3, 11.6, 21.8, 4.6, stone, bottom=False, top="a9a79a")
    for a, b, n in (((-13.2, -28.1), (-1.6, -28.1), 4), ((-1.6, -28.1), (-1.6, -6.3), 7)):
        w = m.wall(a, b)
        w.row(n, 21.2, 2.3, 1.9, dark, .3, .06)
    m.box(-5.9, -31.1, 20.3, 13.4, 1.9, .95, hedge, bottom=False)
    m.box(.35, -17.8, 20.3, 1.5, 22, .95, hedge, bottom=False)
    m.box(-7.6, -18.2, 24.9, 4.4, 12.5, 2.1, steel, bottom=False)
    if m.detail:
        for i in range(12):
            m.box(-7.6, -23.9+i*1.04, 27, 4, .4, .16, slate, bottom=False)


def lobby(m):
    """A stone portal around the tall apartment entrance, with a garden above."""
    m.box(9.45, -14.9, 0, 15.9, 19.4, 11.6, granite, bottom=False, top=pavers("aaa59c"))
    m.box(3.55, -24.95, 0, 4.1, .7, 12.7, granite, bottom=False)
    m.box(17, -24.95, 0, .8, .7, 12.7, granite, bottom=False)
    m.box(11.1, -24.95, 9.7, 11, .7, 2.5, granite)
    m.box(11.1, -25.6, 9.35, 11.4, 2, .35, steel)
    front = m.wall((5.6, -24.65), (16.6, -24.65))
    for i in range(4):
        for j, (z, h) in enumerate(((.1, 2.7), (3.4, 1.9), (5.4, 1.9), (7.4, 1.9))):
            front.panel((i+.5)*2.75, z, 2.65, h,
                        warm("8a7a58") if j == 2 or j == 0 and i in (1, 3) else dark, .05)
    front.panel(5.5, 2.8, 11, .6, steel, .12)
    pier = m.wall((1.5, -25.3), (5.6, -25.3))
    for i in range(3):
        pier.panel(1.15+i*.95, 6.2, .42, 3.2, dark, .05)
    if m.detail:
        for z in (5.3, 7.3):
            front.panel(5.5, z, 11, .1, steel, .1)
        for x in (3.4, 14.6):
            m.box(x, -26.6, 0, 1.9, 1.5, 1.1, "8d7259", bottom=False)
            m.column(x, -26.6, 1.1, .75, 2.5, leaf("4e7248"), 7, upper=.1)
    m.box(11, -23.7, 11.6, 11, 1.2, 1.5, hedge, bottom=False)
    for y in (-19.6, -15.6, -11.6):
        m.box(9.7, y, 11.6, 10.5, 1.1, .85, hedge, bottom=False)


def wing(m):
    """Hope Lodge: a sheer glass screen carried above an open ground floor."""
    wall = "d3cabb"
    m.box(-1.05, 19.9, 0, 36.9, 10.7, 5.7, granite, bottom=False, top=False)
    m.box(-1.05, 21.75, 5.7, 36.9, 14.4, 12.5, wall, top=pavers("a7a39b"))
    for x, w in ((-18.85, 1.3), (16.9, 1)):
        m.box(x, 27.2, 0, w, 4.1, 20, granite, bottom=False)
    for x in (-19.3, 17.2):
        m.box(x, 19.9, 18.2, .4, 10.6, 1, wall, bottom=False)
    front = m.wall((16.4, 29.05), (-18.2, 29.05))
    n = 14
    dx = front.length/n
    front.panel(front.length/2, 5.7, front.length, 14.3, glass("5f7f9b"), .1)
    # The top of the screen stands clear of the terrace behind it.
    m.quad((-18.2, 28.9, 18.2), (16.4, 28.9, 18.2), (16.4, 28.9, 20),
           (-18.2, 28.9, 20), glass("7f9aac"))
    m.box(-.9, 29, 20, 34.8, .35, .2, steel)
    front.panel(front.length*.81, 5.7, front.length*.38, 1.5, granite, .2)
    for j in range(5):
        z = 5.75+j*2.5
        for i in range(n):
            if j == 0 and i > 7:
                continue
            key = mix(71, j, i)
            if key % 100 < 13:
                front.panel((i+.5)*dx, z+.25, dx-.2, 1.9, window("9cb0b8"), .15)
            elif m.detail and key % 3:
                front.panel((i+.5)*dx, z+.12, dx-.1, 2.3, tones[key % 5], .15)
    if m.detail:
        for i in range(n+1):
            front.panel(i*dx, 5.7, .09, 14.3, frame, .22)
        for j in range(1, 6):
            front.panel(front.length/2, 5.7+j*2.5, front.length, .1, frame, .21)
    for x in (9, -.5, -9.6):
        m.column(x, 28, 0, .5, 5.7, steel, 12 if m.detail else 6, cap=False)
    ground = m.wall((17.4, 25.25), (-19.5, 25.25))
    ground.panel(5, .1, 6.6, 4.2, "4b5158", .05)
    ground.panel(32.3, .2, 5, 4, warm("8d928a"), .05)
    # A flush shop sits between the garage and the lodge entrance.
    m.box(-2.2, 26.9, 0, 9.4, 3.3, 5.7, dark, bottom=False, top=False)
    if m.detail:
        shop = m.wall((2.5, 28.55), (-6.9, 28.55))
        shop.panel(4.7, 3.9, 9.4, 1.7, slate, .06)
        for i in range(5):
            shop.panel(i*2.35, 0, .12, 3.9, steel, .08)
    for x in (-15, -8, 0, 7, 13.5):
        m.box(x, 26.4, 18.2, 3.2, 1.2, 1.1, hedge, bottom=False)


def tower(m):
    # Main planes from the survey. The 32nd and 31st Street faces each
    # step out at the twelfth floor and fold outward higher up.
    east = [(12.9, -4.15), (16.7, -4.15), (16.7, -1.45), (17.4, -1.45),
            (17.4, 2.1), (14.15, 2.1), (14.15, 6.55), (17.4, 6.55),
            (17.4, 11.05), (16.7, 11.05), (16.7, 13.65), (12.9, 13.65)]
    west = [(-19.45, 14.55), (-19.45, 5.35), (-22.2, 5.35)]
    ledge = BASE+LEDGE*STEP
    m.prism([(-22.2, -5.2), (12.9, -5.2)] + east + [(12.9, 14.55)] + west,
            0, ledge, blue, cap=False)
    m.prism([(-22.2, -6.3), (2.1, -6.3), (2.1, -5.2), (12.9, -5.2)] + east +
            [(12.9, 14.55), (9.6, 14.55), (9.6, 15.65), (-5.2, 15.65),
             (-5.2, 14.55)] + west, ledge, 179.5, blue, cap=pavers("c9c0b2"), bottom=True)

    facade(m, (-22.2, -5.2), (12.9, -5.2), -4, LEDGE, 24, 1, True)
    facade(m, (12.9, 14.55), (-19.45, 14.55), -2, LEDGE, 22, 2, True)
    # South: long plane, fold, return, then the recessed bays.
    s, n = 21, 15
    facade(m, (-22.2, -6.3), (-1.6, -6.3), LEDGE, TOP, 14, 3)
    facade(m, (-1.6, -6.3), (2.1, -6.3), LEDGE, s, 3, 4)
    facade(m, (-1.6, -6.3), (2.1, -7.25), s, TOP, 3, 4)
    facade(m, (2.1, -5.2), (12.9, -5.2), LEDGE, TOP, 7, 5, True)
    facade(m, (12.9, -4.15), (16.7, -4.15), LEDGE, TOP, 3, 6)
    # North mirrors it, with the fold nearer the middle.
    facade(m, (9.6, 15.65), (-1.6, 15.65), LEDGE, TOP, 8, 7)
    facade(m, (-1.6, 15.65), (-5.2, 15.65), LEDGE, n, 3, 8)
    facade(m, (-1.6, 15.65), (-5.2, 16.6), n, TOP, 3, 8)
    facade(m, (-5.2, 14.55), (-19.45, 14.55), LEDGE, TOP, 10, 9, True)
    facade(m, (16.7, 13.65), (12.9, 13.65), LEDGE, TOP, 3, 10)
    for ring, first in (([(-1.6, -6.28), (2.1, -7.25), (2.1, -6.28)], s),
                        ([(-1.6, 15.63), (-5.2, 16.6), (-5.2, 15.63)], n)):
        m.prism(ring, BASE+first*STEP, 179.5, blue, cap=stone)
        m.cap(ring[::-1], BASE+first*STEP, trim)
        # Bands turn the corner of the fold.
        x, y = ring[1]
        face = m.wall((x, y), (x, -5.2)) if y < 0 else m.wall((x, y), (x, 14.55))
        for j in range(first, TOP):
            face.panel(face.length/2, BASE+j*STEP, face.length, .5, trim, .1)

    # The same bands turn into the shallow returns between planes.
    for p, q in (((12.9, -5.2), (12.9, -4.15)), ((12.9, 13.65), (12.9, 14.55)),
                 ((9.6, 14.55), (9.6, 15.65))):
        face = m.wall(p, q)
        for j in range(LEDGE, TOP):
            face.panel(face.length/2, BASE+j*STEP, face.length, .5, trim, .1)

    # West end: glazed south half, then a broad blank pier with one narrow
    # line of windows in the angle.
    facade(m, (-22.2, 5.35), (-22.2, -6.3), LEDGE, TOP, 8, 11)
    facade(m, (-22.2, 5.35), (-22.2, -5.2), -1, LEDGE, 7, 12)
    facade(m, (-19.45, 14.55), (-19.45, 12.9), -1, TOP, 1, 13)
    facade(m, (-19.45, 6.7), (-19.45, 5.35), -1, TOP, 1, 14)
    m.box(-19.6, 9.8, 0, .7, 6.2, 179.5, stone, bottom=False)
    if m.detail:
        pier = m.wall((-19.95, 12.9), (-19.95, 6.7))
        for j in range(0, TOP, 2):
            pier.panel(3.1, BASE+j*STEP, 6.2, .12, joint, .08)
    m.box(-22.3, .1, 0, .5, 10.5, 22.5, stone, bottom=False)

    # East end: twin blank piers either side of a deep glazed slot. They
    # broaden and join into one party wall beside the neighbour.
    for y, d in ((.325, 3.55), (8.8, 4.5)):
        m.box(16.05, y, 0, 3.1, d+.1, 182, stone, bottom=False, top=False)
        m.box(16.05, y, 182, 3.1, d+.1, 11.1, crown, bottom=False)
        if m.detail:
            face = m.wall((17.6, y-d/2-.05), (17.6, y+d/2+.05))
            for j in range(14, TOP, 2):
                face.panel(face.length/2, BASE+j*STEP, face.length, .12, joint, .08)
    m.box(16.1, 4.7, 0, 2.9, 17.7, 66, stone, bottom=False)
    facade(m, (14.15, 2.1), (14.15, 6.55), 14, TOP, 3, 15)
    facade(m, (16.7, -4.15), (16.7, -1.45), 14, TOP, 2, 16)
    facade(m, (16.7, 11.05), (16.7, 13.65), 14, TOP, 2, 17)


def arc(x):
    """The crown springs from the enclosure's west wall and flattens eastward."""
    t = (x+13.5)/28
    return 186.5+6.6*sin(pi/2*t)


def top(m):
    # Parapet around the paved roof terrace.
    x0, x1, y0, y1 = -20.4, 12.9, -5.15, 14.5
    outer = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    inner = [(x0+.4, y0+.4), (x1-.4, y0+.4), (x1-.4, y1-.4), (x0+.4, y1-.4)]
    m.sides(outer, 179.5, outer, 182.9, "ebe4d8")
    m.sides(inner[::-1], 181.8, inner[::-1], 182.9, "d8d0c3")
    m.sides(outer, 182.9, inner, 182.9, "e8e1d5")
    m.cap(inner, 181.8, pavers("d6cdbc"))

    # Two curved walls enclose the upper deck and the plant behind it.
    steps = 10 if m.detail else 6
    xs = [-13.5+28.05*i/steps for i in range(steps+1)]
    for y, d in ((-1.45, .45), (10.65, .45)):
        for a, b in zip(xs, xs[1:]):
            u, v = arc(a), arc(b)
            m.quad((a, y, 181.8), (b, y, 181.8), (b, y, v), (a, y, u), crown)
            m.quad((b, y+d, 181.8), (a, y+d, 181.8), (a, y+d, u), (b, y+d, v), crown)
            m.quad((a, y, u), (b, y, v), (b, y+d, v), (a, y+d, u), "efe6d6")
    m.box(-13.3, 4.825, 181.8, .4, 12.5, 4.7, crown, bottom=False)
    m.box(-5.2, 4.825, 181.8, 15.9, 11.65, 3.7, slate, bottom=False, top=pavers("dccfb8"))
    m.box(8.6, 4.825, 181.8, 11.8, 11.65, 1.2, slate, bottom=False)
    # The round timber tank sits in the open east bay.
    m.column(9, 4.8, 183, 2.6, 4.2, "a07d5c", 20 if m.detail else 10, cap=False)
    m.column(9, 4.8, 187.2, 2.75, 1.3, "c49a70", 20 if m.detail else 10, upper=0)
    # Four-fan cooling unit, from the city's cooling tower survey.
    m.box(10.7, -3.55, 181.8, 2.4, 2.2, 1.7, steel, bottom=False)
    if m.detail:
        for u in (-.55, .55):
            for v in (-.5, .5):
                m.column(10.7+u, -3.55+v, 183.5, .42, .1, slate, 10)
        for x in (-8, -2.5, 3.5):
            m.box(x, -.35, 185.5 if x < 2 else 183, .35, 1.4, 1.6 if x < 2 else 5, stone, bottom=False)
        for y in (2.1, 7):
            m.box(13.1, y, 183, 2.6, .35, 6.5, stone, bottom=False)
        m.column(-4.6, 6.2, 185.5, .8, 1.1, steel, 12)
        m.box(-4.6, 8.6, 185.5, 1.3, 1, .9, steel, bottom=False)
    # The slot stops below the piers at a dark louvred screen.
    m.box(14.4, 4.325, 179.5, .4, 4.5, 8.2, slate, bottom=False)


def build(m):
    friary(m)
    lobby(m)
    wing(m)
    tower(m)
    top(m)
