"""Ventana at Penn Quarter: a steel and glass wing between F Street's old fronts and a brick tower."""
from art import brick, ashlar, glass, warm, metal, washed, shingle, clear_glass

PLACE = dict(
    name='Ventana at Penn Quarter',
    at=[-77.0247197, 38.8969277],
    angle=0,
    group='building',
    detail=62,
    # One small mask at each of the five survey volumes on this lot.
    replace=[[1, 0, 4, 4], [-8.3, 22.7, 3, 4], [-.7, 22.8, 3, 4],
             [6, 23, 3, 4], [11.9, 23, 2.5, 4]],
    view=[0, 14, 17, 19.05, 55, 196],
)

BASE = -2.5
ROOF, PEAK = 39.27, 42.5      # tower: median and maximum survey heights
DECK, FIRST, FLOOR = 31.2, 5.2, 3.25   # wing: eight glazed floors over a stone base
RISE = (ROOF-FIRST)/11        # tower: eleven floors over a tall ground floor

buff = brick("d2b78f")
stone = ashlar("d9cfbb")
black = metal("292d30")
rail = metal("34393c")
gravel = "bba88b"
tin = "c6c0b1"
pane = glass("6e8b99")
deep = glass("4d6470")
room = warm("6d7c7f")
steel = "b9bfc0"


def occupied(seed, bay, floor):
    """The same scattered rooms at both scales, about one in five."""
    return (seed*31+bay*47+floor*29+bay*floor*13) % 53 < 11


def rail_box(w, s, z, width, out):
    """A dark open balcony: a slab, two rails and posts."""
    w.box(s, z-.2, width, out, .2, black, out/2)
    if not w.model.detail:
        w.panel(s, z+.93, width, .1, rail, out)
        return
    for h in (.12, .5, .98):
        w.box(s, z+h, width, .06, .06, rail, out-.03)
    for e in (-1, 1):
        w.box(s+e*(width/2-.03), z+.98, .06, out, .06, rail, out/2)
    n = max(2, round(width/.75))
    for i in range(n+1):
        w.box(s+(i/n-.5)*(width-.07), z, .05, .05, 1, rail, out-.03)


def grid(w, bays, z, floors, rise, seed, frame=.2):
    """Black steel frame, paired loft storeys, and a pane for each room."""
    m = w.model
    step = w.length/bays
    for j in range(floors):
        for i in range(bays):
            tint = room if occupied(seed, i, j) else (deep if (i*3+j*5+seed) % 4 == 0 else pane)
            w.panel(step*(i+.5), z+j*rise, step, rise, tint, .02)
            if m.detail:
                s = step*(i+.5)
                w.box(s-step*.16, z+j*rise, .07, .07, rise, black, .05)
                w.box(s+step*.2, z+j*rise, .07, .07, rise, black, .05)
                w.box(s, z+j*rise+.86, step, .06, .07, black, .05)
                w.box(s, z+j*rise+2.45, step, .06, .06, black, .05)
    for j in range(floors+1):
        h = .46 if j % 2 == 0 else .24
        w.box(w.length/2, z+j*rise-h/2, w.length+.1, .22, h, black, .08)
    for i in range(bays+1):
        s = min(w.length-frame/2, max(frame/2, step*i))
        w.box(s, z, frame, .3, floors*rise, black, .1)


def loft(w, s, width, first, last, seed, balcony=()):
    """A black framed window column set in the tower's brick."""
    m = w.model
    for j in range(first, last):
        z = FIRST+j*RISE
        w.panel(s, z+.12, width, RISE-.24, black, .03)
        n = max(1, round(width/2))
        for i in range(n):
            x = s+width*((i+.5)/n-.5)
            tint = room if occupied(seed, i, j) else (deep if (i+j+seed) % 3 == 0 else pane)
            w.panel(x, z+.3, width/n-.18, RISE-.62, tint, .07)
            if m.detail:
                w.box(x, z+2.2, width/n-.18, .06, .07, black, .09)
                w.box(x+width/n*.17, z+.3, .06, .06, RISE-.62, black, .09)
        if m.detail:
            w.box(s, z+.02, width+.16, .22, .12, "b79a72", .08)
        if j in balcony:
            rail_box(w, s, z+.14, width+.55, 1.25)


