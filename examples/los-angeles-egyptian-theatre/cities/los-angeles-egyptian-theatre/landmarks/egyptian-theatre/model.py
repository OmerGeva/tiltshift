"""Egyptian Theatre, 1922, with its Hollywood Boulevard forecourt.

The origin is on the axis of the portico, under the tiled eave. The Boulevard
is on the negative Y side, so +X is west. Zero height is the forecourt paving.
Extents and heights follow the October 2023 federal lidar. The facade signs
stay blank.
"""
from math import cos, pi, sin

from art import brass, clay, glass, metal, warm, washed

SHOPS = [-10.4, -44.1, -1.9, -9.8]
PORTICO = [-11.5, 0, 11.6, 8.6]
HALL = [[-7.6, 8.6], [28.8, 8.6], [28.8, 30.4], [27.8, 30.4], [27.8, 53.1], [22.1, 53.1], [22.1, 61.9],
        [-1.3, 61.9], [-1.3, 50.0], [-1.6, 48.2], [-3.6, 45.2], [-5.4, 40.7], [-6.8, 36.2], [-7.6, 31.2]]

PLACE = dict(
    name="Egyptian Theatre",
    at=[-118.33654134, 34.10102801],
    angle=180.5,
    group="attraction",
    view=[2, -12, 4, 18.85, 55, 153],
    detail=70,
    replace=[SHOPS, PORTICO, HALL],
    lot=dict(ground=[[-10.6, -44.3], [12.1, -44.3], [12.1, 8.4], [29.6, 8.4], [29.6, 31], [31, 31], [31, 53.9],
                     [22.9, 53.9], [22.9, 62.7], [-2.1, 62.7], [-2.1, 49.8], [-4.4, 45.8], [-6.2, 41.2], [-7.6, 36.6], [-8.4, 31.2], [-8.4, 8.8], [-11.7, 8.8],
                     [-11.7, -9.6], [-10.6, -9.6]], surface="plaza"),
)

OCHRE = "d2a866"                   # tinted cement stucco
LIT = washed("d2a866")             # the same stucco under the portico lights
SHADE = "b98f52"
STONE = "dcb878"                  # caps and moldings
JOINT = "b48a50"
PLAIN = "cbb58f"                  # the hall and stage house
ROOF = "d5d3cb"
DECK = "bdbbb4"
TILE = clay("8a5646")
RIB = clay("74463a")
SOFFIT = "8e6c41"
IRON = metal("24262a")
STEEL = metal("7e858a")
DUCT = "b9bab6"
FRAME = "6f7c73"
AQUA = "7fb3b8"
AWNING = "6d2130"
PANE = glass("37434a")
LAMP = warm("4a4a40")
GLOBE = warm("e8a94f")
GOLD = brass("d2a64a")
RED = "b3262e"
RUST, GREEN, BLUE, CREAM, INK = "93402f", "49684a", "7f93bb", "efe3c6", "3a342e"

COURT = -1.9                      # face of the shop wing
WING = [-40.05, -34.7, -29.25, -23.9, -18.75, -13.15]    # awning centers
COLUMNS = [-5.9, -1.97, 1.97, 5.9]

# Lobby roof units and duct runs, as west, south, east, north and top.
PLANT = [
    (20.0, 11.7, 22.7, 18.2, 7.2), (22.7, 12.8, 26.5, 14.0, 8.3), (18.2, 13.9, 20.0, 15.2, 8.2),
    (19.5, 19.2, 21.1, 30.0, 7.2), (14.6, 18.4, 19.5, 20.0, 7.1), (14.2, 16.2, 19.2, 17.7, 7.6),
    (12.6, 13.0, 17.0, 14.9, 7.2), (10.9, 10.3, 12.4, 18.4, 7.0), (8.7, 10.3, 10.0, 18.4, 6.9),
    (5.3, 14.3, 8.7, 16.8, 7.2), (.5, 9.1, 17.0, 10.3, 7.1), (15.6, 10.3, 17.0, 13.0, 7.15),
    (-4.0, 16.8, 3.2, 18.2, 7.2), (-5.0, 22.0, -1.3, 23.5, 7.6), (-2.8, 23.5, -1.3, 28.0, 7.5),
    (2.8, 19.0, 4.3, 21.6, 7.7),
]


