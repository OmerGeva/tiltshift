"""One Ecker, 16 Jessie Street. Metres, +X northeast along Jessie, +Y toward
Stevenson. Zero is the street at 5.6 m in the laser survey. See source.json."""
from math import sqrt
from zlib import crc32
from art import Model, brick, edges, glass, leaf, metal, window

PLACE = dict(name="One Ecker", at=[-122.3989517, 37.7899233], angle=45,
             group="building", view=[-3, 2, 9, 18.95, 27, 135], detail=50,
             replace=[[(-18.1, -19.6), (21.6, -19.6), (21.6, -.9), (10.4, -.9),
                       (10.4, 23.1), (-18.0, 23.1)]])

# Survey planes: an L around a planted court that opens to the northeast.
SW, NW, S, N = (-18.05, -19.55), (-17.8, 23.2), -19.55, 23.2
E, EN, CS, CN, CW = 21.75, 10.45, -1.4, 4.25, -5.9
SHELL = [SW, (E, S), (E, CS), (CW, CS), (CW, CN), (EN, CN), (EN, N), NW]
PARAPET = (19.0, 18.8, 18.5, 18.5, 18.5, 18.8, 19.0, 19.0)
BASE, ROOF, DECK = -2.4, 17.7, 18.6
SILLS, RISE = (6.2, 10.3, 14.35), 2.65       # upper window sills and crown height
STEP, GLASS = .15, .72                       # corbel steps, depth of the glazing

BRICK = brick("93614f")
SHADE = brick("80543f")
PLAIN = brick("9b7160")
SILL = "7a5143"
STEEL = metal("2f3331")
DARK = glass("3f5057")
ROOFING, WOOD, PLANT = "b4b2a9", "8f7a62", metal("aeb0aa")


