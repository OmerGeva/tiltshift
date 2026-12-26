"""Four Seasons Hotel Mumbai, Worli: a glazed room slab beside a taller granite one.

Local frame: -Y is the west garden front, +X runs south, +Y is the granite rear.
"""
from math import cos, pi, sin, tau

from art import ashlar, circle, glass, metal, rectangle, warm


PLACE = dict(name="Four Seasons Hotel Mumbai", at=[72.820313888889, 18.994297222222],
             group="attraction", angle=-90, view=[2, 0, 76, 17.72, 60, 52], detail=62,
             replace=[[-18, -8.3, 23.5, 9.3]],
             lot=dict(ground=[-18.5, -9.3, 24.3, 9.8], surface="plaza"))

GRANITE = ashlar("b5aa9b")
GRANITE_DARK = ashlar("8f877c")
COPING = metal("c3bbae")
WHITE = metal("d3d8da")
BAND = metal("bcc6cb")
MULLION = metal("93a3ad")
BLADE = metal("8d979d")
GLASS = glass("3d5568")
LOBBY = glass("54707c")
VOID = metal("353a3e")
GRILLE = metal("85796a")
ROOM = warm("8b8878")
AMBER = warm("c9a272")

LOBBY_TOP, LOW, TYP = 10.2, 4.2, 3.8
FLOORS = [(LOBBY_TOP + LOW*i, LOW) for i in range(4)]
FLOORS += [(LOBBY_TOP + 4*LOW + TYP*i, TYP) for i in range(28)]
REFUGE = {4, 11, 18, 25}
ROOF = LOBBY_TOP + 4*LOW + 28*TYP       # 133.4
TOP = 146.0
SLOT = -2.9                             # south edge of the open refuge bays

FRONT = ((-18, -8.3), (18, -8.3))
SOUTH = ((18, -8.3), (18, .3))
NORTH = ((-18, 9.3), (-18, -8.3))
EAST_GLASS = ((-1, 9.3), (-18, 9.3))
EAST_STONE = ((23.5, 8.3), (-1, 8.3))
STONE_END = ((23.5, .3), (23.5, 8.3))


def occupied(face, floor, bay):
    n = (floor*73856093 ^ bay*19349663 ^ (face+3)*83492791) & 0xffffffff
    n = ((n ^ n >> 13)*1274126177) & 0xffffffff
    return (n ^ n >> 16) % 100 < 21


def slab(m, x0, x1, y0, y1, z, top, tint, cap=False):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=False)


def body(m):
    """Glazed volumes, split only where a refuge floor opens the envelope."""
    slab(m, -16.6, 17.2, -6.4, .3, 0, LOBBY_TOP, LOBBY)
    slab(m, -18, -1, .3, 9.3, 0, ROOF, GLASS, BLADE)
    z = LOBBY_TOP
    for i in sorted(REFUGE):
        a, h = FLOORS[i]
        slab(m, -18, 18, -8.3, .3, z, a, GLASS, VOID)
        slab(m, SLOT, 18, -8.3, .3, a, a+h, GLASS)
        slab(m, -18, SLOT, -5.1, .3, a, a+h, VOID)
        for x in (-17.2, -10.3, -3.6):
            m.column(x, -7.6, a, .46, h, WHITE, 8 if m.detail else 5, cap=False)
        z = a+h
        # Soffit of the glazed volume above the opening
        m.quad((-18, -5.1, z), (SLOT, -5.1, z), (SLOT, -8.3, z), (-18, -8.3, z), VOID)
    slab(m, -18, 18, -8.3, .3, z, ROOF, GLASS, BLADE)
    m.quad((-18, .3, LOBBY_TOP), (18, .3, LOBBY_TOP), (18, -8.3, LOBBY_TOP),
           (-18, -8.3, LOBBY_TOP), WHITE)
    for x in (-17.1, -8.5, 0, 8.5, 17.1):
        m.column(x, -7.4, 0, .56, LOBBY_TOP, WHITE, 10 if m.detail else 5, cap=False)


