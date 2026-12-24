"""1936 United States Courthouse, now the Travis County Probate Courthouse · Austin, Texas.

Local axes follow the building. South, toward West Eighth Street, is -Y.
"""
from art import ashlar, brass, glass, metal, rectangle, warm

PLACE = dict(name='Travis County Probate Courthouse', at=[-97.7438743, 30.2707333],
             angle=-18.2, group='building', order=70, detail=64,
             view=[1, -3, 8, 19.35, 54, -28], anchor=[0, -13, 23.4],
             replace=[[0, 1.5, 4, 4]])

E, S, N = 25.05, -14.6, 6.9        # outside faces of the four-storey block
W0, W1, WELL = -9.7, 9.6, -2.1     # light well over the double-height courtroom
SILL, HEAD = 6.05, 15.75           # recessed upper window bays
DECK, TOP = 17.35, 18.65
BAYS = (8.9, 12.8, 16.7, 20.6)     # south wings, mirrored about the entrance
ENDS = (-6.15, -2.05, 2.05, 6.15)  # east and west elevations, about their middle
OPEN = 2.3                         # width of a recess
STOREYS = ((1.95, 2.6), (6.3, 2.55), (10.05, 2.15), (13.4, 2.15))

STONE = ashlar('e5d8c0')
TRIM = 'eee3ce'
SHADE = 'b9aa92'
GROOVE = '84725f'
ROOF = 'd9d6cd'
SPANDREL = metal('b3bdc7')
FRAME = 'cdd3d6'
GRANITE = 'aaa49e'
PANE = glass('465f69')
ROOM = warm('5c6c6b')


def shell(c, d=0.):
    """Outside plan. Corners are cut by c, exposed faces are set back by d."""
    c = max(c, .01)
    e, s, n = E-d, S+d, N-d
    return [(-e+c, s), (e-c, s), (e, s+c), (e, n-c), (e-c, n), (W1, n), (W1, WELL),
            (W0, WELL), (W0, n), (-e+c, n), (-e, n-c), (-e, s+c)]


def parapet(m, outer, inner, deck, top, *, roof=ROOF):
    """Coping and inner faces above a flat roof. The outer face exists already."""
    m.cap(outer, top, TRIM, holes=[inner[::-1]])
    m.sides(inner[::-1], deck, inner[::-1], top, STONE)
    m.cap(inner, deck, roof)


def occupied(face, bay, floor):
    return (face*5+bay*7+floor*11+bay*floor*3) % 13 in (0, 5)


def opening(m, w, s, z, height, lamp, *, width=2.08, out=.04):
    w.panel(s, z, width, height, ROOM if lamp else PANE, out)
    if m.detail:
        for x in (-width/2, -width*.23, width*.23, width/2):
            w.panel(s+x, z, .075, height, FRAME, out+.03)
        for v in (0, .56, 1):
            w.panel(s, z+v*height-(.035 if v else 0), width+.07, .07, FRAME, out+.035)


def elevation(m, w, bays, face, *, start=0., end=None, ground=True):
    """Tall recesses between flush piers. The wall w lies on the outer plane."""
    end = w.length if end is None else end
    limits = [start]+[v for s in bays for v in (s-OPEN/2, s+OPEN/2)]+[end]
    for j in range(0, len(limits), 2):
        a, b = limits[j:j+2]
        if b-a < .05:
            continue
        w.box((a+b)/2, SILL, b-a, .3, HEAD-SILL, STONE, -.15, top=False)
        if m.detail and j and j < len(limits)-2:
            for k in (-2, -1, 0, 1, 2):
                w.panel((a+b)/2+k*.21, SILL+.22, .07, HEAD-SILL-.34, SHADE, .025)
    for i, s in enumerate(bays):
        w.panel(s, SILL+.18, 2.12, HEAD-SILL-.3, SPANDREL, -.27)
        for floor, (z, h) in enumerate(STOREYS):
            if floor or ground:
                opening(m, w, s, z, h, occupied(face, i, floor), out=-.235 if floor else .04)
        if m.detail:
            for z in (9.05, 12.38):
                for x in (-.62, 0, .62):
                    w.panel(s+x, z+.16, .1, .55, '7f8b96', -.23)
            for x in (-.2, 0, .2):                     # abstract stone marker
                w.panel(s+x, 16.22, .12, .72-.6*abs(x), SHADE, .03)
            if ground:
                w.panel(s, 1.72, 2.4, .17, TRIM, .09)
                w.panel(s, .22, 1.05, .38, '4b4b49', .03)


