"""The former Northern Life Tower, Third Avenue and University Street, Seattle.

Third Avenue runs along -Y and University Street along -X. Every floor above the
fourth shares one 3.277 m module, which lands on all of the surveyed roofs.
"""
from art import ashlar, brass, brick, glass, metal, rectangle, warm, washed

PLACE = dict(name="Seattle Tower", at=[-122.335445, 47.607691], angle=-58.5,
             group="attraction", view=[0, -2, 49, 18.0, 57, 112], detail=80,
             replace=[[(-17.9, -16.9), (17.9, -16.9), (17.9, 17.1), (-17.9, 17.1)]],
             lot=dict(ground=[-18.7, -17.8, 18.05, 17.3], surface="plaza"))

# Heather brown at the pavement, light tan at the crown.
SHADES = [(0, "6b5247"), (14, "72584b"), (21, "795e50"), (28, "806555"), (35, "886c5a"),
          (42, "907460"), (49, "987c67"), (56, "a1856e"), (63, "ab8f77"), (70, "b69a81"),
          (77, "c1a68c"), (84, "ccb298"), (91, "d6bea5")]
GRANITE = ashlar("a07d74")
TERRA = ashlar("977059")
CARVED = ashlar("8b8278")
CREST = ashlar("b3937a")
GLASS = glass("36424c")
SHADE = glass("4a5055")
BRONZE = brass("6f5338")
ROOF = washed("847d74")
FLOOR, BASE = 3.277, 14.0
RECESS = .62

XS = (-14.6, -9.6, -4.55, .35, 5.25, 10.3, 15.2)      # seven bays on Third Avenue
YS = (-13.45, -8.93, -4.42, .1, 4.62, 9.13, 13.65)    # and on University Street
OPEN = 2.5


def bands(z, top, every=1):
    shades = SHADES[::every]
    edges = [a for a, _ in shades] + [999]
    for (a, tint), b in zip(shades, edges[1:]):
        if min(b, top) - max(a, z) > .01:
            yield max(a, z), min(b, top), tint


def tone(z):
    return next(t for a, t in reversed(SHADES) if z >= a)


def solid(m, x0, y0, x1, y1, z, top, cap=None):
    """A block of graded brick. Give cap=False when a roof is drawn apart."""
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for a, b, tint in bands(z, top, 1 if m.detail else 3):
        m.sides(ring, a, ring, b, brick(tint))
    if cap is not False:
        m.cap(ring, top, cap or brick(tone(top)))


def roof(m, x0, y0, x1, y1, z, top, tint=ROOF, t=.42):
    """Flat deck behind a parapet that rises to `top`."""
    outer = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    inner = [(x0+t, y0+t), (x1-t, y0+t), (x1-t, y1-t), (x0+t, y1-t)]
    m.cap(outer, top, ashlar(tone(top)), holes=[inner[::-1]])
    m.sides(inner[::-1], z, inner[::-1], top, brick(tone(z)))
    m.cap(inner, z, tint)


def rib(face, s, w, z, top, depth=RECESS, out=0., paint=None, back=None):
    """A pier in front of the recessed wall: face, two reveals and a top.
    Give `back` where the pier rises clear of the wall behind it."""
    a, b = s-w/2, s+w/2
    for lo, hi, tint in ([(z, top, None)] if paint else bands(z, top, 1 if face.model.detail else 3)):
        p = paint or brick(tint)
        for (s1, o1), (s2, o2) in (((a, out-depth), (a, out)), ((a, out), (b, out)), ((b, out), (b, out-depth))):
            face.model.quad(face.pt(s1, lo, o1), face.pt(s2, lo, o2), face.pt(s2, hi, o2), face.pt(s1, hi, o1), p)
    face.model.quad(face.pt(a, top, out), face.pt(b, top, out), face.pt(b, top, out-depth),
                    face.pt(a, top, out-depth), paint or ashlar(tone(top)))
    if back is not None:
        face.model.quad(face.pt(b, back, out-depth), face.pt(a, back, out-depth),
                        face.pt(a, top, out-depth), face.pt(b, top, out-depth), brick(tone(back)))


def occupied(seed, bay, k):
    h = (seed*37 + bay*53 + k*29 + bay*k*17 + seed*k*7) % 97
    return h % 19 < 3, h % 23 < 2


def pane(face, s, z, w, h, tint, out, arched):
    if not arched:
        return face.panel(s, z, w, h, tint, out)
    p = lambda x, y: face.pt(s+x*w/2, z+y, out)
    face.model.quad(p(-1, 0), p(1, 0), p(1, h-.42), p(-1, h-.42), tint)
    face.model.quad(p(-1, h-.42), p(1, h-.42), p(.45, h), p(-.45, h), tint)


