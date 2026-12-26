"""St Martin-in-the-Fields, Trafalgar Square, London. James Gibbs, 1722-26.

+X runs east along the nave, so the portico faces west on the negative X side
and Duncannon Street lies to the south. Overall sizes follow the published
1820s measurements. Smaller parts are estimates by eye, in simple forms.
"""
from math import cos, pi, sin, tau

from art import brass, circle, glass, lit_stone, metal, rectangle, standing_seam, warm

PLACE = dict(
    name="St Martin-in-the-Fields",
    at=[-0.1266815, 51.50882825],
    angle=0.4,
    group="attraction",
    view=[-4, 0, 25, 18.3, 60, 52],
    detail=60,
    replace=[[-23.6, -11.3, 23.5, 11.3]],
    lot=dict(ground=[-27.8, -13.2, 25.4, 13.2], surface="plaza"),
)

STONE = lit_stone("dbd2c0")       # soft evening light, as the church is lit
PLAIN = lit_stone("e3dbca")       # smooth columns, bands and cornices
SPIRE = lit_stone("e7e0d0")
SHADE = "b9b09e"                  # recesses and joints
PAVE = "bdb5a6"
LEAD = standing_seam("8b9298")
DECK = "8c9195"
PANE = glass("36424b")
LAMP = warm("3d474d")
LOUVRE = "4b4a47"
BLUE = "4d86ad"
GOLD = brass("e2b344")
IRON = metal("25282b")
DOOR = "4c3529"

FLOOR = 1.9                       # portico floor above the west pavement
CAP = 12.06                       # top of the 33 ft 4 in order
CORNICE = 14.1
RAIL = 15.45
RIDGE = 18.85
WEST, EAST = -16.4, 23.35         # end walls of the body
HALF = 11.15                      # flank walls
FRONT = -22.9                     # centres of the front columns
STEP = 3.27                       # column spacing
WING = 9.75                       # half width over the portico cornice
PIER, RECESS, BAY = 2.4, 4.9, 5.03
TOWER = -11.2                     # steeple axis


def octagon(r, x=TOWER):
    """Octagon by its half width across the flats, faces on the main axes."""
    return circle(x, 0, r / cos(pi / 8), 8, pi / 8)


def slab(w, s, z, width, h, out, tint=PLAIN):
    """A block against a wall, without the back that nobody sees."""
    a, b = s - width / 2, s + width / 2
    p = [w.pt(u, v, o) for o in (0, out) for u, v in ((a, z), (b, z), (b, z + h), (a, z + h))]
    for i, j, k, l in ((4, 5, 6, 7), (0, 4, 7, 3), (5, 1, 2, 6), (7, 6, 2, 3), (0, 1, 5, 4)):
        w.model.quad(p[i], p[j], p[k], p[l], tint)


def corinthian(m, x, y, r=.5, z=FLOOR, h=CAP - FLOOR):
    """A column with a square plinth and a flared leaf capital."""
    n = 10 if m.detail else 7
    if m.detail:
        m.box(x, y, z, 1.4 * r / .5, 1.4 * r / .5, .26, PLAIN, bottom=False)
        m.lathe(x, y, [(r * 1.3, z + .26), (r * 1.3, z + .42), (r, z + .56), (r * .99, z + h * .4),
                       (r * .86, z + h - 1.15)], PLAIN, n)
        m.lathe(x, y, [(r * .98, z + h - 1.15), (r * .93, z + h - .8), (r * 1.13, z + h - .72),
                       (r * .97, z + h - .5), (r * 1.4, z + h - .16)], PLAIN, 8)
    else:
        m.column(x, y, z, r * 1.05, h - 1.1, PLAIN, n, r * .88, cap=False)
        m.column(x, y, z + h - 1.1, r * .92, .95, PLAIN, 4, r * 1.6, cap=False, phase=pi / 4)
    m.box(x, y, z + h - .16, 2.75 * r, 2.75 * r, .16, PLAIN, top=False)


def pilaster(m, w, s, width=1.0, out=.22):
    if m.detail:
        w.box(s, FLOOR, width + .24, 2 * out + .24, .5, PLAIN)
        w.box(s, FLOOR + .5, width, 2 * out, CAP - FLOOR - 1.6, PLAIN)
        w.box(s, CAP - 1.1, width + .08, 2 * out + .1, .42, PLAIN)
        w.box(s, CAP - .68, width + .22, 2 * out + .24, .5, PLAIN)
        w.box(s, CAP - .18, width + .42, 2 * out + .44, .18, PLAIN)
    else:
        w.panel(s, FLOOR, width, CAP - FLOOR - 1.05, PLAIN, out)
        w.box(s, CAP - 1.05, width + .25, 2 * out + .2, 1.05, PLAIN, top=False)


