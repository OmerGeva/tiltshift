"""Atlas Building, 602-606 Mission Street.

Local metres. +X runs northeast along Mission Street toward Second Street and
+Y runs northwest, into the block. Zero is the Mission Street sidewalk, 6.9 m
NAVD 88. Plan, window positions, sills and roof levels follow the laser survey.
Window heads, trim and storefront details are estimates. See source.json.
"""
from math import cos, pi
from art import brick, glass, metal, warm, window

X, Y = 6.9, 9.2                      # half width on Mission, half depth
COURT, COURT_Y = 2.42, 7.35          # half width and inner wall of the rear light court
SIDE, RAISED = 39.08, 39.65          # parapet, and its raised street corners
SILLS = [5.55, 9.4, 13.1, 16.65, 20.3, 23.85, 27.75, 31.4, 34.85]
RIDGE_Y, RIDGE = -2.3, 42.9
PH = (-6.05, 6.0, -7.35, 2.9)        # penthouse x0, x1, y0, y1

PLACE = dict(name='Atlas Building', at=[-122.4001936, 37.787979], angle=45.1,
             group='building', order=60, view=[0, 0, 20, 19.25, 55, -72], detail=52,
             replace=[[(-X, -Y), (X, -Y), (X, Y), (-X, Y)]])

PIER = 'e3ddd0'
TAN = 'd6c7ab'
CREAM = brick('d9d2c2')
TRIM = 'e9e4d8'
CAP = 'c9c5ba'
DECK = 'd3d3cf'
ROOF = 'dedcd6'
CHAR = '34363b'
AWNING = '24262b'
SASH = metal('66645d')
IRON = metal('d5d1c6')
PLANT = metal('b9bdbd')
PANES = [glass('3e4c55'), glass('4a5a64'), glass('34414a')]
BLIND = 'b9bcb5'

# Column centre and widest opening, measured from the left end of each wall.
FRONT = [(1.75, 1.4), (4.35, 1.75), (6.78, 1.4), (9.35, 1.75), (11.95, 1.4)]
EAST = [(5.1, 1.12), (8.3, 1.12), (10.95, 1.12), (13.7, 1.12), (16.4, 1.12)]
WEST = [(2.25, 1.12), (4.7, 1.12), (7.6, 1.12), (10.2, 1.12), (13.4, 1.12)]


def seed(*v):
    n = 23
    for q in v:
        n = (n*137+q*41+13) % 9973
    return n


def sash(m, w, side, floor, bay, s, z, width, h, back):
    """One double-hung window. Occupied rooms match at both detail levels."""
    n = seed(side, floor, bay)
    on = n % 100 < 19
    pane = (warm('e0b67c') if n % 2 else window('d6b98c')) if on else PANES[n % 3]
    w.panel(s, z, width, h, pane, back)
    if not on and n % 7 < 3:
        w.panel(s, z+h*.52, width-.14, h*.48, BLIND, back+.03)
    if m.detail:
        w.panel(s, z+h*.47, width, .09, SASH, back+.06)
        for q in (-1, 1):
            w.panel(s+q*(width/2-.04), z, .08, h, SASH, back+.05)


