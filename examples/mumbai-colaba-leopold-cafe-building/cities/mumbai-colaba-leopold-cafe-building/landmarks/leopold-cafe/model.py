"""Leopold Cafe, in Rustom Manzil on Colaba Causeway, Mumbai.

Local -Y faces the Causeway and local -X faces Nawroji Furdunji Street.
Plan extents follow one Open Buildings outline. Heights, bays and the roof
are estimated by eye from public photographs. All signs are left blank.
"""
from math import cos, pi, sin, tau

from art import ashlar, clay, glass, metal, pavers, warm, washed

PLACE = dict(
    name="Leopold Cafe",
    at=[72.83181239, 18.92272641],
    angle=-111.374,
    group="attraction",
    view=[0, -3, 7, 20.6, 66, 92],
    detail=58,
    replace=[[-8.2, -13.3, 8.2, 13.3]],
    lot=dict(ground=[-8.6, -13.75, 8.6, 13.7], surface="plaza"),
)

PLASTER = "e8dcbd"
GROOVE = "c6b897"
TRIM = "f2e9d2"
STONE = ashlar("77777a")
PLINTH = ashlar("8b7560")
TILE = clay("7c5547")
SOFFIT = "6d5a4a"
TIMBER = "71402f"
SHUTTER = "293347"
IRON = metal("25272b")
RED = washed("a72f36")
CREAM = "e5dcc0"
PANE = glass("35414c")
LAMP = warm("4a4a46")
DARK = "33302e"
SHOP = warm("c79a62")

HALF = 7.9                        # main walls, under the eaves
FRONT, BACK = -10.3, 12.9
OUT = 8.4                         # arcade
STREET = -13.45
SOFFIT_Z, DECK = 3.45, 5.65
COURSE = 9.3
EAVE, RIDGE = 12.6, 15.7
BAYS = [-6.3, -3.2, 0, 3.2, 6.3]
PIERS = [-8.05, -5.9, -2.4, 1.1, 4.6, 8.05]


def surround(m, w, s, z, width, h, tint, trim=.16):
    """A raised round-headed band, drawn as one ring of quads."""
    n = 12 if m.detail else 6
    r, top = width / 2, z + h - width / 2
    inner = [(s + r, z)] + [(s + r * cos(pi * i / n), top + r * sin(pi * i / n)) for i in range(n + 1)] + [(s - r, z)]
    q = r + trim
    outer = [(s + q, z)] + [(s + q * cos(pi * i / n), top + q * sin(pi * i / n)) for i in range(n + 1)] + [(s - q, z)]
    for i in range(len(inner) - 1):
        m.quad(*[w.pt(u, v, .09) for u, v in (inner[i], outer[i], outer[i + 1], inner[i + 1])], tint)


def arched(m, w, s, z, width, h, lit=False, leaves=None, trim=TRIM):
    w.arch(s, z, width, h, LAMP if lit else PANE, .06, 12 if m.detail else 6)
    surround(m, w, s, z, width, h, trim)
    if m.detail:
        spring = z + h - width / 2
        for u in ([-width / 6, width / 6] if width > 2 else [0]):
            w.panel(s + u, z, .08, spring - z, TIMBER, .1)
        w.panel(s, spring - .05, width, .1, TIMBER, .105)
    if leaves:
        for side in (-1, 1):
            c = s + side * (width * .75 + .2)
            w.box(c, z + .05, width * .48, .07, h - width * .45, leaves, .14)


def sash(m, w, s, z, width, h, lit=False):
    w.panel(s, z - .09, width + .22, h + .18, TIMBER, .045)
    w.panel(s, z, width, h, LAMP if lit else PANE, .075)
    if m.detail:
        w.panel(s, z, .08, h, TIMBER, .1)
        w.panel(s, z + h * .68, width, .08, TIMBER, .105)
        w.box(s, z - .2, width + .4, .24, .11, TRIM, .1)


