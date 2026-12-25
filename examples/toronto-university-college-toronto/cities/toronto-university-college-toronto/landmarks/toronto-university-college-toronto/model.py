"""University College, Toronto, 1859, with the 1964 Laidlaw Wing.

The origin is the centre of the entrance tower. The front lawn is on the
negative Y side. The wing outlines, ridge lines and roof heights follow the
City's massing record. Eaves, openings and ornament are estimates.
"""
from math import cos, pi, radians, sin, tau
from zlib import crc32

from art import (ashlar, brick, circle, glass, metal, pavers, rectangle,
                 shingle, standing_seam, warm)

PLACE = dict(
    name="University College",
    at=[-79.39551086, 43.66258358],
    angle=16.5,
    group="attraction",
    view=[-10, 27, 8, 18.2, 57, -4],
    detail=90,
    replace=[
        [[-33.1, -4.4], [-9.8, -4.4], [-9.8, -5.2], [9.8, -5.2], [9.8, -4.4], [45.4, -4.4], [45.4, 6.4],
         [48.1, 8.4], [48.1, 11.6], [43.3, 14], [43.3, 47], [41.2, 47], [41.2, 74.1], [28, 74.1], [28, 82.3],
         [-30.4, 81.6], [-30.4, 59.6], [23.4, 59.6], [23.4, 47], [24.2, 26], [31.9, 22], [31.9, 13.7],
         [9.6, 13.7], [7.3, 18.8], [-8.5, 18.3], [-8.5, 13.7], [-33.1, 13.7]],
        [[-48.4, -7.1], [-44.6, -7.1], [-44.6, -4.6], [-33.1, -4.6], [-33.1, 13.7], [-34.9, 13.7], [-34.9, 68],
         [-34.4, 80], [-54.5, 82], [-58.3, 88.7], [-77.4, 88.7], [-78.8, 76], [-77.7, 71.7], [-54.5, 68],
         [-50.5, 68], [-50.5, 55.5], [-49.1, 55.5], [-49.1, 22.6], [-46.3, 22.6], [-48.1, 10.7], [-63, 10.7],
         [-63, 1.2], [-70.8, -5], [-70.8, -9], [-67, -13.7], [-59, -13.7], [-54.9, -7.1]],
    ],
    lot=dict(
        ground=[[-66, -16.6], [-59, -16.6], [-52, -10.5], [49, -10.5], [50, 14], [45.5, 17], [45.5, 48.5],
                [43, 52], [43, 76], [30, 76], [30, 84], [-32.5, 83.5], [-53, 83.5], [-57, 90.4], [-80.5, 90.4],
                [-80.5, 70], [-56.5, 66.5], [-52, 54], [-51, 21], [-50, 13], [-65, 13], [-73, 2], [-73, -11]],
        surface="lawn",
    ),
)

STONE = ashlar("91887a")            # dark weathered sandstone
DARK = ashlar("756d62")
TRIM = ashlar("cbb891")             # pale carved dressings
BUFF = brick("b5a68a")              # yellow brick of the courtyard sides
PALE = ashlar("d8cfba")             # 1964 wing
SLATE = shingle("8e9390")
PLUM = shingle("8c747a")
SPIRE = shingle("949a96")
COPPER = standing_seam("7fa796")
DECK = "a39c90"
IRON = metal("33363a")
PANE = glass("3a444d")
LAMP = warm("3a444d")
LOUVRE = "b9b1a0"
SASH = "ece5d3"
WOOD = "6a4634"
TIMBER = "cfc6b2"
WALK = pavers("a59c8e")

BANDS = ((0, .2, SLATE), (.2, .34, PLUM), (.34, .56, SLATE), (.56, .7, PLUM), (.7, 1, SLATE))
PLAIN = ((0, 1, SLATE),)


def lamp(w, s, z):
    """The same occupied rooms in both versions."""
    x, y = w.xy(s)
    return LAMP if crc32(f"{x:.0f}/{y:.0f}/{z:.0f}".encode()) % 100 < 21 else PANE


def win(m, w, s, z, width, h, trim=TRIM, pane=None, sash=True, out=0.):
    """Round-headed window with a carved surround."""
    pane = pane or lamp(w, s, z)
    if not m.detail:
        w.panel(s, z, width, h * .94, pane, .1 + out)
        return
    w.arch(s, z - .22, width + .56, h + .5, trim, .05 + out, 5)
    w.arch(s, z, width, h, pane, .1 + out, 5)
    if sash:
        w.panel(s, z + h * .47, width, .09, SASH, .13 + out)


def group(m, w, s, z, n, width, h, gap=.42, **kw):
    for i in range(n):
        win(m, w, s + (i - (n - 1) / 2) * (width + gap), z, width, h, **kw)


def course(w, z, h=.3, tint=TRIM, out=.09):
    w.panel(w.length / 2, z, w.length, h, tint, out)


def slope(m, a, b, c, d, bands=PLAIN):
    """A roof plane, eave a-b and ridge c-d, in slate courses of two colours."""
    def mix(p, q, t):
        return tuple(u + (v - u) * t for u, v in zip(p, q))
    for t, u, tint in bands:
        m.quad(mix(a, d, t), mix(b, c, t), mix(b, c, u), mix(a, d, u), tint)


