"""The Pure Spirits still houses, Distillery District, Toronto.

Local X runs south along Trinity Street, which lies on the negative Y side.
Plan extents follow the city's massing record. Heights within it are estimates.
"""
from math import cos, pi, sin, tau
from art import ashlar, brick, glass, metal, standing_seam, warm, window

FRONT, WALL, BACK, REAR = -7.6, -7.12, 2.2, 7.6
NORTH, STILL, MASH, SOUTH = -13.95, -9.15, 7.45, 13.99
LOFT_SOUTH = 13.65

PLACE = dict(
    name="Pure Spirits Building",
    at=[-79.3592678, 43.6501864],
    angle=-72.56,
    group="attraction",
    view=[-1.2, -2, 7.6, 20.05, 59, 104],
    detail=60,
    replace=[[(NORTH, FRONT), (SOUTH, FRONT), (SOUTH, 1.6), (LOFT_SOUTH, 1.6),
              (LOFT_SOUTH, REAR), (NORTH, REAR)]],
    lot=dict(ground=[(-14.95, -8.6), (14.04, -8.6), (14.04, 7.65), (-14.95, 7.65)],
             surface="plaza"),
)

BRICK = brick("a4553f")
DEEP = brick("8d4635")
PALE = brick("b96a50")
STONE = ashlar("c9bda6")
GREEN = metal("35584b")
DARK = metal("284539")
IRON = metal("23342e")
SEAM = standing_seam("4a7566")
CLAD = standing_seam("3f5358")
ROOF = "a6a69c"
FLAT = "8d9089"
DECK = "a58d6f"
PANE = glass("4a5f69")
LIT = window("d6b98a")
SOFT = warm("c4a57c")

PIERS = (-13.45, -9.15, -3.62, 1.91, 7.0)
PIER = 1.0
BAYS = [(a + PIER / 2, b - PIER / 2) for a, b in zip(PIERS, PIERS[1:])]
FLOORS = ((.35, 4.55, 1.75), (5.75, 4.75, 1.9), (10.95, 3.45, 0))
# Occupied panes, by (bay, floor). Each number is one of the four leaves.
ROOMS = {(0, 0): (1, 2), (1, 1): (0, 1, 2), (2, 0): (1, 2, 3), (3, 0): (1,),
         (3, 2): (1, 2), (0, 2): (2,), (2, 1): (3,)}


def glazing(m, w, a, b, z, h, transom, rooms):
    """A timber screen: narrow outer leaves, a central pair and a transom."""
    width = b - a
    w.panel((a + b) / 2, z, width, h, GREEN, .02)
    cuts = [0, .2, .5, .8, 1]
    sill = .85
    top = h - .16
    split = top - transom if transom else top
    if not m.detail:
        w.panel((a + b) / 2, z + sill, width - .25, top - sill, PANE, .06)
        for i in rooms:
            s, e = a + width * cuts[i] + .08, a + width * cuts[i + 1] - .08
            w.panel((s + e) / 2, z + sill + .05, e - s, split - sill - .1, LIT, .12)
        w.panel((a + b) / 2, z + sill - .4, width, .4, GREEN, .1)
        if transom:
            w.panel((a + b) / 2, z + split - .08, width, .18, GREEN, .16)
        return
    for i in range(4):
        s, e = a + width * cuts[i] + .085, a + width * cuts[i + 1] - .085
        c, span = (s + e) / 2, e - s
        w.panel(c, z + .15, span, sill - .32, DARK, .05)
        w.panel(c, z + sill, span, split - sill - .08, LIT if i in rooms else PANE, .05)
        if transom:
            w.panel(c, z + split + .1, span, transom - .1, PANE, .05)
        if i in (1, 2):
            w.panel(c, z + sill, .045, split - sill - .08, GREEN, .08)
        for k in (1, 2):
            w.panel(c, z + sill + (split - sill) * k / 3, span, .045, GREEN, .08)
        if transom:
            w.panel(c, z + split + .1 + (transom - .1) / 2, span, .045, GREEN, .08)
            if i in (1, 2):
                w.panel(c, z + split + .1, .045, transom - .1, GREEN, .08)
    for t in cuts[1:-1]:
        w.box(a + width * t, z, .13, .16, h, GREEN, .05)
    if transom:
        w.box((a + b) / 2, z + split - .08, width, .22, .17, GREEN, .06)


