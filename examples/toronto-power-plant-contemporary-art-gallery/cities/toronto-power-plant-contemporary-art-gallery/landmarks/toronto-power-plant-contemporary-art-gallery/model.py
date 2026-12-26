"""The Power Plant, its shared link and the former ice house, Toronto.

Local axes follow the brick grid. The lake is toward negative Y. Outlines come
from the City massing record, tier heights and openings are estimates.
"""
from art import brick, clear_glass, glass, leaf, lit, metal, pavers, rectangle, standing_seam, warm

GALLERY = [(-19.27, -36.22), (17.46, -42.25), (17.48, -11.33), (9.97, -11.33), (9.97, -5.7), (-19.27, -5.7)]
PAVILION = [(-14.6, 10.54), (21.5, 10.54), (21.5, 31.79), (-14.6, 31.79)]
DRUM = [(-10.6, 14.82), (17.5, 14.82), (17.5, 27.8), (-10.6, 27.8)]
TERRACE = [(-18.6, 7.54), (-10.62, 7.54), (-10.62, 10.54), (-14.6, 10.54), (-14.6, 31.79), (21.5, 31.79),
           (21.5, 10.54), (17.49, 10.54), (17.49, 7.54), (28.52, 7.54), (28.52, 17.18), (25.37, 17.18),
           (25.37, 24.96), (28.52, 24.96), (28.52, 35.79), (-18.58, 35.79), (-18.58, 26.58), (-16.62, 26.58),
           (-16.62, 16.18), (-18.6, 16.18)]
OUTLINE = [[-19.27, -36.22], [17.46, -42.25], [17.49, 10.54], [21.5, 10.54], [21.5, 31.79], [-14.6, 31.79],
           [-14.6, 10.54], [-10.62, 10.54], [-10.62, -5.7], [-19.27, -5.7]]

PLACE = dict(name="The Power Plant Contemporary Art Gallery", at=[-79.38206066, 43.63842801],
             group="attraction", angle=16.728, view=[1, -3, 9, 18.6, 60, 222], detail=54,
             replace=[OUTLINE],
             lot=dict(ground=[[-20.4, -37.3], [-4.2, -43.4], [18.7, -43.5], [18.7, 6.4], [29.2, 6.4], [29.2, 36.4],
                              [-18.7, 36.4], [-18.7, 6.5], [-11.6, 6.5], [-11.6, -4.7], [-20.2, -4.7]], surface="plaza"))

BRICK = brick("a65b43")
BRICK_DARK = brick("8b4937")
STACK = brick("a9573d")
COPING = metal("4b4a4a")
GRAVEL = "a89f90"
LOUVRE = metal("666b72")
SLAT = metal("484d54")
RAILING = metal("9aa3aa")
GLASS = glass("34495a")
SLOPE = glass("7891a1")
FRAME = metal("2f3437")
SOLAR = glass("26364c")
RED = "b93a37"
CREAM = warm("8f8a7c")
EAVE, HIP, DRUM_TOP = 9.6, 12.2, 18.0
PARAPET, LINK_TOP, LOW, LOBBY = 8.0, 10.1, 5.9, 5.6


def roofed(m, ring, top, wall, lip=.32, edge=COPING, inset=.35, z=0):
    """Walls with a shallow parapet around a gravel roof."""
    from math import hypot
    n = len(ring)
    inner = []
    for i in range(n):
        a, b, c = ring[i-1], ring[i], ring[(i+1) % n]
        u = ((b[0]-a[0]), (b[1]-a[1])); v = ((c[0]-b[0]), (c[1]-b[1]))
        lu, lv = hypot(*u), hypot(*v)
        p, q = (-u[1]/lu, u[0]/lu), (-v[1]/lv, v[0]/lv)
        k = inset/(1+p[0]*q[0]+p[1]*q[1])
        inner.append((b[0]+k*(p[0]+q[0]), b[1]+k*(p[1]+q[1])))
    m.prism(ring, z, top, wall, cap=False)
    m.cap(ring, top, edge, holes=[inner])
    m.sides(inner[::-1], top-lip, inner[::-1], top, edge)
    m.cap(inner, top-lip, GRAVEL)


