"""Seattle First Presbyterian Church, First Hill.

The 1969 concrete sanctuary and its tower, the 1962 chapel and education wing,
and the low roofs that join them. The front faces Spring Street on negative Y.
Zero is the entrance terrace. Outlines and heights follow the 2021 federal lidar.
"""
from math import cos, pi, sin, tau

from art import ashlar, brass, glass, metal, rectangle, standing_seam, warm

PLACE = dict(
    name="Seattle First Presbyterian Church",
    at=[-122.32930772, 47.60807874],
    angle=211.75,
    group="attraction",
    view=[7, -6, 11, 18.35, 58, 86],
    detail=70,
    replace=[
        [14.0, -19.6, 36.1, 33.1],        # sanctuary and west aisle
        [7.65, -26.9, 12.7, -21.1],       # tower
        [-8.6, -34.0, .3, -8.8],          # chapel
        [-34.7, -34.4, -15.9, -4.4],      # education wing
        [-10.5, -8.6, 14.0, 9.5],         # fellowship roof
        [.3, -34.0, 7.65, -8.6],          # low roof beside the chapel
        [-15.9, -13.0, -8.6, -4.5],       # south link
        [-10.5, 19.3, 14.0, 33.3],        # planted roof terrace
        [-14.0, 10.4, -7.9, 18.6],        # vent enclosure
    ],
    # The parking lot in the southeast corner stays with the live map.
    lot=dict(ground=[[-35.6, -35.4], [40.4, -35.4], [40.4, 33.9], [-11.3, 33.9], [-11.3, 19.4],
                     [-14.1, 19.4], [-14.1, -4.3], [-35.6, -4.3]], surface="plaza"),
)

CONCRETE = "aaa79f"
RIBBED = "9c9991"
SHADOW = "77756f"
JOINT = "807e77"
SOFFIT = "8f8c84"
ROOF = standing_seam("857e72")
FASCIA = metal("55514b")
WHITE = "eceae3"
GILT = brass("c6a24a")
STONE = ashlar("8a6157")
STUCCO = "bdb3a5"
PALE = "cbc4b6"
GREY = "8b8f8c"
GRAVEL = "7d796f"
SHELL = "a0988a"
SEAM = "bdb199"
WOOD = "7d5436"
PANE = glass("2f3940")
LEADED = glass("39404a")
ROOM = warm("4a5358")
IRON = metal("26282a")
LAWN = "7b8757"
PAVING = "a9a59b"

# Sanctuary roof, walls and section
MID, RX0, RX1, RY0, RY1 = 24.03, 13.95, 34.1, -19.6, 33.1
WX0, WX1, WY0, WY1 = 15.6, 32.45, -18.2, 31.9
RIDGE, SLOPE, THICK = 18.4, 2.35 / 10.07, .42
BAY0, BAY1 = MID - 3.6, MID + 3.6


def under(x):
    return RIDGE - THICK - SLOPE * abs(x - MID)


def slab(m, x0, x1, y0, y1, tint):
    """A wall block that runs up to the sloping soffit."""
    a, b = under(x0) + .05, under(x1) + .05
    m.quad((x0, y0, 0), (x1, y0, 0), (x1, y0, b), (x0, y0, a), tint)
    m.quad((x1, y1, 0), (x0, y1, 0), (x0, y1, a), (x1, y1, b), tint)
    m.quad((x1, y0, 0), (x1, y1, 0), (x1, y1, b), (x1, y0, b), tint)
    m.quad((x0, y1, 0), (x0, y0, 0), (x0, y0, a), (x0, y1, a), tint)


