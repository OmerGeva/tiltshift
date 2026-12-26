"""The 5th Avenue Theatre and the Skinner Building around it, Seattle, 1926.

The origin is the middle of the block-long building. 5th Avenue is on the
negative Y side, University Street at +X and Union Street at -X. Heights are
above the sidewalk at the theatre doors. Envelope and roofs follow federal
lidar. The facade detail is drawn by eye.
"""
from math import hypot

from art import ashlar, brass, clay, glass, lit, metal, warm, washed

PLACE = dict(
    name="5th Avenue Theatre",
    at=[-122.33388148, 47.60931758],
    angle=-58.4,
    group="attraction",
    view=[3, -6, 12, 18.35, 62, 30],
    detail=90,
    replace=[[-54.1, -18.4, 54.1, 18.4]],
    lot=dict(ground=[-55.1, -19.4, 55.1, 18.7], surface="plaza"),
)

STONE = ashlar("cbbda6")
PALE = "d8cbb5"                   # smooth dressed courses
SHADE = "a99c88"
SPANDREL = "c9a892"
REVEAL = "9d917f"
CONCRETE = "aaa59b"
TILE = clay("a65a45")
RIDGE = "94452f"
ROOF = "b9b7b0"
DECK = "918f8a"
GEAR = metal("a9adb0")
DARK = metal("2e2f30")
BRONZE = metal("5b4a38")
PANE = glass("3d4950")
ROOM = warm("4b5254")             # the same glass by day, occupied at night
SHOP = glass("394249")
DISPLAY = warm("6b6152")
BLIND = "c4bca9"
LACQUER = "a03a2e"
JADE = "4f7461"
GILT = brass("d3a548")
RED = washed("b9322a")
BLANK = washed("d9c39a")
BULB = lit("ffc46f")

WING, FRONT, BACK = 54.1, -18.05, 18.4
PAV0, PAV1, PAVY, PAVB = 17.3, 33.95, -18.5, -1.9
UPPER = -13.6                     # recessed top storeys between the pavilions
EAST0, EAST1 = -17.0, 29.7        # high block over the auditorium
WELL0, WELL1 = -39.2, -28.2
BELT, EAVE, HIGH = 6.7, 21.2, 29.05
WFLAT, CFLAT, HFLAT, MID, WELL = 21.15, 20.45, 28.5, 24.55, 10.0
ROWS = [(7.6 + 3.55 * i, 2.05) for i in range(4)]
TOPS = [(22.05, 2.2), (25.4, 2.0)]

WINGBAYS = [35.8 + 3.04 * i for i in range(6)]
PAVBAYS = [25.625 + 2.53 * (i - 2.5) for i in range(6)]
MIDBAYS = [2.47 * (i - 6.5) for i in range(14)]
SIDEBAYS = [2.7] + [6.05 + 2.8 * i for i in range(10)] + [34.1]


def occupied(face, floor, bay):
    return (face * 37 + floor * 23 + bay * 11 + floor * bay * 5) % 19 < 4


