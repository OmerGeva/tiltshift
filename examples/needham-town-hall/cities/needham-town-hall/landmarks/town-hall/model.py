"""Needham Town Hall, 1902, with its glazed link and rear addition.

The origin is under the cupola, on the ridge of the 1902 block. The Common is
on the negative Y side. Heights and extents follow the 2021 federal lidar.
"""
from math import cos, pi, sin, tau

from art import (ashlar, brass, brick, glass, leaf, metal,
                 rectangle, shingle, warm, washed)

PLACE = dict(
    name="Needham Town Hall",
    at=[-71.23645869, 42.28108805],
    angle=0.25,
    group="attraction",
    view=[0, -1, 8.5, 19.6, 62, -24],
    detail=60,
    replace=[[-17.4, -8.25, 17.4, 17.9]],
    lot=dict(ground=[[-18.9, -10.7], [-6.2, -10.7], [-6.2, -11.4], [6.2, -11.4], [6.2, -10.7],
                     [18.9, -10.7], [18.9, 18.5], [-18.9, 18.5]], surface="plaza"),
)

BRICK = brick("9a5a49")
SHADE = brick("754438")
JOINT = "744238"
STONE = ashlar("dcd2be")
GRANITE = ashlar("c4bdb0")
TRIM = "f3efe5"
WHITE = washed("f3efe5")
SLATE = shingle("454b54")
DECK = "7c8084"
IRON = metal("25282b")
GOLD = brass("e0b042")
PANE = glass("3b4a55")
LAMP = warm("3b4a55")                # the same glass by day, lit at night
GLOBE = warm("f1dfba")

HALF = 17.4                       # outer face of the gable ends
SOUTH, NORTH = -8.25, 7.9         # walls of the 1902 block
BACK0, BACK1 = 11.3, 17.9         # walls of the rear addition
FLOOR = 1.55                      # entrance landing
BAND = 5.35                       # stringcourse
CORNICE = 11.65
RAIL = 12.86
BAYS = [3.3 * i for i in range(-3, 4)]
END = 14.0                        # the plain outer bays
REAR = [3.7 * i for i in range(-4, 5)]


def bars(w, s, z, width, h, across, up, out, tint=TRIM, t=.045):
    for i in range(1, across):
        w.panel(s - width / 2 + width * i / across, z, t, h, tint, out)
    for i in range(1, up):
        w.panel(s, z + h * i / up - t / 2, width, t, tint, out + .004)


def arched(m, w, s, z, width, h, across=4, up=4, trim=.15, key=True, lit=False):
    """A round-headed sash window with a fanlight, in a pale wood frame."""
    n = 10 if m.detail else 5
    w.arch(s, z - trim * .6, width + 2 * trim, h + trim * 1.6, TRIM, .06, n)
    w.arch(s, z, width, h, LAMP if lit else PANE, .10, n)
    spring = z + h - width / 2
    w.panel(s, spring - .07, width, .14, TRIM, .13)
    if key and m.detail:
        w.box(s, z + h + trim * .6, .32, .26, .42, STONE)
    if m.detail:
        bars(w, s, z, width, spring - z, across, up, .13)
        for i in range(1, 4):
            a = pi * i / 4
            r = width / 2
            c, d = cos(a), sin(a)
            p = [(s + .022 * d, spring - .022 * c), (s + r * c + .022 * d, spring + r * d - .022 * c),
                 (s + r * c - .022 * d, spring + r * d + .022 * c), (s - .022 * d, spring + .022 * c)]
            m.quad(*[w.pt(u, v, .13) for u, v in p], TRIM)
        w.box(s, z - .24, width + .45, .3, .14, STONE)


def sash(m, w, s, z, width, h, across=3, up=4, lit=False):
    w.panel(s, z - .1, width + .22, h + .2, TRIM, .06)
    w.panel(s, z, width, h, LAMP if lit else PANE, .10)
    w.panel(s, z + h / 2 - .035, width, .07, TRIM, .13)
    if m.detail:
        bars(w, s, z, width, h, across, up, .13)
        w.box(s, z - .22, width + .4, .28, .13, STONE)


