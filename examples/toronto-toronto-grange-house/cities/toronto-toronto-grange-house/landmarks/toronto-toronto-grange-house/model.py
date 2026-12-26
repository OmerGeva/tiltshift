"""The Grange, Toronto, about 1817, with its two later west wings.

The origin is the middle of the main block, at terrace level. Grange Park is on
the negative Y side. Plan outlines follow the City of Toronto massing model.
Heights are estimates from storeys and public photographs.
"""
from math import cos, sin, tau

from art import (ashlar, brick, glass, leaf, metal, pavers,
                 standing_seam, warm)

PLACE = dict(
    name="The Grange",
    at=[-79.3924056, 43.6531187],
    angle=16.6,
    group="attraction",
    view=[-3.5, -2, 4.2, 19.75, 62, 6],
    replace=[[-9.64, -6.69, 9.64, 6.41],
             [-3.1, -9.7, 3.1, -6.69],
             [-16.86, -0.85, -9.64, 6.6],
             [-25.6, 1.3, -16.86, 7.5]],
    lot=dict(ground=[[-26.6, -2.6], [-10.7, -2.6], [-10.7, -11.6], [10.7, -11.6],
                     [10.7, 7.55], [-26.6, 7.55]], surface="plaza"),
)

BRICK = brick("6d5248")
WING = brick("785a4e")
STACK = brick("94614f")
BAND = "594239"
ARCH = "8c5747"                      # rubbed brick over the openings
TRIM = "eeeae0"
SHUTTER = "24272a"
STONE = ashlar("b9a582")
STEP = ashlar("a99a80")
ROOF = standing_seam("9eabb3")
LEAD = metal("8d979c")
DECK = "81776f"
PANE = glass("38444e")
LAMP = warm("38444e")                # the same glass by day, lit at night
DOOR = "234a3b"

X, SOUTH, PAVILION, NORTH = 9.64, -6.41, -6.69, 6.41
HALF = 5.7                           # half width of the projecting centre
EX, EY = 9.83, 6.61                  # eaves
GX, GY = 5.9, -6.92                  # eaves of the pavilion
EAVE, RIDGE = 8.05, 10.65
HIP = EX - EY                        # equal slopes give the ridge its length
SLOPE = (RIDGE - EAVE) / EY


def sash(m, w, s, z, wide, high, cols, rows, lit=False, shutters=True,
         closed=False, lintel=True):
    """A white sash window, its louvred shutters and a flat brick arch."""
    side = wide * .5 + .29
    if lintel:
        w.panel(s, z + high + .05, wide + .34, .3, ARCH, .02)
    if closed:
        w.panel(s, z - .05, wide + .16, high + .1, TRIM, .03)
        w.box(s, z, wide, .08, high, SHUTTER, .05)
        if m.detail:
            w.panel(s, z, .04, high, "3a3e42", .095)
            for i in range(9):
                w.panel(s, z + .12 + i * (high - .2) / 9, wide - .16, .025, "3a3e42", .095)
        return
    if m.detail:
        w.box(s, z - .1, wide + .2, .14, .1, TRIM, .06)
        w.panel(s, z, wide + .14, high + .06, TRIM, .04)
    else:
        w.panel(s, z - .08, wide + .16, high + .14, TRIM, .04)
    w.panel(s, z + .05, wide - .1, high - .1, LAMP if lit else PANE, .065)
    if m.detail:
        for i in range(1, cols):
            w.panel(s + (wide - .1) * (i / cols - .5), z + .05, .032, high - .1, TRIM, .08)
        for i in range(1, rows):
            t = .07 if i * 2 == rows else .032
            w.panel(s, z + .05 + (high - .1) * i / rows - t / 2, wide - .1, t, TRIM, .084)
    if shutters:
        for d in (-side, side):
            if m.detail:
                w.box(s + d, z - .02, .44, .06, high + .04, SHUTTER, .05)
                w.panel(s + d, z + high * .47, .42, .05, "3a3e42", .085)
                for zz in (.02, high * .47 + .08):
                    for i in range(5):
                        w.panel(s + d, z + zz + .1 + i * high * .08, .32, .025, "3a3e42", .085)
            else:
                w.panel(s + d, z - .02, .44, high + .04, SHUTTER, .07)


def disc(m, x, y, z, r, tint, n):
    ring = [(x + r * cos(tau * i / n), y, z + r * sin(tau * i / n)) for i in range(n)]
    for i in range(n):
        m.tri((x, y, z), ring[i], ring[(i + 1) % n], tint)


