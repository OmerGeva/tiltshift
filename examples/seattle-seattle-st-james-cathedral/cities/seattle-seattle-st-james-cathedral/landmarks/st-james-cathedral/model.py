"""St. James Cathedral on First Hill, Seattle.

The origin is the skylight over the crossing. The Ninth Avenue front is on the
negative Y side. Zero height is the terrace at the front doors.
"""
from math import cos, pi, sin, tau

from art import (ashlar, brick, clay, glass, metal, rectangle,
                 standing_seam, warm, washed)

PLACE = dict(
    name="St. James Cathedral",
    at=[-122.325822033, 47.607689503],
    angle=-58.26,
    group="attraction",
    view=[0, -9, 17, 18.6, 58, 28],
    detail=60,
    replace=[
        [[-18.1, -35], [18.1, -35], [18.1, -27.1], [11.8, -27.1], [11.8, -12],
         [14.5, -8], [20.4, -4], [20.4, 4], [18, 7], [24.8, 7], [24.8, 21],
         [18.4, 21], [18.4, 28.3], [8.1, 28.3], [0, 31.8], [-8.1, 28.3],
         [-16, 28.3], [-16, 8], [-20.4, 4], [-20.4, -4], [-14.5, -8],
         [-11.8, -12], [-11.8, -27.1], [-18.1, -27.1]],
    ],
    lot=dict(
        ground=[[-19.2, -36.6], [19.2, -36.6], [19.2, -12], [21.8, -5], [26, 3],
                [26, 22.2], [19.5, 29.5], [0, 33], [-17.2, 29.5], [-21.8, 5],
                [-21.8, -5], [-19.2, -12]],
        surface="plaza"),
)

BRICK = brick("dac8ab")
SHADE = brick("b09c81")
STONE = ashlar("ece5d6")
WHITE = ashlar("f4efe5")
LANTERN = washed("d8d2c4")
SILL = "d9d0be"
GRANITE = ashlar("a9a69f")
TILE = clay("87604f")
DECK = "bfbcb4"
LOW = "a5a39c"
COPPER = standing_seam("74ad9a")
GUTTER = "5f8f80"
PANE = glass("35444f")
GLOW = warm("4a4c4c")
LOUVER = "2f3d38"
DOOR = metal("4a3a2e")
SKY = glass("33414d")

BASE = -.5                         # walls start just below the flat ground


def slab(m, profile, y0, y1, tint, edge=None):
    """A convex wall standing across X. Profile runs (x, z) counterclockwise from the front."""
    p = profile
    for i in range(1, len(p) - 1):
        a, b, c = p[0], p[i], p[i + 1]
        m.tri(*[(x, y0, z) for x, z in (a, b, c)], tint)
        m.tri(*[(x, y1, z) for x, z in (a, c, b)], tint)
    for (a, za), (b, zb) in zip(p[1:], p[2:] + p[:1]):
        m.quad((a, y0, za), (a, y1, za), (b, y1, zb), (b, y0, zb), edge or tint)


def gable(m, half, y0, y1, eave, ridge, z=BASE, roof=TILE):
    """A long block with its ridge along Y."""
    m.prism(rectangle(0, (y0 + y1) / 2, 2 * half, y1 - y0), z, eave, BRICK, cap=False)
    for y, s in ((y0, 1), (y1, -1)):
        p = [(-half, y, eave), (half, y, eave), (0, y, ridge)]
        m.tri(*p[::s], BRICK)
    m.quad((half, y0, eave), (half, y1, eave), (0, y1, ridge), (0, y0, ridge), roof)
    m.quad((-half, y1, eave), (-half, y0, eave), (0, y0, ridge), (0, y1, ridge), roof)


def over_arch(m, w, s, spring, width, top, out, tint, back=None):
    """Wall above a round-headed opening, with its curved underside."""
    n = 14 if m.detail and width > 2 else 6 if m.detail or width > 2 else 4
    r = width / 2
    arc = [(s - r * cos(pi * i / n), spring + r * sin(pi * i / n)) for i in range(n + 1)]
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.quad(w.pt(a, za, out), w.pt(b, zb, out), w.pt(b, top, out), w.pt(a, top, out), tint)
        if back is not None:
            m.quad(w.pt(a, za, back), w.pt(b, zb, back), w.pt(b, zb, out), w.pt(a, za, out), tint)


def ring_arch(m, w, s, spring, inner, outer, out, tint, n=14):
    """A flat stone archivolt."""
    n = n if m.detail else 8
    for i in range(n):
        a, b = pi * i / n, pi * (i + 1) / n
        p = [w.pt(s + r * cos(t), spring + r * sin(t), out)
             for r, t in ((inner, a), (outer, a), (outer, b), (inner, b))]
        m.quad(*p, tint)


