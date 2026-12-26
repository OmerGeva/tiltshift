"""David Sassoon Library and Reading Room, Mumbai, after its 2023 roof restoration.

The origin is the middle of the tiled reading-room block. MG Road is on the
negative Y side, so local +X runs north. Heights are estimated by eye.
"""
from math import acos, cos, pi, sin

from art import (ashlar, circle, clay, glass, lit_stone, metal, warm)

W = 10.7                          # half the width of the library
FRONT, HALL, BACK = -10.1, -5.2, 5.2
WING_W, WING_E, WING_B = -3.8, 3.3, 16.7
PORCH, PORCH_Y = 2.7, -13.5
FLOOR, DECK = 6.3, 12.3           # reading-room floor and front terrace
TW, EAVE, APEX = 3.4, 17.4, 22.3  # clock tower
INNER = -7.3                      # wall behind the arcades

FOOTPRINT = [[-W, FRONT], [-PORCH, FRONT], [-PORCH, PORCH_Y], [PORCH, PORCH_Y],
             [PORCH, FRONT], [W, FRONT], [W, BACK], [WING_E, BACK], [WING_E, WING_B],
             [WING_W, WING_B], [WING_W, BACK], [-W, BACK]]

PLACE = dict(
    name="David Sassoon Library",
    at=[72.83112892, 18.92771877],
    angle=91.06,
    group="attraction",
    view=[0, -3, 10, 20.1, 62, -62],
    detail=60,
    replace=[FOOTPRINT],
    lot=dict(ground=[[-11.7, -11.1], [-3.7, -11.1], [-3.7, -14.4], [3.7, -14.4], [3.7, -11.1],
                     [11.7, -11.1], [11.7, 6.2], [4.3, 6.2], [4.3, 17.7],
                     [-4.8, 17.7], [-4.8, 6.2], [-11.7, 6.2]], surface="plaza"),
)

RUBBLE = ashlar("b18a58")
INSIDE = "75624a"
BASE = ashlar("b99a6c")
STONE = ashlar("d8ccb3")
PALE = "ded3bd"
DARK = "566059"
TILE = clay("9c5a49")
IRON = metal("2a2e30")
GILT = metal("b9964d")
PANE = glass("3a3431")
SASH = "6b3a2c"
LAMP = warm("4b3a2d")


def curve(half, rise, n, out=0.):
    """Offsets along one pointed arch, from the right spring to the crown."""
    r = (half * half + rise * rise) / (2 * half)
    end = acos((r - half) / (r + out))
    return [(half - r + (r + out) * cos(end * i / n), (r + out) * sin(end * i / n))
            for i in range(n + 1)]


def outline(half, rise, n, out=0.):
    right = curve(half, rise, n, out)
    return right + [(-x, z) for x, z in right[-2::-1]]


def voussoirs(m, w, s, spring, half, rise, t, out=.06):
    """The banded light and dark stones around each arch."""
    n = 6 if m.detail else 2
    a, b = outline(half, rise, n), outline(half, rise, n, t)
    for i in range(2 * n):
        tint = "a9a596" if not m.detail else (PALE if (i if i < n else i + 1) % 2 == 0 else DARK)
        m.quad(w.pt(s + a[i][0], spring + a[i][1], out), w.pt(s + b[i][0], spring + b[i][1], out),
               w.pt(s + b[i + 1][0], spring + b[i + 1][1], out),
               w.pt(s + a[i + 1][0], spring + a[i + 1][1], out), tint)


def arcade(m, w, s0, s1, z0, z1, bays, half, sill, spring, rise, t, paint, depth=.55):
    """A wall with real pointed openings and visible masonry thickness."""
    n = 6 if m.detail else 2
    at = s0
    for s in bays:
        w.panel((at + s - half) / 2, z0, s - half - at, z1 - z0, paint, 0)
        at = s + half
        if sill > z0:
            w.panel(s, z0, 2 * half, sill - z0, paint, 0)
        arc = outline(half, rise, n)
        for (a, za), (b, zb) in zip(arc, arc[1:]):
            m.quad(w.pt(s + b, spring + zb), w.pt(s + a, spring + za),
                   w.pt(s + a, z1), w.pt(s + b, z1), paint)
            if m.detail:
                m.quad(w.pt(s + a, spring + za), w.pt(s + b, spring + zb),
                       w.pt(s + b, spring + zb, -depth), w.pt(s + a, spring + za, -depth), PALE)
        for side in (-1, 1):
            e = s + side * half
            p = [w.pt(e, sill), w.pt(e, sill, -depth), w.pt(e, spring, -depth), w.pt(e, spring)]
            m.quad(*(p if side < 0 else p[::-1]), PALE)
        voussoirs(m, w, s, spring, half, rise, t)
    w.panel((at + s1) / 2, z0, s1 - at, z1 - z0, paint, 0)


