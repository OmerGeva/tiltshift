"""William Westerfeld House. Local measurements in metres. See source.json.

+X runs downhill along Scott Street (roughly north), +Y faces Scott
Street (west). Zero is the ground at the middle of the house, about 69 m NAVD88.
"""
from math import cos, pi, sin

from art import brick, glass, leaf, metal, rectangle, shingle, window

PLACE = {'name': 'William Westerfeld House',
 'at': [-122.43640886, 37.77734353],
 'angle': 97.866,
 'group': 'attraction',
 'order': 41,
 'view': [-2, 0, 12.5, 19.75, 57, 48],
 'detail': 54,
 'replace': [[[8.57, 4.69], [8.55, 5.65], [0.86, 5.47], [0.84, 6.43], [-3.57, 6.36], [-3.55, 5.34],
              [-13.13, 5.14], [-13.1, 3.99], [-14.1, 3.97], [-13.63, -3.87], [-9.71, -5.87],
              [-5.0, -5.72], [-4.95, -6.43], [14.1, -6.43], [13.86, 4.62]]]}

SIDING, TRIM, DARK = '949173', 'bb8a66', '5b5444'
OCHRE, PLUM, STUCCO = 'dcb673', '5c5266', '9c9482'
ROOF, RED = shingle('80706a'), shingle('96584f')
PANE, LAMP = glass('5f7280'), window('74838c')

# Survey plan, walls inside the eaves. The front corner by the porch steps in.
WALLS = [(-12.4, -3.9), (-9.2, -3.9), (-9.2, -5.2), (-4.4, -5.2),
         (-4.4, -5.75), (8.2, -5.75), (8.2, 4.5), (-12.4, 4.5)]
EAVES = [(-13.1, -4.6), (-9.9, -4.6), (-9.9, -5.85), (-5.1, -5.85),
         (-5.1, -6.4), (8.9, -6.4), (8.9, 5.2), (-13.1, 5.2)]
RIDGE = [(-8.9, -1.5), (-7.4, -1.5), (-7.4, -1.7), (-4.4, -1.7),
         (-4.4, -1.8), (4.6, -1.8), (4.6, -.5), (-8.9, -.5)]
BASE, SECOND, FRIEZE, EAVE = 3.7, 8.1, 11.8, 14.4
FLOORS = ((4.55, 2.95), (8.95, 2.55))


def sash(m, w, s, z, width, h, out=0, on=False, arch=False, hood=False):
    """One framed double-hung window."""
    if m.detail:
        (w.arch if arch else w.panel)(s, z-.14, width+.34, h+.32, TRIM, out+.05)
        (w.arch if arch else w.panel)(s, z, width, h, LAMP if on else PANE, out+.1)
        w.box(s, z+h*.5, width, .06, .07, DARK, out+.12)
        w.box(s, z-.24, width+.5, .28, .13, TRIM, out+.1)
        if hood:
            w.box(s, z+h+.22, width+.7, .42, .16, TRIM, out+.16)
            m.tri(w.pt(s-width/2-.3, z+h+.38, out+.3), w.pt(s+width/2+.3, z+h+.38, out+.3),
                  w.pt(s, z+h+.8, out+.3), TRIM)
    else:
        w.panel(s, z, width, h, LAMP if on else PANE, out+.1)


def finial(m, x, y, z, h):
    m.column(x, y, z, .15, h*.45, TRIM, 6, .08)
    if m.detail:
        m.column(x, y, z+h*.45, .16, .16, OCHRE, 6)
        for a, b in (((-.24, 0), (.24, 0)), ((0, -.24), (0, .24))):
            m.beam((x+a[0], y+a[1], z+h*.8), (x+b[0], y+b[1], z+h*.8), .025, DARK, 3)
    m.column(x, y, z+h*.45, .05, h*.55, DARK, 4, .02)


