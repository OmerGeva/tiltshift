"""Terminal Commerce Building, 401 North Broad Street, Philadelphia, 1929-31.

The Reading Company put this office, showroom and warehouse block over its
freight station, beside the line that is now the Rail Park. Outline, setbacks,
courts, truck ramp and roof plant follow the 2024 federal lidar. Broad Street is
on the negative Y side. East and north offsets along the block are kept in the
survey's own (u, v) and turned into model axes by P.
"""
from art import ashlar, brick, glass, warm

PLACE = dict(
    name="Terminal Commerce Building",
    at=[-75.1608217, 39.95980772],
    angle=-99.26,
    group="building",
    view=[-3, -14, 24, 18.15, 60, 138],
    detail=110,
    replace=[[[-34.4, -80.6], [34.4, -80.6], [34.4, 80.5], [-30.1, 80.5], [-34.4, 54]],
             [[-41.6, -60.3], [-34.5, -60.3], [-34.5, 6.6], [-41.6, 6.6]]],
    lot=dict(ground=[[-35.4, -81.6], [35.4, -81.6], [35.4, 81.5], [-31, 81.5], [-35.4, 54.4],
                     [-35.4, 7.4], [-42.4, 7.4], [-42.4, -61.2], [-35.4, -61.2]], surface="plaza"),
)

BUFF = brick("d2b680")
SHADE = brick("bda372")
WARE = brick("c5ab7c")
BASE = ashlar("cfa988")
BAND = ashlar("dcc09f")
CAP = ashlar("bdbeb2")
TILE = "6f9a88"
DARKTILE = "4c776f"
CREAM = "e6ddb9"
RUST = "b9603a"
BLUE = "44609c"
GOLD = "d6a748"
COPING = "bb6b48"
PLAIN = "cdb692"
TAN = "a88c6f"
BROWN = "6f5b4b"
COURT = "654b40"
STEEL = "868f91"
PALE = "a9b0af"
DARK = "4d5558"
TEAL = "559a8b"
FAN = "34393b"
PANES = [glass("46545c"), glass("52616a"), glass("7f8b8d"), glass("3d4a52")]
LAMP = warm("52616a")
INDUSTRIAL = [glass("6d8288"), glass("5d7178"), glass("87989a")]
WLAMP = warm("6d8288")

U0, V0 = -1.5, -1.6
BOT, FLOOR = 10.2, 3.89          # first upper floor and storey height
DECK, TOP, WTOP = 49.1, 51.2, 50.0
LOW, LOWTOP = 41.3, 43.45


def P(u, v):
    return (V0 - v, u - U0)


def rect(m, u0, v0, u1, v1, z, tint):
    m.quad(*[(*P(u, v), z) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))], tint)


def block(m, u0, v0, u1, v1, z, top, tint, cap=None):
    x, y = P((u0 + u1) / 2, (v0 + v1) / 2)
    m.box(x, y, z, abs(v1 - v0), abs(u1 - u0), top - z, tint, top=cap, bottom=False)


def noise(*k):
    n = 7
    for i in k:
        n = (n * 1103515245 + int(i) * 7919 + 12345) & 0x7fffffff
        n ^= n >> 13
    return (n % 997) / 997


def slab(m, w, s, z, width, depth, h, tint, out=0, top=None):
    """A box on a wall without the underside, which is never seen."""
    m.box(*w.xy(s, out), z, width, depth, h, tint, w.angle, top, bottom=False)


def parapet(m, a, b, z, top, tint, cap=None, t=.45):
    """A low wall whose outer face carries on the facade below it."""
    w = m.wall(a, b)
    slab(m, w, w.length / 2, z, w.length, t, top - z, tint, -t / 2 - .01, cap)


def crown(m, w, a, b, top, n, side):
    """Colored terra cotta between the pier caps, reduced to simple bars."""
    mid, width = (a + b) / 2, b - a
    w.panel(mid, top - 2.55, width, 2.3, TILE, .06)
    w.panel(mid, top - .27, width, .3, COPING, .1)
    if not m.detail:
        return
    w.panel(mid, top - 2.55, width, .22, RUST, .1)
    w.panel(mid, top - 2.33, width, .13, GOLD, .1)
    step = width / n
    for i in range(n):
        s = a + step * (i + .5)
        w.panel(s, top - 2.1, step * .5, 1.25, DARKTILE, .1)
        w.panel(s, top - 1.95, .2, 1.2, CREAM, .14)
        w.panel(s, top - .85, .5, .36, GOLD if i % 2 else RUST, .14)


