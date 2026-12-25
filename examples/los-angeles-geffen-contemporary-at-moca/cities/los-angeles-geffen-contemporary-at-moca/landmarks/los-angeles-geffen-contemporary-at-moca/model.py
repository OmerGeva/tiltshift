"""The Geffen Contemporary at MOCA, Little Tokyo.

A 1947 hardware warehouse by A. C. Martin, kept rough by Frank Gehry in 1983.
Two halls share a wall that steps the roof. A red steel canopy shades the
closed street on the west. Outline, roofs and heights follow the 2023 federal
lidar. Zero is the paving at the west entrance. North is +Y.
"""
from math import cos, hypot, radians, sin

from art import brick, glass, metal, warm

# Corners of the two halls, counterclockwise from the southwest.
SW, SE, TE = (-33.27, -30.83), (31.15, -47.66), (32.13, -15.46)
NE, NW, TW = (33.68, 36.09), (-31.09, 45.83), (-32.56, -5.83)
CANOPY = [(-52.9, -18.2), (-34.8, -22.4), (-33.7, 30.1), (-51.8, 32.5)]

PLACE = dict(
    name="The Geffen Contemporary at MOCA",
    at=[-118.23855426, 34.05042481],
    angle=0,
    group="attraction",
    view=[-6, -3, 3, 18.3, 58, 38],
    detail=110,
    replace=[[SW, SE, TE, NE, NW, TW], CANOPY],
    lot=dict(ground=[(-54.2, -19.6), (-34.4, -32.2), (32.1, -49.0), (34.9, 37.2),
                     (-31.6, 47.2), (-53.0, 48.6)], surface="plaza"),
)

CONCRETE = "c0b9ab"
BAND = "c6beaf"
PIER = "b1a99a"
JOINT = "9c9588"
WHITE = "e9e7e0"
MURAL = "f0eee8"
SEAM = "cfccc4"
BLUE = "2f5596"
ROOF = "e2e1dc"
SLOPE = "d9d8d2"
COPING = "a8a59c"
CURB = "b9b9b4"
STEEL = metal("8c3230")
FABRIC = "7f888b"
UNDER = "585f62"
SHUTTER = "5d5750"
RIB = "494540"
GREY_DOOR = "a7a69b"
GREY_RIB = "8b8a80"
SASH = "4b4d4b"
PANE = glass("6d7a7e")
DARK = glass("2b3338")
LAMP = warm("6d7a7e")
LOBBY = warm("39434a")
UNIT = metal("b3b8b9")
GRILLE = "6e7577"

SILL, HEAD = 4.45, 6.5          # industrial sash above every opening
DEPTH = .5                      # openings sit back from the wall line
HIGH, STEP, LOW = 9.78, 11.98, 10.3


