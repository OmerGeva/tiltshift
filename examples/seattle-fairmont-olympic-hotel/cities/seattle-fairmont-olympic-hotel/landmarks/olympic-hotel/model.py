"""Fairmont Olympic Hotel, 1924 to 1929, with its University Street ballroom.

A U of guest rooms on a two-storey stone base. +Y points to Seneca Street,
+X to 4th Avenue, and the entrance court opens on the negative Y side. Ground
is the court. Extents and roof heights follow the 2021 federal lidar.
"""
from math import cos, pi, sin

from art import ashlar, brass, brick, glass, leaf, metal, pavers, warm

BASE = [(-46.6, -34.3), (-24, -34.3), (-24, -13.5), (-19.7, -13.5), (-19.7, -19.2), (5, -19.2),
        (5, -13.5), (9, -13.5), (9, -34.3), (28.6, -34.3), (28.6, 34.1), (-46.6, 34.1)]

PLACE = dict(
    name="Fairmont Olympic Hotel",
    at=[-122.33405, 47.60805],
    angle=211.8,
    group="attraction",
    view=[-9, 0, 23, 18.3, 60, 118],
    detail=70,
    replace=[BASE],
    lot=dict(ground=[-47.8, -35.4, 29.8, 35.2], surface="plaza"),
)

BRICK = brick("c5b69c")
PANEL = brick("beae92")
STONE = ashlar("ddd5c4")
TRIM = "e3dccd"
SHADE = "aea590"
JOINT = "bcb3a1"
CORNICE = "b9ae99"
ROOF = "9b978d"
PALE = "bdb9ae"
PANE = glass("4f5a5e")
LAMP = warm("5a6264")
REVEAL = "7d6f5b"
IRON = metal("24272a")
FRAME = metal("7c837f")
UNIT = metal("8f928f")
HEDGE = leaf("4d6b38")
BALL = brass("c9a44d")

TOP, CROWN, ROOFTOP = 45.95, 47.5, 46.4     # brick, main cornice, roof deck
LEDGE, TERRACE = 14.72, 15.35               # base cornice and podium roof
FLOOR, SILL = 3.02, 16.3                    # ten floors of guest rooms
BAND = 39.85                                # stringcourse under the top pair
WINGS = ((-46.45, -30.3), (12.3, 28.45))
Y0, Y1 = -34.15, 33.95


def occupied(face, bay, floor):
    """A steady scatter of occupied rooms, the same at both levels."""
    return (face * 7 + bay * 13 + floor * 5 + bay * floor * 3 + face * bay) % 19 < 4


def ledge(w, s, z, wide, depth, h, tint, out=0, top=None):
    """A projecting block. Far away only its front, top and deep ends remain."""
    if w.model.detail:
        w.box(s, z, wide, depth, h, tint, out, top)
        return
    f, a, b = out + depth / 2, s - wide / 2, s + wide / 2
    w.panel(s, z, wide, h, tint, f)
    w.model.quad(w.pt(a, z + h, f), w.pt(b, z + h, f), w.pt(b, z + h, out - depth / 2), w.pt(a, z + h, out - depth / 2), top or tint)
    if depth > 2:
        for e, i, j in ((a, 0, f), (b, f, 0)):
            w.model.quad(w.pt(e, z, i), w.pt(e, z, j), w.pt(e, z + h, j), w.pt(e, z + h, i), tint)


def window(m, w, s, z, wide, high, lit=False, sill=True, out=0):
    if m.detail:
        w.panel(s, z - .05, wide + .24, high + .14, REVEAL, out + .03)
    w.panel(s, z, wide, high, LAMP if lit else PANE, out + .07)
    if m.detail:
        w.panel(s, z + high * .5, wide, .09, TRIM, out + .1)
        if sill:
            w.panel(s, z - .2, wide + .4, .2, TRIM, out + .12)


def surround(m, w, s, z, high, wide=1.35):
    """Stone frame shared by the top pair, or around a first-floor window."""
    w.panel(s, z, wide + .75, high, TRIM, .02)
    if m.detail:
        ledge(w, s, z + high, wide + 1.1, .5, .2, TRIM)


def rooms(m, w, face, bays, ornate=None, start=0, floors=10, wide=1.35):
    """Ten floors of sash windows. The end pavilions carry stone frames."""
    for i, s in enumerate(bays):
        if ornate and i in ornate:
            surround(m, w, s, BAND + .5, 5.3)
            if m.detail and not start:
                surround(m, w, s, SILL - .3, 2.35)
        rows = [(f, occupied(face, i, f)) for f in range(start, floors)]
        if ornate and not m.detail and not rows[-1][1] and not rows[-2][1]:
            # The framed top pair reads as one dark slot from afar.
            w.panel(s, SILL + 8 * FLOOR, wide, 1.78 + FLOOR, PANE, .07)
            rows = rows[:-2]
        for f, lit in rows:
            window(m, w, s, SILL + f * FLOOR, wide, 1.78, lit)


