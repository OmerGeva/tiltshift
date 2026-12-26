"""Rodin Museum, Philadelphia, 1929, with its terrace and reflecting pool.

The origin is the middle of the building and the pool court is on the
negative Y side. Heights and extents follow the 2015 federal lidar, measured
from the level of the court. Sculpture and lettering are left out.
"""
from math import cos, pi, sin

from art import ashlar, circle, glass, leaf, metal, warm, water

PLACE = dict(
    name="Rodin Museum",
    at=[-75.17393416, 39.96193125],
    angle=-45.5,
    group="museum",
    view=[0, -12, 3, 19.3, 58, 24],
    detail=60,
    replace=[[-13.7, -11.7, 13.7, 11.2]],
    lot=dict(ground=[[-19.5, -39.5], [19.5, -39.5], [19.5, 12.2], [-19.5, 12.2]], surface="lawn"),
)

STONE = "d3c7af"
TRIM = "ddd2bc"
SHADE = "b9ad97"
JOINT = "aa9f8a"
NICHE = "887f6f"
WALL = ashlar("c9bda6")
COPING = "d8cebb"
PANE = glass("34424a")
LAMP = warm("34424a")
IRON = metal("2a2d2e")
BRONZE = metal("30423c")
SKYLIGHT = glass("6c8380")
RIB = metal("c3ccca")
DECK = "a3a9ab"
UNIT = metal("b4b8b8")
SLATE = "a3aaa8"
GRAVEL = "d3c4a5"
HEDGE = leaf("4e6b3b")
BANK = leaf("7f9f60")
LAVENDER = leaf("8d9685")

X, S, N = 13.35, -11.35, 10.85       # wall faces
T, P = 1.72, 3.3                     # terrace, portico floor
OPEN, HEAD = 3.63, 10.0              # portico opening, underside of the lintel
CORNICE, RAIL, CROWN = 11.6, 13.3, 14.15
ROOF = 12.3
BACK = S + 3.6
FRONT = -18.75                       # face of the terrace wall


def bars(w, s, z, width, h, across, up, out):
    for i in range(1, across):
        w.panel(s - width / 2 + width * i / across, z, .06, h, IRON, out)
    for i in range(1, up):
        w.panel(s, z + h * i / up - .03, width, .06, IRON, out + .005)


def pilaster(m, w, s, width=.9):
    w.box(s, P + .3, width, .34, HEAD - P - .55, TRIM)
    w.box(s, HEAD - .25, width + .16, .5, .25, TRIM)
    if m.detail:
        w.box(s, P + .3, width + .12, .44, .22, TRIM)


def joints(m, w, a, b, hole=None):
    """Sunk courses in the wall between the pilasters."""
    if not m.detail:
        return
    for i in range(1, 11):
        z = P + .3 + i * .6
        spans = [(a, b)]
        if hole and hole[2] - .05 < z < hole[3] + .05:
            spans = [(a, hole[0]), (hole[1], b)]
        for c, d in spans:
            w.panel((c + d) / 2, z, d - c, .05, JOINT, .02)


def voussoirs(m, w, s, z):
    if m.detail:
        w.box(s, z, .5, .2, .8, TRIM)
        for side in (-1, 1):
            p = [(s + side * .62, z), (s + side * .68, z), (s + side * .9, z + .75), (s + side * .84, z + .75)]
            m.quad(*[w.pt(u, v, .03) for u, v in (p if side > 0 else p[::-1])], JOINT)


