"""1300 Connecticut Avenue, a pale 1956 office block on a wedge-shaped podium."""
from math import cos, sin, tau
from art import ashlar, brick, glass, lit, metal, rectangle, warm
from details import flag

PLACE = dict(
    name="1300 Connecticut Avenue",
    at=[-77.042706, 38.9075379],
    angle=0,
    group="landmark",
    order=140,
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[3, -3, 17, 18.7, 60, -42],
)

stone = ashlar("e6e2d8")
trim = "f0ebdf"
spandrel = "686c60"
frame = "33393b"
granite = "77736e"
gravel = "c9b48e"
render = brick("cfc5b3")
steel = metal("a4adb0")
pane = [glass("52676f"), glass("5d727a"), glass("475c66")]
room = [warm("66767a"), warm("707b7b")]

PODIUM = 5.7
ROOF = 33.25
FLOORS = 9
STEP = (ROOF - .35 - PODIUM) / FLOORS


def occupied(face, floor, bay):
    """Scattered occupied rooms, identical at both levels of detail."""
    return (face * 41 + floor * 23 + bay * 37 + floor * bay * 11) % 17 < 3


def window(m, w, s, floor, width, face, bay, out):
    z = PODIUM + floor * STEP + .83
    k = floor * 5 + bay * 3 + face
    tint = room[k % 2] if occupied(face, floor, bay) else pane[k % 3]
    w.panel(s, z, width, 1.93, tint, out)
    if m.detail:
        w.panel(s, z, .085, 1.93, frame, out + .045)
        w.panel(s, z + .93, width, .085, frame, out + .045)


def strips(m, w, start, end, count, face, paired):
    """Full-height piers with dark spandrels; the top storey stays in stone."""
    step = (end - start) / count
    pier = .72 if paired else .82
    opening = step - pier
    for i in range(count):
        c = start + (i + .5) * step
        w.panel(c, PODIUM + .2, opening, (FLOORS - 1) * STEP - .35, spandrel, .05)
        if paired:
            size = (opening - .2) / 2
            for j in (0, 1):
                s = c + (j - .5) * (size + .2)
                for f in range(FLOORS):
                    window(m, w, s, f, size - .06, face, 2 * i + j, .1)
            # Slim white rib between the two windows of a bay.
            if m.detail:
                w.box(c, PODIUM, .17, .3, ROOF - PODIUM + .5, trim, .14)
            else:
                w.panel(c, PODIUM, .17, ROOF - PODIUM, trim, .15)
        else:
            for f in range(FLOORS):
                window(m, w, c, f, opening - .06, face, i, .1)
    if m.detail:
        for i in range(count + 1):
            s = min(max(start + i * step, start + pier / 4), end - pier / 4)
            width = pier / 2 if i in (0, count) else pier
            w.box(s, PODIUM, width, .22, ROOF - PODIUM + .62, stone, .1)


def wheel(m, w, s, z, r, out):
    """Round window at the head of each corner bay, quartered by its frame."""
    n = 20 if m.detail else 10
    for i in range(n):
        a, b = tau * i / n, tau * (i + 1) / n
        for q, tint, d in ((r, frame, 0), (r - .14, pane[0], .04)):
            m.tri(w.pt(s, z, out + d), w.pt(s + q * cos(a), z + q * sin(a), out + d),
                  w.pt(s + q * cos(b), z + q * sin(b), out + d), tint)
    w.panel(s, z - r, .11, 2 * r, frame, out + .08)
    w.panel(s, z - .055, 2 * r, .11, frame, out + .08)


def parapet(m, path, z, h, tint, closed=False):
    """Low upstand standing just inside a roof edge."""
    pairs = list(zip(path, path[1:] + path[:1])) if closed else list(zip(path, path[1:]))
    for a, b in pairs:
        w = m.wall(a, b)
        w.box(w.length / 2, z, w.length, .34, h, tint, -.17)


def turret(m, x, y, us):
    m.box(x, y, ROOF, 4, 3.3, 1.5, stone)
    for i, (w, d) in enumerate(((3.2, 2.7), (2.4, 2), (1.5, 1.3))):
        m.box(x, y, ROOF + 1.5 + i * .5, w, d, .5, trim, bottom=False)
    z, h = ROOF + 3, 6.2
    if us:
        flag(m, x, y, z, h)
        return
    m.column(x, y, z, .1, h, "faf0de", 7, .062)
    if m.detail:
        # The District's red bars on white, without its stars.
        for low, high, tint in ((0, .5, "fbf7ec"), (.5, .75, "cf3d43"), (.75, 1, "fbf7ec"),
                                (1, 1.25, "cf3d43"), (1.25, 1.7, "fbf7ec")):
            for j in range(4):
                def p(u, v):
                    return x + u, y + .2 * sin(2 * u), z + h - 1.95 + v - .12 * u
                a, b = .65 * j + .06, .65 * (j + 1) + .06
                m.quad(p(a, low), p(b, low), p(b, high), p(a, high), tint)