def bars(m, w, s, z, width, h, across, up, out):
    if m.detail:
        for i in range(1, across):
            w.panel(s - width / 2 + width * i / across, z, .05, h, "70777a", out)
        for i in range(1, up):
            w.panel(s, z + h * i / up, width, .05, "70777a", out + .004)


def blocks(m, w, s, z, width, h, n, out=.16):
    """The alternating surround that Gibbs gave his name to."""
    if m.detail:
        for i in range(n):
            for side in (-1, 1):
                slab(w, s + side * (width / 2 + .2), z + h * (i + .22) / n, .56, h * .56 / n, out)


def upper(m, w, s, lit=False, z=7.0, width=1.65, h=3.95):
    n = 8 if m.detail else 5
    w.arch(s, z - .02, width + .56, h + .3, PLAIN, .07, n)
    w.arch(s, z, width, h, LAMP if lit else PANE, .11, n)
    bars(m, w, s, z, width, h - width / 2, 4, 6, .13)
    blocks(m, w, s, z + .1, width, h - width / 2, 5)
    if m.detail:
        w.box(s, z + h - .04, .42, .44, .55, PLAIN)
        w.box(s, z - .3, width + 1.0, .5, .24, PLAIN)
        for d in (-.8, .8):
            w.box(s + d, z - .62, .2, .36, .32, PLAIN)


def lower(m, w, s, lit=False, z=3.45, width=1.55, h=1.85):
    """A low window with a flat segmental head."""
    w.panel(s, z - .02, width + .5, h + .34, PLAIN, .07)
    w.panel(s, z, width, h - .22, LAMP if lit else PANE, .11)
    m = w.model
    if m.detail:
        k = [(-.5, 0), (.5, 0), (.28, .17), (0, .22), (-.28, .17)]
        p = [w.pt(s + a * width, z + h - .22 + b, .11) for a, b in k]
        for a, b in zip(p[1:], p[2:]):
            m.tri(p[0], a, b, LAMP if lit else PANE)
        bars(m, w, s, z, width, h - .22, 4, 3, .13)
        blocks(m, w, s, z + .05, width, h - .2, 3)
        for d in (-.42, 0, .42):
            w.box(s + d, z + h - .02, .3, .4, .52 if d == 0 else .42, PLAIN)
        w.box(s, z - .26, width + .9, .46, .22, PLAIN)


def door(m, w, s, width=1.5, h=3.0):
    """Panelled door under a small pediment."""
    w.panel(s, FLOOR, width + .6, h + .35, PLAIN, .07)
    w.panel(s, FLOOR, width, h, DOOR, .11)
    z = FLOOR + h + .35
    if m.detail:
        w.box(s, z, width + 1.1, .7, .2, PLAIN)
        a, b, c = (w.pt(s + d, z + e, .3) for d, e in ((-width / 2 - .5, .2), (width / 2 + .5, .2), (0, .85)))
        p, q, r = (w.pt(s + d, z + e, 0) for d, e in ((-width / 2 - .5, .2), (width / 2 + .5, .2), (0, .85)))
        m.tri(a, b, c, PLAIN)
        m.quad(b, q, r, c, PLAIN)
        m.quad(p, a, c, r, PLAIN)
        w.panel(s, FLOOR, .05, h, "2f211a", .13)
        for i in range(3):
            for d in (-.36, .36):
                w.panel(s + d, FLOOR + .25 + i * .92, .46, .72, "5e4334", .13)


def oculus(m, w, s, z, r, tint, out=.1, ring=.3):
    n = 16 if m.detail else 8
    for q, t, o in ((r + ring, PLAIN, out - .04), (r, tint, out)):
        for i in range(n):
            a, b = tau * i / n, tau * (i + 1) / n
            m.tri(w.pt(s, z, o), w.pt(s + q * cos(a), z + q * sin(a), o),
                  w.pt(s + q * cos(b), z + q * sin(b), o), t)