def niche(m, w, s):
    """An empty niche with its small pediment and pedestal."""
    w.panel(s, 4.0, 2.4, 4.05, SHADE, .03)
    w.panel(s, 4.6, 1.02, 2.1, NICHE, .06)
    w.box(s, 4.0, .85, .5, .75, TRIM)
    for d in (-.66, .66):
        w.box(s + d, 4.7, .26, .2, 2.05, TRIM)
    w.box(s, 6.75, 1.62, .22, .22, TRIM)
    w.box(s, 7.0, 1.9, .5, .13, TRIM)
    a, b, c = (s - .95, 7.13), (s + .95, 7.13), (s, 7.65)
    m.tri(w.pt(*a, .2), w.pt(*b, .2), w.pt(*c, .2), TRIM)
    m.quad(w.pt(*b, .25), w.pt(*b, 0), w.pt(*c, 0), w.pt(*c, .25), TRIM)
    m.quad(w.pt(*c, .25), w.pt(*c, 0), w.pt(*a, 0), w.pt(*a, .25), TRIM)
    if m.detail:
        w.panel(s, 6.3, 1.02, .4, "6f675a", .07)
    voussoirs(m, w, s, 8.05)


def small_window(m, w, s, lit=False):
    w.panel(s, 4.3, 2.2, 3.75, SHADE, .03)
    for d in (-.86, .86):
        w.box(s + d, 5.0, .26, .22, 2.75, TRIM)
    w.box(s, 7.6, 1.98, .24, .24, TRIM)
    w.panel(s, 5.0, 1.46, 2.6, LAMP if lit else PANE, .06)
    w.box(s, 4.82, 2.3, .56, .2, TRIM)
    if m.detail:
        bars(w, s, 5.0, 1.46, 2.6, 3, 5, .09)
        for d in (-.8, .8):
            w.box(s + d, 4.4, .24, .4, .42, TRIM)
    voussoirs(m, w, s, 8.05)


def tall_window(m, w, s):
    """The wide gallery window that reaches down to the plinth."""
    width, z, h = 4.7, P + .45, 4.75
    w.panel(s, P + .3, 6.1, HEAD - P - .3, SHADE, .02)
    for d in (-width / 2 - .22, width / 2 + .22):
        w.box(s + d, P + .3, .44, .3, 5.0, TRIM)
    w.box(s, 8.5, 5.6, .5, .32, TRIM)
    w.box(s, 8.82, 5.9, .7, .14, TRIM)
    # Two of the six lights glow after dark.
    for i in range(3):
        for j in range(2):
            w.panel(s + (i - 1) * width / 3, z + j * h / 2, width / 3, h / 2,
                    LAMP if (i, j) in ((1, 0), (2, 1)) else PANE, .06)
    for d in (-width / 6, width / 6):
        w.box(s + d, z, .16, .24, h, IRON)
    if m.detail:
        bars(w, s, z, width, h, 9, 7, .09)


def pavilion(m):
    # Plinth. The rear part stands clear of the flat ground of the map.
    for y0, y1, x0, x1 in ((S - .3, BACK, -X - .3, -OPEN), (S - .3, BACK, OPEN, X + .3), (BACK, N + .3, -X - .3, X + .3)):
        m.box((x0 + x1) / 2, (y0 + y1) / 2, 0, x1 - x0, y1 - y0, P - .2, WALL, top=False, bottom=False)
        m.box((x0 + x1) / 2, (y0 + y1) / 2, P - .2, x1 - x0, y1 - y0, .2, COPING, bottom=False)
    m.box(0, (S - .3 + BACK) / 2, T - .1, 2 * OPEN, BACK - S + .3, P - T + .1, COPING, bottom=False)
    for side in (-1, 1):
        a, b = sorted((side * OPEN, side * X))
        m.quad((a, S, P), (b, S, P), (b, S, HEAD), (a, S, HEAD), STONE)
        x = side * OPEN
        p = [(x, S, P), (x, BACK, P), (x, BACK, HEAD), (x, S, HEAD)]
        m.quad(*(p if side < 0 else p[::-1]), STONE)
        # Side door in the porch.
        w = m.wall((x, S), (x, BACK)) if side < 0 else m.wall((x, BACK), (x, S))
        w.panel(1.95 if side < 0 else 1.65, P, 1.7, 3.6, TRIM, .04)
        w.panel(1.95 if side < 0 else 1.65, P, 1.2, 3.25, BRONZE, .08)
    m.quad((-OPEN, S, HEAD), (OPEN, S, HEAD), (OPEN, S, CORNICE), (-OPEN, S, CORNICE), TRIM)
    for a, b in ((-X, -OPEN), (OPEN, X)):
        m.quad((a, S, HEAD), (b, S, HEAD), (b, S, CORNICE), (a, S, CORNICE), TRIM)
    m.quad((-OPEN, BACK, P), (OPEN, BACK, P), (OPEN, BACK, HEAD), (-OPEN, BACK, HEAD), STONE)
    m.quad((-OPEN, S, HEAD), (-OPEN, BACK, HEAD), (OPEN, BACK, HEAD), (OPEN, S, HEAD), SHADE)
    # A plain stand-in for the bronze portal, without its reliefs.
    m.box(0, BACK - .3, P, 3.9, .6, 5.3, BRONZE)
    m.box(0, BACK - .65, P, 3.1, .12, 4.6, metal("263630"))
    m.light(0, S + 1.7, 7.6, 5.5, "ffcf96")
    for a, b in (((X, S), (X, N)), ((X, N), (-X, N)), ((-X, N), (-X, S))):
        m.quad((*a, P), (*b, P), (*b, HEAD), (*a, HEAD), STONE)
        m.quad((*a, HEAD), (*b, HEAD), (*b, CORNICE), (*a, CORNICE), TRIM)