def gable(m, w, s, half, z, rise, out, back, clip=0, paint=ROOF):
    """A roof running back from a facade. Clip leaves a small front hip."""
    def p(ds, dz, o):
        return w.pt(s+ds, z+dz, o)
    c, cz = half*clip, rise*(1-clip)
    l, r, lb, rb = p(-half, 0, out), p(half, 0, out), p(-half, 0, back), p(half, 0, back)
    lt, rt, top, end = p(-c, cz, out), p(c, cz, out), p(0, rise, out-c), p(0, rise, back)
    for tri in ((lb, l, lt), (lb, lt, top), (lb, top, end), (r, rb, end), (r, end, top), (r, top, rt)):
        m.tri(*tri, paint)
    if clip:
        m.tri(lt, rt, top, paint)
    f = out-.22
    face = [p(-half, 0, f), p(half, 0, f), p(c, cz, f), p(-c, cz, f)]
    m.quad(*face, SIDING)
    # Underside, so an overhang never looks hollow from the street.
    m.quad(lb, rb, r, l, DARK)
    for a, b in ((l, lt), (rt, r)) + (((lt, rt),) if clip else ()):
        m.beam(a, b, .13, TRIM, 4)


def bay(m, w, s, width, foot, lit, low):
    """Two stacked window bays and the clipped dormer that crowns them."""
    d = 1.0
    w.box(s, foot, width, d, EAVE+.2-foot, SIDING, d/2)
    front = w.model.wall(w.xy(s-width/2, d), w.xy(s+width/2, d))
    left = w.model.wall(w.xy(s-width/2, 0), w.xy(s-width/2, d))
    right = w.model.wall(w.xy(s+width/2, d), w.xy(s+width/2, 0))
    step = (width-.5)/3
    for k, (z, h) in enumerate(FLOORS):
        for i in range(3):
            sash(m, front, .25+step*(i+.5), z, step*.66, h, on=(k, i) in lit, arch=not k)
        for side in (left, right):
            sash(m, side, .5, z, .56, h, arch=not k)
    for z, h, over in ((BASE-.1, .4, .3), (SECOND-.35, .5, .5), (FRIEZE-.1, .42, .6)):
        w.box(s, z, width+over, d+over/2, h, TRIM, (d+over/2)/2)
    if m.detail:
        for x in (0.09, .25+step, .25+2*step, width-.09):
            front.box(x, BASE+.3, .17, .2, FRIEZE-BASE-.4, TRIM, .1)
        # Small panelled aprons and a pediment on each stage.
        for z in (BASE+.35, SECOND+.2):
            for i in range(3):
                front.panel(.25+step*(i+.5), z, step*.6, .26, PLUM, .08)
        z = SECOND+.15
        m.tri(front.pt(width/2-.75, z, .42), front.pt(width/2+.75, z, .42),
              front.pt(width/2, z+.5, .42), OCHRE)
        for x in (.2, width-.2):
            front.box(x, FRIEZE+.35, .36, .4, 2.2, TRIM, .12)
        for x in (.72, width-.72):
            front.panel(x, 12.75, .52, 1.05, TRIM, .05)
            front.panel(x, 12.85, .34, .85, PANE, .1)
    # The attic window rises into the dormer face under a round head.
    gable(m, w, s, width/2+.55, EAVE+.2, 1.85, d+.7, -3.0, .42)
    face = d+.5
    if m.detail:
        w.arch(s, 12.55, 1.7, 3.0, TRIM, face+.02)
        w.arch(s, 12.55, 1.25, 2.72, OCHRE, face+.07)
        w.arch(s, 12.6, .95, 2.45, LAMP if low else PANE, face+.12)
        for x in (-1, 1):
            w.box(s+x*.78, 12.2, .22, .62, 2.3, TRIM, d+.25)
    else:
        w.panel(s, 12.6, .95, 2.3, LAMP if low else PANE, face+.06)
    x, y = w.xy(s, d+.7-(width/2+.55)*.42)
    finial(m, x, y, EAVE+1.95, 2.3)


