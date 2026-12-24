"""Solaire, 299 Fremont Street. Local metres, x along Folsom, y along Fremont.

Massing follows public laser returns. Window bays, finishes and night rooms are
an original interpretation. See source.json.
"""
from zlib import crc32
from art import clear_glass, glass, metal, pavers, rectangle, turf, warm, window

PLACE = dict(name='Solaire', at=[-122.3936799, 37.7884553], angle=45.0,
             group='building', order=70, view=[8, -3, 43, 17.55, 57, -78], detail=54,
             replace=[[[-17.2, -24.5], [10.4, -24.9], [11.3, 12.5], [33.6, 11.9],
                       [33.7, 19.8], [-17.1, 20.2]]])

WHITE = metal('cdd3d2')
SHADE = metal('b9c4c8')
STONE = metal('51484a')
CREAM = 'd9ceb8'
OCHRE = 'b78447'
BRONZE = metal('594c47')
DARK = glass('365264')
FAR_GLASS = metal('72838e')
GREEN = glass('55807d')
ROOF = 'aaa99f'
TIMBER = 'a85f35'
X0, X1, Y0, Y1 = -17.4, 9.55, -23.85, 12.5
FLOOR, FIRST = 2.807, 16.16


def level(k):
    return FIRST+FLOOR*k


def occupied(face, floor, bay, share=14):
    n = crc32(f'solaire/{face}/{floor}/{bay}'.encode())
    if n % 100 >= share:
        return None
    return warm('5d6b70') if n >> 9 & 1 else window('536772')


def grid(wall, face, bays, lo, hi, height):
    """Dark floor ribbons, single lit rooms, then proud white piers between bays.

    From afar the same glass area becomes vertical strips, with the same rooms lit
    and wider layer gaps to hold depth precision.
    """
    fine = wall.model.detail
    left, right = bays[0][0]-bays[0][1]/2, bays[-1][0]+bays[-1][1]/2
    z0, z1 = level(lo), level(hi)
    if not fine:
        for s, w in bays:
            wall.panel(s, z0+.4, w*height/FLOOR, z1-z0-.8, FAR_GLASS, .4)
    for k in range(lo, hi):
        z = level(k)+.42
        if fine:
            wall.panel((left+right)/2, z, right-left, height, DARK, .08)
        for i, (s, w) in enumerate(bays):
            tint = occupied(face, k, i) if k < 27 else None
            if tint:
                wall.panel(s+w*.12 if fine else s, z+.12, w*.66, height-.24, tint, .15 if fine else .9)
    if fine:
        for (a, wa), (b, wb) in zip(bays, bays[1:]):
            p, q = a+wa/2, b-wb/2
            wall.box((p+q)/2, z0, q-p, .3, z1-z0, WHITE, .12)


def spaced(start, end, n, pier):
    pitch = (end-start+pier)/n
    return [(start+(i+.5)*pitch-pier/2, pitch-pier) for i in range(n)]


