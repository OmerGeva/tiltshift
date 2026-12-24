"""700 Sixth Street: limestone end pavilions, a steel and glass centre, a deep
sheltering eave and a dark glass wing over the alleys. Original interpretation."""
from art import (rectangle, ashlar, glass, clear_glass, curtain, metal, warm,
                 washed, pavers)

PLACE = dict(
    name="700 Sixth Street",
    at=[-77.0202951, 38.8990237],
    angle=0,
    group="building",
    detail=62,
    replace=[[0, 0, 8, 8]],
    view=[3, 0, 19, 18.7, 58, -56],
)

STONE = ashlar("e6ddcd")
BAND = ashlar("ddd3c2")
TRIM = "eee7da"
PANE = glass("35505f")
STEEL = metal("8197a0")
DARK = metal("5d727c")
LEAF = "9db0b2"
WING = curtain("3a5358")
ROOM = warm("3f5764")
WHITE = "eceae4"
BUFF = "cfc4ae"

BASE = -2.5
DECK = 37.9
EAVE = 39.4


def floor(k):
    """Level of a storey. Only the total height is surveyed."""
    return 0 if k == 1 else 4.4+3*(k-2)


def lights(seed, i, k, share=17):
    """A fixed, irregular set of occupied rooms, shared by both scales."""
    n = (i*7919+k*104729+seed*1299709) & 0xffffff
    n = (n ^ n >> 7)*48271 & 0xffffff
    return (n >> 5) % 100 < share


def strip(w, a, b, z, top, out, back, tint):
    """A horizontal member with a sill and a soffit, open at the wall."""
    q = w.model.quad
    q(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, top, out), w.pt(a, top, out), tint)
    q(w.pt(a, top, out), w.pt(b, top, out), w.pt(b, top, back), w.pt(a, top, back), tint)
    q(w.pt(a, z, back), w.pt(b, z, back), w.pt(b, z, out), w.pt(a, z, out), tint)


def pier(w, a, b, z, top, out, back, tint):
    """A vertical member. Returns that meet a corner are left out."""
    q = w.model.quad
    q(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, top, out), w.pt(a, top, out), tint)
    if a > .01:
        q(w.pt(a, z, back), w.pt(a, z, out), w.pt(a, top, out), w.pt(a, top, back), tint)
    if b < w.length-.01:
        q(w.pt(b, z, out), w.pt(b, z, back), w.pt(b, top, back), w.pt(b, top, out), tint)


def masonry(w, z, top, columns, rows, metals, seed, back=-.42):
    """Stone frame over a recessed pane. Rows are (sill, head) openings and
    metals are the cast spandrels that join storeys into tall windows."""
    m = w.model
    w.panel(w.length/2, z, w.length, top-z, PANE, back)
    edge = 0
    for s, width in columns:
        pier(w, edge, s-width/2, z, top, 0, back, STONE)
        edge = s+width/2
    pier(w, edge, w.length, z, top, 0, back, STONE)
    a, b = columns[0][0]-columns[0][1]/2, columns[-1][0]+columns[-1][1]/2
    level = z
    for lo, hi in rows:
        if lo-level > .05:
            strip(w, a, b, level, lo, -.1, back, BAND)
        level = hi
    if top-level > .05:
        strip(w, a, b, level, top, -.1, back, BAND)
    for lo, hi in metals:
        strip(w, a, b, lo, hi, -.27, back, LEAF)
    for i, (s, width) in enumerate(columns):
        for k in range(2, 12):
            lo, hi = floor(k)+.62, floor(k)+2.5
            if not z <= lo < top:
                continue
            if lights(seed, i, k):
                w.panel(s, lo, width, hi-lo, ROOM, back+.04)
            if m.detail:
                w.panel(s, hi-.55, width, .09, DARK, back+.09)
        if m.detail:
            for lo, hi in rows:
                w.panel(s, lo, .11, hi-lo, DARK, back+.08)