def facade(m, a, b, z0, z1, rows, face, tint=STONE, shop=False):
    """A wall with real window recesses up close and flat panes far away.

    Each row is (sill, height, width, [centres along the wall]).
    """
    w = m.wall(a, b)
    size = w.length
    rows = sorted(rows)
    if not m.detail:
        w.panel(size / 2, z0, size, z1 - z0, tint, 0)
        for f, (z, h, width, bays) in enumerate(rows):
            for i, s in enumerate(bays):
                on = occupied(face, f, i) or (shop and i % 3 != 1)
                w.panel(s, z, width, h, (DISPLAY if on else SHOP) if shop
                        else (ROOM if on else PANE), .05)
        return w
    # A backing sheet keeps hairline joints closed.
    w.panel(size / 2, z0, size, z1 - z0, REVEAL, -.34)
    at = z0
    for f, (z, h, width, bays) in enumerate(rows):
        w.panel(size / 2, at, size, z - at, tint, 0)
        at, left = z + h, 0
        for i, s in enumerate(bays):
            l, r = s - width / 2, s + width / 2
            w.panel((left + l) / 2, z, l - left, h, tint, 0)
            left = r
            d = -.27
            m.quad(w.pt(l, z, 0), w.pt(l, z, d), w.pt(l, z + h, d), w.pt(l, z + h, 0), REVEAL)
            m.quad(w.pt(r, z, d), w.pt(r, z, 0), w.pt(r, z + h, 0), w.pt(r, z + h, d), REVEAL)
            m.quad(w.pt(l, z + h, d), w.pt(r, z + h, d), w.pt(r, z + h, 0), w.pt(l, z + h, 0), SHADE)
            m.quad(w.pt(l, z, 0), w.pt(r, z, 0), w.pt(r, z, d), w.pt(l, z, d), PALE)
            on = occupied(face, f, i)
            if shop:
                w.panel(s, z, width, h, BRONZE, d)
                lights = 3 if width > 4 else 2
                for k in range(lights):
                    pw = (width - .2) / lights
                    w.panel(l + .1 + pw * (k + .5), z + .3, pw - .1, h - 1.25,
                            DISPLAY if on or i % 3 != 1 else SHOP, d + .04)
                w.panel(s, z + h - .82, width - .2, .68, SHOP, d + .04)
                continue
            w.panel(s, z, width, h, DARK, d)
            pane = ROOM if on else PANE
            w.panel(s, z + .07, width - .16, h / 2 - .11, pane, d + .03)
            drawn = (face * 5 + f * 7 + i * 13) % 11 < 4 and not on
            w.panel(s, z + h / 2 + .04, width - .16, h / 2 - .11, BLIND if drawn else pane, d + .03)
            w.panel(s, z - .13, width + .24, .13, PALE, .05)
        w.panel((left + size) / 2, z, size - left, h, tint, 0)
    w.panel(size / 2, at, size, z1 - at, tint, 0)
    return w


def inset(path, d):
    """Offset an open path to its left with mitred corners."""
    out = []
    for i, p in enumerate(path):
        near = []
        for a, b in ((path[i - 1], p) if i else None, (p, path[i + 1]) if i + 1 < len(path) else None) \
                if 0 < i < len(path) - 1 else ([(path[0], path[1])] if not i else [(path[-2], path[-1])]):
            n = hypot(b[0] - a[0], b[1] - a[1])
            near.append((-(b[1] - a[1]) / n, (b[0] - a[0]) / n))
        if len(near) == 1:
            nx, ny = near[0]
        else:
            nx, ny = near[0][0] + near[1][0], near[0][1] + near[1][1]     # square corners
        out.append((p[0] + nx * d, p[1] + ny * d))
    return out


def tiles(m, path, eave, rise, run, flat, deep, brackets=False):
    """The red tile skirt that hides the flat roof, with its stone cornice."""
    top = inset(path, run)
    wall = inset(path, deep)
    low = eave - (1.05 if brackets else .62)
    for (a, b), (c, d), (e, f) in zip(zip(path, path[1:]), zip(top, top[1:]), zip(wall, wall[1:])):
        m.quad((*a, eave), (*b, eave), (*d, eave + rise), (*c, eave + rise), TILE)
        m.quad((*d, flat), (*c, flat), (*c, eave + rise), (*d, eave + rise), CONCRETE)
        m.quad((*a, eave - .2), (*b, eave - .2), (*b, eave), (*a, eave), RIDGE)
        if brackets:                    # flat soffit carried on consoles
            m.quad((*e, eave - .2), (*f, eave - .2), (*b, eave - .2), (*a, eave - .2), SHADE)
        else:
            m.quad((*e, low), (*f, low), (*b, eave - .2), (*a, eave - .2), PALE)
        if m.detail:
            w = m.wall(a, b)
            n = max(1, int(w.length / .62))
            for i in range(n):          # round tile ends along the gutter
                s = w.length * (i + .5) / n
                w.panel(s, eave - .1, .3, .2, "7a3a2a", .03)
            if brackets:
                v = m.wall(e, f)
                n = max(1, round(v.length / 1.27))
                for i in range(n):
                    s = v.length * (i + .5) / n
                    v.box(s, eave - .85, .34, deep - .16, .62, PALE, (deep - .16) / 2)
                v.panel(v.length / 2, eave - 1.12, v.length, .2, PALE, .07)
    for i, turn in ((0, 1), (-1, -1)):
        ring = [(*path[i], eave - .2), (*path[i], eave), (*top[i], eave + rise), (*top[i], flat), (*wall[i], eave - .2)]
        for p, q in ((1, 2), (2, 3), (3, 4)):
            m.tri(ring[0], ring[q], ring[p], CONCRETE)
            m.tri(ring[0], ring[p], ring[q], CONCRETE)


