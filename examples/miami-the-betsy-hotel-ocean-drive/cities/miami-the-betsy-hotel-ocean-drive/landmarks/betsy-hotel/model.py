"""The Betsy Hotel, 1440 Ocean Drive, Miami Beach. L. Murray Dixon, 1942.

Ocean Drive is on the negative Y side and +X runs north along it. The outline,
roof levels and hoods follow the federal lidar. Openings are drawn by eye.
"""
from hashlib import sha256
from math import cos, pi, sin

from art import glass, leaf, metal, warm, water


def north(y):
    """The side-street wall is not square to the other three."""
    return 13.2 - .1638 * y


SOUTH, WEST, MAIN, FACE = -18.65, 15.05, -21.2, -23.1
COURT_W, COURT_E = 3.1, -6.75
P0, P1 = -9.1, 7.4                       # the portico sits between two gabled wings

PLACE = dict(
    name="The Betsy Hotel",
    at=[-80.1299, 25.78653],
    angle=82.1,
    group="attraction",
    view=[1, -7, 7, 19.95, 62, -106],
    detail=60,
    replace=[[[SOUTH, FACE], [north(FACE), FACE], [north(WEST), WEST], [SOUTH, WEST]]],
    lot=dict(ground=[[-19.6, -25.3], [18.0, -25.3], [10.95, 15.2], [-19.6, 15.2]], surface="plaza"),
)

WALL = "f3f0e9"
SHADE = "e6e1d8"
TRIM = "fbf9f4"
TAUPE = "a99f94"
SHUTTER = "a39b92"
JOINT = "d3cdc3"
ROOF = "e9e8e3"
DECK = "8d8072"
GREY = "85878a"
CLOTH = "d9cdbb"
STRIPE = ("f7f5f0", "96928c")
IRON = metal("33322f")
PANE = glass("46565f")
LAMP = warm("56646b")
FLOOR = .85
SILLS = (5.75, 8.8)


def occupied(*key):
    """The same scattered rooms are lit in both versions."""
    seed = "/".join(f"{k:.1f}" for k in key).encode()
    return sha256(seed).digest()[0] < 70


def sash(m, w, s, z, width, h, tag, shutters=False, across=4, out=.05, lit=None):
    on = occupied(tag, s, z) if lit is None else lit
    if m.detail:
        w.panel(s, z - .09, width + .2, h + .18, TRIM, out)
    w.panel(s, z, width, h, LAMP if on else PANE, out + .04)
    if m.detail:
        for i in range(1, across):
            wide = .1 if across == 4 and i == 2 else .04
            w.panel(s - width / 2 + width * i / across, z, wide, h, TRIM, out + .07)
        for i in range(1, 4):
            w.panel(s, z + h * i / 4 - .02, width, .06 if i == 2 else .035, TRIM, out + .075)
        w.box(s, z - .2, width + .3, .2, .12, TAUPE, out=.05)
    if shutters:
        for side in (-1, 1):
            c = s + side * (width / 2 + .36)
            w.panel(c, z - .05, .52, h + .1, SHUTTER, .08)
            if m.detail:
                for i in range(1, 7):
                    w.panel(c, z + h * i / 7, .42, .035, "8b837a", .1)


def french(m, w, s, z, width, h, tag, across=4, up=5, lit=None):
    """Tall gridded ground-floor glazing."""
    on = occupied(tag, s, z) if lit is None else lit
    w.panel(s, z, width + .24, h + .12, TRIM, .04)
    w.panel(s, z + .08, width, h - .08, LAMP if on else PANE, .08)
    if m.detail:
        for i in range(1, across):
            w.panel(s - width / 2 + width * i / across, z, .05, h, TRIM, .11)
        for i in range(1, up):
            w.panel(s, z + h * i / up, width, .045, TRIM, .115)