def main_block(m):
    ring = [(-X, SOUTH), (-HALF, SOUTH), (-HALF, PAVILION), (HALF, PAVILION),
            (HALF, SOUTH), (X, SOUTH), (X, NORTH), (-X, NORTH)]
    m.prism(ring, 0, EAVE - .3, BRICK, cap=False)
    # Projecting string course on the front and both ends.
    for a, b in ((ring[0], ring[1]), (ring[2], ring[3]), (ring[4], ring[5]),
                 ((X, SOUTH), (X, -.65)), ((X, 1.65), (X, NORTH))):
        w = m.wall(a, b)
        w.box(w.length / 2, 4.72, w.length, .1, .13, BAND, .03)

    left, mid, right = m.wall(ring[0], ring[1]), m.wall(ring[2], ring[3]), m.wall(ring[4], ring[5])
    at = lambda x: x + HALF
    for w, s, down, up in ((left, X - 7.66, True, False), (right, 7.66 - HALF, False, True),
                           (mid, at(-3.98), False, True), (mid, at(3.98), True, False)):
        sash(m, w, s, 1.28, 1.16, 2.4, 4, 6, down)
        sash(m, w, s, 5.12, 1.16, 1.62, 4, 4, up)
    sash(m, mid, at(0), 5.62, 1.16, 1.12, 4, 3, True)
    for x in (-1.6, 1.6):            # narrow windows beside the door
        sash(m, mid, at(x), 1.3, .66, 2.36, 3, 6, x > 0, shutters=False, lintel=False)
    # Door and fanlight.
    n = 12 if m.detail else 6
    mid.arch(at(0), .68, 1.36, 3.2, TRIM, .05, n)
    mid.arch(at(0), 3.08, 1.08, .66, LAMP, .075, n)
    mid.box(at(0), .68, 1.02, .08, 2.3, DOOR, .06)
    if m.detail:
        for x in (-.24, .24):
            for z in (.86, 1.6, 2.34):
                mid.panel(at(x), z, .34, .54, "1b3a2f", .11)
        for i in (1, 2, 3):
            a = tau * i / 8
            m.beam((0, PAVILION - .1, 3.2), (.5 * cos(a), PAVILION - .1, 3.2 + .5 * sin(a)),
                   .016, TRIM, 4)
        right.panel(7.72 - HALF, .16, .95, .34, TRIM, .03)
        right.panel(7.72 - HALF, .2, .83, .26, PANE, .05)
    # The tall round-headed stair window on the garden end.
    east = m.wall((X, SOUTH), (X, NORTH))
    s = 6.9
    east.arch(s, 2.5, 2.24, 4.1, ARCH, .02, n)
    east.arch(s, 2.62, 1.86, 3.8, TRIM, .045, n)
    east.arch(s, 2.72, 1.66, 3.6, PANE, .07, n)
    if m.detail:
        for d in (-.42, 0, .42):
            east.panel(s + d, 2.72, .05, 2.86, TRIM, .09)
        for i in range(1, 5):
            east.panel(s, 2.72 + i * .7, 1.66, .045, TRIM, .094)
        # Rainwater pipes at the front corners.
        for x in (-X + .1, X - .1):
            m.beam((x, SOUTH - .08, .1), (x, SOUTH - .08, EAVE - .3), .05, TRIM, 5)


