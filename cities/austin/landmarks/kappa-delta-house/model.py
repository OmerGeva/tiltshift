"""Kappa Delta House, 2315 Nueces Street · Austin, Texas."""
from art import brick, brass, glass, metal, pavers, shingle, turf, window

PLACE = {'name': 'Kappa Delta House',
 'at': [-97.743365, 30.2875845],
 'angle': -4.93,
 'group': 'building',
 'order': 160,
 'view': [-9, -.5, 4, 20.4, 54, 130],
 'detail': 52,
 'replace': [[0, 0, 4, 4]],
 'anchor': [-14, 3.75, 10.2]}

WALL = brick("dcd8ce")
TRIM = "e6e2d8"
FRIEZE = "d6d2c8"
ROOF = "b3ada0"
BLACK = "272a2b"
PANE = glass("4a5a63")
LAMPLIT = window("56554f")
STONE = "cfc09e"
HEDGE = "4c673b"

EAVE, TOP = 6.15, 7.70          # entablature of the street front
DECK = 3.70                     # gallery floor
YARD = .45                      # raised front terrace
DOOR = 3.75                     # centre of the portico

# West wing and north wing, with the street wall set back under the gallery.
HOUSE = [(-14.2, -16.1), (-1.5, -16.1), (-1.5, 1.7), (6, 1.7), (6, -.5), (15.3, -.5),
         (15.3, 16.1), (-14.2, 16.1), (-14.2, 9.2), (-13.7, 9.2), (-13.7, -12.6),
         (-14.2, -12.6)]
ANNEX = [(8.4, -15.1), (9.9, -15.1), (9.9, -16.4), (15.3, -16.4), (15.3, -.5), (8.4, -.5)]
FRONT = [(-14.2, 9.2), (-15.2, 9.2), (-15.2, 6.9), (-17.4, 6.9), (-17.4, .6), (-15.2, .6),
         (-15.2, -12.6), (-14.2, -12.6)]


def sash(m, wall, s, z, w, h, lit):
    """A white framed double-hung window, with its muntins up close."""
    if m.detail:
        wall.panel(s, z-.1, w+.24, h+.2, TRIM, .03)
    wall.panel(s, z, w, h, LAMPLIT if lit else PANE, .06)
    if m.detail:
        wall.panel(s, z+h*.5-.035, w, .07, TRIM, .09)
        wall.panel(s, z+h*.5, .05, h*.5, TRIM, .09)


def shutters(m, wall, s, z, h, half, leaf):
    """Two black leaves. They meet when half is zero."""
    for side in (-1, 1):
        u = s+side*(half+leaf/2+.02)
        wall.panel(u, z, leaf, h, BLACK, .09)
        if m.detail:
            for low, tall in ((.12, h*.4-.16), (h*.4+.08, h*.6-.2)):
                wall.panel(u, z+low, leaf-.2, tall, "383d3e", .12)


def bands(m, wall, s, w):
    """Crown and architrave of the stucco entablature."""
    wall.box(s, TOP-.34, w, .22, .34, TRIM, .02)
    wall.box(s, EAVE, w, .12, .34, TRIM, .02)
    if m.detail:
        wall.box(s, TOP-.13, w+.16, .38, .13, TRIM, .04)
        wall.box(s, EAVE+.22, w+.06, .2, .12, TRIM, .03)


def portico(m):
    y0, y1, ridge = .6, 6.9, 8.72
    back, front = -11.4, -17.42
    # The low gable runs back across the flat roof.
    for a, b in ((y0-.12, DOOR), (y1+.12, DOOR)):
        low = [(front-.1, a, TOP+.02), (back, a, TOP+.02)]
        high = [(back, b, ridge), (front-.1, b, ridge)]
        face = low+high if a < b else [low[1], low[0], high[1], high[0]]
        m.quad(*face, shingle("77787a"))
    m.tri((front, y1, TOP), (front, y0, TOP), (front, DOOR, ridge-.08), FRIEZE)
    m.tri((back, y0, TOP), (back, y1, TOP), (back, DOOR, ridge), FRIEZE)
    for y in (y0-.1, y1+.1):
        m.beam((front-.08, y, TOP+.06), (front-.08, DOOR, ridge-.02), .1, TRIM, 4)
    if m.detail:
        for i in range(1, 12):
            for a in (y0, y1):
                y = a+(DOOR-a)*i/12
                z = TOP+(ridge-TOP)*i/12-.16
                m.box(front-.09, y, z, .12, .12, .11, TRIM, bottom=False)
    for y in (y0+.38, y1-.38):
        x = -17.0
        m.box(x, y, 0, .8, .8, YARD+.95, TRIM, bottom=False)
        m.column(x, y, YARD+.95, .33, EAVE-YARD-1.15, TRIM, 14 if m.detail else 8, .27, cap=False)
        m.box(x, y, EAVE-.2, .74, .74, .2, TRIM, bottom=False)