def arched(m, w, s, z, width, h, lit=False, out=.0, cols=3):
    """A leaded round-headed window with a stone sill."""
    n = 8 if m.detail else 4
    if m.detail:
        w.arch(s, z - .05, width + .34, h + .22, STONE, out + .05, n)
    w.arch(s, z, width, h, GLOW if lit else PANE, out + .1, n)
    if m.detail:
        w.box(s, z - .28, width + .6, .3, .24, STONE, out + .05)
        for i in range(1, cols):
            w.panel(s - width / 2 + width * i / cols, z, .06, h - width * .3, SILL, out + .13)
        for i in range(1, int(h / 1.1)):
            w.panel(s, z + i * 1.1, width, .05, SILL, out + .132)
        w.box(s, z + h + .02, .32, .22, .5, STONE, out + .05)


def band(m, ring, z, h, out, tint=STONE):
    """A projecting string course around a closed plan."""
    cx = sum(p[0] for p in ring) / len(ring)
    cy = sum(p[1] for p in ring) / len(ring)
    big = []
    for i, p in enumerate(ring):
        a, b = ring[i - 1], ring[(i + 1) % len(ring)]
        ux, uy = p[0] - a[0], p[1] - a[1]
        vx, vy = b[0] - p[0], b[1] - p[1]
        lu, lv = (ux * ux + uy * uy) ** .5, (vx * vx + vy * vy) ** .5
        nx, ny = uy / lu + vy / lv, -ux / lu - vx / lv
        k = out * 2 / (nx * nx + ny * ny)
        big.append((p[0] + nx * k, p[1] + ny * k))
    m.prism(big, z, z + h, tint, bottom=True)


# Towers ---------------------------------------------------------------------

def octagon(x, y, apothem):
    r = apothem / cos(pi / 8)
    return [(x + r * cos(pi / 8 + tau * i / 8), y + r * sin(pi / 8 + tau * i / 8)) for i in range(8)]


