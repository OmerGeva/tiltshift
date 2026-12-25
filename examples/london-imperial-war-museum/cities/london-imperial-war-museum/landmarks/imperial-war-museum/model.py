"""Imperial War Museum London, the surviving centre of the 1815 Bethlem Hospital.

The portico faces Lambeth Road on the negative Y side, so +X is the west side.
The generalized OS outline sets the envelope. Heights and bays are estimates
by eye, tied to the published size of the 1989 atrium vault.
"""
from math import cos, pi, sin

from art import ashlar, brick, circle, glass, metal, pavers, shingle, warm, washed

PLACE = dict(
    name="Imperial War Museum London",
    at=[-0.1086055, 51.4958061],
    angle=179.4,
    group="attraction",
    view=[0, -36, 10, 17.6, 60, 146],
    detail=95,
    replace=[[(-28.3, -55.8), (28.3, -55.8), (28.3, 53.6), (-28.3, 53.6)]],
    lot=dict(ground=[[-12, -84], [12, -84], [28.8, -56.2], [28.8, 54], [-28.8, 54], [-28.8, -56.2]]),
)

FRONT = brick("8d7558")
STOCK = brick("ab8f62")
MODERN = brick("88704f")
STONE = ashlar("d8d2c4")
PALE = washed("ded8ca")
STUCCO = "e2ded3"
OCHRE = washed("cdb06a")
COPPER = metal("6fa695")
RIB = metal("83b8a6")
SLATE = shingle("5b626b")
LEAD = "9a9fa1"
TRIM = "ebe7dc"
PANE = glass("3a4650")
LAMP = warm("3a4650")
VAULT = "cfd6d6"
VAULT2 = glass("7d8b92")
STEEL = metal("c9cecf")
GUN = metal("6f7f89")
BLOCK = "575b5d"

BAY = 3.58
FACE = -49.6           # wall behind the portico
WING = -46.2           # set-back outer bays
BACK = -31.0           # rear of the front block
SOUTH = 53.4
HALF = 19.7
OUT = 27.8
SIDE = 27.1            # long gallery ranges
WALL = 13.7
TOP = 15.1
DOME = -40.2
SPLIT = 8.0            # east side changes from 1815 brick to the modern wing


def occupied(i, floor, face):
    """The same few rooms glow at both detail levels."""
    return (i * 7 + floor * 11 + face * 5) % 13 in (0, 4)


def sash(m, w, s, z, wide, high, on, bars=3):
    w.panel(s, z - .16, wide + .4, high + .34, TRIM, .05)
    w.panel(s, z, wide, high, LAMP if on else PANE, .1)
    if m.detail:
        w.panel(s, z, .07, high, TRIM, .14)
        for i in range(1, bars):
            w.panel(s, z + high * i / bars - .03, wide, .06, TRIM, .145)


def arched(m, w, s, z, wide, high, on):
    if m.detail:
        w.arch(s, z - .12, wide + .3, high + .27, TRIM, .05, 6)
        w.arch(s, z, wide, high, LAMP if on else PANE, .1, 6)
        w.panel(s, z, .07, high - .1, TRIM, .14)
        w.panel(s, z + high * .5, wide, .07, TRIM, .145)
    else:
        w.panel(s, z, wide + .1, high, LAMP if on else PANE, .1)


def hip(m, x0, y0, x1, y1, z, top, inset, tint=SLATE):
    a = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    if x1 - x0 > y1 - y0:
        y = (y0 + y1) / 2
        p, q = (x0 + inset, y, top), (x1 - inset, y, top)
        A, B, C, D = [(*v, z) for v in a]
        m.quad(A, B, q, p, tint)
        m.quad(C, D, p, q, tint)
        m.tri(B, C, q, tint)
        m.tri(D, A, p, tint)
    else:
        x = (x0 + x1) / 2
        p, q = (x, y0 + inset, top), (x, y1 - inset, top)
        A, B, C, D = [(*v, z) for v in a]
        m.quad(B, C, q, p, tint)
        m.quad(D, A, p, q, tint)
        m.tri(A, B, p, tint)
        m.tri(C, D, q, tint)


