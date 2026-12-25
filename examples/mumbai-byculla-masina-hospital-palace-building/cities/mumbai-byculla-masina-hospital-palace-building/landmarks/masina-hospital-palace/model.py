"""Masina Hospital, the former Sans Souci, in Byculla.

The garden front faces north. It lies on the negative Y side here, so the
model is turned by half a circle. The plan follows one Open Buildings outline.
All heights are estimates from storey counts and doors in public photographs.
"""
from math import cos, pi, sin

from art import glass, standing_seam, warm

PLACE = dict(
    name="Masina Hospital",
    at=[72.83623834, 18.97420579],
    angle=181.56,
    group="attraction",
    view=[0, -6, 6, 19.45, 60, 156],
    detail=60,
    replace=[[[-14.65, -21.85], [14.65, -21.85], [14.65, -11.7], [22.67, -11.7],
              [22.67, -2.74], [14.65, -2.74], [14.65, 4.65], [18.5, 4.65],
              [18.5, 21.85], [-20.32, 21.85], [-20.32, -2.7], [-24.1, -2.7],
              [-24.1, -11.66], [-14.65, -11.66]]],
    lot=dict(ground=[[-16, -23.2], [-8, -23.2], [-8, -28], [8.8, -28], [8.8, -23.2], [16, -23.2],
                     [24, -13.5], [24, -1.5], [19.8, 3], [19.8, 23.2], [-21.6, 23.2],
                     [-21.6, -1], [-25.4, -1.5], [-25.4, -13.5]], surface="plaza"),
)

OCHRE = "e3cc88"
CREAM = "f0e9d8"
BLUSH = "e4d6ca"
SHADE = "cdb676"
STAIN = "8d8371"
FRAME = "f7f3e8"
ROOF = standing_seam("6b6761")
RIDGE = "827d75"
FASCIA = "3f3c39"
PANE = glass("394851")
LAMP = warm("394851")
DARK = "4a4238"
PAVE = "b9ac97"

EAVE, LOW = 14.9, 13.5            # main block, then the wings and rear flanks
BELT = 8.15
SILL, SPRING = 4.15, 3.3          # arched windows of the principal floor
SILL2, HIGH, SHORT = 9.35, 2.95, 2.3         # square windows above
BAY = 29.3 / 9


def lit(floor, i, seed):
    return (i * 7 + floor * 5 + seed * 3) % 9 in (0, 4)


def bars(m, w, s, z, width, h, across, up):
    for i in range(1, across):
        w.panel(s - width / 2 + width * i / across, z, .065, h, FRAME, .19)
    for i in range(1, up):
        w.panel(s, z + h * i / up, width, .065, FRAME, .2)


def arched(m, w, s, on, width=1.75):
    n = 8 if m.detail else 5
    if m.detail:
        w.arch(s, SILL - .1, width + .42, SPRING + .31, FRAME, .1, n)
    w.arch(s, SILL, width, SPRING, LAMP if on else PANE, .15, n)
    if m.detail:
        bars(m, w, s, SILL, width, SPRING - width / 2, 4, 3)
        centre = SILL + SPRING - width / 2
        for a in (pi / 4, pi / 2, 3 * pi / 4):
            m.beam(w.pt(s, centre, .19), w.pt(s + cos(a) * width / 2, centre + sin(a) * width / 2, .19),
                   .035, FRAME, 3)


def square(m, w, s, on, high, width=1.5):
    w.panel(s, SILL2, width, high * .64, LAMP if on else PANE, .15)
    w.panel(s, SILL2 + high * .64, width, high * .36, FRAME, .15)      # latticed transom
    if m.detail:
        w.panel(s, SILL2 - .1, width + .24, high + .2, FRAME, .1)
        bars(m, w, s, SILL2, width, high * .64, 4, 3)
        for k in (1, 2, 3):
            w.panel(s - width / 2 + width * k / 4, SILL2 + high * .68, width / 7, high * .24, "c9c5b8", .19)
        w.box(s, SILL2 + high + (.42 if high == HIGH else .24), width + .75, .3, .14, CREAM, .15)  # lintel moulding


def balustrade(m, w, s, width=1.95):
    w.panel(s, SILL - 1, width, .86, CREAM, .1)
    w.box(s, SILL - .17, width + .1, .34, .16, FRAME, .16)
    if m.detail:
        w.box(s, SILL - 1.1, width + .1, .3, .13, FRAME, .15)
        for k in range(6):
            w.panel(s + width * ((k + .5) / 6 - .5), SILL - .97, .17, .8, SHADE, .17)