def pointed(m, w, s, z, half, spring, rise, tint, out, n=None):
    """A flat pointed panel, for glass and tracery."""
    n = n or (4 if m.detail else 2)
    w.panel(s, z, 2 * half, spring - z, tint, out)
    arc = outline(half, rise, n)
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.tri(w.pt(s, spring, out), w.pt(s + a, spring + za, out), w.pt(s + b, spring + zb, out), tint)


def disc(m, w, s, z, r, tint, out, n=12):
    ring = [(s + r * cos(2 * pi * i / n), z + r * sin(2 * pi * i / n)) for i in range(n)]
    for a, b in zip(ring[1:], ring[2:]):
        m.tri(w.pt(*ring[0], out), w.pt(*a, out), w.pt(*b, out), tint)


def twin(m, w, s, sill, half=1.2, spring=14.75, rise=1.6, lit=(), dark=PANE):
    """Two lancets and a small round light below one banded arch."""
    pointed(m, w, s, sill, half, spring, rise, STONE, .04)
    voussoirs(m, w, s, spring, half, rise, .22)
    for i in (0, 1):
        c = s + (i * 2 - 1) * half * .47
        glazing = LAMP if i in lit else dark
        if m.detail:
            pointed(m, w, c, sill + .12, half * .37, spring - .1, half * .6, SASH, .07)
        pointed(m, w, c, sill + .18, half * .31, spring - .1, half * .5, glazing, .10)
        if m.detail:
            w.panel(c, sill + .18, .06, spring - sill, SASH, .13)
            w.panel(c, sill + .85, half * .62, .06, SASH, .134)
    disc(m, w, s, spring + rise * .48, half * .25, dark, .08, 10 if m.detail else 6)


def spire(m, x, y, z, r, base, top):
    """An octagonal stone pinnacle on a small collared shaft."""
    n = 8 if m.detail else 4
    m.column(x, y, z, r, base - z, STONE, n, phase=pi / n)
    if m.detail:
        m.column(x, y, base, r * 1.25, .16, PALE, 8, phase=pi / 8)
        m.column(x, y, top - .05, .11, .22, PALE, 6)
    m.column(x, y, base + (.16 if m.detail else 0), r * .92, top - base - .16, STONE, n,
             upper=.05, cap=False, phase=pi / n)


def railing(m, a, b, z, h=.95, step=.62):
    """Iron terrace railing with small gilt bosses."""
    w = m.wall(a, b)
    s = w.length / 2
    w.box(s, z + h - .07, w.length, .07, .07, IRON)
    if not m.detail:
        w.box(s, z + h * .5, w.length, .05, .06, IRON)
        return
    w.box(s, z + .12, w.length, .05, .05, IRON)
    w.box(s, z + h * .55, w.length, .05, .05, IRON)
    n = max(1, round(w.length / step))
    for i in range(n + 1):
        m.box(*w.xy(w.length * i / n), z, .045, .045, h + .12, IRON, w.angle, bottom=False)
    for i in range(n):
        w.panel(w.length * (i + .5) / n, z + h * .62, .2, .16, GILT, .04)


def vane(m, x, y, z, h):
    m.beam((x, y, z), (x, y, z + h), .045, IRON, 4)
    m.box(x, y, z + h * .55, .62, .05, .06, IRON)
    m.box(x, y, z + h * .55, .05, .62, .06, IRON)
    if m.detail:
        m.box(x, y, z + h * .38, .28, .28, .1, GILT)


def cresting(m, a, b, z):
    w = m.wall(a, b)
    w.box(w.length / 2, z, w.length, .1, .1, IRON)
    w.box(w.length / 2, z + .38, w.length, .04, .05, IRON)
    if m.detail:
        n = round(w.length / .5)
        for i in range(n + 1):
            m.box(*w.xy(w.length * i / n), z, .05, .05, .68, IRON, w.angle, bottom=False)