def tower(m, x, y, k):
    box = lambda half, z, h, tint, **kw: m.box(x, y, z, 2 * half, 2 * half, h, tint, **kw)
    core, face = 3.18, 3.46
    box(3.95, BASE, 2.4, GRANITE)
    box(3.72, 1.9, .75, GRANITE)
    box(core, 2.6, 33.5, SHADE, top=False, bottom=False)
    box(3.6, 3.9, .4, STONE)
    for j, w in enumerate(m.walls(rectangle(x, y, 2 * face, 2 * face))):
        c = w.length / 2
        d = core - face
        # Three tall channels between four brick piers, closed by small arches.
        for a, b in ((0, c - 1.85), (c - 1.03, c - .41), (c + .41, c + 1.03), (c + 1.85, w.length)):
            m.quad(w.pt(a, 2.6), w.pt(b, 2.6), w.pt(b, 28.05), w.pt(a, 28.05), BRICK)
            if m.detail:
                for e, s in ((a, 1), (b, -1)):
                    if .01 < e < w.length - .01:
                        q = [w.pt(e, 2.6, d), w.pt(e, 2.6), w.pt(e, 28.05), w.pt(e, 28.05, d)]
                        m.quad(*(q if s > 0 else q[::-1]), BRICK)
                w.panel((a + b) / 2, 27.85, b - a, .24, STONE, .05)
        m.quad(w.pt(0, 28.05), w.pt(c - 1.85, 28.05), w.pt(c - 1.85, 30.2), w.pt(0, 30.2), BRICK)
        m.quad(w.pt(c + 1.85, 28.05), w.pt(w.length, 28.05), w.pt(w.length, 30.2), w.pt(c + 1.85, 30.2), BRICK)
        for s in (-1.44, 0, 1.44):
            over_arch(m, w, c + s, 28.05, .82, 30.2, 0, BRICK, d if m.detail else None)
        for a in (-.72, .72):
            m.quad(w.pt(c + a - .31, 28.05), w.pt(c + a + .31, 28.05),
                   w.pt(c + a + .31, 30.2), w.pt(c + a - .31, 30.2), BRICK)
        # Stair lights climb the middle channel.
        for i, z in enumerate((5.1, 8.6, 14.2, 20.0, 25.7)):
            lit = (i * 3 + j + k * 2) % 7 == 1
            if m.detail:
                w.panel(c, z - .16, .62, .16, STONE, d + .1)
            if m.detail or lit:
                w.panel(c, z, .46, 1.65, GLOW if lit else PANE, d + .08)
        # Belfry stage above the sloping string course.
        for a, b in ((0, 1.35), (w.length - 1.35, w.length)):
            m.quad(w.pt(a, 30.7), w.pt(b, 30.7), w.pt(b, 34.1), w.pt(a, 34.1), BRICK)
            w.box((a + b) / 2, 34.1, 1.45, .3, 1.35, STONE, -.02)
            if m.detail:
                for u in (-.42, 0, .42):
                    w.panel((a + b) / 2 + u, 34.3, .16, .9, SILL, .16)
        m.quad(w.pt(1.35, 33.9), w.pt(w.length - 1.35, 33.9), w.pt(w.length - 1.35, 35.45),
               w.pt(1.35, 35.45), BRICK)
        if m.detail:
            for s in (-.72, .72):
                w.box(c + s, 30.7, .5, .24, 3.2, BRICK, -.12)
                w.box(c + s, 34.25, .5, .3, 1.2, STONE, .06)
            w.panel(c, 30.95, .84, 2.55, STONE, d + .05)
        w.panel(c, 31.1, .5, 2.2, LOUVER, d + .09)
    box(3.74, 30.2, .28, STONE)
    box(3.6, 30.48, .24, STONE)
    box(3.62, 35.45, .3, STONE)
    box(3.98, 35.75, .42, STONE)
    box(4.12, 36.17, .28, STONE)
    # White octagonal lantern, corner piers and a ribbed copper dome.
    lantern = octagon(x, y, 2.72)
    m.prism(lantern, 36.45, 40.7, LANTERN, cap=False)
    for sx in (-1, 1):
        for sy in (-1, 1):
            px, py = x + sx * 3.35, y + sy * 3.35
            m.box(px, py, 36.45, 1.0, 1.0, 1.55, WHITE)
            if m.detail:
                m.column(px, py, 38, .42, .55, WHITE, 6, .5)
                m.column(px, py, 38.55, .5, 1.0, WHITE, 6, .1)
            else:
                m.column(px, py, 38, .5, 1.55, WHITE, 4, .1)
    for j, w in enumerate(m.walls(lantern)):
        c = w.length / 2
        if j % 2:                    # sides facing the street grid
            w.arch(c, 37.5, .98, 2.6, LOUVER, .07, 8 if m.detail else 4)
            if m.detail:
                ring_arch(m, w, c, 39.61, .49, .68, .1, STONE, 8)
                for i in range(9):
                    w.panel(c, 37.65 + i * .22, .9, .04, "51645d", .09)
                w.box(c, 37.3, 2.2, .3, .12, WHITE, .5)
                for i in range(8):
                    w.box(c - .95 + i * .27, 36.5, .1, .1, .8, WHITE, .5)
        elif m.detail:
            w.arch(c, 37.5, .9, 2.5, SILL, .05, 8)
        if m.detail:
            for e in (.16, w.length - .16):
                w.box(e, 36.5, .28, .16, 4.15, WHITE, .06)
    m.prism(octagon(x, y, 2.95), 40.7, 41.0, WHITE, bottom=True)
    m.prism(octagon(x, y, 3.42), 41.0, 41.45, WHITE, bottom=True)
    m.prism(octagon(x, y, 2.9), 41.45, 41.8, WHITE)
    n = 16 if m.detail else 8
    dome = [(2.68, 41.8), (2.6, 42.5), (2.4, 43.15), (2.08, 43.8), (1.6, 44.55), (1.05, 45.1), (.62, 45.4)]
    m.lathe(x, y, dome if m.detail else dome[::2], COPPER, n)
    if m.detail:
        for i in range(8):
            a = pi / 8 + tau * i / 8
            path = [(x + (r + .02) * cos(a), y + (r + .02) * sin(a), z) for r, z in dome]
            m.rail(path, .07, GUTTER, 4)
            px, py = x + 3.05 * cos(a), y + 3.05 * sin(a)
            m.column(px, py, 41.45, .2, .5, WHITE, 6, .26)
            m.column(px, py, 41.95, .26, .5, WHITE, 6, .05)
    m.column(x, y, 45.35, .72, .3, COPPER, 8)
    m.column(x, y, 45.65, .46, 1.35, COPPER, 8)
    m.column(x, y, 47.0, .62, .18, COPPER, 8)
    m.column(x, y, 47.18, .5, .75, COPPER, 8, .13)
    m.column(x, y, 47.9, .13, .98, COPPER, 6, .02)
    if m.detail:
        for i in range(4):
            a = pi / 4 + tau * i / 4
            m.box(x + .46 * cos(a), y + .46 * sin(a), 45.85, .05, .2, .9, LOUVER, a)


# Ninth Avenue front -----------------------------------------------------------