def balustrade(m, x0, x1, y):
    """Stone rail over the projecting front, with panels of balusters."""
    n = max(1, round((x1 - x0) / 3.6))
    m.box((x0 + x1) / 2, y, WALL, x1 - x0, .5, .3, STONE, bottom=False)
    m.box((x0 + x1) / 2, y, TOP - .22, x1 - x0, .52, .22, STONE)
    for i in range(n + 1):
        m.box(x0 + (x1 - x0) * i / n, y, WALL + .3, .7, .46, TOP - WALL - .52, STONE, top=False, bottom=False)
    for i in range(n):
        a, b = x0 + (x1 - x0) * i / n + .35, x0 + (x1 - x0) * (i + 1) / n - .35
        if m.detail:
            for j in range(6):
                m.box(a + (b - a) * (j + .5) / 6, y, WALL + .3, .22, .22, TOP - WALL - .52, STONE,
                      top=False, bottom=False)
        else:
            m.box((a + b) / 2, y, WALL + .3, b - a, .16, TOP - WALL - .52, "aaa598", top=False, bottom=False)


def front(m):
    # Projecting centre of eleven bays, then three set-back bays on each side.
    m.box(0, (FACE + BACK) / 2, 0, 2 * HALF, BACK - FACE, WALL, FRONT, top=LEAD, bottom=False)
    for side in (-1, 1):
        x = side * (HALF + OUT) / 2
        m.box(x, (WING + BACK) / 2, 0, OUT - HALF, BACK - WING, WALL, FRONT, top=False, bottom=False)
        m.box(x, (WING + BACK) / 2, WALL, OUT - HALF + .3, BACK - WING + .3, .45, STONE, top=LEAD)
        hip(m, x - 3.6, WING + .6, x + 3.6, BACK - .6, WALL + .45, 16.8, 3.6)
    w = m.wall((-HALF, FACE), (HALF, FACE))
    for i in range(11):
        s = HALF + (i - 5) * BAY
        if i != 5:
            sash(m, w, s, 2.35, 1.35, 2.75, occupied(i, 0, 0), 4)
        sash(m, w, s, 7.05, 1.35, 2.75, occupied(i, 1, 0), 4)
        sash(m, w, s, 11.55, 1.3, 1.15, occupied(i, 2, 0), 2)
        if m.detail and abs(i - 5) > 2:
            w.box(s, 10.02, 1.95, .34, .16, STONE)
    # Three entrance doors sit under the portico. No sign lettering.
    w.panel(HALF, 1.5, 2.5, 3.7, STONE, .06)
    w.panel(HALF, 1.5, 1.7, 3.1, LAMP, .12)
    for side in (-1, 1):
        a, b = sorted((side * HALF, side * OUT))
        v = m.wall((a, WING), (b, WING))
        for i, s in enumerate((1.9, 5.7)):
            sash(m, v, s, 2.35, 1.3, 2.75, occupied(i + side, 0, 1), 4)
            sash(m, v, s, 7.05, 1.3, 2.75, occupied(i + side, 1, 1), 4)
            sash(m, v, s, 11.55, 1.25, 1.15, False, 2)
        v.box(v.length / 2, 0, v.length, .3, 1.5, STONE)
        v.box(v.length / 2, 6.3, v.length, .2, .28, STONE)
        # Return walls of the outer pavilions, square sashes in three bays.
        e = m.wall((OUT, WING), (OUT, BACK)) if side > 0 else m.wall((-OUT, BACK), (-OUT, WING))
        for i in range(3):
            s = e.length * (i + .5) / 3
            sash(m, e, s, 3.6, 1.35, 2.5, occupied(i, 0, 2 + side), 4)
            sash(m, e, s, 7.6, 1.35, 2.4, occupied(i, 1, 2 + side), 4)
            sash(m, e, s, 11.4, 1.3, 1.2, False, 2)
        e.box(e.length / 2, 0, e.length, .16, 2.8, STUCCO)
        e.box(e.length / 2, 6.5, e.length, .18, .28, STONE)
        a, b = sorted((side * 9.8, side * HALF))
        m.box((a + b) / 2, FACE - .13, 0, b - a, .3, 1.5, STONE)
        m.box((a + b) / 2, FACE - .08, 6.3, b - a, .24, .3, STONE)
        m.box((a + b) / 2, FACE - .16, 13.3, b - a, .5, .4, STONE)
        balustrade(m, a, b, FACE + .1)
        m.box(side * (HALF - .1), (FACE + WING) / 2 + .3, WALL, .45, WING - FACE + .4, TOP - WALL, STONE)
        # Slate roofs either side of the dome base.
        hip(m, *(sorted((side * 9.2, side * 19))[0], -47.6, sorted((side * 9.2, side * 19))[1], -32),
            WALL, 16.9, 4.8)


