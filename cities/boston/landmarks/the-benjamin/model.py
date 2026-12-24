"""The Benjamin, 25 Northern Avenue. A blue glass residential tower in two
slipped volumes over a three-storey retail base with a white rounded corner."""
from math import hypot, cos, sin, pi
from art import (glass, silvered, metal, warm, window, pavers,
                 turf, water, edges, along)

PLACE = dict(name="The Benjamin", group="building", order=60,
             at=[-71.0476603, 42.3533413], angle=0,
             view=[-2, 0, 36, 17.35, 60, 52], detail=60,
             replace=[[0, 0, 12, 12]], anchor=[0, 0, 82])

DECK, POOL, ROOF = 18.0, 19.2, 78.1       # survey planes
FLOORS = 19                               # 22 storeys less the three in the base
RISE = (ROOF-DECK)/FLOORS

BLUE = silvered("44688f")
DEEP = glass("2f4761")
VENT = glass("6d8ba6")
SHADE = glass("9db3c4")
LINE = "8399ab"
FAINT = "5c7690"
SLAB = "e9e8e2"
RAIL = glass("7f9dad")
WHITE = "f3f2ec"
GREY = metal("a3a8ab")
DARK = metal("41444a")
SHOP = glass("4b6470")
MEMBRANE = "dcdfdd"
PAVE = pavers("c9c6bd")

# Counterclockwise survey outline of the tower, from the slot on the south end.
TOWER = [(-22.2, -22.7), (-12.8, -28.4), (6.9, 4.0), (34.6, -14.0), (36.3, -11.0),
         (38.1, 4.7), (37.3, 8.7), (35.9, 10.2), (15.3, 23.0), (18.4, 28.0),
         (11.8, 32.0), (10.4, 29.7), (0.6, 36.5), (-6.2, 20.4), (-27.0, -12.9),
         (-21.0, -19.0), (-20.6, -18.5), (-20.0, -19.0)]
WELL = [(-14.2, -15.6), (-8.8, -19.1), (2.8, 0.1), (-2.6, 3.5)]


def fillet(p, a, b, r, n):
    """Round corner p between the directions towards a and b."""
    ua = [(a[i]-p[i])/hypot(a[0]-p[0], a[1]-p[1]) for i in (0, 1)]
    ub = [(b[i]-p[i])/hypot(b[0]-p[0], b[1]-p[1]) for i in (0, 1)]
    q, s = [p[i]+ua[i]*r for i in (0, 1)], [p[i]+ub[i]*r for i in (0, 1)]
    out = []
    for j in range(n+1):
        t = j/n
        out.append(tuple((1-t)**2*q[i]+2*t*(1-t)*p[i]+t*t*s[i] for i in (0, 1)))
    return out


CORNER = fillet((-43.67, -9.37), (-11.2, 46.5), (-22.2, -22.7), 5.2, 7)
SPLIT = along(CORNER[0], (-11.2, 46.5), .1)  # the white frame turns the corner this far
PIER = (-12.8, -28.4)
BASE = CORNER + [(-22.2, -22.7), PIER, (17.8, -41.1), (34.6, -14.0), (36.3, -11.0),
                 (38.1, 4.7), (37.3, 8.7), (35.9, 10.2), (15.3, 23.0), (18.4, 28.0),
                 (11.8, 32.0), (10.4, 29.7), (1.0, 37.6), (-11.2, 46.5), SPLIT]


def pick(*n):
    """Repeatable scatter in 0..99."""
    v = 17
    for q in n:
        v = (v*131+q*977+(v >> 5)*37) % 100003
    return v % 100