# Openings of an end pavilion. Two groups of three storeys share a tall bay.
ROWS = [(.4, 3.6), (floor(2)+.6, floor(2)+2.5), (floor(3)+.6, floor(3)+2.4),
        (floor(4)+.75, floor(4)+2.5), (floor(5)+.6, floor(7)+2.5),
        (floor(8)+.6, floor(10)+2.5), (floor(11)+.6, floor(11)+2.4)]
CAST = [(floor(k)-.45, floor(k)+.6) for k in (6, 7, 9, 10)]


def ledge(m, box, z, h, out, tint=TRIM):
    """A two-step stone cornice around a rectangular block."""
    x, y, X, Y = box
    for lo, hi, d in ((z-h, z-h*.45, out*.5), (z-h*.45, z, out)):
        ring = [(x, y-d), (X+d, y-d), (X+d, Y+d), (x, Y+d)]
        m.prism(ring, lo, hi, tint, cap=tint if hi == z else False)
        m.quad(*[(*p, lo) for p in ring[::-1]], tint)


def pavilion(m, y, Y, outer, seed):
    """Five-bay limestone corner. The outer flank faces a side alley."""
    x, X = 4.4, 18.4
    ring = [(x, y), (X, y), (X, Y), (x, Y)]
    w = m.walls(ring)
    m.cap(ring, floor(12), TRIM)
    for i, side in enumerate(w):
        if i in (1, outer):
            n = side.length
            cols = [(n*t, 1.5) for t in (.15, .355, .5, .645, .85)]
            masonry(side, BASE, floor(12)-.1, cols, ROWS, CAST, seed+i)
        elif i != 3:
            # The short return beside the recessed centre.
            side.panel(side.length/2, BASE, side.length, floor(12)-BASE, STONE, 0)
    box = (x, y, X, Y)
    ledge(m, box, floor(4)+.2, .75, .5)
    ledge(m, box, floor(12)+.05, .9, .55)


def loggia(m, ring, faces, seed):
    """The top storey: glass between paired steel posts under the eave."""
    z, top = floor(12), EAVE-.85
    for i, w in enumerate(m.walls(ring)):
        if i not in faces:
            continue
        n = w.length
        w.panel(n/2, z, n, top-z, PANE, 0)
        stops = faces[i]
        for t in stops:
            w.box(n*t, z, .62, .62, top-z, STEEL, .3, top=False)
        for j, (a, b) in enumerate(zip(stops, stops[1:])):
            c, width = n*(a+b)/2, n*(b-a)-.8
            if width < 1:
                continue
            parts = max(1, round(width/1.7))
            for k in range(parts):
                s = c+width*((k+.5)/parts-.5)
                if lights(seed+i, j*9+k, 12, 22):
                    w.panel(s, z+.55, width/parts-.16, 2.2, ROOM, .04)
                if m.detail and k:
                    w.panel(s-width/parts/2, z+.2, .13, top-z-.2, DARK, .08)
            w.panel(c, z, width, .4, STEEL, .09)
            if m.detail:
                w.panel(c, z+2.8, width, .13, DARK, .09)


