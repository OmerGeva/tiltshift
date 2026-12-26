"""Navy Yard Building 101, the 1911 Marine barracks beside the parade ground.

+Y runs up the long axis, 5.6 degrees west of north. The loggia faces the parade
ground on the negative X side and 13th Street lies to the east. The roof outline,
roof planes, chimney and stairs follow the 2015 federal lidar.
"""
from math import cos, pi, sin

from art import ashlar, brick, glass, leaf, metal, shingle, turf, warm

PLACE = dict(
    name="Navy Yard Building 101",
    at=[-75.17448, 39.89315],
    angle=5.6,
    group="attraction",
    view=[-2, -3, 6, 18.5, 58, 52],
    detail=60,
    replace=[[[-13.6, -48.1], [10, -48.1], [10, -36.5], [3, -36.5], [3, -10.1], [19.6, -10.1],
              [19.6, 6.8], [3, 6.8], [3, 33.2], [10, 33.2], [10, 44.8], [-13.4, 44.8]]],
    lot=dict(ground=[[-18, -52.5], [12.5, -52.5], [12.5, -12.5], [20.6, -12.5], [20.6, 9],
                     [3.4, 9], [3.4, 30.5], [13, 30.5], [13, 48], [-18, 48]]),
)

BRICK = brick("8a6552")
DARK = brick("66483b")
STONE = ashlar("ddd5c4")
WHITE = "f1ede3"
TRIM = "eeeae0"
ROOF = shingle("7d4a40")
DECK = "4d4c49"
CONCRETE = "c1b9aa"
UNIT = metal("d3d5d2")
IRON = metal("3a352f")
PANE = glass("38464e")
LAMP = warm("38464e")                # the same glass by day, lit at night

# Wall planes. The measured eaves stand OVER metres outside them.
OVER = .73
W1, MW, W2, ME, E1 = -13.15, -12.5, -12.9, 2.63, 9.6
S, SJ, SN, NS, NJ, N = -47.75, -37.5, -36.92, 33.65, 33.95, 44.43
HW, HE, HS, HN, KS, KN = 7.3, 19.17, -9.7, 6.44, -6.0, 2.3
TOP = 14.42                          # gutter
PITCH = .69
BASE = 1.85                          # terrace and stone water table
BAYS = 13
BAY = (NJ - SJ) / BAYS
STAIRS = (-34.75, -1.78, 31.2)
FLOORS = ((2.9, 2.5), (7.55, 1.85), (11.3, 1.75))


def outline(o):
    return [(W1-o, S-o), (E1+o, S-o), (E1+o, SN+o), (ME+o, SN+o), (ME+o, KS-o), (HW-o, KS-o),
            (HW-o, HS-o), (HE+o, HS-o), (HE+o, HN+o), (HW-o, HN+o), (HW-o, KN+o), (ME+o, KN+o),
            (ME+o, NS-o), (E1+o, NS-o), (E1+o, N+o), (W2-o, N+o), (W2-o, NJ-o), (MW-o, NJ-o),
            (MW-o, SJ+o), (W1-o, SJ+o)]


def occupied(*key):
    """A fixed, irregular set of rooms in use after dark."""
    n = 17
    for k in key:
        n = (n * 31 + k * 7 + 11) % 1009
    return n % 9 < 2


def sash(m, w, s, z, width, h, light):
    pane = LAMP if light else PANE
    if not m.detail:
        w.panel(s, z, width, h, pane, .07)
        return
    w.panel(s, z - .06, width + .2, h + .14, TRIM, .04)
    w.panel(s, z, width, h, pane, .07)
    w.panel(s, z + h * .5, width, .07, TRIM, .1)
    w.panel(s, z, .05, h, TRIM, .1)
    w.panel(s, z - .24, width + .42, .18, STONE, .13)


def facade(m, w, key, n, margin=1.5, skip=()):
    """Regular sash windows on three floors, with small ones in the basement."""
    for i in range(n):
        s = margin + (w.length - 2 * margin) * (i + .5) / n
        if (i, 9) not in skip:
            w.panel(s, .55, 1.05, .8, PANE, .16)
            if m.detail:
                w.panel(s, .47, 1.2, .96, TRIM, .13)
        for f, (z, h) in enumerate(FLOORS):
            if (i, f) not in skip:
                sash(m, w, s, z, 1.15, h, occupied(key, i, f))