def punched(m, w, side, z0, z1, cols, rows, paint, deep, arch=0., fill=None):
    """A real wall with openings cut through to a recessed window plane.

    rows holds (floor, sill, head, width factor). fill colours the wall
    between windows, leaving the continuous strips in the main paint.
    """
    def face(a, b, lo, hi, tint):
        if b-a > .001 and hi-lo > .001:
            m.quad(w.pt(a, lo), w.pt(b, lo), w.pt(b, hi), w.pt(a, hi), tint)
    fill = fill or paint
    last = 0
    for bay, (s, cell) in enumerate(cols):
        a, b = s-cell/2, s+cell/2
        face(last, a, z0, z1, paint)
        last = b
        low = z0
        for floor, sill, head, k in rows:
            half = cell*k/2
            face(a, b, low, sill, fill)
            face(a, s-half, sill, head, fill)
            face(s+half, b, sill, head, fill)
            low = head
            sash(m, w, side, floor, bay, s, sill, 2*half, head-sill, -deep)
            if arch and m.detail:
                n = 6
                arc = [(s-half*cos(pi*i/n), head-arch*cos(pi*i/n)**2) for i in range(n+1)]
                for (p, u), (q, v) in zip(arc, arc[1:]):
                    m.quad(w.pt(p, u), w.pt(q, v), w.pt(q, head), w.pt(p, head), paint)
            if m.detail:
                p, q = s-half, s+half
                m.quad(w.pt(p, sill), w.pt(p, sill, -deep), w.pt(p, head, -deep), w.pt(p, head), paint)
                m.quad(w.pt(q, sill, -deep), w.pt(q, sill), w.pt(q, head), w.pt(q, head, -deep), paint)
                m.quad(w.pt(p, head, -deep), w.pt(q, head, -deep), w.pt(q, head), w.pt(p, head), CAP)
                w.box(s, sill-.1, 2*half+.2, deep+.1, .12, TRIM, (.1-deep)/2)
        face(a, b, low, z1, fill)
    face(last, w.length, z0, z1, paint)


def pier(m, w, a, b, z, top, out=.13):
    """Fluted tile pilaster."""
    w.box((a+b)/2, z, b-a, out, top-z, PIER, out/2)
    n = max(2, round((b-a)/.3))
    if m.detail:
        for i in range(n):
            c = a+(b-a)*(i+.5)/n
            w.box(c, z, (b-a)/n*.52, .06, top-z-.35, TRIM, out+.03)


def front(m, w):
    rows = []
    for i, z in enumerate(SILLS):
        rows.append((i+1, z, z+(2.15 if i < 6 else 1.95), .84 if i == 0 or i > 5 else 1.))
    punched(m, w, 0, 5.05, SIDE, FRONT, rows, PIER, .3, fill=TAN)
    # Tall fluted piers above the second floor, with short stepped feet below.
    for a, b in ((0, .98), (2.55, 3.38), (10.42, 11.25), (12.82, 13.8)):
        pier(m, w, a, b, 9.1, SIDE-.05)
        w.box((a+b)/2, 5.1, (b-a)*.45, .1, 3.1, TRIM, .05)
    for c in (5.65, 7.92):
        w.box(c, 9.1, .42, .07, SIDE-9.3, PIER, .035)
    w.box(6.9, 8.85, 13.86, .2, .25, TRIM, .1)
    # Raised corners of the parapet, each with a plain plaque.
    for c in (1.95, 11.85):
        w.box(c, 37.55, 1.0, .06, .12, TRIM, .03)
        if m.detail:
            w.box(c, 37.8, .42, .1, 1.35, TRIM, .05)
            w.box(c, 38.05, .22, .06, .8, TAN, .13)