def centre(m):
    """Steel frame and projecting window bays between the pavilions."""
    y, Y, x = -16.4, 16.4, 16.45
    z, top = floor(6)+.35, floor(12)
    w = m.wall((x, y), (x, Y))
    n = w.length
    w.panel(n/2, BASE, n, top-BASE, PANE, 0)
    stops = [.35, 4.1, 12.3, 20.5, 28.7, n-.35]
    for j, (a, b) in enumerate(zip(stops, stops[1:])):
        wide = b-a > 5
        c, width = (a+b)/2, (b-a)-(1.9 if wide else 1.3)
        if wide:
            w.box(c, z, width, .5, top-z-.6, PANE, .25)
        parts = 4 if wide else 1
        out = .5 if wide else 0
        for k in range(6, 12):
            lo = floor(k)
            for p in range(parts):
                s = c+width*((p+.5)/parts-.5)
                if lights(70+j, p, k, 18):
                    w.panel(s, lo+.62, width/parts-.18, 1.85, ROOM, out+.04)
            if k > 6:
                w.panel(c, lo-.17, width, .42, STEEL, out+.07)
            if m.detail:
                w.panel(c, lo+2.05, width, .1, DARK, out+.09)
        if m.detail:
            for p in range(parts+1):
                s = c+(width-.14)*(p/parts-.5)
                w.panel(s, z, .14, top-z-.6, DARK, out+.08)
                if p < parts:
                    w.panel(s+width/parts/2, z, .07, top-z-.6, DARK, out+.06)
    for s in stops:
        w.box(s, z, .62, 1.15, top-z, STEEL, .57, top=False)
    # Girders at the grouped floors. Finer sunshades run past every storey.
    for k in (8, 11):
        strip(w, 0, n, floor(k)-.3, floor(k)+.25, 1.05, 0, STEEL)
    for k in (7, 9, 10):
        strip(w, 0, n, floor(k)+.02, floor(k)+.14, 1.3, 1.12, DARK)
    strip(w, 0, n, top-.95, top+.05, 1.45, -.7, STEEL)

    # A lower limestone screen carries the main entrance.
    X, a, b, top = 18.05, -14.4, 14.4, floor(6)
    face = m.wall((X, a), (X, b))
    n = face.length
    cols = [(q, 1.35) for q in (2.1, 4.1, 7.3, 9.3)]
    cols = cols+[(n/2, 5)]+[(n-q, 1.35) for q, _ in cols[::-1]]
    rows = ROWS[:3]+[(floor(4)+.75, floor(4)+2.5), (floor(5)+.4, floor(5)+2.1)]
    masonry(face, BASE, top, cols, rows, [], 31)
    # The portal glass joins two storeys, then becomes doors at the walk.
    for lo, hi in ((floor(4)+.7, floor(5)+2.15), (floor(2)+.5, floor(3)+2.4), (.05, 3.6)):
        face.panel(n/2, lo, 5, hi-lo, PANE, -.06)
        face.panel(n/2, hi-.16, 5, .16, DARK, -.02)
        for k in range(5):
            face.panel(n/2-2.42+k*1.21, lo, .15, hi-lo, DARK, -.02)
        if m.detail:
            face.panel(n/2, lo+(hi-lo)*.55, 5, .12, DARK, -.01)
    face.panel(n/2, .1, 4.6, 2.4, warm("d9c39d"), -.035)
    for p, q in (((x, a), (X, a)), ((X, b), (x, b))):
        m.wall(p, q).panel((X-x)/2, BASE, X-x, top-BASE, STONE, 0)
    m.quad((x, a, top), (X, a, top), (X, b, top), (x, b, top), TRIM)
    ledge(m, (x, a, X, b), top+.05, .8, .5)
    ledge(m, (x, a, X, b), floor(4)+.2, .65, .4)
    # Narrow stone links with a single bay join the screen to the ends.
    for u, v in ((-16.4, a), (b, 16.4)):
        link = m.wall((17.1, u), (17.1, v))
        link.panel(1, BASE, 2, floor(6)-.35-BASE, STONE, 0)
        for k in range(2, 6):
            link.panel(1, floor(k)+.65, 1.1, 1.8, PANE, .04)
        m.quad((x, u, 16.05), (17.1, u, 16.05), (17.1, v, 16.05), (x, v, 16.05), TRIM)

    # Glass entrance canopy on two rods, at the surveyed projection.
    m.box(20.55, -.15, 4.35, 5, 5.7, .16, clear_glass("b9d3d8"))
    for t in (-3, 2.7):
        m.box(20.55, t, 4.25, 5.1, .14, .34, DARK)
    m.box(23.05, -.15, 4.25, .14, 5.7, .34, DARK)
    if m.detail:
        for t in (-1.6, -.15, 1.3):
            m.box(20.55, t, 4.28, 5, .09, .24, DARK)
        for t in (-2.9, 2.6):
            m.beam((18.1, t, 7.2), (22.6, t, 4.6), .05, DARK, 4)
    m.light(20.4, -.15, 3.6, 6, "ffd09a")


