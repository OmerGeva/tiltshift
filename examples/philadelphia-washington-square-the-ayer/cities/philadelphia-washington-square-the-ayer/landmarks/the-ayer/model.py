"""The Ayer, the former N. W. Ayer & Son headquarters on Washington Square."""
from art import (ashlar, brass, clear_glass, edges, glass, metal, rectangle, warm)


# Local +X runs north along the street. Washington Square lies on the -Y side.
PLACE = dict(name="The Ayer", at=[-75.153636, 39.947267], group="attraction",
             angle=80.5, view=[0, 0, 37, 18.35, 58, -46], detail=60,
             replace=[[(-15.9, -17.8), (15.9, -17.8), (15.9, 17.8), (-15.9, 17.8)]],
             lot=dict(ground=[-16.2, -18.2, 16.2, 18.2], surface="plaza"))

STONE = ashlar("e2d6c0")
EDGE = ashlar("efe6d3")
BAY = ashlar("d3c6ae")
SHADE = ashlar("b3a68f")
ROOF = "77766f"
GRAVEL = "918d82"
CLAD = metal("6c6d6b")
STEEL = metal("555b5e")
PALE = metal("b9bebd")
DARK = metal("33302c")
PANE = glass("4d6274")
SASH = glass("5a7185")
LAMP = warm("7b8286")
GOLD = brass("b58f4c")

LEDGE, ROOFTOP, TOP = 50.4, 65.0, 66.9
SILLS = [9.6+4.36*i for i in range(9)]
EAST = [-13.8, -11.2, -7.63, -4.58, -1.53, 1.53, 4.58, 7.63, 11.2, 13.8]
NORTH = [-15.8, -13.2] + [2.86*(i-3.5) for i in range(8)] + [13.2, 15.8]
UPPER_NORTH = [-13.3] + [2.86*(i-3.5) for i in range(8)] + [13.3]


def occupied(face, floor, bay):
    """A repeatable scatter of rooms, shared by the near and far models."""
    n = (face*73856093) ^ (floor*19349663) ^ (bay*83492791)
    return ((n ^ n >> 13)*1274126177 >> 9) % 100 < 22


def opening(m, face, s, z, w, h, lit, arched=False):
    tint = LAMP if lit else PANE
    if arched:
        face.arch(s, z, w, h, tint, .05, 6 if m.detail else 4)
    else:
        face.panel(s, z, w, h, tint, .05)
    if m.detail:
        face.panel(s, z+h*.49, w, .11, DARK, .085)
        face.panel(s-w/2+.05, z, .1, h-(w/2 if arched else 0), DARK, .085)
        face.box(s, z-.22, w+.26, .3, .22, EDGE, .04)


def shaft_windows(m, face, key, bays, first=0):
    """Repeated sash bays below the setback. Bays are offsets from mid-wall."""
    c = face.length/2
    for i, t in enumerate(bays):
        if m.detail:
            face.panel(c+t, SILLS[first]-.5, 1.86, LEDGE-1.1-SILLS[first], BAY, .02)
        for f in range(first, 9):
            opening(m, face, c+t, SILLS[f], 1.48, 2.6, occupied(key, f, i))


def crown_windows(m, face, key, bays):
    c = face.length/2
    for i, t in enumerate(bays):
        if m.detail:
            face.panel(c+t, LEDGE+.05, 1.78, 9, BAY, .02)
        opening(m, face, c+t, LEDGE+.3, 1.45, 2.0, occupied(key, 9, i), True)
        opening(m, face, c+t, 54.7, 1.45, 2.25, occupied(key, 10, i))
        opening(m, face, c+t, 59.0, 1.45, 2.9, occupied(key, 11, i), True)


def crown_ring(d=0.):
    """Upper outline with a stepped notch at every outside corner. Inset by d."""
    e, w, n, s, c, i, o, t = -16.85+d, 16.95-d, 15.1-d, -15.1+d, .75, -8.35-d, 8.45+d, -9.8+d
    return [(s+c, e), (n-c, e), (n-c, e+c), (n, e+c), (n, w-c), (n-c, w-c), (n-c, w),
            (s+c, w), (s+c, w-c), (s, w-c), (s, o+c), (s+c, o+c), (s+c, o), (t, o),
            (t, i), (s+c, i), (s+c, i-c), (s, i-c), (s, e+c), (s+c, e+c)]