def columns(m):
    for x in (-2.02, 2.02):
        m.box(x, S + .42, P, 1.1, 1.1, .16, TRIM, bottom=False)
        n = 32 if m.detail else 10
        low = [(a, b) for i, (a, b) in enumerate(circle(x, S + .42, .46, n))]
        if m.detail:
            low = [(x + (a - x) * (.92 if i % 2 else 1), S + .42 + (b - S - .42) * (.92 if i % 2 else 1))
                   for i, (a, b) in enumerate(low)]
        top = [(x + (a - x) * .86, S + .42 + (b - S - .42) * .86) for a, b in low]
        m.prism(low, P + .16, HEAD - .42, TRIM, cap=False, roof=top)
        m.column(x, S + .42, HEAD - .42, .42, .2, TRIM, 16 if m.detail else 8, .56, cap=False)
        m.box(x, S + .42, HEAD - .22, 1.16, 1.16, .22, TRIM)


def facades(m):
    w = m.wall((-X, S), (X, S))
    for side in (-1, 1):
        for x in (12.92, 11.5, 5.42, 4.07):
            pilaster(m, w, X + side * x)
        s = X + side * 8.46
        joints(m, w, s - 2.58, s + 2.58, (s - 1.25, s + 1.25, 4.0, 8.05))
        niche(m, w, s)
    for k, w in enumerate((m.wall((X, S), (X, N)), m.wall((-X, N), (-X, S)))):
        mid = w.length / 2
        for side in (-1, 1):
            for d in (10.6, 5.0, 3.6):
                pilaster(m, w, mid + side * d)
            s = mid + side * 7.7
            joints(m, w, s - 2.2, s + 2.4, (s - 1.15, s + 1.15, 4.3, 8.05))
            small_window(m, w, s, lit=(side > 0) == (k == 0))
        tall_window(m, w, mid)
    # The rear is estimated: the same pilasters and courses, with few openings.
    w = m.wall((X, N), (-X, N))
    for side in (-1, 1):
        for x in (12.92, 11.5, 5.42, 4.07):
            pilaster(m, w, X + side * x)
        s = X + side * 8.46
        joints(m, w, s - 2.58, s + 2.58, (s - 1.15, s + 1.15, 4.3, 8.05))
        small_window(m, w, s, lit=side < 0)
    joints(m, w, X - 3.6, X + 3.6)


def band(m, z, out, h, tint=TRIM):
    m.box(0, (S + N) / 2, z, 2 * (X + out), N - S + 2 * out, h, tint, top=False)


