"""MUZE · 2100 Nueces Street, Austin. Original geometry in metres."""

from art import (
    circle, clear_glass, glass, metal, pavers, turf, warm, water, window,
)

PLACE = dict(name='MUZE', at=[-97.7442958, 30.2842576], angle=-4.45, group='building',
             view=[0, 0, 31, 18.55, 55, -40], detail=60, anchor=[0, 0, 63],
             replace=[[0, 0, 6, 6]], clear=[[0, .2, 36.4, 41.4]])

# Survey outline, turned square to the street grid. The small bay is on the north side.
SITE = [(-18.29, -20.62), (18.31, -20.62), (18.31, 21.15), (4.55, 21.15), (4.55, 18.87),
        (-2.65, 18.87), (-2.65, 21.03), (-18.29, 21.03)]
W, E, S, N = -15.9, 16.7, -18.7, 18.6    # tower faces
STREET, DECK, RISE, FLOORS = 4.7, 10.8, 3.02, 14
TOP = DECK+RISE*FLOORS                   # floor of the 18th level
ROOF, HOUSE, PEAK = TOP+4.2, TOP+6.4, 60.89

PANEL = 'e6e3dc'
SHADOW = metal('8f93a3')
WHITE = 'efefeb'
FRAME = metal('343c46')
PANES = [glass(c) for c in ('4d6470', '6d8b92', '3d4e5a', '88a5a6')]
ACCENT = glass('315770')
ROOMS = [window('735f49'), warm('6b5d4e')]


def pick(face, floor, bay, n):
    return ((face+3)*7919+(floor+5)*(bay+11)*1237+floor*613+bay*3571+(floor*bay*bay)*97) % 9973 % n


def tower_face(m, wall, key, groups, corner=0):
    """groups: (start, end, number of windows). Gaps become the violet-grey slots."""
    for a, b, n in groups:
        # Projecting light panels start one floor above the garage roof.
        mid, wide = (a+b)/2, b-a
        wall.box(mid, DECK+RISE, wide, .3, TOP-DECK-RISE+.25, PANEL, out=.15)
        bay = wide/n
        for f in range(FLOORS):
            z = DECK+f*RISE+.45
            for i in range(n):
                s = a+bay*(i+.5)
                accent = f and pick(key, f, i+int(a*3), 6) == 0
                lamp = pick(key+4, f, i+int(a*5), 100) < 14
                tint = (ROOMS[pick(key, f, i, 2)] if lamp else
                        ACCENT if accent else PANES[pick(key+2, f, i, 4)])
                out = .345 if f else .045
                wall.panel(s, z, .86, 2.1, tint, out)
                if accent and m.detail:
                    # Dark extruded surrounds sit around selected rooms.
                    for side in (-1, 1):
                        wall.box(s+side*.49, z-.07, .1, .24, 2.24, FRAME, .42)
                    wall.box(s, z+2.1, 1.08, .24, .1, FRAME, .42)
        if m.detail:
            # Two-storey panel joints.
            for f in range(3, FLOORS, 2):
                wall.panel(mid, DECK+f*RISE+.04, wide, .055, 'bcb9b2', .325)


def corner_bay(m):
    """The glazed southeast corner changes width as it climbs."""
    for f in range(FLOORS):
        z = DECK+f*RISE
        # Alternate wide and narrow bays in short runs.
        wide = 1.15 if f in (4, 5, 9) else 1.95
        out = .5
        x, y = E+out-wide/2, S-out+wide/2
        lamp = f in (2, 7, 12)
        m.box(x, y, z+.5, wide, wide, RISE-.5, warm('756653') if lamp else glass('58788c'),
              top=False, bottom=False)
        m.box(x, y, z, wide+.1, wide+.1, .5, SHADOW)
        if m.detail:
            for dx, dy in ((1, -1), (-1, -1), (1, 1)):
                m.box(x+dx*wide/2, y+dy*wide/2, z+.5, .13, .13, RISE-.5, WHITE, top=False,
                      bottom=False)


