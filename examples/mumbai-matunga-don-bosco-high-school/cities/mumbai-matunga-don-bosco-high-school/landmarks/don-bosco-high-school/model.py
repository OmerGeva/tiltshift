"""Secondary section of Don Bosco High School, Matunga.

+X runs south along the block, -Y faces the street, +Y faces the school court.
"""
from math import cos, pi, sin, tau

from art import ashlar, glass, metal, warm

PLACE = dict(
    name="Don Bosco High School",
    at=[72.8573818, 19.02526224],
    angle=-85,
    group="attraction",
    detail=70,
    view=[0, 3, 8, 18.35, 63, -68],
    replace=[[-39.18, -10.36, 39.18, 10.36]],
    lot=dict(
        ground=[[-40.2, -11.4], [40.2, -11.4], [40.2, 11.4], [10, 11.4], [10, 15.6],
                [-10, 15.6], [-10, 11.4], [-40.2, 11.4]],
        surface="plaza",
    ),
)

L, W = 39.18, 10.36      # half of the inferred plan
END = 33.15              # arcade between the two end pavilions
BAYS, PITCH = 17, 3.9
FACE = W - .35           # court wall, just behind the pavilions
BACK = FACE - 2.7        # classroom wall behind the open galleries
PLINTH, FIRST, SECOND, THIRD, ROOF = 1.2, 5.2, 10.05, 13.75, 17.55
PARAPET = 18.45

BLUE = "a2dcec"
PALE = "c0e7ee"
TRIM = "4a7ca3"
NAVY = "2c5079"
STONE = ashlar("bcae98")
CREAM = "efe2bf"
INNER = "a39c89"
SHADE = "5f8ba4"
DARK = glass("33444f")
TERRACE = "cfd0c8"


def occupied(floor, bay, side):
    return (bay * 7 + floor * 5 + side * 3 + bay * bay * floor) % 11 in (0, 4)


def classroom(m, w, s, z, width, h, on, out=.05):
    """Cream louvred casement. The far view keeps the frame and the same lit panes."""
    w.panel(s, z, width, h, CREAM, out)
    pane = warm("b6b49c") if on else DARK
    if not m.detail:
        w.panel(s, z + .16, width - .36, h - .32, pane, out + .05)
        return
    for i in range(4):
        w.panel(s + width * (i - 1.5) * .235, z + .13, width * .18, h - .26, pane, out + .04)
    w.panel(s, z + h * .62, width - .1, .09, CREAM, out + .07)


def ledge(w, z, depth, h, tint, a=0, b=None, out=0):
    b = w.length if b is None else b
    w.box((a + b) / 2, z, b - a, depth, h, tint, out + depth / 2)


def disc(m, w, s, z, r, tint, out, n):
    for i in range(n):
        a, b = tau * i / n, tau * (i + 1) / n
        m.tri(w.pt(s, z, out), w.pt(s + r * cos(a), z + r * sin(a), out),
              w.pt(s + r * cos(b), z + r * sin(b), out), tint)


def arch(m, w, s):
    """Round-headed gallery opening cut through the court wall."""
    r, spring, top, n = 1.36, 7.28, 9.35, 10 if m.detail else 5
    pts = [(s + r * cos(pi * i / n), spring + r * sin(pi * i / n)) for i in range(n + 1)]
    for (a, za), (b, zb) in zip(pts, pts[1:]):
        m.quad(w.pt(b, zb), w.pt(a, za), w.pt(a, top), w.pt(b, top), BLUE)
        if m.detail:
            m.quad(w.pt(a, za), w.pt(b, zb), w.pt(b, zb, -.5), w.pt(a, za, -.5), SHADE)
    rim = [(s + 1.64 * cos(pi * i / n), spring + 1.64 * sin(pi * i / n)) for i in range(n + 1)]
    for (a, za), (b, zb), (c, zc), (d, zd) in zip(pts, pts[1:], rim[1:], rim):
        m.quad(w.pt(b, zb, .06), w.pt(a, za, .06), w.pt(d, zd, .06), w.pt(c, zc, .06), TRIM)


