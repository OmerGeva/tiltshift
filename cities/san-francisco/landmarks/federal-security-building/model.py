"""540 Howard Street, San Francisco. Metres, front toward local -Y. See source.json."""
from art import glass, metal, warm, window

OUTLINE = [(-13.7, -17.5), (13.6, -17.5), (13.6, 17.5), (-13.7, 17.5),
           (-13.7, 8), (-14.1, 8), (-14.1, -10.2), (-13.7, -10.2)]

PLACE = dict(name="Federal Security Building", at=[-122.3972424, 37.7879632], angle=44.56,
             group="building", view=[0, -4, 5, 19.2, 54, -20], detail=54,
             replace=[OUTLINE])

STUCCO = "e0e4da"
MINT = "b3cfac"
SIDE = "bfc0b8"
ROOF = "a9afae"
DECK = "7b6a61"
BAY = 27.3 / 6
FLAT = 12.35


def build(m):
    trim = metal("454c4f")
    pale = "b4bab9"
    dark = glass("35444c")
    shell(m)
    roof(m)
    howard(m, dark, trim)
    natoma(m, dark, trim)
    rooftop(m, trim, pale)


def shell(m):
    # Low shoulder walls on either side of the taller central wall.
    for y0, y1 in ((-16.4, -10.2), (8, 17.2)):
        m.quad((-13.7, y1, -1.5), (-13.7, y0, -1.5), (-13.7, y0, 9.9), (-13.7, y1, 9.9), SIDE)
        m.quad((-13.7, y1, 9.9), (-13.7, y0, 9.9), (-12.5, y0, 9.65), (-12.5, y1, 9.65), ROOF)
    m.box(-13.9, -1.1, -1.5, .4, 18.2, 14.6, SIDE, top=STUCCO, bottom=False)
    m.quad((13.6, -16.4, -1.5), (13.6, 17.2, -1.5), (13.6, 17.2, 9.6), (13.6, -16.4, 9.6), SIDE)
    # Front and rear walls rise above the sloping roof as parapets.
    m.box(-.05, -16.95, -1.5, 27.3, 1.1, 13.3, STUCCO, bottom=False)
    m.box(-.05, 17.35, -1.5, 27.3, .3, 12.6, SIDE, top=STUCCO, bottom=False)


def roof(m):
    x0, x1, x2, x3 = -12.5, -8.95, 8.55, 12.75
    y1, y2 = -13.6, 15.1
    west, east, front, back = -10.59, 10.39, -16.4, 17.2
    # A flat centre with sloping shoulders on all four sides.
    m.quad((x1, y1, FLAT), (x2, y1, FLAT), (x2, y2, FLAT), (x1, y2, FLAT), ROOF)
    m.quad((west, front, 11.1), (east, front, 11.1), (x2, y1, FLAT), (x1, y1, FLAT), ROOF)
    m.quad((x1, y2, FLAT), (x2, y2, FLAT), (east, back, 11.1), (west, back, 11.1), ROOF)
    m.quad((x2, y1, FLAT), (x3, y1, 9.5), (x3, y2, 9.5), (x2, y2, FLAT), ROOF)
    m.quad((x2, y1, FLAT), (east, front, 11.1), (x3, front, 9.5), (x3, y1, 9.5), ROOF)
    m.quad((x2, y2, FLAT), (x3, y2, 9.5), (x3, back, 9.5), (east, back, 11.1), ROOF)
    m.quad((x3, front, 9.5), (13.6, front, 9.6), (13.6, back, 9.6), (x3, back, 9.5), ROOF)
    m.quad((x0, front, 9.65), (west, front, 11.1), (x1, y1, FLAT), (x0, y1, 9.65), ROOF)
    m.quad((x0, y1, 9.65), (x1, y1, FLAT), (x1, -10.2, FLAT), (x0, -10.2, 9.65), ROOF)
    m.quad((x0, 8, 9.65), (x1, 8, FLAT), (x1, y2, FLAT), (x0, y2, 9.65), ROOF)
    m.quad((x0, y2, 9.65), (x1, y2, FLAT), (west, back, 11.1), (x0, back, 9.65), ROOF)
    # The middle of the southwest side is level and carries service rooms.
    m.quad((-13.7, -10.2, FLAT), (x1, -10.2, FLAT), (x1, 8, FLAT), (-13.7, 8, FLAT), ROOF)
    for y, turn in ((-10.2, 1), (8, -1)):
        ring = [(-13.7, y, 9.6), (x0, y, 9.6), (x1, y, FLAT), (-13.7, y, FLAT)]
        m.quad(*ring[::turn], SIDE)


