"""One Leadenhall, City of London. Three glass blades staggered over a stone street block."""
from math import hypot
from art import ashlar, glass, metal, pavers, warm, leaf

# Metres east and north of the lot origin. Street corners follow the generalized
# Ordnance Survey block. The south side extends the block's own edge beside the market
# until it meets Gracechurch Street.
NW, NE, KINK, SE, SW = (-8.42, 24.42), (30.12, 26.56), (30.18, 21.45), (24.05, -27.16), (-26.2, -15.09)
BLOCK = [SW, SE, KINK, NE, NW]


def grow(ring, d):
    """Move every edge of a counterclockwise ring out by d metres."""
    out = []
    for a, b, c in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        e = [((q[1]-p[1])/hypot(q[0]-p[0], q[1]-p[1]), -(q[0]-p[0])/hypot(q[0]-p[0], q[1]-p[1]))
             for p, q in ((a, b), (b, c))]
        k = d/(1+e[0][0]*e[1][0]+e[0][1]*e[1][1])
        out.append((round(b[0]+k*(e[0][0]+e[1][0]), 3), round(b[1]+k*(e[0][1]+e[1][1]), 3)))
    return out


def west(y, d):
    """Gracechurch Street line at y, moved d metres toward the street."""
    t = (y-NW[1])/(SW[1]-NW[1])
    return NW[0]+t*(SW[0]-NW[0])-d*1.097


def east(y, d):
    t = (y-KINK[1])/(SE[1]-KINK[1])
    return KINK[0]+t*(SE[0]-KINK[0])+d*1.008


# The frontage is generalized by up to about 3 m. This narrow footway strip clears a
# second set of colonnade piers from the map and stops short of the market gable.
STRIP = [(west(-9.5, 0), -9.5), (west(19, 0), 19), (west(19, 1.4), 19), (west(-9.5, 3.9), -9.5)]
APRON = grow(BLOCK, .9)
APRON += [(west(20, 2), 20), (west(-10.2, 4.6), -10.2), (west(-10.8, .9), -10.8)]


PLACE = dict(name="One Leadenhall", at=[-0.08384, 51.51313], group="attraction", angle=0,
             view=[-2, 0, 78, 17.35, 58, 142], detail=70, replace=[[list(p) for p in ring] for ring in (BLOCK, STRIP)],
             lot=dict(ground=[list(p) for p in APRON], surface="plaza"))

STONE, STONE_EDGE = ashlar("d9d4c8"), ashlar("e6e2d8")
PANE, PANE_DARK, LOBBY = glass("4b7184"), glass("2c4654"), glass("6d6656")
SPANDREL, MULLION = metal("29414d"), metal("587684")
BLACK, FRAME, SOFFIT = metal("1b2126"), metal("30383d"), metal("4a4a47")
PAVING, ROOF, GREEN = pavers("b9b0a5"), metal("7c8486"), leaf("69804a")
LIT = [warm("b29a76"), warm("9d9280"), warm("baa887")]

ARCADE, BLOCK_TOP = 8.7, 21.6          # colonnade soffit, level 4 terrace
SOFFIT_Z, FLOOR = 29.7, 4.15           # underside of level 6, storey pitch
SOUTH_TOP = SOFFIT_Z+24*FLOOR          # 129.3
NORTH_TOP = SOFFIT_Z+29*FLOOR          # 150.05
TOP = 165.0
# Cuts across the plan, as northings on the west and east sides.
S_WALL, S_JOINT, N_JOINT, N_WALL = (-14.6, -26.5), (3.5, -4.6), (9.4, 4.5), (23.6, 25.6)
CROWN_S, CROWN_N = (-2.1, -13.8), (13.3, 15.2)


def blade(south, north, w, e):
    """Four corners from SW counterclockwise between two cuts."""
    return [(west(south[0], w), south[0]), (east(south[1], e), south[1]),
            (east(north[1], e), north[1]), (west(north[0], w), north[0])]


SOUTH = blade(S_WALL, S_JOINT, 1.0, -1.9)
MIDDLE = blade(S_JOINT, N_JOINT, -1.45, -1.9)
CROWN = blade(CROWN_S, CROWN_N, -1.45, -1.9)
NORTH = blade(N_JOINT, N_WALL, -1.1, -.4)
RECESS = blade((-8.6, -19.6), S_JOINT, -4.2, -7.0)