def court(m):
    w = m.wall((END, FACE), (-END, FACE))
    inner = m.wall((END, BACK), (-END, BACK))
    # Two open galleries on a raised stone base.
    m.box(0, (FACE + BACK) / 2, 0, 2 * END, FACE - BACK, PLINTH, STONE, bottom=False)
    m.box(0, (FACE + BACK) / 2, FIRST - .35, 2 * END, FACE - BACK - .5, .35, INNER)
    for i in range(BAYS + 1):
        s = i * PITCH
        half = .59
        a, b = max(0, s - half), min(w.length, s + half)
        w.box((a + b) / 2, PLINTH, b - a, .5, 7.28 - PLINTH, BLUE, -.25)
        # Wall strip between neighboring arches, flush with the spandrels.
        a, b = max(0, s - .59), min(w.length, s + .59)
        w.panel((a + b) / 2, 7.28, b - a, 9.35 - 7.28, BLUE, 0)
        # Dark impost band ties the arches together.
        w.box((a + b) / 2, 6.88, b - a + .04, .16, .42, TRIM, .04)
        if 0 < i < BAYS:
            disc(m, w, s, 9.05, .31, TRIM, .05, 10 if m.detail else 5)
            if m.detail:
                disc(m, w, s, 9.05, .13, PALE, .08, 6)
    for i in range(BAYS):
        s = (i + .5) * PITCH
        middle = i == BAYS // 2
        w.box(s, 4.55, 2.74, .5, 1.05, BLUE, -.25)       # beam below the first floor
        w.panel(s, 4.55, 2.74, .2, TRIM, .04)
        w.box(s, 5.6, 2.74, .3, .62, BLUE, -.25)         # first floor balustrade
        w.panel(s, 5.68, 1.7, .5, NAVY, .02)
        if not middle:
            w.box(s, PLINTH, 2.74, .3, .72, BLUE, -.25)
            w.panel(s, PLINTH + .12, 1.7, .48, NAVY, .02)
        if m.detail:
            for dx in (-.56, 0, .56):                    # pierced panels, abstracted
                w.panel(s + dx, 5.8, .22, .26, SHADE, .045)
                if not middle:
                    w.panel(s + dx, PLINTH + .23, .22, .26, SHADE, .045)
        arch(m, w, s)
        if middle:
            inner.panel(s, PLINTH, 2.1, 2.75, "72503a", .05)
        else:
            classroom(m, inner, s, 2.15, 1.9, 1.75, occupied(0, i, 1))
        classroom(m, inner, s, 6.15, 1.9, 1.75, occupied(1, i, 1))
        # Third-storey classrooms, then the 2022 hall level above.
        classroom(m, w, s, 10.75, 1.95, 1.72, occupied(2, i, 1))
        classroom(m, w, s, 14.45, 1.95, 1.65, occupied(3, i, 1))
        if m.detail:
            w.box(s + PITCH / 2 - .02, 12.35, .2, .75, .38, BLUE, .37)
    ledge(w, 10.02, .14, .17, TRIM)
    ledge(w, 12.72, .95, .16, PALE)
    w.box(w.length / 2, 12.64, w.length, .8, .08, TRIM, .46)
    ledge(w, 13.7, .1, .12, TRIM)
    ledge(w, 16.36, .8, .15, PALE)
    w.box(w.length / 2, 16.28, w.length, .66, .08, TRIM, .38)
    for s in (13.65, 33.15, 52.65):
        m.light(*w.xy(s, -1.2), 4.1, 5.2, "ffd9a0")


def street(m):
    w = m.wall((-END, -W), (END, -W))
    for i in range(BAYS):
        s = (i + .5) * PITCH
        if 7 <= i <= 9:
            continue
        for floor, z in enumerate((2.15, 6.15, 10.75, 14.45)):
            classroom(m, w, s, z, 1.95, 1.75, occupied(floor, i, 0))
            if m.detail:
                w.box(s, z - .12, 2.15, .2, .1, TRIM, .1)
            if floor < 2 and m.detail:
                w.box(s, z + 2.02, 2.7, .75, .14, PALE, .37)
    ledge(w, 0, .1, PLINTH, STONE, 0, 26.6)
    ledge(w, 0, .1, PLINTH, STONE, 39.7, w.length)
    for z in (9.95, 13.7):
        ledge(w, z, .13, .17, TRIM, 0, 27)
        ledge(w, z, .13, .17, TRIM, 39.3, w.length)
    for a, b in ((0, 27), (39.3, w.length)):
        ledge(w, 12.72, .75, .15, PALE, a, b)
        ledge(w, 16.36, .75, .15, PALE, a, b)
    # Entrance bay with tall fins and a blank curved canopy.
    c = w.length / 2
    w.box(c, 0, 12.3, .5, ROOF + .3, BLUE, .25)
    for dx in (-5.7, -3.3, -1.1, 1.1, 3.3, 5.7):
        w.box(c + dx, 5.9, .42, .42, 11.2, TRIM if abs(dx) < 5 else PALE, .7)
    for floor, z in enumerate((6.7, 10.75, 14.45)):
        for j, dx in enumerate((-4.5, -2.2, 0, 2.2, 4.5)):
            w.panel(c + dx, z, 1.15, 1.8, CREAM, .53)
            on = (floor * 3 + j * 2) % 7 == 1
            w.panel(c + dx, z + .13, .9, 1.54, warm("b6b49c") if on else DARK, .57)
    w.panel(c, .3, 3.1, 3.25, NAVY, .53)
    w.panel(c, .3, 2.5, 2.95, "71442f", .57)
    w.box(c, 0, 4.2, .4, .3, STONE, .7)
    n = 12 if m.detail else 6
    rim = [w.xy(c - 3.6 * cos(pi * i / n), .5 + 2.3 * sin(pi * i / n) ** .7) for i in range(n + 1)]
    m.prism(rim, 4.05, 4.4, TRIM, bottom=True)
    m.prism(rim, 4.4, 5.55, "e8e3d8", cap=PALE)          # sign panel left blank
    m.prism(rim, 5.55, 5.72, NAVY)
    m.light(*w.xy(c, 1.5), 3.8, 5.5, "ffd39a")