def tower(m):
    # The low storeys are stone on the streets, with a pale garden side.
    split = level(-1)
    ring = [(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)]
    walls = m.walls(ring)
    m.prism(ring, split, 92.4, WHITE, ROOF)
    for wall, tint in zip(walls, (STONE, CREAM, CREAM, STONE)):
        wall.panel(wall.length/2, -3, wall.length, split+3, tint, 0)
    south, east, north, west = walls

    grid(south, 'folsom', spaced(1.1, south.length-.9, 8, .42), -1, 29, 2.08)
    grid(west, 'fremont', spaced(.9, west.length-1.2, 11, .42), -1, 28, 2.08)
    grid(north, 'clementina', spaced(.9, north.length-.9, 8, .85), 0, 27, 1.92)
    grid(east, 'garden', spaced(18.0, east.length-.7, 6, .85), 0, 27, 1.92)
    # One broad bay beside a continuous dark glass reveal.
    grid(east, 'corner', [(2.55, 3.0)], 2, 27, 1.92)
    east.panel(5.7, 21.1, 1.7, 71.3, GREEN, .09 if m.detail else .4)

    # Shared terraces rise every third floor in a white portal.
    east.panel(11.7, 21.8, 7.3, 68.6, glass('30434b'), .08 if m.detail else .4)
    for s in (7.55, 15.9):
        east.box(s, 21.8, .9, .7, 70.6, WHITE, .3)
    for j in range(7):
        z = 33.05+j*8.42
        m.box(X1+1.85, -12.1, z-.35, 3.7, 8.0, .35, TIMBER, top=metal('d8d9d4'))
        m.box(X1+3.72, -12.1, z-.42, .16, 8.2, .55, WHITE)
        for y in (-16.15, -8.05) if m.detail else ():
            m.box(X1+1.85, y, z-.42, 3.7, .16, .55, WHITE)
        # A few rooms open onto the terraces.
        if j in (0, 3, 5):
            east.panel(10.2, z+.3, 2.5, 2.1, warm('5d6b70'), .16 if m.detail else .9)
        if m.detail:
            e = m.wall((X1+3.65, -16.1), (X1+3.65, -8.1))
            e.panel(4, z+.13, 8, .95, clear_glass('9fc9cc'), .02)
            m.beam((X1+3.67, -16.1, z+1.1), (X1+3.67, -8.1, z+1.1), .035, SHADE, 4)
            for n in (1, 2):
                east.box(11.7, z+FLOOR*n-.12, 7.3, .12, .24, SHADE, .16)

    if m.detail:
        # Horizontal sun shades repeat at the levels seen in the laser survey.
        for k in range(28):
            z = level(k)+2.55
            for wall, a, b in ((south, 1.1, south.length-.9), (west, .9, west.length-1.2)):
                p, q = wall.pt(a, z, .3), wall.pt(b, z, .3)
                r, s = wall.pt(b, z, .95), wall.pt(a, z, .95)
                m.quad(s, r, q, p, SHADE)
                m.quad(p, q, r, s, SHADE)
        for wall, face in ((east, 'garden'), (north, 'clementina')):
            bays = spaced(18.0, east.length-.7, 6, .85) if wall is east else spaced(.9, north.length-.9, 8, .85)
            for i, (s, w) in enumerate(bays):
                wall.panel(s-w*.24, level(0), .08, 27*FLOOR, WHITE, .19)
                if i % 2:
                    for k in range(27):
                        wall.panel(s+w/2+.2, level(k)+.42, .3, 1.92, glass('24333b'), .3)

    # Tall street windows between the stone piers.
    for wall, face, n in ((south, 'base-folsom', 8), (west, 'base-fremont', 11)):
        for i, (s, w) in enumerate(spaced(1.1, wall.length-.9, n, .95)):
            wall.panel(s, 5.15, w, 7.2, DARK, .08)
            if m.detail:
                wall.panel(s, .35, w, 3.7, glass('46606a'), .08)
            if i % 4 == 1:
                wall.panel(s, .55, w*.8, 3.1, warm('9b8365'), .15)
            tint = occupied(face, 0, i, 25)
            if tint:
                wall.panel(s, 8.9, w*.7, 2.1, tint, .15)
            if m.detail:
                wall.box(s, 4.25, w+.25, .75, .18, SHADE, .3)
                wall.panel(s, 5.15, .11, 7.2, SHADE, .18)
                wall.panel(s, 8.45, w, .2, BRONZE, .2)
    if m.detail:
        # Clementina service door and simple panel joints.
        north.panel(5.0, -.6, 5.2, 4.8, BRONZE, .08)
        north.panel(5.0, -.6, 4.5, 4.4, glass('40494b'), .14)