def rusticate(m, w, gaps=()):
    """Sunk joints in the ground-floor brick, and quoins above."""
    if not m.detail:
        return
    for i in range(10):
        z = 1.75 + i * .36
        cuts = [(0, w.length)]
        if z < 4.85:
            cuts = []
            at = 0
            for a, b in gaps:
                cuts.append((at, a))
                at = b
            cuts.append((at, w.length))
        for a, b in cuts:
            w.panel((a + b) / 2, z, b - a, .05, JOINT, .022)
    for i in range(12):
        for s in (.62, w.length - .62):
            w.panel(s, 5.98 + i * .36, 1.24, .05, JOINT, .022)


def loggia(m):
    """Three open arches in front of the recessed entrance."""
    y, back, half, spring = SOUTH, SOUTH + 2.3, 1.05, 3.8
    n = 10 if m.detail else 6
    edges = [-5.2] + [e for x in BAYS[2:5] for e in (x - half, x + half)] + [5.2]
    for a, b in zip(edges[::2], edges[1::2]):
        m.quad((a, y, FLOOR), (b, y, FLOOR), (b, y, BAND), (a, y, BAND), BRICK)
    for x in BAYS[2:5]:
        arc = [(x + half * cos(pi * i / n), spring + half * sin(pi * i / n)) for i in range(n + 1)]
        for (a, za), (b, zb) in zip(arc, arc[1:]):
            m.quad((b, y, zb), (a, y, za), (a, y, BAND), (b, y, BAND), BRICK)
            m.quad((a, y, za), (b, y, zb), (b, y + .5, zb), (a, y + .5, za), SHADE)
        for side in (-1, 1):
            e = x + side * half
            p = [(e, y, FLOOR), (e, y + .5, FLOOR), (e, y + .5, spring), (e, y, spring)]
            m.quad(*(p if side < 0 else p[::-1]), SHADE)
        m.box(x, y - .06, spring + half - .02, .34, .26, .5, STONE)
    m.quad((-5.2, y, FLOOR), (5.2, y, FLOOR), (5.2, back, FLOOR), (-5.2, back, FLOOR), "8d6a58")
    m.quad((-5.2, back, FLOOR), (5.2, back, FLOOR), (5.2, back, BAND), (-5.2, back, BAND), SHADE)
    m.quad((-5.2, y, 4.95), (-5.2, back, 4.95), (5.2, back, 4.95), (5.2, y, 4.95), "d8cfbf")
    w = m.wall((-5.2, back), (5.2, back))
    w.arch(5.2, FLOOR, 2.2, 3.2, TRIM, .04, n)
    w.arch(5.2, FLOOR, 1.8, 3.0, LAMP, .08, n)
    w.panel(5.2, FLOOR, .1, 2.2, TRIM, .11)
    w.panel(5.2, FLOOR + 2.15, 1.8, .12, TRIM, .11)
    m.light(0, SOUTH + 1, 4.3, 5.5, "ffc987")


def entablature(m, y, side, x=HALF, spans=None):
    """Architrave, modillion cornice and roof balustrade along one long wall."""
    def strip(z, h, out, tint=TRIM):
        m.box(0, y + side * (out / 2 - .1), z, 2 * x + (.4 if out > .3 else .1), out + .2, h, tint)
    strip(10.45, .3, .12)
    strip(10.75, .4, .06)
    strip(11.15, .18, .4)
    strip(11.33, .32, .7)
    if m.detail and not spans:
        for i in range(52):
            m.box(-17.2 + 34.4 * i / 51, y + side * .33, 11.16, .2, .46, .17, TRIM)
    b = y + side * .3
    m.box(0, b, CORNICE, 2 * x + .1, .34, .24, TRIM)
    m.box(0, b, 12.66, 2 * x + .2, .42, .2, TRIM)
    spans = spans or [(-15.3, -11.7), (-9.7, -7.3), (-6.2, -3.8), (3.8, 6.2), (7.3, 9.7), (11.7, 15.3)]
    at = -x - .05
    for a, c in spans + [(x + .05, 0)]:
        m.box((at + a) / 2, b, CORNICE + .24, a - at, .3, .77, TRIM, top=False, bottom=False)
        at = c
    for a, c in spans:
        if m.detail:
            n = round((c - a) / .3)
            for i in range(n):
                m.column(a + (i + .5) * (c - a) / n, b, CORNICE + .24, .075, .77, TRIM, 5, cap=False)
        else:
            m.box((a + c) / 2, b, CORNICE + .24, c - a, .1, .77, "cfcbc2", top=False, bottom=False)