def top(m):
    """Cornice, parapet with its short balustrades, and the raised centre."""
    band(m, HEAD + .72, .1, .1)
    band(m, CORNICE - .55, .22, .22)
    m.prism([(-X - .62, S - .62), (X + .62, S - .62), (X + .62, N + .62), (-X - .62, N + .62)],
            CORNICE - .33, CORNICE, TRIM, bottom=True)
    if m.detail:
        for a, b in (((-X, S), (X, S)), ((X, S), (X, N)), ((X, N), (-X, N)), ((-X, N), (-X, S))):
            w = m.wall(a, b)
            n = round(w.length / .75)
            for i in range(n):
                w.box(w.length * (i + .5) / n, CORNICE - .46, .36, .76, .13, TRIM, top=TRIM)
    thick, base, cap = .75, CORNICE + .38, RAIL - .24
    for a, b, gaps in (
            ((-X, S), (X, S), ((3.45, 6.5), (20.2, 23.25))),
            ((X, S + thick), (X, N - thick), ((1.6, 4.7), (16.0, 19.1))),
            ((X, N), (-X, N), ((3.45, 6.5), (20.2, 23.25))),
            ((-X, N - thick), (-X, S + thick), ((1.6, 4.7), (16.0, 19.1)))):
        w = m.wall(a, b)
        o, mid = -thick / 2, w.length / 2
        w.box(mid, CORNICE, w.length, thick, .38, TRIM, out=o)
        w.box(mid, cap, w.length + .02, thick + .14, .24, COPING, out=o)
        at = 0
        for c, d in gaps + ((w.length, 0),):
            w.box((at + c) / 2, base, c - at, thick - .06, cap - base, STONE, out=o)
            at = d
        for c, d in gaps:
            n = 9
            for i in range(n):
                x, y = w.xy(c + (d - c) * (i + .5) / n, o)
                if m.detail:
                    m.column(x, y, base, .08, .3, TRIM, 6, .14, cap=False)
                    m.column(x, y, base + .3, .14, cap - base - .3, TRIM, 6, .07, cap=False)
                elif i % 2 == 0:
                    m.box(x, y, base, .2, .2, cap - base, TRIM, top=False, bottom=False)
    # Raised tablet, left blank.
    m.box(0, S + .45, RAIL - .3, 9.2, 1.1, CROWN - RAIL + .1, TRIM)
    m.box(0, S + .45, CORNICE, 9.2, 1.1, RAIL - .3 - CORNICE, TRIM, top=False)
    m.box(0, S + .45, CROWN - .2, 9.5, 1.36, .2, COPING)
    for x in (-4.2, 4.2):
        m.box(x, S - .1, CORNICE, .8, .2, CROWN - .2 - CORNICE, TRIM)
    if m.detail:
        w = m.wall((-4.6, S - .1), (4.6, S - .1))
        w.panel(4.6, CORNICE + .45, 6.9, 1.45, SHADE, .02)
        w.panel(4.6, CORNICE + .53, 6.74, 1.29, STONE, .04)