def shops(m, w):
    """Dark ground floor: two blank awnings and a central office entrance."""
    m.quad(w.pt(0, -1.2, -.35), w.pt(13.8, -1.2, -.35), w.pt(13.8, 5.05, -.35), w.pt(0, 5.05, -.35), CHAR)
    for a, b in ((0, .75), (5.15, 5.75), (8.5, 9.0), (13.1, 13.8)):
        w.box((a+b)/2, -1.2, b-a, .42, 5.5, CHAR, -.14)
    w.box(6.9, 4.2, 13.8, .42, .9, CHAR, -.14)
    w.box(6.9, 4.95, 13.84, .5, .16, '4a4c52', -.1)
    for i, (a, b) in enumerate(((.75, 5.15), (9.0, 13.1))):
        w.box((a+b)/2, -1.2, b-a, .3, 1.75, CHAR, -.2)
        n = 3
        for j in range(n):
            c = a+(b-a)*(j+.5)/n
            on = (i, j) in ((0, 1), (1, 0))
            w.panel(c, .55, (b-a)/n-.12, 2.55, window('c99f68') if on else PANES[j % 3], -.3)
            if m.detail:
                w.box(a+(b-a)*j/n+.05, .55, .1, .12, 2.6, '54565b', -.24)
        # Awning: sloped top, short valance, closed ends.
        p, q, out = a-.05, b+.12, 1.3
        top, lip, hem = 4.3, 3.35, 3.02
        m.quad(w.pt(p, lip, out), w.pt(q, lip, out), w.pt(q, top, .08), w.pt(p, top, .08), AWNING)
        m.quad(w.pt(p, hem, out), w.pt(q, hem, out), w.pt(q, lip, out), w.pt(p, lip, out), AWNING)
        m.quad(w.pt(q, lip, out), w.pt(p, lip, out), w.pt(p, top-.02, .08), w.pt(q, top-.02, .08), '1b1c20')
        m.tri(w.pt(p, lip, .08), w.pt(p, lip, out), w.pt(p, top, .08), AWNING)
        m.tri(w.pt(q, lip, out), w.pt(q, lip, .08), w.pt(q, top, .08), AWNING)
    # Doorway with a pale frame and an unlettered panel above.
    w.box(7.12, -1.2, 2.75, .25, 1.3, '77777a', -.2)
    w.panel(7.12, .1, 1.9, 3.0, glass('30373b'), -.3)
    w.panel(7.12, 2.45, 1.7, .55, warm('e8c088'), -.27)
    for c in (6.05, 8.2):
        w.box(c, -1.2, .22, .3, 4.45, 'b8bac0', 0)
    w.box(7.12, 3.1, 2.4, .34, .2, 'b8bac0', 0)
    w.box(7.12, 3.4, 1.6, .14, .72, metal('6d6757'), .1)
    if m.detail:
        w.panel(7.12, 3.5, 1.36, .52, '3b3a36', .19)
        w.box(7.12, .1, .07, .08, 2.35, '8a8c90', -.27)


def escape(m, w):
    """Painted iron fire escape. Landing levels and reach were measured."""
    a, b, out = 5.3, 8.45, 1.05
    floors = [5.1, 9.0, 12.65, 16.3, 19.85, 23.4, 27.3, 31.05, 34.35]
    for z in floors:
        w.box((a+b)/2, z, b-a, out-.05, .09, IRON, out/2+.1)
        if m.detail:
            for h in (.45, .92):
                w.box((a+b)/2, z+h, b-a, .05, .05, IRON, out+.1)
                for c in (a, b):
                    w.box(c, z+h, .05, out, .05, IRON, out/2+.08)
            for i in range(19):
                w.box(a+(b-a)*i/18, z+.09, .035, .035, .85, IRON, out+.1)
            for c in (a, b):
                for i in range(4):
                    w.box(c, z+.09, .035, .035, .85, IRON, .25+i*.25)
                m.beam(w.pt(c, z, out), w.pt(c, z-.75, .05), .035, IRON, 3)
        else:
            w.panel((a+b)/2, z+.86, b-a, .1, IRON, out+.1)
            w.panel((a+b)/2, z+.4, b-a, .07, IRON, out+.1)
    # Stairs lean the same way on every floor.
    for z, y in zip(floors, floors[1:]):
        for off in (.5, .98) if m.detail else (.75,):
            m.beam(w.pt(6.1, z+.09, off), w.pt(7.6, y+.05, off), .05 if m.detail else .09, IRON, 4 if m.detail else 3)
        if m.detail:
            n = 11
            for i in range(1, n):
                t = i/n
                w.box(6.1+1.5*t, z+(y-z)*t, .2, .48, .035, IRON, .74)
    # Last ladder and the railed landing at the parapet.
    for c in (7.0, 7.45):
        m.beam(w.pt(c, 34.45, .85), w.pt(c+.25, 39.1, .85), .045 if m.detail else .06, IRON, 3)
    if m.detail:
        for i in range(1, 13):
            t = i/13
            w.box(7.225+.25*t, 34.45+4.65*t, .45, .04, .04, IRON, .85)
    w.box(7.75, 39.06, 1.4, 1.1, .08, IRON, .5)
    for c in (7.08, 8.42):
        for q in (.02, 1.02):
            w.box(c, 39.1, .06, .06, 1.05, IRON, q)
        w.box(c, 40.1, .06, 1.05, .06, IRON, .52)
    w.box(7.75, 40.1, 1.4, .06, .06, IRON, 1.02)
    # Drainpipe beside the landings.
    m.beam(w.pt(8.62, 5.1, .16), w.pt(8.62, 38.6, .16), .1, PIER, 6 if m.detail else 3)