def belts(m, w, a, b):
    """Fluted course over the ground floor and the incised roofline band."""
    s, length = (a+b)/2, b-a
    w.panel(s, 5.35, length, .43, 'd3c5ac', .03)
    if m.detail:
        for i in range(int(length/.44)):
            w.panel(a+.22+i*.44, 5.4, .12, .33, SHADE, .055)
        for z in (17.28, 17.52):
            w.panel(s, z, length-1, .12, GROOVE, .03)
    else:
        w.panel(s, 17.28, length-1, .36, 'b4a48d', .04)


def block(m):
    m.prism(shell(0), -2.2, SILL, STONE, TRIM)
    m.sides(shell(0, .3), SILL, shell(0, .3), HEAD, STONE)
    # Square corners become chamfers toward the roof.
    m.prism(shell(0), HEAD, 17.1, STONE, cap=False, roof=shell(.42), bottom=True)
    m.prism(shell(.42), 17.1, TOP, STONE, cap=False, roof=shell(.85))
    inner = [(-E+1.2, S+.5), (E-1.2, S+.5), (E-.5, S+1.2), (E-.5, N-1.2), (E-1.2, N-.5),
             (W1+.5, N-.5), (W1+.5, WELL-.5), (W0-.5, WELL-.5), (W0-.5, N-.5),
             (-E+1.2, N-.5), (-E+.5, N-1.2), (-E+.5, S+1.2)]
    parapet(m, shell(.85), inner, DECK, TOP)

    south = m.wall((-E, S), (E, S))
    elevation(m, south, [E-x for x in BAYS[::-1]], 0, end=E-6.5)
    elevation(m, south, [E+x for x in BAYS], 1, start=E+6.5)
    belts(m, south, 0, E-6.5)
    belts(m, south, E+6.5, 2*E)
    middle = (N-S)/2
    for face, w in ((2, m.wall((E, S), (E, N))), (3, m.wall((-E, N), (-E, S)))):
        elevation(m, w, [middle+x for x in ENDS], face, start=.3, end=w.length-.3)
        belts(m, w, 0, w.length)
    ne, nw = m.wall((E, N), (W1, N)), m.wall((W0, N), (-E, N))
    elevation(m, ne, [4.2, 8.1, 12.0], 4)
    elevation(m, nw, [4.0, 13.6], 5, ground=False)
    for w in (ne, nw):
        belts(m, w, 0, w.length)
    # Fourth-floor windows overlook the courtroom roof.
    for face, w, spots in ((6, m.wall((W1, WELL), (W0, WELL)), (2.4, 6.0, 9.65, 13.3, 16.9)),
                           (7, m.wall((W1, N), (W1, WELL)), (2.5, 6.4)),
                           (8, m.wall((W0, WELL), (W0, N)), (2.5,))):
        for i, s in enumerate(spots):
            opening(m, w, s, 14.35, 1.75, occupied(face, i, 3), width=1.8)