def tower(m):
    plan = [(-12.45, -15.65), (-6.4, -15.65), (-6.4, -13.02), (10.22, -13.02),
            (10.22, -2.8), (14.45, -2.8), (14.45, 12.65), (-12.4, 12.7)]
    m.prism(plan, BASE, ROOF, buff, gravel)
    walls = m.walls(plan)
    for w in walls:
        w.box(w.length/2, ROOF, w.length, .34, .42, "b3a080", -.17)
        if m.detail and w.length > 5:
            for j in (3, 5, 7, 9):
                w.box(w.length/2, FIRST+j*RISE-.07, w.length, .08, .14, "bd9b6c", .03)
    north, south, alley = walls[6], walls[2], walls[3]
    # Double height rooms look over the old roofs toward F Street.
    loft(north, 14.45-11.1, 3.5, 2, 11, 2, (3, 5, 7, 9))
    loft(north, 14.45-5, 4.1, 2, 11, 5, (3, 5, 7, 9))
    loft(north, 14.45+1.75, 2.8, 2, 11, 8)
    # No facade photo shows the service alley. These bays are estimated.
    for i, s in enumerate((2.6, 8.3, 14)):
        loft(south, s, 3.5, 0, 11, 11+i*3, (2, 4, 6, 8, 10))
    loft(walls[0], 3.02, 3.2, 0, 11, 23)
    for i, s in enumerate((2.7, 7.4)):
        loft(alley, s, 2.6, 0, 11, 31+i*3)
    loft(walls[5], 11.4, 2.6, 5, 11, 41)
    for i, s in enumerate((5, 12, 22.5)):     # above the neighbor's 26 m roof
        loft(walls[7], s, 2.5, 8, 11, 47+i*4)
    south.box(8.3, BASE, 12.6, .1, 2.9-BASE, black, .06)
    # Walled plant court, two overruns and an air handler.
    top = ROOF+2.2
    x0, x1, y0, y1 = -8.6, 6.5, -4.9, 6.8
    for x, y, w, d in (((x0+x1)/2, y0, x1-x0, .25), ((x0+x1)/2, y1, x1-x0, .25),
                       (x0, (y0+y1)/2, .25, y1-y0-.25), (x1, (y0+y1)/2, .25, y1-y0-.25)):
        m.box(x, y, ROOF, w, d, top-ROOF, "8d8e88", bottom=False)
    m.box(-6.8, .35, ROOF, 3.1, 10, PEAK-ROOF, buff, top=gravel, bottom=False)
    m.box(3.3, 2.3, ROOF, 5.4, 2.8, 2.75, buff, top=gravel, bottom=False)
    m.box(1.7, -2.4, ROOF+.35, 4.6, 2.4, 1.65, "e2e4df")
    m.box(-1.5, -1, ROOF+.35, .8, 5.2, .8, steel)
    m.box(-2, 4.4, ROOF+.35, .55, 4, .6, steel)
    units = [(-9+i*1.75, 10.1) for i in range(11)]
    units += [(-10+i*1.75, y) for y in (-7.4, -10.2) for i in range(11)]
    units += [(x, y) for y in (-1.6, 1, 3.4, 5.8, 8) for x in (8.8, 12.6)]
    for i, (x, y) in enumerate(units):
        # Every unit keeps its body. Only fans and stands disappear.
        m.box(x, y, ROOF+.2, .85, .85, .85, steel, top="8f9697", bottom=False)
        if m.detail:
            m.column(x, y, ROOF+1.06, .32, .05, "464c4e", 8)
    if m.detail:
        for x, y, w, d in ((10.7, 3.4, .35, 9.5), (-1, 8.5, 15, .3), (-1.5, -8.8, 17, .3),
                           (-10.6, 1, .4, 9)):
            m.box(x, y, ROOF+.12, w, d, .32, steel)


