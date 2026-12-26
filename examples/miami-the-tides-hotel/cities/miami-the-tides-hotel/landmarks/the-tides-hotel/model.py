"""The Tides Hotel, 1220 Ocean Drive, Miami Beach. Ocean front on negative Y."""
from math import cos, pi, sin, sqrt
from art import ashlar, glass, leaf, metal, pavers, rectangle, warm


PLACE = dict(name="The Tides Hotel", at=[-80.13037704, 25.783072247], angle=82,
             group="attraction", view=[0, -2, 24, 18.55, 62, -62], detail=62,
             replace=[[-13.6, -9.75, 13.6, 21.2]],
             lot=dict(ground=[-15.1, -19.3, 15.1, 21.8], surface="plaza"))

STUCCO = "eee4d3"
BAND = "f5ecdd"
SHADE = "d9cdba"
TRIM = "faf5ea"
KEYSTONE = ashlar("d9c8ac")
CORAL = "dba995"
ROOF = "d5d2c8"
GRAVEL = "c1beb4"
PANE = glass("668f96")
DEEP = glass("3b555e")
IRON = metal("6e7475")
STEP = "e3d8c3"
PAVING = pavers("cfc0a8")

HALF, BACK, FRONT = 13.55, 8.45, -8.45     # hotel slab, survey
PYLON, PYLON_Y = 6.12, -8.72               # tall centre
SHOULDER = 9.35
FLOOR, RISE = 7.05, 3.15                   # third storey and storey height
WING, WING_TOP = 29.1, 30.3
NECK, NECK_TOP = 31.8, 32.3
DECK, CROWN = 35.9, 37.1


def occupied(face, bay, floor):
    """The same scattered rooms at both levels of detail."""
    return (face*17 + bay*13 + floor*29 + bay*floor*7) % 19 < 3


def block(m, x0, y0, x1, y1, z, top, tint=STUCCO, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=False)


def parapet(m, x0, y0, x1, y1, z, top, t=.32, tint=STUCCO):
    """Raised edge around a roof. The deck stays visible inside."""
    outer = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    inner = [(x0+t, y0+t), (x1-t, y0+t), (x1-t, y1-t), (x0+t, y1-t)]
    m.sides(outer, z, outer, top, tint)
    m.sides(inner[::-1], z, inner[::-1], top, tint)
    m.cap(outer, top, TRIM, holes=[inner])


def window(m, w, s, z, wide, high, lamp, out=.05, bars=2):
    """Casements in a pale frame. Few bars, so that they stay calm at a distance."""
    if m.detail:
        w.panel(s, z-.07, wide+.16, high+.14, TRIM, out)
        w.panel(s, z, wide, high, warm("d6b382") if lamp else PANE, out+.035)
        for i in range(bars):
            w.panel(s+wide*((i+1)/(bars+1)-.5), z, .065, high, TRIM, out+.065)
        if wide > 1.2:
            w.panel(s, z+high*.6, wide, .055, TRIM, out+.065)
    else:
        w.panel(s, z, wide, high, warm("d6b382") if lamp else PANE, out+.05)


def slab(m):
    """The stepped hotel tower, all levels from the survey."""
    block(m, -HALF, FRONT, HALF, BACK, 0, WING, cap=ROOF)
    parapet(m, -HALF, FRONT, HALF, BACK, WING, WING_TOP)
    # Glazed shoulders either side of the pylons.
    block(m, -SHOULDER, FRONT+.02, -PYLON, -.9, WING, NECK, cap=ROOF)
    block(m, PYLON, FRONT+.02, SHOULDER, 4.2, WING, NECK, cap=ROOF)
    for s, end in ((-1, -.9), (1, 4.2)):
        a, b = sorted((s*(SHOULDER+.12), s*PYLON))
        block(m, a, FRONT-.14, b, end, NECK, NECK_TOP, TRIM, cap=ROOF)
    # Raised room behind the north parapet and small plant boxes to the south.
    block(m, SHOULDER, -3.1, 13.2, 4.2, WING, NECK+.55, cap=ROOF)
    block(m, -7.8, -1.1, -PYLON, 4.3, WING, 35.2, cap=ROOF)
    block(m, -12.1, 2.7, -9.8, 6.2, WING, 31.3, SHADE, cap=GRAVEL)
    block(m, -PYLON, PYLON_Y, PYLON, BACK+.03, WING if not m.detail else 0, DECK, cap=ROOF)
    parapet(m, -PYLON, PYLON_Y, PYLON, BACK+.03, DECK, CROWN)
    # Low plant enclosures on the main roof.
    block(m, -1.7, 1.4, 3.8, 4.4, DECK, 39.2, SHADE, cap=GRAVEL)
    block(m, -1.7, 4.4, 5.3, 7.5, DECK, 38.1, STUCCO, cap=GRAVEL)
    if m.detail:
        for i in range(5):
            m.column(-.7+i*.93, 2.9, 39.2, .34, .22, IRON, 8)
        for x in (-4.9, -3.4):
            m.box(x, 5.9, DECK, 1.05, 1.5, 1.1, IRON, bottom=False)