def hood(m, w, s, z, width, reach, drop, tint, stripes=0):
    """A sloped canopy with a valance. Seen from below as well."""
    top, lip = z, z - drop
    n = stripes if stripes and m.detail else 1
    for i in range(n):
        a, b = s - width / 2 + width * i / n, s - width / 2 + width * (i + 1) / n
        c = STRIPE[i % 2] if n > 1 else tint
        p = [w.pt(a, lip, reach), w.pt(b, lip, reach), w.pt(b, top, .06), w.pt(a, top, .06)]
        m.quad(*p, c)
        if m.detail:
            w.panel((a + b) / 2, lip - .2, b - a, .2, c, reach)
    if not m.detail:
        return
    a, b = s - width / 2, s + width / 2
    p = [w.pt(a, lip, reach), w.pt(b, lip, reach), w.pt(b, top, .06), w.pt(a, top, .06)]
    m.quad(*[(x, y, q - .03) for x, y, q in p[::-1]], tint)
    if m.detail:
        for e, flip in ((a, False), (b, True)):
            t = [w.pt(e, lip, .06), w.pt(e, lip, reach), w.pt(e, top, .06)]
            m.tri(*(t if flip else t[::-1]), tint)


def body(m):
    ring = [(SOUTH, MAIN), (north(MAIN), MAIN), (north(WEST), WEST), (SOUTH, WEST),
            (SOUTH, COURT_W), (-.1, COURT_W), (1.25, COURT_E), (SOUTH, COURT_E)]
    m.prism(ring, 0, 12, WALL, cap=ROOF)
    # The ocean side carries a timber deck above the flat roof.
    m.prism([(SOUTH + .3, -20.9), (8, -20.9), (8, -7.05), (SOUTH + .3, -7.05)], 12, 12.88, SHADE, cap=DECK)
    m.prism([(8, -20.9), (north(-20.9) - .3, -20.9), (north(-2) - .3, -2), (8, -2)], 12, 12.42, SHADE, cap=DECK)

    def parapet(a, b, top, depth=.3):
        w = m.wall(a, b)
        w.box(w.length / 2, 12, w.length, depth, top - 12, WALL, out=-depth / 2)
        if m.detail:
            w.box(w.length / 2, top - .02, w.length, depth + .14, .1, TRIM, out=-depth / 2)

    parapet((SOUTH, MAIN), (north(MAIN), MAIN), 13.5)
    parapet((north(MAIN), MAIN + .3), (north(-16), -16), 13.58)
    parapet((north(-16), -16), (north(3.5), 3.5), 14.05)
    parapet((north(3.5), 3.5), (north(WEST), WEST), 13.58)
    parapet((north(WEST) - .3, WEST), (SOUTH + .3, WEST), 12.85)
    parapet((SOUTH, WEST), (SOUTH, COURT_W), 13.6)
    parapet((SOUTH + .3, COURT_W), (-.1, COURT_W), 13.62)
    parapet((-.1, COURT_W), (1.25, COURT_E), 14.05)
    parapet((1.25, COURT_E), (-15.5, COURT_E), 14.9)
    parapet((-15.5, COURT_E), (SOUTH + .3, COURT_E), 13.6)
    parapet((SOUTH, COURT_E), (SOUTH, MAIN + .3), 14.2)


