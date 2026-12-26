"""The White Tower, the Norman keep at the centre of the Tower of London.

Local +Y is the north front. The chapel apse swells from the south-east corner.
"""
from math import cos, sin, pi, tau, radians
from art import ashlar, brass, glass, metal, pavers, shingle, standing_seam, warm, circle, rectangle

W, S = 15.5, 17.8                    # half width and half length of the main block
AX, AY, AR = 13.2, -10.7, 7.1        # chapel apse
GUTTER, SILL, TOP = 25.2, 26.35, 27.5
CORNICE = 33.5


def apse(r, n=10):
    end = radians(71.1)
    return [(AX+r*cos(-pi/2+(end+pi/2)*i/n), AY+r*sin(-pi/2+(end+pi/2)*i/n)) for i in range(n+1)]


BODY = [(-W, -S), *apse(AR), (W, S), (-W, S)]
# Ground outlines: the battered plinth, the round turret and the oak stair.
FOOT = [(-17.8, -20.1), *apse(AR+2), (17.5, 12), (12, S), (-17.8, S)]
STAIR = [(-12.45, -22.2), (8.4, -22.2), (8.4, -18.5), (-12.45, -18.5)]

PLACE = dict(name="White Tower", at=[-.076047, 51.508071], angle=-5.5, group="attraction",
             view=[0, -1, 17, 18.2, 58, 32], detail=62, replace=[FOOT, circle(12.9, 15.2, 4.3, 12), STAIR],
             lot=dict(ground=[-20, -23, 23, 23.2]))

RUBBLE = shingle("c3b79e")
DRESS = ashlar("ddd6c4")
COPING = ashlar("c9c2b1")
PLINTH = shingle("978b75")
LEAD = standing_seam("98a2a9")
ROOF = standing_seam("abb4b9")
DARK = metal("4c5357")
PANE = glass("2c353c")
ROOM = warm("4a4a45")
OAK = "4e3b2c"
RAIL = "9a6a41"
GOLD = brass("d2a446")
STEP = ashlar("aaa08d")


def opening(m, face, s, z, w, h, key=1, out=.05, frame=.32):
    """Round-headed window with a pale surround. A few keep a light at night."""
    n = 6 if m.detail else 3
    face.arch(s, z-frame*.7, w+2*frame, h+1.7*frame, DRESS, out, n)
    face.arch(s, z, w, h, ROOM if key % 17 == 0 else PANE, out+.07, n)


def blind_arch(m, face, s, z, w, spring):
    """Pale voussoirs around the recessed first-floor bays."""
    r, n = w/2, 8 if m.detail else 5
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        face.model.quad(*[face.pt(s+q*cos(t), spring+q*sin(t), .06)
                          for q, t in ((r-.36, a), (r, a), (r, b), (r-.36, b))], DRESS)
    if m.detail:
        for u in (-r+.18, r-.18):
            face.panel(s+u, z, .36, spring-z, DRESS, .06)


def buttress(m, face, s, w=1.7):
    face.box(s, 1.6, w, .95, 16.6, DRESS, .12, COPING)
    face.box(s, 18.2, w*.76, .62, 6.9, DRESS, .1, COPING)


def parapet(m, face, a, b, count):
    """A solid breast wall and evenly spaced merlons between two stations."""
    face.box((a+b)/2, GUTTER, b-a, .8, SILL-GUTTER, RUBBLE, -.4, COPING)
    pitch = (b-a)/count
    for i in range(count):
        s = a+pitch*(i+.5)
        face.box(s, SILL, pitch*.63, .8, TOP-SILL-.16, RUBBLE, -.4, False if m.detail else COPING)
        if m.detail:
            face.box(s, TOP-.16, pitch*.63+.16, .96, .16, COPING, -.4)