def aedicule(m, w, s, z, width, h, depth, out):
    """A framed stone niche. The statue is left out."""
    w.box(s, z, width, depth, .35, STONE, out)
    w.box(s, z + .35, width - .3, depth - .2, h - .7, STONE, out)
    w.box(s, z + h - .35, width + .15, depth + .1, .35, STONE, out)
    front = out + depth / 2 - .1
    if m.detail:
        w.arch(s, z + .55, width * .4, h - 1.35, SILL, front + .02, 8)
        for e in (-1, 1):
            w.box(s + e * width * .33, z + .35, width * .13, .2, h - .7, STONE, front)


def front(m):
    y0, y1 = -34.4, -33.1
    m.box(0, (y1 - 27.2) / 2, BASE, 21.4, abs(y1 + 27.2), 17.3 - BASE, BRICK, top=DECK)
    w = m.wall((-10.7, y0), (10.7, y0))
    c, half, spring = 10.7, 3.35, 10.35
    for a, b in ((0, c - half), (c + half, 2 * c)):
        m.quad(w.pt(a, BASE), w.pt(b, BASE), w.pt(b, 15.2), w.pt(a, 15.2), BRICK)
        e = b if a == 0 else a
        q = [w.pt(e, BASE, 0), w.pt(e, BASE, -1.3), w.pt(e, spring, -1.3), w.pt(e, spring, 0)]
        m.quad(*(q if a == 0 else q[::-1]), STONE)
    over_arch(m, w, c, spring, 2 * half, 15.2, 0, BRICK, -1.3)
    ring_arch(m, w, c, spring, half, half + .85, .07, STONE)
    if m.detail:
        ring_arch(m, w, c, spring, half + .3, half + .38, .1, SILL)
        for s in (-1, 1):
            w.box(c + s * (half + .42), spring - .5, 1.0, .3, .5, STONE, .05)
    w.box(c, 13.55, .85, .6, 1.65, STONE, .1)
    # The great window and the three doors stand at the back of the arch.
    d = -1.3
    w.arch(c, 7.9, 6.1, 5.5, GLOW, d + .06, 14 if m.detail else 8)
    for s in (-1.42, 1.42):
        w.box(c + s, 7.9, .3, .2, 4.6, STONE, d + .12)
    w.panel(c, 10.9, 6.0, .22, STONE, d + .15)
    if m.detail:
        for s in (-2.6, -2.05, -.7, 0, .7, 2.05, 2.6):
            w.panel(c + s, 7.9, .055, 3.6 if abs(s) > 1 else 5.2, LOUVER, d + .1)
        for z in (8.7, 9.6, 11.7, 12.4):
            w.panel(c, z, 5.4 if z < 12 else 3.8, .05, LOUVER, d + .105)
    w.box(c, 6.5, 6.7, .5, 1.25, STONE, d + .2)
    for s, v in ((-2.3, 1.45), (0, 2.1), (2.3, 1.45)):
        w.panel(c + s, 0, v, 6.2, DOOR, d + .06)
        if m.detail:
            w.panel(c + s, 0, .06, 6.2, LOUVER, d + .09)
            for z in (1.5, 3.1, 4.7):
                w.panel(c + s, z, v, .07, LOUVER, d + .09)
    for s in (-1.35, 1.35, -3.2, 3.2):
        w.box(c + s, 0, .34, .4, 6.5, STONE, d + .2)
    # Brick piers with niches, and narrow outer bays with side doors.
    for s in (-1, 1):
        u = c + s * 6.0
        w.box(u, BASE, 2.7, .5, 15.7, BRICK, .1)
        w.box(u, BASE, 3.0, .8, 1.5, GRANITE, .1)
        aedicule(m, w, u, 9.3, 2.1, 4.5, .9, .6)
        if m.detail:
            slab(m, [(s * 6 - 1.25, 13.8), (s * 6 + 1.25, 13.8), (s * 6, 14.5)], y0 - 1.1, y0 - .3, STONE)
            w.box(u, 8.7, 1.5, .7, .6, STONE, .5)
        v = c + s * 9.0
        w.panel(v, 0, 1.9, 5.9, STONE, .05)
        w.panel(v, 0, 1.4, 4.0, DOOR, .1)
        w.panel(v, 4.2, 1.4, 1.2, GLOW, .1)
        w.box(v, 7.5, 2.9, .3, .55, STONE, .08)
        for t in (-.85, 0, .85):
            if m.detail or t == 0:
                w.arch(v + t, 8.5, .62, 3.9, SHADE if t else PANE, .06, 6 if m.detail else 3)
        w.box(v, 13.4, 3.0, .3, .3, STONE, .06)
        m.light(*w.xy(u, 1.3), 4.2, 5.2, "ffcf94")
    # Entablature, attic blocks, low pediment and central shrine.
    w.box(c, 14.95, 21.4, .4, .9, STONE, .1)
    w.box(c, 15.85, 21.4, .8, .35, STONE, .3)
    w.box(c, 16.2, 21.4, 1.3, .35, STONE, .45)
    if m.detail:
        for i in range(34):
            w.box(.6 + i * 20.2 / 33, 15.86, .26, .55, .33, STONE, .75)
        for i in range(26):
            w.panel(1 + i * 19.4 / 25, 15.15, .4, .4, SILL, .32)
    for s in (-1, 1):
        w.box(c + s * 6, 14.95, 3.2, .7, 1.6, STONE, .55)
        w.box(c + s * 6, 16.55, 2.9, 1.7, 1.5, STONE, -.2)
        w.box(c + s * 6, 18.05, 3.2, 1.9, .35, STONE, -.2)
        w.box(c + s * 9.15, 16.55, 3.1, .8, .75, STONE, -.4)
    slab(m, [(-4.7, 16.5), (4.7, 16.5), (4.7, 17.95), (0, 20.15), (-4.7, 17.95)], y0, y1 + .3, BRICK, STONE)
    for s in (-1, 1):
        for z, out in ((17.95, .22), (18.12, .36)):
            a, b = (s * 4.6, z), (s * .9, z + 1.72)
            p = [a, b, (b[0], b[1] + .2), (a[0], a[1] + .2)]
            slab(m, p[::-1] if s > 0 else p, y0 - out, y0 + .4, STONE)
    aedicule(m, w, c, 16.7, 2.6, 4.2, 1.2, -.1)
    slab(m, [(-1.6, 20.9), (1.6, 20.9), (0, 21.75)], y0 - .65, y0 + .75, STONE)
    m.box(0, y0 + .6, 21.4, .5, .5, .8, STONE)
    m.box(0, y0 + .6, 22.2, .3, .3, 2.8, STONE)
    m.box(0, y0 + .6, 23.6, 1.55, .3, .34, STONE)
    m.box(0, y0 - .7, 0, 9, 1.4, .14, GRANITE)
    m.light(0, y0 - .6, 5.4, 8.5, "ffd09a")


