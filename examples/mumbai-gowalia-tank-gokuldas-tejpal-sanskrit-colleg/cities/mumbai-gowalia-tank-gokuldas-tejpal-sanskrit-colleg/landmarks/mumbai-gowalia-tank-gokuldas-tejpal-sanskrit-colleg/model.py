"""Gokuldas Tejpal Hall, 1883, first home of the Sanskrit college.

A ground-storey hall on a stone plinth, with a three-arch verandah towards
Tejpal Road and August Kranti Maidan on the negative Y side. Positive X is
roughly north. The 1960s auditorium stands on the negative X side.
Plan extent is an approximate machine outline. Heights are estimates.
"""
from math import cos, pi, sin

from art import ashlar, clay, glass, leaf, metal, pavers, warm

PLACE = dict(
    name="Gokuldas Tejpal Hall",
    at=[72.80911131, 18.96314148],
    angle=67.2,
    group="attraction",
    view=[0, -3, 3.8, 20.2, 63, -91],
    detail=60,
    replace=[[-6.7, -12.6, 6.7, 12.6]],
    lot=dict(ground=[[-7.7, -16.0], [7.0, -16.0], [8.0, -13.0], [8.0, 12.9], [7.0, 13.9], [-7.7, 13.9]], surface="plaza"),
)

OCHRE = "dfb784"
SHADE = "c99f6d"
INNER = "d9ab72"
TRIM = "ecd0a4"
PLINTH = "cba377"
STONE = ashlar("cfc2ae")
MARBLE = "e6e2da"
PAVING = "b9b0a2"                  # verandah marble, toned for its shade
TIMBER = "4b372c"
SOFFIT = "5b4436"
DOOR = "5a3429"
IRON = metal("24262a")
TILE = clay("9a5a42")
RIDGE = clay("85492f")
PANE = glass("39464c")
DARK = "38302b"
LAMP = warm("4a4238")
BLUE = "2f5f8c"
LEAF = leaf("4f7440")
FERN = leaf("6d8a45")

W, E = 6.4, 6.4                    # half width of the walls
FRONT, BACK = -12.3, 12.3
FLOOR = 1.7                        # verandah and hall floor
TOP = 7.1                          # wall head under the eaves
EAVE_X, EAVE_Y = 7.0, 13.0         # roof edge
EAVE, RISE = 6.85, 3.55
PORCH = 2.45                       # verandah depth, 8 ft in the inventory
BAYS = (-4.1, 0, 4.1)
SPRING = FLOOR + 2.45
RADIUS = 1.5
HALL = FRONT + PORCH + .4          # inner wall with the three doorways


def arcade(m, w, centres, z0, z1, thick=.4, r=RADIUS, spring=SPRING):
    """A real opening for each arch, with its jambs and curved underside."""
    n = 12 if m.detail else 6
    cuts = [0] + [e for s in centres for e in (s - r, s + r)] + [w.length]
    for a, b in zip(cuts[::2], cuts[1::2]):
        m.quad(w.pt(a, z0), w.pt(b, z0), w.pt(b, z1), w.pt(a, z1), OCHRE)
    for s in centres:
        arc = [(s + r * cos(pi * i / n), spring + r * sin(pi * i / n)) for i in range(n + 1)]
        for (a, za), (b, zb) in zip(arc, arc[1:]):
            m.quad(w.pt(b, zb), w.pt(a, za), w.pt(a, z1), w.pt(b, z1), OCHRE)
            m.quad(w.pt(a, za), w.pt(b, zb), w.pt(b, zb, -thick), w.pt(a, za, -thick), SHADE)
        for side in (-1, 1):
            e = s + side * r
            p = [w.pt(e, z0), w.pt(e, z0, -thick), w.pt(e, spring, -thick), w.pt(e, spring)]
            m.quad(*(p if side < 0 else p[::-1]), SHADE)


def capitals(m, w, centres):
    """Stepped impost mouldings on the piers between the arches."""
    cuts = [0] + [e for s in centres for e in (s - RADIUS, s + RADIUS)] + [w.length]
    for a, b in zip(cuts[::2], cuts[1::2]):
        if b - a < .2:
            continue
        w.box((a + b) / 2, SPRING - .3, b - a + .14, .16, .14, TRIM, .04)
        w.box((a + b) / 2, SPRING - .16, b - a + .24, .26, .16, TRIM, .04)


def jali(m, w, s, z=TOP - 1.5, width=1.15, height=.5):
    """A pierced concrete ventilator set high in the wall."""
    w.panel(s, z, width, height, DARK, .03)
    if m.detail:
        w.panel(s, z + height / 2 - .03, width, .06, SHADE, .05)
        for i in range(1, 5):
            w.panel(s - width / 2 + width * i / 5, z, .07, height, SHADE, .05)


