"""Medico-Dental Building, 490 Post Street. A tile-roofed L above a low garage.

Local metres, with +x along Post toward Powell and +y up Mason. Heights in the
recipe are survey elevations. up() moves them to the local street datum.
"""
from art import ashlar, brick, clay, edges, glass, lit, metal, warm, window

# The city terrain sits about a metre above the surveyed Post Street grade here.
# This datum keeps the doors on the rendered sidewalk along the main front.
DATUM = 29.95
PLACE = {
    'name': 'Medico-Dental Building',
    'at': [-122.4098244, 37.7883618],
    'angle': 9.15,
    'group': 'building',
    'order': 210,
    'view': [4, -2, 24, 18.75, 50, 26],
    'detail': 54,
    # The surveyed L, held a little inside the party lines.
    'replace': [[[-15.6, -16.0], [26.0, -16.0], [26.0, -.9], [6.1, -.9], [6.1, -.5], [3.1, -.5],
                 [3.1, 1.7], [-.5, 1.7], [-.5, 26.0], [-15.6, 26.0]]],
}

# Faces, eaves and ridges from the lidar sections.
W, S, E, N = -15.42, -16.24, 26.2, 25.7
COURT_X, COURT_Y = -.9, -1.6
PLAN = [(W, S), (E, S), (E, COURT_Y), (6.2, COURT_Y), (6.2, -.4), (3, -.4),
        (3, 1.8), (COURT_X, 1.8), (COURT_X, N), (W, N)]
TOWER = [(-3.75, -8.4), (6.2, -8.4), (6.2, -.4), (3, -.4), (3, 1.8), (-3.75, 1.8)]
GARAGE = [(COURT_X, 1.8), (3, 1.8), (3, .8), (26.1, .8), (26.1, 6.8), (15.4, 6.8),
          (15.4, 17.5), (26.1, 17.5), (26.1, 25.5), (COURT_X, 25.5)]
EAVE, RIDGE, WALK = 87.5, 92.3, 86.5
EX, EY, RX, RY = -16.3, -17.25, -8.1, -8.9
BACK_X, BACK_Y, BACK_Z = -3, -3.65, 89.3

STONE = 'cdbfae'
TRIM = 'ded1bd'
BUFF = 'c6ae8a'
PIER = 'd0b995'
SPANDREL = 'b69c79'
SLATE = glass('49606b')
IRON = metal('303d43')
GOLD = metal('b7965b')
TILE = clay('97644f')
BAYS = 18
FLOORS = [46.8 + 3.6 * i for i in range(9)]


def up(z):
    return z - DATUM


def pane(face, bay, floor):
    """A fixed scatter of occupied rooms, shared by both detail levels."""
    n = (bay * 37 + floor * 61 + face * 23 + bay * floor * 17 + bay * bay * 5) % 29
    return window('6d6a5c') if n < 5 else SLATE


def build(m):
    shell(m)
    roof(m)
    garage(m)
    walls = m.walls(PLAN)
    # Survey grade falls east along Post and climbs steadily up Mason.
    street(m, walls[0], 0, lambda s: 28.55 - .02 * s)
    street(m, walls[-1], 1, lambda s: 33.45 - .118 * s)
    entrance(m, walls[0])
    shops(m, walls[0], walls[-1])
    rear(m, walls)


def shell(m):
    m.prism(PLAN, up(24.5), up(42.1), ashlar(STONE), cap=False)
    m.prism(PLAN, up(42.1), up(WALK), brick(BUFF), cap='91877a')