def pavilions(m):
    for side in (-1, 1):
        x = side * (END + L) / 2
        m.box(x, 0, 0, L - END, 2 * W, ROOF, BLUE, top=False, bottom=False)
        for w in m.walls([(x - (L - END) / 2, -W), (x + (L - END) / 2, -W),
                          (x + (L - END) / 2, W), (x - (L - END) / 2, W)]):
            long = w.length > 10
            if long and (w.xy(0)[0] * side < END + 1):
                continue                                  # wall shared with the arcade
            w.panel(w.length / 2, 0, w.length, PLINTH, STONE, .04)
            ledge(w, 13.7, .1, .15, TRIM)
            ledge(w, 9.98, .1, .15, TRIM)
            spots = (3, 7.7, 13, 17.7) if long else (w.length / 2,)
            for i, s in enumerate(spots):
                for floor, z in enumerate((2.15, 6.15, 10.75, 14.45)):
                    classroom(m, w, s, z, 1.7, 1.7, occupied(floor, i + (side + 1) * 2, 2))
                    if m.detail:
                        w.box(s, z + 1.92, 2.3, .6, .12, PALE, .3)


def roof(m):
    m.box(0, (FACE - W) / 2, ROOF, 2 * END, FACE + W, .02, TERRACE, bottom=False)
    t = .26
    for y in (-W + t / 2, FACE - t / 2):
        m.box(0, y, ROOF, 2 * END, t, PARAPET - ROOF, BLUE, top=False, bottom=False)
        m.box(0, y, PARAPET, 2 * END, t + .22, .17, TRIM)
    for side in (-1, 1):
        x = side * (END + L) / 2
        m.box(x, 0, ROOF, L - END, 2 * W, .02, TERRACE, bottom=False)
        # Close the short parapet return where the pavilion steps forward.
        m.box(side * (END + t / 2), W - .3, ROOF, t, .6, PARAPET - ROOF, BLUE, bottom=False)
        for y in (-W + t / 2, W - t / 2):
            m.box(x, y, ROOF, L - END, t, PARAPET - ROOF, BLUE, top=False, bottom=False)
            m.box(x, y, PARAPET, L - END + .1, t + .22, .17, TRIM)
        m.box(side * (L - t / 2), 0, ROOF, t, 2 * W, PARAPET - ROOF, BLUE, top=False, bottom=False)
        m.box(side * (L - t / 2), 0, PARAPET, t + .22, 2 * W, .17, TRIM)
        # Stair head and water tanks. Positions are estimates.
        m.box(side * 34.6, -3.6, ROOF, 6.2, 6.4, 2.75, BLUE, top=TERRACE, bottom=False)
        m.box(side * 34.6, -3.6, ROOF + 2.75, 6.7, 6.9, .2, TRIM, top="dcdcd2")
        m.box(side * 31.46, -3.6, ROOF, .06, 1.1, 2.1, NAVY, bottom=False)
        for y in (3.1, 5.7):
            m.column(side * 35, y, ROOF, 1.02, 1.75, "39444d", 12 if m.detail else 8)
            if m.detail:
                m.column(side * 35, y, ROOF + 1.75, .4, .16, "59656d", 8)
    # Condensers for the air-conditioned hall.
    for x in (-19, -15.6, -12.2, 12.2, 15.6, 19):
        m.box(x, -6.6, ROOF + .15, 1.9, 1.05, 1.25, metal("c3c8c6"))
        if m.detail:
            m.column(x, -6.6, ROOF + 1.4, .4, .05, "4b555b", 10)
    if m.detail:
        for x in (-26, -13, 0, 13, 26):                  # terrace expansion joints
            m.box(x, -.15, ROOF + .02, .07, 2 * W - 1, .025, "b0b2ab", bottom=False)


def stage(m):
    """Raised assembly platform before the court entrance."""
    for side in (-1, 1):
        m.box(side * 6, 12.6, 0, 7, 5.18, 1.1, "4f7ea3", top="b9b3a5", bottom=False)
        if m.detail:
            for z in (.35, .72):
                m.box(side * 6, 15.2, z, 7, .04, .04, "8fb2c8")
    m.box(0, 11.4, 0, 5, 2.78, 1.1, "b9b3a5", bottom=False)
    for i in range(4):
        m.box(0, 13.05 + i * .5, 0, 5, .5, .88 - i * .22, STONE, bottom=False)


def build(m):
    # Rooms behind the galleries, then the two storeys spanning above them.
    m.box(0, (BACK - W) / 2, 0, 2 * END, BACK + W, 9.35, INNER, top=False, bottom=False)
    m.box(0, (FACE - W) / 2, 9.35, 2 * END, FACE + W, ROOF - 9.35, BLUE, top=False)
    # The street face of the lower storeys is painted.
    m.wall((-END, -W), (END, -W)).panel(END, 0, 2 * END, 9.35, BLUE, .02)
    pavilions(m)
    court(m)
    street(m)
    roof(m)
    stage(m)