def portico(m):
    y = FACE - 3.5
    # Steps and landing.
    for i in range(5 if m.detail else 3):
        n = 5 if m.detail else 3
        z = 1.5 * (n - i) / n
        m.box(0, (FACE - 4.5 - i * .42 * 5 / n + FACE) / 2, 0, 20.8, 4.5 + i * .42 * 5 / n, z, STONE, bottom=False)
    for i in range(6):
        x = (i - 2.5) * BAY
        m.box(x, y, 1.5, 1.65, 1.65, .3, STONE, bottom=False)
        m.column(x, y, 1.8, .68, 8.95, PALE, 12 if m.detail else 8, .57, cap=False)
        m.box(x, y, 10.75, 1.5, 1.2, .4, STONE)
        if m.detail:
            m.column(x, y, 1.8, .8, .25, STONE, 12)
            for s in (-1, 1):
                m.beam((x + s * .66, y - .66, 10.78), (x + s * .66, y + .66, 10.78), .3, STONE, 8)
                v = [(x + s * .66 + .3 * cos(pi * k / 4), y - .67, 10.78 + .3 * sin(pi * k / 4)) for k in range(8)]
                for k in range(1, 7):
                    m.tri(v[0], v[k], v[k + 1], STONE)
    for s in (-1, 1):
        m.box(s * 2.5 * BAY, FACE - .15, 1.5, 1.25, .4, 9.65, STONE)
    # Entablature with a blank frieze.
    m.box(0, (y - .75 + FACE) / 2, 11.15, 19.5, FACE - y + .75, 1.95, PALE)
    m.box(0, (y - 1.15 + FACE) / 2, 13.1, 20.5, FACE - y + 1.15, .4, STONE)
    f, r = y - .7, FACE + 5
    a, b, c = (-10.1, 13.5), (10.1, 13.5), (0, 16.7)
    m.tri((a[0], f, a[1]), (b[0], f, b[1]), (c[0], f, c[1]), PALE)
    for s in (-1, 1):
        p, q = (s * 10.3, f - .45, 13.45), (0, f - .45, 16.95)
        m.quad(*[(p, q, (0, r, 16.95), (s * 10.3, r, 13.45)),
                 (q, p, (s * 10.3, r, 13.45), (0, r, 16.95))][s > 0], LEAD)
        lo, hi = (s * 10.3, f - .45, 13.0), (0, f - .45, 16.45)
        m.quad(*[(p, lo, hi, q), (lo, p, q, hi)][s > 0], STONE)
        m.quad(*[(lo, (s * 10.3, f, 13.0), (0, f, 16.45), hi),
                 ((s * 10.3, f, 13.0), lo, hi, (0, f, 16.45))][s > 0], STONE)
    # A plain raised cartouche stands in for the coat of arms.
    m.ellipsoid(0, f, 14.65, 1.1, .2, .85, STONE, 8, 4)
    if m.detail:
        for s in (-1, 1):
            m.ellipsoid(s * 1.75, f, 14.4, .85, .14, .5, STONE, 7, 4)
    m.light(0, FACE - 1.6, 4.6, 8, "ffca8c")