def wing(m, x0, x1, peak, tag):
    """One pedimented end of the front."""
    slant = x1 > 0
    back = north(MAIN) if slant else x1
    ring = [(x0, FACE), (x1, FACE), (back, MAIN), (x0, MAIN)]
    m.prism(ring, 0, 11.3, WALL, cap=False)
    mid, front, rear = (x0 + x1) / 2, FACE - .42, MAIN
    m.tri((x0, FACE, 11.3), (x1, FACE, 11.3), (mid, FACE, peak), WALL)
    a, b = x0 - .22, x1 + .22
    m.quad((a, front, 11.3), (mid, front, peak + .08), (mid, rear, peak + .08), (a, rear, 11.3), ROOF)
    m.quad((mid, front, peak + .08), (b, front, 11.3), (b, rear, 11.3), (mid, rear, peak + .08), ROOF)
    if m.detail:
        m.quad((a, front, 11.3), (a, rear, 11.3), (b, rear, 11.3), (b, front, 11.3), SHADE)
    # Raking cornice and the horizontal band under it.
    for p, q in (((a, 11.3), (mid, peak + .08)), ((mid, peak + .08), (b, 11.3))):
        m.quad((p[0], front, p[1] - .26), (q[0], front, q[1] - .26), (q[0], front, q[1]), (p[0], front, p[1]), TAUPE)
        if m.detail:
            m.quad((p[0], front + .01, p[1] - .27), (p[0], FACE, p[1] - .27),
                   (q[0], FACE, q[1] - .27), (q[0], front + .01, q[1] - .27), SHADE)
    m.box(mid, FACE - .16, 11.02, x1 - x0 + .3, .36, .28, TAUPE)
    w = m.wall((x0, FACE), (x1, FACE))
    half = w.length / 2
    # Fanlight in the pediment.
    n = 8 if m.detail else 4
    for r, tint, out in ((.62, TAUPE, .05), (.48, PANE, .09)):
        for i in range(n):
            m.tri(w.pt(half, 11.62, out), w.pt(half + r * cos(pi * i / n), 11.62 + r * sin(pi * i / n), out),
                  w.pt(half + r * cos(pi * (i + 1) / n), 11.62 + r * sin(pi * (i + 1) / n), out), tint)
    for z in SILLS:
        for s in (half - 2.35, half + 2.35):
            sash(m, w, s, z, 1.75, 1.6, tag, True)
    # Restaurant windows under one broad awning.
    w.panel(half, FLOOR, w.length - 1.1, 3.15, "b5a798", .02)
    for i in range(3):
        french(m, w, half + (i - 1) * 2.75, FLOOR + .12, 2.2, 2.85, tag, 5, 5, lit=i != 1)
    hood(m, w, half, 4.42, w.length - .9, 1.95, 1.25, STRIPE[0], 27)
    if m.detail:
        for s in (.55, half, w.length - .55):
            w.box(s, 4.5, .42, .3, .2, TRIM, out=.12)
        for s in (.3, w.length - .3):
            w.box(s, 2.55, .2, .2, .5, IRON, out=.12)
    m.light(mid, FACE - 1, 2.9, 4.2, "ffc27d")