def tower(m):
    m.prism(TOWER, DECK, ROOF, BLUE, cap=False)
    m.cap(TOWER, ROOF, MEMBRANE, holes=[WELL[::-1]])
    for k, w in enumerate(m.walls(TOWER)):
        if w.length < 1.2:
            continue
        n = max(1, round(w.length/3.1))
        bay = w.length/n
        for f in range(FLOORS):
            z = DECK+f*RISE
            if m.detail or w.length > 7:
                w.panel(w.length/2, z, w.length, .3, LINE if m.detail else FAINT, .06)
            for j in range(n):
                s = (j+.5)*bay
                v = pick(k, f, j)
                if v < 15:
                    w.panel(s+.35, z+.62, bay-1.25, 2.2, warm("47698f") if v % 3 else window("4d7096"), .05)
                elif m.detail and v < 36:
                    w.panel(s+bay*.22, z+.62, bay*.3, 2.2, SHADE, .05)
                if m.detail and (j+k) % 2 == 0:
                    w.panel(s-bay/2+.5, z+.62, .62, 2.2, VENT, .055)
        if m.detail:
            for j in range(n+1):
                w.panel(min(max(j*bay, .07), w.length-.07), DECK, .13, ROOF-DECK, LINE, .085)
        w.box(w.length/2, ROOF-.15, w.length+.1, .22, 1.0, LINE, .02)
    # The slot between the two south volumes reads as a pale vertical joint.
    m.box(-20.75, -19.05, DECK, .85, .85, ROOF-DECK+.4, "ced4d7", .78)
    # Recessed dark storey below the second prow.
    w = m.wall(TOWER[0], TOWER[1])
    w.panel(w.length/2, DECK, w.length, 2.9, DEEP, .1)
    w.box(w.length/2, DECK+2.9, w.length, .5, .4, DARK, .15)


def balconies(m):
    south = m.wall(TOWER[13], TOWER[14])
    north = m.wall(TOWER[12], TOWER[13])
    groups = [(south, south.length-5.6, 10.8, 2.1, 6, 8), (south, south.length-14.4, 6.2, 1.5, 6, 8),
              (north, 4.4, 6.6, 1.5, 12, 6), (north, 12.6, 7.2, 2.0, 12, 6)]
    for w, s, width, deep, first, count in groups:
        for f in range(first, first+count):
            z = DECK+f*RISE
            w.box(s, z-.06, width, deep, .4, SLAB, deep/2)
            if m.detail:
                w.panel(s, z+.34, width-.1, .98, RAIL, deep-.05)
                w.panel(s, z+1.3, width, .09, LINE, deep-.03)
                for side in (-1, 1):
                    a, b = w.pt(s+side*width*.495, z+.34, .1), w.pt(s+side*width*.495, z+.34, deep-.05)
                    if side < 0:
                        a, b = b, a
                    m.quad(b, a, (*a[:2], z+1.32), (*b[:2], z+1.32), RAIL)
    # Small stack beside the residents' entrance on Northern Avenue.
    w = m.wall(TOWER[8], TOWER[9])
    for f in range(1, FLOORS-1):
        z = DECK+f*RISE
        if m.detail:
            w.box(w.length*.5, z, 4.2, 1.5, .28, SLAB, .75)
            w.panel(w.length*.5, z+.28, 4.1, 1.0, RAIL, 1.47)


def shopfront(m, w, white, k):
    s, L = w.length/2, w.length
    if white:
        for z, h in ((4.9, 1.25), (10.6, 1.3), (16.3, 2.2)):
            w.box(s, z, L+.06, .5, h, WHITE, .12)
            w.panel(s, z-.62, L, .62, GREY, .14)
        n = max(1, round(L/2.1))
        for z, h, tint in ((.5, 3.75, SHOP), (6.15, 3.8, SHOP), (11.9, 3.75, glass("7298a0"))):
            for j in range(n):
                on = pick(k, int(z), j) < 26
                if on:
                    w.panel((j+.5)*L/n, z, L/n-.16, h, warm("677a80"), .06)
        if m.detail:
            for j in range(n+1):
                w.panel(min(max(j*L/n, .06), L-.06), .3, .12, 16, metal("cdd2d2"), .09)
        return
    for z, h in ((0, .45), (4.9, 1.15), (10.8, 1.05), (16.5, 1.5)):
        w.panel(s, z, L, h, DARK, .13)
    n = max(1, round(L/5.4))
    for j in range(n+1):
        w.box(min(max(j*L/n, .3), L-.3), 0, .62, .34, 16.6, DARK, .12)
    for j in range(n):
        for f, (z, h) in enumerate(((.45, 4.45), (6.05, 4.75), (11.85, 4.65))):
            x = (j+.5)*L/n
            if pick(k+40, f, j) < 27:
                w.panel(x-.12, z+.12, L/n-.9, h-.3, warm("5f6f75"), .05)
            if m.detail:
                for t in (-1, 1):
                    w.panel(x+t*L/n/6, z, .11, h, DARK, .1)
                w.panel(x, z+h*.68, L/n-.6, .1, DARK, .1)


