"""City Square Mall, 180 Kitchener Road. Kitchener Road is on the negative Y side.

The hall, annex strips and roof pavilion follow Open Buildings outlines, moved
back to ground level because tall roofs lean in the source imagery.
Heights, the Kitchener Road front, the north wing and all ornament are estimates.
"""

from art import curtain, glass, leaf, metal, standing_seam, warm

# West end of the front, east shoulder, chamfered entrance corner, then the
# north-east side and the canted corner toward the park.
BASE = [(-48.4, -20), (36.5, -27), (48.4, -17.5), (48.4, 15), (46, 18),
        (46, 78), (-33, 78), (-48.4, 43)]

PLACE = dict(
    name="City Square Mall",
    at=[103.8564148, 1.3112348],
    angle=-40.616,
    group="attraction",
    view=[0, 16, 18, 17.95, 58, 78],
    detail=52,
    replace=[BASE],
    lot=dict(
        ground=[(-50, -21.5), (37, -28.7), (50, -18.3), (50, 15.2), (47.5, 18.5),
                (47.5, 79.5), (-34, 79.5), (-50, 43.4)],
        surface="plaza",
    ),
)

BRONZE = metal("806f68")
BRONZE_DARK = "57494a"
WHITE = "dfe0da"
STEEL = metal("bcc3c5")
ROOF = standing_seam("dfe3e2")
ROOF_GREY = "a9adab"
SPANDREL = "8b9395"
PANE = glass("416077")
PANE_DARK = glass("2f4353")
ATRIUM = curtain("66899d")
SKYLIGHT = glass("6f99a8")
AWNING = glass("6f968c")
DECK = "a65f43"
GREEN = leaf("5f7f45")
SHOP = warm("8a7a63")

LEVEL = 5.5      # underside of the overhanging floors
FRONT = 17.0     # top of the bronze front block
SKY = 30.5       # sky park deck
OFFICE = [31.6, 35.7, 39.8]


def lit_bay(*key):
    """The same sparse occupied bays at both detail levels."""
    n = 2166136261
    for k in (*key, 7, 13):
        n = ((n ^ int(k)) * 16777619) % 2 ** 32
        n ^= n >> 13
    return n % 6 == 0


def crown(y):
    """Shallow vault, highest beside the annex and low over Kitchener Road."""
    return 35 - 8.6 * ((11.5 - y) / 29) ** 2


def between(a, b, n):
    return [a + (b - a) * i / n for i in range(n + 1)]


def glazing(m, wall, z, h, n, key, margin=0.5, out=0.06, tint=PANE):
    """One dark ribbon, thin mullions up close, and a few occupied bays."""
    mid, span = wall.length / 2, wall.length - 2 * margin
    wall.panel(mid, z, span, h, tint, out)
    step = span / n
    for i in range(n):
        if lit_bay(key, i, round(z)):
            wall.panel(margin + step * (i + .5), z + .15, step - .3, h - .3,
                       warm("6d7f88"), out + .06)
    if m.detail:
        for i in range(1, n):
            wall.panel(margin + step * i, z, .13, h, STEEL, out + .11)


