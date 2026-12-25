"""The Met Philadelphia, the 1908 opera house at Broad and Poplar.

+X runs north along Broad Street, so Broad is on the negative Y side and the
Poplar Street entrance is on the +X end. Zero is the Broad Street sidewalk,
23.0 m NAVD88. Levels and extents follow the 2024 federal lidar. Openings and
ornament are placed by eye. All signs are blank.
"""
from math import cos, pi, sin

from art import brick, glass, lit, lit_stone, metal, warm

PLACE = dict(
    name="The Met Philadelphia",
    at=[-75.16030, 39.96983],
    angle=80.4,
    group="attraction",
    view=[5, -4, 9, 18.85, 60, 232],
    detail=60,
    replace=[[[-44.8, -25.3], [-32.6, -24.6], [41.0, -24.6], [41.0, 24.4], [-39.2, 24.4], [-39.2, 3.8], [-44.8, 3.8]]],
    lot=dict(ground=[[-45.8, -26.6], [42.2, -26.0], [42.2, 25.4], [-40.2, 25.4], [-40.2, 4.8], [-45.8, 4.8]], surface="plaza"),
)

WALL = "e6dfd0"
BASE = "ddd5c5"
TRIM = lit_stone("f1ebde")          # catches the facade floodlights after dark
SOFT = "efe8da"
JOINT = "bdb4a3"
SHADE = lit_stone("cfc5b3")
PLAIN = "cfc6b6"
STAGE = brick("94705d")
ANNEX = brick("b3a08a")
ROW = brick("8d6556")
SLATE = "59595c"
ROOF = "cfcdc7"
DECK = "aaa8a2"
COPE = "f2efe8"
PLANT = metal("a3a7a8")
IRON = metal("33373a")
PANE = glass("33424d")
ROOM = warm("4b5250")
DOOR = glass("28323a")
FOYER = warm("51493f")
RED = "9d2f2a"
BLANK = "2c2327"
BULB = lit("ffe6b4")

S, N = -32.4, 40.7                  # end walls
FRONT, BACK = -24.3, 24.2           # Broad Street and rear walls
HALL = 18.7                         # auditorium and stage half width
MID = 5.3                           # centre of the loggia and its pediment
PITCH = 3.9
LOG0, LOG1 = MID - 3 * PITCH, MID + 3 * PITCH
STRING, BELT, HOOD, FRIEZE, EAVE, COPING = 5.05, 9.6, 16.1, 19.3, 20.45, 22.4


def opening(m, w, s, z, width, h, light=False, bars=(2, 3), out=.05, frame=True):
    if frame and m.detail:
        w.panel(s, z - .12, width + .36, h + .3, SOFT, out)
    w.panel(s, z, width, h, ROOM if light else PANE, out + .05)
    if m.detail:
        for i in range(1, bars[0]):
            w.panel(s - width / 2 + width * i / bars[0], z, .07, h, IRON, out + .08)
        for i in range(1, bars[1]):
            w.panel(s, z + h * i / bars[1] - .035, width, .07, IRON, out + .08)
        w.box(s, z - .28, width + .6, .3, .18, SOFT, .08)


def ring(m, w, s, spring, r, thick, tint, out=.16, n=12):
    """A moulded half circle over an arched bay, with its front and outer edge."""
    n = n if m.detail else 5
    for i in range(n):
        a, b = pi * i / n, pi * (i + 1) / n
        p = [(s + q * cos(t), spring + q * sin(t)) for q, t in ((r, a), (r + thick, a), (r + thick, b), (r, b))]
        m.quad(*[w.pt(u, z, out) for u, z in p], tint)
        if m.detail:
            m.quad(w.pt(*p[1], out), w.pt(*p[1], 0), w.pt(*p[2], 0), w.pt(*p[2], out), tint)


def arched(m, w, s, z, width, h, light=False, thick=.55, out=.06):
    n = 12 if m.detail else 5
    spring = z + h - width / 2
    w.arch(s, z, width, h, ROOM if light else PANE, out, n)
    ring(m, w, s, spring, width / 2, thick, TRIM, .22)
    if m.detail:
        w.panel(s, spring - .08, width, .16, IRON, out + .04)
        for d in (-width / 5, width / 5):
            w.panel(s + d, z, .09, spring - z, IRON, out + .04)
        for t in (pi / 4, pi / 2, 3 * pi / 4):
            c, d, r = cos(t), sin(t), width / 2
            m.quad(*[w.pt(s + u, spring + v, out + .04) for u, v in
                     ((.04 * d, -.04 * c), (r * c + .04 * d, r * d - .04 * c),
                      (r * c - .04 * d, r * d + .04 * c), (-.04 * d, .04 * c))], IRON)
        w.box(s, spring + width / 2 + .05, .42, .5, thick + .15, TRIM, .1)