def wing(m):
    """Curtain wall wrapping the west side, cantilevered above a stone base."""
    x, X, y, Y = -19.2, 4.4, -33.1, 33.1
    z, top = floor(4)-.25, DECK+.4
    ring = [(x, y), (X, y), (X, Y), (x, Y)]
    for w in m.walls(ring)[::2]+m.walls(ring)[3:]:
        w.panel(w.length/2, z, w.length, top-z, WING, 0)
    # Only the short returns show where the wing passes the pavilions.
    for a, b in ((y, -30.8), (30.8, Y)):
        m.wall((X, a), (X, b)).panel((b-a)/2, z, b-a, top-z, WING, 0)
    m.quad(*[(*p, z) for p in ring[::-1]], washed("d8c7ab"))
    for i, w in enumerate(m.walls(ring)):
        n = w.length
        if i == 1:
            continue
        for k in range(4, 13):
            w.panel(n/2, floor(k)-.12, n, .2 if k > 4 else .36, DARK, .05)
        w.panel(n/2, top-.3, n, .3, STEEL, .06)
        if m.detail:
            count = round(n/(3.1 if i == 3 else 1.55))
            for j in range(count+1):
                w.panel(.06+(n-.12)*j/count, z, .11, top-z, DARK, .06)
            for k in range(4, 12):
                w.panel(n/2, floor(k)+.95, n, .07, DARK, .045)
    # Recessed base. Its two alley fronts keep the pavilion's masonry rhythm.
    base = [(x+1.1, y+2.3), (X, y+2.3), (X, Y-2.3), (x+1.1, Y-2.3)]
    for i, w in enumerate(m.walls(base)):
        if i == 1:
            continue
        if i == 3:
            w.panel(w.length/2, BASE, w.length, z-BASE, STONE, 0)
            for k in (2, 3):
                w.row(12, floor(k)+.6, 1.8, 2.4, PANE)
            continue
        n = w.length
        cols = [(n*(j+.5)/6, 1.7) for j in range(6)]
        masonry(w, BASE, z, cols, ROWS[:3], [], 50+i)


def eave(m):
    """Deep C-shaped roof edge with a floodlit underside. Its outer line is
    the surveyed roof. It also screens the planted deck."""
    out = [(4.3, -32), (19.6, -32), (19.6, -16.4), (18.65, -16.4),
           (18.65, 16.4), (19.6, 16.4), (19.6, 32.1), (4.3, 32.1)]
    inn = [(4.3, 29.8), (17.4, 29.8), (17.4, 18.6), (16.1, 18.6),
           (16.1, -18.6), (17.4, -18.6), (17.4, -29.8), (4.3, -29.8)]
    m.cap(out+inn, EAVE, WHITE)
    for ring, z, top, tint in ((out, EAVE-.42, EAVE, STEEL), (inn, DECK, EAVE, STEEL)):
        for a, b in zip(ring, ring[1:]):
            m.wall(a, b).panel(m.wall(a, b).length/2, z, m.wall(a, b).length,
                               top-z, tint, 0)
    for a, b in ((29.8, 32.1), (-32, -29.8)):
        m.wall((4.3, b), (4.3, a)).panel((b-a)/2, EAVE-.85, b-a, .85, STEEL, 0)
    # The fascia steps back to a thinner lower board.
    low = [(4.3, -31.65), (19.25, -31.65), (19.25, -16.05), (18.3, -16.05),
           (18.3, 16.05), (19.25, 16.05), (19.25, 31.75), (4.3, 31.75)]
    for a, b in zip(low, low[1:]):
        w = m.wall(a, b)
        w.panel(w.length/2, EAVE-.85, w.length, .43, DARK, 0)
    # Only the overhang has a soffit. The roof inside the ring stays open.
    for x, y, X, Y in ((4.3, -31.65, 19.25, -30), (17.5, -30, 19.25, -16.05),
                       (16.5, -16.05, 18.3, 16.05), (17.5, 16.05, 19.25, 30),
                       (4.3, 30, 19.25, 31.75)):
        z = EAVE-.85
        m.quad((x, Y, z), (X, Y, z), (X, y, z), (x, y, z), washed("ecc795"))
    for x, y, X, Y in ((4.3, -32, 19.6, -31.65), (19.25, -31.65, 19.6, -16.4),
                       (18.3, -16.4, 18.65, 16.4), (19.25, 16.4, 19.6, 31.75),
                       (4.3, 31.75, 19.6, 32.1)):
        z = EAVE-.42
        m.quad((x, Y, z), (X, Y, z), (X, y, z), (x, y, z), DARK)


