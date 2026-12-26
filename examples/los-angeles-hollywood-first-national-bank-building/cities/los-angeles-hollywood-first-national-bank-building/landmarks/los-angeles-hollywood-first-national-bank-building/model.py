"""Hollywood First National Bank Building, Hollywood and Highland, 1927.

An octagonal corner tower with two office wings that step down away from it.
Hollywood Boulevard is on the negative Y side and Highland Avenue on negative X.
Extents, roof tiers and tower stages follow federal lidar. Openings and
ornament are original approximations.
"""
from math import cos, pi, sin, tau

from art import (ashlar, brass, circle, edges, glass, metal, rectangle,
                 standing_seam, warm)

PLACE = dict(
    name="Hollywood First National Bank Building",
    at=[-118.338419, 34.1018385],
    angle=0,
    group="attraction",
    view=[-1, -3, 31, 18.85, 60, 38],
    detail=60,
    replace=[[[-7.3, -16.9], [11.1, -16.9], [11.1, 16.9], [-11.1, 16.9], [-11.1, -13.1]]],
    lot=dict(ground=[[-7.7, -17.8], [11.2, -17.8], [11.2, 17.5], [-12, 17.5], [-12, -13.5]],
             surface="plaza"),
)

CREAM = ashlar("f1e7cf")
PIER = ashlar("f8efda")
BASE = ashlar("dbd0ba")
TRIM = ashlar("c9beaa")
SHADE = ashlar("b5aa97")
PLAIN = ashlar("d9cfbc")
ROOF = "bdb8ae"
DECK = "a9a59d"
COPPER = standing_seam("8fa583")
SEAM = metal("a9b897")
IRON = metal("33383a")
MAST = metal("dfe2df")
BRONZE = brass("7c6950")
PANE = glass("38424a")
LAMP = warm("4a4b48")

W, E, S, N = -10.85, 11.0, -16.65, 16.7
STEP_E, STEP_N = 6.65, 1.6              # where the wings drop two floors
COURT_X, COURT_Y = 2.35, -3.1           # inner faces around the rear court
TX, TY, APO = -4.5, -10.27, 6.4         # lower octagon
UPPER = 5.0
GROUND, STOREY = 7.0, 3.3
LOW, MID, HIGH = 23.5, 30.1, 36.7
SECOND = GROUND + STOREY


def octagon(apothem):
    """Eight flat faces. Face 0 looks east, face 6 south, face 5 to the corner."""
    return circle(TX, TY, apothem / cos(pi / 8), 8, -pi / 8)


def occupied(face, col, row):
    return (face * 7 + col * 5 + row * 11 + face * row * 3 + col * row) % 17 < 2


def windows(m, w, face, columns, first, count, width=1.32, h=2.02, plain=False):
    """One pane per room in both levels. Spandrels and sills are close-up work."""
    for c, s in enumerate(columns):
        for r in range(first, first + count):
            z = GROUND + r * STOREY + .82
            w.panel(s, z, width, h, LAMP if occupied(face, c, r) else PANE, .035)
            if m.detail:
                w.panel(s, z + h * .53, width, .07, IRON, .06)
                if plain:
                    w.panel(s, z - .16, width + .2, .16, TRIM, .07)
                else:
                    w.box(s, z - .14, width + .14, .28, .14, TRIM, .05)
                    w.panel(s, z + h, width + .06, .1, SHADE, .05)


def pier(m, w, s, z, top, width=.7, out=.25, tint=PIER):
    """A shallow pilaster. Its back is buried, so only three sides are drawn."""
    a, b = s - width / 2, s + width / 2
    m.quad(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, top, out), w.pt(a, top, out), tint)
    m.quad(w.pt(a, z, 0), w.pt(a, z, out), w.pt(a, top, out), w.pt(a, top, 0), tint)
    m.quad(w.pt(b, z, out), w.pt(b, z, 0), w.pt(b, top, 0), w.pt(b, top, out), tint)
    m.quad(w.pt(a, top, out), w.pt(b, top, out), w.pt(b, top, 0), w.pt(a, top, 0), tint)