def street(m, w, face, grade):
    step = w.length / BAYS
    mid = w.length / 2

    def band(z, h, out, color):
        w.box(mid, up(z), w.length + (2 * out if out > .3 else 0), out, h, color, out / 2)

    band(41.35, .62, .5, TRIM)
    band(43.03, .2, .46, TRIM)
    band(46.05, .34, .22, TRIM)
    band(82.2, .4, .2, TRIM)
    band(86.45, .85, .62, TRIM)
    for j in range(BAYS + 1):
        s = min(max(j * step, .5), w.length - .5)
        w.box(s, up(46.4), 1.0, .14, 35.8, brick(PIER), .07, top=PIER)
    for j in range(BAYS):
        s = (j + .5) * step
        # Two square-headed floors in the stone base, skipped behind the portal.
        for k, sill in enumerate((35.05, 38.9)):
            if (face == 0 and k == 0 and 7 <= j <= 10) or sill < grade(s) + 2.6:
                continue
            w.panel(s, up(sill), 1.27, 1.85, pane(face, j, k), .05)
            if m.detail:
                w.panel(s, up(sill + .9), 1.27, .08, IRON, .08)
                w.panel(s, up(sill - .15), 1.5, .15, TRIM, .09)
        # Arcaded fourth floor behind the balustrade.
        if m.detail:
            w.arch(s, up(42.2), 1.95, 3.55, TRIM, .05, 7)
            w.arch(s, up(42.2), 1.3, 3.05, pane(face, j, 2), .1, 6)
        else:
            w.arch(s, up(42.2), 1.95, 3.55, TRIM, .05, 4)
            w.arch(s, up(42.2), 1.3, 3.05, pane(face, j, 2), .1, 3)
        for k, sill in enumerate(FLOORS):
            w.panel(s, up(sill), 1.25, 1.95, pane(face, j, k + 3), .05)
            if m.detail:
                w.panel(s, up(sill + .92), 1.25, .08, 'a59d8c', .08)
                w.panel(s, up(sill + 1.95), 1.32, 1.65, SPANDREL, .03)
                w.panel(s, up(sill + 2.5), .52, .5, TRIM, .06)
        if m.detail:
            w.arch(s, up(79.2), 1.75, 2.75, TRIM, .05, 6)
        w.arch(s, up(79.2), 1.25, 2.3, pane(face, j, 12), .1, 5 if m.detail else 3)
        w.panel(s, up(82.85), 1.2, 1.3, pane(face, j, 13), .05)
        if m.detail:
            # Paired corbels carry the shaded gallery under the eave.
            for t in (-.25, .25):
                w.arch(s + t * step, up(84.65), .86, 1.45, '8f7e67', .05, 4)
                w.box(s + (t - .25) * step, up(85.2), .24, .42, 1.25, TRIM, .21)
            w.box(s - step / 2, up(42.0), .42, .42, 1.08, TRIM, .25)
            for t in range(4):
                w.panel(s + (t - 1.5) * .4, up(42.0), .16, 1.03, TRIM, .34)
            for t in (-.25, .25):
                w.box(s + t * step, up(40.98), .3, .36, .37, TRIM, .18)


def entrance(m, w):
    """Tall round portal, its iron grille and a pair of lanterns."""
    s = w.length / 2
    base = 27.8
    n = 14 if m.detail else 8
    w.arch(s, up(base), 6.7, 37.25 - base, TRIM, .12, n)
    w.arch(s, up(base), 5.5, 36.65 - base, 'b7a792', .16, n)
    w.arch(s, up(base), 4.5, 36.1 - base, '8c7e6d', .2, n)
    w.arch(s, up(base), 3.55, 35.2 - base, glass('33464f'), .24, n)
    w.panel(s, up(28.3), 3.2, 2.35, warm('9d8258'), .28)
    w.panel(s, up(30.65), 3.55, .45, IRON, .32)
    if m.detail:
        for i in range(-2, 3):
            w.panel(s + i * .59, up(31.1), .05, 3.45 - abs(i) * .25, GOLD, .3)
        for i in range(4):
            w.panel(s, up(31.1 + i * .77), 3.5, .05, GOLD, .31)
        for t in (-1.12, 1.12):
            w.panel(s + t, up(28.3), .12, 2.35, IRON, .32)
    for t in (-1, 1):
        x, y = w.xy(s + t * 4.25, .45)
        m.box(x, y, up(31.2), .42, .42, .85, lit('ffd18a'), top=IRON)
        m.light(x, y, up(31.2), 4.5, 'ffc27a')


