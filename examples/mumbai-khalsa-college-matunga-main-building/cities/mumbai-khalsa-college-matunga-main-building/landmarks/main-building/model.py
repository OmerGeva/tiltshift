"""The main building of Guru Nanak Khalsa College, Matunga East, Mumbai.

Two colonnaded wings meet at a shallow bend behind the entrance pavilion. The
origin is on the wing axis at that bend, with the forecourt on the negative Y
side. South is to the left as one faces the entrance.
"""
from math import cos, radians, sin

from art import ashlar, glass, leaf, metal, warm

BEND = radians(10.6)              # each wing swings forward from the pavilion
HALF = 9.4                        # half the wing width
SOUTH, NORTH = 49.9, 57.7         # from the bend to each end
STEP = 48.0                       # rear half of the north wing stops here
RETURN = 45.0                     # south return, from the axis to its west end
INNER = SOUTH - 18.4


def wing(side, along, out):
    """Side -1 is south, 1 is north. `out` is positive toward the forecourt."""
    return (side * (along * cos(BEND) - out * sin(BEND)), -along * sin(BEND) - out * cos(BEND))


def middle(out):
    return (0, -out / cos(BEND))


def outline(front=HALF, e=0.0):
    """Building ring, with an optional setback along both street fronts."""
    f = front + e
    return [wing(-1, SOUTH + e, f), middle(f), wing(1, NORTH + e, f), wing(1, NORTH + e, -2.3 - e),
            wing(1, STEP + e, -2.3 - e), wing(1, STEP + e, -HALF - e), middle(-HALF - e),
            wing(-1, INNER - e, -HALF - e), wing(-1, INNER - e, -RETURN - e), wing(-1, SOUTH + e, -RETURN - e)]


DRIVE = "b9ab94"
GATE = -26.5
PLAN = outline()
FOOT = PLAN[:1] + [wing(-1, 9.8, HALF), (-8, -14.9), (8, -14.9), wing(1, 9.8, HALF)] + PLAN[2:]
LOT = [wing(-1, SOUTH + 2, 17), (-10, GATE), (10, GATE), wing(1, NORTH + 1.5, 17),
       wing(1, NORTH + 1.5, -3.2), wing(1, STEP + 1, -3.2), wing(1, STEP + 1, -HALF - 1), middle(-HALF - 1),
       wing(-1, INNER - 1, -HALF - 1), wing(-1, INNER - 1, -RETURN - .8), wing(-1, SOUTH + 2, -RETURN - .8)]

PLACE = dict(
    name="Guru Nanak Khalsa College",
    at=[72.85669524, 19.02514084],
    angle=99.56,
    group="attraction",
    view=[-2, -6, 6, 18.95, 60, -118],
    detail=60,
    replace=[FOOT],
    lot=dict(ground=LOT, driveway=dict(path=[[0, -14.9], [0, GATE]], width=5.6, color="b9ab94")),
)

CREAM = "efe3c0"
TRIM = "f8efd6"
SHADE = "d9cfb4"
MAUVE = "cdbdae"
STONE = ashlar("b5a88c")
STONE_DARK = ashlar("9c9079")
SIGN = "d8bfa6"
PANE = glass("39464d")
LAMP = warm("4a4f4c")
GRILLE = metal("2f3435")
DARK = "3b3831"
DECK = "b7ae9b"
UNIT = metal("a7acaa")

BASE = 4.9                        # top of the stone ground storey
RAIL = 5.95
UPPER = 9.0                       # second verandah floor
BEAM = 13.0                       # underside of the entablature
CORNICE = 14.35
ROOF = 14.4
PARAPET = 15.1
BACK = HALF - 2.9                 # verandah back wall
BAYS = {-1: 10, 1: 12}
FIRST = 9.9


def bays(side):
    """Column lines between the pavilion and the solid end bay."""
    last = (SOUTH if side < 0 else NORTH) - 3.2
    n = BAYS[side]
    return [FIRST + (last - FIRST) * i / n for i in range(n + 1)]


