"""Frye Art Museum. Terry Avenue is on the negative Y side, Cherry Street on +X.

Local zero is the Terry Avenue grade, 97.6 m in the lidar datum.
"""
from math import cos, sin, tau
from art import (circle, clear_glass, curved_glass, glass, leaf, metal,
                 standing_seam, warm, water)

OUTLINE = [(-45, -25.2), (28.6, -25.2), (28.6, -16), (28.6, 11.8), (25.6, 11.8), (26.7, 14.7),
           (26.7, 21.7), (25.4, 21.7), (25.4, 43), (15.5, 43), (15.5, 41), (13.3, 41),
           (13.3, 52), (7, 52), (7, 48.3), (0, 48.3), (0.4, 32), (0.4, 11.8), (-17.8, 11.8),
           (-17.8, -4.7), (-45, -4.7)]
GROUND = [(-46, -27), (33.2, -27), (33.2, 53), (-.3, 53), (-.3, 12.1), (-18.1, 12.1),
          (-18.1, -4.4), (-46, -4.4)]

PLACE = dict(
    name="Frye Art Museum", at=[-122.3241633, 47.60719101], angle=-58,
    group="attraction", detail=60, view=[-3, -6, 5, 18.8, 58, 12],
    replace=[OUTLINE], lot=dict(ground=GROUND, surface="plaza"),
)

CONCRETE = "c6bcaa"
DRUM = "cbb898"
PALE = "b7b6b0"
GREY = "8b8d8c"
SHADE = "686c6e"
JOINT = "9b9283"
ROOF = "dedbd4"
STEEL = metal("8a9297")
SEAM = standing_seam("8f979c")
FRAME = metal("3f4648")
PANE = glass("35494c")
SKY = clear_glass("a9c4c8")
HEDGE = leaf("61793f")
LIT = "8c8a78"


def block(m, x0, y0, x1, y1, h, tint=CONCRETE, z=0, roof=ROOF):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z, x1 - x0, y1 - y0, h - z, tint, top=roof, bottom=False)


def coping(m, ring, h, skip=()):
    """Thin metal edge that keeps the parapet line crisp."""
    if m.detail:
        for i, wall in enumerate(m.walls(ring)):
            if i not in skip:
                wall.box(wall.length / 2, h - .12, wall.length + .1, .24, .26, STEEL)


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def panels(m, a, b, z, h, width=2.45, rise=2.35):
    """Cast wall panels, drawn as shallow joints."""
    if not m.detail:
        return
    wall = m.wall(a, b)
    n = max(1, round(wall.length / width))
    for i in range(1, n):
        wall.panel(wall.length * i / n, z, .05, h - z - .2, JOINT, .03)
    k = max(1, round((h - z) / rise))
    for i in range(1, k):
        wall.panel(wall.length / 2, z + (h - z) * i / k, wall.length, .07, JOINT, .045)


def bay(m, wall, s, z, w, h, lights=(), posts=2, rails=(.27, .73)):
    """Tall storefront bay. Individual panes are lit, the rest stay dark."""
    wall.panel(s, z, w, h, FRAME, .03)
    pane = w / posts
    for i in range(posts):
        c = s - w / 2 + pane * (i + .5)
        levels = (0,) + tuple(rails) + (1,)
        lit = [k for k in range(len(levels) - 1) if (i, k) in lights]
        wall.panel(c, z + .06, pane - .14, h - .12, PANE, .06)
        for k in lit:
            lo, hi = levels[k] * h, levels[k + 1] * h
            wall.panel(c, z + lo + .1, pane - .2, hi - lo - .2, warm(LIT), .09)
        if m.detail:
            for r in rails:
                wall.panel(c, z + r * h - .035, pane - .1, .07, FRAME, .12)