def strip(m, a, b, z, h, out, tint=TRIM):
    """One horizontal moulding between two stations on a wall."""
    w, s0, s1 = a[0], a[1], b
    w.box((s0 + s1) / 2, z, s1 - s0, out + .1, h, tint, (out - .1) / 2)


def belt(w, gaps):
    """The belt cornice, stopping either side of each tall arched window."""
    at = -.3
    for a, b in (gaps if w.model.detail else []) + [(w.length + .3, 0)]:
        w.box((at + a) / 2, 9.15, a - at, .6, .45, TRIM, .2)
        at = b


def pilaster(m, w, s, width=1.05):
    w.box(s, BELT, width, .4, 8.6, TRIM, .14)
    w.box(s, BELT, width + .28, .56, .45, TRIM, .2)
    if m.detail:
        w.box(s, 17.55, width + .25, .55, .22, TRIM, .2)
        w.box(s, 18.0, width + .36, .66, .24, TRIM, .24)


def joints(m, w, s0, s1, z0, z1):
    if m.detail:
        n = round((z1 - z0) / .62)
        for i in range(n):
            w.panel((s0 + s1) / 2, z0 + (z1 - z0) * (i + .5) / n, s1 - s0, .06, JOINT, .025)


def entablature(m, w):
    """Frieze, dentils and cornice for a whole wall, below the parapet."""
    c, L = w.length / 2, w.length
    w.box(c, FRIEZE - .8, L + .3, .3, .16, TRIM, .08)
    w.box(c, FRIEZE, L + .9, .55, .4, TRIM, .2)
    w.box(c, FRIEZE + .65, L + 2.1, 1.2, .5, TRIM, .5)
    w.box(c, FRIEZE + .4, L + 1.1, .6, .25, SHADE, .2)
    if m.detail:
        n = round(L / 1.15)
        for i in range(n):
            w.box(L * (i + .5) / n, FRIEZE + .4, .42, .42, .25, TRIM, .66)


def screen(m, y, z0, z1, z2, half, spring=None):
    """The open front of one loggia storey, with real openings and jambs."""
    n = 10 if m.detail else 5
    xs = [MID + PITCH * (i - 2.5) for i in range(6)]
    edges = [LOG0] + [e for x in xs for e in (x - half, x + half)] + [LOG1]
    for a, b in zip(edges[::2], edges[1::2]):
        m.quad((a, y, z0), (b, y, z0), (b, y, z2), (a, y, z2), WALL)
    for x in xs:
        if spring is None:
            m.quad((x - half, y, z1), (x + half, y, z1), (x + half, y, z2), (x - half, y, z2), WALL)
            m.quad((x - half, y + .8, z1), (x + half, y + .8, z1), (x + half, y, z1), (x - half, y, z1), SHADE)
            top = z1
        else:
            arc = [(x + half * cos(pi * i / n), spring + half * sin(pi * i / n)) for i in range(n + 1)]
            for (a, za), (b, zb) in zip(arc, arc[1:]):
                m.quad((b, y, zb), (a, y, za), (a, y, z2), (b, y, z2), WALL)
                m.quad((a, y, za), (b, y, zb), (b, y + .8, zb), (a, y + .8, za), SHADE)
            top = spring
        for side in (-1, 1):
            e = x + side * half
            p = [(e, y, z0), (e, y + .8, z0), (e, y + .8, top), (e, y, top)]
            m.quad(*(p if side < 0 else p[::-1]), SHADE)
    return xs


def balustrade(m, w, s, z, width, count=6, out=-.1):
    if m.detail:
        w.box(s, z + .82, width, .26, .16, TRIM, out)
        w.box(s, z, width, .26, .14, TRIM, out)
        for i in range(count):
            w.box(s + width * ((i + .5) / count - .5), z + .14, .16, .16, .68, TRIM, out)
    else:
        w.panel(s, z, width, .9, SHADE, out)