def roof(m):
    e = .7
    m.quad((-X + e, S + e, ROOF), (X - e, S + e, ROOF), (X - e, N - e, ROOF), (-X + e, N - e, ROOF), DECK)
    # Hipped glass monitor over the main gallery.
    x0, x1, y0, y1, r0, r1, ry = -8.6, 8.2, -5.4, 4.8, -5.2, 4.8, -.3
    lip, eave, ridge = 13.2, 13.3, 14.94
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, ROOF, lip, UNIT, cap=False)
    m.prism([(x0 - .12, y0 - .12), (x1 + .12, y0 - .12), (x1 + .12, y1 + .12), (x0 - .12, y1 + .12)],
            lip, eave, RIB, bottom=False)
    a, b, c, d = [(*p, eave + .02) for p in ring]
    u, v = (r0, ry, ridge), (r1, ry, ridge)
    m.quad(a, b, v, u, SKYLIGHT)
    m.quad(c, d, u, v, SKYLIGHT)
    m.tri(b, c, v, SKYLIGHT)
    m.tri(d, a, u, SKYLIGHT)
    for p, q in ((a, u), (d, u), (b, v), (c, v), (u, v)):
        m.beam(p, q, .07, RIB, 4 if m.detail else 3)
    if m.detail:
        for i in range(1, 9):
            x = r0 + (r1 - r0) * i / 9
            m.beam((x, y0, eave + .03), (x, ry, ridge), .035, RIB, 3)
            m.beam((x, y1, eave + .03), (x, ry, ridge), .035, RIB, 3)
    # Equipment along the rear and two small vents.
    m.box(-6, 6.9, ROOF, 3.9, 3.0, 1.15, UNIT)
    m.box(-.3, 6.8, ROOF, 6.8, 2.4, .8, UNIT)
    m.box(5.1, 7.9, ROOF, 1.5, 1.9, .65, UNIT)
    m.box(-8.4, -7.6, ROOF, 2.6, 1.6, .45, UNIT)
    if m.detail:
        for x in (-7, -5):
            m.column(x, 6.9, ROOF + 1.15, .6, .12, IRON, 10)
        for i in range(5):
            m.box(-3 + i * 1.35, 6.8, ROOF + .8, .9, 1.7, .06, IRON)


def terrace(m):
    w1 = 14.6
    e = 16.9
    # Deck, in strips that meet the plinth without passing under the building.
    for x0, x1, y0, y1, tint in ((-e, e, FRONT + .5, S - 3.2, SLATE), (-e, e, S - 3.2, S - .3, GRAVEL),
                                 (-e, -X - .3, S - .3, N + .3, GRAVEL), (X + .3, e, S - .3, N + .3, GRAVEL)):
        m.quad((x0, y0, T), (x1, y0, T), (x1, y1, T), (x0, y1, T), tint)
    # Terrace wall, its piers and coping, with the stairs beside it.
    m.box(0, FRONT + .25, 0, 2 * w1, .5, 2.05, WALL, top=False, bottom=False)
    m.box(0, FRONT + .25, 2.05, 2 * w1 + .1, .72, .2, COPING)
    m.box(0, FRONT - .05, 0, 8.4, .3, 2.05, TRIM, bottom=False)
    for x in (-w1, -8.0, 8.0, w1):
        m.box(x, FRONT + .2, 0, .8, .75, 2.05, TRIM, bottom=False)
    for side in (-1, 1):
        cx = side * (w1 + e) / 2
        steps = 11 if m.detail else 5
        run = 3.6
        for i in range(steps):
            h = T * (steps - i) / steps
            y = FRONT + .5 - run * i / steps
            m.box(cx, y - run / steps / 2, 0, e - w1 - .3, run / steps, h, COPING, bottom=False)
        for x in (w1 + .15, e):
            q = side * x
            a, b = FRONT + .5, FRONT + .5 - run - .2
            for s in (-.16, .16):
                p = [(q + s, b, 0), (q + s, a, 0), (q + s, a, T + .3), (q + s, b, .4)]
                m.quad(*(p if s > 0 else p[::-1]), WALL)
            m.quad((q - .16, b, .4), (q + .16, b, .4), (q + .16, a, T + .3), (q - .16, a, T + .3), COPING)
            m.quad((q - .16, b, 0), (q + .16, b, 0), (q + .16, b, .4), (q - .16, b, .4), COPING)
        # Planted banks bring the terrace down to the level map.
        o = side * 19.2
        x = side * e
        a, b = FRONT + .5, N + .3
        p = [(x, a, T), (o, a, 0), (o, b, 0), (x, b, T)]
        m.quad(*(p if side > 0 else p[::-1]), BANK)
        for y, flip in ((a, side < 0), (b, side > 0)):
            t = [(x, y, 0), (o, y, 0), (x, y, T)]
            m.tri(*(t[::-1] if flip else t), BANK)
        # Back edge of the side terrace, and hedges against the plinth.
        i0, i1 = sorted((side * (X + .3), x))
        m.quad((i1, b, 0), (i0, b, 0), (i0, b, T), (i1, b, T), WALL)
        m.box(side * 8.8, S - 1.0, T, 9.4, 1.0, .5, HEDGE, bottom=False)
        m.box(side * (e - .45), 0, T, .8, 19, .9, HEDGE, bottom=False)
    n = 9 if m.detail else 4
    for i in range(n):
        h = (P - T) * (i + 1) / (n + 1)
        half = 3.25 - 1.3 * i / n
        y0 = S - .3 - 2.6 * (n - i) / n
        m.box(0, (y0 + S - .3) / 2, T, 2 * half, S - .3 - y0, h, COPING, bottom=False)


