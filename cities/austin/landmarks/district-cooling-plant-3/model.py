"""Austin Energy District Cooling Plant 3 · Austin, Texas."""
from art import glass, metal, shingle, window

PLACE = {'name': 'District Cooling Plant 3',
 'at': [-97.7536441, 30.2674837],
 'angle': 0,
 'group': 'building',
 'view': [-1, -4, 5, 19.0, 52, -38],
 'detail': 58,
 'replace': [[0, 0, 3, 3]],
 'anchor': [2, -28, 14]}

# Metres from the site point. The outline follows the city's survey.
TOWER = [(-3.75, -51.45), (6.8, -52.2), (9.72, -9.88), (-.75, -9.1)]
LINK = [(4.8, -9.6), (8.1, -9.75), (8.8, .1), (4.2, -.9)]
NW, SW = (-14.4, 48.6), (-2.8, -2.7)
SE, BEND, KINK, NE = (9.7, .2), (6.2, 15.9), (.5, 34.3), (-7.4, 51.4)
STAIR_W, STAIR_E, SCREEN_W = (-13.52, 44.7), (-5.64, 47.6), (-11.3, 34.9)

BASE, HALL, SCREEN, STAIR = 3.4, 11.2, 16.7, 18.6
DECK, RIM = 10.9, 12.45


def quadrant(ring, west, east, south=0, north=0):
    """Inset the four sides of the tower block by separate distances."""
    a, b, c, d = ring
    long, wide = 42.42, 10.55
    ux, uy = (b[0]-a[0])/wide, (b[1]-a[1])/wide
    vx, vy = (d[0]-a[0])/long, (d[1]-a[1])/long
    def put(p, u, v):
        return (p[0]+ux*u+vx*v, p[1]+uy*u+vy*v)
    return [put(a, west, south), put(b, -east, south), put(c, -east, -north), put(d, west, -north)]


def tiles(m, w, z, top, seed, *, start=0, end=None, size=(.62, .44), skip=()):
    """Scatter single darker and paler tiles over a glazed ceramic wall."""
    end = w.length if end is None else end
    wide, high = size
    cols, rows = int((end-start-.3)/wide), int((top-z-.3)/high)
    for j in range(rows):
        for i in range(cols):
            roll = (((i+1)*73856093 ^ (j+1)*19349663 ^ seed*83492791) >> 4) % 101
            if roll > (22 if m.detail else 5):
                continue
            s = start+.15+wide*(i+.5+.5*(j % 2)*(i < cols-1))
            q = z+.15+high*j
            if any(a-.4 < s < b+.4 and c-high < q < d for a, b, c, d in skip):
                continue
            w.panel(s, q, wide*.94, high*.9, "2f71ad" if roll < 9 else "9ed3ea", .03)


