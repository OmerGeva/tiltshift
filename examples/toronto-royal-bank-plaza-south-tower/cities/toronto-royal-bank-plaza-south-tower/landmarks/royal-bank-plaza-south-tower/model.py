"""Royal Bank Plaza, South Tower. Folded gold glass between granite blades."""
from math import atan2, hypot
from art import ashlar, edges, glass, metal, pavers, rectangle, warm


# Surveyed ground outline: lobby glass, column noses, corner fins, granite ends.
GROUND = [
    (-26.56, -19.48), (-20.42, -17.73), (-19.77, -19.81), (-20.77, -21.69),
    (-18.89, -22.69), (-16.07, -31.62), (-17.07, -33.5), (-15.19, -34.5),
    (-14.19, -32.62), (-5.49, -30.01), (-3.61, -31.02), (-2.61, -29.13),
    (6.11, -26.53), (7.98, -27.53), (8.98, -25.66), (17.79, -22.94),
    (19.67, -23.96), (20.67, -22.07), (29.78, -19.44), (31.66, -20.44),
    (32.66, -18.57), (30.78, -17.57), (27.98, -8.74), (28.98, -6.87),
    (27.11, -5.87), (24.4, 2.97), (25.4, 4.84), (23.52, 5.84), (21.02, 14.67),
    (22.02, 16.56), (20.15, 17.56), (17.45, 26.18), (18.45, 28.06),
    (16.57, 29.06), (13.65, 38.09), (14.65, 39.97), (12.78, 40.97),
    (11.78, 39.09), (8.14, 37.98), (6.22, 44.21), (4.41, 43.68),
    (-6.22, 22.94), (-8.24, 22.3), (-7.59, 20.27), (-14.1, 7.61),
    (-16.13, 6.97), (-15.48, 4.93), (-27.09, -17.67)]
LOT = [(32.3, -21.3), (33.7, -18.7), (15.5, 40.7), (6.3, 45.3), (3.8, 44.5),
       (-9.1, 22.8), (-17, 7.4), (-28.2, -17.6), (-27.5, -19.9),
       (-17.8, -34.3), (-15.3, -35.6)]

PLACE = dict(name="Royal Bank Plaza South Tower", at=[-79.3798, 43.6463],
             group="building", angle=0, view=[3, 2, 84, 17.25, 55, 30],
             detail=66, anchor=[5, 2, 177], replace=[GROUND],
             lot=dict(ground=LOT, surface="plaza"))

LOBBY, ROOF, TOP, PEAK = 12.6, 169.9, 171., 175.2
FLOORS = 39
RISE = (TOP-1.1-LOBBY)/FLOORS

GOLD = glass("c4984a")
GLINT = glass("d9b066")
SPANDREL = glass("ecd49c")
FRAME = "d8d2c2"
COPING = "eee9de"
GRANITE = ashlar("c9bba4")
BLACK = glass("2b2a29")
BRONZE = "4c4337"
GRAVEL = "b9ada0"
GREY = "9da09c"
ROOM = warm("d9ae65")


def folds(a, b, small, start=True, end=True):
    """Right-angle glass folds from one large nose to the next.

    A large nose spans two bays and each small one spans one. Without an end
    nose the run stops at the small-fold line, where the granite takes over.
    """
    length = hypot(b[0]-a[0], b[1]-a[1])
    ux, uy = (b[0]-a[0])/length, (b[1]-a[1])/length
    big = 3.03
    bay = (length-big*(start+end))/(small+(0 if start and end else -.5))
    path = []
    if start:
        path += [(0, 0), (big, big)]
        s = big
    else:
        path += [(0, big/2), (bay/2, big)]
        s = bay/2
    count = small if start and end else small-1
    for _ in range(count):
        path += [(s+bay/2, big/2), (s+bay, big)]
        s += bay
    if not end:
        path.append((length, big/2))
    # Counterclockwise outline, so inside lies to the left.
    return [(a[0]+s*ux-d*uy, a[1]+s*uy+d*ux) for s, d in path]


