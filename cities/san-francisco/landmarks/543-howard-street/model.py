"""543 Howard Street, a 1920s concrete loft with a two-storey penthouse.

Local metres. +Y faces Howard Street, -Y faces Tehama Street, +X runs
northeast along Howard. Roof heights come from USGS returns less the 8.18 m
map ground at the origin. See source.json for what is estimated.
"""
from art import ceramic, glass, leaf, lit, metal, pavers, window

PLACE = dict(
    name="543 Howard Street", at=[-122.3966326, 37.7876039], angle=44.795,
    group="building", order=140, view=[-2, 2, 9.5, 18.75, 56, 118], detail=54,
    replace=[[(-16.4, 22.6), (-16.4, -2.0), (-9.1, -2.0), (-9.0, -26.3),
              (13.2, -26.3), (13.3, 22.6)]])

ROOF, WING, TAIL = 18.27, 19.2, 19.55
FOOT = [(-17.6, 22.75), (-17.6, -2.6), (-10.1, -2.6), (-10.1, -27.0),
        (12.9, -27.0), (12.9, 22.75)]
STUCCO = "a19b8c"
SIDE = "aaa598"
TRIM = "b0aa9b"
FRAME = metal("3a3b3a")
SPANDREL = metal("4b4a47")
PANE = glass("3c4d56")
STORE = glass("303c42")
BLIND = glass("8f9a99")
ROOM = window("665f50")
DECK = pavers("a79c8a")
PALE = "bdbbb3"
UNIT = "a3a6a4"


def pick(*key):
    """A stable 0-99 number. The same rooms are lit at both detail levels."""
    n = 17
    for k in key:
        n = (n * 131 + k * 37 + 11) % 9973
    return n * 7 % 100


def opening(m, w, s, z, wide, high, key, cols=(1, 2, 1), rows=(.62, .38),
            pane=PANE, share=17, blinds=0):
    """One steel or timber window, with individually occupied lights."""
    w.panel(s, z, wide, high, pane, .04)
    total, at = sum(cols), s - wide / 2
    room = pick(*key) < share
    side = pick(*key, 5) % len(cols)
    for i, part in enumerate(cols):
        span = wide * part / total
        if room and i == side:
            w.panel(at + span / 2, z + .1, span - .12, high * rows[0] - .15, ROOM, .08)
        elif blinds and m.detail and pick(*key, i, 3) < blinds:
            w.panel(at + span / 2, z + high * .3, span - .12, high * .66, BLIND, .07)
        at += span
        if m.detail and i < len(cols) - 1:
            w.panel(at, z, .11, high, FRAME, .13)
    if m.detail:
        up = z
        for part in rows[:-1]:
            up += high * part / sum(rows)
            w.panel(s, up - .06, wide, .12, FRAME, .12)
        for e in (-1, 1):
            w.panel(s + e * (wide / 2 - .06), z, .12, high, FRAME, .11)
        w.panel(s, z + high - .12, wide, .12, FRAME, .125)


