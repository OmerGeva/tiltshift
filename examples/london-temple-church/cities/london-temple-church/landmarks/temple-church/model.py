"""Temple Church, London: the Templars' Round of 1185 and the chancel of 1240.

+X runs along the church to the east end, with Church Court on the negative Y
side. The bearing, position and overall extent follow one generalized Ordnance
Survey building. The diameter of the Round and the vault height are published.
Everything else is an estimate from public photographs, by eye.
"""
from math import cos, pi, radians, sin

from art import ashlar, circle, glass, metal, pavers, shingle, standing_seam, warm

BATH = ashlar("d8bf90")              # honey-coloured refacing
TRIM = "e6d3ab"
SHADE = "a98f65"
WEATHER = "8b8171"                   # weathered buttress slopes and copings
RUBBLE = ashlar("a59a86")           # older ragstone on the north and west
PALE = ashlar("cbc8bf")              # bell turret and north vestry
TILE = shingle("8a7e6c")
LEAD = standing_seam("979b9b")
IRON = metal("2b2e30")
DOOR = "6f4426"
DARK = "2a2825"
PANE = glass("39434a")
LAMP = warm("39434a")                # the same glass by day, lit at night
GOLD = metal("c9a551")

WEST, EAST, SOUTH, NORTH = -5.2, 24.1, -10.4, 10.4
BAY = (EAST - WEST) / 5
AISLE = (NORTH - SOUTH) / 3
SILL, EAVE, RIDGE = 3.9, 12.2, 17.3

CX, R = -14.2, 9.9                   # the Round and its outer wall
AMBULATORY = 10.4
DRUM, BATTLE = 5.45, 16.4

VEST = (.95, NORTH, 12.1, 17.4)      # north vestry
VTOP = 11.2
TURRET = (-5.7, 10.0)
PORCH = -27.8                        # face of the west porch

PLACE = dict(
    name="Temple Church",
    at=[-0.11022348, 51.51324231],
    angle=6.4,
    group="attraction",
    view=[-3, 0, 6, 18.9, 60, 30],
    detail=60,
    replace=[
        [WEST, SOUTH - 1.2, EAST + 1.2, NORTH],
        [[CX + R * cos(radians(a)), R * sin(radians(a))] for a in range(0, 360, 30)],
        [VEST[0], VEST[1] - .5, VEST[2], VEST[3]],
        [TURRET[0] - 2, TURRET[1] - 4.3, TURRET[0] + 2, TURRET[1] + 2],
        [PORCH, -2.9, CX - R + .5, 2.9],
    ],
    lot=dict(
        surface="plaza",
        ground=[[-28.8, -3.9], [-24.6, -5.2], [-20.6, -9.6], [-14.2, -11.7], [-6.4, -11.7], [-6.4, -14.3],
                [26.2, -14.3], [26.2, 12.4], [13.2, 12.4], [13.2, 18.4], [-.1, 18.4], [-.1, 13.2],
                [-8.4, 13.2], [-9.6, 11.2], [-14.2, 11.2], [-20.6, 9.6], [-24.6, 5.2], [-28.8, 3.9]],
    ),
)


def polar(a, r):
    a = radians(a)
    return CX + r * cos(a), r * sin(a)


def tangent(m, a, r, half=2.):
    """A flat drawing plane touching the Round at angle a. Its middle is half."""
    x, y = polar(a, r)
    s, c = sin(radians(a)), cos(radians(a))
    return m.wall((x + half * s, y - half * c), (x - half * s, y + half * c))


def pointed(m, w, s, z, width, h, tint, out):
    """A two-centred Gothic arch over a plain opening."""
    n = 4 if m.detail else 2
    spring = z + h - .866 * width
    right = [(s - width / 2 + width * cos(pi / 3 * i / n), spring + width * sin(pi / 3 * i / n)) for i in range(n + 1)]
    left = [(2 * s - u, v) for u, v in right[-2::-1]]
    ring = [(s + width / 2, z)] + right + left
    foot = w.pt(s - width / 2, z, out)
    for a, b in zip(ring, ring[1:]):
        m.tri(foot, w.pt(*a, out), w.pt(*b, out), tint)


