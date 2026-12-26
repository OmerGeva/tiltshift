"""Colony Theatre, Miami Beach, 1935, with its later stage house.

Lincoln Road is on the negative Y side and Lenox Avenue on the positive X side.
Extents and roof heights follow the federal lidar. Sign lettering is left out.
"""
from math import cos, hypot, pi, sin

from art import clay, glass, leaf, lit, metal, warm, washed

PLACE = dict(
    name="Colony Theatre",
    at=[-80.13979392, 25.79017221],
    angle=181.6,
    group="attraction",
    view=[0, -3, 8, 19.95, 63, 151],
    detail=60,
    replace=[[[-10.1, -17.95], [5.2, -17.95], [7.65, -14.7], [7.65, 6], [10.9, 6], [10.9, 14],
              [10.1, 14], [10.1, 27.85], [-10.7, 27.85], [-10.7, 14], [-10.35, 14], [-10.35, -9.5], [-10.1, -9.5]]],
    lot=dict(ground=[[-10.2, -18.9], [5.6, -18.9], [8.6, -15], [11.3, -10], [11.3, 14.6], [12, 14.6],
                     [12, 20.6], [11, 20.6], [11, 27.9], [-10.8, 27.9], [-10.8, 13.9], [-10.45, 13.9],
                     [-10.45, -9.6], [-10.2, -9.6]], surface="plaza"),
)

WHITE = "f2eee6"
FACE = "f6f2ea"
SHADE = "dcd7cd"
KEYSTONE = "a59a86"             # carved coral stone, simplified to plain blocks
CARVING = "857a68"
BLACK = "22252a"
TILE = clay("98604b")
COPING = clay("98493a")
DECK = "a9b0b3"
SILVER = metal("c9cdce")
FRAME = "c4c6c3"
PANE = glass("3c5257")
LAMP = warm("3c5257")           # the same glass by day, lit at night
NEON = lit("efe9dd")
GREEN = "1f5a4c"
PEACH = "dd9a78"
TEAL = "6fb3a4"

# Low front block: a cut corner faces the crossing.
LOW = [(-10.1, -17.95), (5.2, -17.95), (7.65, -14.7), (7.65, -9.6), (-10.1, -9.6)]
MID = -1.55                     # middle of the pylon, marquee and lobby gable


def rim(m, a, b, z, za, zb, thick=.32, tint=WHITE, cap=None):
    """A parapet from A to B, outer face on its right. Its top may slope."""
    n = hypot(b[0] - a[0], b[1] - a[1])
    u, v = -(b[1] - a[1]) / n * thick, (b[0] - a[0]) / n * thick
    c, d = (b[0] + u, b[1] + v), (a[0] + u, a[1] + v)
    m.quad((*a, z), (*b, z), (*b, zb), (*a, za), tint)
    m.quad((*c, z), (*d, z), (*d, za), (*c, zb), tint)
    m.quad((*a, za), (*b, zb), (*c, zb), (*d, za), cap or tint)
    for p, q, t, s in ((d, a, za, 1), (c, b, zb, -1)):
        f = [(*p, z), (*q, z), (*q, t), (*p, t)]
        m.quad(*f[::s], tint)


def shop(m, w, s0, s1, n, lights=(), top=3.4):
    """Tall panes over a black tiled base, with a transom above."""
    w.panel((s0 + s1) / 2, .52, s1 - s0, top - .52, FRAME, .03)
    gap = (s1 - s0) / n
    for i in range(n):
        s = s0 + gap * (i + .5)
        tint = LAMP if i in lights else PANE
        w.panel(s, .62, gap - .12, 2.13, tint, .06)
        w.panel(s, 2.85, gap - .12, top - 2.95, tint, .06)


def base(m, w, s0, s1):
    w.box((s0 + s1) / 2, 0, s1 - s0, .12, .52, BLACK)
    if m.detail:
        n = round((s1 - s0) / .22)
        g = (s1 - s0) / n
        for i in range(n):
            s = s0 + g * i
            m.tri(w.pt(s, .3, .085), w.pt(s + g, .3, .085), w.pt(s + g / 2, .43, .085), WHITE)