# Body -------------------------------------------------------------------------

def nave(m):
    gable(m, 8.1, -27.2, -11.5, 16.75, 20.2)
    # The tile roof carries on over the flat shoulders behind the front.
    for s in (-1, 1):
        q = [(s * 8.1, -33.1, 17.32), (s * 8.1, -27.2, 17.32), (0, -27.2, 20.2), (0, -33.1, 20.2)]
        m.quad(*(q if s > 0 else q[::-1]), TILE)
    m.tri((-8.1, -33.1, 17.3), (8.1, -33.1, 17.3), (0, -33.1, 20.2), BRICK)
    m.tri((8.1, -27.2, 17.3), (-8.1, -27.2, 17.3), (0, -27.2, 20.2), BRICK)
    for s in (-1, 1):
        # Aisle with a lean-to roof.
        x0, x1 = 8.1, 11.7
        ring = rectangle(s * (x0 + x1) / 2, -19.45, x1 - x0, 15.5)
        m.prism(ring, BASE, 10.6, BRICK, cap=False)
        q = [(s * x1, -27.2, 10.62), (s * x1, -11.7, 10.62), (s * x0, -11.7, 11.2), (s * x0, -27.2, 11.2)]
        m.quad(*(q if s > 0 else q[::-1]), LOW)
        ends = ((s * x1, -27.2), (s * x1, -11.7))
        a = m.wall(*(ends if s > 0 else ends[::-1]))
        hi = ((s * x0, -27.2), (s * x0, -11.7))
        b = m.wall(*(hi if s > 0 else hi[::-1]))
        L = a.length
        a.box(L / 2, 9.5, L, .3, .75, STONE, .1)
        a.box(L / 2, 10.25, L, .7, .35, STONE, .2)
        a.box(L / 2, BASE, L, .3, 1.7, GRANITE, .05)
        b.box(L / 2, 15.3, L, .24, .7, STONE, .06)
        b.box(L / 2, 16.45, L, .8, .3, GUTTER, .2)
        for i in range(3):
            t = 2.9 + i * 4.75 if s > 0 else L - 2.9 - i * 4.75
            arched(m, a, t, 3.7, 1.55, 4.0, lit=(i + (s > 0)) % 3 == 0)
        for i in (0, 1):
            t = 5.27 + i * 4.75 if s > 0 else L - 5.27 - i * 4.75
            a.box(t, 1.2, 1.1, .26, 8.3, BRICK, .08)
            if m.detail:
                a.box(t, 8.9, 1.25, .4, .6, STONE, .1)
        for i in range(4):
            t = 2 + i * 3.8
            b.arch(t, 12.3, 1.5, 1.55, GLOW if (i * 2 + (s > 0)) % 5 == 0 else PANE, .08, 8 if m.detail else 4)
            if m.detail:
                b.box(t, 12.08, 1.9, .24, .2, STONE, .06)
                ring_arch(m, b, t, 13.1, .75, .97, .06, STONE, 8)
        if m.detail:
            a.box(L / 2, 2.1, L, .16, .22, STONE, .05)
            for i in range(22):
                a.panel(.6 + i * (L - 1.2) / 21, 9.68, .34, .34, SILL, .27)
                b.panel(.6 + i * (L - 1.2) / 21, 15.48, .32, .32, SILL, .2)
            for t in (.25, L - .3):
                a.box(t, 0, .14, .14, 10.2, LOUVER, .2)


