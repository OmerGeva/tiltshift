"""230 East 48th Street, a 1928 brick apartment house on an I-shaped plan.

Local +Y faces East 48th Street. Walls run counterclockwise, so distances
along the street front start at its east corner.
"""
from math import cos, pi, sin
from art import ashlar, brick, glass, metal, warm, window

PLACE = dict(name="230 East 48th Street", at=[-73.9704913, 40.7538591],
             angle=-29, group="building", replace=[[0, 0, 10, 10]],
             view=[0, 3, 15, 19.3, 57, 184], detail=60)

BRICK = brick("85594a")
QUOIN = brick("744a3d")
UPPER = brick("946d5c")
STONE = ashlar("d8d1c2")
TRIM = "d3cbbb"
COPING = "ddd6c8"
FRAME = metal("23272b")
PANE = glass("4a5a66")
SHADE = glass("8b8e8a")
STEEL = metal("4b4f52")
AWNING = "7c1f31"

MAIN, PARAPET, PENTHOUSE = 29.3, 30.3, 32.6
BASE = 6.2
STOREY = (MAIN-BASE)/7

PLAN = [(14.55, 11.42), (-14.2, 11.42), (-14.2, .95), (-5.8, .95),
        (-5.8, -4.92), (-11.4, -4.92), (-11.4, -14.15), (12.6, -14.15),
        (12.6, -4.95), (7.3, -4.95), (7.3, .92), (14.55, .92)]
CROWN = [(13.05, 8.4), (-12.1, 8.4), (-12.1, 1.95), (-4.7, 1.95),
         (-4.7, -5.6), (-4.3, -5.6), (-4.3, -7.75), (-7.1, -7.75),
         (-7.1, -11.25), (6.45, -11.25), (6.45, -6.35), (4.67, -6.35),
         (4.67, -4.2), (6.4, -4.2), (6.4, -2.15), (3.4, -2.15),
         (3.4, 1.7), (13.05, 1.7)]


def inset(ring, d):
    """Move each side of a right-angled counterclockwise plan inwards."""
    out = []
    for i, (x, y) in enumerate(ring):
        px, py = ring[i-1]
        nx, ny = ring[(i+1) % len(ring)]
        sx = sy = 0
        for ax, ay, bx, by in ((px, py, x, y), (x, y, nx, ny)):
            if abs(bx-ax) > abs(by-ay):
                sy = d if bx > ax else -d
            else:
                sx = -d if by > ay else d
        out.append((x+sx, y+sy))
    return out


def rimmed(m, ring, z, deck, top, wall, roof, rim):
    """Walls, coping and a sunken deck share edges without overlapping."""
    inner = inset(ring, rim)
    m.sides(ring, z, ring, top, wall)
    m.cap(ring, top, COPING, [inner[::-1]])
    m.sides(inner[::-1], deck, inner[::-1], top, wall)
    m.cap(inner, deck, roof)


def opening(m, wall, s, z, w, h, key, out=.05, lights=1, sill=True):
    """One sash window. The same rooms are occupied at both distances."""
    n = (key*key*7 + key*29 + int(s*10)*13 + (key*int(s*10)) % 17) % 97
    if n < 18:
        pane = window(("e0bd8c", "d9c6a2", "b9c0bd")[n % 3])
    else:
        pane = SHADE if n % 5 == 0 else PANE
    if not m.detail:
        wall.panel(s, z, w, h, pane, out+.04)
        return
    wall.panel(s, z, w, h, FRAME, out)
    each = w/lights
    for j in range(lights):
        x = s-w/2+(j+.5)*each
        wall.panel(x, z+.08, each-.14, h-.16, pane, out+.04)
        wall.panel(x, z+h*.5-.035, each-.1, .07, FRAME, out+.07)
    if sill:
        wall.box(s, z-.14, w+.25, .16, .14, TRIM, out+.03)


