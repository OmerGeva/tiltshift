"""601 Montgomery Street. Local measurements in metres. See source.json."""
from art import edges, glass, metal, window

PLACE = {'name': '601 Montgomery Street',
 'at': [-122.4035254, 37.7948453],
 'angle': 9.06,
 'group': 'building',
 'view': [0, 0, 40, 17.95, 56, -68],
 'detail': 54,
 'replace': [[[18.84, -16.47], [20.08, -15.05], [20.08, 15.43], [18.74, 16.56], [-18.53, 16.52],
              [-20.18, 15.07], [-20.05, -15.23], [-18.63, -16.47]]]}

# Half dimensions, corner cut and storey rhythm. Montgomery Street lies to +X.
W, D, CUT = 20.05, 16.5, 1.65
FLOOR, BASE, ROWS = 3.97, 8.2, 17
ROOF, LIP = 76.6, 77.8
BAYS = {'s': 10, 'e': 8, 'n': 10, 'w': 8}
WEST_HIDDEN = 15.2  # The neighbour covers the lower west wall.


def plan(out=0.0):
    """Outline with cut corners. The cut keeps its length as walls step out."""
    w, d, c = W+out, D+out, CUT+out*.586
    return [(-w+c, -d), (w-c, -d), (w, -d+c), (w, d-c), (w-c, d), (-w+c, d), (-w, d-c), (-w, -d+c)]


def lit_room(side, floor, bay):
    """The same occupied rooms at both detail levels."""
    n = (floor*37 + bay*61 + 'senw'.index(side)*29 + floor*bay*7) % 47
    return n in (3, 11, 19, 30, 41) or (n == 24 and floor % 3 == 0)


def facade(m, stone, pale, dark, rooms):
    def band(z, a, top, b, paint):
        m.sides(plan(a), z, plan(b), top, paint)

    band(BASE-.75, .2, BASE, .2, stone)
    for f in range(ROWS):
        z = BASE + f*FLOOR
        band(z, .2, z+1.3, -.3, pale)            # sloping sill
        band(z+1.3, -.3, z+3.2, -.3, dark)       # recessed glazing
        if m.detail:
            band(z+3.2, -.3, z+3.2, .14, stone)  # window head
        band(z+3.2, .14 if m.detail else -.3, z+FLOOR, .2, stone)
    top = BASE + ROWS*FLOOR
    band(top, .2, LIP, .2, stone)

    walls = m.walls(plan())
    for side, w in zip('senw', walls[::2]):
        n = BAYS[side]
        step = w.length/n
        low = WEST_HIDDEN if side == 'w' else BASE
        for j in range(1, n):
            s = j*step
            # Three faces of a continuous rib. Its back is inside the wall.
            a, b = s-.24, s+.24
            m.quad(w.pt(a, low, .27), w.pt(b, low, .27), w.pt(b, top, .27), w.pt(a, top, .27), pale)
            if m.detail:
                m.quad(w.pt(a, low, -.32), w.pt(a, low, .27), w.pt(a, top, .27), w.pt(a, top, -.32), stone)
                m.quad(w.pt(b, low, .27), w.pt(b, low, -.32), w.pt(b, top, -.32), w.pt(b, top, .27), stone)
        for f in range(ROWS):
            z = BASE + f*FLOOR + 1.3
            if z < low:
                continue
            for j in range(n):
                if lit_room(side, f, j):
                    w.panel((j+.5)*step, z+.1, step-.62, 1.7, rooms[(f+j) % 3], -.24)
                elif m.detail:
                    w.panel((j+.5)*step, z, .1, 1.9, '59605f', -.25)


def street(m, stone, pale, dark):
    """Two tall storeys of recessed glass behind square columns."""
    inner = plan(-1.25)
    m.sides(inner, -4, inner, BASE-.75, dark)
    m.sides(inner, BASE-.75, plan(.2), BASE-.75, stone)
    for side, w in zip('senw', m.walls(plan())[::2]):
        if side == 'w':
            w.panel(w.length/2, -4, w.length, BASE-.7+4, stone, .1)
            continue
        n = BAYS[side]
        step = w.length/n
        for j in range(n+1):
            w.box(j*step, -4, .85, 1.05, BASE-.7+4, pale, -.4, top=False)
        w.box(w.length/2, 3.1, w.length, .3, .62, stone, -1.12)
        for j in range(n):
            if j % 4 == 1:
                w.panel((j+.5)*step, .9, step-1.1, 1.9, window('5d5b54'), -1.2)
            if m.detail:
                w.panel((j+.5)*step, -1, .1, 8.3, '4b5355', -1.19)