def front(m):
    """Open arcades across the street front, with their deep verandahs."""
    w = m.wall((-W, FRONT), (W, FRONT))
    ground = [W + x for x in (-8.35, -5.25, 5.25, 8.35)]
    split = [(0, W - PORCH, ground[:2]), (W + PORCH, 2 * W, ground[2:])]
    for a, b, bays in split:
        arcade(m, w, a, b, 0, FLOOR, bays, 1.2, 0, 2.95, 1.85, .34, RUBBLE)
        for s in bays:
            for side in (-1, 1):              # pale piers under the arches
                w.panel(s + side * 1.37, 0, .34, 2.75, BASE, .05)
                if m.detail:
                    w.box(s + side * 1.37, 2.72, .4, .3, .23, PALE)
    # The porch stands in front of this part of the wall.
    arcade(m, w, W - PORCH, W + PORCH, 0, FLOOR, [W], 1.3, 0, 2.95, 2.0, .3, RUBBLE)
    upper = [W + g * 6.7 + i * 1.95 for g in (-1, 0, 1) for i in (-1, 0, 1)]
    arcade(m, w, 0, 2 * W, FLOOR, DECK - .5, upper, .7, FLOOR + .45, 8.75, 1.2, .26, RUBBLE)
    for s in (.65, W - 3.35, W + 3.35, 2 * W - .65):
        w.box(s, FLOOR + .45, 1.2, .16, 2.1, STONE)
        w.box(s, 8.5, 1.32, .3, .26, PALE)
    if m.detail:
        for g in (-1, 0, 1):
            for i in (-.5, .5):
                x = g * 6.7 + i * 1.95
                m.column(x, FRONT + .2, FLOOR + .45, .17, 1.85, DARK, 8, cap=False)
                w.box(W + x, 8.55, .56, .5, .22, PALE)
    for g in (-1, 0, 1):
        railing(m, (g * 6.7 - 2.65, FRONT + .25), (g * 6.7 + 2.65, FRONT + .25), FLOOR + .45, .85)
    # String course, corbelled cornice and a blank panel under the tower.
    w.box(W, FLOOR - .1, 2 * W + .2, .34, .5, STONE)
    w.panel(W, 11.0, 5.0, .72, STONE, .07)
    corbels(m, w, .3, 2 * W - .3)
    if m.detail:
        for i in range(6):
            for s in (.24, 2 * W - .24):
                w.panel(s, 9.05 + i * .5, .48, .27, PALE, .04)


def corbels(m, w, a, b):
    w.box((a + b) / 2, DECK - .5, b - a + .3, .4, .5, STONE)
    if m.detail:
        n = round((b - a) / .62)
        for i in range(n + 1):
            w.box(a + (b - a) * i / n, DECK - .85, .22, .34, .35, PALE)


def verandah(m):
    """Floors, inner wall and quiet lamplight behind the arches."""
    y0, y1, x = FRONT + .02, INNER, W - .05
    for z in (.12, FLOOR + .06):
        m.quad((-x, y0, z), (x, y0, z), (x, y1, z), (-x, y1, z), "8f7d67")
    for z in (FLOOR - .15, DECK - .55):
        m.quad((-x, y1, z), (x, y1, z), (x, y0, z), (-x, y0, z), INSIDE)
    w = m.wall((-x, y1), (x, y1))
    for z, h in ((.12, FLOOR - .27), (FLOOR + .06, DECK - FLOOR - .61)):
        w.panel(x, z, 2 * x, h, INSIDE, 0)
    # Keep the same few rooms lit in both versions.
    for i, c in enumerate((-8.35, -5.25, 0, 5.25, 8.35)):
        pointed(m, w, x + c, .2, .85, 2.8, 1.3, LAMP if i in (2, 3) else PANE, .06)
    for i in range(7):
        pointed(m, w, x + (i - 3) * 2.9, FLOOR + .1, .72, 8.7, 1.1, LAMP if i in (1, 4) else PANE, .06)
    m.light(0, -11.8, 4.2, 5, "ffbf84")
    m.light(-6.7, -8.7, 9.6, 5, "ffbf84")
    m.light(4.6, -8.7, 9.6, 5, "ffbf84")