def sanctuary_roof(m):
    e = RIDGE - SLOPE * (MID - RX0)
    for y, s in ((RY0, 1), (RY1, -1)):
        for x, z, x2, z2 in ((RX0, e, MID, RIDGE), (MID, RIDGE, RX1, e)):
            p = [(x, y, z - THICK), (x2, y, z2 - THICK), (x2, y, z2), (x, y, z)]
            m.quad(*(p if s > 0 else p[::-1]), FASCIA)
    m.quad((RX0, RY0, e), (MID, RY0, RIDGE), (MID, RY1, RIDGE), (RX0, RY1, e), ROOF)
    m.quad((MID, RY0, RIDGE), (RX1, RY0, e), (RX1, RY1, e), (MID, RY1, RIDGE), ROOF)
    m.quad((RX0, RY1, e - THICK), (MID, RY1, RIDGE - THICK), (MID, RY0, RIDGE - THICK), (RX0, RY0, e - THICK), SOFFIT)
    m.quad((MID, RY1, RIDGE - THICK), (RX1, RY1, e - THICK), (RX1, RY0, e - THICK), (MID, RY0, RIDGE - THICK), SOFFIT)
    m.quad((RX0, RY1, e - THICK), (RX0, RY0, e - THICK), (RX0, RY0, e), (RX0, RY1, e), FASCIA)
    m.quad((RX1, RY0, e - THICK), (RX1, RY1, e - THICK), (RX1, RY1, e), (RX1, RY0, e), FASCIA)


def sanctuary(m):
    sanctuary_roof(m)
    back = WY0 + 1.25
    for x0, x1 in ((WX0, BAY0), (BAY1, WX1)):
        slab(m, x0, x1, WY0, back + .3, CONCRETE)
        if m.detail:
            w = m.wall((x0, WY0), (x1, WY0))
            for z in (3.5, 7.0, 10.0, 13.0):
                w.panel(w.length / 2, z, w.length, .07, JOINT, .02)
            for i in range(1, 14):
                w.panel(w.length * i / 14, .1, .035, 14.6, RIBBED, .015)
    # The recessed bay over the doors: spandrel, dark leaded glass and ten fins.
    f = m.wall((BAY0, back), (BAY1, back))
    f.panel(3.6, 0, 7.2, 7.0, SHADOW, 0)
    m.quad((BAY0, back, 7.0), (MID, back, 7.0), (MID, back, under(MID)), (BAY0, back, under(BAY0)), LEADED)
    m.quad((MID, back, 7.0), (BAY1, back, 7.0), (BAY1, back, under(BAY1)), (MID, back, under(MID)), LEADED)
    for i in range(11):
        s = 7.2 * (i + .5) / 11
        if i in (2, 5, 8):
            f.panel(s, 7.4 + i * .35, .4, 4.6, ROOM, .03)
    for i in range(10):
        x = BAY0 + 7.2 * (i + 1) / 11
        m.box(x, back - .42, 3.6, .2, .74, under(x) - 3.55, CONCRETE, top=False, bottom=False)
    f.box(3.6, 6.86, 7.2, .3, .22, CONCRETE, .1)
    m.box(MID, WY0 + .15, 3.3, 7.9, 2.2, .38, CONCRETE)
    for i in range(6):
        s = 1.05 + 1.02 * i
        f.panel(s, .05, .9, 2.75, WOOD, .06)
        if m.detail:
            f.panel(s, .3, .46, 2.2, "9a6b44", .09)
            f.panel(s + (.36 if i % 2 == 0 else -.36), 1.1, .05, .5, GILT, .11)
    m.light(MID, WY0 - 1.2, 3.1, 7, "ffd29a")
    # Long walls: tall slots between deep concrete fins, under the eaves.
    n = 24
    for side, x in ((-1, WX0), (1, WX1)):
        a, b = back + .3, WY1 - .9
        w = m.wall((x, a), (x, b)) if side > 0 else m.wall((x, b), (x, a))
        top = under(x)
        w.panel(w.length / 2, 0, w.length, top + .05, RIBBED, 0)
        step = w.length / n
        for i in range(n):
            s = step * (i + .5)
            w.panel(s, 5.2, .82, top - 5.7, PANE, .03)
            if (i * 7 + side * 3) % 11 == 0:
                w.panel(s, 5.4 + i % 3 * 2.4, .82, 2.6, ROOM, .06)
        for i in range(1, n):
            w.box(step * i, 0, .42, 1.0, top + .02, CONCRETE, .4, top=False)
    slab(m, WX0, WX1, WY1 - .9, WY1, CONCRETE)
    r = m.wall((WX1, WY1), (WX0, WY1))
    if m.detail:
        for z in (3.5, 7.0, 10.0, 13.0):
            r.panel(r.length / 2, z, r.length, .07, JOINT, .02)
    for s in (4.9, r.length - 4.9):
        r.panel(s, 4.4, .55, 9.8, PANE, .04)