def vane(m, x, y, z):
    """Gilded banner and crown on an iron staff, kept in both levels."""
    m.beam((x, y, z), (x, y, z+2.65), .07, DARK, 4)
    for side in (1, -1):
        q = [(x+.08, y, z+1.62), (x+.98, y, z+1.62), (x+.98, y, z+2.22), (x+.08, y, z+2.22)]
        m.quad(*(q if side > 0 else q[::-1]), GOLD)
    m.ellipsoid(x, y, z+2.77, .23, .23, .26, GOLD, 6, 4 if m.detail else 2)
    if m.detail:
        m.beam((x-.95, y, z+1.9), (x, y, z+1.9), .05, GOLD, 4)
        for dx, dy in ((.72, 0), (0, .72)):
            m.beam((x-dx, y-dy, z+.98), (x+dx, y+dy, z+.98), .045, DARK, 4)


def cupola(m, x, y, r, z, rise):
    n = 16 if m.detail else 8
    shape = [(1, 0), (1.01, .14), (.9, .31), (.67, .47), (.36, .62), (.17, .76), (.09, .92), (.09, 1)]
    if not m.detail:
        shape = [shape[i] for i in (0, 2, 4, 7)]
    m.lathe(x, y, [(r*a, z+rise*b) for a, b in shape], LEAD, n)
    m.ellipsoid(x, y, z+rise+.2, .42, .42, .36, DARK, 8 if m.detail else 5, 4 if m.detail else 3)
    vane(m, x, y, z+rise+.48)


def square_turret(m, x, y, size, base, outer):
    """Rubble shaft, pale corners, two storeys of little lights, lead cupola."""
    ring = rectangle(x, y, size, size)
    m.prism(ring, base, CORNICE, RUBBLE, cap=False)
    for j, face in enumerate(m.walls(ring)):
        low = base if j in outer else GUTTER
        for s in (.36, size-.36):
            face.panel(s, low, .72, CORNICE-low, DRESS, .045)
        for s in (size*.31, size*.69):
            opening(m, face, s, 31.9, .5, 1.05, frame=.13)
            if m.detail:
                opening(m, face, s, 29.1, .5, 1.05, frame=.13)
        if j in outer and base < 5:
            for z in (12.1, 16.6, 21):
                opening(m, face, size/2, z, .55, 1.35, frame=.25)
    m.box(x, y, CORNICE, size+.95, size+.95, .34, DARK)
    cupola(m, x, y, size*.475, CORNICE+.34, 3.85)


def stair_turret(m):
    x, y, n = 12.9, 15.2, 20 if m.detail else 12
    m.column(x, y, 0, 4, 25.7, RUBBLE, n, cap=COPING)
    m.column(x, y, 25.7, 3.55, CORNICE-25.4, RUBBLE, n, cap=False)
    for a in (-.38, .5, 1.16, 2.02):
        m.box(x+3.92*cos(a), y+3.92*sin(a), 0, .75, 1.35, 25.7, DRESS, a, COPING, False)
    ring = circle(x, y, 3.55, 8, pi/8)
    for j, face in enumerate(m.walls(ring)):
        s = face.length/2
        opening(m, face, s, 31.8, .7, 1.3, out=.34, frame=.2)
        opening(m, face, s, 28.6, .75, 1.6, out=.34, frame=.22)
    m.column(x, y, CORNICE+.3, 4.02, .4, DARK, n)
    cupola(m, x, y, 3.72, CORNICE+.7, 4.9)


def flight(m, x0, z0, x1, z1, y0, y1, side, tread):
    """Stair ramp between two landings with a solid balustrade on each side."""
    if x0 > x1:
        x0, z0, x1, z1 = x1, z1, x0, z0
    m.quad((x0, y0, z0), (x1, y0, z1), (x1, y1, z1), (x0, y1, z0), tread)
    for y in (y0, y1):
        q = [(x0, y, max(0, z0-.35)), (x1, y, max(0, z1-.35)), (x1, y, z1+1), (x0, y, z0+1)]
        m.quad(*q, side)
        m.quad(*q[::-1], side)


