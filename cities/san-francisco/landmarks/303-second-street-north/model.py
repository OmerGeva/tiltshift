"""303 Second Street, north tower. Local metres, +X east, +Y north. See source.json."""
from math import hypot
from art import Wall, brick, edges, glass, metal, window

# The survey record is the north tower alone. The link and south tower keep theirs.
SITE = [[-49.4, -8.8], [-9.2, -49], [-9.2, -29.5], [20.4, -29.5], [20.4, -19.6], [39.7, -19.6],
        [39.7, 10], [30.1, 19.5], [30.1, 27.9], [17.75, 40.25], [-.35, 40.25]]
PLACE = {'name': '303 Second Street North Tower',
         'at': [-122.3959437, 37.7856279],
         'angle': 0,
         'group': 'building',
         'order': 95,
         'view': [-3, -6, 19, 18.1, 50, -8],
         'detail': 54,
         'replace': [SITE]}

# Each tier runs from its lower elevation to its roof. Tiers nest as they rise.
FOLSOM = [(-10, 30.6)]
SOUTH = [(-44.4, -3.8), (-44.4, -13.8), (-33.6, -24.6), (-28.75, -24.6), (-24.1, -29.5)]
NORTH = [(39.7, -19.6), (39.7, 10), (30.1, 19.5), (30.1, 27.9), (17.75, 40.25), (-.35, 40.25)]
TIERS = [
    (0, 6.5, [(-44.4, -3.8), (-44.4, -13.8), (-28.7, -29.5), (20.4, -29.5), (20.4, -19.6)] + NORTH),
    (6.5, 13.7, [tuple(p) for p in SITE]),
    (13.7, 17.4, [(-49.4, -8.8), (-18.5, -39.7), (-18.5, -29.5), (20.4, -29.5), (20.4, -19.6)] + NORTH),
    (17.4, 21, [(-49.4, -8.8), (-18.5, -39.7), (-18.5, -29.5), (20.4, -29.5), (20.4, -19.6)] + NORTH
     + [(-.35, 30.6)] + FOLSOM),
    (21, 24.65, SOUTH + [(20.4, -29.5), (20.4, -19.6)] + NORTH + [(-.35, 30.6)] + FOLSOM),
    (24.65, 31.95, SOUTH + [(10.6, -29.5), (10.6, -19.6), (39.7, -19.6), (39.7, 10), (19, 30.6),
                            (-10.25, 30.6), (-10.25, 20.6), (-20, 20.6)]),
    (31.95, 39.2, SOUTH + [(.5, -29.5), (.5, -19.6), (29.75, -19.6), (29.75, 10.25), (19.4, 20.6),
                           (-20, 20.6), (-20, 10.9), (-29.7, 10.9)]),
    (39.2, 45.5, [(-29.75, -19.6), (29.75, -19.6), (29.75, 10.25), (19.4, 20.6), (-10.25, 20.6),
                  (-10.25, 1), (-29.75, 1)]),
]
FLOORS = [6.5, 10.1, 13.7, 17.4, 21, 24.65, 28.3, 31.95, 35.6, 39.2]
TOP = 45.5
KNOTS = sorted({p for _, _, ring in TIERS for p in ring})

STONE = 'e3d9c7'
PANEL = 'cdc0aa'
BLUE = '8fa9c6'
PANE = glass('48555e')
LIT = window('6d7476')
WHITE = 'dcdcd5'


def inside(x, y, ring):
    odd = False
    for (a, b), (c, d) in edges(ring):
        if (b > y) != (d > y) and x < a+(y-b)*(c-a)/(d-b):
            odd = not odd
    return odd


def roof_at(x, y):
    return max((hi for _, hi, ring in TIERS if inside(x, y, ring)), default=0)


def pieces(a, b):
    """Split an edge where any tier steps, so bays line up through the height."""
    dx, dy = b[0]-a[0], b[1]-a[1]
    run = hypot(dx, dy)
    cuts = [0, run]
    for x, y in KNOTS:
        s = ((x-a[0])*dx+(y-a[1])*dy)/run
        off = abs((x-a[0])*dy-(y-a[1])*dx)/run
        if off < .12 and .4 < s < run-.4:
            cuts.append(s)
    cuts.sort()
    for s, t in zip(cuts, cuts[1:]):
        if t-s > .3:
            yield tuple((a[0]+dx*q/run, a[1]+dy*q/run) for q in (s, t))


def occupied(x, y, floor, share):
    """A repeatable scatter of rooms, identical at both levels of detail."""
    n = (int(x*7+900)*73856093) ^ (int(y*7+900)*19349663) ^ ((floor+3)*83492791)
    n = (n ^ n >> 13)*1274126177 & 0xffffffff
    return ((n ^ n >> 16) % 1000)/1000 < share


