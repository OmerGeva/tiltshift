"""Los Angeles City Hall, 1928. Spring Street is on the negative Y side.

The origin is under the tower. Zero is 93.0 m on the survey, about the Spring
Street sidewalk at the entrance. Main Street, behind, is really 5 m lower.
"""
from math import cos, pi, sin

from art import (ashlar, brass, clay, glass, lit_stone, metal, rectangle, warm)

PLACE = dict(
    name="Los Angeles City Hall", at=[-118.2427592, 34.0536874], angle=-127.68,
    group="attraction", view=[0, -6, 52, 17.35, 60, 98], detail=110,
    replace=[[[-64.9, -38.6], [-22.7, -38.6], [-22.7, -41.5], [22.7, -41.5], [22.7, -38.6],
              [64.9, -38.6], [64.9, 38.7], [-64.9, 38.7]]],
    lot=dict(ground=[[-72.4, -45], [-24.5, -45], [-24.5, -58.6], [24.5, -58.6], [24.5, -45], [72.4, -45],
                     [72.4, 39.7], [-72.4, 39.7]], surface="plaza"))

GRANITE = ashlar("cfc9bc")
TRIM = ashlar("ded8ca")
JOINT = "aaa598"
STEP = ashlar("c6c0b3")
TERRA = ashlar("ebe5d7")
EDGE = ashlar("f5f0e4")
SHADE = ashlar("cfc8b8")
CROWN = lit_stone("ebe5d7")
CROWN_EDGE = lit_stone("f5f0e4")
DECK = "cbc7bd"
WELL = "a9a59b"
TILE = clay("96584a")
PAVING = "b98f78"
UNIT = metal("b4b6b4")
BRONZE = metal("5b4a39")
PANE = glass("48545c")
LAMP = warm("48545c")
VOID = "34383b"

ROOF, PARAPET = 16.9, 18.0
STRING, BELT = 5.2, 13.7
FLOOR = 4.5                       # forecourt
TERRACE = 1.0
COURTS = [rectangle(-36.2, -15.6, 25.8, 10.2), rectangle(35.55, -15.6, 25.7, 10.2),
          rectangle(-29.7, 16, 38, 11), rectangle(30.1, 16, 37.6, 11)]
FORE = rectangle(0, -26, 21.6, 17)
OUTLINE = [(-64.8, -38.5), (-51, -38.5), (-51, -38.2), (-22.7, -38.2), (-22.7, -41.5), (22.7, -41.5),
           (22.7, -38.2), (51, -38.2), (51, -38.5), (64.8, -38.5), (64.8, -15.5), (65.3, -15.5),
           (65.3, 15.5), (64.8, 15.5), (64.8, 38.6), (51, 38.6), (51, 38.3), (14, 38.3), (14, 38.6),
           (-14, 38.6), (-14, 38.3), (-51, 38.3), (-51, 38.6), (-64.8, 38.6), (-64.8, 15.5),
           (-65.3, 15.5), (-65.3, -15.5), (-64.8, -15.5)]


def occupied(*key):
    """A fixed, sparse choice of rooms, the same at both levels of detail."""
    n = 17
    for k in key:
        n = (n * 131 + int(round(k * 10)) + 977) % 100003
    return (n * 7919 >> 4) % 100 < 13


