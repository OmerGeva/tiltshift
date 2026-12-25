"""The Franklin Institute, Philadelphia. Windrim's two stone ranges of the 1930s,
the Mandell Center and dome theater behind them, and the 2014 pavilion.

20th Street is on the negative Y side and Winter Street on the positive X side.
Extents and roof heights follow the 2015 federal lidar.
"""
from math import cos, pi, sin, tau

from art import (ashlar, glass, masonry, metal, pavers,
                 standing_seam, warm, washed, window)

OUTLINE = [[-56.2, -42.1], [-13.3, -42.1], [-13.3, -48.1], [16.3, -48.1], [16.3, -42.1],
           [59.1, -42.1], [59.1, -1.2], [63.9, -1.2], [63.9, 28.2], [59.1, 28.2], [59.1, 69.9],
           [43.4, 69.9], [43.4, 34.5], [31.4, 34.5], [31.4, 31], [27.6, 31], [27.6, 46],
           [23, 57.4], [11.7, 62], [0.4, 57.4], [-4.3, 47], [-8.6, 53], [-20.4, 53],
           [-20.4, 48], [-36.6, 48], [-36.6, 9.3], [-53.4, 9.3], [-53.4, 4.4], [-56.2, 4.4]]

PLACE = dict(
    name="The Franklin Institute",
    at=[-75.1731, 39.9582],
    angle=80.55,
    group="attraction",
    view=[2, -4, 11, 17.95, 56, -52],
    detail=95,
    replace=[OUTLINE],
    # The notches are the paved loading court and the Race Street drive.
    lot=dict(ground=[[-62, -61.6], [66.5, -61.6], [66.5, 75], [38.8, 75], [38.8, 36],
                     [28.6, 36], [28.6, 75], [-62, 75], [-62, 17.4], [-54.2, 17.4],
                     [-54.2, 11], [-62, 11]], surface="lawn",
             driveway=dict(path=[[1.5, -60.2], [1.5, -61.5]], width=15, color="c3baa9")),
)

STONE = ashlar("d3c9b6")
BASE = masonry("c2b8a5")
TRIM = "ddd4c3"
SHADOW = "9d9484"
CAPITAL = "e0d7c6"
NEW = ashlar("cbbda5")               # pavilion and Mandell Center
CHECK = ashlar("ddd4c4")
ROOF = "aeb0ae"
TAUPE = "a09686"
LEAD = standing_seam("959b87")
STEEL = "a3a8a9"
DARK = metal("41474a")
VERDIGRIS = metal("5d7d74")
PANE = glass("3a474f")
ROOM = window("3a474f")
GREEN = glass("4f8078")
SKY = glass("c8d6d6")
WALK = "c3baa9"
PLAZA = pavers("cbbfa9")
ASPHALT = "6f7071"

FLOOR = 4.8                          # portico floor
BAND = 5.0                           # top of the rusticated base
ARCH = 18.9                          # underside of the entablature
CORNICE = 22.2
PARAPET = 25.0
ATTIC = 27.4
MID = 1.5                            # axis of the 20th Street portico
SIDE = 13.5                          # axis of the Winter Street portico


def box(m, x0, y0, x1, y1, z0, z1, tint, top=None):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z0, x1 - x0, y1 - y0, z1 - z0, tint, top=top, bottom=False)


def curb(m, x0, y0, x1, y1, z0, z1, t, tint):
    """A parapet: outer face, coping and inner face."""
    out = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    inn = [(x0 + t, y0 + t), (x1 - t, y0 + t), (x1 - t, y1 - t), (x0 + t, y1 - t)]
    m.sides(out, z0, out, z1, tint)
    m.sides(out, z1, inn, z1, tint)
    m.sides(inn, z1, inn, z0, tint)


def ledge(m, w, s0, s1, z0, z1, out, tint=TRIM):
    """A straight moulding standing out from a wall."""
    w.box((s0 + s1) / 2, z0, s1 - s0, out, z1 - z0, tint, out / 2)


def lit_room(k):
    return (k * 7919 + 131) % 101 % 5 == 0


def opening(m, w, s, z, width, h, key, across=2, up=3, sill=True, out=.03):
    if m.detail:
        w.panel(s, z - .12, width + .42, h + .34, SHADOW, out)
    w.panel(s, z, width, h, ROOM if lit_room(key) else PANE, out + .035)
    if m.detail:
        for i in range(1, across):
            w.panel(s - width / 2 + width * i / across, z, .09, h, DARK, out + .07)
        for i in range(1, up):
            w.panel(s, z + h * i / up, width, .09, DARK, out + .075)
        if sill:
            w.box(s, z - .32, width + .6, .34, .22, TRIM, .17)


def pilaster(m, w, s, width=1.05):
    if not m.detail:
        w.panel(s, BAND + .5, width, ARCH - BAND - .5, TRIM, .1)
        return
    w.box(s, BAND + .5, width + .3, .4, .45, TRIM, .2)
    w.box(s, BAND + .95, width, .26, ARCH - BAND - 2.35, STONE, .13, top=False)
    capital(m, w, s, width, .13)


