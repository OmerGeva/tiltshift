"""The College of Physicians of Philadelphia, 1909, home of the Mutter Museum.

X runs south along 22nd Street and Y runs east, so the entrance front faces
negative Y. Plan and roof heights follow the 2015 federal lidar. Zero is the
front yard. Trim, bays and openings are drawn by eye.
"""
from math import cos, pi, sin

from art import (ashlar, brick, glass, leaf, metal, pavers,
                 rectangle, standing_seam, warm)

PLACE = dict(
    name="Mütter Museum at the College of Physicians",
    at=[-75.1764, 39.9532],
    angle=-99.5,
    group="attraction",
    view=[0, -4, 6, 19.15, 60, 52],
    detail=60,
    replace=[[[-16.3, -22.7], [7.9, -22.7], [7.9, -21.9], [12.7, -21.9], [12.7, -6],
              [11.4, -6], [11.4, 12.2], [28.85, 12.2], [28.85, 23.4], [5.8, 23.4],
              [5.8, 27.9], [-10.3, 27.9], [-10.3, 23.4], [-21.6, 23.4], [-21.6, 12.4],
              [-19.4, 12.4], [-19.4, -6], [-21.1, -6], [-21.1, -21.9], [-16.3, -21.9]]],
    lot=dict(ground=[-24.7, -29.3, 29.3, 28.5], surface="plaza"),
)

BRICK = brick("784739")
DARK = brick("613a30")
NEW = brick("96604c")              # 1955 stacks and 1978 stair
STONE = ashlar("d9cdb3")
TRIM = "e3d8c0"
SHADE = "b9ab90"
WOOD = "cbbb9d"
PANE = glass("3a4650")
LAMP = warm("3f4a50")
DOOR = "5e2d22"
IRON = metal("24272a")
ROOF = "d9dadb"
ROOF2 = "cbcdce"
COPPER = standing_seam("7ba08d")
STEEL = metal("a9aeb0")
IVY = leaf("66763f")
HEDGE = leaf("4d6638")
SOIL = "6f5f4a"
LAWN = "7f8f5c"
SLATE = pavers("8d9494")
PATH = pavers("b09080")
FLAG = pavers("c5b8a2")

CX = -4.2                          # centre of the entrance front
WATER, BELT, ARCH, CORNICE = 1.5, 6.4, 12.75, 14.45
WEST = [(-16.2, -22.6), (7.8, -22.6), (7.8, -21.85), (12.6, -21.85), (12.6, -6),
        (-21, -6), (-21, -21.85), (-16.2, -21.85)]
MID = rectangle(-4, 3.2, 30.8, 18.6)
STACK = [(-21.6, 12.4), (13.3, 12.4), (13.3, 23.3), (-21.6, 23.3)]