def facade(m, a, b, n, seed, top=LOW, front=False):
    w = m.wall(a, b)
    pitch = w.length / n
    # The upper storey is a pale skin between ochre pilasters and cornice.
    w.panel(w.length / 2, BELT, w.length, top - 1.35 - BELT, BLUSH, .04)
    if front or top == EAVE:
        w.panel(w.length / 2, top - .85, w.length, .85, BLUSH, .04)
    if front:
        # The belt breaks across the three middle bays, above the porch.
        for s in (1.5 * pitch, 7.5 * pitch):
            w.box(s, BELT, 3 * pitch + .15, .62, .32, STAIN, .3, top=CREAM)
    else:
        w.box(w.length / 2, BELT, w.length, .5, .3, STAIN, .25, top=CREAM)
    w.box(w.length / 2, top - 1.3, w.length, .42, .34, OCHRE, .21)
    for i in range(n + 1):
        edge = i in (0, n)
        wide = .85 if front and i in (3, 6) else .5
        s = min(max(i * pitch, .25), w.length - .25)
        if m.detail or front or edge:
            w.box(s, BELT + .3, wide, .22, top - 1.6 - BELT, OCHRE, .11)
            w.box(s, 0, wide, .24, BELT, OCHRE, .12)
        if m.detail and front:
            w.box(s, 0, wide + .22, .42, .75, CREAM, .21)
            w.box(s, BELT - .5, wide + .16, .34, .2, CREAM, .17)
    for i in range(n):
        s = (i + .5) * pitch
        middle = front and i == 4
        if m.detail:
            w.panel(s, SILL - .1, pitch - .75, BELT - SILL - .15, CREAM, .05)
        arched(m, w, s, lit(0, i, seed))
        if middle:
            on = lit(1, i, seed)
            w.arch(s, SILL2 - .1, 2.05, 3.65, FRAME, .1, 8 if m.detail else 5)
            w.arch(s, SILL2, 1.8, 3.45, LAMP if on else PANE, .15, 8 if m.detail else 5)
            if m.detail:
                bars(m, w, s, SILL2, 1.8, 2.55, 5, 3)
                w.panel(s, SILL2 + 1.85, 1.8, .16, FRAME, .21)
        else:
            square(m, w, s, lit(1, i, seed), HIGH if top == EAVE else SHORT)
        if front and not 3 <= i <= 5 or m.detail and i % 2 == seed % 2 and not front:
            balustrade(m, w, s)
        if not (front and 3 <= i <= 5):
            w.arch(s, .1, 1.55, 2.35, DARK, .1, 6 if m.detail else 3)
    if front:
        for i in (3, 4, 5):
            w.panel((i + .5) * pitch, .1, 1.9, 2.75, PANE if i != 4 else LAMP, .1)
            if m.detail:
                w.box((i + .5) * pitch, 2.85, 2.2, .2, .15, FRAME, .1)
        # An entrance board, left blank.
        w.box(4.5 * pitch, 8.0, 5, .14, 1.05, "d5e3e6", .42)
        if m.detail:
            for s in (.75, 3 * pitch, 6 * pitch, w.length - .75):
                m.beam(w.pt(s, .3, .4), w.pt(s, top - .1, .4), .07, "b8ad95", 5)


def hip(m, west, south, east, north, z, rise, open_side=None):
    """A low hipped sheet roof. An open side runs level into a taller wall."""
    # Thin dark eave, then the slopes a little above it.
    x, y = (west + east) / 2, (south + north) / 2
    m.box(x, y, z - .02, east - west, north - south, .16, FASCIA, top=False)
    z += .14
    along = not open_side and north - south > east - west
    half = (east - west if along else north - south) / 2
    if along:
        p, q = (x, south + half, z + rise), (x, north - half, z + rise)
        m.quad((east, south, z), (east, north, z), q, p, ROOF)
        m.quad((west, north, z), (west, south, z), p, q, ROOF)
        m.tri((west, south, z), (east, south, z), p, ROOF)
        m.tri((east, north, z), (west, north, z), q, ROOF)
        ridge = p, q
    else:
        left = west if open_side == "west" else west + half
        right = east if open_side == "east" else east - half
        p, q = (left, y, z + rise), (right, y, z + rise)
        m.quad((west, south, z), (east, south, z), q, p, ROOF)
        m.quad((east, north, z), (west, north, z), p, q, ROOF)
        if open_side != "west":
            m.tri((west, north, z), (west, south, z), p, ROOF)
        if open_side != "east":
            m.tri((east, south, z), (east, north, z), q, ROOF)
        ridge = p, q
    for a, b in ((ridge,) if not m.detail else (
            ridge, ((west, south, z), ridge[0]), ((east, north, z), ridge[1]),
            ((east, south, z), ridge[0 if along else 1]),
            ((west, north, z), ridge[1 if along else 0]))):
        if not open_side or (a, b) == ridge or abs(a[0]) > 20:
            m.beam(a, b, .15, RIDGE, 4)