def slab(m, x0, y0, x1, y1, z0, z1, tint, top=None, bottom=False):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z0, abs(x1 - x0), abs(y1 - y0), z1 - z0, tint, top=top, bottom=bottom)


def tapered(m, x, y, z, w, d, h, k, tint, cap=None):
    """A battered pier. K is how much each side leans in."""
    low = [(x - w / 2, y - d / 2), (x + w / 2, y - d / 2), (x + w / 2, y + d / 2), (x - w / 2, y + d / 2)]
    top = [(x - w / 2 + k, y - d / 2 + k), (x + w / 2 - k, y - d / 2 + k),
           (x + w / 2 - k, y + d / 2 - k), (x - w / 2 + k, y + d / 2 - k)]
    m.prism(low, z, z + h, tint, cap=cap, roof=top)


def courses(m, w, z0, z1, a=0, b=None, step=1.0, long=2.6):
    """Scored joints that make the stucco read as large blocks."""
    if not m.detail:
        return
    b = w.length if b is None else b
    n = int((z1 - z0) / step)
    for i in range(n):
        z = z0 + i * step
        if i:
            w.panel((a + b) / 2, z - .02, b - a, .04, JOINT, .02)
        s = a + long * (.5 if i % 2 else 1)
        while s < b - .5:
            w.panel(s, z, .04, min(step, z1 - z), JOINT, .02)
            s += long


def court(m):
    m.quad((-2.8, -42.4, .11), (11.3, -42.4, .11), (11.3, .35, .11), (-2.8, .35, .11), "a7a59e")
    m.quad((-10.1, -9.8, .11), (-2.8, -9.8, .11), (-2.8, .35, .11), (-10.1, .35, .11), "a7a59e")
    m.quad((COURT, -44.2, .11), (10.5, -44.2, .11), (10.5, -42.4, .11), (COURT, -42.4, .11), "96938c")
    if m.detail:
        for x in (1.4, 4.7, 8.0):
            slab(m, x - .03, -42.4, x + .03, 0, .11, .135, "85827b")
        for i in range(12):
            y = -39 + i * 3.4
            slab(m, COURT, y - .03, 10.4, y + .03, .11, .135, "85827b")
    # Tiled stele and shallow basin on the west wall.
    slab(m, 9.7, -28.7, 11.2, -24.9, .05, .28, "7c7a72", top="52787c")
    slab(m, 10.8, -27.3, 11.25, -26.3, .28, 3.9, AQUA)
    slab(m, 10.7, -27.45, 11.25, -26.15, 3.9, 4.15, STONE)


def blade(m):
    """The vertical sign, with its frame kept and its panels left blank."""
    x, y0, y1, z0, z1 = -2.95, -45.95, -43.95, 4.5, 13.1
    slab(m, x - .3, y0, x + .3, y1, z0, z1, GOLD, bottom=True)
    for side in (-1, 1):
        for a, b, tint, out in ((.3, .28, RED, .32),):
            p = [(x + side * out, y0 + a, z0 + .55), (x + side * out, y1 - a, z0 + .55),
                 (x + side * out, y1 - a, z1 - b), (x + side * out, y0 + a, z1 - b)]
            m.quad(*(p if side > 0 else p[::-1]), washed(tint))
    c, r, n = (y0 + y1) / 2, .78, 10 if m.detail else 6
    arc = [(c - r * cos(pi * i / n), z1 + r * .9 * sin(pi * i / n)) for i in range(n + 1)]
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.tri((x + .22, c, z1), (x + .22, b, zb), (x + .22, a, za), GOLD)
        m.tri((x - .22, c, z1), (x - .22, a, za), (x - .22, b, zb), GOLD)
        m.quad((x - .22, a, za), (x + .22, a, za), (x + .22, b, zb), (x - .22, b, zb), GOLD)
    slab(m, x - .26, y0 + .35, x + .26, y1 - .35, z0 - .35, z0, GOLD, bottom=True)
    # Steel brace back to the shop roof.
    for s in (-.28, .28):
        m.beam((x + s, y1, 12.3), (x + s, -38.6, 4.7), .07, STEEL, 4)
        if m.detail:
            for z in (10.6, 8.9):
                m.beam((x + s, y1, z), (x + s, y1 + 5.35 * (12.3 - z) / 7.6, z), .045, STEEL, 4)
            m.beam((x + s, y1, 8.9), (x + s, y1 + 1.2, 10.6), .045, STEEL, 4)
            m.beam((x + s, y1, 10.6), (x + s, y1 + .1, 12.3), .045, STEEL, 4)
    m.light(-2.95, -45, 8.5, 4.2, "ff8f70")