def shops(m, post, mason):
    mid = post.length / 2
    for side in (-1, 1):
        for k in range(3):
            s = mid + side * (8 + k * 5.15)
            post.panel(s, up(28.0), 4.6, 4.55, IRON, .06)
            post.panel(s, up(28.75), 4.2, 2.55, warm('8b8064') if k != 1 else SLATE, .11)
            # Blank awnings. Tenant names and lettering are left out.
            a, b = post.pt(s - 2.3, up(32.5), .1), post.pt(s + 2.3, up(32.5), .1)
            c, d = post.pt(s + 2.3, up(31.4), 1.25), post.pt(s - 2.3, up(31.4), 1.25)
            m.quad(d, c, b, a, 'd9d3c5')
            under = [(x, y, z - .09) for x, y, z in (a, b, c, d)]
            m.quad(*under, '9b968b')
            m.quad(under[3], under[2], c, d, 'c9c2b3')
            if m.detail:
                for t in (-.7, .7):
                    post.panel(s + t, up(28.75), .09, 2.55, IRON, .15)
                m.light(*post.xy(s, 1), up(30.8), 4, 'ffc27a')
    # Mason starts at the north end, so later bays step down with the street.
    for k in range(4):
        s = mason.length - 3.6 - k * 5.15
        sill = 33.45 - .118 * (s - 2.1) + .35
        mason.panel(s, up(sill), 4.2, 33.6 - sill, SLATE if k % 2 else warm('8b8064'), .09)
        mason.panel(s, up(33.6), 4.6, .3, IRON, .12)


def roof(m):
    corner, turn = (EX, EY, up(EAVE)), (RX, RY, up(RIDGE))
    north, east = N - .1, E - .2
    hip_w, hip_s = (EX, north, up(EAVE)), (east, EY, up(EAVE))
    ridge_n, ridge_e = (RX, north, up(RIDGE)), (east, RY, up(RIDGE))
    inner = (BACK_X, BACK_Y, up(BACK_Z))
    back_n, back_e = (BACK_X, north, up(BACK_Z)), (east, BACK_Y, up(BACK_Z))
    m.quad(corner, turn, ridge_n, hip_w, TILE)
    m.quad(corner, hip_s, ridge_e, turn, TILE)
    m.quad(turn, inner, back_n, ridge_n, TILE)
    m.quad(turn, ridge_e, back_e, inner, TILE)
    # Closed soffit and short tile edge.
    for a, b, c, d in ((hip_w, corner, (W, S), (W, north)), (corner, hip_s, (east, S), (W, S))):
        low = up(EAVE - .22)
        m.quad((*a[:2], low), (*b[:2], low), b, a, '7b4c3d')
        m.quad((*b[:2], low), (*a[:2], low), (*d, low), (*c, low), TRIM)
    # The rear slope stops at a wall above a flat service walk.
    m.quad((BACK_X, BACK_Y, up(WALK)), (BACK_X, north, up(WALK)), back_n, inner, BUFF)
    m.quad((east, BACK_Y, up(WALK)), (BACK_X, BACK_Y, up(WALK)), inner, back_e, BUFF)
    m.box(-.98, (1.8 + N) / 2, up(WALK), .5, N - 1.8, 1.1, TRIM, bottom=False)
    m.box((6.2 + E) / 2, -1.55, up(WALK), E - 6.2, .5, 1.1, TRIM, bottom=False)
    # Pale end parapets follow each roof section.
    profile = [(EX, WALK), (EX, 87.95), (RX, 92.7), (BACK_X, 89.75), (BACK_X, 87.6),
               (COURT_X + .15, 87.6), (COURT_X + .15, WALK)]
    slab(m, [(x, N - .7, up(z)) for x, z in profile], (0, .85, 0), TRIM)
    profile = [(EY, WALK), (EY, 87.95), (RY, 92.7), (BACK_Y, 89.75), (BACK_Y, 87.6),
               (COURT_Y + .3, 87.6), (COURT_Y + .3, WALK)]
    slab(m, [(E - .7, y, up(z)) for y, z in profile[::-1]], (.85, 0, 0), TRIM)
    # Flat stair and elevator core in the crook of the L.
    m.prism(TOWER, up(WALK), up(92), brick(BUFF), cap='c9c8c1')
    for a, b in edges(TOWER):
        w = m.wall(a, b)
        w.box(w.length / 2, up(92), w.length, .35, 1.0, TRIM, -.18)
    m.box(-3, -7.3, up(91), 2.8, 2.6, 4.2, brick(BUFF), top='b9b5aa', bottom=False)
    m.column(5.55, -8.9, up(91.8), .32, 6.1, metal('838783'), 8 if m.detail else 5)
    m.box(4.7, -6.9, up(92), 1.5, 1.2, 1.35, metal('a7aaa5'), bottom=False)
    if m.detail:
        m.box(.2, -6.6, up(92), 1.0, 1.0, .8, metal('a7aaa5'), bottom=False)
        m.edge([(-3.1, -7.3), (-2.9, -7.3), (-2.9, -7.1)], up(95.2), .05, IRON, 3)
        m.beam((RX, RY, up(RIDGE) + .04), (RX, north - .6, up(RIDGE) + .04), .14, '82503f', 5)
        m.beam((RX, RY, up(RIDGE) + .04), (east - .5, RY, up(RIDGE) + .04), .14, '82503f', 5)
        m.beam((EX, EY, up(EAVE) + .04), (RX, RY, up(RIDGE) + .04), .13, '82503f', 5)