def side(m, a, b, z0, z1, tint=CONCRETE):
    """One plain face, seen from the right of a to b."""
    m.quad((*a, z0), (*b, z0), (*b, z1), (*a, z1), tint)


def flat(m, x0, y0, x1, y1, z, tint=ROOF):
    m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), tint)


def fronts(m):
    """The stone street faces."""
    upper = [(z, h, 1.36, None) for z, h in ROWS]

    def rows(bays, extra=()):
        return [(z, h, w, bays) for z, h, w, _ in upper] + [(z, h, 1.36, bays) for z, h in extra]

    for k, sign in enumerate((-1, 1)):
        x0, x1 = sorted((sign * PAV1, sign * WING))
        bays = sorted(sign * x - x0 for x in WINGBAYS)
        w = facade(m, (x0, FRONT), (x1, FRONT), BELT, EAVE - .3, rows(bays), 1 + k)
        shops = [w.length * (i + .5) / 3 for i in range(3)]
        g = facade(m, (x0, FRONT), (x1, FRONT), 0, BELT, [(.45, 4.45, 5.0, shops)], 11 + k, shop=True)
        ends = ((-WING, BACK), (-WING, FRONT)) if sign < 0 else ((WING, FRONT), (WING, BACK))
        bays = SIDEBAYS if sign > 0 else [36.45 - s for s in SIDEBAYS][::-1]
        v = facade(m, *ends, BELT, EAVE - .3, rows(bays), 3 + k)
        shops = [4.4, 10.6, 16.8, 23.0]
        if sign < 0:
            shops = [36.45 - s for s in shops][::-1]
        u = facade(m, *ends, 0, BELT, [(.95, 3.95, 4.5, shops)], 13 + k, shop=True)
        for t in (w, v):
            t.panel(t.length / 2, 17.62, t.length, .22, PALE, .08)
        for t in (g, u):
            courses(m, t)

    # The office pavilion at the north end and the theatre pavilion at the south.
    for k, sign in enumerate((-1, 1)):
        x0, x1 = sorted((sign * PAV0, sign * PAV1))
        bays = sorted(sign * x - x0 for x in PAVBAYS)
        w = facade(m, (x0, PAVY), (x1, PAVY), BELT, HIGH - .2, rows(bays, TOPS), 5 + k)
        dress(m, w, bays[1:5])
        balcony(m, sign * 25.625)
        if sign < 0:
            g = facade(m, (x0, PAVY), (x1, PAVY), 0, BELT, [(.3, 4.6, 3.9, [3.0, 8.325, 13.65])], 15, shop=True)
            courses(m, g)
            if m.detail:                # blank bronze head over the office doors
                g.box(8.325, 3.0, 4.1, .3, .5, BRONZE, .1)
                for s in (6.32, 10.33):
                    g.box(s, .05, .22, .3, 4.95, BRONZE, .1)
        # Returns above the lower roofs, one with a window as on the south face.
        out, back = (PAV1 * sign, PAVB), (PAV1 * sign, PAVY)
        ends = (out, back) if sign < 0 else (back, out)
        facade(m, *ends, 20.4, HIGH - .2, [(22.05, 2.2, 1.36, [8.3]), (25.4, 2.0, 1.36, [8.3])], 7 + k)
        inner = [(PAV0 * sign, UPPER), (PAV0 * sign, PAVY)]
        side(m, *(inner if sign > 0 else inner[::-1]), CFLAT - .1, HIGH - .2, STONE)
        # The shallow steps where the pavilion stands forward of its neighbors.
        for x, y, turn in ((PAV0 * sign, FRONT - .2, sign > 0), (PAV1 * sign, FRONT, sign < 0)):
            step = [(x, y), (x, PAVY)]
            side(m, *(step if turn else step[::-1]), 0, CFLAT, STONE)

    bays = [x + PAV0 for x in MIDBAYS]
    facade(m, (-PAV0, FRONT - .2), (PAV0, FRONT - .2), BELT, EAVE - .3, rows(bays), 9)
    g = facade(m, (-PAV0, FRONT - .2), (PAV0, FRONT - .2), 0, BELT,
               [(.45, 4.45, 3.9, [2.47 * (2 * i + 1) for i in range(7)])], 17, shop=True)
    courses(m, g)
    w = facade(m, (-PAV0, UPPER), (PAV0, UPPER), CFLAT - .1, HIGH - .2,
               [(z, h, 1.36, bays) for z, h in TOPS], 10)
    dress(m, w, bays)