def rotunda(m):
    x, y, r = 18.8, -15.86, 5.1
    n = 40 if m.detail else 20
    m.column(x, y, .4, r, 12.15, DRUM, n, cap=ROOF)
    m.column(x, y, 12.5, r + .1, .16, STEEL, n)
    m.column(x, y, 12.66, 4.6, 1.95, curved_glass("b5c3c0"), n, cap=False)
    m.column(x, y, 14.61, 4.75, .24, STEEL, n)
    # Glass block. A few irregular groups glow, with the grid in front.
    cells = 40
    for i in range(cells):
        a0, a1 = tau * i / cells, tau * (i + 1) / cells
        for row in range(3):
            if (i * 7 + row * 5 + i // 6) % 9 < 3:
                z = 12.72 + row * .63
                p, q = [(x + 4.67 * cos(a), y + 4.67 * sin(a)) for a in (a0, a1)]
                m.quad((*p, z), (*q, z), (*q, z + .57), (*p, z + .57), warm("b9bfae"))
    if m.detail:
        for i in range(cells):
            a = tau * i / cells
            m.box(x + 4.69 * cos(a), y + 4.69 * sin(a), 12.66, .05, .05, 1.95, STEEL, a,
                  top=False, bottom=False)
            if i % 2 == 0:
                m.box(x + 5.11 * cos(a), y + 5.11 * sin(a), 6.4, .03, .07, 6.1, "a8977b", a,
                      top=False, bottom=False)
        for z in (13.28, 13.92):
            m.lathe(x, y, [(4.71, z), (4.71, z + .05)], STEEL, cells)
    # Glazed roof inside the rim.
    m.cap(circle(x, y, 4.35, n), 14.88, glass("70868a"))
    for i in range(6 if m.detail else 2):
        a = tau * i / (12 if m.detail else 4)
        m.box(x, y, 14.88, 8.7, .09, .06, STEEL, a, bottom=False)


def skylight(m, x0, x1, y0, y1, z, rise):
    c = (x0 + x1) / 2
    m.quad((x0, y0, z), (c, y0, z + rise), (c, y1, z + rise), (x0, y1, z), SKY)
    m.quad((c, y0, z + rise), (x1, y0, z), (x1, y1, z), (c, y1, z + rise), SKY)
    m.tri((x0, y0, z), (x1, y0, z), (c, y0, z + rise), STEEL)
    m.tri((x1, y1, z), (x0, y1, z), (c, y1, z + rise), STEEL)
    if m.detail:
        m.box(c, (y0 + y1) / 2, z + rise - .04, .16, y1 - y0, .1, STEEL)
        n = round((y1 - y0) / 1.75)
        for i in range(n + 1):
            y = y0 + (y1 - y0) * i / n
            for e in (x0, x1):
                m.beam((e, y, z + .03), (c, y, z + rise + .03), .04, STEEL, 4)


def galleries(m):
    # Original gallery block, with three sunken strips of roof glass.
    block(m, -17.8, -10, -8, -5, 7.75)
    block(m, -17.8, -5, 17, 11.8, 6.05)
    for x0, x1, h in ((-17.8, -6.2, 7.75), (-.9, 2.7, 8.05), (8, 11.9, 8.05)):
        block(m, x0, -5, x1, 9, h, z=6.05 if x0 > -17 else 0)
    block(m, -17.8, 9, 17, 11.8, 7.9)
    for c in (-3.7, 5.35, 14.6):
        skylight(m, c - 1.7, c + 1.7, -4.3, 8.4, 6.08, .74)
    coping(m, rect(-17.8, -10, -8, 9), 7.75, (2,))
    m.box(-9.3, -8.6, 7.75, 1.6, 2.5, .95, SEAM, bottom=False)
    panels(m, (-17.8, 11.8), (-17.8, -4.7), 0, 7.75)
    panels(m, (0.4, 11.8), (-17.8, 11.8), 0, 7.9)
    # Lobby and Cherry Street galleries around the rotunda.
    block(m, 8.6, -16, 28.6, -6.6, 9.55)
    block(m, 17, -6.6, 28.6, 11.8, 9.55)
    coping(m, [(8.6, -16), (28.6, -16), (28.6, 11.8), (17, 11.8), (17, -6.6), (8.6, -6.6)], 9.55)
    panels(m, (28.6, -16), (28.6, 11.8), 0, 9.55)
    # Metal clerestory beside the drum, looking over the arcade.
    front = m.wall((8.6, -16), (13.9, -16))
    front.panel(2.65, 6.05, 5.2, 3.35, SEAM, .04)
    bay(m, front, 2.6, 6.45, 4.7, 1.75, {(1, 0)}, 4, ())
    side = m.wall((8.6, -6.6), (8.6, -16))
    side.panel(4.7, 6.1, 9.2, 3.3, SEAM, .04)
    bay(m, side, 6.7, 6.45, 4.7, 1.75, {(2, 0)}, 4, ())
    # Slatted sunshades beside the drum.
    for x0, x1 in ((7, 13.4), (24.5, 28.6)):
        for i in range(6 if m.detail else 2):
            y = -18.1 + i * (.36 if m.detail else 1.2)
            m.box((x0 + x1) / 2, y, 8.14, x1 - x0, .12 if m.detail else .5, .09, STEEL)
        for x in (x0 + .1, x1 - .1):
            m.box(x, -17.1, 8.03, .12, 2.2, .11, STEEL)


def rear(m):
    # Auditorium, stores and later galleries toward Boren Avenue.
    block(m, .4, 11.8, 13.2, 32.2, 7.15)
    block(m, 13.2, 11.8, 16.7, 32.2, 4.9)
    block(m, 16.7, 11.8, 19.2, 32.2, 5.9)
    block(m, 18.8, 11.8, 25.6, 14.7, 9.55)
    block(m, 19.2, 14.7, 26.7, 21.7, 8.4)
    block(m, 19.2, 21.7, 25.4, 32.2, 9.55)
    main = [(6.8, 32.2), (25.4, 32.2), (25.4, 43), (15.5, 43), (15.5, 41), (6.8, 41)]
    m.prism(main, 0, 9.55, CONCRETE, ROOF)
    coping(m, main, 9.55)
    coping(m, rect(19.2, 14.7, 26.7, 21.7), 8.4, (0, 2))
    coping(m, rect(.4, 11.8, 13.2, 32.2), 7.15, (0, 2))
    block(m, 0, 32.2, 6.8, 48.3, 6.85, GREY)
    coping(m, rect(0, 32.2, 6.8, 48.3), 6.85, (0, 1))
    # Roof equipment and light monitors.
    for x0, y0, x1, y1, z, h in ((7.7, 16.7, 11.7, 27.2, 7.15, 10.25), (9.2, 27.2, 11, 31, 7.15, 9.65),
                                 (9, 9.5, 11.2, 16.7, 7.1, 9.75), (4.5, 9.5, 6.1, 14.2, 7.1, 9.8),
                                 (22, 11.8, 25.5, 14.5, 9.55, 10.3), (1.7, 34.5, 5.2, 40, 6.85, 9.4)):
        block(m, x0, y0, x1, y1, h, SEAM, z, "c4c7c6")
        if m.detail and y1 - y0 > 5:
            for i in range(int((y1 - y0) / .9)):
                m.box((x0 + x1) / 2, y0 + .5 + i * .9, h, x1 - x0 - .3, .06, .05, STEEL, bottom=False)
    # Long sloped glass over the back corridor.
    m.quad((16.75, 12, 5.93), (19.15, 12, 6.5), (19.15, 32, 6.5), (16.75, 32, 5.93), SKY)
    m.tri((16.75, 12, 5.93), (19.15, 12, 5.93), (19.15, 12, 6.5), STEEL)
    if m.detail:
        for i in range(13):
            y = 12 + 20 * i / 12
            m.beam((16.75, y, 5.96), (19.15, y, 6.53), .04, STEEL, 4)
    for a, b, h in (((26.7, 14.7), (26.7, 21.7), 8.4), ((25.4, 21.7), (25.4, 43), 9.55),
                    ((25.4, 43), (15.5, 43), 9.55), ((.4, 32.2), (.4, 11.8), 7.15),
                    ((0, 48.3), (0, 32.2), 6.85), ((6.8, 48.3), (0, 48.3), 6.85)):
        panels(m, a, b, 0, h)
    # Boren Avenue display box. The panel is blank.
    block(m, 7, 41, 13.3, 52, 4.2, PALE)
    block(m, 6.95, 41, 13.35, 52.05, 9.55, SEAM, 4.2)
    north = m.wall((13.35, 52.05), (6.95, 52.05))
    north.panel(3.2, 4.3, 6.15, 4.3, metal("626a6c"), .05)
    north.panel(3.2, 4.45, 5.85, 4, "3c4447", .08)
    coping(m, rect(6.95, 41, 13.35, 52.05), 9.55, (0,))
    if m.detail:
        for i in range(1, 10):
            north.panel(.64 * i, 8.65, .05, .7, "687176", .05)
        for z in (1.4, 2.8):
            north.panel(3.2, z, 6.3, .06, JOINT, .02)
    # Planted terrace by Boren, with low concrete walls.
    for x0, x1, y0, y1, h in ((14.2, 27, 44.2, 47, 1.35), (14.2, 28.5, 47.1, 50, .8), (1, 6.2, 49, 51, .5)):
        block(m, x0, y0, x1, y1, h, PALE, roof=HEDGE)
        for i in range(int((x1 - x0) / 1.7)):
            if m.detail:
                m.dome(x0 + .9 + i * 1.7, (y0 + y1) / 2 + .35 * sin(i * 2.1), h - .1, .85,
                       .7 + .25 * cos(i * 1.7), leaf("8a7446" if i % 3 == 0 else "61793f"), 7, 3)


def north_wing(m):
    block(m, -45, -25, -31, -4.7, 8.3)
    coping(m, rect(-45, -25, -31, -4.7), 8.3)
    block(m, -40.9, -24, -36.1, -9.4, 10.1, SEAM, 8.3)
    block(m, -38.8, -9.4, -36.4, -6.4, 9, SEAM, 8.3)
    panels(m, (-45, -4.7), (-45, -25), 0, 8.3)
    panels(m, (-31, -4.7), (-45, -4.7), 0, 8.3)
    for x, face in ((-40.9, -1), (-36.1, 1)):
        side = m.wall((x, -9.6), (x, -23.8)) if face < 0 else m.wall((x, -23.8), (x, -9.6))
        for i in range(6):
            s = side.length * (i + .5) / 6
            side.panel(s, 8.65, 2.05, 1.1, PANE, .04)
            if (i * 5 + face) % 7 == 1:
                side.panel(s, 8.72, 1.9, .96, warm(LIT), .07)
    street = m.wall((-45, -25), (-31, -25))
    for i, lights in enumerate((set(), {(1, 0)}, set())):
        s = 2.5 + 4.5 * i
        bay(m, street, s, 1.2, 3.2, 4.6, lights)
        bay(m, street, s, 6.35, 3.2, 1.3, {(0, 0)} if i == 2 else (), 2, ())
    panels(m, (-45, -25), (-31, -25), 5.95, 8.3)


def court(m):
    # Low roofs around the open court, with the small moss mound.
    block(m, -31, -9.2, -17.8, -4.7, 6.1)
    block(m, -23, -20, 8.6, -9.2, 6.05)
    block(m, -8, -9.2, 8.6, -5, 6.05)
    block(m, 8.6, -6.6, 17, -5, 6.05)
    m.box(-27, -14.6, .02, 8, 10.8, .1, "a9a596")
    m.dome(-28.5, -17, .1, 1.65, 1.35, leaf("6f8443"), 18 if m.detail else 10, 5 if m.detail else 3)
    for a, b in (((-31, -9.2), (-23, -9.2)), ((-23, -9.2), (-23, -20))):
        wall = m.wall(a, b)
        n = 3 if wall.length < 9 else 4
        for i in range(n):
            bay(m, wall, wall.length * (i + .5) / n, .35, wall.length / n - .5, 4.9,
                {(i % 2, 1)} if i != 1 else ())
    # Laced screen closing the court along the pavement.
    step = .62 if m.detail else 1.3
    n = round(7.6 / step)
    for i in range(n + 1):
        m.box(-30.8 + 7.6 * i / n, -24.6, .5, .07, .1, 5.3, FRAME, top=False, bottom=False)
    for i in range(9 if m.detail else 3):
        m.box(-27, -24.6, .7 + i * (.62 if m.detail else 2.4), 7.7, .08, .06, FRAME)
    block(m, -31, -24.9, -23, -24.3, .5, PALE)
    m.light(-26.8, -14, 1.2, 4.5, "ffc98d")


def arcade(m):
    # Long, thin Terry Avenue roof with a metal nose.
    m.box(-1.2, -22.6, 5.98, 59.6, 5.2, .2, "777d7f", top="c9c9c4")
    m.box(-1.2, -25.2, 5.95, 59.8, .22, .4, STEEL)
    m.box(28.65, -22.6, 5.95, .2, 5.2, .4, STEEL)
    # Cafe on the left, two tall bays.
    block(m, -23, -24.3, -13.4, -20, 5.98, GREY)
    cafe = m.wall((-23, -24.3), (-13.4, -24.3))
    for s, lights in ((2.6, {(1, 0), (0, 1)}), (7, {(0, 0)})):
        cafe.panel(s, 0, 4.1, 1.2, PALE, .06)
        bay(m, cafe, s, 1.25, 3.4, 4.65, lights)
    # Entry walk: portal fins and the ramp rising toward the rotunda.
    inner = m.wall((-13.4, -20), (8.6, -20))
    inner.panel(inner.length / 2, 0, inner.length, 5.95, SHADE, .02)
    for i, s in enumerate((4, 9.2, 14.4, 19.4)):
        inner.panel(s, .5 + i * .25, 1.75, 3.4, FRAME, .04)
        inner.panel(s, .55 + i * .25, 1.55, 3.25, warm(LIT) if i in (1, 3) else PANE, .07)
    a, b = (-12.4, .08), (8.2, 1.25)
    m.quad((a[0], -23.7, a[1]), (b[0], -23.7, b[1]), (b[0], -21.4, b[1]), (a[0], -21.4, a[1]), "aaa89f")
    m.quad((a[0], -23.7, 0), (b[0], -23.7, 0), (b[0], -23.7, b[1]), (a[0], -23.7, a[1]), PALE)
    if m.detail:
        for z in (.35, .65, .95):
            m.beam((a[0], -23.8, a[1] + z), (b[0], -23.8, b[1] + z), .025, FRAME, 4)
        for i in range(12):
            t = i / 11
            m.box(a[0] + (b[0] - a[0]) * t, -23.8, a[1] + (b[1] - a[1]) * t, .05, .05, .97, FRAME)
    for i in range(5):
        x = -12.4 + i * 4.75
        m.box(x, -24.55, 0, .55, .95, 5.98, PALE, top=False, bottom=False)
        if m.detail:
            m.box(x, -21.05, 0, .55, .6, 5.98, PALE, top=False, bottom=False)
        m.box(x, -22.7, 4.35, .55, 2.8, 1.63, PALE, top=False)
        m.box(x + 1.05, -24.75, 0, .42, .55, 5.98, PALE, top=False, bottom=False)
        m.light(x + 2.4, -22.6, 1.9, 2.4, "ffcf98")
    # Tall gallery bays under the rotunda, paired piers between them.
    block(m, 8.6, -24.3, 28.4, -20, 5.98, GREY)
    tall = m.wall((8.6, -24.3), (28.4, -24.3))
    pattern = ({(0, 1)}, {(1, 0), (1, 1)}, set(), {(0, 0)})
    for i, lights in enumerate(pattern):
        s = 2.6 + i * 4.86
        tall.panel(s, 0, 4.6, 1.3, PALE, .06)
        bay(m, tall, s, 1.35, 3.75, 4.55, lights)
        if m.detail:
            m.column(8.6 + s, -24.75, 0, .13, 5.98, STEEL, 8, cap=False)
    for x in [-22.7, -18.5, -17.7, -13.8] + [8.9 + 4.86 * i + d for i in range(5) for d in (-.35, .35)]:
        if x < 28.6:
            m.box(x, -24.75, 0, .42, .75, 5.98, PALE, top=False, bottom=False)
    end = m.wall((28.4, -24.3), (28.4, -20))
    bay(m, end, 2.1, 1.35, 3, 4.55, {(1, 1)})
    # Pools in the slots between the arcade and the rotunda.
    block(m, 8.6, -20, 28.4, -16, .5, SHADE, roof=water("46666c"))
    for x0, x1 in ((8.6, 28.4),):
        m.box((x0 + x1) / 2, -19.95, 5.75, x1 - x0, .2, .3, STEEL)


def planting(m):
    # Hedges along Terry, inside the lot.
    for x0, x1 in ((-44, -32), (-22.6, -14.6), (-11.7, -8.4), (-7, -3.6), (-2.2, 1.1), (2.6, 5.9), (9.4, 28)):
        m.box((x0 + x1) / 2, -25.95, 0, x1 - x0, .85, .75, HEDGE, bottom=False)
    # Sloped bank on Cherry Street.
    m.box(31, 13, .02, 3.4, 74, .1, leaf("6f854a"))
    for i, (y, h) in enumerate(((-18, 6.5), (-9, 7.5), (0, 7), (9, 7.6), (18, 7.2), (28, 8), (38, 7))):
        m.tree(31.2, y, 0, h, "maple" if i % 2 else "oak")
    if m.detail:
        for i in range(22):
            m.dome(30.1 + .3 * sin(i * 2), -21 + i * 3.1, .05, .8, .75 + .2 * cos(i), HEDGE, 7, 3)


def build(m):
    north_wing(m)
    court(m)
    galleries(m)
    rear(m)
    arcade(m)
    rotunda(m)
    planting(m)