def swag(m, w, a, b, z, low, rise, front=CREAM, thick=.42):
    """A parapet whose top sinks in a curve between two uprights."""
    n = 8 if m.detail else 4
    line = [(a + (b - a) * i / n, low + rise * (2 * i / n - 1) ** 2) for i in range(n + 1)]
    for (s, p), (t, q) in zip(line, line[1:]):
        m.quad(w.pt(s, z, .06), w.pt(t, z, .06), w.pt(t, q, .06), w.pt(s, p, .06), front)
        m.quad(w.pt(t, z, -thick), w.pt(s, z, -thick), w.pt(s, p, -thick), w.pt(t, q, -thick), PLAIN)
        m.quad(w.pt(s, p, .06), w.pt(t, q, .06), w.pt(t, q, -thick), w.pt(s, p, -thick), PIER)
        if m.detail:
            m.quad(w.pt(s, p - .24, .13), w.pt(t, q - .24, .13), w.pt(t, q, .13), w.pt(s, p, .13), TRIM)
            m.quad(w.pt(s, p, .13), w.pt(t, q, .13), w.pt(t, q, .06), w.pt(s, p, .06), TRIM)


def roundel(m, w, s, z, r, out=.09):
    """An abstract boss in place of the cast medallions."""
    def ring(k, d):
        return [w.pt(s + r * k * cos(tau * i / 10), z + r * k * sin(tau * i / 10), out + d) for i in range(10)]
    outer, inner = ring(1, 0), ring(.55, .1)
    for (a, b), (c, d) in zip(edges(outer), edges(inner)):
        m.quad(a, b, d, c, SHADE)
    for i in range(1, 9):
        m.tri(inner[0], inner[i], inner[i + 1], TRIM)


def pinnacle(m, w, s, z, top):
    """The stepped upright that ends each bay of a wing."""
    w.box(s, z, .78, .84, top - z - .55, PIER, -.12)
    w.box(s, top - .55, .5, .56, .55, TRIM, -.12)


def arch_window(m, w, s, width=3.3, h=5.25, door=False):
    w.arch(s, .12, width + .5, h + .25, TRIM, .07, 10 if m.detail else 5)
    w.arch(s, .12, width, h, SHADE if door else PANE, .11, 10 if m.detail else 5)
    if door:
        w.panel(s, .12, 1.9, 2.9, PANE, .15)
    elif m.detail:
        for t in (-1.1, 0, 1.1):
            w.panel(s + t * width / 3.3, .12, .09, h - (.18 if not t else .75), IRON, .15)
        for z in (1.0, 2.35, 3.65):
            w.panel(s, z, width, .1, IRON, .16)


def bay(m, w, face, centre, floors, roof, street, single=False):
    """A street bay from the pavement to its parapet."""
    columns = [centre] if single else [centre - 1.0, centre + 1.0]
    windows(m, w, face, columns, 0, floors)
    if not single:
        pier(m, w, centre, GROUND + .35, roof + .35, .4, .15)
    if m.detail:
        for s in columns:
            # Carved band between the second and third floors.
            w.panel(s, SECOND + .08, 1.1, .44, SHADE, .07)
            w.panel(s, roof - .28, 1.3, .22, TRIM, .07)
            roundel(m, w, s, roof + .5, .34)
    if street == "arch" or street == "door":
        arch_window(m, w, centre, door=street == "door")
        if m.detail:
            for s in (-1.32, 1.32):
                roundel(m, w, centre + s, 5.85, .38)
    elif street == "window":
        w.panel(centre, .1, 1.95, 4.35, TRIM, .06)
        w.panel(centre, .15, 1.55, 4.0, PANE, .1)
        if m.detail:
            w.panel(centre, 2.75, 1.55, .1, IRON, .14)
            w.box(centre, 4.4, 2.2, .3, .24, TRIM, .08)