def courses(m, w):
    """The moulded belt above the shops."""
    w.box(w.length / 2, 5.95, w.length, .3, .28, PALE, 0)
    w.box(w.length / 2, 6.5, w.length, .22, .2, PALE, 0)
    if m.detail:
        w.panel(w.length / 2, 0, w.length, .28, SHADE, .05)


def dress(m, w, bays):
    """Flat piers and tinted spandrels joining the two top storeys."""
    for s in bays:
        w.panel(s, 24.4, 1.4, .82, SPANDREL, .03)
    if m.detail:
        for s in [bays[0] - 1.26] + [(a + b) / 2 for a, b in zip(bays, bays[1:])] + [bays[-1] + 1.26]:
            w.box(s, 21.9, .6, .14, 5.7, PALE, .06)


def balcony(m, x):
    y, out = PAVY, 1.05
    m.box(x, y - out / 2, 21.2, 10.9, out, .24, PALE)
    m.box(x, y - out + .14, 22.24, 10.9, .28, .18, PALE)
    for i in range(5):
        s = x + 2.62 * (i - 2)
        m.box(s, y - out + .15, 21.44, .46, .34, .82, PALE, top=False, bottom=False)
        if m.detail:
            m.box(s, y - .4, 20.35, .4, .8, .85, PALE, top=False)
    for sign in (-1, 1):
        m.box(x + sign * 5.31, y - .5, 21.44, .2, .75, .98, PALE, bottom=False)
    if m.detail:
        for i in range(4):
            for j in range(6):
                m.box(x + 2.62 * (i - 1.5) + .33 * (j - 2.5), y - out + .14, 21.44, .15, .15, .8,
                      SHADE, top=False, bottom=False)
    else:
        m.quad((x - 5.3, y - out + .16, 21.44), (x + 5.3, y - out + .16, 21.44),
               (x + 5.3, y - out + .16, 22.24), (x - 5.3, y - out + .16, 22.24), SHADE)


def roofs(m):
    for s in (-1, 1):
        x0, x1 = sorted((s * PAV1, s * (WING - 1.6)))
        path = [(PAV1, FRONT - .45), (WING + .45, FRONT - .45), (WING + .45, BACK)]
        if s < 0:
            path = [(-x, y) for x, y in path[::-1]]
        tiles(m, path, EAVE, 1.23, 2.2, WFLAT, .45)
        flat(m, x0, FRONT + 1.6, x1, PAVB, WFLAT, ROOF)
    flat(m, PAV1, PAVB, WING - 1.6, BACK, WFLAT, ROOF)
    flat(m, 1.6 - WING, PAVB, WELL0, BACK, WFLAT, ROOF)
    flat(m, EAST1, PAVB, PAV1, BACK, WFLAT, ROOF)
    flat(m, WELL0, PAVB, -PAV1, BACK, WELL, DECK)
    flat(m, -PAV1, PAVB, WELL1, BACK, WELL, DECK)
    flat(m, WELL1, PAVB, EAST0, BACK, MID, DECK)
    tiles(m, [(-PAV0, FRONT - .65), (PAV0, FRONT - .65)], EAVE - .1, .55, 1.3, CFLAT, .45)
    flat(m, -PAV0, FRONT + .6, PAV0, UPPER, CFLAT, DECK)

    a, b, y = PAV0 - .7, PAV1 + .7, PAVY - .7
    tiles(m, [(-b, PAVB), (-b, y), (-a, y), (-a, UPPER - .55), (a, UPPER - .55), (a, y), (b, y),
              (b, PAVB + .1), (EAST1, PAVB + .1)], HIGH, 1.27, 2.1, HFLAT, .7, brackets=True)
    for x0, x1 in ((-b + 2, -a - 2), (a + 2, b - 2)):
        flat(m, x0, y + 2, x1, PAVB, HFLAT)
    flat(m, -a - 2, UPPER + 1.4, a + 2, PAVB, HFLAT)
    flat(m, EAST0, PAVB, EAST1, BACK, HFLAT)


