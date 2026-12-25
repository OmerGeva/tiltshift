"""Peter Munk Building, Toronto General Hospital, at University and Gerrard."""
from art import brick, ashlar, glass, curtain, metal, warm

W, E, S, N = -36.9, 24.5, -40.2, 21.4       # outer faces of the two wings
WING = [(W, -7.7), (-9, -7.7), (-9, -10.9), (-4.6, -10.9), (-4.6, S), (E, S), (E, 7.9),
        (38.6, 7.9), (38.6, 25.9), (39.9, 25.9), (39.9, 41), (15.3, 32.1), (15.3, 38.7),
        (11.1, 38.7), (11.1, N), (W, N)]
PENT = [(4.8, -7.7), (E, -7.7), (E, 7.5), (31.8, 7.5), (31.8, 27.1), (18.2, 27.1), (18.2, 21.3), (4.8, 21.3)]
MASK = [(-37.1, -45.2), (-4.6, -45.2), (-4.6, -41.8), (E+.1, -41.8), (E+.1, 7.7), (38.8, 7.7), (38.8, 25.7),
        (40.1, 25.7), (40.1, 41.2), (15.5, 32.3), (15.5, 48.2), (-17.4, 48.2), (-17.4, 21.6), (-37.1, 21.6)]
GROUND = [(-38.6, -46.4), (-3.4, -46.4), (-3.4, -43), (24.95, -43), (24.95, 6.7), (39.8, 6.7), (39.8, 24.7),
          (41.1, 24.7), (41.1, 42.8), (16.5, 33.9), (16.5, 49.2), (-24.3, 49.2), (-24.3, 22.8), (-38.6, 22.8)]

PLACE = dict(name="Toronto General Hospital Peter Munk Building", at=[-79.3888705, 43.6582941],
             group="attraction", angle=17.247, view=[-3, -6, 23, 17.75, 60, 22], detail=74,
             replace=[MASK], lot=dict(ground=GROUND, surface="plaza"))

# Twelve storeys with estimated heights. Three and eight are plant floors.
FLOORS = {1: 0, 2: 5.2, 3: 10.4, 4: 15, 5: 19.1, 6: 23.2, 7: 27.3, 8: 31.4, 9: 36.8, 10: 40.9, 11: 45}
ROOF, TOP, HIGH = 50, 50.8, 55.3
ROOMS = (4, 5, 6, 7, 9, 10, 11)

STONE, TRIM = ashlar("d3cab8"), ashlar("bdb29c")
BUFF, SILL = brick("cfb188"), ashlar("d3c4a6")
STEEL, PALE, LOUVRE = metal("a3a9b0"), metal("c5c9cc"), metal("35383c")
SOFFIT, GRAVEL, WALK = "9b9891", "a7a6a1", "bcb3a6"
PANE, LIT = glass("4b6272"), warm("a99a7d")
COURT, FROST, VISION = curtain("55807a"), glass("a9c0be"), glass("6f909c")


def occupied(*key):
    n = 7919
    for k in key:
        n = (n ^ (int(k)+101)) * 16777619 & 0xffffffff
        n ^= n >> 13
    return n % 100 < 20


def opening(m, face, s, z, w, h, key, header=SILL):
    face.panel(s, z, w, h, LIT if occupied(*key) else PANE, .06)
    if m.detail:
        face.panel(s, z+h, w+.35, .36, header, .1)
        face.panel(s-w*.2, z, .09, h, STEEL, .1)


def windows(m, a, b, floors, columns, key, width=1.75, header=SILL, margin=1.2):
    face = m.wall(a, b)
    for i in range(columns):
        s = margin + (face.length-2*margin)*(i+.5)/columns
        for f in floors:
            opening(m, face, s, FLOORS[f]+1.05, width, 2.35, (key, i, f), header)


def cladding(m, a, b, z, top, tint):
    m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def parapet(m, ring, z, h, tint):
    for face in m.walls(ring):
        face.box(face.length/2, z, face.length, .4, h, tint, -.2, PALE)


def louvres(m, a, b, z, h, bays):
    """Dark recessed plant floor between steel piers."""
    cladding(m, a, b, z, z+h, LOUVRE)
    face = m.wall(a, b)
    for i in range(bays+1):
        s = min(max(face.length*i/bays, .45), face.length-.45)
        face.panel(s, z, .9, h, STEEL, .16)
    if m.detail:
        for j in range(1, 7):
            face.panel(face.length/2, z+h*j/7, face.length, .08, metal("555a60"), .08)