def awning(m, w, s0, s1, out=1.4, high=4.1, low=3.5):
    """Green and white canvas, with a short valance."""
    n = round((s1 - s0) / (.26 if m.detail else .52)) | 1
    g = (s1 - s0) / n
    for i in range(n):
        a, b = s0 + g * i, s0 + g * (i + 1)
        tint = GREEN if i % 2 == 0 else "f3f1ea"
        m.quad(w.pt(a, low, out), w.pt(b, low, out), w.pt(b, high, .04), w.pt(a, high, .04), tint)
        m.quad(w.pt(a, low - .27, out), w.pt(b, low - .27, out), w.pt(b, low, out), w.pt(a, low, out), tint)
    m.quad(w.pt(s1, low - .02, out), w.pt(s0, low - .02, out), w.pt(s0, high - .02, .04), w.pt(s1, high - .02, .04), "77857d")
    for s, k in ((s0, 1), (s1, -1)):
        p = [w.pt(s, low, .04), w.pt(s, low, out), w.pt(s, high, .04)]
        m.tri(*p[::k], GREEN)


def front(m):
    """One-storey block along Lincoln Road, turning the corner to Lenox."""
    a, b, c, d, e = LOW
    m.cap([a, b, c, (7.55, -13.7), (-10.1, -13.7)], 5.1, DECK)
    for p, q in (((-10.1, -17.95), (-5.3, -17.95)), ((2.2, -17.95), b), (b, c), (c, (7.65, -13.75))):
        rim(m, p, q, 0, 5.45, 5.45, .3)
        w = m.wall(p, q)
        for i in range(3):
            w.panel(w.length / 2, 4.66 + i * .17, w.length, .085, BLACK, .025)
    rim(m, (-10.1, -13.75), a, 0, 5.45, 5.45, .3)
    w = m.wall(a, (-5.3, -17.95))
    shop(m, w, .35, 4.55, 5, (1, 2, 3))
    awning(m, w, .15, 4.7)
    m.light(-7.7, -18.7, 2.7, 3.2, "ffc78a")
    w = m.wall((2.2, -17.95), b)
    base(m, w, 0, w.length)
    shop(m, w, .3, 2.7, 3, (1,))
    awning(m, w, .1, 2.85)
    w = m.wall(b, c)
    base(m, w, 0, w.length)
    shop(m, w, .4, w.length - .4, 3, (0, 1))
    awning(m, w, .2, w.length - .2)
    m.light(7.1, -16.9, 2.7, 3, "ffc78a")
    w = m.wall(c, (7.65, -9.5))
    base(m, w, 0, w.length)
    shop(m, w, .6, 3.9, 3, (2,))
    awning(m, w, .3, 4.3, 1.55, 3.9, 3.45)


def entrance(m):
    """Recessed doors and a small box office below the marquee."""
    x0, x1, y, back, top = -4.7, 1.6, -17.95, -16.2, 3.25
    for x in (-5.0, 1.9):
        m.box(x, (y + back) / 2, 0, .6, back - y, top, WHITE, top=False, bottom=False)
    m.quad((x0, back, 0), (x1, back, 0), (x1, back, top), (x0, back, top), SHADE)
    m.quad((x0, back, top), (x1, back, top), (x1, y, top), (x0, y, top), "e9d9c4")
    m.quad((x0, y, .04), (x1, y, .04), (x1, back, .04), (x0, back, .04), "7d4540")
    w = m.wall((x0, back), (x1, back))
    for s in (1.15, 5.15):
        w.panel(s, .04, 1.9, 2.9, SILVER, .03)
        for d in (-.45, .45):
            w.panel(s + d, .3, .72, 1.95, LAMP, .06)
        w.panel(s, 2.4, 1.7, .45, LAMP, .06)
    # Half octagon booth, black granite below painted columns.
    ring = [(MID - 1.0, back), (MID - .95, -17.0), (MID - .5, -17.45), (MID + .5, -17.45), (MID + .95, -17.0), (MID + 1.0, back)]
    m.prism(ring, .04, 1.1, "2b2d30")
    m.prism(ring, 1.1, 2.35, LAMP, cap=False)
    m.prism(ring, 2.35, 2.75, PEACH)
    if m.detail:
        for x, yy in ring[1:5]:
            m.column(x, yy, 1.1, .085, 1.65, PEACH, 8, cap=False)
            for z in (1.35, 2.05):
                m.column(x, yy, z, .1, .13, TEAL, 8)
        w = m.wall(ring[2], ring[3])
        for i in range(4):
            s = .125 + .25 * i
            m.tri(w.pt(s, 2.4, .02), w.pt(s + .11, 2.7, .02), w.pt(s - .11, 2.7, .02), TEAL)
    # Blank attraction board in its stepped black frame.
    m.box(MID, y - .12, 2.68, 5.9, .3, .55, BLACK)
    m.box(MID, y - .28, 2.76, 5.5, .06, .33, warm("efece2"))
    m.box(MID, y - .12, 3.1, 4.4, .3, .15, BLACK)
    for x in (-3.7, .6):
        m.light(x, -19.2, 1.4, 2.7, "ffc58a")