def front(m, wall):
    middle = wall.length/2
    six = [middle+(i-2.5)*2.55 for i in range(6)]
    ends = [(1.75, 1.75, 2), (4.85, 2.4, 3)]
    ends += [(wall.length-s, w, k) for s, w, k in ends]

    # Two pale stone storeys under a continuous string course.
    wall.box(middle, -.8, wall.length, .14, BASE+.6, STONE, .07)
    wall.box(middle, BASE-.2, wall.length, .38, .38, TRIM, .19)
    if m.detail:
        for z in (.55, 3.05):
            wall.box(middle, z, wall.length, .06, .12, TRIM, .17)
    for floor, z, h in ((0, .95, 1.6), (1, 3.7, 1.75)):
        for i, s in enumerate(six):
            if i not in (2, 3):
                opening(m, wall, s, z, 1.2, h, floor*7+i, .16)
        for i, (s, _, _) in enumerate(ends):
            for side in (-.68, .68):
                opening(m, wall, s+side, z, .92, h, floor*7+i+31, .16)

    # The entrance portal rises through the string course to a pediment.
    for side in (-2.15, 2.15):
        wall.box(middle+side, -.4, .65, .34, 5.75, TRIM, .31)
    wall.box(middle, 5.35, 5.2, .5, .5, TRIM, .39)
    a, b, c = (wall.pt(middle-2.75, 5.85, .7), wall.pt(middle+2.75, 5.85, .7),
               wall.pt(middle, 7.15, .7))
    d, e, f = (wall.pt(middle-2.75, 5.85, 0), wall.pt(middle+2.75, 5.85, 0),
               wall.pt(middle, 7.15, 0))
    m.tri(a, b, c, TRIM)
    m.quad(b, e, f, c, TRIM)
    m.quad(d, a, c, f, TRIM)
    wall.panel(middle, 0, 2.3, 2.75, FRAME, .16)
    for side in (-.52, .52):
        wall.panel(middle+side, .15, .88, 2.4, warm("d8a86c"), .21)

    # Barrel awning across the pavement.
    n, reach = (10 if m.detail else 5), 3.55
    arc = [(1.35*cos(pi*i/n), 2.75+.95*sin(pi*i/n)) for i in range(n+1)]
    for (u, z), (v, q) in zip(arc, arc[1:]):
        m.quad(wall.pt(middle+u, z, .2), wall.pt(middle+u, z, reach),
               wall.pt(middle+v, q, reach), wall.pt(middle+v, q, .2), AWNING)
        m.quad(wall.pt(middle+v, q, .2), wall.pt(middle+v, q, reach),
               wall.pt(middle+u, z, reach), wall.pt(middle+u, z, .2), "571725")
        m.tri(wall.pt(middle, 2.75, reach), wall.pt(middle+u, z, reach),
              wall.pt(middle+v, q, reach), AWNING)
    for side in (-1.28, 1.28):
        wall.box(middle+side, 2.48, .08, reach-.2, .3, AWNING, reach/2+.1)
        if m.detail:
            wall.box(middle+side, -.2, .08, .08, 2.7, metal("b49a63"), reach-.12)
    wall.box(middle, 2.48, 2.64, .06, .3, AWNING, reach)
    x, y = wall.xy(middle, 2.2)
    m.light(x, y, 2.35, 4.2, "ffc98f")

    # Seven brick storeys, with broad windows in the end pavilions.
    for floor in range(7):
        z = BASE+floor*STOREY+.95
        for i, s in enumerate(six):
            opening(m, wall, s, z, 1.2, 1.8, 40+floor*11+i)
            if m.detail:
                if (floor*5+i*3) % 7 == 1:
                    wall.box(s, z+.06, .66, .42, .42, metal("b9bab4"), .24)
                if i in (1, 4) and floor % 2:
                    wall.panel(s, z-.72, 1.2, .5, TRIM, .06)
        for i, (s, w, lights) in enumerate(ends):
            opening(m, wall, s, z, w, 1.8, 47+floor*11+i, lights=lights)
    if m.detail:
        for s in (.42, 6.55, wall.length-6.55, wall.length-.42):
            for j in range(31):
                wall.box(s, BASE+.42+j*.62, .72, .07, .36, QUOIN, .035)

    # Pale frame around the ninth floor.
    band = MAIN-STOREY
    wall.box(middle, band+.1, wall.length, .2, .34, TRIM, .1)
    wall.box(middle, MAIN-.12, wall.length, .26, .3, TRIM, .13)
    for s in (.35, 3.25, 6.55):
        for x in (s, wall.length-s):
            wall.box(x, band+.44, .42, .14, STOREY-.56, TRIM, .07)


def back(m, wall, side):
    """Plain windows on the courts and rear, evenly divided."""
    count = {2: 2, 3: 2, 4: 1, 5: 3, 6: 8, 7: 3, 8: 1, 9: 2, 10: 2}[side]
    for floor in range(9):
        z = (.95+floor*3.1 if floor < 2 else BASE+(floor-2)*STOREY+.95)
        for j in range(count):
            s = (j+.5)*wall.length/count
            wide = side == 6 and j in (0, 3, 4, 7)
            opening(m, wall, s, z, 1.75 if wide else 1.15, 1.75,
                    120+side*23+floor*11+j, lights=2 if wide else 1)


