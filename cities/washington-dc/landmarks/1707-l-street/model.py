"""1707 L Street NW. A 1963 office block behind a deep, faceted concrete grid."""
from math import pi
from art import brick, glass, metal, rectangle, warm

PLACE = dict(
    name="1707 L Street",
    at=[-77.039223, 38.9040574],
    angle=0,
    group="building",
    order=640,
    detail=52,
    replace=[[-.15, .2, 6, 6]],
    view=[0, -6, 15, 18.95, 46, 40],
)

# Survey outline, in metres from the point above. North is +Y.
WEST, EAST, SOUTH, NORTH = -13.7, 13.4, -20.3, 20.8
ROOF = 33.27            # median survey roof
TOP = 39.04             # highest survey return
FIRST = 4.6             # estimated underside of the office floors
FLOORS, BAYS = 9, 16    # counted
RISE = (ROOF-FIRST)/FLOORS
PANE = SOUTH+.66        # window plane, inside the grid
SHOP = SOUTH+1.9        # recessed ground floor
REAR = NORTH-(NORTH-SOUTH)/10   # low wing, about a tenth of the lot depth
HOUSE = 37.9            # estimated penthouse roof

concrete = "e9e5da"
soffit = "cbc7bc"
buff = brick("c8b38d")
granite = "85888a"
gravel = "aaa69d"
coping = metal("4b756a")
steel = metal("b9bfbf")
dark = metal("4c5254")
panes = [glass("303a42"), glass("36414a"), glass("2b343c")]
rooms = [warm("4b4841"), warm("46443f"), warm("504b42")]


def occupied(floor, bay, side):
    """A sparse, repeatable scatter of rooms in use after dark."""
    return (floor*37+bay*53+side*29+floor*bay*11+bay*bay*7) % 23 < 4


def grid(m):
    """Continuous fins with splayed cheeks, crossed by folded concrete hoods."""
    w = m.wall((WEST, PANE), (EAST, PANE))
    step = w.length/BAYS
    out = PANE-SOUTH
    bottom, top = FIRST-.12, ROOF+.14
    w.panel(w.length/2, FIRST, w.length, ROOF-FIRST, panes[0], .02)
    for i in range(BAYS+1):
        s = i*step
        a, b = max(0, s-.13), min(w.length, s+.13)
        c, d = max(0, s-.25), min(w.length, s+.25)
        ring = [w.xy(c), w.xy(a, out), w.xy(b, out), w.xy(d)]
        m.prism(ring, bottom, top, concrete, bottom=True)
    for k in range(FLOORS+1):
        z = FIRST+k*RISE
        # Deep at the glass, thin at the lip. The end rows finish flush.
        low = .12 if k == 0 else .4
        high = .14 if k == FLOORS else .26
        lip0, lip1 = min(low, .17), min(high, .17)
        if not m.detail:
            L = w.length
            p = out-.03
            m.quad(w.pt(0, z-lip0, p), w.pt(L, z-lip0, p), w.pt(L, z+lip1, p), w.pt(0, z+lip1, p), concrete)
            m.quad(w.pt(0, z-low), w.pt(L, z-low), w.pt(L, z-lip0, p), w.pt(0, z-lip0, p), soffit)
            m.quad(w.pt(0, z+lip1, p), w.pt(L, z+lip1, p), w.pt(L, z+high), w.pt(0, z+high), concrete)
            continue
        for i in range(BAYS):
            s = (i+.5)*step
            # The middle of each hood projects as a shallow canted prow.
            path = [(-step/2+.1, out-.05), (-.4, out+.07), (.4, out+.07), (step/2-.1, out-.05)]
            for (a, p), (b, q) in zip(path, path[1:]):
                a, b = s+a, s+b
                m.quad(w.pt(a, z-lip0, p), w.pt(b, z-lip0, q), w.pt(b, z+lip1, q), w.pt(a, z+lip1, p), concrete)
                m.quad(w.pt(a, z-low), w.pt(b, z-low), w.pt(b, z-lip0, q), w.pt(a, z-lip0, p), soffit)
                m.quad(w.pt(a, z+lip1, p), w.pt(b, z+lip1, q), w.pt(b, z+high), w.pt(a, z+high), concrete)
    for k in range(FLOORS):
        z = FIRST+k*RISE+.26
        h = RISE-.66
        for i in range(BAYS):
            s = (i+.5)*step
            if occupied(k, i, 0):
                w.panel(s, z, step-.5, h, rooms[(i+k) % 3], .05)
            elif m.detail and (i*5+k*3) % 4 == 0:
                w.panel(s, z, step-.5, h, panes[1+(i+k) % 2], .05)
            if m.detail:
                w.panel(s, z+h*.25, step-.5, .09, steel, .09)