def solar(m, x0, y0, x1, y1, z, rows):
    """Rows run east to west. The overview keeps one sheet of the same extent."""
    if not m.detail:
        m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, .22, SOLAR, bottom=False)
        return
    step = (y1-y0)/rows
    for i in range(rows):
        y = y0+i*step
        a, b = (x0, y+.1, z+.12), (x1, y+.1, z+.12)
        c, d = (x1, y+step-.2, z+.38), (x0, y+step-.2, z+.38)
        m.quad(a, b, c, d, SOLAR)
        m.quad((x1, y+step-.2, z), (x0, y+step-.2, z), d, c, COPING)


def skylight(m, x, y, z, w):
    m.box(x, y, z, w, w, .4, RAILING, top=False, bottom=False)
    m.prism(rectangle(x, y, w, w), z+.4, z+.4+w*.3, SLOPE, cap=False, roof=rectangle(x, y, .05, .05))
    if m.detail:
        for a, b in rectangle(x, y, w, w):
            m.wire((a, b, z+.42), (x, y, z+.42+w*.3), .05, RAILING)


def opening(m, face, s, z, w, h, columns=2, rows=2, light=False):
    face.panel(s, z, w, h, CREAM if light else GLASS, .05)
    if m.detail:
        face.box(s, z-.16, w+.3, .22, .16, BRICK_DARK, .06)
        face.panel(s, z+h, w+.3, .24, BRICK_DARK, .05)
        for i in range(1, columns):
            face.panel(s-w/2+w*i/columns, z, .07, h, FRAME, .09)
        for i in range(1, rows):
            face.panel(s, z+h*i/rows, w, .07, FRAME, .1)


def blank_sign(m, face, s, z, w, h, tint):
    face.box(s, z, w, .24, h, tint, .13)


def gallery(m):
    roofed(m, GALLERY, PARAPET, BRICK)
    south, east, _, _, north, west = m.walls(GALLERY)
    if m.detail:
        for face in (south, east, north, west):
            for z in (6.05, 6.3):
                face.box(face.length/2, z, face.length, .14, .12, BRICK_DARK, .05)
            face.box(face.length/2, 0, face.length, .14, .55, BRICK_DARK, .04)
    # East wall, toward the lawn. Five narrow bays near the chimney.
    for i in range(5):
        opening(m, east, east.length-6.8-i*1.75, 3.7, .82, 1.9, 1, 2, i == 3)
    blank_sign(m, east, east.length-4.1, 6.55, 4.9, 1.05, RED)
    east.panel(east.length-3.1, 1.2, 1.9, 4, "d8d6cf", .06)
    # West wall, toward the pond.
    west.panel(1.5, .05, 1.1, 2.35, "a4a9ad", .06)
    for i in range(4):
        opening(m, west, 7.7+i*5.35, 1.3, 3.35, 3, 4, 3, i == 2)
    blank_sign(m, west, west.length-3.1, 6.5, 4.3, 1.05, RED)
    # The service door stands beside the shared entrance.
    s = north.length-4.35
    north.panel(s, .05, 3.5, 3.55, metal("7e868b"), .06)
    opening(m, north, s+.55, 4.55, 1, 1.25, 1, 1)
    blank_sign(m, north, s-.2, 6.55, 6.2, 1.05, RED)
    if m.detail:
        for i in range(1, 6):
            north.panel(s, .05+3.55*i/6, 3.5, .06, FRAME, .09)
        for i in range(1, 4):
            north.panel(s-1.75+3.5*i/4, .05, .05, 3.55, FRAME, .1)
        north.panel(s, 3.6, 3.9, .3, BRICK_DARK, .06)
    # The lake wall has no clear published view. Keep its four openings plain.
    for i, s in enumerate((5.2, 11, 25.8, 31.5)):
        opening(m, south, s, 1.3, 3.2, 3, 4, 3, i == 2)
    a, b, tip = south.xy(16.1), south.xy(20.9), south.xy(18.7, 3)
    prow = [a, tip, b]
    m.prism(prow, 0, 3.6, GLASS, cap=False)
    m.tri((*a, 3.6), (*tip, 3.6), south.pt(18.5, 5.1, .03), SLOPE)
    m.tri((*tip, 3.6), (*b, 3.6), south.pt(18.5, 5.1, .03), SLOPE)
    if m.detail:
        for p, q in ((a, tip), (tip, b)):
            face = m.wall(p, q)
            for i in range(4):
                face.panel(face.length*i/3, 0, .08, 3.6, FRAME, .04)
            face.panel(face.length/2, 2.4, face.length, .08, FRAME, .05)
        for face, spots in ((east, (6, 14, 22)), (south, (4, 32))):
            for s in spots:
                m.beam(face.pt(s, 7.9, -.1), face.pt(s, 8.95, .1), .05, COPING)
                face.box(s, 8.9, .24, .55, .14, COPING, .3)


