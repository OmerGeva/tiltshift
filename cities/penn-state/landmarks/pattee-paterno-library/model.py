"""Pattee and Paterno Libraries. Local +X runs along Curtin Road, -Y faces the mall.

Levels are NAVD88 metres from the 2019 lidar, turned into model heights by Z().
"""
from art import (brick, ashlar, metal, glass, warm, washed, standing_seam, pavers,
                 rectangle)
from details import hip, lamp

PLACE = dict(name="Pattee and Paterno Libraries", at=[-77.8659177030291, 40.79815398542348],
             angle=44.75, group="civic", view=[-6, -10, 6, 17.75, 57, -30], detail=95,
             replace=[])

GRADE = 367.89                          # map terrain at the anchor
BUFF = brick("d2c19c")
STONE = ashlar("ddd3bd")
TRIM = "e6ddc8"
AGED = "b9b5a3"
BASE = ashlar("b7ad98")
GRANITE = "aa9b8a"
COPPER = standing_seam("93bd9f")
COPPER_WALL = metal("8db29a")
TAR = "7d6f61"
SLATE = "828a88"
JOINT = "c6cbc8"
INK = glass("3b4650")
LIGHT = warm("5a5c55")
BAR = "35393b"
WOOD = "8a5a38"


def Z(level): return round(level-GRADE, 3)


def box4(u0, u1, v0, v1): return [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]


def grow(ring, d):
    """Offset a square-cornered counterclockwise outline. Diagonals keep their ends."""
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        x = y = 0
        for (x0, y0), (x1, y1) in ((a, p), (p, b)):
            dx, dy = x1-x0, y1-y0
            n = (dx*dx+dy*dy)**.5
            if abs(dx) > .8*n: y = -d if dx > 0 else d
            elif abs(dy) > .8*n: x = d if dy > 0 else -d
        out.append((p[0]+x, p[1]+y))
    return out


def block(m, ring, top, roof, wall=BUFF, low=None, cap=.7, out=.22, trim=TRIM, inset=.45):
    """Walls, a projecting coping whose top is the surveyed level, and the roof."""
    low, top = 0 if low is None else Z(low), Z(top)
    m.prism(ring, low, top-cap, wall, cap=False)
    m.prism(grow(ring, out), top-cap, top, trim, bottom=True)
    m.cap(grow(ring, -inset), top+.05, roof)


def plant(m, u0, u1, v0, v1, low, top, wall, roof=None):
    m.box((u0+u1)/2, (v0+v1)/2, Z(low), u1-u0, v1-v0, top-low, wall, top=roof or wall, bottom=False)


def occupied(i, j, seed):
    """A fixed, scattered choice of about three rooms in ten."""
    n = (i*73+j*151+seed*37+11) & 1023
    n = (n*n*7+n*13+(n >> 3)*29) & 1023
    return n % 10 < 3


def sash(m, w, s, z0, z1, width, seed, cells=3, across=3, rows=0, out=.07):
    """One dark sheet. Occupied floors are the same small panes at every distance."""
    z0, z1 = Z(z0), Z(z1)
    w.panel(s, z0, width, z1-z0, INK, out)
    h = (z1-z0)/cells
    for j in range(cells):
        if occupied(round(s), j, seed):
            w.panel(s, z0+j*h+.14*h, width*.9, h*.72, LIGHT, out+.04)
    if m.detail:
        for i in range(1, across):
            w.panel(s+width*(i/across-.5), z0, .085, z1-z0, BAR, out+.08)
        rows = rows or round((z1-z0)/1.05)
        for j in range(1, rows):
            w.panel(s, z0+(z1-z0)*j/rows-.035, width, .07, BAR, out+.08)


def bays(length, n, margin): return [margin+(length-2*margin)*(i+.5)/n for i in range(n)]


