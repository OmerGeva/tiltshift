"""Canada House, Trafalgar Square. Smirke's 1827 block with its later attics.

+X runs north along the Trafalgar Square front, which faces -Y. The slanted
rear edge is the party wall with 2-4 Cockspur Street, a separate building.
"""
from math import cos, pi, sin

from art import (ashlar, clear_glass, edges, glass, leaf, metal,
                 shingle, standing_seam, warm, washed)

E, F = 26.65, 12.98               # half length and front wall line
SOUTH, NORTH = 6.6, 13.36         # where the end walls meet the neighbor
PLACE = dict(
    name="Canada House",
    at=[-0.12925469, 51.50792102],
    angle=104.92,
    group="attraction",
    view=[0, -2, 9, 18.75, 58, -132],
    detail=62,
    replace=[[(-29.6, -9.9), (-E, -9.9), (-E, -F), (E, -F), (E, -9.7), (29.85, -9.7),
              (29.85, 10.1), (E, 10.1), (E, NORTH), (-E, SOUTH), (-E, 3.5), (-29.6, 3.5)]],
    lot=dict(ground=[(-31.2, -14.6), (30.7, -14.6), (30.7, 11), (27.5, 11), (27.5, 13.8),
                     (-27.5, 6.9), (-27.5, 4.4), (-31.2, 4.4)], surface="plaza"),
)

BATH = ashlar("d6c096")
PLAIN = "d9c49c"
TRIM = "e3d2ae"
DARK = "b59f78"
GREY = "cfc8b8"                   # weathered portico columns
FLUTE = "aaa292"
STEP = ashlar("c9c1b0")
LEAD = standing_seam("7d868c")
DECK = "85878a"
SLATE = shingle("4c5259")
IRON = metal("24282a")
PANE = glass("40505a")
LAMP = warm("40505a")             # the same dark pane by day
FRAME = "eee7d6"
SKY = clear_glass("8fb0b4")
RED, WHITE = washed("c8252c"), washed("f4f1ea")

FLOOR, ARCH, TOP = 1.5, 13.0, 15.0  # plinth, underside of entablature, cornice
CENTRE = [-3.9, 0, 3.9]
SINGLE = [10.1, 19.7, 23.9]
TRIPLE = 14.5


def party(x):
    return SOUTH + (x + E) * (NORTH - SOUTH) / (2 * E)


def ring(e=0):
    return [(-E - e, -F - e), (E + e, -F - e), (E + e, NORTH), (-E - e, SOUTH)]


def block(m, x0, x1, y0, y1, z0, z1, tint, top=None):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z0, x1 - x0, y1 - y0, z1 - z0, tint, top=top, bottom=False)


def balustrade(m, a, b, z, h=1.0, bay=3.4):
    """Rails, solid piers and turned balusters, simplified far away."""
    w = m.wall(a, b)
    n = max(1, round(w.length / bay))
    step = w.length / n
    if not m.detail:
        # Same height and outline, with the open bays as one shaded strip.
        w.box(w.length / 2, z, w.length, .4, h - .2, DARK, top=False)
        w.box(w.length / 2, z + h - .2, w.length + .1, .42, .2, TRIM)
        return
    w.box(w.length / 2, z, w.length, .34, .2, TRIM)
    w.box(w.length / 2, z + h - .2, w.length + .1, .42, .2, TRIM)
    for i in range(n + 1):
        w.box(min(max(i * step, .35), w.length - .35), z + .2, .7, .36, h - .4, PLAIN, top=False)
    for i in range(n):
        k = max(2, round((step - .8) / .42))
        for j in range(k):
            x, y = w.xy(i * step + .35 + (step - .7) * (j + .5) / k)
            m.column(x, y, z + .2, .1, h - .4, TRIM, 4, cap=False)


def window(m, w, s, z, wide, h, on=False, out=0, across=3, up=4, hood=False, balcony=False):
    w.panel(s, z - .12, wide + .36, h + .3, TRIM, out + .05)
    w.panel(s, z, wide, h, LAMP if on else PANE, out + .09)
    if m.detail:
        w.panel(s, z + h * .5 - .04, wide, .08, FRAME, out + .13)
        for i in range(1, across):
            w.panel(s + wide * (i / across - .5), z, .05, h, FRAME, out + .12)
        for i in range(1, up):
            if i * 2 != up:
                w.panel(s, z + h * i / up - .02, wide, .045, FRAME, out + .12)
    if hood:
        w.box(s, z + h + .3, wide + .8, .5, .2, TRIM, out + .1)
    if balcony:
        if m.detail:
            w.box(s, z - .16, wide + .5, .5, .14, TRIM, out + .22)
        w.panel(s, z + .8 if m.detail else z, wide + .4, .07 if m.detail else .3, IRON, out + .46)
        for i in range(9 if m.detail else 0):
            w.panel(s + (wide + .3) * (i / 8 - .5), z, .04, .8, IRON, out + .45)