def podium(m):
    """Church base and the broad steps below the portico."""
    m.prism(rectangle((WEST + EAST) / 2, 0, EAST - WEST + .5, 2 * HALF + .5), 0, FLOOR, STONE, cap=PLAIN)
    n = 8 if m.detail else 5
    for i in range(n):
        k = n - i                          # treads left below this one
        west, side = -23.95 - .29 * (k - 1) * 10 / n, 9.15 + .22 * (k - 1) * 10 / n
        z0, z1 = FLOOR * i / n, FLOOR * (i + 1) / n
        ring = [(west, -side), (WEST - .25, -side), (WEST - .25, side), (west, side)]
        inner = [(west + .29 * 10 / n, -side + .22 * 10 / n), (WEST - .25, -side + .22 * 10 / n),
                 (WEST - .25, side - .22 * 10 / n), (west + .29 * 10 / n, side - .22 * 10 / n)]
        for a, b in ((3, 0), (0, 1), (2, 3)):
            m.quad((*ring[a], z0), (*ring[b], z0), (*ring[b], z1), (*ring[a], z1), "b9b1a0")
            if k > 1:
                m.quad((*ring[a], z1), (*ring[b], z1), (*inner[b], z1), (*inner[a], z1), PAVE)
        if k == 1:
            m.cap(ring, z1, PAVE)


def flank(m, side):
    """Five window bays between recessed ends that hold free-standing columns."""
    y = side * HALF
    a, b = (WEST, EAST) if side < 0 else (EAST, WEST)
    w = m.wall((a, y), (b, y))
    long = w.length
    inner = PIER + RECESS
    for s0, s1 in ((0, PIER), (inner, long - inner), (long - PIER, long)):
        w.panel((s0 + s1) / 2, FLOOR, s1 - s0, CAP - FLOOR, STONE, 0)
    for end, s0 in enumerate((PIER, long - inner)):
        s1, deep = s0 + RECESS, -1.25
        m.quad(w.pt(s0, FLOOR, deep), w.pt(s1, FLOOR, deep), w.pt(s1, CAP, deep), w.pt(s0, CAP, deep), STONE)
        m.quad(w.pt(s0, FLOOR), w.pt(s0, FLOOR, deep), w.pt(s0, CAP, deep), w.pt(s0, CAP), STONE)
        m.quad(w.pt(s1, FLOOR, deep), w.pt(s1, FLOOR), w.pt(s1, CAP), w.pt(s1, CAP, deep), STONE)
        m.quad(w.pt(s0, CAP), w.pt(s0, CAP, deep), w.pt(s1, CAP, deep), w.pt(s1, CAP), SHADE)
        back = m.wall(w.xy(s0, deep), w.xy(s1, deep))
        door(m, back, RECESS / 2, 1.3, 2.35)
        upper(m, back, RECESS / 2, lit=side > 0 and end == 0)
        for s in (s0 + .62, s1 - .62):
            corinthian(m, *w.xy(s, -.42), r=.48)
        for i in range(4 if m.detail else 2):
            t = 4 if m.detail else 2
            m.box(*w.xy((s0 + s1) / 2, .25 + .8 * (t - i) / t / 2), FLOOR * i / t, 2.5, .8 * (t - i) / t,
                  FLOOR / t, PAVE, w.angle, bottom=False)
    for i in range(6):
        pilaster(m, w, inner + .5 + (long - 2 * inner - 1) * i / 5)
    for s in (.55, PIER - .55, long - PIER + .55, long - .55):
        pilaster(m, w, s)
    for i in range(5):
        s = inner + .5 + (long - 2 * inner - 1) * (i + .5) / 5
        upper(m, w, s, lit=(i + (side > 0)) in (1, 2, 4))
        lower(m, w, s, lit=(i * 2 + (side > 0)) in (2, 7))
        if m.detail:
            w.panel(s, 6.02, BAY - 1.2, .2, PLAIN, .06)