def slab(m, face, shift, tint):
    """Give a convex-to-ridge gable profile a constant thickness."""
    back = [tuple(p + q for p, q in zip(v, shift)) for v in face]
    for a, b, c, d in zip(face, face[1:] + face[:1], back[1:] + back[:1], back):
        m.quad(a, b, c, d, tint)
    # Fans from the ridge stay inside this stepped outline.
    peak = max(range(len(face)), key=lambda i: face[i][2])
    for ring, sign in ((face, 1), (back, -1)):
        r = ring[peak:] + ring[:peak]
        for a, b in zip(r[1:], r[2:]):
            m.tri(*((r[0], b, a) if sign > 0 else (r[0], a, b)), tint)


def garage(m):
    """Low parking podium on the same parcel, filling the court."""
    m.prism(GARAGE, up(26), up(38.35), 'a9a398', cap='aaa9a3')
    for a, b in edges(GARAGE):
        w = m.wall(a, b)
        if a[0] == b[0] == COURT_X or w.length < 5:
            continue
        w.box(w.length / 2, up(38.35), w.length, .25, .8, 'b9b2a6', -.13)
    m.box(1.2, 4.2, up(38.35), 3.6, 3.4, 1.6, 'b5ab9c', top='96938c', bottom=False)
    if m.detail:
        for j in range(9):
            m.box(2.6 + j * 2.6, 22.6, up(38.36), .1, 4.6, .02, 'e8e5d9', bottom=False)


def rear(m, walls):
    """Quiet courtyard windows. Their count and spacing are estimates."""
    for face, i, count, low, high in ((2, 2, 7, .8, 19.2), (3, 7, 10, .4, 23.2)):
        w = walls[i]
        for j in range(count):
            s = low + (high - low) * (j + .5) / count
            for k, sill in enumerate([39.5, 43.2] + FLOORS + [79.2, 82.8]):
                w.panel(s, up(sill), 1.2, 1.75, pane(face, j, k), .05)
                if m.detail:
                    w.panel(s, up(sill - .16), 1.36, .16, TRIM, .08)
                    w.panel(s, up(sill + .84), 1.2, .07, 'a59d8c', .08)
    # A narrow line of corridor windows on the exposed north end.
    w = walls[8]
    for k, sill in enumerate(FLOORS[2:] + [79.2, 82.8]):
        for j, s in enumerate((4.2, 7.3, 10.4)):
            w.panel(s, up(sill), 1.1, 1.65, pane(4, j, k), .05)