def gallery_roof(m):
    z = PARAPET-.32
    # The raised gallery, its open plant well, and the long clerestory.
    m.prism([(-10.2, -32.6), (.6, -32.6), (.6, -19), (5.4, -19), (5.4, -12.3), (-10.2, -12.3)], z, 11, LOUVRE, cap="b7bab5")
    m.box(-4.7, -15.7, 11, 7, 5, .04, SLAT, bottom=False)
    m.box(-3.9, -15.7, 11.04, 2.4, 3.4, 1.35, metal("b3b9bb"), bottom=False)
    m.prism(rectangle(-3.9, -15.7, 2.4, 3.4), 12.39, 13.1, metal("c1c7c8"), roof=rectangle(-3.9, -15.7, 1.4, 2.2))
    y0, y1 = -33, -19.02
    m.quad((4.4, y0, z), (4.4, y1, z), (4.4, y1, 9.6), (4.4, y0, 9.6), LOUVRE)
    m.quad((4.4, y0, 9.6), (4.4, y1, 9.6), (.6, y1, 12.2), (.6, y0, 12.2), SLOPE)
    m.quad((.6, y0, z), (4.4, y0, z), (4.4, y0, 9.6), (.6, y0, 12.2), GLASS)
    m.quad((4.4, y1, 9.6), (.6, y1, 9.6), (.6, y1, 12.2), (.6, y1, 12.2), GLASS)
    m.quad((.6, y1, 10.9), (.6, y0, 10.9), (.6, y0, 12.2), (.6, y1, 12.2), COPING)
    if m.detail:
        for i in range(14):
            y = y0+(y1-y0)*i/13
            m.wire((4.42, y, 9.63), (.6, y, 12.24), .055, RAILING)
        for x, h in ((3.1, 10.52), (1.85, 11.38)):
            m.wire((x, y0, h), (x, y1, h), .05, RAILING)
        for a, b in ((( -10.2, -12.3), (-10.2, -32.6)), ((5.4, -12.3), (-10.2, -12.3)), ((-10.2, -32.6), (.6, -32.6))):
            face = m.wall(a, b)
            for j in range(6):
                face.panel(face.length/2, 8+j*.5, face.length, .16, SLAT, .05)
        for x, y in ((3.5, -13.8), (1.6, -13.8), (3.4, -17)):
            m.column(x, y, 11, .28, .65, RAILING, 8)
        m.box(-12.8, -10.3, z, 2.2, 1, .8, RAILING, bottom=False)
        m.rail([(-7.8, -6.5, z+.6), (-7.8, -8.7, z+.6), (-7.8, -8.7, z+1.8), (-7.8, -12.3, z+1.8)], .22, RAILING, 6)
    solar(m, -17.9, -33.2, -13, -8.5, z, 15)
    solar(m, 9.4, -39.4, 15.9, -23.8, z, 10)
    solar(m, 11.6, -20.4, 15.9, -12.6, z, 5)
    for x, y, w in ((3.9, -9.1, 3.2), (7.9, -9.1, 2), (9.7, -21.8, 1.9)):
        skylight(m, x, y, z, w)