def ground_floor(m):
    inner = [(-45.5, -16.5), (35.5, -23), (44.5, -15.5), (45.4, 15), (43.6, 18),
             (43.6, 75.5), (-31.2, 75.5), (-45.5, 42.5)]
    m.prism(BASE, 0, .55, "bdb5a6")
    m.prism(inner, .55, LEVEL, "a59c8d", cap=False)
    m.cap([(x, y) for x, y in BASE][::-1], LEVEL, "d8cdb9")
    walls = m.walls(inner)
    # Shopfronts face the park, Kitchener Road and the entrance corner.
    for k, n in ((0, 16), (1, 3), (2, 6), (7, 11)):
        w = walls[k]
        step = w.length / n
        for i in range(n):
            tint = SHOP if (i + k) % 3 != 1 else PANE_DARK
            w.panel(step * (i + .5), .85, step - .55, 3.7, tint, .05)
    # Service side on Kitchener Link, with dark loading doors.
    for s in (15, 25, 47, 57):
        walls[5].panel(s, .6, 7, 3.9, "4b5152", .05)
    for k, n in ((0, 10), (2, 4), (4, 6), (7, 6)):
        w = m.wall(BASE[k], BASE[(k + 1) % 8])
        for i in range(n):
            x, y = w.xy(w.length * (i + .5) / n, -1)
            m.column(x, y, .55, .48, LEVEL - .55, BRONZE, 10 if m.detail else 5, cap=False)
    # Steps at the canted Kitchener Road corner.
    w = m.wall(BASE[1], BASE[2])
    for i in range(3 if m.detail else 1):
        w.box(w.length / 2, 0, 9, .9 - .25 * i, .42 - .13 * i, "cbc3b5", .25 + .2 * i)
    for s in (3.2, 7.6, 12):
        m.light(*w.xy(s, -1), 4.9, 5, "ffd09a")
    w = m.wall(BASE[7], BASE[0])
    for s in (20, 31, 42, 53):
        m.light(*w.xy(s, .5), 4.8, 6, "ffd09a")


def front_block(m):
    a, b, c = BASE[:3]
    # The entrance corner is an open stack of balconies between two bronze piers.
    corner = m.wall(b, c)
    p1, p2 = corner.xy(3.1), corner.xy(corner.length - 3.1)
    q1, q2 = corner.xy(3.1, -3.4), corner.xy(corner.length - 3.1, -3.4)
    ring = [a, b, p1, q1, q2, p2, c, (48.4, -9), (-48.4, -9)]
    m.prism(ring, LEVEL, FRONT, BRONZE, cap="b0aaa0")
    recess = m.wall(q1, q2)
    for i, z in enumerate((LEVEL, 9.35, 13.2, FRONT - .45)):
        m.prism([q1, p1, p2, q2], z, z + .45, "b9b1a7", bottom=True)
        if i < 3:
            recess.panel(recess.length / 2, z + .6, recess.length - .4, 2.8,
                         SHOP if i == 0 else PANE_DARK, .06)
            corner.panel(corner.length / 2, z + .45, corner.length - 6.4, 1.05,
                         glass("8ba4a9"), -.05)
    # Blank panel, framing only. No lettering.
    corner.box(corner.length / 2, LEVEL + .1, corner.length - 6.3, .25, 1.7, "39393d", .1)

    # Long Kitchener Road front, three wide glazed bays and a solid clad end.
    w = m.wall(a, b)
    for k, (s, width) in enumerate(((7.4, 11.8), (24, 17), (42, 17), (60, 17))):
        for j, z in enumerate((6.6, 11.9)):
            w.panel(s, z, width, 4.25, PANE, .06)
            step = width / 8
            for i in range(8):
                if lit_bay(k, i, j):
                    w.panel(s + step * (i - 3.5), z + .1, step - .2, 4.05, warm("6d7f88"), .12)
            if m.detail:
                for i in range(1, 8):
                    w.panel(s + step * (i - 4), z, .12, 4.25, STEEL, .16)
                w.panel(s, z + 2.1, width, .12, STEEL, .17)
    w.box(76.8, 10.3, 9.5, .22, 4.3, "46403f", .12)
    side = m.wall(c, (48.4, -9))
    side.panel(side.length / 2, 7, side.length - 1.5, 8, BRONZE_DARK, .05)
    if m.detail:
        for z in (7.4, 9.3, 15.1):
            w.panel(76.8, z, 15, .06, BRONZE_DARK, .05)
        for s in (69.5, 73, 80.5, 84.2):
            w.panel(s, LEVEL + .2, .06, 11, BRONZE_DARK, .05)

    # Setback terrace glazing below the vault, with a green glass awning.
    m.prism([(-47.5, -14.4), (47.5, -14.4), (47.5, -8), (-47.5, -8)], FRONT, 24.5, SPANDREL, cap=False)
    t = m.wall((-47.5, -14.4), (47.5, -14.4))
    glazing(m, t, FRONT + .4, 3.7, 24, 3)
    t.panel(47.5, 22, 92, 2.2, PANE_DARK, .06)
    outer = [(-50, -21.6), (36.9, -28.8), (50.2, -18.1)]
    inner = [(-47.5, -14.8), (35, -16.5), (47.8, -13.4)]
    for i in range(2):
        o1, o2, i1, i2 = outer[i], outer[i + 1], inner[i], inner[i + 1]
        m.quad((*o1, 20.9), (*o2, 20.9), (*i2, 21.7), (*i1, 21.7), AWNING)
        m.quad((*i1, 21.58), (*i2, 21.58), (*o2, 20.78), (*o1, 20.78), AWNING)
        m.beam((*o1, 20.85), (*o2, 20.85), .17, WHITE, 4)
        if m.detail:
            n = 22 if i == 0 else 4
            for j in range(n + 1):
                f = j / n
                p = [o1[k] + (o2[k] - o1[k]) * f for k in (0, 1)]
                q = [i1[k] + (i2[k] - i1[k]) * f for k in (0, 1)]
                m.beam((*p, 20.98), (*q, 21.78), .09, WHITE, 3)
    if m.detail:
        for p, q in ((a, b), (c, (48.4, -9))):
            r = m.wall(p, q)
            r.panel(r.length / 2, FRONT, r.length, 1.05, glass("91a9ac"), -.25)