def body(m):
    front, back, north, south = -17.8, 17.8, 15.9, -15.9
    tail = [(north, front), (north, back), (south, back), (south, 8), (-9.9, 8),
            (-9.9, -7.9), (south, -7.9), (south, front)]
    ring = tail[-1:] + tail[:-1]
    # The entrance bays sit in a two-stage recess behind four tall piers.
    porch = 12.75
    for z, h, y in ((0, 7.05, -16.3), (7.05, porch, -17.25)):
        m.prism(tail + [(-8.35, front), (-8.35, y), (8.35, y), (8.35, front)],
                z, h, STONE, cap=False)
    m.prism(ring, porch, LEDGE, STONE, cap=EDGE)
    for y0, y1, z in ((-17.25, -16.3, 7.05), (front, -17.25, porch)):
        m.quad((-8.35, y1, z), (8.35, y1, z), (8.35, y0, z), (-8.35, y0, z), SHADE)

    walls = m.walls(ring)
    e, n, w, sw, _, court, _, se = walls
    # First floor of the front belongs to the recessed portal.
    c = e.length/2
    for i, t in enumerate(EAST):
        deep = abs(t) < 9
        if m.detail:
            e.panel(c+t, SILLS[1]-.7 if deep else 9.1, 1.86, 35.6 if deep else 40.2, BAY, .02)
        for f in range(9):
            if f or not deep:
                opening(m, e, c+t, SILLS[f], 1.48, 2.6, occupied(1, f, i))
    shaft_windows(m, n, 2, NORTH)
    shaft_windows(m, w, 3, EAST)
    for key, face in ((4, sw), (5, se)):
        shaft_windows(m, face, key, (-2.95, 0, 2.95))
    for key, face in ((6, walls[4]), (7, walls[6])):
        shaft_windows(m, face, key, (-1.45, 1.45), 1)
    shaft_windows(m, court, 8, (-6.2, -3.1, 0, 3.1, 6.2), 1)

    # Narrow shafts part the corner pavilions from the middle of each wall.
    for face, half in ((e, 9.55), (w, 9.55), (n, 11.68)):
        for side in (-1, 1):
            s = face.length/2 + side*half
            face.box(s, 0, .72, .5, LEDGE-.7, EDGE, -.09, EDGE)
            if m.detail:
                face.panel(s+side*.5, 0, .16, LEDGE-.7, SHADE, .025)
    for side in (-1, 1):
        s = c + side*9.55
        for width, z, h in ((1.35, 19.8, 1.5), (.95, 21.3, .85), (.5, 22.15, .7)):
            e.box(s, z, width, .74, h, EDGE, -.04)

    # Tall ground-floor glazing in the corner pavilions and along the side street.
    for face, bays in ((e, (-12.5, 12.5)), (n, (-14.5, -9.6, -4.8, 0, 4.8, 9.6, 14.5)),
                       (w, (-12.5, -4, 4, 12.5)), (sw, (0,)), (se, (0,))):
        for t in bays:
            s = face.length/2+t
            face.panel(s, 1.55, 2.5, 5.2, PANE, .05)
            if m.detail:
                for a in (-1.2, 0, 1.2):
                    face.panel(s+a, 1.55, .11, 5.2, DARK, .085)
                face.panel(s, 4.4, 2.5, .13, DARK, .085)
                face.box(s, 1.31, 2.8, .34, .24, EDGE, .04)
    if m.detail:
        for face in (e, n, w, sw, se):
            if face is not e:
                face.panel(face.length/2, 0, face.length, .75, SHADE, .06)
            face.panel(face.length/2, LEDGE-.5, face.length, .16, SHADE, .03)