def roof(m):
    eaves = [(-EX, -EY), (-GX, -EY), (-GX, GY), (GX, GY), (GX, -EY), (EX, -EY), (EX, EY), (-EX, EY)]
    m.prism(eaves, EAVE - .3, EAVE, TRIM, cap=False, bottom=True)
    if m.detail:                     # small flat blocks below the cornice
        def blocks(a, b):
            w = m.wall(a, b)
            n = round(w.length / .62)
            for i in range(n):
                w.box(w.length * (i + .5) / n, EAVE - .4, .26, .12, .1, TRIM, .07)
        blocks((-X, SOUTH), (-HALF, SOUTH))
        blocks((-HALF, PAVILION), (HALF, PAVILION))
        blocks((HALF, SOUTH), (X, SOUTH))
        blocks((X, SOUTH), (X, NORTH))
    e, r = EAVE, RIDGE
    w, o = (-HIP, 0, r), (HIP, 0, r)
    m.quad((EX, EY, e), (-EX, EY, e), w, o, ROOF)
    m.tri((-EX, EY, e), (-EX, -EY, e), w, ROOF)
    m.tri((EX, -EY, e), (EX, EY, e), o, ROOF)
    top = (0, 0, r)
    m.quad((-EX, -EY, e), (-GX, -EY, e), top, w, ROOF)
    m.quad((GX, -EY, e), (EX, -EY, e), o, top, ROOF)
    # The front gable runs back level to the main ridge.
    peak = (0, GY, r)
    m.quad((-GX, GY, e), peak, top, (-GX, -EY, e), ROOF)
    m.quad(peak, (GX, GY, e), (GX, -EY, e), top, ROOF)
    m.tri((-GX, PAVILION, e), (GX, PAVILION, e), (0, PAVILION, r), BRICK)
    for sx in (-1, 1):               # raking cornices
        foot, drop = (sx * GX, GY), .4
        inner = GX - drop / ((r - e) / GX)
        a, b = (sx * GX, GY, e), (0, GY, r)
        c, d = (0, GY, r - drop), (sx * inner, GY, e)
        q = (a, d, c, b) if sx < 0 else (d, a, b, c)
        m.quad(*q, TRIM)
        back = [(p[0], PAVILION, p[2]) for p in (d, c)]
        q = (d, back[0], back[1], c)
        m.quad(*(q if sx < 0 else q[::-1]), TRIM)
        if m.detail:
            for i in range(1, 9):
                x = inner * i / 9
                z = r - drop - x * (r - e) / GX
                m.box(sx * x, PAVILION - .06, z - .1, .24, .12, .1, TRIM)
    # Round attic window.
    n = 20 if m.detail else 10
    disc(m, 0, PAVILION - .02, 9.05, .86, ARCH, n)
    disc(m, 0, PAVILION - .05, 9.05, .7, TRIM, n)
    disc(m, 0, PAVILION - .08, 9.05, .56, PANE, n)
    if m.detail:
        y = PAVILION - .1
        for i in range(12):
            a = tau * i / 12
            m.beam((.14 * cos(a), y, 9.05 + .14 * sin(a)), (.56 * cos(a), y, 9.05 + .56 * sin(a)),
                   .014, TRIM, 3)
        for i in range(12):
            a, b = tau * i / 12, tau * (i + 1) / 12
            m.beam((.34 * cos(a), y, 9.05 + .34 * sin(a)), (.34 * cos(b), y, 9.05 + .34 * sin(b)),
                   .014, TRIM, 3)
    # Paired end chimneys, attic lights on the north slope and a small vent.
    for x in (-8.9, 8.9):
        for y in (-3.4, 3.4):
            m.box(x, y, EAVE - .05, .95, 1.35, 2.85, STACK, bottom=False)
            m.box(x, y, 10.85, 1.08, 1.48, .16, STACK)
            m.box(x, y, 11.01, 1.18, 1.58, .14, ARCH)
            m.box(x, y, 11.15, 1.0, 1.4, .2, STACK, top=SHUTTER, bottom=False)
    for x in (-1.4, 1.4):
        m.box(x, 1.85, 9.1, .62, 2.7, 1.3, LEAD, bottom=False)
    m.box(-4.9, -.4, EAVE + SLOPE * (EX - 4.9) - .3, .75, .5, .55, LEAD, bottom=False)


def cross(e, wide, front, narrow, nose):
    """The stepped porch plan, grown by e."""
    return [(-wide - e, PAVILION), (-wide - e, front - e), (-narrow - e, front - e),
            (-narrow - e, nose - e), (narrow + e, nose - e), (narrow + e, front - e),
            (wide + e, front - e), (wide + e, PAVILION)]