def spaced(length, n, margin):
    return [margin + (length - 2 * margin) * i / (n - 1) for i in range(n)]


def balcony(m, w, s):
    ledge(w, s, BAND - .35, 2.7, 1.1, .3, TRIM, out=.5)
    if m.detail:
        w.panel(s, BAND + .85, 2.6, .09, IRON, 1.0)
        for i in range(9):
            w.panel(s - 1.24 + i * .31, BAND - .05, .08, .9, IRON, 1.0)
        for d in (-.95, .95):
            ledge(w, s + d, BAND - .95, .25, .7, .6, TRIM, out=.35)


def band(m, x0, y0, x1, y1, z, h, out, tint=TRIM, top=None, bottom=False):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z, x1 - x0 + 2 * out, y1 - y0 + 2 * out, h, tint, top=top, bottom=bottom)


def crown(m, a, b, c, d, reach=1.2):
    """Bracketed main cornice drawn as open edges, so the roof deck stays lower."""
    ring = [(a, b), (c, b), (c, d), (a, d)]
    for w in m.walls(ring):
        cap(m, w, 0, w.length, reach)


def cap(m, w, s0, s1, reach=1.2):
    """One run of cornice. The profile leans out and returns to the roof."""
    e = reach if s0 == 0 else 0
    f = reach if s1 == w.length else 0
    p = lambda s, z, out: w.pt(s, z, out)
    steps = [(TOP - .5, .05, 0), (TOP, .3, .25), (TOP + .55, reach - .25, .8), (TOP + .95, reach, 1), (CROWN, reach, 1)]
    for (z, o, k), (zz, oo, kk) in zip(steps, steps[1:]):
        m.quad(p(s0 - o * (e > 0), z, o), p(s1 + o * (f > 0), z, o),
               p(s1 + oo * (f > 0), zz, oo), p(s0 - oo * (e > 0), zz, oo), SHADE if oo < reach else CORNICE)
    m.quad(p(s0 - e, CROWN, reach), p(s1 + f, CROWN, reach), p(s1 - .35 * (f > 0), CROWN, -.35),
           p(s0 + .35 * (e > 0), CROWN, -.35), CORNICE)
    m.quad(p(s1 - .35 * (f > 0), ROOFTOP, -.35), p(s0 + .35 * (e > 0), ROOFTOP, -.35),
           p(s0 + .35 * (e > 0), CROWN, -.35), p(s1 - .35 * (f > 0), CROWN, -.35), SHADE)
    if m.detail and reach > .8:
        n = round((s1 - s0) / .95)
        for i in range(n):
            s = s0 + (i + .5) * (s1 - s0) / n
            m.quad(p(s - .17, TOP + .02, .62), p(s + .17, TOP + .02, .62), p(s + .17, TOP + .6, 1.05),
                   p(s - .17, TOP + .6, 1.05), "d3c9b5")


def balustrade(m, a, b, z, h, gap=4.2):
    """Posts, rail and balusters. The overview keeps a pale band behind the rail."""
    w = m.wall(a, b)
    if not m.detail:
        for u, v in ((a, b), (b, a)):
            m.quad((*u, z), (*v, z), (*v, z + h - .22), (*u, z + h - .22), SHADE)
        m.box(*w.xy(w.length / 2), z + h - .22, w.length + .3, .44, .22, TRIM, w.angle)
        return
    n = max(1, round(w.length / gap))
    ledge(w, w.length / 2, z + h - .2, w.length, .42, .2, TRIM)
    ledge(w, w.length / 2, z, w.length, .4, .18, TRIM)
    for i in range(n + 1):
        s = min(max(.3, w.length * i / n), w.length - .3)
        ledge(w, s, z, .6, .46, h, TRIM)
    k = round(w.length / .62)
    for i in range(k):
        x, y = w.xy((i + .5) * w.length / k)
        m.box(x, y, z + .18, .24, .24, h - .38, TRIM, w.angle, top=False, bottom=False)


def wings(m):
    for k, (a, b) in enumerate(WINGS):
        body = [(a, Y0), (b, Y0), (b, Y1), (a, Y1)]
        m.prism(body, LEDGE, TOP, BRICK, cap=False)
        m.cap(body, ROOFTOP, ROOF)
        walls = m.walls(body)
        crown(m, a, Y0, b, Y1)
        for j, w in enumerate(walls):
            court = j == (1 if k == 0 else 3)
            w.panel(w.length / 2, BAND, w.length + .2, .3, TRIM, .1)
            if m.detail:
                w.panel(w.length / 2, TOP - .85, w.length, .14, TRIM, .06)
                w.panel(w.length / 2, SILL + 2.55, w.length, .12, TRIM, .04)
            if j in (0, 2):
                bays = spaced(w.length, 3, 3.35)
                rooms(m, w, k * 4 + j, bays, (0, 1, 2))
                balcony(m, w, bays[1])
                shield(m, w, bays[1])
            elif not court:
                bays = spaced(w.length, 18, 2.75)
                rooms(m, w, k * 4 + j, bays, range(18))
                for i in (3, 9, 14):
                    balcony(m, w, bays[i])
                    shield(m, w, bays[i])
            else:
                court_side(m, w, k)