def base(m):
    m.prism(BASE, -.6, DECK, SHOP, cap=PAVE)
    c = len(CORNER)
    ring = m.walls(BASE)
    for k, w in enumerate(ring):
        if w.length < .4:
            continue
        shopfront(m, w, k < c+1 or k == len(ring)-1, k)
    # Tall white pier that ends the corner composition on Seaport Boulevard.
    w = ring[c]
    w.box(w.length-1.1, 0, 2.2, .9, 18.5, WHITE, .2)
    # Parapets around the roof terraces, white towards the boulevard and plaza.
    for k in list(range(c+3))+[len(ring)-3, len(ring)-2, len(ring)-1]:
        w = ring[k]
        pale = k <= c+2 or k == len(ring)-1
        w.box(w.length/2, DECK-.1, w.length+.1, .42, 1.05, WHITE if pale else DARK, -.12)
        if m.detail and w.length > 5:
            w.panel(w.length/2, DECK+1.6, w.length, .07, LINE, -.2)
    # Residents' entrance under the projecting bay on Northern Avenue.
    w = m.wall((18.4, 28.0), (11.8, 32.0))
    w.panel(w.length/2, .2, 5.9, 4.6, warm("8b7763"), .2)
    w.box(w.length/2, 4.7, 7.2, 2.4, .42, DARK, 1.2)
    if m.detail:
        for x in (-2.95, -1.2, 1.2, 2.95):
            w.box(w.length/2+x, .1, .14, .14, 4.6, DARK, .25)
        w.panel(w.length/2, 3.0, 5.9, .13, DARK, .3)
        m.light(*w.xy(w.length/2, 1.4), 4.2, 8, "ffc684")


def bed(m, x, y, rx, ry, a, z=DECK, tint="708b55"):
    pts = [(x+rx*cos(t)*cos(a)-ry*sin(t)*sin(a), y+rx*cos(t)*sin(a)+ry*sin(t)*cos(a))
           for t in (2*pi*i/12 for i in range(12))]
    m.prism(pts, z, z+.5, "b9b4a8", cap=turf(tint))


def terraces(m):
    # Planted roof above Sleeper Street.
    d = 1.04
    beds = [(-32.4, -6.8, 4.6, 1.9, d+.35), (-24.2, 5.4, 5.0, 1.8, d-.25),
            (-21.6, 21.8, 7.6, 1.7, d+.05), (-9.0, 35.2, 5.2, 2.2, d+.5)]
    for x, y, a, b, t in beds:
        bed(m, x, y, a, b, t)
    for x, y, h in ((-33.2, -8.0, 5.2), (-31.2, -4.4, 4.7), (-24.0, 5.8, 5.3),
                    (-22.6, 19.0, 4.8), (-19.8, 25.0, 4.6), (-8.4, 36.0, 4.4)):
        m.tree(x, y, DECK+.45, h, "honeylocust")
    if m.detail:
        for j in range(9):
            t = (j-4)*1.25
            m.box(-16.0+t*cos(d), 25.0+t*sin(d), DECK, .5, 4.4, .42, "a68f72", d)
    # Raised pool court between the wings.
    court = [(0.4, -28.0), (18.2, -34.8), (27.7, -9.6), (10.2, -2.3)]
    m.prism(court, DECK, POOL, "bdb8ac", cap=pavers("d5d2c9"))
    a = -.365
    m.box(13.2, -24.3, POOL, 13.2, 7.4, .1, "efeee7", a, bottom=False)
    m.box(13.2, -24.3, POOL+.1, 11.8, 6.0, .05, water("4fc3cf"), a, bottom=False)
    for x, y, w, h, t in ((3.4, -20.0, 1.6, 12.5, a), (10.8, -31.0, 13.0, 1.4, a), (24.9, -17.6, 1.5, 9.0, a)):
        m.box(x, y, DECK, w, h, 1.75, "a88f74", t, top=turf("6f8f52"), bottom=False)
    for x, y, h in ((2.6, -22.4, 4.4), (4.6, -17.0, 4.8), (24.2, -19.6, 4.2), (25.9, -15.2, 4.5)):
        m.tree(x, y, POOL+.5, h, "honeylocust")
    m.light(13.2, -24.3, POOL+.7, 8, "7fe3e6")
    # Trellis at its surveyed height.
    for x, y in ((20.8, -9.9), (26.4, -11.9), (21.5, -8.0)):
        m.column(x, y, POOL-1.1, .1, 22.5-POOL+1.1, DARK, 5)
    p, q, r, s = (20.5, -10.2), (26.7, -12.3), (27.0, -11.4), (21.2, -7.5)
    if m.detail:
        for j in range(8):
            t = j/7
            m.beam((*along(p, q, t), 22.5), (*along(s, r, t), 22.5), .09, "a87b58", 4)
        for j in range(5):
            for k in (-1, 1):
                x, y = 13.2+(j-2)*2.3*cos(a)-k*5.3*sin(a), -24.3+(j-2)*2.3*sin(a)+k*5.3*cos(a)
                m.box(x, y, POOL, .75, 1.9, .42, "6b655d", a, bottom=False)
    else:
        m.cap([p, q, r, s], 22.5, "a87b58")