def face(m, side, out):
    """A wall in reading order, and a function from wing distance to wall distance."""
    end = SOUTH if side < 0 else NORTH
    a, b = wing(side, 0, out), wing(side, end, out)
    if side < 0:
        w = m.wall(b, a)
        return w, lambda s: end - s
    return m.wall(a, b), lambda s: s


def occupied(*key):
    """A few rooms stay lit. The same ones at both detail levels."""
    a, b, c = key
    return (a * 5 + b * 7 + c * 11 + b * b * 3 + b * c * 5) % 19 < 3


def sash(m, w, s, z, width, h, lit, out=.05, frame=TRIM):
    if m.detail:
        w.panel(s, z - .1, width + .24, h + .2, frame, out)
    w.panel(s, z, width, h, LAMP if lit else PANE, out + .04)
    if m.detail:
        w.panel(s, z + h * .62, width, .08, frame, out + .07)
        w.panel(s, z, .08, h, frame, out + .07)


def shell(m):
    """Ground storey, recessed upper storeys, and the roof slab over the verandahs."""
    m.prism(PLAN, 0, BASE, STONE, cap=SHADE)
    upper = outline(BACK)
    m.prism(upper, BASE, BEAM, CREAM, cap=False)
    m.prism(PLAN, BEAM, CORNICE, TRIM, cap=False)
    # Verandah ceiling, seen from the forecourt.
    for side in (-1, 1):
        end = SOUTH if side < 0 else NORTH
        ring = [wing(side, 1, HALF), wing(side, end, HALF), wing(side, end, BACK), wing(side, 1, BACK)]
        ring = ring if side < 0 else ring[::-1]
        m.cap(ring, BEAM, SHADE)
    wide = outline(e=.38)
    m.prism(wide, CORNICE - .3, CORNICE, TRIM, cap=False, bottom=m.detail)
    m.cap(wide, CORNICE, TRIM, [PLAN[::-1]])
    m.sides(PLAN, CORNICE, PLAN, PARAPET, CREAM)
    inside = outline(HALF, -.35)
    m.cap(PLAN, PARAPET, TRIM, [inside[::-1]])
    m.sides(inside[::-1], ROOF, inside[::-1], PARAPET, SHADE)
    m.cap(inside, ROOF, DECK)


def column(m, x, y, top=BEAM):
    n = 10 if m.detail else 6
    if m.detail:
        m.column(x, y, RAIL, .56, .22, TRIM, n)
    m.column(x, y, RAIL, .43, top - RAIL - .9, TRIM, n, .37, cap=False)
    # A flared bell and square abacus stand in for the leafy capital.
    m.column(x, y, top - .9, .38, .7, TRIM, n, .62, cap=False)
    if m.detail:
        m.column(x, y, top - .95, .46, .12, TRIM, n)
        m.column(x, y, top - .58, .53, .1, SHADE, n, .6)