def podium(m):
    grate, dark = 'b3b1aa', glass('2d3b43')
    # The lower storey is set back beneath the garage on the two street sides.
    core = [(-18.2, -17.9), (15.7, -17.9), (15.7, 18.8), (-18.2, 18.8)]
    m.prism(core, -2.2, STREET, 'a7a59f', cap=False)
    m.prism(SITE, STREET, DECK+.55, grate, cap=False)
    m.quad((-18.29, -17.9, STREET), (18.31, -17.9, STREET), (18.31, -20.62, STREET),
           (-18.29, -20.62, STREET), 'd6d2c8')
    m.quad((15.7, 18.8, STREET), (18.31, 18.8, STREET), (18.31, -17.9, STREET),
           (15.7, -17.9, STREET), 'd6d2c8')
    m.cap(SITE, DECK, pavers('d8d6cf'))
    # Terrace coping, with a true inner face.
    inner = [(-17.95, -20.28), (17.97, -20.28), (17.97, 20.8), (4.9, 20.8), (4.9, 18.53),
             (-3, 18.53), (-3, 20.69), (-17.95, 20.69)]
    m.cap(SITE, DECK+.55, WHITE, [inner[::-1]])
    m.sides(inner[::-1], DECK, inner[::-1], DECK+.55, WHITE)
    walls = m.walls(core)
    south, east = walls[0], walls[1]
    # Tall lobby glazing turns the southeast corner.
    for wall, a, b, n in ((south, 8.4, 33.7, 11), (east, .2, 17.2, 7)):
        bay = (b-a)/n
        for i in range(n):
            s = a+bay*(i+.5)
            on = i in ((3, 7, 8) if wall is south else (1, 4))
            wall.panel(s, .1, bay-.12, 3.25, warm('8a7358') if on else dark, .05)
            wall.panel(s, 3.47, bay-.12, 1.02, glass('50666d'), .05)
        if m.detail:
            for i in range(n+1):
                wall.box(a+i*bay, 0, .1, .16, STREET, 'c9ced0', .08)
            wall.box((a+b)/2, 3.34, b-a, .15, .12, 'c9ced0', .08)
    # Garage and service doors toward the lane and Nueces.
    south.panel(4.1, -.4, 5.7, 4.1, metal('60666a'), .05)
    east.panel(27.6, -.2, 6.1, 4.1, metal('4f565b'), .05)
    for x in (-17.55, -10.4, -3.2, 4, 11.2, 17.6):
        m.box(x, -19.95, -2.2, .62, .62, STREET+2.2, 'c5c1b8', top=False, bottom=False)
    for y in (-12.6, -5.2, 2.2, 9.6, 17.6):
        m.box(17.6, y, -2.2, .62, .62, STREET+2.2, 'c5c1b8', top=False, bottom=False)
    # Blank entry canopy at the corner. No lettering.
    m.box(16.9, -16.2, 3.65, 4.2, 5.6, .3, FRAME)
    outside = m.walls(SITE)
    for key, wall in enumerate(outside):
        if wall.length < 5:
            continue
        # Horizontal fibreglass grating, with subtly different panel opacity.
        n = max(1, round(wall.length/4.1))
        for r in range(3):
            for i in range(n):
                if pick(key, r, i, 3) == 0:
                    wall.panel(wall.length*(i+.5)/n, STREET+.08+2.18*r, wall.length/n-.06, 2.1,
                               'a6a5a0' if (i+r) % 2 else 'bebcb5', .035)
        if m.detail:
            for j in range(1, 13):
                wall.panel(wall.length/2, STREET+j*.5, wall.length, .07, '96958f', .06)
    for x in (-7, 1, 9):
        m.light(x, -19.2, 3.8, 5.2, 'ffd6a0')
    m.light(16.8, -15.5, 3.4, 6.5, 'ffd6a0')