def shell(m):
    ring = outline(0)
    for i, w in enumerate(m.walls(ring)):
        if i == 17:
            continue
        w.panel(w.length / 2, 0, w.length, 13.6, BRICK, 0)
    # Brick plinth, stone water table and the string course under the top floor.

    m.sides(outline(.1), 0, outline(.1), 1.45, BRICK)
    m.prism(outline(.2), 1.45, BASE, STONE)
    if m.detail:
        m.prism(outline(.12), 10.93, 11.13, STONE, bottom=True)
    else:
        m.sides(outline(.08), 10.93, outline(.08), 11.13, STONE)
    # White cornice in three steps up to the measured gutter.
    m.sides(outline(.12), 13.35, outline(.12), 13.75, WHITE)
    m.sides(outline(.12), 13.75, outline(.5), 13.95, WHITE)
    m.sides(outline(.62), 13.95, outline(OVER), TOP, WHITE)
    if m.detail:
        m.sides(outline(.5), 13.95, outline(.62), 13.95, WHITE)
        for w in m.walls(outline(.12)):
            count = int(w.length / 1.1)
            for j in range(count):
                w.panel(w.length * (j + .5) / count, 13.52, .5, .14, "cbc4b5", .02)
    m.cap(outline(OVER), TOP, "d9d5ca")


def windows(m):
    w = m.walls(outline(0))
    facade(m, w[0], 1, 7)
    facade(m, w[1], 2, 3)
    facade(m, w[2], 3, 2, .9)
    facade(m, w[3], 4, 10)
    facade(m, w[4], 5, 1, .6)
    facade(m, w[6], 6, 3, 1.4)
    facade(m, w[8], 8, 3, 1.4, skip={(0, 9), (1, 9), (2, 9)})
    facade(m, w[11], 9, 10, skip={(0, 9), (0, 0), (1, 9)})
    facade(m, w[12], 10, 2, .9)
    facade(m, w[13], 11, 3)
    facade(m, w[14], 12, 7)
    facade(m, w[15], 13, 2)
    facade(m, w[19], 14, 2)
    # East end of the wing, on both sides of the chimney.
    for i, s in enumerate((2.0, 4.1, 12.2, 14.4)):
        for f, (z, h) in enumerate(FLOORS):
            sash(m, w[7], s, z, 1.15, h, occupied(7, i, f))


def arch(w, s, z, half, rise, spring, tint, out, n):
    """A window with a low elliptical head."""
    w.panel(s, z, 2 * half, spring - z, tint, out)
    mid = w.pt(s, spring, out)
    ring = [w.pt(s + half * cos(pi * i / n), spring + rise * sin(pi * i / n), out) for i in range(n + 1)]
    for a, b in zip(ring, ring[1:]):
        w.model.tri(mid, a, b, tint)