def arched_window(m, w, s, lit=False, width=1.35, height=2.35, sill=FLOOR + .75):
    n = 8 if m.detail else 4
    if m.detail:
        w.arch(s, sill - .09, width + .24, height + .2, TIMBER, .03, n)
    w.arch(s, sill, width, height, LAMP if lit else PANE, .06, n)
    if m.detail:
        spring = height - width / 2
        w.panel(s, sill, .08, spring, TIMBER, .09)
        w.panel(s, sill + spring - .05, width, .1, TIMBER, .09)
        w.panel(s, sill + spring * .5, width, .05, TIMBER, .09)
        for i in (1, 2, 3):
            a = pi * i / 4
            m.beam(w.pt(s, sill + spring, .1),
                   w.pt(s + .6 * cos(a), sill + spring + .6 * sin(a), .1), .025, TIMBER, 3)
        w.box(s, sill - .2, width + .4, .2, .12, TRIM, .08)


def doorway(m, w, s, lit=False, width=2.15, height=3.35):
    """Paneled timber doors below a fanlight with a lattice."""
    n = 10 if m.detail else 5
    spring = height - width / 2
    w.arch(s, FLOOR, width + .24, height + .12, DOOR, .02, n)
    w.arch(s, FLOOR, width, height, LAMP if lit else PANE, .05, n)
    for side in (-1, 1):
        w.panel(s + side * width / 4, FLOOR, width / 2 - .06, 1.05, DOOR, .08)
    if m.detail:
        w.panel(s, FLOOR, .12, spring, DOOR, .1)
        w.panel(s, FLOOR + spring - .06, width, .12, DOOR, .1)
        for i in range(-2, 3):
            x = i * .38
            reach = (max(0, (width / 2) ** 2 - x * x)) ** .5
            w.panel(s + x, FLOOR + spring, .035, reach, DOOR, .1)
        for side in (-1, 1):
            w.panel(s + side * width / 2 * .96, FLOOR, .08, spring, DOOR, .1)


def railing(m, a, b, z, posts=True):
    if not m.detail:
        m.beam((*a, z + .85), (*b, z + .85), .035, IRON, 3)
        return
    length = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** .5
    for h in (.12, .85):
        m.beam((*a, z + h), (*b, z + h), .025, IRON, 3)
    n = max(2, round(length / .3))
    for i in range(1, n):
        x, y = a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n
        m.beam((x, y, z + .1), (x, y, z + .98), .016, IRON, 3)
    if posts:
        for x, y in (a, b):
            m.column(x, y, z, .06, 1.05, TIMBER, 6)
            m.column(x, y, z + 1.05, .085, .16, TIMBER, 6, upper=.02)


def roof(m):
    """Hipped Mangalore tile roof with deep eaves on timber brackets."""
    hip = EAVE_X
    a = [(-EAVE_X, -EAVE_Y), (EAVE_X, -EAVE_Y), (EAVE_X, EAVE_Y), (-EAVE_X, EAVE_Y)]
    s, n = (0, -EAVE_Y + hip), (0, EAVE_Y - hip)
    low, high = EAVE + .16, EAVE + .16 + RISE
    c = [(*p, low) for p in a]
    s, n = (*s, high), (*n, high)
    m.tri(c[0], c[1], s, TILE)
    m.quad(c[1], c[2], n, s, TILE)
    m.tri(c[2], c[3], n, TILE)
    m.quad(c[3], c[0], s, n, TILE)
    m.sides(a, EAVE - .02, a, low, TIMBER)
    inner = [(-W, FRONT), (E, FRONT), (E, BACK), (-W, BACK)]
    for i in range(4):
        j = (i + 1) % 4
        m.quad((*inner[i], TOP), (*inner[j], TOP), (*a[j], EAVE), (*a[i], EAVE), SOFFIT)
    r = .11 if m.detail else .14
    k = 5 if m.detail else 3
    m.beam(s, n, r, RIDGE, k)
    for p, q in ((c[0], s), (c[1], s), (c[2], n), (c[3], n)):
        m.beam(p, q, r * .85, RIDGE, k)


def brackets(m, w, n):
    if not m.detail:
        return
    for i in range(n):
        s = .25 + (w.length - .5) * i / (n - 1)
        m.beam(w.pt(s, TOP - .85, .04), w.pt(s, EAVE - .02, .52), .055, TIMBER, 4)


