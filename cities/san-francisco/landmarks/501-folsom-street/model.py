"""501 Folsom Street, a brick loft of 1916 at First and Folsom. See source.json.

Local X runs northeast along Folsom towards First, local Y faces Folsom.
Metres from the survey point, with Y moved so the ground is sampled at the
Folsom sidewalk. First Street climbs about two metres along the east side.
"""
from math import sin, pi
from art import brick, glass, metal, warm, window

DY = 14
WEST, EAST, BACK, FRONT = -12.42, 10.55, -16.43 - DY, 14.24 - DY
BODY = [(WEST, BACK), (EAST, BACK), (EAST, FRONT), (WEST, FRONT)]

PLACE = dict(name='501 Folsom Street', at=[-122.3945689, 37.7870779], angle=44.81,
             group='building', order=140, view=[0, -12, 8, 19.05, 56, 181], detail=52,
             replace=[BODY])

LINTEL, BELT, HEAD = 5.05, 6.3, 16.75
DECK, PARAPET, BACK_TOP, RAISED = 18.25, 19.7, 19.48, 20.17
SILLS = (6.42, 2.75), (10.6, 2.45), (14.4, 2.15)

BRICK = brick('b5755c')
DEEP = brick('a56850')
BAND = '603a33'
STEEL = '2b3438'
PANE = glass('3c4a50')
SHADE = glass('8c9690')
ROOF = 'dcdcd6'
IRON = metal('77675f')
UNIT = metal('b9b4a7')

# Folsom has four single bays between paired end pavilions, First has eight.
FOLSOM = [3.15 - 2.8 * i for i in range(4)]
FIRST = [7.51 - DY - 2.4875 * i for i in range(8)]
SHOPS = [(7.4, 3.3), (1.85, 3.9), (-3.85, 3.9), (-9.35, 3.3)]
SHOPS_FIRST = [(11.5 - DY, 3.2)] + [(6.265 - DY - 4.975 * i, 3.7) for i in range(4)] + [(-13.8 - DY, 3.2)]


def room(seed):
    """A few occupied rooms, the same ones in both models."""
    k = (seed * 29 + seed * seed * 7) % 31
    return (warm('efc07e') if k in (3, 17, 22) else window('d9b688') if k in (8, 12)
            else SHADE if k % 4 == 1 else PANE)


def notched(front, east, deep):
    """The outline with recesses, given as centre and width, in both fronts."""
    ring = [(WEST, BACK), (EAST, BACK)]
    for c, w in sorted(east):
        ring += [(EAST, c - w / 2), (EAST - deep, c - w / 2), (EAST - deep, c + w / 2), (EAST, c + w / 2)]
    ring.append((EAST, FRONT))
    for c, w in sorted(front, reverse=True):
        ring += [(c + w / 2, FRONT), (c + w / 2, FRONT - deep), (c - w / 2, FRONT - deep), (c - w / 2, FRONT)]
    return ring + [(WEST, FRONT)]


def ledges(m, front, east, deep, z, paint, up):
    for c, w in front:
        q = [(c - w / 2, FRONT - deep), (c + w / 2, FRONT - deep), (c + w / 2, FRONT), (c - w / 2, FRONT)]
        m.quad(*[(*p, z) for p in (q if up else q[::-1])], paint)
    for c, w in east:
        q = [(EAST - deep, c - w / 2), (EAST, c - w / 2), (EAST, c + w / 2), (EAST - deep, c + w / 2)]
        m.quad(*[(*p, z) for p in (q if up else q[::-1])], paint)


def facades(m, back=0):
    """Both street walls, with a function from X or Y to the distance along."""
    a = m.wall((EAST, FRONT - back), (WEST, FRONT - back))
    b = m.wall((EAST - back, BACK), (EAST - back, FRONT))
    return (a, lambda u: EAST - u), (b, lambda v: v - BACK)


def slab(m, u0, u1, v0, v1, z, top, paint, cap=None, bottom=False):
    m.box((u0 + u1) / 2, (v0 + v1) / 2, z, u1 - u0, v1 - v0, top - z, paint, top=cap, bottom=bottom)