def porch(m):
    for i in range(4):
        m.prism(cross(.32 * (3 - i), 3.1, -8.3, 1.5, -9.7), .17 * i, .17 * (i + 1), STEP)
    n = 14 if m.detail else 6
    posts = [(-2.72, -7.95), (2.72, -7.95), (-1.08, -9.3), (1.08, -9.3), (-1.08, -7.95), (1.08, -7.95)]
    for x, y in posts:
        if m.detail:
            m.column(x, y, .68, .32, .1, STONE, n)
            m.column(x, y, .78, .28, .1, STONE, n, upper=.24)
            m.column(x, y, 4.28, .2, .14, STONE, n, upper=.3, cap=False)
        m.column(x, y, .68, .24, 3.62, STONE, n, upper=.19, cap=False)
        m.box(x, y, 4.42 if m.detail else 4.3, .6, .6, .1 if m.detail else .22, STONE)
        if m.detail:                 # shadowed flutes
            for i in range(10):
                a = tau * (i + .5) / 10
                c, s = cos(a), sin(a)
                m.beam((x + .235 * c, y + .235 * s, .92), (x + .19 * c, y + .19 * s, 4.24),
                       .017, "8f7c5d", 3)
    for x in (-2.72, 2.72):          # flat responds on the wall
        m.box(x, PAVILION - .1, .68, .4, .2, 3.84, STONE)
    m.prism(cross(0, 2.98, -8.2, 1.36, -9.56), 4.52, 5.18, STONE, bottom=True)
    m.prism(cross(.22, 2.98, -8.2, 1.36, -9.56), 5.18, 5.34, STONE, bottom=True)
    m.prism(cross(.28, 2.98, -8.2, 1.36, -9.56), 5.34, 5.45, LEAD, bottom=True)
    if m.detail:
        ring = cross(0, 2.98, -8.2, 1.36, -9.56)
        for a, b in zip(ring, ring[1:]):
            w = m.wall(a, b)
            w.panel(w.length / 2, 4.74, w.length, .035, "8f7c5d", .012)
            k = max(2, round(w.length / .62))
            for i in range(k):       # plain upright blocks in the frieze
                s = w.length * (i + .5) / k
                for d in (-.07, 0, .07):
                    w.panel(s + d, 4.82, .04, .3, "8f7c5d", .014)
        m.beam((0, -8.4, 4.52), (0, -8.4, 4.05), .015, SHUTTER, 4)
        m.box(0, -8.4, 3.62, .26, .26, .43, SHUTTER)
        for x in (-1, 1):            # sloping rails down to the terrace
            m.beam((x * 2.95, PAVILION - .22, 1.1), (x * 5.2, PAVILION - .22, .15), .06, BAND, 5)
    m.light(0, -8.4, 3.75, 3.2, "ffce8c", True)


def wings(m):
    for x0, x1, south, north, top, bays, shut in (
            (-16.86, -9.64, -.85, 6.6, 7.2, (1.75, 5.2), False),
            (-25.6, -16.86, 1.3, 7.5, 6.95, (1.5, 4.4, 7.2), True)):
        ring = [(x0, south), (x1, south), (x1, north), (x0, north)]
        m.prism(ring, 0, top - .22, WING, cap=False)
        cx, cy, wide, deep = (x0 + x1) / 2, (south + north) / 2, x1 - x0, north - south
        m.box(cx - .1, cy - .08, top - .22, wide + .2, deep + .16, .22, TRIM, top=DECK)
        w = m.wall(ring[0], ring[1])
        w.box(w.length / 2, 4.45, w.length, .1, .12, BAND, .03)
        for i, s in enumerate(bays):
            sash(m, w, s, 1.2, 1.08, 2.15, 4, 6, i == 1)
            sash(m, w, s, 4.95, 1.08, 1.4, 4, 4, not shut and i == 0, closed=shut and i != 1)
        if m.detail:
            for i in range(1, int(deep / .6)):
                m.box(cx, south + i * .6, top, wide - .3, .05, .04, "776e66", bottom=False)
    end = m.wall((-25.6, 7.5), (-25.6, 1.3))
    sash(m, end, 3.1, 1.2, 1.08, 2.15, 4, 6)


def grounds(m):
    m.box(0, -9.05, .012, 21, 4.9, .05, pavers("bcb8ae"))
    for x0, x1, y in ((-16.4, -10.9, -1.65), (-25.9, -17.3, .35)):
        n = round((x1 - x0) / 1.05)
        for i in range(n):
            x = x0 + (x1 - x0) * (i + .5) / n
            tint = leaf(("9aa648", "8b9a42", "a5ae50")[i % 3])
            if m.detail:
                m.ellipsoid(x, y + .1 * sin(i * 2.3), .32, .8, .7, .46 + .07 * cos(i * 1.7), tint, 9, 5)
        if not m.detail:
            m.box((x0 + x1) / 2, y, 0, x1 - x0, 1.1, .85, leaf("97a347"), bottom=False)


def build(m):
    main_block(m)
    roof(m)
    porch(m)
    wings(m)
    grounds(m)