def front(m):
    w = m.wall((-W, FRONT), (E, FRONT))
    s = [x + W for x in BAYS]
    arcade(m, w, s, FLOOR, TOP)
    capitals(m, w, s)
    w.box(W, SPRING + RADIUS + .32, 2 * W + .1, .14, .12, TRIM, .02)
    w.panel(W, TOP - .72, 3.3, .46, "a9b9c4", .05)          # blank name board
    if m.detail:
        for x in (s[0], s[2]):
            w.panel(x, TOP - .68, 1.5, .36, "c7c3b6", .05)  # blank side boards
    brackets(m, w, 9)
    # The bust is left out. Its plain marble pedestal stays in the middle bay.
    m.box(0, FRONT + .35, FLOOR, .46, .46, .12, MARBLE)
    m.box(0, FRONT + .35, FLOOR + .12, .34, .34, 1.05, MARBLE)
    for x in BAYS[:2]:
        if x:
            railing(m, (x - RADIUS + .1, FRONT + .2), (x + RADIUS - .1, FRONT + .2), FLOOR)
        else:
            for side in (-1, 1):
                railing(m, (side * .38, FRONT + .2), (side * (RADIUS - .1), FRONT + .2), FLOOR)


def verandah(m):
    y0, y1 = FRONT, HALL
    m.quad((-W, y0, FLOOR), (E, y0, FLOOR), (E, y1, FLOOR), (-W, y1, FLOOR), PAVING)
    ceiling = TOP - .85
    m.quad((-W, y0, ceiling), (-W, y1, ceiling), (E, y1, ceiling), (E, y0, ceiling), "eee6d6")
    w = m.wall((-W, y1), (E, y1))
    w.panel(W, FLOOR, 2 * W, ceiling - FLOOR, INNER, 0)
    w.panel(W, FLOOR, 2 * W, .5, "4a4643", .012)            # dark granite dado
    for i, x in enumerate(BAYS):
        doorway(m, w, x + W, lit=i == 1)
    side = m.wall((-W + .02, y1), (-W + .02, y0))
    m.quad(side.pt(0, FLOOR, -.02), side.pt(0, ceiling, -.02),
           side.pt(y1 - y0, ceiling, -.02), side.pt(y1 - y0, FLOOR, -.02), INNER)
    m.light(0, y0 + 1.3, FLOOR + 1.9, 3.0, "ffc987")


def north(m):
    w = m.wall((E, FRONT), (E, BACK))
    # The first opening is the side arch of the verandah.
    arch = 1.4
    r = 1.05
    end = HALL - FRONT
    n = 10 if m.detail else 5
    spring = FLOOR + 2.7
    m.quad(w.pt(0, FLOOR), w.pt(arch - r, FLOOR), w.pt(arch - r, TOP), w.pt(0, TOP), OCHRE)
    m.quad(w.pt(arch + r, FLOOR), w.pt(w.length, FLOOR), w.pt(w.length, TOP), w.pt(arch + r, TOP), OCHRE)
    arc = [(arch + r * cos(pi * i / n), spring + r * sin(pi * i / n)) for i in range(n + 1)]
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.quad(w.pt(b, zb), w.pt(a, za), w.pt(a, TOP), w.pt(b, TOP), OCHRE)
        m.quad(w.pt(a, za), w.pt(b, zb), w.pt(b, zb, -.4), w.pt(a, za, -.4), SHADE)
    for sgn in (-1, 1):
        e = arch + sgn * r
        p = [w.pt(e, FLOOR), w.pt(e, FLOOR, -.4), w.pt(e, spring, -.4), w.pt(e, spring)]
        m.quad(*(p if sgn < 0 else p[::-1]), SHADE)
    railing(m, w.xy(arch - r + .08, -.2), w.xy(arch + r - .08, -.2), FLOOR)
    step = (w.length - end - .9) / 7
    for i in range(7):
        s = end + .7 + step * (i + .5)
        jali(m, w, s)
        if i:
            arched_window(m, w, s, lit=i in (2, 5))
    w.box((w.length + end) / 2, FLOOR - .02, w.length - end, .14, .14, TRIM, .02)
    brackets(m, w, 17)