def hall(m, x0, y0, x1, y1, eave, top, axis="x", at=None, sides="SENW", tint=STONE, bands=PLAIN,
         over=.3, cope=True, tints=None):
    """A gabled range. `sides` lists the outside walls, which also get their gable."""
    long = axis == "x"
    at = at if at is not None else ((y0 + y1) / 2 if long else (x0 + x1) / 2)
    tints = tints or {}
    paths = dict(S=((x0, y0), (x1, y0)), E=((x1, y0), (x1, y1)), N=((x1, y1), (x0, y1)), W=((x0, y1), (x0, y0)))
    for key in sides:
        a, b = paths[key]
        wall = tints.get(key, tint)
        m.quad((*a, 0), (*b, 0), (*b, eave), (*a, eave), wall)
        if key in ("EW" if long else "SN"):
            peak = (a[0], at, top) if long else (at, a[1], top)
            m.tri((*a, eave), (*b, eave), peak, wall)
            if m.detail and cope:
                m.beam((*a, eave), peak, .2, TRIM, 4)
                m.beam((*b, eave), peak, .2, TRIM, 4)
        elif m.detail:
            course(m.wall(a, b), eave - .75, .4)
    low = eave - .15
    if long:
        slope(m, (x0, y0 - over, low), (x1, y0 - over, low), (x1, at, top), (x0, at, top), bands)
        slope(m, (x1, y1 + over, low), (x0, y1 + over, low), (x0, at, top), (x1, at, top), bands)
    else:
        slope(m, (x1 + over, y0, low), (x1 + over, y1, low), (at, y1, top), (at, y0, top), bands)
        slope(m, (x0 - over, y1, low), (x0 - over, y0, low), (at, y0, top), (at, y1, top), bands)


def spire(m, x, y, z, ring, top, tint=SPIRE, finial=1.3):
    tip = (x, y, top)
    for a, b in zip(ring, ring[1:] + ring[:1]):
        m.tri((*a, z), (*b, z), tip, tint)
    if finial:
        m.beam((x, y, top - .3), (x, y, top + finial), .09, IRON, 3)


def chimney(m, x, y, z, top, w=1.1, d=1.1, tint=STONE):
    m.box(x, y, z, w, d, top - z - .7, tint, top=False, bottom=False)
    m.box(x, y, top - .7, w + .35, d + .35, .7, DARK, bottom=False)


def tower(m):
    half, y = 4.95, 4.85
    m.box(0, 0, 0, 2 * half, 2 * y, 31.2, STONE, top=False, bottom=False)
    # Corbelled parapet with a sloped block at each corner.
    ring, lower = rectangle(0, 0, 10.4, 10.2), rectangle(0, 0, 9.95, 9.75)
    m.prism(lower, 30.6, 31.3, TRIM, cap=False, roof=ring)
    m.prism(ring, 31.3, 33.1, DARK, cap=False)
    m.cap(rectangle(0, 0, 10.4, 10.2), 32.5, DECK)
    for sx in (-1, 1):
        for sy in (-1, 1):
            if (sx, sy) != (1, 1):
                a = rectangle(sx * 4.05, sy * 3.95, 2.35, 2.35)
                m.prism(a, 31.2, 33.4, TRIM, cap=False)
                m.prism(a, 33.4, 34.1, DARK, roof=rectangle(sx * 4.05, sy * 3.95, 1.5, 1.5))
    # Corner buttresses, stepping in at the third stage.
    for sx in (-1, 1):
        m.box(sx * 4.3, -y - .15, 0, 1.7, .7, 19.6, STONE, top=TRIM, bottom=False)
        if m.detail:
            m.box(sx * 4.4, -y - .06, 19.6, 1.3, .4, 11, STONE, top=False, bottom=False)
    walls = m.walls(rectangle(0, 0, 2 * half, 2 * y))
    for i, w in enumerate(walls):
        s = w.length / 2
        group(m, w, s, 24.3, 3, 1.3, 3.5, .5, pane=LOUVRE, sash=False)
        course(w, 23.5, .3)
        if m.detail:
            course(w, 28.9, .25)
            course(w, 20.3, .35)
            for j in range(7):
                w.arch(s - 2.7 + j * .9, 21.2, .62, 1.35, TRIM, .05, 4)
            for j in range(11):
                w.panel(s - 4.25 + j * .85, 29.6, .42, .95, TRIM, .12)
    w = walls[0]
    s = w.length / 2
    w.arch(s, 10.7, 6, 8.1, TRIM, .05, 12 if m.detail else 5)
    if m.detail:
        w.arch(s, 11, 5, 7.3, STONE, .08, 12)
        w.arch(s, 11, 4.3, 6.7, TRIM, .11, 10)
        course(w, 10.2, .4, DARK)
    group(m, w, s, 11.4, 2, 1.45, 3.9, .5, trim=STONE, pane=LAMP, out=.1)
    # Stair turret. Its cone is the highest point of the college.
    n = 14 if m.detail else 8
    x, yy, r = 4.65, 4.45, 1.55
    m.column(x, yy, 17, r, 18.2, STONE, n, cap=False)
    m.column(x, yy, 35.2, r, .4, TRIM, n, upper=1.77, cap=False)
    m.column(x, yy, 35.6, 1.77, 6.5, DARK, n, upper=0)
    m.beam((x, yy, 41.9), (x, yy, 42.7), .07, IRON, 3)


def portal(m):
    y = -6.5
    n = 10 if m.detail else 5
    m.box(0, -5.7, 0, 6.6, 1.6, 5.6, TRIM, top=False, bottom=False)
    m.tri((-3.3, y, 5.6), (3.3, y, 5.6), (0, y, 9), TRIM)
    m.quad((3.5, y - .15, 5.5), (3.5, -4.8, 5.5), (0, -4.8, 9.15), (0, y - .15, 9.15), COPPER)
    m.quad((-3.5, -4.8, 5.5), (-3.5, y - .15, 5.5), (0, y - .15, 9.15), (0, -4.8, 9.15), COPPER)
    w = m.wall((-3.3, y), (3.3, y))
    for width, h, tint, out in ((5.4, 6.1, STONE, .04), (4.7, 5.6, TRIM, .08), (4, 5.1, STONE, .12),
                                (3.4, 4.6, TRIM, .16)) if m.detail else ((4.7, 5.6, STONE, .04),):
        w.arch(3.3, .3, width, h, tint, out, n)
    w.arch(3.3, .3, 2.3, 3.5, WOOD, .2, n)
    for sx in (-1, 1):
        m.box(sx * 4.05, -5.9, 0, 1.6, 1.9, 7, TRIM, top=False, bottom=False)
        spire(m, sx * 4.05, -5.9, 7, rectangle(sx * 4.05, -5.9, 1.9, 2.2), 8.2, COPPER, 0)
        if m.detail:
            m.wall((sx * 4.05 - .8, -6.85), (sx * 4.05 + .8, -6.85)).arch(.8, 4.4, .8, 1.9, STONE, .05, 5)
    for i in range(3 if m.detail else 1):
        m.box(0, -7.2 - .2 * i, 0, 6.4 + .5 * i, 1.5 + .4 * i, .36 - .12 * i, TRIM, bottom=False)
    m.light(0, -7.6, 3.4, 7, "ffc987")