def tower(m):
    x, y, r = -5.2, -2.85, 2.35
    m.box(x, y, 15, 2*r, 2*r, 6, SIDING, bottom=False)
    walls = m.walls(rectangle(x, y, 2*r, 2*r))
    if m.detail:
        for a in (-1, 1):
            for b in (-1, 1):
                m.box(x+a*(r-.1), y+b*(r-.1), 15.6, .4, .4, 5.4, TRIM)
    m.box(x, y, 17.55, 2*r+.24, 2*r+.24, .2, TRIM)
    for k, w in enumerate(walls):
        for i, s in enumerate((r-.68, r+.68)):
            sash(m, w, s, 18.05, .98, 1.95, on=(k, i) in ((3, 0), (2, 1)))
        w.panel(r, 20.3, 2*r-.5, .62, PLUM, .07)
        if m.detail:
            w.box(r, 20.16, 2*r+.1, .2, .12, TRIM, .05)
            for i in range(9):
                w.box(.4+i*(2*r-.8)/8, 20.3, .13, .2, .7, TRIM, .1)
            for s in (.12, 2*r-.12):
                w.box(s, 20.2, .24, .7, .75, TRIM, .35)
        # Pediment with a sunburst in front of the pent roof.
        gable(m, w, r, 1.25, 21.05, 1.45, 1.0, -.6)
        if m.detail:
            for i in range(7):
                a, b = (w.pt(r+.72*c, 21.18+.72*q, .83) for c, q in RAYS[i])
                m.tri(w.pt(r, 21.18, .83), a, b, OCHRE if i % 2 == 0 else 'efd694')
        finial(m, *w.xy(r, .9), 22.4, 2.3)
    m.box(x, y, 20.95, 6.2, 6.2, .2, TRIM)
    m.prism(rectangle(x, y, 6.2, 6.2), 21.15, 21.75, ROOF, False, rectangle(x, y, 4.9, 4.9))
    m.box(x, y, 21.7, 5.0, 5.0, .25, TRIM, bottom=False)
    for z, top, a, b, paint in ((21.95, 23.1, 4.75, 3.62, ROOF), (23.1, 23.6, 3.62, 3.13, RED),
                               (23.6, 25.3, 3.13, 1.45, ROOF)):
        m.prism(rectangle(x, y, a, a), z, top, paint, False, rectangle(x, y, b, b))
    m.box(x, y, 25.25, 1.75, 1.75, .22, TRIM)
    m.prism(rectangle(x, y, 1.4, 1.4), 25.47, 26.2, DARK, None, rectangle(x, y, .5, .5))
    finial(m, x, y, 26.2, 2.75)


RAYS = [tuple((cos(t), sin(t)) for t in (i*pi/7, (i+1)*pi/7)) for i in range(7)]