def west_pattee(m):
    """The 1966 block. Slot windows run between brick piers over a stone belt."""
    ring = [(-111.7, -27.8), (-66.6, -27.8), (-66.6, 10.3), (-74.5, 10.3), (-74.5, 13.3), (-111.7, 13.3)]
    block(m, ring, 379.98, SLATE)
    for i, n, m0 in ((0, 6, 2), (4, 5, 2), (5, 6, 2)):
        a, b = ring[i], ring[(i+1) % 6]
        w = m.wall(a, b)
        south = i == 0
        belt = 369.7 if south else 370.6
        w.box(w.length/2, Z(belt), w.length+.3, .36, 1.05, STONE)
        w.box(w.length/2, Z(377.35), w.length+.2, .2, .34, STONE)
        for k, s in enumerate(bays(w.length, n, m0)):
            sash(m, w, s, belt+1.05, 377.35, 1.75, i+k, 2, 2)
            bay = (w.length-2*m0)/n
            w.panel(s, Z(377.8), bay-.7, 1.2, INK, .06)
            if south:
                # The Collaboration Commons opens to the lower garden.
                w.panel(s, Z(366), bay-.85, 3.6, INK, .06)
                if k % 3 != 1:
                    w.panel(s-bay*.2, Z(366.4), bay*.32, 2.5, LIGHT, .1)
                w.box(s-bay/2, 0, .75, .5, Z(369.7), TRIM)
                if m.detail:
                    for q in (-.3, -.1, .1, .3):
                        w.panel(s+q*bay, Z(366), .08, 3.6, BAR, .13)
            elif m.detail:
                w.panel(s, Z(368.7), 1.75, 1.5, INK, .06)
            if m.detail:
                for q in (-.25, 0, .25):
                    w.panel(s+q*bay, Z(377.8), .09, 1.2, BAR, .1)
    # Mechanical storey with two open wells on the east side.
    plant(m, -90.5, -69.7, -11.7, 10.4, 379.98, 383.85, STONE, SLATE)
    plant(m, -69.7, -66.4, -11.7, -1.3, 379.98, 383.85, STONE, SLATE)
    plant(m, -66.9, -66.2, -1.3, 10.4, 379.98, 383.85, STONE)
    plant(m, -69.7, -66.9, 3.7, 4.2, 379.98, 383.85, STONE)
    plant(m, -69.7, -66.9, 9.9, 10.4, 379.98, 383.85, STONE)
    if m.detail:
        for u, v in ((-85, 4), (-80, -5), (-84, -7)):
            plant(m, u-1, u+1, v-.7, v+.7, 383.88, 384.3, "a4aaa8")