def shops(m):
    w0, s, e, n = SHOPS
    # Street block with battered ends.
    base = [(w0, s), (e, s), (e, -42), (w0, -42)]
    m.prism(base, 0, 8.1, OCHRE, cap=STONE, roof=[(w0, s + .22), (e - .28, s + .22), (e - .28, -42.1), (w0, -42.1)])
    w = m.wall((w0, s), (e, s))
    w.panel(3.3, 0, 3.7, 3.5, SHADE, .06)
    w.panel(3.3, .05, 3.2, 3.15, PANE, .1)
    w.panel(3.3, .75, 1.1, 2.0, LAMP, .13)
    for q in (2.2, 4.4):
        w.panel(q, .05, .95, .7, AQUA, .14)
        w.panel(q, .85, .85, 1.8, PANE, .13)
    if m.detail:
        for z in (4.4, 5.4, 6.4, 7.4):
            w.panel(w.length / 2 - .1, z, w.length - .5, .04, JOINT, .04 - .22 * z / 8.1)
        for q in (2.68, 3.9):
            w.panel(q, 0, .09, 3.2, FRAME, .16)
        w.panel(3.3, 2.75, 3.2, .1, FRAME, .16)
    # Long low wing and its roof.
    slab(m, w0, -42, e - .9, n, 0, 4.68, OCHRE, top=ROOF)
    slab(m, w0, -42, w0 + .35, n, 4.68, 5.35, OCHRE, top=STONE)
    slab(m, e - .9, -42, e, n, 3.35, 5.4, OCHRE, top=STONE, bottom=True)
    slab(m, w0, n - .35, e - .9, n, 4.68, 5.4, OCHRE, top=STONE)
    for x0, y0, x1, y1, h in ((-8.2, -27.6, -4.4, -25.6, 6.0), (-7.5, -23.2, -6.0, -19.3, 7.2), (-6.6, -41.6, -4.8, -38.7, 5.2)):
        slab(m, x0, y0, x1, y1, 4.68, h, STEEL)
    edges = [-42.0] + [v for c in WING for v in (c - 2.05, c + 2.05)] + [n]
    for i, (a, b) in enumerate(zip(edges[::2], edges[1::2])):
        slab(m, e - .9, a, e, b, 0, 3.35, OCHRE)
        if 0 < i < 6:                          # painted figure on each pier
            c = (a + b) / 2
            q = m.wall((e, a), (e, b))
            if m.detail:
                figure(q, (b - a) / 2, .35, 2.5, (RUST, GREEN, BLUE)[i % 3], .04)
            lantern(m, e, c, 3.75)
    if m.detail:
        w = m.wall((e, -42), (e, n))
        w.panel(w.length / 2, 5.05, w.length, .1, STONE, .05)
        w.panel(w.length / 2, 4.35, w.length, .04, JOINT, .02)
        for i in range(12):
            w.panel(1.4 + 2.7 * i, 3.6, .04, 1.4, JOINT, .02)
    for i, c in enumerate(WING):
        w = m.wall((e - .85, c - 2.05), (e - .85, c + 2.05))
        lit = i in (1, 4)
        w.panel(2.05, 0, 4.1, 3.35, FRAME, 0.0)
        for q in (.75, 3.35):
            w.panel(q, .05, 1.3, .75, AQUA, .05)
            w.panel(q, .9, 1.2, 1.4, LAMP if lit else PANE, .05)
        w.panel(2.05, .1, 1.0, 2.15, LAMP if lit or i == 3 else PANE, .06)
        w.panel(2.05, 2.5, 3.9, .7, PANE, .05)
        if m.detail:
            for q in (.65, 1.35, 2.05, 2.75, 3.45):
                w.panel(q, 2.5, .07, .7, FRAME, .08)
            for q in (.42, .75, 1.08, 3.02, 3.35, 3.68):
                w.panel(q, .05, .025, .75, "d9e3df", .07)
            for z in (.3, .54):
                for q in (.75, 3.35):
                    w.panel(q, z, 1.3, .025, "d9e3df", .07)
        # Fixed canvas awning.
        a, b = c - 2.1, c + 2.1
        m.quad((e + 1.55, a, 3.0), (e + 1.55, b, 3.0), (e, b, 3.42), (e, a, 3.42), AWNING)
        if m.detail:
            m.quad((e, a, 3.38), (e, b, 3.38), (e + 1.55, b, 2.96), (e + 1.55, a, 2.96), "4a1722")
        m.quad((e + 1.55, a, 2.72), (e + 1.55, b, 2.72), (e + 1.55, b, 3.0), (e + 1.55, a, 3.0), AWNING)
    stairs(m)