def entrance(m):
    front, half = -15.2, 2.5
    for sign in (-1, 1):
        ring = [(6.5, S), (2.5, S), (2.5, front), (6.15, front), (6.5, front+.35)]
        ring = [(sign*x, y) for x, y in ring]
        m.prism(ring if sign < 0 else ring[::-1], -2, 15.9, STONE, cap=False)

    def tower(c):
        return [(-6.5+c, front), (6.5-c, front), (6.5, front+c), (6.5, -7.1), (-6.5, -7.1),
                (-6.5, front+c)]
    m.prism(tower(.35), 15.9, 20.9, STONE, cap=False, bottom=True)
    m.prism(tower(.35), 20.9, 22.4, STONE, cap=False, roof=tower(.85))
    inner = [(-5.5, front+.5), (5.5, front+.5), (6, front+1), (6, -7.6), (-6, -7.6), (-6, front+1)]
    parapet(m, tower(.85), inner, 21.65, 22.4)
    m.box(-4.4, -12.1, 21.65, 1.5, 1.6, 1.2, metal('a9aea9'))
    m.box(-.5, -10.9, 21.65, 3.7, 2.1, .75, metal('b9bdb8'))

    w = m.wall((-6.5, front), (6.5, front))
    w.panel(6.5, 17.28, 4.6, .34, 'c9bba3', .03)
    for x in (1.85, 11.15):
        w.panel(x, 17.28, 2.7, .34, 'b4a48d', .03)
    # Plain stepped tablet stands in for the carved relief and lettering.
    for width, z, h in ((3.1, 17.75, .55), (2.2, 18.3, .9), (1.2, 19.2, 1.35)):
        w.box(6.5, z, width, .2, h, TRIM, .1)
    if m.detail:
        for i in range(24):
            w.panel(1.03+i*.476, 20.75, .2, .95, SHADE, .03)
        for x in (3.0, 3.42, 9.58, 10.0):
            w.panel(x, 1.2, .12, 14.5, SHADE, .03)

    # Metal and glass screen, set back between the stone piers.
    v = m.wall((-half, S-.06), (half, S-.06))
    v.panel(half, 1.1, 2*half, 14.8, SPANDREL, 0)
    for floor, z in enumerate((6.3, 10.05, 13.35)):
        for x, width in ((-1.55, .88), (0, 1.82), (1.55, .88)):
            lamp = floor == 0 or (floor == 1 and x == 0)
            v.panel(half+x, z, width, 2.15, ROOM if lamp else PANE, .05)
            if m.detail:
                v.panel(half+x, z+1.05, width, .07, FRAME, .08)
                for i in range(5):
                    v.panel(half+x+width*(i-2)*.21, z-1.3, .045, 1.05, '8c98a3', .04)
        if m.detail:
            v.panel(half, z, .07, 2.15, FRAME, .085)
    for x in (-2.12, -1.02, 1.02, 2.12):
        v.box(half+x, 1.1, .13, .16, 14.7, metal('d3dadd'), .08, top=False)
    for x in (-1.55, -.47, .47, 1.55):
        v.panel(half+x, 1.18, .82, 2.35, ROOM, .06)
        if m.detail:
            v.panel(half+x, 1.18, .82, .5, brass('6f5c43'), .09)
            v.panel(half+x, 2.2, .82, .09, brass('6f5c43'), .09)
    v.box(half, 3.72, 5.3, 1.35, .28, metal('8d8a85'), .65)
    if m.detail:
        for x in (-1.6, 1.6):
            m.light(x, -16.6, 3.5, 3.6, 'ffd49a')


def forecourt(m):
    """Granite steps, planters and the ramp beside the west wing."""
    m.box(0, -16.35, -1.5, 12.6, 2.3, 2.6, GRANITE)
    n = 7 if m.detail else 3
    for i in range(n):
        m.box(0, -17.5-2.8*(i+.5)/n, -1.5, 9.6, 2.8/n, 2.6-1.05*(i+1)/(n+1), GRANITE,
              top='bbb5ad')
    for x in (-5.65, 5.65):
        m.box(x, -19.2, -1.5, 1.5, 3.4, 2.3, GRANITE, top='c3bdb3')
    a, b, near, far = -23.0, -6.3, S-.02, S-1.5
    m.quad((a, far, .15), (b, far, 1.1), (b, near, 1.1), (a, near, .15), 'bdb7ac')
    m.quad((a, far, -1.5), (b, far, -1.5), (b, far, 1.5), (a, far, .55), 'cdc3b1')
    m.quad((b, far+.01, -1.5), (a, far+.01, -1.5), (a, far+.01, .55), (b, far+.01, 1.5), 'cdc3b1')
    if m.detail:
        for x in (-1.75, 1.75):
            m.rail([(x, -17.3, 2.0), (x, -20.2, .95)], .035, metal('c7ccce'), 4)
            for y, z in ((-17.3, 1.05), (-20.2, 0)):
                m.beam((x, y, z), (x, y, z+.95), .03, metal('c7ccce'), 4)


def courtroom(m):
    ring = [(-10.5, WELL-.8), (9.9, WELL-.8), (9.9, 11.1), (-10.5, 11.1)]
    inner = [(-10.05, WELL-.35), (9.45, WELL-.35), (9.45, 10.65), (-10.05, 10.65)]
    m.prism(ring, -2.2, 14.2, STONE, cap=False)
    parapet(m, ring, inner, 13.3, 14.2)
    w = m.wall((9.9, 11.1), (-10.5, 11.1))
    for i in range(5):
        s = 3.0+i*3.6
        w.panel(s, 6.15, 2.0, 5.7, ROOM if i == 3 else PANE, .05)
        if m.detail:
            for x in (-1, -.33, .33, 1):
                w.panel(s+x, 6.15, .08, 5.7, '77705f', .085)
            for z in (6.1, 8.0, 9.9, 11.8):
                w.panel(s, z, 2.08, .09, '77705f', .09)
            opening(m, w, s, 1.9, 2.0, i == 1)
    w.panel(10.2, 12.75, 20.2, .3, 'b4a48d', .03)
    # Limestone flue at the light well's northwest corner.
    m.box(-10.45, 6.95, 13.0, 1.9, 1.9, 9.4, STONE, top='6e6a63')
    m.box(-10.45, 6.95, 21.75, 2.02, 2.02, .3, TRIM, bottom=False)