def shoulders(m):
    """The raking bays on each side of the entrance tower."""
    for sx in (-1, 1):
        pts = [(sx * 9.7, 17.3), (sx * 4.9, 21.1)]
        a, b = sorted(pts)
        m.quad((a[0], -3.6, 0), (b[0], -3.6, 0), (b[0], -3.6, b[1]), (a[0], -3.6, a[1]), STONE)
        m.quad((a[0], -3.7, a[1]), (b[0], -3.7, b[1]), (b[0], 5, b[1]), (a[0], 5, a[1]), SLATE)
        side = [(sx * 9.7, -3.6, 0), (sx * 9.7, -.6, 0), (sx * 9.7, -.6, 17.3), (sx * 9.7, -3.6, 17.3)]
        m.quad(*(side if sx > 0 else [side[i] for i in (1, 0, 3, 2)]), STONE)
        m.beam((pts[0][0], -3.65, 17.2), (pts[1][0], -3.65, 21.0), .3, TRIM, 4 if m.detail else 3)
        w = m.wall((a[0], -3.6), (b[0], -3.6))
        s = 2.35 if sx < 0 else 2.45
        group(m, w, s, 6.6, 2, .8, 1.8, .3)
        win(m, w, s, 11.4, 1.1, 2.2)
        if m.detail:
            w.panel(2.4, 5.2, 4.8, .3, TRIM, .08)
            for j in range(6):
                x = a[0] + .5 + j * .75
                z = 17.3 + (9.7 - abs(x)) / 4.8 * 3.8
                w.panel(x - a[0], z - 1.3, .35, .75, TRIM, .1)
        chimney(m, sx * 8.4, 1.2, 17, 23.2, 1.3, 1.1)


def blind(m, w, s, lit=False):
    """Wide ground-floor arch around a pair of windows."""
    if m.detail:
        w.arch(s, 1.2, 5.6, 6.5, TRIM, .05, 10)
        w.arch(s, 1.2, 4.9, 6.1, DARK, .08, 10)
    for d in (-1.05, 1.05):
        pane = lamp(w, s + d, 1.5)
        if m.detail:
            w.arch(s + d, 1.4, 1.95, 3.8, TRIM, .11, 5)
            w.arch(s + d, 1.6, 1.4, 3.3, pane, .15, 5)
            w.panel(s + d, 3.2, 1.4, .1, SASH, .18)
        else:
            w.panel(s + d, 1.6, 1.4, 3.1, pane, .1)


def front(m):
    for sx in (-1, 1):
        x0, x1 = sorted((sx * 3.9, sx * 23.4))
        hall(m, x0, -.6, x1, 13.4, 17.3, 22.2, "x", 6.4, "SN", tints=dict(N=BUFF), bands=BANDS)
        # Where each roof stops at the lower cross roof behind the tower.
        e = [(sx * 3.9, -.6, 15), (sx * 3.9, 13.4, 15), (sx * 3.9, 13.4, 17.3), (sx * 3.9, 6.4, 22.2),
             (sx * 3.9, -.6, 17.3)]
        e = e if sx < 0 else e[::-1]
        for i in range(1, 4):
            m.tri(e[0], e[i], e[i + 1], STONE)
        w = m.wall((x0, -.6), (x1, -.6))
        for x, n in ((21, 2), (13.6, 3)):
            s = sx * x - x0
            blind(m, w, s)
            group(m, w, s, 11.1, n, 1.35, 3.1, .5)
        course(w, 8.4, .35)
        course(w, 10.3, .25)
        for j in range(22 if m.detail else 0):
            w.panel(.5 + j * .88, 16, .4, .6, TRIM, .12)
        w = m.wall((x1, 13.4), (x0, 13.4))
        for j in range(4):
            s = x1 - sx * (12.6 + 3 * j)
            win(m, w, s, 2.6, 1.4, 2.9)
            win(m, w, s, 9.6, 1.4, 3.1)
        pavilion(m, sx)
        a, b = sorted((sx * 9, sx * 24.5))
        cresting(m, [(a, 6.4), (b, 6.4)], 22.2, .55, 14)
    # Rear stair hall, which faces the quadrangle.
    m.quad((-3.9, 13.4, 15), (0, 5.1, 19.7), (-3.9, 5.1, 19.7), (-3.9, 13.4, 15), SLATE)
    m.quad((3.9, 13.4, 15), (3.9, 5.1, 19.7), (0, 5.1, 19.7), (3.9, 13.4, 15), SLATE)
    hall(m, -3.9, 5.1, 3.9, 18.3, 15, 19.7, "y", 0, "ENW", BUFF)
    w = m.wall((3.9, 18.3), (-3.9, 18.3))
    group(m, w, 3.9, 1.6, 2, 1.2, 3.3)
    group(m, w, 3.9, 7.1, 3, 1.15, 2.4, 1.2)
    w.arch(3.9, 11.9, 3, 4.2, TRIM, .05, 8 if m.detail else 4)
    w.arch(3.9, 12.5, 1.9, 2.8, LAMP, .1, 8 if m.detail else 4)
    # Lift shaft of the 2018 restoration, a turret and a small porch.
    m.box(-6.95, 16.4, 0, 3.1, 2.7, 20.3, "d8d4ca", bottom=False)
    m.box(-7, 14.2, 0, 3.6, 1.8, 16.4, BUFF, top=SLATE, bottom=False)
    m.box(5.3, 16.8, 0, 3.8, 3.8, 19.4, BUFF, top=False, bottom=False)
    spire(m, 5.3, 16.8, 19.4, rectangle(5.3, 16.8, 4.2, 4.2), 22.1, finial=.8)
    m.box(8.4, 14.9, 0, 2.4, 3, 15.6, BUFF, top=SLATE, bottom=False)