def old_pattee(m):
    """The 1940 front, with the 1953 stacks behind it."""
    # Stacks, north to Curtin Road. The middle roof is slightly lower.
    ring = box4(-66.3, 2.3, -19.2, 13.3)
    block(m, ring, 380.02, TAR, cap=.85)
    for u0, u1 in ((-65.9, -42.6), (-22.2, 1.9)):
        plant(m, u0, u1, -18.9, -9.4, 380.05, 380.12, SLATE)
    if m.detail:
        plant(m, -57.5, -22, .1, .45, 380.05, 380.45, JOINT)
        plant(m, -42.3, -41.9, -18.9, .1, 380.05, 380.45, JOINT)
        plant(m, -22.4, -22.0, -18.9, .1, 380.05, 380.45, JOINT)
    w = m.wall(ring[2], ring[3])
    w.box(w.length/2, Z(369.4), w.length+.2, .3, .7, STONE)
    for k, s in enumerate(bays(w.length, 12, 2)):
        sash(m, w, s, 370.6, 377.9, 2.0, k+2, 3)
    # East wall, seen from the entrance plaza and over the link roof.
    w = m.wall((2.3, -33.8), (2.3, 13.3))
    w.box(40.5, Z(369.2), 13.2, .3, .7, STONE)
    for k, s in enumerate((36, 40, 44)):
        sash(m, w, s, 370, 377.9, 1.9, k, 3)
    for k, s in enumerate((7, 13, 19, 25)):
        sash(m, w, s, 375, 377.9, 1.6, k+4, 1)

    # Flanking reading rooms under shallow copper hips.
    for u0, u1 in ((-66.7, -42.5), (-22.3, 2.45)):
        r = box4(u0, u1, -33.8, -19.2)
        m.prism(r, 0, Z(379.3), BUFF, cap=False)
        m.prism(grow(r, .3), Z(379.3), Z(380.35), TRIM, bottom=True)
        hip(m, (u0+u1)/2, -26.5, Z(380.36), u1-u0-.3, 14.4, .95, COPPER, 17.4)
        w = m.wall((u0, -33.8), (u1, -33.8))
        w.box(w.length/2, Z(377.75), w.length, .24, .28, TRIM)
        w.box(w.length/2, Z(367.2), w.length, .34, .95, BASE)
        # The portico covers the inner end of each wing.
        a = 0 if u0 < -50 else 6
        for k in range(3):
            sash(m, w, a+3.3+5.75*k, 368.6, 377.4, 2.35, k+(1 if u0 < -50 else 5), 4, 4)

    # Attic reading room. Its shallow roof peaks near the middle.
    r = box4(-42.5, -22.3, -34, -18.6)
    m.prism(r, Z(379), Z(387.1), BUFF, cap=False)
    m.prism(grow(r, .1), Z(387.1), Z(388.1), STONE)
    m.prism(grow(r, .42), Z(388.1), Z(388.68), AGED, bottom=True)
    hip(m, -32.4, -26.3, Z(388.69), 20.4, 15.6, 1.26, COPPER, 5)
    w = m.wall(r[0], r[1])
    for k in range(5):
        s = w.length/2+(k-2)*3.05
        sash(m, w, s, 380.8, 386.65, 2.05, k+1, 2, 4, 6)
    w.box(w.length/2, Z(386.85), w.length, .28, .26, TRIM)
    if m.detail:
        for k in range(6):
            w.box(w.length/2+(k-2.5)*3.05, Z(380.6), .72, .24, 6.25, TRIM)
    for i in (1, 3):
        w = m.wall(r[i], r[(i+1) % 4])
        for k, s in enumerate(bays(w.length, 3, 2)):
            sash(m, w, s, 381.7, 386.65, 1.9, k+i, 2, 4, 5)
    portico(m)

    # Three glass pyramids on the southeast roof and the copper-clad plant.
    for u in (-15.2, -9.45, -4):
        m.prism(rectangle(u, -15.5, 3.7, 3.7), Z(380.12), Z(381.1), glass("596a70"),
                roof=rectangle(u, -15.5, .3, .3))
    for q in ((-43, -22, 4.6, 9), (-36, -25.4, 9, 12.4)):
        plant(m, *q, 380.05, 382.92, COPPER_WALL, COPPER)
    plant(m, -35.4, -28, -12.4, -6.6, 380.05, 382.62, COPPER_WALL, COPPER)
    plant(m, -35.4, -29.6, -2.6, 0, 380.05, 383.9, COPPER_WALL, COPPER)
    plant(m, -22.6, -15.5, 1.5, 5, 380.05, 384.9, BUFF, TAR)
    plant(m, -27.1, -23, -3.8, -1, 380.05, 382.1, COPPER_WALL, COPPER)
    plant(m, -41, -37.3, -9.6, -6, 380.05, 381.05, "9b9f9c")
    plant(m, -46.1, -43.5, -15.5, -11.6, 380.05, 381, "9b9f9c")
    if m.detail:
        plant(m, -60.1, -57.8, -19, -16.4, 380.1, 381.3, "9b9f9c")
        plant(m, -6, -4.7, -8.5, -7.3, 380.1, 380.7, "c8ccca")