def crossing(m):
    h = 11.95
    m.prism(rectangle(0, 0, 2 * h, 23.4), BASE, 19.75, BRICK, cap=False)
    # A very low roof falls away on each side of the ridge.
    for s in (-1, 1):
        q = [(s * h, -11.7, 19.75), (s * h, 11.7, 19.75), (0, 11.7, 20.35), (0, -11.7, 20.35)]
        m.quad(*(q if s > 0 else q[::-1]), DECK)
        for e in (-1, 1):
            q = [(s * h, e * 11.7, 19.75), (0, e * 11.7, 19.75), (0, e * 11.7, 20.35)]
            m.tri(*(q if s * e > 0 else q[::-1]), BRICK)
        m.box(s * h, 0, 19.6, .5, 23.4, .4, STONE)
    slab(m, [(-h, 17.4), (h, 17.4), (h, 20.7), (0, 21.6), (-h, 20.7)], -11.95, -10.95, BRICK, STONE)
    slab(m, [(-h, 17.4), (h, 17.4), (h, 20.75), (-h, 20.75)], 10.7, 11.85, BRICK, STONE)
    slab(m, [(-7.6, 20.75), (7.6, 20.75), (0, 24.0)], 10.7, 11.85, BRICK, STONE)
    # Square skylight in the place of the lost dome.
    m.box(0, 0, 20.0, 6.3, 6.1, .75, STONE, top=False)
    m.prism(rectangle(0, 0, 6.0, 5.8), 20.72, 21.45, SKY, roof=rectangle(0, 0, .6, .5))
    if m.detail:
        for x, y in rectangle(0, 0, 6.0, 5.8):
            m.beam((x, y, 20.76), (x * .1, y * .09, 21.48), .06, STONE, 4)
        for x, y in ((-7, -7), (7, -7), (-7, 7), (7, 7), (-1, 8.6)):
            m.column(x, y, 19.9, .28, .75, metal("8d908f"), 8)
    # Stepped corner piers with paired stone scrolls.
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * 11.95, sy * 11.6
            m.box(x, y, BASE, 1.9, 1.9, 15.8, BRICK)
            m.box(x, y, 15.3, 2.2, 2.2, .75, STONE)
            m.box(x, y, 16.05, 1.6, 1.6, 2.1, STONE)
            if m.detail:
                for a, b in ((x + sx * .9, 0), (0, y + sy * .9)):
                    for z, r in ((16.72, .62), (18.25, .45)):
                        if a:
                            m.beam((a, y - .6, z), (a, y + .6, z), r, STONE, 10)
                            for e in (-1, 1):
                                m.beam((a, y + e * .6, z), (a, y + e * .66, z), r * .55, SILL, 8, .05)
                        else:
                            m.beam((x - .6, b, z), (x + .6, b, z), r, STONE, 10)
                            for e in (-1, 1):
                                m.beam((x + e * .6, b, z), (x + e * .66, b, z), r * .55, SILL, 8, .05)