def oak_stair(m):
    """The visitor stair to the original raised doorway in the south wall."""
    y0, y1 = -22.05, -19.65
    m.box(-10.35, -20.05, 8.35, 3.9, 4, .25, OAK)
    decks = [(-12.3, -8.4, 8.6), (-4.7, -2.2, 6.1), (1.9, 4.3, 3.2)]
    for i, (a, b, z) in enumerate(decks):
        if i:
            m.box((a+b)/2, (y0+y1)/2, z-.25, b-a, y1-y0, .25, OAK)
        m.box((a+b)/2, y0, z, b-a, .12, 1.05, RAIL)
        posts = (a, b) if i else (a, (a+b)/2, b)
        for x in posts:
            for y in (y0, y1):
                m.box(x, y, 0, .28, .28, z+1.25, OAK, bottom=False)
    m.box(-12.3, (y0+y1)/2, 8.6, .12, y1-y0, 1.05, RAIL)
    for a, b in ((decks[0][1:], decks[1][::2]), (decks[1][1:], decks[2][::2]), (decks[2][1:], (8.4, .05))):
        flight(m, *a, *b, y0, y1, RAIL, OAK)
    if m.detail:
        for x0, x1, h0, h1 in ((-12.3, -10.35, 8.3, 8.3), (-10.35, -8.4, 8.3, 8.3),
                               (-8.4, -6.55, 8.1, 6.9), (-6.55, -4.7, 6.9, 5.8),
                               (-4.7, -2.2, 5.8, 5.8), (-2.2, -.15, 5.6, 4.2), (-.15, 1.9, 4.2, 2.9),
                               (1.9, 4.3, 2.9, 2.9)):
            for k in range(2 if h0 > 4 else 1):
                n = 2 if h0 > 4 else 1
                a0, a1, b0, b1 = h0*k/n, h0*(k+1)/n, h1*k/n, h1*(k+1)/n
                m.beam((x0, y0, a0), (x1, y0, b1), .09, OAK, 4)
                m.beam((x0, y0, a1), (x1, y0, b0), .09, OAK, 4)


def north_stairs(m):
    y0, y1 = 18.5, 20.5
    for x, foot in ((6.5, .7), (-3.1, -9.4)):
        m.box(x, 19.2, 0, 2.6, 2.6, 4.2, STEP, bottom=False)
        flight(m, x-1.3, 4.2, foot, .05, y0, y1, DARK, STEP)
        # Masonry below the treads.
        for y, turn in ((y1-.06, 1), (y0+.06, 0)):
            t = [(x-1.3, y, 0), (foot, y, 0), (x-1.3, y, 4.1)]
            m.tri(*(t if turn else (t[0], t[2], t[1])), STEP)
        m.box(x, y1, 4.2, 2.6, .08, 1, DARK)