def frame(m, paint, x0, x1, y0, y1, z, nx, ny):
    """Open steel grillage above the plant wells."""
    r = .16
    for i in range(nx+1):
        x = x0+(x1-x0)*i/nx
        m.box(x, (y0+y1)/2, z-.3, 2*r, y1-y0, .3, paint)
    for j in range(ny+1):
        y = y0+(y1-y0)*j/ny
        m.box((x0+x1)/2, y, z-.32, x1-x0, 2*r, .3, paint)
        for x in (x0, x1):
            m.box(x, y, ROOF, .24, .24, z-.3-ROOF, paint, top=False, bottom=False)


def roof(m, stone):
    red, steel = 'b98a80', metal('7b7f7c')
    outer, inside = plan(.2), plan(-.55)
    for (a, b), (c, d) in zip(edges(outer), edges(inside)):
        m.quad((*a, LIP), (*b, LIP), (*d, LIP), (*c, LIP), 'cfa294')
        m.quad((*d, ROOF), (*c, ROOF), (*c, LIP), (*d, LIP), stone)
    m.cap(inside, ROOF, red)

    # Eight-sided maintenance rail, inset from the parapet.
    ring = [(-11.6, -14.2), (12, -14.2), (17.2, -9), (17.2, 8.8), (12.6, 13.4), (-12.4, 13.4),
            (-17, 8.8), (-17, -8.8)]
    m.edge(ring, 80.45, .15, steel, 4)
    for a, b in edges(ring):
        n = max(1, round(((b[0]-a[0])**2 + (b[1]-a[1])**2)**.5/3.6))
        for i in range(n if m.detail else 1):
            x, y = (a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n)
            m.box(x, y, ROOF, .2, .2, 3.85, steel, top=False, bottom=False)
    if m.detail:
        m.edge(ring, 79.3, .09, steel, 4)

    # Dark wells to either side of the pale central penthouse.
    for x0, x1, y0, y1, floor in ((-16.4, -9.7, -9.9, 10, '71807a'), (10, 16.7, -9.9, 10, '565b5b')):
        m.box((x0+x1)/2, (y0+y1)/2, ROOF, x1-x0-.5, y1-y0-.5, .12, floor, bottom=False)
        frame(m, steel, x0, x1, y0, y1, 82.7, 2, 5 if m.detail else 2)
    m.box(3.7, 0, ROOF, 11.4, 10.4, 7.5, 'c3beb3', top='e6e5df', bottom=False)
    m.box(-5.5, 2.7, ROOF, 7, 5, 7.5, 'c3beb3', top='e0dfd9', bottom=False)
    m.box(-5.5, -2.8, ROOF, 7, 5.6, 5.2, '9fa3a0', top='a9adaa', bottom=False)
    m.box(-5.2, 6.4, ROOF, 7.6, 2, 2.7, '8b8881', bottom=False)
    m.box(-5.2, -9, ROOF, 7.4, 5.2, 3.8, 'a77a6d', bottom=False)
    m.box(4.6, -10.8, ROOF, 6.6, 4, 5.4, metal('8b979b'), bottom=False)
    if m.detail:
        for x in (2.8, 6.3):
            m.column(x, -10.8, ROOF+5.4, 1.25, .3, '4a565c', 12)
        for x, y in ((-7.2, -1.4), (-3.9, -1.4), (-5.5, -4)):
            m.box(x, y, ROOF+5.2, 1.9, 1.5, 1, metal('b7bcba'), bottom=False)
        for x in (-6, -4, -2, 2.6, 4.4):
            m.box(x, 10.3, ROOF, .9, 1.4, .35, 'dfddd6', bottom=False)


def build(m):
    stone, pale = 'c3b49e', 'd5c8b3'
    dark = glass('27343d')
    rooms = [window('4b5458'), window('565a58'), window('465056')]
    street(m, stone, pale, dark)
    facade(m, stone, pale, dark, rooms)
    roof(m, stone)