def stairs(m):
    """The steps that climb the end of the shop wing to its roof."""
    n = 14 if m.detail else 4
    for i in range(n):
        x0 = -2.7 - 6.7 * i / n
        slab(m, x0 - 6.7 / n, -9.8, x0, -8.25, 0, 4.4 * (i + 1) / n, OCHRE, top=STONE)
    slab(m, -10.1, -9.8, -9.4, -8.25, 0, 4.4, OCHRE)
    if m.detail:
        m.beam((-2.8, -8.3, 1.1), (-9.4, -8.3, 5.4), .035, IRON, 4)
        for i in range(8):
            x = -2.8 - 6.6 * i / 7
            m.beam((x, -8.3, .15 + 4.3 * i / 7), (x, -8.3, 1.1 + 4.3 * i / 7), .025, IRON, 4)


def lantern(m, x, y, z):
    m.beam((x, y, z + .75), (x + .62, y, z + .75), .035, IRON, 4)
    if m.detail:
        m.beam((x + .5, y, z + .35), (x + .5, y, z + 1.15), .025, IRON, 4)
        m.column(x + .5, y, z + .4, .2, .16, IRON, 6, .05)
    m.column(x + .5, y, z, .27, .42, GLOBE, 6 if m.detail else 4, .18)
    m.light(x + .6, y, z + .1, 2.6, "ffb765")


def figure(w, s, z, h, tint, out=.04):
    """A plain standing figure, abstracted from the painted walls."""
    u = h / 10
    w.panel(s - .55 * u, z, .5 * u, 4 * u, RUST, out)
    w.panel(s + .55 * u, z, .5 * u, 4 * u, RUST, out)
    w.panel(s, z + 3.2 * u, 2.1 * u, 2.1 * u, CREAM, out + .01)
    w.panel(s, z + 5.2 * u, 1.7 * u, 2.4 * u, tint, out)
    w.panel(s, z + 7.4 * u, 2.3 * u, .5 * u, BLUE, out + .01)
    w.panel(s, z + 8 * u, 1.05 * u, 1.3 * u, RUST, out)
    w.panel(s + .15 * u, z + 9.1 * u, 1.4 * u, .9 * u, tint, out + .01)


def wings(w, s, z, span, out=.05):
    """A winged disc reduced to flat bands."""
    m = w.model
    for side in (-1, 1):
        for k, tint in enumerate((RUST, GREEN, BLUE)):
            a, b, h = .16, span / 2 - k * .16, .15
            p = [(s + side * a, z - h * k), (s + side * b, z + .3 - h * k),
                 (s + side * b, z + .42 - h * k), (s + side * a, z + .13 - h * k)]
            p = p if side > 0 else p[::-1]
            m.quad(*[w.pt(u, v, out) for u, v in p], tint)
    w.panel(s, z - .28, .36, .5, RUST, out + .01)