def shopfront(m, w, start, end, count, top, face):
    """Large ground-floor openings between plain stone piers."""
    step = (end - start) / count
    for i in range(count):
        c = start + (i + .5) * step
        width = step - 1.05
        tint = warm("6b6a5e") if (i * 5 + face * 3) % 4 == 1 else pane[(i + face) % 3]
        w.panel(c, .45, width, top - 1.75, tint, .06)
        w.panel(c, .12, width, .33, granite, .08)
        if m.detail:
            w.panel(c, 3.2, width, .55, frame, .12)
            n = max(2, round(width / 1.7))
            for j in range(1, n):
                w.panel(c + width * (j / n - .5), .45, .09, top - 1.75, frame, .16)
            w.box(start + i * step, -.1, .8, .24, .95, granite, .1)
    w.box(w.length / 2, top - .62, w.length, .22, .3, trim, .09)


def fan(m, x, y, z, w, d, r):
    m.box(x, y, z, w, d, 2.2, steel)
    n = 16 if m.detail else 8
    m.column(x, y, z + 2.2, r, .4, "596367", n, cap="2f383b")
    if m.detail:
        for i in range(3):
            m.box(x, y, z + 2.61, 2 * r - .2, .28, .06, "c3caca", tau * i / 6, bottom=False)
        m.column(x, y, z + 2.61, .32, .16, steel, 8)


def podium(m):
    # The Connecticut Avenue edge is oblique, so the tower rises behind a wedge.
    east = [(20.8, -19.36), (29.67, -19.36), (20.92, 0), (20.8, 0)]
    front = [(-16.59, -19.44), (29.67, -19.36), (20.92, 0), (-16.58, 0)]
    m.sides(front, -3, front, PODIUM, stone)
    m.cap(east, PODIUM, "c8c0b0")
    w = m.walls(front)
    shopfront(m, w[0], 1, 43.3, 8, PODIUM, 0)
    shopfront(m, w[1], 2.8, w[1].length - .4, 3, PODIUM, 1)
    parapet(m, [(20.8, -19.36), (29.67, -19.36), (20.92, 0)], PODIUM, .55, trim)
    # Heavier pier where N Street meets the avenue.
    m.prism([(26.5, -19.62), (29.95, -19.62), (28.55, -16.35), (26.5, -16.35)], -3, 6.65, stone, trim)
    corner = m.wall((26.5, -19.62), (29.95, -19.62))
    corner.panel(1.72, 0, 3.4, 1.1, granite, .05)
    m.wall((29.95, -19.62), (28.55, -16.35)).panel(1.78, 0, 3.5, 1.1, granite, .05)

    # The main entrance is a storey-and-a-half volume in the re-entrant corner.
    entry = [(12.09, 0), (20.92, 0), (16.89, 8.93), (12.09, 8.93)]
    m.prism(entry, -3, 7.1, stone, "c8c0b0")
    parapet(m, [(20.92, 0), (16.89, 8.93), (12.09, 8.93)], 7.1, .4, trim)
    w = m.wall((20.92, 0), (16.89, 8.93))
    w.panel(w.length / 2, .15, 7.6, 5.7, pane[2], .07)
    w.panel(w.length / 2, .15, 3.1, 2.7, warm("8b7c62"), .12)
    w.box(w.length / 2, 3.2, 5.4, 1.9, .3, metal("4b5253"), .95)
    m.light(*w.xy(w.length / 2, 1.6), 3, 4.6, "ffd296")
    if m.detail:
        for i in range(7):
            w.panel(w.length / 2 - 3.75 + i * 1.25, .15, .1, 5.7, frame, .16)
        w.panel(w.length / 2, 4.6, 7.6, .1, frame, .16)
    m.box(14.1, 7, 7.1, .9, .9, .5, steel)

    shops = [(12.09, 8.93), (16.89, 8.93), (12.09, 20.25)]
    m.prism(shops, -3, 5.2, stone, "c8c0b0")
    w = m.wall(shops[1], shops[2])
    shopfront(m, w, .4, w.length - .3, 2, 5.2, 2)
    parapet(m, shops[1:], 5.2, .5, trim)
    if m.detail:
        for x, y in ((23.6, -13), (23, -5.2), (25.4, -17)):
            m.box(x, y, PODIUM, .8, .8, .6, steel)

    # Single-storey rear wing in the light court.
    court = [(-24.63, .38), (-21.07, .38), (-21.05, -2.29), (-16.58, -2.42),
             (-16.58, 0), (-8, 0), (-8, 20.25), (-24.75, 20.39)]
    m.prism(court, -3, 4.6, render, "9a978e")
    parapet(m, [court[7], court[0], court[1], court[2], court[3]], 4.6, .45, render)
    if m.detail:
        for i in range(4):
            m.box(-22.5, 3.8 + i * 4.2, 4.6, 1, 1, .45, steel)
        m.box(-14.5, 13.6, 4.6, 3.4, 2.4, 1.5, steel)