def portico(m):
    """Four square piers in front of an open-air porch, between solid ends."""
    x, floor, beam = -32.4, Z(368.67), Z(377.95)
    for u0, u1, s in ((-48.5, -39.5, 4.1), (-25.3, -16.3, 4.9)):
        r = box4(u0, u1, -39.3, -33.7)
        m.prism(r, 0, beam, BUFF, cap=False)
        w = m.wall(r[0], r[1])
        w.box(4.5, Z(367.2), 9, .4, 1.45, BASE)
        # Window over a plain stone panel. The carved figures are left out.
        sash(m, w, s, 373.6, 377.6, 2, round(s), 2, 4, 6)
        w.panel(s, Z(369.2), 2, 4.1, STONE, .07)
        w.box(s, Z(373.35), 2.3, .24, .25, TRIM)
        w = m.wall(r[1], r[2]) if u0 > x else m.wall(r[3], r[0])
        w.box(2.8, Z(367.2), 5.6, .4, 1.45, BASE)
    # Entablature is a ring round the opening visible in the survey.
    outer, hole = box4(-48.5, -16.3, -39.3, -34), box4(-39.4, -25.4, -36.9, -34.05)
    top = Z(380.3)
    for low, high, d, paint in ((beam, Z(379.2), .06, STONE), (Z(379.2), Z(379.75), .5, AGED),
                                (Z(379.75), top, .15, TRIM)):
        r = grow(outer, d)
        m.prism(r, low, high, paint, cap=False, bottom=False)
        m.cap(r, high, paint, [hole[::-1]])
        m.cap(r[::-1], low, paint, [hole])
    m.sides(hole[::-1], beam, hole[::-1], top, STONE)
    m.box(x, -36.7, 0, 14.4, 5.7, floor, GRANITE)
    for i in range(4):
        u = x+(i-1.5)*4.15
        m.box(u, -38.15, floor, 1.32, 1.32, beam-floor-.35, STONE, top=False, bottom=False)
        m.box(u, -38.15, beam-.35, 1.6, 1.6, .35, TRIM, top=False)
        if m.detail:
            m.box(u, -38.15, floor, 1.5, 1.5, .3, TRIM, bottom=False)
    # Porch wall: three glazed bays over doors, gently lit after dark.
    m.box(x, -34.06, floor, 14, .12, beam-floor, washed("d6c7a4"), top=False, bottom=False)
    w = m.wall((-39.4, -34.12), (-25.4, -34.12))
    for k in range(3):
        s = 7+(k-1)*4.15
        sash(m, w, s, 373.2, 377.4, 1.9, k*4+1, 2, 4, 5)
        w.box(s, floor, 2.7 if k == 1 else 2.2, .36, 3.9, STONE)
        w.panel(s, floor, 1.75 if k == 1 else 1.45, 3, INK if k == 1 else WOOD, .22)
        if m.detail:
            w.box(s, floor+3.9, 3 if k == 1 else 2.5, .5, .25, AGED)
            w.panel(s, floor, .07, 3, BAR, .27)
            for q in (-.36, .36):
                w.panel(s+q, floor+1.1, .46, 1.15, glass("535b5b"), .27)
    m.tri((x-1.5, -34.42, floor+4.15), (x+1.5, -34.42, floor+4.15), (x, -34.42, floor+4.9), AGED)
    for u in (-36.5, -32.4, -28.3):
        m.light(u, -36, floor+3.2, 5.2, "ffd9a6")

    # Terrace and two flights, using the surveyed landings.
    deck = Z(367.2)
    m.box(-36.2, -39.9, 0, 79.4, 12.2, deck, GRANITE)
    m.box(x, -47.3, 0, 25, 2.7, deck, GRANITE)
    flight(m, x, 25, -48.6, -51, Z(367.2), Z(365.7), 9 if m.detail else 3)
    flight(m, x, 14.4, -39.5, -42.1, floor, deck, 9 if m.detail else 3)
    for side in (-1, 1):
        m.box(x+side*8.7, -40.6, deck, 2.9, 2.6, 1.05, BASE)
        m.box(x+side*13.2, -48.6, 0, 1.3, 4.7, deck+.45, BASE)
        # Clipped evergreen hedges on the terrace.
        m.box(x+side*13.2, -41.3, deck, 5.4, 2.7, 1.4, "4c6b43")
    m.box(-58.5, -36.6, deck, 14, 2.6, 1.7, "567349")
    m.box(-5, -36.4, deck, 11, 2.2, 1.2, "567349")
    if m.detail:
        for u in (-37.5, -32.4-1.9, -32.4+1.9, -27.3):
            m.rail([(u, -39.6, floor+.95), (u, -42.1, deck+.95), (u, -48.6, deck+.95),
                    (u, -51, Z(365.7)+.95)], .045, "6f8076", 4)
        for u in (-46, -18.8):
            lamp(m, u, -45.2, deck, 4.1)


def flight(m, x, width, v0, v1, z0, z1, n):
    """Steps as treads and risers. The solid sides stay below them."""
    a, b = x-width/2, x+width/2
    for i in range(n):
        p, q = v0+(v1-v0)*i/n, v0+(v1-v0)*(i+1)/n
        z, low = z0+(z1-z0)*i/n, z0+(z1-z0)*(i+1)/n
        m.quad((a, q, z), (b, q, z), (b, p, z), (a, p, z), GRANITE)
        m.quad((a, q, low), (b, q, low), (b, q, z), (a, q, z), "8f8374")
        m.quad((a, p, low-.8), (a, q, low-.8), (a, q, z), (a, p, z), BASE)
        m.quad((b, q, low-.8), (b, p, low-.8), (b, p, z), (b, q, z), BASE)