def link(m):
    # Brick shoulder on the pond side, louvred screen behind it.
    m.prism([(-10.62, -5.7), (-8.09, -5.7), (-8.09, 10.54), (-10.62, 10.54)], 0, LOW, BRICK, cap=COPING)
    roofed(m, [(-8.09, -5.7), (10.04, -5.7), (10.04, 14.82), (-8.09, 14.82)], LINK_TOP, LOUVRE, lip=.45)
    west = m.wall((-10.62, 10.54), (-10.62, -5.7))
    west.panel(12.7, .05, 5, 3.85, GLASS, .05)
    west.box(12.7, 3.95, 5.4, .5, 1.05, COPING, .18)
    west.panel(11.1, .1, .9, 2.4, CREAM, .1)
    if m.detail:
        for i in range(6):
            west.panel(10.2+i, .05, .08, 3.85, FRAME, .09)
        west.panel(12.7, 2.5, 5, .08, FRAME, .1)
        screen = m.wall((-8.09, 10.54), (-8.09, -5.7))
        for j in range(9):
            screen.panel(screen.length/2, 6.05+j*.44, screen.length, .15, SLAT, .04)
        for i in range(9):
            screen.panel(.05+(screen.length-.1)*i/8, LOW, .08, LINK_TOP-LOW, RAILING, .09)
        for z in (7.3, 8.7):
            screen.panel(screen.length/2, z, screen.length, .08, RAILING, .1)
        side = m.wall((10.04, -5.7), (10.04, 10.54))
        for j in range(9):
            side.panel(side.length/2, 6.05+j*.44, side.length, .15, SLAT, .04)
    z = LINK_TOP-.45
    solar(m, -5.6, -4.4, 6.9, 6.4, z, 7)
    solar(m, -5.6, 8.4, 1.3, 11.2, z, 2)
    skylight(m, 3.3, 9.8, z, 1.8)
    if m.detail:
        for x, y in ((8.5, 1.8), (-6.7, 5), (-1, 7.4), (8.6, 5.4)):
            m.column(x, y, z, .33, .7, RAILING, 8)
    # Lower lobby on the lawn side.
    roofed(m, [(10.04, -5.7), (17.49, -5.7), (17.49, 10.54), (10.04, 10.54)], LOBBY, BRICK)
    east = m.wall((17.49, -5.7), (17.49, 10.54))
    east.panel(6.2, .05, 5.2, 3.2, GLASS, .05)
    east.box(6.2, 3.35, 6.2, .4, 1.15, COPING, .18)
    east.panel(7.5, .1, .9, 2.4, CREAM, .1)
    east.panel(12.2, 1.6, 2.6, 3.2, "d8d6cf", .06)
    if m.detail:
        for i in range(6):
            east.panel(3.6+i*1.04, .05, .08, 3.2, FRAME, .09)
        east.panel(6.2, 2.4, 5.2, .08, FRAME, .1)


def chimney(m):
    x, y = 14.53, -8.8
    # A small glazed corner closes around the foot of the stack.
    m.quad((17.1, -11.33, 0), (17.1, -5.7, 0), (17.1, -5.7, 3.4), (17.1, -11.33, 3.4), GLASS)
    m.quad((9.97, -11.33, 4.1), (17.1, -11.33, 3.4), (17.1, -5.7, 3.4), (9.97, -5.7, 4.1), standing_seam("c9cdcb"))
    if m.detail:
        face = m.wall((17.1, -11.33), (17.1, -5.7))
        for i in range(6):
            face.panel(face.length*i/5, 0, .08, 3.4, FRAME, .04)
    n = 28 if m.detail else 14
    m.lathe(x, y, [(1.94, 0), (1.45, 30.3), (1.76, 32.1), (1.76, 33.2), (1.68, 33.5)], STACK, n)
    m.column(x, y, 33.45, 1.68, .05, metal("6d7674"), n)
    if m.detail:
        for z, r in ((30.7, 1.55), (31.2, 1.64), (31.7, 1.73), (32.3, 1.79), (32.8, 1.79)):
            m.column(x, y, z, r, .16, BRICK_DARK, n)
    for u, h in ((-.95, 34.15), (0, 34.3), (.95, 34.15)):
        m.wire((x+u, y, 33.5), (x+u, y, h), .045, COPING)
    m.wire((x-.3, y, 34.25), (x+.3, y, 34.25), .05, COPING)