def shield(m, w, s):
    """Scrolled stone gable over a first-floor window, without its carving."""
    z = SILL + 1.95
    m.tri(w.pt(s - 1.3, z, .16), w.pt(s + 1.3, z, .16), w.pt(s, z + 1.15, .16), TRIM)


def court_side(m, w, k):
    """The long walls over the court, up to the cross wing and past it."""
    flip = (lambda y: y - Y0) if k == 0 else (lambda y: Y1 - y)
    north = [-31.4 + 2.92 * i for i in range(13)]
    for i, y in enumerate(north):
        if i == 2 and not m.detail:
            w.panel(flip(y), SILL, 1.0, 9 * FLOOR + 1.8, "6f6656", .05)
            continue
        for f in range(10):
            z = SILL + f * FLOOR
            if i == 2:           # stacked balconies in a recess
                w.panel(flip(y), z - .3, 1.3, 2.2, "4b4740", .05)
                if m.detail:
                    w.panel(flip(y), z - .3, 1.4, .95, FRAME, .12)
            else:
                window(m, w, flip(y), z, 1.35, 1.78, occupied(8 + k, i, f))
    for i in (0, 1):
        surround(m, w, flip(north[i]), TOP - .75, .5)
    for i, y in enumerate((26.0, 30.8)):
        for f in range(10):
            window(m, w, flip(y), SILL + f * FLOOR, 1.35, 1.78, occupied(10 + k, i, f))