def atrium(m):
    """The low link and east entrance that join the two libraries."""
    ring = [(2.4, -30.2), (23.7, -30.2), (23.7, -22.2), (27.6, -22.2), (27.6, -19), (21.1, -19),
            (21.1, -4.6), (20, -4.6), (20, -.9), (8, -.9), (8, -4.6), (2.4, -4.6)]
    block(m, ring, 373.85, TAR, wall=STONE, cap=.95, out=.35, inset=.6)
    m.box(14, -12.4, Z(373.9), 5.4, 2.6, .55, "565b5b", bottom=False)
    hip(m, 14, -12.4, Z(374.45), 5.4, 2.6, .43, "6a7170")
    if m.detail:
        plant(m, 3, 23, -22, -21.6, 373.9, 374.2, JOINT)
    # Curtin Road doors between square stone piers.
    w = m.wall((20, -.9), (8, -.9))
    for k in range(3):
        s = 6+(k-1)*3.25
        w.panel(s, Z(368.95), 2.5, 3.75, INK, .05)
        w.panel(s, Z(371.75), 2.3, .8, LIGHT, .09)
        if m.detail:
            w.panel(s, Z(371.5), 2.5, .18, BAR, .12)
            for q in (-1.2, 0, 1.2):
                w.panel(s+q, Z(368.95), .1, 3.75, BAR, .12)
    for q in (-5.5, -1.62, 1.62, 5.5):
        w.box(6+q, Z(368.8), .85, .5, 4.1, TRIM, .1)
    m.light(14, 1.2, Z(371.6), 5, "ffc98a")
    # Taller glazed south side toward the mall gardens.
    w = m.wall(ring[0], ring[1])
    for k, s in enumerate(bays(w.length, 5, 1)):
        sash(m, w, s, 367, 372.4, 2.7, k+3, 2)
    # Entrance plaza level. The former street colonnade is gone.
    m.box(14.9, 7.6, 0, 25, 17, Z(368.95), pavers("c3b9a8"))
    m.box(23.9, -2.9, 0, 7, 4, Z(368.95), pavers("c3b9a8"))
    if m.detail:
        for u in (6, 23):
            lamp(m, u, 12, Z(368.95), 4.2, "6b6547")
        m.rail([(7.4, -.8, Z(369.95)), (3, -.8, Z(369.95)), (3, -4.4, Z(369.95))], .05, BAR, 4)
        for u in (7.4, 5.2, 3):
            m.box(u, -.8, Z(368.95), .07, .07, 1, BAR)


def notches(m, a, b, n, seed, floors=5, base=369.3, top=386, margin=2.2):
    """Paterno's narrow panes stepped around a shallow vertical brick recess."""
    w = m.wall(a, b)
    rise = (top-base)/floors
    for k, s in enumerate(bays(w.length, n, margin)):
        w.panel(s, Z(base), 1.35, top-base, "a59577", .05)
        for j in range(floors):
            z = Z(base)+j*rise
            on = occupied(k+seed, j, seed)
            w.panel(s, z+.45, 1.15, rise-1.2, LIGHT if on else INK, .09)
            for side in (-1, 1):
                w.panel(s+side*.98, z+.75, .5, rise-1.1, INK, .07)
            if m.detail:
                w.panel(s, z+.45, .07, rise-1.2, BAR, .13)
    if m.detail:
        for j in range(1, floors):
            w.panel(w.length/2, Z(base)+j*rise, w.length, .12, "c2b18d", .03)


def curtainwall(m, a, b, z0, z1, floors, n, seed, margin=.5):
    """A gridded glass bay with scattered occupied panes."""
    w = m.wall(a, b)
    z0, z1 = Z(z0), Z(z1)
    width, h, s0 = w.length-2*margin, (z1-z0)/floors, margin
    w.panel(w.length/2, z0, width, z1-z0, glass("506270"), .08)
    for j in range(floors):
        for i in range(n):
            if occupied(i, j, seed):
                w.panel(s0+width*(i+.5)/n, z0+h*(j+.2), width/n*.92, h*.62, LIGHT, .12)
        w.panel(w.length/2, z0+j*h-.02, width, .34, metal("5c666b"), .17)
    if m.detail:
        for i in range(2*n+1):
            w.panel(s0+width*i/n/2, z0, .1, z1-z0, metal("4d575c"), .2)
        for j in range(floors):
            w.panel(w.length/2, z0+(j+.72)*h, width, .09, metal("4d575c"), .19)