def loggia(m, w):
    inner = FRONT + 2.6
    for z in (STRING - .05, 9.45, 12.9):
        m.quad((LOG0, FRONT, z), (LOG1, FRONT, z), (LOG1, inner, z), (LOG0, inner, z), "b8ae9d")
        m.quad((LOG0, inner, z - .3), (LOG1, inner, z - .3), (LOG1, FRONT, z - .3), (LOG0, FRONT, z - .3), SHADE)
    m.quad((LOG0, inner, 4.9), (LOG1, inner, 4.9), (LOG1, inner, 18), (LOG0, inner, 18), SHADE)
    m.quad((LOG0, inner, 17.9), (LOG1, inner, 17.9), (LOG1, FRONT, 17.9), (LOG0, FRONT, 17.9), SHADE)
    m.quad((LOG0, FRONT, 4.9), (LOG0, inner, 4.9), (LOG0, inner, 18), (LOG0, FRONT, 18), SHADE)
    m.quad((LOG1, inner, 4.9), (LOG1, FRONT, 4.9), (LOG1, FRONT, 18), (LOG1, inner, 18), SHADE)
    xs = screen(m, FRONT, STRING - .1, 0, BELT, 1.12, 7.15)
    screen(m, FRONT, BELT, 12.35, 13.0, 1.38)
    screen(m, FRONT, 13.0, 0, 18.6, 1.38, 15.75)
    back = m.wall((LOG0, inner), (LOG1, inner))
    for i, x in enumerate(xs):
        s = x - S
        for z, wide in ((STRING, 2.2), (BELT, 2.7), (13.0, 2.7)):
            balustrade(m, w, s, z, wide)
        for j, (z, h) in enumerate(((5.2, 2.5), (9.7, 2.3), (13.1, 2.6))):
            back.panel(x - LOG0, z, 1.35, h, FOYER if (i * 5 + j * 3) % 7 in (0, 3) else DOOR, .06)
        ring(m, w, s, 15.75, 1.38, .3, TRIM, .12, 10)
        if m.detail:
            ring(m, w, s, 7.15, 1.12, .3, TRIM, .1, 10)
            w.box(s, 17.1, .36, .4, .6, TRIM, .1)
            for d in (-1.5, 1.5):
                w.box(s + d, 15.45, .42, .5, .3, TRIM, .06)
        m.light(x, FRONT + 1.3, 16.6, 3.2, "ffc98c")
    for i in range(7):
        s = LOG0 + PITCH * i - S
        w.box(s, BELT, .72, .3, 8.6, TRIM, .1)
        if m.detail:
            w.box(s, BELT, .95, .42, .4, TRIM, .14)
            w.box(s, 18.0, .95, .42, .22, TRIM, .14)
    strip(m, (w, LOG0 - S), LOG1 - S, 12.45, .4, .14)


def pavilion(m, w, c, half, south=False, light=()):
    """An end bay of the principal floors, framed by paired pilasters."""
    for d in (half - .75, half - 2.3):
        for side in (-1, 1):
            pilaster(m, w, c + side * d)
    span = 2 * (half - 3.0)
    w.box(c, HOOD - .4, span, .5, .4, TRIM, .2)
    w.box(c, 12.35, span, .22, .25, TRIM, .08)
    for i in (-1, 0, 1):
        opening(m, w, c + i * 1.35, 12.95, 1.0, 2.35, i in light, frame=False)
    w.box(c, 15.3, 4.4, .3, .2, TRIM, .1)
    if south:
        arched(m, w, c, 9.65, 2.9, 2.0, 2 in light)
        for i in (-1.5, 1.5):
            opening(m, w, c + i, 5.9, 1.1, 2.3, 3 in light)
        for i in (-1.7, 1.7):
            opening(m, w, c + i, 16.5, .8, 1.3, False, (1, 2))
    else:
        arched(m, w, c, 6.25, 2.8, 5.0, 2 in light)
        balustrade(m, w, c, 5.25, 3.1, 7, .2)
    m.light(*w.xy(c - half + 1.5, 1.2), 10.4, 4.2, "ffd6a0")
    m.light(*w.xy(c + half - 1.5, 1.2), 10.4, 4.2, "ffd6a0")


def flank(m, w, cols, between, s0, s1, lights, south=False):
    """Two blind arches over stacked windows, beside the loggia."""
    for k, s in enumerate(cols):
        ring(m, w, s, HOOD + .05, 1.95, .5, TRIM, .2)
        w.box(s, HOOD - .35, 5.0, .45, .4, TRIM, .18)
        w.box(s, 12.75, 2.3, .4, .22, TRIM, .16)
        for d in (-1.35, 1.35):
            w.box(s + d, BELT, .5, .22, 6.2, TRIM, .06)
        for j, (z, h, wide) in enumerate(((5.75, 2.5, 1.55), (10.0, 2.5, 1.45), (13.2, 1.9, 1.45))):
            opening(m, w, s, z, wide, h, (k, j) in lights)
        if south:
            opening(m, w, s, 16.4, .7, 1.2, False, (1, 2))
    for k, s in enumerate(between):
        for j, (z, h) in enumerate(((5.75, 2.3), (10.1, 2.0), (13.2, 1.6))):
            if j == 0 or south:
                opening(m, w, s, z, .95, h, (k + 2, j) in lights, (1, 2))
    w.panel((s0 + s1) / 2, HOOD - .25, s1 - s0, .3, TRIM, .1)


def shopfront(m, w, s, width, h=3.7, light=False):
    w.panel(s, .3, width + .4, h + .25, "3b4247", .06)
    w.panel(s, .45, width, h - 1.0, FOYER if light else DOOR, .1)
    w.panel(s, h - .4, width, .7, ROOM if light else PANE, .1)
    if m.detail:
        n = max(3, round(width / 1.2))
        for i in range(1, n):
            w.panel(s + width * (i / n - .5), .45, .08, h - .15, IRON, .13)
        w.box(s, h + .35, width + .5, .22, .16, TRIM, .1)