def loggia(m):
    """Thirteen bays. An open porch below, a big arched window and three small ones."""
    w = m.wall((MW, NJ), (MW, SJ))
    n = 12 if m.detail else 6
    half, low, sill = 2.05, 5.45, 6.9
    back = MW + 3.0
    length = w.length
    w.panel(length / 2, 0, length, BASE, BRICK, 0)
    w.panel(length / 2, low, length, 13.6 - low, BRICK, 0)
    m.quad((MW, SJ, BASE), (back, SJ, BASE), (back, NJ, BASE), (MW, NJ, BASE), "9a8a7b")
    m.quad((MW, NJ, low), (back, NJ, low), (back, SJ, low), (MW, SJ, low), "b7afa2")
    m.quad((back, NJ, BASE), (back, SJ, BASE), (back, SJ, low), (back, NJ, low), DARK)
    for v, flip in ((SJ, 1), (NJ, -1)):
        p = [(MW, v, BASE), (MW, v, low), (back, v, low), (back, v, BASE)]
        m.quad(*p[::flip], DARK)
    inner = m.wall((back, NJ), (back, SJ))
    edge = [0] + [BAY * i for i in range(1, BAYS)] + [length]
    for i, s in enumerate(edge):
        end = i in (0, BAYS)
        width = BAY / 2 - half if end else BAY - 2 * half
        at = s + (width / 2 if i == 0 else -width / 2 if end else 0)
        w.box(at, BASE, width, .55, low - BASE, BRICK, -.2, top=False)
        w.box(at, low, width, .24, 7.75 - low, BRICK, .02)
        w.box(at, 7.75, width + .22, .4, .3, STONE, .04)
        if m.detail:
            w.box(at, BASE, width + .2, .75, .5, STONE, -.15)
    for i in range(BAYS):
        s = BAY * (i + .5)
        light = i in (2, 3, 8, 11)
        # White spandrel, arched window, keystone and brick hood.
        w.panel(s, low, 2 * half, sill - low, WHITE, .05)
        if m.detail:
            arch(w, s, sill, half + .3, 1.65, 8.05, DARK, .03, n)
        arch(w, s, sill, half, 1.4, 8.05, TRIM, .06, n)
        if m.detail:
            arch(w, s, sill + .1, half - .12, 1.27, 8.05, LAMP if light else PANE, .09, n)
            for j in range(1, 6):
                x = -half + 2 * half * j / 6
                h = 1.36 * (1 - (x / half) ** 2) ** .5
                w.panel(s + x, sill, .13, 8.05 + h - sill, TRIM, .13)
            w.panel(s, 7.98, 2 * half, .12, TRIM, .13)
            w.panel(s, sill - .1, 2 * half, .14, STONE, .15)
            for j in (-1, 1):
                w.panel(s + j * half / 2, low + .3, half - .35, .8, "ddd8cc", .07)
        else:
            for j in range(3):
                x = (j - 1) * 1.35
                w.panel(s + x, sill + .15, 1.12, 1.9 + .3 * (j == 1), LAMP if light else PANE, .09)
        w.panel(s, 9.42, .42, .62, STONE, .14)
        # Three small arched windows on the top floor.
        for j in (-1, 0, 1):
            lamp = LAMP if occupied(20, i, j + 1) else PANE
            if m.detail:
                w.arch(s + j * 1.32, 11.27, 1.12, 1.78, TRIM, .04, 8)
                w.arch(s + j * 1.32, 11.33, .9, 1.62, lamp, .07, 8)
                w.panel(s + j * 1.32, 12.1, .9, .07, TRIM, .1)
            else:
                w.arch(s + j * 1.32, 11.33, .96, 1.65, lamp, .07, 3)
        # Doors and windows at the back of the porch.
        inner.panel(s, BASE, 2.6, 2.75, TRIM, .03)
        inner.panel(s, BASE + .1, 2.3, 2.5, LAMP if i in (0, 6, 12) else PANE, .06)
        if m.detail:
            for x in (-.4, .4):
                inner.panel(s + x, BASE, .1, 2.6, TRIM, .09)
    if m.detail:
        for i in (1, 4, 9, 12):
            x, y = w.xy(BAY * i + .1, .24)
            m.beam((x, y, .4), (x, y, 13.7), .06, IRON, 5)
        # Low wall between the plinths, open at the stairs.
        for i in range(BAYS):
            if i not in (0, 6, 12):
                w.box(BAY * (i + .5), BASE, 2 * half, .22, .3, STONE, -.1)


def stairs(m):
    # Terrace ledge along the porch.
    m.box(MW - .55, (SJ + NJ) / 2, 0, 1.1, NJ - SJ, BASE, BRICK, top=STONE, bottom=False)
    for v in STAIRS:
        steps = 9 if m.detail else 4
        for i in range(steps):
            deep = 2.5 * (steps - i) / steps
            top = BASE * (i + 1) / (steps + 1)
            m.box(MW - 1.1 - deep / 2, v, 0, deep, 5.0, top, CONCRETE, bottom=False)
        for side in (-1, 1):
            m.box(MW - 2.1, v + side * 2.95, 0, 2.0, .8, BASE, STONE, bottom=False)