def portico(m):
    bay = (P1 - P0) / 5
    n = 10 if m.detail else 6
    back, front = FACE + .45, FACE
    for i in range(5):
        c = P0 + bay * (i + .5)
        half = bay / 2 - .23
        arc = [(c + half * cos(pi * j / n), 6.95 + .95 * sin(pi * j / n)) for j in range(n + 1)]
        for (a, za), (b, zb) in zip(arc, arc[1:]):
            m.quad((b, front, zb), (a, front, za), (a, front, 8.05), (b, front, 8.05), WALL)
            m.quad((a, front, za), (b, front, zb), (b, back, zb), (a, back, za), SHADE)
            m.quad((a, back, za), (b, back, zb), (b, back, 8.05), (a, back, 8.05), SHADE)
    for i in range(6):
        x = P0 + bay * i
        shift = .23 if i == 0 else -.23 if i == 5 else 0
        m.box(x + shift, FACE + .225, FLOOR, .46, .45, 6.95 - FLOOR, TRIM)
        # Spandrel between neighboring arches.
        m.box(x + shift, FACE + .225, 6.95, .46, .45, 1.1, WALL)
        if m.detail:
            m.box(x + shift, FACE + .225, 6.7, .64, .6, .13, TAUPE)
            m.box(x + shift, FACE + .225, 6.83, .56, .54, .12, TRIM)
            m.box(x + shift, FACE + .225, FLOOR, .6, .58, .22, TAUPE)
    mid = (P0 + P1) / 2
    wide = P1 - P0
    m.box(mid, (MAIN + FACE) / 2 - .02, 8.05, wide, MAIN - FACE + .04, .3, WALL, top=False)
    m.box(mid, (MAIN + FACE) / 2 - .2, 8.35, wide + .3, MAIN - FACE + .4, .2, TRIM)
    m.box(mid, (MAIN + FACE) / 2 - .3, 8.55, wide + .5, MAIN - FACE + .6, .15, TAUPE, top="c9c5bd")
    # Balcony rail.
    y = FACE - .42
    m.box(mid, y, 9.5, wide, .07, .07, TRIM)
    if m.detail:
        m.box(mid, y, 8.85, wide, .05, .05, TRIM)
        for i in range(11):
            x = P0 + wide * i / 10
            m.box(x, y, 8.7, .08, .08, .82, TRIM)
            if i < 10:
                e = x + wide / 10
                for za, zb in ((8.88, 9.5), (9.5, 8.88)):
                    m.beam((x, y, za), (e, y, zb), .022, TRIM, 3)

    # The wall behind the arcade, with its shuttered upper windows.
    w = m.wall((P0, MAIN), (P1, MAIN))
    if m.detail:
        for i in range(17):
            w.panel(w.length / 2, 1.2 + i * .4, w.length, .035, JOINT, .012)
    for i in range(5):
        s = bay * (i + .5)
        if i != 2:
            sash(m, w, s, SILLS[0] - .05, 1.15, 1.55, 3, True, 2)
            french(m, w, s, FLOOR, 1.5, 3.1, 3, 3, 5, lit=i in (1, 3))
    door = w.length / 2
    w.box(door, FLOOR, 2.5, .24, 3.25, TAUPE, out=.1)
    w.panel(door, FLOOR, 1.7, 2.75, LAMP, .25)
    if m.detail:
        w.panel(door, FLOOR, .1, 2.75, TRIM, .28)
        for i in range(1, 5):
            w.panel(door, FLOOR + i * .55, 1.7, .05, TRIM, .285)
        for side in (-1, 1):                # a broken pediment
            m.beam(w.pt(door + side * 1.4, 4.15, .24), w.pt(door + side * .4, 4.85, .24), .11, TAUPE, 5)
        m.ellipsoid(*w.pt(door, 4.65, .24), .15, .15, .28, TAUPE, 8, 5)
    disc(m, w, door, 6.45, .42, .62, PANE, TAUPE)
    if m.detail:
        for i in (0, 1, 3, 4):              # long hanging lanterns
            x = P0 + bay * (i + .5)
            y = (MAIN + FACE) / 2
            m.beam((x, y, 4.75), (x, y, 8.05), .02, IRON, 3)
            m.box(x, y, 4.0, .34, .34, .6, warm("efd9ae"))
            m.box(x, y, 4.6, .42, .42, .07, IRON)
            m.box(x, y, 3.94, .42, .42, .06, IRON)
    m.light(mid - 4, FACE + 1, 4.2, 5, "ffca8a")
    m.light(mid + 4, FACE + 1, 4.2, 5, "ffca8a")

    # Third floor, set back behind the balcony.
    for i, s in enumerate((1.35, 4.35, 8.25, 12.15, 15.15)):
        if i == 2:
            sash(m, w, s, 9.15, 1.0, 1.25, 4, False, 2)
        else:
            sash(m, w, s, 8.95, 1.7, 1.65, 4, False, 4)
            hood(m, w, s, 10.95, 2.15, .8, .55, STRIPE[0], 9)
    # A blank sign board between two medallions.
    w.box(w.length / 2, 11.5, 5.2, .1, 1.05, TRIM, out=.05)
    if m.detail:
        w.panel(w.length / 2, 11.6, 5.0, .85, "e4dfd5", .115)
    for s in (1.0, w.length - 1.0):
        disc(m, w, s, 11.95, .42, .55, "ddd6ca", TAUPE)
    w.box(w.length / 2, 13.02, w.length, .2, .14, TAUPE, out=.1)


def disc(m, w, s, z, rx, rz, tint, rim):
    n = 14 if m.detail else 8
    for k, color, out in ((1.22, rim, .05), (1, tint, .09)):
        ring = [w.pt(s + k * rx * cos(2 * pi * i / n), z + k * rz * sin(2 * pi * i / n), out) for i in range(n)]
        for i in range(1, n - 1):
            m.tri(ring[0], ring[i], ring[i + 1], color)