def frosted(m, a, b, columns, key):
    """Three upper floors behind pale glass and thin horizontal fins."""
    z, h = 36.2, 14.5
    cladding(m, a, b, z, z+h, FROST)
    face = m.wall(a, b)
    face.box(face.length/2, z-.7, face.length+.3, .5, .9, STEEL, .1)
    for i in range(columns):
        s = face.length*(i+.5)/columns
        for f in (9, 10, 11):
            face.panel(s, FLOORS[f]+1, 2, 2.35, LIT if occupied(key, i, f) else VISION, .05)
    if m.detail:
        for j in range(1, 17):
            face.box(face.length/2, z+j*.84, face.length, .2, .09, PALE, .12)


def wings(m):
    for i, (a, b) in enumerate(zip(WING, WING[1:]+WING[:1])):
        if i not in (0, 14, 15):
            cladding(m, a, b, 0, TOP, BUFF)
    m.cap(WING, ROOF, GRAVEL)
    parapet(m, WING, ROOF-.1, TOP-ROOF+.2, STEEL)

    # University Avenue: limestone bay, then the frosted corner over a plant floor.
    split = 2.5
    cladding(m, (W, N), (W, split), 0, TOP, STONE)
    windows(m, (W, N), (W, split), ROOMS, 4, 1, header=TRIM)
    cladding(m, (W, split), (W, -7.7), 0, 31.4, STONE)
    windows(m, (W, split), (W, -7.7), (4, 5, 6, 7), 2, 2, header=TRIM)
    louvres(m, (W, split), (W, -7.7), 31.4, 4.8, 1)
    frosted(m, (W, split), (W, -7.7), 2, 3)
    cladding(m, (W, -7.7), (-9, -7.7), 30, 36.2, LOUVRE)
    frosted(m, (W, -7.7), (-9, -7.7), 6, 4)
    m.box(-22.2, -8.4, TOP-.1, 31.2, 3, .6, STEEL, top=PALE)
    m.box(W-.4, -2.6, TOP-.1, 1.6, 10.6, .6, STEEL, top=PALE)

    # North side turns from a limestone corner to buff brick above the entrance hall.
    cladding(m, (-29.6, N), (W, N), 0, TOP, STONE)
    cladding(m, (11.1, N), (-29.6, N), 0, TOP, BUFF)
    windows(m, (-17.2, N), (-29.6, N), (2, *ROOMS), 3, 5, 2.5)
    windows(m, (11.1, N), (-17.2, N), ROOMS, 6, 6, 2.5)
    hood = m.wall((-29.6, N), (W, N))
    hood.panel(3.1, 9.2, 5.2, 3.5, VISION, .1)
    hood.box(3.1, 12.7, 6.7, 1.5, .4, STEEL, .6)

    # Gerrard Street.
    windows(m, (-4.6, S), (12.4, S), (1, 2, *ROOMS), 4, 7)
    windows(m, (12.4, S), (E, S), (1, 2, 3, 4, 5, 6, 7), 2, 8)
    bay = [(12.4, -41.4), (E, -41.4)]
    louvres(m, (12.4, S-.05), (E, S-.05), 31.4, 4.1, 2)
    m.box(18.45, -40.8, 35.5, 12.1, 1.2, 15.3, STEEL, top=PALE)
    frosted(m, *bay, 3, 9)
    m.box(18.45, -41.7, TOP-.1, 13, 3.6, .6, STEEL, top=PALE)
    if m.detail:
        m.wall((-4.6, S), (E, S)).box(17, 0, .22, .22, TOP, STEEL, .1)

    # Buff rear walls and the taller side over the glass court.
    windows(m, (-4.6, -10.9), (-4.6, S), (9, 10, 11), 5, 10, 2.5)
    windows(m, (E, S), (E, -8), (2, *ROOMS), 7, 11)
    windows(m, (E, 7.9), (38.6, 7.9), ROOMS, 3, 12)
    windows(m, (38.6, 7.9), (38.6, 25.9), ROOMS, 4, 13)
    windows(m, (39.9, 25.9), (39.9, 41), ROOMS, 3, 14)
    windows(m, (39.9, 41), (15.3, 32.1), ROOMS, 5, 15)


