"""Queen Richmond Centre West, 134 Peter Street, Toronto.

An eleven-floor glass office block carried by three splayed column clusters over
an open lobby, between two retained brick warehouses. X runs along Richmond
Street toward Peter Street. Plan positions follow the City massing record;
levels between grade and the 72.2 m top are estimates.
"""
from math import cos, pi, sin
from art import brick, clear_glass, glass, metal, rectangle, standing_seam, warm, washed

PLACE = dict(name="Queen Richmond Centre West", at=[-79.3939237, 43.6485077],
             group="attraction", angle=16.404, view=[6, 1, 33, 18.1, 64, -88], detail=70,
             replace=[[[-36.6, -19.9], [-18.3, -19.9], [-18.3, -14.4], [1, -14.4],
                       [1, -19.9], [36.6, -19.9], [36.6, 2.5], [32.2, 2.5],
                       [32.2, 13.9], [36.4, 13.9], [36.4, 19.5], [-18.3, 19.5],
                       [-18.3, 20.3], [-36.6, 20.3]]],
             lot=dict(ground=[[-37.5, -20.8], [37.5, -20.8], [37.5, 19.6], [-18.2, 19.6],
                              [-18.2, 20.4], [-37.5, 20.4]], surface="plaza"))

BRICK, PIER = brick("8d4a3a"), brick("9b5543")
OLD, OLD_PIER = brick("a0614b"), brick("aa6b54")
STONE = "c9bfae"
FRAME = metal("5d666b")
PANEL, EDGE = metal("aab4ba"), metal("d5dadb")
CORE = metal("8b969d")
GLASS, PALE, DEEP = glass("547f91"), glass("7da5b2"), glass("41697c")
PANE = glass("35464f")
SHEET = clear_glass("a9cdd6")
WOOD = warm("b87436")
STEEL = washed("f3dfc4")
ROOMS = [warm("a99c7d"), warm("b5a88a"), warm("94937f")]
PAVER, SEDUM, MEADOW = "b4aea4", "7f8355", "7b6d4f"

SOFFIT, FASCIA, ROOF, PARAPET, SCREEN, HOUSE, TOP = 22.9, 25.5, 66.6, 67.5, 70.4, 71.3, 72.2
FLOOR = (ROOF-FASCIA)/11
# Core rectangle with a shallow glazed bay on each face.
PLAN = [(-21.6, -14.7), (-18.3, -14.7), (-18.3, -16.8), (32.1, -16.8), (32.1, -14.7),
        (35.4, -14.7), (35.4, 16.6), (32.1, 16.6), (32.1, 18.7), (-18.3, 18.7),
        (-18.3, 16.6), (-21.6, 16.6)]


def block(m, w, s, e, n, z, top, tint, cap=None, bottom=False):
    m.box((w+e)/2, (s+n)/2, z, e-w, n-s, top-z, tint, top=cap, bottom=bottom)


def curb(m, w, s, e, n, z, h, t, tint):
    """Four walls around an open roof. The corners belong to the long sides."""
    block(m, w, s, e, s+t, z, z+h, tint)
    block(m, w, n-t, e, n, z, z+h, tint)
    block(m, w, s+t, w+t, n-t, z, z+h, tint)
    block(m, e-t, s+t, e, n-t, z, z+h, tint)