def crown(m):
    # The occupied 18th storey wraps the west and north of an open pool court.
    ell = [(W+.7, S+.6), (-3.2, S+.6), (-3.2, 5.4), (E-.6, 5.4), (E-.6, N-.6), (W+.7, N-.6)]
    m.prism(ell, TOP, ROOF-.45, glass('66848c'), cap=False)
    slab = [(W-.35, S-.35), (-2.5, S-.35), (-2.5, 4.7), (E+.35, 4.7), (E+.35, N+.35),
            (W-.35, N+.35)]
    m.prism(slab, ROOF-.45, ROOF, WHITE, cap='e4e2da', bottom=True)
    for key, wall in enumerate(m.walls(ell)):
        n = max(3, round(wall.length/1.45))
        bay = wall.length/n
        for i in range(n):
            # A few social rooms remain on, as separate panes.
            if pick(key+9, 17, i, 9) == 0:
                wall.panel(bay*(i+.5), TOP+.25, bay-.13, 3.3, warm('7c6a50'), .04)
            if m.detail:
                wall.box(bay*i, TOP, .1, .16, ROOF-TOP-.45, 'dce1e1', .06)
    # White parapet at the lower roof edge, taller around the pool.
    for x, y, w, d, h in ((E/2-1.3, S+.12, E+2.5, .3, 1.15), (E-.12, -7, .3, 23.4, 1.15)):
        m.box(x, y, TOP, w, d, h, WHITE, bottom=False)
    rail = clear_glass('b4d1d3')
    m.box(E/2-1.3, S+.12, TOP+1.15, E+2.5, .07, 1.1, rail, top=False, bottom=False)
    m.box(E-.12, -7, TOP+1.15, .07, 23.4, 1.1, rail, top=False, bottom=False)
    if m.detail:
        for i in range(12):
            m.box(-2.4+i*1.72, S+.12, TOP+1.15, .06, .12, 1.12, 'd4dadb', bottom=False)
        for i in range(15):
            m.box(E-.12, S+.4+i*1.63, TOP+1.15, .12, .06, 1.12, 'd4dadb', bottom=False)
    # Pool across the south side; planted strip and stepped red seating behind it.
    m.box(6.7, -15.7, TOP, 14.4, 4.3, .5, 'd8d5ca', bottom=False, top=pavers('d8d5ca'))
    m.box(6.9, -15.8, TOP+.5, 13, 3, .06, water('43b9c4'), bottom=False)
    m.box(6.7, -12, TOP, 17.8, 2.7, .12, turf('668448'), bottom=False)
    for i in range(4):
        m.box(14.9-i*1.15, -6.4+i*.2, TOP, .75, 7.6-i*.8, 1.55-i*.35, 'a35c43', bottom=False)
    if m.detail:
        for i in range(7):
            m.box(1+i*1.65, -12, TOP+.12, .72, 1.8, .32, '79c6bd', bottom=False)
    m.light(6.8, -15.8, TOP+1, 9, '75dce2')
    # Dark elevator and equipment penthouse in the elbow of the L.
    m.box(3.7, -1.9, TOP, 13.4, 14.8, HOUSE-TOP, metal('70798a'), top='d5d5cf', bottom=False)
    # Rounded white exhaust housing and duct are the highest measured point.
    r = PEAK-HOUSE
    m.box(3.2, -5.5, HOUSE, 3.8, 1.8, 1.0, WHITE, bottom=False)
    arch = circle(0, 0, r, 20)[:11]
    for (a, za), (b, zb) in zip(arch, arch[1:]):
        m.quad((6+a, -6.6, HOUSE+za), (6+a, -4.4, HOUSE+za), (6+b, -4.4, HOUSE+zb),
               (6+b, -6.6, HOUSE+zb), WHITE)
        m.tri((6, -6.6, HOUSE), (6+a, -6.6, HOUSE+za), (6+b, -6.6, HOUSE+zb), WHITE)
        m.tri((6, -4.4, HOUSE), (6+b, -4.4, HOUSE+zb), (6+a, -4.4, HOUSE+za), WHITE)
    for x, y in ((1, 1.6), (6.4, 1.4)):
        m.box(x, y, HOUSE, 2.4, 2.1, .85, 'aeb4b5', bottom=False)
    # Condensers stand in ordered ranks, as seen on the overhead photograph.
    unit = metal('a9aeac')
    for x in (-13.3, -10.6, -7.4, -4.9):
        if m.detail:
            for i in range(14):
                m.box(x, -15.6+i*1.9, ROOF+.1, .95, .95, .9, unit, bottom=False)
        else:
            m.box(x, -3.25, ROOF, .95, 25.65, 1, unit, bottom=False)
    for y in (7.2, 9.5, 12.8, 15.1):
        if m.detail:
            for i in range(9):
                m.box(-1+i*1.75, y, ROOF+.1, .95, .95, .9, unit, bottom=False)
        else:
            m.box(6, y, ROOF, 14.95, .95, 1, unit, bottom=False)


def build(m):
    podium(m)
    shaft = [(W, S), (E, S), (E, N), (W, N)]
    m.prism(shaft, DECK, TOP, SHADOW, cap=pavers('d3d0c8'))
    south, east, north, west = m.walls(shaft)
    # Street bay counts come from exterior photographs, west to east then south to north.
    tower_face(m, south, 0, ((.0, 1.7, 1), (2.35, 22.7, 11), (23.6, 30.6, 3)))
    tower_face(m, east, 1, ((2.0, 6.1, 2), (7.0, 9.7, 1), (10.6, 31.1, 11), (31.8, 37.3, 3)))
    # Lane faces are interpreted with the same rhythm.
    tower_face(m, north, 2, ((.0, 5.7, 3), (6.6, 25.9, 10), (26.8, 32.6, 3)))
    tower_face(m, west, 3, ((.0, 5.7, 3), (6.6, 30.7, 12), (31.6, 37.3, 3)))
    corner_bay(m)
    crown(m)