def windows(face, s, floors, seed, arched=(), badge=None):
    """One bay. Two sashes a floor with a slim mullion pier between them."""
    m = face.model
    floors = list(floors)
    for k in floors:
        z = BASE+FLOOR*k+.98
        lit = occupied(seed, round(s*3), k)
        if m.detail:
            for on, t in zip(lit, (-.7, .7)):
                pane(face, s+t, z, .98, 1.92, warm("83745f") if on else GLASS, -RECESS+.05, k in arched)
            face.panel(s, z-1.2, OPEN-.08, 1.05, TERRA if k in arched else ashlar(tone(z)), -RECESS+.2)
        else:
            face.panel(s, z, OPEN-.12, 1.92, SHADE, -RECESS+.05)
            for on, t in zip(lit, (-.7, .7)):
                if on:
                    face.panel(s+t, z, .98, 1.92, warm("83745f"), -RECESS+.12)
    lo, hi = BASE+FLOOR*floors[0]-.2, BASE+FLOOR*(floors[-1]+1)-.3
    if m.detail:
        rib(face, s, .42, lo, hi, .42, -.2)
        if badge:
            z = BASE+FLOOR*badge+.1
            face.box(s, z, 1.25, .66, 1.05, CREST, -.02)
            face.box(s, z-.62, .56, .5, .62, TERRA, -.05)


def corners(m, x0, y0, x1, y1, z, top, w=1.5, which=(0, 1, 2, 3)):
    for i, (x, y) in enumerate(((x0+w/2, y0+w/2), (x1-w/2, y0+w/2), (x1-w/2, y1-w/2), (x0+w/2, y1-w/2))):
        if i in which:
            solid(m, x-w/2, y-w/2, x+w/2, y+w/2, z, top)


