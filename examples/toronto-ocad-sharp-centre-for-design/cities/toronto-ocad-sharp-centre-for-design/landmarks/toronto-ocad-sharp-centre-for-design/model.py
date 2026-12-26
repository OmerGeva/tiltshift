"""The Sharp Centre for Design, a speckled box on pencil legs above McCaul Street.

+Y runs up McCaul Street, +X faces the street. Plan dimensions come from the
City of Toronto massing record. Pixels, windows and small equipment are original.
"""
from random import Random

from art import (brick, curtain, glass, metal, rectangle, standing_seam, turf, warm)


# Slab and lower building: west, south, east, north.
SLAB = (-15.67, -42.31, 15.67, 42.31)
HALL = (-28.95, -9.1, 10.1, 55.4)
WING = (-26.4, 55.4, 10.1, 93.0)
UNDER, ROOF, COPING, PEAK = 26.0, 34.75, 35.3, 40.6

PLACE = dict(name="Sharp Centre for Design", at=[-79.39117925, 43.65295658],
             group="attraction", angle=16.807, view=[2, 6, 15, 18.0, 64, -60],
             detail=95,
             replace=[[[-15.67, -42.31], [15.67, -42.31], [15.67, 42.31], [10.1, 42.31],
                       [10.1, 93.0], [-26.4, 93.0], [-26.4, 55.4], [-28.95, 55.4],
                       [-28.95, -9.1], [-15.67, -9.1]]],
             lot=dict(ground=[[-16.7, -43.3], [16.7, -43.3], [16.7, 43.3], [11.2, 43.3],
                              [11.2, 94], [-27.4, 94], [-27.4, 56.4], [-29.95, 56.4],
                              [-29.95, -10.1], [-16.7, -10.1]], surface="plaza"))

WHITE = metal("f3f3ee")
SOFFIT = metal("dcdcd8")
BLACK = metal("24262a")
PANE = glass("60717d")
TABLE_PANE = glass("8c9ea8")
DARK = standing_seam("3b3d42")
BRICK = brick("9c5640")
STONE = "b9ab98"
FRAME = metal("4b4d4d")
GRAVEL = "8d8b85"
MEMBRANE = "8f9692"
DUCT = metal("d3d6d5")
RED = metal("c4232b")

YELLOW, INK, PEARL, BLUE, PURPLE, OXBLOOD = map(
    metal, ("f0c02c", "2b2d33", "e9e9e4", "2f8fc9", "6b4290", "9c2a2c"))

# Foot and head of each leg. The feet stand apart, the heads meet in pairs.
LEGS = [
    ((-12.57, -11.39), (-8.35, -11.40), YELLOW), ((-2.53, -11.40), (-6.75, -11.40), YELLOW),
    ((3.28, -12.88), (6.18, -11.90), INK), ((11.96, -9.91), (7.75, -11.36), PEARL),
    ((-12.60, -37.27), (-8.40, -34.70), INK), ((-2.62, -37.29), (-6.80, -34.70), BLUE),
    ((3.47, -38.27), (6.97, -34.80), INK), ((11.66, -30.12), (8.18, -33.60), PURPLE),
    ((14.50, 7.25), (8.80, 10.75), OXBLOOD), ((14.50, 15.56), (8.80, 12.05), INK),
    ((14.52, 30.05), (8.82, 33.55), YELLOW), ((14.52, 38.36), (8.82, 34.86), INK),
]


def block(m, bounds, z, top, tint, cap=None, bottom=False):
    w, s, e, n = bounds
    m.box((w+e)/2, (s+n)/2, z, e-w, n-s, top-z, tint, top=cap, bottom=bottom)


def tray(m, ring, inner, z, top, tint, roof, floor):
    """Walls with a coping and a sunken roof."""
    m.sides(ring, z, ring, top, tint)
    m.cap(ring, top, tint, holes=[inner[::-1]])
    m.sides(inner[::-1], roof, inner[::-1], top, tint)
    m.cap(inner, roof, floor)