def wings(m):
    mass = [(TX, TY), (-1.85, S), (STEP_E, S), (STEP_E, COURT_Y), (COURT_X, COURT_Y),
            (COURT_X, STEP_N), (W, STEP_N), (W, -7.62)]
    walls = m.walls(mass)
    for i in (1, 6):
        w = walls[i]
        m.quad(w.pt(0, SECOND), w.pt(w.length, SECOND), w.pt(w.length, MID), w.pt(0, MID), CREAM)
        m.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, SECOND), w.pt(0, SECOND), BASE)
    for i, foot in ((2, LOW), (3, GROUND), (4, GROUND), (5, LOW)):
        w = walls[i]
        m.quad(w.pt(0, foot), w.pt(w.length, foot), w.pt(w.length, MID), w.pt(0, MID), PLAIN)
    m.cap(mass, MID, ROOF)

    north = rectangle((W + COURT_X) / 2, (STEP_N + N) / 2, COURT_X - W, N - STEP_N)
    east = rectangle((STEP_E + E) / 2, (S + COURT_Y) / 2, E - STEP_E, COURT_Y - S)
    for ring, street, skip in ((north, 3, 0), (east, 0, 3)):
        for i, w in enumerate(m.walls(ring)):
            if i == skip:
                continue
            split = SECOND if i == street else 0
            if split:
                m.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, split), w.pt(0, split), BASE)
            m.quad(w.pt(0, split), w.pt(w.length, split), w.pt(w.length, LOW), w.pt(0, LOW),
                   CREAM if i == street else PLAIN)
        m.cap(ring, LOW, ROOF)

    # Highland Avenue, walking from the north end toward the tower.
    w = m.wall((W, N), (W, STEP_N))
    size = w.length / 3
    for i, street in enumerate(("arch", "door", "arch")):
        bay(m, w, 1, size * (i + .5), 5, LOW, street)
        swag(m, w, size * i + .35, size * (i + 1) - .3, LOW, 24.55, .75)
    for i in range(3):
        s = .4 if not i else size * i
        pier(m, w, s, 0, LOW + .2)
        pinnacle(m, w, s, LOW, 26.15)
    w = walls[6]
    bay(m, w, 2, 2.95, 7, MID, "arch")
    bay(m, w, 3, 6.85, 7, MID, "window", True)
    for s, top in ((.4, 32.75), (5.2, 32.75)):
        pier(m, w, s, 0, MID + .2)
        pinnacle(m, w, s, MID, top)
    swag(m, w, .75, 4.85, MID, 31.2, .8)
    swag(m, w, 5.5, w.length, MID, 31.75, .3, TRIM)

    # Hollywood Boulevard, from the tower to the east party wall.
    w = walls[1]
    bay(m, w, 4, 1.75, 7, MID, "window", True)
    bay(m, w, 5, w.length - 2.95, 7, MID, "arch")
    for s in (w.length - 5.2, w.length - .4):
        pier(m, w, s, 0, MID + .2)
        pinnacle(m, w, s, MID, 32.75)
    swag(m, w, 0, w.length - 5.5, MID, 31.75, .3, TRIM)
    swag(m, w, w.length - 4.85, w.length - .75, MID, 31.2, .8)
    w = m.wall((STEP_E, S), (E, S))
    bay(m, w, 6, 1.95, 5, LOW, "arch")
    pier(m, w, w.length - .4, 0, LOW + .2)
    pinnacle(m, w, w.length - .4, LOW, 26.15)
    swag(m, w, 0, w.length - .75, LOW, 24.55, .75)

    # Projecting grotesques are reduced to plain brackets.
    for w, s in ((walls[6], 6.85), (walls[1], 1.75)):
        w.box(s, MID - .15, .55, 1.0, .5, SHADE, .45)
        if m.detail:
            w.box(s, MID + .35, .42, .55, .7, TRIM, .3)

    # Belts tie the street fronts together.
    for w in (m.wall((W, N), (W, -7.62)), m.wall((-1.85, S), (E, S))):
        for z, h in ((GROUND - .28, .34), (SECOND + .6, .16)):
            w.box(w.length / 2, z, w.length, .2, h, TRIM, .03)

    # Plain parapets above the light court and party walls.
    for a, b, z, top in (((COURT_X, N), (W, N), LOW, 24.6), ((COURT_X, STEP_N), (COURT_X, N), LOW, 24.6),
                         ((E, S), (E, COURT_Y), LOW, 24.6), ((E, COURT_Y), (STEP_E, COURT_Y), LOW, 24.6),
                         ((STEP_E, S), (STEP_E, COURT_Y), MID, 31.3), ((STEP_E, COURT_Y), (COURT_X, COURT_Y), MID, 31.3),
                         ((COURT_X, COURT_Y), (COURT_X, STEP_N), MID, 31.3), ((COURT_X, STEP_N), (W, STEP_N), MID, 31.3)):
        w = m.wall(a, b)
        w.box(w.length / 2, z, w.length - .02, .34, top - z, PLAIN, -.18, PIER)

    # Office windows at the back, set out by eye.
    windows(m, m.wall((COURT_X, N), (W, N)), 7, [1.7, 4.0, 6.6, 8.9, 11.5], 0, 5, 1.2, 1.9, True)
    windows(m, m.wall((COURT_X, STEP_N), (COURT_X, N)), 8, [2.2, 5.3, 10.0, 13.0], 1, 4, 1.2, 1.9, True)
    windows(m, walls[4], 9, [1.4, 3.3], 1, 6, 1.2, 1.9, True)
    windows(m, m.wall((E, COURT_Y), (STEP_E, COURT_Y)), 10, [1.3, 3.1], 2, 3, 1.2, 1.9, True)
    windows(m, m.wall((E, S), (E, COURT_Y)), 11, [3.4, 6.9, 10.4], 2, 3, 1.2, 1.9, True)
    windows(m, walls[2], 12, [4.0, 6.5, 10.6], 5, 2, 1.2, 1.9, True)