def marquee(m):
    """Rounded canopy: black face, silver trim, neon lines, no letters."""
    def ring(o):
        x0, x1, y1, r = -5.1 - o, 1.9 + o, -21.35 - o, .65 + o
        n = 5 if m.detail else 2
        left = [(x0 + r - r * cos(pi / 2 * i / n), y1 + r - r * sin(pi / 2 * i / n)) for i in range(n + 1)]
        right = [(x1 - r + r * sin(pi / 2 * i / n), y1 + r - r * cos(pi / 2 * i / n)) for i in range(n + 1)]
        return [(x0, -18.05)] + left + right + [(x1, -18.05)]
    m.prism(ring(0), 3.2, 4.3, BLACK, cap=False)
    m.cap(ring(.02)[::-1], 3.22, washed("eccfc0"))
    m.prism(ring(.1), 3.2, 3.36, SILVER, cap=False)
    m.prism(ring(.1), 4.2, 4.33, SILVER, cap="9aa2a4", bottom=True)
    # Neon lines, open along the wall side.
    line = ring(.035)
    count = 3 if m.detail else 2
    for i in range(count):
        z = 3.4 + .76 * (i + .5) / count - .05
        for p, q in zip(line, line[1:]):
            m.quad((*p, z), (*q, z), (*q, z + .1), (*p, z + .1), NEON)
    if m.detail:
        for u in (.12, .3, .5, .7, .88):     # soffit downlights
            x = -5.1 + 7 * u
            m.box(x, -19.8, 3.17, .16, .16, .04, lit("ffd9a2"))
    # Soft uplight from the canopy onto the pylon.
    for dx in (-2.6, 0, 2.6):
        m.light(MID + dx, -18.8, 5.6, 2.3, "ffd9ae")
    for side in (-1, 1):
        x = MID + side * 3.4
        for y, r in ((-18.4, .25), (-20.95, .16)):
            m.beam((x - .25, y, 4.33 + r * .8), (x + .25, y, 4.33 + r * .8), r, SILVER, 12 if m.detail else 6)
            for s in (-1, 1):
                n = 12 if m.detail else 6
                pts = [(x + s * .25, y + r * cos(2 * pi * i / n), 4.33 + r * .8 + r * sin(2 * pi * i / n)) for i in range(n)]
                for p, q in zip(pts[1:], pts[2:]):
                    m.tri(*((pts[0], p, q) if s > 0 else (pts[0], q, p)), SILVER)
    for dx in (-3.1, 0, 3.1):
        m.beam((MID + dx, -18.4, 7.1), (MID + dx, -20.95, 4.4), .055, "dfdcd4", 5 if m.detail else 3)