def body(m):
    shops = notched(SHOPS, SHOPS_FIRST, .35)
    m.sides(shops, -3, shops, LINTEL, BRICK)
    ledges(m, SHOPS, SHOPS_FIRST, .35, LINTEL, DEEP, False)
    m.sides(BODY, LINTEL, BODY, BELT, BRICK)
    bays = [(c, 1.86) for c in FOLSOM], [(c, 1.62) for c in FIRST]
    upper = notched(*bays, .24)
    m.sides(upper, BELT, upper, HEAD, BRICK)
    ledges(m, *bays, .24, BELT, BAND, True)
    ledges(m, *bays, .24, HEAD, DEEP, False)
    # Parapets on three sides are level, the south one is a little lower.
    m.sides(BODY, HEAD, BODY, BACK_TOP, BRICK)
    t = .42
    inner = [(WEST + t, BACK + t), (EAST - t, BACK + t), (EAST - t, FRONT - t), (WEST + t, FRONT - t)]
    m.cap(BODY, BACK_TOP, 'a49c93', [inner])
    m.sides(inner[::-1], DECK, inner[::-1], BACK_TOP, 'b8b0a7')
    m.cap(inner, DECK, ROOF)
    cope = '6b4a42'
    slab(m, WEST, WEST + t, BACK, FRONT, BACK_TOP, PARAPET, BRICK, cope)
    slab(m, EAST - t, EAST, BACK, FRONT, BACK_TOP, PARAPET, BRICK, cope)
    slab(m, WEST + t, EAST - t, FRONT - t, FRONT, BACK_TOP, PARAPET, BRICK, cope)
    slab(m, -7.2, 5.2, FRONT - t, FRONT, PARAPET, RAISED, BRICK, cope)


def courses(m):
    """Corbelled brick courses, returning a little way at the west corner."""
    rows = [(5.3, .16, .07, BAND), (5.62, .16, .11, BAND), (6.2, .14, .1, BAND),
            (17.42, .2, .1, BAND), (18.02, .24, .18, BAND)]
    for z, h, out, paint in rows:
        if m.detail or z > 17 or z == 6.2:
            slab(m, WEST - .02, EAST + out, FRONT - .02, FRONT + out, z, z + h, paint, None, True)
            slab(m, EAST - .02, EAST + out, BACK, FRONT - .02, z, z + h, paint, None, True)
    if not m.detail:
        return
    for (wall, at), centres, half in zip(facades(m), (FOLSOM, FIRST), (1.4, 1.244)):
        # Stepped capitals on every pier between the single bays.
        for i in range(len(centres) + 1):
            c = centres[0] + half - i * half * 2
            w = half * 2 - (1.86 if half == 1.4 else 1.62)
            for k in range(3):
                wall.box(at(c), 16.35 + k * .24, w + .06 + k * .06, .06 + k * .05, .15, DEEP, .03 + k * .025)


def arch(m, wall, s, z, w, h, paint, out):
    """A flat panel with a low segmental head."""
    rise, n = w * .13, 4
    wall.panel(s, z, w, h - rise, paint, out)
    top = [wall.pt(s + w / 2 - w * i / n, z + h - rise + rise * sin(pi * i / n), out) for i in range(n + 1)]
    for i in range(1, n):
        m.tri(top[0], top[i], top[i + 1], paint)


def sash(m, wall, s, z, w, h, seed, cols):
    paint = room(seed)
    if not m.detail:
        wall.panel(s, z, w, h - .06, paint, .04)
        return
    arch(m, wall, s, z - .02, w + .16, h + .1, STEEL, .02)
    arch(m, wall, s, z + .06, w, h - .08, paint, .045)
    for i in range(1, cols):
        wall.panel(s - w / 2 + w * i / cols, z + .06, .045, h - .2, STEEL, .07)
    wall.panel(s, z + h * .5, w, .11, STEEL, .075)
    for k in (.27, .76):
        wall.panel(s, z + h * k, w, .045, STEEL, .07)
    wall.box(s, z - .16, w + .3, .16, .15, BAND, .05)


def windows(m):
    flush, set_back = facades(m), facades(m, .24)
    pairs = [(7.95, -9.75), (11.5 - DY, -13.75 - DY)]
    for side, (centres, ends) in enumerate(zip((FOLSOM, FIRST), pairs)):
        for level, (z, h) in enumerate(SILLS):
            wall, at = set_back[side]
            for i, c in enumerate(centres):
                sash(m, wall, at(c), z, 1.46 if side == 0 else 1.28, h, side * 40 + level * 13 + i * 3 + 2, 4)
                if m.detail and level:
                    # Panels of raised headers under the upper windows.
                    for k in range(5):
                        wall.panel(at(c) + (k - 2) * .27, z - .85, .11, .42, BAND, .03)
            wall, at = flush[side]
            for e, c in enumerate(ends):
                for k in (-1, 1):
                    sash(m, wall, at(c + k * .82), z, 1.0, h, side * 31 + level * 11 + e * 5 + k + 7, 3)


