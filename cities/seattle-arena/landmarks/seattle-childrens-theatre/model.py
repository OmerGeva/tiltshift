"""Seattle Children's Theatre at Seattle Center. Two theatres and their workshops.

Heights are metres above the entry terrace, 44.6 m in the federal survey.
"""
from math import cos, pi, sin
from art import ashlar, brick, ceramic, glass, metal, pavers, rectangle, standing_seam, warm

OUTLINE = [(-25.7, -32.7), (-17.4, -32.7), (-17.4, -37.4), (-9.9, -37.4), (-9.9, -36.4),
           (19.6, -36.4), (19.6, -32.7), (27, -32.7), (27, -21.4), (30.6, -21.4), (30.6, -15.5),
           (27.4, -15.5), (27.4, 14.4), (28.5, 14.4), (28.5, 18.4), (41, 18.4), (41, 38.3),
           (16, 38.3), (16, 40), (11.9, 40), (11.9, 42.3), (-1.9, 42.3), (-1.9, 40.3),
           (-5.6, 40.3), (-5.6, 34.8), (-15.4, 34.8), (-15.4, 32.4), (-23.3, 32.4),
           (-23.3, 29.2), (-27, 29.2), (-27, 27.8), (-30.6, 27.8), (-30.6, 22.2), (-27, 22.2),
           (-27, 20.8), (-26, 20.8), (-26, -8.4), (-15.2, -8.4), (-15.2, -15.2), (-25.7, -15.2)]
GROUND = [(-33.2, -33.8), (-18.5, -33.8), (-18.5, -38.4), (28.1, -38.4), (28.1, -22.5),
          (31.7, -22.5), (31.7, -14.4), (28.6, -14.4), (28.6, 13.3), (30, 13.3), (30, 15),
          (45.8, 15), (45.8, 39.5), (17, 39.5), (17, 43.6), (-28, 43.6), (-33.2, 38)]

PLACE = dict(name="Seattle Children's Theatre", at=[-122.35225, 47.62047], angle=0,
             group="attraction", view=[-1, 4, 6, 18.35, 55, 146], detail=54,
             replace=[OUTLINE])

CREAM = ashlar("d9d0bf")
PINK = ceramic("c58a70")
NAVY = ceramic("34508f")
SALMON = brick("b5785f")
MAROON = brick("7a453c")
ORANGE = ashlar("c96d32")
CLAY = ceramic("b0603f")
CLAY_EDGE = ceramic("9f5437")
STUD = ceramic("cfcbc0")
CONCRETE = ashlar("aaa89f")
ROOF = metal("bcc1bf")
WHITE = metal("dcdcd6")
DECK = pavers("948b81")
PLANT = metal("a9afae")
BLUE = standing_seam("64799f")
EAVE = metal("2f5b9b")
GREEN = metal("2f4a45")
SILVER = metal("bac3c5")
DARK = glass("3d5058")
PANE = glass("55717a")
FROST = glass("93b3b5")
LAMP = warm("d9b98a")
PAVING = pavers("aaa69c")
DRIVE = metal("6b6d6e")
BED = "667a4c"