def shell(m):
    south = m.wall((-X, -Y), (X, -Y))
    east = m.wall((X, -Y), (X, Y))
    west = m.wall((-X, Y), (-X, -Y))
    front(m, south)
    shops(m, south)
    escape(m, south)
    side = [(i+1, z+.1, z+2.15, 1.) for i, z in enumerate(SILLS)]
    punched(m, east, 1, -1.2, SIDE, EAST, side[1:], CREAM, .2, .22)
    punched(m, west, 2, -1.2, SIDE, WEST, side[5:], CREAM, .2, .22)
    # Tile wraps round the Second Street side in two fluted bands.
    pier(m, east, 0, 1.15, 5.1, RAISED-.05, .07)
    east.box(1.8, 9.1, 1.3, .03, RAISED-9.15, TAN, .015)
    pier(m, east, 2.45, 3.6, 9.1, RAISED-.05, .07)
    if m.detail:
        east.box(1.8, 37.6, .45, .08, 1.35, TRIM, .06)
        east.box(1.8, 37.85, .22, .05, .8, TAN, .12)
    # Two rear wings around the light court.
    for i, (a, b) in enumerate(((X, COURT), (-COURT, -X))):
        punched(m, m.wall((a, Y), (b, Y)), 3+i, -1.2, SIDE, [(2.24, 1.2)], side, CREAM, .2, .2)
    punched(m, m.wall((COURT, COURT_Y), (-COURT, COURT_Y)), 5, -1.2, SIDE,
            [(1.35, 1.0), (3.5, 1.0)], side, CREAM, .2, .2)
    for a, b in (((COURT, Y), (COURT, COURT_Y)), ((-COURT, COURT_Y), (-COURT, Y))):
        m.quad((*a, -1.2), (*b, -1.2), (*b, SIDE), (*a, SIDE), CREAM)
    m.quad((-COURT, COURT_Y, .05), (COURT, COURT_Y, .05), (COURT, Y, .05), (-COURT, Y, .05), '8b8c8a')


