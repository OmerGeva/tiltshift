"""222 Second Street. Local measurements in metres. See source.json.

+X faces Howard Street, -Y faces Second Street, -X faces Tehama Street.
"""
from art import curtain, edges, glass, metal, rectangle, warm

# Outer walls from laser returns, with the origin at the centre of the shaft.
X, Y = 25.3, 19.95
U, V = -10.2, -14.15                # inner edges of the two roof terraces
SHAFT = [(-X, -Y), (X, -Y), (X, Y), (-X, Y)]
TOWER = [(U, V), (X, V), (X, Y), (U, Y)]
ANNEX = [(1.5, Y), (X+.05, Y), (X+.05, 27.15), (1.5, 27.15)]
PODIUM, FIFTH, TERRACE, DECK, TOP = 19.2, 23.2, 67.1, 107.1, 111.6

PLACE = {'name': '222 Second Street',
 'at': [-122.3982141, 37.78633183],
 'angle': 134.814,
 'group': 'building',
 'order': 95,
 'view': [0, 0, 52, 17.55, 56, -155],
 'detail': 54,
 'replace': [SHAFT, ANNEX]}

WALL = curtain('3a4b58')
SLOPE = glass('5d717d')
EDGE = '1f2930'
JOINT = metal('667781')
CAP = metal('59656c')


def shingles(m, ring, z, top, turn, floors, sides=(0, 1, 2, 3)):
    """Each six-foot pane laps past the next. Its dark metal edge shows from
    one direction only, and 'turn' reverses that between the volumes. The
    overview merges pairs of panes, so oblique faces stay as dark at night."""
    k = 1 if m.detail else 2
    for i, w in enumerate(m.walls(ring)):
        if i not in sides:
            continue
        for j in range(1, floors if m.detail else 1):
            w.panel(w.length/2, z+(top-z)*j/floors-.08, w.length, .16, JOINT, .22)
        n = round(w.length/1.83/k)
        step = w.length/n
        for j in range(n):
            s = (j+.5)*step
            a, b = s-turn*.4*k, s
            face = [w.pt(a, z, .03), w.pt(b, z, .2*k), w.pt(b, top, .2*k), w.pt(a, top, .03)]
            edge = [w.pt(b, z, .2*k), w.pt(b, z, 0), w.pt(b, top, 0), w.pt(b, top, .2*k)]
            if turn < 0:
                face.reverse()
                edge.reverse()
            m.quad(*face, SLOPE)
            m.quad(*edge, EDGE)


def ground(m, wall, bays, lamps, portals, z):
    """Tall lobby panes. The public room glows through selected bays."""
    step = wall.length/bays
    for j in range(bays):
        s = (j+.5)*step
        on = j in lamps
        if on or m.detail:
            wall.panel(s, z+.35, step-.34, 5.7, warm('b98352') if on else glass('26323a'), .1)
        if on and m.detail:
            wall.panel(s, z+.35, .16, 5.7, EDGE, .16)
            wall.panel(s, z+4.6, step-.34, .14, EDGE, .16)
    for j in portals:
        s = (j+.5)*step
        for side in (-1, 1):
            wall.box(s+side*step*.5, z, .36, .8, 6.75, EDGE, .4)
        wall.box(s, z+6.3, step+.36, .8, .45, EDGE, .4)


def rooftop(m):
    # A maintenance ledge sits just inside the glass, above the recessed deck.
    a, b = [(U+.7, V+.7), (X-.7, V+.7), (X-.7, Y-.7), (U+.7, Y-.7)], \
           [(U+2.5, V+2.2), (X-2.5, V+2.2), (X-2.5, Y-2.4), (U+2.5, Y-2.4)]
    ledge = '8a969d'
    if m.detail:
        m.cap(TOWER, TOP, CAP, [a])
        m.sides(a[::-1], TOP-1, a[::-1], TOP, ledge)
        m.cap(a, TOP-1, ledge, [b])
    else:
        m.cap(TOWER, TOP, ledge, [b])
    m.sides(b[::-1], DECK, b[::-1], TOP-1 if m.detail else TOP, '66737b')
    m.cap(b, DECK, '6d777d')
    pale, side = 'e2e1da', '7a848a'
    def block(x, y, x2, y2, top):
        m.box((x+x2)/2, (y+y2)/2, DECK, x2-x, y2-y, top-DECK, side, top=pale, bottom=False)
    block(1.6, -3.95, 11.7, 8.15, 113.5)
    block(11.7, -9.05, 18.5, 8.15, 111.7)
    block(8.7, -9.05, 11.7, -3.95, 111.7)
    block(1.6, -9.05, 8.7, -3.95, 110.2)
    for y in (-2.95, 8.05):
        m.box(-3.3, y, DECK, 4.1, 7.8, 3.6, 'a9b1b3', bottom=False)
        m.column(-3.3, y, DECK+3.6, 1.85, 1.1, 'c5cac9', 16 if m.detail else 8, cap='39454d')
        if m.detail:
            for a in range(3):
                m.box(-3.3, y, DECK+4.74, 3.3, .3, .07, 'd4d8d6', a*1.0472, bottom=False)
            m.column(-3.3, y, DECK+4.83, .42, .16, 'd4d8d6', 8)
    block(.2, 11.1, 5, 14.9, 110)
    if m.detail:
        block(9, 11.5, 15, 14, 108.3)
        for y in (-7.6, 13.4):
            m.box(-3.1, y, DECK, 3.6, .8, 1.5, 'b3b9ba', bottom=False)