def pilaster(m, w, s, wide=1.15, out=0):
    w.box(s, FLOOR, wide, .4, ARCH - FLOOR - .55, PLAIN, out)
    w.box(s, ARCH - .55, wide + .2, .6, .55, TRIM, out)
    if m.detail:
        w.box(s, FLOOR, wide + .16, .56, .4, TRIM, out)


def ionic(m, w, s, out, z, r, stone, full=True):
    """Fluted shaft, base and paired volutes facing away from the wall."""
    x, y = w.xy(s, out)
    n = 14 if m.detail else 6
    if m.detail:
        m.column(x, y, z, r * 1.25, .35, stone, n)
    m.column(x, y, z + (.35 if m.detail else 0), r, ARCH - z - (1.1 if m.detail else .75), stone, n, r * .86, cap=False)
    if m.detail:
        w.box(s, ARCH - .24, 2.5 * r, 2.3 * r, .24, stone, out)
        w.box(s, ARCH - .62, 2.3 * r, 1.7 * r, .38, stone, out)
        for side in (-1, 1):
            a = w.pt(s + side * r * 1.12, ARCH - .6, out - r * .9)
            b = w.pt(s + side * r * 1.12, ARCH - .6, out + r * 1.12)
            m.beam(a, b, .37, stone, 8)
            c = w.pt(s + side * r * 1.12, ARCH - .6, out + r * 1.12 + .01)
            pts = [w.pt(s + side * r * 1.12 + .37 * cos(pi * i / 4), ARCH - .6 + .37 * sin(pi * i / 4),
                        out + r * 1.12 + .01) for i in range(8)]
            for p, q in edges(pts):
                m.tri(c, p, q, stone)
        for i in range(1, 10 if full else 8):
            t = pi * i / (10 if full else 8)
            q = []
            for d, zz, rr in ((-.055, z + .5, r), (.055, z + .5, r), (.055, ARCH - 1.0, r * .865),
                              (-.055, ARCH - 1.0, r * .865)):
                q.append(w.pt(s - (rr + .02) * cos(t + d), zz, out + (rr + .02) * sin(t + d)))
            m.quad(*q, FLUTE)
    else:
        w.box(s, ARCH - .8, 3.1 * r, 2.1 * r, .8, stone, out, top=False)


def portico(m, w, c, spots, out, half, floor, apex, back):
    """A projecting temple front with a plain frieze and an empty pediment."""
    w.box(c, 0, 2 * half + .5, out + 1.05, floor, STEP, (out + 1.05) / 2)
    for s in spots:
        ionic(m, w, c + s, out, floor, .66, GREY)
    deep = out + .68
    w.box(c, ARCH, 2 * half, deep, 1.5, BATH, deep / 2, top=False)
    w.box(c, ARCH + .7, 2 * half + .16, deep + .08, .1, TRIM, deep / 2 + .04)
    e = out + 1.25
    w.box(c, TOP - .5, 2 * half + 1.2, e, .5, TRIM, e / 2)
    if m.detail:
        n = round(half * 3.6)
        for i in range(n):
            w.box(c + (2 * half) * ((i + .5) / n - .5), TOP - .68, .24, .3, .18, TRIM, deep + .12)
    wide, front = half + .6, deep - .1
    m.tri(w.pt(c - wide, TOP, front), w.pt(c + wide, TOP, front), w.pt(c, apex, front), BATH)
    for side in (-1, 1):
        foot, peak = c + side * wide, c
        lo, hi = [w.pt(foot, TOP, d) for d in (back, e)], [w.pt(peak, apex, d) for d in (back, e)]
        roof = [lo[0], lo[1], hi[1], hi[0]] if side < 0 else [lo[1], lo[0], hi[0], hi[1]]
        m.quad(*[(x, y, z + .42) for x, y, z in roof], LEAD)
        # Face and underside of the sloping cornice.
        a, b = (foot, TOP), (peak, apex)
        face = [w.pt(*a, e), w.pt(*b, e), w.pt(b[0], b[1] + .42, e), w.pt(a[0], a[1] + .42, e)]
        m.quad(*(face if side < 0 else face[::-1]), TRIM)
        soffit = [w.pt(*a, front), w.pt(*b, front), w.pt(*b, e), w.pt(*a, e)]
        m.quad(*(soffit if side < 0 else soffit[::-1]), DARK)
        eave = [w.pt(foot, TOP, back), w.pt(foot, TOP, e), w.pt(foot, TOP + .42, e), w.pt(foot, TOP + .42, back)]
        m.quad(*(eave[::-1] if side < 0 else eave), TRIM)
    m.tri(w.pt(c + wide, TOP, back), w.pt(c - wide, TOP, back), w.pt(c, apex, back), DECK)
    m.quad(w.pt(c + wide, TOP, back), w.pt(c + wide, TOP + .42, back), w.pt(c, apex + .42, back), w.pt(c, apex, back), DECK)
    m.quad(w.pt(c - wide, TOP + .42, back), w.pt(c - wide, TOP, back), w.pt(c, apex, back), w.pt(c, apex + .42, back), DECK)