def lancets(m, w, s, z, tall, short, width=.98, gap=1.45, lit=False):
    """The stepped triple window that fills each chancel bay."""
    for i, h in ((-1, short), (1, short), (0, tall)):
        c = s + i * gap
        if m.detail:
            pointed(m, w, c, z - .05, width + .5, h + .35, TRIM, .05)
            pointed(m, w, c, z, width + .2, h + .14, SHADE, .085)
        pointed(m, w, c, z, width, h, LAMP if lit and i == 0 else PANE, .13)
        if m.detail:
            for k in range(1, 5):
                w.panel(c, z + h * k / 5.6, width, .05, IRON, .15)
            w.panel(c, z, .045, h * .97, IRON, .155)
            w.box(c, z - .22, width + .4, .34, .17, TRIM)


def round_window(m, w, z, width, h, lit=False):
    s, n = w.length / 2, 8 if m.detail else 4
    w.arch(s, z - .1, width + .5, h + .35, TRIM, .10, n)
    w.arch(s, z, width, h, LAMP if lit else PANE, .15, n)
    if m.detail:
        for k in range(1, 5):
            w.panel(s, z + h * k / 5.4, width, .05, IRON, .17)
        for u in (-width / 6, width / 6):
            w.panel(s + u, z, .04, h * .93, IRON, .175)


def buttress(m, w, s, width, steps, tint=BATH):
    """Extrude a stepped profile, given as (projection, height) from the ground."""
    for (d, z), (e, t) in zip(steps, steps[1:]):
        slope = abs(e - d) > .01
        shade = WEATHER if slope else tint
        a, b = s - width / 2, s + width / 2
        m.quad(w.pt(a, z, d), w.pt(b, z, d), w.pt(b, t, e), w.pt(a, t, e), shade)
        for u, turn in ((a, 1), (b, -1)):
            p = [w.pt(u, z, 0), w.pt(u, z, d), w.pt(u, t, e), w.pt(u, t, 0)]
            m.quad(*p[::turn], tint)


LARGE = [(1.45, 0), (1.45, 1.1), (1.25, 1.4), (1.25, 3.8), (.9, 4.5), (.9, 8.7), (.0, 10.4)]
SMALL = [(1.15, 0), (1.15, 3.4), (.75, 4.1), (.75, 6.2), (.0, 7.6)]


def corbels(m, w, z, step=.72):
    if not m.detail:
        return
    n = max(1, round(w.length / step))
    for i in range(n):
        s = w.length * (i + .5) / n
        a, b = s - .15, s + .15
        m.quad(w.pt(a, z, .02), w.pt(b, z, .02), w.pt(b, z + .3, .26), w.pt(a, z + .3, .26), SHADE)
        for u, turn in ((a, 1), (b, -1)):
            p = [w.pt(u, z, .02), w.pt(u, z + .3, .26), w.pt(u, z + .3, .02)]
            m.tri(*p[::turn], SHADE)


def side(m, y, a, b):
    """One long aisle wall between two points, ordered so that it faces out."""
    w = m.wall((a, y), (b, y))
    m.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, EAVE), w.pt(0, EAVE), BATH)
    mid = w.length / 2
    w.box(mid, 0, w.length, .5, 1.15, BATH)
    w.box(mid, SILL - .32, w.length, .32, .2, TRIM)
    w.box(mid, 11.05, w.length, .62, .22, TRIM)
    w.box(mid, EAVE - .22, w.length, .5, .24, TRIM)
    corbels(m, w, 10.75)
    return w