def skin(m):
    front, south, north, east = (m.wall(*w) for w in (FRONT, SOUTH, NORTH, EAST_GLASS))
    # White metal cheeks between the wrapped corner glass and the granite slab
    south.panel(5.45, 0, 6.3, ROOF, WHITE, .05)
    north.panel(9.6, 0, 9.6, ROOF, WHITE, .05)
    if m.detail:
        # Uneven pane rhythm: a wide light, then a narrow vent, in every half bay
        for face, n, width in ((front, 16, 36), (east, 7, 17)):
            for i in range(n):
                for u in (0, .66):
                    s = width*(i+u)/n
                    if .1 < s:
                        zs = ([(LOBBY_TOP, ROOF)] if face is east or s > 15.1 else
                              zip([LOBBY_TOP]+[sum(FLOORS[i]) for i in sorted(REFUGE)],
                                  [FLOORS[i][0] for i in sorted(REFUGE)]+[ROOF]))
                        for a, b in zs:
                            face.panel(s, a, .13, b-a, MULLION, .06)
    for i, (z, h) in enumerate(FLOORS):
        refuge = i in REFUGE
        for face in (front, south, north, east):
            if face is south:
                face.panel(1.15, z, 2.3, .86, BAND, .11)
            elif face is north:
                face.panel(16.2, z, 2.8, .86, BAND, .11)
                face.panel(2.4, z, 4.8, .86, BAND, .11)
            else:
                face.panel(face.length/2, z, face.length, .86, BAND, .11)
        if m.detail:
            for face in (front, east):
                a = 15.1 if refuge and face is front else 0
                face.panel((a+face.length)/2, z+1.42, face.length-a, .1, MULLION, .08)
            if not refuge:
                south.panel(4.9, z+1.15, .62, 1.75, GLASS, .1)
                north.panel(11.7, z+1.15, .62, 1.75, GLASS, .1)
                north.panel(7.4, z+1.15, .62, 1.75, GLASS, .1)
        for bay in range(8):
            s = 4.5*bay + 2.25
            if occupied(0, i, bay) and not (refuge and s < 16):
                front.panel(s+(.5 if bay % 2 else -.5), z+.94, 2.15, h-1.04, ROOM, .05)
        for bay in range(4):
            if occupied(1, i, bay):
                east.panel(4.25*bay+2.1, z+.94, 1.9, h-1.04, ROOM, .05)
    # Refuge balconies repeat on the rear glass
    for i in REFUGE:
        z, h = FLOORS[i]
        east.panel(4.2, z+.86, 8.4, h-.86, VOID, .09)
        if m.detail:
            for s in (.6, 4.4, 8.1):
                east.panel(s, z+.86, .7, h-.86, WHITE, .14)


def granite(m):
    slab(m, -1, 23.5, .3, 8.3, 0, ROOF, GRANITE)
    slab(m, -15, 23.5, .3, 8.3, ROOF, TOP, GRANITE, GRANITE_DARK)
    end, rear = m.wall(*STONE_END), m.wall(*EAST_STONE)
    # Shadow joint where the granite slides past the metal cheek
    m.wall((18, .3), (23.5, .3)).panel(.28, 0, .5, ROOF, VOID, .05)
    rear.panel(3.7, 6, .85, TOP-6.5, VOID, .05)
    for i, (z, h) in enumerate(FLOORS):
        lit = occupied(2, i, 3)
        if m.detail or lit:
            end.panel(5.35, z+.85, 1.75, h-1.05, ROOM if lit else GLASS, .06)
        for c in range(4):
            lit = occupied(3, i, c)
            if i not in REFUGE and (m.detail or lit):
                rear.panel(7.9+4.35*c, z+1, 1.95, 1.95, ROOM if lit else GLASS, .06)
    if not m.detail:
        # Unlit openings merge into quiet vertical strips far away
        end.panel(5.35, LOBBY_TOP, 1.75, ROOF-LOBBY_TOP, GLASS, .035)
        for c in range(4):
            rear.panel(7.9+4.35*c, LOBBY_TOP, 1.4, ROOF-LOBBY_TOP, metal("6f7578"), .035)
    # Plant louvres high on the rear, a blank stone face to the front
    for k in range(5):
        rear.panel(13.5, 136.5+k*1.45, 13.5, .72, VOID, .06)
    front = m.wall((-15, .3), (23.5, .3))
    n = 28 if m.detail else 12
    for s in (5.6, 12.6, 19.7):
        disc = [front.pt(s+2.6*cos(tau*i/n), 139.2+2.6*sin(tau*i/n), .06) for i in range(n)]
        for i in range(1, n-1):
            m.tri(disc[0], disc[i], disc[i+1], GRILLE)
        if m.detail:
            for t in (-1.5, -.5, .5, 1.5):
                r = (2.6**2-t*t)**.5
                front.panel(s+t, 139.2-r, .1, 2*r, COPING, .1)
                front.panel(s, 139.15+t, 2*r, .1, COPING, .12)
    for x, y, w, d in ((4.25, .5, 38.5, .4), (4.25, 8.1, 38.5, .4),
                       (-14.8, 4.3, .4, 7.2), (23.3, 4.3, .4, 7.2)):
        m.box(x, y, TOP-.02, w, d, .32, COPING, bottom=False)