def sides(m):
    """North and south returns: one arcade bay, then the gabled hall."""
    for sign in (-1, 1):
        w = m.wall((W, FRONT), (W, BACK)) if sign > 0 else m.wall((-W, BACK), (-W, FRONT))
        s = (lambda v: v) if sign > 0 else (lambda v: w.length - v)
        a, b = sorted((s(0), s(3.0)))
        arcade(m, w, a, b, 0, FLOOR, [s(1.5)], 1.05, 0, 2.95, 1.7, .3, RUBBLE)
        arcade(m, w, a, b, FLOOR, DECK - .5, [s(1.5)], .85, FLOOR + .45, 8.75, 1.35, .26, RUBBLE)
        w.panel(s(9.15), 0, 12.3, DECK - .5, RUBBLE, 0)
        corbels(m, w, *sorted((s(0), s(4.6))))
        w.box(w.length / 2, FLOOR - .1, w.length, .3, .45, STONE)
        railing(m, w.xy(s(1.5) - .85, -.25), w.xy(s(1.5) + .85, -.25), FLOOR + .45, .85)
        w.panel(s(10.1), DECK - .5, 10.4, 1.1, RUBBLE, 0)
        # Gable end, coping and finial of the reading room.
        g = [w.pt(s(10.1) - 5.2, 12.9), w.pt(s(10.1) + 5.2, 12.9), w.pt(s(10.1), 16.8)]
        m.tri(*g, RUBBLE)
        for p in g[:2]:
            m.beam((*p[:2], 12.9), (*g[2][:2], 17.0), .2, STONE, 4)
        vane(m, sign * W, 0, 17.0, 1.7)
        for i, c in enumerate((7.6, 12.5)):
            twin(m, w, s(c), 7.4, 1.15, 10.0, 1.6, lit=(0,) if (i, sign) in ((0, 1), (1, -1)) else ())
            pointed(m, w, s(c), .9, .95, 3.2, 1.4, PANE, .05)
            voussoirs(m, w, s(c), 3.2, .95, 1.4, .28)
        for c in (4.9, 10.1, 14.9):
            w.box(s(c), 0, .8, .9, 9.6 if c == 10.1 else 11.4, STONE if c == 4.9 else BASE)


def buttress(m):
    """Battered corner piers and slim terrace spires."""
    for sign in (-1, 1):
        x, y = sign * (W - .25), FRONT + .25
        big = [(x - .75, y - .75), (x + .75, y - .75), (x + .75, y + .75), (x - .75, y + .75)]
        mid = [(x + (a - x) * .7, y + (b - y) * .7) for a, b in big]
        m.prism(big, 0, 3.0, BASE)
        m.prism(mid, 3.0, 5.7, BASE, cap=False)
        m.prism(mid, 5.7, 6.7, STONE, roof=[(x + (a - x) * .5, y + (b - y) * .5) for a, b in big])
        m.box(x, y, DECK, .95, .95, .75, STONE)
        spire(m, x, y, DECK + .75, .4, 14.4, 16.9)


def terrace(m):
    m.quad((-W, FRONT, DECK), (W, FRONT, DECK), (W, HALL, DECK), (-W, HALL, DECK), "a8987f")
    for sign in (-1, 1):
        a, b = sorted((sign * (TW + .35), sign * (W - .7)))
        railing(m, (a, FRONT + .1), (b, FRONT + .1), DECK + .05, 1.05)
        railing(m, (sign * (W - .1), FRONT + .7), (sign * (W - .1), HALL - .2), DECK + .05, 1.05)