def grow(ring, d):
    """Offset a square-cornered counterclockwise outline."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i - 1], ring[(i + 1) % len(ring)]
        sx = (y > b) - (y < b) + (e > y) - (e < y)
        sy = (x < a) - (x > a) + (c < x) - (c > x)
        out.append((x + d * sx, y + d * sy))
    return out


def patch(m, x0, y0, x1, y1, z, tint):
    m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), tint)


def slab(m, x0, y0, x1, y1, z, top, tint, cap=None):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z, x1 - x0, y1 - y0, top - z, tint, top=cap, bottom=False)


def loaf(m, pts, y0, y1, base, side, tint):
    """Roof with a profile along X, extruded along Y."""
    for (a, za), (b, zb) in zip(pts, pts[1:]):
        m.quad((a, y0, za), (b, y0, zb), (b, y1, zb), (a, y1, za), tint)
        m.quad((a, y0, base), (b, y0, base), (b, y0, zb), (a, y0, za), side)
        m.quad((b, y1, base), (a, y1, base), (a, y1, za), (b, y1, zb), side)
    (a, za), (b, zb) = pts[0], pts[-1]
    m.quad((a, y1, base), (a, y0, base), (a, y0, za), (a, y1, za), side)
    m.quad((b, y0, base), (b, y1, base), (b, y1, zb), (b, y0, zb), side)


def opening(m, w, s, z, width, h, cols=2, rows=2, trim=.3, lit=False, sill=True):
    """Stone surround, wood sash and one pane that can be occupied."""
    if trim and (m.detail or trim > .13):
        w.panel(s, z - trim * .3, width + 2 * trim, h + trim * 1.3, TRIM, .05)
    w.panel(s, z, width, h, LAMP if lit else PANE, .10)
    if m.detail:
        t = .09
        for i in range(cols + 1):
            w.panel(s - width / 2 + t / 2 + (width - t) * i / cols, z, t, h, WOOD, .14)
        for i in range(1, rows):
            w.panel(s, z + h * i / rows - t / 2, width, t, WOOD, .145)
        if sill:
            w.box(s, z - trim * .3 - .16, width + 2 * trim + .24, .34, .17, TRIM, .1)


def flat_arch(m, w, s, z, width):
    """Stepped limestone keystones over the lower windows."""
    if not m.detail:
        w.panel(s, z, width + .3, .45, TRIM, .07)
        return
    w.panel(s, z, width + .55, .4, TRIM, .07)
    w.panel(s, z + .4, width * .5, .2, TRIM, .075)
    w.box(s, z - .06, .38, .24, .85, TRIM, .12)


def pediment(m, w, s, z, width, h):
    w.box(s, z, width, .36, .16, TRIM, .14)
    a, b, c = w.pt(s - width / 2, z + .16, .26), w.pt(s + width / 2, z + .16, .26), w.pt(s, z + .16 + h, .26)
    p, q, r = w.pt(s - width / 2, z + .16, 0), w.pt(s + width / 2, z + .16, 0), w.pt(s, z + .16 + h, 0)
    m.tri(a, b, c, TRIM)
    m.quad(b, q, r, c, TRIM)
    m.quad(c, r, p, a, TRIM)


def quoins(m, w, s, z0, z1, width=.72, side=1):
    """Alternating long and short limestone blocks beside a corner."""
    if not m.detail:
        w.panel(s + side * width * .43, z0, width * .86, z1 - z0, STONE, .055)
        return
    n = max(1, round((z1 - z0) / .62))
    step = (z1 - z0) / n
    for i in range(n):
        u = width if i % 2 else width * .66
        w.panel(s + side * u / 2, z0 + i * step, u, step - .025, TRIM, .055)


def pilaster(m, w, s, z0, z1, width=.72):
    w.box(s, z0, width + .24, .4, .95, TRIM, .1)
    w.box(s, z0 + .95, width, .3, z1 - z0 - .95, TRIM, .1)
    if m.detail:
        for t in (-.2, 0, .2):
            w.panel(s + t, z0 + 1.7, .06, z1 - z0 - 2.3, SHADE, .27)
        w.box(s, z1 - .38, width + .26, .46, .38, TRIM, .12)


def parapet(m, w, z, top, solid, thick=.36):
    """Stone roof rail. `solid` lists the pedestals, balusters fill the rest."""
    c = -thick / 2
    w.box(w.length / 2, z, w.length, thick, .4, TRIM, c)
    w.box(w.length / 2, top - .24, w.length + .1, thick + .14, .24, TRIM, c)
    for a, b in solid:
        w.box((a + b) / 2, z + .4, b - a, thick, top - z - .64, STONE, c)
    ends = [e for ab in solid for e in ab][1:-1]
    for a, b in zip(ends[::2], ends[1::2]):
        if m.detail:
            n = max(2, round((b - a) / .34))
            for i in range(n):
                x, y = w.xy(a + (b - a) * (i + .5) / n, c)
                m.box(x, y, z + .4, .15, .15, top - z - .64, TRIM, w.angle, False, False)
        else:
            w.box((a + b) / 2, z + .4, b - a, .1, top - z - .64, SHADE, c)


def entablature(m, ring):
    m.prism(grow(ring, .12), ARCH, 13.75, TRIM, cap=False)
    m.prism(grow(ring, .45), 13.75, 14.08, SHADE, cap=False)
    m.prism(grow(ring, .9), 14.08, CORNICE, TRIM, cap=TRIM, bottom=True)
    if m.detail:
        for w in m.walls(ring):
            if w.length < 2 or abs(w.a[1] + 6) < .1 and abs(w.b[1] + 6) < .1:
                continue
            n = round(w.length / .8)
            for i in range(n):
                w.box(w.length * (i + .5) / n, 13.88, .24, .42, .2, TRIM, .63)


def west_block(m):
    m.prism(WEST, 0, CORNICE, BRICK, cap=False)
    m.prism(grow(WEST, .1), 0, WATER, STONE)
    m.prism(grow(WEST, .16), BELT, 6.95, TRIM)
    entablature(m, WEST)
    # A shallow roof falls to both ends behind the balustrade.
    loaf(m, [(-20.5, 14.95), (-14.5, 15.72), (5.2, 15.72), (12.1, 14.92)], -21.4, -6.3,
         CORNICE, ROOF2, ROOF)
    front(m)
    west_side(m, m.wall((12.6, -21.85), (12.6, -6)), True)
    west_side(m, m.wall((-21, -6), (-21, -21.85)), False)


def front(m):
    w = m.wall((-16.2, -22.6), (7.8, -22.6))
    c = w.length / 2
    parapet(m, w, CORNICE, 16.12,
            [(0, 3.5), (6.9, 10.2), (13.8, 17.1), (20.5, 24)])
    # Three tall rooms between paired pilasters.
    for i, t in enumerate((-6.8, 0, 6.8)):
        w.panel(c + t, 7.45, 3.5, 4.95, TRIM, .05)
        w.box(c + t, 12.25, 3.75, .34, .22, TRIM, .12)
        opening(m, w, c + t, 7.75, 2.5, 4.05, 3, 3, 0, lit=i != 0, sill=False)
        w.box(c + t, 7.3, 3.7, .36, .2, TRIM, .12)
        if t == 0:                 # blank round-headed light in the middle bay
            w.arch(c, 7.75, 1.3, 3.05, TRIM, .16, 8)
            w.arch(c, 7.8, .95, 2.8, LAMP, .19, 8)
        elif m.detail:
            w.box(c + t, 12.02, .4, .3, .6, TRIM, .16)
    for t in (-10.2, -3.4, 3.4, 10.2):
        for u in (-.86, .86):
            pilaster(m, w, c + t + u, 6.95, ARCH)
        for i in range(8):         # banded stone between the pair
            if m.detail or i % 2 == 0:
                w.panel(c + t, 7.75 + i * .62, 1.0, .31, TRIM, .06)
        if m.detail:
            for side in (-1, 1):
                for i in range(8):
                    w.panel(c + t + side * 1.36, 7.75 + i * .62, .3, .31, TRIM, .06)
    for side in (-1, 1):
        s = c + side * 7.2
        opening(m, w, s, 2.35, 1.75, 2.5, 2, 2, .32, lit=side > 0)
        flat_arch(m, w, s, 4.95, 2.3)
        w.panel(c + side * 4.15, 2.9, 1.5, 2.2, TRIM, .05)     # blank sign panel
        if m.detail:
            w.panel(c + side * 4.15, 3.05, 1.2, 1.9, SHADE, .07)
    quoins(m, w, 0, WATER, BELT, 1.0)
    quoins(m, w, w.length, WATER, BELT, 1.0, -1)
    if m.detail:
        for t in (-10.6, -7.2, 7.2, 10.6):
            w.panel(c + t, .45, 1.1, .6, IRON, .14)
    # Set-back end bays with an oculus above a pedimented window.
    for a, b in ((-21, -16.2), (7.8, 12.6)):
        e = m.wall((a, -21.85), (b, -21.85))
        s = 2.4 + (.15 if a < 0 else -.15)
        parapet(m, e, CORNICE, 15.8, [(0, 1.1), (3.9, 4.8)])
        opening(m, e, s, 7.75, 1.15, 2.45, 2, 1, .3)
        pediment(m, e, s, 10.35, 2.3, .6)
        ring = [e.pt(s + .62 * cos(k * pi / 4), 11.85 + .62 * sin(k * pi / 4), .07) for k in range(8)]
        hole = [e.pt(s + .36 * cos(k * pi / 4), 11.85 + .36 * sin(k * pi / 4), .11) for k in range(8)]
        for r, tint in ((ring, TRIM), (hole, PANE)):
            for k in range(1, 7):
                m.tri(r[0], r[k], r[k + 1], tint)
        opening(m, e, s, 2.35, 1.25, 2.5, 2, 2, .3)
        flat_arch(m, e, s, 4.95, 1.7)
        outer = 0 if a < 0 else e.length
        for z0, z1 in ((WATER, BELT), (6.95, ARCH)):
            quoins(m, e, outer, z0, z1, 1.0, 1 if a < 0 else -1)
    portico(m)


def portico(m):
    y = -22.6
    slab(m, CX - 3.15, -24.45, CX + 3.15, y, 0, 1.15, STONE, FLAG)
    w = m.wall((CX - 3, y), (CX + 3, y))
    w.panel(3, 1.15, 5.6, 3.9, "4a3d36", .12)
    w.panel(3, 1.15, 1.75, 3.9, WOOD, .16)
    w.panel(3, 1.15, 1.5, 2.75, DOOR, .2)
    w.panel(3, 4.0, 1.5, .85, LAMP, .2)
    if m.detail:
        w.panel(3, 1.15, .05, 2.75, "381a14", .23)
        for t in (-.37, .37):
            for z in (1.45, 2.7):
                w.panel(3 + t, z, .5, .95, "743a2c", .22)
    for t in (-2.72, 2.72):
        m.box(CX + t, -24.05, 1.15, .7, .7, 3.9, TRIM, top=False, bottom=False)
    for t in (-1.35, 1.35):
        if m.detail:
            m.column(CX + t, -24.05, 1.15, .4, .22, TRIM, 10)
            m.column(CX + t, -24.05, 4.78, .3, .27, TRIM, 10, .42)
        m.column(CX + t, -24.05, 1.15, .32, 3.9, TRIM, 10 if m.detail else 6, .27, cap=False)
    slab(m, CX - 3.15, -24.45, CX + 3.15, y, 5.05, 6.05, TRIM)
    m.quad((CX - 3.15, -24.45, 5.05), (CX - 3.15, y, 5.05), (CX + 3.15, y, 5.05), (CX + 3.15, -24.45, 5.05), SHADE)
    slab(m, CX - 3.6, -24.9, CX + 3.6, y, 6.05, 6.4, TRIM)
    f = m.wall((CX - 1.9, -24.5), (CX + 1.9, -24.5))
    pediment(m, f, 1.9, 6.4, 3.8, .45)
    if m.detail:
        for t in (-2.72, -1.35, 1.35, 2.72):
            m.box(CX + t, -24.55, 5.4, .36, .34, .65, TRIM, bottom=False)
    n = 7 if m.detail else 3
    for i in range(n):             # front steps
        slab(m, CX - 2.5, -24.45 - .36 * 7 * (i + 1) / n, CX + 2.5, -24.45, 0, 1.0 * (n - i) / n, FLAG)
    if m.detail:
        for t in (-2.35, 2.35):
            m.rail([(CX + t, -26.9, .9), (CX + t, -24.5, 2.0)], .04, IRON, 4)
            for y0, h in ((-26.9, .9), (-25.7, 1.45), (-24.5, 2.0)):
                m.beam((CX + t, y0, 0), (CX + t, y0, h), .03, IRON, 4)
    m.light(CX, -23.6, 4.7, 5.5, "ffd29a")


def west_side(m, w, south):
    """Garden and Ludlow Street returns of the front block."""
    L = w.length
    parapet(m, w, CORNICE, 15.95, [(0, 1.1), (4.2, 5.7), (8.8, 10.3), (13.4, L)])
    bays = (2.65, 7.35, 12.1)
    for s in (.45, 5.0, 9.7, L - 1.1):
        pilaster(m, w, s, 6.95, ARCH, .62)
    for i, s in enumerate(bays):
        opening(m, w, s, 7.7, 1.3, 2.2, 2, 2, .28, lit=(i == 1) == south)
        pediment(m, w, s, 10.05, 2.25, .5)
        for t in (-.85, 0, .85):   # attic lights
            opening(m, w, s + t, 11.35, .62, 1.05, 1, 1, .12, lit=south and i == 2 and t > 0, sill=False)
        if i != 1:
            for t in (-1.15, 0, 1.15):
                opening(m, w, s + t, 2.35, .8, 2.5, 1, 2, .17, lit=south and i == 0, sill=False)
            flat_arch(m, w, s, 4.95, 3.0)
    s = bays[1]
    if south:
        w.panel(s, .5, 2.0, 5.4, TRIM, .12)
        w.panel(s, .55, 1.15, 2.6, "bfa98a", .16)
        opening(m, w, s, 4.0, .95, 1.1, 1, 1, .1, sill=False)
        w.box(s, 3.4, 2.3, .6, .25, TRIM, .25)
        w.box(s, 0, 2.4, 1.6, .5, FLAG, .8)
    else:
        w.panel(s, 2.9, 1.7, 2.3, TRIM, .06)                   # blank tablet
        if m.detail:
            w.panel(s, 3.1, 1.35, 1.9, STONE, .09)
    for z0, z1 in ((WATER, BELT), (6.95, ARCH)):
        quoins(m, w, 0, z0, z1, .8)
        quoins(m, w, L, z0, z1, .8, -1)


def middle(m):
    m.prism(MID, 0, 14.6, BRICK, cap=ROOF2)
    m.prism(grow(MID, .1), 0, WATER, STONE)
    m.prism(grow(MID, .13), BELT, 6.85, TRIM)
    m.prism(grow(MID, .12), 13.35, 14.0, TRIM, cap=False)
    m.prism(grow(MID, .5), 14.0, 14.4, TRIM, bottom=True)
    loaf(m, [(-19, 14.93), (-8, 15.65)], -6.1, 12.5, 14.4, ROOF2, ROOF)
    loaf(m, [(-8, 16.0), (-6.5, 16.12), (0, 16.12)], -6.1, 12.5, 14.4, "b9bcbd", ROOF)
    loaf(m, [(0, 15.02), (11, 14.9)], -6.1, 12.5, 14.4, ROOF2, ROOF)
    for x, y, z in ((-10.6, 6.4, 15.45), (-10.4, -1.2, 15.45), (1.8, 6.4, 15), (1.6, -1.2, 15)):
        n = 12 if m.detail else 6
        m.column(x, y, z, .62, .62, COPPER, n, cap=False)
        m.column(x, y, z + .62, .92, .7, COPPER, n, .1)
    m.column(-4.5, 2.1, 16.1, .5, .85, STEEL, 8, .4)
    south = m.wall((11.4, -6), (11.4, 12.4))
    north = m.wall((-19.4, 12.4), (-19.4, -6))
    for side, w in enumerate((south, north)):
        step = 3.5
        first = .55
        ends = [(0, first + .35)]
        for i in range(5):
            s = first + step * (i + .5)
            if i < 4:
                ends.append((first + step * (i + 1) - .35, first + step * (i + 1) + .35))
            lit = (i * 3 + side) % 5 in (0, 2)
            if side == 0:
                door = 0 < i < 4
                opening(m, w, s, 1.6 if door else 2.4, 1.95, 3.1 if door else 2.3, 2, 2, .14, lit=i in (1, 2))
                w.arch(s, 7.75, 2.9, 4.0, TRIM, .05, 10 if m.detail else 6)
                w.arch(s, 10.3, 2.2, 1.1, DARK, .09, 10 if m.detail else 6)
                opening(m, w, s, 7.9, 2.15, 2.3, 3, 2, 0, lit=lit, sill=False)
                for t in (-.72, 0, .72):
                    opening(m, w, s + t, 12.15, .58, .95, 1, 1, .1, lit=i == 3, sill=False)
            else:
                opening(m, w, s, 2.6, 1.7, 2.1, 2, 2, .14, lit=i == 3)
                w.arch(s, 7.6, 2.85, 4.75, TRIM, .05, 10 if m.detail else 6)
                w.arch(s, 7.75, 2.2, 4.25, LAMP if lit else PANE, .1, 10 if m.detail else 6)
                if m.detail:
                    for t in (-.4, .4):
                        w.panel(s + t, 7.75, .1, 4.0, WOOD, .14)
                    for z in (9.2, 10.85):
                        w.panel(s, z, 2.2, .11, WOOD, .145)
            flat_arch(m, w, s, 4.75, 2.0)
            if m.detail:
                w.box(s, 11.6 if side == 0 else 12.2, .32, .22, .45, TRIM, .1)
        ends.append((w.length - first - .35, w.length))
        parapet(m, w, 14.4, 15.93, ends)
    # Paved terrace outside the garden doors.
    slab(m, 11.5, -2.6, 14.6, 9, 0, 1.0, DARK, SLATE)
    if m.detail:
        path = [(11.7, -2.5), (14.5, -2.5), (14.5, 8.9), (11.7, 8.9)]
        for a, b in zip(path, path[1:]):
            m.beam((*a, 2.0), (*b, 2.0), .035, IRON, 4)
            n = round((abs(a[0] - b[0]) + abs(a[1] - b[1])) / .45)
            for i in range(n):
                p = [a[k] + (b[k] - a[k]) * (i + .5) / n for k in (0, 1)]
                m.wire((*p, 1.0), (*p, 2.0), .02, IRON)


def stacks(m):
    m.prism(STACK, 0, 15.65, BRICK, cap=ROOF)
    m.prism(grow(STACK, .1), 0, 1.35, STONE)
    m.prism(grow(STACK, .1), 13.55, 14.0, TRIM, cap=False)
    m.prism(grow(STACK, .4), 14.0, 14.4, TRIM, bottom=True)
    m.prism([(13.3, 12), (28.85, 12), (28.85, 23.3), (13.3, 23.3)], 0, 15.6, NEW, cap=ROOF)
    # Coping around both flat roofs.
    for a, b, c, d in ((-21.6, 12.4, 13.3, 12.75), (-21.6, 22.95, 28.85, 23.3), (-21.6, 12.75, -21.25, 22.95),
                       (28.5, 12.35, 28.85, 22.95), (13.3, 12, 28.85, 12.35), (13.1, 12.75, 13.45, 22.95)):
        slab(m, a, b, c, d, 15.55, 15.95, STONE if d < 23 else BRICK, TRIM)
    slab(m, -3.5, 12.5, -.4, 14.9, 15.6, 18.85, STEEL)
    slab(m, -3.65, 12.35, -.25, 15.05, 18.85, 19.05, TRIM)
    w = m.wall((13.3, 23.3), (-21.6, 23.3))                    # Van Pelt Street
    rows = ((3.3, 1.95), (7.65, 1.95), (10.85, 1.95))
    xs = [12.6 - 1.24 * i for i in range(6)] + [-10.9 - 1.24 * i for i in range(9)]
    for i, x in enumerate(xs):
        s = 13.3 - x
        w.panel(s, 2.9, .92, 10.2, DARK, .03)
        for j, (z, h) in enumerate(rows):
            opening(m, w, s, z, .74, h, 1, 2, .05, lit=(i * 7 + j * 5) % 13 == 0, sill=False)
            if m.detail:
                w.panel(s, z - .2, .95, .17, TRIM, .07)
    for i in range(3):             # upper windows above the low entry
        s = 13.3 + 7.2 + 1.15 * i
        for z, h in rows[1:]:
            opening(m, w, s, z, .74, h, 1, 2, .05, sill=False)
    n = m.wall((-21.6, 23.3), (-21.6, 12.4))                   # Ludlow Street end
    for z0, z1 in ((1.35, 13.55),):
        quoins(m, n, 0, z0, z1, .9)
        quoins(m, n, n.length, z0, z1, .9, -1)
    n.box(n.length / 2, 6.4, n.length, .24, .4, TRIM, .1)
    for t in (-1.35, 0, 1.35):
        opening(m, n, n.length / 2 + t, 2.3, 1.05, 3.0, 2, 3, .15, lit=t == 0, sill=False)
    for z in (7.65, 10.85):
        for t in (-1.7, 1.7):
            opening(m, n, n.length / 2 + t, z, 1.1, 2.0, 2, 2, .18, lit=z > 9 and t > 0)
    for a, b in (((13.3, 12), (28.85, 12)), ((28.85, 12), (28.85, 23.3)), ((28.85, 23.3), (13.3, 23.3))):
        w = m.wall(a, b)
        for z, h in ((13.95, .32), (14.85, .16)):
            w.panel(w.length / 2, z, w.length, h, TRIM, .05)
        w.panel(w.length / 2, 0, w.length, .7, DARK, .05)
    # Creeper on the garden wall of the 1955 stacks.
    w = m.wall((13.3, 12), (28.85, 12))
    for s, width, h in ((.7, 1.4, 10.6), (2.2, 1.7, 12.4), (3.9, 1.8, 11.4), (5.7, 1.9, 12.9), (7.5, 1.8, 12.1),
                        (9.0, 1.4, 9.4), (11.2, 1.7, 11.9), (12.9, 1.8, 12.7), (14.5, 1.6, 10.1)):
        w.panel(s, .1, width, h, IVY, .09)
        if m.detail:
            w.panel(s + .3, h - .3, width * .55, .9, IVY, .11)


def stair_tower(m):
    """The 1978 lift, stair and entry on the back lane."""
    slab(m, -6.4, 23.3, -2.9, 27.9, 0, 16.6, NEW, ROOF2)
    slab(m, -6.4, 27.55, -2.9, 27.9, 16.6, 16.95, NEW, TRIM)
    slab(m, -6.4, 23.6, -6.1, 27.55, 16.6, 16.95, NEW, TRIM)
    slab(m, -3.2, 23.6, -2.9, 27.55, 16.6, 16.95, NEW, TRIM)
    slab(m, -5.6, 24.2, -3.7, 25.5, 16.6, 17.15, STEEL)
    slab(m, -2.9, 23.3, -2.4, 27.3, 0, 14.0, PANE)
    slab(m, -2.4, 23.3, 1.2, 27.9, 0, 14.05, NEW, ROOF2)
    slab(m, 1.2, 23.3, 5.8, 26.9, 0, 13.7, NEW, ROOF2)
    slab(m, -10.3, 23.3, -6.4, 27.9, 0, 4.7, NEW, ROOF2)
    w = m.wall((-6.4, 27.9), (-10.3, 27.9))
    w.panel(1.95, 0, 3.3, 3.1, IRON, .05)
    w.panel(1.95, .1, 2.9, 2.6, PANE, .09)
    w.panel(1.2, .1, 1.1, 2.3, LAMP, .12)
    w.box(1.95, 3.1, 4.0, .9, .45, IRON, .1)
    if m.detail:
        w.panel(1.95, .1, .08, 2.6, IRON, .13)
        w.panel(1.95, 2.4, 2.9, .08, IRON, .13)
    t = m.wall((-2.9, 27.9), (-6.4, 27.9))
    for z, h in ((6.1, 3.1), (9.7, 3.2)):                      # blank banner boards
        t.panel(1.75, z, 1.9, h, "c9c7c0", .06)
    m.light(-8.3, 28.3, 3, 4, "ffe0b4")
    slab(m, 7.2, 24.2, 9.9, 26.7, .2, 2.6, STEEL)              # chiller
    if m.detail:
        for x in (7.95, 9.15):
            for y in (24.85, 26.05):
                m.column(x, y, 2.6, .45, .12, IRON, 8)


def skylight(m):
    a, b, s, n, eave, ridge = -9.25, 1.35, -18, -10.5, 16.35, 17.05
    c = (s + n) / 2
    ring = [(a, s), (b, s), (b, n), (a, n)]
    m.sides(ring, 15.7, ring, eave, "b4b9bb")
    glow = "c5cacc"
    m.quad((a, s, eave), (b, s, eave), (b, c, ridge), (a, c, ridge), glow)
    m.quad((b, n, eave), (a, n, eave), (a, c, ridge), (b, c, ridge), glow)
    m.tri((b, s, eave), (b, n, eave), (b, c, ridge), glow)
    m.tri((a, n, eave), (a, s, eave), (a, c, ridge), glow)
    if m.detail:
        for i in range(13):
            x = a + (b - a) * i / 12
            for y in (s, n):
                m.wire((x, y, eave + .03), (x, c, ridge + .03), .025, "9fa5a7")
        m.wire((a, c, ridge + .03), (b, c, ridge + .03), .05, "9fa5a7")
    for x, y in ((4.4, -13.3), (6, -13.3)):                    # roof hatches and duct
        slab(m, x - .55, y - .6, x + .55, y + .6, 15.55, 16.05, STEEL, IRON)
    if m.detail:
        m.beam((4.4, -13.3, 16.2), (8, -13.1, 16), .16, STEEL, 6)
        for x, y in ((-16, -14), (-16.4, -11), (-16.4, -9), (5.4, 3.6)):
            m.column(x, y, 14.95, .13, .95, STEEL, 6)


def yard(m):
    """Low iron fence, brick piers and the entrance gate."""
    F, G = -28.7, -24.2
    gate = 4.1
    front = [G, -19.9, -14.2, CX - gate - .95]
    south = [CX + gate + .95, 6.4, 12, 17.5, 23, 28.4]
    runs = [((a, F), (b, F)) for line in (front, south) for a, b in zip(line, line[1:])]
    ys = [F, -22, -15.4, -8.8, -2.2, 4.4, 11, 17.2, 23]
    runs += [((G, a), (G, b)) for a, b in zip(ys, ys[1:])]
    piers = [(x, F) for x in front + south] + [(G, y) for y in ys[1:]]
    for x, y in piers:
        m.box(x, y, 0, .8, .8, 2.75, BRICK, top=False, bottom=False)
        m.box(x, y, 2.75, 1.0, 1.0, .28, TRIM)
    for a, b in runs:
        w = m.wall(a, b)
        w.box(w.length / 2, 0, w.length, .42, .55, BRICK, 0)
        w.box(w.length / 2, .55, w.length, .5, .14, TRIM, 0)
        for z in (.85, 2.2):
            m.wire(w.pt(.4, z), w.pt(w.length - .4, z), .03, IRON)
        if m.detail:
            n = round(w.length / .3)
            for i in range(2, n - 1):
                m.wire(w.pt(w.length * i / n, .69), w.pt(w.length * i / n, 2.42), .018, IRON)
    for t in (-gate, gate):        # limestone gateposts
        x = CX + t
        m.box(x, F, 0, 1.45, 1.45, .7, TRIM, bottom=False)
        m.box(x, F, .7, 1.2, 1.2, 3.1, STONE, top=False, bottom=False)
        m.box(x, F, 3.8, 1.65, 1.65, .4, TRIM)
        m.box(x, F, 4.2, 1.1, 1.1, .3, TRIM, bottom=False)
        # Fixed iron screen and an open leaf.
        inner = x - (1 if t > 0 else -1) * .65
        hinge = CX + (1.75 if t > 0 else -1.75)
        for a, b in (((inner, F), (hinge, F)), ((hinge, F), (hinge, F + 1.6))):
            for z in (.35, 1.4, 3.0):
                m.wire((*a, z), (*b, z), .035, IRON)
            if m.detail:
                for i in range(8):
                    p = [a[k] + (b[k] - a[k]) * i / 7 for k in (0, 1)]
                    m.wire((*p, .1), (*p, 3.1 + .45 * sin(pi * i / 7)), .024, IRON)
        m.box(hinge, F, 0, .16, .16, 3.7, IRON, bottom=False)
    for t, colors in ((-2.7, ("b23a3f", "ece8df", "2d3c63")), (2.7, ("3f97a0",))):
        x, y = CX + t, F + .9
        m.beam((x, y, 0), (x, y, 7.2), .05, IRON, 5)
        # Plain cloth, no emblem. The first carries simple stripes and a canton.
        n = 7 if len(colors) > 1 and m.detail else 1
        for i in range(n):
            z0, z1 = 5.6 + 1.4 * i / n, 5.6 + 1.4 * (i + 1) / n
            for q in (((x, y, z0), (x - 1.9, y - .25, z0 - .3), (x - 1.9, y - .25, z1 - .3), (x, y, z1)),):
                tint = colors[i % 2 if len(colors) > 1 else 0]
                m.quad(*q, tint)
                m.quad(*q[::-1], tint)
        if len(colors) > 1:
            for d in (-.03, .03):
                q = [(x, y + d, 6.25), (x - .8, y - .105 + d, 6.13), (x - .8, y - .105 + d, 6.87), (x, y + d, 7.0)]
                m.quad(*(q if d < 0 else q[::-1]), colors[2])


def garden(m):
    """Front beds and the medicinal garden, drawn flat with a few plants."""
    for a, b in ((-23.8, CX - 5.2), (CX + 5.2, 12)):
        patch(m, a, -28.3, b, -23.1, .1, LAWN)
    patch(m, -23.8, -22.7, -21.3, 11.8, .1, SOIL)
    patch(m, CX - 3.5, -28.3, CX + 3.5, -26.9, .11, FLAG)
    patch(m, 12.8, -28.3, 28.2, 11.8, .1, PATH)
    patch(m, 14.8, -1, 27, 11.4, .13, SLATE)
    beds = [(13.4, -27.8, 18.6, -19.8), (20.4, -27.8, 25.6, -19.8), (13.4, -18, 18.6, -10.2),
            (20.4, -18, 25.6, -10.2), (13.4, -8.6, 18.6, -3.2), (20.4, -8.6, 25.6, -3.2), (26.6, -27.8, 28, 11.4)]
    for k, (a, b, c, d) in enumerate(beds):
        e = min(1.4, (c - a) * .3)
        m.cap([(a + e, b), (c - e, b), (c, b + e), (c, d - e), (c - e, d), (a + e, d), (a, d - e), (a, b + e)],
              .16, LAWN if k in (0, 1) else SOIL)
        if m.detail and k < 6:
            for i in range(7):
                x = a + e + (c - a - 2 * e) * ((i * 5) % 7) / 6
                y = b + e + (d - b - 2 * e) * i / 6
                m.ellipsoid(x, y, .1, .55, .5, .35 + .1 * (i % 3), HEDGE if i % 2 else IVY, 6, 3)
    m.column(19.5, -14.1, .05, .55, .75, TRIM, 8)              # wellhead
    # Low clipped hedge inside the street fence.
    for a, b in ((-23.4, -10.3), (2, 11.4)):
        slab(m, a, -27.9, b, -27.1, 0, .85, HEDGE)
    slab(m, 27.1, -27.5, 27.9, 9, 0, 1.6, HEDGE)
    for x, y, h, kind in ((-20.8, -25.4, 8.2, "honey locust"), (9.6, -25.3, 6.2, ""), (16.2, -5.6, 8, ""),
                          (26.8, -25.6, 6.5, ""), (17, 10.7, 6, "cypress"), (19.4, 10.8, 6.6, "cypress"),
                          (21.8, 10.7, 6.2, "cypress"), (24.6, 10.8, 6.8, "cypress")):
        m.tree(x, y, 0, h, kind)
    m.light(20.5, 5, 2.5, 6, "ffcf96")


def build(m):
    west_block(m)
    middle(m)
    stacks(m)
    stair_tower(m)
    skylight(m)
    yard(m)
    garden(m)