def flag(m, a, b, drop):
    """Red and white bands only, hung from a slanted pole."""
    m.beam(a, b, .05, WHITE, 4 if m.detail else 3)
    p = [tuple(u + (v - u) * t for u, v in zip(a, b)) for t in (.3, .475, .825, 1)]
    for i, tint in enumerate((RED, WHITE, RED)):
        q = [(*p[i][:2], p[i][2] - drop), (*p[i + 1][:2], p[i + 1][2] - drop), p[i + 1], p[i]]
        m.quad(*q, tint)
        m.quad(*q[::-1], tint)


def body(m):
    m.prism(ring(.16), 0, FLOOR, STEP, cap=False)
    notch, y = 7.1, -F + .65
    m.prism([(-E, -F), (-notch, -F), (-notch, y), (notch, y), (notch, -F), (E, -F), (E, NORTH), (-E, SOUTH)],
            FLOOR, ARCH, BATH, cap=False)
    m.quad((-notch, -F, FLOOR), (notch, -F, FLOOR), (notch, y, FLOOR), (-notch, y, FLOOR), STEP)
    m.prism(ring(.02), ARCH, 14.5, BATH, cap=False, bottom=True)
    m.prism(ring(.1), ARCH + .7, ARCH + .8, TRIM, bottom=True)
    m.prism(ring(.75), 14.5, TOP, TRIM, bottom=True, cap=DECK)


def square_front(m):
    w = m.wall((-E, -F), (E, -F))
    lit = {(-23.9, 1), (-14.5, 1), (0, 0), (3.9, 1), (10.1, 0), (14.5, 1), (19.7, 1), (-10.1, 0)}
    for x in CENTRE:
        window(m, w, E + x, 2.1, 1.85, 3.9, (x, 0) in lit, -.65)
        window(m, w, E + x, 8.1, 1.6, 3.8, (x, 1) in lit, -.65, balcony=True)
    for x in (-5.85, -1.95, 1.95, 5.85):
        ionic(m, w, E + x, -.42, FLOOR, .64, PLAIN, False)
    for side in (-1, 1):
        for x in SINGLE:
            u = side * x
            window(m, w, E + u, 2.2, 1.5, 3.6, (u, 0) in lit, hood=True)
            window(m, w, E + u, 8.1, 1.5, 3.8, (u, 1) in lit, balcony=True)
        for x in (7.95, 12.0, 17.0, 21.8, 26.05):
            pilaster(m, w, E + side * x, .75 if x in (12.0, 17.0) else 1.15)
        c = E + side * TRIPLE
        for z, h, k in ((2.2, 3.6, 0), (8.1, 3.8, 1)):
            for i in (-1, 0, 1):
                window(m, w, c + 1.42 * i, z, .98, h, (side * TRIPLE, k) in lit and (i < 1 or side > 0), across=2)
            w.box(c, z + h + .22, 4.3, .36, .4, TRIM, .1)
            for i in (-.71, .71):
                w.box(c + i, z, .26, .3, h + .22, PLAIN, .06, top=False)
        w.box(c, 7.72, 4.3, 1.0, .22, TRIM, .5)
        w.panel(c, 8.72, 4.2, .08, IRON, .95)
        if m.detail:
            for i in range(19):
                w.panel(c - 2.05 + i * 4.1 / 18, 7.94, .045, .8, IRON, .94)
    if m.detail:
        for a, b in ((0, E - 7.1), (E + 7.1, 2 * E)):
            w.box((a + b) / 2, 7.05, b - a, .24, .28, TRIM)
        for x in SINGLE + CENTRE:
            for side in ((-1, 1) if x > 5 else (1,)):
                w.panel(E + side * x, .35, 1.3, .8, PANE, .2)
    for x in (-21.8, -17.0, -12.0, -7.95, 7.95, 12.0, 17.0, 21.8):
        flag(m, (x, -F - .2, 6.3), (x, -F - 2.0, 8.7), 2.3)