def tower(m):
    ring = [(-TW, FRONT), (TW, FRONT), (TW, HALL), (-TW, HALL)]
    walls = m.walls(ring)
    for i, w in enumerate(walls):
        c = w.length / 2
        w.panel(c, DECK, w.length, EAVE - DECK, RUBBLE, .02)
        w.box(c, EAVE - .32, w.length + .1, .3, .4, STONE)
        if i == 0:
            twin(m, w, c - 1.35, 12.9, lit=(1,))
            twin(m, w, c + 1.35, 12.9)
            w.box(c, 12.6, 5.6, .35, .28, STONE)
        elif i != 2:
            twin(m, w, c, 12.8, 1.35, 14.7, 1.75, lit=(0,) if i == 1 else ())
    for x, y in ring:
        sx, sy = (1 if x > 0 else -1), (1 if y > -7 else -1)
        x, y = x + sx * .02, y + sy * .02
        m.box(x, y, DECK, .95, .95, 2.8, STONE)
        m.box(x, y, DECK + 2.8, .74, .74, EAVE - DECK - 2.8, STONE)
        m.box(x, y, EAVE - .05, .96, .96, .28, PALE)
        spire(m, x, y, EAVE + .23, .36, 18.8, 21.2)
    # Steep tiled roof between two pale stone gables.
    y0, y1 = FRONT, HALL
    m.quad((TW, y0, EAVE), (TW, y1, EAVE), (0, y1, APEX - .15), (0, y0, APEX - .15), TILE)
    m.quad((-TW, y1, EAVE), (-TW, y0, EAVE), (0, y0, APEX - .15), (0, y1, APEX - .15), TILE)
    for y, a in ((y0 - .06, -1), (y1 + .06, 1)):
        w = m.wall((-TW, y), (TW, y)) if a < 0 else m.wall((TW, y), (-TW, y))
        m.tri(w.pt(0, EAVE), w.pt(2 * TW, EAVE), w.pt(TW, APEX), lit_stone("d8ccb3") if a < 0 else STONE)
        for x in (-TW, TW):
            m.beam((x, y, EAVE), (0, y, APEX), .13, PALE, 4)
            if m.detail:
                for i in range(1, 11):            # crockets on the gable edge
                    f = i / 11
                    m.box(x * (1 - f) * 1.03 + (.12 if x > 0 else -.12), y,
                          EAVE + (APEX - EAVE) * f + .06, .17, .2, .17, PALE, bottom=False)
        vane(m, 0, y, APEX - .05, 1.7)
    cresting(m, (0, y0 + .3), (0, y1 - .3), APEX - .18)
    w = m.wall((-TW, FRONT - .06), (TW, FRONT - .06))
    # Clock below a banded round hood on two colonnettes.
    n = 14 if m.detail else 6
    for i in range(n):
        p = [(TW + r * cos(pi * j / n), 19.05 + r * sin(pi * j / n))
             for r, j in ((1.05, i), (1.32, i), (1.32, i + 1), (1.05, i + 1))]
        m.quad(*[w.pt(u, z, .06) for u, z in p],
               (DARK if i % 2 else PALE) if m.detail else "a9a596")
    for s in (-1.18, 1.18):
        w.panel(TW + s, EAVE + .1, .2, 1.55, DARK, .06)
    if m.detail:
        w.clock(TW, 18.85, .72, .1, "eee7d6", hour=10, minute=9)
        disc(m, w, TW, 20.85, .24, "a79c86", .05, 8)
        for s in (-2.1, 2.1):
            disc(m, w, TW + s, 17.95, .24, "a79c86", .05, 8)
    else:
        disc(m, w, TW, 18.85, .76, "354052", .08, 10)
        disc(m, w, TW, 18.85, .66, "eee7d6", .12, 10)


def porch(m):
    y = PORCH_Y
    w = m.wall((-PORCH, y), (PORCH, y))
    arcade(m, w, 0, 2 * PORCH, 0, FLOOR, [PORCH], 1.3, 0, 3.0, 2.0, .5, STONE, .7)
    for a, b in (((PORCH, y), (PORCH, FRONT)), ((-PORCH, FRONT), (-PORCH, y))):
        v = m.wall(a, b)
        arcade(m, v, 0, v.length, 0, FLOOR, [v.length / 2], .85, 0, 3.0, 1.6, .26, STONE)
    m.quad((-PORCH, y, .12), (PORCH, y, .12), (PORCH, FRONT, .12), (-PORCH, FRONT, .12), "8f7d67")
    m.quad((-PORCH, FRONT, FLOOR - .4), (PORCH, FRONT, FLOOR - .4), (PORCH, y, FLOOR - .4),
           (-PORCH, y, FLOOR - .4), INSIDE)
    m.box(0, (y + FRONT) / 2, FLOOR - .05, 2 * PORCH + .3, FRONT - y + .1, .55, STONE)
    # A steep gable rises in front of the balcony. Its roundel stays blank.
    peak, foot, g = 8.5, 3.15, y - .32
    f = m.wall((-PORCH - .1, g), (PORCH + .1, g))
    c = PORCH + .1
    n = 6 if m.detail else 2
    arc = outline(1.3, 2.0, n)
    def edge(px, pz):
        """Point on the gable slope reached from this part of the arch."""
        k = abs(px) / 1.3
        return (c * k * (1 if px >= 0 else -1), peak - (peak - foot) * k)
    for p, q in zip(arc, arc[1:]):
        m.quad(f.pt(c + p[0], 3.0 + p[1]), f.pt(c + edge(*p)[0], edge(*p)[1]),
               f.pt(c + edge(*q)[0], edge(*q)[1]), f.pt(c + q[0], 3.0 + q[1]), STONE)
    voussoirs(m, f, c, 3.0, 1.3, 2.0, .42, .05)
    for sx in (-1, 1):
        # Close the return between the gable and porch.
        q = [(sx * c, g, foot), (sx * c, y, foot), (0, y, peak), (0, g, peak)]
        m.quad(*(q if sx > 0 else q[::-1]), STONE)
        m.beam((sx * c, g, foot), (0, g, peak), .13, PALE, 4)
        q = [(0, y + .02, peak), (sx * c, y + .02, foot), (0, y + .02, foot)]
        m.tri(*(q if sx > 0 else q[::-1]), STONE)
        m.box(sx * 2.05, g + .05, 0, 1.3, .7, 3.0, STONE)
        if m.detail:
            for k in (-.42, 0, .42):
                m.column(sx * 2.05 + k, g - .34, .45, .13, 2.2, DARK if k == 0 else PALE, 8, cap=False)
            m.box(sx * 2.05, g + .0, 2.65, 1.42, .84, .35, PALE)
            m.box(sx * 2.05, g + .0, 0, 1.42, .84, .45, BASE)
    if m.detail:
        disc(m, f, c, 6.55, .46, PALE, .08, 14)
        disc(m, f, c, 6.55, .34, "9d9483", .11, 14)
    vane(m, 0, g + .1, peak - .1, 1.8)
    for a, b in (((PORCH, y + .1), (PORCH, FRONT)), ((-PORCH, FRONT), (-PORCH, y + .1)),
                 ((-PORCH, y + .1), (-1.0, y + .1)), ((1.0, y + .1), (PORCH, y + .1))):
        railing(m, a, b, FLOOR + .5, .8)