def wing(m):
    """The 912 entrance: a glass stack beside a tall limestone blade."""
    w0, w1, s0, n0 = -12.38, -4.3, 12.72, 32.72
    x, y = -10.35, 29.7              # corner cut away for the balconies
    ring = [(w0, s0), (w1, s0), (w1, n0), (x, n0), (x, y), (w0, y)]
    m.prism(ring, FIRST, DECK, black, gravel)
    m.box((w0+w1)/2, (s0+n0)/2, BASE, w1-w0, n0-s0, FIRST-BASE, stone)
    # Limestone returns over the ground floor and climbs the west edge.
    m.box(-11.95, 31.21, FIRST, .86, 3.02, 24.8, stone)
    m.wall((w0, y), (w0, s0)).panel((y-s0)/2, FIRST, y-s0, DECK-FIRST, stone, .015)
    north = m.wall((w1, n0), (x, n0))
    east = m.wall((w1, s0), (w1, n0))
    grid(north, 2, FIRST, 8, FLOOR, 3)
    grid(east, 5, FIRST, 8, FLOOR, 9)
    inner = m.wall((x, n0), (x, y))
    back = m.wall((x, y), (-11.52, y))
    for j in range(8):
        z = FIRST+j*FLOOR
        for w, k in ((inner, 0), (back, 1)):
            w.panel(w.length/2, z+.2, w.length-.3, 2.6, room if occupied(17+k, 0, j) else deep, .03)
        m.box(-10.93, 31.18, z-.13, 1.16, 2.96, .2, black)
        front = m.wall((x, n0), (-11.52, n0))
        for h in ((.35, .65, .98) if m.detail else (.98,)):
            front.box(front.length/2, z+h, front.length, .06, .07, rail, -.06)
    # Projecting steel crown.
    m.box((x+w1)/2+.1, (s0+n0)/2+.15, DECK+.02, w1-x+.5, n0-s0+.5, .62, black, top=gravel)
    # Shopfront and residential entrance.
    for s, width, tint in ((2.2, 3.2, room), (5.75, 2.9, deep)):
        north.panel(s, .08, width, 3.35, tint, .035)
        north.box(s, 3.4, width+.2, .3, .3, black, .1)
        for e in (-1, 0, 1):
            north.box(s+e*width*.47, .05, .1, .14, 3.4, black, .07)
    # Roof terrace, shade and stair head.
    crown = DECK+.64
    m.box(-8.2, 15.2, DECK, 5.6, 3.4, 3.44, "aaa798", top=gravel, bottom=False)
    m.box(-8.4, 22.8, crown+2.05, 3.3, 5.5, .16, "f5f0e2")
    for dx in (-1.5, 1.5):
        for dy in (-2.6, 2.6):
            m.box(-8.4+dx, 22.8+dy, crown-.6, .12, .12, 2.7, "dcd8cb")
    for a, b in (((w1, 17), (w1, n0)), ((w1, n0), (x, n0))):
        w = m.wall(a, b)
        w.box(w.length/2, crown+.93, w.length, .07, .08, rail, -.12)
        if m.detail:
            for i in range(round(w.length/1.6)+1):
                w.box(min(w.length-.1, .1+i*1.6), crown, .06, .06, .95, rail, -.12)
    if m.detail:
        for px, py in ((-9, 30.8), (-6.5, 30.7), (-6, 27.5)):
            m.box(px, py, crown, 1.1, .8, .55, "e8e1d2")
        for py in (17.8, 19.2, 27.4):
            m.box(-11.5, py, DECK, .85, .85, .85, steel, top="8f9697")


def windows(w, xs, z, width, height, trim, seed, frame="e8e4d8"):
    for i, s in enumerate(xs):
        w.panel(s, z, width+.24, height+.22, frame, .025)
        w.panel(s, z+.08, width, height, room if occupied(seed, i, 1) else "39464b", .055)
        w.box(s, z+height+.12, width+.46, .22, .24, trim, .1)
        w.box(s, z-.12, width+.4, .24, .14, trim, .1)
        if w.model.detail:
            w.box(s, z+height*.5, width, .06, .08, frame, .07)


def shop(w, wood, seed):
    """Unlettered shopfront with solid bulkhead and a dark transom."""
    n = w.length
    w.box(n/2, .02, n-.4, .16, 3.75, wood, .08)
    for i in range(3):
        s = n*(i+.5)/3
        w.panel(s, .6 if i != 1 else .15, n/3-.45, 2.2 if i != 1 else 2.65,
                room if (i+seed) % 3 == 0 else "3b484b", .19)
        w.panel(s, 2.95, n/3-.45, .5, "566367", .19)
    w.box(n/2, 3.77, n-.15, .5, .3, wood, .2)