def cresting(m, path, z, h, n):
    """Iron ridge ornament as an open rail with short spikes."""
    for a, b in zip(path, path[1:]):
        m.wire((*a, z + h * .55), (*b, z + h * .55), .05, IRON)
        for i in range(n + 1 if m.detail else 0):
            x, y = (p + (q - p) * i / n for p, q in zip(a, b))
            m.wire((x, y, z), (x, y, z + h), .035, IRON)


def pavilion(m, sx):
    """End pavilion with a steep, flared roof and an iron crown."""
    cx, cy = sx * 28.25, 6.45
    m.box(cx, cy, 0, 9.7, 14.5, 17.3, STONE, top=False, bottom=False)
    rings = [(10.3, 15.1, 17.2), (7.9, 12.4, 19.4), (6.2, 10.4, 21.7), (5.1, 9.2, 23.3), (3.5, 7.8, 25.5)]
    for (a, b, z), (c, d, top), tint in zip(rings, rings[1:], (SLATE, PLUM, SLATE, SLATE)):
        m.prism(rectangle(cx, cy, a, b), z, top, tint, cap=False, roof=rectangle(cx, cy, c, d))
    m.cap(rectangle(cx, cy, 3.5, 7.8), 25.5, DECK)
    crown = rectangle(cx, cy, 3.4, 7.7)
    cresting(m, crown + crown[:1], 25.5, 1.2, 5)
    for x, y in crown:
        m.wire((x, y, 25.5), (x, y, 27.6), .07, IRON)
    # Three small triangular vents on the front slope.
    for dx, z, d in ((-2, 19.6, 6.3), (2, 19.6, 6.3), (0, 22, 5.2)) if m.detail else ():
        x, y = cx + dx, cy - d
        tip, back = (x, y, z + 1.25), (x, y + 1.3, z + 1.25)
        m.tri((x - .85, y, z), (x + .85, y, z), tip, DARK)
        m.tri((x + .85, y, z), back, tip, COPPER)
        m.tri((x - .85, y, z), tip, back, COPPER)
    w = m.wall((cx - 4.85, -.8), (cx + 4.85, -.8))
    blind(m, w, 4.85)
    group(m, w, 4.85, 11.1, 3, 1.35, 3.1, .6)
    for z, h in ((8.4, .35), (10.3, .25), (16.1, .5)):
        course(w, z, h)
    w = m.wall((cx + 4.85, 13.7), (cx - 4.85, 13.7))
    for s in (2.6, 7.1):
        win(m, w, s, 2.6, 1.4, 2.9)
        win(m, w, s, 9.6, 1.4, 3.1)
    for y in (3.4, 5.9) if sx < 0 else (3.4,):
        chimney(m, sx * 33.5, y, 9, 25.4, 1.3, 1.5)


def southwest(m):
    """Lower ranges between the west pavilion and the chapter house."""
    hall(m, -45.9, -4.6, -36.9, 12.5, 11.2, 16.8, "y", -41.2, "SWN", bands=BANDS)
    hall(m, -36.9, -4.6, -31.8, 12.5, 10.8, 15.9, "x", 3.7, "SEN", bands=BANDS, tints=dict(N=BUFF))
    hall(m, -41, -4.6, -36.9, 12.5, 10.8, 15.9, "x", 3.7, "", bands=BANDS, over=0)
    w = m.wall((-45.9, -4.6), (-36.9, -4.6))
    for s in (3.3, 6.3):
        group(m, w, s, 1.9, 2, .85, 2.4, .3)
    group(m, w, 4.8, 7.2, 3, .95, 2.4)
    win(m, w, 4.8, 12, .8, 1.7)
    course(w, 5.8)
    w = m.wall((-36.9, -4.6), (-31.8, -4.6))
    group(m, w, 2.6, 1.9, 2, 1, 2.5)
    group(m, w, 2.6, 7, 2, 1, 2.3)
    hall(m, -48.1, 6.9, -43, 12.7, 10.5, 14.6, "x", 9.8, "SNW")
    hall(m, -46.3, 12.5, -34.9, 22.7, 9.7, 15.2, "y", -40.6, "ENW", BUFF, tints=dict(W=STONE))
    hall(m, -40.6, 16.8, -34.8, 22.9, 9.9, 15.2, "x", 19.9, "EN", BUFF)
    w = m.wall((-46.3, 22.6), (-46.3, 12.7))
    for s in (2, 5, 8):
        win(m, w, s, 2, 1, 2.3)
        win(m, w, s, 6, 1, 2.2)
    w = m.wall((-34.8, 16.8), (-34.8, 22.9))
    for z in (2, 6.4):
        group(m, w, 3.05, z, 2, 1.1, 2.4)
    chimney(m, -36.9, 3.7, 14, 19.4)
    # Bell-turret with an octagonal spire.
    x, y = -46.5, -5.2
    m.box(x, y, 0, 3.6, 3.6, 13.5, STONE, top=TRIM, bottom=False)
    ring = circle(x, y, 1.8, 8, pi / 8)
    m.prism(ring, 13.5, 18.2, STONE, cap=False)
    m.prism(ring, 17.7, 18.25, TRIM, cap=False, roof=circle(x, y, 2.05, 8, pi / 8))
    for w in m.walls(ring)[::1 if m.detail else 2]:
        win(m, w, w.length / 2, 14.8, .55, 2, pane=LOUVRE, sash=False)
    spire(m, x, y, 18.2, circle(x, y, 2.1, 8, pi / 8), 24.7)
    # Chemistry range, with an arcade beside the round house.
    m.quad((-57.5, -7, 0), (-48.3, -7, 0), (-48.3, -7, 5.6), (-57.5, -7, 5.6), STONE)
    m.quad((-58, -7.3, 5.5), (-46, -7.3, 5.5), (-46, 1.7, 11.7), (-58, 1.7, 11.7), SLATE)
    m.quad((-46, 1.7, 5), (-58, 1.7, 5), (-58, 1.7, 11.7), (-46, 1.7, 11.7), STONE)
    m.tri((-58, 1.7, 5.5), (-58, -7.3, 5.5), (-58, 1.7, 11.7), STONE)
    w = m.wall((-57.5, -7), (-48.3, -7))
    for j in range(5):
        w.arch(3.3 + j * 1.25, .8, 1, 3.3, TRIM if m.detail else PANE, .05, 5 if m.detail else 3)
        if m.detail:
            w.arch(3.3 + j * 1.25, .8, .72, 3, PANE, .09, 5)
    for x in (-52.8, -50):
        dormer(m, x, -5.2, 7, 1.9, 1.3, 1.5, "S")
    hall(m, -63, 1.7, -53.3, 10.7, 6, 9.7, "x", 6.1, "ENW")
    hall(m, -53.3, 1.7, -45.9, 10.7, 6, 9.2, "x", 6.2, "SN")
    w = m.wall((-47.6, 10.7), (-63, 10.7))
    for j in range(5):
        win(m, w, 1.8 + 3 * j, 1.9, 1.2, 2.5)


