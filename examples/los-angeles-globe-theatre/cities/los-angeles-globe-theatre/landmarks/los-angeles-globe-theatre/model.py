"""Globe Theatre and Garland Building, 740-748 South Broadway, 1913.

An eleven-storey office block on Broadway, with the auditorium and the taller
stagehouse behind it. Broadway is on the negative Y side and north is towards
negative X. Outline, roofs, cornice, fire escape landings and marquee envelope
follow the federal lidar. Window sizes and ornament are estimated by eye.
"""
from math import cos, pi, sin, tau

from art import ashlar, brick, glass, lit, metal, warm

W, E = -15.5, 15.45               # party walls
FRONT, BACK = -22.85, -6.75       # pier faces on Broadway, rear brick wall
SKIN = FRONT + .42                # window plane behind the piers
NORTH, SOUTH = -12.85, 13.05      # auditorium and stagehouse
REAR = 22.9                       # stagehouse wall on the alley

PLACE = dict(
    name="Globe Theatre",
    at=[-118.25403412, 34.04396503],
    angle=-127.7,
    group="attraction",
    view=[0, -8, 21, 18.75, 52, 172],
    detail=60,
    replace=[[(W, FRONT), (E, FRONT), (E, -.9), (SOUTH, -.9), (SOUTH, REAR),
              (NORTH, REAR), (NORTH, -.9), (W, -.9)]],
    lot=dict(ground=[(W - .3, FRONT - 1), (E + .3, FRONT - 1), (E + .3, -.6), (15.2, -.6), (15.2, REAR + .6),
                     (-15.3, REAR + .6), (-15.3, -.6), (W - .3, -.6)], surface="plaza"),
)

GLAZED = brick("e6dfcf")          # cream glazed brick
TERRA = ashlar("e9e3d5")          # terra cotta blocks
TRIM = "f0ebdf"
SHADE = "cfc7b6"
SIDE = brick("7f6c5e")            # exposed north party wall
TAN = brick("b0957a")             # rear of the office block
CONCRETE = "b79c80"               # painted concrete of the theatre
RIB = "a88d72"
ROOF, DECK, UNIT = "c9c8c3", "aaa9a4", metal("b4b7b6")
STEEL = metal("e8e4da")
RUST = metal("6d625a")
PANE = glass("35434c")
LAMP = warm("35434c")             # the same glass by day, lit at night
SASH = "2e2b29"
RED, BLUE = metal("a93434"), metal("2f62a6")

BAY = 3.43                        # five centre bays between two pavilions
LEFT, RIGHT = -8.6, 8.55
BAYS = [LEFT + BAY * (i + .5) for i in range(5)]
ENDS = [(W + LEFT) / 2, (RIGHT + E) / 2]
SECOND, BELT, UPPER, TOP = 7.0, 15.1, 37.4, 46.0
SHAFT = [15.1 + 3.72 * i for i in range(6)]      # floors 4 to 9
LANDINGS = [7.0, 11.0, 15.1, 18.75, 22.4, 26.1, 29.8, 33.6, 37.5, 41.2]


def occupied(floor, bay, side=0):
    """The same scattered rooms are lit at both detail levels."""
    return (floor * 7 + bay * 5 + floor * bay * 3 + side * 4) % 9 in (1, 5)


def window(m, w, s, z, width, h, on=False, out=.03):
    """A dark two-part sash with a prism-glass transom."""
    if m.detail:
        w.panel(s, z, width, h, SASH, out)
        w.panel(s, z + .08, width - .18, h * .62 - .1, LAMP if on else PANE, out + .03)
        w.panel(s, z + h * .62 + .06, width - .18, h * .38 - .14, LAMP if on else PANE, out + .03)
    else:
        w.panel(s, z, width, h, LAMP if on else PANE, out)


def pier(m, x0, x1, z, top, tint, out=0):
    """A pier standing in front of the window plane. Hidden faces are left out."""
    y = FRONT - out
    m.quad((x0, y, z), (x1, y, z), (x1, y, top), (x0, y, top), tint)
    m.quad((x0, SKIN, z), (x0, y, z), (x0, y, top), (x0, SKIN, top), tint)
    m.quad((x1, y, z), (x1, SKIN, z), (x1, SKIN, top), (x1, y, top), tint)


def band(m, z, h, out, tint=TRIM, x0=W, x1=E):
    m.box((x0 + x1) / 2, (FRONT - out + SKIN) / 2, z, x1 - x0, SKIN - FRONT + out, h, tint)


