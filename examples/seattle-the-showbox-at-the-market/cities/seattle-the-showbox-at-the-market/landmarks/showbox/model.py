"""The Showbox, Seattle. A 1917 market hall remade as a music venue in 1939.

First Avenue is on the negative Y side and north is negative X. Zero is the
sidewalk level at mid frontage. The real street falls 2.4 m along the front.
Extents and heights follow the 2021 federal lidar. No sign lettering.
"""
from math import cos, pi, sin

from art import brick, glass, glow, lit, metal, warm, washed

PLACE = dict(
    name="The Showbox",
    at=[-122.33922108, 47.60846829],
    angle=-58.25,
    group="attraction",
    view=[-3, -7, 5, 19.55, 60, 84],
    detail=52,
    replace=[[[-18.2, -17.0], [18.1, -17.0], [18.1, 17.0], [-18.2, 17.0]]],
    lot=dict(ground=[-18.3, -17.1, 18.2, 17.15], surface="plaza"),
)

N, S, F, R = -18.25, 18.15, -17.05, 17.1      # north, south, front, rear walls
ROOF, TALL, LOW, SIDE = 8.95, 10.25, 9.7, 9.8   # roof deck and three parapets
STEP = -5.35                                  # parapet step and entrance edge
OPEN, SOFFIT, BACK = -6.0, 3.6, -11.6          # recessed foyer

STUCCO = "bdb9b1"
CHARCOAL = "3c4047"
BLOCK = "918b80"                              # blank painted block
BRICK = brick("74463b")
TILE = brick("8a5f4c")
COPING = metal("6d7174")
DECK = "bab7b0"
CROWN = "cbc8c0"
FRAME = metal("4a535e")
RIB = metal("6a7681")
RIB_DARK = "414a54"
PANE = glass("232a31")
LAMP = warm("3a3630")
DUCT = metal("a9afb2")
STEEL = metal("9fadb5")
GOLD = metal("b89a4e")
CREAM = "d3b985"
TEAL, BLUE, MAGENTA = "1f9a92", "2f55b8", "ad2350"


def front(m):
    """Stucco wall with the entrance cut out, dark fascia and ribbon windows."""
    def face(a, b, z, top, tint=STUCCO, out=0):
        m.quad((a, F - out, z), (b, F - out, z), (b, F - out, top), (a, F - out, top), tint)
    face(N, STEP, SOFFIT, TALL)
    face(OPEN, S, 0, SOFFIT)
    face(STEP, S, SOFFIT, LOW)
    face(N, OPEN, SOFFIT, 6.1, CHARCOAL, .05)
    face(OPEN + .02, -4.5, 0, .6, CHARCOAL, .04)
    w = m.wall((0, F), (1, F))
    if m.detail:
        # The recessed joints at the corners of the opening, and thin ledges.
        w.panel(OPEN + .04, 6.1, .05, TALL - 6.1, "8d8982", .02)
        w.panel(-5.2, SOFFIT, 1.55, .05, "8d8982", .02)
    w.box((N + STEP) / 2, TALL - .12, STEP - N, .3, .12, COPING, .1)
    w.box((STEP + S) / 2, LOW - .12, S - STEP, .3, .12, COPING, .1)
    m.box((STEP + S) / 2, F - .06, LOW - .62, S - STEP, .12, .07, COPING)

    # Three windows and three ribbed metal panels in one projecting border.
    a, b, z, top = -4.05, 17.75, 4.7, 6.85
    mid, wide = (a + b) / 2, b - a
    w.box(mid, z, wide, .24, .2, FRAME, .1)
    w.box(mid, top - .2, wide, .24, .2, FRAME, .1)
    for s in (a + .09, b - .09):
        w.box(s, z + .2, .18, .24, top - z - .4, FRAME, .1)
    if m.detail:
        for h in (z + .08, top - .12):
            w.panel(mid, h, wide - .1, .045, RIB_DARK, .235)
    lo, high = z + .2, top - z - .4
    for i, (p, q) in enumerate(((-3.87, -.05), (1.95, 5.8), (7.7, 11.55))):
        c = (p + q) / 2
        w.panel(c, lo, q - p, high, PANE, .05)
        if i == 1:
            w.panel(p + 1.4, lo + .06, .95, high - .12, LAMP, .065)
        bars = (p + .05, p + .85, c, q - .85, q - .05) if m.detail else (p + .05, q - .05)
        for s in bars:
            w.box(s, lo, .09, .12, high, RIB, .06)
        if m.detail:
            for s in (p + .45, q - .45):
                w.panel(s, lo + .55, .75, .06, RIB, .1)
    for p, q in ((-.05, 1.95), (5.8, 7.7), (11.55, 17.57)):
        c = (p + q) / 2
        w.panel(c, lo, q - p, high, RIB if m.detail else "5b6671", .05)
        if m.detail:
            for j in range(6):
                w.panel(c, lo + .1 + j * high / 6, q - p, .12, RIB_DARK, .07)