def bay(m, w, a, b, n, floors, top, key, pier=1.15):
    """One bay of tall office windows between brick piers, up to its crown."""
    a, b = a + pier / 2, b - pier / 2
    step = (b - a) / n
    wide = step - .42
    for f in range(floors):
        z = BOT + FLOOR * f + .85
        if not m.detail:
            w.panel((a + b) / 2, z, b - a - .42, 2.5, PANES[(key + f) % 2], .05)
        # Whole suites are lit together, so neighbors often share a light.
        suite = noise(key, f)
        for i in range(n):
            s = a + step * (i + .5)
            lit = suite > .86 or noise(key, f, i, 3) > .93
            if lit:
                w.panel(s, z, wide, 2.5, LAMP, .09)
            elif m.detail:
                w.panel(s, z, wide, 2.5, PANES[int(noise(key, f, i) * 3.99)], .05)
            if m.detail:
                w.panel(s, z + 1.22, wide, .09, "8b7a62", .11)
    if m.detail:
        # A second line of tile sits between the two highest floors.
        z = BOT + FLOOR * (floors - 1) - .42
        for i in range(n):
            s = a + step * (i + .5)
            w.panel(s, z, wide, 1.15, DARKTILE, .07)
            w.panel(s, z + .2, wide * .4, .75, GOLD, .1)
        for i in range(1, n):
            slab(m, w, a + step * i, BOT, .3, .3, top - 2.6 - BOT, BUFF, top=False)
    crown(m, w, a, b, top, n, key)


def piers(m, w, marks, top, z=BOT, ends=True):
    for i, s in enumerate(marks):
        if not ends and i in (0, len(marks) - 1):
            continue
        s = min(max(s, .55), w.length - .55)
        slab(m, w, s, z, 1.1, .7, top - 2.7 - z, BUFF, top=False)
        slab(m, w, s, top - 2.7, 1.3, .86, 2.82, CAP)


def storefronts(m, w, marks, dark=(), entry=None):
    """The stone base with one tall opening to each bay."""
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        s, width = (a + b) / 2, b - a - 1.7
        w.panel(s, .1 if i in dark else .7, width, 7.0 if i in dark else 6.4, "30302f" if i in dark else PANES[3], .05)
        if i not in dark and i != entry and noise(i, marks[-1], 5) > .6:
            w.panel(s, 1.1, width * .8, 2.8, LAMP, .12)
        if m.detail:
            w.panel(s, 4.3, width, .3, DARK, .1)
            if i not in dark:
                w.panel(s, 4.6, width, 2.5, INDUSTRIAL[1], .08)
                w.panel(s, .7, width, .4, DARK, .1)
            for k in range(1, 4):
                w.panel(a + .85 + width * k / 4, 4.6, .09, 2.5, DARK, .12)
            teeth = max(3, round(width / .8))
            for k in range(teeth):
                t = a + .85 + width * k / teeth
                d = width / teeth
                m.tri(w.pt(t, 7.55, .08), w.pt(t + d, 7.55, .08), w.pt(t + d / 2, 8.2, .08), GOLD)
    w.box(w.length / 2, 9.85, w.length, .5, .3, BAND)


def front(m):
    """Broad Street, stepping up from two corner pavilions to the tower."""
    x = lambda v: V0 - v + 34.4
    w = m.wall((-34.4, -80.6), (34.4, -80.6))
    left = [x(25.1), x(20.0), x(14.4), x(9.3)]
    right = [x(-13.4), x(-18.5), x(-23.7), x(-28.9)]
    steps = [x(9.3), x(2.2), x(-6.5), x(-13.4)]
    marks = [0, *left, *steps[1:3], *right, w.length]
    storefronts(m, w, marks, dark=(0,), entry=5)
    bay(m, w, .5, left[0], 3, 8, LOWTOP, 11)
    bay(m, w, right[3], w.length - .5, 3, 8, LOWTOP, 12)
    for i, n in enumerate((2, 3, 2)):
        bay(m, w, left[i], left[i + 1], n, 10, TOP, 13 + i)
        bay(m, w, right[i], right[i + 1], n, 10, TOP, 17 + i)
    bay(m, w, steps[0], steps[1], 3, 11, 55.1, 21)
    bay(m, w, steps[2], steps[3], 3, 11, 55.1, 22)
    piers(m, w, [0, w.length], LOWTOP)
    piers(m, w, left[:3] + right[1:], TOP)
    piers(m, w, [steps[0] + .3, steps[3] - .3], 55.1)
    tower(m, w, steps[1], steps[2])
    # Entrance frame, with its lettering left out.
    s = (steps[1] + steps[2]) / 2
    for d in (-3.5, 3.5):
        w.box(s + d, 0, 1.6, 1.5, 9.4, BASE)
        if m.detail:
            w.box(s + d, 0, .8, 1.8, 9.9, BAND)
    w.box(s, 7.5, 5.6, 1.3, 2.9, BASE)
    w.panel(s, 8.1, 4.1, 1.6, BAND, .72)
    w.panel(s, .1, 3.2, 6.6, LAMP, .13)
    if m.detail:
        for d in (-1.6, 0, 1.6):
            w.panel(s + d, .1, .12, 6.6, DARK, .16)
        for z in (2.7, 4.6):
            w.panel(s, z, 3.2, .16, DARK, .16)
        w.box(s, 2.9, 4, 1.6, .22, DARK, out=.6)