def shops(m):
    """Granite piers and glazed shopfronts in the shade of the office floors."""
    w = m.wall((WEST, SHOP), (EAST, SHOP))
    out = PANE-SHOP
    m.quad(w.pt(w.length, FIRST-.12), w.pt(w.length, FIRST-.12, -out),
           w.pt(0, FIRST-.12, -out), w.pt(0, FIRST-.12), soffit)
    edge = [0, 6.1, 13.0, 19.7, w.length]
    for j, s in enumerate(edge):
        half = .45
        s = min(max(s, half), w.length-half)
        w.box(s, -1.2, .9, 1.15, FIRST+1.08, granite, .57, top=False)
    for j, (a, b) in enumerate(zip(edge, edge[1:])):
        mid, wide = (a+b)/2, b-a-1.0
        w.box(mid, 3.5, wide, .2, FIRST-.12-3.5, granite, .14, top=False)
        parts = 4
        for i in range(parts):
            s = mid-wide/2+wide*(i+.5)/parts
            on = (i+j) % 3 == 1 or j == 3 and i in (1, 2)
            w.panel(s, .2, wide/parts, 3.3, warm("5d574b") if on else panes[i % 3], .05)
            if m.detail and i:
                w.box(s-wide/parts/2, .2, .08, .1, 3.3, steel, .08, top=False)
        if m.detail:
            w.box(mid, 2.5, wide, .1, .08, steel, .08)
            w.box(mid, -.4, wide, .16, .6, granite, .08)
    # Two flat entrance canopies, placed by the survey outline.
    for a, b in ((7.1, 9.3), (9.8, 12.2)):
        m.box((a+b)/2, (SHOP-23.2)/2, 3.36, b-a, SHOP+23.2, .3, concrete)
        if m.detail:
            m.box((a+b)/2, -21.7, 3.32, .5, 1.5, .03, warm("eee0bf"))
    m.light(9.6, -21.4, 3.1, 6, "ffc887")


def openings(m, a, b, first, count, inset, side):
    """Plain windows on the brick sides. Their spacing is an estimate."""
    w = m.wall(a, b)
    for k in range(first, FLOORS):
        z = FIRST+k*RISE+.95
        for i in range(count):
            s = inset+(w.length-2*inset)*(i+.5)/count
            tint = rooms[(i+k) % 3] if occupied(k, i, side) else panes[(i+k) % 3]
            w.panel(s, z, 1.55, 1.65, tint, .05)
            if m.detail:
                w.box(s, z-.13, 1.8, .2, .13, concrete, .06)
                w.panel(s, z, .07, 1.65, steel, .08)


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .16, steel, 14 if m.detail else 8, cap=dark)
    if m.detail:
        for i in range(3):
            m.box(x, y, z+.17, r*1.75, .15, .04, steel, i*pi/3)


def hood(m, x, y, z, size, h):
    m.box(x, y, z, size*.7, size*.7, h*.55, steel, top=False, bottom=False)
    base, peak = rectangle(x, y, size, size), rectangle(x, y, size*.3, size*.3)
    m.prism(base, z+h*.55, z+h, steel, roof=peak)