def capital(m, w, s, width, out):
    """Two flaring tiers and an abacus stand in for carved leaves."""
    z = ARCH - 1.4
    for k, (a, h) in enumerate(((.12, .5), (.3, .5))):
        w.box(s, z + k * .55, width + a, .3 + a, h, CAPITAL, out + .04)
    w.box(s, ARCH - .27, width + .5, .75, .27, TRIM, out + .1)


def bay(m, w, s, key, base=True):
    opening(m, w, s, 6.8, 2.05, 5.0, key)
    opening(m, w, s, 14.1, 1.95, 2.9, key + 200, up=2)
    if base:
        opening(m, w, s, 1.25, 1.55, 2.5, key + 400, up=2, sill=False, out=.33)


def entablature(m, w, a, b, joints=True):
    ledge(m, w, a, b, ARCH, ARCH + .75, .14)
    ledge(m, w, a - .25, b + .25, 21.05, 21.55, .42, SHADOW)
    ledge(m, w, a - .85, b + .85, 21.55, CORNICE, .9)
    if m.detail and joints:
        n = round((b - a) / 2.3)
        for i in range(n):
            w.box(a + (b - a) * (i + .5) / n, 21.18, .4, .72, .37, TRIM, .36)


def base(m, w, a, b):
    ledge(m, w, a - .3, b + .3, 0, BAND - .35, .3, BASE)
    ledge(m, w, a - .45, b + .45, BAND - .35, BAND + .1, .45)
    if m.detail:
        ledge(m, w, a - .45, b + .45, 0, .75, .5, BASE)
        for i in range(1, 5):
            w.panel((a + b) / 2, .75 + i * .76, b - a, .06, SHADOW, .315)


def wing(m, w, a, b, first, step, key, end):
    """Five bays under a balustrade, then a corner pavilion with one bay."""
    lo, hi = min(a, b), max(a, b)
    base(m, w, lo, hi)
    entablature(m, w, lo, hi)
    for i in range(5):
        bay(m, w, first + step * i, key + i)
    for i in range(6):
        pilaster(m, w, first + step * (i - .5), 1.0)
    bay(m, w, end, key + 31)
    for d in (-2.6, 2.6):
        pilaster(m, w, end + d)
    for i in range(5):                # open balusters read as dark slots
        s = first + step * i
        w.panel(s, CORNICE + .75, 3.1, 1.3, SHADOW, -.03 + .06)
        if m.detail:
            for k in range(5):
                w.box(s - 1.28 + k * .64, CORNICE + .75, .2, .16, 1.3, CAPITAL, .08, top=False)
    ledge(m, w, lo, hi, PARAPET - .3, PARAPET, .16)


def triangle(m, w, s, half, z0, z1, near, far, tint):
    """A gabled prism between two distances from the wall."""
    p = [w.pt(s - half, z0, far), w.pt(s + half, z0, far), w.pt(s, z1, far)]
    q = [w.pt(s - half, z0, near), w.pt(s + half, z0, near), w.pt(s, z1, near)]
    m.tri(*p, tint)
    m.quad(q[0], p[0], p[2], q[2], tint)
    m.quad(p[1], q[1], q[2], p[2], tint)


def rake(m, w, s, half, z0, z1, out, depth, t):
    """The two raking cornices of a pediment."""
    for side in (-1, 1):
        a = [(s + side * half, z0), (s, z1), (s, z1 - t), (s + side * (half - t * 2.6), z0)]
        if side > 0:
            a = a[::-1]
        f = [w.pt(u, v, out) for u, v in a]
        g = [w.pt(u, v, out - depth) for u, v in a]
        m.quad(*f[::-1], TRIM)
        for i in range(4):
            j = (i + 1) % 4
            m.quad(f[i], f[j], g[j], g[i], TRIM)