def bays(m, wall, lo, hi, top):
    count = round(wall.length/4.9)
    if not count:
        return
    step = wall.length/count
    x, y = wall.xy(wall.length/2)
    party = (abs(x-39.7) < .2 and hi < 25) or (hi < 18 and x > 20 and y < -19)
    freeway = wall.cs < -.5 and wall.sn > .5
    if party:
        return
    if not lo:
        for i in range(count):
            s = (i+.5)*step
            if freeway:
                if m.detail:
                    wall.panel(s, 1, step*.7, 3.2, metal('5d6263'))
                continue
            u, v = wall.xy(s)
            wall.panel(s, .45, step*.82, 4.5, LIT if occupied(u, v, 0, .34) else PANE, .06)
            if m.detail:
                wall.panel(s, 3.45, step*.82, .13, WHITE, .1)
                wall.panel(s, .45, .12, 4.5, WHITE, .1)
        return
    if lo >= 39.2:
        # Louvred plant floor, one tall grille to a bay.
        for i in range(count):
            s = (i+.5)*step
            wall.panel(s, 40.6, step*.66, 3.5, metal('777b78'), .06)
            if m.detail:
                for k in range(1, 6):
                    wall.panel(s+(k/6-.5)*step*.66, 40.6, .13, 3.5, STONE, .11)
        return
    for floor, (z, up) in enumerate(zip(FLOORS, FLOORS[1:]), 2):
        if z < lo-.1 or up > hi+.1:
            continue
        for i in range(count):
            s = (i+.5)*step
            u, v = wall.xy(s)
            busy = occupied(u, v, floor, .2)
            arm = top < 14 or x < -44.4 or (y < -29.7)
            if floor == 2 and not freeway and not arm:
                wall.panel(s, z+.25, step*.82, 2.65, LIT if busy else PANE, .06)
                if m.detail:
                    wall.panel(s, z+1.5, step*.82, .11, WHITE, .1)
                    wall.panel(s, z+.25, .11, 2.65, WHITE, .1)
                continue
            glazed = min(top, 39.2)
            if top > 20 and up > glazed-7.4 and not (count > 4 and i == 0):
                wide = step*.86
                if busy:
                    left = occupied(v, u, floor, .5)
                    wall.panel(s+wide*(-.25 if left else .25), z+1.05, wide/2, 1.55, LIT, .06)
                    wall.panel(s+wide*(.25 if left else -.25), z+1.05, wide/2, 1.55, PANE, .06)
                else:
                    wall.panel(s, z+1.05, wide, 1.55, PANE, .06)
                wall.panel(s, z+.3, wide, .48, BLUE, .06)
                if m.detail:
                    wall.panel(s, z+2.87, wide, .42, BLUE, .06)
                    for q in (-.25, 0, .25):
                        wall.panel(s+wide*q, z+1.05, .09, 1.55, metal('4c5357'), .1)
                continue
            for k, side in enumerate((-1, 1)):
                pane = LIT if busy and (k == (floor+i) % 2 or occupied(v, u, floor, .4)) else PANE
                wall.panel(s+side*step*.185, z+1.02, step*.27, 1.72, pane, .06)
            if m.detail:
                wall.panel(s, z+.24, step*.66, .6, PANEL, .06)
                wall.panel(s, z+1.02, step*.1, 1.72, PANEL, .06)