def shell(m):
    ring = [(-HALF, FRONT), (HALF, FRONT), (HALF, BACK), (-HALF, BACK)]
    m.prism(ring, .06, EAVE, PLASTER, cap=False)
    # A low hipped roof with a deep eave on every side.
    e, y0, y1 = HALF + .55, FRONT - .6, BACK + .6
    m.box(0, (y0 + y1) / 2, EAVE - .02, 2 * e, y1 - y0, .16, SOFFIT, top=False)
    z = EAVE + .14
    a, b, c, d = (-e, y0, z), (e, y0, z), (e, y1, z), (-e, y1, z)
    p, q = (0, y0 + e, RIDGE), (0, y1 - e, RIDGE)
    m.tri(a, b, p, TILE)
    m.quad(b, c, q, p, TILE)
    m.tri(c, d, q, TILE)
    m.quad(d, a, p, q, TILE)
    r = .13 if m.detail else .11
    n = 5 if m.detail else 3
    for u, v in ((p, q), (a, p), (b, p), (c, q), (d, q)):
        m.beam(u, v, r, clay("674539"), n)
    if m.detail:
        for x in range(-7, 8, 2):
            m.box(x, FRONT - .28, EAVE - .2, .12, .5, .18, SOFFIT, top=False)
        for i in range(12):
            y = FRONT + 1 + i * 1.95
            for side in (-1, 1):
                m.box(side * (HALF + .26), y, EAVE - .2, .46, .12, .18, SOFFIT, top=False)


def bands(m, w):
    w.box(w.length / 2, COURSE, w.length + .1, .16, .2, TRIM, .06)
    if not m.detail:
        return
    w.box(w.length / 2, COURSE - .16, w.length + .04, .08, .08, TRIM, .03)
    for z in (9.95, 10.5, 11.05, 11.6):
        w.panel(w.length / 2, z, w.length, .045, GROOVE, .02)


def causeway(m):
    w = m.wall((-HALF, FRONT), (HALF, FRONT))
    bands(m, w)
    for i, x in enumerate(BAYS):
        s = x + HALF
        narrow = i in (0, 4)
        arched(m, w, s, DECK, 1.25 if narrow else 2.3, 2.55 if narrow else 2.85,
               lit=i in (1, 2), trim=TRIM)
        if narrow and m.detail:
            for side in (-1, 1):
                m.box(x + side * .72, FRONT - .32, DECK, .06, .55, 2.0, TIMBER)
        sash(m, w, s, 9.72, 1.15, 1.65, lit=i == 3)
        if m.detail and 0 < i < 4:          # shallow relief arches under the eave
            arc = [w.pt(s + 1.35 * cos(pi * j / 10), 11.62 + .72 * sin(pi * j / 10), .03) for j in range(11)]
            for u, v in zip(arc, arc[1:]):
                m.beam(u, v, .045, TRIM, 4)


def side_streets(m):
    # Nawroji Furdunji Street, seen in photos near the corner only.
    w = m.wall((-HALF, BACK), (-HALF, FRONT))
    bands(m, w)
    w.panel(w.length / 2, .06, w.length, .95, PLINTH, .03)
    lit1, lit2 = (1, 4), (2,)
    for i in range(6):
        s = 2.0 + i * 3.84
        arched(m, w, s, 1.01, 1.5, 2.75, lit=i in (3, 5), leaves=SHUTTER)
        sash(m, w, s, 5.9, 1.15, 1.95, lit=i in lit1)
        sash(m, w, s, 9.72, 1.15, 1.65, lit=i in lit2)
    # The narrow south passage and the rear are plain.
    w = m.wall((HALF, FRONT), (HALF, BACK))
    bands(m, w)
    for i in range(5):
        s = 2.4 + i * 4.6
        sash(m, w, s, 5.9, 1.1, 1.8, lit=i == 1)
        sash(m, w, s, 9.72, 1.1, 1.65, lit=i == 3)
        if m.detail and i in (0, 2, 3):
            w.box(s + 1.35, 6.1, .85, .4, .6, "c9c7bd", .22)
    if m.detail:
        for s in (.5, 13.9):
            m.beam(w.pt(s, .1, .12), w.pt(s, EAVE, .12), .06, "d5cfbd", 5)
    w = m.wall((HALF, BACK), (-HALF, BACK))
    bands(m, w)
    w.panel(4.2, .06, 1.3, 2.3, TIMBER, .05)
    for i in range(4):
        s = 2.2 + i * 3.8
        sash(m, w, s, 5.9, 1.1, 1.8, lit=i == 2)
        sash(m, w, s, 9.72, 1.1, 1.65, lit=i == 0)