def verandah(m, side):
    lines = bays(side)
    front, at = face(m, side, HALF)
    rear, _ = face(m, side, BACK)
    end = SOUTH if side < 0 else NORTH
    turn = front.angle
    # The end bay is solid, carried up to the entablature.
    x, y = wing(side, end - 1.6, HALF - 1.46)
    m.box(x, y, BASE, 3.2, 2.9, BEAM - BASE, CREAM, turn, top=False, bottom=False)
    for z, tall in ((5.75, 2.1), (9.9, 1.9)):
        sash(m, front, at(end - 1.6), z, 1.25, tall, occupied(side + 2, 40, int(z)), .06)
    front.box((at(lines[0]) + at(end)) / 2, BASE - .28, end - lines[0], .5, .28, STONE_DARK, .08)
    # Upper floor slab with its deep paneled balustrade, and the lower one.
    span, mid = lines[-1] - lines[0] + 2, (lines[-1] + lines[0]) / 2 - 1
    x, y = wing(side, mid, HALF - 1.6)
    m.box(x, y, UPPER - .35, span, 2.7, .35, CREAM, turn)
    front.box(at(mid), UPPER - .4, span, .24, 1.45, CREAM, -.3)
    front.box(at(mid), BASE, span, .24, RAIL - BASE, CREAM, -.3)
    for i, s in enumerate(lines):
        x, y = wing(side, s, HALF - .5)
        if 0 < i < len(lines) - 1:
            m.box(x, y, BASE, 1.02, .98, RAIL - BASE, TRIM, turn, bottom=False)
            column(m, x, y)
    for i, (a, b) in enumerate(zip(lines, lines[1:])):
        s = (a + b) / 2
        if m.detail:
            front.panel(at(s), 9.02, 2.35, .72, MAUVE, -.14)
            front.panel(at(s), 9.22, .32, .32, TRIM, -.11)
            front.panel(at(s), 5.15, 2.2, .52, MAUVE, -.14)
        for f, (z, tall) in enumerate(((6.35, 1.75), (10.45, 1.75))):
            sash(m, rear, at(s), z, 1.75, tall, occupied(side + 2, i, f))
        # Broad ground-floor openings between plain stone piers, behind grilles.
        lit = occupied(side + 2, i, 5)
        front.panel(at(s), .85, 2.65, 3.25, PANE, .05)
        if lit:
            front.panel(at(s), 2.6, 2.4, 1.4, LAMP, .09)
        if m.detail:
            front.panel(at(s), 2.38, 2.65, .16, STONE, .13)
            for j in range(5):
                front.panel(at(s) - 1.06 + j * .53, .85, .055, 3.25, GRILLE, .12)
            for z in (1.5, 3.2):
                front.panel(at(s), z, 2.65, .055, GRILLE, .12)
            front.box(at(s), .62, 2.95, .3, .2, STONE_DARK, .08)
    if m.detail:
        for i in range(round((end - lines[0]) / .62)):
            front.box(at(lines[0] + .4 + i * .62), CORNICE - .5, .28, .3, .19, TRIM, .12)
        front.panel((at(lines[0]) + at(end)) / 2, BEAM + .42, end - lines[0], .07, SHADE, .04)
    for i in range(1, len(lines) - 1, 3):
        x, y = wing(side, (lines[i] + lines[i + 1]) / 2, HALF - 1.5)
        m.light(x, y, 8.1, 4.2, "ffd59a")
        m.light(x, y, 12.3, 4.0, "ffd59a")


def plain(m, a, b, seed, margin=1.5, skip=()):
    """Three regular storeys for the courtyard and return elevations."""
    w = m.wall(a, b)
    n = max(1, round((w.length - 2 * margin) / 3.7))
    pitch = (w.length - 2 * margin) / n
    w.box(w.length / 2, BASE - .15, w.length, .34, .25, TRIM, .02)
    if m.detail:
        w.box(w.length / 2, UPPER - .2, w.length, .26, .2, TRIM, .02)
    for i in range(n):
        s = margin + pitch * (i + .5)
        for f, z in enumerate((1.35, 5.95, 10.0)):
            lit = occupied(seed, i, f)
            sash(m, w, s, z, 1.7, 2.0, lit)
            if m.detail:
                w.box(s, z + 2.2, 2.2, .75, .12, TRIM, .3)


