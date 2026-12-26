"""Sri Srinivasa Perumal Temple, Singapore: entrance tower, prayer hall, sanctum.

The origin is the middle of the long plan. The entrance and Serangoon Road are
on the negative Y side, which faces east. Colour blocks on the tower stand in
for its figures. No statue, emblem or lettering is reproduced.
"""
from math import cos, pi, sin

from art import brass, circle, glass, pavers, rectangle, warm

PLACE = dict(
    name="Sri Srinivasa Perumal Temple",
    at=[103.85605848, 1.31320563],
    angle=87.76,
    group="attraction",
    view=[0, -13, 8, 19.75, 62, -58],
    detail=60,
    replace=[[-6.2, -23.05, 6.2, 23.05]],
    lot=dict(ground=[[-15, -15], [-6.5, -24.2], [-3, -27.6], [3, -27.6], [9, -25.5],
                     [19, -18.5], [19, -13], [7.4, -13], [7.4, 24.2], [-7.4, 24.2],
                     [-7.4, -11], [-15, -11]], surface="plaza"),
)

BLUE, BLUE_DARK, BLUE_LIGHT = "6e8ba0", "536f86", "87a2b4"
WHITE, SILVER, GREY = "eceeec", "cfd4d5", "5c666c"
RED, CREAM = "c2353b", "f1ece1"
PINK, TEAL, OCHRE, LILAC = "d98f7f", "4d9490", "dcab66", "8f86a8"
SKIN, GREEN, SKY = "e0b28c", "5f9c6c", "77aecb"
BLOCKS = (SKIN, TEAL, "c9606a", OCHRE, SKY, GREEN, SKIN, LILAC)
GOLD = brass("dfae45")
DARK = glass("26303a")
GLOW = warm("4c4034")
FLOOR = pavers("a77f6c")

TOWER_Y = -18.95                     # middle of the entrance tower
# bottom, top, half width, half depth of five receding storeys
TIERS = [(8.25, 10.55, 4.95, 3.45), (10.55, 12.6, 4.3, 2.98), (12.6, 14.4, 3.68, 2.52),
         (14.4, 15.95, 3.1, 2.1), (15.95, 17.25, 2.56, 1.7)]


def extrude(m, x0, x1, profile, tint, ends=None):
    """A solid along X. The profile is (y, z), counterclockwise from +X."""
    for (a, b), (c, d) in zip(profile, profile[1:] + profile[:1]):
        m.quad((x0, a, b), (x0, c, d), (x1, c, d), (x1, a, b), tint)
    a = profile[0]
    for b, c in zip(profile[1:], profile[2:]):
        m.tri((x1, *a), (x1, *b), (x1, *c), ends or tint)
        m.tri((x0, *a), (x0, *c), (x0, *b), ends or tint)


def slab(m, x, y, z, w, d, h, tint, flare=0.0, top=None, bottom=True):
    """A cornice whose upper edge can draw in."""
    m.prism(rectangle(x, y, w, d), z, z + h, tint, top or tint,
            rectangle(x, y, w - 2 * flare, d - 2 * flare), bottom=bottom)


def kalasam(m, x, y, z, h, n=8):
    r = h * .27
    m.lathe(x, y, [(r * .55, z), (r, z + h * .25), (r * .85, z + h * .45), (r * .35, z + h * .58),
                   (r * .5, z + h * .68), (0, z + h)] if m.detail else
            [(r, z), (r, z + h * .45), (0, z + h)], GOLD, n if m.detail else 5)