def crown(m):
    # High white frame along Folsom, with a sheltered plant well behind it.
    m.box(-3.92, -22.02, 92.4, 26.94, 3.65, 7.9, WHITE, top='d6d8d2')
    m.box(-16.2, -18.52, 92.4, 2.4, 3.35, 7.9, WHITE, top='d6d8d2', bottom=False)
    m.box(8.6, -18.75, 92.4, 1.9, 2.9, 7.9, WHITE, top='d6d8d2', bottom=False)
    m.box(-11.4, -17.25, 92.4, 7.2, .8, 7.8, WHITE, bottom=False)
    m.box(-.6, -18.45, 92.4, 14.6, 3.48, 5.5, metal('919c9e'), bottom=False)
    m.box(-.7, -18.55, 97.9, 6.6, 2.4, 3.4, metal('c7ccca'), bottom=False)
    # Green glass plant room and pale lid.
    m.box(-.35, -11.55, 92.4, 15.1, 10.0, 8.85, GREEN, top=False, bottom=False)
    m.box(-.35, -11.55, 101.25, 15.25, 10.15, .35, metal('d5d8d3'))
    # Edge screen on Fremont and the open square at its north end.
    m.box(X0+.25, -2.1, 92.4, .5, 29.0, 4.8, WHITE, bottom=False)
    for x, y, w, d in ((-13.3, 7.3, 6.0, 1.3), (-13.3, 11.6, 6.0, 1.2),
                       (-15.9, 9.5, .9, 3.1), (-11.6, 9.5, 2.0, 3.1)):
        m.box(x, y, 92.4, w, d, 4.9, WHITE, top='d6d8d2', bottom=False)
    # Low east and north edges.
    m.box(9.4, -2.2, 92.4, .3, 29.4, 1.1, WHITE, bottom=False)
    m.box(-.4, 12.35, 92.4, 19.8, .3, 1.1, WHITE, bottom=False)
    # Main equipment group. The brown strip is a planted roof.
    m.box(-12.7, -5.2, 92.42, 5.3, 21.5, .12, turf('8c8062'), bottom=False)
    m.box(-4.4, 2.6, 92.4, 9.2, 5.1, 3.0, metal('9ca6a8'), bottom=False)
    m.box(-4.5, -.55, 92.4, 9.0, 1.1, 4.2, metal('bbc0bd'), bottom=False)
    if m.detail:
        m.column(-13.6, 9.5, 92.5, .85, 3.9, metal('78868b'), 10)
        for x, y, w, d, h in ((-7.4, 2.2, 1.9, 1.6, 5.3), (-4.1, 2.1, 1.6, 1.6, 5.0),
                              (-5.2, 3.3, 1.2, 1.2, 4.6), (2.9, 2.9, 1.8, 2.5, 2.1),
                              (3.4, -.4, 3.4, 1.1, 1.0), (-2.2, 7.8, 1.0, 2.0, 1.8),
                              (-5.6, 8.0, 1.0, 2.4, 1.6), (6.3, 7.9, .9, 2.5, 1.0),
                              (-2.8, -4.4, 1.8, 3.0, 2.0), (.0, -1.9, 7.8, .9, 2.1)):
            m.box(x, y, 92.4, w, d, h, metal('b4bbba'), bottom=False)
        for x in (-5.2, -3.4, 1.5, 4.0):
            m.column(x, -13.6 if x < -4 else -9.0, 101.6, .55, .5, SHADE, 8)


