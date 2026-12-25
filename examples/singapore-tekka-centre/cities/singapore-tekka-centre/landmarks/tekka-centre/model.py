"""Tekka Centre, Block 665 Buffalo Road, in its 2023 colours.

Local +X runs south-east along Buffalo Road to Serangoon Road, +Y faces
Buffalo Road and -Y faces Bukit Timah Road. The halls follow two approximate,
machine-inferred footprints. Heights, the low link and the Serangoon Road
gateway are estimates. Blocks 661 to 664 stand apart and are left to the map.
"""
from math import cos, pi, sin

from art import glass, metal, pavers, warm

LINK = [(-17.9, -.3), (1, -.3), (1, -10.8), (6.7, -10.8), (6.7, -17.9), (10.3, -17.9), (38, 3.5),
        (38, 21.6), (30.1, 21.6), (30.1, 13.2), (19.9, 13.2), (19.9, 4.2), (4.2, 4.2), (4.2, 7.2),
        (-3.5, 7.2), (-3.5, 13.4), (-6, 13.4), (-6, 28), (-17.9, 28)]
NORTH = [(-83.6, 28.3), (-17.9, 28.3), (-17.9, 57.7), (-83.6, 57.7)]
WEST = [(-94, 5), (-82, 5), (-75.8, 20), (-75.8, 28.3), (-83.6, 28.3), (-83.6, 46.3), (-86.2, 46.3), (-86.2, 17)]
SPINE = [(-55.8, 16.9), (-38.6, 16.9), (-38.6, -.3), (-17.9, -.3), (-17.9, 28.3), (-55.8, 28.3)]
SOUTH = [(-37.7, -29.7), (-7.5, -29.7), (-7.5, -32.2), (10.3, -32.2), (10.3, -17.9), (6.7, -17.9),
         (6.7, -10.8), (1, -10.8), (1, -.3), (-37.7, -.3)]
CORNER = [(-47.9, -29.7), (-37.7, -29.7), (-37.7, -18.6), (-47.9, -18.6)]
EAST = [(-6, 13.4), (-3.5, 13.4), (-3.5, 7.2), (4.2, 7.2), (4.2, 4.2), (19.9, 4.2), (19.9, 13.2),
        (30.1, 13.2), (30.1, 41.6), (16.4, 41.6), (16.4, 28), (-6, 28)]
GATE = [(38, 3.5), (49, 3.5), (49, 22), (38, 22)]

PLACE = dict(
    name="Tekka Centre",
    at=[103.8507, 1.30595],
    angle=-38.2,
    group="attraction",
    view=[-30, 18, 5, 18.5, 57, 232],
    detail=60,
    replace=[NORTH, WEST, SPINE, SOUTH, CORNER, EAST, LINK, GATE],
    lot=dict(ground=[(-43.5, -17.5), (-49.0, -17.5), (-49.0, -30.8), (-8.6, -30.8), (-8.6, -33.3), (11.4, -33.3), (11.4, -18.4),
                     (38.4, 2.4), (54.6, 2.6), (54.6, 23.0), (36.9, 23.1), (36.9, 22.7), (31.2, 22.7), (31.2, 42.7),
                     (15.3, 42.7), (15.3, 29.1), (-16.8, 29.1), (-16.8, 58.8), (-84.7, 58.8), (-84.7, 47.4), (-87.3, 47.4),
                     (-87.3, 17.3), (-96.0, 3.9), (-81.3, 3.9), (-74.7, 19.8), (-74.7, 27.2), (-56.9, 27.2), (-56.9, 15.8),
                     (-39.7, 15.8), (-39.7, -1.4), (-38.8, -1.4), (-38.8, -7.2), (-43.5, -7.2)],
             surface="plaza"),
)

PURPLE, SHADE = "a98bc6", "8d70a9"
PALE, WHITE, CONCRETE = "d9cfdb", "ece9e6", "bdb8b5"
YELLOW, RED, GREEN, ORANGE = "eab92e", "d9574a", "86b13f", "ec8447"
OLIVE, BLUE = "b9b04a", "2466b8"
ROOF, ROOF2 = "aaa7a5", "b5b1ac"
SLAT, VOID = metal("b5b6ba"), glass("353c45")
LAMP = warm("49474a")
TILE = pavers("a9654f")
HUES = (YELLOW, RED, GREEN, ORANGE)