def lean(m, wall, edge, south, north, z, rise):
    """A lean-to roof from the main wall down to a rear flank."""
    lo, hi = sorted((wall, edge))
    m.box((lo + hi) / 2, (south + north) / 2, z - .02, hi - lo, north - south, .16, FASCIA, top=False)
    z += .14
    step = min(abs(edge - wall), (north - south) / 2) * .8
    a, b = (edge, south, z), (edge, north, z)
    c, d = (wall, north - step, z + rise), (wall, south + step, z + rise)
    if edge > wall:
        m.quad(a, b, c, d, ROOF)
        m.tri((wall, south, z), a, d, ROOF)
        m.tri(b, (wall, north, z), c, ROOF)
    else:
        m.quad(b, a, d, c, ROOF)
        m.tri(a, (wall, south, z), d, ROOF)
        m.tri((wall, north, z), b, c, ROOF)


def house(m):
    for west, south, east, north, top in (
            (-14.65, -21.85, 14.65, 21.85, EAVE),
            (14.65, -11.7, 22.67, -2.74, LOW), (-24.1, -11.66, -14.65, -2.7, LOW),
            (14.65, 4.65, 18.5, 21.85, LOW), (-20.32, -2.7, -14.65, 21.85, LOW)):
        m.box((west + east) / 2, (south + north) / 2, 0, east - west, north - south, top,
              OCHRE, top=False, bottom=False)
    facade(m, (-14.65, -21.85), (14.65, -21.85), 9, 1, EAVE, True)
    for seed, (a, b, n, top) in enumerate((
            ((14.65, -21.85), (14.65, -11.7), 3, EAVE), ((14.65, -11.7), (22.67, -11.7), 2, LOW),
            ((22.67, -11.7), (22.67, -2.74), 2, LOW), ((22.67, -2.74), (14.65, -2.74), 2, LOW),
            ((14.65, -2.74), (14.65, 4.65), 2, EAVE), ((14.65, 4.65), (18.5, 4.65), 1, LOW),
            ((18.5, 4.65), (18.5, 21.85), 5, LOW), ((18.5, 21.85), (14.65, 21.85), 1, LOW),
            ((14.65, 21.85), (-14.65, 21.85), 9, EAVE), ((-14.65, 21.85), (-20.32, 21.85), 2, LOW),
            ((-20.32, 21.85), (-20.32, -2.7), 7, LOW), ((-20.32, -2.7), (-24.1, -2.7), 1, LOW),
            ((-24.1, -2.7), (-24.1, -11.66), 2, LOW), ((-24.1, -11.66), (-14.65, -11.66), 3, LOW),
            ((-14.65, -11.66), (-14.65, -21.85), 3, EAVE)), 2):
        facade(m, a, b, n, seed, top)
    hip(m, -15.4, -22.6, 15.4, 22.6, EAVE, 2.35)
    hip(m, 14.65, -12.3, 23.27, -2.14, LOW, 1.1, "west")
    hip(m, -24.7, -12.26, -14.65, -2.1, LOW, 1.1, "east")
    lean(m, 14.65, 19.1, 4.05, 22.45, LOW, 1.05)
    lean(m, -14.65, -20.92, -2.1, 22.45, LOW, 1.05)
    if m.detail:
        # Gutter brackets under the garden eave.
        for i in range(10):
            m.box(-14.4 + i * 3.2, -22.2, EAVE - .32, .12, .7, .3, FRAME)


def porch(m):
    x, near, far = .4, -22.1, -27
    m.box(x, (near + far) / 2, 4.05, 11.6, near - far, .2, "aaa08c")
    m.box(x, far + .2, 3.5, 11.8, .42, .95, OCHRE)
    for dx in (-5.6, -1.87, 1.87, 5.6):
        m.box(x + dx, far + .3, 0, .55, .6, 3.55, OCHRE)
        m.box(x + dx, (near + far) / 2, 3.6, .36, near - far, .5, OCHRE)
        if m.detail:
            m.box(x + dx, far + .3, 0, .75, .8, .9, CREAM)
    if m.detail:
        m.box(x + 3.75, far + .3, 0, 3.4, .3, .95, CREAM)
    for dx in (-3, 3):
        m.light(x + dx, -24.6, 1.9, 2, "ffcf94")
    # A bare white pole stands by the porch in the photographs.
    m.beam((4.6, -27.6, 0), (4.6, -27.6, 8.2), .055, FRAME, 5)


def grounds(m):
    # Forecourt paving only. The live map already draws the oval garden.
    m.box(.4, -24.8, .02, 15.6, 5.8, .1, PAVE)
    for x, y, h in ((18.8, -16.2, 11.5), (-19.2, -16.2, 11)):
        m.tree(x, y, 0, h, "oak")


def build(m):
    house(m)
    porch(m)
    grounds(m)