def fronts(m):
    south = m.wall((-W, -S), (AX, -S))
    west = m.wall((-W, S), (-W, -S))
    north = m.wall((W, S), (-W, S))
    east = m.wall(apse(AR)[-1], (W, S))

    # South. The first two upper bays keep their paired Norman lights.
    sx = lambda x: x+W
    for x, w in ((-6.4, 1.9), (0, 1.9), (6, 1.7), (12, 1.7)):
        buttress(m, south, sx(x), w)
    for i, (x, wide) in enumerate(((-9, 3.1), (-3.2, 4.3), (3, 4.1), (9, 4.1))):
        blind_arch(m, south, sx(x), 14.1, wide, 17.3)
        opening(m, south, sx(x), 15.5, 1.15 if i > 1 else 1.35, 2.3, i+3)
        if i:
            opening(m, south, sx(x), 9.5, 1.15 if i > 1 else 1.5, 2.1 if i > 1 else 3, i+15)
        if i > 1:
            opening(m, south, sx(x), 20.1, 1.15, 2.1, i+5)
    opening(m, south, sx(-9.1), 8.6, 2.1, 3.75)
    for x in (-9.75, -8.05, -4.35, -2.1):
        if m.detail:
            south.arch(sx(x), 20, 1.62, 2.55, DRESS, .05, 6)
        for u in (-.37, .37):
            blocked = x == -2.1
            south.arch(sx(x+u), 20.3, .52, 1.55, RUBBLE if blocked else PANE, .12, 4 if m.detail else 2)
    if m.detail:
        for x in (6, 12):
            south.arch(sx(x), 15.6, .42, 1.5, PANE, .64, 4)
            south.arch(sx(x), 20.3, .38, 1.4, PANE, .45, 4)

    # West. Five regular bays with tall entrance-floor windows.
    for y in (-7.62, -2.54, 2.54, 7.62):
        buttress(m, west, S-y)
    for i in range(5):
        s = S-10.16+5.08*i
        blind_arch(m, west, s, 14.1, 3.35, 17.35)
        opening(m, west, s, 8.2, 1.65, 4.1, i*5+14)
        opening(m, west, s, 14.95, 1.7, 3.05, i*7+3)
        opening(m, west, s, 20.2, 1.35, 2.45, i*3+7)

    # North. The second bay from the round turret has no large first-floor window.
    for x in (4.1, -.7, -5.5):
        buttress(m, north, W-x, 1.6)
    for i, x in enumerate((6.5, 1.7, -3.1, -7.95)):
        s = W-x
        blind_arch(m, north, s, 14.1, 3.15, 17.2)
        if i != 1:
            opening(m, north, s, 14.6, 1.4, 3.4, i*5+7)
        elif m.detail:
            opening(m, north, s-.9, 15.2, .4, 1.4, frame=.2)
        opening(m, north, s, 20.4, 1.4 if i == 2 else .95, 3 if i == 2 else 2.1, i+4)
    for x in (6.5, -3.1):
        opening(m, north, W-x, 4.2, 1.6, 3.4)
    opening(m, north, W+7.95, 6.2, .75, 2)

    # East, between the apse and the stair turret.
    start = east.a[1]
    for y in (1.1, 6.15):
        buttress(m, east, y-start)
    for i, y in enumerate((-1.45, 3.62, 8.65)):
        s = y-start
        blind_arch(m, east, s, 14.1, 3.3, 17.3)
        opening(m, east, s, 8.4, 1.6, 3.9, i*4+9)
        opening(m, east, s, 15, 1.65, 2.8, i*6+5)
        opening(m, east, s, 20.6, .95, 1.75, i+2)

    # Chapel apse, five narrow bays.
    curve = m.walls(apse(AR, 5))[:5]
    for i, face in enumerate(curve):
        s = face.length/2
        blind_arch(m, face, s, 14.1, 2.6, 17.4)
        for z in (9.6, 15.4, 20.2):
            opening(m, face, s, z, .95, 1.95, i*5+int(z)+4, out=.28, frame=.26)
    points = apse(AR, 5)
    for i, (x, y) in enumerate(points[1:], 1):
        a = -pi/2+(radians(71.1)+pi/2)*i/5
        m.box(x, y, 1.6, .95, 1.1, 16.6, DRESS, a, COPING, False)
        m.box(x, y, 18.2, .7, .85, 6.9, DRESS, a, COPING, False)

    parapet(m, south, W-10.5, sx(10.6), 9)
    parapet(m, west, S-12.6, S+12.6, 11)
    parapet(m, north, W-9.4, W+10.5, 8)
    parapet(m, east, .2, 11.6-start, 6)
    for i, face in enumerate(m.walls(apse(AR, 5))[:5]):
        # Outer faces follow the chord set just outside the curved wall.
        face.box(face.length/2, GUTTER, face.length, .7, SILL-GUTTER, RUBBLE, -.17, COPING)
        face.box(face.length/2, SILL, 1.9, .7, TOP-SILL, RUBBLE, -.17, COPING)

    # String courses wrap the fronts between the turrets.
    for z in (13.75, 24.15) if m.detail else (13.75,):
        for face, a, b in ((south, W-10.5, sx(AX)), (west, S-12.6, S+12.6),
                           (north, W-9.4, W+10.5), (east, 0, 11.6-start)):
            face.panel((a+b)/2, z, b-a, .3, DRESS, .075)
    if m.detail:
        # Lead downpipes with their hopper heads.
        for face, s in ((west, S-6.45), (west, S+3.75), (south, sx(11)), (north, W+.35)):
            face.box(s, 2.8, .19, .19, 20.4, DARK, .2)
            face.box(s, 23.2, .8, .42, .45, DARK, .24)