def archdoor(m, w, s, width=2.1, h=3.5, light=False):
    n = 10 if m.detail else 5
    w.arch(s, .1, width, h, FOYER if light else DOOR, .08, n)
    if m.detail:
        ring(m, w, s, .1 + h - width / 2, width / 2, .32, SOFT, .14, 10)
        w.panel(s, .1, .08, h - width / 2, IRON, .12)
        w.panel(s, h - width / 2, width, .12, IRON, .12)
        w.box(s, h + .1, .4, .4, .85, TRIM, .12)


def pediment(m, w, s, half, peak):
    """Solid gable in front of the parapet, from the cornice to its peak."""
    out, back = .68, -1.0
    a, b, t = (s - half, EAVE), (s + half, EAVE), (s, peak)
    m.tri(w.pt(*a, out), w.pt(*b, out), w.pt(*t, out), WALL)
    m.tri(w.pt(*b, back), w.pt(*a, back), w.pt(*t, back), WALL)
    for p, q in ((b, t), (t, a)):
        m.quad(w.pt(*p, out + .32), w.pt(*p, back), w.pt(*q, back), w.pt(*q, out + .32), COPE)
        low = [(p[0], p[1] - .32), (q[0], q[1] - .38)]
        m.quad(w.pt(*low[0], out + .32), w.pt(*p, out + .32), w.pt(*q, out + .32), w.pt(*low[1], out + .32), TRIM)
        m.quad(w.pt(*low[0], out), w.pt(*low[0], out + .32), w.pt(*low[1], out + .32), w.pt(*low[1], out), SHADE)


def parapet(m, w, s0, s1, skip=(0, 0)):
    c, L = (s0 + s1) / 2, s1 - s0
    w.box(c, EAVE - .02, L, .95, COPING - EAVE - .18, WALL, .18)
    w.box(c, COPING - .2, L + .2, 1.2, .2, COPE, .2)
    if m.detail:
        n = round(L / 3.4)
        for i in range(n + 1):
            s = s0 + .6 + (L - 1.2) * i / n
            if not skip[0] < s < skip[1]:
                w.box(s, EAVE, .95, .3, COPING - EAVE - .2, SOFT, .72)


def canopy(m, w):
    """The bulb-lined entrance canopy on Poplar Street."""
    c = -.2 - FRONT
    w.box(c, 4.75, 28.0, 2.7, .42, "7b2c2a", 1.38, "8a8883")
    w.panel(c, 4.86, 28.0, .2, BULB, 2.76)
    under = [w.pt(c - 13.8, 4.74, 2.6), w.pt(c - 13.8, 4.74, .2), w.pt(c + 13.8, 4.74, .2), w.pt(c + 13.8, 4.74, 2.6)]
    m.quad(*under[::-1], "e0cfae")
    m.quad(*under, "e0cfae")
    w.box(c - 12.2, 5.17, 3.4, .5, 1.3, BLANK, 2.1)
    for i in range(6):
        m.light(*w.xy(c + (i - 2.5) * 4.7, 1.5), 4.4, 4.4, "ffd193")
    if m.detail:
        for i in range(29):
            w.box(c + (i - 14) * .98, 4.62, .14, .14, .12, BULB, 2.6)
        for i in range(6):
            s = c + (i - 2.5) * 5.4
            m.beam(w.pt(s, 8.4, .1), w.pt(s, 5.2, 2.5), .035, IRON, 3)


def side_sign(m, w, s, width):
    """The round-topped sign over the Broad Street doors, without lettering."""
    w.box(s, 5.15, width + .9, 1.15, 1.05, BLANK, .56)
    n = 14 if m.detail else 8
    pts = [(s + width / 2 * cos(2 * pi * i / n), 7.75 + 1.5 * sin(2 * pi * i / n)) for i in range(n)]
    for i, p in enumerate(pts):
        q = pts[(i + 1) % n]
        m.tri(w.pt(s, 7.75, .95), w.pt(*p, .95), w.pt(*q, .95), RED)
        m.quad(w.pt(*p, .95), w.pt(*p, .2), w.pt(*q, .2), w.pt(*q, .95), RED)
        if m.detail:
            m.beam(w.pt(*p, 1.0), w.pt(*q, 1.0), .07, BULB, 4)
    w.panel(s, 5.2, width + .9, .1, BULB, 1.15)
    w.box(s, 9.1, .9, .3, .9, BULB if m.detail else RED, .8)
    m.light(*w.xy(s, 2), 5.8, 4, "ffcf94")