def pylon(m):
    """Stepped and fluted front, 10.2 m at the center."""
    back = -17.05
    def slab(x0, x1, y, z0, z1, tint=FACE, cap=None):
        m.box((x0 + x1) / 2, (y + back) / 2, z0, x1 - x0, back - y, z1 - z0, tint, top=cap or tint, bottom=False)
    # The lintel above the entrance supports every tier.
    slab(-5.3, 2.2, -18.0, 3.25, 5.1)
    for side in (-1, 1):
        def x(u):
            return MID + side * u
        def pair(a, b):
            return tuple(sorted((x(a), x(b))))
        slab(*pair(2.55, 3.75), -18.28, 5.1, 8.05)
        slab(*pair(2.51, 3.79), -18.32, 8.05, 9.1, KEYSTONE)
        slab(*pair(1.4, 2.55), -18.02, 5.1, 8.5)
        slab(*pair(1.4, 2.55), -18.06, 8.5, 8.88, KEYSTONE)
        slab(*pair(1.0, 1.4), -18.16, 5.1, 9.45)
        slab(*pair(1.0, 1.42), -18.2, 9.45, 9.8, KEYSTONE)
        # Slim carved strip running down each end pier.
        m.box(x(3.15), -18.3, 3.3, .16, .1, 4.75, CARVING, bottom=False)
        if m.detail:
            for i in range(4):
                m.box(x(1.56 + i * .24), -18.05, 5.1, .1, .1, 3.4, FACE)
            # Abstract relief bars in place of the carved scrolls.
            for i in range(3):
                m.box(x(3.15), -18.34, 8.2 + i * .28, .9 - i * .14, .06, .1, CARVING)
            for u in (2.75, 3.55):
                m.box(x(u), -18.34, 8.2, .08, .06, .7, CARVING)
            for i in range(5):
                m.box(x(1.55 + i * .21), -18.08, 8.55, .08, .05, .28, CARVING)
    slab(MID - 1.0, MID + 1.0, -18.22, 5.1, 9.85)
    slab(MID - 1.04, MID + 1.04, -18.3, 9.85, 10.2, KEYSTONE)
    for i in range(5 if m.detail else 0):
        m.box(MID - .56 + i * .28, -18.25, 5.1, .1, .1, 4.75, FACE)
    if m.detail:
        for i in range(8):
            m.box(MID - .84 + i * .24, -18.32, 9.93, .12, .05, .18, CARVING)


def lobby(m):
    """Clay tile roof over the lobby, with a gable running behind the pylon."""
    x0, x1, y0, y1 = -10.2, 7.65, -14.0, -9.5
    eave, top = 7.38, 8.7
    left, right = MID - 3.35, MID + 3.35
    front_y = -17.05
    m.quad((x0, y0, eave), (left, y0, eave), (MID, y1, top), (x0, y1, top), TILE)
    m.quad((right, y0, eave), (x1, y0, eave), (x1, y1, top), (MID, y1, top), TILE)
    m.quad((left, front_y, eave), (MID, front_y, top), (MID, y1, top), (left, y0, eave), TILE)
    m.quad((MID, front_y, top), (right, front_y, eave), (right, y0, eave), (MID, y1, top), TILE)
    m.beam((MID, front_y, top + .02), (MID, y1, top + .02), .1, COPING, 5)
    wall = y0 + .25
    for a, b in ((-10.1, left + .2), (right - .2, 7.55)):
        m.quad((a, wall, 5.1), (b, wall, 5.1), (b, wall, eave), (a, wall, eave), WHITE)
        m.box((a + b) / 2, wall - .04, 7.1, b - a, .1, .12, WHITE)
    a, b = left + .2, right - .2
    m.quad((a, wall, 5.1), (a, front_y, 5.1), (a, front_y, eave + .05), (a, wall, eave + .05), WHITE)
    m.quad((b, front_y, 5.1), (b, wall, 5.1), (b, wall, eave + .05), (b, front_y, eave + .05), WHITE)
    # Raked end walls with a tile edge. The Lenox side is in full view.
    for x, s in ((-10.1, -1), (7.6, 1)):
        p = [(x, wall, 0), (x, y1, 0), (x, y1, top), (x, wall, eave + .05)]
        m.quad(*p[::s], WHITE)
        m.beam((x, y0, eave + .03), (x, y1, top + .03), .12, COPING, 5)
    if m.detail:
        # Barrel tile ends along the eave, and one vent grille.
        for a, b in ((x0, left), (right, x1)):
            n = round((b - a) / .34)
            for i in range(n):
                x = a + (b - a) * (i + .5) / n
                m.beam((x, y0 - .03, eave), (x, y0 + .35, eave + .1), .09, TILE, 5)
        for x in (3.3, -6.2):
            m.box(x, wall - .02, 6.3, 1.1, .08, .42, "9b9f9e")
            for i in range(4):
                m.box(x, wall - .07, 6.35 + i * .09, 1.0, .04, .035, "5d6264")