def portico(m, w, c, key, doors):
    """Six giant columns before a recess. The wall frame is its front plane."""
    n = 16 if m.detail else 8
    half, back, col = 14.8, -2.6, 1.55
    # The podium, the piers, and everything carried above the recess
    w.box(c, 0, 25.4, 5.5, FLOOR - .35, BASE, .15)
    w.box(c, FLOOR - .35, 25.9, 5.75, .35, TRIM, .15)
    for side in (-1, 1):
        w.box(c + side * 13.05, 0, 3.5, 2.6, ARCH, STONE, -1.3, top=False)
        ledge(m, w, c + side * 13.75 - 1.05, c + side * 13.75 + 1.05, 0, BAND, .3, BASE)
    w.box(c, ARCH, 2 * half, 2.6, CORNICE - ARCH, STONE, -1.3)
    w.box(c, ARCH, 23.2, 2.4, 21.05 - ARCH, STONE, 1.2)
    w.box(c, 21.05, 24.0, 2.6, .5, SHADOW, 1.3)
    w.box(c, 21.55, 25.2, 2.9, CORNICE - 21.55, TRIM, 1.45)
    for side in (-1, 1):
        a, b = sorted((c + side * 12.6, c + side * (half + .85)))
        ledge(m, w, a, b, 21.55, CORNICE, .9)
    # Tympanum left blank, as built
    triangle(m, w, c, 12.0, CORNICE, 26.0, -.4, 2.25, STONE)
    rake(m, w, c, 12.6, CORNICE, 26.4, 2.9, 3.3, .62)
    if m.detail:
        for i in range(20):
            w.box(c - 11.4 + 1.2 * i, 21.18, .42, .3, .37, TRIM, 2.72)
    # Back wall of the recess
    for i in range(5):
        s = c - 8.4 + 4.2 * i
        opening(m, w, s, FLOOR + (.05 if doors else .8), 2.2, 6.6 if doors else 5.6, key + i, out=back + .04, sill=False)
        opening(m, w, s, 14.1, 1.95, 2.9, key + i + 6, up=2, out=back + .04, sill=False)
    for i in range(6):
        s = c - 10.5 + 4.2 * i
        x, y = w.xy(s, col)
        w.box(s, FLOOR, 1.95, 1.95, .5, TRIM, col)
        if m.detail:
            m.lathe(x, y, [(.95, FLOOR + .5), (.95, FLOOR + .72), (.78, FLOOR + .85)], TRIM, n)
            for k in range(6):        # flutes as thin shaded strips
                a = tau * k / 6
                m.wire((x + .715 * cos(a), y + .715 * sin(a), FLOOR + 1.1),
                       (x + .63 * cos(a), y + .63 * sin(a), ARCH - 1.7), .035, SHADOW)
        m.column(x, y, FLOOR + .5, .72, ARCH - FLOOR - 2.0, STONE, n, upper=.62, cap=False)
        m.lathe(x, y, [(.62, ARCH - 1.5), (.78, ARCH - .95), (.72, ARCH - .9), (1.0, ARCH - .28)], CAPITAL, n)
        w.box(s, ARCH - .28, 1.85, 1.85, .28, TRIM, col)
        if m.detail:
            w.box(s, BAND, 1.05, .3, ARCH - BAND, STONE, back + .15, top=False)
            capital(m, w, s, 1.05, back + .15)


def attic(m, x0, y0, x1, y1, z0):
    box(m, x0, y0, x1, y1, z0, 27.0, STONE, ROOF)
    curb(m, x0 - .25, y0 - .25, x1 + .25, y1 + .25, 26.75, ATTIC, .75, TRIM)


def ranges(m):
    """The 1930s building: an L of two ranges, each with a portico on its axis."""
    box(m, -55.3, -41.7, 58.8, -26.3, 0, 23.05, STONE, ROOF)
    box(m, 43.4, -26.3, 58.8, 69.6, 0, 23.05, STONE, ROOF)
    curb(m, -55.4, -41.8, -13.3, -26.4, CORNICE, PARAPET, .7, STONE)
    ring = [(16.3, -41.8), (58.9, -41.8), (58.9, -1.2), (57.9, -1.2), (57.9, -40.8), (16.3, -40.8)]
    m.sides(ring, 23.0, ring, PARAPET, STONE)
    m.cap(ring, PARAPET, TRIM)
    curb(m, 43.3, 28.2, 58.9, 69.7, CORNICE, PARAPET, .7, STONE)
    # Slightly raised roof over the north corner pavilion
    box(m, 43.6, -40.8, 57.9, -26.4, 23.05, 24.0, TRIM, "c4bbab")

    east = m.wall((-55.3, -41.7), (58.8, -41.7))
    wing(m, east, 72.2, 114.1, 76.5, 4.6, 1, 107.0)
    wing(m, east, 0, 41.4, 37.1, -4.6, 12, 7.0)
    north = m.wall((58.8, -41.7), (58.8, 69.6))
    wing(m, north, 0, 39.8, 36.2, -4.6, 23, 7.0)
    wing(m, north, 70.4, 111.3, 74.2, 4.6, 34, 104.3)

    # Race Street and 21st Street ends, one framed bay each
    for a, b, key in (((-55.3, -26.4), (-55.3, -41.7), 47), ((58.8, 69.6), (43.4, 69.6), 52)):
        w = m.wall(a, b)
        base(m, w, 0, w.length)
        entablature(m, w, 0, w.length)
        bay(m, w, w.length / 2, key)
        for d in (-2.6, 2.6):
            pilaster(m, w, w.length / 2 + d)
        ledge(m, w, 0, w.length, PARAPET - .3, PARAPET, .16)
    # Plain court side of the Winter Street range
    w = m.wall((43.4, 69.6), (43.4, 34.5))
    ledge(m, w, 0, w.length, 21.6, CORNICE, .5)
    for i in range(7):
        s = 2.7 + 4.6 * i
        if 9.2 < s < 19:
            continue
        for k, (z, h) in enumerate(((1.4, 2.4), (6.8, 4.4), (14.1, 2.8))):
            opening(m, w, s, z, 1.9, h, 60 + i * 3 + k, up=2)

    # Main entrance block and its attic
    box(m, -13.3, -42.5, 16.3, -29.0, 0, CORNICE, STONE)
    attic(m, -12.9, -44.7, 15.9, -29.2, CORNICE)
    box(m, -9.5, -31.6, 6.0, -29.3, 27.0, 28.6, STONE, ROOF)
    portico(m, m.wall((-13.3, -45.1), (16.3, -45.1)), 14.8, 70, True)
    # Winter Street block
    box(m, 39.2, -1.3, 58.5, 28.3, 0, CORNICE, STONE)
    attic(m, 39.4, -.9, 60.7, 28.3, CORNICE)
    n = m.wall((61.1, -1.3), (61.1, 28.3))
    portico(m, n, 14.8, 81, False)
    for i, s in enumerate((6.4, 10.6, 14.8, 19.0, 23.2)):
        door = 0 < i < 4
        opening(m, n, s, .1 if door else 1.4, 1.75 if door else 1.2, 3.4 if door else 1.9,
                90 + i, up=2, sill=False, out=2.92)
    if m.detail:                      # bronze balcony fronts between the columns
        for i in range(5):
            s = 14.8 - 8.4 + 4.2 * i
            n.box(s, FLOOR + 1.05, 2.3, .1, .09, VERDIGRIS, 2.3)
            n.box(s, FLOOR + .12, 2.3, .1, .09, VERDIGRIS, 2.3)
            for k in range(8):
                n.box(s - 1.05 + .3 * k, FLOOR + .2, .07, .07, .85, VERDIGRIS, 2.3, top=False)