def hall(m):
    n = 10 if m.detail else 6
    ys = between(-15, 15, n)
    for side in (-1, 1):
        x = 47.9 * side
        for a, b in zip(ys, ys[1:]):
            pts = [(x, a, LEVEL), (x, b, LEVEL), (x, b, crown(b) - .3), (x, a, crown(a) - .3)]
            m.quad(*(pts if side > 0 else pts[::-1]), ATRIUM)
        if m.detail:
            xx = x + side * .12
            for y in between(-13, 13, 13):
                m.box(xx, y, LEVEL, .1, .14, crown(y) - LEVEL - .5, STEEL, top=False, bottom=False)
            for z in between(9, 29, 8):
                half = 13 - max(0, z - 26) * 2.2
                m.box(xx + side * .02, 13.5 - half, z, .08, 2 * half, .12, STEEL, bottom=False)
    # The roof is a thin curved sheet that overhangs every side.
    ys = between(-18, 15, n)
    for a, b in zip(ys, ys[1:]):
        za, zb = crown(a), crown(b)
        m.quad((-50.4, a, za + .5), (50.4, a, za + .5), (50.4, b, zb + .5), (-50.4, b, zb + .5), ROOF)
        m.quad((-50.4, b, zb - .3), (50.4, b, zb - .3), (50.4, a, za - .3), (-50.4, a, za - .3), "c9ccc8")
        m.quad((50.4, a, za - .3), (50.4, b, zb - .3), (50.4, b, zb + .5), (50.4, a, za + .5), WHITE)
        m.quad((-50.4, b, zb - .3), (-50.4, a, za - .3), (-50.4, a, za + .5), (-50.4, b, zb + .5), WHITE)
    z = crown(-18)
    m.quad((-50.4, -18, z - .3), (50.4, -18, z - .3), (50.4, -18, z + .5), (-50.4, -18, z + .5), WHITE)
    z = crown(15)
    m.quad((50.4, 15, SKY), (-50.4, 15, SKY), (-50.4, 15, z + .5), (50.4, 15, z + .5), WHITE)

    # A continuous rooflight along the crest and narrow slots down the slope.
    def strip(x0, x1, y0, y1, steps, tint, lift=.62):
        for a, b in zip(between(y0, y1, steps), between(y0, y1, steps)[1:]):
            m.quad((x0, a, crown(a) + lift), (x1, a, crown(a) + lift),
                   (x1, b, crown(b) + lift), (x0, b, crown(b) + lift), tint)

    strip(-46, 46, 7, 12, 2, SKYLIGHT, .7)
    for i in range(11):
        x = -42.5 + 8.5 * i
        strip(x - .55, x + .55, -11.5, 5.5, 5 if m.detail else 3, SKYLIGHT, .74)
    if m.detail:
        for i in range(21):
            x = -46 + 4.6 * i
            m.beam((x, 7, crown(7) + .75), (x, 12, crown(12) + .75), .1, WHITE, 3)