def build(m):
    decks = {13.7: 'b8b5aa', 17.4: 'b8b5aa', 21: 'b8b5aa', 24.65: '978b7f', 31.95: 'b0b5b2',
             39.2: 'bbc3c1', 45.5: 'c5ccca'}
    for lo, hi, ring in TIERS:
        m.sides(ring, lo or -3, ring, hi, STONE)
        if hi in decks:
            m.cap(ring, hi, decks[hi])
        for a, b in edges(ring):
            for p, q in pieces(a, b):
                wall = Wall(m, p, q)
                top = roof_at(*wall.xy(wall.length/2, -.3))
                bays(m, wall, lo, hi, top)
                if abs(top-hi) < .1 and hi < TOP:
                    # Upstand and coping at the lip of every garden terrace.
                    wall.box(wall.length/2, hi, wall.length, .5, .95, STONE, -.25, top='c9c1b2')
                    if m.detail:
                        wall.box(wall.length/2, hi+.95, wall.length, .8, .22, 'a9a69c', -.1)
                if m.detail and lo and wall.length > 3:
                    # Panel joints at the floors and proud piers between bays.
                    for z in FLOORS:
                        if lo-.1 < z < hi-.1:
                            wall.panel(wall.length/2, z-.09, wall.length, .14, 'bbb09c', .035)
    # Open corner arcades carry the two sharp prows along Second Street.
    m.cap([(-44.4, -13.8), (-49.4, -8.8), (-44.4, -3.8)], 6.5, '8b4c43')
    m.cap([(-28.7, -29.5), (-9.2, -29.5), (-9.2, -49)], 6.5, 'a39a8a')
    for x, y in ((-48.2, -8.8), (-9.9, -47.2), (-9.9, -39.5), (-9.9, -31), (-15.9, -41.2), (-22, -35.1)):
        m.box(x, y, -3, 1.05, 1.05, 9.5, STONE, top=False, bottom=False)

    # White terrace canopy on the plaza front.
    m.box(9.7, -30.95, 5, 21.2, 2.7, .28, WHITE)
    for i in range(5):
        m.box(-.6+i*5.15, -32.1, -2, .24, .24, 7, WHITE, top=False, bottom=False)

    # Roof plant: open frame with two wells, a rounded cooling screen, and the inset rail.
    for x, y, w, d in ((-29.4, -9.3, .7, 20.6), (-23.7, -9.3, .6, 20.6), (-26.55, .65, 6.2, .7),
                       (-26.55, -9.3, 5, .7), (-26.55, -19.25, 6.2, .7)):
        m.box(x, y, TOP, w, d, .7, STONE, bottom=False)
    for y in (-4.3, -14.2):
        m.box(-26.55, y, TOP+.02, 4.9, 9, .04, metal('6f7779'), bottom=False)
    screen = [(-29.75, -4.4), (-37.4, -4.4), (-39.6, -6), (-40.3, -8.2), (-40.3, -10.8),
              (-39.6, -12.9), (-37.4, -14.4), (-29.75, -14.4)]
    for a, b in zip(screen, screen[1:]):
        w = Wall(m, a, b)
        w.box(w.length/2, 39.2, w.length+.25, .35, 5, STONE)
    m.box(-34.2, -9.4, 39.25, 7, 6.6, 1.1, metal('8e9695'), bottom=False)
    m.box(-38.4, -9.4, 39.25, 1.9, 4.2, 4.95, metal('a3aaa8'), bottom=False)
    rail = [(-22, -17.7), (27.8, -17.7), (27.8, 9.5), (18.6, 18.7), (-8.3, 18.7), (-8.3, -.9), (-22, -.9)]
    for z in (.55, 1.13) if m.detail else (1.13,):
        m.edge(rail, TOP+z, .065, metal('a9afac'), 3)
    for x, y, w, d, h in ((7.3, -5.7, 1.1, 8.2, 1.1), (9.6, -5.2, .8, 6.4, 1.1), (4.2, -17, 1.3, 1.3, 1.2),
                          (2, 15, 1, 1, 1.2), (-16, -7.2, .9, 1.4, 1)):
        m.box(x, y, TOP, w, d, h, metal('9aa19f'), bottom=False)
    # Terrace plant and planters where the survey returns stand above the decks.
    for x, y, w, d, h in ((18.3, 24, 3.4, 3.6, 1.3), (13.2, 23, 1.5, 2.6, 1.1), (11, 22.6, 1.8, 2, 1.35)):
        m.box(x, y, 31.95, w, d, h, metal('8f9796'), bottom=False)
    m.box(37.9, 1.3, 31.95, 2.3, 6.4, 2, STONE, bottom=False)
    m.box(34.7, -1.3, 31.99, 8.6, 14.5, .08, '9a958c', bottom=False)
    m.box(5.55, -24.5, 31.99, 8.6, 8.6, .08, brick('a68f78'), bottom=False)
    m.box(15.5, -24.5, 24.69, 8.6, 8.6, .08, brick('a68f78'), bottom=False)
    if m.detail:
        for i in range(6):
            m.box(31.7, -16.5+i*3.1, 31.95, 1, 2.2, .75, '3c4344', bottom=False)
            m.box(31.7, -16.5+i*3.1, 32.7, .9, 2.1, .4, '61794f', bottom=False)
        for i in range(3):
            m.box(2.5+i*3, -27.9, 31.95, 2.2, .9, .75, '3c4344', bottom=False)
            m.box(2.5+i*3, -27.9, 32.7, 2.1, .8, .4, '61794f', bottom=False)
            m.box(12.5+i*3, -27.9, 24.65, 2.2, .9, .75, '3c4344', bottom=False)
            m.box(12.5+i*3, -27.9, 25.4, 2.1, .8, .4, '61794f', bottom=False)