def storey(m, i, z, top, w, d):
    h, y = top - z, TOWER_Y
    core = ("456f7d", "4d8285", "46707f", "4d8285", "46707f")[i]
    m.box(0, y, z, 2 * w - .7, 2 * d - .7, h, core, bottom=False)
    # Two painted cornices give each storey its double shadow line.
    slab(m, 0, y, z, 2 * w, 2 * d, .16, LILAC, bottom=False)
    slab(m, 0, y, z + h * .56, 2 * w - .12, 2 * d - .12, .2, PINK, .1, SKY)
    slab(m, 0, y, z + h * .82, 2 * w - .72, 2 * d - .72, .16, OCHRE, .06, TEAL)
    ring = rectangle(0, y, 2 * w - .7, 2 * d - .7)
    for k, wall in enumerate(m.walls(ring)):
        wide = wall.length
        count = (10, 10, 8, 8, 6)[i] if k % 2 == 0 else (6, 6, 4, 4, 4)[i]
        gap = wide * .19 if k % 2 == 0 else wide * .13
        side = (wide - gap) / count
        for j in range(count):
            s = (j + .5) * side + (gap if j >= count // 2 else 0)
            tint = BLOCKS[(j * 3 + i * 5 + k * 2 + j // 2) % len(BLOCKS)]
            seat = BLOCKS[(j * 5 + i + k * 3 + 1) % len(BLOCKS)]
            if m.detail:
                wall.box(s, z + .16, side * .46, .22, h * .34, tint, .14)
                wall.box(s, z + .16 + h * .34, side * .27, .17, h * .1, SKIN, .14)
                if j % 2 == i % 2:
                    wall.box(s, z + h * .56 + .2, side * .74, .32, h * .22, seat, .17)
                    wall.box(s, z + h * .78 + .2, side * .4, .22, h * .1, OCHRE, .15)
            else:
                wall.panel(s, z + .16, side * .56, h * .4, tint, .1)
                if j % 2 == i % 2:
                    wall.panel(s, z + h * .56 + .2, side * .7, h * .24, seat, .1)
        # The central bay steps forward with a dark opening on front and back.
        mid = wide / 2
        m.box(*wall.xy(mid, .14), z + .16, gap * .98, .3, h * .42, TEAL if i % 2 else SKY,
              wall.angle, bottom=False)
        if k % 2 == 0:
            wall.panel(mid, z + .2, gap * .5, h * .36, GLOW if i in (0, 2, 3) and k == 0 else DARK, .31)
            if m.detail:
                for e in (-1, 1):
                    wall.box(mid + e * gap * .33, z + .16, gap * .1, .12, h * .4, OCHRE, .33)
        if m.detail:
            wall.box(mid, z + h * .56 + .2, gap * 1.35, .42, h * .2, PINK, .2)
            wall.box(mid, z + h * .76 + .2, gap * .8, .3, h * .12, SKY, .2)
    # Corner shrines keep the stepped outline at both detail levels.
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, yy = sx * (w - .42), y + sy * (d - .42)
            slab(m, x, yy, z + h * .56 + .2, .76, .76, h * .25, GREEN if i % 2 else PINK, .1, bottom=False)
            if m.detail:
                m.dome(x, yy, z + h * .81 + .2, .3, h * .16, OCHRE, 6, 2)


def barrel(m):
    y = TOWER_Y
    m.box(0, y, 17.25, 4.35, 2.75, .22, LILAC)
    profile = [(y - 1.05, 17.47), (y + 1.05, 17.47), (y + 1.3, 17.95), (y + 1.12, 18.5),
               (y + .62, 18.95), (y, 19.12), (y - .62, 18.95), (y - 1.12, 18.5), (y - 1.3, 17.95)]
    extrude(m, -2.0, 2.0, profile, "b9756f", "5b8db0")
    if m.detail:
        for i in range(9):
            x = -1.72 + i * .43
            extrude(m, x - .07, x + .07, [(y + (p - y) * 1.045, 17.47 + (q - 17.47) * 1.03)
                                          for p, q in profile], "7fa9b8" if i % 2 else "cf9a86")
    # Horseshoe gables with upswept tips close both ends.
    for s in (-1, 1):
        x = s * 2.05
        extrude(m, x - .13, x + .13, [(y + 1.42 * cos(a), 18.3 + 1.12 * sin(a)) for a in
                                      [pi * 2 * i / 12 for i in range(12)]], "4f86a8", OCHRE)
        extrude(m, x - .16, x + .16, [(y + .85 * cos(a), 18.25 + .7 * sin(a)) for a in
                                      [pi * 2 * i / 8 for i in range(8)]], TEAL, TEAL)
        m.beam((x, y, 19.3), (s * 2.32, y, 19.9), .17, "4f86a8", 5, .05)
        if m.detail:
            for i in range(9):
                a = pi * (.05 + .9 * i / 8)
                m.beam((x, y + 1.4 * cos(a), 18.3 + 1.1 * sin(a)),
                       (x, y + 1.62 * cos(a), 18.3 + 1.3 * sin(a)), .1, "c9606a", 4, .03)
    for yy, t in ((y - 1.32, 1), (y + 1.32, -1)):
        m.box(0, yy, 17.5, 1.0, .2, 1.0, PINK)
        m.box(0, yy, 18.5, .55, .2, .3, TEAL)
    for i in range(5):
        kalasam(m, (i - 2) * .68, y, 19.08, .92)


def tower(m):
    y = TOWER_Y
    # Moulded plinth, pilastered wall and recessed gateway, open right through.
    for s in (-1, 1):
        x = s * 3.72
        for z, h, w, d, tint in ((0, .5, 3.45, 8.1, BLUE_DARK), (.5, .62, 3.15, 7.75, BLUE),
                                 (1.12, .32, 3.3, 7.95, BLUE_LIGHT), (1.44, .5, 3.02, 7.55, BLUE),
                                 (1.94, .24, 3.2, 7.8, BLUE_LIGHT)):
            m.box(x, y, z, w, d, h, tint, bottom=False)
        m.box(s * 3.55, y, 2.18, 3.1, 7.3, 5.12, BLUE, top=False, bottom=False)
        for yy, out in ((y - 3.65, -1), (y + 3.65, 1)):
            for px in (2.75, 3.8, 4.82):
                m.box(s * px, yy + out * .07, 2.18, .3, .16, 4.3, BLUE_LIGHT, bottom=False)
                if m.detail:
                    m.box(s * px, yy + out * .1, 5.75, .46, .28, .13, BLUE_LIGHT)
                    m.box(s * px, yy + out * .12, 6.2, .62, .34, .16, BLUE_LIGHT)
        for i in range(4):
            yy = y - 2.95 + i * 1.97
            m.box(s * 5.16, yy, 2.18, .16, .34, 4.3, BLUE_LIGHT, bottom=False)
            if m.detail:
                m.box(s * 5.19, yy, 5.75, .28, .5, .13, BLUE_LIGHT)
                m.box(s * 5.21, yy, 6.2, .34, .66, .16, BLUE_LIGHT)
        # Square piers frame the gateway.
        m.box(s * 2.2, y - 3.72, 0, .42, .9, 6.75, BLUE_LIGHT, bottom=False)
        m.box(s * 1.52, y - 1.9, .3, .1, 1.45, 5.1, "9c4a2b", bottom=False)
        if m.detail:
            for j in range(6):
                for q in (-.42, 0, .42):
                    m.box(s * 1.45, y - 1.9 + q, .6 + j * .8, .06, .2, .2, "c9a050")
    m.box(0, y, 6.0, 4.1, 7.3, 1.3, BLUE_DARK, top=False)
    m.box(0, y, 0, 4.1, 7.9, .3, "a58d80", bottom=False)
    m.box(0, y - 3.75, 6.6, 5.0, 1.0, .55, BLUE_LIGHT)
    m.box(0, y, 7.15, 10.7, 7.75, .3, BLUE_DARK)
    slab(m, 0, y, 7.45, 11.25, 8.2, .52, PINK, .28, LILAC)
    m.box(0, y, 7.97, 10.35, 7.35, .28, GREEN, bottom=False)
    if m.detail:
        for wall in m.walls(rectangle(0, y, 11.0, 7.95)):
            n = 9 if wall.length > 9 else 6
            for i in range(n):
                wall.box((i + .5) * wall.length / n, 7.47, .42, .2, .5, SKY if i % 2 else OCHRE, .05)
    for i, t in enumerate(TIERS):
        storey(m, i, *t)
    barrel(m)
    m.light(0, y - 1, 4.8, 6, "ffc98a")
    for s in (-1, 1):
        m.light(s * 3.7, y - 4.5, .4, 2.3, "ffd9a6")


def parapet(m, a, b, z, n, big=1.0):
    """Alternating miniature shrines along a roof edge."""
    wall = m.wall(a, b)
    step = wall.length / n
    m.box(*wall.xy(wall.length / 2), z, wall.length, .3, .2, SILVER, wall.angle, bottom=False)
    for i in range(n):
        s = (i + .5) * step
        long = i % 2 == 0
        w = step * (.8 if long else .46)
        x, y = wall.xy(s)
        if not m.detail:
            # One open-bottomed block per shrine keeps the same crest height.
            m.box(x, y, z + .2, w, .4, (.64 if long else .74) * big, WHITE if long else SILVER,
                  wall.angle, bottom=False)
            continue
        wall.box(s, z + .2, w, .46, .32 * big, SILVER if long else WHITE)
        if long:
            wall.box(s, z + .2 + .32 * big, w * 1.08, .54, .08, GREY)
            wall.box(s, z + .28 + .32 * big, w * .94, .4, .22 * big, WHITE)
            wall.box(s, z + .28 + .54 * big, w * .7, .22, .1, SILVER)
        else:
            m.dome(x, y, z + .2 + .32 * big, .3, .42 * big, WHITE, 7, 3)


def column(m, x, y, top):
    if not m.detail:
        m.box(x, y, .2, .5, .5, top - .2, "aab1b4", top=False, bottom=False)
        return
    m.box(x, y, .2, .78, .78, .3, GREY, bottom=False)
    m.box(x, y, .5, .5, .5, 1.45, "77828a", top=False, bottom=False)
    m.box(x, y, 1.95, .62, .62, .36, GREY)
    m.box(x, y, 2.31, .46, .46, .5, WHITE, top=False, bottom=False)
    m.box(x, y, 2.81, .66, .66, .2, WHITE)
    m.box(x, y, 3.01, .5, .5, top - 3.43, WHITE, top=False, bottom=False)
    m.box(x, y, top - .42, .98, .98, .2, WHITE)
    m.box(x, y, top - .22, .56, 1.3, .22, GREY)


def canopy(m, y0, y1, w, top):
    """Flat concrete roof with a drooping white eave and a painted ceiling."""
    y, d = (y0 + y1) / 2, y1 - y0
    m.box(0, y, top, w - .9, d, .4, GREY, top=False)
    m.prism(rectangle(0, y, w, d), top + .22, top + .62, WHITE, "b9bebd",
            rectangle(0, y, w - .8, d - .1), bottom=True)
    if m.detail:
        m.cap(rectangle(0, y, w - 1.5, d - .5)[::-1], top - .02, "6fa67e")


def vimanam(m, x, y, z, r, h):
    """Square stages below a ribbed dome and one gilded finial."""
    for i, (k, a, b, tint) in enumerate(((1, 0, .2, SILVER), (.86, .2, .36, SKY), (.72, .36, .5, OCHRE))):
        slab(m, x, y, z + h * a, 2 * r * k, 2 * r * k, h * (b - a), tint, .08, PINK)
        if m.detail:
            for wall in m.walls(rectangle(x, y, 2 * r * k, 2 * r * k)):
                for j in range(5):
                    wall.box((j + .5) * wall.length / 5, z + h * a + .1, wall.length * .12, .16,
                             h * (b - a) * .62, BLOCKS[(j * 3 + i) % 8], .06)
    n = 12 if m.detail else 8
    m.lathe(x, y, [(r * .56, z + h * .5), (r * .68, z + h * .6), (r * .56, z + h * .74),
                   (r * .28, z + h * .83), (r * .1, z + h * .86)], TEAL if r > 1.5 else PINK, n)
    if m.detail:
        for i, (px, py) in enumerate(circle(x, y, r * .66, 8)):
            m.beam((px, py, z + h * .56), (x + (px - x) * .4, y + (py - y) * .4, z + h * .84),
                   .06, OCHRE, 4)
    kalasam(m, x, y, z + h * .85, h * .15)


def halls(m):
    m.box(0, 4.05, 0, 12.0, 38.0, .2, "b29a8a", bottom=False)
    # A raised cross bay behind the tower, the long open hall, then the sanctum.
    canopy(m, -14.95, -9.2, 12.4, 4.75)
    canopy(m, -9.2, 6.2, 10.4, 4.1)
    canopy(m, 6.2, 23.05, 12.4, 4.6)
    for s in (-1, 1):
        for y in (-13.8, -10.2):
            column(m, s * 5.1, y, 4.75)
        for y in (-6.6, -3.1, .4, 3.9):
            column(m, s * 4.15, y, 4.1)
        for y in (7.3, 10.2):
            column(m, s * 5.1, y, 4.6)
        for a, b, z, n, x in ((-14.6, -9.5, 5.37, 5, 5.6), (-9.1, 6.1, 4.72, 13, 4.6), (6.6, 22.6, 5.22, 13, 5.6)):
            parapet(m, *(((x, a), (x, b)) if s > 0 else ((-x, b), (-x, a))), z, n,
                    1 if z < 5 else 1.15)
        parapet(m, *(((5.6, 22.6), (0, 22.6)) if s > 0 else ((0, 22.6), (-5.6, 22.6))), 5.22, 5, 1.15)
    m.box(0, 17.1, .2, 11.2, 11.2, 4.4, "dfe2df", top=False, bottom=False)
    front = m.wall((-5.6, 11.5), (5.6, 11.5))
    for i, s in enumerate((1.7, 5.6, 9.5)):
        front.box(s, .2, 2.5, .3, 3.5, PINK if i != 1 else OCHRE, .1)
        front.panel(s, .3, 1.3, 2.4, GLOW, .28)
    for s in (-1, 1):
        wall = m.wall((5.6, 11.5), (5.6, 22.7)) if s > 0 else m.wall((-5.6, 22.7), (-5.6, 11.5))
        for i in range(5):
            at = 1.15 + i * 2.23
            wall.box(at + 1.1, .2, .3, .18, 4.3, SILVER, .06)
            wall.panel(at, 1.3, .95, 1.5, GLOW if i == (1 if s > 0 else 3) else DARK)
    # Gilded flagstaff and the small shrine on the hall axis.
    m.box(0, -5.4, .2, 1.4, 1.4, .7, SILVER)
    m.column(0, -5.4, .9, .16, 3.0, GOLD, 8 if m.detail else 5)
    m.box(0, -1.5, .2, 1.5, 1.5, 2.2, SILVER)
    slab(m, 0, -1.5, 2.4, 2.1, 2.1, .35, "c9606a", .3)
    m.box(0, -1.5, 2.75, 1.1, 1.1, .75, TEAL)
    # Small lanterns under the ceiling. Light pools would spill onto the roof.
    for y in (-8, -3, 2.6, 8.4):
        for s in (-1, 1):
            m.box(s * 2.9, y, 3.55, .3, .3, .3, warm("e8c99a"))
    vimanam(m, 0, 17.6, 5.0, 2.1, 5.6)
    for s in (-1, 1):
        vimanam(m, s * 3.95, 17.9, 5.0, 1.2, 3.5)


def striped(m, a, b):
    wall = m.wall(a, b)
    wide = wall.length
    wall.box(wide / 2, 0, wide, .32, 3.9, CREAM)
    n = int(wide / .84)
    for i in range(n):
        wall.panel((i + .5) * wide / n, .05, wide / n * .5, 3.82, RED, .18)
    wall.box(wide / 2, 3.9, wide + .1, .75, .22, LILAC)
    wall.box(wide / 2, 4.12, wide, .16, .75, "4c86a0", -.12)
    # Plain colour blocks suggest the parapet's painted rhythm.
    k = int(wide / 1.15)
    for i in range(k):
        s = (i + .5) * wide / k
        m.box(*wall.xy(s, .12), 4.12, .34, .3, .95, BLOCKS[i * 3 % 8], wall.angle, bottom=False)
        if m.detail:
            wall.box(s, 5.07, .22, .22, .24, SKIN if i % 3 else OCHRE, .12)


def grounds(m):
    m.box(0, -25.1, .02, 4.2, 4.4, .07, FLOOR, bottom=False)
    striped(m, (5.2, -15.9), (17.6, -15.9))
    striped(m, (-13.6, -13.7), (-5.2, -15.9))
    if m.detail:
        for s in (-1, 1):
            m.box(s * 2.25, -25.0, .02, .2, 3.9, .12, "8b8f8d")
    # The name board is left blank.
    x, y = 9.6, -19.2
    for s in (-1, 1):
        m.box(x + s * 1.35, y, 0, .5, .55, .85, BLUE_DARK, bottom=False)
        m.box(x + s * 1.65, y, 1.05, .3, .5, 1.15, "cdbf98")
    m.box(x, y, .85, 3.9, .7, .2, CREAM)
    m.box(x, y, 1.05, 3.0, .3, 1.15, "4b2529")
    slab(m, x, y, 2.2, 4.0, .85, .6, CREAM, .2)
    for i in range(4 if m.detail else 0):
        kalasam(m, x + (i - 1.5) * .8, y, 2.8, .45, 6)


def build(m):
    tower(m)
    halls(m)
    grounds(m)
