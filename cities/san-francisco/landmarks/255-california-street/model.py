"""255 California Street, San Francisco. SOM, 1959. Original geometry in metres.

+X runs along California Street and +Y points toward it, after PLACE.angle.
See source.json for measured and estimated dimensions.
"""
from math import sqrt
from art import glass, metal, pavers, warm, window, turf

PLACE = dict(name='255 California Street', at=[-122.3995873, 37.792986], angle=9.05,
             group='building', order=89, view=[1, 0, 27, 18.9, 52, 126], detail=52,
             replace=[[[17.4, -18.1], [17.4, 17.0], [-17.7, 17.0], [-17.7, -18.1]]])

# Tower faces and levels from the survey.
W, E, S, N = -17.9, 17.6, -18.3, 17.2
CX, CY = (W+E)/2, (S+N)/2
DECK, WALL, CROWN = 4.75, 10.55, 59.05
SILL, FLOOR, PANE = 11.45, 3.8, 2.7
FLOORS, BAYS, BAY = 12, 11, 3.14
# Vaulted piers stand on a square ring, six to a side.
INSET = 2.15
STEP = (E-W-2*INSET)/5
# Balcony and east garden, with the notch at the neighbouring lot.
SLAB = [(-19, -24.2), (24.1, -24.2), (24.1, -10.6), (32.2, -10.6), (32.2, 18), (-19, 18)]
STREET = [(-14.6, -23.9), (23.9, -23.9), (23.9, -10.8), (32, -10.8), (32, 13.4), (-14.6, 13.4)]

GRANITE = '4c5563'
SEAM = '343c48'
CONCRETE = 'c9c5b9'
BRONZE = metal('655543')
PANE_DARK = glass('60788c')
ROOF = 'c9c8c0'


def rect(a, b, c, d):
    return [(a, c), (b, c), (b, d), (a, d)]


def flare(z, reach, top, start=5.9, core=.48):
    """Half-width of a pier as its vault opens like a quarter circle."""
    t = min(1, max(0, (z-start)/(top-start)))
    return core+(reach-core)*(1-sqrt(1-t*t))


def vault(m, i, j):
    x, y = W+INSET+i*STEP, S+INSET+j*STEP
    levels = [DECK, 5.9, 7.2, 8.2, 8.9, 9.4, 9.9, 10.3] if m.detail else [DECK, 7.4, 9.4, 10.3]

    def section(z):
        inner = flare(z, STEP/2, 10.3)
        outer = flare(z, INSET, 9.4)
        return rect(x-(outer if i == 0 else inner), x+(outer if i == 5 else inner),
                    y-(outer if j == 0 else inner), y+(outer if j == 5 else inner))
    for z, top in zip(levels, levels[1:]):
        m.sides(section(z), z, section(top), top, CONCRETE)
    m.box(x, y, -.6, 1.0, 1.0, 5, CONCRETE, top=False, bottom=False)


def occupied(face, floor, bay):
    """A stable scatter of rooms, some of them two bays wide."""
    room = (bay+floor*5+face) // 2
    q = ((face*7919+floor*3571+room*1237+17)*2654435761 >> 13) % 97
    return q < 19