def east(m):
    w = m.wall((EAST, -HALF), (EAST, HALF))
    w.panel(HALF, FLOOR, 2 * HALF, CAP - FLOOR, STONE, 0)
    for s in (.55, 2.75, 7.6, 14.7, 19.55, 21.75):
        pilaster(m, w, s)
    for k, s in enumerate((5.17, 17.13)):
        upper(m, w, s, lit=k == 1)
        lower(m, w, s, lit=k == 0)
    # The Venetian window over the altar.
    z, n = 5.0, 12 if m.detail else 6
    w.arch(HALF, z, 2.8, 5.85, PLAIN, .06, n)
    w.arch(HALF, z, 2.1, 5.45, LAMP, .1, n)
    bars(m, w, HALF, z, 2.1, 4.4, 5, 7, .12)
    for d in (-1.95, 1.95):
        w.panel(HALF + d, z, .95, 3.75, PANE, .1)
        bars(m, w, HALF + d, z, .95, 3.75, 2, 6, .12)
        w.box(HALF + d, z + 3.8, 1.75, .56, .42, PLAIN)
        for e in (-.62, .62) if m.detail else ():
            w.box(HALF + d + e, z, .24, .4, 3.8, PLAIN)
    w.box(HALF, z - .3, 5.6, .5, .28, PLAIN)


def west(m):
    """Wall behind the portico, with the narrow wings at each side."""
    w = m.wall((WEST, HALF), (WEST, -HALF))
    w.panel(HALF, FLOOR, 2 * HALF, CAP - FLOOR, STONE, 0)
    for s in (.55, HALF - 2.5 * STEP, HALF - 1.5 * STEP, HALF - .5 * STEP,
              HALF + .5 * STEP, HALF + 1.5 * STEP, HALF + 2.5 * STEP, 2 * HALF - .55):
        pilaster(m, w, s)
    n = 10 if m.detail else 5
    w.arch(HALF, FLOOR, 2.25, 3.95, PLAIN, .07, n)
    w.arch(HALF, FLOOR, 1.75, 3.65, LAMP, .11, n)
    w.panel(HALF, FLOOR, 1.75, 2.6, DOOR, .13)
    upper(m, w, HALF)
    for d in (-2 * STEP, 2 * STEP):
        door(m, w, HALF + d)
        upper(m, w, HALF + d, lit=d < 0)
    m.light(FRONT + 3, 0, 9, 9, "ffcb92")
    m.light(FRONT + 3, 6, 9, 7, "ffcb92")
    m.light(FRONT + 3, -6, 9, 7, "ffcb92")


def outline(o, low=False):
    """Plan of the entablature around body and portico, at a projection."""
    x, y, p = EAST + o, HALF + o, 8.6 + o
    f, s = FRONT - .42 - o, WEST - o
    return [(f, -p), (s, -p), (s, -y), (x, -y), (x, y), (s, y), (s, p), (f, p)]


def entablature(m):
    m.prism(outline(0), CAP, 12.75, PLAIN, cap=False, bottom=True)
    m.prism(outline(-.04), 12.75, 13.35, STONE, cap=False)
    if m.detail:
        m.prism(outline(.08), 12.66, 12.8, PLAIN, bottom=True)
        m.prism(outline(.3), 13.35, 13.6, PLAIN, bottom=True)
        m.prism(outline(.9), 13.6, 13.88, PLAIN, bottom=True)
        m.prism(outline(1.0), 13.88, CORNICE, PLAIN, cap=DECK, bottom=True)
        # Modillions under the cornice, evenly spaced along each straight run.
        for w in m.walls(outline(.3)):
            n = max(1, round(w.length / 1.05))
            for i in range(n):
                slab(w, w.length * (i + .5) / n, 13.4, .26, .2, .5)
    else:
        m.prism(outline(.95), 13.5, CORNICE, PLAIN, cap=DECK, bottom=True)


def parapet(m, a, b, posts):
    """Balustrade between solid pedestals, with open balusters up close."""
    w = m.wall(a, b)
    long = w.length
    w.box(long / 2, CORNICE, long, .44, .3, PLAIN)
    w.box(long / 2, RAIL - .2, long, .48, .2, PLAIN)
    for s in posts:
        w.box(s, CORNICE, .95, .54, RAIL - CORNICE + .04, PLAIN)
    for s, e in zip(posts, posts[1:]):
        s, e = s + .47, e - .47
        if e - s < .3:
            continue
        if m.detail:
            n = round((e - s) / .46)
            for i in range(n):
                x, y = w.xy(s + (i + .5) * (e - s) / n)
                m.column(x, y, CORNICE + .3, .12, .85, PLAIN, 4, cap=False, phase=pi / 4)
        else:
            w.box((s + e) / 2, CORNICE + .3, e - s, .12, .85, SHADE, top=False)