def cross(m):
    """The Seneca Street range with its stepped penthouses."""
    ring = [(-30.3, 7.2), (-19.8, 7.2), (-19.8, 5), (2.1, 5), (2.1, 7.2), (12.3, 7.2), (12.3, 22.9), (-30.3, 22.9)]
    m.prism(ring, LEDGE, TOP, BRICK, cap=False)
    walls = m.walls(ring)
    for i in (0, 1, 2, 3, 4):
        cap(m, walls[i], 0 if i in (1, 2, 3) else .01, walls[i].length - (.01 if i in (0, 4) else 0), .62)
    cap(m, walls[6], .01, walls[6].length - .01)
    for j, i in ((0, 0), (1, 2), (2, 4)):
        w = walls[i]
        for z, h in ((BAND, .26), (SILL + 2 * FLOOR - .75, .14)):
            w.panel(w.length / 2, z, w.length, h, TRIM, .07)
        if i == 2:
            for b, s in enumerate((3.85, 10.95, 18.05)):
                for f in range(1, 10):
                    window(m, w, s, SILL + f * FLOOR, 1.4, 1.78, occupied(12, b, f))
        else:
            pairs = enumerate((2.25, 4.05, 7.3, 9.1) if m.detail else (3.15, 8.2))
            for b, s in pairs:
                for f in range(10):
                    window(m, w, s if i == 0 else w.length - s, SILL + f * FLOOR, 1.3 if m.detail else 2.7, 1.78,
                           occupied(13 + j, b // 2 if m.detail else b, f))
    w = walls[6]
    w.panel(w.length / 2, BAND, w.length, .3, TRIM, .1)
    rooms(m, w, 16, spaced(w.length, 11, 2.2), range(11), start=1)
    balcony(m, w, spaced(w.length, 11, 2.2)[1])
    balcony(m, w, spaced(w.length, 11, 2.2)[9])

    # Attic behind the cornice, then side penthouses and the taller center.
    band(m, -30.2, 7.4, 12.2, 22.5, ROOFTOP, 3.0, 0, BRICK, ROOF)
    for w in (m.wall((12.2, 22.5), (-30.2, 22.5)),):
        for i, s in enumerate(spaced(w.length, 11, 2.2)):
            window(m, w, s, 47.75, 1.2, 1.25, occupied(17, i, 1), False)
    balustrade(m, (12.2, 22.45), (-30.2, 22.45), 49.4, 1.75)
    for a, b in ((-31.1, -19.7), (2.0, 13.0)):
        ring = [(a, 7.25), (b, 7.25), (b, 18.45), (a, 18.45)]
        m.prism(ring, ROOFTOP, 54.95, BRICK, cap=False)
        m.cap(ring, 54.0, ROOF)
        for w in m.walls(ring):
            ledge(w, w.length / 2, 54.4, w.length + .3, .7, .55, TRIM)
            w.panel(w.length / 2, 49.5, w.length, .24, TRIM, .06)
        for w in (m.walls(ring)[0], m.walls(ring)[2]):
            for s in (3.1, w.length - 2.7):
                w.panel(s, 50.75, 1.9, 2.55, TRIM, .05)
                window(m, w, s, 51.0, 1.25, 1.95, False, False)
                for d in (-.75, .75) if m.detail else ():
                    window(m, w, s + d, 48.05, 1.05, .85, False, False)
    core = [(-19.7, 5.15), (2.0, 5.15), (2.0, 18.5), (-19.7, 18.5)]
    m.prism(core, ROOFTOP, 57.3, BRICK, cap=ROOF)
    band(m, -19.7, 5.15, 2.0, 18.5, 56.2, .25, .12, TRIM, False)
    band(m, -19.7, 5.15, 2.0, 18.5, 56.95, .4, .5, TRIM, ROOF, True)
    band(m, -19.7, 5.15, 2.0, 18.5, 49.5, .3, .15, TRIM, False)
    for i, w in enumerate(m.walls(core)):
        balustrade(m, w.a, w.b, 57.35, 1.05)
        if i in (0, 2):
            for b, s in enumerate((3.85, 10.85, 17.85)):
                w.arch(s, 50.0, 2.25, 4.3, TRIM, .06, 8 if m.detail else 4)
                w.arch(s, 50.3, 1.5, 3.55, LAMP if b == 1 else PANE, .11, 8 if m.detail else 4)
                if m.detail:
                    window(m, w, s, 48.05, 1.2, .85, False, False)
                    w.panel(s, 52.4, 1.5, .1, TRIM, .14)
                    w.panel(s, 50.3, .09, 3.4, TRIM, .14)
                    for d in (-3.5, 3.5):
                        w.panel(s + d, 49.8, .5, 6.4, TRIM, .05) if 0 < s + d < w.length else None


def penthouse(m):
    """Roof storey along 4th Avenue, with its shallow bay."""
    ring = [(12.5, -23.1), (26.4, -23.1), (26.4, -15.6), (27.4, -15.0), (27.4, -9.2), (26.4, -8.6),
            (26.4, 28.9), (15, 28.9), (15, 20.5), (12.5, 20.5)]
    m.prism(ring, ROOFTOP, 52.15, PANEL, cap=False)
    m.cap(ring, 51.7, ROOF)
    for i, w in enumerate(m.walls(ring)):
        ledge(w, w.length / 2, 51.8, w.length + .2, .4, .4, TRIM)
        if i == 5:
            for j, s in enumerate(spaced(w.length, 11, 2.2)):
                window(m, w, s, 48.0, 1.9, 2.1, occupied(5, j, 1), False)


def equipment(m):
    m.box(-33.65, -23.2, ROOFTOP, 3.3, 8.5, 2.9, PANEL, top=PALE, bottom=False)         # elevator house, 5th Avenue
    m.box(-33.1, 16.8, ROOFTOP, 4.0, 12, 3.5, PANEL, top=PALE, bottom=False)
    m.box(-37.2, -16.5, ROOFTOP, 1.6, 3.4, 1.7, UNIT, bottom=False)
    m.box(-34.6, 6.0, ROOFTOP, 1.9, 2.0, 2.1, UNIT, bottom=False)
    m.box(15.3, 12, 51.7, 3.2, 3, 1.0, UNIT, bottom=False)
    m.box(14.6, 5.4, 51.7, 2.6, 4.6, 1.8, UNIT, bottom=False)
    for x in (4.6, 9.7):                                                   # cooling towers over Seneca
        m.box(x, 20.45, 49.4, 4.1, 3.0, 4.15, UNIT, bottom=False)
        m.column(x, 20.45, 53.55, 1.3, .12, IRON, 14 if m.detail else 4)
    # Slatted screen beside the 5th Avenue parapet.
    m.box(-45.05, 17, 48.2, 1.7, 23, .28, SHADE)
    for y in (6, 13, 21, 28) if m.detail else (6, 28):
        m.box(-45.05, y, ROOFTOP, 1.5, .25, 1.8, SHADE, bottom=False)
    if m.detail:
        for i in range(26):
            m.box(-45.05, 5.9 + i * .89, 48.48, 1.9, .14, .16, TRIM, bottom=False)
        for x, y, z, s, h in ((-42, -20, ROOFTOP, .9, .7), (-40, -9, ROOFTOP, .7, .9), (-36, -4, ROOFTOP, 1.4, .9),
                              (-41, 2, ROOFTOP, .8, .6), (-38, 24, ROOFTOP, 2.2, 1.0), (-40, 28, ROOFTOP, 1.2, .8),
                              (-15.6, 13, 57.3, 1.7, 1.9), (-11.4, 13.5, 57.3, 1.3, 1.7), (.1, 9.4, 57.3, 1.4, 1.6),
                              (-6, 9, 57.3, .8, .7), (-25, 13, 54, 2.2, 1.0), (7, 12, 54, 2.4, .9), (-27.5, 10, 54, 1, .8),
                              (20, -5, 51.7, .8, .6), (22, 8, 51.7, .8, .6), (18, 22, 51.7, .9, .6), (21, -17, 51.7, .7, .5)):
            m.box(x, y, z, s, s * 1.3, h, UNIT)
        m.column(20.6, 15.5, 51.7, 2.6, .05, PALE, 20)
        for x, y in ((-3.6, 15.5), (-16.8, 15.6)):
            m.box(x, y, 57.35, 1.1, 1.5, .1, IRON)


def arched(m, w, s, z, wide, high, lit=False, frame=.35):
    """Tall round-headed window with the nested fanlight used all round the base."""
    n = 10 if m.detail else 3
    w.arch(s, z - .25, wide + 2 * frame, high + frame + .25, TRIM, .1, n)
    w.arch(s, z, wide, high, LAMP if lit else PANE, .16, n)
    if m.detail:
        spring = z + high - wide / 2
        w.panel(s, spring - .1, wide, .16, FRAME, .2)
        w.panel(s, z + (spring - z) * .48, wide, .09, FRAME, .2)
        for d in (-.24, .24):
            w.panel(s + d * wide, z, .1, spring - z, FRAME, .2)
        ledge(w, s, z + high + .05, .42, .5, .75, TRIM)


def joints(m, w, s0, s1, z0, z1, step=.78):
    if m.detail:
        n = int((z1 - z0) / step)
        for i in range(1, n + 1):
            w.panel((s0 + s1) / 2, z0 + i * step, s1 - s0, .07, JOINT, .035)


def plinth(m, w, spans, shops=()):
    """Stone street storey, brick panels between piers, and the base cornice."""
    w.panel(w.length / 2, 6.85, w.length, .5, TRIM, .16)
    joints(m, w, 0, w.length, .9, 6.6, .95)
    for a, b in spans:
        w.panel((a + b) / 2, 7.9, b - a, 5.6, PANEL, .05)
    for s, wide, lit in shops:
        if m.detail:
            w.panel(s, .35, wide + .5, 4.1, IRON, .06)
        w.panel(s, .5, wide, 3.7, LAMP if lit else PANE, .1)
        if m.detail:
            for d in (-.17, .17):
                w.panel(s + d * wide, .5, .1, 3.7, IRON, .13)


def base(m):
    front = 4                        # edge under the ballroom loggia
    walls = m.walls(BASE)
    for i, w in enumerate(walls):
        if i != front:
            m.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, LEDGE), w.pt(0, LEDGE), STONE)
    out = [(-47.05, -34.75), (-23.55, -34.75), (-23.55, -13.95), (-20.15, -13.95), (-20.15, -19.65), (5.45, -19.65),
           (5.45, -13.95), (8.55, -13.95), (8.55, -34.75), (29.05, -34.75), (29.05, 34.55), (-47.05, 34.55)]
    m.sides(BASE, 13.7, out, 14.3, SHADE)
    m.sides(out, 14.3, out, LEDGE, TRIM)
    m.cap(out, LEDGE, ROOF)

    # Avenue fronts: nine arched bays each.
    for k, i in ((0, 9), (1, 11)):
        w = walls[i]
        mids = spaced(w.length, 9, 4.0)
        spans = [(s + 1.9, t - 1.9) for s, t in zip(mids, mids[1:])]
        shops = [(s, 4.9, j % 4 == 1) for j, s in enumerate(mids) if k or j != 6]
        plinth(m, w, spans, shops)
        for j, s in enumerate(mids):
            arched(m, w, s, 7.75, 2.3, 4.9, (j * 5 + k * 3) % 7 < 2)
    # Three-bay ends on University and Seneca Streets.
    for k, (i, a, b) in enumerate(((0, .15, 16.3), (8, 3.45, 19.45), (10, .15, 16.3), (10, 58.9, 75.05))):
        w = walls[i]
        c = (a + b) / 2
        w.panel(c, 6.85, b - a, .5, TRIM, .16)
        for s in (c - 4.6, c + 4.6):
            w.panel(s, 7.9, 3.9, 5.6, PANEL, .05)
            w.panel(s, 7.75, 2.1, 3.0, TRIM, .09)
            window(m, w, s, 8.0, 1.35, 2.3, (k + int(s)) % 4 == 0, out=.09)
            ledge(w, s, 10.7, 2.4, .6, .25, TRIM)
        arched(m, w, c, 7.75, 2.4, 4.9, k in (1, 2))
        joints(m, w, a, b, .9, 6.6, .95)
        for s in (c - 5.2, c, c + 5.2):
            if m.detail:
                w.panel(s, .35, 4.4, 4.1, IRON, .06)
            w.panel(s, .5, 3.9, 3.7, LAMP if (k + int(s)) % 5 == 1 else PANE, .1)
    # Plain ends and long court walls of the podium: brick panels between quoins.
    for i in (1, 7):
        w = walls[i]
        n = 3
        for j in range(n):
            s = 1.3 + (w.length - 1.2) / n * (j + .5) - .1
            w.panel(s, 7.5, w.length / n - 2.0, 5.7, PANEL, .05)
        w.panel(w.length / 2, 6.2, w.length, .35, TRIM, .12)
        joints(m, w, 0, w.length, .9, 5.9, .95)
    seneca(m, walls[10])

    # Low parapets of the terraces over the court.
    for a, b in (((-24.1, -34.2), (-24.1, -13.6)), ((9.1, -13.6), (9.1, -34.2))):
        w = m.wall(a, b)
        ledge(w, w.length / 2, LEDGE, w.length, .4, 1.08, PANEL, top=TRIM)
    for a, b in (((-30.3, -34.05), (-24, -34.05)), ((9, -34.05), (12.3, -34.05))):
        w = m.wall(a, b)
        ledge(w, w.length / 2, LEDGE, w.length, .4, 1.08, PANEL, top=TRIM)