def court(m):
    """Reflecting pool, half-round fountain basin, and the planted borders."""
    half, a, b = 3.75, -37.2, FRONT - .2
    m.quad((-half, a, .14), (half, a, .14), (half, b, .14), (-half, b, .14), water("2f444c"))
    for x in (-half, half):
        m.box(x, (a + b) / 2, 0, .7, b - a, .4, COPING, bottom=False)
    m.box(0, a, 0, 2 * half + .7, .7, .4, COPING, bottom=False)
    n = 14 if m.detail else 7
    arc = [(cos(-pi * i / n), sin(-pi * i / n)) for i in range(n, -1, -1)]
    outer = [(2.75 * c, b + 1.9 * s) for c, s in arc]
    inner = [(2.4 * c, b + 1.55 * s) for c, s in arc]
    for (p, q), (r, s) in zip(zip(outer, outer[1:]), zip(inner, inner[1:])):
        m.quad((*p, .1), (*q, .1), (*q, .62), (*p, .62), COPING)
        m.quad((*s, .1), (*r, .1), (*r, .62), (*s, .62), COPING)
        m.quad((*p, .62), (*q, .62), (*s, .62), (*r, .62), COPING)
    m.cap(inner, .45, water("5d7a80"))
    # Fountain bowl. The carved mask above it is omitted.
    m.box(0, b - .35, .4, .8, .6, .5, TRIM)
    bowl = [(1.45 * c, b + .95 * s) for c, s in arc]
    foot = [(.45 * c, b + .4 * s) for c, s in arc]
    for (p, q), (r, s) in zip(zip(foot, foot[1:]), zip(bowl, bowl[1:])):
        m.quad((*p, .85), (*q, .85), (*s, 1.3), (*r, 1.3), TRIM)
    m.cap(bowl, 1.3, water("7f999b"))
    m.light(0, b - 1.6, 1.2, 3.2, "ffd9a6")
    for side in (-1, 1):
        x = side * 5.3
        m.box(x, (a + b) / 2, 0, 2.0, b - a - .6, .45, LAVENDER, bottom=False)
        m.box(side * 6.6, (a + b) / 2, 0, .5, b - a - .6, .5, HEDGE, bottom=False)
        m.box(side * 4.0, a - .95, 0, 5.7, .8, .5, HEDGE, bottom=False)
        # Gravel walk between the pool border and the outer bed.
        m.box(side * 9.0, (a + b) / 2 - .5, 0, 4.2, b - a + 1, .13, GRAVEL, bottom=False)
        m.box(side * 13.3, -30.2, 0, 4.2, 13.2, .35, HEDGE, bottom=False)
        if m.detail:
            m.box(side * 10.3, FRONT - .9, .45, 2.6, .5, .12, COPING)
            for d in (-.9, .9):
                m.box(side * 10.3 + d, FRONT - .9, 0, .3, .4, .45, COPING)
        m.tree(side * 13.1, -21.2, .05, 3.4)
        m.tree(side * 13.1, -36.2, .05, 4.2)


def build(m):
    pavilion(m)
    columns(m)
    facades(m)
    top(m)
    roof(m)
    terrace(m)
    court(m)