def sides(m):
    # Side street. Hoods shade six stacks of rooms.
    w = m.wall((north(FACE), FACE), (north(WEST), WEST))
    for z in SILLS:
        for s in (2.6, 6.6, 10.3, 13.9, 17.8, 21.0, 24.4, 27.8, 31.9, 35.8):
            shaded = s in (10.3, 13.9, 17.8, 21.0, 27.8, 31.9)
            sash(m, w, s, z, 1.6 if shaded else 1.0, 1.55, 5, False, 4 if shaded else 2)
            if shaded:
                hood(m, w, s, z + 2.05, 2.0, .75, .5, CLOTH)
    for i, s in enumerate((3.4, 7.2, 11.4, 15.4, 19.4)):
        french(m, w, s, FLOOR, 2.0, 2.8, 6, 4, 5, lit=i in (0, 3))
    for s in (24.4, 27.8, 31.9, 35.8):
        sash(m, w, s, 2.3, 1.2, 1.45, 6, False, 2)

    # Service alley.
    w = m.wall((north(WEST), WEST), (SOUTH, WEST))
    for z in (2.6, *SILLS):
        for i, s in enumerate((1.8, 5.0, 8.4, 11.2, 14.2, 17.0, 20.2, 23.0, 26.4)):
            if z < 5 and i in (1, 4):
                continue
            wide = 1.6 if i % 2 == 0 else .8
            sash(m, w, s, z, wide, 1.5, 7, False, 4 if wide > 1 else 2)
    for s in (5.0, 14.2):
        w.panel(s, .1, 2.6, 2.9, GREY, .05)
        if m.detail:
            for i in range(1, 9):
                w.panel(s, .1 + i * .32, 2.6, .03, "6c6e70", .07)

    # The two ends that face the neighbor.
    for a, b, spots in (((SOUTH, WEST), (SOUTH, COURT_W), (2.4, 6.0, 9.6)),
                        ((SOUTH, COURT_E), (SOUTH, FACE), (2.4, 6.0, 9.6, 14.0))):
        w = m.wall(a, b)
        for z in (2.2, *SILLS):
            for s in spots:
                sash(m, w, s, z, 1.2, 1.5, 8, False, 2)


def court(m):
    """The pool court is open to the south."""
    ring = [(SOUTH, COURT_E), (1.25, COURT_E), (-.1, COURT_W), (SOUTH, COURT_W)]
    x0, x1, y0, y1 = -17.2, -4.7, -4.3, -.2
    m.cap(ring, .88, "cdbda6", holes=[[(x0, y0), (x0, y1), (x1, y1), (x1, y0)]])
    m.quad((x0, y0, .72), (x1, y0, .72), (x1, y1, .72), (x0, y1, .72), water("2f8f8b"))
    m.quad((SOUTH, COURT_W, 0), (SOUTH, COURT_E, 0), (SOUTH, COURT_E, .88), (SOUTH, COURT_W, .88), SHADE)
    if m.detail:
        for x, y, u, v in ((-10.95, y0 - .15, 12.9, .3), (-10.95, y1 + .15, 12.9, .3),
                           (x0 - .15, -2.25, .3, 4.1), (x1 + .15, -2.25, .3, 4.1)):
            m.box(x, y, .88, u, v, .06, TRIM)
        for y in (-6.5, 2.85):
            for i in range(5):
                m.dome(-16 + i * 3.2, y, .9, .45, .9, leaf("4f7344"), 7, 3)
    w = m.wall((SOUTH, COURT_W), (-.1, COURT_W))
    e = m.wall((1.25, COURT_E), (SOUTH, COURT_E))
    c = m.wall((-.1, COURT_W), (1.25, COURT_E))
    for z in (2.3, *SILLS):
        for x in (-16.1, -11.2, -8.1, -2.8):
            sash(m, w, x - SOUTH, z, 1.6, 1.55, 9)
            hood(m, w, x - SOUTH, z + 2.2, 2.3, 1.25, .85, CLOTH)
        for x in (-16.8, -13.6, -9.7, -6.7, -2.8):
            sash(m, e, 1.25 - x, z, 1.6, 1.55, 10)
            hood(m, e, 1.25 - x, z + 2.2, 2.2, 1.3, .9, CLOTH)
        for s in (2.4, 5.6):
            sash(m, c, s, z, 1.2, 1.55, 11, False, 2)
    m.light(-11, -2.2, 1, 6, "8fd6d2")