def face_pairs(m, x0, y0, x1, y1):
    """Front, south, back and north walls with bay centres as wall distances."""
    f, s, b, n = m.walls([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    return f, s, b, n


# Tower steps: inset, foot, top of the recessed wall, corner piers, middle piers.
X0, X1, Y0, Y1 = -8.2, 9.0, -17.0, 8.5
STEPS = [(0, 14., 70., 74.2, 78.4), (.85, 70., 79.7, 82.4, 84.8),
         (1.42, 79.7, 86.1, 87.7, 89.8), (2.15, 86.1, 92.4, 92.8, 93.6)]
FLOORS = [range(0, 17), range(17, 20), range(20, 22), range(22, 24)]


def tower(m):
    for step, ((d, foot, wall, edge, mid), floors) in enumerate(zip(STEPS, FLOORS)):
        x0, x1, y0, y1 = X0+d, X1-d, Y0+d, Y1-d
        r = RECESS
        deep, rear = (.9, 92.) if step == 3 else (1.55, None)
        solid(m, x0+r, y0+r, x1-r, y1-r, foot, wall, ROOF if step == 3 else None)
        corners(m, x0, y0, x1, y1, foot, edge, 2.25-d*.5)
        front, south, back, north = face_pairs(m, x0, y0, x1, y1)
        for x in (-2.1, 2.8):
            rib(front, x-x0, 2.3, foot, mid, deep, back=rear)
            rib(back, x1-x, 2.3, max(foot, 66.4), mid, deep, back=rear)
        for i in range(4):
            y = (YS[i]+YS[i+1])/2
            for face, s in ((south, y-y0), (north, y1-y)):
                rib(face, s, 2.0, foot, mid - (0 if i in (1, 2) else (.6 if rear else 1.5)), deep, back=rear)
        arched = (16,) if step == 0 else (23,) if step == 3 else ()
        badge = 14 if step == 0 else None
        for x in XS[2:5]:
            windows(front, x-x0, floors, 1, arched, badge)
            high = [k for k in floors if k >= 16]
            windows(back, x1-x, high, 2, arched)
        for i, y in enumerate(YS[:5]):
            # The rear bay disappears into the wing until its roof.
            seen = [k for k in floors if k >= (13 if i == 4 else 0)]
            windows(south, y-y0, seen, 3, arched, badge)
            windows(north, y1-y, seen, 4, arched, badge)
    crown(m)


def crown(m):
    x0, x1, y0, y1 = -3.75, 4.55, -12.4, 3.65
    solid(m, x0+.4, y0+.4, x1-.4, y1-.4, 92.4, 97.05, False)
    roof(m, x0+.4, y0+.4, x1-.4, y1-.4, 95.9, 97.05, ashlar("8d6759"), .5)
    corners(m, x0, y0, x1, y1, 92.4, 95.9, 1.35)
    walls = face_pairs(m, x0, y0, x1, y1)
    for j, face in enumerate(walls):
        places = (.5,) if j % 2 == 0 else (.27, .5, .73)
        for t in places:
            rib(face, face.length*t, 1.7, 92.4, 97.35 if t == .5 else 96.8, .4)
        gaps = (.32, .68) if j % 2 == 0 else (.17, .385, .615, .83)
        for i, t in enumerate(gaps):
            face.panel(face.length*t, 93.5, .92, 1.7, warm("83745f") if (i+j) % 5 == 4 else GLASS, -.34)
    # Plinths and thin conifer finials. Mast height follows the published 106.6 m.
    for y, plinth in ((-9.2, 98.75), (-4.4, 99.4), (.3, 98.9)):
        x = .55
        m.box(x, y, 95.9, 1.75, 1.75, plinth-95.9, ashlar("b19a80"), bottom=False)
        m.column(x, y, plinth, .1, 105-plinth, metal("56605c"), 4, cap=False)
        m.column(x, y, 103.3, .3, 3.3, metal("54645c"), 5, 0, False)
        if m.detail:
            for z, q in ((102.2, .5), (102.8, .41)):
                m.column(x, y, z, q, .95, metal("54645c"), 6, .06, False)


def wing(m):
    x0, x1, y0, y1, r = -18., 18., 2., 17.2, RECESS
    # The south wall is blank brick against the neighbour on the lot line.
    for a, b in ((x0+r, X0+r), (X1-r, x1)):
        solid(m, a, y0+r, b, y1-r, 14, 57.2, False)
        roof(m, a, y0+r, b, y1-r, 56.6, 57.2)
    solid(m, X0+r, 8, X1-r, y1-r, 14, 67., False)
    roof(m, X0+r, 8.3, X1-r, y1-r, 66.4, 67.)
    corners(m, x0, y0, x1, y1, 14, 58., 1.65)
    front, south, back, north = face_pairs(m, x0, y0, x1, y1)
    floors, top = range(0, 13), (12,)
    for i in range(6):
        x = (XS[i]+XS[i+1])/2
        middle = i in (1, 2, 3, 4)
        rib(back, x1-x, 2.3, 14, 68.3 if middle else 58.5, back=66.4 if middle else 56.6)
    for i in (0, 5):
        rib(front, (XS[i]+XS[i+1])/2-x0, 2.3, 14, 58.5, back=56.6)
    for i in (4, 5):
        rib(north, y1-(YS[i]+YS[i+1])/2, 2., 14, 58.5, back=56.6)
    for i, x in enumerate(XS):
        middle = i in (2, 3, 4)
        windows(back, x1-x, range(0, 16) if middle else floors, 5, (15,) if middle else top, 13 if middle else 10)
        if not middle:
            outer = i in (0, 6)
            windows(front, x-x0, range(1 if outer else 2, 13), 6, top, 10)
    for y in YS[4:]:
        windows(north, y1-y, floors, 7, top, 10)
    # Sides of the raised centre, above the wing roof.
    for face, seed in ((m.wall((X1, 8.5), (X1, y1)), 8), (m.wall((X0, y1), (X0, 8.5)), 9)):
        for s in (2.3, 6.4):
            windows(face, s, range(13, 16), seed, (15,))
        rib(face, 4.35, 1.6, 56.6, 68., back=66.4)
    for x in (X0, X1-1.5):
        solid(m, x, y1-1.5, x+1.5, y1, 56.6, 67.7)


def shoulders(m):
    """One-bay steps either side of the tower, at the third and fifth floors."""
    r = RECESS
    for side in (-1, 1):
        if side < 0:
            outer, inner = (-18., -13.2), (-13.2, X0+r)
        else:
            outer, inner = (13.85, 18.), (X1-r, 13.85)
        a = outer[0]+(r if side < 0 else -r)
        b = outer[1]+(r if side < 0 else 0)
        solid(m, a, Y0+r, b, 2+r, 14, 15.9, False)
        roof(m, a, Y0+r, b, 2+r, 15.3, 15.9)
        a, b = (inner[0]+r, inner[1]) if side < 0 else (inner[0], inner[1]-r)
        solid(m, a, Y0+r, b, 2+r, 14, 22.1, False)
        roof(m, a, Y0+r, b, 2+r, 21.2, 22.1)
        front = m.wall((-18, Y0), (18, Y0))
        i, o = (1, 0) if side < 0 else (5, 6)
        windows(front, XS[i]+18, (0, 1), 11)
        edge = outer[1] if side < 0 else outer[0]
        solid(m, edge if side < 0 else edge-1.45, Y0, edge+1.45 if side < 0 else edge, Y0+1.5, 14, 22.9)
        solid(m, -18 if side < 0 else 16.4, Y0, -16.4 if side < 0 else 18, Y0+1.6, 14, 16.5)
        flank = m.wall((edge, 2), (edge, Y0)) if side < 0 else m.wall((edge, Y0), (edge, 2))
        def at(y):
            return 2-y if side < 0 else y-Y0
        for q, y in enumerate(YS[:4]):
            windows(flank, at(y), (1,), 12+side)
            if q < 3:
                rib(flank, at((y+YS[q+1])/2), 2., 15.3, 22.8, back=21.2)
        if m.detail:
            # Terra cotta crests over each bay soften the parapets.
            for y in YS[:4]:
                flank.box(at(y), 21.35, 2.2, .3, .95, TERRA, -.45)
            for bay, z in ((i, 21.35), (o, 15.1)):
                front.box(XS[bay]+18, z, 2.3, .3, .95, TERRA, -.45)
    north = m.wall((-18, 17.2), (-18, -17))
    for q in range(4):
        y = (YS[q]+YS[q+1])/2
        rib(north, 17.2-y, 2., 14, 16.4, back=15.3)
        if m.detail:
            north.box(17.2-YS[q], 15.1, 2.2, .3, .95, TERRA, -.45)


def base_bay(face, s, seed, i, door=False, plain=False):
    m = face.model
    w = OPEN
    # Shopfront, carved second-floor bay, lintel and arched third-floor pair.
    face.panel(s, .35, w, 4.7, BRONZE, -.56)
    if plain:
        face.panel(s, .3, w-.25, 3.4, metal("5b5650"), -.5)
    else:
        glow = (i*5+seed) % 3 == 0 or door
        face.panel(s, .7, w-.3, 2.75, warm("b0906a") if glow else GLASS, -.5)
        if m.detail:
            face.panel(s, 3.85, w-.3, .95, GLASS, -.5)
            face.panel(s, .7, .1, 2.75, BRONZE, -.44)
        if door:
            face.box(s, 4.0, w+.5, .9, .42, BRONZE, -.05)
    face.panel(s, 5.5, w, 4., TERRA, -.52)
    if m.detail:
        for t in (-.62, .62):
            face.panel(s+t, 6.1, .82, 1.75, CARVED, -.46)
            face.panel(s+t, 7.95, .82, 1.05, GLASS, -.46)
        rib(face, s, .3, 5.5, 9.3, .3, -.24, TERRA)
    if m.detail:
        face.box(s, 9.25, w+.1, .75, 1.1, TERRA, -.3)
    else:
        face.panel(s, 9.25, w, 1.1, TERRA, -.1)
    lit = occupied(seed, i, 40)
    for on, t in zip(lit, (-.7, .7)):
        pane(face, s+t, 10.7, .98, 2.6, warm("83745f") if on else GLASS, -RECESS+.06, m.detail)
    if m.detail:
        rib(face, s, .42, 10.35, 14, .42, -.2)


def base(m):
    r = RECESS
    solid(m, -18+r, -17+r, 18, 17.2-r, 0, 14, False)
    front, south, back, north = face_pairs(m, -18., -17., 18., 17.2)
    for face, stations, total, seed in ((front, [x+18 for x in XS], 36., 1),
                                        (back, [18-x for x in XS[::-1]], 36., 2),
                                        (north, [17.2-y for y in YS[::-1]], 34.2, 3)):
        joints = [0]+[v for s in stations for v in (s-OPEN/2, s+OPEN/2)]+[total]
        for i in range(0, len(joints), 2):
            a, b = joints[i:i+2]
            rib(face, (a+b)/2, b-a, 0, 5.2, r+.06, .06, GRANITE)
            rib(face, (a+b)/2, b-a, 5.2, 14)
        for i, s in enumerate(stations):
            base_bay(face, s, seed, i, seed == 1 and i == 3, seed == 2)
    # Entrance and shopfront light on the two street faces.
    m.light(*front.xy(18.35, 1.2), 2.6, 7, "ffcf94")
    for s in (3.4, 28.3):
        m.light(*front.xy(s, .8), 2.4, 5, "ffc98a")
    m.light(*north.xy(26, .8), 2.4, 5, "ffc98a")


def build(m):
    base(m)
    shoulders(m)
    wing(m)
    tower(m)