def seneca(m, w):
    """Eleven arches: five on each side of the blank name panel and marquee."""
    at = lambda x: 28.6 - x
    mid = at(-9)
    for side in (-1, 1):
        for i in range(5):
            s = mid + side * (5.0 + 3.45 * i)
            arched(m, w, s, 8.2, 2.3, 4.35, i in ((1, 2) if side < 0 else (0, 4)))
            if m.detail:
                w.panel(s, 4.4, 1.3, 1.5, TRIM, .06)
            w.panel(s, 4.6, .9, 1.1, IRON, .1)
            if m.detail:
                for d in (-1.72, 1.72):
                    ledge(w, s + d, 7.35, .34, .5, 4.4, TRIM, out=.05)
        ledge(w, mid + side * 2.45, 7.35, .95, .5, 7.35, TRIM, out=.05)
    w.panel(mid, 6.85, 42.4, .5, TRIM, .16)
    joints(m, w, at(12.2), at(-30.2), .9, 6.6, .95)
    arched(m, w, mid, 8.0, 2.5, 4.6, True)
    w.panel(mid, 0, 5.4, 6.1, IRON, .08)
    w.panel(mid, .1, 4.7, 5.6, LAMP, .12)
    if m.detail:
        for d in (-1.2, 0, 1.2):
            w.panel(mid + d, .1, .14, 5.6, IRON, .16)
    ledge(w, mid, 6.85, 7.4, 2.9, .35, IRON, out=1.45)
    m.light(*w.xy(mid, 1.3), 5.2, 6.5, "ffc987")
    for s in (mid - 2.45, mid + 2.45):
        if m.detail:
            m.beam(w.pt(s, 8.4, .4), w.pt(s, 14.6, 3.1), .08, IRON, 5)
            m.dome(*w.pt(s, 14.6, 3.1), .16, .2, BALL, 6, 2)
        x, y = w.xy(s, -.1)                                # stone urns
        m.lathe(x, y, [(.3, 16.7), (.2, 17.0), (.5, 17.45), (.45, 17.75), (0, 18.05)] if m.detail else [(.25, 16.7), (.5, 17.45), (0, 18.05)], TRIM, 8 if m.detail else 4)
    ledge(w, mid, LEDGE, 5.9, .8, 2.0, TRIM, out=-.15)
    if m.detail:
        w.panel(mid, 15.15, 3.6, 1.1, SHADE, .28)          # name panel, left blank
        w.panel(mid, 15.25, 3.35, .9, STONE, .3)
    for a, b in ((at(12.1), mid - 2.95), (mid + 2.95, at(-30.1))):
        balustrade(m, w.xy(a, -.2), w.xy(b, -.2), LEDGE, 1.3, gap=3.45)
    # Garden room behind the balustrade: glazed eaves and a hipped skylight.
    x0, x1, y0, y1 = -22.5, 4.2, 22.9, 32.9
    m.quad((x1, y0, LEDGE), (x1, y1, LEDGE), (x1, y1 - 1.1, 18.5), (x1, y0, 18.5), glass("6f8585"))
    m.quad((x0, y1, LEDGE), (x0, y0, LEDGE), (x0, y0, 18.5), (x0, y1 - 1.1, 18.5), glass("6f8585"))
    m.quad((x1, y1, LEDGE), (x0, y1, LEDGE), (x0, y1, 17.4), (x1, y1, 17.4), glass("7e9896"))
    m.quad((x1, y1, 17.4), (x0, y1, 17.4), (x0, y1 - 1.1, 18.5), (x1, y1 - 1.1, 18.5), glass("93aaa7"))
    m.quad((x0, y0, 18.5), (x1, y0, 18.5), (x1, y1 - 1.1, 18.5), (x0, y1 - 1.1, 18.5), PALE)
    for i in range(16 if m.detail else 0):
        x = x0 + (x1 - x0) * i / 15
        m.box(x, y1 + .03, LEDGE, .1, .1, 2.7, "dfe3df", bottom=False)
    skylight(m, -13.9, 26.4, -3.9, 31.0, 18.5, 20.0, 3.0)
    for x in (-27.4, 9.2):                                 # planted ends of the terrace
        m.box(x, 32.2, LEDGE, 4.2, 1.1, .95, HEDGE, bottom=False)