def aisles(m):
    """Low side aisles, shielded by a row of short concrete baffles."""
    m.box((WX1 + 36.05) / 2, 11.05, 0, 36.05 - WX1, 40.1, 3.84, CONCRETE, top=GRAVEL, bottom=False)
    for i in range(11):
        y = -7.1 + 3.63 * i
        m.box(35.45, y, 3.84, .85, 2.75, .92, CONCRETE, bottom=False)
        m.wall((36.05, y - 1), (36.05, y + 1)).panel(1, .5, 1.3, 2.7, ROOM if i in (2, 7) else PANE, .04)
    for i in range(5):
        m.box(12.5, -5.4 + 3.6 * i, 3.86, .8, 2.75, .9, CONCRETE, bottom=False)


def cross(m, w, s, z0, z1, arm):
    w.panel(s, z0, .34, z1 - z0, GILT, .05)
    w.panel(s, z1 - 2.75, arm, .34, GILT, .06)


def tower(m):
    x, y, w, d = 10.18, -24.0, 5.02, 5.76
    m.box(x, y, 0, w - .5, d - .5, 26.9, SHADOW, top=GRAVEL, bottom=False)
    m.box(x, y, 26.9, w - 1.5, d - 1.5, 10.5, metal("4b4a47"), top=GRAVEL, bottom=False)
    for i, side in enumerate(m.walls(rectangle(x, y, w, d))):
        c, wide = side.length / 2, side.length - 1.1
        side.box(c, 0, wide, .3, 26.9, CONCRETE, -.15)
        side.box(c, 28.1, wide + .12, .34, 9.5, WHITE, -.1)
        cross(m, m.wall(side.xy(0, .07), side.xy(side.length, .07)), c, 28.8, 36.9, 2.3)
        side.panel(c + (.55 if i % 2 else -.55), 7.0, .2, 4.2, PANE, .03)
        # A free-standing rib marks each corner and tops the panels.
        a, b = side.xy(.42, -.42)
        m.box(a, b, 0, .52, .52, 38.05, CONCRETE, bottom=False)
        if m.detail:
            for z in (3.5, 7.8, 12.1, 16.4, 20.7):
                side.panel(c, z, wide, .07, JOINT, .02)
            for k in range(1, 10):
                side.panel(c - wide / 2 + wide * k / 10, .1, .035, 26.7, RIBBED, .012)
            for k in range(5):
                side.panel(c, 27.05 + k * .2, wide - .6, .07, SOFFIT, -.72)
            side.panel(c, 32.8, wide + .1, .05, "c9c7c0", .08)
    m.light(x, y - 3.6, 1.2, 5, "ffd6a4")


SECTION = [(4.45, 0), (4.25, 3.1), (4.12, 5.4), (3.95, 7.3), (3.5, 8.6), (3.0, 9.15), (2.0, 9.85), (1.0, 10.55), (0, 11.2)]
CX, CY0, CY1 = -4.15, -34.0, -8.8


def shell_ring(grow=0.):
    right = [(CX + a + (grow if a else 0), z + (grow if a < 4 else 0)) for a, z in SECTION]
    left = [(CX - a - (grow if a else 0), z + (grow if a < 4 else 0)) for a, z in SECTION[:-1]]
    return right + left[::-1]


def hoop(m, ring, y0, y1, tint):
    """Sweep the pointed-arch section along Y. The ring climbs the +X side first."""
    for (a, za), (b, zb) in zip(ring, ring[1:]):
        m.quad((a, y0, za), (a, y1, za), (b, y1, zb), (b, y0, zb), tint)