def gallery(m, wall):
    m.box(-14.45, -1.7, DECK-.3, 1.5, 21.8, .3, TRIM, top="b9b4aa")
    m.box(-14.5, 9.12, DECK, 1.35, .14, .98, WALL, bottom=False)
    for y in (8.95, -2.5, -5.8, -9.1, -12.4):
        n = 10 if m.detail else 5
        m.column(-15, y, YARD, .15, DECK-.3-YARD, TRIM, n, .13, cap=False)
        m.column(-15, y, DECK, .13, EAVE-DECK, TRIM, n, .11, cap=False)
        if m.detail:
            for z in (YARD, DECK-.42, EAVE-.12):
                m.box(-15, y, z, .4, .4, .12, TRIM, bottom=False)
    # Railing, one line of thin balusters along the whole front.
    m.box(-15.1, -1.7, DECK+1, .06, 21.6, .06, BLACK)
    m.box(-14.45, -12.5, DECK+1, 1.3, .06, .06, BLACK)
    if m.detail:
        m.box(-15.1, -1.7, DECK+.1, .04, 21.6, .04, BLACK)
        for i in range(109):
            y = 9.1-i*.2
            m.wire((-15.1, y, DECK+.1), (-15.1, y, DECK+1), .012, BLACK)
        for i in range(6):
            x = -14.9+i*.2
            m.wire((x, -12.5, DECK), (x, -12.5, DECK+1), .012, BLACK)

    def at(y):
        return 9.2-y
    for y in (7.9, .25, -4.1, -7.4, -10.7):
        shutters(m, wall, at(y), YARD+.06, 2.3, 0, .58)
    for y in (7.9, DOOR):
        shutters(m, wall, at(y), DECK+.04, 2.15, 0, .55)
    for y, lit in ((.25, 1), (-4.1, 0), (-7.4, 1), (-10.7, 0)):
        sash(m, wall, at(y), DECK+.12, .95, 2, lit)
        shutters(m, wall, at(y), DECK+.04, 2.15, .54, .46)
    # Timber double door in a white surround between two lanterns.
    s = at(DOOR)
    wall.panel(s, YARD, 2.5, 2.75, TRIM, .04)
    wall.panel(s, YARD, 1.9, 2.4, "573224", .08)
    for side in (-1, 1):
        wall.panel(s+side*.46, YARD+.62, .5, 1.5, LAMPLIT, .11)
        x, y = wall.xy(s+side*1.62, .2)
        m.box(x, y, YARD+1.75, .22, .22, .5, brass("4a4032"))
        m.light(x-.2, y, YARD+2.05, 3.4, "ffc27a", True)
        if m.detail:
            m.box(x, y, YARD+1.83, .24, .24, .32, window("8a6b3c"))
            m.column(x, y, YARD+2.25, .15, .22, BLACK, 4, .03)


def facades(m, walls):
    """Openings away from Nueces Street are estimated on an even bay."""
    north, east, south = walls[6], walls[5], walls[0]
    for wall, n, seed in ((north, 8, 1), (east, 5, 3), (south, 4, 5)):
        for floor, z in enumerate((1.15, 4.35)):
            for i in range(n):
                s = wall.length*(i+.5)/n
                sash(m, wall, s, z, 1.05, 1.6, (i*5+floor*3+seed) % 7 == 0)
    for wall in (north, east, south, walls[7], walls[11]):
        w = wall.length
        wall.box(w/2, 7.08, w, .16, .32, TRIM, .02)
        if m.detail and wall is not south and wall is not east:
            wall.box(w/2, EAVE, w, .1, .3, TRIM, .01)


