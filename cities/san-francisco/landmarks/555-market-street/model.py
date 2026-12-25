"""555 Market Street. Local metres, +X along Market toward First, +Y to Market.

A pale slab with a punched 15 by 9 bay window grid, a tall pier base on a
floating ledge, and a planted terrace over the Stevenson Street wing. See source.json.
"""
from zlib import crc32
from art import glass, metal, warm, window

PLACE = {'name': '555 Market Street',
 'at': [-122.3998293, 37.7899396],
 'angle': 45,
 'group': 'building',
 'view': [0, 8, 47, 18.02, 56, 152],
 'detail': 54,
 'replace': [[[-28.5, -20.7], [27.2, -20.7], [27.2, -2], [20.5, -2], [20.5, 22.7],
              [-21.6, 22.7], [-21.6, -2], [-28.5, -2]]]}

W, E, S, N = -21.45, 20.35, -2.85, 22.55     # tower planes
PW, PE, PS, PN = -28.45, 27.15, -20.65, -2.1  # Stevenson Street wing
BAY, STOREY = 2.77, 3.97
XS = [-.55+BAY*i for i in range(-7, 8)]
YS = [9.85+BAY*i for i in range(-4, 5)]
HEADS = [16.06+STOREY*i for i in range(19)]
LEDGE, BASE = 1.75, 12.0                     # raised floor and top of the pier base
PARAPET, DECK, PENT = 94.0, 92.5, 96.8
TERRACE, RIM = 25.35, 27.0