def occupied(face, floor, bay):
    # Rooms are lit in short runs of adjoining bays.
    k = (face*53+floor*37+(bay//2)*29+floor*(bay//2)*11) % 41
    return k < 9 and (bay*7+floor*3+face) % 5 != 0


def arched(m, wall, s, z, w, h, tint, out):
    """Pane under a shallow segmental arch."""
    rise = w*.13
    wall.panel(s, z, w, h-rise, tint, out)
    n = 6 if m.detail else 2
    rim = [wall.pt(s+w*(i/n-.5), z+h-rise+rise*sin(pi*i/n), out) for i in range(n+1)]
    mid = wall.pt(s, z+h-rise, out)
    for a, b in zip(rim, rim[1:]):
        m.tri(mid, b, a, tint)


def bays(m, wall, spans, levels, face, arch=True, pier=None, base=0, top=0):
    """Punched windows between brick piers. Spans are measured along the wall."""
    for i, (a, b) in enumerate(spans):
        s, w = (a+b)/2, b-a
        for f, (z, h) in enumerate(levels):
            on = occupied(face, f, i)
            tint = ROOMS[(i+f) % 3] if on else PANE
            if arch:
                arched(m, wall, s, z, w, h, tint, .05)
            else:
                wall.panel(s, z, w, h, tint, .05)
            if m.detail:
                wall.box(s, z-.2, w+.24, .22, .2, STONE, .08)
                wall.panel(s-w*.17, z, .09, h*.9, FRAME, .09)
                if w > 2.5:
                    wall.panel(s+w*.17, z, .09, h*.9, FRAME, .09)
                wall.panel(s, z+h*.62, w, .09, FRAME, .1)
    for a, b in pier or []:
        if m.detail:
            wall.box((a+b)/2, base, b-a, .3, top-base, PIER, .14)
        else:
            wall.panel((a+b)/2, base, b-a, top-base, PIER, .04)


def corner_warehouse(m):
    top = 17.9
    block(m, 2.2, -19.6, 36.35, 2.2, 0, top, BRICK, PAVER)
    block(m, 1, -19.9, 2.2, -14.4, 0, top-.4, PIER)
    curb(m, 2.2, -19.6, 36.35, 2.2, top, .55, .38, BRICK)
    levels = [(.7, 4), (5.75, 2.95), (9.85, 2.95), (13.95, 2.9)]
    # Peter Street: narrow and wide windows alternate, with the door in the middle.
    east = m.wall((36.35, -19.6), (36.35, 2.2))
    piers = [(-19.9, -18.5), (-16.3, -14.7), (-11.4, -9.7), (-7.6, -5.9), (-2.7, -1), (1.1, 2.5)]
    piers = [(a+19.6, b+19.6) for a, b in piers]
    gaps = [(a[1]+.12, b[0]-.12) for a, b in zip(piers, piers[1:])]
    bays(m, east, gaps, levels, 1, pier=piers, top=top+.6)
    s = sum(gaps[2])/2
    for d in (-1.02, 1.02):
        east.box(s+d, 0, .4, .3, 4.5, STONE, .2)
    east.box(s, 4.3, 2.44, .34, .55, STONE, .22)
    # Richmond Street: ten bays marked by the surveyed piers.
    south = m.wall((2.2, -19.6), (36.35, -19.6))
    starts = [(4.8, 6.3), (8.9, 10.4), (12.2, 13.7), (15.5, 16.9), (18.8, 20.2),
              (22, 23.5), (25.4, 26.7), (28.7, 30), (31.9, 33.3), (35.5, 36.6)]
    piers = [(a-2.2, b-2.2) for a, b in starts]
    gaps = [(.25, 2.48)]+[(a[1]+.1, b[0]-.1) for a, b in zip(piers, piers[1:])]
    bays(m, south, gaps, levels, 2, pier=piers, top=top+.6)
    # Return wall that forms one side of the Peter Street lobby.
    north = m.wall((36.35, 2.2), (2.2, 2.2))
    bays(m, north, [(1.1+i*4.15, 3.3+i*4.15) for i in range(8)], levels, 3)
    west = m.wall((2.2, 2.2), (2.2, -14.4))
    bays(m, west, [(1.4+i*4.1, 3.7+i*4.1) for i in range(4)], levels, 4, arch=False)
    if m.detail:
        # Glass guard around the roof terrace.
        for a, b in [((35.7, -19), (35.7, 1.6)), ((2.8, -19), (35.7, -19))]:
            wall = m.wall(a, b)
            m.quad(wall.pt(0, 18.45), wall.pt(wall.length, 18.45),
                   wall.pt(wall.length, 19.2), wall.pt(0, 19.2), SHEET)
            m.beam((*a, 19.22), (*b, 19.22), .045, FRAME, 4)


def west_warehouse(m):
    eave, ridge = 18.5, 20.4
    ring = [(-36.5, -19.6), (-18.5, -19.6), (-18.5, 20.2), (-34.7, 20.2), (-34.7, 18.5), (-36.5, 18.5)]
    m.prism(ring, 0, eave, OLD, cap=PAVER)
    # Sloped seam metal below a flat roof.
    lower, upper = rectangle(-27.55, .1, 17.2, 36.4), rectangle(-27.65, .2, 11.5, 31.2)
    m.prism(lower, eave, ridge, standing_seam("6b625b"), cap="c3c2bd", roof=upper)
    levels = [(1+f*3.6, 2.15) for f in range(5)]
    south = m.wall((-36.5, -19.6), (-18.5, -19.6))
    bays(m, south, [(.85+i*2.88, 2.85+i*2.88) for i in range(6)], levels, 5, arch=False)
    west = m.wall((-36.5, 18.5), (-36.5, -19.6))
    spans = [(18.5-n, 18.5-s) for s, n in [(11.9, 15.2), (7.5, 10.8), (3.1, 6.4), (-.3, 3.0), (-5.7, -.9),
                                         (-10.2, -6.9), (-14, -11.7), (-18, -15.7)]]
    bays(m, west, spans, levels, 6, arch=False)
    east = m.wall((-18.5, -14.4), (-18.5, 20.2))
    bays(m, east, [(1.2+i*4.2, 4.2+i*4.2) for i in range(7)], levels, 7, arch=False)
    north = m.wall((-18.5, 20.2), (-34.7, 20.2))
    bays(m, north, [(1+i*3.1, 3+i*3.1) for i in range(5)], levels, 8, arch=False)
    for x in (-36.05, -18.95):
        block(m, x-.45, -19.9, x+.45, -19.6, 0, eave+.5, OLD_PIER)
    if m.detail:
        south.box(9, eave-.1, 18.1, .35, .4, STONE, .08)
        west.box(west.length/2, eave-.1, west.length, .35, .35, STONE, .08)
        for x, y in ((-30.5, -9), (-24.5, -6), (-29, 6)):
            m.box(x, y, ridge, 1.6, 1.3, .5, EDGE, top=PANE, bottom=False)


def delta(m, x, y, turn=0):
    """Four inclined tubes meet at mid height and open again to the soffit."""
    knee, n = 10.6, (10 if m.detail else 4)
    c, s = cos(turn), sin(turn)
    for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        def at(r, q, z):
            u, v = a*r, b*q
            return (x+u*c-v*s, y+u*s+v*c, z)
        joint = at(.42, .42, knee)
        m.beam(at(3, 3.7, .06), joint, .56, STEEL, n)
        m.beam(joint, at(3.5, 4.7, SOFFIT-.02), .56, STEEL, n)


def sheet(m, a, b, z, top, rows, cols):
    """Clear lobby wall with slender trusses behind it."""
    wall = m.wall(a, b)
    m.quad(wall.pt(0, z), wall.pt(wall.length, z), wall.pt(wall.length, top), wall.pt(0, top), SHEET)
    for i in range(cols+1):
        if m.detail or i in (0, cols):
            s = wall.length*i/cols
            m.beam(wall.pt(s, z, -.12), wall.pt(s, top, -.12), .085, FRAME, 4)
    for j in range(1, rows):
        if m.detail or j % 3 == 0:
            h = z+(top-z)*j/rows
            m.beam(wall.pt(0, h, .03), wall.pt(wall.length, h, .03), .04, FRAME, 4)


def lobby(m):
    m.quad((-18.3, -14.3, .07), (32.1, -14.3, .07), (32.1, 16.2, .07), (-18.3, 16.2, .07), "a8a397")
    # Timber ceiling, facing down.
    m.quad((-18.3, 16.2, SOFFIT-.01), (32.1, 16.2, SOFFIT-.01),
           (32.1, -14.3, SOFFIT-.01), (-18.3, -14.3, SOFFIT-.01), WOOD)
    block(m, -8.1, 9.8, 16.7, 19.4, 0, SOFFIT, CORE)
    sheet(m, (32.1, 2.4), (32.1, 16.2), 0, SOFFIT, 9, 5)
    sheet(m, (32.1, 16.2), (16.7, 16.2), 4.3, SOFFIT, 7, 5)
    sheet(m, (-18.3, -14.3), (2.2, -14.3), 0, SOFFIT, 9, 7)
    sheet(m, (-8.1, 16.2), (-18.3, 16.2), 4.3, SOFFIT, 7, 3)
    for x, y in ((25.4, 7.2), (6.5, 5.7), (-8, -5.5)):
        delta(m, x, y)
        m.light(x, y, 1.5, 11, "ffbd74")
        m.light(x, y, 15, 9, "ffb060")
    # Timber lining and gallery along the back of the lobby.
    block(m, -8.1, 8.6, 16.7, 9.8, .07, 4.2, warm("8f5a2e"), "9a8e7d")
    # Recessed clerestory between the warehouse roof and the soffit.
    ring = [(2.6, -12.4), (29.6, -12.4), (29.6, 1.9)]
    for face, (a, b) in enumerate(zip(ring, ring[1:])):
        wall = m.wall(a, b)
        count = round(wall.length/2.6)
        for i in range(count):
            tint = ROOMS[i % 3] if (i*5+face*3) % 7 < 2 else PALE
            wall.panel((i+.5)*wall.length/count, 17.95, wall.length/count-.1, SOFFIT-18, tint, 0)
    # Low service range along the lane and entrance canopies on both streets.
    block(m, 16.7, 16.25, 32.1, 19.5, 0, 4.25, PANEL, CORE)
    block(m, -18.3, 16.25, -8.1, 19.4, 0, 4.25, CORE, PANEL)
    block(m, 32.15, 13.9, 36.4, 19.5, 3.65, 4.3, PANEL, CORE, True)
    block(m, 34.9, 18.2, 36.1, 19.3, 0, 3.65, CORE)
    block(m, -15.6, -18.2, -8.1, -14.35, 3.65, 4.3, PANEL, CORE, True)
    for x in (-15.2, -8.5):
        block(m, x-.2, -18, x+.2, -17.6, 0, 3.65, CORE)
    m.light(34, 15.2, 2.2, 3.2, "ffd29a")
    m.light(-11.9, -16.4, 2.2, 3.2, "ffd29a")
    if m.detail:
        for x, y in ((33.5, 15.25), (-11.9, -15.6)):
            m.column(x, y, .08, 1.05, 2.9, glass("71858b"), 12)
            m.column(x, y, 2.98, 1.12, .25, FRAME, 12)
        lane = m.wall((32.1, 19.5), (16.7, 19.5))
        for i in range(4):
            lane.panel(2.4+i*3.4, 1.1, 2.6, 2.1, PANE if i != 1 else ROOMS[0], .05)


def tower(m):
    # Fascia: the broad Peter Street panel hangs lower than the side bays.
    block(m, -18.3, -14.7, 35.4, 16.6, SOFFIT, FASCIA, PANEL, False)
    m.quad((32.1, 16.6, SOFFIT-.01), (35.4, 16.6, SOFFIT-.01),
           (35.4, -14.7, SOFFIT-.01), (32.1, -14.7, SOFFIT-.01), WOOD)
    m.quad((-18.3, -14.3, SOFFIT-.01), (32.1, -14.3, SOFFIT-.01),
           (32.1, -14.7, SOFFIT-.01), (-18.3, -14.7, SOFFIT-.01), PANEL)
    block(m, -18.3, -16.8, 32.1, -14.7, 24.2, FASCIA, PANEL, False, True)
    block(m, -18.3, 16.6, 32.1, 18.7, 24.2, FASCIA, PANEL, False, True)
    block(m, -21.6, -14.7, -18.3, 16.6, 24.2, FASCIA, PANEL, False, True)

    m.prism(PLAN, FASCIA, ROOF, GLASS, cap=PAVER)
    # Solid lift and stair spine on the lane side.
    block(m, -3.7, 18.7, 16.4, 19.5, SOFFIT, ROOF+.9, CORE)
    block(m, -3.7, 16.6, 16.4, 18.7, SOFFIT, 24.2, CORE, False, True)

    if m.detail:
        spine = m.wall((16.4, 19.5), (-3.7, 19.5))
        for f in range(12):
            spine.panel(spine.length/2, FASCIA+f*FLOOR, spine.length, .09, FRAME, .03)
        for i in range(1, 5):
            spine.panel(i*spine.length/5, SOFFIT, .07, ROOF-SOFFIT, FRAME, .03)

    faces = [((35.4, -14.7), (35.4, 16.6), 20, "east"),
             ((-18.3, -16.8), (32.1, -16.8), 30, "south"),
             ((-21.6, 16.6), (-21.6, -14.7), 19, "west"),
             ((32.1, 18.7), (16.4, 18.7), 9, "north"),
             ((-3.7, 18.7), (-18.3, 18.7), 9, "north")]
    for k, (a, b, count, side) in enumerate(faces):
        wall = m.wall(a, b)
        w = wall.length/count
        for f in range(11):
            z = FASCIA+f*FLOOR
            wall.panel(wall.length/2, z, wall.length, .5, DEEP if side == "east" else PANEL, .05)
            for i in range(count):
                s = (i+.5)*w
                if occupied(k+10, f, i):
                    wall.panel(s, z+.6, w-.16, FLOOR-.75, ROOMS[(i+f) % 3], .06)
                elif m.detail and (i*13+f*7+k*5) % 9 < 2:
                    wall.panel(s, z+.55, w-.12, FLOOR-.6, PALE if (i+f) % 2 else DEEP, .055)
            if side != "east":
                # Projecting sunshades cast the horizontal lines on the long faces.
                if m.detail:
                    wall.box(wall.length/2, z+FLOOR-.13, wall.length, .62, .1, EDGE, .3)
            elif m.detail:
                wall.box(wall.length/2, z+FLOOR-.1, wall.length, .16, .1, FRAME, .1)
        if side == "east":
            for i in range(count+1):
                if m.detail or i % 4 == 0:
                    wall.box(min(max(i*w, .06), wall.length-.06), FASCIA, .11, .34, SCREEN-FASCIA, FRAME if i % 4 else EDGE, .2)
        elif m.detail:
            for i in range(count+1):
                wall.box(min(max(i*w, .05), wall.length-.05), FASCIA, .1, .12, ROOF-FASCIA, FRAME, .1)
    for a, b in [((32.1, -16.8), (32.1, -14.7)), ((32.1, 16.6), (32.1, 18.7)),
                 ((32.1, -14.7), (35.4, -14.7)), ((35.4, 16.6), (32.1, 16.6)),
                 ((-18.3, -14.7), (-18.3, -16.8)), ((-18.3, 18.7), (-18.3, 16.6)),
                 ((-21.6, -14.7), (-18.3, -14.7)), ((-18.3, 16.6), (-21.6, 16.6))]:
        wall = m.wall(a, b)
        for f in range(11):
            if m.detail:
                wall.box(wall.length/2, FASCIA+f*FLOOR, wall.length, .16, .45, PANEL, .06)


def roof(m):
    # Parapets follow the three recessed bays.
    t, h = .38, PARAPET-ROOF
    for w, s, e, n in [(-18.3, -16.8, 32.1, -16.8+t), (-18.3, 18.7-t, -3.7, 18.7),
                       (16.4, 18.7-t, 32.1, 18.7), (-21.6, -14.7, -21.6+t, 16.6),
                       (-21.6+t, -14.7, -18.3, -14.7+t), (-21.6+t, 16.6-t, -18.3, 16.6),
                       (32.1-t, -16.8+t, 32.1, -14.7), (32.1-t, 16.6, 32.1, 18.7-t),
                       (-18.3, -16.8+t, -18.3+t, -14.7+t), (-18.3, 16.6-t, -18.3+t, 18.7-t)]:
        block(m, w, s, e, n, ROOF, ROOF+h, EDGE)
    # The Peter Street glass rises past the roof as an open screen.
    block(m, 35.22, -14.7, 35.4, 16.6, ROOF, SCREEN, PALE, EDGE)
    for y in (-14.6, 16.5):
        block(m, 32.1, y-.1, 35.22, y+.1, ROOF, SCREEN, PALE, EDGE)
    block(m, 32.3, -14.3, 32.6, 16.2, ROOF, ROOF+.55, EDGE)
    if m.detail:
        for i in range(13):
            y = -14.1+i*2.5
            m.beam((32.45, y, ROOF+.5), (35.2, y, SCREEN-.5), .06, FRAME, 4)
    # Planted ring, then the penthouse with its open plant court.
    block(m, -15.8, -12.4, 32.1, 15, ROOF, ROOF+.14, SEDUM)
    w, s, e, n, x = -12.8, -9.4, 29.1, 12, 18.2
    block(m, w, s, x, n, ROOF+.14, HOUSE-.35, CORE, MEADOW)
    block(m, -1.2, n, 13.6, 19.5, ROOF+.14, HOUSE-.35, CORE, MEADOW)
    for a, b, c, d in [(w, s, x, s+.35), (w, s+.35, w+.35, n), (w+.35, n-.35, -1.2, n),
                       (13.6, n-.35, x, n), (-1.2, n-.35, -.85, 19.5), (13.25, n-.35, 13.6, 19.5),
                       (-.85, 19.15, 13.25, 19.5), (x-.35, s+.35, x, n-.35)]:
        block(m, a, b, c, d, HOUSE-.35, HOUSE, EDGE)
    for a, b, c, d in [(x, s, e, s+.3), (x, n-.3, e, n), (e-.3, s+.3, e, n-.3)]:
        block(m, a, b, c, d, ROOF+.14, HOUSE, CORE, EDGE)
    block(m, x, s+.3, e-.3, n-.3, ROOF+.14, ROOF+.3, PAVER)
    # Cooling tower and fan at the surveyed high point.
    m.box(22.7, 1.8, ROOF+.3, 4.2, 5.4, TOP-ROOF-.75, PANEL, top="71797b", bottom=False)
    m.column(22.7, 1.8, TOP-.45, 1.75, .45, EDGE, 14 if m.detail else 8, cap="4d5558")
    block(m, 0, 16.8, 6.3, 19.1, HOUSE-.35, HOUSE+.25, EDGE)
    if m.detail:
        for i in range(4):
            a = pi*i/4
            m.box(22.7, 1.8, TOP-.04, 3.2, .3, .04, EDGE, a, bottom=False)
        for px, py, pw, pd, ph in [(-6, -1.5, 1.4, 1.4, .5), (6, -6.4, 4.4, .8, .45), (-4.2, -7.6, .8, .8, .5),
                                   (12, 3, .9, .9, .4), (5.2, 9.8, 1, 1, .75)]:
            m.box(px, py, HOUSE-.35, pw, pd, ph, EDGE, bottom=False)
        m.beam((18.2, 6.4, 70.2), (20.6, 4.5, 70.2), .22, PANEL, 6)
        for a, b in [((18.2, 11.7), (28.8, 4)), ((18.2, -9.1), (28.8, -2))]:
            m.beam((*a, HOUSE-.2), (*b, HOUSE-.2), .13, EDGE, 5)


def build(m):
    corner_warehouse(m)
    west_warehouse(m)
    lobby(m)
    tower(m)
    roof(m)