def lookout(m):
    """North roof tower, its pyramid cap and the fluted fin beside it."""
    x0, y0, x1, y1 = 5.35, -3.95, 10.4, 3.75
    block(m, x0, y0, x1, y1, WING, 41, cap=ROOF)
    parapet(m, x0, y0, x1, y1, 41, 42.05, .28)
    cx, cy = 7.72, -.32
    block(m, cx-1.95, cy-1.95, cx+1.95, cy+1.95, 41, 44.2, BAND, cap=False)
    m.prism(rectangle(cx, cy, 4.34, 4.34), 44.2, 47.05, TRIM, roof=rectangle(cx, cy, .22, .22), bottom=True)
    # The fin crosses the tower's north face.
    block(m, 9.52, .95, 10.72, 2.25, NECK, 47.75, BAND, cap=TRIM)
    for j, w in enumerate(m.walls(rectangle(cx, cy, 3.9, 3.9))):
        w.panel(1.95, 41.9, .95, 1.6, DEEP, .05)
    if m.detail:
        w = m.wall((10.72, .95), (10.72, 2.25))
        for s in (.33, .65, .97):
            w.panel(s, 32.8, .1, 14.4, SHADE, .03)
        w = m.wall((x0, y0), (x1, y0))
        window(m, w, 2.5, 37.7, 1.3, 1.5, False)
        w = m.wall((x1, y0), (x1, y1))
        window(m, w, 2.2, 33.4, 1.15, 1.4, False)


def front(m):
    w = m.wall((-HALF, FRONT), (HALF, FRONT))
    for side in (-1, 1):
        for f in range(7):
            z = FLOOR+RISE*f
            bay = 0 if side < 0 else 6
            window(m, w, HALF+side*12.18, z+.9, 1.95, 1.45, occupied(0, bay, f))
            window(m, w, HALF+side*7.72, z+.9, 1.95, 1.45, occupied(0, bay+side*-1, f))
            # Broad raised courses tie each pair of rooms around the corner.
            top = z+.78
            if f:
                m.box(side*11.78, FRONT-.05, top-1.36, 3.64, .22, 1.36, BAND, bottom=m.detail)
        m.box(side*11.78, FRONT-.05, WING-.62, 3.64, .22, 1.5, BAND, bottom=False)
        # Long clerestory of the shoulder.
        window(m, w, HALF+side*7.72, 29.95, 2.85, 1.45, side > 0, bars=5)
        if m.detail:
            m.box(side*9.55, FRONT-.05, 7.1, .13, .2, 21.6, SHADE, bottom=False)
            for t in (9.0, 6.44):
                m.box(side*t, FRONT-.03, 13.15, .09, .12, 15.4, BAND, bottom=False)
    c = m.wall((-PYLON, PYLON_Y), (PYLON, PYLON_Y))
    if not m.detail:
        # Lower face of the centre, drawn once here in the overview.
        block(m, -PYLON, PYLON_Y, PYLON, FRONT, 10.6, WING, cap=False)
    # Four tall stucco pilasters.
    for x in (-5.56, -2, 2, 5.56):
        wide = 1.1 if abs(x) > 3 else 1.82
        m.box(x, PYLON_Y-.12, 13.15, wide, .3, 19.6, STUCCO, top=False, bottom=False)
    for i, x in enumerate((-4, 0, 4)):
        s = PYLON+x
        window(m, c, s, 11.1, 1.95, 1.4, occupied(1, i, 0))
        for f in range(2, 8):
            z = FLOOR+RISE*f
            high = 2.0 if f == 7 else 1.45
            sill = z+(.35 if f == 7 else .9)
            window(m, c, s, sill, 1.92, high, occupied(1, i, f))
            if m.detail:
                # Three slats fill the spandrel below each room.
                base = z-.62 if f > 2 else 13.2
                for k in range(3):
                    c.panel(s, base+.17+k*.42, 1.88, .27, BAND, .06)
                c.panel(s, base+.1, .1, 1.24, STUCCO, .085)
        # Rooms in the frieze.
        window(m, c, s, 33.45, 1.92, 1.42, occupied(1, i, 9))
    m.box(0, PYLON_Y-.12, 32.6, 12.3, .32, .2, TRIM)
    m.box(0, PYLON_Y-.14, 35.35, 12.3, .32, 1.76, BAND)
    for x in (-5.63, -2, 2, 5.63):
        m.box(x, PYLON_Y-.1, 32.8, .98 if abs(x) > 3 else 1.5, .24, 2.55, STUCCO, top=False, bottom=False)
    # Ledge carrying the four small floodlights.
    m.box(0, PYLON_Y-.28, 12.92, 13.5, .92, .22, TRIM)
    for x in (-5.56, -2, 2, 5.56):
        if m.detail:
            m.column(x, PYLON_Y-.52, 13.14, .13, .34, IRON, 8, .17)
        # Brightest at the ledge, then fading up the plain stucco.
        for z, reach, tint in ((14.0, 4.6, "ffd296"), (18.3, 5.4, "b08a58"), (23.4, 6.2, "694f31")):
            m.light(x, PYLON_Y-.7, z, reach, tint)