def outline():
    """Upper floors. Returns (point, material of the edge that follows)."""
    ring = []

    def add(points, tint):
        ring.extend((p, tint) for p in points)
    south = [(-15.19, -34.5), (-3.61, -31.02), (7.98, -27.53), (19.67, -23.96), (31.66, -20.44)]
    east = [(32.66, -18.57), (28.98, -6.87), (25.4, 4.84), (22.02, 16.56), (18.45, 28.06), (14.65, 39.97)]
    for side in (south, east):
        for a, b in zip(side, side[1:]):
            add(folds(a, b, 2), GOLD)
        add([side[-1]], GOLD)
    add([(12.78, 40.97), (11.78, 39.09)], GOLD)
    add([(8.14, 37.98), (6.22, 44.21), (4.41, 43.68)], GRANITE)
    # The long side faces the banking hall. Its line passes through both noses.
    n, s = (-8.24, 22.3), (-16.13, 6.97)
    k = hypot(n[0]-s[0], n[1]-s[1])
    dx, dy = (s[0]-n[0])/k, (s[1]-n[1])/k
    reach = 13.
    add(folds((n[0]-dx*reach, n[1]-dy*reach), n, 4, start=False), GOLD)
    add(folds(n, s, 4), GOLD)
    tail = folds(s, (s[0]+dx*reach, s[1]+dy*reach), 4, end=False)
    add(tail[:-1], GOLD)
    add([tail[-1], (-27.09, -17.67), (-26.56, -19.48)], GRANITE)
    add([(-20.42, -17.73), (-19.77, -19.81)], GOLD)
    add(folds((-20.77, -21.69), (-17.07, -33.5), 2), GOLD)
    add([(-17.07, -33.5)], GOLD)
    return ring