def hall(m):
    """The memorial hall: a tall square room under a shallow gable."""
    x0, x1, y0, y1, eave, ridge = -13.4, 16.6, -29.0, .3, 29.4, 34.7
    box(m, x0, y0, x1, y1, 0, 28.6, STONE, STONE)
    box(m, x0 - .5, y0 - .3, x1 + .5, y1 + .3, 28.3, 28.8, SHADOW)
    box(m, x0 - 1, y0 - .8, x1 + 1, y1 + .6, 28.8, eave, TRIM)
    a, b, c, d = x0 - 1, x1 + 1, y0 - .8, y1 + .6
    m.quad((a, d, eave), (a, c, eave), (MID, c, ridge), (MID, d, ridge), LEAD)
    m.quad((b, c, eave), (b, d, eave), (MID, d, ridge), (MID, c, ridge), LEAD)
    m.tri((a, c, eave), (b, c, eave), (MID, c, ridge), STONE)
    m.tri((b, d, eave), (a, d, eave), (MID, d, ridge), STONE)
    if m.detail:
        w = m.wall((a, c), (b, c))
        rake(m, w, w.length / 2, w.length / 2 + .15, eave, ridge + .1, .3, .3, .6)
        w.arch(w.length / 2, eave + .7, 1.7, 2.5, SHADOW, .05, 6)
        for k in range(5):            # standing ribs on the metal roof
            y = c + 6.1 * (k + .5)
            for u in (a, b):
                m.beam((u, y, eave + .05), (MID, y, ridge + .05), .06, "858b78", 3)
    # Glazed panel straddling the ridge
    rise = (ridge - eave) / (MID - a)
    for side in (-1, 1):
        e = MID + side * 6.3
        z = ridge - 6.3 * rise + .4
        q = [(e, -20.4, z), (e, -8.0, z), (MID, -8.0, ridge + .55), (MID, -20.4, ridge + .55)]
        m.quad(*(q if side > 0 else q[::-1]), SKY)
        for y, flip in ((-20.4, 1), (-8.0, -1)):
            t = [(e, y, z - .4), (MID, y, ridge), (MID, y, ridge + .55), (e, y, z)]
            m.quad(*(t if side * flip < 0 else t[::-1]), STEEL)
        t = [(e, -20.4, z - .4), (e, -8.0, z - .4), (e, -8.0, z), (e, -20.4, z)]
        m.quad(*(t if side > 0 else t[::-1]), STEEL)
        if m.detail:
            for k in range(1, 6):
                y = -20.4 + 12.4 * k / 6
                m.beam((e, y, z + .05), (MID, y, ridge + .6), .05, STEEL, 3)
    # Semicircular windows high on the two flanks
    for w in (m.wall((x0, y1), (x0, y0)), m.wall((x1, y0), (x1, y1))):
        n = 14 if m.detail else 8
        s, r = w.length / 2, 4.1
        for k, (rad, tint) in enumerate(((r + .5, SHADOW), (r, PANE))):
            if k == 0 and not m.detail:
                continue
            for i in range(n):
                p, q = (w.pt(s + rad * cos(pi * j / n), 23.6 + rad * sin(pi * j / n), .04 + .05 * k) for j in (i, i + 1))
                m.tri(w.pt(s, 23.6, .04 + .05 * k), p, q, tint)
        if m.detail:
            for d in (-1.35, 1.35):
                w.box(s + d, 23.6, .35, .2, 3.8, TRIM, .12)