def rear(m):
    """Plain walls around the light well and along the alley."""
    p, q = HIGH - .12, 21.5
    # alley, south to north
    def alley(x0, x1, z, cols, rows):
        facade(m, (x1, BACK), (x0, BACK), 0, z,
               [(r, 1.9, 1.25, [x1 - x for x in cols][::-1]) for r in rows], 21, CONCRETE)
    alley(EAST1, WING, q, [33, 37.5, 42, 46.5, 51], [r[0] for r in ROWS])
    alley(EAST0, EAST1, p, [], [])
    alley(WELL1, EAST0, MID + .1, [-25, -20.2], [r[0] for r in ROWS[2:]])
    side(m, (WELL1, BACK), (WELL0, BACK), 0, WELL + .5)
    alley(-WING, WELL0, q, [-51, -46.5, -42], [r[0] for r in ROWS])
    side(m, (EAST1, PAVB), (EAST1, BACK), WFLAT, p)
    side(m, (EAST0, BACK), (EAST0, PAVB), MID, p)
    side(m, (PAV1, PAVB), (EAST1, PAVB), WFLAT, p)
    side(m, (EAST0, PAVB), (-PAV1, PAVB), WELL, HIGH + .3)
    side(m, (WELL0, PAVB), (WELL0, BACK), WELL, q)
    side(m, (WELL1, BACK), (WELL1, PAVB), WELL, MID + .1)
    side(m, (-PAV1, PAVB), (WELL0, PAVB), WELL, WFLAT)
    if m.detail:                        # the inside faces of the low parapets
        side(m, (EAST0, BACK - .3), (EAST1, BACK - .3), HFLAT, p)
        flat(m, EAST0, BACK - .3, EAST1, BACK, p, PALE)
        side(m, (EAST1, BACK - .3), (WING - 1.6, BACK - .3), WFLAT, q)
        flat(m, EAST1, BACK - .3, WING - 1.6, BACK, q, PALE)
        side(m, (EAST1 - .3, BACK), (EAST1 - .3, PAVB), HFLAT, p)
        flat(m, EAST1 - .3, PAVB, EAST1, BACK, p, PALE)