def roof(m):
    t = .38
    outer = [(-X, -Y), (X, -Y), (X, Y), (COURT, Y), (COURT, COURT_Y), (-COURT, COURT_Y), (-COURT, Y), (-X, Y)]
    inner = [(-X+t, -Y+t), (X-t, -Y+t), (X-t, Y-t), (COURT+t, Y-t), (COURT+t, COURT_Y-t),
             (-COURT-t, COURT_Y-t), (-COURT-t, Y-t), (-X+t, Y-t)]
    m.cap(outer, SIDE, CAP, [inner[::-1]])

    def deck(x, y):
        return 38.42-(y+8.8)*.052 if y < 7 else 37.6
    # Roof falls gently from the street to the rear.
    path = inner[::-1]
    for a, b in zip(path, path[1:]+path[:1]):
        m.quad((*a, 37.5), (*b, 37.5), (*b, SIDE), (*a, SIDE), CREAM)
    x0, x1 = -X+t, X-t
    for a, b, p, q in ((-Y+t, COURT_Y-t, x0, x1), (COURT_Y-t, Y-t, x0, -COURT-t), (COURT_Y-t, Y-t, COURT+t, x1)):
        m.quad((p, a, deck(p, a)), (q, a, deck(q, a)), (q, b, 37.6), (p, b, 37.6), DECK)

    # Raised parapet at both street corners, turning along the side walls.
    for q in (-1, 1):
        ring = [(q*3.0, -Y), (q*X, -Y), (q*X, -5.6), (q*(X-t), -5.6), (q*(X-t), -Y+t), (q*3.0, -Y+t)]
        m.prism(ring if q > 0 else ring[::-1], SIDE, RAISED, PIER, CAP)

    # Penthouse, a shallow gable running from side wall to side wall.
    a, b, c, d = PH
    lo, hi = 41.65, 41.2
    for q, x in ((1, b), (-1, a)):
        ring = [(x, c, 37.5), (x, d, 37.5), (x, d, hi), (x, RIDGE_Y, RIDGE), (x, c, lo)]
        for i in (1, 2, 3):
            tri = (ring[0], ring[i], ring[i+1])
            m.tri(*(tri if q > 0 else tri[::-1]), PIER)
    m.quad((a, c, 37.5), (b, c, 37.5), (b, c, lo), (a, c, lo), PIER)
    m.quad((b, d, 37.5), (a, d, 37.5), (a, d, hi), (b, d, hi), PIER)
    m.quad((a, c, lo), (b, c, lo), (b, RIDGE_Y, RIDGE), (a, RIDGE_Y, RIDGE), ROOF)
    m.quad((a, RIDGE_Y, RIDGE), (b, RIDGE_Y, RIDGE), (b, d, hi), (a, d, hi), ROOF)
    gable, back = m.wall((b, c), (b, d)), m.wall((a, d), (a, c))
    street = m.wall((a, c), (b, c))
    for w, s, width, z, h, on in ((gable, 2.6, 1.1, 39.7, 1.35, False), (gable, 6.7, 2.0, 39.7, 1.1, True),
                                  (back, 3.4, 1.4, 39.7, 1.2, False), (street, 2.2, 2.2, 39.0, 2.0, True),
                                  (street, 6.0, 2.2, 39.0, 2.0, False), (street, 9.8, 2.2, 39.0, 2.0, False)):
        w.panel(s, z, width, h, window('d9b67f') if on else PANES[1], .04)
        if m.detail:
            w.panel(s, z, .08, h, TRIM, .07)
            w.panel(s, z+h, width+.16, .1, TRIM, .06)
            w.panel(s, z-.08, width+.16, .08, TRIM, .06)
    if m.detail:
        # Thin metal edges on the gable ends.
        for x in (a, b):
            m.beam((x, c, lo+.02), (x, RIDGE_Y, RIDGE+.02), .06, CAP, 4)
            m.beam((x, RIDGE_Y, RIDGE+.02), (x, d, hi+.02), .06, CAP, 4)

    # Little fins tie the penthouse to the side parapets.
    for q in (-1, 1):
        for y in (-6.7, -2.9, .7):
            m.box(q*6.28, y, 37.6, .5, .22, 2.5, PIER, bottom=False)

    # Flue near the ridge.
    m.column(-.27, -2.6, 42.7, .14, 1.55, PLANT, 8 if m.detail else 5, cap=False)
    m.column(-.27, -2.6, 44.1, .36, .75, PLANT, 12 if m.detail else 6)
    m.column(-.27, -2.6, 44.85, .4, .4, PLANT, 12 if m.detail else 6, upper=.08)

    # Stair and lift house, the lower room beside it, and the sunken rear deck.
    ring = [(-2.8, 2.9), (2.7, 2.9), (2.7, 7.25), (-2.8, 7.25)]
    m.prism(ring, 37.5, 40.95, PIER, cap=False)
    m.prism(ring, 40.95, 41.6, ROOF, roof=[(-1.4, 4.1), (1.35, 4.1), (1.35, 6.2), (-1.4, 6.2)])
    m.box(-.08, 5.32, 41.5, 1.35, 1.35, 1.15, PLANT, bottom=False)
    m.box(-4.52, 5.65, 37.5, 3.05, 5.4, 3.08, PIER, top=ROOF, bottom=False)
    m.box(4.6, 4.35, 37.5, 3.8, .2, 1.8, PIER, bottom=False)
    m.box(-2.5, 6.5, 40.6, .8, .8, .95, PLANT, bottom=False)
    if m.detail:
        w = m.wall((2.7, 2.9), (2.7, 7.25))
        w.panel(2.6, 37.75, .95, 2.05, metal('8f9493'), .04)
        for z in (41.75, 41.95, 42.15, 42.35):
            m.box(-.08, 5.32, z, 1.41, 1.41, .06, '8f9696', bottom=False)
        m.box(4.9, 6.6, 37.6, 1.5, .9, .75, PLANT, bottom=False)
        m.column(4.6, 6.6, 38.35, .3, .06, '7c8284', 10)
        m.column(5.2, 6.6, 38.35, .3, .06, '7c8284', 10)


def build(m):
    shell(m)
    roof(m)