def rose(m, w, s, z, r):
    n = 24 if m.detail else 12

    def at(t, q, out):
        return w.pt(s + q * cos(t), z + q * sin(t), out)
    for i in range(n):
        a, b = tau * i / n, tau * (i + 1) / n
        m.tri(at(0, 0, .04), at(a, r, .04), at(b, r, .04), ROOM if i * 24 // n in (3, 4, 13, 20) else LEADED)
        m.quad(at(a, r, .07), at(a, r + .16, .07), at(b, r + .16, .07), at(b, r, .07), SHELL)
    # Plain radial bars around an empty centre. The pictorial glass is left out.
    for i in range(12):
        t = tau * (i + .5) / 12
        dx, dz, k = cos(t), sin(t), .055
        p = [(q * dx + j * dz, q * dz - j * dx) for q, j in ((.75, k), (r, k), (r, -k), (.75, -k))]
        m.quad(*[w.pt(s + a, z + b, .09) for a, b in p], GILT)
    if m.detail:
        for i in range(12):
            a, b = tau * (i + .5) / 12, tau * (i + 1.5) / 12
            m.quad(at(a, .7, .1), at(a, .81, .1), at(b, .81, .1), at(b, .7, .1), GILT)


def chapel(m):
    ring = shell_ring()
    hoop(m, ring, CY0, CY1, SHELL)
    for y, tint, s in ((CY0 + .45, STONE, 1), (CY1 - .35, STUCCO, -1)):
        for (a, za), (b, zb) in zip(ring, ring[1:]):
            p = [(CX, y, 0), (a, y, za), (b, y, zb)]
            m.tri(*(p if s > 0 else p[::-1]), tint)
    # The shell projects past both gables, so its underside shows.
    for y0, y1 in ((CY0, CY0 + .45), (CY1 - .35, CY1)):
        for (a, za), (b, zb) in zip(ring, ring[1:]):
            m.quad((b, y0, zb), (b, y1, zb), (a, y1, za), (a, y0, za), SOFFIT)
    ribs = [CY0 + .15] + [CY0 + 25.2 * i / 6 for i in range(1, 6)] + [CY1 - .15]
    outer = shell_ring(.07)
    for y in ribs:
        hoop(m, outer[1:-1], y - .15, y + .15, SEAM)
    for side in (-1, 1):
        a, z = CX + side * .22, 11.2 - .22 * .65 + .08
        p = [(CX, CY0, 11.28), (a, CY0, z), (a, CY1, z), (CX, CY1, 11.28)]
        m.quad(*(p if side > 0 else p[::-1]), SEAM)
    rose(m, m.wall((CX - 4.4, CY0 + .45), (CX + 4.4, CY0 + .45)), 4.4, 6.9, 1.95)
    rose(m, m.wall((CX + 4.4, CY1 - .35), (CX - 4.4, CY1 - .35)), 4.4, 6.9, 1.95)
    m.box(CX, CY0 - .1, 0, 9.6, 1.0, .75, GREY, bottom=False)
    if m.detail:
        for i in range(8):
            m.dome(CX - 4.1 + 1.17 * i, CY0 - .1, .72, .42, .4 + .1 * (i % 3), "5d7345", 7, 2)
    m.light(CX, CY0 - 1.2, 2.2, 5, "ffcf95")


def block(m, x0, y0, x1, y1, z, tint, rim=.0, deck=GRAVEL):
    """A flat roof with a real parapet when rim is set."""
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.sides(ring, 0, ring, z + rim, tint)
    if rim:
        t = .28
        inner = [(x0 + t, y0 + t), (x1 - t, y0 + t), (x1 - t, y1 - t), (x0 + t, y1 - t)]
        m.sides(ring, z + rim, inner, z + rim, SEAM)
        for (a, b), (c, d) in zip(inner, inner[1:] + inner[:1]):
            m.quad((c, d, z), (a, b, z), (a, b, z + rim), (c, d, z + rim), tint)
        m.cap(inner, z, deck)
    else:
        m.cap(ring, z, deck)


def education(m):
    x0, x1, y0, y1 = -34.65, -16.6, -34.4, -7.4
    block(m, x0, y0, x1, y1, 10.1, PALE, .34)
    # The lower part of the south range and the taller stair block at its west end.
    block(m, x0, y1, -25.5, -4.45, 10.1, PALE, .34)
    block(m, -25.5, y1, -15.9, -4.45, 12.6, PALE, .86)
    m.box(-31.6, -7.0, 10.1, 1.5, 1.3, 1.85, metal("b3b3ae"), bottom=False)
    m.box(-30.2, -7.2, 10.1, 1.3, .7, 1.0, metal("b3b3ae"), bottom=False)
    for x, y in ((-29.6, -30), (-28.2, -22.6), (-29.4, -17), (-26.2, -13.1)):
        m.column(x, y, 10.1, .3, .75, metal("a5a49e"), 8)
    south = m.wall((-15.9, -4.45), (x0, -4.45))
    for z in (6.2, 8.9):
        south.panel(5.5, z, 1.0, 1.75, ROOM if z > 8 else PANE, .04)
    south.panel(5.5, 0, 1.1, 2.4, PANE, .04)
    if m.detail:
        south.panel(5.5, 7.95, 1.0, .95, GREY, .03)
        south.panel(south.length / 2, 3.35, south.length, .06, "aaa498", .02)
    # Bay spacing on the three less visible sides is estimated.
    west = m.wall((x1, y0), (x1, y1))
    for f, z in enumerate((.7, 4.0, 7.2)):
        for i in range(7):
            s = 6.9 + 2.12 * i
            west.panel(s, z, 1.55, 1.9, ROOM if (i * 5 + f * 3) % 8 == 0 else PANE, .04)
    north = m.wall((x0, y0), (x1, y0))
    for i in range(6):
        north.panel(2.1 + 2.77 * i, .5, 2.2, 2.4, ROOM if i in (1, 4) else PANE, .04)
        if m.detail:
            north.panel(2.1 + 2.77 * i, .5, .08, 2.4, WHITE, .07)
    north.box(north.length / 2, 3.1, north.length, .7, .22, GREY, .3)
    east = m.wall((x0, -4.45), (x0, y0))
    for i in range(3):
        for f, z in enumerate((2.6, 5.7, 7.9)):
            east.panel(5 + 10 * i, z, 1.0, 1.6, ROOM if (i, f) in ((0, 1), (2, 2)) else PANE, .04)
    if m.detail:
        for w in (north, east):
            w.panel(w.length / 2, 3.45, w.length, .06, "aaa498", .02)


def low_roofs(m):
    def flat(x0, y0, x1, y1, z, tint=GREY, deck=GRAVEL):
        m.box((x0 + x1) / 2, (y0 + y1) / 2, 0, x1 - x0, y1 - y0, z, tint, top=deck, bottom=False)
    flat(-10.5, -8.6, WX0, 9.5, 3.86)
    flat(2.3, -16.8, WX0, -8.6, 3.86)
    flat(.1, -16.8, 2.3, -8.6, 3.12)
    flat(.1, -34.0, 7.65, -16.8, 3.2)
    flat(-16.6, -34.3, -8.4, -28.3, 3.1)
    flat(-16.6, -13.0, -8.4, -8.6, 3.1)
    flat(-15.9, -8.6, -10.5, -4.5, 3.1)
    # Front of the link between chapel and tower: a tall window beside a plain pier.
    w = m.wall((.1, -34.0), (7.65, -34.0))
    w.panel(1.4, .6, 1.8, 2.3, STONE, .03)
    for i in range(3):
        w.panel(3.0 + 1.05 * i, .9, .95, 1.9, ROOM if i == 1 else PANE, .04)
    w.box(3.8, 2.95, 7.5, .5, .34, FASCIA, .1)
    # Covered walk behind the tower, with slender posts.
    w = m.wall((7.65, -16.8), (WX0, -16.8))
    w.panel(3.9, .1, 7.5, 3.1, PANE, .03)
    w.panel(5.4, .1, 1.7, 2.6, ROOM, .06)
    w.box(3.9, 3.4, 7.9, 2.4, .46, FASCIA, .9)
    for i in range(4):
        m.box(*w.xy(.7 + 2.2 * i, 1.9), 0, .12, .12, 3.4, WHITE, bottom=False)
    m.light(*w.xy(4, 1.5), 2.9, 5, "ffcf95")
    # North link, courtyard fronts and the wall over the south court.
    w = m.wall((-16.6, -34.3), (-8.8, -34.3))
    for i in range(4):
        w.panel(1.2 + 1.8 * i, .4, 1.5, 2.2, ROOM if i == 2 else PANE, .04)
    for a, b, n in (((-8.4, -28.3), (-16.6, -28.3), 4), ((-16.6, -13.0), (-8.4, -13.0), 4),
                    ((5.0, 9.5), (-10.5, 9.5), 7)):
        w = m.wall(a, b)
        for i in range(n):
            w.panel(w.length * (i + .5) / n, .3, w.length / n - .4, 2.4, ROOM if i == n // 2 else PANE, .04)
    # Skylights and vents along the hinge between the roofs.
    for x, y, z, a in ((3.2, -11.2, 3.86, 1.2), (4.6, -9.4, 3.86, 1.1), (-3.2, -6.9, 3.86, .7), (-9.4, -9.4, 3.1, .8),
                       (-11.7, -9.9, 3.1, .8), (-14.0, -10.3, 3.1, .8)):
        m.box(x, y, z, a, a, .6, metal("c3c2bb"), bottom=False)
    # The planted deck by Madison Street, and the vent enclosure beside it.
    flat(-10.5, 19.3, WX0, 33.3, 3.95, GREY, LAWN)
    flat(5.0, 9.5, WX0, 19.3, 3.95, GREY, LAWN)
    flat(-14.0, 10.4, -7.9, 18.6, 3.98, GREY, GRAVEL)
    for i in range(4):
        m.box(-12.3, 11.7 + 1.9 * i, 3.98, 2.3, 1.3, .12, "45494a", bottom=False)
    w = m.wall((WX0, 33.3), (-10.5, 33.3))
    for i in range(4):
        w.box(3.4 + 6.4 * i, 0, .5, .4, 3.95, SOFFIT, .1)


def grounds(m):
    def paved(x0, y0, x1, y1, tint, z=.05):
        m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), tint)
    paved(7.7, -34.9, 40, WY0 + 1.3, PAVING)
    paved(36.05, WY0 + 1.3, 40, 33.2, PAVING)
    paved(-16.6, -28.3, -8.4, -13, PAVING)
    paved(-10.5, 9.5, 5, 19.3, PAVING)
    if m.detail:
        for i in range(1, 6):
            paved(13.0, -34.8 + 2.7 * i, 39.9, -34.74 + 2.7 * i, JOINT, .08)
    # Terrace railing, open where the broad steps come up from Spring Street.
    for a, b in (((13.4, -34.8), (17.4, -34.8)), ((30.6, -34.8), (39.9, -34.8)), ((39.9, -34.8), (39.9, 33.0))):
        w = m.wall(a, b)
        n = max(2, round(w.length / 2.6))
        m.beam(w.pt(0, 1.05), w.pt(w.length, 1.05), .045, IRON, 4)
        for i in range(n + 1):
            m.beam(w.pt(w.length * i / n, 0), w.pt(w.length * i / n, 1.05), .04, IRON, 4)
        if m.detail:
            m.beam(w.pt(0, .16), w.pt(w.length, .16), .03, IRON, 4)
            for i in range(round(w.length / .42)):
                m.wire(w.pt(.42 * i, .16), w.pt(.42 * i, 1.05), .014, IRON)
    # Planters and three flagpoles on the west side of the entrance.
    for x, y in ((35.2, -29.4), (37.2, -27.6), (35.6, -26.2)):
        m.box(x, y, 0, 1.5, 1.5, .55, CONCRETE, bottom=False)
        m.dome(x, y, .5, .6, .6, "5d7345", 7, 2)
    for x, cloth in ((32.4, "a8423f"), (35.0, "e6e4dd"), (37.6, "3d7a58")):
        m.beam((x, -32.8, 0), (x, -32.8, 10.6), .09, metal("8a6a60"), 6, .05)
        m.dome(x, -32.8, 10.55, .16, .2, metal("8c8c88"), 6, 2)
        p = [(x + .06, -32.8, 8.7), (x + 1.55, -32.5, 8.5), (x + 1.55, -32.5, 9.7), (x + .06, -32.8, 10.0)]
        m.quad(*p, cloth)
        m.quad(*p[::-1], cloth)
    # Trees with crown heights from the lidar.
    for x, y, z, h in ((7.2, 14.8, 3.95, 5.0), (-5.8, 20.4, 3.95, 4.7), (2.4, 30.4, 3.95, 9.4),
                       (-3.4, 30.9, 3.95, 9.8), (7.6, 30.8, 3.95, 8.4)):
        m.tree(x, y, z, h)


def build(m):
    sanctuary(m)
    aisles(m)
    tower(m)
    chapel(m)
    education(m)
    low_roofs(m)
    grounds(m)