def roof_sign(m):
    """Two open steel frames in a V over the parapet, with blank name boards."""
    a, v, b = (15.9, -18.7), (22.6, -25.4), (30.0, -18.8)
    for p, q in ((a, v), (v, b)):
        w = m.wall(p, q)
        L = w.length
        top = [(0, 29.9), (.08, 30.05), (.22, 29.55), (.5, 30.85), (.78, 29.55), (.92, 30.05), (1, 29.9)]
        low = [(1, 23.3), (.9, 23.7), (.78, 23.35), (.22, 23.35), (.1, 23.7), (0, 23.3)]
        path = [w.pt(L * s, z) for s, z in top + low]
        for i, p1 in enumerate(path):
            q1 = path[(i + 1) % len(path)]
            m.beam(p1, q1, .17, RED, 4)
            for out in (-.17, .17) if m.detail else (.12,):
                dx, dy = out * w.sn, -out * w.cs
                m.beam((p1[0] + dx, p1[1] + dy, p1[2]), (q1[0] + dx, q1[1] + dy, q1[2]), .075, BULB, 3)
        w.box(L / 2, 24.0, L * .82, .16, 3.3, RED)
        w.box(L / 2, 24.18, L * .77, .24, 2.94, BLANK)
        # Shell at the crest.
        for i in range(5):
            t = pi * (i + .5) / 5
            m.beam(w.pt(L / 2 + .15 * cos(t), 30.75), w.pt(L / 2 + .8 * cos(t), 30.75 + .55 * sin(t)), .1, lit("ff9f86"), 3)
        for s in (.12, .5, .88):
            m.beam(w.pt(L * s, 23.5, -.2), w.pt(L * s, 19.5, -.2), .11, IRON, 4)
            if m.detail:
                m.beam(w.pt(L * s, 27.3, -.12), w.pt(L * s, 29.6 + .9 * (s == .5), -.12), .06, IRON, 3)
        if m.detail:
            m.beam(w.pt(L * .1, 28.4, -.12), w.pt(L * .9, 28.4, -.12), .05, IRON, 3)
            m.beam(w.pt(L * .12, 19.6, -.2), w.pt(L * .5, 23.3, -.2), .07, IRON, 3)
            m.beam(w.pt(L * .88, 19.6, -.2), w.pt(L * .5, 23.3, -.2), .07, IRON, 3)
    m.light(22.8, -22, 26, 9, "ffb48c")


def blade_sign(m):
    """The vertical corner sign, projecting toward Broad Street."""
    x0, x1 = 39.45, 40.15
    def slab(ring, tint, a=x0, b=x1):
        n = len(ring)
        for i in range(1, n - 1):
            p, q, r = ring[0], ring[i], ring[i + 1]
            m.tri((b, *p), (b, *q), (b, *r), tint)
            m.tri((a, *p), (a, *r), (a, *q), tint)
        for p, q in zip(ring, ring[1:] + ring[:1]):
            m.quad((b, *p), (a, *p), (a, *q), (b, *q), tint)
    k = 8 if m.detail else 5
    crown = [(-27.45 + 1.15 * cos(pi * i / k), 19.3 + 1.5 * sin(pi * i / k)) for i in range(k + 1)]
    flare = [(-28.6, 8.6), (-28.35, 6.8), (-27.5, 6.05), (-26.6, 6.8), (-26.25, 8.6)]
    slab(flare[::1], RED)
    slab([(-27.95, 8.6), (-26.35, 8.6), (-26.35, 16.3), (-27.95, 16.3)], RED)
    slab([(-28.95, 16.3), (-25.95, 16.3), (-25.95, 19.0), (-28.95, 19.0)], RED)
    slab([(-28.6, 19.0), (-26.3, 19.0)] + crown, RED)
    slab([(-27.7, 8.9), (-26.6, 8.9), (-26.6, 16.0), (-27.7, 16.0)], BLANK, x0 - .05, x1 + .05)
    slab([(-28.65, 16.6), (-26.25, 16.6), (-26.25, 18.7), (-28.65, 18.7)], BLANK, x0 - .05, x1 + .05)
    edge = [flare[2], flare[1], flare[0], (-27.95, 8.7), (-27.95, 16.2), (-28.95, 16.4), (-28.95, 19.0)] + \
        crown[::-1] + [(-25.95, 19.0), (-25.95, 16.4), (-26.35, 16.2), (-26.35, 8.7), flare[4], flare[3], flare[2]]
    for x in (x0 - .06, x1 + .06):
        for p, q in zip(edge, edge[1:]):
            m.beam((x, *p), (x, *q), .075, BULB, 3)
    for z in (7.6, 10.5, 13.4, 16.2, 18.6):
        m.beam((39.8, -26.5, z), (39.8, FRONT, z), .06, IRON, 3)
        if m.detail and z < 18:
            m.beam((39.8, -26.4, z), (39.8, FRONT, z + 2.7), .045, IRON, 3)
    m.light(41.6, -28, 13, 6, "ffcda0")


