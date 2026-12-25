"""United States Courthouse, 700 Stewart Street, Seattle.

Local metres around the courtroom tower. Stewart Street is on the negative Y
side, 8th Avenue on positive X, Virginia Street on positive Y.
Zero is the plaza by Stewart Street, 33 m in the 2021 federal survey.
"""
from art import ashlar, curtain, glass, metal, pavers, rectangle, standing_seam, warm

TOWER = [-20.8, -20, 20.8, 20.5]
WING = [(-31.9, 5.4), (-20.6, 7), (-20.6, 20.2), (20.4, 20.2), (22.1, 31.3), (2.9, 31.3),
        (2.9, 30.1), (-3, 30.1), (-3, 31.3), (-22.2, 31.3), (-22.2, 29.3), (-27.1, 29.3),
        (-27.1, 25.5), (-31.9, 25.5)]
BAR = [(26.2, -54.4), (42.1, -59.5), (42.1, 31), (25.4, 25.3), (27.2, 7.5), (29.1, -11),
       (28.1, -18.8), (27.2, -33.8)]
LINK = [(20.6, -18.7), (28.1, -18.7), (29.1, -11), (27.2, 7.5), (25.6, 29.4), (22, 29.4)]

PLACE = dict(
    name="United States Courthouse, Seattle", at=[-122.3366141, 47.6150892],
    angle=48.7, view=[0, -6, 47, 17.7, 60, -20], detail=62,
    replace=[TOWER, WING, BAR, LINK, [-13.9, -39.1, 13.8, -20]],
    lot=dict(ground=[-33.5, -72, 43.1, 32.4], surface="plaza"),
)

LIME = ashlar("ddd3c0")
STONE = ashlar("bcb3a6")
SILL = "8f887e"
CAP = "cfc8ba"
COPPER = standing_seam("4f8a76")
FASCIA = metal("3f7a68")
SOFFIT = standing_seam("35685a")
ROOF = "d8d3c6"
GRAVEL = "a39d84"
DARK = metal("343a40")
PANE = glass("40566a")
BLUE = glass("3d5a80")
LOBBY = glass("55707a")
STEEL = metal("aab3b8")
SHADE = metal("6f7c86")
PAVING = pavers("b5afa5")
STEP = "cbc5b8"
ROOMS = ["d8c39a", "cdb98f", "e0cda6"]