def rooftop(m):
    # Hipped tile penthouse over the office lifts.
    x0, x1, y0, y1, e, r = -31.6, -19.6, -10.5, -1.9, 32.7, 34.85
    m.box((x0 + x1) / 2, (y0 + y1) / 2, HFLAT, x1 - x0 - .7, y1 - y0 - .7, e - HFLAT, PALE, top=False, bottom=False)
    ym = (y0 + y1) / 2
    p, q = (x0 + 4, ym, r), (x1 - 4, ym, r)
    a, b, c, d = (x0, y0, e), (x1, y0, e), (x1, y1, e), (x0, y1, e)
    m.quad(a, b, q, p, TILE)
    m.quad(c, d, p, q, TILE)
    m.tri(b, c, q, TILE)
    m.tri(d, a, p, TILE)
    m.quad(d, c, b, a, SHADE)
    # Low pitched roof over the auditorium.
    x0, x1, y0, y1, ridge, top = -12.6, 17.6, -2.2, 6.9, 2.4, 30.95
    for x, turn in ((x0, -1), (x1, 1)):
        f = [(x, y0, HFLAT), (x, y1, HFLAT), (x, y1, 29.1), (x, ridge, top), (x, y0, 29.15)]
        f = f if turn > 0 else f[::-1]
        for i in range(1, 4):
            m.tri(f[0], f[i], f[i + 1], CONCRETE)
    m.quad((x0, y0, 29.15), (x1, y0, 29.15), (x1, ridge, top), (x0, ridge, top), "c9c8c2")
    m.quad((x0, ridge, top), (x1, ridge, top), (x1, y1, 29.1), (x0, y1, 29.1), "c1c0ba")
    m.quad((x0, y0, HFLAT), (x1, y0, HFLAT), (x1, y0, 29.15), (x0, y0, 29.15), CONCRETE)
    m.quad((x1, y1, HFLAT), (x0, y1, HFLAT), (x0, y1, 29.1), (x1, y1, 29.1), CONCRETE)
    # Plant and ducts, at the lidar positions.
    gear = [(22.3, 14.2, 7.6, 2.6, 2.9), (9.7, 13.4, 2.8, 3.6, 1.7), (15.5, 15.1, 2, 2.7, 1.2),
            (-9.7, 13.5, 2.3, 3.2, 1.2), (28.5, -4.9, 2.6, 2.4, 2.4), (20.5, -9.1, 3, 2.2, 1.55)]
    for x, y, w, d, h in gear:
        m.box(x, y, HFLAT, w, d, h, GEAR, bottom=False)
    m.box(44.1, 9.1, WFLAT, 3.2, 3.2, 2.7, GEAR, bottom=False)
    m.box(-22.6, 12, MID, 8.6, 8, 1.1, GEAR, bottom=False)
    if not m.detail:
        return
    for x, y, h in ((-6.6, -9.2, 1.1), (-2.6, -9.2, 1.1), (4.7, -9, 1.3), (25.4, -8.3, .8), (29, -8.2, 1.2),
                    (-10.2, -5.1, .8), (5.1, -5.1, .8), (9.8, -5.1, .8), (15.2, -5, .8), (20.4, -5.1, .8),
                    (25.5, -.3, 1.2), (21.1, .4, .8), (20.7, 4.8, .85), (25.5, 4.2, 1.3), (20.8, 10.3, .8),
                    (4.6, 10.6, .8), (-.4, 10.5, .8), (25.1, -12.1, 1.2)):
        m.box(x, y, HFLAT, 2, 1.8, h, GEAR, top="c4d0d2", bottom=False)
    m.beam((9.7, 11.6, 29.6), (4.5, 7.0, 29.5), .45, GEAR, 6)
    m.beam((11, 11.6, 29.6), (12, 7.0, 29.5), .45, GEAR, 6)
    for i in range(4):
        for j in range(2):
            m.column(-25.6 + 2 * i, 10 + 4 * j, MID + 1.1, .75, .22, DARK, 8)
    m.box(-22.6, 3.5, MID, 7, 4, .9, GEAR, bottom=False)
    for x, y, w, d in ((38, -.7, 1.8, 2.8), (37.8, 4.2, 1.4, 3.6), (47.3, 5, 1.6, 2), (47.4, 9.2, 1.2, 1.8),
                       (46.1, -12.2, 1.6, 1.6), (49.9, -1.2, 2, 3), (-47, 7.8, 2, 2.6)):
        m.box(x, y, WFLAT, w, d, 1.15, GEAR, bottom=False)