def hip(m, x0, y0, x1, y1, z0, z1, inset, tint, ribs=0):
    """A four-sided glass roof. A zero inset difference makes a pyramid."""
    y = (y0 + y1) / 2
    p, q = (x0 + inset, y, z1), (x1 - inset, y, z1)
    a, b, c, d = (x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)
    m.quad(a, b, q, p, tint)
    m.quad(c, d, p, q, tint)
    m.tri(b, c, q, tint)
    m.tri(d, a, p, tint)
    if m.detail:
        for u, v in ((a, p), (b, q), (c, q), (d, p), (p, q)):
            m.beam(u, v, .07, STEEL, 3)
        for k in range(1, ribs):
            t = k / ribs
            x = x0 + (x1 - x0) * t
            top = min(1, (x - x0) / inset, (x1 - x) / inset)
            for e in (y0, y1):
                m.wire((x, e, z0 + .04), (x, e + (y - e) * top, z0 + (z1 - z0) * top + .04), .04, STEEL)


def skylights(m):
    # South of the entrance: a hipped glass roof beside a grey monitor
    box(m, -48.6, -36.4, -36.8, -28.2, 23.05, 23.4, TRIM)
    hip(m, -48.4, -36.2, -37.0, -28.4, 23.4, 25.0, 4.0, SKY, 8)
    box(m, -36.4, -37.4, -20.0, -27.3, 23.05, 23.9, STEEL)
    a, b, c, d = -36.4, -20.0, -37.4, -27.3
    y = (c + d) / 2
    m.quad((a, c, 23.9), (b, c, 23.9), (b, y, 25.6), (a, y, 25.6), standing_seam(ROOF))
    m.quad((b, d, 23.9), (a, d, 23.9), (a, y, 25.6), (b, y, 25.6), standing_seam(ROOF))
    m.tri((b, c, 23.9), (b, d, 23.9), (b, y, 25.6), STEEL)
    m.tri((a, d, 23.9), (a, c, 23.9), (a, y, 25.6), STEEL)
    box(m, -18.4, -38.5, -15.0, -29.0, 23.05, 25.0, STEEL)
    box(m, 16.4, -38.4, 19.3, -29.4, 23.05, 26.4, STEEL)
    # North of it: five sawtooth monitors
    y0, y1 = -38.6, -29.4
    for x, e in ((19.5, 22.7), (23.0, 27.2), (27.5, 31.6), (32.0, 36.0), (36.5, 40.8)):
        m.quad((x, y0, 23.4), (e, y0, 25.4), (e, y1, 25.4), (x, y1, 23.4), "e2e5e2")
        m.quad((e, y0, 23.05), (e, y1, 23.05), (e, y1, 25.4), (e, y0, 25.4), SKY)
        m.quad((x, y0, 23.05), (e, y0, 23.05), (e, y0, 25.4), (x, y0, 23.4), "cfd3d1")
        m.quad((e, y1, 23.05), (x, y1, 23.05), (x, y1, 23.4), (e, y1, 25.4), "cfd3d1")
        m.quad((x, y1, 23.05), (x, y0, 23.05), (x, y0, 23.4), (x, y1, 23.4), "cfd3d1")
    box(m, 17.6, -27.8, 43.6, -26.3, 23.05, 24.3, STONE)
    # Roofs around the planetarium's square glass pyramid
    box(m, 16.6, -26.3, 43.4, .3, 0, 21.1, STONE, ROOF)
    box(m, 36.8, -20.2, 43.4, -1.3, 21.1, 23.05, STONE, ROOF)
    box(m, 16.6, -26.3, 43.4, -20.2, 21.1, 23.05, STONE, ROOF)
    hip(m, 24.6, -19.2, 35.6, -8.6, 21.1, 24.2, 5.5, SKY, 6)
    for x, y, w, d, h in ((20, -5, 2.6, 3.4, 1.3), (24, -5.5, 2.2, 2.6, 1.0), (28.5, -4.6, 3.4, 2.0, .8)):
        m.box(x, y, 21.1, w, d, h, STEEL)