def arch(m, w, s, z, width, h, ring=.32, door=False, light=False):
    """Round-headed opening with a brick hood and timber bars."""
    n = 14 if m.detail else 6
    pane = SOFT if light else PANE
    w.arch(s, z, width + ring * 2, h + ring, PALE, .03, n)
    w.arch(s, z, width, h, GREEN, .07, n)
    spring = z + h - width / 2
    if not m.detail:
        w.arch(s, z + (.9 if door else .15), width - .24, h - (1.02 if door else .27), pane, .11, n)
        return
    w.arch(s, spring + .04, width - .24, width / 2 - .16, pane, .11, n)
    leaves = 2 if width > 1.4 else 1
    for i in range(leaves):
        span = (width - .24) / leaves
        c = s + (i - (leaves - 1) / 2) * span
        low = .9 if door else .12
        w.panel(c, z + low, span - .1, spring - z - low - .08, pane, .11)
        w.panel(c, z + low, .04, spring - z - low - .08, GREEN, .14)
        w.panel(c, z + low + (spring - z - low) * .5, span - .1, .045, GREEN, .14)
        if door:
            w.panel(c, z + .12, span - .22, .62, DARK, .11)
    if width > 1.4:
        r = width / 2 - .12
        for k in (1, 2, 3):
            t = pi * k / 4
            m.beam(w.pt(s, spring, .14), w.pt(s + r * cos(t), spring + r * sin(t), .14), .025, GREEN, 4)


def sash(m, w, s, z, width, h, light=False, hood=True):
    w.panel(s, z, width, h, GREEN, .04)
    w.panel(s, z + .1, width - .2, h - .2, SOFT if light else PANE, .08)
    if m.detail:
        w.panel(s, z + h / 2, width - .2, .07, GREEN, .11)
        w.panel(s, z + .1, .05, h - .2, GREEN, .11)
        w.box(s, z - .15, width + .3, .24, .15, STONE, .08)
        if hood:
            w.box(s, z + h, width + .3, .16, .25, PALE, .04)


def shells(m):
    # Four still houses, the loft behind and the single-storey mash tun room.
    m.prism([(NORTH, WALL), (STILL, WALL), (STILL, BACK), (NORTH, BACK)], 0, 14.35, BRICK, cap=FLAT)
    m.prism([(STILL, WALL), (MASH, WALL), (MASH, BACK), (STILL, BACK)], 0, 14.65, BRICK, cap=False)
    m.prism([(MASH, 1.6), (LOFT_SOUTH, 1.6), (LOFT_SOUTH, REAR), (NORTH, REAR), (NORTH, BACK), (MASH, BACK)],
            0, 13.2, BRICK, cap=FLAT)
    m.prism([(MASH, FRONT), (SOUTH, FRONT), (SOUTH, 1.6), (MASH, 1.6)], 0, 5.75, BRICK, cap=ROOF)