def side_walls(m):
    """Matching stepped walls that close the forecourt on both sides."""
    steps = [(5.5, 8.6, 11.46), (1.5, 5.5, 10.87), (-5.0, 1.5, 9.12)]
    for a, b, h in steps:
        slab(m, -11.5, a, -10.1, b, 0, h, OCHRE, top=STONE)
        slab(m, 10.4, a, 11.6, b, 0, h, OCHRE, top=STONE)
    slab(m, -11.4, -9.8, -10.1, -5, 0, 8.0, OCHRE, top=STONE)
    slab(m, 10.5, -14.2, 11.6, -5, 0, 8.15, OCHRE, top=STONE)
    # The long west wall drops slightly toward the street.
    a, b, y0, y1, h0, h1 = 11.2, 11.95, -42.2, -14.2, 7.5, 8.05
    m.quad((a, y1, 0), (a, y0, 0), (a, y0, h0), (a, y1, h1), OCHRE)
    m.quad((b, y0, 0), (b, y1, 0), (b, y1, h1), (b, y0, h0), OCHRE)
    m.quad((a, y0, h0), (b, y0, h0), (b, y1, h1), (a, y1, h1), STONE)
    slab(m, a, y1 - .01, b, y1, 0, h1, OCHRE)
    courses(m, m.wall((a, y1), (a, y0)), .3, 7.3, long=3.1)
    slab(m, 11.0, y0, 11.2, y1, .05, .3, "a5a096")
    tapered(m, 11.15, -43.15, 0, 1.9, 1.95, 8.2, .16, OCHRE, STONE)
    # West wall with its painted panel.
    w = m.wall((10.5, -5), (10.5, -14.2))
    courses(m, w, .3, 8.0)
    w.panel(4.6, 4.35, 7.2, .14, INK, .05)
    if m.detail:
        for s in (1.1, 4.6, 8.1):
            w.panel(s, .8, .05, 3.55, INK, .05)
        for s, tint in ((2.35, GREEN), (3.35, BLUE), (5.9, RUST), (6.95, GREEN)):
            figure(w, s, .8, 2.55, tint, .05)
        for i in range(9):
            w.panel(1.6 + i * .75, 3.75, .34, .34, (INK, RUST, GREEN)[i % 3], .05)
    else:
        for s, tint in ((2.8, GREEN), (6.4, RUST)):
            w.panel(s, .8, 1.5, 2.5, tint, .05)
    # Gate piers that frame the tall east door, each with a carved head.
    w = m.wall((-10.1, -8.25), (-10.1, 0))
    door = 3.25
    courses(m, w, .3, 7.9, 4.5)
    w.panel(door, 0, 2.5, 3.55, SOFFIT, .04)
    w.panel(door, .05, 2.2, 3.3, "6b5744", .07)
    if m.detail:
        for i in range(-3, 4):
            w.panel(door + i * .31, .05, .03, 3.3, "45382d", .09)
        for z in (.6, 2.75):
            for side in (-1, 1):
                w.panel(door + side * .62, z, .8, .09, IRON, .1)
        wings(w, door, 4.4, 2.7)
        w.panel(door, 5.2, 1.3, .8, GREEN, .05)
        w.panel(door, 5.35, .5, .65, RUST, .06)
        w.panel(door, 6.05, 1.9, .12, BLUE, .05)
        w.panel(door, 6.17, 2.0, .25, GREEN, .05)
    for y in (-7.25, -2.75):
        tapered(m, -9.75, y, 0, 1.0, 1.75, 5.2, .1, OCHRE)
        m.prism([(-10.1, y - .72), (-9.35, y - .72), (-9.35, y + .72), (-10.1, y + .72)], 5.2, 5.95, OCHRE, STONE,
                roof=[(-10.1, y - .95), (-9.1, y - .95), (-9.1, y + .95), (-10.1, y + .95)])
        m.prism([(-10.1, y - .62), (-9.4, y - .62), (-9.4, y + .62), (-10.1, y + .62)], 5.95, 7.4, "e8dcc0",
                roof=[(-10.1, y - .25), (-9.65, y - .25), (-9.65, y + .25), (-10.1, y + .25)])
        if m.detail:
            m.ellipsoid(-9.5, y, 6.5, .3, .33, .5, "cf9c78", 10, 6)
            slab(m, -9.75, y - .34, -9.32, y + .34, 6.88, 7.06, "e8dcc0")