def mix(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def spot(a, b, c, d, u, v):
    """A point in a hall. u runs west to east and v south to north."""
    return mix(mix(a, b, u), mix(d, c, u), v)


def outline(w, points, tint, out=0, back=False):
    """A flat wall polygon, given as (distance, height), split into columns."""
    m, base = w.model, points[0][1]
    for (s, z), (t, y) in zip(points[1:], points[2:]):
        q = [w.pt(s, base, out), w.pt(t, base, out), w.pt(t, y, out), w.pt(s, z, out)]
        m.quad(*(q[::-1] if back else q), tint)


def parapet(m, w, top, inside, tint=COPING, thick=.32):
    """The coping and inner face of a wall that stands above its roof."""
    for (s, z), (t, y) in zip(top, top[1:]):
        m.quad(w.pt(s, z), w.pt(t, y), w.pt(t, y, -thick), w.pt(s, z, -thick), tint)
        lo, hi = min(inside, z - .2), min(inside, y - .2)
        m.quad(w.pt(t, hi, -thick), w.pt(s, lo, -thick),
               w.pt(s, z, -thick), w.pt(t, y, -thick), SLOPE)


def sash(m, w, a, b, z, top, lit=(), out=-DEPTH + .04, cols=None):
    """Steel windows. A few panes light at the same places in both levels."""
    w.panel((a + b) / 2, z, b - a, top - z, PANE, out)
    n = cols or max(2, round((b - a) / 1.45))
    step = (b - a) / n
    for i in lit:
        if i < n:
            w.panel(a + (i + .5) * step, z + .08, step - .1, (top - z) * .62, LAMP, out + .025)
    if m.detail:
        for i in range(n * 2 + 1):
            w.panel(a + i * step / 2, z, .12 if i % 2 == 0 else .05, top - z, SASH, out + .05)
        for k in (1, 2, 3):
            w.panel((a + b) / 2, z + (top - z) * k / 4 - .025, b - a, .05, SASH, out + .055)


def shutter(m, w, a, b, top, tint, rib):
    """A big sectional door."""
    w.panel((a + b) / 2, 0, b - a, top, tint, -DEPTH + .04)
    if m.detail:
        for k in range(1, 4):
            w.panel((a + b) / 2, top * k / 4 - .05, b - a, .1, rib, -DEPTH + .07)
        for k in range(1, 4):
            w.panel(a + (b - a) * k / 4, 0, .05, top, rib, -DEPTH + .065)


def entry(m, w, a, b, top, doors, first):
    """Gehry's plain glass front with a run of paired doors."""
    out = -DEPTH + .04
    width = b - a
    w.panel((a + b) / 2, 0, width, top, DARK, out)
    n = 6
    step = width / n
    for i in range(first, first + doors):
        w.panel(a + (i + .5) * step, .12, step - .14, 2.2, LOBBY, out + .025)
    if m.detail:
        for i in range(n + 1):
            w.panel(a + i * step, 0, .09, top, "b9bdbd", out + .06)
        for z in (2.36, 3.42, top - .09):
            w.panel((a + b) / 2, z, width, .09, "b9bdbd", out + .065)
        for i in range(first, first + doors):
            s = a + (i + .5) * step
            w.panel(s, 0, .1, 2.36, "b9bdbd", out + .07)
            w.box(s, 1.0, .34, .05, .06, UNIT, out + .1)
    m.light(*w.xy((a + b) / 2, 1.2), 2.6, 6.5, "ffd6a0")


def facade(m, w, top, holes):
    """Concrete with real openings: a full upper band, piers and deep reveals."""
    at = 0
    outline(w, [(0, HEAD)] + top, CONCRETE)
    for a, b in holes + [(w.length, None)]:
        w.panel((at + a) / 2, 0, a - at, HEAD, CONCRETE, 0)
        if b is None:
            break
        for s, flip in ((a, False), (b, True)):
            q = [w.pt(s, 0, 0), w.pt(s, 0, -DEPTH), w.pt(s, HEAD, -DEPTH), w.pt(s, HEAD, 0)]
            m.quad(*(q[::-1] if flip else q), PIER)
        m.quad(w.pt(a, HEAD, 0), w.pt(a, HEAD, -DEPTH), w.pt(b, HEAD, -DEPTH), w.pt(b, HEAD, 0), PIER)
        w.box((a + b) / 2, SILL - .16, b - a, .32, .2, PIER, -DEPTH + .16)
        at = b
    if m.detail:
        for a, b in holes:
            w.panel((a + b) / 2, HEAD + .04, b - a + .5, .16, BAND, .03)
        for a, _ in holes[1:]:
            w.panel(a - .4, HEAD, .05, top[len(top) // 2][1] - HEAD - .1, JOINT, .02)


def west(m):
    # The high hall. Bay lines follow the measured canopy ties.
    w = m.wall(NW, TW)
    bays = [(8.3, 15.9), (16.7, 24.9), (25.7, 34.2), (35.0, 42.7), (43.5, 51.1)]
    facade(m, w, [(0, HIGH), (w.length, HIGH)], bays)
    kinds = "gddgd"
    lit = [(1, 4), (), (3,), (0, 1), ()]
    for (a, b), kind, on in zip(bays, kinds, lit):
        sash(m, w, a, b, SILL + .04, HEAD, on)
        if kind == "g":
            entry(m, w, a, b, SILL - .16, 3, 2 if a < 10 else 1)
        else:
            shutter(m, w, a, b, SILL - .16, SHUTTER, RIB)
    # A brick infill bay with one yellowed window beside the north corner.
    w.panel(4.2, 0, 7.5, HEAD, brick("c3baa8"), .03)
    w.panel(4.6, 2.35, 3.5, 2.2, glass("a99b6e"), .07)
    if m.detail:
        for i in range(7):
            w.panel(2.85 + i * 3.5 / 6, 2.35, .06, 2.2, "d1c48f", .1)
        w.panel(4.6, 3.4, 3.5, .06, "d1c48f", .105)
        w.box(4.6, 2.15, 3.8, .2, .16, BAND, .1)

    # The low hall, with a solid bay next to the step.
    w = m.wall(TW, SW)
    bays = [(8.3, 16.0), (16.9, 24.1)]
    facade(m, w, [(0, LOW), (w.length, LOW)], bays)
    (a, b), (c, d) = bays
    sash(m, w, a, b, SILL + .04, HEAD, (2,))
    shutter(m, w, a, b, SILL - .16, SHUTTER, RIB)
    sash(m, w, c, d, SILL + .04, HEAD, (0, 3))
    entry(m, w, c, d, SILL - .16, 4, 2)
    for s, z, h in ((2.4, 1.1, 2.0), (5.4, 1.1, 2.0), (5.4, 4.5, 1.6)):
        w.panel(s, z, .95, h, DARK, .05)
        if m.detail:
            w.panel(s, z + h / 2, .95, .06, SASH, .08)
    if m.detail:
        for a in (NW, TW):
            for s in (8.1, 16.1):
                w = m.wall(a, TW if a == NW else SW)
                w.box(s + .15, 0, .22, .14, 1.9, STEEL, .07)


def east(m):
    w = m.wall(SE, TE)
    bays = [(1.0, 9.3), (10.1, 18.6)]
    facade(m, w, [(0, LOW), (w.length, LOW)], bays)
    for (a, b), on in zip(bays, ((3,), ())):
        sash(m, w, a, b, SILL + .04, HEAD, on)
        shutter(m, w, a, b, SILL - .16, GREY_DOOR, GREY_RIB)
    w.panel(22.3, 2.9, 2.1, 2.5, PANE, .05)
    w.panel(22.3, 0, 2.1, 2.2, SHUTTER, .05)
    if m.detail:
        for i in range(5):
            w.panel(21.25 + i * .525, 2.9, .05, 2.5, SASH, .08)
        w.panel(22.3, 4.1, 2.1, .05, SASH, .085)
        w.box(19.1, 0, .12, .12, LOW, PIER, .06)
    w = m.wall(TE, NE)
    bays = [(.7, 8.1), (8.9, 16.7), (17.5, 25.3), (26.1, 33.9), (34.7, 42.5), (43.3, 50.9)]
    facade(m, w, [(0, HIGH), (w.length, HIGH)], bays)
    for i, (a, b) in enumerate(bays):
        sash(m, w, a, b, SILL + .04, HEAD, ((), (1,), (), (4,), (), (2,))[i])
        shutter(m, w, a, b, SILL - .16, GREY_DOOR, GREY_RIB)


def north(m):
    """The parking-lot face. The mural field is left as one blank panel."""
    w = m.wall(NE, NW)
    n = w.length
    top = [(0, HIGH), (6.4, 11.52), (n - 6.4, 11.52), (n, HIGH)]
    outline(w, [(0, 0)] + top, CONCRETE)
    parapet(m, w, top, 11.3)
    w.panel(4.1, 0, 5.6, 5.0, GREY_DOOR, .05)
    # Painted wall below, blank panel above with its thin steel frame.
    w.panel((7.4 + n) / 2, 0, n - 7.8, 2.1, WHITE, .04)
    field = [(7.3, 2.1), (7.3, 11.28), (n - 6.4, 11.28), (n - .35, 9.72)]
    outline(w, field, MURAL, .12)
    if m.detail:
        for z in (1.25, 2.5, 3.75):
            w.panel(4.1, z, 5.6, .06, GREY_RIB, .08)
        w.box(4.1, 5.0, 6.0, .16, .22, PIER, .08)
        w.box((7.3 + n - .35) / 2, 2.02, n - 7.65, .16, .08, CURB, .08)
        w.box(7.26, 2.02, .09, .16, 9.3, CURB, .08)
        for i in range(1, 6):
            w.panel(7.3 + i * 9.2, 2.1, .05, 9.1, SEAM, .15)
    # Arms and shades of the wall lamps, unlit fixtures at the measured line.
    for i in range(24 if m.detail else 8):
        s = 9.2 + i * (2.18 if m.detail else 6.9)
        m.beam(w.pt(s, 11.5, -.1), w.pt(s, 11.86, 1.15), .05 if m.detail else .08, SASH, 3)
        w.box(s, 11.66, .7, .28, .16, SASH, 1.2)
    for s in (14, 27, 40, 53):
        m.light(*w.xy(s, 1.1), 10.4, 7.5, "ffe9cb")


def south(m):
    """White painted wall along the passage to the museum next door."""
    w = m.wall(SW, SE)
    n = w.length
    top = [(0, 10.38), (5.4, 11.22), (n - 5.6, 11.22), (n, 10.4)]
    outline(w, [(0, 0)] + top, WHITE)
    parapet(m, w, top, 8.1)
    w.panel(5.0, 4.45, 9.0, 4.3, BLUE, .05)         # the sign, left blank
    if m.detail:
        for i in range(1, 11):
            w.panel(i * n / 11, 0, .06, 11.1, SEAM, .02)
        for z in (3.0, 6.1):
            w.panel(n / 2, z, n - .4, .06, SEAM, .022)
        # Fire service riser beside the corner.
        a = [w.pt(1.1, 3.1, .2), w.pt(1.1, 1.65, .2), w.pt(2.7, 1.65, .2)]
        m.rail(a, .07, "dcdad3", 5)
        m.rail([w.pt(2.7, .1, .2), w.pt(2.7, 1.9, .2), w.pt(4.1, 1.9, .2)], .1, "dcdad3", 5)
        m.rail([w.pt(4.1, .1, .2), w.pt(4.1, 7.4, .2)], .11, "dcdad3", 6)


def high_roof(m):
    us, ends = (0, .1, .9, 1), (HIGH, None, None, HIGH)
    vs = (0, .335, .5, .665, 1)
    mid = (11.45, 10.84, 11.24, 10.84, 11.5)

    def p(i, j):
        x, y = spot(TW, TE, NE, NW, us[i], vs[j])
        return x, y, mid[j] if ends[i] is None else ends[i]
    for i in range(3):
        for j in range(4):
            m.quad(p(i, j), p(i + 1, j), p(i + 1, j + 1), p(i, j + 1), ROOF if i == 1 else SLOPE)
    # The shared wall rises above both roofs.
    w = m.wall(TW, TE)
    n = w.length
    top = [(0, HIGH + .3), (6.4, STEP), (n - 6.4, STEP), (n, HIGH + .3)]
    outline(w, [(0, 7.8)] + top, WHITE)
    parapet(m, w, top, 9.7)


def low_roof(m):
    us = (.004, .1, .9, .996)
    rows = ((.012, (8.6, 8.3, 8.25, 8.3)), (None, (9.85, 10.95, 10.95, 9.95)),
            (.86, (8.75, 8.4, 7.98, 8.0)), (1, (8.55, 8.4, 8.1, 8.15)))

    def p(i, j):
        v, z = rows[j]
        if v is None:
            v = .5 - .08 * us[i]
        return *spot(SW, SE, TE, TW, us[i], v), z[i]
    for i in range(3):
        for j in range(3):
            m.quad(p(i, j), p(i + 1, j), p(i + 1, j + 1), p(i, j + 1), ROOF if i == 1 else SLOPE)
    for a, b in ((SE, TE), (TW, SW)):
        w = m.wall(a, b)
        parapet(m, w, [(0, LOW), (w.length, LOW)], 7.8)


SKYLIGHTS = [(16, -1), (3.2, .8), (-9.6, 2.8), (-22.5, 4.6), (16.2, 8.5), (3.6, 10.4), (-9.1, 12.3),
             (-22.1, 14.2), (16.4, 17.3), (3.8, 19.2), (-9.1, 21.1), (-21.8, 23.1), (16.9, 26.9),
             (3.9, 28.8), (-8.8, 30.7), (-21.5, 32.6), (16.9, 34.1), (4.2, 36), (-8.9, 38.4), (-21.3, 39.8)]
SMALL = [(-17.4, -15.6), (-9, -18.0), (7.8, -22.5), (16.2, -24.7),
         (-18.0, -28.0), (-9.6, -30.3), (6.8, -34.4), (16.2, -36.9)]
UNITS = [(19.2, 4.2), (6.1, 6.2), (-19.5, 10.1), (-3.4, 15.4), (19.9, 20.7), (7.5, 22.4), (-7.1, 24.6),
         (-18.6, 26.5)]
VENTS = [(-4.3, .2, 1.8, 1.6, 1.1), (-4.6, 7, 1.7, 2.4, 2.0), (-3.3, 31.7, 1.7, 1.8, 1.2)]
LOW_UNITS = [(-13, -27.6), (0, -30.8), (12.4, -33.6)]


def rooftop(m):
    a, b = radians(-8.5), radians(-14.7)
    for i, (x, y) in enumerate(SKYLIGHTS):
        m.box(x, y, 10.7, 5.6, 1.75, .82, CURB, a, bottom=False)
        m.box(x, y, 11.52, 5.2, 1.4, .07, LAMP if i in (2, 9, 15) else DARK, a, bottom=False)
        if m.detail:
            for k in (-1.3, 0, 1.3):
                m.box(x + k * cos(a), y + k * sin(a), 11.53, .07, 1.44, .1, CURB, a, bottom=False)
    for i, (x, y) in enumerate(SMALL):
        z = 9.35 if i < 4 else 9.45
        m.box(x, y, z - .9, 3.6, 1.8, 1.25, CURB, b, bottom=False)
        m.box(x, y, z + .35, 3.2, 1.4, .06, LAMP if i == 5 else DARK, b, bottom=False)
    boxes = [(x, y, 2.6, 1.55, 10.8, 12.85, a) for x, y in UNITS]
    boxes += [(x, y, w, d, 10.8, 11 + h, a) for x, y, w, d, h in VENTS]
    boxes += [(x, y, 2.4, 3.0, 9.4, z, b) for (x, y), z in zip(LOW_UNITS, (12.1, 12.3, 12.5))]
    boxes += [(-18.6, -19.2, 2.7, 1.9, 9.6, 11.8, b), (.3, -25.4, 1.7, 1.4, 10.2, 12.1, b),
              (-10.4, 41.4, 3.6, 2.6, 11.1, 12.5, a)]
    for x, y, w, d, z, top, t in boxes:
        m.box(x, y, z, w, d, top - z, UNIT, t, bottom=False)
        if m.detail:
            m.box(x, y, top - 1.05, w + .04, d * .7, .7, GRILLE, t, top=False, bottom=False)
            m.column(x, y, top, min(w, d) * .3, .12, GRILLE, 10)


def canopy(m):
    """Red steel frames under a flat sheet of mesh and shade cloth."""
    top = 7.35
    a, b, c, d = CANOPY
    m.cap(CANOPY, top, FABRIC)
    m.quad(*[(*p, top - .06) for p in CANOPY[::-1]], UNDER)
    m.sides(CANOPY, top - .4, CANOPY, top + .03, STEEL)
    # Frames line up with the wall piers. Seven ties cross the gap to them.
    rows = [.012, .165, .32, .478, .64, .81, .988]
    lines = (.05, .47, .9)
    for v in rows:
        p, q = mix(a, d, v), mix(b, c, v)
        mid, turn = mix(p, q, .5), m.wall(p, q).angle
        m.box(*mid, top - .72, hypot(q[0] - p[0], q[1] - p[1]), .2, .34, STEEL, turn, top=False)
        run = m.wall(p, q)
        wall = run.xy(run.length + 2.25)
        m.beam((*q, top - .3), (*wall, top - .3), .11, STEEL, 4)
        for u in lines:
            x, y = mix(p, q, u)
            m.box(x, y, 0, .28, .28, top - .72, STEEL, turn, top=False, bottom=False)
            if m.detail:
                for dx, dy in ((1.7, 0), (-1.7, 0), (0, 1.7), (0, -1.7)):
                    if (dx < 0 and u < .1) or (dy < 0 and v < .1) or (dy > 0 and v > .9):
                        continue
                    m.beam((x, y, 4.75), (x + dx, y + dy, top - .55), .06, STEEL, 4)
    for u in lines:
        p, q = mix(a, b, u), mix(d, c, u)
        m.beam((*p, top - .5), (*q, top - .5), .12, STEEL, 4)
    if m.detail:
        for k in range(1, 26):
            p, q = mix(a, d, k / 26), mix(b, c, k / 26)
            m.beam((*p, top - .17), (*q, top - .17), .05, STEEL, 3)
        for u in (.2, .35, .5, .65, .8):
            p, q = mix(a, b, u), mix(d, c, u)
            m.beam((*p, top + .03), (*q, top + .03), .035, "6c7578", 3)
    # Blank fabric between the posts on the south edge.
    w = m.wall(a, b)
    for s, t in ((.07, .455), (.485, .885)):
        w.panel((s + t) / 2 * w.length, 4.75, (t - s) * w.length, 1.8, "4a4d4e", .1)
        q = [w.pt(s * w.length, 4.75, .06), w.pt(t * w.length, 4.75, .06),
             w.pt(t * w.length, 6.55, .06), w.pt(s * w.length, 6.55, .06)]
        m.quad(*q[::-1], "4a4d4e")
    for v in (.16, .4, .64, .88):
        x, y = mix(mix(a, d, v), mix(b, c, v), .5)
        m.light(x, y, 1.9, 5.2, "ffc98f")
    # Gridded concrete planters on the west side.
    for i, v in enumerate((.09, .24, .4, .56, .73, .9)):
        x, y = mix(mix(a, d, v), mix(b, c, v), .15)
        h = .85 + .25 * (i % 3)
        m.box(x, y, 0, 1.9, 2.6, h, "aaa593", .02, "6a5a49", bottom=False)
        m.ellipsoid(x, y, h + .45, .85, 1.15, .75, "6f8256" if i % 2 else "7f8d5f",
                    8 if m.detail else 5, 4 if m.detail else 3)
        if m.detail:
            for k in (1, 2, 3):
                m.box(x, y, h * k / 4, 1.93, 2.63, .03, "87826f", .02, top=False, bottom=False)


def build(m):
    west(m)
    east(m)
    north(m)
    south(m)
    high_roof(m)
    low_roof(m)
    rooftop(m)
    canopy(m)