def rear(m):
    """The banking floor fills the lot. Plant and stairs stand on its roof."""
    court = rectangle((COURT_X + E) / 2, (COURT_Y + N) / 2, E - COURT_X, N - COURT_Y)
    for i in (1, 2):
        w = m.wall(court[i], court[i + 1])
        m.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, GROUND), w.pt(0, GROUND), PLAIN)
        w.box(w.length / 2, GROUND, w.length, .3, .45, PLAIN, -.16, PIER)
    m.cap(court, GROUND, DECK)
    for x, y, w, d, top in ((7.85, -1.45, 6.1, 3.28, 10.8), (8.35, 4.05, 2.7, 7.7, 11.3),
                            (7.9, 10.1, 5.9, 4.3, 10.25), (9.9, 14.5, 1.9, 3.6, 9.6)):
        m.box(x, y, GROUND, w, d, top - GROUND, PLAIN, top=ROOF, bottom=False)
    m.box(COURT_X + .55, 7.95, GROUND, 1.1, 3.1, 24.1 - GROUND, PLAIN, top=DECK, bottom=False)
    m.box(COURT_X + 1.0, -2.3, GROUND, 2.0, 1.7, 31.4 - GROUND, PLAIN, top=DECK, bottom=False)
    m.box(-5.15, 2.15, LOW, 3.0, 1.1, 31.2 - LOW, PLAIN, top=DECK, bottom=False)
    m.box(.2, -.95, MID, 1.5, 2.9, 1.15, metal("9a9d99"), bottom=False)
    if m.detail:
        for x, y in ((-7.5, 5.2), (-2.2, 9.5), (-6.8, 13.4)):
            m.box(x, y, LOW, .9, .7, .55, metal("a7aaa6"), bottom=False)
        for y in (2.2, 4.6, 6.5):
            m.column(8.35, y, 11.3, .48, .22, IRON, 10)