def inset(ring, d):
    """Offset a counterclockwise outline inwards, with mitred corners."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i - 1], ring[(i + 1) % len(ring)]
        u, v = x - a, y - b
        p, q = c - x, e - y
        k, l = (u * u + v * v) ** .5, (p * p + q * q) ** .5
        n1, n2 = (-v / k, u / k), (-q / l, p / l)
        s = d / (1 + n1[0] * n2[0] + n1[1] * n2[1])
        out.append((x + s * (n1[0] + n2[0]), y + s * (n1[1] + n2[1])))
    return out


def mass(m, ring, top, wall, cope=SHADE, roof=ROOF, z=0, rim=.75):
    """Walls, a parapet with a coping, and a roof set behind it."""
    inner = inset(ring, .35)
    m.sides(ring, z, ring, top, wall)
    m.sides(ring, top, inner, top, cope)
    m.sides(inner[::-1], top - rim, inner[::-1], top, PALE)
    m.cap(inner, top - rim, roof)


def dashes(m, w, marks):
    """Short painted bars scattered over the purple walls."""
    for s, z, width, hue in marks:
        w.panel(s, z, width, .3, hue, .06)


def louvre(m, w, s, z, width, h, out=.1, step=.42):
    w.panel(s, z, width, h, "4c4a55", out)
    if m.detail:
        for i in range(int(h / step)):
            q = z + .08 + i * step
            m.quad(w.pt(s - width / 2, q, out + .22), w.pt(s + width / 2, q, out + .22),
                   w.pt(s + width / 2, q + step * .62, out + .04), w.pt(s - width / 2, q + step * .62, out + .04), SLAT)
    else:
        for i in range(3):
            w.panel(s, z + h * (i + .22) / 3, width, h * .19, SLAT, out + .06)


def awning(m, w, a, b, high, low, out, tint, t=.12):
    """A thin sloping sunshade with real thickness."""
    m.quad(w.pt(a, low, out), w.pt(b, low, out), w.pt(b, high, .06), w.pt(a, high, .06), tint)
    m.quad(w.pt(a, high - t, .06), w.pt(b, high - t, .06), w.pt(b, low - t, out), w.pt(a, low - t, out), "8a8b92")
    m.quad(w.pt(a, low - t, out), w.pt(b, low - t, out), w.pt(b, low, out), w.pt(a, low, out), WHITE)
    for s, flip in ((a, False), (b, True)):
        e = [w.pt(s, high - t, .06), w.pt(s, low - t, out), w.pt(s, low, out), w.pt(s, high, .06)]
        m.quad(*(e[::-1] if flip else e), WHITE)


def bays(m, w, a, b, n, top, lit, fascia=PURPLE):
    """Open market bays between painted columns, with louvred sunshades."""
    mid, wide, pitch = (a + b) / 2, b - a, (b - a) / n
    head = top - 1.9
    w.panel(mid, .1, wide, head - .1, VOID, .05)
    for i in range(n):
        s = a + pitch * (i + .5)
        # A few stalls keep their lights on, on alternating floors.
        if i in lit:
            w.panel(s, 1.5, pitch * .46, 1.3, LAMP, .1)
        if (i + 2) % n in lit:
            w.panel(s + pitch * .12, 7.15, pitch * .4, 1.05, LAMP, .1)
    w.box(mid, 5.0, wide, .5, .75, PALE, .25)
    w.box(mid, 5.75, wide, .16, .95, SLAT, .42)
    if m.detail:
        for z in (5.95, 6.2, 6.45):
            w.panel(mid, z, wide, .05, "777a82", .52)
        w.box(mid, .1, wide, .08, .9, metal("6f7077"), .3)
    # Sloping canopy over the pavement, and the angled shade under the roof.
    for z, drop, out, tint in ((4.95, .55, 1.15, SLAT), (head - .1, .95, 1.0, SLAT)):
        awning(m, w, a, b, z, z - drop, out, tint)
        if m.detail:
            for k in range(1, 4):
                t = k / 4
                m.beam(w.pt(a, z - drop * t + .04, .1 + (out - .1) * t),
                       w.pt(b, z - drop * t + .04, .1 + (out - .1) * t), .035, "73757c", 3)
    for i in range(n + 1):
        w.box(a + pitch * i, 0, .62, .8, head, HUES[i % 4], .4)
    w.box(mid, head, wide + .6, .9, 1.9, fascia, .45, SHADE)


def sign(m, w, s, z):
    """The blank sign board: three rows beside one tall panel."""
    w.box(s, z, 6.1, .14, 3.5, SHADE, .1)
    for i in range(3):
        w.panel(s - .75, z + .14 + i * 1.12, 4.3, .98, PURPLE, .2)
    w.panel(s + 2.25, z + .14, 1.3, 3.22, PURPLE, .2)


def windows(m, w, a, b, n, z, h, lit=()):
    pitch = (b - a) / n
    for i in range(n):
        s = a + pitch * (i + .5)
        w.panel(s, z, pitch * .72, h, LAMP if i in lit else VOID, .06)
        if m.detail:
            w.panel(s, z + h * .62, pitch * .72, .07, PALE, .09)
            w.box(s, z - .15, pitch * .78, .3, .13, PALE)


def monitor(m, x, y, w, d, z, h, along=True):
    """A low rooflight with louvred sides."""
    m.box(x, y, z, w, d, h, SLAT, top=False, bottom=False)
    m.box(x, y, z + h, w + .8, d + .8, .18, "c4c1bd")
    if m.detail:
        k = int((w if along else d) / 4)
        for i in range(1, k):
            t = (i / k - .5)
            px, py = (x + w * t, y) if along else (x, y + d * t)
            m.box(px, py, z, .16 if along else w + .1, d + .1 if along else .16, h, CONCRETE, top=False, bottom=False)


def north(m):
    mass(m, NORTH, 11.3, PURPLE)
    w = m.wall(NORTH[2], NORTH[3])               # Buffalo Road
    bays(m, w, 7.6, 60.2, 9, 11.3, (0, 3, 4, 7))
    dashes(m, w, [(2.6, 9.7, 3, YELLOW), (4.9, 7.4, 3.2, ORANGE), (2.4, 5.2, 2.8, GREEN), (4.6, 2.9, 3, RED),
                  (63, 8.7, 3, GREEN), (62.8, 4.1, 3.2, YELLOW)])
    w = m.wall(NORTH[1], NORTH[2])               # beside the service lane
    w.panel(13.5, 0, 26, 8.4, YELLOW, .05)
    w.panel(13.5, 0, 26, 1.1, "b98d2c", .08)
    windows(m, w, 2, 22, 6, 5.9, 1.2, (1, 4))
    awning(m, w, .5, 26.5, 9.1, 8.3, 1.7, SLAT)
    w = m.wall(NORTH[3], NORTH[0])
    louvre(m, w, 6.2, 5.6, 7.6, 3.2)
    dashes(m, w, [(3, 9.9, 3, RED), (8.4, 4.3, 3.4, YELLOW)])
    w = m.wall((-75.8, 28.3), (-55.8, 28.3))
    bays(m, w, 1, 19, 3, 11.3, (1,))
    for y in (36.5, 48.5):
        monitor(m, -51, y, 50, 3.4, 10.55, 1.25)
    for x, y, a, b, h in ((-23, 53.2, 3, 2.6, 1.7), (-22.6, 42.5, 2.4, 4.2, 1.4), (-80, 42.5, 2.6, 5, 1.5)):
        m.box(x, y, 10.55, a, b, h, metal("a4a8ab"), bottom=False)


def west(m):
    mass(m, WEST, 10.4, PALE)
    w = m.wall(WEST[1], WEST[2])
    w.panel(8.1, 4.6, 14.6, 1.1, PURPLE, .06)
    windows(m, w, 1, 15.2, 4, 1.2, 2.2, (2,))
    windows(m, w, 1, 15.2, 4, 6.3, 1.7, (0,))
    w = m.wall(WEST[0], WEST[1])
    louvre(m, w, 6, 5.8, 8, 2.8)
    windows(m, m.wall(WEST[7], WEST[0]), 1, 13, 4, 6.3, 1.7, (1,))
    m.box(-82.2, 14, 9.65, 3.4, 2.6, 1.5, metal("a4a8ab"), bottom=False)


def spine(m):
    mass(m, SPINE, 10.8, PALE, roof=ROOF2)
    w = m.wall(SPINE[0], SPINE[1])
    bays(m, w, .6, 16.4, 3, 10.8, (0,), PALE)
    w = m.wall(SPINE[1], SPINE[2])
    windows(m, w, 1.5, 15.5, 4, 6.3, 1.7, (2,))
    windows(m, w, 1.5, 15.5, 4, 1.5, 2, (0,))
    monitor(m, -28.4, 12.5, 4.6, 21, 10.05, 1.35, False)
    for x, y in ((-49, 22.5), (-43.5, 22.5)):
        m.box(x, y, 10.05, 3, 2.4, 1.4, metal("a4a8ab"), bottom=False)
        if m.detail:
            m.column(x, y, 11.45, .8, .16, "6c7074", 10)


def south(m):
    mass(m, SOUTH, 11.5, PURPLE)
    bays(m, m.wall(SOUTH[0], SOUTH[1]), .7, 29.6, 5, 11.5, (0, 2))
    w = m.wall(SOUTH[2], SOUTH[3])
    louvre(m, w, 5.2, 5.7, 7.4, 3)
    louvre(m, w, 5.2, 1.3, 7.4, 2.6)
    dashes(m, w, [(12.4, 9.9, 4, YELLOW), (15.1, 7.7, 3.4, ORANGE), (11.6, 5.1, 3.6, GREEN), (14.8, 2.6, 4, RED)])
    w = m.wall(SOUTH[3], SOUTH[4])
    windows(m, w, 1.2, 13, 4, 6.2, 1.8, (1,))
    windows(m, w, 1.2, 13, 4, 1.6, 2, (3,))
    monitor(m, -16, -15.6, 42, 3.6, 10.75, 1.25)
    monitor(m, -19, -6.4, 32, 3, 10.75, 1.1)
    for x, y, a, b in ((-31, -24.5, 2.8, 2.2), (-26.6, -24.5, 2.8, 2.2), (3.4, -26.6, 4.2, 3), (4, -22, 3, 2.4)):
        m.box(x, y, 10.75, a, b, 1.5, metal("a4a8ab"), bottom=False)


def corner(m):
    """The tall louvred box carrying the west sign, over a set-back base."""
    x0, y0, x1, y1 = -47.9, -29.7, -37.7, -18.6
    mass(m, CORNER, 14.2, PURPLE, z=4.5)
    m.quad((x0, y1, 4.5), (x1, y1, 4.5), (x1, y0, 4.5), (x0, y0, 4.5), WHITE)
    base = [(-45.6, y0 + .3), (x1, y0 + .3), (x1, -21.2), (-45.6, -21.2)]
    m.prism(base, 0, 4.5, SHADE, cap=False)
    m.box(-47.4, -19.1, 0, .8, .8, 4.5, ORANGE, top=False)
    m.box(-47.4, -29.2, 0, .8, .8, 4.5, YELLOW, top=False)
    w = m.wall((-45.6, -21.2), (-45.6, y0 + .3))
    w.panel(4, .1, 3.4, 3, LAMP, .06)
    w = m.wall((x0, y1), (x0, y0))
    louvre(m, w, 2.35, 7.4, 3.9, 4.6)
    sign(m, w, 7.7, 8.4)
    dashes(m, w, [(8.6, 12.9, 4, YELLOW), (2.8, 12.5, 3, RED), (3.2, 6.2, 3.8, ORANGE), (8.2, 5.7, 3.4, GREEN)])
    w = m.wall((x1, y1), (x0, y1))
    louvre(m, w, 6.8, 7.4, 5.4, 4.6)
    dashes(m, w, [(2, 12.6, 3, GREEN), (3, 6, 3.4, YELLOW)])
    w = m.wall((x0, y0), (x1, y0))
    louvre(m, w, 5.1, 6.2, 7.4, 5.4)
    # Rounded food-hall balcony in the entrance recess.
    n, r, cx, cy = (14 if m.detail else 8), 4.6, x1, -12.7
    arc = [(cx + r * cos(pi / 2 + pi * i / n), cy + r * sin(pi / 2 + pi * i / n)) for i in range(n + 1)]
    for z, top, tint in ((4.4, 6.3, OLIVE), (6.3, 8.2, VOID), (8.2, 10.9, OLIVE)):
        for i, (p, q) in enumerate(zip(arc, arc[1:])):
            hue = LAMP if tint is VOID and i * 7 // n in (1, 4) else tint
            m.quad((*p, z), (*q, z), (*q, top), (*p, top), hue)
    m.cap(arc, 10.9, ROOF2)
    m.quad((x1, -17.3, 4.4), (x1, -8.1, 4.4), (x1, -8.1, 4.38), (x1, -17.3, 4.38), OLIVE)
    m.sides(arc, 0, arc, 0.05, TILE)
    under = [(x, y) for x, y in arc][::-1]
    for i in range(1, n):
        m.tri((*under[0], 4.4), (*under[i], 4.4), (*under[i + 1], 4.4), WHITE)
    w = m.wall((x1, -8.1), (x1, -17.3))
    w.panel(4.6, .1, 7.6, 3.2, VOID, .05)
    w.panel(3, .4, 2.2, 2.2, LAMP, .09)
    m.box(-41.4, -12.7, 0, .6, .6, 4.4, GREEN, top=False, bottom=False)


def east(m):
    mass(m, EAST, 11.0, PALE, roof=ROOF2)
    w = m.wall(EAST[10], EAST[11])               # the coloured wall closing the lane
    w.panel(11.2, 5.4, 22.2, 3.6, YELLOW, .05)
    w.panel(11.2, 9.0, 22.2, 1.2, RED, .05)
    windows(m, w, 1, 21.4, 6, 6.2, 1.5, (0, 3))
    w.panel(16, .1, 11, 4.2, VOID, .06)
    w.panel(18, .8, 3, 2, LAMP, .1)
    w = m.wall(EAST[9], EAST[10])
    windows(m, w, 1, 12.6, 4, 6.2, 1.7, (2,))
    w = m.wall(EAST[7], EAST[8])
    w.panel(14.2, 4.6, 28, 1.1, PURPLE, .06)
    windows(m, w, 9, 27.6, 6, 6.3, 1.8, (1, 4))
    windows(m, w, 9, 27.6, 6, 1.4, 2.2, (0,))
    monitor(m, 5.4, 20.5, 17, 3.4, 10.25, 1.3)
    monitor(m, 23.2, 27, 3.4, 20, 10.25, 1.3, False)
    m.box(10.5, 9.4, 10.25, 3.4, 2.6, 1.7, metal("a4a8ab"), bottom=False)


def link(m):
    """Lower estimated deck between the halls."""
    mass(m, LINK, 7.4, PALE, CONCRETE, "a29c97")
    w = m.wall(LINK[17], LINK[18])               # end of the lane
    w.panel(5.95, .1, 9.6, 4.3, VOID, .06)
    w.panel(4, .8, 3, 1.8, LAMP, .1)
    w.panel(5.95, 5, 11.6, 1.7, GREEN, .05)
    w = m.wall(LINK[5], LINK[6])                 # behind Block 663
    w.panel(w.length / 2, 5.1, w.length - 2, 1.2, PURPLE, .06)
    windows(m, w, 2, w.length - 2, 8, 1.6, 2, (2, 6))
    for x, y in ((-12, 6), (-12, 16), (12, -6), (24, 4)):
        m.box(x, y, 6.65, 2.8, 2, 1.4, metal("a4a8ab"), bottom=False)


def gate(m):
    """The Serangoon Road entrance: a tall sign wall beside an open portal."""
    tall = [(38, 3.5), (49, 3.5), (49, 12.4), (38, 12.4)]
    mass(m, tall, 14.2, PURPLE)
    w = m.wall(tall[1], tall[2])
    louvre(m, w, 2.2, 8.8, 3.6, 3.5)
    louvre(m, w, 2.2, 4.3, 3.6, 2.8)
    w.box(6.35, 8.9, 4.3, .14, 2.9, SHADE, .1)
    for i in range(3):
        w.panel(5.85, 9.02 + i * .92, 3, .8, PURPLE, .2)
    w.panel(7.9, 9.02, .9, 2.64, PURPLE, .2)
    dashes(m, w, [(6.5, 13.0, 4.4, YELLOW), (2, 12.7, 2.4, RED), (5.6, 12.2, 2.6, ORANGE), (2.6, 7.6, 3.2, GREEN),
                  (6.8, 7.9, 3.2, "d6c94c"), (6.4, 6, 4.2, RED), (5.2, 3.6, 2, ORANGE), (7, 1.7, 3.2, YELLOW)])
    # Portal frame, open below, with a beamed ceiling.
    top = [(38, 12.4), (49, 12.4), (49, 22), (38, 22)]
    mass(m, top, 11.3, PURPLE, z=8.2)
    m.quad((38, 22, 8.2), (49, 22, 8.2), (49, 12.4, 8.2), (38, 12.4, 8.2), "f1e6c8")
    if m.detail:
        for i in range(6):
            m.box(43.5, 13.6 + i * 1.4, 7.9, 10.8, .2, .3, GREEN if i % 2 else WHITE, top=False)
    m.box(43.5, 21.4, 0, 11, 1.2, 8.2, PURPLE, top=False, bottom=False)
    dashes(m, m.wall(top[1], top[2]), [(1.6, 10.7, 2.6, GREEN), (3.6, 9.7, 3.6, YELLOW), (7.6, 9.9, 2.8, "d6c94c"),
                                       (6.6, 8.35, 3.2, ORANGE), (1.2, 8.5, 2, RED)])
    m.box(39.4, 16.6, 0, 2.8, 8.4, 1.5, TILE, bottom=False)
    for i in range(5 if m.detail else 2):
        k = 5 if m.detail else 2
        h = 1.5 * (k - i) / (k + 1)
        m.box(40.8 + 2.4 * (i + .5) / k, 16.6, 0, 2.4 / k, 8.4, h, TILE, bottom=False)
    w = m.wall((38.06, 12.4), (38.06, 20.8))
    w.panel(4.2, 1.5, 8.4, 6.7, "e6dcc4", .05)
    for s, z, a, h in ((2.1, 1.7, 2.6, 2.1), (6.1, 1.7, 2.8, 2.1), (4.4, 5.6, 5.2, 1.3)):
        w.panel(s, z, a, h, warm("7b6a55"), .1)
    m.box(38.8, 16.6, 4.6, 1.5, 8.4, .8, WHITE)
    # Rounded balcony and two blue drum canopies.
    n = 12 if m.detail else 7
    c = [(46.2 + 2.3 * cos(pi * i / n), 12.4 + 2.3 * sin(pi * i / n)) for i in range(n + 1)]
    m.prism(c, 5.2, 6.7, PURPLE, WHITE, bottom=True)
    k = 24 if m.detail else 14
    for x, y, z, r in ((49.7, 15.4, 4.1, 3.5), (50.6, 19.9, 5.15, 2.5)):
        m.column(x, y, z, r, .85, BLUE, k, cap="8f9aa8")
        ring = [(x + r * cos(2 * pi * i / k), y + r * sin(2 * pi * i / k)) for i in range(k)]
        for p, q in zip(ring, ring[1:] + ring[:1]):
            m.tri((x, y, z), (*q, z), (*p, z), WHITE)
        m.column(x + r * .35, y, 0, .2, z, WHITE, 8, cap=False)
    m.light(47, 16.6, 5.2, 7, "ffd49a")


def build(m):
    north(m)
    west(m)
    spine(m)
    south(m)
    corner(m)
    east(m)
    link(m)
    gate(m)