def pavilion(m):
    """Karabots Pavilion. The kinetic artwork on its bay is not reproduced."""
    box(m, -55.3, -26.3, -13.4, 4.4, 0, 22.6, NEW, TAUPE)
    curb(m, -55.3, -26.3, -13.4, 4.4, 22.4, 23.1, .6, NEW)
    box(m, -55.35, 3.2, -36.6, 4.45, 22.6, 24.8, NEW, TRIM)
    box(m, -55.35, -1.6, -54.1, 3.2, 22.6, 24.8, NEW, TRIM)
    box(m, -49.2, 4.4, -36.6, 7.4, 0, 22.9, "8b8477", ROOF)
    w = m.wall((-55.3, 4.4), (-55.3, -26.3))
    # Projecting glazed bay with a plain ribbed metal front
    box(m, -58.7, -25.0, -55.3, -3.1, 5.6, 19.3, GREEN, STEEL)
    box(m, -58.9, -25.2, -55.3, -2.9, 5.3, 5.9, DARK)
    box(m, -58.9, -25.2, -55.3, -2.9, 18.9, 19.3, DARK, STEEL)
    w.panel(18.45, 5.9, 21.2, 13.0, "949b9e", 3.5)
    if m.detail:
        for i in range(19):
            w.box(8.15 + i * 1.144, 5.9, .12, .16, 13.0, STEEL, 3.58, top=False)
        for y in (-25.04, -3.06):
            for z in range(6):
                m.box(-57.0, y, 7.7 + 1.9 * z, 3.3, .1, .12, DARK)
        for i in range(1, 9):
            w.panel(15.3, .4 + i * 2.45, 30.6, .05, "ae9f88", .03)
    # Entrance glass below the bay, with its blank stone fascia
    w.panel(17.6, .1, 15.5, 4.1, PANE, .05)
    for i, s in enumerate((11.5, 15.6, 19.7, 23.7)):
        w.panel(s, .2, 3.5, 2.7, warm("3f4c52") if i in (1, 2) else PANE, .08)
        if m.detail:
            w.box(s + 1.95, 0, .28, .3, 4.3, DARK, .2)
    w.panel(3.4, .1, 1.8, 3.2, SHADOW, .05)
    # Loading bay between the pavilion and the Mandell Center
    box(m, -53.4, 4.4, -36.6, 9.3, 0, 7.2, NEW, STEEL)
    d = m.wall((-53.4, 9.3), (-53.4, 5.3))
    d.panel(2.0, 0, 3.4, 4.6, DARK, .05)
    d.box(2.0, 5.0, 4.3, .8, 1.1, DARK, .4)
    if m.detail:
        for i in range(9):
            d.panel(2.0, .4 + .5 * i, 3.4, .05, STEEL, .09)
        for x, y in ((-24.8, -12.6), (-47.2, -12.8), (-36, -2.4), (-46.6, -21), (-20, -8)):
            m.box(x, y, 22.6, 1.4, 1.0, 1.4, STEEL)
        for i in range(12):           # dark panels along the hall
            m.box(-15.0, -23.5 + 1.75 * i, 22.65, 1.7, 1.3, .3, glass("29323a"))


def checker(m, w, z0, z1, cols, rows):
    if not m.detail:
        return
    cw, ch = w.length / cols, (z1 - z0) / rows
    for i in range(cols):
        for j in range(rows):
            if (i + j) % 2:
                w.panel(cw * (i + .5), z0 + ch * j, cw, ch, CHECK, .02)