def front(m):
    w = m.wall((NORTH, WALL), (MASH, WALL))
    for i, (a, b) in enumerate(BAYS):
        a, b = a - NORTH, b - NORTH
        for j, (z, h, transom) in enumerate(FLOORS):
            glazing(m, w, a, b, z, h, transom, ROOMS.get((i, j), ()))
        c, width = (a + b) / 2, b - a
        w.box(c, 0, width, .4, .35, STONE, .2)
        w.box(c, 4.9, width, .34, .85, GREEN, .17)
        w.box(c, 10.5, width, .3, .45, GREEN, .15)
        w.box(c, 14.4, width, .5, .28, GREEN, .25)
        if m.detail:
            w.box(c, 10.42, width, .44, .1, DARK, .22)
            w.box(c, 10.88, width, .42, .1, DARK, .21)
            # Small guard rails across the central leaves of the top floor.
            for z in (11.45, 11.85):
                w.box(c, z, width * .6, .06, .06, IRON, .24)
    for i, x in enumerate(PIERS):
        tall = i > 0
        depth = WALL - FRONT + .06
        y = FRONT + depth / 2
        top = 17.85 if tall else 14.75
        m.box(x, y, .85, PIER, depth, top - .85, BRICK, top=False, bottom=False)
        m.box(x, y - .05, 0, PIER + .12, depth + .1, .85, STONE, bottom=False)
        # Brick chimneylike heads, with a corbel and a blunt stone cap.
        m.box(x, y - .03, 14.3, PIER + .2, depth + .06, .24, DEEP)
        m.box(x, y, top, PIER + .16, depth + .12, .45, DEEP)
        m.box(x, y, top + .45, PIER + .38, depth + .34, .3, STONE)


def mansard(m):
    """Three green slopes between brick fire walls, each with one dormer."""
    walls = (STILL + .18, -3.62, 1.91, MASH - .18)
    for x in walls:
        m.box(x, (WALL + BACK) / 2, 14.65, .36, BACK - WALL, 3.45, BRICK, top=DEEP, bottom=False)
    for i, (l, r) in enumerate(zip(walls, walls[1:])):
        a, b = l + .18, r - .18
        c = (a + b) / 2
        low, high = WALL - .02, WALL + .85
        m.quad((a, low, 14.65), (b, low, 14.65), (b, high, 17.3), (a, high, 17.3), SEAM)
        m.box(c, high + .02, 17.3, b - a, .44, .42, GREEN)
        m.quad((a, high, 17.45), (b, high, 17.45), (b, BACK, 17.25), (a, BACK, 17.25), ROOF)
        m.box(c, BACK - .15, 14.65, b - a, .3, 3.15, BRICK, top=DEEP, bottom=False)
        # Upright dormer casement.
        m.box(c, WALL + .38, 14.85, 2.15, .96, 2.15, GREEN, bottom=False)
        m.box(c, WALL + .33, 17.0, 2.5, 1.12, .16, DARK)
        d = m.wall((c - 1.075, WALL - .1), (c + 1.075, WALL - .1))
        for k, s in enumerate((.6, 1.55)):
            d.panel(s, 15.12, .72, 1.7, SOFT if (i, k) in ((0, 1), (2, 0)) else PANE, .04)
            if m.detail:
                d.panel(s, 15.12, .04, 1.7, GREEN, .07)
                for t in (1, 2):
                    d.panel(s, 15.12 + 1.7 * t / 3, .72, .04, GREEN, .07)
        # One small round roof vent per house.
        n = 10 if m.detail else 5
        m.column(c, -2.2, 17.3, .2, .5, metal("8b9290"), n)
        m.column(c, -2.2, 17.8, .32, .14, metal("a4aaa7"), n)