def howard(m, dark, trim):
    w = m.wall((-13.7, -17.5), (13.6, -17.5))
    lit_up = {1: 2, 4: 0}
    # Pilasters, the belt course and the tall parapet set the street rhythm.
    for i in range(7):
        s = min(max(i * BAY, .55), w.length - .55)
        w.box(s, -1.5, 1.05, .3, 6.2, STUCCO, out=.15)
        w.box(s, 9.15, 1.35 if 0 < i < 6 else 1.1, .3, 2.75, MINT, out=.15)
        if m.detail:
            w.box(s, 0, 1.13, .4, .55, MINT, out=.2)
            w.box(s, 4.2, 1.17, .42, .3, STUCCO, out=.21)
            w.box(s, 11.9, 1.45 if 0 < i < 6 else 1.1, .42, .14, STUCCO, out=.15)
    w.box(w.length / 2, 4.75, w.length, .4, .42, MINT, out=.2)
    w.box(w.length / 2, 8.72, w.length, .46, .36, MINT, out=.23)
    for i in range(6):
        s = (i + .5) * BAY
        # Upstairs, a broad three-part window fills each bay.
        w.panel(s, 5.85, 3.55, 2.4, dark, .05)
        if i in lit_up:
            w.panel(s + (lit_up[i] - 1) * 1.18, 5.95, 1.08, 1.6, window("e4bd80"), .09)
        if i == 0:
            # Vehicle entry beneath a plain dark transom.
            w.panel(s, 0, 3.6, 2.65, glass("202a2f"), .05)
            w.panel(s, 2.8, 3.6, 1.6, metal("586064"), .05)
            w.box(s, 2.62, 3.65, .5, .16, trim, out=.25)
        elif i == 3:
            # The paired pedestrian doors, with small lights above.
            w.panel(s, 0, 3.6, 4.4, "5e6664", .05)
            for d in (-.62, .62):
                w.panel(s + d, .08, 1.12, 2.75, "e4e6df", .1)
            for d in (-1, 0, 1):
                w.panel(s + d, 3.4, .62, .6, warm("dfb77c"), .1)
        else:
            w.panel(s, .5, 3.6, 3.9, dark, .05)
            w.panel(s, 0, 3.6, .5, MINT, .05)
            if i == 4:
                w.panel(s - .9, .65, 1.65, 2.45, window("dcb06f"), .09)
        if not m.detail:
            continue
        w.box(s, 5.7, 3.7, .24, .15, STUCCO, out=.12)
        for d in (-.6, .6):
            w.box(s + d, 5.85, .09, .1, 2.4, trim, out=.1)
        w.box(s, 7.6, 3.55, .1, .08, trim, out=.1)
        if i not in (0, 3):
            w.box(s, .5, .1, .1, 3.9, trim, out=.1)
            w.box(s, 3.2, 3.6, .1, .1, trim, out=.1)
        elif i == 3:
            for d in (-.62, .62):
                w.panel(s + d, .8, .7, 1.75, dark, .13)


def natoma(m, dark, trim):
    w = m.wall((13.6, 17.5), (-13.7, 17.5))
    lights = {(1, 4), (2, 1)}
    for i in range(6):
        s = (i + .5) * BAY
        for row, (z, h) in enumerate(((.9, 2.7), (5.55, 2.35), (8.85, 1.45))):
            if row == 0 and i == 2:
                w.panel(s, -.3, 2.8, 3.9, metal("727b7b"), .05)
                continue
            w.panel(s, z, 2.7, h, dark, .05)
            if (row, i) in lights:
                w.panel(s + .67, z + .1, 1.2, h - .2, window("dfb87e"), .09)
            if m.detail:
                w.box(s, z - .16, 2.95, .22, .16, STUCCO, out=.11)
                w.box(s, z, .08, .1, h, trim, out=.09)
                w.box(s, z + h * .58, 2.7, .1, .08, trim, out=.09)
    # Fire balconies over the alley.
    for z, a, b in ((5.05, -9.1, 2.1), (8.35, -4, .3)):
        m.box((a + b) / 2, 18.15, z, b - a, 1.2, .14, trim)
        if m.detail:
            for h in (.5, 1):
                m.rail([(a, 17.6, z + h), (a, 18.72, z + h), (b, 18.72, z + h), (b, 17.6, z + h)],
                       .035, trim, 4)
            n = round((b - a) / 1.1)
            for i in range(n + 1):
                x = a + (b - a) * i / n
                m.beam((x, 18.72, z), (x, 18.72, z + 1), .025, trim, 4)
    if m.detail:
        for y in (17.9, 18.45):
            m.beam((-8.2, y, 5.2), (-4, y, 8.4), .06, trim, 4)
        for i in range(1, 12):
            t = i / 12
            m.box(-8.2 + 4.2 * t, 18.17, 5.2 + 3.2 * t, .26, .55, .05, trim)
    # A small loading platform crosses the rear parapet.
    m.box(4.15, 17.5, 11.15, 3, 2.6, .22, trim)
    if m.detail:
        m.rail([(2.7, 18.75, 12.6), (5.6, 18.75, 12.6)], .05, trim, 4)
        for x in (2.7, 4.15, 5.6):
            m.beam((x, 18.75, 11.3), (x, 18.75, 12.6), .04, trim, 4)