def mandell(m):
    """The Mandell Center and the round theater under a five-sided roof."""
    x0, x1, y0, y1 = -36.6, -8.6, 3.5, 31.3
    box(m, x0, y0, x1, y1, 0, 26.4, NEW, ROOF)
    curb(m, x0, y0, x1, y1, 26.2, 26.9, .55, CHECK)
    south, west = m.wall((x0, y1), (x0, y0)), m.wall((x1, y1), (x0, y1))
    checker(m, south, 8, 26.2, 9, 7)
    checker(m, west, 19.5, 26.2, 9, 3)
    for i in range(7):
        s = 3.2 + 2.6 * i
        south.panel(s, 14.6, 2.35, 3.0, warm("4f8078") if i in (1, 4) else GREEN, .06)
    if m.detail:
        south.box(11.0, 17.6, 18.6, .25, .2, STEEL, .12)
        south.box(11.0, 14.4, 18.6, .25, .2, STEEL, .12)
    box(m, -29.2, 11.0, -25.6, 28.0, 26.4, 27.2, "d6d9d7")
    for x, y in ((-34, 7.5), (-33, 13), (-34, 19), (-32, 24.5), (-34.2, 27)):
        if m.detail:
            m.box(x, y, 26.4, .9, .9, 1.4, STEEL)
    # Lower west block with the cooling towers
    box(m, x0, 31.3, x1, 47.9, 0, 18.8, NEW, ROOF)
    curb(m, x0, 31.3, x1, 47.9, 18.6, 19.8, .5, CHECK)
    south.panel(17.1, 0, 5.0, 4.6, DARK, .05)
    low = m.wall((x0, 47.9), (x0, 31.3))
    checker(m, low, 5, 18.6, 5, 5)
    low.panel(10.5, 9.8, 4.2, 4.0, GREEN, .06)
    box(m, -33.0, 33.6, -25.0, 45.0, 21.0, 26.8, STEEL, "c9cdca")
    box(m, -32.4, 34.2, -25.6, 44.4, 18.8, 21.0, DARK, False)
    for i in range(4):
        for j in range(2):
            m.column(-31.0 + 4.0 * j, 35.1 + 2.8 * i, 26.8, 1.05, .35, DARK, 12 if m.detail else 6)
    if m.detail:
        for i in range(8):
            m.box(-33.06, 34.4 + 1.4 * i, 21.0, .1, .16, 5.7, DARK)
    # White slab walls and glass box at the west entrance
    box(m, -36.6, 47.9, -35.8, 54.3, 0, 18.6, "ece9e0")
    m.box(-34.1, 50.1, 0, 15.2, .5, 18.6, "ece9e0", .165)
    box(m, -35.8, 47.9, -27.6, 50.0, 0, 15.6, GREEN, STEEL)
    box(m, -20.4, 47.9, -8.6, 52.9, 0, 9.0, NEW, STEEL)
    m.quad((-20.4, 52.9, 9.0), (-20.4, 47.9, 10.1), (-8.6, 47.9, 11.0), (-8.6, 52.9, 9.0), SKY)
    m.tri((-20.4, 47.9, 9.0), (-20.4, 47.9, 10.1), (-20.4, 52.9, 9.0), SKY)
    m.tri((-8.6, 52.9, 9.0), (-8.6, 47.9, 11.0), (-8.6, 47.9, 9.0), SKY)
    entry = m.wall((-8.6, 52.9), (-20.4, 52.9))
    for i in range(5):
        entry.panel(1.4 + 2.25 * i, .3, 2.05, 5.6, warm("4f8078") if i in (1, 3) else GREEN, .06)
    box(m, -8.6, 31.3, -4.2, 35.2, 0, 22.05, NEW, ROOF)
    box(m, -8.6, 35.2, -4.2, 42.0, 0, 15.5, GREEN, SKY)
    box(m, -8.6, 42.0, -4.2, 47.9, 0, 12.9, NEW, STEEL)
    box(m, -8.6, 47.9, -4.2, 52.0, 0, 6.9, NEW, STEEL)

    # The theater, its long roof and semicircular end
    n = 28 if m.detail else 16
    cx, cy, r = 11.6, 46.0, 15.95
    ring = [(-8.6, 7.4), (31.3, 7.4), (31.3, 31.0), (cx + r, 31.0)]
    arc = [(cx + r * cos(pi * i / n), cy + r * sin(pi * i / n)) for i in range(n + 1)]
    ring += arc + [(cx - r, 31.3), (-8.6, 31.3)]
    m.sides(ring, 0, ring, 22.05, NEW)
    m.cap(ring, 22.05, ROOF)
    rim = [(cx + r, 31.0)] + arc + [(cx - r, 31.3)]
    inner = [(cx + (x - cx) * .965, y if y < cy else cy + (y - cy) * .965) for x, y in rim]
    for (a, b), (c, d) in zip(zip(rim, rim[1:]), zip(inner, inner[1:])):
        m.quad((*a, 22.05), (*b, 22.05), (*b, 22.6), (*a, 22.6), CHECK)
        m.quad((*a, 22.6), (*b, 22.6), (*d, 22.6), (*c, 22.6), CHECK)
        m.quad((*d, 22.05), (*c, 22.05), (*c, 22.6), (*d, 22.6), CHECK)
    if m.detail:
        for z in (8.0, 15.0):
            for a, b in zip(rim[1:-1], rim[2:-1]):
                w = m.wall(a, b)
                w.panel(w.length / 2, z, w.length, .3, CHECK, .04)
    apex = (11.2, 46.9, 31.2)
    points = [(apex[0] + d * cos(t * pi / 180), apex[1] + d * sin(t * pi / 180), 22.1)
              for t, d in ((-119, 12.9), (-66, 12.9), (-5, 13.9), (85, 12.8), (176, 13.7))]
    for i, p in enumerate(points):
        q = points[(i + 1) % 5]
        m.tri(p, q, apex, standing_seam(("8b9296", "9aa1a4", "8d9498", "7d8488", "959c9f")[i]))
        if m.detail:
            m.beam(p, apex, .11, "b5babb", 4)
    # Roof plant and the recess behind the memorial hall
    box(m, -13.4, .3, 31.3, 7.4, 0, 18.5, NEW, ROOF)
    box(m, 15.5, .9, 31.3, 7.4, 18.5, 22.05, NEW, ROOF)
    for x in (-3.5, 2.0, 7.6):
        m.dome(x, 4.1, 18.5, 1.15, .9, SKY, 12 if m.detail else 6, 3 if m.detail else 2)
    box(m, 26.4, 17.6, 31.2, 31.0, 22.05, 25.2, "d3d2cb", STEEL)
    box(m, 25.4, 7.5, 31.2, 11.3, 22.05, 25.0, NEW, STEEL)
    box(m, -1.2, 14.0, 4.0, 19.0, 22.05, 22.7, STEEL)
    m.dome(1.4, 16.5, 22.7, 1.8, 1.0, SKY, 12 if m.detail else 6, 3 if m.detail else 2)


def service(m):
    """Links in the narrow court behind the Winter Street range."""
    box(m, 31.3, .3, 39.2, 28.3, 0, 14.2, NEW, ROOF)
    box(m, 34.4, 7.0, 36.4, 21.5, 14.2, 16.6, STEEL)
    box(m, 34.6, 2.6, 39.4, 6.8, 14.2, 30.8, STONE, ROOF)
    box(m, 36.4, -1.2, 39.4, 2.6, 14.2, 27.4, STONE, ROOF)
    box(m, 35.0, 22.2, 41.0, 28.2, 14.2, 28.6, STONE, ROOF)
    box(m, 32.0, 28.3, 43.4, 34.5, 0, 18.5, NEW, ROOF)
    box(m, 39.4, 51.6, 43.4, 59.7, 0, 23.1, STONE, ROOF)
    box(m, 43.7, 28.5, 51.8, 44.6, 23.05, 24.7, "d9d9d2", STEEL)
    box(m, 52.4, 43.0, 57.0, 46.4, 23.05, 24.8, STONE, ROOF)
    d = m.wall((43.4, 34.5), (32.0, 34.5))
    for i in range(2):
        d.panel(3.2 + 4.6 * i, .1, 3.4, 4.2, DARK, .05)
    if m.detail:
        for y in (3, 10, 18, 25):
            m.box(42.3, y, 27.0, .8, .8, 1.5, STEEL)
        for x, y, w in ((52.5, 5, 2.2), (47, 21, 1.6), (5, -36, 2.2), (9.5, -39, 1.4), (-6, -37, 1.4)):
            m.box(x, y, 27.0, w, 1.4, 1.1, STEEL)
        for x, y in ((49, -20), (50, -13), (47, -7), (49, 60), (52, 53)):
            m.box(x, y, 23.05, 1.2, 1.2, .9, STEEL)