def octagon(r, y=DOME):
    return circle(0, y, r, 8, pi / 8)


def dome(m):
    # Stepped base, blank ochre attic, octagonal drum, ribbed copper dome.
    m.box(0, DOME + .6, WALL, 20.4, 14.4, 2.6, OCHRE, top=LEAD, bottom=False)
    m.box(0, DOME + .6, 16.3, 20.8, 14.8, .35, STONE)
    m.box(0, DOME, 16.65, 13.6, 12.6, 2.35, OCHRE, bottom=False, top=False)
    m.box(0, DOME, 19.0, 14.2, 13.2, .4, COPPER)
    for s in (-1, 1):
        for y in (DOME - 5.2, DOME + 5.2):
            # Scroll buttresses beside the attic and urns on its corners.
            p = [(s * 6.8, 16.65), (s * 9.4, 16.65), (s * 9.2, 17.35), (s * 7.9, 17.65), (s * 7.3, 18.6), (s * 6.8, 18.8)]
            for d, flip in ((-.45, s < 0), (.45, s > 0)):
                q = [(x, y + d, z) for x, z in p]
                q = q[::-1] if flip else q
                for k in range(1, 5):
                    m.tri(q[0], q[k], q[k + 1], STONE)
            for (x, z), (u, v) in zip(p[1:], p[2:]):
                q = [(x, y - .45, z), (x, y + .45, z), (u, y + .45, v), (u, y - .45, v)]
                m.quad(*(q if s > 0 else q[::-1]), STONE)
            m.box(s * 6.1, y - .3 * (1 if y > DOME else -1), 19.4, 1.1, 1.1, .5, COPPER)
            m.ellipsoid(s * 6.1, y - .3 * (1 if y > DOME else -1), 20.45, .6, .6, .75, COPPER, 7 if m.detail else 5, 4)
    drum = octagon(5.3)
    m.prism(octagon(5.6), 19.4, 20.1, STONE)
    m.sides(drum, 20.1, drum, 26.1, washed("d6c9a4"))
    for i, (a, b) in enumerate(zip(drum, drum[1:] + drum[:1])):
        w = m.wall(a, b)
        L = w.length
        for s in (.52, L - .52):
            w.box(s, 20.1, .88, .36, 5.5, STONE)
            if m.detail:
                w.box(s, 25.2, 1.02, .5, .5, STONE)
        if m.detail:
            w.arch(L / 2, 20.75, 1.75, 3.95, STONE, .05, 8)
        w.arch(L / 2, 20.9, 1.35, 3.65, LAMP if i in (1, 5, 6) else PANE, .1, 8 if m.detail else 4)
        if m.detail:
            w.panel(L / 2, 20.9, .07, 3.5, TRIM, .13)
            for z in (21.8, 22.7, 23.6):
                w.panel(L / 2, z, 1.35, .06, TRIM, .135)
    m.prism(octagon(5.6), 25.7, 26.3, STONE, bottom=True)
    if m.detail:
        o = octagon(5.75)
        for a, b in zip(o, o[1:] + o[:1]):
            w = m.wall(a, b)
            for k in range(8):
                w.box(w.length * (k + .5) / 8, 26.3, .22, .5, .22, STONE)
    m.prism(octagon(6.15), 26.5, 26.85, STONE, bottom=True)
    m.prism(octagon(5.95), 26.85, 27.2, COPPER)
    curve = [(5.5, 27.2), (5.55, 28.4), (5.4, 29.7), (5.02, 31.0), (4.35, 32.3), (3.35, 33.4), (2.2, 34.15), (1.35, 34.5)]
    if not m.detail:
        curve = curve[::2] + curve[-1:]
    rings = [octagon(r) for r, _ in curve]
    for (_, z), (_, t), a, b in zip(curve, curve[1:], rings, rings[1:]):
        m.sides(a, z, b, t, COPPER)
        for p, q in zip(a, b):
            if m.detail:
                m.beam((*p, z), (*q, t), .11, RIB, 4)
    # White-framed round windows at the foot of each dome face.
    base = octagon(5.62)
    for a, b in zip(base, base[1:] + base[:1]):
        w = m.wall(a, b)
        s, n = w.length / 2, 12 if m.detail else 7
        w.box(s, 27.2, 2.0, .5, .5, STONE)
        for r, out, tint in ((.98, .16, STONE), (.56, .22, PANE)):
            v = [w.pt(s + r * cos(2 * pi * k / n), 28.55 + r * sin(2 * pi * k / n), out) for k in range(n)]
            for k in range(1, n - 1):
                m.tri(v[0], v[k], v[k + 1], tint)
    # Lantern, cap and finial.
    m.prism(octagon(1.5), 34.4, 34.8, RIB)
    m.prism(octagon(.8), 34.8, 36.8, glass("2f4a47"))
    for x, y in octagon(1.02):
        m.box(x, y, 34.8, .26, .26, 2, COPPER, top=False, bottom=False)
    m.prism(octagon(1.4), 36.8, 37.1, RIB, bottom=True)
    for r, z, q, t in ((1.12, 37.1, 1.0, 37.75), (1.0, 37.75, .55, 38.35), (.55, 38.35, .1, 38.6)):
        m.sides(octagon(r), z, octagon(q), t, COPPER)
    m.beam((0, DOME, 38.5), (0, DOME, 39.9), .08, RIB, 4)
    m.ellipsoid(0, DOME, 38.95, .2, .2, .2, RIB, 6, 4)