def portal(m):
    wall = m.wall((-8.35, -16.3), (8.35, -16.3))
    upper = m.wall((-8.35, -17.25), (8.35, -17.25))
    c = wall.length/2
    for x in (-3.08, 3.08):
        m.box(x, -17.03, 0, 1.92, 1.6, 12.75, STONE, top=False, bottom=False)
    for x in (-3.08, 3.08, -8.8, 8.8):
        if m.detail:
            face = m.wall((x-1, -17.83), (x+1, -17.83))
            for t in (-.63, -.21, .21, .63):
                if abs(x) < 5 or abs(t) < .3:
                    face.panel(1+t, .7, .14, 11.8, SHADE, .02)
    for i, x in enumerate((-6.2, 0, 6.2)):
        s = c+x
        # Blank sign rail above the bronze doors, tall dark glazing in each bay.
        base = 4.25 if i == 1 else .7
        wall.panel(s, base, 4.0, 6.85-base, PANE, .05)
        if m.detail:
            for t in (-1.95, -.98, 0, .98, 1.95):
                wall.panel(s+t, base, .11, 6.85-base, DARK, .09)
            for z in (2.7, 4.7, 5.9) if i != 1 else (5.5,):
                wall.panel(s, z, 4.0, .12, DARK, .09)
        for j, t in enumerate((-1.53, 1.53)):
            opening(m, upper, upper.length/2+x+t, SILLS[0], 1.48, 2.6, occupied(1, 0, 2*i+j+2))
    wall.box(c, 0, 4.1, .34, 3.75, DARK, .2)
    wall.box(c, 3.95, 4.2, .2, .42, DARK, .95)
    wall.panel(c, 3.05, 3.85, .62, GOLD, .4)
    if m.detail:
        for t in (-1.5, -.5, .5, 1.5):
            for z in (.55, 1.05, 1.55, 2.05, 2.55):
                wall.panel(c+t, z, .68, .34, PANE, .4)
                wall.panel(c+t, z+.12, .68, .1, GOLD, .43)
                wall.panel(c+t, z, .16, .34, GOLD, .43)
        for t in (-1.2, -.6, 0, .6, 1.2):
            m.beam(wall.pt(c+t*.5, 4.4, .3), wall.pt(c+t, 6.5, 2.1), .045, GOLD, 5)
    m.light(0, -18.2, 3.2, 6.5, "ffcf91")
    m.light(-6.2, -18, 2.6, 4.5, "ffcf91")
    m.light(6.2, -18, 2.6, 4.5, "ffcf91")


def figure(m, face, s):
    """Plain massing for a 1929 pier figure. It rises from the wall below."""
    face.box(s, LEDGE, 1.5, .84, 5.1, EDGE, .1)
    face.box(s, 55.5, 1.22, .7, 5.3, EDGE, .12)
    face.box(s, 60.8, 1.42, .82, 1.9, EDGE, .16)
    face.box(s, 62.7, .82, .62, .5, EDGE, .16)
    if m.detail:
        face.box(s, 61.0, .92, .3, .2, STONE, .66)
        m.ellipsoid(*face.xy(s, .28), 63.85, .36, .36, .74, EDGE, 8, 5)
    else:
        face.box(s, 63.2, .62, .6, 1.35, EDGE, .24)


def crown(m):
    outer, inner = crown_ring(), crown_ring(.55)
    m.prism(outer, LEDGE, TOP, STONE, cap=False)
    m.cap(outer, TOP, EDGE, holes=(inner,))
    for a, b in edges(inner):
        m.quad((*b, ROOFTOP), (*a, ROOFTOP), (*a, TOP), (*b, TOP), SHADE)
    m.cap(inner, ROOFTOP, GRAVEL)
    # Corner buttresses climb in three setbacks against the upper wall.
    for sx, sy, x, y in ((-1, -1, 15.1, 16.85), (1, -1, 15.1, 16.85), (1, 1, 15.1, 16.95),
                         (-1, 1, 15.1, 16.95), (-1, 1, 15.1, -8.35), (-1, -1, 15.1, -8.45)):
        for out, size, h in ((.62, 2.35, 54.6), (.4, 1.85, 58.3), (.18, 1.4, 62.0)):
            m.box(sx*(x+out-size/2), sy*(y+out*.8-size/2), LEDGE, size, size,
                  h-LEDGE, STONE, top=EDGE, bottom=False)

    east = m.wall((-15.1, -16.85), (15.1, -16.85))
    north = m.wall((15.1, -16.9), (15.1, 16.9))
    west = m.wall((15.1, 16.95), (-15.1, 16.95))
    c = east.length/2
    bays = [-10.68+3.05*i for i in range(8)]
    crown_windows(m, east, 11, bays)
    crown_windows(m, west, 12, bays)
    crown_windows(m, north, 13, UPPER_NORTH)
    for side in (-1, 1):
        figure(m, east, c+side*9.15)
        west.box(c+side*9.15, LEDGE, 1.25, .7, 10.6, EDGE, .1)
    for key, a, b in ((14, 16.95, 8.45), (15, -8.35, -16.85)):
        face = m.wall((-15.1, a), (-15.1, b))
        crown_windows(m, face, key, (-1.85, 1.85))
        figure(m, face, face.length/2)
    court = m.wall((-9.8, 8.45), (-9.8, -8.35))
    crown_windows(m, court, 16, (-6.2, -3.1, 0, 3.1, 6.2))