def build(m):
    m.prism(WALLS, -4, 1.2, STUCCO, False)
    m.prism(WALLS, 1.2, EAVE, SIDING, False)
    walls = m.walls(WALLS)
    east, north, west, south = walls[4], walls[5], walls[6], walls[7]

    # Belt courses divide the high basement, two main floors and the attic.
    for z, h, grow, paint in ((BASE-.1, .24, .1, TRIM), (SECOND-.2, .28, .1, TRIM),
                              (FRIEZE, .7, .05, OCHRE), (FRIEZE+.7, .16, .14, TRIM)):
        for w in walls:
            w.box(w.length/2, z, w.length+2*grow, .12+grow, h, paint, grow/2)
    for w, sticks in ((west, (.15, 6.2, 12.4, 15.2, 17.7, 20.45)), (south, (.15, 5.45, 8.25)),
                      (north, (.15, 5.6, 10.1)), (east, (3.4, 8.8, 12.45))):
        for s in sticks:
            w.box(s, 1.2, .3, .2, FRIEZE-1.2, TRIM, .06)
    # Attic lights sit within the bracketed fascia.
    for w, n, skip in ((west, 10, (3, 4, 5)), (south, 4, (0, 1, 2)), (north, 5, (3, 4)), (east, 5, ())):
        for i in range(n):
            s = w.length*(i+.5)/n
            if i not in skip:
                if m.detail:
                    w.panel(s, 12.72, w.length/n*.76, 1.2, TRIM, .06)
                w.panel(s, 12.86, w.length/n*.62, .92, LAMP if w is west and i == 8 else PLUM, .11)
            if m.detail:
                w.box(w.length*i/n+.12, 13.35, .2, .55, 1.05, TRIM, .28)

    # Bracketed pent roof, then the low hip rising inside it.
    m.prism(EAVES, EAVE, EAVE+.24, TRIM, False, bottom=True)
    m.prism(EAVES, EAVE+.24, 15.15, ROOF, False, WALLS)
    m.prism(WALLS, 15.15, 15.45, TRIM, False)
    m.prism(WALLS, 15.45, 17.35, ROOF, None, RIDGE)

    bay(m, south, 3.1, 3.9, -1, {(0, 1), (1, 2)}, False)
    bay(m, west, 9.5, 3.8, BASE-.3, {(0, 0), (0, 1)}, True)
    bay(m, north, 8.1, 3.4, BASE-.3, {(1, 1)}, False)
    # The early addition on the garden side, under a plain cross gable.
    east.box(3.9, 1, 4.7, .6, EAVE-1, SIDING, .3)
    gable(m, east, 3.9, 2.7, EAVE+.2, 1.75, .92, -3.0, .4)

    for s, floor, on in ((3.7, 0, 0), (3.7, 1, 1), (13.0, 1, 0), (14.5, 1, 0)):
        z, h = FLOORS[floor]
        sash(m, west, s, z, .85, h, on=on, arch=floor and s > 9, hood=True)
    for s, w in ((3.7, 1), (9.5, 1.7), (13.4, 1)):
        sash(m, west, s, 1.35, w, 1.75)
    for z, h in FLOORS:
        for s in (1.6, 4.0):
            sash(m, north, s, z, .9, h, on=z > 5 and s < 2, hood=True)
        sash(m, east, 10.8, z, .9, h)
    sash(m, south, 7.0, FLOORS[1][0]+.35, .9, 2.2, hood=True)

    # Entry portico with a balustraded balcony, and stairs toward Fulton Street.
    m.box(-13.3, -2.45, -1, 1.8, 2.9, BASE+1, STUCCO, bottom=False)
    south.panel(6.95, BASE+.1, 1.7, 3.3, TRIM, .06)
    south.panel(6.95, BASE+.1, 1.25, 2.95, metal('5a3a2c'), .12)
    m.box(-13.3, -2.45, 8.0, 1.95, 3.1, .42, TRIM)
    for y in (-3.7, -1.2):
        m.column(-14.0, y, BASE, .17, 4.3, TRIM, 8 if m.detail else 5)
        if m.detail:
            m.box(-14.0, y, 7.55, .5, .5, .45, OCHRE)
            m.box(-14.0, y, BASE, .46, .46, .5, TRIM)
            m.box(-14.05, y, 8.42, .3, .3, 1.15, TRIM)
    if m.detail:
        m.box(-14.05, -2.45, 9.2, .14, 2.5, .12, TRIM)
        for y in (-3.8, -1.1):
            m.box(-13.25, y, 9.2, 1.6, .14, .12, TRIM)
        for i in range(8):
            m.box(-14.05, -3.4+i*.27, 8.42, .1, .1, .8, TRIM)
    n = 9 if m.detail else 3
    for i in range(n):
        m.box(-14.2-2.4*(i+.5)/n, -2.45, -1, 2.4/n, 1.9, BASE+1-2.1*(i+.6)/n, STUCCO, bottom=False)
    for y in (-3.55, -1.35):
        m.beam((-14.2, y, BASE+.85), (-16.6, y, 2.45), .07, DARK, 4)
        m.box(-16.6, y, 0, .3, .3, 2.6, TRIM)
    # Planted front yard behind its low bulkhead.
    m.box(-14.35, 1.75, -1, 1.9, 5.1, 3.1, STUCCO, top='7f9a63', bottom=False)
    m.box(-14.85, 1.75, 2.1, .8, 4.9, 1.0, leaf('5d7d49'), bottom=False)

    # The one-storey rear garage steps down the hill. Its roof is a deck.
    m.box(11.15, -.9, -4, 5.9, 10.9, 6.35, STUCCO, top='a59a88', bottom=False)
    garage = m.wall((14.1, 4.55), (8.2, 4.55))
    garage.panel(2.9, -2.1, 3.5, 3.8, TRIM, .06)
    garage.panel(2.9, -2.1, 3.1, 3.55, DARK, .12)
    garage.box(2.95, 2.1, 5.9, .24, .25, TRIM, .02)
    m.box(9.2, -4.4, 2.3, 2.0, 2.5, 5.4, SIDING, top=ROOF)
    if m.detail:
        rail = [(8.4, 4.4), (13.95, 4.4), (13.95, -6.2)]
        for a, b in zip(rail, rail[1:]):
            m.beam((*a, 3.3), (*b, 3.3), .05, DARK, 4)
            k = 6 if a[1] == b[1] else 10
            for i in range(k+1):
                px, py = (p+(q-p)*i/k for p, q in zip(a, b))
                m.box(px, py, 2.35, .07, .07, .95, DARK, bottom=False)

    for x, y, top in ((-8.9, 3.6, 17.5), (1.1, 1.9, 18.0), (5.2, -.2, 17.9)):
        m.box(x, y, 15.4, 1.35, .8, top-15.4, brick('a5604c'), bottom=False)
        if m.detail:
            m.box(x, y, top-.25, 1.6, 1.05, .2, brick('8d5344'))
    tower(m)