def podium(m):
    west, south, top = -36.6, -41.6, 10.4
    ring = [(west, south), (-4.6, south), (-4.6, -7.7), (west, -7.7)]
    cladding(m, (west, -7.7), (west, south), 0, top, STONE)
    cladding(m, (west, south), (-22.9, south), 0, top, STONE)
    cladding(m, (-22.9, south), (-4.6, south), 0, top, BUFF)
    cladding(m, (-4.6, south), (-4.6, S), 0, top, BUFF)
    m.cap(ring, top, WALK)
    # Steel lintels cast a fine shade over the low street windows.
    face = m.wall((W, N), (W, south))
    for i in range(10):
        s = 3+i*6.35
        out = .06 if s < N+7.7 else -.24      # the podium steps in slightly
        face.panel(s, .7, 4.1, 3, LIT if occupied(21, i) else PANE, out)
        face.panel(s, 6.4, 1.8, 2.2, LIT if occupied(22, i) else PANE, out)
        if m.detail:
            for d in (-1.35, 0, 1.35):
                face.panel(s+d, .7, .09, 3, STEEL, out+.05)
    face.box(face.length/2, 4.2, face.length-1, 1.7, .22, STEEL, .5)
    face.box(45.8, 9.4, 32, .22, .8, PALE, -.2)       # blank name band
    windows(m, (-22.9, south), (-4.6, south), (1, 2), 5, 23)

    # The third floor recedes behind a black louvre screen.
    louvres(m, (-36.1, -7.7), (-36.1, -39.4), top, 4.3, 5)
    louvres(m, (-36.1, -39.4), (-4.6, -39.4), top, 4.3, 5)
    m.box(-20.75, -24.1, 14.7, 32.5, 32.6, .9, STEEL, top=False)
    m.box(-13.6, -41.4, 14.7, 18, 4.4, .55, STEEL, top=PALE)

    # Corner stair, with an undecorated limestone slab beside it.
    x, y = -29.4, -43.9
    m.box(x+.3, y+2.2, 0, 6.2, 4.4, 15, curtain("5d8585"), top=False, bottom=False)
    m.box(-24.55, y+1.3, 0, 3.4, 2.7, 11.7, STONE)
    m.box(-28, -42.7, 15, 11.5, 5.4, .65, STEEL, top=PALE)
    if m.detail:
        for j in range(1, 13):
            m.box(x+.3, y+2.2, j*1.16, 6.4, 4.6, .1, PALE, top=False)


def court(m):
    """Four storey glazed room under an exaggerated flat roof."""
    a, b, c, z, h = (W+.35, -7.7), (W+.35, -39.7), (-4.6, -39.7), 15.6, 15.7
    for face, bays in ((m.wall(a, b), 9), (m.wall(b, c), 9)):
        mid = face.length/2
        face.panel(mid, z, face.length, h, COURT, 0)
        for i in range(bays+1):
            face.panel(min(max(i*face.length/bays, .1), face.length-.1), z, .2, h, metal("a9bfb7"), .05)
        rows = 19 if m.detail else 4
        for j in range(1, rows):
            t = z+h*j/rows
            if m.detail:
                face.box(mid, t, face.length, .26, .1, PALE, .17)
            else:
                face.panel(mid, t, face.length, .16, PALE, .08)
    # The soffit rises towards the thin southern edge.
    w, e, s, n, top = -37.3, -4.6, -45.2, -7.7, 33.2
    rise, wall = 32.35, 31.2
    m.quad((w, s, rise), (w, -39.7, wall), (e, -39.7, wall), (e, s, rise), SOFFIT)
    m.quad((w, s, rise), (e, s, rise), (e, s, top), (w, s, top), STEEL)
    m.quad((w, n, wall), (w, -39.7, wall), (w, -39.7, top), (w, n, top), STEEL)
    m.quad((w, -39.7, wall), (w, s, rise), (w, s, top), (w, -39.7, top), STEEL)
    m.quad((e, s, rise), (e, -39.7, wall), (e, -39.7, top), (e, s, top), STEEL)
    m.cap([(w, s), (e, s), (e, n), (w, n)], top, "b9bab7")
    for x in (-20.05, -10.75):
        m.box(x, -24.25, top, 4.8, 22.7, .75, STEEL, top=False, bottom=False)
        m.prism([(x-2.4, -35.6), (x+2.4, -35.6), (x+2.4, -12.9), (x-2.4, -12.9)], top+.75, top+1.7, VISION,
                roof=[(x-.1, -35), (x+.1, -35), (x+.1, -13.5), (x-.1, -13.5)])
        if m.detail:
            for j in range(12):
                y = -35+j*1.96
                for side in (-1, 1):
                    m.wire((x+side*2.42, y, top+.8), (x, y, top+1.78), .055, PALE)
    if m.detail:
        for x, y in ((-24, -41.5), (-15, -41.5), (-24.2, -9.7), (-15.3, -9.7)):
            m.column(x, y, top, .6, .65, PALE, 10)
        for x in (-32.5, -30):
            m.box(x, -12.3, top, 1.1, 4.7, .8, metal("a8b0b8"))