def spandrel(m, x, width, z, top, medal=True):
    """Glazed brick panel between two floors, with a sill and a plain disc."""
    y = SKIN - .14
    m.quad((x - width / 2, y, z), (x + width / 2, y, z), (x + width / 2, y, top), (x - width / 2, y, top), GLAZED)
    m.quad((x - width / 2, y, top), (x + width / 2, y, top), (x + width / 2, SKIN, top), (x - width / 2, SKIN, top), TRIM)
    m.quad((x + width / 2, y, z), (x - width / 2, y, z), (x - width / 2, SKIN, z), (x + width / 2, SKIN, z), SHADE)
    if m.detail:
        m.box(x, y - .05, top - .17, width, .16, .17, TRIM, bottom=False)
        if medal:
            c, n, r = (z + top) / 2 - .08, 8, .36
            for i in range(n):
                a, b = tau * i / n, tau * (i + 1) / n
                m.tri((x, y - .06, c), (x + r * cos(a), y - .06, c + r * sin(a)),
                      (x + r * cos(b), y - .06, c + r * sin(b)), TRIM)


def body(m):
    """The office block behind the facade, with an open theatre entrance."""
    m.quad((W, BACK, 0), (W, FRONT, 0), (W, FRONT, TOP - .4), (W, BACK, TOP - .4), SIDE)
    m.quad((E, FRONT, 0), (E, BACK, 0), (E, BACK, TOP - .4), (E, FRONT, TOP - .4), SIDE)
    m.quad((E, BACK, 0), (W, BACK, 0), (W, BACK, TOP - .4), (E, BACK, TOP - .4), TAN)
    m.quad((W, SKIN, 6), (E, SKIN, 6), (E, SKIN, TOP - .4), (W, SKIN, TOP - .4), TERRA)
    m.quad((W, SKIN, TOP - .4), (E, SKIN, TOP - .4), (E, BACK, TOP - .4), (W, BACK, TOP - .4), ROOF)
    # The cream front turns a metre around the exposed corner.
    m.quad((W - .04, FRONT + 1.1, 0), (W - .04, FRONT, 0), (W - .04, FRONT, TOP - .4),
           (W - .04, FRONT + 1.1, TOP - .4), GLAZED)


def street(m):
    """Shop bays, office entrance and the recessed theatre lobby."""
    lobby, deep = (-5.17, 5.12), SKIN + 2.6
    for a, b in ((W, lobby[0]), (lobby[1], E)):
        m.quad((a, SKIN, 0), (b, SKIN, 0), (b, SKIN, 6), (a, SKIN, 6), SASH)
    a, b = lobby
    m.quad((a, deep, 0), (b, deep, 0), (b, deep, 3.8), (a, deep, 3.8), "5b3c36")
    m.quad((a, SKIN, 0), (a, deep, 0), (a, deep, 3.8), (a, SKIN, 3.8), TRIM)
    m.quad((b, deep, 0), (b, SKIN, 0), (b, SKIN, 3.8), (b, deep, 3.8), TRIM)
    m.quad((a, SKIN, 3.8), (a, deep, 3.8), (b, deep, 3.8), (b, SKIN, 3.8), "d9ccb0")
    m.quad((a, SKIN, .03), (b, SKIN, .03), (b, deep, .03), (a, deep, .03), "8f7a68")
    m.quad((a, SKIN, 3.8), (b, SKIN, 3.8), (b, SKIN, 6), (a, SKIN, 6), SASH)
    w = m.wall((a, deep), (b, deep))
    for i in range(4):
        w.panel(1.9 + i * 2.16, .05, 1.8, 2.75, LAMP, .04)
        if m.detail:
            w.panel(1.9 + i * 2.16, .05, .08, 2.75, RED, .08)
            w.panel(1.9 + i * 2.16, 1.1, .5, .07, metal("d2b36c"), .1)
    m.light((a + b) / 2, SKIN + .6, 3.3, 6, "ffc98a")
    w = m.wall((W, SKIN), (E, SKIN))
    # Shopfronts have blank fascia panels where trade signs hang.
    shops = [(-13.75, -10.35, True), (-8.0, -5.75, False), (5.7, 7.95, False), (10.3, 13.7, True)]
    for a, b, on in shops:
        s, width = (a + b) / 2 - W, b - a
        w.panel(s, .5, width, 2.9, LAMP if on else PANE, .05)
        w.panel(s, 4.35, width, 1.35, PANE, .05)
        w.panel(s, 3.5, width, .7, "6c6a64", .06)
        if m.detail:
            w.panel(s, .05, width, .42, "4a4744", .07)
            for i in range(1, 4):
                w.panel(s - width / 2 + width * i / 4, .5, .07, 5.2, SASH, .08)
    for x0, x1 in ((W, W + 1.65), (LEFT - 1.65, LEFT + .5), (-5.67, -5.17), (5.12, 5.62),
                   (RIGHT - .5, RIGHT + 1.65), (E - 1.65, E)):
        pier(m, x0, x1, 0, 6.05, TERRA)
        if m.detail:
            m.box((x0 + x1) / 2, FRONT - .04, 0, x1 - x0 + .06, .12, .75, "a59f94", bottom=False)
    band(m, 6.0, .55, .12, TERRA)
    band(m, 6.55, .25, .4)
    band(m, 6.8, .2, .6)
    if m.detail:
        # Hooded office entrance at the north end, with a blank name panel.
        for x in (W + 1.35, LEFT - 1.35):
            m.box(x, FRONT - .22, 5.55, .34, .44, 1.0, TRIM)
        m.box(ENDS[0], FRONT - .05, 5.72, 3.6, .14, .55, SHADE)
        for i in range(44):
            m.box(W + .4 + i * .7, FRONT - .25, 6.42, .3, .26, .13, TRIM)