def blade(m):
    """Roof canopy with a round opening, reaching past the southwest corner."""
    ring = rectangle(11.3, -6.6, 22.8, 4.6)
    hole = circle(20.4, -6.6, 1.35, 24 if m.detail else 10)
    z, top = ROOF+.75, ROOF+1.4
    m.cap(ring, top, BLADE, [hole[::-1]])
    m.cap([(x, -y) for x, y in rectangle(11.3, 6.6, 22.8, 4.6)], z, BLADE,
          [[(x, y) for x, y in hole]])
    m.sides(ring, z, ring, top, BLADE)
    m.sides(hole[::-1], z, hole[::-1], top, WHITE)
    for x in (1.2, 9.4, 17.2):
        m.column(x, -7.4, ROOF, .3, .8, WHITE, 6, cap=False)


def rooftop(m):
    blade(m)
    front = m.wall(*FRONT)
    front.box(9, ROOF, 18, .25, .75, BAND, -.15)
    m.box(-17.85, -4, ROOF, .3, 8.4, .75, BAND, bottom=False)
    m.box(-17.85, 4.8, ROOF, .3, 8.8, .75, BAND, bottom=False)
    m.box(-9.5, 9.1, ROOF, 17, .3, .75, BAND, bottom=False)
    m.box(17.8, -2, ROOF, .3, 4.4, .75, BAND, bottom=False)
    # Spire at the southwest, the highest point
    sides = 10 if m.detail else 6
    m.column(15.8, -3.3, ROOF, .42, 11.6, WHITE, sides, .34)
    m.column(15.8, -3.3, ROOF+11.6, .3, 10, WHITE, sides, .16)
    # Facade access cradle and plant
    for x in (-16.2, -13.4):
        m.box(x, -5.6, ROOF, .28, .28, 4.1, WHITE, bottom=False)
    m.box(-15.2, -5.6, ROOF+3.9, 4.2, .34, .34, WHITE)
    m.box(-14.8, -4.6, ROOF, 2.6, 1.8, 1.1, WHITE, bottom=False)
    m.box(4.2, 4.5, TOP, 9.4, 4, 1.25, WHITE, bottom=False)
    m.box(-7.6, 4.2, TOP, 2.2, 1.9, 1.7, GRILLE, bottom=False)
    m.box(-10.6, 2.2, TOP, .26, .26, 3.2, WHITE, bottom=False)
    m.box(-9.6, 2.2, TOP+3, 2.3, .26, .26, WHITE)
    if m.detail:
        # Terrace bar seating and counter
        m.box(-3.5, -4.2, ROOF, 7.5, 1.1, 1.05, AMBER, bottom=False)
        for x in (3, 6.5, 10, 13.2):
            m.box(x, -2.2, ROOF, 2.1, 1.3, .55, COPING, bottom=False)
    m.light(3, -4, ROOF+1.6, 7, "ffc587")
    m.light(12, -4, ROOF+1.6, 6, "ffc587")


def arrival(m):
    lobby = m.wall((-16.6, -6.4), (17.2, -6.4))
    for i in range(8):
        if i in (1, 2, 4, 6):
            lobby.panel(2.1+4.22*i, .5, 3.1, 7.6, AMBER, .06)
        if m.detail:
            lobby.panel(4.22*(i+.98), 0, .2, LOBBY_TOP, MULLION, .09)
    if m.detail:
        lobby.panel(16.9, 4.4, 33.8, .2, MULLION, .1)
    # Slatted porch, cantilevered from the lobby columns toward the drop-off
    m.box(-7, -8.45, 5.5, 19, .3, .42, WHITE)
    m.box(-7, -11.2, 5.5, 19, .3, .42, WHITE)
    n = 19 if m.detail else 6
    for i in range(n+1):
        m.box(-16.4+18.8*i/n, -9.8, 5.62, .22 if m.detail else .55, 3, .2, WHITE)
    m.light(-11, -9.6, 4.7, 7, "ffca91")
    m.light(-2.5, -9.6, 4.7, 7, "ffca91")
    m.light(11, -8.9, 3, 5, "ffca91")
    for x, y, h in ((21.4, -2.6, 8.8), (20.9, -6.4, 7.6)):
        m.tree(x, y, 0, h, "palm")


def build(m):
    body(m)
    skin(m)
    granite(m)
    rooftop(m)
    arrival(m)