def portico(m):
    """Keystone frame with three tall bays. The broad panel above stays blank."""
    y, back, half = -9.72, PYLON_Y+.02, 6.45
    top, soffit = 10.85, 9.35
    piers = ((-5.72, 1.46), (-1.82, .76), (1.82, .76), (5.72, 1.46))
    for x, wide in piers:
        m.box(x, (y+back)/2, 1.3, wide, back-y, soffit-1.3, KEYSTONE, top=False, bottom=False)
    m.box(0, (y+back)/2, soffit, 2*half, back-y, top-soffit, KEYSTONE)
    if m.detail:
        for x in (-5.72, 5.72):
            for i in range(7):
                m.box(x, y-.02, 2.35+i*1.06, 1.5, .08, .05, "a99678")
        for z in (soffit+.03, top-.09):
            m.box(0, y-.02, z, 12.94, .08, .06, "b7a487")
    w = m.wall((-PYLON, back), (PYLON, back))
    for i, (x, wide) in enumerate(((-3.6, 2.78), (0, 2.88), (3.6, 2.78))):
        s = PYLON+x
        window(m, w, s, 7.92, 1.98, 1.38, i == 2)
        w.panel(s, 4.35, 1.92, 2.72, CORAL, .07)
        n = 18 if m.detail else 8
        port = [w.pt(s+.49*cos(2*pi*k/n), 5.72+.49*sin(2*pi*k/n), .13) for k in range(n)]
        ring = [w.pt(s+.63*cos(2*pi*k/n), 5.72+.63*sin(2*pi*k/n), .1) for k in range(n)]
        for k in range(1, n-1):
            m.tri(ring[0], ring[k], ring[k+1], TRIM)
            m.tri(port[0], port[k], port[k+1], DEEP)
        # Curved balconies between the piers.
        n = 8 if m.detail else 3
        for z, h, reach in ((7.12, .42, .86), (4.0, .27, .62)):
            curve = [(x+wide*(k/n-.5), back-.12-reach*sqrt(max(0, 1-(2*k/n-1)**2*.76))) for k in range(n+1)]
            m.prism([*curve, (x+wide/2, back), (x-wide/2, back)], z, z+h, TRIM, bottom=True)
        # Doors, with the lobby lit behind the middle pair.
        w.panel(s, 1.3, 2.15, 2.6, warm("dbb179") if i == 1 else DEEP, .08)
        if m.detail:
            for t in (-1.04, 0, 1.04):
                w.panel(s+t, 1.3, .09, 2.6, TRIM, .13)
            w.panel(s, 3.32, 2.15, .08, TRIM, .13)
            for t in (-1.08, 1.08):
                w.box(s+t, 4.27, .13, .24, 2.85, TRIM, .1)
    m.light(0, y-.4, 2.6, 5.2, "ffce91")