def south(m):
    w = m.wall((-HALF, SOUTH), (HALF, SOUTH))
    y = SOUTH
    for a, b in ((-HALF, -5.2), (5.2, HALF)):
        m.quad((a, y, 0), (b, y, 0), (b, y, BAND), (a, y, BAND), BRICK)
    m.quad((-HALF, y, BAND), (HALF, y, BAND), (HALF, y, 11.4), (-HALF, y, 11.4), BRICK)
    m.quad((-5.2, y, 0), (5.2, y, 0), (5.2, y, FLOOR), (-5.2, y, FLOOR), GRANITE)
    loggia(m)
    for a, b in ((-HALF, -5.6), (5.6, HALF)):
        m.box((a + b) / 2, y, 0, b - a, .3, 1.5, GRANITE)
    m.box(0, y, BAND, 2 * HALF + .2, .34, .36, STONE)
    rusticate(m, w, [(HALF + x - 1.05, HALF + x + 1.05) for x in BAYS[2:5]])
    for i, x in enumerate([-END] + BAYS + [END]):
        if abs(x) > 4:
            arched(m, w, HALF + x, 2.35, 1.4, 2.4, key=False, lit=i in (1, 7))
    # The upper floor was built as one large hall, so it lights as one room.
    for x in BAYS:
        arched(m, w, HALF + x, 5.98, 2.0, 4.0, 5, 6, lit=True)
        w.panel(HALF + x, 6.98, 2.1, .06, IRON, .2)
        if m.detail:
            for j in range(9):
                w.panel(HALF + x - 1 + j * .25, 6.05, .035, .94, IRON, .2)
    for x in (-END, END):
        sash(m, w, HALF + x, 6.7, 1.25, 2.4, lit=True)
        if m.detail:
            w.panel(HALF + x, 9.75, 1.9, .06, JOINT, .022)
    for i in range(8):
        x = 3.3 * (i - 3.5)
        w.box(HALF + x, 5.71, .5, .16, 4.75, BRICK)
        if m.detail:
            w.box(HALF + x, 5.71, .62, .22, .3, STONE)
            w.box(HALF + x, 10.06, .66, .26, .4, TRIM)
    if m.detail:
        for x in (-16, -8.25, 8.25, 16):
            m.beam((x, y - .27, .4), (x, y - .27, 11.1), .06, IRON, 5)
    entablature(m, y, -1)


def gable(m, side, profile, x=HALF, thick=.65, tint=BRICK, coping=.17):
    """A gable end with a stone-capped parapet. Profile runs south to north."""
    outer, inner = side * x, side * (x - thick)
    high, low = max(outer, inner), min(outer, inner)
    for (a, za), (b, zb) in zip(profile, profile[1:]):
        if b - a > .001:
            face = [(outer, a, 0), (outer, b, 0), (outer, b, zb), (outer, a, za)]
            rear = [(inner, a, 11.5), (inner, a, za), (inner, b, zb), (inner, b, 11.5)]
            m.quad(*(face if side > 0 else face[::-1]), tint)
            m.quad(*(rear if side > 0 else rear[::-1]), tint)
        m.quad((high, a, za), (high, b, zb), (low, b, zb), (low, a, za), STONE)
        for edge in (outer, inner) if m.detail else (outer,):
            m.beam((edge, a, za), (edge, b, zb), coping, STONE, 4 if m.detail else 3)