def facade(m, face, w):
    centre = w.length/2
    for f in range(FLOORS):
        z = SILL+f*FLOOR
        for b in range(BAYS):
            s = centre+(b-(BAYS-1)/2)*BAY
            if m.detail:
                w.panel(s, z-.09, 1.96, PANE+.18, BRONZE, .06)
            on = occupied(face, f, b)
            tint = (warm('7c7f7c') if (f+b//3) % 3 else window('748189')) if on else PANE_DARK
            w.panel(s, z, 1.78, PANE, tint, .10)
    if m.detail:
        # Fine joints between the polished granite panels.
        for f in range(FLOORS+1):
            w.panel(centre, SILL+f*FLOOR-.62, w.length, .06, SEAM, .03)
        for b in range(BAYS+1):
            s = centre+(b-BAYS/2)*BAY
            w.panel(s, WALL, .06, CROWN-WALL, SEAM, .035)


def terrace(m):
    m.prism(SLAB, 4.0, 4.45, CONCRETE, cap=False, bottom=True)
    m.cap(SLAB, 4.45, CONCRETE)
    deck = [(-18.3, -23.6), (23.6, -23.6), (23.6, -10.1), (31.8, -10.1), (31.8, 17.3), (-18.3, 17.3)]
    m.prism(deck, 4.45, DECK, CONCRETE, cap=pavers('b9b3a6'))
    # Lobby behind the vaults, dark except for the entrance bays.
    a, b, c, d = W+4.4, E-4.4, S+4.4, N-4.4
    m.prism(rect(a, b, c, d), DECK, 10.3, glass('40515c'), cap=False)
    for k, w in enumerate(m.walls(rect(a, b, c, d))):
        for s in ((2, 3) if k == 1 else (1, 4) if k == 2 else (3,)):
            w.panel((s-.5)*w.length/5+1.4, DECK+.1, 2.3, 2.6, warm('c7a478'), .06)
        if m.detail:
            for s in range(11):
                w.box(s*w.length/10, DECK, .12, .12, 5.3, BRONZE, .08, top=False)
    # Raised planters frame the east court and the south strip.
    beds = [(18.8, 28.4, 13.1, 15.1), (29.4, 31.7, -5.9, 15.1), (18.8, 31.7, -8.9, -6.9),
            (21.3, 23.4, -23.4, -9.3), (-13.5, 20.2, -23.5, -22.2)]
    for x0, x1, y0, y1 in beds:
        m.prism(rect(x0, x1, y0, y1), DECK, 5.35, CONCRETE, cap=turf('6d7f55'))
        if m.detail:
            m.prism(rect(x0+.3, x1-.3, y0+.3, y1-.3), 5.35, 5.95, '637950', cap='71875a')
    trees = [(30.5, 14.3, 2.4), (30.5, 11.5, 2.5), (30.5, 8.5, 2.3), (30.5, 5.5, 2.7),
             (30.5, 2.5, 2.8), (30.5, -.5, 2.5), (30.5, -4.8, 2.9), (28, -7.9, 2.6),
             (24, -7.9, 2.7), (20.2, -7.9, 2.1), (23.0, -11.5, 2.3), (22.4, -15, 2.3),
             (-2.6, -20.1, 3.3), (-11.6, -21.7, 2.1), (16.4, -22.8, 2.2)]
    for x, y, h in trees if m.detail else trees[::2]:
        m.tree(x, y, 5.3 if (x, y) != (-2.6, -20.1) else DECK, h, 'maple')
    if m.detail:
        # Stone benches and the low basin in the garden court.
        for x, y, sx, sy in ((21.5, 9.6, 3.4, .7), (26, 9.6, 3.4, .7), (21.5, 3, .7, 3.4),
                             (-9, -20.3, 2.8, .65), (6, -20.3, 2.8, .65)):
            m.box(x, y, DECK, sx, sy, .45, 'aaa69b')
        m.box(26, -.4, DECK, 2.8, 2.8, .4, 'aaa69b', top=glass('55767d'))
        # The closely spaced balustrade on both streets.
        for p, q in (((-18.75, 17.75), (-18.75, -23.9)), ((31.9, 17.75), (-18.75, 17.75))):
            w = m.wall(p, q)
            w.box(w.length/2, 5.4, w.length, .09, .07, metal('4a4c4d'))
            count = round(w.length/.62)
            for k in range(count+1):
                w.panel(k*w.length/count, 4.45, .07, .95, metal('4a4c4d'), 0)


def arch_lights(m):
    # Concealed fittings wash the vaults on the two street fronts.
    for k in range(5):
        s = (k+.5)*STEP
        m.light(W+INSET+s, N-2.6, 6.2, 4.2, 'd9a15f')
        m.light(W+2.6, S+INSET+s, 6.2, 4.2, 'd9a15f')


def street(m):
    m.prism(STREET, -.6, 4.0, '8f8c84', cap=False)
    walls = m.walls(STREET)
    south, north, west = walls[0], walls[4], walls[5]
    for face, w in ((0, north), (1, west)):
        n = round(w.length/4.65)
        for k in range(n):
            s = (k+.5)*w.length/n
            garage = face and k == n-1
            tint = '24272b' if garage else warm('c9aa80') if (k+face) % 4 == 1 else glass('46565f')
            w.panel(s, .15, 3.75, 3.35, tint, .06)
            if m.detail:
                w.panel(s, .02, 4.0, 3.62, BRONZE, .03)
                if not garage:
                    for t in (-.62, .62):
                        w.panel(s+t, .15, .08, 3.35, BRONZE, .10)
    # Balcony supports beyond the tower on the garden frontage.
    for x in (22.0, 28.0):
        m.box(x, 15.05, -.6, 1, 1, 4.6, CONCRETE, top=False, bottom=False)


def roof(m):
    outer = rect(W, E, S, N)
    edge = rect(W+.62, E-.62, S+.62, N-.62)
    inner = rect(W+1.55, E-1.55, S+1.55, N-1.55)
    field = rect(W+1.95, E-1.95, S+1.95, N-1.95)
    # Stepped granite crown, gutter and raised roof field.
    m.cap(outer, CROWN, GRANITE, [edge])
    m.sides(edge, CROWN, edge, 60.45, GRANITE)
    m.cap(edge, 60.45, ROOF, [inner])
    m.sides(inner, 60.45, inner, 61.84, ROOF)
    m.cap(inner, 61.84, ROOF, [field])
    m.sides(field[::-1], 61.45, field[::-1], 61.84, ROOF)
    m.cap(field, 61.45, 'd5d4cc')
    # Square plant room, with the open shaft near its southwest corner.
    ph, shaft = rect(-8.05, 7.78, -8.5, 7.38), rect(-7, -6, -7, -3)
    m.sides(ph, 61.45, ph, 64.55, 'bcbbb4')
    m.cap(ph, 64.55, 'd8d7d0', [shaft])
    m.sides(shaft[::-1], 61.5, shaft[::-1], 64.55, '777b7d')
    m.cap(shaft, 61.5, '34383b')
    # Low equipment pad east of the plant room.
    m.box(11.55, -.4, 61.45, 5.9, 9.2, .5, 'b9bab6')
    if m.detail:
        for w in m.walls(ph):
            w.panel(w.length/2, 64.3, w.length, .2, metal('989b9b'), .04)
        for w, s in zip(m.walls(ph), (5.2, 10.4, 5.0, 4.6)):
            w.panel(s, 62.0, 3.1, 1.8, metal('7f8587'), .05)
            for k in range(5):
                w.panel(s, 62.15+k*.35, 2.9, .08, '5b6164', .08)
        for y in (-3.3, -.4, 2.5):
            m.box(11.55, y, 61.95, 4.4, .16, .1, metal('8a8f90'))
        m.box(-13.8, 12.2, 61.45, 1, 1, .8, metal('a1a5a5'))
        m.box(-12.4, -6.6, 61.45, .9, .9, .7, metal('a1a5a5'))


def build(m):
    street(m)
    terrace(m)
    for i in range(6):
        for j in range(6):
            if i in (0, 5) or j in (0, 5):
                vault(m, i, j)
    arch_lights(m)
    shell = rect(W, E, S, N)
    inside = rect(W+INSET+2.6, E-INSET-2.6, S+INSET+2.6, N-INSET-2.6)
    # The soffit closes the vaults, then a pale lip meets the granite.
    m.sides(rect(W-.1, E+.1, S-.1, N+.1), 10.3, rect(W-.1, E+.1, S-.1, N+.1), WALL, CONCRETE)
    m.cap(shell[::-1], 10.3, CONCRETE, [inside[::-1]])
    m.cap(rect(W-.1, E+.1, S-.1, N+.1), WALL, CONCRETE, [shell])
    m.sides(shell, WALL, shell, CROWN, GRANITE)
    for face, w in enumerate(m.walls(shell)):
        facade(m, face, w)
    roof(m)