def hall(m):
    """Restored pitched roof, garden wall and simple rear wing."""
    e, r = 12.9, 16.8
    m.quad((-W, HALL, e), (W, HALL, e), (W, 0, r), (-W, 0, r), TILE)
    m.quad((W, BACK, e), (-W, BACK, e), (-W, 0, r), (W, 0, r), TILE)
    m.quad((-W, HALL, DECK), (W, HALL, DECK), (W, HALL, e), (-W, HALL, e), RUBBLE)
    cresting(m, (-W + .4, 0), (W - .4, 0), r)
    w = m.wall((W, BACK), (-W, BACK))
    w.panel(W, 0, 2 * W, e, RUBBLE, 0)
    w.box(W, e - .4, 2 * W, .36, .4, STONE)
    w.box(W, FLOOR - .1, 2 * W, .24, .4, STONE)
    for i, x in enumerate((-8.7, -5.9, 5.6, 8.5)):
        s = W - x
        pointed(m, w, s, 7.4, .85, 9.8, 1.4, LAMP if i == 1 else PANE, .05)
        voussoirs(m, w, s, 9.8, .85, 1.4, .26)
        pointed(m, w, s, .3, .95, 3.2, 1.4, PANE, .05)
        voussoirs(m, w, s, 3.2, .95, 1.4, .28)
    # The dataset supports this wing's plan. Its roof and openings are estimates.
    a, b, y = WING_W, WING_E, WING_B
    mid, ze, zr = (a + b) / 2, 9.8, 12.6
    ring = [(b, BACK), (b, y), (a, y), (a, BACK)]
    for i, (p, q) in enumerate(zip(ring, ring[1:])):
        v = m.wall(p, q)
        v.panel(v.length / 2, 0, v.length, ze, RUBBLE, 0)
        v.box(v.length / 2, ze - .3, v.length, .3, .3, STONE)
        count = 2 if i == 1 else 3
        for k in range(count):
            s = v.length * (k + .5) / count
            for z, h in ((.9, 2.2), (6.2, 1.7)):
                on = (i, k, z) in ((0, 1, 6.2), (1, 0, 6.2), (2, 2, .9))
                pointed(m, v, s, z, .62, z + h, .9, LAMP if on else PANE, .05)
                voussoirs(m, v, s, z + h, .62, .9, .22)
    m.quad((b, BACK, ze), (b, y, ze), (mid, y, zr), (mid, BACK, zr), TILE)
    m.quad((a, y, ze), (a, BACK, ze), (mid, BACK, zr), (mid, y, zr), TILE)
    m.tri((b, y, ze), (a, y, ze), (mid, y, zr), RUBBLE)
    for x in (a, b):
        m.beam((x, y, ze), (mid, y, zr), .14, STONE, 4)


def build(m):
    front(m)
    verandah(m)
    sides(m)
    buttress(m)
    terrace(m)
    tower(m)
    porch(m)
    hall(m)