def glazing(m, face, a, b, z0, floors, seed, lights=True):
    """Dark curtain wall with floor lines, fine mullions and a few occupied rooms."""
    span = b-a
    top = z0+floors*FLOOR
    for f in range(floors):
        face.panel((a+b)/2, z0+f*FLOOR, span, .62 if m.detail else .85, SPANDREL, .07)
    n = max(1, round(span/3))
    w = span/n
    if m.detail:
        for i in range(2*n+1):
            face.panel(a+i*w/2, z0, .1 if i % 2 else .16, top-z0, MULLION, .13)
    if lights:
        for f in range(floors):
            for i in range(n):
                room = (i+f*3+seed)//3          # occupied rooms come in short runs
                if (room*37+f*53+seed*29) % 19 < 3 and (i*7+f*11+seed) % 5:
                    face.panel(a+(i+.5)*w, z0+f*FLOOR+.8, w-.35, FLOOR-1.15,
                               LIT[(i+f+seed) % 3], .1)


def louvres(m, face, a, b, z0, z1):
    """Black ventilation strips, one per alternate pane."""
    n = max(1, round((b-a)/3.2))
    w = (b-a)/n
    for i in range(n):
        face.panel(a+(i+.5)*w, z0, 1.45, z1-z0, BLACK, .2)
        if m.detail:
            for e in (-.8, .8):
                face.panel(a+(i+.5)*w+e, z0, .1, z1-z0, MULLION, .22)


def balustrade(m, ring, z, h=1.25):
    """Glazed parapet, closed on both sides so it reads from above."""
    for face in m.walls(ring):
        face.box(face.length/2, z, face.length, .16, h, PANE, -.09, FRAME)