def plain_sides(m):
    """The auditorium side holds services. The rear opens to the courtyard."""
    w = m.wall((-W, BACK), (-W, FRONT))
    w.panel(w.length / 2, 0, w.length, TOP, OCHRE, 0)
    for i in range(6):
        s = 1.9 + i * 3.3
        jali(m, w, s)
        if i in (1, 2, 4):
            w.panel(s, FLOOR + 1.1, 1.0, 1.25, LAMP if i == 2 else PANE, .05)
            if m.detail:
                w.panel(s, FLOOR + 1.1, .07, 1.25, TIMBER, .08)
                w.box(s, FLOOR + .98, 1.25, .16, .1, TRIM, .06)
    brackets(m, w, 17)
    w = m.wall((E, BACK), (-W, BACK))
    w.panel(W, 0, 2 * W, TOP, OCHRE, 0)
    for i, s in enumerate((2.3, 2 * W - 2.3)):
        jali(m, w, s)
        arched_window(m, w, s, lit=i == 0)
    doorway(m, w, W)
    for i in range(6):                                      # steps to the courtyard
        m.box(0, BACK + .2 + .13 * (5 - i), 0, 2.7, .4 + .26 * (5 - i), FLOOR * (i + 1) / 6, STONE, bottom=False)
    brackets(m, w, 9)


def base(m):
    """Plinth, front terrace, retaining wall and the double flight of steps."""
    m.quad((-W, FRONT, 1.0), (E, FRONT, 1.0), (E, FRONT, FLOOR), (-W, FRONT, FLOOR), "4f4c49")
    # Paved terrace below the verandah.
    y = FRONT - 1.75
    m.box((-W + 5.5) / 2, (FRONT + y) / 2, 0, W + 5.5, FRONT - y, 1.0, PLINTH, top=pavers("a59d92"), bottom=False)
    w = m.wall((-W, y), (E, y))
    w.box(2.5, .92, 5.0, .22, .14, TRIM, .02)
    w.panel(4.1, .2, 1.35, .62, BLUE, .03)                  # blank plaque in a blue frame
    w.panel(4.1, .27, 1.19, .48, MARBLE, .05)
    # Retaining wall and planted terrace along the north side.
    m.box(E + .7, .3, 0, 1.4, BACK - FRONT + .3, 1.5, PLINTH, top="8b7a5e", bottom=False)
    r = m.wall((E + 1.4, FRONT + .15), (E + 1.4, BACK + .45))
    r.box(r.length / 2, 1.45, r.length, .3, .2, TRIM, -.05)
    for i in range(9 if m.detail else 5):
        t = (i + .5) / (9 if m.detail else 5)
        s = 1.6 + t * (BACK - FRONT - 2.4)
        size = .42 + .1 * sin(i * 2.3)
        m.ellipsoid(E + .75, FRONT + s, 1.5, .42, .75 if m.detail else 1.1, .5 + size, FERN if i % 2 else LEAF, 6, 4)
    # Upper flight, from the terrace into the north bay.
    x = BAYS[2]
    for i in range(3):
        m.box(x, FRONT - .15 - .15 * (2 - i), 1.0, 2.7, .3 + .3 * (2 - i), .7 * (i + 1) / 3, STONE, bottom=False)
    # Lower flight rises along the terrace wall to a landing.
    y1 = y - 1.5
    m.box(4.75, (y + y1) / 2, 0, 1.5, 1.5, 1.0, PLINTH, top=STONE, bottom=False)
    n = 6
    for i in range(n - 1):
        h = 1.0 * (i + 1) / n
        a = 4.0 - .34 * (n - 1 - i)
        m.box(a + .17, (y + y1) / 2, 0, .34, 1.5, h, STONE, bottom=False)
    if m.detail:
        path = [(2.35, y1 + .06, .95), (4.0, y1 + .06, 1.85), (5.45, y1 + .06, 1.85)]
        m.rail(path, .03, "b5322b", 4)
        for px, py, pz in path:
            m.beam((px, py, pz - .87 if px > 3 else 0), (px, py, pz), .028, "b5322b", 4)
    m.box(5.44, (y + y1) / 2, 1.0, .12, 1.5, .8, PLINTH, bottom=False)


def grounds(m):
    m.box(-.35, -14.1, 0, 14.7, 3.8, .05, pavers("8f8a83"), bottom=False)
    m.box(-7.15, .2, 0, 1.3, 25.0, .05, pavers("8f8a83"), bottom=False)
    m.box(-1.55, 13.0, 0, 12.3, 1.6, .05, pavers("a39a8d"), bottom=False)
    # Planting bed under the plaque.
    m.box(-2.6, -14.75, 0, 7.0, 1.2, .13, "6d5a45", bottom=False)
    beds = [(-5.4, .75), (-4.4, .5), (-3.2, .42), (-1.0, .7), (.2, .6)]
    for i, (x, h) in enumerate(beds):
        if m.detail or i % 2 == 0:
            m.ellipsoid(x, -14.75, .1, .6, .48, h, FERN if i % 2 else LEAF, 7, 4)
    m.tree(-5.6, -14.9, .1, 8.2)


def build(m):
    base(m)
    front(m)
    verandah(m)
    north(m)
    plain_sides(m)
    roof(m)
    grounds(m)