def broad(m):
    w = m.wall((S, FRONT), (N, FRONT))
    at = lambda x: x - S
    # The wall leaves a real gap for the loggia.
    for x0, x1 in ((S, LOG0), (LOG1, N)):
        m.quad((x0, FRONT, 0), (x1, FRONT, 0), (x1, FRONT, STRING), (x0, FRONT, STRING), BASE)
        m.quad((x0, FRONT, STRING), (x1, FRONT, STRING), (x1, FRONT, BELT), (x0, FRONT, BELT), BASE)
        m.quad((x0, FRONT, BELT), (x1, FRONT, BELT), (x1, FRONT, EAVE), (x0, FRONT, EAVE), WALL)
        joints(m, w, at(x0), at(x1), STRING + .1, BELT - .5)
    m.quad((LOG0, FRONT, 0), (LOG1, FRONT, 0), (LOG1, FRONT, STRING - .1), (LOG0, FRONT, STRING - .1), BASE)
    m.quad((LOG0, FRONT, 18.6), (LOG1, FRONT, 18.6), (LOG1, FRONT, EAVE), (LOG0, FRONT, EAVE), WALL)
    joints(m, w, 0, w.length, .3, 4.5)
    L = w.length
    w.box(L / 2, 0, L + .3, .3, .42, SOFT, .05)
    w.box(L / 2, 4.65, L + .5, .55, .4, TRIM, .16)
    belt(w, [(at(34.75) - 1.45, at(34.75) + 1.45)])
    loggia(m, w)
    pavilion(m, w, at(34.75), 5.95, light=(1,))
    pavilion(m, w, at(-25.6), 6.6, south=True, light=(-1, 3))
    flank(m, w, [at(20.4), at(26.1)], [at(23.25)], at(LOG1) + .5, at(28.6), {(1, 2), (2, 0)})
    flank(m, w, [at(-15.6), at(-9.6)], [at(-18.1), at(-12.6)], at(-18.9), at(LOG0) - .5,
          {(0, 1), (3, 2), (1, 0)}, True)
    entablature(m, w)
    parapet(m, w, -.2, L + .5, (at(LOG0) + 2, at(LOG1) - 2))
    pediment(m, w, at(MID - .3), 11.7, 23.9)
    for x, wide, light in ((34.75, 6.6, False), (21.6, 4.2, True), (11.2, 4.4, False),
                           (-9.6, 4.2, False), (-15.8, 4.2, True), (-25.6, 6.2, True)):
        shopfront(m, w, at(x), wide, light=light)
    for x, light in ((26.4, True), (15.1, True), (6.4, False), (3.0, True), (-.4, False), (-3.9, True), (-20.6, False)):
        archdoor(m, w, at(x), light=light)
        m.light(x, FRONT - 1.1, 4.1, 2.6, "ffc988")
    side_sign(m, w, at(-1.2), 5.4)
    # A small blade at the south storefront, also left blank.
    w.box(at(-31.7), 5.4, .35, 1.1, 3.4, BLANK, .85)


def poplar(m):
    w = m.wall((N, FRONT), (N, BACK))
    L = w.length
    c = -.2 - FRONT
    w.panel(L / 2, 0, L, BELT, BASE, 0)
    w.panel(L / 2, BELT, L, EAVE - BELT, WALL, 0)
    joints(m, w, 0, L, .3, 4.5)
    joints(m, w, 0, L, STRING + .1, BELT - .5)
    w.box(L / 2, 0, L + .3, .3, .42, SOFT, .05)
    w.box(L / 2, 4.65, L + .5, .55, .4, TRIM, .16)
    belt(w, [(5.3 - 1.45, 5.3 + 1.45)] +
         [(c + (i - 2) * 5.45 - 1.2, c + (i - 2) * 5.45 + 1.2) for i in range(5)] +
         [(L - 5.3 - 1.45, L - 5.3 + 1.45)])
    pavilion(m, w, 5.3, 5.1, light=(0, 2))
    pavilion(m, w, L - 5.3, 5.1, light=(-1,))
    for i in range(5):
        s = c + (i - 2) * 5.45
        arched(m, w, s, 5.7, 2.3, 4.9, i in (1, 4))
        opening(m, w, s, 12.2, 1.6, 2.6, i == 2)
        w.box(s, HOOD - .35, 4.6, .4, .35, TRIM, .16)
        ring(m, w, s, HOOD, 1.8, .45, TRIM, .2)
        w.panel(s, .2, 2.5, 3.6, FOYER if i in (0, 1, 3) else DOOR, .1)
        w.panel(s, 3.0, 2.5, .1, IRON, .14)
        w.panel(s, .2, .1, 3.6, IRON, .14)
        m.light(*w.xy(s + 2.7, 1.1), 10.4, 3.6, "ffd6a0")
    for end in (5.3, L - 5.3):
        for d in (-2.3, 0, 2.3):
            archdoor(m, w, end + d, 1.3, 3.2)
    entablature(m, w)
    parapet(m, w, -.7, L + .3, (c - 9, c + 9))
    pediment(m, w, c + .3, 10.8, 24.05)
    canopy(m, w)