def rooftop(m):
    # Cooling well sunk below the main roof, with two surveyed plant blocks.
    for a, b in edges(WELL[::-1]):
        m.quad((*a, 71.8), (*b, 71.8), (*b, ROOF), (*a, ROOF), "b9bdbd")
    m.cap(WELL, 71.8, "777c7e")
    units = [[(-12.7, -15.5), (-9.2, -17.6), (-3.3, -8.3), (-6.8, -6.1)],
             [(-5.3, -4.9), (-2.2, -6.7), (1.4, -.5), (-1.8, 1.3)]]
    for ring, stops in zip(units, ((.25, .75), (.27, .75))):
        m.prism(ring, 71.8, 77.6, "8f9899", cap="a9b1b1")
        for t in stops:
            x, y = along(along(ring[0], ring[1], .5), along(ring[3], ring[2], .5), t)
            m.column(x, y, 77.6, 1.42, .5, "c7cccb", 14, cap="4d5558")
            if m.detail:
                for j in range(3):
                    c, s = cos(pi*j/3)*1.25, sin(pi*j/3)*1.25
                    m.beam((x-c, y-s, 78.14), (x+c, y+s, 78.14), .08, "d5d8d6", 4)
    # Air handlers measured as slabs between 79.7 and 80.2 m.
    boxes = [([(-.8, 14.8), (1.1, 13.6), (5.9, 21.9), (3.9, 23.0)], 79.7),
             ([(12.0, 13.6), (19.7, 9.0), (21.0, 11.0), (13.2, 15.7)], 79.8),
             ([(-11.5, 1.0), (-9.8, -.1), (-4.6, 8.7), (-6.3, 9.7)], 79.9),
             ([(4.7, 5.7), (7.9, 3.6), (12.7, 11.0), (9.5, 13.1)], 79.9),
             ([(22.5, 7.5), (30.6, 2.3), (31.8, 4.2), (23.8, 9.4)], 80.0),
             ([(-18.6, -6.0), (-13.6, -9.3), (-11.4, -6.0), (-16.5, -2.7)], 80.2)]
    for i, (ring, top) in enumerate(boxes):
        m.prism(ring, ROOF, top, "d3d7d7" if i % 2 else "c3c9ca", cap="dfe2e1")
    if m.detail:
        duct = "e3e6e5"
        for path in ([(-9.0, 9.0), (-4.5, 15.5), (-1.5, 14.0)], [(1.8, 24.0), (3.5, 28.0), (7.5, 26.5)],
                     [(14.0, 18.0), (17.8, 16.0), (16.5, 12.8)], [(24.0, 11.5), (28.5, 9.0), (27.5, 6.6)],
                     [(-19.5, -8.0), (-17.5, -12.0), (-15.0, -9.5)]):
            m.rail([(x, y, ROOF+.45) for x, y in path], .42, duct, 6)
        for t in (.12, .3, .5, .68, .86):
            x, y = along((9.5, 1.5), (32.5, -8.5), t)
            m.box(x, y+4.2, ROOF, 1.0, 1.0, .8, "bfc6c7", -.58)


def build(m):
    base(m)
    tower(m)
    balconies(m)
    terraces(m)
    rooftop(m)