def flag(m, x, y, z, h, size, tint):
    m.beam((x, y, z), (x, y, z + h), .09, TRIM, 5 if m.detail else 3)
    top = z + h - .2
    for s in (-1, 1):
        def q(u0, v0, u1, v1, t, d=0):
            r = [(x + u0, y + s * d, v0), (x + u1, y + s * d, v0), (x + u1, y + s * d, v1), (x + u0, y + s * d, v1)]
            m.quad(*(r if s < 0 else r[::-1]), t)
        q(.1, top - size, .1 + 1.8 * size, top, tint, .02)
        if tint != TRIM:
            for v0, v1 in ((top - size, top), (top, top - size)):
                d = .14 * size * (1 if v1 > v0 else -1)
                r = [(x + .1, y + s * .035, v0), (x + .1 + abs(d), y + s * .035, v0),
                     (x + .1 + 1.8 * size, y + s * .035, v1), (x + .1 + 1.8 * size - abs(d), y + s * .035, v1)]
                m.quad(*(r if (s < 0) == (d > 0) else r[::-1]), TRIM)
            q(.1, top - size * .66, .1 + 1.8 * size, top - size * .34, TRIM, .05)
            q(.1 + .72 * size, top - size, .1 + 1.08 * size, top, TRIM, .05)
            q(.1, top - size * .58, .1 + 1.8 * size, top - size * .42, "b23a40", .08)
            q(.1 + .82 * size, top - size, .1 + .98 * size, top, "b23a40", .08)