def roof(m):
    # Low rim with a green metal coping.
    for x, y, wide, deep in ((-.15, PANE-.12, EAST-WEST, .55), (-.15, REAR-.15, EAST-WEST, .3),
                             (WEST+.15, (PANE+REAR)/2, .3, REAR-PANE-.6),
                             (EAST-.15, (PANE+REAR)/2, .3, REAR-PANE-.6)):
        m.box(x, y, ROOF, wide, deep, .26, buff, top=False, bottom=False)
        m.box(x, y, ROOF+.26, wide, deep, .12, coping, bottom=False)

    # Brick penthouse, judged at just over half the width and two thirds of the
    # depth, with an open well for the cooling plant in its southeast corner.
    wide, deep = .54*(EAST-WEST), .67*(REAR-PANE)
    plan = rectangle(-.5, -1.2, wide, deep)
    (x0, y0), (x1, y1) = plan[0], plan[2]
    well = [(x1-.4-wide/2, y0+.4), (x1-.4-wide/2, y0+.4+deep/5),
            (x1-.4, y0+.4+deep/5), (x1-.4, y0+.4)]
    px, py = x1-.4-wide/4, y0+.4+deep/10
    m.sides(plan, ROOF, plan, HOUSE, buff)
    m.cap(plan, HOUSE, gravel, [well])
    m.sides(well, 35.2, well, HOUSE, buff)
    m.cap(well[::-1], 35.2, "5b5d5c")
    m.box(px, py, 35.2, 5.4, 2.7, 2.2, steel)
    for x in (px-1.35, px+1.35):
        fan(m, x, py, 37.4, 1.05)

    # The largest rooftop shapes stay in the overview.
    m.box(-3.6, -5.4, HOUSE, 1.7, 1.8, TOP-HOUSE, steel)
    m.box(.9, -.6, HOUSE, 1.4, 1.4, .95, steel)
    m.box(4, 4, HOUSE, 4.4, 1.5, .8, steel)
    m.column(.6, 2.8, HOUSE, .75, .75, gravel, 12 if m.detail else 7)
    m.beam((x0+.4, y1-.4, HOUSE), (x0+.4, y1-.4, TOP), .06, dark, 4)
    for x in (-9, -5.5, 1.5, 10):
        hood(m, x, -17.2, ROOF, 1.15, 1)
    if m.detail:
        for i in range(5):
            m.box(4, 3.45+i*.27, HOUSE+.8, 4.2, .1, .08, dark)
        hood(m, 3.5, 8.6, HOUSE, 1, .8)
        for i in range(4):
            m.box(3.4+i*1.35, -16.4, ROOF, .85, .5, .8, steel)
        for x, y in ((8.4, 5.9), (8.4, 4.3), (-6.4, -15.2), (-4.6, -15.2)):
            m.box(x, y, ROOF, .8, .8, .75, steel if x > 0 else dark)
        for x, y in ((-8.6, -2), (-12, -12.5), (10.2, -12.6)):
            m.column(x, y, ROOF, .3, .7, steel, 7)


def rear(m):
    """Low service wing with its own small plant on the alley side."""
    top = FIRST+RISE
    plan = [(WEST, REAR), (EAST, REAR), (EAST, NORTH), (WEST, NORTH)]
    m.prism(plan, -1.5, top, buff, "77756f")
    m.box(-.15, NORTH-.15, top, EAST-WEST, .3, .5, coping, bottom=False)
    for x in (WEST+.15, EAST-.15):
        m.box(x, (REAR+NORTH)/2-.15, top, .3, NORTH-REAR-.3, .5, coping, bottom=False)
    for x, wide in ((-10.2, 2.4), (-3.8, 3.2), (1.3, 1.1), (4.1, 1.1)):
        m.box(x, 18.7, top, wide, 1.6, 1.2, steel)
    fan(m, -3.8, 18.7, top+1.2, .6)
    w = m.wall((EAST, NORTH), (WEST, NORTH))
    for s, wide in ((5.5, 5), (13, 5), (21.6, 2.2)):
        w.panel(s, 0, wide, 3.5, dark, .05)


def build(m):
    base = [(WEST, SHOP), (EAST, SHOP), (EAST, REAR), (WEST, REAR)]
    m.sides(base, -1.5, base, FIRST, buff)
    office = [(WEST, PANE), (EAST, PANE), (EAST, REAR), (WEST, REAR)]
    walls = m.walls(office)
    for w in walls[1:]:
        m.quad(w.pt(0, FIRST-.12), w.pt(w.length, FIRST-.12), w.pt(w.length, ROOF), w.pt(0, ROOF), buff)
    m.cap(office, ROOF, gravel)
    shops(m)
    grid(m)
    openings(m, (WEST, REAR), (WEST, PANE), 0, 9, 1.6, 1)
    # The corner building covers the rest of the east wall.
    openings(m, (EAST, 6.8), (EAST, REAR), 0, 2, .8, 2)
    openings(m, (EAST, REAR), (WEST, REAR), 1, 7, 1.5, 3)
    roof(m)
    rear(m)