STONE = 'cac7bf'
PALE = 'e3dfd5'
LIGHT = 'd5d1c7'
SHADE = 'aaa69d'
FRAME = '4a4038'
PANE = glass('33404a')


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def build(m):
    def tint(*key):
        """A few busy storeys, otherwise scattered rooms. Same at both distances."""
        n = crc32(repr(key).encode())
        busy = crc32(f'storey {key[-1]}'.encode()) % 5 == 0
        if n % 100 >= (34 if busy else 11):
            return PANE
        return warm('8d8068') if n//100 % 4 else window('7b858a')

    def bay(wall, s, head, key, w=1.6):
        """One framed unit, with pale panels above and below the pane."""
        if m.detail:
            wall.panel(s, head-3.15, w, 3.15, FRAME, .06)
            wall.panel(s, head-.5, w-.16, .42, PALE, .1)
            wall.panel(s, head-3.07, w-.16, .6, PALE, .1)
            wall.panel(s, head-2.4, w-.2, 1.83, tint(*key), .1)
        else:
            wall.panel(s, head-2.45, w, 1.95, tint(*key), .1)

    def parapet(ring, inner, low, top, cap=LIGHT):
        m.sides(inner[::-1], low, inner[::-1], top, SHADE)
        m.cap(ring, top, cap, [inner])

    # Tower shell above the pier base, with a deep blank attic.
    tower = rect(W, S, E, N)
    m.sides(tower, BASE, tower, PARAPET, STONE)
    inner = rect(W+.75, S+.75, E-.75, N-.75)
    parapet(tower, inner, DECK, PARAPET)
    m.cap(inner, DECK, 'a5a39d')

    north, south = m.wall((E, N), (W, N)), m.wall((W, S), (E, S))
    east, west = m.wall((E, S), (E, N)), m.wall((W, N), (W, S))
    for f, head in enumerate(HEADS):
        for i, x in enumerate(XS):
            bay(north, E-x, head, ('N', i, f))
            if head > 28.5:
                bay(south, x-W, head, ('S', i, f))
        for i, y in enumerate(YS):
            bay(east, y-S, head, ('E', i, f))
            bay(west, N-y, head, ('W', i, f))
    # Tall terrace glazing where the tower meets the planted roof.
    for i, x in enumerate(XS):
        south.panel(x-W, TERRACE+.1, 1.6, 2.35, tint('S', i, 3), .1)

    # Pier base. Stone piers carry the shell and lintel, and glass stands behind.
    core = rect(W+1.5, S, E-1.5, N-1.5)
    m.sides(core, LEDGE, core, 9.9, glass('3a474d'))
    first = len(m.faces)
    m.cap(tower, 9.9, LIGHT)
    m.faces[first:] = [(a, c, b, t) for a, b, c, t in m.faces[first:]]
    m.sides(tower, 9.9, tower, BASE, STONE)
    for wall, centres in ((north, [E-XS[i] for i in (1, 4, 7, 10, 13)]),
                          (east, [YS[i]-S for i in (1, 4, 7)]),
                          (west, [N-YS[i] for i in (1, 4, 7)])):
        for n, s in enumerate(centres):
            for d in (-2.85, 2.85):
                wall.box(s+d, LEDGE, 1.0, 1.0, 9.9-LEDGE, LIGHT, -.32)
            wall.box(s, 9.45, 6.7, .5, 1.95, LIGHT, 0)
            if n % 2 == 0:
                wall.panel(s, LEDGE+.15, 4.3, 5.2, warm('8b7a5c'), -1.42)
            if m.detail:
                for d in (-2.35, -.8, .8, 2.35):
                    wall.panel(s+d, LEDGE, .12, 8.1, metal('3b3732'), -1.36)
                wall.panel(s, LEDGE+5.35, 4.7, .14, metal('3b3732'), -1.34)
                wall.panel(s, LEDGE, 4.7, .85, metal('8f9d9d'), -.6)
        for s in (.42, wall.length-.42):
            wall.box(s, LEDGE, .84, .9, 9.9-LEDGE, LIGHT, -.46)
        for s in centres[::2]:
            m.light(*wall.xy(s, .8), LEDGE+2.8, 4.4, 'ffd09a')
    # The ledge floats over a dark recess and a narrow bed on Market Street.
    ledge = rect(W-.95, PN, E+.95, N+.95)
    m.prism(ledge, .95, LEDGE, PALE, bottom=True)
    foot = rect(W-.1, PN, E+.1, N+.1)
    m.sides(foot, -3, foot, 1, '6f6d68')
    m.box((W+E)/2, N+1.15, -1.5, E-W+1.4, 2.1, 1.75, '8c8981', top='5f7550', bottom=False)
    if m.detail:
        for i in range(21):
            x = W+1+i*1.99
            if i % 5 != 4:
                m.box(x, N+1.45, .2, 1.3, .8, .45+.12*(i % 3), ('6d8a63', '839a83', '5c7a4f')[i % 3], bottom=False)

    # Low wing along Stevenson Street with blank ends and its rooftop garden.
    wing = rect(PW, PS, PE, PN)
    m.sides(wing, -3, wing, RIM, STONE)
    inside = rect(PW+.95, PS+.55, PE-.75, PN)
    parapet(wing, inside, TERRACE, RIM)
    m.cap(inside, TERRACE, 'b0a694')
    street = m.wall((PW, PS), (PE, PS))
    for i, x in enumerate(-.55+BAY*j for j in range(-9, 10)):
        s = x-PW
        for f in range(3):
            bay(street, s, HEADS[f], ('P', i, f))
        # Double-height opening with louvres over glass.
        lights = tint('P', i, 'hall')
        if m.detail:
            street.panel(s, 6.95, 1.6, 5.2, FRAME, .06)
            for j in range(6):
                street.panel(s, 9.45+j*.44, 1.42, .3, metal('77695a'), .1)
            street.panel(s, 7.05, 1.4, 2.2, lights, .1)
            street.panel(s, 2.45, 1.6, 2.35, FRAME, .06)
        else:
            street.panel(s, 9.4, 1.6, 2.7, metal('62574b'), .1)
            street.panel(s, 7.05, 1.6, 2.35, lights, .1)
        street.panel(s, 2.55, 1.4, 2.15, tint('P', i, 'street'), .1)
    street.panel(street.length/2, -3, street.length, 4.15, '96938c', .05)
    plaza = m.wall((PW, PN), (PW, PS))
    for f in range(5):
        plaza.panel(2.1, 5.2+f*STOREY, 1.5, 1.6, tint('p', 0, f), .08)

    # Terrace pavilion, clipped planting beds, hedges and small trees.
    m.box(-17.6, -12.3, TERRACE, 10.3, 6.2, 4.4, metal('b9b7ae'), top='908f88', bottom=False)
    m.box(-17.6, -12.3, TERRACE+4.4, 10.7, 6.6, .25, metal('d6d3c9'))
    front = m.wall((-22.75, -15.4), (-12.45, -15.4))
    side = m.wall((-12.45, -15.4), (-12.45, -9.2))
    front.panel(front.length/2, TERRACE+.3, 9.4, 3.3, glass('45545a'), .06)
    side.panel(side.length/2, TERRACE+.3, 5.2, 3.3, warm('7c725c'), .06)
    green, deep = '6f8a58', '557348'
    for x, y, w, d, h, c in ((-18, -5.7, 11, 2.4, 2.1, deep), (7, -5.5, 25, 1.7, .8, green),
                             (3, -17.4, 27, 2.1, .85, green), (-26, -11, 2.2, 12.4, 1.4, green),
                             (24, -11.5, 2.6, 13, 1.1, green), (-3, -13.4, 6.5, 1.6, .75, green),
                             (16, -13.8, 5, 2.2, .75, green)):
        m.box(x, y, TERRACE, w, d, h, c, bottom=False)
        if m.detail:
            m.box(x, y, TERRACE, w+.35, d+.35, .42, PALE, bottom=False)
    for x, y, h in ((-26, -7.6, 3.5), (-26, -13.4, 2.8), (-10.2, -10.3, 2.6), (-8, -16.9, 2.8),
                    (21.2, -5.8, 4), (21.8, -10.4, 2.8), (23.6, -12.5, 2.8), (21.6, -15, 2.9)):
        m.tree(x, y, TERRACE+.3, h, 'Olea europaea')
    if m.detail:
        for x, y in ((-3.5, -9), (1.5, -10.4), (6.3, -9.4), (11, -10.6)):
            m.box(x, y, TERRACE, 1.5, .8, .45, 'a58c6c', bottom=False)

    # Six-sided penthouse. A gutter runs just inside its upstanding edge.
    pent = [(-14.4, -.1), (13.4, -.1), (16.5, 9.9), (13.4, 20), (-14.4, 20), (-17.7, 9.9)]
    pad = [(-13.1, 1.5), (12.4, 1.5), (15, 9.9), (12.4, 18.4), (-13.1, 18.4), (-15.9, 9.9)]
    lip = [(-14.05, .35), (13.1, .35), (16.05, 9.9), (13.1, 19.55), (-14.05, 19.55), (-17.25, 9.9)]
    m.sides(pent, DECK, pent, 97.2, STONE)
    parapet(pent, lip, 96.1, 97.2)
    m.cap(lip, 96.1, SHADE, [pad])
    m.sides(pad, 96.1, pad, PENT, LIGHT)
    m.cap(pad, PENT, 'dedcd5')
    # Plant between two dark equipment wells, behind a low clipped-corner screen.
    m.prism([(14.3, 2.8), (17.7, 2.8), (17.7, 17), (14.3, 17), (16.5, 9.9)], DECK, 95.9,
            metal('a9aca8'), cap=metal('bcbeb9'))
    for y in (1.35, 18.4):
        m.box(15.9, y, DECK, 3.2, 2.1, .06, '42484a', bottom=False)
        if m.detail:
            for j in range(5):
                m.box(15.9, y-.8+j*.4, DECK+.1, 3.2, .12, .16, metal('7e8583'), bottom=False)
    m.rail([(10, -.7, 93.3), (16.2, -.7, 93.3), (18.1, 1.2, 93.3), (18.1, 18.8, 93.3),
            (16.2, 20.6, 93.3), (6, 20.6, 93.3)], .1, metal('8a8f8c'), 4)
    if m.detail:
        for y in (5, 8.3, 11.6, 14.9):
            m.box(17.2, y, 95.9, .8, 2.3, .15, metal('697174'), bottom=False)

    # Window-washing carriage on the plaza side.
    rig = metal('b8b9b2')
    m.box(-19.9, 4.1, DECK, 1.5, 7.4, 1.7, rig, bottom=False)
    for y in (.6, 7.7):
        m.box(-19.9, y, DECK, 1.9, .8, 2.6, rig, bottom=False)
    # Slim antennas along the edges. Positions and tops come from laser returns.
    for x, y, top in ((-7.7, 19.75, 99), (-5.4, 19.75, 100.1), (-4, 19.75, 98.6), (-1.6, 19.75, 98.6),
                      (.3, 19.75, 98.9), (2.1, 19.75, 98.8), (4.7, 19.75, 100), (-15.6, 4.3, 100),
                      (-15, 2.4, 98.8), (-14.3, 1, 98.9), (15.3, 11, 98)):
        m.box(x, y, 96.6, .1, .1, top-97, metal('858985'), bottom=False)
        m.box(x, y, top-1.5, .32, .24, 1.5, metal('d3d3cc'))