def rect(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


def block(m, ring, z, roof, top, wall, cover, coping=None, rim=.35):
    """Walls, a parapet with real thickness and the lower roof inside it."""
    cx = (min(p[0] for p in ring)+max(p[0] for p in ring))/2
    cy = (min(p[1] for p in ring)+max(p[1] for p in ring))/2
    kx = 1-2*rim/(max(p[0] for p in ring)-min(p[0] for p in ring))
    ky = 1-2*rim/(max(p[1] for p in ring)-min(p[1] for p in ring))
    inner = [(cx+(x-cx)*kx, cy+(y-cy)*ky) for x, y in ring]
    m.prism(ring, z, top, wall, cap=False)
    m.cap(ring, top, coping or wall, holes=[inner])
    m.sides(inner[::-1], roof, inner[::-1], top, wall)
    m.cap(inner, roof, cover)


def waves(m, valleys, low, high):
    """Shallow roof arcs between measured valley lines."""
    n = 6 if m.detail else 4
    out = []
    for a, b in zip(valleys, valleys[1:]):
        for i in range(n):
            t = i/n
            out.append((a+(b-a)*t, low+(high-low)*4*t*(1-t)))
    return out+[(valleys[-1], low)]


def shell(m, line, a, b, along, tint, fascia, thick=.28, under=True):
    """A curved sheet. `along` is the axis of its curve, a and b its two ends."""
    def at(s, t, z):
        return (s, t, z) if along == "x" else (t, s, z)

    def face(p, q, r, s, paint):
        m.quad(*((p, q, r, s) if along == "x" else (s, r, q, p)), paint)
    for (s, z), (t, y) in zip(line, line[1:]):
        face(at(s, a, z), at(t, a, y), at(t, b, y), at(s, b, z), tint)
        face(at(s, a, z-thick), at(t, a, y-thick), at(t, a, y), at(s, a, z), fascia)
        face(at(t, b, y-thick), at(s, b, z-thick), at(s, b, z), at(t, b, y), fascia)
        if under:
            face(at(s, b, z-thick), at(t, b, y-thick), at(t, a, y-thick), at(s, a, z-thick), fascia)
    s, z = line[0]
    face(at(s, b, z-thick), at(s, a, z-thick), at(s, a, z), at(s, b, z), fascia)
    s, z = line[-1]
    face(at(s, a, z-thick), at(s, b, z-thick), at(s, b, z), at(s, a, z), fascia)


def hall(m, line, a, b, along, base, near, far, sides, drop=.2):
    """Walls that rise to the underside of a curved roof."""
    def at(s, t, z):
        return (s, t, z) if along == "x" else (t, s, z)

    def face(p, q, r, s, paint):
        if paint:
            m.quad(*((p, q, r, s) if along == "x" else (s, r, q, p)), paint)
    for (s, z), (t, y) in zip(line, line[1:]):
        face(at(s, a, base), at(t, a, base), at(t, a, y-drop), at(s, a, z-drop), near)
        face(at(t, b, base), at(s, b, base), at(s, b, z-drop), at(t, b, y-drop), far)
    s, z = line[0]
    face(at(s, b, base), at(s, a, base), at(s, a, z-drop), at(s, b, z-drop), sides)
    s, z = line[-1]
    face(at(s, a, base), at(s, b, base), at(s, b, z-drop), at(s, a, z-drop), sides)


def grid(m, wall, a, b, z, top, across, up, tint=SILVER, width=.09, out=.07):
    """Mullions, only near the camera."""
    if not m.detail:
        return
    for i in range(across+1):
        wall.panel(a+(b-a)*i/across, z, width, top-z, tint, out)
    for j in range(up+1):
        wall.panel((a+b)/2, z+(top-z)*j/up-width/2, b-a, width, tint, out+.012)


def studs(m, wall, z, top, step, tint, size=.3, stagger=True, out=.05):
    if not m.detail:
        return
    n = max(1, round(wall.length/step))
    k = 0
    while z+k*step < top:
        shift = .5 if stagger and k % 2 else 0
        for i in range(n):
            wall.panel((i+.25+shift)*wall.length/n, z+k*step, size, size, tint, out)
        k += 1


def tower(m):
    ring = rect(-26, -8.4, 3.9, 4.3)
    block(m, ring, 0, 20.3, 21, CREAM, ROOF)
    # The checks are 1.57 m, with a small blue tile where the corners meet.
    hidden = (9.1, 4.5, 14.9, 0)
    for wall, foot in zip(m.walls(ring), hidden):
        n = round(wall.length/1.58)
        w = wall.length/n
        for j in range(13):
            z = 21-(j+1)*1.575
            if z < foot-.8:
                break
            base = max(z, foot)
            for i in range(j % 2, n, 2):
                wall.panel((i+.5)*w, base, w, z+1.575-base, PINK, .035)
            if m.detail and z > foot:
                for i in range(1, n):
                    wall.panel(i*w, z-.15, .3, .3, NAVY, .06)
    # Six low smoke hatches and a duct box.
    for x, y in ((-10.9, 1.7), (-17.6, -2), (-14.3, -2), (-7.5, -2), (-4.2, -2), (-10.9, -5.6)):
        m.box(x, y, 20.3, 2.5, 1.4, .5, WHITE, bottom=False)
    m.box(-22.8, -7.2, 20.3, 1.7, 1.2, .9, PLANT, bottom=False)


def auditorium(m):
    arc = [(2, 22.3), (1, 22.9), (-2, 24.7), (-5, 25.9), (-8, 26.45), (-11, 26.6),
           (-14, 26.4), (-17, 25.7), (-20, 24.5), (-23, 23), (-24, 22.4)]
    ring = [(-24, 4.3), (2, 4.3)]+arc
    block(m, ring, 0, 14.1, 14.8, CREAM, ROOF)
    for wall in m.walls(ring)[1:]:
        if wall.length > 2:
            studs(m, wall, 10, 14.4, 1.55, NAVY, .26, False)
    for x, y in ((-17.2, 23), (-4.8, 23)):
        m.box(x, y, 14.1, 1.6, 1.7, .7, PLANT, bottom=False)


def lobby(m):
    # Low foyer block around the curved auditorium.
    block(m, rect(-27, 20.8, 10, 29.2), 0, 8.1, 8.75, SALMON, ROOF)
    m.box(5, 25, 8.1, 2.5, 5.2, 2.5, PLANT, bottom=False)
    for y in (23.7, 26.6):
        m.box(8.3, y, 8.1, 2.4, 2.4, 1.5, PLANT, bottom=False)
    block(m, rect(2, 12, 21.5, 36.4), 0, 6.87, 7.05, MAROON, ROOF)
    block(m, rect(-5.6, 29.2, 2, 36.4), 0, 6.87, 7.05, MAROON, ROOF)
    m.box(12.4, 31.2, 6.87, 1.9, 1.9, .8, WHITE, bottom=False)

    # Five glazed bays under one rippling blue roof.
    for valleys, north in (((-23.3, -20.1, -15.4), 32.4), ((-15.4, -10.4, -5.5, -.5), 34.8)):
        line = waves(m, valleys, 8.08, 8.62)
        hall(m, line, 29.2, north-.3, "x", 0, None, PANE, PANE)
        shell(m, line, 29.2, north, "x", BLUE, EAVE)
        last = valleys[-1] if north < 33 else -5.6
        wall = m.wall((last, north-.3), (valleys[0], north-.3))
        n = round(wall.length/1.62)
        for i in range(n):
            for z, h in ((.35, 2.75), (4.15, 3.1)):
                if (i*7+int(z)*5+int(north)) % 9 < 3:
                    wall.panel(wall.length*(i+.5)/n, z, wall.length/n-.12, h, LAMP, .04)
        grid(m, wall, 0, wall.length, 0, 7.75, n, 5)
        for x in valleys[:-1]:
            m.box(x+.12, north-.25, 0, .24, .3, 7.9, GREEN, bottom=False)
    m.box(-20.4, 32.4, 3.2, 10, 4, .32, GREEN)
    side = m.wall((-15.4, 34.5), (-15.4, 32.4))
    grid(m, side, 0, side.length, 0, 7.75, 1, 5)

    # West bay above the slope.
    line = waves(m, (22.2, 27.8), 7.7, 8.9)
    hall(m, line, -30.35, -27, "y", 0, PANE, None, PANE)
    shell(m, line, -30.6, -27, "y", BLUE, EAVE)
    wall = m.wall((-30.35, 27.8), (-30.35, 22.2))
    wall.panel(1.4, 4.15, 1.28, 2.6, LAMP, .04)
    grid(m, wall, 0, 5.6, 0, 7.4, 4, 5)

    # Aisle windows along Second Avenue.
    line = waves(m, (8.4, 13.1, 17.8, 20.8), 8.05, 8.6)
    hall(m, line, -25.8, -24, "y", 0, PANE, None, SALMON)
    shell(m, line, -26, -24, "y", BLUE, EAVE, under=False)
    wall = m.wall((-25.8, 20.8), (-25.8, 8.4))
    for i in (1, 5):
        wall.panel(12.4*(i+.5)/8, 4.15, 1.42, 2.6, LAMP, .04)
    grid(m, wall, 0, 12.4, 0, 7.75, 8, 5)
    m.box(-25, 6.35, 0, 2, 4.1, 3.5, CONCRETE, bottom=False)


def entrance(m):
    line = [(5.1-3.8*cos(pi*i/12), 7.3+1.95*sin(pi*i/12)) for i in range(13)]
    if not m.detail:
        line = line[::2]
    hall(m, line, 29.2, 39.4, "x", 0, SALMON, PANE, PANE)
    shell(m, line, 29, 39.75, "x", BLUE, EAVE, .34)
    front = m.wall((8.9, 39.4), (1.3, 39.4))
    for i, tint in enumerate((LAMP, DARK, LAMP, DARK, LAMP)):
        front.panel(7.6*(i+.5)/5, .15, 1.35, 2.8, tint, .05)
    for i in (1, 2, 4):
        front.panel(7.6*(i+.5)/5, 4, 1.4, 2.9, LAMP, .05)
    grid(m, front, 0, 7.6, 3.55, 7.15, 5, 2, out=.09)
    front.box(3.8, 7.02, 7.6, .24, .3, GREEN, .08)
    if m.detail:
        for s in (2.28, 5.32):
            front.panel(s, 7.3, .1, 1.35, SILVER, .09)
        for i in range(6):
            front.panel(7.6*i/5, 0, .14, 3.2, SILVER, .1)
    for s in (0, 7.6):
        front.box(s, 0, .32, .34, 7.25, GREEN, .04)
    # Plain blue tile boxes beside the glass. The mural artwork is left out.
    for x in (.05, 10.15):
        m.box(x, 37.4, 0, 2.45, 2, 5.23, MAROON, top=ROOF, bottom=False)
        wall = m.wall((x+1.23, 38.4), (x-1.23, 38.4))
        wall.panel(1.23, 3.65, 2.2, 1.4, NAVY, .05)
        wall.panel(1.23, 4.05, .75, .8, DARK, .08)
        wall.panel(1.23, .5, 2.1, 2.4, PANE, .05)
        if m.detail:
            grid(m, wall, .18, 2.28, .5, 2.9, 3, 2, out=.07)
    # Stepped steel canopy, with the lettering left off its blank fascia.
    m.box(5.15, 38.25, 3.18, 21.5, 3.7, .33, GREEN)
    m.box(5, 41.2, 3.16, 13.8, 2.25, .37, GREEN)
    m.box(5.35, 42.65, 3.12, 6.7, .8, .45, GREEN)
    for x in (-1.5, 1.8, 8.4, 11.5):
        m.column(x, 41.9, .1, .13, 3.1, GREEN, 6)
        if m.detail:
            m.wire((x, 41.7, 3.5), (x, 38.4 if abs(x-5) > 5 else 39.5, 5.7), .035, SILVER)
    m.light(5.1, 41.2, 2.6, 7, "ffcf96")
    m.light(-9.5, 36, 2.4, 6, "ffd7a4")


def alvord(m):
    line = waves(m, (16, 21.3, 26.1, 31, 35.9, 41), 7.5, 7.86)
    hall(m, line, 18.4, 38, "x", 0, ORANGE, ORANGE, ORANGE)
    shell(m, line, 18.3, 38.4, "x", ROOF, EAVE, .3)
    north = m.wall((41, 38), (16, 38))
    for i in range(1, 5):
        north.box(5*i, 0, .42, .36, 7.1, CLAY_EDGE, .1)
    if m.detail:
        for i in range(5):
            north.panel(5*i+2.5, 5.4, 3.9, .12, CLAY_EDGE, .05)
    east = m.wall((41, 18.4), (41, 38))
    for s in (4, 15.5):
        east.panel(s, .3, 6.7, 5.9, CREAM, .06)
        if m.detail:
            for z in (1.8, 4.9):
                east.panel(s, z, 6.5, .06, CONCRETE, .08)
    east.box(9.85, 0, 5.7, .7, 5.5, CREAM, .3)
    east.arch(9.85, .1, 4.5, 4.9, PANE, .7, 10 if m.detail else 6)
    east.panel(9.85, .1, 1.9, 2.4, DARK, .74)
    for s in (8.35, 11.4):
        east.panel(s, 2.8, 1, 1.2, LAMP, .74)
    if m.detail:
        for s in (8.8, 9.85, 10.9):
            east.panel(s, .1, .09, 4.55 if s != 9.85 else 2.4, GREEN, .77)
        east.panel(9.85, 2.6, 4.4, .13, GREEN, .77)
    # Porch waves. The entrance hood is the tallest crest.
    for valleys, low, high in (((16.1, 21.1, 25.8), 3.75, 4.2), ((25.8, 31.2), 5.78, 6.28),
                               ((31.2, 36), 3.75, 4.2)):
        shell(m, waves(m, valleys, low, high), 41, 44.7, "y", WHITE, GREEN, .22)
    for y in (16.4, 21.1, 25.8, 31.2, 35.8):
        m.column(44.1, y, 0, .2, 3.62 if y not in (25.8, 31.2) else 5.6, GREEN, 8)
    m.light(43, 28.5, 2.8, 6, "ffd09a")


def garden_wing(m):
    line = waves(m, (-15.2, -10.4, -5.6, -.8, 3.9, 9.1, 14.4), 7.48, 7.87)
    hall(m, line, 8.7, 27.2, "y", 0, CREAM, CREAM, CREAM)
    shell(m, line, 8.7, 27.5, "y", ROOF, GREEN, .3)
    wall = m.wall((27.2, -15.2), (27.2, 14.4))
    for i in range(18):
        s = 29.6*(i+.5)/18
        for f, (z, h) in enumerate(((.8, 1.9), (4.1, 2.5))):
            wall.panel(s, z, 1.42, h, LAMP if (i*5+f*8) % 13 < 3 else DARK, .06)
            if m.detail:
                wall.panel(s, z+h*.62, 1.42, .08, SILVER, .09)
                wall.panel(s, z, .07, h, SILVER, .09)
    wall.box(14.8, 3.15, 29.6, .3, .45, CONCRETE, .1)
    m.box(25, 16.4, 0, 7, 4, 4.9, PANE, top=ROOF, bottom=False)
    east = m.wall((28.5, 14.4), (28.5, 18.4))
    grid(m, east, 0, 4, 0, 4.8, 3, 3)
    south = m.wall((21.5, 14.4), (28.5, 14.4))
    grid(m, south, 0, 7, 0, 4.8, 5, 3)
    for x, y in ((16, 11.8), (11.8, 1.9)):
        m.box(x, y, 7.6, 2, 1.7, 1.6, PLANT, bottom=False)
    # Lower service roof between the stage tower and garden wing.
    m.box(6.3, -1.5, 0, 4.8, 27.4, 4.5, CONCRETE, top=ROOF, bottom=False)
    m.box(5.8, .5, 4.5, 2, 9.4, 1.5, PLANT, bottom=False)
    block(m, rect(-15.2, -15.2, 3.7, -8.4), 0, 9.1, 9.4, CREAM, ROOF)
    for x in (-12.6, -8.8, -3.3):
        m.box(x, -11.8, 9.1, 1.3 if x != -3.3 else 2, 5.2, 1.95 if x != -8.8 else 1, PLANT, bottom=False)
    dock = m.wall((-15.2, -8.4), (-15.2, -15.2))
    for s in (1.9, 4.9):
        dock.panel(s, .1, 2.5, 3.6, PLANT, .06)
        if m.detail:
            for z in range(1, 6):
                dock.panel(s, z*.6, 2.4, .05, SILVER, .08)


def workshops(m):
    # Terracotta shops wrap a tall glass hall.
    west = rect(-25.7, -32.7, -17.4, -15.2)
    block(m, west, 0, 8, 8.45, CLAY, WHITE, CLAY_EDGE)
    terrace = rect(-17.4, -37.4, -9.9, -21.3)
    block(m, terrace, 0, 8.83, 9.67, CLAY, DECK, CLAY_EDGE)
    lower = rect(19.6, -32.7, 27, -21.3)
    block(m, lower, 0, 8.83, 9.67, CLAY, DECK, CLAY_EDGE)
    block(m, rect(-17.4, -21.3, 21.1, -15.2), 0, 18.1, 19.85, CLAY, WHITE, CLAY_EDGE)
    for ring, sides, top in ((west, (0, 2, 3), 8.2), (terrace, (0, 3), 9.4), (lower, (0, 1), 9.4)):
        walls = m.walls(ring)
        for i in sides:
            studs(m, walls[i], 1, top, 1.55, STUD)
    # Blank sign frame on the south wall.
    south = m.walls(west)[0]
    south.box(4.6, 3.3, 6.9, .16, 4.3, metal("34383b"), .1)
    if m.detail:
        south.panel(4.6, 3.45, 6.6, 4, metal("4b5053"), .2)
    face = m.wall((-17.4, -15.2), (-17.4, -21.3))
    face.panel(4.6, 10.4, 1.1, 1.8, DARK, .06)
    east = m.walls(lower)[1]
    for i, z in ((2.2, 1.2), (5.7, 1.2), (9.1, 1.2), (5.7, 5.2)):
        east.panel(i, z, 1.2, 1.5, LAMP if i == 9.1 else DARK, .07)
    # Rooftop equipment from the survey, with simple cabinet shapes.
    m.box(.6, -18.2, 18.1, 3.6, 2.8, 2.75, PLANT, bottom=False)
    for x, y, w in ((-8.5, -20, 2.4), (6.5, -16.8, 2.2), (15.7, -18.6, 2.5)):
        m.box(x, y, 18.1, w, .9, .9, PLANT, bottom=False)

    ring = rect(-9.9, -36.4, 19.6, -21.3)
    block(m, ring, 0, 18.1, 18.4, FROST, WHITE, SILVER, .2)
    walls = m.walls(ring)
    for k, (wall, foot, n) in enumerate(((walls[0], 0, 20), (walls[1], 2, 10), (walls[3], 2, 10))):
        w = wall.length/n
        for f in range(foot, 4):
            z = f*4.6+1.53
            top = 3.07 if f < 3 else 1.6
            wall.panel(wall.length/2, z, wall.length, top, PANE, .025)
            for i in range(n):
                if (i*11+f*7+k*5) % 17 < 3:
                    wall.panel((i+.5)*w, z+.06, w-.14, min(top, 1.53)-.12, LAMP, .045)
        base = 0 if not foot else 9.2
        grid(m, wall, 0, wall.length, base, 18.4, n, 12 if not foot else 6)
    m.box(4.85, -36.55, 0, 29.7, .5, .7, CONCRETE)

    # Glazed stair link with its own shallow blue vault.
    m.box(22.3, -18.4, 0, 2.4, 5.4, 12.3, CLAY, top=ROOF, bottom=False)
    line = waves(m, (-21.4, -15.5), 13.05, 13.87)
    hall(m, line, 23.4, 30.4, "y", 0, PANE, PANE, PANE)
    shell(m, line, 23.3, 30.6, "y", BLUE, EAVE)
    for a, b, n in (((23.4, -21.4), (30.4, -21.4), 5), ((30.4, -21.4), (30.4, -15.5), 4),
                    ((30.4, -15.5), (23.4, -15.5), 5)):
        wall = m.wall(a, b)
        w = wall.length/n
        for z in (4.3, 8.6):
            wall.panel(wall.length/2, z-.5, wall.length, 1, FROST, .03)
        wall.panel(1.5*w, 5.4, w-.12, 1.9, LAMP, .045)
        grid(m, wall, 0, wall.length, 0, 12.9, n, 9)


def grounds(m):
    m.box(-5.8, 36.4, .02, 43.4, 14, .1, PAVING, bottom=False)
    m.prism([(-33, 21.7), (-27.5, 21.7), (-27.5, 43.4), (-28, 43.4), (-33, 38)], .02, .12, PAVING)
    m.box(43.3, 27.2, .02, 4.6, 24, .1, PAVING, bottom=False)
    m.box(-24.3, -11.8, .02, 17.4, 6, .08, DRIVE, bottom=False)
    for south, north in ((-33.2, -15.4), (-8.2, 21.5)):
        m.box(-29.5, (south+north)/2, .02, 6.4, north-south, .1, BED, bottom=False)
        m.box(-32.8, (south+north)/2, 0, .3, north-south, .5, CONCRETE, bottom=False)
    for x, y, h in ((-30, -29.5, 6), (-29.8, -24.5, 5), (-30.2, -19, 5.5), (-30, -5.5, 5),
                    (-29.4, -.5, 5.5), (-30.1, 5, 4.5), (-29.6, 11, 5), (-30, 17, 4.5)):
        m.tree(x, y, .1, h)


def build(m):
    tower(m)
    auditorium(m)
    lobby(m)
    entrance(m)
    alvord(m)
    garden_wing(m)
    workshops(m)
    grounds(m)