def court(m):
    """Low infill and the steel balconies added in the residential conversion."""
    m.box(-12.7, .05, 0, 5.6, 15.9, 9.55, STONE, top=GRAVEL, bottom=False)
    for y in (-4.6, 4.6):
        for i in range(12):
            z = SILLS[i]-1.15 if i < 9 else (49.2, 53.6, 57.9)[i-9]
            if i == 0:
                continue
            m.box(-11.05, y, z, 2.3, 4.9, .24, STEEL)
            if m.detail:
                loop = [(-9.95, y+2.4), (-12.15, y+2.4), (-12.15, y-2.4), (-9.95, y-2.4)]
                for a, b in zip(loop, loop[1:]):
                    m.quad((*a, z+.3), (*b, z+.3), (*b, z+1.2), (*a, z+1.2), clear_glass("a9c4c4"))
                    m.wire((*a, z+1.24), (*b, z+1.24), .035, STEEL)
            else:
                m.box(-12.13, y, z+.24, .1, 4.8, .85, metal("8fa3a4"), bottom=False)
    if m.detail:
        for y in (-6, -1.6, 1.6, 6):
            m.box(-14.6, y, 9.55, .8, 2.3, .7, "6d5b48", top="6f8a57", bottom=False)


def rooftop(m):
    # Two adjoining plant rooms fill nearly all of the roof.
    m.box(5.05, 0, ROOFTOP, 15.9, 24.4, 4.7, CLAD, top=ROOF, bottom=False)
    m.box(-6.4, .35, ROOFTOP, 6.9, 19.1, 5.6, SHADE, top=ROOF, bottom=False)
    # Three cooling cells on a raised frame at the west end.
    m.box(-7.1, 12.55, ROOFTOP+.7, 8.7, 3.4, 5.3, PALE)
    for x in (-10, -7.1, -4.2):
        m.column(x, 12.55, 71, 1.28, .34, STEEL, 14 if m.detail else 8, cap=DARK)
        if m.detail:
            for a, b in (((-1.1, 0), (1.1, 0)), ((0, -1.1), (0, 1.1))):
                m.wire((x+a[0], 12.55+a[1], 71.38), (x+b[0], 12.55+b[1], 71.38), .09, PALE)
    for x, y, w, d, h in ((-.9, 1.4, 1.5, 3.3, 72.3), (-.9, 10.7, 1.2, 1.4, 72.3),
                          (5.2, -8.1, 1.9, 2.4, 71.9)):
        m.box(x, y, 69.7, w, d, h-69.7, PALE, bottom=False)
    for x, y, r in ((-8.3, 7.7, .95), (-7.8, -5, .95)):
        m.column(x, y, 70.6, r*.8, .7, PALE, 10 if m.detail else 6, cap=False)
        m.column(x, y, 71.3, r, .5, PALE, 10 if m.detail else 6, upper=r*.45)
    for x, y, w, d, h in ((-7.9, -11.5, 2.3, 2.7, 1.9), (-5, -11.6, 2.2, 2.6, 2.7),
                          (-12.7, -12.6, 1.5, 3.2, .9)):
        m.box(x, y, ROOFTOP, w, d, h, PALE, bottom=False)
    if m.detail:
        for x, y in ((3, 7), (3, 2.8), (9.4, 5), (.8, -3.2)):
            m.column(x, y, 69.7, .32, .85, PALE, 6)
        for x, y in ((-7.7, -2.6), (10.7, -7)):
            m.box(x, y, 70.6 if x < 0 else 69.7, 1.5, 2.1, .7, STEEL, bottom=False)
        rim = rectangle(5.05, 0, 15.9, 24.4)
        for a, b in edges(rim):
            m.wire((*a, 69.82), (*b, 69.82), .09, PALE)
    # The surveyed flagpole tip is well above every other roof feature.
    m.column(0, -14.3, ROOFTOP, .17, 18.6, metal("dfe0dc"), 8 if m.detail else 5, upper=.08)
    if m.detail:
        for x, y in ((-1.2, -13.4), (1.2, -13.4), (0, -15.7)):
            m.wire((x, y, ROOFTOP), (0, -14.3, 68.3), .06, STEEL)
        m.ellipsoid(0, -14.3, 83.5, .16, .16, .12, GOLD, 6, 4)


def build(m):
    body(m)
    portal(m)
    crown(m)
    court(m)
    rooftop(m)