def north_house(m):
    """Building 53: a lower flat roof with a metal stair hood at the rear."""
    a, b = NORTH, STILL
    m.box(a + .17, (WALL + BACK) / 2, 14.35, .34, BACK - WALL, .5, BRICK, top=GREEN, bottom=False)
    m.box((a + b) / 2 + .17, WALL + .15, 14.35, b - a - .34, .3, .5, BRICK, top=GREEN, bottom=False)
    s, n = a + .4, b
    f, r = -2.5, BACK
    # A low side to the north rises against the neighboring fire wall.
    m.quad((s, f, 14.95), (n, f, 17.0), (n, r, 17.0), (s, r, 14.95), SEAM)
    m.quad((s, f, 14.35), (n, f, 14.35), (n, f, 17.0), (s, f, 14.95), CLAD)
    m.quad((n, r, 14.35), (s, r, 14.35), (s, r, 14.95), (n, r, 17.0), CLAD)
    m.quad((s, r, 14.35), (s, f, 14.35), (s, f, 14.95), (s, r, 14.95), CLAD)
    x, z = (s + n) / 2, 15.975
    e = 2.05 / (n - s)
    m.quad(*[(x + u, v, z + u * e + .07) for u, v in ((-.6, -.75), (.6, -.75), (.6, .45), (-.6, .45))], glass("51656f"))
    # Compact mechanical units on the open front half.
    for u, v, w, d, h in ((-12.55, -5.4, .95, .9, .85), (-10.65, -4.4, .8, 1.1, .7), (-11.7, -3.5, .6, .6, 1.0)):
        m.box(u, v, 14.35, w, d, h, metal("959b98"), bottom=False)

    # Tall inset brick panel and corbel table on the exposed north side.
    w = m.wall((NORTH, REAR), (NORTH, FRONT + .06))
    end = w.length
    m.box(NORTH + .04, (WALL + BACK) / 2, 0, .3, BACK - WALL, .8, STONE, bottom=False)
    for s in (5.4 + .38, end - .5):
        w.box(s, .8, .76 if s < 9 else .96, .14, 13.55, BRICK, .07)
    w.box(10.0, 12.95, 8.6, .14, .3, DEEP, .07)
    w.box(10.0, 14.05, 9.6, .22, .3, DEEP, .11)
    if m.detail:
        for s in (8.05, 12.0):
            w.panel(s, 13.36, 3.5, .52, DEEP, .03)
        for i in range(17):
            w.box(6.35 + i * .46, 12.77, .2, .12, .18, DEEP, .06)
    # Side door near the back of the still house.
    w.panel(7.1, .15, 1.7, 2.55, GREEN, .16)
    w.panel(6.72, .85, .56, 1.6, SOFT, .2)
    w.panel(7.48, .85, .56, 1.6, PANE, .2)
    w.box(7.1, 2.7, 2.0, .5, .16, DARK, .25)
    # The loft has a carriage arch and one tall segmental opening above.
    arch(m, w, 2.65, .1, 2.1, 4.6, .34, True)
    sash(m, w, 2.65, 7.1, 1.55, 3.0)
    w.box(2.7, 12.95, 5.4, .16, .28, DEEP, .08)


def mash_tun(m):
    w = m.wall((MASH + .06, FRONT), (SOUTH, FRONT))
    c = w.length / 2 + .15
    w.box(w.length / 2, 0, w.length, .14, .8, STONE, .07)
    arch(m, w, c, .1, 2.15, 4.15, .34, True, True)
    for s in (c - 2.15, c + 2.15):
        arch(m, w, s, 1.0, 1.0, 2.75, .24)
        if m.detail:
            w.box(s, .85, 1.35, .26, .16, STONE, .1)
    w.box(w.length / 2, 5.55, w.length, .46, .3, GREEN, .1)
    if m.detail:
        w.box(w.length / 2, 5.3, w.length, .14, .25, DEEP, .07)
        w.box(.3, .1, .12, .14, 5.4, GREEN, .1)
    m.box((MASH + SOUTH) / 2, 1.1, 5.75, 1.3, .8, .55, metal("959b98"), bottom=False)