def chancel(m):
    south = side(m, SOUTH, WEST, EAST)
    for i in range(5):
        lancets(m, south, BAY * (i + .5), SILL + (1.2 if i == 0 else 0), 6.3 - (1.2 if i == 0 else 0),
                4.4 - (1.2 if i == 0 else 0), lit=i in (1, 3))
    for i in range(6):
        buttress(m, south, min(max(BAY * i, .62), south.length - .62), 1.2, LARGE)
    north = side(m, NORTH, EAST, WEST)
    for i in (0, 1, 4):
        lancets(m, north, BAY * (i + .5), SILL, 6.3, 4.4, lit=i == 1)
    for i in (0, 1):
        buttress(m, north, max(BAY * i, .62), 1.2, LARGE)
    buttress(m, north, BAY * 4 + .1, 1.0, LARGE)
    gables(m)


def gables(m):
    for i in range(3):
        a = SOUTH + AISLE * i
        c, b = a + AISLE / 2, a + AISLE
        # Slopes run between the two stone gable ends.
        m.quad((WEST + .3, a, EAVE - .1), (EAST - .3, a, EAVE - .1), (EAST - .3, c, RIDGE), (WEST + .3, c, RIDGE), TILE)
        m.quad((WEST + .3, c, RIDGE), (EAST - .3, c, RIDGE), (EAST - .3, b, EAVE - .1), (WEST + .3, b, EAVE - .1), TILE)
        m.beam((WEST + .3, c, RIDGE), (EAST - .3, c, RIDGE), .13, WEATHER, 4)
        for x, d in ((EAST, 1), (WEST, -1)):
            for face, turn in ((x, d), (x - d * .5, -d)):
                p = [(face, a, EAVE - .3), (face, b, EAVE - .3), (face, b, EAVE + .2), (face, c, RIDGE + .55), (face, a, EAVE + .2)]
                p = p[::turn]
                for j in range(1, 4):
                    m.tri(p[0], p[j], p[j + 1], BATH)
            for y in (a, b):
                q = [(x, y, EAVE + .2), (x, c, RIDGE + .55), (x - d * .5, c, RIDGE + .55), (x - d * .5, y, EAVE + .2)]
                m.quad(*q[::-d if y == a else d], TRIM)
            if m.detail:
                m.box(x - d * .25, c, RIDGE + .45, .5, .4, .5, TRIM)
        # Louvred lancet high in each east gable.
        w = m.wall((EAST, a), (EAST, b))
        pointed(m, w, AISLE / 2, 13.0, 1.1, 2.5, TRIM, .06)
        pointed(m, w, AISLE / 2, 13.1, .7, 2.1, DARK, .11)
        lancets(m, w, AISLE / 2, SILL + .5, 6.7, 4.9, 1.05, 1.5, lit=i == 1)
        if m.detail:
            for k in range(5):
                w.panel(AISLE / 2, 13.25 + k * .27, .68, .06, WEATHER, .13)
    m.quad((EAST, SOUTH, 0), (EAST, NORTH, 0), (EAST, NORTH, EAVE), (EAST, SOUTH, EAVE), BATH)
    m.quad((WEST, NORTH, 0), (WEST, SOUTH, 0), (WEST, SOUTH, EAVE), (WEST, NORTH, EAVE), BATH)
    w = m.wall((EAST, SOUTH), (EAST, NORTH))
    w.box(w.length / 2, 0, w.length, .5, 1.15, BATH)
    w.box(w.length / 2, SILL - .32, w.length, .32, .2, TRIM)
    for i in range(4):
        buttress(m, w, min(max(AISLE * i, .62), w.length - .62), 1.2, LARGE)