def shop(m, w, c, tint, glow_side, width=4.3, z=.55, top=2.65):
    """A recessed door between two display windows."""
    w.panel(c, 0, 1.5, top, "17191b", .05)
    w.panel(c, .08, .95, 2.1, tint, .065)
    if m.detail:
        w.panel(c, .5, .6, 1.5, PANE, .08)
        w.panel(c, 2.28, 1.3, .3, PANE, .07)
    for side in (-1, 1):
        s = c + side * (width / 4 + .4)
        w.panel(s, z, width / 2 - .85, top - z, metal("b9b6ae"), .05)
        w.panel(s, z + .07, width / 2 - .99, top - z - .14,
                LAMP if side == glow_side else PANE, .07)


def awning(m, a, b, z):
    """A sloped cloth awning on a light frame, 1.25 m deep."""
    y, o = F - .02, F - 1.25
    m.quad((a, o, z - .75), (b, o, z - .75), (b, y, z), (a, y, z), "77756c")
    m.quad((a, y, z - .04), (b, y, z - .04), (b, o, z - .79), (a, o, z - .79), "45443f")
    m.quad((a, o, z - .9), (b, o, z - .9), (b, o, z - .75), (a, o, z - .75), "68665e")
    if m.detail:
        n = round((b - a) / 2.6)
        for i in range(n + 1):
            x = a + (b - a) * i / n
            m.beam((x, y, z - .8), (x, o, z - .82), .03, STEEL, 4)


def shops(m):
    w = m.wall((0, F), (1, F))
    w.panel(.75, 0, 10.5, 3.35, "6c6b69", .025)
    if m.detail:
        for j in range(1, 6):
            w.panel(.75, j * .55, 10.5, .025, "545351", .032)
    shop(m, w, -2.0, "9a2f2b", 1)
    shop(m, w, 3.55, "2e4c78", -1)
    # The two southern shops share a black front with applied pilasters.
    w.panel(12.15, 0, 11.4, 3.7, "24272a", .03)
    for s in (6.95, 17.35):
        w.box(s, 0, .85, .2, 3.72, "2b2e32", .1)
        w.box(s, 3.72, 1.05, .32, .14, "202326", .16)
        if m.detail:
            for d in (-.24, .24):
                w.panel(s + d, .5, .035, 1.95, GOLD, .215)
            for h in (.5, 2.42):
                w.panel(s, h, .5, .035, GOLD, .215)
    shop(m, w, 9.75, "33302d", -1, 4.4, .5)
    shop(m, w, 14.55, "33302d", 1, 4.4, .5)
    awning(m, -4.5, 6.0, 4.15)
    awning(m, 7.4, 17.0, 3.72)
    m.light(12, F - .8, 2.6, 4, "ffc283")