def dormer(m, x, y, z, width, h, gable, face, tint=STONE, lit=None, sill=.1):
    """Small gabled dormer. The face is flush with the wall below it."""
    dx, dy = dict(S=(0, -1), N=(0, 1), E=(1, 0), W=(-1, 0))[face]
    ax, ay = -dy * width / 2, dx * width / 2          # along the face, left to right
    back = 2.6
    a, b = (x - ax, y - ay), (x + ax, y + ay)
    c, d = (b[0] - dx * back, b[1] - dy * back), (a[0] - dx * back, a[1] - dy * back)
    top, rear = (x, y, z + h + gable), (x - dx * back * 1.3, y - dy * back * 1.3, z + h + gable)
    m.quad((*a, z), (*b, z), (*b, z + h), (*a, z + h), tint)
    m.tri((*a, z + h), (*b, z + h), top, tint)
    if m.detail:
        m.tri((*b, z), (*c, z + h), (*b, z + h), tint)
        m.tri((*d, z + h), (*a, z), (*a, z + h), tint)
    m.quad((*b, z + h), (*c, z + h), rear, top, SLATE)
    m.quad((*d, z + h), (*a, z + h), top, rear, SLATE)
    w = m.wall(a, b)
    win(m, w, width / 2, z + sill, width * .45, h + gable * .3 - sill, pane=lit)


def chapter(m):
    """The round Croft Chapter House."""
    x, y = -62.9, -6.8
    n = 32 if m.detail else 16
    ring = circle(x, y, 7.7, n)
    m.prism(ring, 0, 7.6, STONE, cap=False)
    m.column(x, y, 7.1, 7.75, .5, TRIM, n, upper=8.05, cap=False)
    m.column(x, y, 7.6, 8.05, 5.2, SPIRE, n, upper=4.4, cap=False)
    m.column(x, y, 12.8, 4.3, 2.9, "ddd5c0", n, cap=False)
    m.column(x, y, 15.6, 4.95, 3.6, SPIRE, n, upper=0)
    m.beam((x, y, 19), (x, y, 20.6), .09, IRON, 3)
    if m.detail:
        m.column(x, y, 3.3, 7.8, .28, TRIM, n, cap=False)
        m.column(x, y, 12.8, 4.42, .3, IRON, n, cap=False)
    def facing(a, r, width):
        c, s = cos(a), sin(a)
        p = (x + r * c, y + r * s)
        return m.wall((p[0] + s * width / 2, p[1] - c * width / 2), (p[0] - s * width / 2, p[1] + c * width / 2))
    for i in range(8):
        a = radians(-167.5 + 45 * i)
        if i not in (4, 5):                          # the east side joins the arcade
            w = facing(a, 7.72 if m.detail else 7.75, 5)
            group(m, w, 2.5, 3.9, 3, .85, 2.2, .3)
            b = a + radians(22.5)
            m.box(x + 7.8 * cos(b), y + 7.8 * sin(b), 0, 1.1, 1, 4.6, STONE, b, top=TRIM, bottom=False)
        w = facing(a, 4.32, 3)
        group(m, w, 1.5, 13.4, 3, .55, 1.6, .2, trim=TIMBER, sash=False)
    # Stone gables standing on the eave.
    for a in (radians(175), radians(-80)):
        w = facing(a, 7.75, 3.6)
        p, q, tip = w.pt(0, 7.5), w.pt(3.6, 7.5), w.pt(1.8, 11.9)
        lo, hi = w.pt(0, 9), w.pt(3.6, 9)
        m.quad(p, q, hi, lo, STONE)
        m.tri(lo, hi, tip, STONE)
        rear = w.pt(1.8, 11.9, -3.6)
        m.tri(hi, w.pt(3.6, 9, -3), tip, SPIRE)
        m.tri(w.pt(3.6, 9, -3), rear, tip, SPIRE)
        m.tri(w.pt(0, 9, -3), lo, tip, SPIRE)
        m.tri(w.pt(0, 9, -3), tip, rear, SPIRE)
        m.quad(q, w.pt(3.6, 7.5, -3), w.pt(3.6, 9, -3), hi, STONE)
        m.quad(w.pt(0, 7.5, -3), p, lo, w.pt(0, 9, -3), STONE)
        group(m, w, 1.8, 8.1, 2, .7, 2)