def rooftop(m, trim, pale):
    # Rooms and equipment measured from the roof survey: x, y, width, depth, top.
    for x, y, w, d, top, wall, cap in (
            (-4.22, 13.17, 5.25, 4.25, 16.0, "bcc1bf", "b4bab8"),
            (-1.42, 9.22, 4.65, 3.35, 14.95, "b2b8b7", "aab1b0"),
            (-10.72, 5.47, 4.25, 4.15, 14.9, "b9beba", "b1b7b5"),
            (-9.72, -3.57, 6.25, 2.25, 14.7, "a6adab", "bec4c1"),
            (3.75, -.15, 3.8, 4.4, 15.5, "626d72", "47525a"),
            (7.7, -1.02, 2.1, 2.65, 15.0, "b9a27d", "d3b98c"),
            (-11.85, -7.95, 2.5, 3, 13.0, "aab2b3", "bcc3c3")):
        m.box(x, y, FLAT, w, d, top - FLAT, wall, top=cap, bottom=False)
        if m.detail and top > 14.8:
            m.box(x, y, top, w + .2, d + .2, .09, cap)
    # Timber terrace, stepping back at the east corner.
    terrace = [(-4.85, -13.35), (6.05, -13.35), (6.05, -10.2), (8.5, -10.2),
               (8.5, -2.4), (1.8, -2.4), (1.8, 2.05), (-4.85, 2.05)]
    m.prism(terrace, FLAT, 12.55, DECK)
    if m.detail:
        guard = terrace[7:] + terrace[:5]
        for h in (13.02, 13.55):
            m.rail([(*p, h) for p in guard], .04, trim, 4)
        for a, b in zip(guard, guard[1:]):
            n = max(1, round((abs(b[0] - a[0]) + abs(b[1] - a[1])) / 1.9))
            for i in range(n):
                x, y = (a[k] + (b[k] - a[k]) * i / n for k in (0, 1))
                m.beam((x, y, 12.5), (x, y, 13.55), .035, trim, 4)
        for x, y in ((-2.6, -7.2), (-2.6, -1), (2.8, -5.3), (2.2, -11), (6.3, -7.3)):
            m.column(x, y, 12.55, .1, 1.65, trim, 6, cap=False)
            m.column(x, y, 13.3, .62, .08, "d6d2c6", 10)
            m.column(x, y, 14.2, 1.15, .42, "eff0e9", 8, upper=.08)
            for dx, dy in ((-1.05, 0), (1.05, 0)):
                m.box(x + dx, y + dy, 12.55, .5, 1.25, .45, "8f8578")
        m.box(-6.5, -8.1, FLAT, 2.2, 3.4, .75, "767d79", top="7e956e")
        m.box(-9.6, -7.9, FLAT, 1.2, 1.4, .85, metal("a7afb0"))
        m.column(-4.9, 13.2, 16.09, .45, .5, metal("8b9697"), 10)
        m.column(-2.7, 13.2, 16.09, .45, .5, metal("8b9697"), 10)
    # Two raised ducts follow the northeast slope.
    for y in (3.8, 5.3):
        m.beam((7.5, y, 12.95), (8.6, y, 12.95), .4, pale, 6)
        m.beam((8.6, y, 12.95), (12.75, y, 10.1), .4, pale, 6)