def ranges(m):
    """The two long gallery wings, with the modern south-east extension."""
    for side in (-1, 1):
        x = side * (SIDE + 15.5) / 2
        end = SPLIT if side < 0 else SOUTH
        m.box(x, (BACK + end) / 2, 0, SIDE - 15.5, end - BACK, 14.6, STOCK, top=LEAD, bottom=False)
        w = m.wall((SIDE, BACK), (SIDE, end)) if side > 0 else m.wall((-SIDE, end), (-SIDE, BACK))
        L = w.length
        n = round(L / 3.5)
        for i in range(n):
            s = L * (i + .5) / n
            j = i if side > 0 else n - 1 - i
            for f, (z, h) in enumerate(((3.7, 2.3), (7.45, 2.3), (11.2, 1.75))):
                arched(m, w, s, z, 1.3, h, occupied(j, f, 5 + side))
            if j < 6 or j % 4 == 1:
                arched(m, w, s, 1.0, 1.1, 1.2, False)
        for z in (6.65, 14.3):
            w.box(L / 2, z, L, .2, .3, STONE)
        band = 21.0
        s = band / 2 if side > 0 else L - band / 2
        w.box(s, 0, band, .1, 2.8, STUCCO)
        # Tall brick flue pier and downpipes break the long wall.
        if side > 0:
            w.box(L * 12 / n, 0, 1.5, 1.0, 15.5, STOCK)
        if m.detail:
            for k in (6, 9, 15, 18, 21):
                if k < n:
                    m.beam(w.pt(L * k / n, .2, .16), w.pt(L * k / n, 14.2, .16), .08, "3d4143", 4)
        hip(m, *sorted((side * 16.2, side * 26.4))[:1], BACK + .4, sorted((side * 16.2, side * 26.4))[1], end - .5,
            14.6, 16.3, 4.5)
        # Skylight strips on the slate slopes.
        for i in range(9 if side > 0 else 4):
            y = BACK + 10 + i * 7.4
            for u, v in ((22.4, 24.8), (17.8, 20.2)):
                rise = lambda t: 14.6 + 1.7 * (1 - abs(t - 21.3) / 5.1) + .07
                c = [(side * u, y - 2, rise(u)), (side * v, y - 2, rise(v)), (side * v, y + 2, rise(v)), (side * u, y + 2, rise(u))]
                m.quad(*(c if side > 0 else c[::-1]), glass("8d9ca3"))

    # Modern wing: dark brick, white concrete bands and tall dark strips.
    x0, x1 = -28.0, -15.5
    m.box((x0 + x1) / 2, (SPLIT + SOUTH) / 2, 0, x1 - x0, SOUTH - SPLIT, 14.6, MODERN, top=LEAD, bottom=False)
    w = m.wall((x0, SOUTH), (x0, SPLIT))
    v = m.wall((x1, SOUTH), (x0, SOUTH))
    for wall in (w, v):
        for z in (2.7, 6.45, 10.3, 14.1):
            wall.box(wall.length / 2, z, wall.length + .2, .28, .5, STUCCO)
    n = 17
    for i in range(n):
        for f, (z, h) in enumerate(((3.3, 3.05), (7.05, 3.15), (10.9, 3.1))):
            w.panel(8 + (w.length - 9.5) * (i + .5) / n, z, 1.25, h, LAMP if occupied(i, f, 9) else PANE, .07)
    m.box(-21.7, 30, 14.6, 8.5, 34, 1.9, metal("a5abad"))
    if m.detail:
        for i in range(17):
            m.box(-25.98, 14 + i * 2, 14.75, .1, 1.3, 1.5, "7d8487")
        m.rail([(-27.7, SPLIT + .5, 15.7), (-27.7, 53, 15.7), (-16, 53, 15.7)], .05, STEEL, 4)