def ends(m):
    main = [(SOUTH, 12.8), (-7.1, 12.8), (-3.55, 14.95), (-3.3, 14.95), (-3.3, 16.0), (-2.75, 16.0),
            (-2.75, 16.6), (-.5, 18.1), (.5, 18.1), (2.75, 16.6), (2.75, 16.0), (3.3, 16.0), (3.3, 14.95),
            (3.55, 14.95), (6.8, 12.95), (NORTH, 12.8)]
    rear = [(BACK0, 12.85), (12.5, 13.0), (13.8, 13.95), (14.4, 13.95), (16.6, 12.85), (BACK1, 12.8)]
    for side in (-1, 1):
        gable(m, side, main)
        gable(m, side, rear, x=HALF - .05)
        corners = [(SOUTH, NORTH), (BACK0, BACK1)]
        for k, (a, b) in enumerate(corners):
            x = HALF - .05 * k
            w = m.wall((side * x, a if side > 0 else b), (side * x, b if side > 0 else a))
            m.box(side * x, (a + b) / 2, 0, .28, b - a, 1.5, GRANITE)
            m.box(side * x, (a + b) / 2, BAND, .3, b - a, .36, STONE)
            rusticate(m, w)
            # Cornice and balustrade return a short way around each corner.
            for y in (a + .45, b - .45):
                m.box(side * (x - .2), y, 10.45, .8, 1.1, .7, TRIM)
                m.box(side * (x - .1), y, 11.15, 1.2, 1.4, .5, TRIM)
                m.box(side * (x - .2), y, CORNICE, .8, 1.15, RAIL - CORNICE, TRIM)
        w = m.wall((side * HALF, SOUTH if side > 0 else NORTH), (side * HALF, NORTH if side > 0 else SOUTH))
        mid = -SOUTH if side > 0 else NORTH
        # Door with its fanlight, two windows, then the Palladian window.
        w.arch(mid, FLOOR - .3, 2.1, 3.75, TRIM, .09, 8)
        w.arch(mid, FLOOR + 2.35, 1.4, .95, LAMP, .13, 8)
        w.panel(mid, FLOOR, 1.3, 2.15, "4b3a30", .13)
        w.panel(mid, FLOOR + .9, .95, 1.1, PANE, .16)
        for s in (-4.6, 4.6):
            arched(m, w, mid + s, 2.35, 1.4, 2.4, key=False, lit=side * s < 0)
            sash(m, w, mid + s * 1.06, 9.2, .85, 1.75, 2)
        w.arch(mid, 7.7, 3.3, 5.35, SHADE, .02, 12 if m.detail else 6)
        for s in (-1.12, 1.12):
            w.panel(mid + s, 7.7, .62, 3.1, LAMP, .1)
            for d in (-.36, .36):
                w.box(mid + s + d, 7.7, .15, .3, 3.15, TRIM)
            w.box(mid + s, 10.8, .95, .42, .32, TRIM)
        arched(m, w, mid, 7.75, 1.35, 4.55, 4, 7, trim=.17, key=False, lit=True)
        w.box(mid, 13.05, .4, .3, .55, STONE)
        if side < 0 and m.detail:
            for s in (-3.0, -2.35, 2.35, 3.0):
                w.panel(mid + s, 6.7, .26, 1.0, LAMP, .05)
        balcony(m, w, mid)
        for i in range(4):
            m.box(side * (HALF + .2 + .3 * (3 - i) / 2 + .2), 0, 0, .7 + .3 * (3 - i), 2.6, .3 * (i + 1), GRANITE)
        # Rear addition: one arched window under one tall sash.
        x = HALF - .05
        w = m.wall((side * x, BACK0 if side > 0 else BACK1), (side * x, BACK1 if side > 0 else BACK0))
        arched(m, w, w.length / 2, 2.35, 1.3, 2.4, key=False)
        sash(m, w, w.length / 2, 5.85, 1.35, 2.9, 4, 6, lit=side < 0)
        w.box(w.length / 2, 8.85, 1.95, .4, .28, TRIM)


def balcony(m, w, mid):
    w.box(mid, 7.2, 4.9, 1.9, .24, TRIM, out=.3)
    w.box(mid, 7.44, 5.05, 2.4, .2, TRIM, out=.35)
    w.box(mid, 8.6, 5.0, .2, .15, TRIM, out=1.4)
    for s in (-2.35, 0, 2.35):
        w.box(mid + s, 7.64, .28, .22, 1.0, TRIM, out=1.4)
    for s in (-2.4, 2.4):
        w.box(mid + s, 8.6, .2, 1.4, .15, TRIM, out=.7)
    for s in (-1.75, 1.75) if m.detail else ():
        w.box(mid + s, 6.75, .4, 1.5, .46, TRIM, out=.1)
        w.box(mid + s, 6.3, .4, .8, .46, TRIM, out=.1)
    if m.detail:
        for i in range(16):
            if i not in (0, 15):
                x, y = w.xy(mid - 2.35 + 4.7 * i / 15, 1.4)
                m.column(x, y, 7.64, .07, .97, TRIM, 5, cap=False)
        for s in (-2.4, 2.4):
            for i in range(4):
                x, y = w.xy(mid + s, .25 + i * .3)
                m.column(x, y, 7.64, .07, .97, TRIM, 5, cap=False)
    else:
        w.box(mid, 7.64, 4.7, .06, .97, "cfcbc2", out=1.4)


