"""235 Second Street. Local measurements in metres. See source.json.

+X runs along Tehama and Clementina away from Second Street, +Y towards Tehama.
Zero is the street datum at the middle of the block, 10.9 m in the survey.
"""
from math import hypot, sqrt
from zlib import crc32
from art import brick, circle, glass, metal, standing_seam, window

PLACE = dict(name="235 Second Street", at=[-122.3970561, 37.7865092], angle=44.7,
             group="building", view=[-4, 4, 10, 18.1, 56, 124], detail=52,
             replace=[[[-41.9, -24.4], [42.6, -24.4], [42.6, 24], [-41.9, 24]]])

# Survey planes. The south corner is an open plaza beside the glass entrance.
W, E, S, N = -41.65, 42.8, -25.4, 22.5
PLAZA, WING_S, WING_N = -30.65, -10.4, .2
ROOF, TOP, BELT, EAVE = 26, 26.75, 8.6, 22.1
FLOORS = (9.4, 13.55, 17.7)
COURT = [(-12.8, -6.7), (3.5, -6.7), (3.5, -2), (-12.8, -2)]

BRICK = brick("b59a80")
PIER = brick("bda48a")
CREAM = "d8ccb4"
PLINTH = "c5bba6"
STEEL = metal("38433f")
DARK = glass("4c5f60")
GREEN = metal("4d8069")
ROOFING = "aaa89c"
DUCT = metal("cbc8b9")
PLANT = metal("b7b8ae")


def occupied(*key):
    """A stable, scattered fifth of the rooms."""
    return crc32(repr(key).encode()) % 100 < 20


def pane(key):
    if not occupied(*key):
        return DARK
    return window(("e0b67c", "d6b98c", "c9b795")[sum(key) % 3])


def sash(m, w, s, z, width, h, key, columns=4):
    """Industrial steel window with a limestone coloured sill."""
    w.panel(s, z, width, h, pane(key), .06)
    if not m.detail:
        return
    for i in range(1, columns):
        w.panel(s - width / 2 + width * i / columns, z, .09, h, STEEL, .11)
    w.panel(s, z + h * .66, width, .1, STEEL, .11)
    w.box(s, z - .17, width + .3, .3, .17, CREAM, .1)


def arch(m, w, s, z, width, spring, rise, tint, out):
    """Shallow brick arch, drawn as one opening."""
    n = 10 if m.detail else 5
    top = [(width * (.5 - i / n), spring + rise * sqrt(1 - (1 - 2 * i / n) ** 2)) for i in range(n + 1)]
    points = [w.pt(s - width / 2, z, out), w.pt(s + width / 2, z, out)]
    points += [w.pt(s + a, b, out) for a, b in top]
    for a, b in zip(points[1:], points[2:]):
        m.tri(points[0], a, b, tint)


def facade(m, side, w, count, ground, width, top=True, base="windows", low=0, first=0):
    """One bay rhythm for a straight part of the brick shell."""
    step = w.length / count
    for i in range(count):
        s = (i + .5) * step
        key = first + i
        for j, z in enumerate(FLOORS):
            sash(m, w, s, z + .85, width, 2.65, (side, j, key))
        if top:
            sash(m, w, s, 22.45, width, 2.4 if top is True else top, (side, 3, key))
        if base == "arch":
            if m.detail:
                arch(m, w, s, ground - .4, width + 1.3, 6.3, 1.6, PIER, .08)
            arch(m, w, s, ground - .4, width + .4, 6.1, 1.3, "2d2b2a", .14)
        elif base == "windows":
            half = (BELT - low) / 2
            for j in range(2):
                sash(m, w, s, low + .2 + j * half, width, half - .75, (side, 5 + j, key))
    if base == "windows":
        w.box(w.length / 2, ground - 2, w.length, .5, low - ground + 1.8, PLINTH, .12)
    # Flat brick piers carry through the upper floors.
    for i in range(count + 1):
        s = min(w.length - .5, max(.5, i * step))
        bottom = low if base == "windows" else ground - 1
        w.box(s, bottom, 1, .4, BELT - bottom, PIER, .06)
        if m.detail:
            w.box(s, BELT + .9, .9, .36, (EAVE if top else 21.6) - BELT - .9, PIER, .02)


def band(w, z, h, out, tint=CREAM, a=0, b=None):
    b = w.length if b is None else b
    w.box((a + b) / 2, z, b - a, out * 2, h, tint)


def duct(m, path, width=1.8, top=27.95):
    """Mitred rectangular ductwork on short roof supports."""
    left, right = [], []
    for i, (x, y) in enumerate(path):
        normals = []
        for a, b in list(zip(path, path[1:]))[max(0, i - 1):i + 1]:
            d = hypot(b[0] - a[0], b[1] - a[1])
            normals.append((-(b[1] - a[1]) / d, (b[0] - a[0]) / d))
        nx, ny = (sum(q) / len(normals) for q in zip(*normals))
        k = width / 2 / (nx * nx + ny * ny)
        left.append((x + nx * k, y + ny * k))
        right.append((x - nx * k, y - ny * k))
    for i in range(len(path) - 1):
        m.quad(*[(*p, top) for p in (right[i], right[i + 1], left[i + 1], left[i])], DUCT)
    ring = right + left[::-1]
    m.sides(ring, ROOF, ring, top, DUCT)