def roofs(m):
    x0, x1 = FRONT - 1.3, EAST + .85
    y, z = WING, CORNICE + .05
    for side in (-1, 1):
        p = [(x0, side * y, z), (x1, side * y, z), (x1, 0, RIDGE), (x0, 0, RIDGE)]
        m.quad(*(p if side < 0 else p[::-1]), LEAD)
    m.beam((x0 + .5, 0, RIDGE), (x1 - .5, 0, RIDGE), .13, metal("777f85"), 4)
    for x, wall, out in ((FRONT - .42, m.wall((0, y), (0, -y)), -1), (EAST, m.wall((0, -y), (0, y)), 1)):
        tip = x + out * .95
        # Set-back tympanum, then the raking cornice.
        ring = [(x + out * .06, -y, z), (x + out * .06, y, z), (x + out * .06, 0, RIDGE)]
        m.tri(*(ring if out > 0 else ring[::-1]), STONE)
        for side in (-1, 1):
            a, b = (side * (y + .25), CORNICE - .02), (0, RIDGE + .1)
            for lo, hi, reach in ((-.5, -.2, .5), (-.2, .16, .97)) if m.detail else ((-.45, .16, .95),):
                f = x + out * reach
                k = x - out * .3
                q = [(f, a[0], a[1] + max(lo, 0)), (f, b[0], b[1] + lo), (f, b[0], b[1] + hi), (f, a[0], a[1] + hi)]
                m.quad(*(q if side * out < 0 else q[::-1]), PLAIN)
                t = [(f, a[0], a[1] + hi), (f, b[0], b[1] + hi), (k, b[0], b[1] + hi), (k, a[0], a[1] + hi)]
                m.quad(*(t if side * out < 0 else t[::-1]), PLAIN)
                u = [(f, a[0], a[1] + max(lo, 0)), (k, a[0], a[1] + max(lo, 0)), (k, b[0], b[1] + lo), (f, b[0], b[1] + lo)]
                m.quad(*(u if side * out < 0 else u[::-1]), PLAIN)
        m.box(tip - out * .62, 0, RIDGE + .1, 1.15, 1.3, 1.75, PLAIN)
        m.box(tip - out * .62, 0, RIDGE + 1.85, 1.35, 1.5, .2, PLAIN)
    # A second stone block stands on the south slope beside the east gable.
    m.box(EAST - 1.3, -5.0, 15.6, 1.2, 1.4, 3.0, PLAIN)
    # The round east window sits in a plain ring. Its carving is left out.
    e = m.wall((EAST + .06, -y), (EAST + .06, y))
    oculus(m, e, y, 16.1, .78, LOUVRE, .1, .42)
    # Blank shield shape in place of the royal arms.
    f = m.wall((FRONT - .48, y), (FRONT - .48, -y))
    crest = [(-.8, 16.75), (-.8, 15.6), (0, 14.7), (.8, 15.6), (.8, 16.75)]
    for a, b in zip(crest[1:], crest[2:]):
        m.tri(*[f.pt(y + s, v, .14) for s, v in (crest[0], a, b)], PLAIN)
    # Balustrades: along the flanks, round the corners, and beside the portico.
    b, p = HALF + .2, 8.75
    bays = [PIER + RECESS + .5 + (EAST - WEST - 2 * (PIER + RECESS) - 1) * i / 5 for i in range(6)]
    posts = [.5, PIER + .3] + bays + [EAST - WEST - PIER - .3, EAST - WEST - .5]
    parapet(m, (WEST, -b), (EAST, -b), posts)
    parapet(m, (EAST, b), (WEST, b), posts)
    for side in (-1, 1):
        for x in (WEST - .1, EAST + .1):
            m.box(x, side * (b + p) / 2, CORNICE, .5, b - p, RAIL - CORNICE, PLAIN)
        q = [(FRONT + .4, side * p), (WEST - .1, side * p)]
        parapet(m, *(q if side < 0 else q[::-1]), [.48, 3.05, WEST - FRONT - .98])


def flagpole(m):
    x = WEST - 1.6
    m.box(x, 0, RIDGE - .3, 1.7, 1.7, .42, DECK)
    m.beam((x, 0, RIDGE), (x, 0, 33.4), .15, "f2f1ec", 8 if m.detail else 5, .075)
    m.ellipsoid(x, 0, 33.5, .17, .17, .17, GOLD, 6, 4)
    if m.detail:
        path = [(x + a, b, RIDGE + 1.1) for a, b in ((-.8, -.8), (.8, -.8), (.8, .8), (-.8, .8))]
        m.rail(path, .035, IRON, 4, True)
        for a, b, c in path:
            m.beam((a, b, RIDGE), (a, b, c), .035, IRON, 4)