def roofs(m):
    e = HALF - .6
    ridge, eave, low = 16.72, 12.05, 12.65
    m.quad((-e, -7.75, eave), (e, -7.75, eave), (e, 0, ridge), (-e, 0, ridge), SLATE)
    m.quad((-e, 0, ridge), (e, 0, ridge), (e, 6.75, low), (-e, 6.75, low), SLATE)
    m.quad((-e, SOUTH - .1, 11.9), (e, SOUTH - .1, 11.9), (e, -7.75, 11.9), (-e, -7.75, 11.9), DECK)
    m.quad((-e, -7.75, 11.9), (e, -7.75, 11.9), (e, -7.75, eave), (-e, -7.75, eave), DECK)
    m.quad((-e, 6.75, low), (e, 6.75, low), (e, NORTH, low), (-e, NORTH, low), DECK)
    m.beam((-e, 0, ridge), (e, 0, ridge), .09, metal("5e666d"), 4)
    # Glazed link between the two brick blocks.
    g, mid, top = 16.9, (NORTH + BACK0) / 2, 13.95
    roof = glass("8ea5ad")
    m.quad((-g, NORTH, 12.75), (g, NORTH, 12.75), (g, mid, top), (-g, mid, top), roof)
    m.quad((-g, mid, top), (g, mid, top), (g, BACK0, 12.75), (-g, BACK0, 12.75), roof)
    for side in (-1, 1):
        a, b = ((NORTH, BACK0) if side > 0 else (BACK0, NORTH))
        x = side * g
        m.quad((x, a, 0), (x, b, 0), (x, b, 12.75), (x, a, 12.75), glass("4b616b"))
        m.tri((x, a, 12.75), (x, b, 12.75), (x, mid, top), glass("4b616b"))
        w = m.wall((x, a), (x, b))
        for z in (3.1, 5.5, 8.9, 12.6):
            w.panel(w.length / 2, z, w.length, .14, metal("aeb6b8"), .05)
        w.panel(w.length * .3, .1, 1.1, 2.4, LAMP, .06)
        for s in (.33, .67):
            w.panel(w.length * s, 0, .09, 12.7, metal("aeb6b8"), .06)
    for i in range(25 if m.detail else 0):
        x = -g + 2 * g * i / 24
        for y in (NORTH, BACK0):
            m.beam((x, y, 12.79), (x, mid, top + .04), .045, "dfe3e2", 4)
    m.beam((-g, mid, top + .04), (g, mid, top + .04), .07, "dfe3e2", 4)
    # Rear addition: an equipment well, screened by a north slope.
    e = HALF - .65
    m.quad((-e, BACK0, 11.95), (e, BACK0, 11.95), (e, 14.15, 11.95), (-e, 14.15, 11.95), DECK)
    m.quad((e, 14.15, 11.95), (-e, 14.15, 11.95), (-e, 14.15, 13.75), (e, 14.15, 13.75), DECK)
    m.quad((e, 17.05, 11.95), (-e, 17.05, 11.95), (-e, 14.15, 13.75), (e, 14.15, 13.75), SLATE)
    m.quad((-e, 17.05, 11.9), (e, 17.05, 11.9), (e, BACK1 + .1, 11.9), (-e, BACK1 + .1, 11.9), DECK)
    m.quad((-e, BACK0, 11.9), (-e, BACK0, 12.75), (e, BACK0, 12.75), (e, BACK0, 11.9), DECK)
    unit = metal("a9aeae")
    for x, y, a, b, h in ((-12.8, 13, 2.1, 2.2, 1.0), (-5.1, 12.8, 2.4, 1.4, 1.65), (-2.9, 12.8, 1.4, 1.4, 1.9),
                          (12.6, 12.9, 2, 1.7, 1.75), (15, 13, 2, 2.1, 1.2)):
        m.box(x, y, 11.95, a, b, h, unit)