def auditorium(m):
    x0, x1, y0, y1 = -10.35, 7.45, -9.55, 14
    m.quad((x1, y0, 0), (x1, y1, 0), (x1, y1, 11.0), (x1, y0, 11.4), WHITE)
    m.quad((x0, y1, 0), (x0, y0, 0), (x0, y0, 11.4), (x0, y1, 11.0), WHITE)
    m.quad((x0, y0, 11.42), (x1, y0, 11.42), (x1, 9, 11.02), (x0, 9, 11.02), DECK)
    m.quad((x0, 9, 11.02), (x1, 9, 11.02), (x1, y1, 11.02), (x0, y1, 11.02), DECK)
    rim(m, (x1, y0), (x1, y1), 11.0, 11.65, 11.6, .3, WHITE, COPING)
    rim(m, (x0, y1), (x0, y0), 11.0, 11.3, 11.65, .3)
    # A shallow gable parapet above the lobby roof, with three black lines.
    for a, za, b, zb in ((x0, 11.68, MID, 12.28), (MID, 12.28, x1, 11.65)):
        rim(m, (a, y0), (b, y0), 0, za, zb, .35)
        m.beam((a, y0 + .1, za + .02), (b, y0 + .1, zb + .02), .13, COPING, 5 if m.detail else 4)
        for i in range(3):
            d = .32 + i * .18
            m.quad((a, y0 - .03, za - d - .09), (b, y0 - .03, zb - d - .09),
                   (b, y0 - .03, zb - d), (a, y0 - .03, za - d), BLACK)
    for x, y in ((2.5, -6.4), (-5.5, -5.5), (-4.2, -7.4)):
        m.column(x, y, 11.2, .2, .4, "d9dcda", 8)
        m.column(x, y, 11.6, .33, .14, "d9dcda", 8, .1)


def side(m):
    """Exits, low walls and the planted strip along Lenox Avenue."""
    x = 7.45
    w = m.wall((x, -9.5), (x, 14))
    # Canopied exit, then a ramp between low walls to a second door.
    m.box(8.45, .35, 3.95, 2.0, 2.3, .22, WHITE)
    for s, light in ((9.85, True), (17.0, False)):
        w.panel(s, .02, 1.95, 2.45, FRAME, .03)
        for d in (-.45, .45):
            w.panel(s + d, .08, .82, 2.27, "56605f", .06)
        if light:
            m.light(8.5, .35, 3.6, 2.8, "ffcf96", True)
    for a, b, c, d in ((7.5, 10.9, 1.8, 2.0), (10.7, 10.9, 2.0, 6.0), (9.0, 9.2, 3.0, 6.0)):
        m.box((a + b) / 2, (c + d) / 2, 0, b - a, d - c, 1.25, WHITE)
    m.box((7.45 + 10.9) / 2, 7.15, 3.95, 3.45, 2.3, .22, WHITE)
    m.box(10.75, 6.12, 0, .25, .25, 3.95, WHITE)
    # Walled service room against the stage house.
    ring = [(7.45, 8.3), (10.9, 8.3), (10.9, 14), (7.45, 14)]
    m.cap(ring, 4.6, DECK)
    rim(m, ring[0], ring[1], 0, 6.2, 6.2, .3)
    rim(m, ring[1], ring[2], 0, 6.2, 6.2, .3)
    for i in range(8):
        h = .85 + .12 * sin(i * 2.4)
        m.dome(8.35 + .12 * cos(i * 2), -8.8 + i * .98, 0, .68, h, leaf("4d7a45"), 8 if m.detail else 5, 3 if m.detail else 2)
    m.tree(9.2, -6.2, 0, 8.6, "palm")