def transept(m, s):
    """A bowed arm, 8.4 m in radius."""
    n = 24 if m.detail else 14

    def bow(r):
        p = [(s * (11.9 + r * sin(pi * i / n)), -s * r * cos(pi * i / n)) for i in range(n + 1)]
        return p

    ring = bow(8.05)
    m.prism(ring, BASE, 18.4, BRICK, cap=False)
    inner = bow(7.55)
    for (a, b), (c, d) in zip(zip(ring, ring[1:]), zip(inner, inner[1:])):
        m.quad((*a, 18.4), (*b, 18.4), (*d, 18.4), (*c, 18.4), STONE)
        m.quad((*d, 18.0), (*c, 18.0), (*c, 18.4), (*d, 18.4), BRICK)
    m.cap(inner, 18.0, DECK)
    for r, z, h, tint in ((8.25, BASE, 1.8, GRANITE), (8.2, 13.6, .3, STONE), (8.2, 15.0, .8, STONE),
                          (8.55, 15.8, .75, STONE)):
        if m.detail or z > 15.5 or z < 0:
            m.prism(bow(r), z, z + h, tint, bottom=z > 0)
    for k in (-1, 0, 1):
        a = k * .82
        x, y = s * (11.9 + 8.02 * cos(a)), 8.02 * sin(a)
        nx, ny = s * cos(a), sin(a)
        w = m.wall((x + ny * 1.3, y - nx * 1.3), (x - ny * 1.3, y + nx * 1.3))
        arched(m, w, 1.3, 7.8, 1.9, 5.0, lit=k == s, out=.12, cols=4)
    if m.detail:
        for i in range(9):
            a = -1.32 + i * .33
            x, y = s * (11.9 + 8.1 * cos(a)), 8.1 * sin(a)
            m.box(x, y, 16.55, .3, .75, 1.95, STONE, s * a)
            if abs(abs(a) % .82 - .41) < .2 or abs(a) > 1.2:
                m.box(x, y, 13.9, .5, .7, 1.1, STONE, s * a)


def apse_ring(r_out=0):
    """Choir walls and the shallow curve that closes them, 11.6 m in radius."""
    n, a = 12, .775
    r = 11.6 + r_out
    return [(r * sin(a - 2 * a * i / n), 20.1 + r * cos(a - 2 * a * i / n)) for i in range(n + 1)]


def choir(m):
    half, y1 = 8.1, 28.4
    gable(m, half, 11.5, y1, 19.75, 23.2)
    arc = apse_ring()
    m.prism(arc, BASE, 19.6, BRICK, cap=False)
    # Copper half cone over the apse.
    peak = (0, y1, 22.4)
    for a, b in zip(arc, arc[1:]):
        m.tri((*a, 19.6), (*b, 19.6), peak, COPPER)
    for (a, b), (c, d) in zip(zip(arc, arc[1:]), zip(apse_ring(.16), apse_ring(.16)[1:])):
        for z, h in ((15.5, .95), (19.3, .4), (BASE, 1.9)):
            tint = GUTTER if z > 19 else STONE if z > 0 else GRANITE
            m.quad((*c, z), (*d, z), (*d, z + h), (*c, z + h), tint)
            m.quad((*c, z + h), (*d, z + h), (*b, z + h), (*a, z + h), tint)
    for k in (-1, 0, 1):
        a = k * .47
        x, y = 11.55 * sin(a), 20.1 + 11.55 * cos(a)
        w = m.wall((x + 1.4 * cos(a), y - 1.4 * sin(a)), (x - 1.4 * cos(a), y + 1.4 * sin(a)))
        arched(m, w, 1.4, 6.9, 2.05, 7.1, lit=k == 0, out=.14, cols=4)
    if m.detail:
        for i in range(7):
            a = -.66 + i * .22
            x, y = 11.66 * sin(a), 20.1 + 11.66 * cos(a)
            m.box(x, y, 16.5, .5, .2, 2.8, STONE if i % 2 else BRICK, -a)
            m.box(x, y, 14.7, .5, .35, .85, STONE, -a)
    for s in (-1, 1):
        ends = ((s * half, 11.8), (s * half, y1))
        w = m.wall(*(ends if s > 0 else ends[::-1]))
        L = w.length
        at = (lambda y: y - 11.8) if s > 0 else (lambda y: y1 - y)
        w.box(L / 2, 19.5, L, .7, .35, GUTTER, .15)
        w.box(at(23.6), 15.5, 9.4, .24, .85, STONE, .06)
        for i, y in enumerate((21.6, 25.8)):
            arched(m, w, at(y), 9.2, 1.45, 4.1, lit=i == (s > 0))
            if m.detail:
                w.arch(at(y), 17.4, .85, 1.35, STONE, .05, 6)
                w.arch(at(y), 17.5, .62, 1.12, PANE, .09, 6)
        if m.detail:
            for i in range(14):
                w.panel(at(19.4 + i * .65), 15.73, .32, .32, SILL, .2)
        # Side chapel, chimney and scrolled end pier.
        x = s * 9.8
        m.box(x, 15.0, 6, 3.4, 5.9, 10.6, BRICK, top=LOW, bottom=False)
        m.box(x, 15.0, 15.5, 3.6, 6.1, .8, STONE, bottom=True)
        m.box(x, 15.0, 16.45, 3.9, 6.4, .3, GUTTER, top=DECK)
        e = s * 11.5
        q = ((e, 12.05), (e, 17.95))
        v = m.wall(*(q if s > 0 else q[::-1]))
        arched(m, v, 2.95, 9.2, 1.45, 4.1, lit=s < 0)
        m.box(s * 8.75, 18.7, 6, 1.7, 1.5, 14.9, BRICK, top=LOUVER, bottom=False)
        m.box(s * 7.95, 28.35, BASE, 1.2, 1.2, 17.0, BRICK)
        m.box(s * 7.95, 28.35, 16.5, 1.35, 1.35, .5, STONE)
        m.box(s * 7.95, 28.35, 17.0, .9, 1.0, 3.2, STONE)
        if m.detail:
            for z, r in ((17.55, .5), (19.2, .36)):
                m.beam((s * 8.5, 27.8, z), (s * 8.5, 28.9, z), r, STONE, 10)