def fins(m, w, side):
    """Three tiers of angled blades. The bright faces all look south."""
    pale = ["b5d3e4", "98c2dc", "a8cce1", "88b8d8"]
    deep = "3f7fb5"
    n = round(w.length/.6)
    step = w.length/n
    levels = [(2.98, 6.02), (6.2, 9.3), (9.48, 12.75)] if m.detail else [(2.98, 12.75)]
    if not m.detail:
        n //= 2
        step *= 2
    half = step*.45
    for i in range(n):
        s = step*(i+.5)
        near, far = (.6, .15) if side < 0 else (.15, .6)
        for k, (z, top) in enumerate(levels):
            a, b = w.pt(s-half, z, near), w.pt(s+half, z, far)
            c, d = w.pt(s+half, top, far), w.pt(s-half, top, near)
            m.quad(a, b, c, d, pale[(i*5+k*3+i//4) % 4])
            # Real blade thickness keeps the two faces apart.
            a, b = w.pt(s-half-.05*side, z, near-.07), w.pt(s+half-.05*side, z, far-.07)
            c, d = w.pt(s+half-.05*side, top, far-.07), w.pt(s-half-.05*side, top, near-.07)
            m.quad(b, a, d, c, deep)


def cooling_wing(m, concrete, tile, white):
    dark = "202b34"
    body = quadrant(TOWER, .58, .58)
    m.prism(quadrant(TOWER, 2.5, .75, .5, .3), -4, 2.75, concrete, cap=False)
    m.prism(body, 2.75, RIM, dark, cap=False, bottom=True)
    # A sunken deck carries nine fan cells between raised screens.
    inner = quadrant(TOWER, .95, .95, .37, .37)
    m.cap(inner, DECK, "a9aca8")
    m.sides(inner[::-1], DECK, inner[::-1], RIM, "717d86")
    m.cap(body, RIM, white, holes=(inner[::-1],))
    south, east, north, west = m.walls(body)
    fins(m, east, 1)
    fins(m, west, -1)
    for j, w in ((0, south), (1, north)):
        w.panel(w.length/2, 2.55, w.length, RIM-2.55, tile, .12)
        face = m.wall(w.xy(0, .12), w.xy(w.length, .12))
        # The utility's sign is kept as a plain pale panel.
        sign = [(5.7, 8.3, 9.15, 12.1)] if j == 0 else []
        tiles(m, face, 2.55, RIM, 5+j, size=(.45, .43), skip=sign)
        for s in (.05, w.length-.05):
            w.box(s, 2.5, .13, .3, RIM-2.45, white, .1)
        w.box(w.length/2, RIM, w.length+.1, .34, .13, white, .05)
        if sign:
            face.panel(7, 9.15, 2.6, 2.95, "d3dadd", .09)
    for w in (east, west):
        if m.detail:
            for z in (4.2, 5.4, 7.2, 8.4, 10.2, 11.4):
                w.panel(w.length/2, z, w.length, .22, "3c4d59", .035)
    a, b, c, d = inner
    for i in range(9):
        t = (i+.5)/9
        x = (a[0]+b[0])/2*(1-t)+(c[0]+d[0])/2*t
        y = (a[1]+b[1])/2*(1-t)+(c[1]+d[1])/2*t
        n = 16 if m.detail else 8
        m.column(x, y, DECK, 1.72, 1.75, "cdd2d2", n, 1.42, cap=False)
        m.column(x, y, DECK+1.5, 1.45, .02, "3b444a", n)
        if m.detail:
            m.column(x, y, DECK+1.52, .42, .2, metal("b6bcbc"), 8)
            if i:
                q = i/9
                p = [(u[0]*(1-q)+v[0]*q, u[1]*(1-q)+v[1]*q) for u, v in ((a, d), (b, c))]
                m.beam((*p[0], DECK+.2), (*p[1], DECK+.2), .16, "7b8589", 4)


def plant(m, concrete, tile, white):
    outline = [SW, SE, BEND, KINK, NE, NW]
    m.prism(outline, -4, BASE, concrete, cap=False)
    hall = [SW, SE, BEND, KINK, STAIR_E, STAIR_W]
    m.prism(hall, BASE, HALL, tile, "9fa5a8")
    stair = [STAIR_W, STAIR_E, NE, NW]
    m.prism(stair, BASE, STAIR, tile, "9ba2a6")
    # Corrugated metal enclosure directly behind the taller stair.
    ribbed = "c6cfd3"
    screen = [(SCREEN_W[0]+.45, SCREEN_W[1]+.1), (KINK[0]-.4, KINK[1]+.1),
              (STAIR_E[0]-.4, STAIR_E[1]-.1), (STAIR_W[0]+.45, STAIR_W[1]-.1)]
    m.prism(screen, HALL, SCREEN, ribbed, "b7bdbf")
    m.box(-3.6, 37.4, SCREEN, 4.1, 3.8, 20.24-SCREEN, "b4c0c6", .24, bottom=False)
    for j, w in enumerate(m.walls(screen)):
        if j == 2:
            continue
        w.panel(w.length/2, 13.62, w.length, .16, "8d989d", .05)
        if m.detail:
            n = round(w.length/.95)
            for i in range(1, n):
                w.panel(w.length*i/n, HALL+.1, .11, SCREEN-HALL-.2, "a4afb4", .04)

    west = m.wall(NW, SW)
    openings = [(12.4, 13.4, 2.6, 6.7), (18.6, 21, 7.1, 10.2), (18.9, 20.7, 5.2, 6.3),
                (48.4, 49.8, 5.1, 6.5)]
    tiles(m, west, BASE, HALL, 11, start=4, skip=openings)
    tiles(m, west, HALL, STAIR, 12, end=4)
    tiles(m, west, BASE, HALL, 13, end=4)
    for j, (a, b) in enumerate(((SW, SE), (SE, BEND), (BEND, KINK), (KINK, STAIR_E))):
        tiles(m, m.wall(a, b), BASE, HALL, 20+j)
    tiles(m, m.wall(STAIR_E, NE), BASE, STAIR, 31)
    north = m.wall(NE, NW)
    tiles(m, north, BASE, STAIR, 32, size=(.5, .44), skip=[(3.2, 4.3, 5.3, 16.4)])

    # A slot of stair glazing, with only two landings occupied after dark.
    north.panel(3.75, 5.3, 1.18, 11.1, white, .08)
    for k in range(4):
        pane = window("4f8aa0") if k in (0, 2) else glass("2c6286")
        north.panel(3.75, 5.45+2.73*k, .9, 2.6, pane, .13)
    west.panel(12.9, 2.6, 1, 4.1, glass("28475a"), .07)
    west.panel(19.8, 7.1, 2.4, 3.1, white, .06)
    for s, lit_room in ((19.25, True), (20.35, False)):
        west.panel(s, 7.25, .98, 2.8, window("567f8d") if lit_room else glass("2f5a70"), .11)
    for s, z, wide, high in ((19.8, 5.2, 1.8, 1.1), (49.1, 5.1, 1.4, 1.4)):
        west.panel(s, z, wide, high, "78868d", .07)
        if m.detail:
            for k in range(5):
                west.panel(s, z+.1+k*high/5, wide-.15, .08, "36444c", .11)
    # Equipment doors and hooded lights face the drive.
    steel = metal("65717a")
    for s, wide in ((2, 1.1), (15.4, 3.2), (24, 1.2), (30.4, 3.2), (39.4, 3.2), (45.4, 3.2)):
        west.panel(s, 0, wide, 3.15, steel, .07)
        if m.detail:
            if wide > 2:
                west.panel(s, 0, .06, 3.1, "3d484f", .1)
            for z in (1, 2.05):
                west.panel(s, z, wide-.1, .05, "818d94", .1)
    for s in (24, 34.5, 47.4):
        if m.detail:
            west.box(s, 9.1, .75, 1.1, .4, "303b44", .55)
        x, y = west.xy(s, 2)
        m.light(x, y, 2.4, 6.5, "ffd29a")

    # White edge metal follows every step in the roofline.
    for ring, z in ((hall, HALL), (stair, STAIR)):
        for j, w in enumerate(m.walls(ring)):
            if z == HALL and j == 4:
                continue
            w.box(w.length/2, z, w.length+.06, .34, .28, white, -.1)
    for p in (NE, NW):
        m.box(*p, BASE, .16, .16, STAIR-BASE, white, .3)
    for p in (SW, SE):
        m.box(*p, BASE, .16, .16, HALL-BASE, white, .2)


def build(m):
    concrete = "c9bda8"
    tile = shingle("62aad6")
    white = "dfe6e8"
    cooling_wing(m, concrete, tile, white)
    m.prism(LINK, -4, 3.3, concrete, "bdb7aa")
    plant(m, concrete, tile, white)
    for y in (-44, -31, -18):
        m.light(-1.6+(y+51)*.07, y, 2.3, 5.5, "ffd3a0")