def ends(m):
    # Cockspur Street, now the main entrance.
    w = m.wall((-E, SOUTH), (-E, -F))
    c = w.length / 2
    portico(m, w, c, (-5.4, -1.8, 1.8, 5.4), 1.75, 6.3, FLOOR, 17.0, 0)
    for i, s in enumerate((-8.05, 8.05)):
        window(m, w, c + s, 2.2, 1.5, 3.6, i == 1, hood=True)
        window(m, w, c + s, 8.1, 1.5, 3.8, i == 0, balcony=True)
    for i, s in enumerate((-3.6, 0, 3.6)):
        window(m, w, c + s, 8.1, 1.5, 3.8, i == 1, balcony=True)
    for s in (-3.6, 3.6):
        window(m, w, c + s, 2.2, 1.5, 3.4)
    w.box(c, FLOOR, 2.9, .3, 4.9, TRIM, .1)
    w.box(c, 6.35, 3.3, .7, .3, TRIM, .25)
    w.panel(c, FLOOR, 2.0, 3.5, metal("20262a"), .28)
    w.panel(c, 5.05, 2.0, .85, LAMP, .28)
    for s in (.6, w.length - .6):
        pilaster(m, w, s)
    for i in range(5):
        w.box(c, 0, 3.2, .3 * (5 - i), .25 * (i + 1) + .05, STEP, 2.8 + .15 * (5 - i))
    for s in (-2.6, 2.6):
        lantern(m, *w.xy(c + s, 3.2), 0)
    for s in (-7.2, 2.7):
        a, b = w.pt(c + s, 6.6, .3), w.pt(c + s, 9.0, 2.9)
        flag(m, a, b, 2.4)
    # Pall Mall East, the former College of Physicians entrance.
    w = m.wall((E, -F), (E, NORTH))
    c = 13.2
    portico(m, w, c, (-8.75, -5.25, -1.75, 1.75, 5.25, 8.75), 2.35, 9.55, .9, 18.1, -3)
    for s in (-7, -3.5, 0, 3.5, 7):
        if s:
            window(m, w, c + s, 2.3, 1.5, 3.6, s == -3.5)
        window(m, w, c + s, 8.1, 1.5, 3.6, s in (0, 7))
    w.box(c, .9, 2.6, .3, 4.6, TRIM, .1)
    w.panel(c, .9, 1.8, 3.9, "b9b5a5", .28)
    for s in (.6, 3.0, w.length - .6, w.length - 2.7):
        pilaster(m, w, s)
    for i in range(3):
        w.box(c, 0, 8, .3 * (3 - i), .25 * (i + 1), STEP, 3.4 + .13 * (3 - i))


def lantern(m, x, y, z):
    m.box(x, y, z, .75, .75, 1.75, STEP)
    m.column(x, y, z + 1.75, .13, 1.5, IRON, 6, .08)
    m.ellipsoid(x, y, z + 3.55, .28, .28, .36, warm("e9e2cc"), 6 if m.detail else 4, 4 if m.detail else 2)


def hip(m, x0, x1, y0, y1, z, top, tint):
    r = (x1 - x0) / 2
    a, b = ((x0 + x1) / 2, y0 + r, top), ((x0 + x1) / 2, y1 - r, top)
    p, q, s, t = (x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)
    m.tri(p, q, a, tint)
    m.quad(q, s, b, a, tint)
    m.tri(s, t, b, tint)
    m.quad(t, p, a, b, tint)