def hip(m, a, b, c, d):
    """A hipped roof over a rectangle, with one pitch all round."""
    if b - a > d - c:
        r = (d - c) / 2
        z = TOP + r * PITCH
        p, q = (a + r, c + r, z), (b - r, c + r, z)
        m.quad((a, c, TOP), (b, c, TOP), q, p, ROOF)
        m.quad((b, d, TOP), (a, d, TOP), p, q, ROOF)
        m.tri((a, d, TOP), (a, c, TOP), p, ROOF)
        m.tri((b, c, TOP), (b, d, TOP), q, ROOF)
    else:
        r = (b - a) / 2
        z = TOP + r * PITCH
        p, q = (a + r, c + r, z), (a + r, d - r, z)
        m.quad((b, c, TOP), (b, d, TOP), q, p, ROOF)
        m.quad((a, d, TOP), (a, c, TOP), p, q, ROOF)
        m.tri((a, c, TOP), (b, c, TOP), p, ROOF)
        m.tri((b, d, TOP), (a, d, TOP), q, ROOF)
    if m.detail:
        m.beam(p, q, .08, "6a4038", 4)


def roofs(m):
    k = .13                          # the tiles start this far outside the walls
    hip(m, W1 - k, E1 + k, S - k, SN + k)
    hip(m, W2 - k, E1 + k, NS - k, N + k)
    hip(m, HW - k, HE + k, HS - k, HN + k)
    # Long roof with a dark flat deck, running into both cross roofs.
    a, b, c, d = MW - k, ME + k, (S + SN) / 2, (NS + N) / 2
    top, l, r = 18.58, -6.65, -3.2
    m.quad((a, d, TOP), (a, c, TOP), (l, c + .5, top), (l, d - .5, top), ROOF)
    m.quad((b, c, TOP), (b, d, TOP), (r, d - .5, top), (r, c + .5, top), ROOF)
    m.quad((a, c, TOP), (b, c, TOP), (r, c + .5, top), (l, c + .5, top), ROOF)
    m.quad((b, d, TOP), (a, d, TOP), (l, d - .5, top), (r, d - .5, top), ROOF)
    m.quad((l, c + .5, top), (r, c + .5, top), (r, d - .5, top), (l, d - .5, top), DECK)
    # Ridge of the neck between the long roof and the wing.
    s, n = KS - k, KN + k
    mid = (s + n) / 2
    z = TOP + (n - s) / 2 * PITCH
    m.quad((-1.7, s, TOP), (13, s, TOP), (13, mid, z), (-1.7, mid, z), ROOF)
    m.quad((13, n, TOP), (-1.7, n, TOP), (-1.7, mid, z), (13, mid, z), ROOF)
    if m.detail:
        for i in range(25):
            y = c + 1.8 + (d - c - 3.6) * i / 24
            m.quad((l, y - .05, top + .03), (r, y - .05, top + .03), (r, y + .05, top + .03), (l, y + .05, top + .03), "73716c")
        for x in (l, r):
            m.beam((x, c + .5, top), (x, d - .5, top), .07, "837d73", 4)
    # Skylights in two pairs, then vents.
    for y in (-5.8, -3.4, -.2, 2.1):
        m.box(-4.6, y, top, 1.9, 1.9, .27, "e8e9e5", bottom=False)
    m.box(-4.9, 18, top, .9, .9, .22, "e0dfd8", bottom=False)
    for x, y in ((-2.2, -5.9), (-2.2, -3.5), (-2.2, -1.2), (-2.2, 1.4), (5.2, 37.2), (5.0, -40.2)):
        z = 16.9 if x < 0 else 16.1
        m.column(x, y, z, .28, 1.35 if x < 0 else 1.3, "e3e1d9", 8 if m.detail else 5)


def chimney(m):
    m.box(19.1, -1.72, 0, 2.05, 4.0, 18.2, BRICK, top=False, bottom=False)
    m.box(19.1, -1.72, 18.2, 2.3, 4.4, .85, STONE)
    m.box(19.0, -1.72, 14.2, 2.3, 4.2, .25, STONE)
    for y in (-2.9, -1.72, -.54):
        m.quad(*[(19.1 + a, y + b, 19.07) for a, b in ((-.6, -.38), (.6, -.38), (.6, .38), (-.6, .38))], "2e2b29")