def low_block(m, x0, y0, x1, y1, h, tint=LOW):
    ring = rectangle((x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0)
    m.prism(ring, BASE, h - .35, BRICK, cap=False)
    m.box((x0 + x1) / 2, (y0 + y1) / 2, h - .35, x1 - x0 + .2, y1 - y0 + .2, .35, STONE, top=tint)
    m.box((x0 + x1) / 2, (y0 + y1) / 2, h - 1.75, x1 - x0 + .24, y1 - y0 + .24, .45, STONE, top=False)
    return m.walls(ring)


def sash(m, w, s, z, lit=False):
    if m.detail:
        w.panel(s, z - .18, 1.2, .18, STONE, .07)
        w.panel(s, z, .06, 2.0, SILL, .09)
        w.box(s, z + 2.05, .3, .18, .42, STONE, .04)
    if m.detail or lit:
        w.panel(s, z, .95, 2.0, GLOW if lit else PANE, .06)


def annexes(m):
    """Sacristies on both sides and the gabled chapel to the south."""
    for x0, x1, y0, side in ((8.0, 18.4, 11.0, 1), (-16.0, -8.0, 8.4, -1)):
        walls = low_block(m, x0, y0, x1, 28.3, 7.35)
        back, outer = walls[2], walls[1 if side > 0 else 3]
        for i in range(3):
            sash(m, back, back.length * (i + .7) / 3.6, 2.9, i == 1 and side < 0)
        for i in range(6):
            t = (i + .5) * outer.length / 6
            if side < 0 or t > 10.6:
                sash(m, outer, t, 2.9, i == 4)
    # Chapel, with its ridge off centre as surveyed.
    x0, x1, xr, y0, y1 = 17.9, 24.75, 20.3, 7.0, 21.0
    p = [(x0, BASE), (x1, BASE), (x1, 6.45), (xr, 9.0), (x0, 7.9)]
    slab(m, [(a, z + (.35 if z > 0 else 0)) for a, z in p], y0, y0 + .4, BRICK, STONE)
    slab(m, [(a, z + (.35 if z > 0 else 0)) for a, z in p], y1 - .4, y1, BRICK, STONE)
    m.quad((x1, y0, BASE), (x1, y1, BASE), (x1, y1, 6.45), (x1, y0, 6.45), BRICK)
    m.quad((x0, y1, BASE), (x0, y0, BASE), (x0, y0, 7.9), (x0, y1, 7.9), BRICK)
    m.quad((x1, y0 + .4, 6.45), (x1, y1 - .4, 6.45), (xr, y1 - .4, 9.0), (xr, y0 + .4, 9.0), TILE)
    m.quad((x0, y1 - .4, 7.9), (x0, y0 + .4, 7.9), (xr, y0 + .4, 9.0), (xr, y1 - .4, 9.0), TILE)
    arched(m, m.wall((x1, y1), (x0, y1)), 3.4, 2.4, 2.2, 4.0, True)
    side = m.wall((x1, y0), (x1, y1))
    for i in range(4):
        arched(m, side, 1.9 + i * 3.4, 2.2, 1.2, 2.8, i == 2)
    w = m.wall((x0, y0), (x1, y0))
    w.panel(4.4, 0, 1.9, 3.3, DOOR, .06)
    w.box(4.4, 3.7, 3.4, 1.7, .4, GUTTER, .85)
    for s in (2.95, 5.85):
        w.box(s, 0, .25, .25, 3.7, STONE, 1.4)
    m.light(*w.xy(4.4, 1.5), 3, 3.6, "ffcf94")


def build(m):
    front(m)
    tower(m, -14.2, -31.05, 0)
    tower(m, 14.2, -31.05, 1)
    nave(m)
    crossing(m)
    transept(m, -1)
    transept(m, 1)
    choir(m)
    annexes(m)