def balcony(m):
    """One continuous wrought-iron balcony, with an original scroll pattern."""
    a, b, y = NORTH - .05, MASH + .08, FRONT - .78
    z = 5.42
    m.box((a + b) / 2, (y + FRONT + .06) / 2, z, b - a, FRONT + .06 - y, .16, DARK)
    ends = [(a + .04, FRONT), (a + .04, y + .05), (b - .04, y + .05), (b - .04, FRONT)]
    for h, r in ((.98, .035), (.2, .025)):
        m.rail([(*p, z + .16 + h) for p in ends], r, IRON, 4 if m.detail else 3)
    n = 28
    step = (b - a - .08) / n
    for i in range(n + 1):
        if m.detail or i % 4 == 0:
            x = a + .04 + i * step
            m.beam((x, y + .05, z + .16), (x, y + .05, z + 1.14), .022, IRON, 3)
    if m.detail:
        for i in range(n):
            x = a + .04 + (i + .5) * step
            mid = z + .75
            ring = [(x + .25 * cos(tau * k / 8), y + .05, mid + .25 * sin(tau * k / 8)) for k in range(8)]
            m.rail(ring, .017, IRON, 3, True)
            for q in (-1, 1):
                m.beam((x + q * step * .48, y + .05, z + .37), (x + q * .18, y + .05, mid - .18), .015, IRON, 3)
                m.beam((x + q * step * .48, y + .05, z + 1.12), (x + q * .18, y + .05, mid + .18), .015, IRON, 3)
    for x in PIERS:
        for q in (-.36, .36):
            if m.detail:
                m.beam((x + q, y + .12, z), (x + q, FRONT, z - .72), .045, IRON, 4)
    # Quiet downlights under the balcony.
    for x in (-11.3, -.85, 4.45):
        m.light(x, FRONT - .3, 3.6, 2.6, "ffc98d")


def loft(m):
    """Metal-clad rear face, roof terrace and the projecting lift nib."""
    m.box(-.15, 4.95, 13.2, 14.2, 4.5, .1, DECK, bottom=False)
    for x, w in ((-10.7, 6.1), (10.35, 6.2)):
        m.box(x, 5, 13.2, w, 4.8, .04, ROOF, bottom=False)
    m.box((NORTH + LOFT_SOUTH) / 2, REAR + .04, 3.9, LOFT_SOUTH - NORTH, .1, 9.2, CLAD)
    m.box((NORTH + LOFT_SOUTH) / 2, REAR + .02, 13.1, LOFT_SOUTH - NORTH, .3, .22, GREEN)
    m.box(1.16, 8.3, 6.7, 4.8, 1.2, 4.6, CLAD, top=GREEN)
    w = m.wall((LOFT_SOUTH, REAR + .09), (NORTH, REAR + .09))
    for i, x in enumerate((11.2, 6.7, -3.0, -7.0, -11.4)):
        sash(m, w, LOFT_SOUTH - x, 8.6, .95, 2.2, i in (1, 3), False)
    # Three glazed doors open from the upper rooms to the terrace.
    d = m.wall((MASH, BACK), (STILL, BACK))
    for i in range(3):
        s = 2.75 + 5.53 * i
        d.panel(s, 13.32, 2.5, 2.5, GREEN, .04)
        for k in range(3):
            d.panel(s + (k - 1) * .78, 13.6, .64, 2.0, SOFT if (i, k) in ((0, 1), (2, 0)) else PANE, .08)
        d.box(s, 15.82, 2.8, .16, .2, DEEP, .05)
    # Terrace guard: slim rails, no glass sheet.
    path = [(-7.2, 2.45), (-7.2, 7.1), (13.2, 7.1), (13.2, 2.3)]
    for h in ((.35, .7, 1.08) if m.detail else (1.08,)):
        m.rail([(*p, 13.24 + h) for p in path], .03, IRON, 4 if m.detail else 3)
    for i in range(14):
        if m.detail or i % 3 == 0:
            x = -7.2 + 20.4 * i / 13
            m.beam((x, 7.1, 13.24), (x, 7.1, 14.32), .03, IRON, 4 if m.detail else 3)
    if m.detail:
        for x, y, w, h in ((-5.3, 5.9, 1.9, .6), (-1.6, 4.2, .9, .45), (.6, 5.9, 2.2, .6), (4.4, 5.8, 1.8, .6)):
            m.box(x, y, 13.3, w, .8, h, "4c4e4c", bottom=False)


def build(m):
    shells(m)
    front(m)
    mansard(m)
    north_house(m)
    mash_tun(m)
    balcony(m)
    loft(m)