def urn(m, x, y, z, k=1.0):
    n = 8 if m.detail else 5
    m.box(x, y, z, .75 * k, .75 * k, .4 * k, SPIRE, bottom=False)
    m.lathe(x, y, [(.18 * k, z + .4 * k), (.46 * k, z + .95 * k), (.46 * k, z + 1.2 * k),
                   (.2 * k, z + 1.38 * k), (.13 * k, z + 1.75 * k), (0, z + 1.85 * k)], SPIRE, n)


def band(m, ring, z, h, tint=SPIRE):
    """A moulding round the steeple, from a function of its projection."""
    if m.detail:
        m.prism(ring(.18), z, z + h * .4, tint, bottom=True)
        m.prism(ring(.42), z + h * .4, z + h * .75, tint, bottom=True)
        m.prism(ring(.55), z + h * .75, z + h, tint, bottom=True)
    else:
        m.prism(ring(.5), z + h * .3, z + h, tint, bottom=True)


def steeple(m):
    x = TOWER
    square = lambda r: lambda o: rectangle(x, 0, 2 * (r + o), 2 * (r + o))
    eight = lambda r: lambda o: octagon(r + o)

    # Tall pedestal with a round window in each face.
    m.prism(square(4.45)(0), CORNICE, 22.7, STONE, cap=False)
    band(m, square(4.45), 22.6, .7)
    for w in m.walls(square(4.45)(0)):
        if w.length:
            oculus(m, w, w.length / 2, 20.4, .92, PANE, .1, .34)
            if m.detail:
                bars(m, w, w.length / 2, 19.75, 1.3, 1.3, 4, 4, .13)

    # Belfry: louvred arches between paired pilasters.
    m.prism(square(4.0)(0), 23.3, 32.0, STONE, cap=False)
    m.prism(square(4.0)(.2), 23.3, 23.9, SPIRE)
    n = 8 if m.detail else 5
    for w in m.walls(square(4.0)(0)):
        w.arch(4.0, 24.5, 2.45, 5.6, SPIRE, .07, n)
        w.arch(4.0, 24.6, 1.8, 5.1, LOUVRE, .11, n)
        blocks(m, w, 4.0, 24.7, 1.8, 4.1, 6)
        for s in (.5, 1.75, 6.25, 7.5):
            w.box(s, 23.9, .8, .36, 6.75, SPIRE)
            if m.detail:
                w.box(s, 30.65, .98, .5, .35, SPIRE)
        for i in range(10 if m.detail else 0):
            w.panel(4.0, 24.9 + i * .42, 1.7, .13, "8a867d", .14)
    m.prism(square(4.0)(.2), 31.0, 31.9, SPIRE, bottom=True)
    band(m, square(4.0), 31.9, .8)
    for a in (-1, 1):
        for b in (-1, 1):
            urn(m, x + a * 3.75, b * 3.75, 32.7, 1.15)

    # Clock stage: dials on the four main faces, each under a curved hood.
    m.prism(octagon(3.45), 32.7, 36.6, SPIRE, cap=False)
    m.prism(octagon(3.6), 32.7, 33.2, SPIRE)
    band(m, eight(3.45), 36.3, .55)
    for w in m.walls(octagon(3.45)):
        if abs(sin(2 * w.angle)) > .5:
            continue
        s, z, r = w.length / 2, 35.0, 1.24
        k = 12 if m.detail else 6
        for i in range(k):
            t, u = pi * i / k, pi * (i + 1) / k
            p, q = [[(s + d * cos(v), z + d * sin(v)) for d in (1.36, 1.72)] for v in (t, u)]
            m.quad(*[w.pt(*c, .62) for c in (p[0], p[1], q[1], q[0])], SPIRE)
            m.quad(w.pt(*p[1], .62), w.pt(*p[1], -.5), w.pt(*q[1], -.5), w.pt(*q[1], .62), SPIRE)
        m.quad(*[w.pt(a, b, .16) for a, b in ((s - 1.42, 33.3), (s + 1.42, 33.3), (s + 1.42, z), (s - 1.42, z))], SPIRE)
        if m.detail:
            w.clock(s, z, r, .2, BLUE, GOLD)
            for i in range(9):
                t, u = pi * i / 9, pi * (i + 1) / 9
                m.tri(w.pt(s, z, .16), w.pt(s + 1.4 * cos(t), z + 1.4 * sin(t), .16),
                      w.pt(s + 1.4 * cos(u), z + 1.4 * sin(u), .16), SPIRE)
        else:
            for i in range(10):
                t, u = tau * i / 10, tau * (i + 1) / 10
                m.tri(w.pt(s, z, .2), w.pt(s + r * cos(t), z + r * sin(t), .2),
                      w.pt(s + r * cos(u), z + r * sin(u), .2), BLUE)

    # Open lantern with a column at each angle.
    m.prism(octagon(3.0), 36.85, 38.1, SPIRE)
    ring = octagon(2.45)
    m.prism(ring, 38.1, 42.7, SPIRE, cap=False)
    for w in m.walls(ring):
        w.arch(w.length / 2, 38.5, 1.0, 3.2, "33363a", .05, n)
        if m.detail:
            w.box(w.length / 2, 41.75, .3, .3, .4, SPIRE)
            w.box(w.length / 2, 38.1, 1.4, .3, .35, SPIRE)
    for px, py in octagon(2.62):
        if m.detail:
            m.column(px, py, 38.1, .27, 3.9, SPIRE, 7, .23, cap=False)
            m.column(px, py, 42.0, .25, .7, SPIRE, 6, .42)
        else:
            m.column(px, py, 38.1, .29, 4.6, SPIRE, 4, cap=False)
    band(m, eight(2.75), 42.6, .8)
    for px, py in octagon(2.72) if m.detail else ():
        urn(m, px, py, 43.4, .62)

    # Stylobate, pierced obelisk, ball and vane.
    m.prism(octagon(2.15), 43.4, 45.6, SPIRE, cap=False)
    band(m, eight(2.1), 45.4, .5)
    lo, hi, z0, z1 = 1.6, .3, 45.9, 56.5
    m.prism(octagon(lo), z0, z1, SPIRE, roof=octagon(hi))
    for i, (a, b) in enumerate(zip(octagon(1), octagon(1)[1:] + octagon(1)[:1])):
        t = tau * (i + 1) / 8
        for z, r in ((47.3, .32), (49.7, .27), (51.9, .2), (53.8, .14)):
            d = lo + (hi - lo) * (z - z0) / (z1 - z0) + .035
            lean = (hi - lo) / (z1 - z0)
            c, s = cos(t), sin(t)
            k = 8 if m.detail else 4
            pts = [(x + (d + lean * r * sin(v)) * c - r * cos(v) * s,
                    (d + lean * r * sin(v)) * s + r * cos(v) * c, z + r * sin(v))
                   for v in (tau * j / k for j in range(k))]
            for p, q in zip(pts[1:], pts[2:]):
                m.tri(pts[0], p, q, "4a4b4a")
    for w in m.walls(octagon(2.15)) if m.detail else ():
        oculus(m, w, w.length / 2, 44.5, .36, "4a4b4a", .08, .12)
    m.column(x, 0, z1, .42, .22, SPIRE, 8)
    m.ellipsoid(x, 0, 57.25, .52, .52, .52, GOLD, 10 if m.detail else 6, 6 if m.detail else 4)
    m.beam((x, 0, 57.6), (x, 0, 60.4), .09, GOLD, 5)
    m.beam((x - .95, 0, 59.2), (x + .95, 0, 59.2), .09, GOLD, 5)
    m.beam((x, -.6, 58.7), (x, .6, 58.7), .07, GOLD, 4)
    m.quad((x + .35, .03, 59.25), (x + 1.0, .03, 59.25), (x + 1.0, .03, 59.75), (x + .35, .03, 59.55), GOLD)
    m.quad((x + .35, -.03, 59.55), (x + 1.0, -.03, 59.75), (x + 1.0, -.03, 59.25), (x + .35, -.03, 59.25), GOLD)


def build(m):
    podium(m)
    for side in (-1, 1):
        flank(m, side)
    east(m)
    west(m)
    for i in range(6):
        corinthian(m, FRONT, (i - 2.5) * STEP)
    for side in (-1, 1):
        corinthian(m, FRONT + STEP, side * 2.5 * STEP)
    entablature(m)
    roofs(m)
    flagpole(m)
    steeple(m)