def arcade(m):
    depth = FRONT - STREET
    mid = (FRONT + STREET) / 2
    m.box(0, mid, .06, 2 * OUT, depth, .1, pavers("8f8880"), bottom=False)
    for x in PIERS:
        m.box(x, STREET + .36, .16, .68, .68, SOFFIT_Z - .16, STONE, top=False, bottom=False)
    m.box(0, mid, SOFFIT_Z, 2 * OUT, depth, DECK - SOFFIT_Z, STONE, top="aaa394")
    # Blank sign boxes on the street and the two ends.
    front = m.wall((-OUT, STREET), (OUT, STREET))
    ends = [m.wall((-OUT, FRONT), (-OUT, STREET)), m.wall((OUT, STREET), (OUT, FRONT))]
    front.box(OUT, SOFFIT_Z - .05, 2 * OUT + .1, .2, 2.4, CREAM, .08)
    front.panel(OUT, SOFFIT_Z + .1, 2 * OUT - .25, 2.1, RED, .2)
    for w in ends:
        w.box(depth / 2, SOFFIT_Z - .05, depth - .1, .16, 2.4, CREAM, .08)
        w.panel(depth / 2, SOFFIT_Z + .1, depth - .4, 2.1, RED, .18)
    if m.detail:
        for s in (4.7, 12.1):
            front.panel(s, SOFFIT_Z + .1, .09, 2.1, CREAM, .22)

    # Cafe doors and small shops in the shade behind the piers.
    w = m.wall((-HALF, FRONT), (HALF, FRONT))
    w.panel(HALF, .16, 2 * HALF, SOFFIT_Z - .16, DARK, .03)
    for a, b, kind in ((-7.5, -6.2, 0), (-5.6, -2.8, 1), (-2.0, .7, 2), (1.5, 4.2, 1), (5.0, 7.5, 0)):
        s, width = (a + b) / 2 + HALF, b - a
        w.panel(s, .3, width, 2.7, SHOP if kind else PANE, .06)
        if not m.detail:
            continue
        w.box(s, 3.0, width + .2, .12, .14, TIMBER, .1)
        for u in range(4 if kind else 3):
            w.panel(a + HALF + width * u / (3 if kind else 2), .16, .1, 2.85, TIMBER, .1)
        if kind == 1:
            w.panel(s, .3, width, .8, TIMBER, .085)
    m.light(-4.2, mid, 3.0, 4.5, "ffc98a")
    m.light(2.8, mid, 3.0, 4.5, "ffc98a")


def balcony(m):
    path = [(-OUT + .08, FRONT), (-OUT + .08, STREET + .08), (OUT - .08, STREET + .08), (OUT - .08, FRONT)]
    for a, b in zip(path, path[1:]):
        for z in ((.12, 1.12) if m.detail else (.55, 1.12)):
            m.beam((*a, DECK + z), (*b, DECK + z), .035 if m.detail else .05, IRON, 4 if m.detail else 3)
        length = abs(b[0] - a[0]) + abs(b[1] - a[1])
        ux, uy = (b[0] - a[0]) / length, (b[1] - a[1]) / length
        posts = max(2, round(length / 2.1))
        for i in range(posts + 1):
            t = length * i / posts
            m.box(a[0] + ux * t, a[1] + uy * t, DECK, .08, .08, 1.16, IRON, bottom=False)
        if not m.detail:
            continue
        # Paired scrolls, simplified to open rings around a thin upright.
        n = round(length / .62)
        for i in range(n):
            t = length * (i + .5) / n
            x, y = a[0] + ux * t, a[1] + uy * t
            for z, r in ((DECK + .38, .21), (DECK + .83, .21)):
                p = [(x + ux * r * cos(tau * j / 7), y + uy * r * cos(tau * j / 7), z + r * sin(tau * j / 7)) for j in range(7)]
                for u, v in zip(p, p[1:] + p[:1]):
                    m.beam(u, v, .017, IRON, 3)
    for x in (-4.8, -1.6, 1.6, 4.8):       # lanterns on the rail
        m.box(x, STREET + .08, DECK + 1.16, .2, .2, .3, warm("d9b27a"))
        if m.detail:
            m.column(x, STREET + .08, DECK + 1.46, .17, .16, IRON, 6, 0)
    if m.detail:                           # planters
        for x in (-3.2, 0, 3.2):
            m.box(x, STREET + .5, DECK, 1.3, .38, .42, "8a5b45", bottom=False)
            for k in (-.4, 0, .4):
                m.ellipsoid(x + k, STREET + .5, DECK + .6, .3, .25, .3, "55713f", 6, 4)


def build(m):
    m.box(0, -.025, 0, 17.2, 27.45, .06, pavers("a29b90"), bottom=False)
    shell(m)
    causeway(m)
    side_streets(m)
    arcade(m)
    balcony(m)