def leads(m):
    """Two shallow lead roofs, west broader than east, with a dark gutter between."""
    for x0, x1 in ((-13.3, .7), (1.35, 13.9)):
        mid = (x0+x1)/2
        a, b = -16.1, 16.1
        z0, z1 = GUTTER+.32, GUTTER+.95
        m.quad((x0, a, z0), (mid, a, z1), (mid, b, z1), (x0, b, z0), ROOF)
        m.quad((mid, a, z1), (x1, a, z0), (x1, b, z0), (mid, b, z1), ROOF)
        for y, order in ((a, 1), (b, -1)):
            tip = [(x0, y, z0), (x1, y, z0), (mid, y, z1)][::order]
            m.tri(*tip, LEAD)
            low = [(x0, y, GUTTER), (x1, y, GUTTER), (x1, y, z0), (x0, y, z0)][::order]
            m.quad(*low, LEAD)
        for x, order in ((x0, -1), (x1, 1)):
            m.quad(*[(x, a, GUTTER), (x, b, GUTTER), (x, b, z0), (x, a, z0)][::order], LEAD)
        if m.detail:
            m.box(mid+1.5, 4.8, GUTTER+.6, 1, .8, .5, DARK, bottom=False)


def flagstaff(m):
    x, y = -13.9, 2.2
    m.beam((x, y, GUTTER), (x, y, 42.8), .15, "e9e8e0", 6 if m.detail else 4, .08)
    m.ellipsoid(x, y, 42.9, .2, .2, .2, GOLD, 6, 3)
    # A plain drooping cloth in the red of the flag flown here.
    q = [(x+.1, y, 40.2), (x+2.5, y+.3, 39.8), (x+2.5, y+.3, 41.5), (x+.1, y, 42.1)]
    for cloth in (q, q[::-1]):
        m.quad(*cloth, "a83b3f")


def build(m):
    m.prism(BODY, 0, GUTTER, RUBBLE, cap=standing_seam("7d878e"))
    neck = [(-16.1, -18.4), *apse(AR+.5), (16, 12), (12, S), (-16.1, S)]
    m.prism(FOOT, 0, 2.8, PLINTH, roof=neck)
    # The two western angles stand proud of the walls by a buttress depth.
    square_turret(m, -13.2, -15.5, 5.4, 0, (0, 3))
    square_turret(m, -13.2, 15.5, 5.4, 0, (2, 3))
    square_turret(m, 12.95, -15.15, 4.8, GUTTER, ())
    stair_turret(m)
    fronts(m)
    leads(m)
    flagstaff(m)
    oak_stair(m)
    north_stairs(m)
    m.box(0, 20.6, 0, 34, 5, .06, pavers("9b9284"), bottom=False)
    # Warm floodlighting washes the pale stone from the lawn.
    for x, y in ((-9, -20.6), (2, -20.6), (11, -20.6), (-18.3, -9), (-18.3, 0), (-18.3, 9),
                 (-8, 21), (2, 21), (18.7, 1), (18.7, 8), (21.6, -9)):
        m.light(x, y, 7, 15, "ffc27a")
    for x, y in ((-13.2, -18.9), (-16.7, 15.5), (12.95, -18.4), (12.9, 19.4)):
        m.light(x, y, 29, 9, "ffcf94")