def entrance(m):
    """Low glazed hall facing the University Avenue forecourt."""
    west, north, top = -17.2, 48.2, 13.6
    ring = [(west, N), (11.1, N), (11.1, 38.7), (15.3, 38.7), (15.3, north), (west, north)]
    m.sides(ring, 0, ring, top, curtain("668b8b"))
    m.cap(ring, top-.25, GRAVEL)
    parapet(m, ring, top-.35, .65, PALE)
    face = m.wall((west, north), (west, N))
    face.box(face.length/2, 5.2, face.length, 1.6, 1.5, PALE, .8)
    for s in (.5, 9, 17.8, 26.3):
        face.panel(s, 0, .55, top, PALE, .12)
    if m.detail:
        for j in range(1, 8):
            face.box(face.length/2, 6.8+j*.82, face.length, .18, .08, PALE, .14)
    m.box(-20.65, 43.4, 4.3, 6.6, 9.8, .45, STEEL, top=PALE)
    for y in (39.2, 47.6):
        m.box(-23, y, 0, .55, .55, 4.3, STEEL, top=False, bottom=False)
    # Lift tower rises through the hall roof beside the older wing.
    m.box(2.6, 42.9, top-.3, 10.4, 10.6, 40.2, BUFF, top=GRAVEL, bottom=False)
    parapet(m, [(-2.6, 37.6), (7.8, 37.6), (7.8, 48.2), (-2.6, 48.2)], 53.4, .7, PALE)


def antenna(m, x, y, dx, dy):
    """A triangular mast frame. Both views keep its height."""
    m.beam((x, y, ROOF), (x, y, 54.6), .11, STEEL, 4)
    m.box(x+dx*.35, y+dy*.35, 52.5, .36, .36, 2, PALE)
    if m.detail:
        for u, v in ((1.5, 0), (-1.5, 0), (0, 1.5)):
            m.beam((x+u, y+v, ROOF), (x, y, 52.6), .05, STEEL, 4)


def roofscape(m):
    m.prism(PENT, ROOF, HIGH-.6, STEEL, cap=GRAVEL)
    parapet(m, PENT, HIGH-.7, .7, PALE)
    m.box(25.7, 24.6, HIGH-.6, 3.7, 8.6, .55, metal("90969b"))
    for x, y, a, b in ((-35, 18.7, -1, 0), (-35, 13.5, -1, 0), (-1.8, -38, 0, -1), (3.3, -38, 0, -1),
                       (22.2, -36.5, 1, 0), (22.2, -29.5, 1, 0)):
        antenna(m, x, y, a, b)
    # Plant near Gerrard, a square hatch and two exhaust groups.
    m.box(10.1, -33.6, ROOF, 4.6, 3.4, 1.7, metal("b8bdbf"))
    m.box(13.7, -35.8, ROOF, 1.3, 7.6, 1, PALE)
    m.box(-4, 5.6, ROOF, 3.6, 3.6, .8, PALE)
    m.box(-31.6, 17.2, ROOF, 2.4, 3, 1, STEEL)
    m.box(14.4, -9, ROOF, 9.8, 2, 1.5, metal("b8bdbf"))
    m.box(17.2, 9, HIGH-.6, 2.6, 2.7, .55, PALE)
    if m.detail:
        for x, y in ((8.6, -33.6), (11.2, -33.6)):
            m.column(x, y, ROOF+1.7, .85, .65, STEEL, 12, cap=LOUVRE)
        for x, y in ((-13.8, 14.6), (-11, 14.6), (-22, 9), (-22, 5)):
            m.column(x, y, ROOF, .3, 1.1, PALE, 8)
        for path in ([(-32.5, 11), (-32.5, -4.7), (4, -4.7), (4, -10), (18.8, -10), (18.8, -33.5)],):
            m.rail([(*p, ROOF+.3) for p in path], .11, PALE, 4)
        m.beam((-15.5, 5.4, ROOF+.8), (4.8, 6.3, ROOF+1.4), .13, STEEL, 5)
        # Pale paving traces the edge of the lower roof.
        for a, b in (((W, N), (W, -7.7)), ((W, -7.7), (-9, -7.7)), ((-4.6, -10.9), (-4.6, S)),
                     ((-4.6, S), (E, S)), ((E, S), (E, -8)), ((4.8, N), (W, N))):
            face = m.wall(a, b)
            m.quad(*[(*face.xy(s, d), ROOF+.05) for s, d in
                     ((.4, -.4), (face.length-.4, -.4), (face.length-.4, -1.9), (.4, -1.9))][::-1], WALK)


def build(m):
    wings(m)
    podium(m)
    court(m)
    entrance(m)
    roofscape(m)