def rooftop(m):
    # Stair penthouse and the square tower that marks the skyline.
    m.box(4.7, -11.1, 12.0, 7.8, 8.6, 3.4, WALL, top=ROOF)
    x, y = 5.4, -13.4
    m.box(x, y, 15.4, 3.1, 3.9, 3.95, WALL, top=ROOF)
    m.box(x, y, 19.3, 3.35, 4.15, .2, TAUPE, top=ROOF)
    for a, b in (((x - 1.55, y - 1.95), (x + 1.55, y - 1.95)), ((x + 1.55, y - 1.95), (x + 1.55, y + 1.95)),
                 ((x + 1.55, y + 1.95), (x - 1.55, y + 1.95)), ((x - 1.55, y + 1.95), (x - 1.55, y - 1.95))):
        w = m.wall(a, b)
        disc(m, w, w.length / 2, 17.7, .48, .62, "ddd6ca", TAUPE)
    if m.detail:
        w = m.wall((.8, -15.4), (8.6, -15.4))
        french(m, w, 2.0, 12.88, 1.8, 2.1, 12, 3, 4, lit=True)
        french(m, w, 5.9, 12.88, 1.8, 2.1, 12, 3, 4, lit=False)
    # Plant room screen at the south end and equipment on the link roof.
    m.box(-16.75, -12.4, 12.88, 2.6, 9.6, 2.05, "c9c6bf", top=GREY)
    m.box(-16.75, -18.0, 12.88, 2.6, 3.0, 2.3, WALL, top=ROOF)
    m.box(3.4, -.4, 12, 3.4, 2.0, 1.25, "b9babb", top=GREY)
    m.box(2.6, 10.8, 12, 2.4, 1.1, 1.1, "c4c5c5", top=GREY)
    m.box(4.2, -4.2, 12, 2.6, 2.2, 1.35, "c4c5c5", top=GREY)
    if m.detail:
        for i in range(4):
            m.column(-16.75, -8.9 - i * 2.2, 14.93, .62, .14, IRON, 10)
        for px, py in ((-13.5, 5.6), (-10.6, 5.6), (-7.2, 6.2), (-3, 5.2), (-13.0, 7.8), (-7.3, 8.1),
                       (.2, 5.2), (10.0, 6.4)):
            m.box(px, py, 12, 1.0, .85, 1.1, "c4c5c5", top=GREY)
            m.column(px, py, 13.1, .34, .05, IRON, 8)
    # Parasols on the ocean deck.
    for px in (-9.4, -6.1, -2.8):
        r = 1.35
        m.column(px, -18.3, 14.95, r, .55, "b0714c", 8 if m.detail else 6, upper=0, phase=pi / 8)
        if m.detail:
            m.column(px, -18.3, 14.94, .02, .0101, "8c5a3d", 8, upper=r, cap=False, phase=pi / 8)
            m.column(px, -18.3, 12.88, .04, 2.5, TRIM, 5, cap=False)
            m.column(px, -18.3, 12.88, .45, .75, "6e5f50", 8)
            for q in range(4):
                a = pi * q / 2 + .5
                m.box(px + cos(a), -18.3 + sin(a), 12.88, .45, .45, .45, "ece7dc", a)
    # Two pale shade sails.
    for t in (((8.8, -2.4, 14.7), (13.0, -3.4, 15.2), (9.4, -8.6, 15.6)),
              ((9.4, -8.8, 15.9), (12.6, -14.6, 15.3), (9.0, -16.2, 15.5))):
        m.tri(*t, "e8dfcd")
        m.tri(*[(a, b, c - .03) for a, b, c in t[::-1]], "d8cebb")
        if m.detail:
            for a, b, c in t:
                m.box(a, b, 12, .09, .09, c - 12, TRIM)
    if m.detail:
        for i in range(12):
            m.dome(-13.4 + 2.2 * i + (.5 if i > 6 else 0), -20.35, 12.7, .55, .95 + .25 * sin(i * 2.1), leaf("557a45"), 7, 3)
        for i in range(5):                  # string lights over the bar
            m.box(-12 + i * 5, -20.6, 12.88, .07, .07, 2.5, TRIM)
        for i in range(4):
            m.wire((-12 + i * 5, -20.6, 15.3), (-7 + i * 5, -20.6, 15.3), .015, "4b463f")
        for i in range(17):
            m.box(-12 + i * 1.25, -20.6, 15.15, .1, .1, .12, warm("f5dfb2"))