def park_front(m):
    """Bronze shop boxes either side of the tall atrium glass, facing the park."""
    for k, (y0, y1) in enumerate(((-19.9, -8.9), (5, 14.95))):
        y, d = (y0 + y1) / 2, y1 - y0
        m.box(-48.75, y, LEVEL, 1.7, d, FRONT - LEVEL, BRONZE, top="b0aaa0")
        w = m.wall((-49.6, y1), (-49.6, y0))
        w.panel(d / 2, 7, d - 2.4, 8.4, PANE, .05)
        for i in range(5):
            for j in range(3):
                if lit_bay(k + 7, i, j):
                    w.panel(1.2 + (d - 2.4) * (i + .5) / 5, 7.1 + 2.8 * j, (d - 2.4) / 5 - .2, 2.6,
                            warm("6d7f88"), .1)
        if m.detail:
            for i in range(1, 5):
                w.panel(1.2 + (d - 2.4) * i / 5, 7, .11, 8.4, STEEL, .14)
            for z in (9.8, 12.6):
                w.panel(d / 2, z, d - 2.4, .11, STEEL, .14)
        # Short glass canopy above each box, stopping at the Kitchener Road awning.
        south = max(y0, -14.6)
        m.box(-49.6, (south + y1) / 2, 21.2, 3.6, y1 - south, .22, AWNING)
    m.box(-50, -1.95, LEVEL - .5, 4.2, 13.7, .4, WHITE)