def north(m):
    """Original walls hidden by the link, then the parking-lot facade."""
    m.quad((HALF, NORTH, 0), (-HALF, NORTH, 0), (-HALF, NORTH, 12.65), (HALF, NORTH, 12.65), BRICK)
    x = HALF - .05
    m.quad((-x, BACK0, 0), (x, BACK0, 0), (x, BACK0, 12.8), (-x, BACK0, 12.8), BRICK)
    m.quad((x, BACK1, 0), (-x, BACK1, 0), (-x, BACK1, 11.4), (x, BACK1, 11.4), BRICK)
    w = m.wall((x, BACK1), (-x, BACK1))
    m.box(0, BACK1, 0, 2 * x, .28, 1.5, GRANITE)
    m.box(0, BACK1, BAND, 2 * x, .3, .36, STONE)
    for i, u in enumerate(REAR):
        arched(m, w, x + u, 2.35, 1.5, 2.6, key=False, lit=i in (1, 6))
        sash(m, w, x + u, 5.85, 1.35, 2.7, 4, 6, lit=i in (2, 3, 8))
        w.panel(x + u, .43, 1.4, .69, PANE, .2)
        if m.detail:
            w.panel(x + u, 8.65, 1.75, .26, STONE, .08)
            w.panel(x + u, .35, 1.6, .85, TRIM, .17)
            bars(w, x + u, .43, 1.4, .69, 4, 2, .22)
    if m.detail:
        for u in (-16.75, -9.25, 9.25, 16.75):
            m.beam((u, BACK1 + .27, .2), (u, BACK1 + .27, 11.1), .06, IRON, 5)
    entablature(m, BACK1, 1, x, [(u - 1.3, u + 1.3) for u in REAR])


def chamfered(h, c):
    return [(-h + c, -h), (h - c, -h), (h, -h + c), (h, h - c), (h - c, h), (-h + c, h), (-h, h - c), (-h, -h + c)]


def cupola(m):
    base = rectangle(0, 0, 4.1, 4.1)
    m.prism(base, 14.6, 18.2, SLATE, cap=False)
    m.box(0, 0, 18.1, 4.3, 4.3, .3, TRIM)
    m.box(0, 0, 18.4, 4.55, 4.55, .2, TRIM)
    m.box(0, 0, 18.6, 4.8, 4.8, .26, TRIM)
    for w in m.walls(base)[::2]:
        n = 16 if m.detail else 8
        for r, tint, out in ((.72, TRIM, .06), (.48, "b9bcba", .1)):
            for i in range(n):
                a, b = tau * i / n, tau * (i + 1) / n
                m.tri(w.pt(2.05, 17.2, out), w.pt(2.05 + r * cos(a), 17.2 + r * sin(a), out),
                      w.pt(2.05 + r * cos(b), 17.2 + r * sin(b), out), tint)
        if m.detail:
            for i in range(-2, 3):
                w.panel(2.05, 17.18 + i * .16, .84 - .1 * abs(i), .035, "8d918f", .13)
    m.prism(chamfered(1.75, .7), 18.86, 19.1, WHITE)
    m.prism(chamfered(1.6, .66), 19.1, 19.75, WHITE)
    body = chamfered(1.42, .62)
    m.prism(body, 19.75, 22.75, WHITE, cap=False)
    m.prism(chamfered(1.6, .68), 22.7, 22.95, WHITE, bottom=True)
    m.prism(chamfered(1.72, .72), 22.95, 23.2, WHITE, bottom=True)
    m.prism(chamfered(1.95, .8), 23.2, 23.45, WHITE, bottom=True)
    for w in m.walls(body)[::2]:
        s = w.length / 2
        w.arch(s, 19.95, 1.12, 2.55, TRIM, .04, 8)
        w.arch(s, 19.98, .9, 2.4, "24282b", .08, 8)
        if m.detail:
            for i in range(12):
                w.panel(s, 20.08 + i * .16, .86, .03, "555b5d", .1)
            for i in range(7):
                w.panel(s - .6 + i * .2, 19.2, .06, .45, "c4c1b8", .2)
        for e in (.02, w.length - .02):
            x, y = w.xy(e, .06)
            m.column(x, y, 19.75, .13, 2.95, WHITE, 8 if m.detail else 5, cap=False)
        clock(m, w, s)
    m.column(0, 0, 23.45, 1.5, .3, WHITE, 16 if m.detail else 10)
    m.dome(0, 0, 23.72, 1.44, 1.8, GOLD, 24 if m.detail else 10, 8 if m.detail else 4)
    m.dome(0, 0, 25.45, .2, .4, GOLD, 8, 3)
    m.beam((0, 0, 25.8), (0, 0, 27.5), .045, GOLD, 5, .025)
    m.beam((-.4, 0, 26.75), (.4, 0, 26.75), .025, GOLD, 4)
    m.beam((0, -.4, 26.75), (0, .4, 26.75), .025, GOLD, 4)
    m.quad((-.15, -.02, 27.15), (.6, -.02, 27.15), (.6, -.02, 27.38), (-.15, -.02, 27.38), GOLD)
    m.quad((.6, .02, 27.15), (-.15, .02, 27.15), (-.15, .02, 27.38), (.6, .02, 27.38), GOLD)