def west(m):
    """Former residence, with wall dormers and the timber cloister."""
    y0, y1, eave = 22.6, 68, 8.6
    hall(m, -48.9, y0, -37.3, y1 + 3, eave, 13.9, "y", -43.1, "SEW", BUFF, tints=dict(W=STONE, S=STONE), cope=False)
    east, back = m.wall((-37.3, y0), (-37.3, y1)), m.wall((-48.9, y1), (-48.9, y0))
    for j in range(11):
        y = y0 + 2.4 + 4.05 * j
        dormer(m, -37.3, y, eave - .6, 1.9, 1.9, 1.3, "E", BUFF, sill=.85)
        win(m, east, y - y0, 4.9, 1, 2, trim=DARK)
        win(m, east, y - y0, 1, 1.1, 2.2, trim=DARK)
        if j != 8:
            dormer(m, -48.9, y, eave - .6, 1.9, 1.9, 1.3, "W", sill=.85)
        win(m, back, y1 - y, 5, 1, 2)
        win(m, back, y1 - y, 1.4, 1.1, 2.3)
        if j % 2:
            chimney(m, -43.1 + (1.6 if j % 4 == 1 else -1.6), y + 2, 11.5, 16, 1, 1.4, BUFF)
    m.box(-49.7, 61.7, 0, 1.6, 12.4, 7.5, STONE, top=SLATE, bottom=False)
    w = m.wall((-50.5, 67.9), (-50.5, 55.5))
    for j in range(4):
        win(m, w, 1.7 + 3 * j, 1.4, 1.1, 2.3)
        win(m, w, 1.7 + 3 * j, 4.8, 1, 1.9)
    # Cloister: a lean-to on paired timber posts above a low wall.
    a, b, x = 23, 67.6, -34.7
    m.quad((x + .25, a, 3.3), (x + .25, b, 3.3), (-37.3, b, 4.5), (-37.3, a, 4.5), SLATE)
    m.box(x, (a + b) / 2, 0, .3, b - a, .8, BUFF, top=TIMBER, bottom=False)
    m.box(x, (a + b) / 2, 3, .3, b - a, .3, TIMBER, top=False)
    for j in range(17):
        y = a + .2 + j * (b - a - .4) / 16
        m.box(x, y, .8, .22, .5 if m.detail else .4, 2.2, TIMBER, top=False, bottom=False)
        if m.detail:
            for d in (-1, 1):
                if 0 <= j + d <= 16:
                    m.beam((x, y + .2 * d, 2.3), (x, y + .9 * d, 3.05), .09, TIMBER, 3)


def northwest(m):
    """Dining hall, its bell-cote, and the former dean's house."""
    hall(m, -54.5, 67.9, -34.4, 80, 9.6, 16.7, "x", 74, "SENW")
    for w in (m.wall((-54.5, 67.9), (-49, 67.9)), m.wall((-34.4, 80), (-54.5, 80))):
        n = 2 if w.length < 8 else 6
        for j in range(n):
            win(m, w, w.length * (j + .5) / n, 3.2, 1.5, 4.6)
    w = m.wall((-34.4, 67.9), (-34.4, 80))
    group(m, w, 8, 4.4, 3, 1.3, 4.6)
    x, y = -36.7, 70.3
    m.box(x, y, 0, 4.6, 4.6, 17.2, BUFF, top=SLATE, bottom=False)
    m.box(x, y, 17.2, 3.3, 3.3, 3.8, STONE, top=False, bottom=False)
    for w in m.walls(rectangle(x, y, 3.3, 3.3)):
        win(m, w, 1.65, 17.7, 1.5, 3, pane=IRON, sash=False)
    for sx in (-1, 1):
        t = [(x + sx * 1.65, y - 1.65, 21), (x + sx * 1.65, y + 1.65, 21), (x + sx * 1.65, y, 23.7)]
        m.tri(*(t if sx > 0 else [t[1], t[0], t[2]]), STONE)
        s = [(x - 1.9, y + sx * 1.9, 20.7), (x + 1.9, y + sx * 1.9, 20.7), (x + 1.9, y, 23.7), (x - 1.9, y, 23.7)]
        m.quad(*(s if sx < 0 else [s[i] for i in (1, 0, 3, 2)]), SLATE)
    hall(m, -59.6, 68.4, -54.5, 81.9, 6.6, 10.7, "x", 73.9, "SNW")
    hall(m, -78.8, 76, -59, 86.4, 5.6, 9.6, "x", 81.2, "SNEW")
    hall(m, -77.7, 71.7, -67.7, 81.2, 5.7, 10.3, "y", -72.5, "SEW")
    hall(m, -67.7, 71.7, -59.6, 81.2, 5.4, 9.4, "y", None, "SE")
    hall(m, -69.7, 81.2, -58.3, 88.7, 5.8, 10, "y", -63.8, "ENW")
    m.box(-73.5, 86.2, 0, 7.6, 4.8, 5.7, STONE, top=SLATE, bottom=False)
    m.box(-63.7, 83.3, 7, 3.6, 3.6, 4.7, STONE, top=False, bottom=False)
    spire(m, -63.7, 83.3, 11.7, rectangle(-63.7, 83.3, 4, 4), 13.2, finial=0)
    for x0, x1 in ((-77.7, -67.7), (-67.7, -59.6)):
        w = m.wall((x0, 71.7), (x1, 71.7))
        for s in (w.length * .3, w.length * .7):
            win(m, w, s, 1.2, 1.2, 1.9)
            win(m, w, s, 4, 1, 1.5)
    w = m.wall((-58.3, 88.7), (-69.7, 88.7))
    for s in (2.8, 8.6):
        win(m, w, s, 1.2, 1.2, 1.9)
    w = m.wall((-78.8, 86.4), (-78.8, 76))
    for s in (3, 7.4):
        win(m, w, s, 1.2, 1.2, 1.9)
    for x, y in ((-76.4, 81.2), (-60.6, 78.5), (-57, 74)):
        chimney(m, x, y, 7, 12.2, .9, 1.2)