def attics(m):
    f = -F + .25
    # South wing: a full attic storey with slate roofs behind its parapet.
    x0, x1 = -E + .25, -7.7
    plan = [(x0, f), (-17.3, f), (-17.3, f + .9), (-11.8, f + .9), (-11.8, f), (x1, f), (x1, party(x1)), (x0, SOUTH)]
    m.prism(plan, TOP, 17.75, BATH, cap=DECK)
    for a, b in edges(plan[:7]):
        if (a, b) != (plan[6], plan[0]):
            w = m.wall(a, b)
            w.box(w.length / 2, 17.55, w.length + .3, .5, .25, TRIM)
    for a, b in ((plan[0], plan[1]), (plan[2], plan[3]), (plan[4], plan[5])):
        balustrade(m, (a[0], a[1] + .22), (b[0], b[1] + .22), 17.8)
    balustrade(m, (x0 + .22, SOUTH), (x0 + .22, f + .4), 17.8)
    balustrade(m, (-17.2, f - .1), (-11.9, f - .1), TOP, 1.0)
    w = m.wall((-E, f), (E, f))
    for x in (-23.9, -19.7, -9.8):
        window(m, w, E + x, 15.5, 1.3, 1.6, x == -19.7, across=2, up=2)
    w = m.wall((x0, SOUTH), (x0, f))
    for s in (1.8, 17.6):
        window(m, w, s, 15.5, 1.3, 1.6, s < 2, across=2, up=2)
    hip(m, -25.2, -18.4, -11.6, 5.6, 17.8, 20.0, SLATE)
    block(m, -15.6, -10.6, -4.5, 1.5, 17.75, 18.8, FRAME)
    for side in (-1, 1):
        q = [(-13.1 + side * 2.7, -4.7, 18.75), (-13.1 + side * 2.7, 1.7, 18.75), (-13.1, 1.7, 20.1), (-13.1, -4.7, 20.1)]
        m.quad(*(q if side > 0 else q[::-1]), glass("7f9a94"))
    m.tri((-15.6, -4.5, 18.75), (-10.6, -4.5, 18.75), (-13.1, -4.5, 20.0), SKY)
    m.tri((-10.6, 1.5, 18.75), (-15.6, 1.5, 18.75), (-13.1, 1.5, 20.0), SKY)
    m.column(-11.4, -8.6, 17.75, 1.35, .5, FRAME, 12 if m.detail else 8)
    m.dome(-11.4, -8.6, 18.25, 1.2, .9, glass("7f9a94"), 12 if m.detail else 8, 4 if m.detail else 2)

    # The tall central attic, added when the clubhouse became Canada House.
    x, back = 7.7, 2.0
    main = [(-x, f - .05), (x, f - .05), (x, back), (-x, back)]
    m.prism(main, TOP, 23.9, BATH, cap=DECK)
    m.box(0, (f + back) / 2, 20.75, 2 * x + .5, back - f + .6, .3, TRIM)
    m.box(0, (f + back) / 2, 23.7, 2 * x + .7, back - f + .8, .3, TRIM, top=DECK)
    r = .25
    for a, b in (((-x, f + r), (x, f + r)), ((x - r, f), (x - r, back)), ((x, back - r), (-x, back - r)),
                 ((-x + r, back), (-x + r, f))):
        balustrade(m, a, b, 24.0, 1.0, 5.1)
    w = m.wall((-x, f - .05), (x, f - .05))
    for i, u in enumerate(CENTRE):
        window(m, w, x + u, 16.2, 1.45, 3.5, i != 1, balcony=True)
        window(m, w, x + u, 21.5, 1.35, 1.5, i == 2, across=2, up=2)
    for side, wall in ((1, m.wall((x, f), (x, back))), (-1, m.wall((-x, back), (-x, f)))):
        for s in (4.3, 10.4):
            window(m, wall, s, 21.4, 1.3, 1.5, s > 5 and side > 0, across=2, up=2)
    block(m, -10.4, 3, back, 8.0, TOP, 21.6, BATH, DECK)
    for a, b in (((3, back), (3, 7.8)), ((3, 7.8), (-10.2, 7.8)), ((-10.2, 7.8), (-10.2, back))):
        balustrade(m, a, b, 21.6, .95, 4.4)
    hip(m, -7.5, -5, 3.6, 6.6, 21.6, 22.8, SKY)
    # Flagpole with its stays.
    m.box(0, -5.4, 24, 2.6, 2.6, .25, "aaa9a5")
    m.beam((0, -5.4, 24.2), (0, -5.4, 34.2), .11, WHITE, 6 if m.detail else 4, .06)
    for a, b in ((-3.4, -8), (3.4, -8), (-3.4, -2.8), (3.4, -2.8)):
        m.wire((a, b, 24), (0, -5.4, 28.4), .025, IRON)
    for s, tint, d in ((0, RED, .8), (.8, WHITE, 1.6), (2.4, RED, .8)):
        q = [(s + .08, -5.4, 32.2), (s + d + .08, -5.4, 32.2), (s + d + .08, -5.4, 33.9), (s + .08, -5.4, 33.9)]
        m.quad(*q, tint)
        m.quad(*q[::-1], tint)

    # North wing: two solid attic blocks above a planted roof.
    for a, b in ((x, 11.8), (17.2, 21.9)):
        block(m, a, b, f, f + 3.6, TOP, 17.75, BATH, DECK)
        m.box((a + b) / 2, f + 1.8, 17.55, b - a + .3, 3.9, .25, TRIM, top=DECK)
        balustrade(m, (a, f + .22), (b, f + .22), 17.8)
        for u in (a + .22, b - .22):
            if u > 8:
                balustrade(m, (u, f + .4), (u, f + 3.5), 17.8)
        window(m, m.wall((a, f), (b, f)), (b - a) / 2, 15.7, 1.1, 1.0, a > 9, across=2, up=2)
    block(m, 11.8, 17.2, f + .9, f + 2.2, TOP, 16.8, BATH, DECK)
    balustrade(m, (11.8, f + 1.2), (17.2, f + 1.2), 16.8)
    balustrade(m, (11.9, f - .1), (17.1, f - .1), TOP, 1.0)
    n = E - .3
    balustrade(m, (21.9, f + .1), (n, f + .1), TOP, 1.2)
    balustrade(m, (n, f), (n, -9.9), TOP, 1.2)
    balustrade(m, (n, 10.5), (n, NORTH - .1), TOP, 1.2)
    # Behind the ridge: sedum, two walk-on rooflights and a timber terrace.
    block(m, 8.4, 22.8, -8.4, 4.2, TOP, 15.45, "d8d5cc", leaf("7d8449"))
    for a in (9.8, 17.0):
        block(m, a, a + 4.4, -7.0, 2.6, TOP, 15.8, "363c40")
        m.quad((a + .4, -6.6, 15.84), (a + 4, -6.6, 15.84), (a + 4, 2.2, 15.84), (a + .4, 2.2, 15.84), SKY)
        for i in range(1, 5 if m.detail else 1):
            m.box(a + 2.2, -6.6 + 8.8 * i / 5, 15.82, 3.6, .1, .06, "363c40", bottom=False)
    block(m, 8.4, 24, 4.2, 9.6, TOP, 17.2, "a7a499", "9a6f4c")
    block(m, 8.6, 23.8, 9.6, 10.3, TOP, 20.0, leaf("4f6b38"))
    for z in (17.7, 18.2):
        m.beam((8.4, 4.25, z), (24, 4.25, z), .035, IRON, 4)
    for i in range(9 if m.detail else 0):
        m.beam((8.4 + 1.95 * i, 4.25, 17.2), (8.4 + 1.95 * i, 4.25, 18.2), .03, IRON, 4)