def shaft(m, x, y):
    """Tapered shaft, banded neck, swelling bud capital and square abacus."""
    n = 16 if m.detail else 7
    m.lathe(x, y, [(.69, .05), (.60, 3.35)], LIT, n)
    if m.detail:
        for i in range(4):
            m.column(x, y, 3.35 + i * .1, .63, .06, SHADE, n)
    m.lathe(x, y, [(.62, 3.35), (.62, 3.75), (.76, 3.95), (.77, 4.15), (.60, 5.05)], LIT, n)
    m.box(x, y, 5.05, 1.25, 1.25, .45, LIT, top=False)


def portico(m):
    face, back = .35, 5.0
    m.quad((-10.2, face, .13), (10.5, face, .13), (10.5, back, .13), (-10.2, back, .13), "8f8a80")
    m.quad((-10.2, back, 5.5), (10.5, back, 5.5), (10.5, face, 5.5), (-10.2, face, 5.5), SOFFIT)
    m.quad((-10.2, back, 0), (10.5, back, 0), (10.5, back, 5.5), (-10.2, back, 5.5), SHADE)
    for side in (-1, 1):
        slab(m, side * 8.4, face, side * 10.45, face + 1.25, 0, 5.5, OCHRE, top=False)
    for x in COLUMNS:
        shaft(m, x, face + .68)
    # Entablature. The frieze is the blank sign field between two moldings.
    slab(m, -10.4, face, 10.5, face + 1.25, 5.5, 7.45, LIT, top=False, bottom=True)
    slab(m, -10.4, face - .1, 10.5, face, 6.2, 6.34, STONE, bottom=True)
    slab(m, -10.4, face - .12, 10.5, face, 7.0, 7.14, STONE, bottom=True)
    slab(m, -10.4, face - .25, 10.5, face, 7.3, 7.5, STONE, bottom=True)
    w = m.wall((-10.4, face), (10.4, face))
    if m.detail:
        for i in range(8):
            w.panel(1.3 + i * 2.6, 5.5, .04, .7, JOINT, .02)
    # Entrance doors, with a wider pair on the axis.
    w = m.wall((-10.2, back), (10.5, back))
    for x, width in ((-3.94, 1.9), (0, 3.0), (3.94, 1.9)):
        s = x + 10.2
        w.panel(s, .07, width + .3, 2.75, IRON, .04)
        w.panel(s, .1, width, 2.5, warm("5a4a33"), .07)
        if m.detail:
            for k in (-.5, 0, .5):
                w.panel(s + k * width, .1, .07, 2.5, IRON, .1)
    for x in (-8.0, 8.0):
        w.panel(x + 10.2, 1.0, 1.3, 1.5, IRON, .04)
        w.panel(x + 10.2, 1.1, 1.1, 1.3, LAMP, .07)
    if m.detail:
        for z in (3.3, 4.4):
            w.panel(w.length / 2, z, w.length, .04, JOINT, .02)
    for x in (-3.94, 0, 3.94):
        m.light(x, 2.4, 4.6, 5.0, "ffc27a")
    # One tiled slope up to the rear parapet.
    y0, y1, z0, z1 = .05, 7.6, 7.58, 10.33
    m.quad((-10.1, y0, z0), (10.4, y0, z0), (10.4, y1, z1), (-10.1, y1, z1), TILE)
    m.quad((-10.1, face, z0 - .12), (10.4, face, z0 - .12), (10.4, y0, z0 - .12), (-10.1, y0, z0 - .12), SOFFIT)
    m.quad((-10.1, y0, z0 - .12), (10.4, y0, z0 - .12), (10.4, y0, z0), (-10.1, y0, z0), RIB)
    n = 38 if m.detail else 0
    for i in range(n):
        x = -9.85 + 20.0 * i / (n - 1)
        ring = [(x - .13, 0), (x, .13), (x + .13, 0)]
        for (a, h), (b, k) in zip(ring, ring[1:]):
            m.quad((a, y0 - .05, z0 + h), (b, y0 - .05, z0 + k), (b, y1, z1 + k), (a, y1, z1 + h), TILE)
        m.tri((x - .13, y0 - .05, z0), (x + .13, y0 - .05, z0), (x, y0 - .05, z0 + .13), RIB)
    slab(m, -10.1, 7.6, 10.4, 8.6, 0, 11.45, OCHRE, top=STONE)