def rotunda(m):
    n = 40 if m.detail else 20
    ph = pi / n
    outer = circle(CX, 0, R, n, ph)
    # Honey-coloured refacing on the south, older ragstone to the north and west.
    for i, w in enumerate(m.walls(outer)):
        a = (360 * (i + 1) / n) % 360
        if a < 23 or a > 337:
            continue
        old = 40 < a < 198
        m.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, 8.3), w.pt(0, 8.3), RUBBLE if old else BATH)
        m.quad(w.pt(0, 8.3), w.pt(w.length, 8.3), w.pt(w.length, AMBULATORY), w.pt(0, AMBULATORY), BATH)
        corbels(m, w, 7.98, .78)
    def band(z, h, out):
        a, b = circle(CX, 0, R, n, ph), circle(CX, 0, R + out, n, ph)
        m.sides(b, z, b, z + h, TRIM)
        m.sides(b, z + h, a, z + h + .06, TRIM)
    band(3.55, .2, .13)
    band(8.28, .2, .3)
    band(AMBULATORY - .2, .22, .18)
    inner = circle(CX, 0, R - .55, n, ph)
    m.sides(outer, AMBULATORY + .04, inner, AMBULATORY + .05, TRIM)
    m.sides(inner, AMBULATORY + .05, inner, 9.8, BATH)
    # Lead roof of the ambulatory climbs to the drum.
    m.sides(inner, 9.8, circle(CX, 0, DRUM, n, ph), 11.3, LEAD)
    for a in (72, 108, 144, 216, 252, 288, 324):
        round_window(m, tangent(m, a, R), 4.15, 1.2, 3.55, lit=a in (108, 252))
    for a in (90, 126, 234, 270, 306):
        buttress(m, tangent(m, a, R - .05), 2, 1.15, SMALL, RUBBLE if a < 180 else BATH)
    if m.detail:
        for a in (99, 135, 225, 261, 297):       # rainwater pipes
            x, y = polar(a, R + .14)
            m.beam((x, y, .1), (x, y, 7.9), .08, IRON, 4)
    clerestory(m)


def clerestory(m):
    n = 36 if m.detail else 18              # faces centred on every window
    ph = pi / n
    ring = circle(CX, 0, DRUM, n, ph)
    m.sides(ring, 11.2, ring, 15.55, BATH)
    if m.detail:
        for w in m.walls(ring):
            corbels(m, w, 13.98, .55)
    lip = circle(CX, 0, DRUM + .28, n, ph)
    m.sides(ring, 14.2, lip, 14.28, TRIM)
    m.sides(lip, 14.28, lip, 14.45, TRIM)
    m.sides(lip, 14.45, circle(CX, 0, DRUM + .12, n, ph), 14.6, TRIM)
    wall = circle(CX, 0, DRUM + .12, n, ph)
    back = circle(CX, 0, DRUM - .4, n, ph)
    m.sides(wall, 14.6, wall, 15.6, BATH)
    m.sides(wall, 15.6, back, 15.6, TRIM)
    m.sides(back, 15.6, back, 14.9, BATH)
    # Sixteen merlons at both levels keep the battlemented roofline.
    for i in range(16):
        a = 360 * i / 16
        x, y = polar(a, DRUM - .14)
        m.box(x, y, 15.6, .52, 1.28, BATTLE - 15.6, BATH, radians(a), top=TRIM, bottom=False)
    m.column(CX, 0, 14.9, DRUM - .4, 1.0, LEAD, n, .15, phase=ph)
    for a in range(0, 360, 60):
        round_window(m, tangent(m, a, DRUM), 11.75, 1.0, 1.95, lit=a in (240, 60))
    for a in range(30, 360, 60):
        w = tangent(m, a, DRUM)
        w.box(2, 11.2, .6, .4, 2.75, BATH)
    # Gilded weathervane.
    m.beam((CX, 0, 15.8), (CX, 0, 19.4), .07, IRON, 5, .04)
    for dx, dy in ((.7, 0), (0, .7)):
        m.beam((CX - dx, -dy, 18.1), (CX + dx, dy, 18.1), .035, IRON, 4)
    for y, turn in ((-.03, 1), (.03, -1)):
        p = [(CX - .75, y, 18.72), (CX + .55, y, 18.8), (CX + .55, y, 19.05), (CX - .75, y, 19.2)]
        m.quad(*p[::turn], GOLD)