def podium(m):
    A, B, S, N = X1, 36.7, -24.15, -2.4
    # Dark stone lower box. The glass storey steps in below the Folsom canopy.
    m.prism([(A, S), (B, S), (B, N), (A, N)], -3, 16.5, STONE, pavers('b6b0a3'))
    m.prism([(A, -21.5), (B-.5, -21.5), (B-.5, N), (A, N)], 16.5, 20.7, GREEN, False)
    m.prism([(A, -17), (B-.4, -17), (B-.4, N), (A, N)], 20.7, 21.05, WHITE, pavers('aaa69a'))
    # Canopy frame and one solid sheet, with fine slats close up.
    for x, y, w, d in ((23.2, -24.15, 27.6, .65), (23.2, -17.25, 27.6, .5),
                       (9.95, -20.7, .7, 6.4), (36.7, -20.7, .7, 6.4)):
        m.box(x, y, 20.65, w, d, .45, WHITE)
    m.box(23.2, -19.4, 20.75, 26.6, 3.8, .2, metal('c9ceca'))
    if m.detail:
        for i in range(13):
            m.box(23.2, -23.45+i*2.05/12, 20.78, 26.6, .07, .14, SHADE)
    for x in (10.1, 16.7, 23.3, 29.9, 36.5):
        m.box(x, -24.0, 16.5, .22, .22, 4.15, WHITE, bottom=False)
    # White stair pier facing Beale.
    m.box(36.75, -4.6, -3, .8, 4.4, 26.9, WHITE)

    south = m.wall((A, S), (B, S))
    east = m.wall((B, S), (B, N))
    north = m.wall((B, N), (A, N))
    for wall, name, n, a, b in ((south, 'pod-folsom', 8, 1.0, south.length-1.4),
                                (north, 'pod-garden', 8, 1.3, north.length-1.0)):
        for i, (s, w) in enumerate(spaced(a, b, n, 1.35)):
            for j, (z, h) in enumerate(((4.9, 5.05), (10.65, 5.05))):
                if m.detail:
                    wall.panel(s, z-.12, w+.24, h+.24, WHITE, .08)
                wall.panel(s, z, w, h, DARK, .15)
                tint = occupied(name, j, i, 25)
                if tint:
                    wall.panel(s+w*.12, z+2.6, w*.65, 2.1, tint, .22)
                if m.detail:
                    wall.panel(s-w*.18, z, .09, h, SHADE, .27)
                    wall.panel(s, z+2.45, w, .1, SHADE, .27)
            if m.detail:
                wall.panel(s, .15, w+.35, 3.5, glass('526c70'), .08)
            if i % 3 == 1:
                wall.panel(s, .35, w*.85, 2.9, warm('9b8365'), .15)
            if m.detail and wall is south:
                wall.box(s, 3.85, w+.7, 1.0, .2, SHADE, .45)
    # Green glazed end.
    east.panel(9.1, .1, 15.0, 16.1, GREEN, .08)
    for k in range(1, 6):
        east.panel(9.1, .1+k*2.95, 15.0, .16, SHADE, .16)
    for k, s in ((1, 4.0), (3, 11.0), (4, 6.5)):
        east.panel(s, .5+k*2.95, 2.2, 2.05, window('536772'), .16)
    if m.detail:
        for i in range(1, 7):
            east.panel(1.6+i*15/7, .1, .09, 16.1, SHADE, .2)

    # Amenity deck, plant rooms and pergola around the spa opening.
    for x, y, w, d, h in ((16.0, -7.7, 6.0, 3.2, 3.9), (16.0, -14.0, 5.8, 3.2, 3.9),
                          (33.8, -11.2, 4.7, 8.6, 3.0)):
        m.box(x, y, 21.05, w, d, h, metal('8b9496'), top='b3b4ac', bottom=False)
    for x, y, w, d in ((24.7, -6.8, 9.8, .8), (24.7, -16.0, 9.8, .8),
                       (20.2, -11.4, .8, 8.4), (29.2, -11.4, .8, 8.4)):
        m.box(x, y, 22.25, w, d, .22, metal('ddd7c6'))
    m.box(24.7, -11.4, 21.06, 7.6, 7.6, .4, 'a38b70', bottom=False)
    m.box(24.8, -12.9, 21.46, 3.3, 3.3, .1, glass('72aeb0'), bottom=False)
    if m.detail:
        for x in (20.2, 29.2):
            for y in (-16, -11.4, -6.8):
                m.box(x, y, 21.05, .18, .18, 1.2, WHITE, bottom=False)
        for x in (13, 19.5, 28):
            m.box(x, -4.2, 21.05, 2.7, .9, .55, 'a59f90', top=turf('687d50'), bottom=False)