def skylight(m, x0, y0, x1, y1, z, top, inset):
    tint = glass("8fa7a6")
    y = (y0 + y1) / 2
    ring = [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]
    p, q = (x0 + inset, y, top), (x1 - inset, y, top)
    if q[0] - p[0] > .1:
        m.quad(ring[0], ring[1], q, p, tint)
        m.quad(ring[2], ring[3], p, q, tint)
    else:
        m.tri(ring[0], ring[1], q, tint)
        m.tri(ring[2], ring[3], p, tint)
    m.tri(ring[1], ring[2], q, tint)
    m.tri(ring[3], ring[0], p, tint)
    if m.detail:
        for a, b in ((ring[0], p), (ring[1], q), (ring[2], q), (ring[3], p)):
            m.beam(a, b, .08, "dfe3df", 4)
        for i in range(1, 6):
            x = x0 + (x1 - x0) * i / 6
            t = min(1, min(x - x0, x1 - x) / inset)
            for e in (y0, y1):
                m.beam((x, e, z), (x, e + (y - e) * t, z + (top - z) * t), .05, "dfe3df", 4)


def loggia(m):
    """The raised ballroom front over the drive-in entrance."""
    a, b, y, back = -19.7, 5.0, -19.2, -17.5
    c = (a + b) / 2
    # Drive-in entrance beneath.
    deep = -8.5
    m.quad((a, y, 4.3), (a, deep, 4.3), (b, deep, 4.3), (b, y, 4.3), "cdbd9d")
    m.quad((a, deep, 0), (b, deep, 0), (b, deep, 4.3), (a, deep, 4.3), "7d5f43")
    m.quad((a, y, 0), (a, deep, 0), (a, deep, 4.3), (a, y, 4.3), "8d7354")
    m.quad((b, deep, 0), (b, y, 0), (b, y, 4.3), (b, deep, 4.3), "8d7354")
    m.quad((a, y, .05), (b, y, .05), (b, deep, .05), (a, deep, .05), pavers("74564a"))
    w = m.wall((a, deep), (b, deep))
    for s, wide in ((4.2, 2.6), (12.35, 5.2), (20.5, 2.6)):
        w.panel(s, .1, wide, 3.1, LAMP, .06)
        if m.detail:
            for i in range(4):
                w.panel(s - wide / 2 + wide * i / 3, .1, .12, 3.1, BALL, .1)
    for x in (-10.2, -4.5):
        m.column(x, y + .8, 0, .62, 4.3, TRIM, 12 if m.detail else 6, cap=False)
    for x in (-15, -7.35, .3):
        m.light(x, -14.5, 3.6, 6.5, "ffc27a")
    # Beam, ledge, glass and columns.
    m.quad((a, y, 4.3), (b, y, 4.3), (b, y, 6), (a, y, 6), STONE)
    m.quad((a, y, 6), (b, y, 6), (b, back, 6), (a, back, 6), TRIM)
    for x, s in ((a, 1), (b, -1)):
        p = [(x, y, 6), (x, back, 6), (x, back, 13), (x, y, 13)]
        m.quad(*(p if s > 0 else p[::-1]), STONE)
    m.quad((a, back, 6), (b, back, 6), (b, back, 13.1), (a, back, 13.1), glass("3f4c50"))
    m.quad((a, y, 13), (a, back, 13), (b, back, 13), (b, y, 13), SHADE)
    m.quad((a, y, 13), (b, y, 13), (b, y, 13.75), (a, y, 13.75), STONE)
    w = m.wall((a, back), (b, back))
    step = (b - a - 1.5) / 5
    for i in range(6):
        x = a + .75 + step * i
        m.column(x, y + .55, 6, .6, 7, TRIM, 12 if m.detail else 5, .5, cap=False)
        if m.detail:
            m.box(x, y + .55, 6, 1.4, 1.4, .5, TRIM)
            m.box(x, y + .55, 12.5, 1.25, 1.25, .5, TRIM)
            m.box(x, y - .3, 4.7, .95, .7, 1.1, TRIM)
    for i in range(5):
        s = .75 + step * (i + .5)
        n = 12 if m.detail else 5
        w.arch(s, 6.3, 2.0, 5.9, warm("4b585b") if i in (0, 1, 3) else glass("55656a"), .05, n)
        if m.detail:
            for d in (-1.75, -1.0, 1.0, 1.75):
                w.panel(s + d, 6.1, .11, 5.2 if abs(d) < 1.5 else 6.9, FRAME, .1)
            for z in (7.7, 9.5, 11.2):
                w.panel(s, z, step - .9, .1, FRAME, .1)
            for r in (1.0, 1.75):
                for j in range(8):
                    u, v = pi * j / 8, pi * (j + 1) / 8
                    m.wire(w.pt(s + r * cos(u), 11.2 + r * sin(u), .12), w.pt(s + r * cos(v), 11.2 + r * sin(v), .12), .055, FRAME)
        m.box(a + s, y + .45, 6, step - 1.7, .7, .75, HEDGE, bottom=False)
    # Podium roof, balustrade and blank name panel.
    band(m, -24, -12.5, 9, 7.2, LEDGE, TERRACE - LEDGE, 0, ROOF)
    m.box(c, -15.7, LEDGE, b - a - .6, 6.4, TERRACE - LEDGE, ROOF)
    for u, v in ((a, c - 2.9), (c + 2.9, b)):
        balustrade(m, (u, y + .2), (v, y + .2), LEDGE, 1.35)
    m.box(c, y + .2, LEDGE, 5.8, .75, 2.02, TRIM)
    if m.detail:
        w = m.wall((c - 2.9, y - .175), (c + 2.9, y - .175))
        w.panel(2.9, 15.1, 3.9, 1.15, SHADE, .02)
        w.panel(2.9, 15.2, 3.65, .95, STONE, .04)
    # Raised ceiling of the inner ballroom, then the pyramid skylight.
    band(m, -22.4, -1.1, 4.6, 5.0, TERRACE, 3.1, 0, SHADE, ROOF)
    for w in m.walls([(-22.4, -1.1), (4.6, -1.1), (4.6, 5), (-22.4, 5)]):
        ledge(w, w.length / 2, 18.45, w.length, .4, .55, TRIM, out=-.2)
    skylight(m, -11.2, -7.4, -3.7, -1.5, TERRACE, 17.45, 3.74)