def theatre(m):
    # The bright steps, terrace and planted edge remain below the glass foyer.
    m.prism(TERRACE, 0, 1.2, metal("3d3f40"), cap=pavers("b3a795"))
    for x, side, y0, y1 in ((25.37, 1, 17.18, 24.96), (-16.62, -1, 16.18, 26.58)):
        for i in range(3):
            w = (3-i)*.55
            m.box(x+side*w/2, (y0+y1)/2, i*.3, w, y1-y0, .3, "a39b8d", bottom=False)
    for x, y, w, d in ((26.9, 12.4, 1.1, 7.6), (26.9, 30, 1.1, 7.4), (6.2, 34.7, 10.5, .9), (-15.8, 34.6, 3.6, 1.1), (-17.5, 11.8, 1, 6.4)):
        m.box(x, y, 1.2, w, d, .7, leaf("6f8757"), bottom=False)
    for x in (17, -7.3):
        m.box(x, 34.4, 3.7, 3.4, 2.2, .16, SLOPE)
        for u in (-1.5, 1.5):
            m.box(x+u, 35.2, 1.2, .14, .14, 2.5, FRAME, bottom=False)

    # Hipped glass skirt around the older brick volume.
    (sw, se, ne, nw), (a, b, c, d) = PAVILION, DRUM
    faces = [(m.wall((10.04, 10.54), se), 7), (m.wall(se, ne), 13), (m.wall(ne, nw), 22),
             (m.wall(nw, sw), 13), (m.wall(sw, (-8.09, 10.54)), 4)]
    for j, (face, bays) in enumerate(faces):
        s, step, storey = face.length/2, face.length/bays, (EAVE-1.2)/6
        face.panel(s, 0, face.length, EAVE, GLASS, 0)
        for i in range(bays):
            for f in range(6):
                if (i*i*13+f*f*29+i*f*17+j*31+i*5) % 41 < 5:
                    face.panel((i+.5)*step, 1.2+f*storey+.08, step-.16, storey-.16, CREAM, .04)
        stride = 1 if m.detail else 3
        for i in range(0, bays+1, stride):
            face.panel(min(max(i*step, .07), face.length-.07), 1.2, .13, EAVE-1.2, FRAME, .07)
        for f in range(0, 7, 1 if m.detail else 3):
            face.panel(s, 1.2+f*storey-.06, face.length, .13, FRAME, .09)
        face.box(s, EAVE-.12, face.length, .3, .24, FRAME, .05)
    low = lambda p: (*p, EAVE+.12)
    high = lambda p: (*p, HIP)
    m.quad(low(se), low(ne), high(c), high(b), SLOPE)
    m.quad(low(ne), low(nw), high(d), high(c), SLOPE)
    m.quad(low(nw), low(sw), high(a), high(d), SLOPE)
    m.quad(low(sw), low((-8.09, 10.54)), high((-8.09, 14.82)), high(a), SLOPE)
    m.quad(low((10.04, 10.54)), low(se), high(b), high((10.04, 14.82)), SLOPE)
    if m.detail:
        for p, q, r, t, n in ((se, ne, b, c, 13), (ne, nw, c, d, 22), (nw, sw, d, a, 13)):
            for i in range(n+1):
                k = i/n
                m.wire((p[0]+(q[0]-p[0])*k, p[1]+(q[1]-p[1])*k, EAVE+.17),
                       (r[0]+(t[0]-r[0])*k, r[1]+(t[1]-r[1])*k, HIP+.05), .05, RAILING)

    roofed(m, DRUM, DRUM_TOP, BRICK, lip=.4, z=9.5)
    for j, face in enumerate(m.walls(DRUM)):
        spots = [.45+i*(face.length-.9)/8 for i in range(9)] if j in (0, 2) else [face.length*.35, face.length*.68]
        for s in spots:
            face.box(s, HIP-.5, .72, .5, DRUM_TOP-HIP+.1, BRICK_DARK, .22)
        face.box(face.length/2, DRUM_TOP-.3, face.length+.1, .16, .3, COPING, .07)
    north = m.wall(c, d)
    blank_sign(m, north, 9.6, 12.7, 5.6, 2.9, FRAME)
    north.box(9.6, 12.95, 5, .1, 2.4, "59615f", .3)
    z = DRUM_TOP-.4
    solar(m, -8.9, 17, 1.9, 25.4, z, 6)
    solar(m, 3.1, 17, 14.2, 25.4, z, 6)
    if m.detail:
        for y in (8, 13, 16.6):
            m.column(28.2, y, 1.2, .05, 1, COPING, 6)
        for p, q in (((28.3, 7.7), (28.3, 17)), ((28.3, 25.1), (28.3, 35.6)), ((28.3, 35.6), (-18.3, 35.6)), ((-18.4, 35.6), (-18.4, 26.8))):
            for h in (1.75, 2.2):
                m.wire((*p, h), (*q, h), .035, COPING)


def build(m):
    theatre(m)
    link(m)
    gallery(m)
    gallery_roof(m)
    chimney(m)
    for x, y, z, r in ((18.6, -1, 3, 7), (18.4, -8.8, 3, 6), (-12, -2, 3.2, 6), (27, 21, 3, 7), (3, 33.5, 3, 7), (0, -42.2, 2.8, 5)):
        m.light(x, y, z, r, "ffc98a")