def pavilion(m):
    """Projecting entrance block, with two giant columns between solid piers."""
    y, back, w = -14.6, -7.0, 8.0
    depth = back - y
    # Stone storey, open in the middle.
    for s in (-1, 1):
        m.box(s * 5.75, (y + back) / 2, 0, 4.5, depth, BASE, STONE, top=False, bottom=False)
        m.box(s * 6.3, y + 2.1, BASE, 3.4, 4.2, BEAM - BASE, CREAM, top=False, bottom=False)
    m.box(0, y + .55, 3.55, 7, 1.1, BASE - 3.55, STONE)
    m.quad((-3.5, y + 1.1, 3.6), (-3.5, back, 3.6), (3.5, back, 3.6), (3.5, y + 1.1, 3.6), SHADE)
    front = m.wall((-w, y), (w, y))
    front.panel(w, 3.62, 6.7, 1.12, SIGN, .05)
    # Entrance hall at the back of the porch.
    hall = m.wall((-3.5, -9.75), (3.5, -9.75))
    hall.panel(3.5, 0, 7, 3.6, DARK, .02)
    hall.panel(3.5, .1, 3.0, 2.7, LAMP, .08)
    if m.detail:
        for s in (.6, 1.65, 5.35, 6.4):
            x, yy = hall.xy(s, .5)
            m.column(x, yy, 0, .24, 3.6, STONE, 8)
        for i in range(9):
            hall.panel(2.0 + i * .375, .1, .05, 2.7, GRILLE, .12)
        # Courses of the stone storey.
        for z in (.75, 1.45, 2.15, 2.85, 3.55, 4.25):
            for s in (2.25, 13.75):
                front.panel(s, z, 4.5, .045, "8d826c", .025)
    m.light(0, y + 1.8, 3.0, 5.0, "ffce8f")
    m.box(0, y + .1, BASE - .05, 2 * w + .35, .55, .3, TRIM)
    # Loggia floor, back wall and the two storeys within it.
    m.box(0, (y + back) / 2, BASE, 2 * w, depth, .25, SHADE, bottom=False)
    m.quad((-4.6, y + 3.6, BASE), (4.6, y + 3.6, BASE), (4.6, y + 3.6, BEAM), (-4.6, y + 3.6, BEAM), CREAM)
    inner = m.wall((-4.6, y + 3.6), (4.6, y + 3.6))
    for k, s in enumerate((1.35, 4.6, 7.85)):
        inner.panel(s, 5.3, 1.7, 2.65, LAMP if k == 1 else PANE, .05)
        inner.panel(s, 9.75, 1.7, 2.45, LAMP if k == 0 else PANE, .05)
    inner.box(4.6, UPPER - .5, 9.2, 1.7, 1.5, CREAM, .8)
    front.box(w, BASE, 9.2, .3, .95, CREAM, -.45)
    if m.detail:
        for j in range(24):
            inner.panel(1.0 + j * .313, UPPER + .15, .11, .55, SHADE, 1.68)
        for s in (2.95, 6.25):
            for d in (-.24, .24):
                x, yy = inner.xy(s + d, 1.2)
                m.column(x, yy, 5.9, .15, 2.6, TRIM, 7)
    for s in (-1, 1):
        m.box(s * 3.75, y + .62, BASE, 1.15, 1.05, 1.05, TRIM, bottom=False)
        column(m, s * 3.75, y + .62)
        # Narrow openings in the piers.
        sash(m, front, w + s * 6.3, 5.75, .85, 2.35, s > 0, .05)
        sash(m, front, w + s * 6.3, 10.75, .6, 1.0, False, .05)
        front.panel(w + s * 6.3, 1.0, .95, 2.75, PANE, .05)
        side = m.wall((w, y), (w, back)) if s > 0 else m.wall((-w, back), (-w, y))
        t = 2.4 if s > 0 else depth - 2.4
        side.panel(t, 1.0, 1.5, 2.7, PANE, .05)
        sash(m, side, t, 5.75, 1.45, 2.35, False, .05)
        if m.detail:
            side.panel(t, 10.55, 1.9, 1.2, SHADE, .05)
            for j in range(4):
                front.panel(w + s * 6.3 - .36 + j * .24, 1.0, .045, 2.75, GRILLE, .1)
                side.panel(t - .57 + j * .38, 1.0, .05, 2.7, GRILLE, .1)
                side.panel(t - .57 + j * .38, 5.75, .045, 1.2, GRILLE, .16)
    m.light(0, y + 1.6, 7.6, 4.2, "ffd59a")
    m.light(0, y + 1.6, 12.1, 4.2, "ffd59a")
    # Entablature, parapet and a stepped attic over the portico.
    cy, d = (y + back) / 2, depth
    m.box(0, cy, BEAM, 2 * w, d, CORNICE - BEAM, TRIM, top=False)
    m.box(0, cy - .2, CORNICE - .3, 2 * w + .84, d + .4, .34, TRIM, bottom=m.detail)
    m.box(0, cy, CORNICE, 2 * w, d, 1.75, CREAM, top=DECK, bottom=False)
    m.box(0, cy - .05, 15.98, 2 * w + .24, d + .14, .2, TRIM, top=DECK)
    m.box(0, y + 1.5, 16.1, 10.4, 2.7, .75, CREAM, top=TRIM, bottom=False)
    m.box(0, y + 1.5, 16.85, 7.6, 2.5, .7, CREAM, top=TRIM, bottom=False)
    if m.detail:
        for i in range(27):
            front.box(.35 + i * .588, CORNICE - .5, .28, .3, .19, TRIM, .12)
        front.panel(w, BEAM + .42, 2 * w, .07, SHADE, .04)
        front.panel(w, 17.0, 6.6, .36, SHADE, -.19)
    # Rounded urns on the attic face.
    for s in (-5.95, 5.95):
        n, rows = (9, 5) if m.detail else (5, 3)
        m.ellipsoid(s, y - .12, 14.75, .38, .38, .85, TRIM, n, rows)
    m.wire((0, y + 1.5, 17.5), (0, y + 1.5, 21.6), .06, metal("d5d6d0"))