def north_wing(m):
    ring = [(-48.4, 15), (-1.3, 15), (-1.3, 78), (-33, 78), (-48.4, 43)]
    m.prism(ring, LEVEL, SKY, WHITE, cap=ROOF_GREY)
    west = m.wall((-48.4, 43), (-48.4, 15))
    cant = m.wall((-33, 78), (-48.4, 43))
    back = m.wall((-1.3, 78), (-33, 78))
    # Strip windows beside a dark service recess, below plain light panels.
    for j, z in enumerate((7.2, 12.2, 17.2)):
        west.panel(6.6, z, 11.5, 3.5, PANE, .06)
        cant.panel(34.8, z, 5.2, 3.5, PANE, .06)
        for i in range(4):
            if lit_bay(j, i, 4):
                west.panel(2.3 + 2.87 * i, z + .15, 2.5, 3.2, warm("6d7f88"), .11)
        if m.detail:
            for i in range(1, 4):
                west.panel(.85 + 2.87 * i, z, .12, 3.5, STEEL, .15)
    west.panel(18.5, 7, 6, 22, "70777a", .05)
    for z in (11.8, 16.8, 21.8):
        west.panel(18.5, z, 6, .7, WHITE, .1)
    west.box(24.7, 20.5, 5.6, .22, 7.5, "46484d", .12)      # blank sign panel
    for s, z in ((5, 9), (12, 21), (19, 14), (25, 25), (8, 26), (28, 8)):
        back.panel(s, z, 1.7, 2, PANE_DARK, .05)
    if m.detail:
        for w in (cant, back):
            for z in (10.5, 15.5, 20.5, 25.5):
                w.panel(w.length / 2, z, w.length - .1, .09, "b7bab5", .035)
            for i in range(1, 7):
                w.panel(w.length * i / 7, LEVEL, .08, SKY - LEVEL, "bfc1bc", .03)
    # Low parapet around the roof garden.
    for p, q in ((ring[4], ring[0]), (ring[3], ring[4]), (ring[2], ring[3])):
        w = m.wall(p, q)
        w.box(w.length / 2, SKY, w.length, .35, 1.1, WHITE, -.2)

    # Sky park: timber deck, planted borders, long walk beside the annex.
    z = SKY + .12
    m.cap([(-47.6, 15.6), (-10, 15.6), (-10, 53), (-43.4, 53), (-47.6, 43.4)], z, GREEN)
    m.cap([(-42, 37.4), (-10, 37.4), (-10, 49), (-27, 50.5), (-38, 47), (-43.5, 41.5)], z + .12, DECK)
    m.box(-6.6, 46.5, SKY, 5, 62, .28, DECK, bottom=False)
    for x, y, h in ((-45, 19, 3), (-45, 27, 3.4), (-45, 34, 3), (-37, 49.6, 3.8), (-31, 51.5, 3.4), (-22, 51.8, 3.7)):
        m.tree(x, y, z, h, "oak")

    # Timber pavilion with solar panels, plan from the roof footprint record.
    m.box(-26, 27.6, SKY, 26.4, 15, 4.5, "b9875a", top=False, bottom=False)
    for y, s in ((20.1, -1), (35.1, 1)):
        for i in range(5):
            tint = warm("7d8a86") if i == 2 else PANE_DARK
            m.box(-36.4 + 5.2 * i, y + s * .06, SKY + .7, 4, .1, 3, tint, bottom=False)
    m.box(-26, 27.6, SKY + 4.5, 28.8, 17.3, .4, "d8d6cd")
    for i in range(6):
        for j in range(2):
            m.box(-37.6 + 4.65 * i, 23.7 + 7.8 * j, SKY + 4.98, 4.2, 6.8, .1, glass("263746"), bottom=False)

    # White plant and lift house at the back.
    core = [(-31, 55), (-11, 55), (-11, 77), (-32.2, 77), (-39, 62), (-39, 55)]
    m.prism(core, SKY, SKY + 4.3, WHITE, cap=False)
    m.prism([(-32, 54), (-10, 54), (-10, 77.4), (-32.6, 77.4), (-40, 61.4), (-40, 54)],
            SKY + 4.3, SKY + 4.8, "c3c7c5", bottom=True)
    m.box(-28, 64, SKY + 4.8, 7, 5, 4.2, WHITE, bottom=False)
    if m.detail:
        for i in range(9):
            m.box(-24.5, 56.5 + 2.4 * i, SKY + 4.81, 24, .12, .09, "9fa5a4", bottom=False)


def shed(m, x0, x1, y0, y1, z, west, east, tint, roof):
    a, b, c, d = (x0, y0), (x1, y0), (x1, y1), (x0, y1)
    m.quad((*a, z), (*b, z), (*b, east), (*a, west), tint)
    m.quad((*c, z), (*d, z), (*d, west), (*c, east), tint)
    m.quad((*b, z), (*c, z), (*c, east), (*b, east), tint)
    m.quad((*d, z), (*a, z), (*a, west), (*d, west), tint)
    m.quad((*a, west), (*b, east), (*c, east), (*d, west), roof)