def tower(m):
    ring = outline()
    points = [p for p, _ in ring]
    for i, (a, b) in enumerate(edges(points)):
        tint = ring[i][1]
        stone = tint is GRANITE
        face = m.wall(a, b)
        w, s = face.length, face.length/2
        if stone:
            m.quad((*a, 0), (*b, 0), (*b, TOP), (*a, TOP), GRANITE)
        else:
            m.quad((*a, LOBBY), (*b, LOBBY), (*b, TOP), (*a, TOP), GLINT if i % 2 else GOLD)
        # A real parapet, seen from above as the pale zigzag line.
        m.quad((*b, ROOF), (*a, ROOF), (*a, TOP), (*b, TOP), GRANITE if stone else GREY)
        m.quad(face.pt(-.1, TOP+.03, .06), face.pt(w+.1, TOP+.03, .06),
               face.pt(w+.1, TOP+.03, -.42), face.pt(-.1, TOP+.03, -.42), COPING)
        if stone or w < 1.7:
            continue
        face.panel(s, TOP-1.1, w, 1.1, FRAME, .03)
        panes = 2 if w > 3.6 else 1
        for f in range(FLOORS):
            z = LOBBY+f*RISE
            if m.detail:
                face.panel(s, z, w, 1.18, SPANDREL, .03)
            elif f % 5 == 0:
                face.panel(s, z, w, 1.5, SPANDREL, .05)
            for j in range(panes):
                if (i*29+f*47+j*13+(i//5)*(f//3)*11+i*f*7) % 101 < 11:
                    face.panel(w*(j+.5)/panes, z+1.32, w/panes-.34, RISE-1.52, ROOM, .06)
        if m.detail:
            for j in range(panes+1):
                u = min(max(w*j/panes, .07), w-.07)
                face.panel(u, LOBBY, .14, TOP-LOBBY, FRAME, .08)
    m.cap(points, ROOF, GRAVEL)
    m.cap(points[::-1], LOBBY, BRONZE)
    m.cap(GROUND, LOBBY+.02, BRONZE)     # ledge behind the folds


def lobby(m):
    m.prism(LOT, -.4, .06, pavers("b9ab98"))
    walls = list(edges(GROUND))
    for i, (a, b) in enumerate(walls):
        if i in (0, 38, 39, 47):        # below the granite ends
            continue
        if i == 40:                     # glass between the blades and the noses
            a = (-.94, 33.17)
        if i == 46:
            b = (-20.73, -5.28)
        face = m.wall(a, b)
        w, s = face.length, face.length/2
        m.quad((*a, 0), (*b, 0), (*b, LOBBY+.02), (*a, LOBBY+.02), BRONZE if w < 2.6 else BLACK)
        if w < 6:
            continue
        n = 4 if w > 12 else 3
        for j in range(n):
            u = w*(j+.5)/n
            face.panel(u, .5, w/n-.75, 3.5, warm("8d6a3f"), .05)
            if m.detail:
                face.panel(u, 4.5, w/n-.5, .3, BRONZE, .08)
                face.panel(u, 8.6, w/n-.5, .26, BRONZE, .08)
                face.panel(w*j/n, .1, .26, LOBBY-.2, FRAME, .1)
        if i not in (40, 43, 46):       # no street lamps on the banking hall side
            m.light(*face.xy(s, 1.1), 3.4, 6.5, "ffc987")
    if m.detail:                        # joint lines on the granite blades
        for a, b in (((6.22, 44.21), (4.41, 43.68)), ((-27.09, -17.67), (-26.56, -19.48)),
                     ((8.14, 37.98), (6.22, 44.21)), ((-26.56, -19.48), (-20.42, -17.73))):
            face = m.wall(a, b)
            for k in range(1, 21):
                face.panel(face.length/2, k*8.1, face.length, .13, "a99680", .03)


def roof(m):
    """Layout estimated by eye. u follows Front Street and v follows Bay Street."""
    ux, uy = .9578, .2874
    angle = atan2(uy, ux)

    def at(u, v):
        return -16.1+u*ux-v*uy, -33.5+u*uy+v*ux

    def block(u, v, z, w, d, h, tint, top=None):
        m.box(*at(u, v), z, w, d, h, tint, angle, top, bottom=False)
    house = [at(*p) for p in ((29, 22), (37.5, 22), (40.5, 28), (40.5, 42.5), (36, 42.5), (29, 35))]
    m.prism(house, ROOF, PEAK, "aaa69d", cap="c6c6bd")
    block(35.5, 17.7, ROOF, 7.4, 8.2, 3.5, "8d9391", "a9b0ae")
    m.column(*at(35.5, 17.2), ROOF+3.5, 2.05, .34, "e3e3dc", 12, cap="50565a")
    block(42.4, 31.5, ROOF, 2.9, 6.6, 2.1, "e6e2d8")
    # Screened cooling court in the southwest corner, with three fans.
    block(16.8, 10.2, ROOF, 24, 11.6, .12, "5c564f")
    for u, v, w, d in ((16.8, 16.2, 24.6, .4), (29, 10.2, .4, 12)):
        block(u, v, ROOF, w, d, 1.05, COPING)
    for u in (9.5, 17, 24.5):
        block(u, 9.8, ROOF+.12, 6.4, 7.4, .4, "a79c8a", "85796a")
        m.column(*at(u, 9.8), ROOF+.52, 2.35, .3, "c8bfae", 12, cap="3e3d3b")
    # Window-washing cradle on its pale apron.
    block(18.5, 27.5, ROOF, 9.5, 11.5, .08, "d2c3a6")
    block(21.2, 28, ROOF+.08, 2.3, 5.6, 2.5, "e9e7df")
    m.beam((*at(21, 29), ROOF+2.7), (*at(16, 25.5), ROOF+2.9), .24, GREY, 4)
    if m.detail:
        block(15.6, 27, ROOF+.08, .9, 8.4, 1., GREY)
        m.beam((*at(21, 26.5), ROOF+2.7), (*at(16, 30), ROOF+2.9), .2, GREY, 4)
        for q in (0, 1.35):             # paired cradle rails around the edge
            track = [at(*p) for p in ((5+q, 6+q), (44-q, 6+q), (44-q, 55-q*2), (39+q, 57-q*2), (4.5+q, 21-q))]
            for a, b in edges(track):
                m.beam((*a, ROOF+.3), (*b, ROOF+.3), .11, "d9d4c8", 4)
        for j in range(11):
            block(5.5+j*2.27, 10.2, ROOF+.95, .14, 11.6, .14, "8c857a")
        block(40, 45.6, ROOF, 2.4, 1.6, 1.3, "e3e0d8")
        block(43.3, 38.5, ROOF, 1.6, 4.6, 1.5, "6d7271")


def build(m):
    lobby(m)
    tower(m)
    roof(m)