def theatre(m):
    """The recessed doors, the prow marquee and the tall blade sign, all blank."""
    c, half, y, deep, top = 25.625, 6.3, PAVY, 5.2, 4.5
    x0, x1, back = c - half, c + half, y + deep
    side(m, (PAV0, y), (x0, y), 0, BELT, STONE)
    side(m, (x1, y), (PAV1, y), 0, BELT, STONE)
    side(m, (x0, y), (x1, y), top, BELT, STONE)
    flat(m, x0, y, x1, back, .12, "a98f76")
    side(m, (x0, back), (x1, back), 0, top, "6e4a33")
    side(m, (x0, y), (x0, back), 0, top, "4a4f4a")
    side(m, (x1, back), (x1, y), 0, top, "4a4f4a")
    m.quad((x0, y, top), (x0, back, top), (x1, back, top), (x1, y, top), washed(JADE))
    w = m.wall((x0, back), (x1, back))
    for s in (1.75, 6.3, 10.85):
        w.panel(s, .05, 3.3, 2.75, washed(LACQUER), .05)
        if m.detail:
            for t in (-1.6, -.8, 0, .8, 1.6):
                w.panel(s + t, .05, .07, 2.75, GILT, .08)
            w.panel(s, .05, 3.3, .22, GILT, .09)
    w.panel(half, 3.35, 2 * half, .5, GILT, .06)
    for x in (x0 + .55, x1 - .55):
        m.column(x, y + .75, 0, .36, top, LACQUER, 10 if m.detail else 6, cap=False)
        if m.detail:
            m.column(x, y + .75, .04, .42, .95, "55433f", 10)
    for x in (x0 - 1.0, x1 + 1.0):        # blank poster cases beside the doors
        m.box(x, y - .06, .9, 1.25, .16, 2.5, DARK)
        m.quad((x - .5, y - .15, 1.02), (x + .5, y - .15, 1.02), (x + .5, y - .15, 3.28), (x - .5, y - .15, 3.28), BLANK)
    if m.detail:
        for i in range(9):                # painted beam ends under the ceiling
            m.box(x0 + .9 + i * 1.35, y + 2.6, top - .3, .22, 5, .28, GILT if i % 2 else JADE, top=False)

    a, tip, z0, z1 = 7.4, .95, 3.55, 6.65
    ring = [(c - a, y), (c - a, y - 1), (c - tip, y - 2.8), (c + tip, y - 2.8), (c + a, y - 1), (c + a, y)]
    m.prism(ring, z0, z1, DARK, cap="55565a", bottom=True)
    for i, (p, q) in enumerate(zip(ring, ring[1:])):
        f = m.wall(p, q)
        s = f.length / 2
        if i in (1, 3):
            f.panel(s, z0 + .95, f.length - .4, 1.85, BLANK, .05)
        if i == 2:
            f.panel(s, z0 + .35, f.length - .15, 2.6, washed(PALE), .05)
        for z in (z0 + .08, z1 - .14):
            f.panel(s, z, f.length, .06, BULB, .05)
        if m.detail and i in (1, 3):
            f.panel(s, z0 + .28, f.length - 1.2, .45, "3c3d40", .05)
            f.panel(.1, z0 + .1, .1, z1 - z0 - .2, GILT, .07)
            f.panel(f.length - .1, z0 + .1, .1, z1 - z0 - .2, GILT, .07)
    if m.detail:
        for i in range(-3, 4):
            for j in range(2):
                m.box(c + i * 1.7, y - .6 - j * .85, z0 - .05, .22, .22, .04, BULB, top=False)
    for x in (c - 4.2, c, c + 4.2):
        m.light(x, y - .4, 3.3, 6, "ffc987")

    # Blade: a red field in a gilt edge. The numeral and names are left out.
    near, far, thick = y - .85, y - 2.85, .56
    mid = (near + far) / 2
    m.box(c, mid, 9.7, thick, near - far, 12.6, "8c2a24", top=GILT)
    m.box(c, mid, 11.1, thick + .16, near - far + .75, 1.15, "5d2030")
    point = [(near, 9.7), (mid, 8.0), (far, 9.7)]
    for s in (-1, 1):
        x = c + s * thick / 2
        tri = [(x, v, z) for v, z in point]
        m.tri(*(tri if s < 0 else tri[::-1]), RED)
        f = m.wall((c + thick / 2, far), (c + thick / 2, near)) if s > 0 else \
            m.wall((c - thick / 2, near), (c - thick / 2, far))
        f.panel(1, 12.4, 1.5, 9.7, RED, .03)
        for t in (.1, 1.9):
            f.panel(t, 9.8, .13, 12.4, BULB, .04)
    m.quad((c - thick / 2, mid, 8), (c + thick / 2, mid, 8), (c + thick / 2, near, 9.7), (c - thick / 2, near, 9.7), GILT)
    m.quad((c - thick / 2, far, 9.7), (c + thick / 2, far, 9.7), (c + thick / 2, mid, 8), (c - thick / 2, mid, 8), GILT)
    # A plain stepped crown keeps the measured sign height.
    m.box(c, mid, 22.3, thick * .8, 1.6, .5, GILT)
    m.box(c, mid, 22.8, thick * .6, .5, 1.95, "8c2a24", top=GILT)
    for z in (10.6, 15.2, 19.8):
        m.beam((c, y, z), (c, near, z), .09, SHADE, 5)
    m.light(c, y - 1.8, 15, 7, "ff5a45")


def build(m):
    fronts(m)
    roofs(m)
    rear(m)
    rooftop(m)
    theatre(m)
    for s in (-1, 1):
        for x in (36.5, 44, 51.5):
            m.light(s * x, FRONT - .8, 3, 4.5, "ffd6a0")
    for x in (-12, -4, 4, 12):
        m.light(x, FRONT - .9, 3, 4.5, "ffd6a0")