def howard(m):
    w = m.wall((12.9, 22.75), (-17.6, 22.75))
    piers = [.65, 6.5, 12.4, 18.3, 24.2, 29.85]
    for i, s in enumerate(piers):
        wide = 1.3 if i in (0, 5) else 1.05
        w.box(s, -2, wide, .36, 12.9, STUCCO, .18)
        # Tapered penthouse piers stand a little above the parapet.
        w.box(s, 11.45, wide - .1, .42, 7.9, STUCCO, .21, TRIM)
        if m.detail:
            w.box(s, 19.35, wide - .35, .34, .3, TRIM, .19)
            w.box(s, 10.05, .5, .12, .55, TRIM, .42)
    long = w.length
    # Wall bands between the openings, slightly behind the piers.
    for z, h in ((-2, 2.35), (5.85, .85), (10.05, .85), (17.55, 1.6)):
        w.box(long / 2, z, long - .1, .22, h, STUCCO, .11)
    w.box(long / 2, 10.9, long + .2, .95, .24, TRIM, .47)
    w.box(long / 2, 11.14, long + .1, .7, .3, TRIM, .35)
    w.box(long / 2, 19.0, long, .3, .2, TRIM, .12)
    for bay in range(5):
        s = (piers[bay] + piers[bay + 1]) / 2
        wide = piers[bay + 1] - piers[bay] - 1.08
        door = bay == 2
        if door:
            w.panel(s, -.95, wide, 3.75, STORE, .24)
            w.panel(s, -.85, 1.75, 2.65, lit("d9b98c"), .27)
            w.box(s, 2.75, wide + .75, 1.25, .5, FRAME, .75)
            if m.detail:
                for x in (-.95, 0, .95):
                    w.panel(s + x, -.95, .1, 3.1, FRAME, .3)
                w.panel(s, 1.75, wide, .1, FRAME, .3)
                for x in (-1.9, 1.9):
                    m.beam(w.pt(s + x, 3.25, 1.2), w.pt(s + x, 5.3, .15), .035, FRAME, 4)
        else:
            opening(m, w, s, .35, wide, 2.55, (bay, 0), pane=STORE, rows=(.78, .22), share=34)
        w.panel(s, 2.9, wide, .6, SPANDREL, .1)
        opening(m, w, s, 3.5, wide, 2.35, (bay, 1), pane=STORE, rows=(1,), share=25, blinds=16)
        opening(m, w, s, 6.7, wide, 3.35, (bay, 2), blinds=28)
        opening(m, w, s, 11.75, wide, 2.45, (bay, 3), cols=(1, 1, 1, 1), rows=(.68, .32), blinds=10)
        w.panel(s, 14.2, wide, .75, SPANDREL, .1)
        opening(m, w, s, 14.95, wide, 2.6, (bay, 4), cols=(1,) * 5, rows=(.34, .33, .33), blinds=8)
        if m.detail:
            w.box(s, 6.56, wide, .32, .14, TRIM, .16)
            w.box(s, 14.2, wide, .14, .1, FRAME, .12)
            w.box(s, 14.85, wide, .14, .1, FRAME, .12)


def tehama(m):
    """Four matching bays. Ledge heights follow the survey, glazing is estimated."""
    w = m.wall((-10.1, -27.0), (12.9, -27.0))
    piers = [.6, 6.05, 11.5, 16.95, 22.4]
    for i, s in enumerate(piers):
        w.box(s, -1, 1.15, .3, 20.3, STUCCO, .15, TRIM)
    long = w.length
    for z, h in ((-1, 2.25), (6.1, .9), (10.2, .8), (17.55, 1.75)):
        w.box(long / 2, z, long - .1, .2, h, STUCCO, .1)
    w.box(long / 2, 10.9, long, .55, .4, TRIM, .27)
    for bay in range(4):
        s = (piers[bay] + piers[bay + 1]) / 2
        wide = 4.25
        if bay == 1:
            w.panel(s, .78, 2.6, 3.0, STORE, .23)
            w.panel(s, .85, 1.5, 2.3, lit("c9a87c"), .26)
            w.box(s, 3.8, 3.6, .8, .2, FRAME, .5)
        elif bay == 3:
            w.panel(s, .78, 3.7, 3.1, metal("6b6a65"), .23)
        else:
            opening(m, w, s, 1.25, wide, 2.65, (bay, 10), pane=STORE, rows=(.75, .25), share=30)
        w.panel(s, 3.9, wide, .5, SPANDREL, .1)
        opening(m, w, s, 4.4, wide, 1.7, (bay, 11), pane=STORE, rows=(1,), share=20)
        opening(m, w, s, 7.0, wide, 3.2, (bay, 12), blinds=15)
        opening(m, w, s, 11.75, wide, 2.45, (bay, 13), blinds=10)
        w.panel(s, 14.2, wide, .75, SPANDREL, .1)
        opening(m, w, s, 14.95, wide, 2.6, (bay, 14), blinds=10)