def grow(ring, d):
    """Offset a rectilinear, counterclockwise ring."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i - 1], ring[(i + 1) % len(ring)]
        u, v = (x - a, y - b), (c - x, e - y)
        f = lambda t: (t > 1e-6) - (t < -1e-6)
        out.append((x + d * (f(u[1]) + f(v[1])), y - d * (f(u[0]) + f(v[0]))))
    return out


def band(m, ring, z, h, out, tint):
    """A projecting course: face, top and underside."""
    outer = grow(ring, out)
    m.sides(outer, z, outer, z + h, tint)
    m.sides(outer, z + h, ring, z + h, tint)
    if m.detail:
        m.sides(ring, z, outer, z, tint)


def parapet(m, ring, z, top, tint, cap, t=.5):
    inner = grow(ring, -t)
    m.sides(ring, top, inner, top, cap)
    m.sides(inner[::-1], z, inner[::-1], top, tint)


def window(m, w, s, z, wd, h, key, out=.05, bars=True):
    w.panel(s, z, wd, h, LAMP if occupied(*key) else PANE, out)
    if m.detail and bars:
        w.panel(s, z, .1, h, SHADE, out + .03)


def pair(m, w, s, z, gap, wd, h, key, out=.05, bars=False):
    """Twin windows of one room. From afar they become one pane of equal area."""
    if m.detail:
        for t in (-gap, gap):
            window(m, w, s + t, z, wd, h, key, out, bars)
    else:
        window(m, w, s, z, 2 * wd, h, key, out)


def arched(m, w, s, z, wd, h, key):
    n = 8 if m.detail else 4
    if m.detail:
        w.arch(s, z - .1, wd + .8, h + .5, TRIM, .06, n)
    w.arch(s, z, wd, h, LAMP if occupied(*key) else PANE, .1, n)
    if m.detail:
        for u in (-wd / 6, wd / 6):
            w.panel(s + u, z, .09, h - .35, BRONZE, .14)
        w.panel(s, z + h - wd / 2 - .1, wd, .24, BRONZE, .15)


# --- the granite base -------------------------------------------------------

def base(m):
    n = len(OUTLINE)
    for i, (a, b) in enumerate(zip(OUTLINE, OUTLINE[1:] + OUTLINE[:1])):
        if a[1] == b[1] == -41.5:
            continue                       # the arcade is built separately
        m.quad((*a, 0), (*b, 0), (*b, PARAPET), (*a, PARAPET), GRANITE)
    parapet(m, OUTLINE, ROOF, PARAPET, GRANITE, TRIM)
    m.cap(OUTLINE, ROOF, DECK, [c[::-1] for c in COURTS + [FORE]])
    for i, c in enumerate(COURTS):
        z = 1.3 if i < 2 else 3.2
        m.sides(c[::-1], z, c[::-1], ROOF, GRANITE)
        m.cap(c, z, WELL)
        for j, w in enumerate(m.walls(c[::-1])):
            k = int(w.length / 4.6)
            for s in range(k):
                for f in range(3):
                    if m.detail:
                        window(m, w, (s + .5) * w.length / k, 5.4 + f * 3.8, 1.5, 2.1, (i, j, s, f, 3), bars=False)
    for z, h, out in ((STRING, .35, .16), (BELT, .4, .3), (PARAPET - .3, .3, .14)):
        for ring in (sections() if z < 17 else [OUTLINE]):
            strip(m, ring, z, h, out)
    long_sides(m)
    short_sides(m)


def sections():
    """The outline as an open path, broken at the arcade."""
    k = OUTLINE.index((22.7, -41.5))
    return [OUTLINE[k:] + OUTLINE[:k]]


def strip(m, ring, z, h, out):
    if ring is OUTLINE:
        band(m, ring, z, h, out, TRIM)
        return
    outer = grow(ring, out)
    for a, b, c, d in zip(ring, ring[1:], outer, outer[1:]):
        m.quad((*c, z), (*d, z), (*d, z + h), (*c, z + h), TRIM)
        m.quad((*c, z + h), (*d, z + h), (*b, z + h), (*a, z + h), TRIM)


def rusticate(m, w):
    if m.detail:
        for i in range(4):
            w.panel(w.length / 2, 1.35 + i * .9, w.length, .09, JOINT, .03)


def pavilion(m, w, s, key):
    """A corner block: one tall two-storey window between narrow ones."""
    w.panel(s, 6.3, 2.1, 5.9, SHADE if m.detail else PANE, .05)
    if m.detail:
        window(m, w, s, 6.3, 1.9, 2.6, (*key, 1), .09)
        window(m, w, s, 9.7, 1.9, 2.4, (*key, 2), .09)
    for t in (-4.2, 4.2):
        for z in (6.8, 9.9):
            window(m, w, s + t, z, .95, 1.8, (*key, t, z), bars=False)
    for z, h in ((14.5, 1.7), (2.2, 2.1)):
        pair(m, w, s, z, .85, 1.0, h, (*key, z))
        for t in (-4.2, 4.2):
            window(m, w, s + t, z, 1.0, h, (*key, t, z), bars=False)


def long_sides(m):
    for side in (-1, 1):
        for end in (-1, 1):
            y = side * 38.2 if side < 0 else 38.3
            near = 22.7 if side < 0 else 14
            xs = [(end * near, y), (end * 51, y)]
            if (xs[0][0] < xs[1][0]) != (side < 0):
                xs.reverse()
            w = m.wall(*xs)
            rusticate(m, w)
            count = 6 if side < 0 else 7
            for i in range(count):
                s = (i + .5) * w.length / count
                arched(m, w, s, 6.1, 2.75, 6.2, (side, end, i))
                if side < 0:
                    window(m, w, s, 14.5, 1.25, 1.7, (side, end, i, 2), bars=False)
                    pair(m, w, s, 2.2, 1, 1.0, 2.1, (side, end, i, 1))
                else:
                    pair(m, w, s, 14.5, .8, 1.0, 1.7, (side, end, i, 3))
                    window(m, w, s, 1.1, 1.7, 2.7, (side, end, i, 7))
            y = side * 38.5 if side < 0 else 38.6
            xs = sorted([end * 51, end * 64.8], reverse=side > 0)
            w = m.wall((xs[0], y), (xs[1], y))
            rusticate(m, w)
            pavilion(m, w, w.length / 2, (side, end))
    # Main Street entrance: three arches under the bridge.
    w = m.wall((14, 38.6), (-14, 38.6))
    rusticate(m, w)
    for i, t in enumerate((-9, 0, 9)):
        w.arch(14 + t, 0, 3.1, 4.7, VOID, .08, 8 if m.detail else 4)
        if t:
            arched(m, w, 14 + t, 6.1, 2.75, 6.2, (9, i))
        for u in (-.8, .8):
            window(m, w, 14 + t + u, 14.5, 1, 1.7, (9, i, u), bars=False)
    w.box(14, 5.3, 6.2, .8, 5.0, UNIT, .4)       # blank end of the footbridge
    m.light(0, 40, 3, 5, "ffd6a0")


def short_sides(m):
    for side in (-1, 1):
        x = side * 65.3
        w = m.wall((x, -15.5 * side), (x, 15.5 * side))
        for i, t in enumerate((-7.6, 0, 7.6)):
            arched(m, w, 15.5 + t, 6.1, 3.7, 6.7, (side, i, 4))
            window(m, w, 15.5 + t, 14.5, 1.7, 1.9, (side, i, 5))
        w.panel(15.5, TERRACE, 3.9, 4.6, TRIM, .12)
        w.panel(15.5, TERRACE, 2.5, 3.5, BRONZE, .18)
        w.box(15.5, 5.5, 5, .7, .45, TRIM, .25)
        for t in (-3.1, 3.1):
            w.box(15.5 + t, 3.0, .3, .3, 1.0, warm("d9c08a"), .2)
        m.light(x + side * 1.5, 0, 3.4, 6, "ffd6a0")
        for end in (-1, 1):
            ys = sorted([end * 15.5, end * 38.5], reverse=side < 0)
            w = m.wall((side * 64.8, ys[0]), (side * 64.8, ys[1]))
            rusticate(m, w)
            for i in range(4):
                s = (i + .5) * 4.9 + .5
                s = s if (ys[0] == end * 15.5) else w.length - s
                w.panel(s, 6.3, 2.2, 5.9, SHADE if m.detail else PANE, .05)
                if m.detail:
                    window(m, w, s, 6.3, 2.0, 2.6, (side, end, i, 1), .09)
                    window(m, w, s, 9.7, 2.0, 2.4, (side, end, i, 2), .09)
                pair(m, w, s, 14.5, .85, 1.0, 1.7, (side, end, i, 5))
                pair(m, w, s, 2.2, .85, 1.0, 2.1, (side, end, i, 6))


def arcade(m):
    """Five open arches on Spring Street, with the open forecourt behind."""
    front, back, half, spring, r = -41.5, -34.5, 14.5, 10.5, 2.4
    n = 10 if m.detail else 5
    m.quad((-14.5, front, FLOOR), (14.5, front, FLOOR), (14.5, back, FLOOR), (-14.5, back, FLOOR), STEP)
    m.cap(FORE, FLOOR, STEP)
    m.quad((-22.7, front, 0), (22.7, front, 0), (22.7, front, FLOOR), (-22.7, front, FLOOR), GRANITE)
    for side in (-1, 1):
        a, b = sorted((side * half, side * 22.7))
        m.quad((a, front, FLOOR), (b, front, FLOOR), (b, front, PARAPET + .5), (a, front, PARAPET + .5), GRANITE)
        m.box((a + b) / 2, front + 1.6, PARAPET - .02, b - a, 3.2, .52, GRANITE, bottom=False)
        w = m.wall((a, front), (b, front))
        window(m, w, (b - a) / 2, 14.3, .8, 1.9, (side, 77), bars=False)
        if m.detail:
            w.panel((b - a) / 2, 17.0, 5.6, .8, SHADE, .05)
        # inner cheek of the tower and the wall behind the gallery
        p = [(side * half, back, FLOOR), (side * half, front, FLOOR), (side * half, front, 13.2), (side * half, back, 13.2)]
        m.quad(*(p if side < 0 else p[::-1]), GRANITE)
        a, b = sorted((side * half, side * 10.8))
        m.quad((a, back, FLOOR), (b, back, FLOOR), (b, back, 13.2), (a, back, 13.2), GRANITE)
    m.quad((-half, front, 13.2), (-half, back, 13.2), (half, back, 13.2), (half, front, 13.2), warm("d8cbb2"))
    centres = [5.8 * i for i in range(-2, 3)]
    for x in centres:
        arc = [(x + r * cos(pi * i / n), spring + r * sin(pi * i / n)) for i in range(n + 1)]
        for (a, za), (b, zb) in zip(arc, arc[1:]):
            m.quad((b, front, zb), (a, front, za), (a, front, PARAPET), (b, front, PARAPET), GRANITE)
            m.quad((a, front, za), (b, front, zb), (b, front + 1.1, zb), (a, front + 1.1, za), SHADE)
    for i in range(6):
        x = 5.8 * (i - 2.5)
        m.quad((x - .5, front, spring), (x + .5, front, spring), (x + .5, front, PARAPET), (x - .5, front, PARAPET), GRANITE)
        m.box(x, front + .55, spring - .75, 1.25, 1.2, .75, TRIM)
        if 0 < i < 5:
            m.column(x, front + .55, FLOOR, .52, spring - .75 - FLOOR, TRIM, 10 if m.detail else 6, .45, cap=False)
        else:
            m.box(x, front + .55, FLOOR, .9, 1.1, spring - FLOOR, GRANITE)
    w = m.wall((-half, front), (half, front))
    w.box(half, 14.6, 2 * half, .3, .3, TRIM, .1)
    # Courtyard walls, seen through the arches and from above.
    for a, b in (((10.8, -34.5), (10.8, -17.5)), ((10.8, -17.5), (-10.8, -17.5)), ((-10.8, -17.5), (-10.8, -34.5))):
        a, b = b, a
        m.quad((*a, FLOOR), (*b, FLOOR), (*b, ROOF), (*a, ROOF), GRANITE)
        w = m.wall(a, b)
        if a[1] != b[1]:
            for i in range(3):
                w.arch((i + .5) * 17 / 3, FLOOR, 4.2, 7.9, VOID, .06, 8 if m.detail else 4)
                if m.detail:
                    x, y = w.xy(i * 17 / 3 or .4, .3)
                    m.column(x, y, FLOOR, .4, 5.8, TRIM, 8)
        else:
            w.panel(10.8, FLOOR, 4.6, 6.2, TRIM, .1)
            w.panel(10.8, FLOOR, 3.1, 4.7, BRONZE, .16)
            for t in (-6, 6):
                w.panel(10.8 + t, FLOOR + 1.2, 1.2, 2.6, LAMP, .06)
    m.quad((10.8, back, 13.2), (-10.8, back, 13.2), (-10.8, back, ROOF), (10.8, back, ROOF), GRANITE)
    for x in (-5.8, 0, 5.8):
        m.light(x, front + 3, 8.5, 9, "ffd09a")
    m.light(0, -20, 8, 7, "ffd09a")


# --- steps and terrace ------------------------------------------------------

def flight(m, half, y0, y1, z0, z1, count):
    n = count if m.detail else max(2, count // 4)
    for i in range(n):
        a, z = y0 + (y1 - y0) * i / n, z0 + (z1 - z0) * (i + 1) / n
        below = z0 + (z1 - z0) * i / n
        c = y0 + (y1 - y0) * (i + 1) / n
        m.quad((-half, a, below), (half, a, below), (half, a, z), (-half, a, z), SHADE)
        m.quad((-half, a, z), (half, a, z), (half, c, z), (-half, c, z), STEP)


def ground(m):
    for side in (-1, 1):
        # Three-sided terrace, open where steps rise to the end doors.
        a, b = sorted((side * 71.3, side * 64.8))
        m.quad((a, -44, TERRACE), (b, -44, TERRACE), (b, 36, TERRACE), (a, 36, TERRACE), PAVING)
        a2, b2 = sorted((side * 64.8, side * 23))
        m.quad((a2, -44, TERRACE), (b2, -44, TERRACE), (b2, -38.2, TERRACE), (a2, -38.2, TERRACE), PAVING)
        m.box(side * 47.2, -43.75, 0, 48.7, .5, 1.75, GRANITE, bottom=False)
        for lo, hi in ((-43.5, -5.5), (5.5, 36)):
            m.box(side * 71.3, (lo + hi) / 2, 0, .5, hi - lo, 1.75, GRANITE, bottom=False)
        m.box(side * 68.1, 36, 0, 6.8, .5, 1.75, GRANITE, bottom=False)
        for i in range(3):
            m.box(side * (71.3 + .16 * (3 - i)), 0, 0, .32 * (3 - i), 11, (i + 1) / 3, STEP, bottom=False)
        # Cheek walls of the Spring Street steps.
        m.box(side * 20.4, -53, 0, 4.8, 3.2, 1.95, GRANITE, bottom=False)
        m.box(side * 17.6, -44, 0, 9.4, 5, 3.6, GRANITE, bottom=False)
        if m.detail:
            for x in (4.4, 12.4):
                m.wire((side * x, -46.4, 2.95), (side * x, -41.8, 5.3), .05, BRONZE)
                m.wire((side * x, -57.4, 1.1), (side * x, -51.6, 2.95), .05, BRONZE)
    flight(m, 22.8, -58, -56, .05, 1, 6)
    m.quad((-22.8, -56, 1), (22.8, -56, 1), (22.8, -54, 1), (-22.8, -54, 1), STEP)
    flight(m, 18, -54, -51, 1, 2, 6)
    m.quad((-22.8, -51.4, 1.99), (22.8, -51.4, 1.99), (22.8, -46.5, 1.99), (-22.8, -46.5, 1.99), STEP)
    flight(m, 12.9, -46.5, -41.5, 2, FLOOR, 15)
    for side in (-1, 1):
        x = side * 22.8
        p = [(x, -58, 0), (x, -46.5, 0), (x, -46.5, 1.99), (x, -51.4, 1.99), (x, -56, 1), (x, -58, .05)]
        for i in range(1, 5):
            t = (p[0], p[i], p[i + 1])
            m.tri(*(t if side > 0 else t[::-1]), GRANITE)


# --- the eleven-storey cross wings ------------------------------------------

def wing_face(m, w, bays, key):
    for f in range(4):
        for i in range(bays):
            s = (i + .5) * w.length / bays
            pair(m, w, s, 19.4 + 3.95 * f, .95, 1.25, 2.1, (*key, f, i), bars=True)
    if m.detail:
        n = round(w.length / 1.9)
        for i in range(n):
            w.panel((i + .5) * w.length / n, 35.5, .95, 1.1, SHADE, .06)
    else:
        w.panel(w.length / 2, 35.7, w.length, .55, SHADE, .06)


def wings(m):
    for side in (-1, 1):
        a, b = sorted((side * 10, side * 49.9))
        wall = [(a, -10), (b, -10), (b, 10), (a, 10)]
        m.sides(wall, 1.3, wall, 38.9, TERRA)
        band(m, wall, 37.2, 2.3, .42, EDGE)
        parapet(m, wall, 38.9, 39.5, TERRA, EDGE, .45)
        m.cap(wall, 38.9, DECK)
        a2, b2 = sorted((side * 10, side * 48.2))
        attic = [(a2, -8.4), (b2, -8.4), (b2, 8.4), (a2, 8.4)]
        m.sides(attic, 38.9, attic, 43.0, TERRA)
        e, h, ridge = side * 48.6, 8.8, side * 41
        inner = side * 10
        for s in (-1, 1):
            p = [(inner, s * h, 43), (e, s * h, 43), (ridge, 0, 45.8), (inner, 0, 45.8)]
            m.quad(*(p if side * s < 0 else p[::-1]), TILE)
        t = [(e, -h, 43), (e, h, 43), (ridge, 0, 45.8)]
        m.tri(*(t if side > 0 else t[::-1]), TILE)
        for j, w in enumerate(m.walls(wall)):
            if abs(w.xy(w.length / 2)[0]) < 11:
                continue
            wing_face(m, w, 7 if w.length > 30 else 3, (side, j))
        for j, w in enumerate(m.walls(attic)):
            if abs(w.xy(w.length / 2)[0]) < 11:
                continue
            k = 7 if w.length > 30 else 1
            for i in range(k):
                window(m, w, (i + .5) * w.length / k, 40.4, 1.5, 1.1, (side, j, i, 8), bars=False)
    # Chimney at the Temple Street end.
    m.box(-46.9, 7.2, 38.9, 3.8, 4.4, 9.2, TERRA, bottom=False)
    m.prism(rectangle(-46.9, 7.2, 3.8, 4.4), 48.1, 49.6, TERRA, roof=rectangle(-46.9, 7.2, 2.7, 3.2))
    # Short arm toward Main Street.
    wall = [(-10, 10), (10, 10), (10, 27.6), (-10, 27.6)]
    m.sides(wall, 1.3, wall, 38.9, TERRA)
    band(m, wall, 37.2, 2.3, .42, EDGE)
    parapet(m, wall, 38.9, 39.5, TERRA, EDGE, .45)
    m.cap(wall, 38.9, DECK)
    low, high = [(-8.6, 12), (8.6, 12), (8.6, 26.3), (-8.6, 26.3)], [(-5.9, 12), (5.9, 12), (5.9, 21.2), (-5.9, 21.2)]
    m.sides(low, 38.9, low, 43, TERRA)
    m.sides(low, 43, high, 44.6, TILE)
    m.prism(high, 44.6, 47.7, TERRA, cap=DECK)
    walls = m.walls(wall)
    wing_face(m, walls[2], 3, (5, 2))
    for j in (1, 3):
        w = walls[j]
        for f in range(4):
            for i in range(2):
                s = w.length - 9 + i * 5.2 if j == 1 else 9 - i * 5.2
                pair(m, w, s, 19.4 + 3.95 * f, .95, 1.25, 2.1, (5, j, f, i), bars=True)


# --- the tower --------------------------------------------------------------

def shaft(m):
    f, h, top = 15.55, 10.5, 91.5
    cross = [(-h, -f), (h, -f), (h, -h), (f, -h), (f, h), (h, h), (h, f), (-h, f), (-h, h), (-f, h), (-f, -h), (-h, -h)]
    m.prism(cross, 1.3, top, TERRA, cap=DECK)
    for sx in (-1, 1):
        for sy in (-1, 1):
            tri = [(sx * h, sy * h), (sx * 14.8, sy * h), (sx * h, sy * 14.8)]
            tri = tri if sx * sy > 0 else tri[::-1]
            roof = [(sx * h, sy * h), (sx * 13, sy * h), (sx * h, sy * 13)]
            roof = roof if sx * sy > 0 else roof[::-1]
            m.prism(tri, 1.3, 44.2, TERRA, cap=False)
            m.prism(tri, 44.2, 46.3, SHADE, roof=roof)
    faces = [m.wall((-h, -f), (h, -f)), m.wall((f, -h), (f, h)), m.wall((h, f), (-h, f)), m.wall((-f, h), (-f, -h))]
    for j, w in enumerate(faces):
        for s in (1.72, 2 * h - 1.72):
            lower = [w.xy(s - 1.72, 0), w.xy(s - 1.72, .85), w.xy(s + 1.72, .85), w.xy(s + 1.72, 0)]
            upper = [w.xy(s - 1.72, 0), w.xy(s - 1.72, .38), w.xy(s + 1.72, .38), w.xy(s + 1.72, 0)]
            m.prism(lower[::-1] if area(lower) < 0 else lower, 17, 92.3, TERRA,
                    roof=upper[::-1] if area(lower) < 0 else upper, cap=EDGE)
        first = 0 if j == 0 else (8 if j == 2 else 7)
        for k in range(first, 19):
            z = 90.0 - 3.69 * (18 - k) - 2.15
            for i in range(5):
                window(m, w, h + 2.66 * (i - 2), z, 1.3, 2.15, (j, k, i))
        w.panel(h, 87.0, 13.6, .3, EDGE, .1)
        # Frieze and parapet between the piers.
        w.box(h, 91.4, 13.9, .7, 3.0, TERRA, -.3, EDGE)
        if m.detail:
            for i in range(9):
                w.panel(h + 1.5 * (i - 4), 91.9, 1.0, 1.6, SHADE, .09)
        else:
            w.panel(h, 92.1, 13.2, .9, SHADE, .09)


def area(p):
    return sum(a * d - b * c for (a, b), (c, d) in zip(p, p[1:] + p[:1]))


def crown(m):
    core = rectangle(0, 0, 21.4, 21.4)
    m.prism(core, 91.5, 104, CROWN, cap=DECK)
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.prism(rectangle(sx * 9.45, sy * 9.45, 4.7, 4.7), 91.5, 103.6, CROWN, cap=CROWN_EDGE,
                    roof=rectangle(sx * 9.25, sy * 9.25, 4.4, 4.4))
            m.box(sx * 8.15, sy * 8.15, 103.6, 4.4, 4.4, 8.6, CROWN, bottom=False)
    # The lofty reception room behind the 27th-floor colonnade.
    room = rectangle(0, 0, 14.4, 14.4)
    m.prism(room, 104, 112.2, "8d8778", cap=False)
    for j, w in enumerate(m.walls(room)):
        for i in range(5):
            w.panel(7.2 + 2.3 * (i - 2), 104.4, 1.2, 6.4, warm("4a4f50"), .06)
    for j, w in enumerate(m.walls(core)):
        for i in range(5):
            window(m, w, 10.7 + 2.66 * (i - 2), 96.6, 1.2, 1.3, (j, i, 31), bars=False)
        w.panel(10.7, 102.6, 12.6, .35, CROWN_EDGE, .12)
        for i in range(4):
            x, y = w.xy(10.7 + 2.3 * (i - 1.5), -.95)
            m.column(x, y, 104, .5, 7.5, CROWN_EDGE, 10 if m.detail else 5, .43, cap=False)
            if m.detail:
                m.box(x, y, 111.5, 1.15, 1.15, .7, CROWN_EDGE, w.angle, top=False)
                m.box(x, y, 104, 1.2, 1.2, .35, CROWN_EDGE, w.angle, bottom=False)
    top = rectangle(0, 0, 20.7, 20.7)
    m.prism(top, 112.1, 114.5, CROWN, cap=DECK, bottom=True)
    band(m, top, 112.7, .5, .55, CROWN_EDGE)
    rail = rectangle(0, 0, 20.3, 20.3)
    m.sides(rail, 114.5, rail, 115.7, CROWN)
    parapet(m, rail, 114.5, 115.7, CROWN, CROWN_EDGE, .5)
    attic = rectangle(0, 0, 17, 17)
    m.prism(attic, 114.5, 120.75, CROWN, cap=CROWN_EDGE)
    for j, w in enumerate(m.walls(attic)):
        for i in range(5):
            w.panel(8.5 + 1.15 * (i - 2), 117.2, .62, 1.7, VOID, .05)
    low = 120.75
    for half, z in ((7.3, 122.1), (6.4, 123.5), (5.65, 125), (5, 126.5), (4.4, 127.9), (3.7, 129.25),
                    (3.05, 130.75), (2.35, 132.1), (1.6, 133.4)):
        m.box(0, 0, low, 2 * half, 2 * half, z - low, CROWN, bottom=False, top=CROWN_EDGE)
        low = z
    # Lindbergh Beacon.
    n = 12 if m.detail else 6
    m.column(0, 0, 133.4, .75, .55, metal("8b8f90"), n)
    m.column(0, 0, 133.95, .55, .85, warm("dfe7ea"), n, cap=False)
    m.dome(0, 0, 134.8, .62, .7, metal("8b8f90"), n, 3)


def equipment(m):
    """Screens and plant on the flat base roof."""
    for x, y, w, d, h in ((-46, 27.6, 23, 5, 1.5), (-24, 27.6, 14, 5, 1.4), (22, 27.6, 12, 5, 1.3),
                          (39, 27.6, 16, 5, 1.6), (-42.5, -27.6, 13, 6, 1.3), (35.5, -26.8, 19, 5, 1.2)):
        m.box(x, y, ROOF, w, d, h, UNIT, bottom=False, top="d3d1ca")
    m.box(-52.6, 0, ROOF, 6.2, 12.8, 3.4, GRANITE, bottom=False, top=DECK)
    for y, d in ((14, 16.4), (-15.4, 16.8)):
        ring = rectangle(57, y, 12.2, d)
        m.sides(ring, ROOF, ring, 19.3, TERRA)
        parapet(m, ring, ROOF, 19.3, TERRA, EDGE, .4)
        m.box(57, y, ROOF, 7, 8, 3.2, UNIT, bottom=False)


def build(m):
    ground(m)
    base(m)
    arcade(m)
    wings(m)
    shaft(m)
    crown(m)
    equipment(m)