def roofs(m):
    """The prayer hall and service rooms, in illustrative positions."""
    x, y = wing(1, 31, -1.6)
    turn = -BEND
    m.box(x, y, ROOF, 22, 10.5, 3.7, CREAM, turn, top=DECK, bottom=False)
    m.box(x, y, ROOF + 3.7, 22.7, 11.2, .25, TRIM, turn, top=DECK, bottom=m.detail)
    ring = [wing(1, 20, 3.65), wing(1, 42, 3.65), wing(1, 42, -6.85), wing(1, 20, -6.85)]
    for k in (0, 2):
        w = m.wall(ring[k], ring[k + 1])
        for i in range(6):
            s = 1.85 + i * 3.66
            lit = i in (1, 4) and k == 0
            sash(m, w, s, ROOF + 2.25, 1.6, .85, lit)
            if m.detail:
                w.panel(s, ROOF + .15, 1.35, 1.75, PANE, .06)
    for side, s, out, a, b, h in ((-1, 27, -4.6, 5.2, 4.2, 2.6), (-1, 45, -20, 4.6, 4.8, 2.6)):
        x, y = wing(side, s, out)
        m.box(x, y, ROOF, a, b, h, CREAM, BEND, top=DECK, bottom=False)
        m.box(x, y, ROOF + h, a + .5, b + .5, .18, TRIM, BEND, bottom=m.detail)
    for side, s, out in ((-1, 34, -4.2), (-1, 36.3, -4.2), (-1, 40, -33)):
        x, y = wing(side, s, out)
        m.column(x, y, ROOF, .85, 1.7, "34383a", 12 if m.detail else 6, .8)
    if m.detail:
        for side, s, out in ((-1, 16, -5.5), (-1, 18, -5.5), (-1, 44, -28), (1, 14.5, -5.5), (1, 46, 5)):
            x, y = wing(side, s, out)
            m.box(x, y, ROOF, 1.2, .8, .9, UNIT, -side * BEND, bottom=False)


def grounds(m):
    m.quad((-2.8, GATE, .06), (2.8, GATE, .06), (2.8, -13.2, .06), (-2.8, -13.2, .06), DRIVE)
    m.quad((-3.5, -14.6, .07), (3.5, -14.6, .07), (3.5, -9.7, .07), (-3.5, -9.7, .07), DRIVE)
    hedge = leaf("5f7f45")
    for s in (-1, 1):
        m.box(s * 3.5, -20.8, 0, .7, 10.6, .7, hedge, bottom=False)
    for side in (-1, 1):
        for k, s in enumerate((17.5, 28.5, 39.5, 50.5) if side > 0 else (17.5, 28.5, 39.5)):
            x, y = wing(side, s, 14.6)
            m.tree(x, y, 0, 8.6 + .7 * ((k * 5) % 3), "palm")


def build(m):
    shell(m)
    for side in (-1, 1):
        verandah(m, side)
    pavilion(m)
    # Remaining elevations, counterclockwise from the north end.
    p = PLAN
    for k in (2, 5, 6, 7, 8, 9):
        plain(m, p[k], p[(k + 1) % len(p)], k)
    roofs(m)
    grounds(m)