def clock(m, w, s):
    """Dark dial with gilded hours, in a round hood that breaks the cornice."""
    z, n = 23.22, 20 if m.detail else 10
    front = .62
    for i in range(n):
        a, b = tau * i / n, tau * (i + 1) / n
        ring = [(r, w.pt(s + r * cos(t), z + r * sin(t), d)) for r, t, d in
                ((.72, a, front), (.72, b, front), (.72, b, -.1), (.72, a, -.1), (.56, a, front + .03), (.56, b, front + .03))]
        p = [q for _, q in ring]
        m.tri(w.pt(s, z, front), p[0], p[1], WHITE)
        m.quad(p[1], p[0], p[3], p[2], WHITE)
        m.tri(w.pt(s, z, front + .03), p[4], p[5], "1f2428")
    gilt = washed("f0c765")
    if m.detail:
        for i in range(12):
            a = tau * i / 12
            m.beam(w.pt(s + .4 * sin(a), z + .4 * cos(a), front + .06),
                   w.pt(s + .52 * sin(a), z + .52 * cos(a), front + .06), .025, gilt, 4)
    for a, r in ((tau * 10.15 / 12, .28), (tau * 9 / 60, .43)):
        m.beam(w.pt(s, z, front + .08), w.pt(s + r * sin(a), z + r * cos(a), front + .08), .03, gilt, 4)


def approach(m):
    m.box(0, -9.35, 0, 11.2, 2.2, FLOOR, GRANITE)
    for i in range(7):
        m.box(0, -10.45 - .16 * (i + 1), 0, 9.8, .32 * (i + 1), FLOOR - .19 * (i + 1), GRANITE, bottom=False)
    for x in (-5.45, 5.45):
        m.box(x, -10.0, 0, 1.1, 1.1, 2.35, STONE)
        m.beam((x, -10, 2.35), (x, -10, 4.0), .07, IRON, 6)
        m.dome(x, -10, 4.0, .24, .24, GLOBE, 8, 3)
        m.column(x, -10, 3.8, .12, .2, GLOBE, 8, .24)
        m.light(x, -10, 4.1, 3.6, "ffcb8a", True)
    # Accessible ramp to the east.
    a, b, s, n = 5.6, 17.6, -10.35, -8.9
    m.quad((a, s, 1.5), (b, s, .5), (b, n, .5), (a, n, 1.5), "b9b3a8")
    m.quad((a, s, 0), (b, s, 0), (b, s, .5), (a, s, 1.5), GRANITE)
    m.quad((b, s, 0), (b, n, 0), (b, n, .5), (b, s, .5), GRANITE)
    if m.detail:
        for h in (.5, .95):
            m.beam((a + .5, s + .05, 1.46 + h), (b, s + .05, .5 + h), .025, IRON, 4)
        for i in range(9):
            x = a + .5 + (b - a - .5) * i / 8
            z = 1.5 - (x - a) / 12
            m.beam((x, s + .05, z), (x, s + .05, z + .95), .025, IRON, 4)
        for x in (-1.65, 1.65):
            m.beam((x, -10.5, 2.4), (x, -12.65, 1.1), .03, IRON, 4)
            for y, z in ((-10.5, 1.5), (-12.65, .2)):
                m.beam((x, y, z), (x, y, z + .9), .03, IRON, 4)
        for i in range(9):
            m.dome(-16.7 + i * 1.2, -9.7 + .25 * sin(i * 2), 0, .55, .75 + .15 * cos(i), leaf("56723f"), 8, 3)


def build(m):
    south(m)
    ends(m)
    north(m)
    roofs(m)
    cupola(m)
    approach(m)