def house(m, x0, x1, top, seed, terrace):
    """A stepped townhouse with a ribbed two-storey timber front."""
    w = x1-x0
    m.box((x0+x1)/2, 15.0, -3, w, 5.2, terrace+3, CREAM, top=pavers('aaa292'), bottom=False)
    m.box((x0+x1)/2, 17.62, -3, w-.7, .55, terrace+3.45, OCHRE, bottom=False)
    a, b = x0+1.9, x1
    m.box((a+b)/2, 14.6, terrace, b-a, 4.4, top-terrace, CREAM, top='bcb9ae', bottom=False)
    front = m.wall((x1, 17.9), (x0, 17.9))
    upper = m.wall((x1, 16.8), (a, 16.8))
    rear = m.wall((x0, 12.4), (x1, 12.4))
    cut = w*.7
    front.panel(cut, .25, 1.7, 5.5, DARK, .12)
    front.panel(w*.3, 3.65, 2.0, 1.75, DARK, .08)
    upper.panel(w*.3, terrace+.75, 1.9, 1.65, DARK, .08)
    if seed % 3 == 0:
        front.panel(w*.3, 3.75, 1.7, 1.5, warm('5d6b70'), .16)
    elif seed % 3 == 1:
        upper.panel(w*.3, terrace+.85, 1.6, 1.4, window('536772'), .16)
    if m.detail:
        front.panel(w*.3, -.4, 1.05, 2.5, BRONZE, .08)
        rear.panel(w*.5, 3.3, w*.55, 1.7, DARK, .08)
        rear.panel(w*.5, .2, w*.5, 2.1, DARK, .08)
        front.box(w*.3, 2.35, 1.8, .9, .2, BRONZE, .4)
        for z in (2.0, 3.65):
            front.panel(cut, z, 1.7, .09, BRONZE, .18)
        front.panel(cut-.45, .25, .08, 5.5, BRONZE, .18)
        upper.panel(w*.3, terrace+.75, .07, 1.65, BRONZE, .18)
        # Lattice terrace shade and dark rail.
        for y in (13.1, 14.1, 15.1, 16.1):
            m.box(x0+.95, y, top-.55, 1.8, .16, .16, BRONZE)
        for y in (12.6, 16.6):
            m.box(x0+.12, y, terrace, .14, .14, top-terrace-.4, BRONZE, bottom=False)
        m.box(x0+.95, 17.2, terrace+.5, 1.9, .08, .5, BRONZE)


def houses(m):
    # Cream wing between the tower and lane, then two short townhouse rows.
    m.box(-3.4, 15.0, -3, 28.0, 5.2, 10.3, CREAM, top=pavers('aaa292'), bottom=False)
    for x, w in ((-10.4, 4.6), (2.0, 8.7), (-2.6, .9)):
        m.box(x, 15.0, 7.3, w, 5.0, 3.1, CREAM, top='bcb9ae', bottom=False)
    lane = m.wall((10.6, 17.6), (-17.4, 17.6))
    for i, (s, w) in enumerate(spaced(1.0, 27, 7, 1.5)):
        lane.panel(s, 3.9, w, 2.2, DARK, .08)
        if i != 5:
            lane.panel(s, .2, w*.75, 2.6, BRONZE, .08)
        if i in (1, 4):
            lane.panel(s+.3, 4.0, w*.6, 1.9, warm('5d6b70'), .16)
    lane.panel(24.3, -.3, 4.7, 4.0, BRONZE, .1)
    for i, (a, b, top) in enumerate(((10.8, 17.3, 9.85), (18.0, 26.3, 9.45), (27.0, 34.7, 9.05))):
        house(m, a, b, top, i, 6.6)
    for i, (a, b, top) in enumerate(((44.4, 50.0, 8.6), (50.0, 54.0, 8.8), (54.0, 62.0, 8.8))):
        house(m, a, b, top, i+1, 5.95)


def garden(m):
    with m.drape():
        m.cap([(10, -2.0), (39.5, -2.0), (39.5, 12), (10, 12)], .07, pavers('c4bbad'))
        m.cap(rectangle(24, 3.1, 19, 5.3), .16, turf('5e8048'))
        for x, y, h in ((20.5, 3.6, 4.8), (25.6, 1.8, 5.8), (29.2, 3.8, 4.8)):
            m.tree(x, y, .1, h, 'arbutus')
    if m.detail:
        for i in range(10):
            x = 15.3+i*2.05
            m.box(x, 9.5, 2.45, .16, 3.8, .2, BRONZE)
            for y in (7.8, 11.2):
                m.box(x, y, -1.4, .16, .16, 3.85, BRONZE, bottom=False)


def build(m):
    tower(m)
    crown(m)
    podium(m)
    houses(m)
    garden(m)