def terrace(m):
    """A raised dining porch inside the lot line. The public sidewalk is left to the map."""
    edge = -24.65
    for a, b in ((SOUTH, -2.9), (1.2, north(FACE))):
        m.box((a + b) / 2, (edge + FACE) / 2, 0, b - a, FACE - edge, FLOOR, SHADE, top="b98472")
        m.box((a + b) / 2, edge + .08, 1.62, b - a, .09, .08, TRIM)
        if m.detail:
            n = round((b - a) / 1.6)
            for i in range(n + 1):
                x = a + .06 + (b - a - .12) * i / n
                m.box(x, edge + .08, FLOOR, .09, .09, .8, TRIM)
                if i < n:
                    e = x + (b - a - .12) / n
                    for za, zb in ((.95, 1.6), (1.6, .95)):
                        m.beam((x, edge + .08, za), (e, edge + .08, zb), .024, TRIM, 3)
    m.quad((P0, FACE, FLOOR), (P1, FACE, FLOOR), (P1, MAIN, FLOOR), (P0, MAIN, FLOOR), "b98472")
    m.quad((-2.9, FACE, 0), (1.2, FACE, 0), (1.2, FACE, FLOOR), (-2.9, FACE, FLOOR), SHADE)
    for i in range(3):
        m.box(-.85, FACE - .2 - .4 * i, 0, 4.1, .4, FLOOR * (3 - i) / 4, "cfc4b4")
    # Barrel canopy over the steps.
    n = 10 if m.detail else 6
    x, half, y0, y1 = -.85, 1.75, -25.1, MAIN - .3
    arc = [(x + half * cos(pi * i / n), 3.05 + 1.15 * sin(pi * i / n)) for i in range(n + 1)]
    strips = 12 if m.detail else 1
    for j in range(strips):
        a, b = y0 + (y1 - y0) * j / strips, y0 + (y1 - y0) * (j + 1) / strips
        for (xa, za), (xb, zb) in zip(arc, arc[1:]):
            m.quad((xa, a, za), (xa, b, za), (xb, b, zb), (xb, a, zb), STRIPE[j % 2])
    for (xa, za), (xb, zb) in zip(arc, arc[1:]):
        m.quad((xb, y0, zb - .03), (xb, y1, zb - .03), (xa, y1, za - .03), (xa, y0, za - .03), STRIPE[0])
        m.tri((x, y0, 3.05), (xa, y0, za), (xb, y0, zb), STRIPE[0])
    for px in (x - half + .06, x + half - .06):
        m.box(px, y0 + .1, 0, .07, .07, 3.05, metal("8d8a84"))
    if m.detail:
        for px in (-3.25, 1.55):
            m.column(px, FACE - .85, FLOOR, .28, .5, "6d5b4b", 8, .34)
            m.dome(px, FACE - .85, 1.35, .5, .9, leaf("4e7541"), 9, 4)
        for i in range(8):
            px = -17.4 + i * 1.15 if i < 4 else 10 + (i - 4) * 1.15
            px += 0 if i < 4 else .6
            m.box(px, -23.95, 1.5, .55, .55, .05, "5c4b3f")
            m.box(px, -23.95, FLOOR, .08, .08, .66, IRON)


def build(m):
    body(m)
    wing(m, SOUTH, P0, 12.95, 1)
    wing(m, P1, north(FACE), 12.95, 2)
    portico(m)
    sides(m)
    court(m)
    rooftop(m)
    terrace(m)