def south_porch(m):
    x, y = WEST + BAY / 2 + .1, SOUTH
    front = y - 2.7
    low, mid, top = 3.1, 4.15, 4.8
    # Stepped front: a tall centre between two lower shoulders.
    m.box(x, (y + front) / 2, 0, 3.3, y - front, top, BATH, top=LEAD, bottom=False)
    for d in (-1, 1):
        m.box(x + d * 2.15, (y + front) / 2 + .1, 0, 1.0, y - front - .2, mid, BATH, top=LEAD, bottom=False)
        m.box(x + d * 2.95, (y + front) / 2 + .2, 0, .6, y - front - .4, low, BATH, top=TRIM, bottom=False)
        m.box(x + d * 2.15, front + .2, mid, 1.1, .5, .18, TRIM)
    m.box(x, front + .1, top, 3.5, .55, .2, TRIM)
    w = m.wall((x - 3, front), (x + 3, front))
    k = 8 if m.detail else 4
    w.arch(3, 0, 2.5, 3.35, TRIM, .05, k)
    w.arch(3, 0, 2.05, 3.08, SHADE, .09, k)
    w.arch(3, 0, 1.75, 2.9, DOOR, .12, k)
    w.panel(3.42, 0, .75, 2.2, DARK, .15)
    if m.detail:
        for d in (-1, 1):
            w.panel(3 + d * 2.12, 1.45, .26, .95, DARK, .03)
        w.box(3, 3.75, .1, .5, .1, IRON, .3)
    m.box(x, front - .5, 3.62, .34, .34, .55, warm("efd9a5"), bottom=True)
    m.light(x, front - .9, 3.2, 5, "ffc987")


def west_porch(m):
    a, b, half = PORCH, CX - R + .5, 2.75
    eave, ridge = 4.3, 6.3
    for y, d in ((-half, 1), (half, -1)):
        p = [(a, y, 0), (b, y, 0), (b, y, eave), (a, y, eave)]
        m.quad(*p[::d], RUBBLE)
        q = [(a - .15, y - d * .15, eave - .1), (b, y - d * .15, eave - .1), (b, 0, ridge), (a - .15, 0, ridge)]
        m.quad(*q[::d], LEAD)
        w = m.wall((a, y) if d > 0 else (b, y), (b, y) if d > 0 else (a, y))
        pointed(m, w, w.length / 2, .5, 2.5, 3.4, TRIM, .05)
        pointed(m, w, w.length / 2, .5, 2.05, 3.1, DARK, .1)
    w = m.wall((a, half), (a, -half))
    m.quad(w.pt(0, 0), w.pt(2 * half, 0), w.pt(2 * half, eave), w.pt(0, eave), RUBBLE)
    m.tri(w.pt(0, eave), w.pt(2 * half, eave), w.pt(half, ridge), RUBBLE)
    pointed(m, w, half, 0, 3.4, 4.7, TRIM, .06)
    pointed(m, w, half, 0, 2.8, 4.3, SHADE, .1)
    # The carved Norman doorway shows through the arch.
    n = 8 if m.detail else 4
    w.arch(half, 0, 2.1, 3.4, DARK, .14, n)
    w.arch(half, 0, 1.5, 2.9, DOOR, .17, n)
    for s, t in ((-.1, half), (2 * half + .1, half)):
        m.beam(w.pt(s, eave, .06), w.pt(t, ridge + .06, .06), .16, TRIM, 4)
    for s in (.35, 2 * half - .35):
        buttress(m, w, s, .7, [(.6, 0), (.6, 2.6), (0, 3.9)], RUBBLE)