def rear(m):
    """Carlisle Street and the south end. Openings here are estimates."""
    w = m.wall((N, BACK), (S, BACK))
    w.panel(5.35, 0, 10.7, COPING, WALL, 0)
    w.panel(30.2, 0, 39.0, 20.8, PLAIN, 0)
    w.panel(61.4, 0, 23.4, 19.7, PLAIN, 0)
    for s, L, z in ((5.35, 10.7, COPING), (30.2, 39.0, 20.8), (61.4, 23.4, 19.7)):
        w.box(s, z - .2, L, .7, .2, COPE, -.25)
        m.quad(*[w.pt(s + d, h, -.55) for d, h in ((L / 2, 18.4), (-L / 2, 18.4), (-L / 2, z), (L / 2, z))], PLAIN)
    w.box(w.length / 2, 9.15, w.length, .2, .3, SOFT, .05)
    for i in range(13):
        for j, z in enumerate((6.0, 10.6, 14.6)):
            opening(m, w, 4 + i * 5.4, z, 1.2, 2.0, (i * 7 + j * 5) % 11 == 2, (1, 2), .03, False)
    for s in (9.5, 26, 47):
        w.panel(s, .1, 2.4, 2.8, IRON, .06)
        m.light(*w.xy(s, .8), 3.4, 2.4, "ffc988")
    w.panel(62, .1, 5.2, 4.2, "7f8482", .06)
    e = m.wall((S, BACK), (S, FRONT))
    e.panel(e.length / 2, 0, e.length, 18.5, PLAIN, 0)
    for s, L, z in ((2.7, 5.4, 19.7), (e.length - 2.7, 5.4, COPING)):
        e.box(s, 18.4, L, .8, z - 18.4, PLAIN, -.35, COPE)


def roofs(m):
    # Low roofs beside the hall, then the hall and stage above them.
    m.quad((S, FRONT, 19.45), (N, FRONT, 19.45), (N, -HALL, 19.45), (S, -HALL, 19.45), DECK)
    m.quad((-9.3, HALL, 19.45), (N, HALL, 19.45), (N, BACK, 19.45), (-9.3, BACK, 19.45), DECK)
    m.quad((S, HALL, 18.45), (-9.3, HALL, 18.45), (-9.3, BACK, 18.45), (S, BACK, 18.45), DECK)
    m.quad((-9.3, HALL, 18.45), (-9.3, HALL, 19.45), (-9.3, BACK, 19.45), (-9.3, BACK, 18.45), PLAIN)
    A = -11.0
    for side in (-1, 1):
        y = side * HALL
        for x0, x1, drop in ((A, 33, 0), (33, 40.2, 1.55)):
            p = [(x0, y, 23.05), (x1, y, 23.05 - drop), (x1, 0, 23.7 - drop), (x0, 0, 23.7)]
            m.quad(*(p if side < 0 else p[::-1]), ROOF)
        for x0, x1, z0, z1 in ((A, 34, 24.1, 24.1), (34, 40.2, 24.1, 22.5)):
            for t, flip in ((y, side < 0), (y - side * .45, side > 0)):
                p = [(x0, t, 18.4), (x1, t, 18.4), (x1, t, z1), (x0, t, z0)]
                m.quad(*(p if flip else p[::-1]), PLAIN)
            p = [(x0, y, z0), (x1, y, z1), (x1, y - side * .45, z1), (x0, y - side * .45, z0)]
            m.quad(*(p if side < 0 else p[::-1]), COPE)
        # Stage roof, a gable across the building.
        p = [(S, y, 24.85), (-10, y, 24.85), (-10, 0, 29.5), (S, 0, 29.5)]
        m.quad(*(p if side < 0 else p[::-1]), ROOF)
        p = [(S, y, 0 + 18.4), (-9.6, y, 18.4), (-9.6, y, 25.8), (S, y, 25.8)]
        m.quad(*(p if side < 0 else p[::-1]), STAGE)
        m.box((S - 9.6) / 2, y - side * .2, 25.6, 22.8, .5, .2, COPE)
    # Stepped firewalls at both ends of the stage.
    steps = 9 if m.detail else 5
    for end in (0, 1):
        for i in range(steps):
            for side in (-1, 1):
                y0, y1 = HALL * i / steps, HALL * (i + 1) / steps
                z = 30.65 - 4.9 * i / (steps - 1)
                x = S + .1
                if end:
                    x = -11.0 if (y0 + y1) / 2 < 9.8 else -9.8
                    if side > 0 and y0 > 9.8:
                        z = 28.5
                m.box(x, side * (y0 + y1) / 2, 18.4, .5, y1 - y0, z - 18.4, STAGE, top=COPE, bottom=False)
        if end:
            for y in (-9.9, 9.9):
                m.box(-10.4, y, 23, 1.5, .4, 5.0, STAGE, top=COPE)
    m.box(-10.5, -17.6, 18.4, 2.3, 2.5, 11.9, SOFT)
    m.box(-10.5, -17.6, 30.3, 2.8, 3.0, .7, TRIM, top="4c4640")
    # Stage monitors, measured, then lower hatches seen from above.
    for x in (-24.5, -19.35):
        m.box(x, -.1, 28, 2.3, 8.3, 2.2, PLANT)
        if m.detail:
            for y in (-2.1, 1.9):
                m.box(x, y, 30.2, 1.9, 3.5, .05, "8c9091")
    if m.detail:
        for x in (-29.0, -14.5):
            for y in (-13.5, -9.0, 9.0, 13.5):
                m.box(x, y, 24.8 + (HALL - abs(y)) * .249, 2.2, 3.2, .45, "bfbdb7")
        for x, y in ((36, -14), (36.6, 13), (34.5, -3.5), (31.5, 2)):
            m.column(x, y, 22, .35, 2.0, PLANT, 8)
    # Rooftop plant in the side wells.
    for x, y, L, d, z, top in ((7.4, -20.7, 12.8, 2.9, 19.6, 22.4), (7.4, 20.9, 12.8, 2.8, 19.6, 22.45),
                               (-30.3, -20.6, 3.2, 2.2, 19.4, 21.4), (-16.6, -21, 4.6, 2.4, 19.4, 21.5),
                               (-6.6, -21, 5.0, 4.4, 19.4, 20.65), (33, -21, 2.2, 2.4, 19.4, 21.35),
                               (39, -21.4, 2.0, 2.4, 19.4, 21.6), (28.2, 21.5, 4.6, 2.2, 19.4, 21.5),
                               (-13.9, 21.4, 2.6, 2.4, 18.4, 20.15), (-25.6, 21.4, 3.2, 2.2, 18.4, 19.4)):
        m.box(x, y, z, L, d, top - z, PLANT, bottom=False)
        if m.detail and L > 10:
            for i in range(4):
                for dy in (-.65, .65):
                    m.column(x - 5.2 + i * 1.35, y + dy, top, .5, .12, "4e5355", 8)
    # The flagpole behind the Broad Street pediment.
    m.beam((4.8, -23.8, 19.45), (4.8, -23.8, 36.4), .1, metal("c9cccb"), 5, .05)