def entrance(m, w):
    s = w.length / 2
    for t in (-1.95, 1.95):
        w.box(s + t, 0, .85, .5, 6.35, PIER, .12)
    w.panel(s, .1, 3.05, 5.0, PANE, .06)
    w.panel(s, 5.1, 3.05, 1.25, BASE, .1)
    # The name panel stays blank.
    w.panel(s, 5.35, 2.35, .78, PIER, .15)
    a, b, c = (s - 2.55, 6.35), (s + 2.55, 6.35), (s, 7.75)
    front = [w.pt(*p, .42) for p in (a, b, c)]
    back = [w.pt(*p, 0) for p in (a, b, c)]
    m.tri(*front, PIER)
    for i, j in ((0, 1), (1, 2), (2, 0)):
        m.quad(front[i], back[i], back[j], front[j], TRIM)
    if m.detail:
        for t in (-1.42, -.48, .48, 1.42):
            w.panel(s + t, .1, .09, 5.0, BRONZE, .11)
        for z in (2.65, 3.75):
            w.panel(s, z, 3.05, .11, BRONZE, .12)
        for p, q in ((a, c), (c, b)):
            m.beam(w.pt(*p, .47), w.pt(*q, .47), .11, TRIM, 4)
    m.light(*w.xy(s, 1.3), 3.1, 5.5, "ffd49a")