def forecourt(m):
    # Area railings along the three pavements. The live map supplies the rest.
    y = -F - 1.35
    runs = [((-E - .4, y), (E + .5, y)), ((E + .8, y), (E + .8, -10.4)),
            ((-E - .7, -10.4), (-E - .7, y)), ((-E - .7, 6.2), (-E - .7, 4.0))]
    for a, b in runs:
        for z in (.2, 1.05):
            m.beam((*a, z), (*b, z), .03, IRON, 4 if m.detail else 3)
        w = m.wall(a, b)
        n = max(2, round(w.length / .62))
        for i in range(n + 1 if m.detail else 0):
            w.panel(w.length * i / n, 0, .06, 1.25, IRON, 0)
    for x in (-21.8, -7.95, 7.95, 21.8):
        m.light(x, -F - .9, 2.4, 8, "ff9e55")
    for x in (-3.9, 0, 3.9):
        m.light(x, -F - .4, 2.4, 6.5, "ff9e55")
    for yy in (-8.6, -1.5, 5.4, 9):
        m.light(28, yy, 2.6, 6.5, "ff9e55")
    for yy in (-5, -1.4):
        m.light(-28.2, yy, 2.6, 4.2, "ffb775")


def build(m):
    body(m)
    square_front(m)
    ends(m)
    attics(m)
    forecourt(m)