def annex(m):
    """The narrow attached building and the row-house front beyond it."""
    x0, x1, y0, y1 = -39.1, S, -24.9, 24.1
    m.box((x0 + x1) / 2, (y0 + y1) / 2, 0, x1 - x0, y1 - y0, 14.2, ANNEX, top=DECK, bottom=False)
    w = m.wall((x0, y0), (x1, y0))
    w.box(w.length / 2, 13.7, w.length, .8, .8, SOFT, .2)
    w.panel(w.length / 2, .3, 5.7, 3.5, DOOR, .06)
    for z in (5.0, 9.4):
        for i in (-1, 0, 1):
            opening(m, w, w.length / 2 + i * 1.85, z, 1.6, 3.0, (z, i) == (5.0, 1), (2, 2), .04, False)
        w.box(w.length / 2, z - .5, w.length, .2, .3, SOFT, .06)
    m.box(-35.7, 16, 14.2, 3.2, 3.4, 2.7, PLAIN, top=DECK, bottom=False)
    # The remnant steps down toward the rear.
    for a, b, z in ((-23.6, -14, 14.6), (-14, -8, 13.6), (-8, 3.6, 11.5)):
        m.box(-41.8, (a + b) / 2, 0, 5.5, b - a, z, ROW, top=DECK, bottom=False)
    front = [(-44.5, -23.6), (-43.7, -25.2), (-41.1, -25.2), (-40.3, -23.6)]
    m.prism(front, 0, 14.4, ROW)
    m.prism(front, 14.4, 16.3, SLATE, roof=[(-43.6, -22.6), (-43.1, -23.6), (-41.7, -23.6), (-41.2, -22.6)])
    m.sides([(-44.55, -23.6), (-39.1, -23.6), (-39.1, -14), (-44.55, -14)], 14.6,
            [(-43.6, -22.4), (-39.6, -22.4), (-39.6, -14.6), (-43.6, -14.6)], 16.4, SLATE)
    m.cap([(-43.6, -22.4), (-39.6, -22.4), (-39.6, -14.6), (-43.6, -14.6)], 16.4, DECK)
    f = m.wall((-43.7, -25.2), (-41.1, -25.2))
    for i, z in enumerate((1.2, 5.4, 9.4)):
        opening(m, f, 1.3, z, 1.3, 2.2, False, (1, 2), .04, False)
        f.box(1.3, z + 2.5, 2.7, .2, .2, SOFT, .06)


def build(m):
    broad(m)
    poplar(m)
    rear(m)
    roofs(m)
    roof_sign(m)
    blade_sign(m)
    annex(m)