def pixels(m):
    """Loose black squares and two floors of scattered windows on one shared grid."""
    ring = rectangle(0, 0, 31.34, 84.62)
    rows, pitch = 10, (COPING-UNDER)/10
    for j, face in enumerate(m.walls(ring)):
        rng = Random(100+j)
        cols = round(face.length/pitch)
        step = face.length/cols
        taken = set()
        for floor, base in enumerate((1, 5)):
            c = 1+rng.randrange(3)
            while c < cols-2:
                r = base+rng.randrange(3)
                taken |= {(c+a, r+b) for a in (0, 1) for b in (0, 1)}
                lit = rng.random() < .24
                face.panel((c+1)*step, UNDER+r*pitch+.07, 2*step-.16, 2*pitch-.14,
                           warm("9c9a8e") if lit else TABLE_PANE, .07)
                c += 3+rng.randrange(4)
        for c in range(cols):
            for r in range(rows):
                if (c, r) not in taken and rng.random() < .165:
                    face.panel((c+.5)*step, UNDER+r*pitch+.04, step*.92, pitch*.92, BLACK, .07)
                    if r == rows-1 and m.detail:
                        # The top row folds over the coping.
                        s, h = (c+.5)*step, step*.46
                        m.quad(face.pt(s-h, COPING+.05, .07), face.pt(s+h, COPING+.05, .07),
                               face.pt(s+h, COPING+.05, -.5), face.pt(s-h, COPING+.05, -.5), BLACK)
    rng = Random(7)
    for c in range(32):
        for r in range(88):
            x, y = -15.2+c*.98, -41.8+r*.96
            if rng.random() > .105 or (-3.2 < x < .8 and -33 < y < -8) or (-9 < x < 1.2 and 16 < y < 29):
                continue
            if any(abs(x-h[0]) < 1.1 and abs(y-h[1]) < 1.1 for _, h, _ in LEGS):
                continue
            if m.detail or (c+r)%2:
                h = .42 if m.detail else .56
                m.quad(*[(x+a*h, y+b*h, UNDER-.07) for a, b in ((-1, -1), (-1, 1), (1, 1), (1, -1))], BLACK)


def tabletop(m):
    ring = rectangle(0, 0, 31.34, 84.62)
    tray(m, ring, rectangle(0, 0, 30.3, 83.58), UNDER, COPING, WHITE, ROOF, MEMBRANE)
    m.quad(*[(*p, UNDER) for p in ring[::-1]], SOFFIT)
    pixels(m)
    # Lift and stair tower: under the table, through it, and out at the top.
    block(m, (-7.8, 16.8, .4, 28.2), 18.2, UNDER, DARK, cap=False)
    block(m, (-7.8, 16.8, .4, 28.2), ROOF, PEAK, DARK, cap="55575a")
    if m.detail:
        m.box(-3.7, 22.5, PEAK-.3, 1.1, 1.1, .29, DUCT)
        m.box(-3.7, 29.3, ROOF, 2.2, 2.1, 2.2, DUCT)
    # Packaged units and a central walkway, arranged by eye from the overhead view.
    units = [(-5.4, 36.6, 5.8, 1.7), (3.6, 37.2, 5.2, 1.8), (9.8, 31.2, 1.8, 6.2), (3.8, 31.2, 1.5, 3.8),
             (-11.2, 33.4, 3.6, 1.8), (-12.0, 26.2, 1.7, 4.6), (-10.8, 20.0, 2.0, 3.6),
             (3.2, 23.4, 2.2, 4.2), (7.8, 22.6, 1.9, 3.6), (4.9, 14.0, 1.9, 6.0), (9.9, 11.2, 2.0, 4.0),
             (-1.8, 11.0, 1.8, 4.4), (-7.8, 6.4, 5.4, 1.9), (-1.4, 3.0, 3.0, 2.6), (3.0, 2.6, 2.7, 2.7),
             (-2.6, -4.6, 1.5, 3.8), (8.0, -6.2, 2.4, 2.5), (-9.6, -10.4, 2.4, 3.0), (-2.6, -10.8, 2.6, 3.6),
             (6.4, -17.6, 5.0, 2.2), (-6.2, -19.6, 5.2, 2.1), (-1.0, -23.2, 2.2, 4.8),
             (-7.2, -28.0, 5.0, 2.1), (2.8, -30.6, 5.2, 2.2), (-2.6, -33.6, 3.4, 2.0)]
    for i, (x, y, w, d) in enumerate(units):
        if m.detail or w*d > 7:
            m.box(x, y, ROOF, w, d, 1.35+.2*(i%3), DUCT, bottom=False)
    if m.detail:
        m.box(1.1, -6.6, ROOF, 1.1, 45.2, .13, "b7ab93", bottom=False)
        for x, y, w, d in [(4.6, 6.6, 8.6, .55), (-3.0, -7.6, 9.0, .5), (-8.6, -14.4, .5, 9.0),
                           (3.0, -13.6, .55, 10.4), (-4.4, -25.0, 7.2, .5), (5.2, -23.0, .55, 9.4),
                           (-7.8, 15.2, 5.8, .5), (2.4, 17.4, .55, 7.0), (6.6, -11.0, 5.8, .5)]:
            m.box(x, y, ROOF+.2, w, d, .55, DUCT, bottom=False)