def east(m):
    """Glazed corner porch, entrance ramp and the equipment yard."""
    pale = glass("55656b")
    x0, x1, y0, y1 = ME, HW, KN, 6.0
    m.quad((x1, y1, 0), (x0, y1, 0), (x0, y1, 5.8), (x1, y1, 5.8), pale)
    m.quad((x0, y0, 6.9), (x0, y1, 5.8), (x1, y1, 5.8), (x1, y0, 6.9), pale)
    w = m.wall((x1, y1), (x0, y1))
    w.panel(w.length / 2, 2.1, 1.9, 2.3, LAMP, .06)
    for i in range(6 if m.detail else 0):
        s = w.length * i / 5
        w.panel(s, 0, .1, 5.8, TRIM, .08)
        x = x1 - s
        m.beam((x, y0, 6.93), (x, y1, 5.83), .05, IRON, 4)
    w.panel(w.length / 2, 4.55, w.length, .12, TRIM, .09)
    # Ramp along the north side of the wing: level at the door, then falling east.
    a, b, c, s, n = ME, 12.3, 20.2, 6.55, 8.0
    m.quad((a, s, 2.1), (b, s, 2.1), (b, n, 2.1), (a, n, 2.1), CONCRETE)
    m.quad((b, s, 2.1), (c, s, 1.3), (c, n, 1.3), (b, n, 2.1), CONCRETE)
    m.quad((b, n, 0), (a, n, 0), (a, n, 2.1), (b, n, 2.1), BRICK)
    m.quad((c, n, 0), (b, n, 0), (b, n, 2.1), (c, n, 1.3), BRICK)
    m.quad((c, s, 0), (c, n, 0), (c, n, 1.3), (c, s, 1.3), BRICK)
    if m.detail:
        for h in (.5, 1.0):
            m.rail([(a + .2, n - .1, 2.1 + h), (b, n - .1, 2.1 + h), (c, n - .1, 1.3 + h)], .03, IRON, 4)
        for i in range(12):
            x = a + .3 + (c - a - .4) * i / 11
            z = 2.1 if x < b else 2.1 - .8 * (x - b) / (c - b)
            m.beam((x, n - .1, z), (x, n - .1, z + 1), .03, IRON, 4)
    m.light(5, 9, 4.2, 4.5, "ffc987")
    for y in (-12.7, -14.4, -17.4, -19.2):
        m.box(6.7, y, .2, 3.4, 1.0, 2.1, UNIT)
        for i in range(4 if m.detail else 0):
            m.column(5.4 + .86 * i, y, 2.3, .34, .06, "4a4d4d", 8)
    m.box(10.4, -13.6, .2, 1.3, 2.6, 2.1, UNIT)


def flat(m, ring, z, tint):
    m.cap(ring, z, tint)


def grounds(m):
    flat(m, [tuple(p) for p in PLACE["lot"]["ground"]], .02, turf("7d8a58"))
    # Planted beds in front of the porch, and pads at the stairs.
    for a, b in ((-46, -38.6), (-31.2, -5.4), (1.9, 27.6), (34.8, 43)):
        flat(m, [(-16.4, a), (MW - 1.1, a), (MW - 1.1, b), (-16.4, b)], .05, "7a6650")
        if m.detail:
            count = int((b - a) / 2.1)
            for i in range(count):
                y = a + (b - a) * (i + .5) / count
                m.dome(-15.1 + .3 * sin(i * 2.3), y, .05, .75, .6 + .12 * cos(i * 1.7), leaf("5f7446"), 7, 2)
    for v in STAIRS:
        flat(m, [(-18, v - 2.9), (-16.1, v - 2.9), (-16.1, v + 2.9), (-18, v + 2.9)], .06, CONCRETE)


def build(m):
    shell(m)
    windows(m)
    loggia(m)
    stairs(m)
    roofs(m)
    chimney(m)
    east(m)
    grounds(m)