def laidlaw(m):
    """1964 wing in smooth pale stone. An arcade faces the quadrangle."""
    x0, x1 = -30.4, 19.8
    m.quad((x1, 81.5, 0), (x0, 81.5, 0), (x0, 81.5, 15.7), (x1, 81.5, 15.7), PALE)
    m.quad((x0, 81.5, 0), (x0, 59.6, 0), (x0, 59.6, 15.6), (x0, 81.5, 15.6), PALE)
    m.tri((x0, 81.5, 15.6), (x0, 69.9, 15.6), (x0, 75.25, 19.7), PALE)
    m.tri((x1, 69.9, 15.6), (x1, 81.5, 15.6), (x1, 75.25, 19.7), PALE)
    m.quad((x1, 81.8, 15.6), (x0, 81.8, 15.6), (x0, 75.25, 19.7), (x1, 75.25, 19.7), SLATE)
    m.quad((x0, 69.9, 15.6), (x1, 69.9, 15.6), (x1, 75.25, 19.7), (x0, 75.25, 19.7), DECK)
    m.quad((x0, 59.6, 15.4), (29.3, 59.6, 15.4), (29.3, 69.9, 15.4), (x0, 69.9, 15.4), DECK)
    m.quad((x0, 59.6, 0), (26, 59.6, 0), (26, 59.6, 15.6), (x0, 59.6, 15.6), PALE)
    for a, b in (((x0, 59.6), (26, 59.6)), ((x0, 69.9), (x0, 59.6)), ((x1, 81.6), (x0, 81.6))):
        m.beam((*a, 15.7), (*b, 15.7), .24, COPPER, 4 if m.detail else 3)
    m.beam((x0, 75.25, 19.75), (x1, 75.25, 19.75), .16, COPPER, 3)
    for x in (-23.6, 13.05):
        m.box(x, 69.75, 15.4, 10, 6.1, 2.4, "b5ae9f", top=DECK, bottom=False)
    for x, a, h in ((-15.4, 1.8, 1.7), (-11, 1.8, 1.7), (-5.5, 3.6, 2.2)):
        m.box(x, 66.8, 15.4, a, 2.4, h, metal("b8bcbc"), bottom=False)
    # Upper reading-room windows and small square ones below, on the street side.
    w = m.wall((x1, 81.5), (x0, 81.5))
    for j in range(16):
        s = 3.4 + j * 2.9
        win(m, w, s, 9.2, 1.7, 3.6, trim=TIMBER)
        w.panel(s, 2.6, .9, 1.7, lamp(w, s, 2.6), .1)
    course(w, 8, .3, TIMBER)
    w = m.wall((x0, 59.6), (26, 59.6))
    for j in range(17):
        s = 2.4 + j * 3
        if m.detail:
            w.arch(s, .2, 2.4, 4.6, "ece4d2", .05, 6)
            w.arch(s, .2, 2, 4.3, PANE, .1, 6)
        else:
            w.panel(s, .2, 2, 4.1, PANE, .1)
        win(m, w, s, 6.6, .9, 2, trim="ece4d2")
        if j % 2 == 0:
            win(m, w, s, 11, .9, 2, trim="ece4d2")
    m.light(-4, 58.6, 3.2, 7, "ffcf96")
    # Entrance block and links to the east wing.
    m.box(23.55, 78.05, 0, 8.7, 8.5, 12.7, PALE, top=DECK, bottom=False)
    ring = rectangle(23.55, 78.05, 8.8, 8.6)
    m.edge(ring, 12.8, .22, COPPER, 4 if m.detail else 3)
    m.box(25.15, 71.7, 0, 10.7, 4.2, 16.7, PALE, top=DECK, bottom=False)
    w = m.wall((27.9, 82.3), (19.2, 82.3))
    for s in (2.4, 6.3):
        for z, h in ((.5, 3), (5.2, 2.2), (9, 2.2)):
            group(m, w, s, z, 2, .95, h, .3, trim=TIMBER)


def east(m):
    # North range, one long pair of storeys.
    hall(m, 26.4, 46.1, 41.1, 74.1, 13.2, 19.8, "y", 33.7, "SENW", bands=BANDS, tints=dict(W=BUFF, N=STONE))
    w = m.wall((41.1, 50.8), (41.1, 74.1))
    for j in range(7):
        s = 1.7 + j * 3.3
        for z, h in ((2.6, 3), (8.2, 2.9)):
            if j in (2, 5):
                group(m, w, s, z, 2, 1.1, h, .35)
            else:
                win(m, w, s, z, 1.35, h)
    course(w, 1.7, .25)
    course(w, 7.1, .28)
    w = m.wall((41.1, 74.1), (26.4, 74.1))
    group(m, w, 5, 8, 3, 1.3, 3.8)
    hall(m, 23.4, 51.9, 31.6, 59.1, 12, 17.8, "x", 56.8, "SW", BUFF)
    w = m.wall((23.4, 59.1), (23.4, 51.9))
    for z in (2.4, 7.6):
        group(m, w, 3.6, z, 3, 1.2, 2.8)
    chimney(m, 24.4, 59.4, 14, 21, 1.4, 1.4)
    # Tower over the east door.
    x, y = 39.65, 43.35
    m.box(x, y, 0, 7, 7, 23.5, STONE, top=False, bottom=False)
    ring = rectangle(x, y, 7, 7)
    m.prism(ring, 22.8, 23.5, TRIM, cap=False, roof=rectangle(x, y, 7.6, 7.6))
    spire(m, x, y, 23.45, rectangle(x, y, 7.7, 7.7), 35.7, SLATE, 1)
    for i, w in enumerate(m.walls(ring)):
        group(m, w, 3.5, 19.1, 3, 1.05, 2.8, .4, pane=LOUVRE, sash=False)
        course(w, 18.3, .3)
        if i == 1:
            course(w, 13.3, .3)
            win(m, w, 3.5, 14.4, 1, 2.3)
            win(m, w, 3.5, 7.6, 1.3, 3.2)
            w.arch(3.5, .4, 3.4, 5.6, TRIM, .08, 8 if m.detail else 4)
            if m.detail:
                w.arch(3.5, .4, 2.7, 5, STONE, .12, 8)
            w.arch(3.5, .4, 1.9, 4.2, WOOD, .16, 8 if m.detail else 4)
    m.light(44.6, 43.4, 3.4, 6, "ffc987")
    # Half-round porch beside the tower.
    n = 8 if m.detail else 5
    pts = [(41.1 + 2.2 * sin(pi * i / n), 48.8 - 1.95 * cos(pi * i / n)) for i in range(n + 1)]
    for a, b in zip(pts, pts[1:]):
        m.quad((*a, 0), (*b, 0), (*b, 6.8), (*a, 6.8), STONE)
        m.tri((*a, 6.8), (*b, 6.8), (41, 48.8, 10), SLATE)
    # Middle range, a flat copper ridge between two slate slopes.
    e, top = 12.6, 16.7
    m.quad((43.2, 23.5, 0), (43.2, 39.9, 0), (43.2, 39.9, e), (43.2, 23.5, e), STONE)
    slope(m, (43.5, 23.5, e), (43.5, 39.9, e), (37.5, 39.9, top), (37.5, 23.5, top), BANDS)
    m.quad((32.1, 21.5, top), (37.5, 21.5, top), (37.5, 46.1, top), (32.1, 46.1, top), COPPER)
    m.quad((25.5, 47, 0), (25.5, 20.8, 0), (25.5, 20.8, e), (25.5, 47, e), BUFF)
    m.quad((25.5, 20.8, 0), (32, 20.8, 0), (32, 20.8, e), (25.5, 20.8, e), BUFF)
    slope(m, (25.2, 47, e), (25.2, 20.8, e), (32.1, 20.8, top), (32.1, 47, top), BANDS)
    m.tri((25.5, 20.8, e), (32.1, 20.8, e), (32.1, 20.8, top), BUFF)
    w = m.wall((43.2, 23.5), (43.2, 39.9))
    for j in range(5):
        s = 2 + j * 3.1
        for z, h in ((2.4, 3), (8, 2.9)):
            group(m, w, s, z, 2, .95, h, .3)
    course(w, 7, .28)
    if m.detail:
        course(w, e - .6, .4)
    for y0, y1, at, z, x in ((26.6, 36.8, 31.7, 16.7, 24.2), (39.5, 47, 43.3, 15.8, 24.9)):
        hall(m, x, y0, 32, y1, 12, z, "x", at, "SNW", BUFF)
        w = m.wall((x, y1), (x, y0))
        for h in (2.4, 7.6):
            group(m, w, w.length / 2, h, 3, 1.2, 2.8)
    chimney(m, 42.3, 32.5, 12, 20.6, 1.5, 1.3)
    chimney(m, 33.3, 22.6, 14, 21, 1.4, 1.4)
    chimney(m, 38.9, 23.4, 14, 21, 1.6, 1.2)