def stage(m):
    """Tall stage house of the later renovation, with its rooftop plant."""
    x0, x1, y0, y1, deck = -10.7, 10.12, 14, 27.9, 21.82
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.cap(ring, deck, DECK)
    tops = [(x0, 22.9), (-6, 23.42), (MID, 23.92), (3, 23.38), (6.9, 22.95), (7.15, 22.95), (7.15, 22.45), (x1, 22.4)]
    for (a, za), (b, zb) in zip(tops, tops[1:]):
        if b - a > .01:
            rim(m, (a, y0), (b, y0), 0, za, zb, .35)
    rim(m, (x1, y0), (x1, y1), 0, 22.35, 22.35, .3)
    rim(m, (x1, y1), (x0, y1), 0, 22.45, 22.45, .3)
    rim(m, (x0, y1), (x0, y0), 0, 22.7, 22.7, .3)
    # Rooftop: hatch house, chillers, louvered units and a duct run.
    m.box(-1.6, 26.35, deck, 6.6, 3.0, 2.33, "c3c8c9")
    m.box(5.0, 26.2, deck, 3.4, 2.2, .55, "b7bcbc")
    big = "cfd3d1"
    m.box(-6.95, 23.05, deck + .3, 3.3, 4.2, 2.6, big)
    m.box(-6.95, 23.05, deck, 2.9, 3.8, .3, "6f7577", top=False)
    for x, y, a, b, h, tint in ((-3, 20, 3.8, 1.8, 1.08, "8d7465"), (8.0, 20.9, 1.7, 3.2, .45, "95604a"),
                                (5.7, 22.2, 2.6, 2.3, 1.9, big), (.05, 23.1, 1.3, 2.0, 2.05, big),
                                (1.0, 16.9, 1.6, 2.7, 2.25, big), (-6.1, 17, 1.7, 1.5, 1.7, big),
                                (5.5, 16.5, 1.4, .9, 1.25, big), (-1.4, 17.5, 1.1, 1.0, .9, "a9aeae")):
        m.box(x, y, deck, a, b, h, tint)
    fans = [(-7.7, 22.0), (-6.2, 22.0), (-7.7, 24.0), (-6.2, 24.0)]
    for x, y in fans:
        m.column(x, y, deck + 2.9, .58, .08, "343a3c", 14 if m.detail else 6)
    for x, y, z, r in ((1, 16.2, 2.25, .55), (1, 17.6, 2.25, .55), (.05, 23.1, 2.05, .5), (5.1, 22.2, 1.9, .5),
                       (-6.1, 17, 1.7, .5)):
        m.column(x, y, deck + z, r, .07, "343a3c", 12 if m.detail else 6)
    if m.detail:
        for a, b in (((-2.4, 16.2), (-5, 16.2)), ((-5, 16.2), (-5, 19)), ((1.5, 24.4), (4.2, 23.6)),
                     ((4.2, 23.6), (8.8, 24.4)), ((-.6, 21.5), (-5.2, 21.5))):
            m.beam((*a, deck + .2), (*b, deck + .2), .06, "8c9294", 4)
        for i in range(9):
            m.box(-3, 19.08, deck + .1 + i * .1, 3.6, .04, .04, "6d584c")
    # Stage door under a flat canopy on Lenox, service doors on the alley.
    m.box(10.95, 17.75, 4.8, 1.65, 4.5, .2, WHITE)
    w = m.wall((x1, y0), (x1, y1))
    w.panel(3.7, .02, 1.95, 2.45, FRAME, .03)
    for d in (-.45, .45):
        w.panel(3.7 + d, .08, .82, 2.27, LAMP if d < 0 else "56605f", .06)
    m.light(11, 17.75, 4.5, 3, "ffcf96", True)
    w = m.wall((x1, y1), (x0, y1))
    w.panel(5.6, .02, 3.2, 4.2, "8f9593", .03)
    w.panel(12.5, .02, 1.1, 2.3, "7b8280", .03)
    if m.detail:
        for i in range(1, 14):
            w.panel(5.6, .3 * i, 3.1, .03, "747a79", .045)
        for s in (3.2, 17.4):
            m.beam(w.pt(s, .2, .1), w.pt(s, 21.6, .1), .07, SHADE, 5)


def build(m):
    front(m)
    entrance(m)
    pylon(m)
    marquee(m)
    lobby(m)
    auditorium(m)
    side(m)
    stage(m)
    # Kitchen exhaust on the low roof, east of the pylon.
    m.box(-6.3, -15.1, 5.1, 1.5, 1.4, 1.2, metal("a4a9a9"))
    m.column(-6.3, -15.1, 6.3, .5, .5, SILVER, 12 if m.detail else 7)
    m.box(-8.6, -14.8, 5.1, 1.5, .8, .85, metal("b9bdbb"))