def paterno(m):
    main = [(33.2, -37.2), (77.8, -37.2), (77.8, 20.4), (71, 20.4), (71, 27.2), (48.6, 27.2),
            (48.6, 13), (27.6, 13), (27.6, -32), (31.2, -34.6)]
    block(m, main, 387.25, SLATE, cap=.75)
    block(m, box4(78, 101.2, -22.8, 20.4), 383.55, SLATE, cap=.75)
    # West bay above the link. Its survey level is a little above the main roof.
    block(m, box4(21.1, 28.2, -19, -5.8), 387.92, SLATE, cap=.6, out=.12)
    plant(m, 80.5, 93.5, 20.4, 25.4, GRADE, 372.83, BUFF, SLATE)
    for a, b in (((61, -28), (61, 26.4)), ((30, -14.2), (61, -14.2)), ((61, 3), (77, 3)),
                 ((49, 12.6), (61, 12.6))):
        m.box((a[0]+b[0])/2, (a[1]+b[1])/2, Z(387.31), max(.6, b[0]-a[0]), max(.6, b[1]-a[1]),
              .14, JOINT, bottom=False)

    # Rooftop stair and lift heads.
    for u0, u1, v0, v1, top in ((36, 42.4, 8.5, 15.5, 391.12), (72.7, 79.9, -28.6, -22.2, 390.52)):
        block(m, box4(u0, u1, v0, v1), top, SLATE, cap=.6, out=.15)
    for q in ((30.3, 38.2, -27.6, -21.6), (36.9, 42.8, -34, -26)):
        block(m, box4(*q), 392.55, SLATE, low=387.2, cap=.5, out=.12)

    # The southwest corner has two bays with tall open parapet frames.
    plant(m, 23.8, 31.2, -32.6, -28.4, GRADE, 389.88, BUFF, SLATE)
    plant(m, 23.8, 31.2, -28.4, -22.2, GRADE, 387.3, BUFF, SLATE)
    plant(m, 31.8, 42.6, -41.5, -37, GRADE, 387.3, BUFF, SLATE)
    for u0, u1, v0, v1 in ((23.7, 24.3, -32.7, -22.1), (24.3, 30.6, -22.7, -22.1),
                           (24.3, 31.2, -32.7, -32.1), (30.6, 31.2, -32.1, -22.1),
                           (31.7, 32.3, -41.6, -35), (41.9, 42.5, -41.6, -35),
                           (32.3, 41.9, -41.6, -41)):
        plant(m, u0, u1, v0, v1, 390.7, 391.5, TRIM)
        plant(m, u0, u1, v0, v1, 387.2, 387.9, TRIM)
        n = 3
        for i in range(n+1):
            u, v = u0+.3+(u1-u0-.6)*i/n, v0+.3+(v1-v0-.6)*i/n
            m.box(u, v, Z(387.9), .5, .5, 2.8, TRIM, top=False, bottom=False)
    curtainwall(m, (23.8, -32.6), (31.2, -32.6), 367, 386.4, 5, 4, 3, .9)
    curtainwall(m, (23.8, -30.3), (23.8, -32.6), 374.4, 386.4, 3, 1, 5, .5)
    curtainwall(m, (31.8, -41.5), (42.6, -41.5), 366.6, 386.4, 5, 5, 1, 1)
    curtainwall(m, (31.8, -37), (31.8, -41.5), 366.6, 386.4, 5, 2, 4, .7)
    curtainwall(m, (42.6, -41.5), (42.6, -37.2), 366.6, 386.4, 5, 2, 2, .7)

    notches(m, (43, -37.2), (77.8, -37.2), 4, 1)
    notches(m, (27.6, 13), (27.6, -5.8), 2, 5)
    notches(m, (36, 13), (27.6, 13), 1, 3, margin=.5)
    notches(m, (48.6, 13), (42.4, 13), 1, 4, margin=.5)
    notches(m, (48.6, 27.2), (48.6, 13), 1, 6)
    notches(m, (77.8, -37.2), (77.8, -28.6), 1, 2)
    notches(m, (78, -22.8), (101.2, -22.8), 3, 7, 4, 368.4, 382.4)
    notches(m, (101.2, -22.8), (101.2, 20.4), 5, 8, 4, 368.6, 382.4)
    notches(m, (101.2, 20.4), (93.6, 20.4), 1, 2, 4, 368.6, 382.4)
    curtainwall(m, (71, 27.2), (48.6, 27.2), 369.4, 386.3, 5, 8, 2)
    curtainwall(m, (21.1, -5.8), (21.1, -19), 374.6, 386.9, 3, 3, 2, 3.6)
    curtainwall(m, (27.6, -5.8), (21.1, -5.8), 374.2, 386.9, 3, 2, 6, 1.6)


def build(m):
    west_pattee(m)
    old_pattee(m)
    atrium(m)
    paterno(m)
    # Trees touching the south wall, at crown heights read from the same survey.
    with m.drape():
        for u, v, h in ((52, -45.5, 17), (60, -44, 18.5), (68, -45.5, 17), (75.5, -44, 15.5),
                        (-7.5, -38.8, 6)):
            m.tree(u, v, 0, h, "Ulmus")