def sides(m):
    # Above 547 Howard the penthouse has paired windows on both floors.
    w = m.wall((-17.6, 22.75), (-17.6, -2.6))
    for floor, z in enumerate((12.05, 15.1)):
        for i, s in enumerate((2.3, 9.2, 16.1, 22.4)):
            opening(m, w, s, z, 1.9 if i else 2.3, 2.15, (i, 20 + floor), cols=(1, 1),
                    rows=(.5, .5), share=20)
    if m.detail:
        w.box(w.length / 2, 11.1, w.length, .16, .22, TRIM, .08)
    # The narrow Tehama wing looks over the open lot beside it.
    w = m.wall((-10.1, -2.6), (-10.1, -27.0))
    for floor, z in enumerate((7.2, 12.0, 15.1)):
        for i in range(4):
            opening(m, w, 3.3 + i * 5.9, z, 2.7, 2.2, (i, 30 + floor), cols=(1, 1),
                    rows=(.6, .4), share=20)
    # Mostly blind party wall, with the upper floors open over the rear yard.
    w = m.wall((12.9, -27.0), (12.9, 22.75))
    for floor, z in enumerate((12.0, 15.1)):
        for i in range(4):
            opening(m, w, 3.4 + i * 5.9, z, 2.3, 2.15, (i, 40 + floor), cols=(1, 1),
                    rows=(.6, .4), share=18)


def parapet(m):
    inner = [(-17.2, 22.35), (-17.2, -2.2), (-9.7, -2.2), (-9.7, -26.6),
             (12.5, -26.6), (12.5, 22.35)]
    m.sides(FOOT, -2, FOOT, WING, SIDE)
    m.cap(inner, ROOF, PALE)
    back = inner[::-1]
    m.sides(back, ROOF, back, WING, TRIM)
    m.cap(FOOT, WING, TRIM, [inner])
    # The Tehama end is about 0.35 m higher.
    m.box(1.4, -26.8, WING, 23, .4, TAIL - WING, TRIM, bottom=False)
    m.box(-9.9, -14.6, WING, .4, 24.0, TAIL - WING, TRIM, bottom=False)
    m.box(12.7, -13.6, WING, .4, 26.0, TAIL - WING, TRIM, bottom=False)


def skylight(m):
    x0, x1, y0, y1, z, top = -2.5, 4.95, -12.1, -2.65, 19.4, 20.95
    cx = (x0 + x1) / 2
    m.box(cx, (y0 + y1) / 2, ROOF, x1 - x0, y1 - y0, z - ROOF, metal("a8aaa4"), top=False, bottom=False)
    a, b, c, d = (x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)
    s, n = (cx, y0 + 3.7, top), (cx, y1 - 3.7, top)
    pane = glass("52707b")
    m.tri(a, b, s, pane)
    m.quad(b, c, n, s, pane)
    m.tri(c, d, n, pane)
    m.quad(d, a, s, n, pane)
    if not m.detail:
        return
    bar = metal("6a6660")
    for p, q in ((a, s), (b, s), (c, n), (d, n), (s, n)):
        m.beam(p, q, .08, bar, 4)
    for i in range(1, 8):
        y = y0 + (y1 - y0) * i / 8
        t = min(1, (y - y0) / 3.7, (y1 - y) / 3.7)
        for x in (x0, x1):
            m.beam((x, y, z + .03), (x + (cx - x) * t, y, z + (top - z) * t + .03), .05, bar, 3)
    for i in range(1, 6):
        x = x0 + (x1 - x0) * i / 6
        t = 1 - abs(x - cx) / 3.725
        for y, sign in ((y0, 1), (y1, -1)):
            m.beam((x, y, z + .03), (x, y + sign * 3.7 * t, z + (top - z) * t + .03), .05, bar, 3)