def pane(*key):
    """The same scattered fifth of the rooms is lit at both detail levels."""
    k = crc32(repr(key).encode())
    return window(("d9b27c", "cfb48a", "c4b596")[k // 100 % 3]) if k % 100 < 21 else DARK


def rect(a, b, z, top):
    return [(a, z), (b, z), (b, top), (a, top)]


def arched(s, z, width, h, n):
    """Segmental opening: straight jambs, then a shallow curved head."""
    rise, half = .42, width / 2
    r = (half * half + rise * rise) / (2 * rise)
    curve = [half - width * i / n for i in range(n + 1)]
    return [(s - half, z), (s + half, z)] + [
        (s + x, z + h - r + sqrt(r * r - x * x)) for x in curve]


def sheet(m, w, ring, tint, out=0., holes=()):
    """A flat piece of wall with openings, outward face only."""
    flat = Model()
    flat.cap(ring, 0, tint, holes)
    for a, b, c, _ in flat.faces:
        m.tri(*[w.pt(p[0], p[1], out) for p in (a, b, c)], tint)


def reveal(m, w, ring, front, back, tint):
    """Inner faces of an opening between two depths."""
    for a, b in edges(ring):
        m.quad(w.pt(*a, front), w.pt(*a, back), w.pt(*b, back), w.pt(*b, front), tint)


def sash(m, w, s, z, width, h, columns, transom, back):
    """Slim steel bars in front of recessed glass."""
    for i in range(1, columns):
        w.panel(s - width / 2 + width * i / columns, z, .075, h - (.03 if i * 2 == columns else .13),
                STEEL, back + .05)
    w.panel(s, z + transom, width, .09, STEEL, back + .07)


def facade(m, side, a, b, z, top, bays, wide, shop, low):
    """bays: centre of each bay. low: sill height of each street-level opening."""
    w = m.wall(a, b)
    outer = rect(0, w.length, z, top)
    openings, fields = [], []
    for i, s in enumerate(bays):
        openings.append((i, s, low[i]))
        fields.append((s - wide / 2 - .78, s + wide / 2 + .78))
    if not m.detail:
        sheet(m, w, outer, BRICK)
        for i, s, sill in openings:
            w.panel(s, sill, shop, 4.7 - sill, pane(side, 9, i), .05)
            for j, q in enumerate(SILLS):
                sheet(m, w, arched(s, q, wide, RISE, 3), pane(side, j, i), .05)
        return w

    holes = [rect(p, q, 6.05, 17.55) for p, q in fields]
    holes += [rect(s - shop / 2, s + shop / 2, sill, 4.7) for _, s, sill in openings]
    sheet(m, w, outer, BRICK, 0, holes)
    for (i, s, sill), (p, q) in zip(openings, fields):
        # The brick steps back twice around each tall bay.
        one, two = rect(p, q, 6.05, 17.55), rect(p + .2, q - .2, 6.12, 17.33)
        reveal(m, w, one, 0, -STEP, SHADE)
        sheet(m, w, one, BRICK, -STEP, [two])
        reveal(m, w, two, -STEP, -2 * STEP, SHADE)
        cuts = [arched(s, k, wide, RISE, 6) for k in SILLS]
        sheet(m, w, two, BRICK, -2 * STEP, cuts)
        for j, (k, cut) in enumerate(zip(SILLS, cuts)):
            reveal(m, w, cut, -2 * STEP, -GLASS, SHADE)
            sheet(m, w, cut, pane(side, j, i), -GLASS)
            sash(m, w, s, k, wide, RISE, 4, 1.62, -GLASS)
            w.box(s, k - .14, wide + .24, .34, .15, SILL, -2 * STEP)
        cut = rect(s - shop / 2, s + shop / 2, sill, 4.7)
        reveal(m, w, cut, 0, -.6, SHADE)
        sheet(m, w, cut, pane(side, 9, i), -.6)
        sash(m, w, s, sill, shop, 4.7 - sill, 6, 3.25 - sill, -.6)
        if sill > .5:
            w.box(s, sill - .16, shop + .2, .3, .17, SILL, 0)
    return w


def shell(m):
    # Bay centres run left to right as each wall is seen from outside.
    jessie = [-14.5, -9.0, -3.4, 2.0, 7.4, 12.8, 18.2]
    ecker = [20.6, 15.2, 9.0, 2.7, -3.5, -9.8, -16.0]
    stevenson = [7.7, 2.4, -3.0, -8.7, -14.5]
    walls = [facade(m, 0, SHELL[0], SHELL[1], BASE, 19, [x - SW[0] for x in jessie],
                    2.65, 3.6, [.7, 1.4, 1.4, 1.4, 1.4, 1.4, .4]),
             facade(m, 1, SHELL[7], SHELL[0], BASE, 19, [N - y for y in ecker],
                    2.95, 3.8, [1.0, 1.0, 1.0, .85, .7, .7, .7]),
             facade(m, 2, SHELL[6], SHELL[7], BASE, 19, [EN - x for x in stevenson],
                    2.75, 3.6, [1.4, 1.4, 1.4, 1.4, 1.0])]
    light = [-3.4, 2.0, 7.2]
    facade(m, 3, SHELL[2], SHELL[3], BASE, 18.5, [E - x for x in light[::-1]], 2.65, 3.2, [.8] * 3)
    facade(m, 4, SHELL[4], SHELL[5], BASE, 18.5, [x - CW for x in light], 2.65, 3.2, [.8] * 3)
    facade(m, 5, SHELL[3], SHELL[4], BASE, 18.5, [2.85], 2.65, 3.2, [.8])
    # Plain party walls facing the cleared site.
    for i in (1, 5):
        sheet(m, m.wall(SHELL[i], SHELL[i + 1]),
              rect(0, m.wall(SHELL[i], SHELL[i + 1]).length, BASE, 18.8), PLAIN)

    # Parapet: thick at the streets, thinner around the court.
    t, c = .78, .5
    inner = [(SW[0] + t, S + t), (E - .6, S + t), (E - .6, CS - c), (CW - c, CS - c),
             (CW - c, CN + c), (EN - .6, CN + c), (EN - .6, N - t), (NW[0] + t, N - t)]
    m.cap(inner, ROOF, ROOFING)
    for i in range(8):
        j = (i + 1) % 8
        a, b, p, q, h = SHELL[i], SHELL[j], inner[i], inner[j], PARAPET[i]
        m.quad((*a, h), (*b, h), (*q, h), (*p, h), SILL if h == 19 else "b3a192")
        m.quad((*q, ROOF), (*p, ROOF), (*p, h), (*q, h), PLAIN)
        # Close the small steps where two parapet heights meet.
        k = PARAPET[j]
        if k != h:
            x, y, u, v = (b, q, h, k) if h < k else (q, b, k, h)
            m.quad((*x, u), (*y, u), (*y, v), (*x, v), PLAIN)
    # Brick pier heads stand just above the coping.
    piers = [[.65, 6.25, 11.8, 17.55, 22.65, 28.15, 33.55, 39.15],
             [.5, 5.0, 11.1, 17.3, 23.7, 29.8, 36.2, 42.1],
             [.5, 5.35, 10.75, 16.35, 22.05, 27.7]]
    for w, spots in zip(walls, piers):
        for s in spots:
            w.box(s, 18.55, 1.2, .62, .65, BRICK, -.27)


def court(m):
    m.quad((CW, CS, .45), (EN, CS, .45), (EN, CN, .45), (CW, CN, .45), "a39f93")
    # Open steel exit gallery across the mouth of the court.
    x, y, d = 9.85, (CS + CN) / 2, CN - CS
    for z in (6.0, 10.15, 14.2, 17.85):
        m.box(x, y, z, 1.2, d, .2, STEEL)
    for p in (CS + .12, y, CN - .12):
        m.box(EN - .1, p, BASE, .16, .16, 18.05 - BASE, STEEL, bottom=False)
    if m.detail:
        for z in (6.2, 10.35, 14.4):
            for q in (.55, 1.1):
                m.box(EN - .1, y, z + q, .07, d, .07, STEEL)
            for i in range(1, 12):
                m.box(EN - .1, CS + d * i / 12, z, .045, .045, 1.1, STEEL, top=False, bottom=False)
        for z0, z1, p, q in ((6.2, 10.15, -.6, 3.4), (10.35, 14.2, 3.4, -.6), (14.4, 17.85, -.6, 3.4)):
            m.beam((9.55, p, z0), (9.55, q, z1), .12, STEEL, 4)
        m.box(-.2, 2.9, .45, 11, .9, .4, "b7ab98", bottom=False)
    for a, b, h in ((-3.7, 1.2, 3.1), (-.3, 2.3, 3.4), (6.0, 1.5, 3.2)):
        m.tree(a, b, .45, h)


def bush(m, x, y, z, r, h, tint):
    m.ellipsoid(x, y, z + h / 2, r, r * .92, h / 2, leaf(tint), 7 if m.detail else 5, 4 if m.detail else 3, x)


def garden(m):
    """Raised planted deck beside Ecker Street, with a long slatted pergola."""
    m.box(-14.2, 1.8, ROOF, 6.15, 40.7, DECK - ROOF, WOOD, bottom=False)
    x, w = -11.85, 1.5
    m.box(x, -2.4, 20.95, w, 13.8, .2, WOOD)
    # Climbers soften both ends of the pergola.
    m.box(x, -12.4, 20.55, w * .9, 6.2, .5, leaf("5f7347"))
    m.box(x, 11.8, 20.35, w * .9, 14.6, .55, leaf("687b4b"))
    m.box(-7.8, -9.0, ROOF, 6.6, .28, 21.1 - ROOF, WOOD, bottom=False)
    posts = range(12) if m.detail else (0, 3, 6, 8, 11)
    for i in posts:
        y = -15.2 + i * 3.1
        m.box(x, y, DECK, .14, .14, 20.95 - DECK - (.5 if i < 2 or i > 6 else 0), WOOD, top=False, bottom=False)
    # Planter curbs and shrubs where the laser found rounded crowns.
    m.box(-16.5, 1.8, DECK, .75, 40.2, .48, "7d705f", top="596343", bottom=False)
    for a, b, r, h, tint in ((-14.1, 15, 1.4, 3.4, "6f8a4c"), (-15.6, 11, 1.6, 2.9, "5d7a45"),
                             (-16.1, 3.4, 1.1, 1.6, "748451"), (-15.0, -3.1, 1.3, 1.6, "5e7748"),
                             (-15.9, -7.6, 1.5, 2.7, "6a8050"), (-13.9, -12.2, 1.3, 2.9, "8a6a55")):
        bush(m, a, b, DECK, r, h, tint)
    if m.detail:
        for i in range(17):
            m.box(x, -8.9 + i * .82, 21.15, w + .3, .1, .07, "a28c71", bottom=False)
        for a, b, p, q in ((-14.4, 6.6, 1.5, .8), (-14.4, .2, 1.5, .8), (-13.9, 20.2, 1.8, .7),
                           (-14.2, -17.6, 2.6, .7)):
            m.box(a, b, DECK, p, q, .45, "9d876c", bottom=False)
        for a, b, p, q, h in ((-9.4, -4.4, 1.6, 1, 1.05), (-8, -1.2, .8, 4.4, 1.3), (-9.6, .1, .8, 2.2, 1.3)):
            m.box(a, b, ROOF, p, q, h, "8d7c67", top="65704a", bottom=False)


def louvres(m, x, y, z, w, d, h, n):
    if m.detail:
        for i in range(n):
            m.box(x, y, z + h * (i + .5) / n, w + .07, d + .07, .07, metal("858983"), bottom=False)


def plant(m):
    # Stair and lift head, its lower lobbies, then the two screened units.
    m.box(-8.25, 4.5, ROOF, 3.5, 3.5, 24.45 - ROOF, "c3bcae", top="a5a39b", bottom=False)
    m.box(-8.25, 7.45, ROOF, 3.4, 2.4, 20.35 - ROOF, "b9b2a4", top="a5a39b", bottom=False)
    m.box(-8.25, 2.35, ROOF, 3.4, .8, 20.1 - ROOF, "b9b2a4", bottom=False)
    m.box(-11, 4.5, ROOF, 2.0, 3.5, 21.2 - ROOF, "b9b2a4", top="a5a39b", bottom=False)
    if m.detail:
        m.box(-8.25, 4.5, 24.45, 3.7, 3.7, .12, "94928b")
        m.box(-8.2, 8.67, ROOF, 1, .06, 2.1, metal("5c625f"), bottom=False)
    for x, y, d in ((7.7, 15.15, 7.6), (18.95, -10.7, 7.5)):
        m.box(x, y, ROOF, 1.8, d, 21.1 - ROOF, PLANT, bottom=False)
        louvres(m, x, y, ROOF + .3, 1.8, d, 3, 7)
        if m.detail:
            for i in range(5):
                m.column(x, y + (i - 2) * 1.45, 21.1, .5, .1, metal("7b807c"), 10, cap=metal("424947"))
    # Ductwork and the low party wall that crosses the Jessie Street wing.
    duct = metal("c4c5bf")
    m.prism([(3.8, CN + .5), (5.9, CN + .5), (5.9, 13.1), (5.1, 14.4), (3.8, 11.8)], ROOF, 19.3, duct)
    m.box(14.9, -7.05, ROOF, 10.8, 1.25, 1.6, duct, bottom=False)
    for x, y, w, d in ((4.4, -4.3, .7, 4.9), (3.4, -6.95, 2.7, .6), (2.35, -8.4, .6, 2.4),
                       (3.4, -9.85, 2.7, .6), (4.4, -14.45, .7, 8.7)):
        m.box(x, y, ROOF, w, d, .5, "a19a8d", bottom=False)
    if m.detail:
        for i in range(5):
            m.box(4.85, 5.8 + i * 1.5, 19.3, 2.14, .08, .05, metal("999c97"), bottom=False)
            m.box(10.8 + i * 2, -7.05, 19.3, .08, 1.3, .05, metal("999c97"), bottom=False)
        for x, y, h in ((-3, 17.5, .6), (.5, 9.7, .7), (-4, 10.8, .4), (14.6, -9.4, .8), (9.5, -13, .5),
                        (-1.5, -7.2, .6), (17.8, -3.7, 1.2), (15.5, -4.4, .9), (-6, -14, .45)):
            m.box(x, y, ROOF, .7, .7, h, PLANT, bottom=False)


def build(m):
    shell(m)
    court(m)
    garden(m)
    plant(m)
    for x, y in ((18.2, -20.6), (-14.5, 24.2)):
        m.light(x, y, .2, 6, "ffcf96")