def flagpole(m, x, y, h):
    m.column(x, y, 0, .32, .6, WALK, 8)
    m.column(x, y, .6, .13, h - .85, metal("d3d7d8"), 6, upper=.07)
    m.ellipsoid(x, y, h - .12, .16, .16, .16, metal("cda94e"), 6, 4)
    z, wide, tall = h - 3.0, 3.4, 2.1
    w = m.wall((x + .12, y), (x + .12 + wide, y))
    b = m.wall((x + .12 + wide, y), (x + .12, y))
    rows = 13 if m.detail else 1
    for i in range(rows):
        for v in (w, b):
            v.panel(wide / 2, z + tall * i / rows, wide, tall / rows, washed("b2434a" if i % 2 == 0 and m.detail else "e8dcd8"), .01)
    for v, s in ((w, .7), (b, wide - .7)):
        v.panel(s, z + tall * .46, 1.4, tall * .54, washed("34466f"), .03)


def grounds(m):
    # Two flights up to the main doors, between stone cheek walls
    n = 11 if m.detail else 5
    for i in range(n):
        y = -60.2 + 6.6 * i / n
        box(m, -8.6, y, 11.6, -53.4, 3.3 * i / n if i else 0, 3.3 * (i + 1) / n, TRIM)
    box(m, -15.2, -53.4, 18.2, -51.8, 0, 3.3, STONE, TRIM)
    n = 5 if m.detail else 3
    for i in range(n):
        y = -51.8 + 3.4 * i / n
        box(m, -9.2, y, 12.2, -48.0, 0 if i == 0 else 3.3 + (FLOOR - 3.3) * i / n,
            3.3 + (FLOOR - 3.3) * (i + 1) / n - .01, TRIM)
    for x0, x1 in ((-9.9, -8.6), (11.6, 12.9)):
        box(m, x0, -60.4, x1, -57.2, 0, 2.5, STONE, TRIM)
        box(m, x0, -57.2, x1, -53.4, 0, 3.5, STONE, TRIM)
    for x0, x1 in ((-10.5, -9.2), (12.2, 13.5)):
        box(m, x0, -51.8, x1, -48.2, 0, FLOOR, STONE, TRIM)
    if m.detail:
        for x in (-3.2, 1.5, 6.2):
            m.beam((x, -60.0, 1.2), (x, -53.6, 4.2), .05, DARK, 4)
            for k in range(4):
                y = -59.8 + 2.0 * k
                m.beam((x, y, .35 + .93 * k), (x, y, 1.3 + .93 * k), .04, DARK, 4)
    box(m, -9.9, -61.5, 12.9, -60.2, 0, .12, "c3baa9")
    # Low garden wall along 20th Street
    for a, b in ((-46, -16.5), (19.5, 58.5)):
        box(m, a, -59.4, b, -58.8, 0, .85, STONE, TRIM)
    # Paving: Winter Street terrace, science yard, service court and drive
    box(m, 59.4, -40, 66.4, 69.5, 0, .12, PLAZA)
    box(m, -26, 54.5, 27.6, 74, 0, .12, PLAZA)
    box(m, -54.2, 11.2, -36.6, 17.2, 0, .12, ASPHALT)
    box(m, -61.8, 5.6, -53.4, 10.6, 0, .12, WALK)
    box(m, -61.8, -26, -56.2, 5.6, 0, .12, WALK)
    flagpole(m, 51.0, -49.7, 18.1)
    flagpole(m, -46.8, -49.9, 18.1)
    for x, y, h, kind in ((-21.9, -56.0, 6.9, "magnolia"), (-17.6, -54.6, 5.6, "magnolia"),
                          (25.4, -56.0, 5.9, "magnolia"), (20.9, -55.0, 5.5, "magnolia"),
                          (-41.7, 72.5, 13.5, "maple"), (18, 72, 12.5, "maple"), (-57.5, 63.5, 13.0, "maple")):
        m.tree(x, y, 0, h, kind)
    for x in (-13.0, 16.0):
        if m.detail:
            m.column(x, -52.6, 3.3, .09, 3.2, DARK, 6)
        m.light(x, -52.6, 6.7, 7, "ffc98f", True)


def build(m):
    ranges(m)
    hall(m)
    skylights(m)
    pavilion(m)
    mandell(m)
    service(m)
    grounds(m)