def southeast(m):
    hall(m, 31.9, 13.7, 43.2, 23.5, 13.4, 19.3, "x", 19, "EW", bands=BANDS, tints=dict(W=BUFF))
    hall(m, 32.4, 11.8, 42.8, 19, 13.4, 19.3, "y", 37.6, "SE", bands=PLAIN)
    hall(m, 26.8, 17.2, 32, 22, 13.4, 18.8, "x", 19.6, "SNW", BUFF)
    w = m.wall((43.2, 13.7), (43.2, 23.5))
    group(m, w, 5.6, 2.4, 3, 1, 2.8)
    group(m, w, 5.6, 8, 3, 1.1, 3)
    win(m, w, 5.6, 14.2, 1, 2)
    hall(m, 34.6, -4.3, 45.4, 11.8, 12.3, 17.8, "y", 40, "SEW", bands=BANDS)
    m.box(33.85, 5.75, 0, 1.6, 12.1, 12.4, STONE, top=COPPER, bottom=False)
    w = m.wall((34.6, -4.3), (45.4, -4.3))
    for s in (3.2, 7.6):
        group(m, w, s, 2, 2, 1.1, 3, .35)
    group(m, w, 5.4, 7.6, 3, 1.3, 3.6)
    win(m, w, 5.4, 13.2, .9, 1.9)
    course(w, 6.3)
    w = m.wall((45.4, -4.3), (45.4, 6.4))
    for s in (2.6, 6.8):
        for z, h in ((2, 3), (7.9, 2.9)):
            group(m, w, s, z, 2, 1.05, h, .35)
    course(w, 6.3)
    # Octagonal corner turret.
    x, y, top = 44.55, 9.9, 19.4
    ring = circle(x, y, 3.3, 8, pi / 8)
    m.prism(ring, 0, top, STONE, cap=False)
    m.prism(ring, top - .5, top + .05, TRIM, cap=False, roof=circle(x, y, 3.65, 8, pi / 8))
    spire(m, x, y, top, circle(x, y, 3.7, 8, pi / 8), 27.1)
    for i, w in enumerate(m.walls(ring)):
        if i not in (2, 3, 4):
            group(m, w, w.length / 2, 16.2, 2, .55, 1.7, .25, pane=LOUVRE, sash=False)
            if i % 2 == 0:
                win(m, w, w.length / 2, 9.2, .8, 1.7)
            course(w, 13.6, .25)


def grounds(m):
    m.box(0, -9, 0, 4.6, 3, .06, WALK, bottom=False)
    m.box(-32.9, 40.6, 0, 3, 34, .06, WALK, bottom=False)
    m.box(-4, 55.5, 0, 12, 7.8, .25, WALK, bottom=False)
    if m.detail:
        for x0, x1 in ((-10, -5), (-3, 2)):
            m.box((x0 + x1) / 2, 51.8, .25, x1 - x0, .4, .5, TRIM, bottom=False)
    for x, y, h in ((-23, 46, 13), (-15, 51, 12), (-25, 35, 12.5), (-15, 39, 14), (-20, 27, 13), (-10, 28, 12),
                    (13, 50, 13), (17, 41, 14), (9, 40, 12.5), (15, 29, 13.5), (4, 28, 12), (19, 33, 11.5)):
        m.tree(x, y, 0, h)


def build(m):
    tower(m)
    portal(m)
    shoulders(m)
    front(m)
    southwest(m)
    chapter(m)
    west(m)
    northwest(m)
    laidlaw(m)
    east(m)
    southeast(m)
    grounds(m)