def vestry(m):
    a, s, b, n = VEST
    for p, q in (((b, s), (b, n)), ((b, n), (a, n)), ((a, n), (a, s))):
        w = m.wall(p, q)
        L = w.length
        m.quad(w.pt(0, 0), w.pt(L, 0), w.pt(L, VTOP), w.pt(0, VTOP), RUBBLE)
        w.box(L / 2, 0, L, .3, 2.6, PALE)
        w.box(L / 2, VTOP - 1.0, L, .16, .85, PALE)
        w.box(L / 2, VTOP - .15, L + .2, .4, .28, TRIM)
        for e in (.45, L - .45):
            w.box(e, 2.6, .9, .2, VTOP - 3.6, PALE)
        for c in ([L / 2] if L < 8 else [L * .22, L * .5, L * .78]):
            pointed(m, w, c, 5.0, .85, 2.3, PALE, .05)
            pointed(m, w, c, 5.15, .4, 1.9, PANE, .1)
            w.panel(c, .8, 1.5, 1.2, PANE, .18)
            if m.detail:
                for u in (-.38, 0, .38):
                    w.panel(c + u, .8, .06, 1.2, TRIM, .2)
                w.panel(c, 1.37, 1.5, .06, TRIM, .205)
    m.quad((a, s, VTOP - .1), (b, s, VTOP - .1), (b, n, VTOP - .1), (a, n, VTOP - .1), LEAD)


def turret(m):
    """The white stone bell turret between the Round and the chancel."""
    x, y = TURRET
    ph = pi / 8
    m.box(x, y, 0, 3.7, 3.7, 3.4, PALE, bottom=False)
    m.box(x, y, 3.4, 3.85, 3.85, .18, TRIM)
    # A short stone link closes the corner against the Round and the chancel.
    m.box(x - .55, y - 2.9, 0, 2.1, 2.8, 9.6, PALE, top=LEAD, bottom=False)
    base, shaft = circle(x, y, 2.0, 8, ph), circle(x, y, 1.6, 8, ph)
    m.prism(base, 3.5, 5.6, PALE)
    m.sides(base, 5.6, shaft, 6.7, WEATHER)
    m.prism(shaft, 6.6, 14.2, PALE, cap=False)
    belfry = circle(x, y, 1.33, 8, ph)
    m.prism(circle(x, y, 1.72, 8, ph), 13.9, 14.55, PALE, roof=belfry)
    m.sides(belfry, 14.5, belfry, 17.2, PALE)
    for w in m.walls(belfry):
        s = w.length / 2
        if m.detail:
            pointed(m, w, s, 14.75, .74, 2.15, TRIM, .04)
        pointed(m, w, s, 14.8, .52, 1.9, DARK, .08)
        if m.detail:
            for k in range(5):
                w.panel(s, 14.95 + k * .28, .5, .06, WEATHER, .1)
    m.prism(circle(x, y, 1.5, 8, ph), 17.2, 17.35, TRIM, bottom=True)
    m.column(x, y, 17.35, 1.47, 2.2, PALE, 8, .1, phase=ph)
    m.dome(x, y, 19.5, .17, .25, TRIM, 6, 2)
    if m.detail:
        for a in (45, 225):
            w = m.walls(shaft)[(a // 45) % 8]
            for z in (7.4, 10.6):
                pointed(m, w, w.length / 2, z, .4, 1.5, PANE, .06)


def court(m):
    """Stone kerb along the foot of the south wall, with its benches."""
    paving = pavers("b9ae9b")
    m.box((WEST + 5.9 + EAST) / 2, SOUTH - 1.55, 0, EAST - WEST - 5.9, 2.9, .12, paving, bottom=False)
    if m.detail:
        for i in range(1, 5):
            c = WEST + BAY * (i + .5)
            m.box(c, SOUTH - 1.0, .5, 2.0, .5, .12, TRIM)
            for d in (-.7, .7):
                m.box(c + d, SOUTH - 1.0, .12, .2, .4, .38, TRIM, bottom=False)


def build(m):
    chancel(m)
    rotunda(m)
    south_porch(m)
    west_porch(m)
    vestry(m)
    turret(m)
    court(m)