def foyer(m):
    """Recessed entrance: gilded scallops, three pairs of doors, curved shop."""
    x0, x1, y1 = N + .35, OPEN, BACK
    m.quad((x0, F, .05), (x1, F, .05), (x1, y1, .05), (x0, y1, .05), "55524d")
    m.quad((x0, y1, SOFFIT), (x1, y1, SOFFIT), (x1, F, SOFFIT), (x0, F, SOFFIT), "6f2a2c")
    m.quad((x0, y1, 0), (x1, y1, 0), (x1, y1, SOFFIT), (x0, y1, SOFFIT), "2c2f32")
    m.quad((N, F, 0), (x0, F, 0), (x0, F, SOFFIT), (N, F, SOFFIT), CREAM)
    m.quad((x0, F, 0), (x0, y1, 0), (x0, y1, SOFFIT), (x0, F, SOFFIT), CREAM)
    # Five engaged columns make the scalloped north side.
    n = 6 if m.detail else 3
    for i in range(5):
        y, r = F + .55 + i * 1.08, .54
        arc = [(x0 + r * .8 * sin(pi * k / n), y - r * cos(pi * k / n)) for k in range(n + 1)]
        for a, b in zip(arc, arc[1:]):
            m.quad((*a, .05), (*b, .05), (*b, SOFFIT), (*a, SOFFIT), washed(CREAM))
    w = m.wall((0, y1), (1, y1))
    for i in range(3):
        c = -16.1 + i * 2.15
        w.panel(c, .05, 1.85, 2.3, "44484c", .04)
        w.panel(c, 2.45, 1.85, .45, LAMP, .04)
        for side in (-.46, .46):
            w.panel(c + side, 1.45, .7, .75, LAMP if i else PANE, .06)
        if m.detail:
            w.panel(c, .05, .04, 2.3, "1a1c1e", .06)
            w.box(c + 1.07, .05, .16, .16, 2.95, CREAM, .08)
    # The curved storefront sweeps from the doors to the front corner.
    k = 6 if m.detail else 3
    cx, cy, rx, ry = OPEN - .05, y1, 4.1, F - y1 + .1
    arc = [(cx - rx * cos(pi / 2 * i / k), cy + ry * sin(pi / 2 * i / k)) for i in range(k + 1)]
    for i, (a, b) in enumerate(zip(arc, arc[1:])):
        m.quad((*a, 0), (*b, 0), (*b, .8), (*a, .8), "2a2d30")
        m.quad((*a, .8), (*b, .8), (*b, 3.05), (*a, 3.05), LAMP if i * 2 >= k else PANE)
        m.quad((*a, 3.05), (*b, 3.05), (*b, SOFFIT), (*a, SOFFIT), "33363a")
        if m.detail:
            m.beam((*b, .8), (*b, 3.05), .04, STEEL, 4)
    if m.detail:
        for x in (-16, -13.4, -10.8):
            for y in (-15.8, -13.4):
                m.box(x, y, SOFFIT - .05, .26, .26, .03, lit("ffd9a0"))
    m.light(-13.3, -15, 3.1, 7, "ffb871")


def marquee(m):
    """Faceted readerboard and stepped blade. All faces are blank."""
    ring = [(-17.2, F), (-17.15, -17.7), (-15.2, -18.75), (-14.7, -18.75), (-12.75, -17.3), (-12.75, F)]
    z, top = 3.75, 6.3
    m.prism(ring, z, top, "202b52", "3d4246", bottom=True)
    for i in (1, 3):
        w = m.wall(ring[i], ring[i + 1])
        c, wide = w.length / 2, w.length
        w.panel(c, z + .1, wide - .1, top - z - .2, MAGENTA, .02)
        w.panel(c, z + .32, wide - .45, 1.55, warm("e9dca6"), .045)
        if m.detail:
            for j in range(1, 5):
                w.panel(c, z + .32 + j * .31, wide - .45, .025, "a99d72", .06)
            for h in (z + .04, top - .1):
                w.panel(c, h, wide - .06, .06, lit("ffcf7a"), .05)
        w.panel(c, z + 2.0, wide - .45, .3, "23262b", .045)
    # Steps outward from teal at the wall to magenta over the sidewalk.
    x, base = -15.0, top
    for w, y0, y1, h, tint in ((1.3, -17.55, F - .02, 12.75, TEAL),
                               (.96, -17.95, -17.5, 12.9, BLUE),
                               (.62, -18.4, -17.9, 13.05, MAGENTA)):
        m.box(x, (y0 + y1) / 2, base, w, y1 - y0, h - base, washed(tint), bottom=False)
    for side in (-1, 1):
        for out, y, tint in ((.57, -17.57, "4fe0cf"), (.4, -17.97, "6f97ff"), (.25, -18.42, "ff7f9f")):
            m.box(x + side * out, y, base + .1, .07, .05, 6.3, glow(tint), bottom=False)
    m.light(x, -18.6, 6.6, 6, "ff6f92")