def old_fronts(m):
    """Three retained commercial fronts, 910 to 906 from west to east."""
    # 910: pale front beneath a slate mansard with two dormers.
    a, b = -4.12, 2.85
    m.box((a+b)/2, 25.7, BASE, b-a, 14.1, 8.7-BASE, washed("ded9cc"), top=tin)
    slate = shingle("666d73")
    y, z, t = 32.75, 8.7, 12.4
    m.quad((b, y, z), (a, y, z), (a, y-1.35, t), (b, y-1.35, t), slate)
    m.quad((b, y-1.35, t), (a, y-1.35, t), (a, 18.65, t-.25), (b, 18.65, t-.25), tin)
    for x, s in ((a, -1), (b, 1)):
        p = [(x, y, z), (x, y-1.35, t), (x, 18.65, t-.25), (x, 18.65, z)]
        m.quad(*(p if s > 0 else p[::-1]), "a99079")
    m.quad((a, 18.65, z), (b, 18.65, z), (b, 18.65, t-.25), (a, 18.65, t-.25), "a99079")
    w = m.wall((b, y), (a, y))
    shop(w, "4a4d49", 1)
    windows(w, [1.35, 3.48, 5.6], 5, 1.05, 2.35, "eeeae0", 4)
    w.box(w.length/2, 8.45, w.length, .55, .36, "eeeae0", .2)
    for s in (2, 4.95):
        w.box(s, 9.05, 1.5, 1.4, 2.15, "eeeae0", -.6)
        w.panel(s, 9.35, .92, 1.55, "39464b", .13)
        w.box(s, 11.2, 1.8, 1.6, .26, "f3f0e7", -.55)
    # 908: red brick with a deep dark cornice.
    a, b, y = 2.85, 9.1, 33.1
    m.box((a+b)/2, (20.6+y)/2, BASE, b-a, y-20.6, 12.55-BASE, brick("9d4c39"), top=tin)
    w = m.wall((b, y), (a, y))
    shop(w, "324340", 2)
    for z in (4.95, 8.75):
        windows(w, [1.1, 3.12, 5.15], z, 1.02, 2.3, "71382e", round(z))
    cornice(w, 12.05, "3b484b")
    m.box(4.1, 26.7, 12.55, 1.5, 8.7, .35, "55564f", top="6d6e67", bottom=False)
    # 906: gray painted brick and a small oriel over the shop.
    a, b, y = 9.1, 14.4, 33.05
    m.box((a+b)/2, (18.7+y)/2, BASE, b-a, y-18.7, 12.28-BASE, washed("a7a9a7"), top=tin)
    w = m.wall((b, y), (a, y))
    shop(w, "5b4032", 0)
    windows(w, [.95, 4.35], 4.95, .95, 2.35, "b9bbb8", 6)
    windows(w, [.95, 2.65, 4.35], 8.75, .95, 2.1, "b9bbb8", 7)
    s, wood = 2.65, "5b3b2c"
    ring = [w.xy(s-.85, 0), w.xy(s-.5, .75), w.xy(s+.5, .75), w.xy(s+.85, 0)][::-1]
    if area(ring) < 0:
        ring = ring[::-1]
    m.prism(ring, 4.5, 7.4, wood, bottom=True)
    w.panel(s, 5.2, .72, 1.8, room, .78)
    peak = w.pt(s, 8.45, .02)
    out = [w.pt(s-1, 7.4, 0), w.pt(s-.6, 7.4, .9), w.pt(s+.6, 7.4, .9), w.pt(s+1, 7.4, 0)]
    for p, q in zip(out, out[1:]):
        m.tri(p, q, peak, "45484a")
    cornice(w, 11.8, "b9bbb8")
    # Low links and a skylight against the tower.
    m.box(-.7, 15.68, BASE, 6.9, 5.94, 7.6-BASE, "a99079", top="817d72")
    m.box(-.7, 15.9, 7.6, 5.2, 3.2, .75, black, top=glass("6d949d"))
    m.box(5.97, 16.65, BASE, 6.25, 7.9, 7.4-BASE, "a99079", top="918876")
    m.box(11.75, 15.68, BASE, 5.3, 6.04, 6.9-BASE, "a99079", top="857f73")
    if m.detail:
        for px, py, pz in ((1, 22, 12.3), (11.4, 25, 12.28), (6.7, 15, 7.4)):
            m.box(px, py, pz, 1.05, 1.05, .28, "737a7b")
        for s in (-2, -.7, .6):
            m.box(s, 15.9, 8.36, .08, 3.2, .06, black)


def area(ring):
    return sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(ring, ring[1:]+ring[:1]))


def cornice(w, z, tint):
    w.box(w.length/2, z, w.length, .5, .3, tint, .24)
    w.box(w.length/2, z+.3, w.length, .72, .3, tint, .34)
    if w.model.detail:
        n = round(w.length/.9)
        for i in range(n):
            w.box(w.length*(i+.5)/n, z-.32, .2, .42, .34, tint, .2)


def build(m):
    tower(m)
    wing(m)
    old_fronts(m)