def shopfronts(m):
    (wall, at), (east, on) = facades(m, .35)
    dark = metal(STEEL)
    for i, (c, w) in enumerate(SHOPS):
        s = at(c)
        wall.panel(s, 4.72, w, .33, dark, .06)
        if i == 0:
            # Tall entry light beside a brick infill.
            wall.panel(s + .72, -.5, w - 1.44, 5.25, DEEP, .2)
            s, w = s - w / 2 + .72, 1.44
        wall.panel(s, 0, w, 4.72, dark, .03)
        parts = 1 if i == 0 else 3
        for k in range(parts):
            x = s - w / 2 + w * (k + .5) / parts
            wall.panel(x, 1.35, w / parts - .12, 2.45, warm('d8ab72') if (i, k) in ((0, 0), (2, 1)) else PANE, .06)
            wall.panel(x, 3.92, w / parts - .12, .72, PANE, .06)
            wall.panel(x, .3, w / parts - .12, .85, PANE if i == 0 else metal('3b454a'), .06)
    for i, (c, w) in enumerate(SHOPS_FIRST):
        s = on(c)
        # The sidewalk rises from about 0.2 to 2.1 m along this side.
        grade = .2 + 1.9 * max(0, min(1, (-c) / 29))
        sill = grade + (.1 if i in (0, 5) else 1.0)
        east.panel(s, 4.72, w, .33, dark, .06)
        east.panel(s, -.5, w, sill + .5, BRICK, .12)
        east.panel(s, sill, w, 4.72 - sill, dark, .03)
        for k in range(3):
            x = s - w / 2 + w * (k + .5) / 3
            east.panel(x, sill + .12, w / 3 - .12, 3.75 - sill, warm('d8ab72') if (i, k) in ((0, 1), (3, 2)) else PANE, .06)
            east.panel(x, 3.97, w / 3 - .12, .67, PANE, .06)
    if m.detail:
        # Dark header courses on the street piers and small shaded lamps.
        for (wall, at), marks in zip(facades(m), ((10.0, 5.0, -1.0, -6.7, -11.75), (-.9, -5.0, -10.3, -15.2, -20.2, -25.6))):
            for c in marks:
                for k in range(8):
                    if .6 + k * .52 > .4 + (0 if wall.length < 25 else -c * .07):
                        wall.panel(at(c), .6 + k * .52, .9, .07, BAND, .025)
                wall.box(at(c), 2.75, .2, .2, .32, STEEL, .1)
    m.light(9, FRONT + 1.2, 2.6, 4, 'ffcf98')
    m.light(-3.8, FRONT + 1.2, 2.6, 4, 'ffcf98')


def fire_escape(m, c, ladder):
    """Three balconies over First Street, with stairs between them."""
    lo, hi, depth = c - 1.75, c + 1.75, 1.15
    x = EAST + depth
    levels = (6.2, 10.5, 14.15)
    for z in levels:
        slab(m, EAST, x, lo, hi, z, z + .12, IRON, None, True)
        if m.detail:
            for h in (.5, .95):
                m.rail([(EAST, lo, z + h), (x, lo, z + h), (x, hi, z + h), (EAST, hi, z + h)], .025, IRON, 4)
            for k in range(12):
                m.beam((x, lo + k * 3.5 / 11, z + .1), (x, lo + k * 3.5 / 11, z + .95), .014, IRON, 3)
            for y in (lo + .2, hi - .2):
                m.beam((EAST, y, z - .85), (x - .1, y, z), .03, IRON, 4)
    for a, b in zip(levels, levels[1:]):
        for dx in (.35, .85):
            m.beam((EAST + dx, hi - .5, a + .12), (EAST + dx, lo + .35, b), .045, IRON, 4)
        if m.detail:
            for k in range(1, 13):
                t = k / 13
                m.box(EAST + .6, hi - .5 - t * 2.65, a + .12 + t * (b - a), .5, .2, .03, IRON)
    # Gooseneck ladder over the parapet
    for dy in (-.22, .22):
        y = ladder + dy
        m.rail([(EAST + .28, y, 14.2), (EAST + .28, y, PARAPET + .85), (EAST - .55, y, PARAPET + .85),
                (EAST - .55, y, PARAPET - .1)], .03, IRON, 4)
    if m.detail:
        for k in range(17):
            m.beam((EAST + .28, ladder - .22, 14.5 + k * .33), (EAST + .28, ladder + .22, 14.5 + k * .33), .016, IRON, 3)