def hall(m):
    """Plain lobby block, taller auditorium and stage house."""
    front = [(-7.7, 8.6), (28.8, 8.6), (28.8, 30.4), (-7.6, 30.4)]
    m.prism(front, 0, 4.6, PLAIN, cap=ROOF)
    for a, b, c, d, h in ((28.3, 8.6, 28.8, 30.4, 6.8), (11.6, 8.6, 28.3, 9.1, 7.25),
                          (-7.7, 14.8, -7.2, 30.4, 5.65)):
        slab(m, a, b, c, d, 4.6, h, PLAIN, top=STONE)
    slab(m, -7.7, 8.6, .4, 14.8, 4.6, 6.35, PLAIN, top=ROOF)
    slab(m, 1.0, 22.8, 19.2, 30.4, 4.6, 8.38, PLAIN, top=ROOF)
    slab(m, 0, 28.3, 15.8, 30.4, 4.6, 10.35, PLAIN, top=ROOF)
    slab(m, 2.8, 21.6, 6.5, 28.3, 4.6, 10.2, PLAIN, top=DECK)
    slab(m, 3.2, 8.6, 5.3, 16.8, 4.6, 8.3, DUCT)
    slab(m, 4.3, 16.8, 6.7, 21.6, 4.6, 8.3, DUCT)
    for x0, y0, x1, y1, h in PLANT:
        slab(m, x0, y0, x1, y1, 4.6, h, DUCT)
    # Auditorium. Its east side curves in toward the stage.
    edge = [(-7.6, 31.2), (-6.8, 36.2), (-5.4, 40.7), (-3.6, 45.2), (-1.6, 48.2), (-1.3, 50.0)]
    ring = [(27.8, 30.4), (27.8, 53.1), (-1.3, 53.1)] + edge[::-1] + [(-7.6, 30.4)]
    m.prism(ring, 0, 11.5, PLAIN, cap=False)
    inner = [(27.4, 30.8), (27.4, 52.7), (-.9, 52.7), (-.9, 50.0), (-1.2, 48.4), (-3.2, 45.4), (-5.0, 40.9),
             (-6.4, 36.3), (-7.2, 31.2), (-7.2, 30.8)]
    m.cap(ring, 11.5, STONE, [inner[::-1]])
    for a, b in zip(inner, inner[1:] + inner[:1]):
        m.quad((*b, 10.9), (*a, 10.9), (*a, 11.5), (*b, 11.5), PLAIN)
    m.cap(inner, 10.9, ROOF)
    # Bowed steel trusses stand above the roof and carry it.
    bow = [(30.8, 11.3), (33.9, 12.75), (37.2, 13.45), (41, 13.5)]
    for x in (-3.5, 1.7, 6.7, 13.6, 18.8, 23.7):
        path = bow + ([(44.0, 12.7), (47.5, 11.2)] if x in (-3.5, 23.7) else [(44.6, 12.6)])
        if x == -3.5:
            path = path[:4]
        if m.detail:
            m.rail([(x, y, z) for y, z in path], .13, "c9c7bf", 4)
            for y, z in path[1:4]:
                m.beam((x, y, 10.9), (x, y, z), .09, "c9c7bf", 4)
        else:
            m.rail([(x, y, z) for y, z in path], .16, "c9c7bf", 3)
    for y, z in bow[1:]:
        m.beam((-3.5, y, z - .1), (23.7, y, z - .1), .11, "c9c7bf", 4 if m.detail else 3)
    # Raised roof that climbs to the stage.
    a, b = 1.6, 19.1
    m.quad((a, 43.6, 10.95), (b, 43.6, 10.95), (b, 49.7, 13.55), (a, 49.7, 13.55), ROOF)
    m.quad((a, 49.7, 13.55), (b, 49.7, 13.55), (b, 51.7, 13.6), (a, 51.7, 13.6), ROOF)
    for x in (a, b):
        p = [(x, 43.6, 10.9), (x, 51.7, 10.9), (x, 51.7, 13.6), (x, 49.7, 13.55)]
        m.quad(*(p if x == b else p[::-1]), PLAIN)
    # Stage house.
    slab(m, -1.3, 51.7, 22.1, 61.9, 0, 16.25, PLAIN, top=ROOF)
    for p in ((-1.3, 51.7, 22.1, 52.1), (-1.3, 61.5, 22.1, 61.9), (-1.3, 52.1, -.9, 61.5), (21.7, 52.1, 22.1, 61.5)):
        slab(m, *p, 16.25, 16.92, PLAIN, top=STONE)
    for x, y in ((16, 55.5), (11.8, 57), (6.7, 57)):
        m.box(x, y, 16.25, 2.2, 1.9, 1.5, STEEL, bottom=False)
        if m.detail:
            m.column(x, y, 17.75, .7, .12, "5f666a", 10)
    slab(m, 27.8, 37.5, 30.8, 52.5, 0, 1.7, PLAIN, top=DECK)
    if m.detail:                               # construction joints and exit doors
        for a, b, zs in (((28.8, 8.6), (28.8, 30.4), (3.4,)), ((27.8, 30.4), (27.8, 53.1), (4, 7.8)),
                         ((22.1, 53.1), (22.1, 61.9), (4, 8, 12)), ((22.1, 61.9), (-1.3, 61.9), (4, 8, 12))):
            w = m.wall(a, b)
            for z in zs:
                w.panel(w.length / 2, z, w.length, .1, "b6a07b", .03)
            for i in range(1, int(w.length // 5)):
                w.panel(w.length * i / (w.length // 5), 0, .3, zs[-1] + 1.2, "bfa882", .02)
    w = m.wall((28.8, 8.6), (28.8, 30.4))
    for s, lit in ((5, 0), (14, 1)):
        w.panel(s, 0, 2, 2.3, "5d5247", .05)
        w.panel(s, 2.6, .5, .25, LAMP if lit else PANE, .07)


def gate(m):
    """Iron fence across the forecourt with a gilded crest."""
    y, a, b = -43.0, -1.7, 10.2
    for z in (.2, 1.35, 2.15):
        m.beam((a, y, z), (b, y, z), .05, IRON, 4)
    for i in range(5):
        x = a + (b - a) * i / 4
        m.box(x, y, 0, .28, .28, 2.35, IRON, bottom=False)
    n = 48 if m.detail else 8
    for i in range(1, n):
        x = a + (b - a) * i / n
        r = .02 if m.detail else .035
        m.quad((x - r, y, .2), (x + r, y, .2), (x + r, y, 2.15), (x - r, y, 2.15), IRON)
        m.quad((x + r, y, .2), (x - r, y, .2), (x - r, y, 2.15), (x + r, y, 2.15), IRON)
    if m.detail:
        for i in range(16):
            x = a + (b - a) * (i + .5) / 16
            for t in (-.8, 0, .8):
                m.beam((x, y, 2.2), (x + .3 * sin(t), y, 2.2 + .5 * cos(t)), .02, GOLD, 3)
    m.beam((a, y, 2.45), (b, y, 2.45), .035, GOLD, 4 if m.detail else 3)


def build(m):
    court(m)
    shops(m)
    blade(m)
    gate(m)
    side_walls(m)
    portico(m)
    hall(m)