def fans(m, x, y, z, nx, ny, pitch=1.25, r=.5):
    if m.detail:
        for i in range(nx):
            for j in range(ny):
                m.cap(circle(x + (i - (nx - 1) / 2) * pitch, y + (j - (ny - 1) / 2) * pitch, r, 8), z + .06, "50575a")


def shell(m):
    # Brick walls. The Second Street side stops at a sloped metal top floor.
    def wall(a, b, z=-3.5, top=ROOF):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), BRICK)
        return m.wall(a, b)
    clementina = wall((PLAZA, S), (E, S))
    ramp = wall((E, S), (E, N))
    tehama = wall((E, N), (W, N), top=EAVE)
    m.quad((E, N, EAVE), (W, N, EAVE), (-40.55, N, ROOF), (E, N, ROOF), BRICK)
    second = wall((W, N), (W, WING_N), top=EAVE)
    plaza = wall((PLAZA, WING_S), (PLAZA, S))

    corner = m.wall((PLAZA, S), (-19, S))
    facade(m, 1, corner, 2, 1.2, 3.7, 1.35, "arch")
    facade(m, 1, m.wall((-19, S), (E, S)), 11, 1.1, 3.7, low=2.9, first=2)
    facade(m, 2, plaza, 3, 1.9, 3.2, 1.35, "arch")
    facade(m, 3, second, 4, 0, 2.9, False, low=1.2)
    facade(m, 4, m.wall((E, N), (-29, N)), 12, -1.4, 3.7, low=.6)
    facade(m, 4, m.wall((-29, N), (W, N)), 2, -1.2, 3.3, 1.35, low=.6, first=12)
    facade(m, 5, ramp, 8, 0, 3.4, base="plain")

    # Cream belts and the stepped cornice around the Second Street end.
    for w in (clementina, ramp, tehama, second, plaza):
        band(w, BELT, .9, .3)
    band(second, 21.25, .55, .22)
    band(second, 21.8, .4, .42)
    for w, end in ((corner, None), (plaza, None), (m.wall((-29, N), (W, N)), 11.8)):
        band(w, 23.95, .3, .3, b=end)
        band(w, 24.25, .3, .55, b=end)
    band(corner, 17.45, .4, .25)
    band(plaza, 17.45, .4, .25)
    slope = [(W + .1, N, EAVE), (W + .1, WING_N, EAVE), (-40.35, WING_N, TOP), (-40.35, N, TOP)]
    m.quad(*slope, standing_seam("454d50"))

    # Parapet with a real return down to the lower roof.
    outer = [(PLAZA - .3, S - .25), (E + .25, S - .25), (E + .25, N + .3), (-40.35, N + .3),
             (-40.35, WING_N), (PLAZA - .3, WING_N)]
    inner = [(PLAZA + .3, S + .4), (E - .4, S + .4), (E - .4, N - .4), (-39.75, N - .4),
             (-39.75, WING_N), (PLAZA + .3, WING_N)]
    m.sides(outer, ROOF - .15, outer, TOP, CREAM)
    m.cap(outer, TOP, "c8c1ae", [inner])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, "a7a294")
    m.cap(inner, ROOF, ROOFING, [COURT])


def entrance(m):
    """Green glass hall and stair wing facing the plaza."""
    x, back, top = W - .1, -22.2, 27.5
    faces = [(m.wall((x, WING_N), (x, WING_S)), -3, 7, 6), (m.wall((x, WING_S), (PLAZA, WING_S)), -3, 7, 7)]
    skin = glass("5f7f7c")
    for w, z, bays, side in faces:
        w.panel(w.length / 2, z, w.length, top - z, skin, 0)
        step = w.length / bays
        for j, floor in enumerate((*FLOORS, 21.85)):
            for i in range(bays):
                if occupied(side, j, i):
                    w.panel((i + .5) * step, floor + .5, step - .14, 3.1, window("cdbb8d"), .05)
            w.panel(w.length / 2, floor - .8, w.length, 1.15, GREEN, .08)
            if m.detail:
                w.panel(w.length / 2, floor + 2.55, w.length, .09, STEEL, .1)
        w.panel(w.length / 2, 26.1, w.length, 1.4, GREEN, .08)
        if m.detail:
            for i in range(bays + 1):
                w.box(min(w.length - .06, max(.06, i * step)), 1.4, .13, .3, top - 1.4, STEEL, .02)
            w.panel(w.length / 2, 4.9, w.length, .14, STEEL, .1)
    door = faces[1][0]
    door.panel(6.2, 1.9, 4.2, 2.65, window("bfa477"), .06)
    door.box(6.2, 4.65, 5.2, 2.2, .24, STEEL, 1.1)
    if m.detail:
        for s in (4.1, 5.5, 6.9, 8.3):
            door.panel(s, 1.9, .12, 2.75, STEEL, .11)
    # The upper box continues above the surrounding roof.
    for a, b, z in (((PLAZA, WING_S), (back, WING_S), ROOF), ((back, WING_S), (back, WING_N), ROOF),
                    ((back, WING_N), (x, WING_N), EAVE - .2)):
        w = m.wall(a, b)
        w.panel(w.length / 2, z, w.length, top - z, metal("687571"), 0)
    m.box(-32.1, -5.18, top, 20.6, 11.85, .75, metal("747a78"), top="a19f96")