def terraces(m):
    floor = [(-X, -Y), (X, -Y), (X, V), (U, V), (U, Y), (-X, Y)]
    m.cap(floor, TERRACE, 'e0dcd0')
    green = '6f8b5d'
    def hedge(x, y, x2, y2, h=.8, tint=green):
        m.box((x+x2)/2, (y+y2)/2, TERRACE, x2-x, y2-y, h, tint, bottom=False)
    # Narrow planting follows both street edges, clear of the glass line.
    hedge(-19.9, -13.4, -19, 15.6)
    hedge(-7.4, -16.7, 14.4, -15.6, 1)
    if m.detail:
        hedge(-19, -13.4, -12.8, -12.6)
        hedge(-19, 14.8, -11.8, 15.6)
        hedge(-19.7, 17.6, -14, 19.1, 1.3)
        hedge(-16.6, -4.6, -14.7, 8, .6, '9a7b5b')
        hedge(-13.1, -6.2, -11.6, .2, .7, '9a7b5b')
        # A thin metal lip finishes the top of the lower glass.
        for i, w in enumerate(m.walls(SHAFT)):
            run = {0: (0, w.length), 1: (0, V+Y), 2: (X-U, w.length), 3: (0, w.length)}[i]
            w.box(sum(run)/2, TERRACE-.25, run[1]-run[0], .34, .5, CAP, .02)


def build(m):
    m.sides(SHAFT, -3, SHAFT, 7, EDGE)
    m.sides(SHAFT, 7, SHAFT, TERRACE, WALL)
    m.sides(TOWER, TERRACE, TOWER, TOP, WALL)
    m.sides(ANNEX, -3, ANNEX, 7, EDGE)
    m.sides(ANNEX, 7, ANNEX, PODIUM, WALL)
    m.cap(ANNEX, PODIUM, 'b9bbb6')
    m.box(12.7, 23.2, PODIUM, 3.2, 3.6, 3, '88939a', bottom=False)
    rooftop(m)
    terraces(m)
    walls = m.walls(SHAFT)

    # Dark joints separate the podium, the finned fifth floor and the shaft.
    for w in walls:
        for z in (PODIUM, FIFTH):
            w.panel(w.length/2, z-.2, w.length, .4, EDGE, .32)
    ground(m, walls[0], 14, (9, 10, 12, 13), (11,), .45)
    ground(m, walls[1], 11, (0, 1, 3, 4, 6, 7), (2, 8), -.2)
    shingles(m, SHAFT, 7.15, PODIUM-.2, 1, 3)
    shingles(m, SHAFT, FIFTH+.2, TERRACE-.25, -1, 11)
    shingles(m, TOWER, TERRACE+.02, TOP, 1, 11)
    shingles(m, ANNEX, 7.15, PODIUM, 1, 3, (1,))
    if not m.detail:
        return
    ground(m, m.wall((X+.05, Y), (X+.05, 27.15)), 2, (), (), -.2)
    for w in walls:
        w.panel(w.length/2, 6.75, w.length, .4, EDGE, .32)
        n = round(w.length/1.83)
        for j in range(1, n):
            s = w.length*j/n
            m.quad(w.pt(s, FIFTH-.2, 0), w.pt(s, PODIUM+.2, 0),
                   w.pt(s, PODIUM+.2, .3), w.pt(s, FIFTH-.2, .3), glass('8ea1aa'))