def annex(m):
    # Low link to the hall, then three parallel strips with separate roofs.
    m.box(22.3, 16.5, LEVEL, 47.2, 3, SKY - LEVEL, SPANDREL, top=ROOF_GREY, bottom=False)
    link = m.wall((45.9, 15), (45.9, 18))
    for z in (7, 12, 17, 22, 27):
        link.panel(1.5, z, 2.4, 2.8, PANE, .06)
    y0, y1 = 18, 78
    shed(m, -1.3, 15.9, y0, y1, LEVEL, 48, 45, SPANDREL, ROOF_GREY)
    shed(m, 16.1, 27.9, y0 + .7, y1 - .7, LEVEL, 46.6, 44.4, ATRIUM, SKYLIGHT)
    m.box(36.3, 48, LEVEL, 16.4, 60, 38.3, SPANDREL, top=ROOF_GREY, bottom=False)
    # Louvred plant enclosure on the Kitchener Link side.
    m.box(38.4, 48, 43.8, 11.6, 58, 2.8, metal("7f8788"), bottom=False)
    if m.detail:
        for z in (44.3, 45, 45.7):
            m.box(38.4, 48, z, 11.75, 58.15, .13, "626a6c", top=False, bottom=False)
        for i in range(12):
            y = 21 + 4.9 * i
            m.beam((16.1, y, 46.7), (27.9, y, 44.5), .12, STEEL, 3)
        for y in (24, 36, 48, 60, 72):
            m.box(7.5, y, 46.3, 4, 5, 1.5, "8f9696", bottom=False)

    floors = [6.9, 11.9, 16.9, 21.9, 26.9] + OFFICE
    # Kitchener Link face: continuous office bands above a clad two-storey base.
    east = m.wall((44.5, y0), (44.5, y1))
    for k, z in enumerate(floors):
        glazing(m, east, z, 2.75, 20, k + 20)
    m.box(45.2, 56.8, LEVEL, 1.6, 42.4, 10.4, BRONZE, top="a49b93")
    base = m.wall((46, 35.6), (46, 78))
    for j, z in enumerate((6.8, 11.7)):
        for i in range(9):
            base.panel(2.6 + 4.6 * i + j * 1.1, z, .8, 3, PANE_DARK, .05)
    # Short ends on the north-east street and above the hall.
    for a, b, k, n in (((15.9, y1), (-1.3, y1), 41, 6), ((44.5, y1), (28.1, y1), 42, 6),
                       ((-1.3, y0), (15.9, y0), 43, 6), ((28.1, y0), (44.5, y0), 44, 6)):
        w = m.wall(a, b)
        for j, z in enumerate(floors if a[1] == y1 else OFFICE):
            glazing(m, w, z, 2.75, n, k + j)
    # Park face above the garden, shaded by a tall curved fin screen.
    west = m.wall((-1.3, y1), (-1.3, y0))
    for j, z in enumerate(OFFICE):
        glazing(m, west, z, 2.75, 21, 60 + j)
    lean = [(31.5, -2.5), (38, -3.1), (44, -3), (50.6, -2)]
    for i in range(8):
        y = y0 + .3 + 59.4 * i / 7
        m.rail([(x, y, z) for z, x in lean], .17, STEEL, 4 if m.detail else 3)
        if m.detail:
            for z in (35, 39.2, 43.2):
                m.beam((-1.3, y, z), (-3, y, z), .08, STEEL, 3)
    LOUVRE = metal("8d8782")
    m.quad((-2.95, y1, 43.6), (-2.95, y0, 43.6), (-2.1, y0, 49.7), (-2.1, y1, 49.7), LOUVRE)
    m.quad((-2.85, y0, 43.6), (-2.85, y1, 43.6), (-2, y1, 49.7), (-2, y0, 49.7), LOUVRE)
    if m.detail:
        for i in range(10):
            z = 44 + .6 * i
            x = -3.04 + .85 * (z - 43.6) / 6.1
            m.box(x, 48, z, .16, 60, .12, "6f6a67", bottom=False)
        for z in (34.7, 38.8, 42.9):
            m.box(-3.1, 48, z, .5, 60, .12, STEEL)


def build(m):
    ground_floor(m)
    front_block(m)
    hall(m)
    park_front(m)
    north_wing(m)
    annex(m)