def vault(m):
    """Atrium infill, plant roofs and the continuous barrel spine."""
    m.box(0, (BACK + SOUTH) / 2, 0, 31, SOUTH - BACK, 14.6, MODERN, top=LEAD, bottom=False)
    r, spring, rise = 6.0, 17.0, 5.4
    y0, y1, y2 = -30.4, 9.6, 41.0
    for s in (-1, 1):
        c = [(s * r, y0, spring), (s * 15.4, y0, 14.7), (s * 15.4, y2, 14.7), (s * r, y2, spring)]
        m.quad(*(c if s > 0 else c[::-1]), "b3b7b7")
        for y, flip in ((y0, s > 0), (y2, s < 0)):
            c = [(s * r, y, 14.6), (s * 15.4, y, 14.6), (s * 15.4, y, 14.7), (s * r, y, spring)]
            m.quad(*(c if flip else c[::-1]), MODERN)
        for y in (-22, -8, 6, 20, 33):
            m.box(s * 11.6, y, 15.2, 4.6, 7.5, 1.9, metal("a7adae"))
            if m.detail:
                for k in (-2, 0, 2):
                    m.box(s * 11.6, y + k, 17.1, 1.5, 1.5, .28, "7b8285")
        m.beam((s * r, y0, spring), (s * r, y2, spring), .2, STEEL, 4)
    n = 12 if m.detail else 8
    arc = [(-r * cos(pi * i / n), spring + rise * sin(pi * i / n)) for i in range(n + 1)]
    for a, b, tint in ((y0, y1, VAULT), (y1, y2, VAULT2)):
        for (x, z), (u, v) in zip(arc, arc[1:]):
            m.quad((x, a, z), (u, a, v), (u, b, v), (x, b, z), tint)
    for y, flip in ((y0, False), (y2, True)):
        for (x, z), (u, v) in zip(arc, arc[1:]):
            t = [(0, y, spring), (x, y, z), (u, y, v)]
            m.tri(*(t[::-1] if flip else t), PANE)
        c = [(-r, y, 14.6), (r, y, 14.6), (r, y, spring), (-r, y, spring)]
        m.quad(*(c[::-1] if flip else c), "b3b7b7")
    # Projecting hoops mark the ends and the join between building phases.
    hoops = [y0, y1 - .8, y1 + .8, y2]
    if m.detail:
        hoops += [y0 + 40 * i / 8 for i in range(1, 8)] + [y1 + 31.4 * i / 6 for i in range(1, 6)]
    for i, y in enumerate(hoops):
        k = 1.05 if i in (1, 2) else 1.0
        m.rail([(x * k, y, spring + (z - spring) * k) for x, z in arc], .16 if i < 4 else .08, STEEL, 4 if m.detail else 3)
    # South wall of the later phases, plain because no clear photo was found.
    w = m.wall((SIDE, SOUTH), (-15.5, SOUTH))
    for z in (2.7, 6.45, 10.3, 14.1):
        w.box(w.length / 2, z, w.length, .24, .45, STUCCO)
    for i in range(9):
        for f, z in enumerate((3.4, 7.15, 11.0)):
            w.panel(w.length * (i + .5) / 9, z, 1.6, 2.5, LAMP if occupied(i, f, 12) else PANE, .07)


def guns(m):
    """The pair of 15-inch naval guns on the entrance axis."""
    m.box(0, -68.5, .1, 7.2, 5.6, 1.5, BLOCK, bottom=False)
    m.box(0, -67.6, 1.6, 6.4, 3.2, 1.0, BLOCK, bottom=False)
    n = 12 if m.detail else 7
    for s in (-1, 1):
        def at(t):
            return s * 1.65, -64.3 - t * .966, 2.35 + t * .2588
        for a, b, r, q in ((0, 6.2, .72, .68), (6.2, 10.5, .55, .47), (10.5, 16.2, .43, .34), (16.2, 16.5, .42, .42)):
            m.beam(at(a), at(b), r, GUN, n, q)
        for t, r, back in ((0, .72, True), (16.5, .42, False)):
            x, y, z = at(t)
            v = [(x + r * cos(2 * pi * k / n), y + r * .2588 * sin(2 * pi * k / n), z + r * .966 * sin(2 * pi * k / n))
                 for k in range(n)]
            v = v[::-1] if back else v
            for k in range(1, n - 1):
                m.tri(v[0], v[k], v[k + 1], "4b5358")
    # Paved ring around the mounting and paths to the steps.
    m.prism(circle(0, -70, 12, 32), .02, .07, pavers("b9b2a4"))
    m.box(0, -56.9, .02, 21, 4.2, .05, pavers("b9b2a4"), bottom=False)
    m.box(0, -82.9, .02, 3.2, 2, .04, pavers("b9b2a4"), bottom=False)
    for s in (-1, 1):
        for x, w in ((10, 4.2), (17.6, 6)):
            m.box(s * x, -61.6 if x < 12 else -53.2, .05, w, 1.8, .7, "5d7044", bottom=False)


def build(m):
    front(m)
    portico(m)
    dome(m)
    ranges(m)
    vault(m)
    guns(m)
    flag(m, 0, FACE - 3.2, 16.6, 6.6, 1.3, "34477c")
    for s in (-1, 1):
        flag(m, s * 17.4, FACE + 1.2, TOP - .5, 4.6, .8, TRIM)