def occupied(*key):
    """The same scattered rooms at both levels of detail."""
    n = 2166136261
    for k in key:
        n = (n ^ (k + 7)) * 16777619 % 2**32
        n ^= n >> 13
    n = n * 1540483477 % 2**32
    n ^= n >> 15
    return n % 100 < 16, ROOMS[n // 100 % 3]


def pane(face, s, z, w, h, key, tint=PANE, out=.05):
    on, color = occupied(*key)
    face.panel(s, z, w, h, warm(color) if on else tint, out)


def surface(m, ring, z, roof, tint, inset=.9):
    """A pale parapet cap around the roof covering."""
    m.cap(ring, z, roof)
    if m.detail:
        for face in m.walls(ring):
            face.box(face.length / 2, z, face.length, .5, .42, tint, -.25)


def punched(m, face, centers, floors, width, key, fin=True):
    for j, (z, h) in enumerate(floors):
        for i, s in enumerate(centers):
            pane(face, s, z, width, h, (key, i, j))
            if m.detail:
                face.panel(s, z + h - .32, width, .16, SILL, .09)
                face.panel(s, z - .2, width + .3, .2, SILL, .16)
                if fin and i % 2 == 0:
                    face.box(s - width / 2 - .22, z - .3, .36, .7, h + .6, CAP, .2, top=CAP)


# The wing has fifteen window rows, taller where they share the courtroom storeys.
ROWS = [(4.2, 2.1), (8.2, 2), (12, 2), (15.8, 2), (19.8, 2)] + [(24.05 + 6.15 * i, 2.15) for i in range(10)]


def chambers(m):
    m.prism(WING, -.1, 85.2, STONE, cap=False)
    surface(m, WING, 85.2, GRAVEL, CAP)
    n = len(WING)
    face = {i: m.wall(WING[i], WING[(i + 1) % n]) for i in range(n)}
    # Two street panels, the stepped corner, and the narrow ends.
    for i in (4, 8):
        w = face[i].length
        punched(m, face[i], [w * t for t in (.12, .34, .66, .88)], ROWS, 3.4, i)
    punched(m, face[13], [3.2, 7.4, 12.4, 16.8], ROWS, 3.3, 13)
    punched(m, face[12], [2.4], ROWS, 3, 12, False)
    punched(m, face[0], [5.3], ROWS, 4.4, 1, False)
    # Continuous glass at the re-entrant slots.
    for i, tone in ((6, 0), (10, 1)):
        f = face[i]
        f.panel(f.length / 2, .2, f.length - .3, 84.2, glass("4c6b70"), .06)
        for j, (z, h) in enumerate(ROWS):
            on, color = occupied(i, j, 5)
            if on:
                f.panel(f.length / 2, z, f.length - .9, h, warm(color), .1)
            if m.detail:
                f.panel(f.length / 2, z - .75, f.length - .3, .4, STEEL, .12)
    # Green crown over the middle bay.
    m.box(0, 25.1, 85.2, 18.9, 9.8, 5.1, LIME, top=GRAVEL, bottom=False)
    m.box(0, 27.6, 90.3, 11, 7.6, .5, FASCIA, top=COPPER)
    if m.detail:
        back = m.wall((9.45, 30), (-9.45, 30))
        back.row(4, 86.2, 2.6, 3.2, PANE, .8)


def loft(m, a, b, tint):
    for i in range(len(a)):
        k = (i + 1) % len(a)
        m.quad(a[i], a[k], b[k], b[i], tint)


def tower(m):
    x0, y0, x1, y1 = TOWER
    m.box(0, .25, -.1, 41.6, 40.5, 98.7, LIME, top=ROOF, bottom=False)
    # Stone shoulders flank the taller core.
    for side in (-1, 1):
        m.box(side * 18.2, .25, 98.6, 5.2, 40.5, 6.9, LIME, top=ROOF, bottom=False)
        a, b = sorted((side * 20.8, side * 19.4))
        ring = [(a, -14), (b, -14), (b, 20.5), (a, 20.5)]
        low = [(*p, 105.5) for p in ring]
        high = [(*p, 106.1 if p[1] < 0 else 109.6) for p in ring]
        loft(m, low, high, LIME)
        m.quad(*high, CAP)
    core = [(-15.6, 20.5), (-15.6, -9), (-9.6, -14.2), (-2.3, -15.4), (-2.3, -12.8),
            (2.3, -12.8), (2.3, -15.4), (9.6, -14.2), (15.6, -9), (15.6, 20.5)]
    m.prism(core, 98.6, 113.2, LIME, cap=False)
    m.wall((-2.3, -12.8), (2.3, -12.8)).panel(2.3, 98.7, 4.5, 13, DARK, .05)
    back = m.wall((20.8, 20.5), (-20.8, 20.5))
    for s in (12.7, 28.9):
        back.panel(s, 101.2, 7.2, 12.4, DARK, .08)
        back.panel(s, 95.2, 7.2, 3.2, PANE, .08)
        if m.detail:
            for i in range(11):
                back.panel(s, 101.8 + i * 1.08, 7.2, .28, STEEL, .16)
    sides(m)
    lantern(m)
    canopy(m)


def sides(m):
    """Broad courtroom glazing stacked on both flanks."""
    west = m.wall((-20.8, 20.5), (-20.8, -20))
    east = m.wall((20.8, -20), (20.8, 20.5))
    for k, face in enumerate((west, east)):
        for i in range(12 if k == 0 else 11):
            z = 100.35 - 6.15 * i
            # Broad bay, then a narrow bay toward the chambers.
            broad, slim = (26.2, 17.6) if k == 0 else (13.7, 22.3)
            for j, (s, w) in enumerate(((broad - 4, 5.2), (broad + 1.4, 5.2), (broad + 5.2, 2.2), (slim, 2.3))):
                pane(face, s, z - 4.4, w, 4.5, (k, i, j, 9), BLUE, .06)
            if m.detail:
                face.box(broad, z - 1.5, 13.2, .75, .2, SHADE, .42)
                face.panel(broad, z - 4.62, 13.2, .22, CAP, .12)
                for t in (-6.5, -1.3, 4.1, 6.5):
                    face.panel(broad + t, z - 4.4, .12, 4.5, STEEL, .11)
                face.box(slim, z - 1.5, 2.8, .6, .2, SHADE, .35)
    # Glazed joint against the chambers, and a projecting bay near the ground.
    west.panel(14.2, 4, 1.6, 81, glass("4c6b70"), .08)
    west.box(22, 7.4, 13.4, 1.6, 7, glass("48606c"), .8, top=DARK)
    if m.detail:
        for i in range(5):
            west.panel(22, 7.4 + i * 1.7, 13.4, .14, STEEL, 1.66)
    m.prism([(-31, -5.5), (-20.8, -5.5), (-20.8, 6.9), (-31, 5.4)], -.1, 3.8, STONE, cap=GRAVEL)


def lantern(m):
    """The projecting glass wall over the entrance."""
    z0, z1 = 2.6, 98.6
    m.box(0, -21.45, z0, 27.8, 2.9, z1 - z0, glass("4b6582"), top=ROOF, bottom=False)
    front = m.wall((-13.9, -22.9), (13.9, -22.9))
    # Corridors stay dim. A few public galleries glow behind the screen.
    for i in range(13):
        z = 17.3 + i * 6.15
        for j in range(7):
            on, color = occupied(i, j, 31)
            if on:
                front.panel(2 + j * 3.97, z + .7, 3.5, 3.1, warm(color), .05)
        front.panel(13.9, z - .5, 27.8, .34, STEEL, .1)
    for i in range(8):
        front.panel(.08 + i * 3.949, z0, .16, z1 - z0, STEEL, .12)
    if m.detail:
        ends = [m.wall((-13.9, -20), (-13.9, -22.9)), m.wall((13.9, -22.9), (13.9, -20))]
        for i in range(80):
            if i % 6:
                z = 17.3 + i * 1.025
                front.panel(13.9, z, 27.8, .09, STEEL, .14)
                if i % 2:
                    for end in ends:
                        end.panel(1.45, z, 2.9, .12, STEEL, .06)
        front.box(13.9, 98.6, 27.8, .12, .95, STEEL, -.1)


def canopy(m):
    """A copper roof whose deep soffit turns up toward Stewart Street."""
    def roof(x, y):
        return x, y, 116.88 - .0476 * y
    outer = [(-16.5, -25.5), (16.6, -25.5), (16.6, 20.9), (-16.5, 20.9)]
    top = [roof(*p) for p in outer]
    lip = [(x, y, z - .95) for x, y, z in top]
    inner = [(-13.2, -12.4, 110.3), (13.2, -12.4, 110.3), (15.2, 20.4, 113), (-15.2, 20.4, 113)]
    loft(m, lip, top, FASCIA)
    loft(m, inner, lip, SOFFIT)
    m.quad(*top, ROOF)
    # Roof wells, their fans, and the long central strip seen from above.
    for x in (-8.8, 8.8):
        for y, d in ((15.2, 7.2), (8.3, 4.4)):
            m.quad(*[(px, py, roof(px, py)[2] + .06) for px, py in rectangle(x, y, 6.6, d)], DARK)
            if m.detail:
                m.box(x, y, 115.6, 3.6, d * .5, .85, STEEL)
    ring = [(-3, -8.3), (2.9, -8.3), (2.9, 20.3), (-3, 20.3)]
    m.quad(*[(x, y, roof(x, y)[2] + .05) for x, y in ring], "bcb8ae")
    m.box(0, 18.3, 115.4, 5.6, 4.8, .7, GRAVEL)
    if m.detail:
        for x in range(-12, 13, 4):
            m.beam((x, -25.2, 117), (x * .82, -12.6, 110.35), .09, FASCIA, 4)


FLOORS = [(3.4, 2.1), (7.5, 2.1), (11.5, 2.1), (15.6, 2.1), (19.6, 2.1)]


def offices(m):
    """The low bar on 8th Avenue and its link to the tower."""
    m.prism(LINK, -.1, 29.7, glass("4d666e"), cap=GRAVEL)
    if m.detail:
        for a, b in ((LINK[0], LINK[1]), (LINK[4], LINK[5])):
            f = m.wall(a, b)
            for z in (7, 11, 15, 19, 23, 27):
                f.panel(f.length / 2, z, f.length, .4, STEEL, .06)
    m.prism(BAR, -.1, 32.9, STONE, cap=False)
    surface(m, BAR, 32.9, GRAVEL, CAP)
    street = m.wall(BAR[1], BAR[2])
    centers = [4.2 + 5.1 * i + (.35 if i % 2 else -.35) for i in range(17)]
    punched(m, street, centers, FLOORS, 3.5, 40)
    south = m.wall(BAR[0], BAR[1])
    north = m.wall(BAR[2], BAR[3])
    for k, face in ((41, south), (42, north)):
        punched(m, face, [face.length * .33, face.length * .67], FLOORS, 4.1, k)
        for t in (.33, .67):
            face.panel(face.length * t, 26, 4.8, 1.1, DARK, .06)
    for i in range(8):
        street.panel(6.8 + 10.2 * i, 26, 8.9, 1.1, DARK, .06)
    if m.detail:
        street.panel(street.length / 2, .05, street.length, 2.1, ashlar("77726a"), .1)
        for z in (6.7, 10.8, 14.8, 18.9, 23, 28.3):
            street.panel(street.length / 2, z, street.length, .09, SILL, .04)
            south.panel(south.length / 2, z, south.length, .09, SILL, .04)
    copper_wall(m)


def copper_wall(m):
    """The curved plaza screen leans out below its top edge."""
    crest = [(25.85, -53.2), (26.3, -44), (26.65, -37), (27, -30), (27.6, -20)]
    top = [(x, y, 30.4) for x, y in crest]
    foot = [(x - 2.7, y, 8.2) for x, y in crest]
    rear = [(x + 2.4, y, 8.2) for x, y in crest]

    def at(i, t, u, out=.06):
        lo = [p + (q - p) * t for p, q in zip(foot[i], foot[i + 1])]
        hi = [p + (q - p) * t for p, q in zip(top[i], top[i + 1])]
        x, y, z = [p + (q - p) * u for p, q in zip(lo, hi)]
        return x - out, y, z

    for i in range(4):
        m.quad(foot[i + 1], foot[i], top[i], top[i + 1], COPPER)
        m.quad(foot[i], foot[i + 1], rear[i + 1], rear[i], SOFFIT)
        for j in range(5):
            u = .1 + j * .172
            for k in range(2):
                a, b = .05 + k * .48, .47 + k * .48
                on, color = occupied(i, j, k, 77)
                m.quad(at(i, b, u), at(i, a, u), at(i, a, u + .085), at(i, b, u + .085),
                       warm(color) if on else PANE)
                if m.detail:
                    m.quad(at(i, b, u + .04, .1), at(i, a, u + .04, .1),
                           at(i, a, u + .046, .1), at(i, b, u + .046, .1), FASCIA)
    for i, end in ((0, 0), (4, 1)):
        tri = [foot[i], (top[i][0] + 1.6, top[i][1], 8.2), top[i]]
        m.tri(*(tri if not end else tri[::-1]), COPPER)
    for i in range(5):
        x, y, z = foot[i]
        m.column(x + .7, y + (.6 if i == 0 else 0), 0, .3, 8.2, CAP, 8 if m.detail else 4, cap=False)


def porch(m):
    ring = [(-13.9, -39.1), (13.8, -39.1), (13.8, -22.6), (-13.9, -22.6)]
    top = [(x, y, 15.95 if y < -30 else 15.4) for x, y in ring]
    lip = [(x, y, z - .4) for x, y, z in top]
    inner = [(-12.5, -33.6, 14.4), (12.5, -33.6, 14.4), (12.5, -22.7, 14.4), (-12.5, -22.7, 14.4)]
    m.quad(*top, COPPER)
    loft(m, lip, top, FASCIA)
    loft(m, inner, lip, SOFFIT)
    m.quad(*inner[::-1], SOFFIT)
    m.box(0, -28.2, 2.6, 24, 10.6, 11.9, LOBBY, top=False, bottom=False)
    faces = m.walls(rectangle(0, -28.2, 24, 10.6))
    faces[0].panel(12, 2.8, 5.2, 3, DARK, .08)
    for j in (1, 5, 8, 10):
        faces[0].panel(1 + j * 2, 6.2, 1.7, 2.7, warm("d8c39a"), .05)
    if m.detail:
        for f in (faces[0], faces[1], faces[3]):
            count = round(f.length / 2)
            for i in range(count + 1):
                f.panel(i * f.length / count, 2.6, .13, 11.9, STEEL, .09)
            for z in (5.8, 8.8, 11.8):
                f.panel(f.length / 2, z, f.length, .15, STEEL, .1)
    for i in range(7):
        m.column(-12.6 + 4.2 * i, -37.3, 2.6, .42, 13.1, CAP, 10 if m.detail else 4, cap=False)
    for x in (-8, 0, 8):
        m.light(x, -36, 9, 7, "ffd6a0")


def plaza(m):
    """Raised forecourt, with steps falling toward Stewart Street and 7th Avenue."""
    x1 = 24
    m.box(4.8, -39.2, .02, 74.6, 65.2, .08, PAVING, bottom=False)
    count = 8 if m.detail else 4
    for i in range(count):
        h = 2.6 * (i + 1) / count
        run = (count - 1 - i) / count
        west, south = -22.4 - 9.4 * run, -41.5 - 7.6 * run
        ring = [(west, south), (x1, south), (x1, -18.8), (west, -18.8)]
        last = i == count - 1
        below = 0 if i == 0 else 2.6 * i / count
        m.prism(ring, below, h, STEP, cap=PAVING if last else STEP)
    # Planted strips cross the steps by the offices.
    green = "6f8550"
    for y in (-43.2, -47.2):
        m.box(16.5, y, .1, 13, 1.1, 2.7 if y > -45 else 1.6, STEP, top=green, bottom=False)
    # Low lawn circle among the birches.
    n = 28 if m.detail else 12
    for r, z, tint in ((7.4, .2, STEP), (6.5, .24, green)):
        m.column(-12.6, -61.3, .1, r, z, tint, n)
    for i, (x, y) in enumerate([(-28, -53.5), (-23.5, -57), (-28, -62), (-23.5, -67), (-1.5, -54), (-1, -61),
                                (2.5, -66.5), (4, -56.5), (8.5, -62), (10, -53.5), (13.5, -67), (15, -58),
                                (19.5, -64), (21.5, -56.5)]):
        m.tree(x, y, .1, 8.6 + (i * 5 % 4) * .8, "birch")
    if m.detail:
        for x in (-28, -8, 12, 20):
            m.box(x, -69.8, .1, 2.6, .6, .5, STEP)


def build(m):
    chambers(m)
    tower(m)
    offices(m)
    porch(m)
    plaza(m)