def sides(m):
    """Bays on the side walls and back. Rear openings are estimates."""
    north = ((3.05, 1.9), (6.6, .78), (8.55, .78), (11.3, .78), (14.5, 1.6))
    south = ((2.4, 1.5), (5.7, .78), (8.4, .78), (10.1, .78), (15.05, 1.65))
    for j, (w, bays) in enumerate(((m.wall((HALF, FRONT), (HALF, BACK)), north),
                                   (m.wall((-HALF, BACK), (-HALF, FRONT)), south))):
        for i, (s, wide) in enumerate(bays):
            for f in range(7):
                lamp = occupied(2+j, i, f)
                if m.detail or lamp or wide > 1:
                    window(m, w, s, FLOOR+RISE*f+(.9 if wide > 1 else 1.2), wide,
                           1.45 if wide > 1 else 1.1, lamp, bars=2 if wide > 1 else 1)
        if m.detail:
            # Courses return around the front corners.
            s = 1.9 if j == 0 else w.length-1.9
            for f in range(1, 8):
                w.box(s, FLOOR+RISE*f-.58, 3.8, .2, 1.36, BAND, .03)
    w = m.wall((HALF, BACK), (-HALF, BACK))
    for i in range(8):
        s = 1.85+i*3.342
        for f in range(7):
            lamp = occupied(4, i, f)
            if m.detail or lamp or i % 2 == 0:
                window(m, w, s, FLOOR+RISE*f+.9, 1.5, 1.45, lamp, .08)
    for i in range(3):
        window(m, w, HALF+(i-1)*3.6, 32.9, 1.6, 1.5, i == 0, .08)
    # Upper side walls of the tall centre.
    for a, b in (((-PYLON, BACK), (-PYLON, PYLON_Y)), ((PYLON, PYLON_Y), (PYLON, BACK))):
        w = m.wall(a, b)
        s = w.length-1.7 if a[0] < 0 else 1.7
        window(m, w, s, 33.45, 1.5, 1.42, False)


def street_rooms(m):
    """Glazed bay to the south and paired eyebrows to the north."""
    bow = [(-13.25, FRONT), (-13.25, -8.72), (-12.2, -9.28), (-7.6, -9.28), (-6.5, -8.72), (-6.5, FRONT)]
    m.prism(bow, .55, 6.3, STUCCO, cap=False)
    for w in m.walls(bow)[1:4]:
        n = 3 if w.length > 3 else 1
        for i in range(n):
            s = w.length*(i+.5)/n
            wide = w.length/n-.2
            if m.detail:
                w.panel(s, 1.42, wide+.12, 4.58, TRIM, .03)
                for z, h in ((1.5, 1.95), (3.57, 1.05), (4.74, 1.18)):
                    w.panel(s, z, wide, h, warm("cfac7c") if i == 1 and z < 2 else PANE, .06)
                w.panel(s, 1.5, .06, 4.42, TRIM, .09)
            else:
                w.panel(s, 1.5, wide, 4.42, PANE, .06)
    m.box(-10.35, -8.7, 6.3, 8.4, 1.6, .25, TRIM)
    w = m.wall((6.45, FRONT), (HALF, FRONT))
    for z in (4.55, 6.3):
        m.box(10.45, -8.62, z, 8.0, 1.75, .25, TRIM)
    for i in range(4):
        s = .95+i*1.72
        window(m, w, s, 5.05, 1.1, 1.08, i == 2, bars=1)
        window(m, w, s, 1.65, 1.1, 2.2, i == 0, bars=1)