def legs(m):
    n = 12 if m.detail else 6
    for (x, y), (u, v), tint in LEGS:
        t = .055
        knee = (x+(u-x)*t, y+(v-y)*t, UNDER*t)
        m.beam((x, y, 0), knee, .28, tint, n, .43)
        m.beam(knee, (u, v, UNDER), .43, tint, n)
        if m.detail:
            m.box(u, v, UNDER-.16, 1.25, 1.25, .15, FRAME, top=False)


def stair(m):
    """The red escape stair hangs diagonally from the table to the attic."""
    w, e = -2.5, .1
    side = [(-32.0, UNDER), (-8.65, 13.5), (-8.65, 17.2), (-24.7, UNDER)]
    m.quad(*[(e, y, z) for y, z in side], RED)
    m.quad(*[(w, y, z) for y, z in side[::-1]], RED)
    for (a, b), (c, d) in ((side[0], side[1]), (side[2], side[3])):
        m.quad((w, a, b), (w, c, d), (e, c, d), (e, a, b), RED)


def windows(m, face, s, z, w, h, lit, sill=True):
    face.panel(s, z, w, h, warm("a39778") if lit else PANE, .06)
    if m.detail:
        n = max(1, round(w/1.5))
        for i in range(1, n):
            face.panel(s-w/2+w*i/n, z, .09, h, FRAME, .1)
        face.panel(s, z+h*.62, w, .09, FRAME, .1)
        if sill:
            face.panel(s, z-.2, w+.24, .2, STONE, .1)