def flag(m, y):
    """A plain national flag beside the entrance axis."""
    x, z = 16.9, EAVE
    m.column(x, y, z, .11, 4.8, "e8e8e3", 6, .06)
    for lo, hi, tint in ((3, 3.42, "b54a4a"), (3.42, 3.84, "f0ede5"),
                         (3.84, 4.26, "b54a4a"), (4.26, 4.68, "f0ede5")):
        m.box(x+1.25, y, z+lo, 2.3, .05, hi-lo, tint)
    m.box(x+.6, y, z+3.84, 1, .08, .84, "3f5378")


def roof(m):
    green, dry = "87936a", "8d8569"
    m.cap([(-19.2, -33.1), (4.4, -33.1), (4.4, -29.8), (17.4, -29.8),
           (17.4, 29.8), (4.4, 29.8), (4.4, 33.1), (-19.2, 33.1)], DECK, "b8b2a5")
    # Parapet around the glass wing.
    for x, y, w, d in ((-7.4, -32.8, 23.6, .6), (-7.4, 32.8, 23.6, .6),
                       (-18.9, 0, .6, 65)):
        m.box(x, y, DECK, w, d, .44, WHITE, bottom=False)
    def bed(x, y, X, Y, tint, z=DECK):
        m.quad(*[(*p, z+.09) for p in ((x, y), (X, y), (X, Y), (x, Y))], tint)
    bed(5.6, -16.2, 15.6, 29.2, green)
    bed(-2, 22, 5.6, 32.2, green)
    bed(-18.2, 28.4, -2, 32.2, green)
    bed(-18.2, -32.2, -8.6, -23.2, dry)
    bed(-7.2, -32.2, 4.4, -22.6, pavers("8d8079"))
    bed(4.4, -29.4, 17, -16.4, pavers("8d8079"))

    # Pale penthouse with a planted lower roof and a gravel upper tray.
    plan = [(-19, -21.8), (3, -21.8), (3, 20.8), (-12.7, 20.8),
            (-12.7, -4.8), (-19, -4.8)]
    m.prism(plan, DECK, 43.6, WHITE, BUFF)
    for w in m.walls(plan):
        w.box(w.length/2, 43.45, w.length, .3, .4, WHITE)
    bed(-18.2, -21, 2.3, -8.6, dry, 43.6)
    bed(-.6, -8.6, 2.3, 20.1, dry, 43.6)
    m.box(-6.8, 6, 43.6, 11.4, 28.6, .6, WHITE, top="d3c9b2", bottom=False)
    m.box(-6, -10.6, 43.7, .7, 7, .8, metal("bcc4c5"))
    m.box(-8.6, 4.4, 44.2, 1.7, 1.7, .25, "777b78")
    south, east = m.walls(plan)[:2]
    for s in (4, 14.5):
        south.panel(s, DECK+2.2, 2.2, 1.7, DARK, .05)
    east.panel(3.5, DECK, 1.1, 2.3, DARK, .05)
    east.panel(19, DECK, .95, 2.3, DARK, .05)
    m.box(3.7, 2.5, DECK, 1.4, 25, 3, WHITE, bottom=False)

    # Cooling cells beside the penthouse and open plant on the north deck.
    for y, d, cells in ((18, 4.6, 1), (12.8, 4.2, 1), (5.6, 8.8, 2)):
        m.box(-16.2, y, DECK+.5, 5, d, 3.2, metal("9ba7aa"), bottom=False)
        for j in range(cells):
            for x in (-17.3, -15):
                c = y+d*((j+.5)/cells-.5)
                m.column(x, c, DECK+3.7, .95, .3, "707d82", 10 if m.detail else 6,
                         cap="48545a")
    m.box(-16, -1.4, DECK, 2, 4, 2, metal("83a0a3"), bottom=False)
    m.box(-15.3, 24.6, DECK+.7, 4.6, 3.8, 2.4, metal("a8b2b4"))
    m.box(-9, 24.4, DECK+.7, 4.2, 3, 1.8, metal("96a2a6"))
    m.box(-11, 24.4, DECK+.35, 15.5, 5.2, .3, DARK)
    if m.detail:
        for y in (21.9, 26.9):
            m.beam((-18.7, y, DECK+3.6), (-3.3, y, DECK+3.6), .1, STEEL, 4)
            for x in (-18.7, -11, -3.3):
                m.beam((x, y, DECK), (x, y, DECK+3.6), .1, STEEL, 4)

    # South terrace: stair head, wooden pergola and a few movable seats.
    m.box(-7.9, -27.3, DECK, 1.6, 4.6, 2.8, metal("9fb0b5"), bottom=False)
    wood = "a5724b"
    for x in (8.3, 13.1):
        for y in (-25.3, -19.4):
            m.box(x, y, DECK, .42, .42, 2.9, wood, bottom=False)
    for y in (-25.3, -19.4):
        m.box(10.7, y, DECK+2.9, 6.2, .3, .35, wood)
    count = 10 if m.detail else 5
    for j in range(count):
        m.box(8+5.4*j/(count-1), -22.35, DECK+3.25, .22, 7.4, .24, wood)
    if m.detail:
        for x, y in ((-3.8, -26), (-.8, -26), (-3.8, -28.6), (-.8, -28.6)):
            m.box(x, y, DECK+.6, 1.2, 1.2, .14, "eee9df")
            m.box(x, y, DECK, .2, .2, .6, DARK, bottom=False)
        m.box(-2.3, -31, DECK, 4.2, .9, .75, "71805a", bottom=False)
        m.box(6.6, -18, DECK, .9, 8, .9, "71805a", bottom=False)
        for x in (10.2, 12.4, 14.6):
            m.box(x, -28.2, DECK, 1.1, 1, .5, "eee9df", bottom=False)
    for y in (-4.4, 4.1):
        flag(m, y)


def build(m):
    pavilion(m, -30.8, -16.4, 0, 3)
    pavilion(m, 16.4, 30.8, 2, 11)
    centre(m)
    wing(m)
    ends = (.04, .11, .225, .775, .89, .96)
    loggia(m, [(4.4, -30), (17.5, -30), (17.5, -16.4), (4.4, -16.4)],
           {0: ends, 1: ends}, 5)
    loggia(m, [(4.4, 16.4), (17.5, 16.4), (17.5, 30), (4.4, 30)],
           {1: ends, 2: ends}, 9)
    loggia(m, [(5, -16.4), (16.5, -16.4), (16.5, 16.4), (5, 16.4)],
           {1: (.03, .115, .145, .36, .39, .61, .64, .855, .885, .97)}, 13)
    # Close the short returns where the top storey steps back.
    for a, b in (((17.5, -16.4), (16.4, -16.4)), ((16.4, 16.4), (17.5, 16.4))):
        m.wall(a, b).panel(.55, floor(12), 1.1, EAVE-.85-floor(12), STEEL, 0)
    eave(m)
    roof(m)