def rear(m):
    # Low northwest wing and the narrow lift tower beside it.
    x, y, w, d = -19.4, 13.0, 11.6, 7.2
    ring, inner = rectangle(x, y, w, d), rectangle(x, y, w-.8, d-.8)
    m.prism(ring, -2.2, 6.0, STONE, cap=False)
    parapet(m, ring, inner, 5.5, 6.0)
    walls = m.walls(ring)
    for k, (wall, spots) in enumerate(((walls[1], (2.2, 5.0)), (walls[2], (2.4, 5.8, 9.2)),
                                        (walls[3], (2.2, 5.0)))):
        for i, s in enumerate(spots):
            opening(m, wall, s, 2.0, 2.0, k == 1 and i == 1, width=1.6)
    m.box(-20.0, 8.15, -2.2, 3.6, 2.7, 17.95, STONE, top=ROOF)
    # Covered parking behind the courtroom.
    ring = [(-12.6, 13.6), (-7, 13.6), (-7, 12.4), (10.8, 12.4), (10.8, 8), (24.5, 8),
            (24.5, 14.5), (20, 14.5), (20, 16.6), (13.1, 16.6), (13.1, 17.6), (-7, 17.6),
            (-7, 16.1), (-12.6, 16.1)]
    m.prism(ring, 4.15, 4.42, metal('c9c8c1'), cap='dad8d0', bottom=True)
    for px, py in ((-11.8, 14.8), (-6.2, 12.9), (-6.2, 17), (0, 12.9), (0, 17), (6.2, 12.9),
                   (6.2, 17), (12.3, 12.9), (12.3, 17), (19.3, 15.8), (18.2, 8.6), (23.8, 8.6),
                   (23.8, 13.8)):
        m.box(px, py, -.5, .2, .2, 4.65, '5d5c58', top=False, bottom=False)


def equipment(m):
    """Two plant groups seen on the 2022 roof. Heights are estimates."""
    grey, green = metal('a4aba6'), metal('8e9a96')
    for x, y, w, d in ((-17, 1.2, 8.2, 5.4), (15.8, -4.4, 7.4, 8.8)):
        m.box(x, y, DECK, w, d, .28, 'b7bbb4', bottom=False)
    for x, y, w, d, h in ((-18.6, 2.1, 4, 2.6, 1.25), (-14.8, 1.8, 2.4, 2.6, 1.05),
                          (-15.5, -.6, 3.6, 1.3, .8), (15.8, -2.1, 5.6, 2.8, 1.3),
                          (14.2, -6.4, 2.6, 3.1, 1.1), (17.6, -6.4, 2.6, 3.1, 1.1)):
        m.box(x, y, DECK+.28, w, d, h, green, bottom=False, top=grey)
        if m.detail:
            for sign in (-1, 1):
                m.column(x+sign*w*.24, y, DECK+.28+h, min(w*.18, d*.32), .16, '59625f', 10,
                         cap='454c4a')


def flags(m):
    pole = metal('d8dbda')
    x, y = -9.3, -18.9
    m.column(x, y, -.6, .085, 19., pole, 6, .05)
    m.ellipsoid(x, y, 18.45, .16, .16, .16, brass('c9a85b'), 6, 4)
    # Rooftop pole over the entrance, then a small striped flag at the lawn.
    m.column(0, -15.0, 20.4, .1, 7.1, pole, 6, .05)
    stripes = ('b43a42', 'f0ece2', 'b43a42', 'f0ece2', 'b43a42')
    for side in (0, 1):
        for i, tint in enumerate(stripes):
            z = 15.7+i*.32
            a, b = (x+.08, y), (x+2.7, y-.5)
            if side:
                a, b = b, a
            m.quad((*a, z), (*b, z), (*b, z+.32), (*a, z+.32), tint)
        a, b = (x+.08, y), (x+1.18, y-.21)
        d = .02 if side else -.02
        if side:
            a, b = b, a
        m.quad((a[0], a[1]+d, 16.34), (b[0], b[1]+d, 16.34), (b[0], b[1]+d, 17.3),
               (a[0], a[1]+d, 17.3), '38496f')


def build(m):
    block(m)
    entrance(m)
    forecourt(m)
    courtroom(m)
    rear(m)
    equipment(m)
    flags(m)