def tower(m, w, a, b):
    """The water tank tower: broad brick corners and three tall tile panels."""
    s = (a + b) / 2
    bay(m, w, s - 2.75, s + 2.75, 3, 11, 55.6, 23, pier=.2)
    for d in (a + .85, b - .85):
        w.box(d, BOT, 1.7, .7, 60.4 - BOT, BUFF, top=False)
    m.box(*w.xy(s, -2.75), 49.1, b - a, 5.5, 11.3, BUFF, top=False, bottom=False)
    block(m, -76.6, -6.5, -61.4, 2.2, 49.1, 61.7, PLAIN, TAN)
    y0, y1 = P(-76.6, 0)[1], P(-61.4, 0)[1]
    x0, x1 = P(0, 2.2)[0], P(0, -6.5)[0]
    for p, q in (((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        parapet(m, p, q, 61.7, 62.55, PLAIN)
        if m.detail:
            c = m.wall(p, q)
            c.panel(c.length / 2, 58.8, c.length - 1, .55, TILE, .05)
            for i in range(7):
                c.panel((c.length - 1) * i / 6 + .5, 58.65, .5, .85, PLAIN, .09)
    # Stone and tile head, open at the back above the tank roof.
    m.box(*w.xy(s, -2.72), 60.4, b - a + .1, 5.6, 3.6, CAP, top=False, bottom=False)
    m.box(*w.xy(s, -2.72), 61.7, b - a - .8, 4.7, .05, TAN, bottom=False)
    head = [(0, a, b), (1, -80.6, -75.1), (2, -75.1, -80.6)]
    for side, p, q in head:
        c = w if side == 0 else m.wall((x1, p), (x1, q)) if side == 1 else m.wall((x0, p), (x0, q))
        mid, span = ((a + b) / 2, b - a) if side == 0 else (c.length / 2, c.length)
        c.box(mid, 63.72, span + .3, .35, .28, COPING)
        c.panel(mid, 62.2, span, 1.5, RUST, .1)
        n = 9 if side == 0 else 6
        if m.detail:
            for i in range(n):
                t = mid + span * ((i + .5) / n - .5)
                c.panel(t, 62.3, .36, 1.2, BLUE, .15)
                c.panel(t, 63.45, .5, .26, TILE, .16)
        c.panel(mid, 60.3, span, .3, GOLD, .1)
        for i in range(3 if side == 0 else 2):
            t = mid + 1.75 * (i - (1 if side == 0 else .5))
            low, high = (55.75, 60.0) if side == 0 else (56.0, 60.0)
            c.panel(t, low, 1.35, high - low, TILE, .09)
            if m.detail:
                c.panel(t, low + .2, .7, high - low - .9, CREAM, .13)
                c.panel(t, low + .3, .3, high - low - 1.2, DARKTILE, .17)
                c.panel(t, high - .75, .9, .5, RUST, .17)


def shoulders(m):
    """One raised storey beside each side of the tower."""
    for v0, v1, side in ((2.2, 9.3, -1), (-13.4, -6.5, 1)):
        block(m, -82.1, v0, -74.6, v1, 49.1, 54.5, BUFF, TAN)
        x0, x1 = P(0, v1)[0], P(0, v0)[0]
        y0, y1 = -80.6, P(-74.6, 0)[1]
        parapet(m, (x1, y1), (x0, y1), 54.5, 55.05, BUFF)
        p = ((x0, y1), (x0, y0)) if side < 0 else ((x1, y0), (x1, y1))
        parapet(m, *p, 54.5, 55.05, BUFF)
        parapet(m, (x0, y0), (x1, y0), 54.5, 55.05, BUFF)
        w = m.wall(*p)
        crown(m, w, 1.3, w.length - 1.3, 55.1, 3, 0)
        for s in (.65, w.length - .65):
            w.box(s, 52.4, 1.3, .4, 2.8, CAP)


def office(m, w, a, b, key, west):
    """The seven Broad Street bays that return along each side."""
    pav = 5.75
    lo, hi = (a, a + pav) if west else (b - pav, b)
    bay(m, w, lo + (.5 if west else 0), hi - (0 if west else .5), 2, 8, LOWTOP, key)
    piers(m, w, [lo if west else hi], LOWTOP)
    n = 7
    a1, b1 = (hi, b) if west else (a, lo)
    marks = [a1 + (b1 - a1) * i / n for i in range(n + 1)]
    for i in range(n):
        bay(m, w, marks[i], marks[i + 1], 3, 10, TOP, key + 2 + i)
    piers(m, w, marks, TOP)


def works(m, w, marks, key, floors=10, z0=BOT, height=2.75, top=None, pier=1.15):
    """Warehouse bays: wide steel windows between plain brick piers."""
    if not m.detail:
        # From afar one strip per bay sits behind one brick band per floor.
        for i, (a, b) in enumerate(zip(marks, marks[1:])):
            w.panel((a + b) / 2, z0 + .72, b - a - pier, FLOOR * (floors - 1) + height, INDUSTRIAL[i % 3], .04)
        for f in range(1, floors):
            w.panel((marks[0] + marks[-1]) / 2, z0 + FLOOR * f + height + .72 - FLOOR, marks[-1] - marks[0] - pier,
                    FLOOR - height, WARE, .07)
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        width, mid = b - a - pier, (a + b) / 2
        for f in range(floors):
            z = z0 + FLOOR * f + .72
            lit = noise(key, i, f, 9) > .87
            pane = INDUSTRIAL[int(noise(key, i, f) * 2.99)]
            if m.detail:
                w.panel(mid, z, width, height, pane, .04)
            if lit:
                # A lit room behind half of the window.
                w.panel(mid + width * (.25 if noise(i, f) > .5 else -.25), z, width / 2, height, WLAMP, .08)
            if m.detail:
                w.panel(mid, z + height * .62, width, .1, PALE, .11)
                for k in (1, 2):
                    w.panel(a + pier / 2 + width * k / 3, z, .11, height, PALE, .12)
    if top:
        for s in marks[1:-1]:
            slab(m, w, s, .2, .8, .36, top - .2, WARE, top=False)


def sides(m):
    south = m.wall((34.4, -80.6), (34.4, 80.5))
    cut = -35.0 - U0 + 80.6              # the change from office to warehouse
    office(m, south, 0, cut, 40, True)
    marks = [cut + (south.length - cut) * i / 18 for i in range(19)]
    works(m, south, marks, 60, top=49.2)
    storefronts(m, south, [cut * i / 8 for i in range(9)])
    yard(m, south, marks)

    north = m.wall((-34.4, 54), (-34.4, -80.6))
    end = north.length - cut
    office(m, north, end, north.length, 50, False)
    marks = [end * i / 14 for i in range(15)]
    works(m, north, marks, 80, top=49.2)
    storefronts(m, north, [north.length - 19.9, north.length - 13.2, north.length - 5.75, north.length])
    works(m, north, marks, 81, floors=1, z0=2, height=5.4)

    # The corner cut for the curve of the tracks, with an open stair at its end.
    curve = m.wall((-30.1, 80.5), (-34.4, 54))
    marks = [7.2 + (curve.length - 7.2) * i / 3 for i in range(4)]
    works(m, curve, marks, 90, top=49.2)
    works(m, curve, marks, 91, floors=1, z0=2, height=5.4)
    for f in range(12):
        curve.panel(2.6, 2.6 + FLOOR * f, 1.3, 2.5, "3c3630", .04)

    east = m.wall((34.4, 80.5), (-30.1, 80.5))
    a, b = 34.4 - P(0, -12.3)[0], 34.4 - P(0, 6.7)[0]
    for p, q, n, k in ((0, a, 4, 100), (b, east.length, 4, 110)):
        marks = [p + .6 + (q - p - 1.2) * i / n for i in range(n + 1)]
        works(m, east, marks, k, top=49.2)
    works(m, east, [a + (b - a) * i / 3 for i in range(4)], 120, floors=4)
    yard(m, east, [east.length * i / 11 for i in range(12)])


def yard(m, w, marks):
    """Loading doors and tall windows at the street, by eye."""
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        s, width = (a + b) / 2, b - a - 1.6
        door = i % 3 == 1
        w.panel(s, .1 if door else 1.4, width, 4.4 if door else 7.2, PALE if door else INDUSTRIAL[1], .05)
        if m.detail:
            if door:
                for k in range(1, 6):
                    w.panel(s, .1 + .73 * k, width, .07, STEEL, .08)
                w.panel(s, 5.3, width, 3.3, INDUSTRIAL[0], .05)
            else:
                w.panel(s, 4.9, width, .14, PALE, .1)
            w.panel(s, 6.9, width, .1, PALE, .1)
            w.panel(s, 1.4 if not door else 5.3, .12, 7.2 if not door else 3.3, PALE, .1)
    w.box((marks[0] + marks[-1]) / 2, 9.85, marks[-1] - marks[0], .4, .28, BAND)


def shell(m):
    outer = [(-34.4, -80.6), (34.4, -80.6), (34.4, 80.5), (-30.1, 80.5), (-34.4, 54)]
    v2, v3 = P(0, -12.3)[0], P(0, 6.7)[0]          # courtyard walls
    e0 = P(5.3, 0)[1]
    m.sides(outer, 0, outer, 9.9, BASE)
    m.sides(outer, 9.9, outer, 25.9, BUFF)
    m.sides(outer[:3] + [(v2, 80.5), (v2, e0), (v3, e0), (v3, 80.5)] + outer[3:], 25.9,
            outer[:3] + [(v2, 80.5), (v2, e0), (v3, e0), (v3, 80.5)] + outer[3:], LOW, BUFF)
    pn, ps = P(0, 25.1)[0], P(0, -28.9)[0]
    back = P(-76.4, 0)[1]
    upper = [(pn, -80.6), (ps, -80.6), (ps, back), (34.4, back), (34.4, 80.5), (v2, 80.5), (v2, e0),
             (v3, e0), (v3, 80.5), (-30.1, 80.5), (-34.4, 54), (-34.4, back), (pn, back)]
    m.sides(upper, LOW, upper, DECK, BUFF)
    c0, c1 = P(-35, 0)[1], P(-3.6, 0)[1]
    hole = [(v3, c0), (v3, c1), (v2, c1), (v2, c0)]
    m.sides(hole, 25.9, hole, DECK, BUFF)
    # Main roof: tan gravel to the west and north, dark to the south.
    m.quad((pn, -80.6, DECK), (ps, -80.6, DECK), (ps, back, DECK), (pn, back, DECK), TAN)
    m.quad((-34.4, back, DECK), (34.4, back, DECK), (34.4, c0, DECK), (-34.4, c0, DECK), TAN)
    m.cap([(-34.4, c0), (v3, c0), (v3, 80.5), (-30.1, 80.5), (-34.4, 54)], DECK, TAN)
    m.quad((v2, c0, DECK), (34.4, c0, DECK), (34.4, 80.5, DECK), (v2, 80.5, DECK), BROWN)
    m.quad((v3, c1, DECK), (v2, c1, DECK), (v2, e0, DECK), (v3, e0, DECK), BROWN)
    m.quad((v3, e0, 25.9), (v2, e0, 25.9), (v2, 80.5, 25.9), (v3, 80.5, 25.9), COURT)
    m.quad((v3, c0, 25.9), (v2, c0, 25.9), (v2, c1, 25.9), (v3, c1, 25.9), COURT)
    block(m, -34.9, -5.8, -19, 6.6, 25.9, 30.2, BUFF, COURT)
    parapet(m, (v2, 80.5), (v3, 80.5), 25.9, 26.8, BUFF, CAP)
    # Corner pavilions, two storeys lower.
    for x0, x1 in ((-34.4, pn), (ps, 34.4)):
        m.quad((x0, -80.6, LOW), (x1, -80.6, LOW), (x1, back, LOW), (x0, back, LOW), TAN)
        parapet(m, (x0, -80.6), (x1, -80.6), LOW, LOWTOP, BUFF, COPING)
    parapet(m, (34.4, -80.6), (34.4, back), LOW, LOWTOP, BUFF, COPING)
    parapet(m, (-34.4, back), (-34.4, -80.6), LOW, LOWTOP, BUFF, COPING)
    # Parapets.
    s0, s1 = P(0, 9.3)[0], P(0, -13.4)[0]
    for a, b in (((pn, -80.6), (s0, -80.6)), ((s1, -80.6), (ps, -80.6)), ((ps, -80.6), (ps, back)),
                 ((ps, back), (34.4, back)), ((34.4, back), (34.4, c0)), ((-34.4, c0), (-34.4, back)),
                 ((-34.4, back), (pn, back)), ((pn, back), (pn, -80.6))):
        parapet(m, a, b, DECK, TOP, BUFF, COPING)
    for a, b in (((34.4, c0), (34.4, 80.5)), ((34.4, 80.5), (v2, 80.5)), ((v3, 80.5), (-30.1, 80.5)),
                 ((-30.1, 80.5), (-34.4, 54)), ((-34.4, 54), (-34.4, c0))):
        parapet(m, a, b, DECK, WTOP, PLAIN)
    for a, b in (((v2, 80.5), (v2, e0)), ((v2, e0), (v3, e0)), ((v3, e0), (v3, 80.5)),
                 ((v3, c0), (v3, c1)), ((v3, c1), (v2, c1)), ((v2, c1), (v2, c0)), ((v2, c0), (v3, c0))):
        parapet(m, a, b, DECK, 49.75, WARE, t=.35)
    # Colored crown on the walls that face the two corner pavilions.
    for a, b, n in (((ps, -80.6), (ps, back), 2), ((ps, back), (34.4, back), 3),
                    ((-34.4, back), (pn, back), 3), ((pn, back), (pn, -80.6), 2)):
        w = m.wall(a, b)
        crown(m, w, 1, w.length - 1, TOP, n, 0)
        for s in (.5, w.length - .5):
            w.box(s, TOP - 2.7, 1.1, .4, 2.82, CAP)
        for f in (8, 9):
            for i in range(n):
                s = 1 + (w.length - 2) * (i + .5) / n
                w.panel(s, BOT + FLOOR * f + .85, 1.35, 2.3, PANES[i], .05)
    # Courtyard windows.
    for a, b, n, k in (((v2, 80.5), (v2, e0), 12, 130), ((v3, e0), (v3, 80.5), 12, 140),
                       ((v2, e0), (v3, e0), 3, 150), ((v3, c0), (v3, c1), 5, 160), ((v2, c1), (v2, c0), 5, 170),
                       ((v3, c1), (v2, c1), 3, 180), ((v2, c0), (v3, c0), 3, 190)):
        w = m.wall(a, b)
        for f in range(0 if m.detail else 6):
            if f or k not in (160, 190):
                w.panel(w.length / 2, 26.6 + FLOOR * f, w.length - 1.4, 2.4, INDUSTRIAL[f % 2], .05)
        for i in range(n):
            for f in range(6):
                s = w.length * (i + .5) / n
                lit = noise(k, i, f) > .9
                if f < 1 and k in (160, 190):
                    continue
                if lit or m.detail:
                    w.panel(s, 26.6 + FLOOR * f, w.length / n - 1.4, 2.4, WLAMP if lit else INDUSTRIAL[(i + f) % 2],
                            .05 if m.detail else .09)


def ramp(m):
    """The old truck ramp on the Noble Street side, below its roof struts."""
    top = [(-61.8, 5.5), (-57, 5.7), (-14, 9.75), (-9, 10.05), (5, 10.05)]
    conc = "9d968a"
    x0, x1 = P(0, 39.8)[0], -34.4
    for (a, za), (b, zb) in zip(top, top[1:]):
        a, b = a - U0, b - U0
        la, lb = (0, 0) if b < -38 + 1 else (za - 1.7, zb - 1.7)
        if a < -38 < b:
            la = lb = None
        m.quad((x0, a, za), (x1, a, za), (x1, b, zb), (x0, b, zb), "857d72")
        ba, bb = (za - 1.7, zb - 1.7) if la is None else (la, lb)
        m.quad((x0, b, bb), (x0, a, ba), (x0, a, za + .75), (x0, b, zb + .75), conc)
        if m.detail:
            m.quad((x0 + .25, a, za), (x0 + .25, b, zb), (x0 + .25, b, zb + .75), (x0 + .25, a, za + .75), conc)
            m.quad((x0, a, za + .75), (x0 + .25, a, za + .75), (x0 + .25, b, zb + .75), (x0, b, zb + .75), conc)
        if ba and m.detail:
            m.quad((x0, a, ba), (x0, b, bb), (x1, b, bb), (x1, a, ba), "6d675f")
    y0, y1 = -61.8 - U0, 5 - U0
    m.quad((x0, y0, 0), (x1, y0, 0), (x1, y0, 5.5), (x0, y0, 5.5), BASE)
    m.quad((x1, y1, 8.35), (x0, y1, 8.35), (x0, y1, 10.8), (x1, y1, 10.8), conc)
    w = m.wall((x0, y0), (x1, y0))
    w.panel(w.length / 2, .1, 4.4, 3.9, PALE, .05)
    # Closed garage under the low end, open deck on posts beyond it.
    for i in range(8):
        u = -52 + 8 * i
        z = 5.5 + (u + 61.8) * .092
        m.box(x0 + .5, u - U0, 0, .7, .7, min(z, 10) - 1.5, conc, top=False, bottom=False)
    m.quad((x0 + 2.4, y1 - 1, 0), (x0 + 2.4, y0, 0), (x0 + 2.4, y0, 4), (x0 + 2.4, y1 - 1, 8.35), "5b564f")
    for i in range(7):
        y = -55.5 + 6.7 * i - U0
        z = 5.5 + 6.7 * .092 * (i + 1)
        m.beam((-34.5, y, z + 5.6), (x0 + .2, y, z + .8), .16, DARK, 5 if m.detail else 3)


def fans(m, spots, z, r):
    if m.detail:
        for u, v in spots:
            m.column(*P(u, v), z, r, .12, FAN, 12 if r > 1 else 6)
            if r > 1:
                m.box(*P(u, v), z + .12, r * 1.9, .3, .07, PALE, .6, bottom=False)
                m.box(*P(u, v), z + .12, .3, r * 1.9, .07, PALE, .6, bottom=False)


def plant(m):
    """Cooling towers, stair heads, chillers and condenser rows from the survey."""
    # Cooling towers on open frames.
    for u0, v0, u1, v1, z, top, spots in (
            (-44.5, 14.2, -29.3, 24, 51.2, 57.0, [(u, v) for u in (-40.2, -33.6) for v in (16.7, 21.6)]),
            (-63.6, -24, -55.9, -11, 51.4, 57.6, [(-59.7, v) for v in (-21.8, -17.5, -13.2)])):
        block(m, u0 + .7, v0 + .7, u1 - .7, v1 - .7, 49.1, z, DARK, False)
        block(m, u0, v0, u1, v1, z, top - .9, PALE)
        fans(m, spots, top - .9, 1.8)
        r = [(*P(u, v), top) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]
        if m.detail:
            m.rail(r, .06, STEEL, 4, True)
            m.rail([(x, y, h - .45) for x, y, h in r], .04, STEEL, 3, True)
            for x, y, h in r:
                m.beam((x, y, top - .9), (x, y, h), .05, STEEL, 3)
            w = m.wall(P(u0, v0), P(u1, v0))
            for k in range(1, 5):
                w.panel(w.length * k / 5, z, .1, top - z - .9, STEEL, .04)
    # Stair and lift heads.
    for u0, v0, u1, v1, top in ((-48.8, .2, -34.8, 7.9, 56), (-35.2, 7.9, -28, 13.8, 54.4),
                                (-35.2, -29.2, -27.8, -18, 55.9), (4.9, -25.7, 12.2, -18, 53.4),
                                (44.7, -22.4, 52.1, -18.1, 53.1), (11.9, -33.9, 15.4, -28.1, 51.7),
                                (4.9, 6.8, 12.1, 14.7, 53.4), (44.9, 6.8, 52.2, 14.7, 53.4),
                                (71.6, 13.4, 78.7, 17.8, 56.2), (76.2, 17.8, 78.7, 25.6, 53.6)):
        block(m, u0, v0, u1, v1, DECK, top, SHADE, BROWN)
        if m.detail:
            block(m, u0 - .12, v0 - .12, u1 + .12, v1 + .12, top - .2, top + .06, PLAIN, BROWN)
    # Condenser rows on raised steel.
    rows = [(u, 12.6, 26.6, 53.8) for u in (-21, -16.3, -11.9, -7.5, -2.8)]
    rows += [(1.9, 14, 29.2, 53.9), (7.1, 14.5, 30, 54)]
    rows += [(u, 15.7, 29.5, 53.7) for u in (42.2, 47, 51.7)]
    rows += [(u, -30.6, -23.8, 52.5) for u in (46.2, 50.8, 55.2, 59.6, 64.1, 68.7)]
    for u, v0, v1, top in rows:
        block(m, u - 1.35, v0, u + 1.35, v1, 51, top, PALE, STEEL)
        if m.detail:
            n = round((v1 - v0) / 2.3)
            fans(m, [(u + d, v0 + (v1 - v0) * (i + .5) / n) for d in (-.65, .65) for i in range(n)], top, .48)
    for u0, v0, u1, v1 in ((-22.9, 13.5, 9, 14), (-22.9, 25.4, 9, 25.9), (40.3, 16.6, 53.5, 17),
                           (40.3, 28, 53.5, 28.4), (44.4, -29.6, 70.4, -29.2), (44.4, -25, 70.4, -24.6)):
        if m.detail:
            block(m, u0, v0, u1, v1, 50.5, 50.95, DARK)
            for k in range(5):
                block(m, u0 + (u1 - u0 - .3) * k / 4, v0, u0 + (u1 - u0 - .3) * k / 4 + .3, v1, DECK, 50.5, DARK, False)
    # Chillers and low condensers.
    for u in (21.5, 28.4, 35):
        block(m, u - 2.1, 13.1, u + 2.1, 18.8, 50.2, 54.3, DARK)
        fans(m, [(u, 14.6), (u, 17.3)], 54.3, 1.2)
    low = [(11.5 + 9.2 * i, 22, 8, 2.9, 52.8, 4) for i in range(3)]
    low += [(-75 + 5 * i, 26.8, 2.3, 4.6, 50.6, 0) for i in range(6)]
    low += [(18 + 3.5 * i, -25, 2.3, 6, 52, 0) for i in range(6)]
    low += [(-50.5, -16.5 - 4 * i, 9.5, 3, 51.1, 5) for i in range(4)]
    low += [(-49, -4.6, 11, 3, 53.4, 5), (-49, -8.6, 11, 3, 53.4, 5)]
    low += [(-24 + 4 * i, -29 + 7 * j, 2.8, 5, 50.6, 0) for i in range(2) for j in range(2)]
    low += [(-4 + 0 * i, -23.6 + 2.6 * i, 6, 1.9, 50.8, 3) for i in range(3)]
    low += [(55.5 + 3.4 * i, 8, 2.2, 5, 50.4, 0) for i in range(4)]
    low += [(57 + 3 * i, 20, 2, 3.6, 50.4, 0) for i in range(4)]
    low += [(-65.5, 11 + 3.2 * i, 3.4, 1.9, 50.4, 2) for i in range(3)]
    low += [(-15 + 2.2 * i, -4 + 3.6 * j, 1.8, 2.8, 27.5, 0) for i in range(5) for j in range(2)]
    low += [(9 + 3 * i, 2.4, 2.2, 3, 27.4, 0) for i in range(5)]
    if not m.detail:
        # Neighboring units read as one low block from afar.
        low = [(11.5, 22, 26.4, 2.9, 52.8, 0), (-75, 26.8, 27.3, 4.6, 50.6, 0), (18, -25, 19.8, 6, 52, 0),
               (-50.5, -28.5, 9.5, 15, 51.1, 0), (-49, -8.6, 11, 7, 53.4, 0), (-24, -29, 6.8, 12, 50.6, 0),
               (-4, -23.6, 6, 7.1, 50.8, 0), (55.5, 8, 12.4, 5, 50.4, 0), (57, 20, 11, 3.6, 50.4, 0),
               (-15, -4, 10.6, 6.4, 27.5, 0), (9, 2.4, 14.2, 3, 27.4, 0)]
    for i, (u, v, a, b, top, n) in enumerate(low):
        block(m, u, v, u + a, v + b, DECK if top > 40 else 25.9, top, PALE, STEEL)
        if m.detail:
            fans(m, [(u + a * (k + .5) / n, v + b / 2) for k in range(n)] if n else
                 [(u + a / 2, v + b * (k + .5) / 2) for k in range(2)], top, .55)
    for v in (-6.9, -1.6):
        block(m, 57, v, 72, v + 3.6, 26.3, 32.6, PALE)
        if m.detail:
            m.column(*P(60, v + 1.8), 32.6, .4, .8, DARK, 8)
    # Large pipes: white mains to the north and the green loop to the south.
    n = 6 if m.detail else 3
    white = "e4e4df"
    m.rail([(*P(u, v), 50.3) for u, v in ((-78, 13), (-78, 21), (-45, 19))], .5, white, n)
    if m.detail:
        m.rail([(*P(u, v), 50.6) for u, v in ((-28, 8.8), (0, 8.8))], .55, PALE, n)
        m.rail([(*P(u, v), 51.6) for u, v in ((15, 12), (19, 12), (19, 20), (40, 20))], .35, white, n)
    m.rail([(*P(u, v), 50.4) for u, v in ((-53, -10), (-42, -10.5), (-36.5, -16.3), (-26.6, -17),
                                           (-26.6, -30.4), (-60, -30.4), (-60, -25))], .4, TEAL, n)
    # Aerials behind the tower.
    for u, v, top in ((-61.6, -.5, 67.4), (-61.7, -6.2, 64.4), (-70.4, 1.7, 64.9), (-61.7, 1.8, 64.3)):
        m.beam((*P(u, v), 61.7), (*P(u, v), top), .09, STEEL, 4 if m.detail else 3)
    if m.detail:
        for u in (-65, -67.5, -73):
            m.column(*P(u, 1.7), 62.6, .3, .45, "e8e8e2", 8)


def build(m):
    shell(m)
    front(m)
    shoulders(m)
    sides(m)
    ramp(m)
    plant(m)