def terrace(m):
    """Cafe terrace up to the lot line. Public sidewalk belongs to the map."""
    y = -18.75
    for a, b in ((-14.6, -5.6), (5.8, 14.6)):
        block(m, a, y, b, FRONT, 0, .55, STEP, cap=PAVING)
    block(m, -5.6, -14.95, 5.8, -8.5, 0, 1.3, STEP, cap=PAVING)
    block(m, -5.6, -18.25, 5.8, -14.95, 0, .5, STEP, cap=PAVING)
    n = 3 if m.detail else 1
    for i in range(n):
        h = .8*(n-i)/(n+1)
        block(m, -5.6, -14.95-.36*(i+1), 5.8, -14.95-.36*i, .5, .5+h, STEP)
    for i in range(2 if m.detail else 1):
        block(m, -5.6, -18.25-.34*(i+1), 5.8, -18.25-.34*i, 0, .34-.16*i, STEP)
    # Balustrades and round end piers beside the steps.
    for a, b in ((-14.6, -6.3), (6.5, 14.6)):
        x, wide = (a+b)/2, b-a
        m.box(x, y, 0, wide, .34, .78, BAND, bottom=False)
        m.box(x, y, 1.24, wide, .42, .17, TRIM)
        count = 14 if m.detail else 5
        for i in range(count):
            m.box(a+wide*(i+.5)/count, y, .78, .2 if m.detail else .3, .22, .46, BAND, top=False, bottom=False)
    for x in (-5.95, 6.15):
        m.column(x, y+.1, 0, .62, 1.5, BAND, 16 if m.detail else 8)
        m.box(x, -11.9, .55, .4, 6.0, 1.15, BAND, bottom=False)
        m.column(x, -14.95, .5, .62, 1.35, BAND, 16 if m.detail else 8)
        # Lantern on each inner pier.
        m.box(x, -14.95, 1.85, .46, .46, 1.05, warm("e8c58f"), top=IRON, bottom=False)
        m.column(x, -14.95, 2.9, .4, .42, IRON, 4, 0, phase=pi/4)
        m.light(x, -14.95, 2.5, 3.1, "ffd193")
    hedge = leaf("58764b")
    for a, b in ((-14.1, -6.9), (7.1, 14.1)):
        m.box((a+b)/2, -18.05, .55, b-a, .65, .72, hedge, bottom=False)
    # Four date palms stood in the survey, near these positions.
    for x, y0, h in ((-10.1, -13.3, 9.1), (10.6, -13.2, 9.4), (-8.6, -17.0, 5.2), (9.3, -17.0, 5.0)):
        m.tree(x, y0, .55, h, "palm")
    if m.detail:
        for x, y0, z in ((-3.8, -12.7, 1.3), (3.9, -12.7, 1.3), (-12.5, -15.7, .55), (12.7, -15.8, .55)):
            m.column(x, y0, z, .05, 2.15, "76604b", 5)
            m.column(x, y0, z+2.1, 1.6, .75, "eadfc9", 8, .08, phase=pi/8)
            m.column(x, y0, z, .48, .72, "8a7058", 8)
        for x in (-2, 2):
            m.column(x, -10.6, 1.3, .32, .72, BAND, 10, .5)
            m.ellipsoid(x, -10.6, 2.35, .52, .52, .5, hedge, 7, 4)


def rear(m):
    """Low back building, open court and the roof of its north passage."""
    y = 21.2
    block(m, -HALF, BACK, HALF, y, 0, 3.05, cap=False)
    # Court floor below the surrounding deck.
    x0, y0, x1, y1 = -5.1, 12.0, 8.2, 16.2
    m.cap([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 3.05, PAVING)
    outer = [(-HALF, BACK), (HALF, BACK), (HALF, y), (-HALF, y)]
    inner = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.sides(outer, 3.05, outer, 4.35, STUCCO)
    m.sides(inner[::-1], 3.05, inner[::-1], 4.35, STUCCO)
    m.cap(outer, 4.35, ROOF, holes=[inner])
    block(m, -HALF, 10.3, -9.7, 17.2, 4.35, 8.0, cap=ROOF)
    block(m, 9.65, BACK, HALF, y, 4.35, 8.15, cap=ROOF)
    hedge = leaf("5b7a50")
    for x, y0, wide in ((.8, 19.0, 11.4), (.1, 10.3, 11.0)):
        m.box(x, y0, 4.35, wide, 1.35, .85, SHADE, bottom=False)
        count = 6 if m.detail else 3
        for i in range(count):
            m.ellipsoid(x+wide*((i+.5)/count-.5), y0, 6.1, wide/count*.56, .9, 1.35, hedge, 7 if m.detail else 5, 4)
    w = m.wall((HALF, y), (-HALF, y))
    for i in range(6):
        w.panel(2.6+i*4.38, .25, 2.2, 2.3, SHADE if i % 2 else DEEP, .05)
    for i in range(2):
        w.panel(1.1+i*1.7, 5.5, 1.1, 1.2, PANE, .05)
    c = m.wall((-9.7, 10.3), (-9.7, 17.2))
    c.row(3, 5.05, 2.0, 1.4, lambda i: warm("cfac7c") if i == 1 else PANE, .6)


def build(m):
    slab(m)
    lookout(m)
    front(m)
    portico(m)
    sides(m)
    street_rooms(m)
    terrace(m)
    rear(m)