def roof(m):
    # Glazed well between two raised plant walls.
    ring = COURT[::-1]
    m.sides(ring, 18, ring, ROOF, "8f8d84")
    m.cap(COURT, 18, glass("51676a"))
    if m.detail:
        for i in range(1, 9):
            m.box(-12.8 + i * 16.3 / 9, -4.35, 18, .14, 4.7, .16, STEEL)
        m.box(-4.65, -4.35, 18.02, 16.3, .16, .2, STEEL)
    for y, d in ((-1.05, 1.8), (-7.75, 1.9)):
        m.box(-10.1, y, ROOF, 5.4, d, 2.7, DUCT, bottom=False)
        m.box(.6, y, ROOF, 5.6, d, 2.7, DUCT, bottom=False)
        m.box(-4.8, y, ROOF, 5.2, .5, 1.1, PLANT, bottom=False)

    for y in (8.4, 1.3, -6, -13.6):
        m.box(12.1, y, ROOF, 8.8, 3.7, 3.45, PLANT, bottom=False)
        m.box(17.4, y, ROOF, 1.8, 4.1, 3.2, metal("9b9f99"), bottom=False)
        fans(m, 16, y, 29.45, 2, 3)
    for path, width in (
            ([(-11.5, -.15), (-11.5, 3), (-2, 12.3), (13.4, 12.3), (14.8, 10.25)], 1.9),
            ([(-8.7, -.15), (-8.7, 1), (-1.6, 8.2), (7.7, 8.2)], 1.9),
            ([(-.7, -.15), (-.7, 5), (13.4, 5), (14.8, 3.15)], 1.8),
            ([(3.4, .75), (7.7, .75)], 1.7),
            ([(-.9, -8.7), (-.9, -10), (13.4, -10), (14.8, -7.85)], 1.8),
            ([(3.4, -7.6), (7.7, -6.6)], 1.7),
            ([(-8.7, -8.7), (-8.7, -9.8), (-2, -13.7), (7.7, -13.7)], 1.9),
            ([(-11.5, -8.7), (-11.5, -10.6), (-1.5, -17.2), (13, -17.2), (14.8, -15.45)], 1.9)):
        duct(m, path, width)

    # Stair and lift enclosures, skylight and chillers.
    m.box(-16.9, -14, ROOF, 8.6, 8, 3.95, "c0b9a9", top="d0cdc2", bottom=False)
    m.box(38.5, 1.75, ROOF, 8, 5, 2.95, "c0b9a9", top="c2bfb3", bottom=False)
    m.box(37.9, -5.5, ROOF, 3.9, 7.4, 3.95, "b9b2a3", top="aaa79c", bottom=False)
    m.box(25.6, -4.65, ROOF, 11.2, 4.7, .45, metal("8e9993"), top=glass("6d8788"), bottom=False)
    for y, d in ((12.1, 2.6), (6.7, 2.7)):
        m.box(27.9, y, ROOF, 4.6, d, 1.5, PLANT, bottom=False)
        fans(m, 27.9, y, 27.5, 4, 2, 1.12, .44)
    if m.detail:
        for i in range(1, 8):
            m.box(20 + i * 1.4, -4.65, ROOF + .45, .1, 4.7, .07, "c3c8bf", bottom=False)
        duct(m, [(32.3, 7), (37.4, 6.9), (37.6, 4.25)], 1.4, 27.65)
        m.box(-29.1, 10.4, ROOF, .5, 7.2, 1.05, "bcb7a8", bottom=False)
        m.box(-27.1, 10.4, ROOF, .5, 6.8, 1.05, "bcb7a8", bottom=False)
        m.box(-25.6, 6.2, ROOF, 3.4, 1.7, .9, "bcb7a8", bottom=False)
        for x, y, w, d, h in ((-22.4, 6.5, 2.4, 2.8, 2), (-31.8, 3.6, 2.4, 3, 2), (-35.6, 2.6, 3.9, 3, .8),
                              (20.9, 7, 1.6, 3.4, 2.5), (-1.5, -20.9, 1.8, 2, 2.2), (1.6, -21.7, 2.2, 1.4, 1.6)):
            m.box(x, y, ROOF, w, d, h, PLANT, bottom=False)
        # Pale membrane repairs seen from above, simplified.
        for x, y, w, d in ((36.5, 17.4, 10, 7), (35.5, -17.7, 11, 11), (-15.5, -4.6, 3.8, 6)):
            m.quad((x - w / 2, y - d / 2, ROOF + .05), (x + w / 2, y - d / 2, ROOF + .05),
                   (x + w / 2, y + d / 2, ROOF + .05), (x - w / 2, y + d / 2, ROOF + .05), "c9c8bf")


def build(m):
    shell(m)
    entrance(m)
    roof(m)