def street_block(m):
    lobby = grow(BLOCK, -3.6)
    m.prism(lobby, 0, ARCADE, LOBBY, cap=False)
    m.prism(grow(BLOCK, -.75), ARCADE, BLOCK_TOP-.35, PANE_DARK, cap=PAVING)
    m.cap(BLOCK[::-1], ARCADE, STONE_EDGE)
    south, e1, e2, north, gracechurch = m.walls(BLOCK)

    for face, bays, seed in ((north, 12, 1), (gracechurch, 14, 4), (e1, 16, 7), (e2, 2, 9)):
        w = face.length/bays
        for z, h in ((ARCADE, .95), (13.05, .55), (17.0, .55), (20.75, .85)):
            face.box(face.length/2, z, face.length, .85, h, STONE_EDGE if h > .8 else STONE, -.425)
        for i in range(bays+1):
            s = min(max(i*w, .5), face.length-.5)
            face.box(s, 9.6, .98 if i in (0, bays) else .82, .75, 11.2, STONE, -.42)
            if i % 2 == 0:
                face.box(s, 0, 1.02, 1.02, ARCADE+.02, STONE, -.52)
        for r, z in enumerate((9.65, 13.6, 17.55)):
            for i in range(bays):
                if (i*5+r*11+seed*3+i//3) % 9 < 3:
                    face.panel((i+.5)*w, z+.05, w-1.02, 3.05, LIT[(i+r) % 3], -.66)
                if m.detail:
                    face.panel((i+.5)*w, z+.74, w-.85, .11, BLACK, -.62)
                    for e in (-1, 1):
                        face.panel((i+.5)*w+e*(w/2-.49), z, .13, 3.4, BLACK, -.63)

    # The wall against the listed market is plain at the bottom and framed above.
    south.box(south.length/2, 0, south.length, .8, 13.05, STONE, -.4)
    south.box(south.length/2, 17.0, south.length, .8, .55, STONE, -.4)
    south.box(south.length/2, 20.75, south.length, .85, .85, STONE_EDGE, -.425)
    for i in range(17):
        south.box(min(max(i*south.length/16, .5), south.length-.5), 13.05, .85, .75, 7.7, STONE, -.41)

    # Double-height reception on the corner, shops along Gracechurch Street.
    for k, face in enumerate(m.walls(lobby)):
        if k == 0:
            continue
        n = max(1, round(face.length/3.1))
        w = face.length/n
        for i in range(n):
            if k == 3 or (k == 4 and (i > n-5 or i % 3 == 1)) or (k == 1 and i == n-1):
                face.panel((i+.5)*w, .5, w-.3, 6.9, LIT[i % 3], .06)
            if m.detail:
                face.panel(i*w, 0, .16, ARCADE, BLACK, .1)
        if m.detail:
            for z in (2.6, 5.4):
                face.panel(face.length/2, z, face.length, .13, BLACK, .11)
        if k == 1:                              # service bay on Whittington Avenue
            face.panel(face.length*.42, 0, 7.4, 5.0, FRAME, .16)
        if k == 3 and m.detail:                 # paired revolving doors, no lettering
            for t in (-2.1, 2.1):
                x, y = face.xy(face.length/2+t, .75)
                m.column(x, y, .02, 1.25, 2.7, glass("394449"), 12, cap=BLACK)
    for face, reach in ((north, 5.5), (gracechurch, 7.5)):
        for t in (.25, .75):
            m.light(*face.xy(face.length*t, -1.8), 4.2, reach, "ffcf93")


def terrace(m):
    """Open level 4 terrace below the oversailing south blade."""
    m.prism(RECESS, BLOCK_TOP-.35, SOFFIT_Z, PANE_DARK, cap=False)
    m.cap(SOUTH[::-1], SOFFIT_Z, SOFFIT)
    walls = m.walls(RECESS)
    for j in (0, 1, 3):
        face, n = walls[j], round(walls[j].length/3)
        for i in range(n):
            if (i*5+j*3) % 4 == 1:
                face.panel((i+.5)*face.length/n, BLOCK_TOP, 2.5, 5.4, LIT[i % 3], .08)
            if m.detail:
                face.panel(i*face.length/n, BLOCK_TOP-.3, .15, SOFFIT_Z-BLOCK_TOP+.3, BLACK, .12)
    foot = grow(BLOCK, -1.7)
    base, over = m.wall(foot[0], foot[1]), m.wall(SOUTH[0], SOUTH[1])
    for i in range(5):
        t = .045+.91*i/4
        a, b = base.pt(t*base.length, BLOCK_TOP-.4), over.pt(t*over.length, SOFFIT_Z+.05, -1.35)
        m.beam(a, b, .72, FRAME, 4)
    for t in (.2, .82):
        side = m.wall(SOUTH[3], SOUTH[0])
        x, y = side.xy(t*side.length, -2.6)
        m.box(x, y, BLOCK_TOP-.4, .95, .95, SOFFIT_Z-BLOCK_TOP+.4, FRAME, side.angle, bottom=False)
    for i in range(4):
        x, y = base.xy((.17+.22*i)*base.length, -1.5)
        m.box(x, y, BLOCK_TOP-.36, 6.4, 1.5, .62, STONE, base.angle, GREEN, False)
        m.tree(x, y, BLOCK_TOP+.2, 4.2)
    guard = m.wall(BLOCK[0], BLOCK[1])
    guard.box(guard.length/2, BLOCK_TOP, guard.length-1, .12, 1.1, PANE, -.35, FRAME)
    m.light(*base.xy(base.length*.5, -3), BLOCK_TOP+3.6, 10, "ffd9a6")


def tower(m):
    roof = PAVING
    m.prism(NORTH, BLOCK_TOP-.35, NORTH_TOP, PANE, cap=roof)
    m.prism(MIDDLE, BLOCK_TOP-.35, SOUTH_TOP, PANE, cap=False)
    m.prism(SOUTH, SOFFIT_Z, SOUTH_TOP, PANE, cap=roof)
    m.prism(CROWN, SOUTH_TOP, TOP-2.6, PANE, cap=ROOF)

    ns, ne, nn, nw = m.walls(NORTH)
    _, me, _, mw = m.walls(MIDDLE)
    ss, se, sn, sw = m.walls(SOUTH)
    cs, ce, cn, cw = m.walls(CROWN)
    for i, face in enumerate((ne, nn, nw)):
        glazing(m, face, 0, face.length, SOFFIT_Z, 29, 3+5*i)
    for i, face in enumerate((me, mw)):
        glazing(m, face, 0, face.length, SOFFIT_Z, 24, 11+6*i)
    for i, face in enumerate((ss, se, sw)):
        glazing(m, face, 0, face.length, SOFFIT_Z, 24, 2+7*i)
    # Projecting blade edges make the dark vertical grooves on the long sides.
    sn.panel(sn.length-1.3, SOFFIT_Z, 2.6, SOUTH_TOP-SOFFIT_Z, BLACK, .08)
    ns.panel(ns.length-.75, SOFFIT_Z, 1.5, NORTH_TOP-SOFFIT_Z, BLACK, .08)

    # Plant storeys: a band at the foot, the head of the north blade and the crown.
    for face in (nn, ne, nw, me, mw):
        face.panel(face.length/2, BLOCK_TOP+3.9, face.length, .55, SPANDREL, .07)
        if m.detail:
            n = 2*max(1, round(face.length/3))
            for i in range(n+1):
                face.panel(i*face.length/n, BLOCK_TOP, .13, SOFFIT_Z-BLOCK_TOP, MULLION, .13)
    louvres(m, nn, 0, nn.length, BLOCK_TOP+.7, SOFFIT_Z-.4)
    louvres(m, ne, 0, ne.length, BLOCK_TOP+.7, SOFFIT_Z-.4)
    louvres(m, nn, 0, nn.length, NORTH_TOP-3*FLOOR+.7, NORTH_TOP-.5)

    z = SOUTH_TOP
    # Above the north roof the crown shows on all four sides.
    split_e = ce.length*(N_JOINT[1]-CROWN_S[1])/(CROWN_N[1]-CROWN_S[1])
    split_w = cw.length*(CROWN_N[0]-N_JOINT[0])/(CROWN_N[0]-CROWN_S[0])
    glazing(m, cs, 0, cs.length, z, 1, 21)
    glazing(m, ce, 0, split_e, z, 1, 22, False)
    glazing(m, cw, split_w, cw.length, z, 1, 23)
    for face, a, b, low in ((cs, 0, cs.length, z), (ce, 0, split_e, z), (cw, split_w, cw.length, z),
                            (ce, split_e, ce.length, NORTH_TOP), (cw, 0, split_w, NORTH_TOP),
                            (cn, 0, cn.length, NORTH_TOP)):
        foot = low+(FLOOR+.7 if low == z else .8)
        louvres(m, face, a, b, foot, TOP-3.4)
        for f in range(1, 9):
            h = z+f*FLOOR
            if low < h < TOP-3:
                face.panel((a+b)/2, h, b-a, .16, MULLION, .24)

    balustrade(m, CROWN, TOP-2.6, 2.6)
    balustrade(m, NORTH, NORTH_TOP)
    balustrade(m, SOUTH, SOUTH_TOP)
    if m.detail:
        for face in (cs, ce, cn, cw):
            n = round(face.length/3)
            for i in range(n+1):
                face.panel(i*face.length/n, TOP-2.6, .14, 2.6, FRAME, .03)


def rooftops(m):
    # Facade cradles and plant sit low behind the crown screen.
    for x, y, w, d, h, tint in ((1, 1, 13, 7, 1.7, ROOF), (15, 1, 9, 8, 1.4, FRAME),
                                (-9.5, 6, 6, 4.5, 1.5, FRAME), (5, 10, 13, 1.2, .6, BLACK)):
        m.box(x, y, TOP-2.6, w, d, h, tint, bottom=False)
    m.beam((-9.5, 6, TOP-.9), (-14, 8, TOP+.35), .3, BLACK, 4)
    # Planted terraces on the lower blades, with a clear path at the screen.
    front = m.wall(SOUTH[0], SOUTH[1])
    for i, (t, back, w, d) in enumerate([(.13, 3.2, 8, 3), (.37, 2.7, 9.5, 2.4), (.62, 3.3, 9, 3.2),
                                         (.87, 2.8, 7, 2.6), (.3, 8.4, 9, 2.1), (.66, 8.5, 10, 2.1)]):
        x, y = front.xy(t*front.length, -back)
        m.box(x, y, SOUTH_TOP, w, d, .5, STONE, front.angle, GREEN, False)
        if i % 2 == 0:
            m.tree(x, y, SOUTH_TOP+.4, 2.6)
    for x, w in ((-4, 8), (9, 10), (21, 6)):
        m.box(x, 19, NORTH_TOP, w, 3, .5, STONE, .055, GREEN, False)


def build(m):
    street_block(m)
    terrace(m)
    tower(m)
    rooftops(m)