def court(m):
    """Paved drive, clipped planting, three flagpoles and small maples."""
    m.box(-7.5, -26.7, 0, 33, 14.9, .05, pavers("74564a"), bottom=False)
    m.box(-7.3, -27.3, .05, 11.5, 7.6, .08, leaf("5f7d43"), bottom=False)
    for x, y, a, b, h in ((-12.6, -31.5, 4.4, 1.7, 1.0), (-2.0, -31.5, 4.4, 1.7, 1.0), (-7.3, -24, 8, 1.4, 1.1)):
        m.box(x, y, .05, a, b, h, HEDGE, bottom=False)
    # Planted ledges at the foot of both wings.
    for x, wide, top in ((-22.7, 2.6, 6.1), (7.6, 2.8, 6.9)):
        m.box(x, -26.6, 0, wide, 14.6, 4.3, STONE, bottom=False)
        m.box(x, -26.6, 4.3, wide - .5, 14.2, top - 4.3, HEDGE, bottom=False)
    for x0, x1 in ((-24, -19.7), (5, 9)):
        m.box((x0 + x1) / 2, -16.4, 0, x1 - x0, 5.7, 6, STONE, bottom=False)
        m.box((x0 + x1) / 2, -16.1, 6, x1 - x0 - .8, 4.6, 1.5, HEDGE, bottom=False)
    for x, y, h in ((-18, -29.8, 4.7), (-17.4, -24.2, 4.6), (-12.3, -28.2, 5.2), (-9.2, -25.8, 5.0),
                    (-4.6, -28.6, 5.3), (3.6, -28.4, 4.2), (4.2, -23.6, 3.9)):
        m.tree(x, y, .05, h, "maple")
    for x, tint in ((-11.4, "f1eee6"), (-7.4, "f1eee6"), (-3.4, "2f7d57")):
        m.column(x, -32.2, .05, .11, 11.6, IRON, 6 if m.detail else 3, .07, cap=False)
        if m.detail:
            m.dome(x, -32.2, 11.6, .17, .3, BALL, 6, 2)
        flag(m, x, -32.2, tint, x < -11)
        m.light(x, -32.2, 1.2, 2.5, "ffd9a0")