def base(m, w):
    """Floors two and three: rusticated end pavilions and tall centre piers."""
    for k, c in enumerate(ENDS):
        x0, x1 = (W, LEFT) if k == 0 else (RIGHT, E)
        for a, b in ((x0, x0 + 1.65), (x1 - 1.65, x1)):
            pier(m, a, b, SECOND, 13.8, TERRA, .08)
            if m.detail:
                for i in range(9):
                    y = FRONT - .095
                    z = SECOND + .7 + i * .7
                    m.quad((a, y, z), (b, y, z), (b, y, z + .07), (a, y, z + .07), "aaa190")
        for f, (z, h) in enumerate(((7.45, 2.95), (11.45, 2.3))):
            for i, (d, width) in enumerate(((-1.36, .82), (0, 1.35), (1.36, .82))):
                window(m, w, c + d - W, z, width, h, occupied(f + 2, 8 * k + i // 2))
            for d in (-.86, .86):
                m.box(c + d, SKIN - .13, z, .32, .3, h, TRIM, top=False, bottom=False)
        spandrel(m, c, 3.6, 10.4, 11.45, False)
        # Curved hood over the second-floor centre window.
        n = 6 if m.detail else 3
        arc = [(c + 1.35 * cos(pi - pi * i / n), 10.5 + .5 * sin(pi * i / n)) for i in range(n + 1)]
        for (a, za), (b, zb) in zip(arc, arc[1:]):
            y = FRONT - .3
            m.quad((a, y, 10.3), (b, y, 10.3), (b, y, zb), (a, y, za), TRIM)
            m.quad((a, y, za), (b, y, zb), (b, SKIN, zb), (a, SKIN, za), TRIM)
        m.quad((c + 1.35, FRONT - .3, 10.3), (c - 1.35, FRONT - .3, 10.3), (c - 1.35, SKIN, 10.3), (c + 1.35, SKIN, 10.3), SHADE)
    for i in range(6):
        x = LEFT + BAY * i
        a, b = x - (.02 if i == 0 else .62), x + (.02 if i == 5 else .62)
        pier(m, a, b, SECOND, 13.8, TERRA)
        if m.detail:
            m.box(x, FRONT - .02, 13.35, b - a + .12, .22, .4, TRIM)
    for i, x in enumerate(BAYS):
        for f, (z, h) in enumerate(((7.45, 2.95), (11.45, 2.3))):
            window(m, w, x - W, z, 1.95, h, occupied(f + 2, i + 1))
        spandrel(m, x, BAY - 1.24, 10.4, 11.45, False)
    band(m, 13.75, .75, .1, TERRA)
    band(m, 14.5, .3, .35)
    band(m, 14.8, .32, .75)
    if m.detail:
        for i in range(39):
            m.box(W + .5 + i * .788, FRONT - .42, 14.3, .36, .5, .22, TRIM)
        # Plain shields at the pavilion corners, in place of the carved masks.
        for x in (W + .8, LEFT - .8, RIGHT + .8, E - .8):
            m.box(x, FRONT - .45, 14.35, 1.3, .8, .85, TRIM)
            m.ellipsoid(x, FRONT - .72, 13.95, .5, .26, .72, TRIM, 8, 4)


def shaft(m, w):
    """Six office floors in cream glazed brick, divided by continuous piers."""
    for k, c in enumerate(ENDS):
        x0, x1 = (W, LEFT) if k == 0 else (RIGHT, E)
        for a, b in ((x0, x0 + 1.72), (x1 - 1.72, x1)):
            pier(m, a, b, BELT, UPPER, GLAZED, .08)
        m.box(c, SKIN - .16, BELT, .36, .34, UPPER - BELT, TRIM, top=False, bottom=False)
        if m.detail:
            for d in (-1.66, 1.66):
                m.box(c + d, SKIN - .2, BELT, .2, .42, UPPER - BELT, TRIM, top=False, bottom=False)
    for i in range(6):
        x = LEFT + BAY * i
        a, b = x - (.02 if i == 0 else .62), x + (.02 if i == 5 else .62)
        pier(m, a, b, BELT, UPPER, GLAZED)
        if m.detail and 0 < i < 5:
            for d in (-.5, .5):
                m.box(x + d, FRONT - .03, BELT, .16, .1, UPPER - BELT, TRIM, top=False, bottom=False)
    for f, z in enumerate(SHAFT):
        sill, head = z + .62, z + 2.92
        for k, c in enumerate(ENDS):
            for j, d in enumerate((-.86, .86)):
                window(m, w, c + d - W, sill, 1.3, head - sill, occupied(f + 4, 8 * k + j, 1))
                spandrel(m, c + d, 1.36, head, SHAFT[f + 1] + .62 if f < 5 else UPPER)
        for i, x in enumerate(BAYS):
            window(m, w, x - W, sill, 1.95, head - sill, occupied(f + 4, i + 1))
            spandrel(m, x, BAY - 1.24, head, SHAFT[f + 1] + .62 if f < 5 else UPPER)
    band(m, UPPER, .22, .22)
    band(m, UPPER + .22, .26, .5)


def attic(m, w):
    """Two floors behind an engaged colonnade, under the deep main cornice."""
    z0 = UPPER + .48
    for k, c in enumerate(ENDS):
        x0, x1 = (W, LEFT) if k == 0 else (RIGHT, E)
        for a, b in ((x0, x0 + 1.72), (x1 - 1.72, x1)):
            pier(m, a, b, z0, 43.95, GLAZED, .08)
        for f, (z, h) in enumerate(((38.35, 2.1), (41.65, 1.95))):
            for i, (d, width) in enumerate(((-1.24, .72), (0, 1.1), (1.24, .72))):
                window(m, w, c + d - W, z, width, h, occupied(f + 10, 8 * k + i // 2, 2))
            for d in (-.73, .73):
                m.box(c + d, SKIN - .13, z, .26, .3, h, TRIM, top=False, bottom=False)
        spandrel(m, c, 3.5, 40.45, 41.65, False)
        m.box(c, FRONT - .02, 40.7, 1.7, .7, .3, TRIM)
        if m.detail:
            m.box(c, FRONT - .02, 41.0, 1.1, .5, .22, TRIM)
            for d in (-.7, .7):
                m.box(c + d, FRONT, 40.2, .2, .5, .5, TRIM)
    for i in range(6):
        x = LEFT + BAY * i
        a, b = x - (.02 if i == 0 else .55), x + (.02 if i == 5 else .55)
        pier(m, a, b, z0, 43.95, TERRA, -.12)
        if 0 < i < 5:
            m.column(x, FRONT + .1, z0 + .4, .42, 5.1, TRIM, 12 if m.detail else 6, .37, cap=False)
            m.box(x, FRONT + .05, 43.4, 1.05, .75, .5, TRIM)
            if m.detail:
                m.box(x, FRONT + .05, z0, 1.05, .75, .4, TRIM)
    for i, x in enumerate(BAYS):
        for f, (z, h) in enumerate(((38.35, 2.3), (41.65, 1.95))):
            window(m, w, x - W, z, 1.95, h, occupied(f + 10, i + 1, 2))
        spandrel(m, x, BAY - 1.1, 40.65, 41.65, False)
    band(m, 43.9, .6, .14, TERRA)
    band(m, 44.5, .3, .45, x0=W - .2)
    # Lidar puts the cornice edge 1.8 m out from the wall, 46.0 m up.
    out = 1.8
    m.box((W - .75 + E) / 2, (FRONT - out + SKIN + 1) / 2, 45.3, E - W + .75, SKIN + 1 - FRONT + out, .5, TRIM)
    m.box((W - .85 + E) / 2, FRONT - out / 2 + .2, 45.8, E - W + .85, out + .6, .2, TERRA)
    if m.detail:
        for i in range(34):
            m.box(W + .3 + i * .92, FRONT - .85, 44.8, .42, 1.7, .5, TRIM, top=False)
        for i in range(3):
            m.box(W - .35, FRONT + .1 + i * .6, 44.8, .7, .36, .5, TRIM, top=False)


def escape(m):
    """The fire escape on the fifth centre bay. Landings follow the lidar."""
    x0, x1, y0, y1 = 5.3, 8.75, FRONT - 1.25, FRONT - .02
    xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
    for i, z in enumerate(LANDINGS):
        z += .05
        m.box(xm, ym, z, x1 - x0, y1 - y0, .1, STEEL)
        if m.detail:
            for h in (.55, 1.0):
                m.box(xm, y0, z + h, x1 - x0, .05, .05, STEEL)
                for x in (x0, x1):
                    m.box(x, ym, z + h, .05, y1 - y0, .05, STEEL)
            for j in range(12):
                x = x0 + (x1 - x0) * j / 11
                m.quad((x - .02, y0, z + .1), (x + .02, y0, z + .1), (x + .02, y0, z + 1), (x - .02, y0, z + 1), STEEL)
        else:
            m.quad((x0, y0, z + .9), (x1, y0, z + .9), (x1, y0, z + 1.05), (x0, y0, z + 1.05), STEEL)
        if i + 1 < len(LANDINGS):
            up, s = LANDINGS[i + 1] + .1, 1 if i % 2 else -1
            a, b = xm - s * 1.35, xm + s * .75
            for y in (y0 + .2, y0 + .72) if m.detail else (y0 + .4,):
                m.beam((a, y, z + .1), (b, y, up), .055, STEEL, 4)
            for j in range(1, 10) if m.detail else ():
                t = j / 10
                x, h = a + (b - a) * t, z + .1 + (up - z - .1) * t
                m.quad((x - .1, y0 + .2, h), (x + .1, y0 + .2, h), (x + .1, y0 + .72, h), (x - .1, y0 + .72, h), STEEL)
    # Work lights on the landings light the facade after dark.
    for z in LANDINGS[1::2]:
        m.light(x0 + .3, y0 + .2, z + 2.4, 3.2, "ffc27a", True)
    m.beam((x1 - .3, y0 + .3, 41.3), (x1 - .3, y0 + .3, 45.3), .06, STEEL, 4)


def marquee(m):
    """Angled canopy with blank readerboards and a plain blue globe."""
    y, tip = FRONT, -26.35
    plan = [(-4.1, y), (-1.05, tip), (.55, tip), (3.35, y)]
    m.prism(plan, 3.75, 5.65, RED, cap="7d3030")
    soffit = [(px, py, 3.74) for px, py in plan]
    m.quad(*soffit[::-1], "4a3d52")
    for a, b in zip(plan[::2], plan[1::2]):
        w = m.wall(a, b)
        s = w.length / 2
        w.panel(s, 4.12, w.length - .7, 1.12, lit("f1ead8"), .04)
        for z in (3.86, 5.38):
            w.panel(s, z, w.length - .15, .1, lit("e0584c" if z > 5 else "6aa5ea"), .05)
        # A blank raised fascia stands where the letters were.
        w.box(s + (.35 if a[1] == y else -.35), 5.65, w.length - 1.5, .22, .62, BLUE, -.3)
        if m.detail:
            for i in range(1, 4):
                w.panel(s, 4.12 + .28 * i, w.length - .7, .025, "8b8172", .05)
            for e in (.2, w.length - .2):
                w.panel(e, 4.05, .18, 1.25, BLUE, .06)
    # Nose, stepped fin and globe at the tip.
    m.wall(*plan[1:3]).panel(.8, 3.9, 1.2, 1.6, BLUE, .05)
    m.box(-.25, -24.4, 5.65, .5, 2.2, .4, RED)
    m.ellipsoid(-.25, -25.55, 6.0, .72, .72, .68, metal("3f7fc4"), 14 if m.detail else 8, 8 if m.detail else 4)
    if m.detail:
        for i in range(6):
            for j in range(3):
                x, yy = -2.4 + i * .86, -23.2 - j * .8
                if (yy - y) > -(3.5 if -1 < x < .5 else 2.6 - .6 * abs(x + .25)):
                    m.box(x, yy, 3.69, .14, .14, .05, lit("ffdc9a"))
    m.light(-.25, -24.6, 3.2, 7, "ffcf96")


def rear(m):
    """Buff brick above the auditorium, with paired sashes on each floor."""
    w = m.wall((E, BACK), (W, BACK))
    columns = [(13.1, 1.1), (9.1, 1.3), (6.1, 1.15), (4.6, 1.15), (2.8, 1.15), (1.3, 1.15), (-.5, 1.15), (-2.0, 1.15),
               (-3.8, 1.15), (-5.3, 1.15), (-7.1, 1.15), (-8.6, 1.15), (-11.2, 1.5), (-14, .8)]
    for f, z in enumerate((23.35, 27.05, 30.75, 34.45, 38.2, 41.95)):
        for i, (x, width) in enumerate(columns):
            if z < 24 and x < -8:
                continue                       # hidden by the north stair block
            window(m, w, E - x, z, width, 1.95, occupied(f + 6, i, 3))
            if m.detail:
                w.panel(E - x, z - .14, width + .2, .14, "8d7660", .06)
    m.box(-.3, BACK + .04, 44.9, 30.2, .12, .3, "8d7660")
    for i, z in enumerate((22.9, 26.6, 30.3, 34.0, 37.75, 41.5)):
        m.box(9.1, BACK + .55, z, 3.0, 1.1, .1, RUST)
        if m.detail:
            for h in (.5, 1.0):
                m.box(9.1, BACK + 1.08, z + h, 3.0, .05, .05, RUST)
                for x in (7.6, 10.6):
                    m.box(x, BACK + .55, z + h, .05, 1.1, .05, RUST)
            for j in range(7):
                m.box(7.6 + j * .5, BACK + 1.08, z + .1, .04, .04, .9, RUST, top=False, bottom=False)
        if i:
            s = 1 if i % 2 else -1
            m.beam((9.1 - s * 1.2, BACK + .7, z - 3.6), (9.1 + s, BACK + .7, z + .05), .09, RUST, 4)


def rooftop(m):
    """Parapets, stair and lift penthouse, raised deck and equipment."""
    z = TOP - .4
    def wall(x0, y0, x1, y1, top, tint, low=z):
        m.box((x0 + x1) / 2, (y0 + y1) / 2, low, x1 - x0, y1 - y0, top - low, tint, bottom=False)
    wall(W, -21.5, W + .35, -19.1, 46.8, SIDE)
    wall(E - .35, -21.5, E, -17.8, 46.8, GLAZED)
    wall(-8.35, BACK - .4, -2.95, BACK, 47.1, TAN)
    # Penthouse at the north-east corner.
    wall(W, -19.1, -8.35, BACK, 50.4, TAN)
    for x0, y0, x1, y1 in ((W, -19.1, -8.35, -18.8), (W, BACK - .3, -8.35, BACK),
                           (W, -18.8, W + .3, BACK - .3), (-8.65, -18.8, -8.35, BACK - .3)):
        wall(x0, y0, x1, y1, 50.8, "9c846b", 50.4)
    wall(-14.9, -12.2, -14.1, -9.8, 52.7, TAN, 50.4)
    for x, y, a, b, h in ((-12.9, -10.2, 2.0, 3.2, 1.6), (-10.4, -16.2, 2.0, 2.6, 1.45), (-13.2, -15.6, 2.4, 2.8, 1.15),
                          (-10.6, -10.8, 1.1, 1.3, 1.7)):
        m.box(x, y, 50.4, a, b, h, UNIT, bottom=False)
    w = m.wall((-8.35, BACK), (W, BACK))
    for s in (4.5, 5.5):
        w.panel(s, 48.7, .55, .9, PANE, .05)
    m.wall((-8.35, -19.1), (-8.35, BACK)).panel(2, 45.7, 1.0, 2.1, "5c5a55", .05)
    # Raised deck across the southern two thirds.
    wall(-2.9, -17.8, E, BACK, 47.1, DECK)
    units = [(-1.4, -9.9, 1.6, 4.0, 1.7), (2.1, -9.6, 2.7, 4.6, 1.6), (5.9, -9.0, 4.0, 3.8, 1.65),
             (3.8, -15.4, 7.8, 2.6, 1.4), (2.3, -12.9, 2.6, 1.6, 1.6), (12.3, -9.2, 3.0, 3.4, 2.3),
             (13.4, -12.5, 3.2, 2.4, 1.6), (13.0, -15.6, 4.2, 2.3, 2.05), (-2.0, -15.7, .8, .8, 1.9)]
    for x, y, a, b, h in units:
        m.box(x, y, 47.1, a, b, h, UNIT, bottom=False)
        if m.detail and a > 1.5:
            n = max(1, round(a / 1.5))
            for i in range(n):
                m.column(x - a / 2 + a * (i + .5) / n, y, 47.1 + h, .48, .1, "55595a", 10)
    if m.detail:
        m.box(8.4, -12.2, 47.1, .35, 9.4, .3, UNIT, bottom=False)
        m.box(4, -13.8, 47.1, 9, .3, .25, UNIT, bottom=False)


def theatre(m):
    """Concrete auditorium, its trussed roof strip and the taller stagehouse."""
    eave, ridge, mid = 20.7, 21.6, .2
    girder, stage = -2.0, 12.3
    # Walls. The stagehouse covers the east end of the auditorium.
    for x, s in ((NORTH, -1), (SOUTH, 1)):
        for y0, y1, top in ((BACK, stage, 21.1), (stage, REAR, 25.5)):
            p = [(x, y0, 0), (x, y1, 0), (x, y1, top), (x, y0, top)]
            m.quad(*(p if s > 0 else p[::-1]), CONCRETE)
        for y in (-1.0, 2.6, 6.2, 9.8, 13.6, 17.4, 21.4):
            m.box(x + s * .1, y, 0, .22, .7, 25.2 if y > stage else 20.8, RIB, bottom=False)
        m.box(x - s * .15, (girder + stage) / 2, 20.6, .3, stage - girder, .5, CONCRETE, bottom=False)
        m.box(x - s * .15, (stage + REAR) / 2, 24.2, .3, REAR - stage, 1.3, CONCRETE, bottom=False)
    for y0, y1, z0, z1 in ((girder + .9, stage, eave, ridge), (stage + .3, REAR - .3, 24.3, 24.65)):
        m.quad((NORTH, y0, z0), (mid, y0, z1), (mid, y1, z1), (NORTH, y1, z0), ROOF)
        m.quad((mid, y0, z1), (SOUTH, y0, z0), (SOUTH, y1, z0), (mid, y1, z1), ROOF)
    # Low strip behind the office block, crossed by roof beams.
    m.quad((NORTH, BACK, 19), (E, BACK, 19), (E, girder, 19), (NORTH, girder, 19), ROOF)
    m.box((-9.6 + SOUTH) / 2, girder + .45, 18.9, SOUTH + 9.6, .9, 3.3, CONCRETE, bottom=False)
    for x in (-8.1, -5.0, -1.8, 2.0, 5.0, 9.1):
        m.box(x, (BACK + girder) / 2, 20.3, .5, girder - BACK, .9, CONCRETE)
    # South exit wing and the north stair block fill the lot line.
    m.box((SOUTH + E) / 2, (BACK - .9) / 2, 0, E - SOUTH, -.9 - BACK, 19.05, CONCRETE, bottom=False)
    m.box(-12.55, (BACK - .9) / 2, 0, 5.9, -.9 - BACK, 23.2, CONCRETE, bottom=False)
    for x, y, a, b in ((-12.55, -1.05, 5.9, .3), (W + .15, (BACK - 1.2) / 2, .3, -1.2 - BACK),
                       (-9.75, (BACK - 1.2) / 2, .3, -1.2 - BACK)):
        m.box(x, y, 23.2, a, b, .6, CONCRETE, bottom=False)
    m.box(-11.8, .1, 20.7, 2.1, 2, 2.6, CONCRETE, bottom=False)
    # Stagehouse front and alley wall, with fan room and vents above.
    m.quad((NORTH, stage, 20.5), (SOUTH, stage, 20.5), (SOUTH, stage, 25.5), (NORTH, stage, 25.5), CONCRETE)
    m.quad((SOUTH, REAR, 0), (NORTH, REAR, 0), (NORTH, REAR, 25.5), (SOUTH, REAR, 25.5), CONCRETE)
    for y in (stage + .15, REAR - .15):
        m.box(.1, y, 24.2, SOUTH - NORTH, .3, 1.3, CONCRETE, bottom=False)
    m.box(10.95, 14.1, 24.2, 4.2, 3.7, 3.5, CONCRETE, bottom=False)
    n = 12 if m.detail else 6
    m.column(11.1, 13.7, 27.7, .8, .7, RIB, n)
    for x, y in ((-1.0, 5.55), (1.2, 5.65)):
        m.column(x, y, 21.2, .5, .85, "a5835f", n, cap=False)
        m.column(x, y, 22.0, .8, .22, "8b5f45", n, .1)
    m.box(8.7, 1.6, 20.8, 2.0, 1.8, 1.45, UNIT, bottom=False)
    for x, y, r, h in ((-5.5, 20.6, .4, 1.45), (-3.5, 21, .4, 1.45), (-5.1, 17.4, .5, .7), (5.6, 17.3, .5, .7)):
        m.column(x, y, 24.4, r, h, "a5835f", 8 if m.detail else 5)
    if m.detail:
        for x in (-7.2, 8.0, 11.2):
            m.column(x, -4.4, 19, .45, 1.5, UNIT, 10)


def alley(m):
    """Exit stairs in the side passages and the ladder up the stage wall."""
    m.quad((-15.2, -.9, .04), (NORTH, -.9, .04), (NORTH, REAR, .04), (-15.2, REAR, .04), "8d8a84")
    m.quad((SOUTH, -.9, .04), (15.1, -.9, .04), (15.1, REAR, .04), (SOUTH, REAR, .04), "8d8a84")
    path = [(-.7, 13.3), (1.6, 13.0), (5.1, 9.6), (6.6, 9.5), (13, 5.4), (15.6, 4.8), (21, .2)]
    for x, side in ((-13.65, -1), (13.85, 1)):
        a, b = x - .6, x + .6
        for (y0, z0), (y1, z1) in zip(path, path[1:]):
            m.quad((a, y0, z0), (b, y0, z0), (b, y1, z1), (a, y1, z1), RUST)
            m.quad((b, y0, z0 - .12), (a, y0, z0 - .12), (a, y1, z1 - .12), (b, y1, z1 - .12), RUST)
            if m.detail:
                for h in (.0, 1.0):
                    m.beam((x + side * .6, y0, z0 + h), (x + side * .6, y1, z1 + h), .05, RUST, 4)
                m.beam((x + side * .6, y0, z0), (x + side * .6, y0, z0 + 1), .04, RUST, 4)
    w = m.wall((SOUTH, REAR), (NORTH, REAR))
    for x, z, a in ((9.6, 22.4, 3.4), (10.2, 8.6, 2.4), (10.2, 4.6, 2.4)):
        m.box(x, REAR + .55, z, a, 1.1, .1, RUST)
        if m.detail:
            for h in (.5, 1.0):
                m.box(x, REAR + 1.08, z + h, a, .05, .05, RUST)
                for e in (-a / 2, a / 2):
                    m.box(x + e, REAR + .55, z + h, .05, 1.1, .05, RUST)
        w.panel(SOUTH - x, z + .12, 1.0, 2.1, "5a5651", .05)
    m.box(11.1, REAR + .2, 4.7, .45, .08, 17.8, RUST, top=False, bottom=False)
    w.panel(SOUTH - 5, .05, 3.2, 3.3, "5a5651", .05)
    w.panel(SOUTH + 10.4, 7.6, 1.1, 1.6, PANE, .05)
    if m.detail:
        for x in (-12.4, 7.4):
            m.beam((x, REAR + .12, .3), (x, REAR + .12, 24.6), .09, RUST, 5)
        for x in (-5, 0, 5):
            m.box(x, REAR + .35, 5.6, .35, .5, .25, RUST)
    m.light(5, REAR + .8, 3.9, 4, "ffd09a", True)


def build(m):
    w = m.wall((W, SKIN), (E, SKIN))
    body(m)
    street(m)
    base(m, w)
    shaft(m, w)
    attic(m, w)
    escape(m)
    marquee(m)
    rear(m)
    rooftop(m)
    theatre(m)
    alley(m)