def lower_tower(m):
    ring = octagon(APO)
    corners = octagon(APO + .24)
    for i, w in enumerate(m.walls(ring)):
        # Faces 4, 5 and 6 reach the pavement. The wings hide the rest.
        full = i in (4, 5, 6)
        foot = SECOND if full else (LOW if i == 3 else MID)
        s = w.length / 2
        if full:
            m.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, SECOND), w.pt(0, SECOND), BASE)
        m.quad(w.pt(0, foot), w.pt(w.length, foot), w.pt(w.length, HIGH), w.pt(0, HIGH), CREAM)
        start = 0 if full else 7
        windows(m, w, 13 + i, [s - .98, s + .98], start, 9 - start)
        # The mullion rises through the parapet as a small post.
        pier(m, w, s, GROUND + 1.05 if full else MID, 38.65, .46, .17)
        swag(m, w, .7, w.length - .7, HIGH, 37.75, 1.0)
        if m.detail:
            for t in (-1, 1):
                roundel(m, w, s + t, HIGH + .42, .42)
                if full:
                    w.panel(s + t, SECOND + .08, 1.1, .44, SHADE, .07)
        if full:
            w.box(s, SECOND + .6, w.length, .2, .16, TRIM, .03)
        if i in (4, 6):
            w.box(s, GROUND - .28, w.length, .2, .34, TRIM, .03)
            for t in (-1, 1):
                w.panel(s + t, .3, 1.35, 3.9, PANE if i == 6 else PLAIN, .08)
    m.cap(ring, HIGH, ROOF)

    # Angled corner piers carry the ring of eight pinnacles.
    n = len(ring)
    for i, (p, q) in enumerate(zip(ring, corners)):
        prev, after = corners[i - 1], corners[(i + 1) % n]
        def step(a, b, d):
            k = d / (((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** .5)
            return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k
        inner = (TX + (p[0] - TX) * .86, TY + (p[1] - TY) * .86)
        body = [inner, step(q, prev, .78), q, step(q, after, .78)]
        foot = 0 if i in (4, 5, 6, 7) else LOW
        m.prism(body, foot, 40.2, PIER, cap=False)
        x, y = TX + (q[0] - TX) * .945, TY + (q[1] - TY) * .945
        top = [(x + (a - x) * .62, y + (b - y) * .62) for a, b in body]
        m.prism(body, 40.2, 40.9, TRIM, roof=top)
        turn = tau * i / 8 - pi / 8
        m.prism(rectangle(x, y, .78, .78, turn), 40.7, 43.6, PIER,
                roof=rectangle(x, y, .6, .6, turn), cap=False)
        m.column(x, y, 43.6, .424, .92, TRIM, 4, 0, phase=turn + pi / 4)
        # Short flying buttress back to the upper stage.
        r = UPPER / cos(pi / 8)
        a, b = (TX + (r - .1) * cos(turn), TY + (r - .1) * sin(turn)), (x, y)
        if m.detail:
            nx, ny = -sin(turn) * .2, cos(turn) * .2
            for k in (-1, 1):
                pts = [(a[0] + nx * k, a[1] + ny * k, 39.4), (b[0] + nx * k, b[1] + ny * k, 38.4),
                       (b[0] + nx * k, b[1] + ny * k, 40.4), (a[0] + nx * k, a[1] + ny * k, 41.6)]
                m.quad(*(pts if k < 0 else pts[::-1]), PIER)
            m.quad((a[0] - nx, a[1] - ny, 41.6), (b[0] - nx, b[1] - ny, 40.4),
                   (b[0] + nx, b[1] + ny, 40.4), (a[0] + nx, a[1] + ny, 41.6), TRIM)


def niche(m, w, s):
    """A round-headed recess, shaded, with a plain urn in place of the figure."""
    n = 10 if m.detail else 5
    w.arch(s, 42.5, 2.62, 5.75, TRIM, .05, n)
    w.arch(s, 42.62, 2.2, 5.4, SHADE, .09, n)
    x, y = w.xy(s, .2)
    if m.detail:
        w.box(s, 42.45, 2.7, .5, .24, PIER, .12)
        m.lathe(x, y, [(.3, 42.7), (.24, 43.3), (.17, 43.5), (.3, 44.9), (.38, 45.3), (0, 45.5)], CREAM, 8)
        w.box(s, 48.1, .5, .3, .95, TRIM, .1)
    else:
        w.panel(s, 42.7, .55, 2.7, CREAM, .16)


def crown(m):
    ring = octagon(UPPER)
    for i, w in enumerate(m.walls(ring)):
        s = w.length / 2
        m.quad(w.pt(0, HIGH), w.pt(w.length, HIGH), w.pt(w.length, 49.55), w.pt(0, 49.55), CREAM)
        w.panel(s, 39.7, 1.35, 1.9, LAMP if i in (1, 5) else PANE, .04)
        niche(m, w, s)
        if m.detail:
            w.box(s, 39.52, 1.6, .28, .16, TRIM, .05)
            w.box(s, 42.02, w.length - .7, .2, .16, TRIM, .03)
            w.panel(s, 49.2, w.length - .8, .3, TRIM, .06)
    for i, (x, y) in enumerate(octagon(UPPER - .06)):
        turn = tau * i / 8 - pi / 8
        m.box(x, y, HIGH, .72, .8, 49.95 - HIGH, PIER, turn, top=TRIM, bottom=False)
        # Winged corner finials, reduced to a tapering stone.
        m.column(x, y, 49.95, .34, 1.05, SHADE, 5, .12, phase=turn)
        if m.detail:
            for k in (-1, 1):
                u, v = x - sin(turn) * .32 * k, y + cos(turn) * .32 * k
                m.box(u, v, 49.95, .24, .2, .72, SHADE, turn, bottom=False)

    # Copper roof with a slight kick at the eaves.
    stages = [(4.74, 49.5), (3.3, 52.1), (.22, 58.95)]
    for (r0, z0), (r1, z1) in zip(stages, stages[1:]):
        m.sides(octagon(r0), z0, octagon(r1), z1, COPPER)
        if m.detail:
            for (a, b), (c, d) in zip(edges(octagon(r0)), edges(octagon(r1))):
                m.beam((*a, z0), (*c, z1), .06, SEAM, 4)
    m.column(TX, TY, 58.8, .42, .35, IRON, 8)
    m.column(TX, TY, 59.15, .2, 1.05, IRON, 8, .32)
    m.column(TX, TY, 60.2, .32, .25, IRON, 8, .12)
    m.column(TX, TY, 60.45, .13, 6.8, MAST, 6, .07)
    m.column(TX, TY, 67.2, .16, .3, BRONZE, 6)
    if m.detail:
        for i in range(4):
            a = tau * i / 4
            m.beam((TX, TY, 59.05), (TX + .75 * cos(a), TY + .75 * sin(a), 59.2), .06, IRON, 4)

    # Soft floodlight on the crown, as described for the original building.
    for i in range(0, 8, 2):
        a = tau * i / 8 + pi / 4
        m.light(TX + 6.3 * cos(a), TY + 6.3 * sin(a), 41.5, 6.5, "ffd9a6")


def build(m):
    wings(m)
    rear(m)
    lower_tower(m)
    entrance(m, m.walls(octagon(APO))[5])
    crown(m)