def flag(m, x, y, tint, stripes):
    """Cloth hung to one side. Seals and stars are left out."""
    def cloth(z, h, t, u=0, v=1.9):
        m.quad((x + u, y - .02, z), (x + v, y - .02, z - .15), (x + v, y - .02, z - .15 + h), (x + u, y - .02, z + h), t)
        m.quad((x + v, y + .02, z - .15), (x + u, y + .02, z), (x + u, y + .02, z + h), (x + v, y + .02, z - .15 + h), t)
    cloth(10.2, 1.15, tint)
    if stripes and m.detail:
        for i in range(4):
            m.quad((x, y - .05, 10.2 + i * .33), (x + 1.9, y - .05, 10.05 + i * .33),
                   (x + 1.9, y - .05, 10.21 + i * .33), (x, y - .05, 10.36 + i * .33), "a8323a")
        m.quad((x, y - .08, 10.8), (x + .8, y - .08, 10.74), (x + .8, y - .08, 11.29), (x, y - .08, 11.35), "2c3d66")


def marquee(m):
    """Metal canopy at the 4th Avenue door."""
    w = m.wall((28.6, Y0), (28.6, Y1))
    s = 19.5 - Y0
    w.panel(s, .1, 5.0, 3.5, IRON, .08)
    w.panel(s, .1, 4.4, 3.3, LAMP, .12)
    ledge(w, s, 3.75, 8, 2.6, .4, IRON, out=1.3)
    m.light(*w.xy(s, 1.1), 3.2, 5, "ffc987")


def build(m):
    base(m)
    wings(m)
    cross(m)
    penthouse(m)
    equipment(m)
    loggia(m)
    court(m)
    marquee(m)