def armature(m):
    """The open steel frame behind the parapet that carries the blade."""
    a, b, x = -16.7, -6.2, -15.2
    r = .1
    m.beam((x, F + .1, 11.45), (x, b, 11.45), r, STEEL, 4)
    m.beam((x, a, 10.2), (x, b, 10.75), .08, STEEL, 4)
    n = 6 if m.detail else 3
    for i in range(n):
        p, q = a + (b - a) * i / n, a + (b - a) * (i + 1) / n
        lo, hi = 10.2 + .55 * i / n, 10.2 + .55 * (i + 1) / n
        m.beam((x, p, 11.45), (x, q, hi), .055, STEEL, 4)
        if m.detail:
            m.beam((x, q, 11.45), (x, q, hi), .045, STEEL, 4)
    for y in (a, b):
        m.beam((x, y, ROOF), (x, y, 11.45), .09, STEEL, 4)
    m.beam((-13.2, -12, ROOF), (x, -15.2, 11.4), .07, STEEL, 4)
    m.beam((-17.4, -11.5, ROOF), (x, -14.6, 11.4), .07, STEEL, 4)


def side_walls(m):
    m.quad((N, R, 0), (N, F, 0), (N, F, SIDE), (N, R, SIDE), BLOCK)
    m.quad((N, F + .4, SIDE), (N, F, SIDE), (N, F, TALL), (N, F + .4, TALL), STUCCO)
    m.quad((S, F, 0), (S, R, 0), (S, R, SIDE), (S, F, SIDE), BRICK)
    m.quad((S, R, 0), (N, R, 0), (N, R, SIDE), (S, R, SIDE), BRICK)

    # North side faces a parking lot. Runs from the alley to the street.
    w = m.wall((N, R), (N, F))
    if m.detail:
        w.panel(w.length / 2, 5.45, w.length - .5, .1, "a7a195", .06)
        for s in (5.8, 11.6, 17.4, 23.2, 29):
            w.panel(s, .2, .05, SIDE - .4, "77726a", .02)
        w.panel(.28, 0, .5, SIDE - .1, BRICK, .03)
    w.box(w.length - 1.7, 6.2, 2.2, .3, 1.25, "a92f3f", .17)
    w.panel(w.length - 1.7, 6.35, 1.9, .95, warm("efe6dc"), .34)
    w.box(w.length - 1.7, 4.55, 2.2, .3, 1.6, "a92f3f", .17)
    w.panel(w.length - 1.7, 4.7, 1.9, 1.3, warm("e6dcb4"), .34)

    # Alley side, from south to north.
    w = m.wall((S, R), (N, R))
    w.panel(4.6, 4.7, 5.0, 3.6, TILE, .02)
    w.panel(10.8, 4.7, 3.4, 2.7, TILE, .02)
    for i, (s, wide, h) in enumerate(((16.8, 1.3, 1.6), (22.0, 1.3, 1.7), (25.6, 1.4, 1.8),
                                      (29.4, 1.6, 1.9), (33.6, 2.1, 2.1))):
        w.panel(s, 4.75, wide, h, "4e382f", .03)
        w.panel(s, 4.85, wide - .24, h - .2, "6b4c3c" if i in (0, 4) else LAMP if i == 2 else PANE, .05)
        if m.detail:
            w.box(s, 4.6, wide + .2, .14, .14, "5c362d", .05)
            if i in (1, 2, 3):
                w.panel(s, 4.85, .05, h - .2, "4e382f", .07)
    w.panel(2.6, 0, 1.9, 2.3, "33383a", .04)
    w.panel(4.4, 0, 1.5, 2.3, "8d8a84", .03)
    w.panel(8.2, 0, 1.1, 2.3, "2c2f31", .04)
    w.panel(35.0, 0, 1.2, 2.3, "2c2f31", .04)
    for s, low in ((14.4, 3.1), (19.4, 2.6)):
        w.box(s, low, .7, .6, 10.35 - low, DUCT, .32)
        m.box(*w.xy(s, -.35), 10.1, .7, 1.95, .6, DUCT)
        if m.detail:
            for j in range(4):
                w.box(s, low + 1.2 + j * 1.6, .78, .68, .07, "8b9194", .33)
    if m.detail:
        for s in (7.3, 13.2, 17.9, 23.8, 27.6, 31.6):
            w.box(s, .2, .14, .14, SIDE - .4, "3a3634", .1)
        for s in (11.6, 20.8, 27.2):
            w.panel(s, 1.6, .8, 1.1, "8f9494", .04)
            for j in range(4):
                w.panel(s, 1.7 + j * .25, .74, .07, "565b5c", .055)