def college(m):
    top = 13.2
    w, s, e, n = HALL
    # One brick outline holds the southern hall and the long wing to the north.
    outer = [(w, s), (e, s), (e, WING[3]), (WING[0], WING[3]), (WING[0], n), (w, n)]
    inner = [(w+.45, s+.45), (e-.45, s+.45), (e-.45, WING[3]-.45), (WING[0]+.45, WING[3]-.45),
             (WING[0]+.45, n-.45), (w+.45, n-.45)]
    tray(m, outer, inner, 0, top, BRICK, top-.6, GRAVEL)
    # Dark metal attic wraps the south end, open to the roof behind.
    attic = [(-28.75, -8.65), (9.9, -8.65), (9.9, .4), (6.84, .4), (6.84, -6.85),
             (-25.71, -6.85), (-25.71, .4), (-28.75, .4)]
    m.prism(attic, top, 17.4, DARK, cap="4b4d51")
    block(m, (-22.93, 13.2, 3.98, 31.62), top-.6, 18.2, DARK, cap="63534d")

    south = m.wall((w, s), (e, s))
    for i in range(9):
        x = 2.8+i*4.2
        if i != 6:
            windows(m, south, x, .75, 2.9, 3.3, i in (2, 7))
    for i in range(12):
        windows(m, south, 1.9+i*3.18, 6.0, 2.95, 1.9, i in (1, 4, 9), False)
        windows(m, south, 1.9+i*3.18, 9.7, 2.95, .95, i == 7, False)
    south.panel(28, .1, 2.6, 2.7, BLACK, .08)

    street = m.wall((e, s), (e, WING[3]))
    # The original end pavilion is mostly plain brick with low studio windows.
    for i in range(5):
        windows(m, street, 2.5+i*4.15, .8, 3.3, 2.5, i in (0, 3))
    # Glass entry hall, 20 m long, with a patchwork of coloured rails.
    a, b = 13.2-s, 33.46-s
    m.box(e-.35, (13.2+33.46)/2, .12, 1.6, b-a, 14.3, metal("c5cecf"), bottom=False)
    hall = m.wall((e+.45, 13.2), (e+.45, 33.46))
    hall.panel(hall.length/2, .35, hall.length-.3, 13.75, curtain("91a5a7"), .05)
    if m.detail:
        for i in range(14):
            hall.box(.2+i*(hall.length-.4)/13, .3, .13, .2, 13.9, metal("d9dedd"), .1)
        rng = Random(41)
        for level in (3.6, 6.4, 9.2, 11.8):
            for i in range(13):
                tint = rng.choice(("8c2f2d", "77a83e", "3d8a55", "c8cf46", "d9dedd", "d9dedd"))
                hall.panel(.2+(i+.5)*(hall.length-.4)/13, level+rng.choice((0, 0, .5)), 1.4, .24, metal(tint), .11)
    for i in range(4):
        x = b+2.6+i*5.0
        for f, z in enumerate((1.0, 5.2, 9.2)):
            windows(m, street, x, z, 3.4, 2.1, (i*5+f*3)%7 == 1)
    # Eight regular bays on the north wing, from the surveyed 4.5 m rhythm.
    for i in range(8):
        x = 57.55-s+i*4.5
        for f, z in enumerate((1.0, 5.2, 9.2)):
            windows(m, street, x, z, 1.9 if f == 2 else 3.2, 2.5 if f == 2 else 2.1, (i*4+f*5)%11 in (1, 6))
    for x0, y0, x1, y1, count in [(e, WING[3], WING[0], WING[3], 7), (w, n, w, s, 12), (WING[0], WING[3], WING[0], n, 7)]:
        face = m.wall((x0, y0), (x1, y1))
        for i in range(count):
            for f, z in enumerate((1.1, 5.3, 9.3)):
                if (i+2*f)%3 == 0 or f == 0:
                    windows(m, face, (i+.5)*face.length/count, z, 2.5, 1.8, (i*3+f*5)%13 == 4)

    # Saw-tooth studio skylights over the old courtyard.
    for i in range(6):
        y = 53.7+i*2.78
        m.quad((-19.8, y, top-.4), (-5.7, y, top-.4), (-5.7, y+1.9, top+1.3), (-19.8, y+1.9, top+1.3), glass("7f9ba5"))
        m.quad((-5.7, y+1.9, top+1.3), (-5.7, y+2.7, top-.4), (-19.8, y+2.7, top-.4), (-19.8, y+1.9, top+1.3), DUCT)
        if m.detail:
            m.tri((-5.7, y, top-.4), (-5.7, y+2.7, top-.4), (-5.7, y+1.9, top+1.3), DUCT)
            m.tri((-19.8, y+2.7, top-.4), (-19.8, y, top-.4), (-19.8, y+1.9, top+1.3), DUCT)
    for x, y, a, d, h in [(-20.2, 8.4, 4.6, 3.0, 2.3), (-26.2, 10.2, 2.2, 5.2, 1.9), (-19.4, 3.8, 5.6, 2.0, 1.7),
                          (-22.4, 80, 3.2, 7.0, 1.8), (1.6, 75, 6.4, 3.4, 2.2), (3.2, 62, 3.4, 5.2, 1.8),
                          (-9.0, 83, 6.8, 3.2, 1.7), (-24.6, 47, 3.8, 3.2, 1.8)]:
        m.box(x, y, top-.6, a, d, h+.6, DUCT, bottom=False)


def grounds(m):
    # The low planted mound around the yellow legs, with one concrete bench.
    mound = [(-15.2, -15.4), (-13.4, -16.9), (-9.0, -17.4), (-4.2, -16.9), (-1.4, -15.2),
             (-.7, -12.6), (-1.3, -10.2), (-15.2, -10.2)]
    m.prism(mound, .02, .14, turf("7d9160"))
    if m.detail:
        m.box(-7.6, -18.0, .02, 11.5, .5, .5, "bdb8ac", angle=.07)
    for x, y in ((7.2, -13.2), (-7.5, -35.0), (7.6, -35.0), (13.2, 11.4), (13.2, 34.2)):
        m.light(x, y, .4, 7.5, "ffdcae")


def build(m):
    college(m)
    legs(m)
    stair(m)
    tabletop(m)
    grounds(m)