def rooftop(m):
    # Stair and lift head at the centre of the Howard Street roof.
    m.box(-2.5, 15.05, ROOF, 8.4, 4.5, 6.35, STUCCO, top=PALE, bottom=False)
    # Lower enclosures measured in the point cloud.
    for x, y, w, d, h in ((6.5, 14.8, 9.6, 4.0, 3.1), (.1, 9.4, 3.2, 6.7, 3.0),
                          (8.0, 8.8, 4.0, 6.1, 3.15), (8.1, .9, 2.7, 6.8, 1.6)):
        m.box(x, y, ROOF, w, d, h, UNIT, top=PALE, bottom=False)
    # Rear stair head and long plant enclosure.
    m.box(-8.45, -19.0, ROOF, 3.3, 6.5, 2.85, STUCCO, top=PALE, bottom=False)
    m.box(4.2, -20.2, ROOF, 14.3, 4.0, 3.05, UNIT, top=PALE, bottom=False)
    skylight(m)
    # Tall slatted screens set just inside the two plain parapets.
    slat = metal("8d8a81")
    m.box(11.15, -10.6, ROOF, .14, 21.8, 3.35, slat, bottom=False)
    m.box(1.45, -25.45, ROOF, 21.0, .14, 3.35, slat, bottom=False)
    m.box(11.2, 10.2, ROOF, .14, 13.4, 2.8, slat, bottom=False)
    # Public sun terrace, framed by low hedges.
    deck = [(-14.7, 3.1), (-1.6, 3.1), (-1.6, 12.6), (-6.8, 12.6), (-6.8, 17.5),
            (1.4, 17.5), (1.4, 19.8), (-14.7, 19.8)]
    m.cap(deck, ROOF + .16, DECK)
    hedge = leaf("65794a")
    for x, y, w, d in ((-15.25, 11.4, 1.0, 18.9), (-6.6, 20.35, 16.2, 1.0), (-8.0, 2.55, 13.5, 1.0)):
        m.box(x, y, ROOF, w + .15, d + .15, .55, "86796a", bottom=False)
        m.box(x, y, ROOF + .55, w - .05, d - .05, .7, hedge, bottom=False)
    for x, y, h in ((-15.0, 20.1, 2.9), (-8.2, 20.4, 3.0), (-6.2, 19.9, 2.8), (1.6, 20.1, 2.9),
                    (-14.9, 11.9, 2.6), (-14.9, 10.0, 2.4), (-14.9, 2.6, 2.6), (-10.3, 2.7, 2.9),
                    (-7.3, 2.5, 3.1), (-2.1, 2.8, 2.8)):
        m.tree(x, y, ROOF + .3, h, "olive")
    if not m.detail:
        return
    for i in range(11):
        m.box(11.04, -20.6 + i * 2, ROOF, .1, .1, 3.4, FRAME, bottom=False)
        m.box(-8.6 + i * 1.98, -25.33, ROOF, .1, .1, 3.4, FRAME, bottom=False)
    for x, y in ((-11.2, 17.0), (-12.5, 14.0), (-9.8, 14.0), (-11.7, 10.9), (-6.5, 8.3), (-12.5, 7.0)):
        m.column(x, y, ROOF + .16, .08, .72, FRAME, 5)
        m.column(x, y, ROOF + .86, .62, .05, ceramic("e7e2d5"), 10)
        for sx, sy in ((1.05, 0), (-1.05, 0), (0, 1.05), (0, -1.05)):
            m.box(x + sx, y + sy, ROOF + .16, .42, .42, .46, metal("6c5a48"), bottom=False)
    # Small curbs, vents and ducts. Exact equipment is illustrative.
    m.box(-5.45, -20.5, ROOF, 2.5, 3.0, 1.75, UNIT, bottom=False)
    m.beam((-7.6, -23.6, 20.1), (-1.4, -23.6, 20.1), .5, UNIT, 8)
    m.beam((6.0, -23.6, 20.2), (10.2, -23.6, 20.2), .5, UNIT, 8)
    for i in range(6):
        m.box(-1.7 + i * 2.35, -20.2, ROOF + 3.05, .12, 3.7, .1, FRAME, bottom=False)
    for x, y in ((3.4, 4.1), (5.4, 9.5), (-5.2, -16.1), (7.3, -15.9)):
        m.box(x, y, ROOF, 1.3, 1.3, 1.1, UNIT, bottom=False)
    w = m.wall((-6.7, 12.8), (1.7, 12.8))
    w.panel(1.6, ROOF + .16, 1.1, 2.2, FRAME, .04)
    m.light(-5.0, 11.8, ROOF + 2.7, 5, "ffbf84", True)


def build(m):
    parapet(m)
    howard(m)
    tehama(m)
    sides(m)
    rooftop(m)