def tank(m, x, y, z):
    """Round timber tank on a steel stand."""
    m.box(x, y, z+1.55, 3.5, 3.5, .25, STEEL)
    for u in (-1.4, 1.4):
        for v in (-1.4, 1.4):
            m.box(x+u, y+v, z, .22, .22, 1.55, STEEL, top=False, bottom=False)
    n = 18 if m.detail else 10
    m.column(x, y, z+1.8, 1.72, 3.3, "8a6e55", n, cap=False)
    m.column(x, y, z+5.1, 1.86, .85, "d5d2c9", n, upper=0)
    if m.detail:
        for q in (2.0, 2.45, 2.95, 3.5, 4.1, 4.75):
            m.column(x, y, z+q, 1.755, .07, STEEL, n, cap=False)
        for a, b in (((-1.4, -1.4), (1.4, -1.4)), ((1.4, 1.4), (-1.4, 1.4))):
            m.beam((x+a[0], y+a[1], z+.1), (x+b[0], y+b[1], z+1.5), .05, STEEL, 4)
            m.beam((x+b[0], y+b[1], z+.1), (x+a[0], y+a[1], z+1.5), .05, STEEL, 4)
        m.beam((x+1.95, y, z), (x+1.95, y, z+5.2), .05, STEEL, 4)


def rooftop(m):
    rimmed(m, CROWN, MAIN, PENTHOUSE-.2, PENTHOUSE, UPPER, "b9ab97", .22)
    for side, wall in enumerate(m.walls(CROWN)):
        count = {0: 8, 1: 2, 3: 1, 8: 4, 9: 1, 17: 2}.get(side, 0)
        for j in range(count):
            opening(m, wall, (j+.5)*wall.length/count, MAIN+.25,
                    1.7 if side in (0, 8) else 1.1, 2.15,
                    400+side*11+j, lights=2 if side in (0, 8) else 1, sill=False)
    # Terrace partitions, stair and lift house, chimneys and the tank.
    roof = PENTHOUSE-.2
    m.box(-9.3, 9.75, MAIN, .24, 2.65, 2.1, COPING, bottom=False)
    m.box(-1.2, -12.55, MAIN, .24, 2.55, 1.9, COPING, bottom=False)
    m.box(1.55, -4.3, roof, 3.1, 3.2, 2.5, UPPER, top="8f897f", bottom=False)
    m.box(4.3, -9.9, roof, 1.25, .9, 2.2, BRICK, top=TRIM, bottom=False)
    m.box(-12.75, 1.7, MAIN, .8, 1.0, 4.4, BRICK, top=TRIM, bottom=False)
    tank(m, -2.35, -1.1, roof)
    m.box(-4.6, 4.4, roof, 1.5, 1.5, .75, STEEL, bottom=False)
    m.box(3.0, 6.3, roof, 1.5, 1.1, .95, metal("a4a7a5"), bottom=False)
    if m.detail:
        m.box(-4.6, 4.4, roof+.75, 1.2, 1.2, .06, PANE, bottom=False)
        m.column(3.0, 6.3, roof+.95, .4, .12, FRAME, 10)
        for x, y in ((-1.6, -8.9), (1.4, -8.9)):
            m.box(x, y, roof, 1.3, 1.0, 1.0, metal("a9aca9"), bottom=False)
            m.column(x, y, roof+1, .38, .1, FRAME, 10)
        for x, y in ((-9.7, 4.6), (0, 4.0), (6.6, 4.4), (10.4, 5.6), (-5.2, -9.8)):
            m.column(x, y, roof, .14, .7, STEEL, 7)
        for x in (3.95, 4.3, 4.65):
            m.box(x, -10.42, roof+1.05, .22, .14, 1.5, "c9cac5")
        for x in (-6.5, -2.8, 2.1, 6.4, 10.8):
            m.box(x, 10.75, MAIN, 1.7, .55, .5, "6f5a48", bottom=False)
            for u in (-.5, .05, .55):
                m.ellipsoid(x+u, 10.75, MAIN+.75, .4, .36, .4, "5f7a4c", 6, 4)


def build(m):
    rimmed(m, PLAN, -.8, MAIN, PARAPET, BRICK, "8d8378", .3)
    for side, wall in enumerate(m.walls(PLAN)):
        if side == 0:
            front(m, wall)
        elif side not in (1, 11):  # blank walls against the neighbors
            back(m, wall, side)
    rooftop(m)