def tower(m):
    plan = [(-16.59, -19.2), (20.8, -19.2), (20.8, 0), (12.09, 0),
            (12.09, 20.25), (-8, 20.25), (-8, 0), (-16.58, 0)]
    m.prism(plan, PODIUM - 1.2, ROOF, stone, gravel)
    south, east, back, wing, _, court, yard, west = m.walls(plan)
    parapet(m, plan, ROOF, .8, trim, True)
    strips(m, south, .3, south.length - .45, 11, 0, True)
    strips(m, east, 3.1, east.length - 3.1, 4, 1, True)
    for k, s in enumerate((1.5, east.length - 1.5)):
        east.box(s, PODIUM, 3, .4, ROOF - PODIUM + 1.5, stone, .2)
        for f in range(FLOORS - 1):
            window(m, east, s, f, 1.28, 1, 11 + k * 5, .45)
        wheel(m, east, s, PODIUM + (FLOORS - 1) * STEP + 1.8, 1.05, .45)
    strips(m, back, 2.6, back.length - .3, 3, 2, False)
    strips(m, wing, .2, wing.length - .2, 10, 3, False)
    # Plain masonry on the light court and alley.
    for w, face, count in ((court, 4, 7), (yard, 5, 3), (west, 6, 6)):
        for i in range(count):
            for f in range(FLOORS):
                window(m, w, w.length * (i + .5) / count, f, 1.45, face, i, .05)
    turret(m, 18.8, -17.4, True)
    turret(m, 18.8, -1.8, False)


def rooftop(m):
    # Main plant room and stair head, set well behind the N Street parapet.
    plant = [(-10, -13), (6.3, -13), (6.3, 8.8), (-4.3, 8.8), (-4.3, 5.8), (-7.7, 5.8),
             (-7.7, 0.1), (-10, 0.1)]
    m.prism(plant, ROOF, 37.2, render, gravel)
    if m.detail:
        parapet(m, plant, 37.2, .22, "b9ab91", True)
    m.box(-1.8, -3, 37.2, 2.8, 6.6, 1, render, top=gravel)
    for x, y in ((-6, -9.3), (-1, -9.3), (4.2, -5.5)):
        m.box(x, y, 37.2, 1.6, 1.6, .55, trim)
        if m.detail:
            m.column(x, y, 37.75, .42, .55, steel, 8)

    # Open-topped cooling-tower yard at the west end.
    yard = rectangle(-13.2, -6.45, 6.3, 13.1)
    for a, b in list(zip(yard, yard[1:] + yard[:1])):
        w = m.wall(a, b)
        w.box(w.length / 2, ROOF, w.length, .3, 4.1, trim, -.15)
    m.cap(rectangle(-13.2, -6.45, 5.7, 12.5), ROOF + .06, "4d5353")
    fan(m, -13.2, -3.6, ROOF + .3, 4.3, 5.4, 1.55)
    fan(m, -13.2, -10, ROOF + .3, 3.6, 3.2, 1.3)

    # Three insulated duct runs cross the north roof to the light court.
    for i, y in enumerate((1.1, 2.7, 4.3)):
        m.box(-4.6, y, 37.25, 6.8 - i % 2, .75, .75, steel)

    # Glazed tenants' room under a thin white roof, with a paved terrace.
    m.box(9.7, -8.7, ROOF, 6.6, 7.8, 4.3, glass("6b8791"), top=False, bottom=False)
    m.box(9.85, -8.6, ROOF + 4.3, 7.5, 8.7, .4, "f8f7f1")
    lounge = m.walls(rectangle(9.7, -8.7, 6.6, 7.8))
    for i in (0, 1, 2):
        w = lounge[i]
        w.panel(w.length * .3, ROOF + .3, w.length * .24, 2.7, warm("8d8570"), .04)
        if m.detail:
            n = round(w.length / 1.6)
            for j in range(n + 1):
                w.panel(.06 + (w.length - .12) * j / n, ROOF, .12, 4.3, frame, .09)
            w.panel(w.length / 2, ROOF + 3.05, w.length, .12, frame, .09)
    m.box(8.05, 2.4, ROOF + .02, 3.1, 11.6, .14, "d9d5ca", bottom=False)
    if m.detail:
        fence = [(6.6, 8.2), (9.6, 8.2), (9.6, -3.4)]
        m.rail([(*p, ROOF + 1.2) for p in fence], .045, frame, 4)
        w = m.wall(fence[1], fence[2])
        for i in range(9):
            w.box(w.length * i / 8, ROOF, .07, .07, 1.2, frame)
        for i in range(4):
            y = -1.9 + i * 2.7
            m.column(8, y, ROOF + .16, .05, 2.2, frame, 5)
            m.column(8, y, ROOF + 2.1, 1.05, .42, "f4f1e6", 8, .08)
            m.column(8, y, ROOF + .8, .5, .07, "8d7a64", 8)
        # Paver walks on the gravel roof.
        m.box(1, -17, ROOF, 33, 1, .06, "bdb8a9", bottom=False)
        m.box(10.9, 11.5, ROOF, 1, 16, .06, "bdb8a9", bottom=False)
        m.box(-3, 14.4, ROOF, 1.1, 2.2, .7, steel)
        m.box(-.2, 17, ROOF, 1, 3.6, .3, steel)


def build(m):
    podium(m)
    tower(m)
    rooftop(m)