def dish(m, x, y, foot, z, r):
    m.beam((x, y, foot), (x, y, z), .06, IRON, 5)
    white = metal('dfe1df')
    a, b = (x - .05, y + .1, z), (x - .18, y + .3, z + .1)
    m.beam(a, b, .1, white, 10, r)
    if m.detail:
        m.beam(b, (x - .45, y + .7, z + .2), .025, IRON, 4)


def roofscape(m):
    # Stair head with its sloping run, both measured.
    slab(m, -12.2, -8.73, 3.4 - DY, 6.92 - DY, DECK, 21.6, 'aaa29a', 'c6c3bc')
    a, b, y0, y1, y2 = -11.45, -8.83, 6.92 - DY, 9.0 - DY, 11.97 - DY
    low, high = 18.85, 20.8
    clad, top = '9fa4a4', 'b4b8b6'
    m.quad((b, y0, DECK), (b, y1, DECK), (b, y1, high), (b, y0, high), clad)
    m.quad((a, y1, DECK), (a, y0, DECK), (a, y0, high), (a, y1, high), clad)
    m.quad((b, y1, DECK), (b, y2, DECK), (b, y2, low), (b, y1, high), clad)
    m.quad((a, y2, DECK), (a, y1, DECK), (a, y1, high), (a, y2, low), clad)
    m.quad((b, y2, DECK), (a, y2, DECK), (a, y2, low), (b, y2, low), clad)
    m.quad((a, y0, high), (b, y0, high), (b, y1, high), (a, y1, high), top)
    m.quad((a, y1, high), (b, y1, high), (b, y2, low), (a, y2, low), top)
    # Four package units
    units = [(-6.65, 5.82, 1.85, 2.5), (-1.2, 4.8, 2.5, 2.5), (-6.85, -5.45, 2.5, 2.4), (-1.3, -6.5, 2.5, 2.6)]
    for x, y, w, d in units:
        y -= DY
        m.box(x, y, DECK + .3, w, d, 1.35, UNIT, top='cfcabd', bottom=False)
        if m.detail:
            m.box(x, y, DECK, w - .3, d - .3, .3, '8d8a83', top=False, bottom=False)
            m.column(x, y - .45, DECK + 1.65, .55, .04, '4c4f50', 14)
            m.box(x, y + d / 2 + .02, DECK + .55, w - .5, .05, .8, metal('8c8b84'))
    m.box(.65, -7.55 - DY, DECK, 1.5, .45, .55, metal('b5b5af'), -.5, bottom=False)
    m.box(-9.1, -6.5 - DY, DECK, 2.1, .6, .7, metal('b5b5af'), .3, bottom=False)
    dish(m, -4.6, 13.2 - DY, DECK, 21.1, .42)
    m.beam((-4.6, 13.2 - DY, 21), (-4.6, 13.2 - DY, 22.2), .04, IRON, 4)
    dish(m, -11.7, 9.6 - DY, DECK, 20.35, .5)
    if m.detail:
        # Seams in the pale membrane and the drain vents.
        for y in (-11.5, -1.6, 9.2):
            slab(m, -8.3 if y > 0 else WEST + .5, EAST - .5, y - DY - .05, y - DY + .05, DECK, DECK + .03, 'c6c6c0')
        for x, y in ((5.4, 8.6), (6.8, -4.2), (3.2, -12.2), (-9.8, -12.8), (3.5, 1.2)):
            m.column(x, y - DY, DECK, .11, .5, metal('9a9c99'), 7)


def build(m):
    body(m)
    courses(m)
    windows(m)
    shopfronts(m)
    fire_escape(m, 11.1 - DY, 12.3 - DY)
    fire_escape(m, -14.4 - DY, -15.4 - DY)
    roofscape(m)