def annex(m):
    m.prism(ANNEX, -.3, 7.85, WALL, "d2d1cb")
    # The taller screen hides plant from the court and the older roof.
    m.box(8.5, -7.8, 7.85, .2, 14.6, 1.25, FRIEZE, bottom=False)
    m.box(11.85, -.6, 7.3, 6.9, .2, 1.8, FRIEZE, bottom=False)
    walls = m.walls(ANNEX)
    for floor, z in enumerate((1.15, 4.6)):
        for i in range(4):
            sash(m, walls[3], 15.9*(i+.5)/4, z, 1.05, 1.6, (i+floor*2) % 5 == 1)
        for i in range(2):
            sash(m, walls[2], 5.4*(i+.5)/2, z, 1.05, 1.6, False)
    if m.detail:
        m.box(11.8, -8.4, 7.86, .07, 13.6, .04, "aeaea9", bottom=False)


def court(m):
    """Sloping roof over the former courtyard and its row of skylights."""
    x0, x1, y0, y1, z0, z1 = -1.5, 7.2, -16.0, 1.7, 4.66, 3.33
    m.quad((x0, y0, z0), (x1, y0, z1), (x1, y1, z1), (x0, y1, z0), "85857f")
    m.quad((x0, y0, -.3), (x1, y0, -.3), (x1, y0, z1), (x0, y0, z0), WALL)
    m.quad((x1, y0, -.3), (x1, y1, -.3), (x1, y1, z1), (x1, y0, z1), WALL)
    south = m.wall((x0, y0), (x1, y0))
    for i in range(3):
        sash(m, south, 1.6+i*2.7, .6, 1.5, 2.1, i == 1)
    for i, y in enumerate((.2, -3.6, -7.3, -11.1)):
        def z(x):
            return z0+(z1-z0)*(x-x0)/(x1-x0)
        ring = [(.65, y-.65), (1.95, y-.65), (1.95, y+.65), (.65, y+.65)]
        m.quad(*[(*p, z(p[0])+.12) for p in ring], LAMPLIT if i == 2 else PANE)
        if m.detail:
            for a, b in zip(ring, ring[1:]+ring[:1]):
                m.beam((*a, z(a[0])+.08), (*b, z(b[0])+.08), .08, "aeb0ad", 4)


def garden(m):
    """Lawns held by limestone planters either side of the brick walk."""
    for y0, y1 in ((5.8, 15.4), (-15.4, 2.0)):
        y, d = (y0+y1)/2, y1-y0
        m.box(-16.45, y, -.3, 5.5, d, .3+YARD-.03, STONE, top=turf("566a40"), bottom=False)
        m.box(-19.45, y, -.3, .5, d, .3+YARD+.26, STONE, bottom=False)
        m.box(-18.75, y, YARD-.05, .75, d-.5, .62, HEDGE, bottom=False)
    m.box(-16.45, 3.9, -.3, 5.5, 3.8, .3+YARD-.02, pavers("a2644f"), bottom=False)
    m.box(-19.45, 3.9, -.3, .5, 3.8, .3+YARD-.2, pavers("a2644f"), bottom=False)
    m.box(-16.0, -6.6, YARD-.05, .6, 11, .55, HEDGE, bottom=False)
    if not m.detail:
        return
    for y in (7.3, -.6):
        m.column(-16.3, y, YARD-.05, .27, .55, "b0684a", 10, .4)
        m.beam((-16.3, y, .95), (-16.3, y, 1.45), .035, "685440", 4)
        m.ellipsoid(-16.3, y, 1.75, .48, .48, .5, "557044", 8, 5)
    for y in (6.0, 1.6):
        m.box(-14.1, y, YARD+.38, .5, 1.35, .07, BLACK)
        m.box(-13.88, y, YARD+.45, .06, 1.35, .45, BLACK)
        for side in (-.58, .58):
            m.box(-14.1, y+side, YARD-.02, .45, .07, .62, BLACK, bottom=False)


def build(m):
    walls = m.walls(HOUSE)
    m.prism(HOUSE, -.3, 7.3, WALL, ROOF)
    front = FRONT+[(-13, -12.6), (-13, 9.2)]
    m.prism(front, EAVE, TOP, FRIEZE, ROOF)
    for wall in m.walls(FRONT)[:7]:
        bands(m, wall, wall.length/2, wall.length)
    portico(m)
    gallery(m, walls[9])
    facades(m, walls)
    annex(m)
    court(m)
    garden(m)
    # Small roof vents seen as isolated laser returns.
    for x, y in ((1.5, 8.3), (6, 8.7)):
        m.box(x, y, 7.3, .9, 1.1, .7, metal("aeb1af"), bottom=False)