def roof(m):
    t = .38
    m.quad((N, F, ROOF), (S, F, ROOF), (S, R, ROOF), (N, R, ROOF), DECK)
    # Inner faces and copings of the parapets.
    m.quad((STEP, F + t, ROOF), (N, F + t, ROOF), (N, F + t, TALL), (STEP, F + t, TALL), "a5a199")
    m.quad((S, F + t, ROOF), (STEP, F + t, ROOF), (STEP, F + t, LOW), (S, F + t, LOW), "a5a199")
    m.quad((STEP, F, LOW), (STEP, F + t, LOW), (STEP, F + t, TALL), (STEP, F, TALL), STUCCO)
    m.quad((N, F, TALL), (STEP, F, TALL), (STEP, F + t, TALL), (N, F + t, TALL), COPING)
    m.quad((STEP, F, LOW), (S, F, LOW), (S, F + t, LOW), (STEP, F + t, LOW), COPING)
    m.quad((N + t, F + t, ROOF), (N + t, R - t, ROOF), (N + t, R - t, SIDE), (N + t, F + t, SIDE), "a5a199")
    m.quad((N + t, R - t, ROOF), (S, R - t, ROOF), (S, R - t, SIDE), (N + t, R - t, SIDE), "a5a199")
    m.quad((N, F + t, SIDE), (N + t, F + t, SIDE), (N + t, R, SIDE), (N, R, SIDE), COPING)
    m.quad((N + t, R - t, SIDE), (S, R - t, SIDE), (S, R, SIDE), (N + t, R, SIDE), COPING)

    # The low gable over the ballroom trusses, with its flattened crown.
    y0, y1 = -10.4, 10.5
    line = [(-6.65, 11.15), (.3, 12.45), (6.1, 12.45), (12.7, 10.95)]
    for (a, za), (b, zb) in zip(line, line[1:]):
        m.quad((a, y0, ROOF), (b, y0, ROOF), (b, y0, zb), (a, y0, za), "9c9992")
        m.quad((b, y1, ROOF), (a, y1, ROOF), (a, y1, za), (b, y1, zb), "9c9992")
        m.quad((a, y0, za), (b, y0, zb), (b, y1, zb), (a, y1, za), CROWN)
    a, za = line[0]
    b, zb = line[-1]
    m.quad((a, y1, ROOF), (a, y0, ROOF), (a, y0, za), (a, y1, za), "9c9992")
    m.quad((b, y0, ROOF), (b, y1, ROOF), (b, y1, zb), (b, y0, zb), "9c9992")

    # Rooftop plant, placed and sized from the survey returns.
    m.box(3.25, .3, 12.45, 3.5, 3.4, 1.8, "a6abac", top="8f9596", bottom=False)
    units = [(-9.2, 13.9, 2.4, 3.8, 11.5), (-2.7, 11.75, 2.2, 1.9, 10.95),
             (1.1, 13.3, 1.9, 1.3, 11.95), (-15.9, -.2, 1.9, 1.8, 10.55),
             (-13, 6.7, 2.1, 2, 10.55), (-15.2, 9.3, 2.2, 3, 10.15),
             (-11.2, -1.1, 2.7, 1.9, 10.35), (-7.0, 15.2, 2.2, .9, 10.75),
             (1.2, 15.4, 1.9, 2.2, 10.65)]
    small = [(-5.1, 15.8, 1.9, 1.3, 10.6), (-2.9, -14.6, 2.3, 1.8, 10.45),
             (-9.7, -14.6, 2.0, 2.0, 10.3), (4.7, 14.7, 2.9, 1.8, 10.4),
             (7.8, 14.6, 1.2, 3.4, 10.4), (10.1, -11.6, 3, 1.4, 10.1),
             (14.3, -6.2, 1.6, 1.8, 9.85), (14.3, 5.7, 1.6, 1.8, 10.1),
             (14.4, 10.2, 1.6, .9, 10.35), (3.4, 7.2, 1, 1.4, 13.1), (3.4, -6.1, 1, 1, 13.1)]
    for i, (x, y, w, d, top) in enumerate(units + (small if m.detail else [])):
        base = 12.45 if top > 13 else ROOF
        m.box(x, y, base, w, d, top - base, ("a9afb0", "959b9d", "b7bab8")[i % 3],
              top="83898b", bottom=False)
    if m.detail:
        for y in (-.5, 1.1):
            m.column(3.25, y, 14.25, .55, .03, "3a3f42", 10)
        m.column(-9.2, 13.2, 11.5, .7, .04, "3a3f42", 10)


def build(m):
    front(m)
    shops(m)
    foyer(m)
    marquee(m)
    armature(m)
    side_walls(m)
    roof(m)
