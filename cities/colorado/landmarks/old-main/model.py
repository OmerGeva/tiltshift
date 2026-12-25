"""Old Main, Boulder. Original geometry from USGS lidar returns.

Plan points are written in the city's survey metres and shifted to the
centre of the building. Heights are above ground at that centre.
"""
from art import along, ashlar, brick, glass, metal, shingle, window

CX, CY = -370.5, 245.0
PLACE = dict(name="Old Main", at=[-105.2733392, 40.0092065], angle=0,
             group="attraction", view=[0, 0, 14, 19.5, 56, -32],
             # The size test counts depth from sea level. Ground here is near
             # 1650 m, so the usual 65 would never select the full mesh.
             detail=15, replace=[])

RED = brick("9f5b47")
DARK = brick("8a4a38")
STONE = "d0bfa2"
PLINTH = ashlar("b89a79")
WHITE = "e9e8e1"
DECK = "dcdcd6"
ROOF = shingle("6c625a")
LEAD = metal("93a0aa")
IRON = "2f3336"
GLASS = glass("3c4c57")
LOUVRE = "57503f"
ROOMS = window("51534b")

# Outside faces of the brickwork, counterclockwise.
WALLS = [(-388, 236.5), (-370, 236.5), (-370, 234.15), (-356.4, 234.15),
         (-352.85, 237.7), (-352.85, 243.9), (-356.6, 247.7),
         (-356.6, 253.85), (-362.5, 253.85), (-362.5, 256.1),
         (-379.9, 256.1), (-379.9, 253.85), (-388, 253.85)]
EAVES = [(-388.5, 236), (-370, 236), (-370, 233.65), (-356.2, 233.65),
         (-352.35, 237.5), (-352.35, 244.1), (-356.1, 247.9),
         (-356.1, 254.35), (-362, 254.35), (-362, 256.6),
         (-380.4, 256.6), (-380.4, 254.35), (-388.5, 254.35)]
FLOORS = ((3.5, 2.55), (8.1, 2.7), (12.45, 2.9))
NORTH = (-371.1, 255.35)
SOUTH = (-370.4, 236.05)


def L(p):
    return p[0]-CX, p[1]-CY


def ring(points):
    return [L(p) for p in points]


def octagon(c, h, cut):
    """A square of half width h with its corners cut back."""
    x, y = L(c)
    k = h-cut
    return [(x-k, y-h), (x+k, y-h), (x+h, y-k), (x+h, y+k),
            (x+k, y+h), (x-k, y+h), (x-h, y+k), (x-h, y-k)]


def opening(m, w, s, z, h, key, width=1.05, louvre=False, pointed=False):
    on = (key*37+key*key*11) % 100 < 24
    tint = LOUVRE if louvre else ROOMS if on else GLASS
    r = width/2
    spring = z+h-r
    if not m.detail:
        w.panel(s, z, width+.35, h+.3, STONE, .05)
        w.panel(s, z, width, h, tint, .1)
        return
    if pointed:
        arc = [(r, spring), (r*.62, spring+r*.75), (0, spring+r*1.45),
               (-r*.62, spring+r*.75), (-r, spring)]
    else:
        arc = [(r, spring), (r*.72, spring+r*.6), (0, spring+r*.92),
               (-r*.72, spring+r*.6), (-r, spring)]
    w.panel(s, z, width, spring-z, tint, .06)
    for a, b in zip(arc, arc[1:]):
        m.tri(w.pt(s, spring, .06), w.pt(s+a[0], a[1], .06), w.pt(s+b[0], b[1], .06), tint)
    # Stone hood with short returns and a raised point.
    lift = .5 if pointed else .42
    hood = [(r+.27, spring-.32), (r+.27, spring+r*.55), (0, arc[2][1]+lift),
            (-r-.27, spring+r*.55), (-r-.27, spring-.32)]
    inner = [(r, spring-.32), arc[1], arc[2], arc[3], (-r, spring-.32)]
    for a, b, c, d in zip(hood, hood[1:], inner[1:], inner):
        m.quad(w.pt(s+a[0], a[1], .11), w.pt(s+b[0], b[1], .11),
               w.pt(s+c[0], c[1], .11), w.pt(s+d[0], d[1], .11), STONE)
    if louvre:
        for i in range(int((spring-z)/.42)):
            w.panel(s, z+.18+i*.42, width*.9, .13, "8f856c", .1)
    else:
        w.panel(s, z, .06, spring-z+r*.8, "77705d", .09)
        w.panel(s, z+h*.48, width, .1, "77705d", .1)
    w.box(s, z-.16, width+.35, .24, .16, STONE, .1)


def buttress(m, w, s, top=13.2):
    w.box(s, -1.5, .72, .75, 9.1, RED, .2)
    w.box(s, 7.6, .72, .5, top-7.6, RED, .12)
    if m.detail:
        w.box(s, 7.6, .82, .8, .2, STONE, .22)
        w.box(s, top, .82, .6, .22, STONE, .14)


def facade(m):
    # Edge number, windows and buttresses, as distances along that wall.
    # Window numbers were counted by eye. Their spacing is an estimate.
    plan = {
        0: ((2.4, 4.4, 7.8, 9.6, 12.7), (.45, 6.1, 11.2)),
        2: ((4.1, 5.7, 9.2, 10.8), (7.4, 13.1)),
        3: ((2.5,), (.3, 4.7)),
        4: ((2.2, 4.0), ()),
        5: ((2.65,), (.3, 5.0)),
        6: ((2.2, 3.9), (5.8,)),
        7: ((2.1, 3.8), (.4,)),
        8: ((1.1,), ()),
        9: ((2.7, 14.0, 15.7), (.4, 17.0)),
        10: ((1.15,), ()),
        11: ((5.5,), (2.6, 7.7)),
        12: ((2.2, 3.8, 8.65, 13.4, 15.0), (.4, 6.2, 11.0, 16.95)),
    }
    pts = ring(WALLS)
    key = 3
    for i, (a, b) in enumerate(zip(pts, pts[1:]+pts[:1])):
        w = m.wall(a, b)
        spots, piers = plan.get(i, ((), ()))
        for n, (z, h) in enumerate(FLOORS):
            for s in spots:
                key += 1
                if i == 12 and n == 0 and s == 8.65:
                    continue
                opening(m, w, s, z, h, key)
        if m.detail:
            for s in spots:
                if not (i == 12 and s == 8.65):
                    w.panel(s, .35, 1.0, 1.05, GLASS, .2)
                    w.panel(s, 1.4, 1.35, .22, STONE, .21)
        for s in piers:
            buttress(m, w, s)
        if i == 1:
            continue
        # Belt course, dentils and brick corbels below the cornice.
        w.panel(w.length/2, 11.55, w.length, .2, STONE, .05)
        if m.detail:
            w.panel(w.length/2, 16.3, w.length, .16, "c9bfa8", .1)
            n = max(2, round(w.length/.95))
            for k in range(n):
                w.box((k+.5)*w.length/n, 15.75, .4, .22, .42, DARK, .1)


def slope(m, eave, deck, z, top):
    """Shingle slopes around a flat membrane deck, with pale hip flashing."""
    a, b = ring(eave), ring(deck)
    m.sides(a, z, b, top, ROOF)
    m.cap(b, top, DECK)
    return a, b


def roof(m):
    m.prism(ring(EAVES), 16.5, 17.08, WHITE, bottom=True)
    z = 17.08
    parts = [
        ([(-388, 236.5), (-369, 236.5), (-369, 253.85), (-388, 253.85)],
         [(-382.7, 242), (-369, 242), (-369, 248.4), (-382.7, 248.4)], 20.05, (0, 3)),
        ([(-379.9, 238), (-362.5, 238), (-362.5, 256.1), (-379.9, 256.1)],
         [(-375.9, 243.4), (-366.4, 243.4), (-366.4, 251.3), (-375.9, 251.3)], 20.8, (2, 3)),
        ([(-369, 242.2), (-356.6, 242.2), (-356.6, 253.85), (-369, 253.85)],
         [(-369, 242.2), (-362.1, 242.2), (-362.1, 248.4), (-369, 248.4)], 20.05, (2,)),
        ([(-369, 234.15), (-356.4, 234.15), (-352.85, 237.7),
          (-352.85, 243.9), (-356.6, 247.7), (-369, 247.7)],
         [(-369, 239.6), (-358.66, 239.6), (-358.3, 239.96),
          (-358.3, 241.64), (-358.85, 242.2), (-369, 242.2)], 20.05, (1, 2, 3, 4)),
    ]
    for eave, deck, top, hips in parts:
        a, b = slope(m, eave, deck, z, top)
        if m.detail:
            for i in hips:
                m.beam((*a[i], z+.02), (*b[i], top+.02), .11, WHITE, 4)


def chimneys(m):
    # Small patterned stacks, corner stubs, then the broad flues.
    for x, y, top in ((-386.9, 248.8, 19.6), (-387, 241.6, 19.6),
                      (-381.6, 242.5, 21.75), (-354, 242.5, 19.5),
                      (-359.2, 247.4, 19.5), (-363.6, 234.9, 19.6),
                      (-358, 234.8, 19.4)):
        x, y = L((x, y))
        base = 20 if top > 21 else 17.1
        m.box(x, y, base, .85, .85, top-base-.45, WHITE, bottom=False)
        m.box(x, y, top-.45, 1.0, 1.0, .45, RED)
        if m.detail:
            m.box(x, y, base, 1.15, 1.15, .4, WHITE, bottom=False)
            for dx, dy, w, d in ((0, 0, .89, .3), (0, 0, .3, .89)):
                m.box(x+dx, y+dy, top-1.3, w, d, .55, RED, bottom=False)
    for x, y, top in ((-387.3, 253.1, 18.35), (-387.3, 236.9, 18.35),
                      (-357.3, 253.2, 18.5), (-353.5, 243.8, 18.35),
                      (-353.5, 237.6, 18.35), (-356.9, 234.7, 18.3)):
        m.box(*L((x, y)), 17.1, .8, .8, top-17.1, RED, bottom=False)
    for x, y, w, d, top in ((-378.5, 247.3, 2.4, 1.7, 23.2),
                            (-368.7, 242.4, 2.3, 2.3, 23.6),
                            (-363.4, 246.6, 1.3, 1.3, 22.0)):
        x, y = L((x, y))
        m.box(x, y, 19.9, w, d, top-20.2, RED, bottom=False)
        m.box(x, y, top-.3, w+.2, d+.2, .3, WHITE)
        if m.detail and w > 2:
            for a, b in (((x-w/2, y-d/2), (x+w/2, y-d/2)), ((x+w/2, y+d/2), (x-w/2, y+d/2)),
                         ((x-w/2, y+d/2), (x-w/2, y-d/2)), ((x+w/2, y-d/2), (x+w/2, y+d/2))):
                q = m.wall(a, b)
                for k in range(3):
                    q.arch(q.length*(k+.5)/3, 20.8, .36, 1.7, WHITE, .04, 4)
    for x, y, w, d, top in ((-375.3, 247.2, 3.8, 1.7, 22.35),
                            (-371.2, 245.2, 2.9, 2.7, 22.4),
                            (-373.4, 242.2, 1.4, 2.2, 21.9),
                            (-368.4, 246.8, 1.2, 1.2, 22.5)):
        x, y = L((x, y))
        m.box(x, y, 20, w, d, top-20, metal("d9d6c8"), bottom=False)
        if m.detail:
            m.column(x, y, top, min(w, d)*.32, .06, "777b7a", 10)


def north_tower(m):
    x, y = L(NORTH)
    low, neck = octagon(NORTH, 3.1, .12), octagon(NORTH, 2.75, 1.35)
    m.prism(low, -1.5, 18.1, RED, cap=False)
    m.sides(low, 18.1, neck, 19.5, RED)
    m.prism(neck, 19.5, 25, RED, cap=False)
    faces = m.walls(low)
    front = faces[4]
    for side in (-1, 1):
        px, py = x+side*3.05, y+3.05
        m.box(px, py, -1.5, 1.0, 1.0, 9.3, RED)
        m.box(px, py, 7.8, .86, .86, 12.2, RED)
        m.box(px, py, 20, 1.0, 1.0, .3, STONE)
        if m.detail:
            for z in (7.8, 13.2, 16.7):
                m.box(px, py, z, 1.06, 1.06, .2, STONE)
    for n, (z, h) in enumerate(FLOORS[1:]):
        for s in (-.95, .95):
            opening(m, front, front.length/2+s, z, h+n*.25, 51+n*5+int(s > 0), pointed=n == 1)
    # Stepped stone and brick tabs where the shaft leaves the roof.
    if m.detail:
        for i in (2, 4, 6):
            w = faces[i]
            for k in range(5):
                s = w.length/2+(k-2)*.98
                w.box(s, 17.25, .5, .36, 1.0, RED, .12)
                w.box(s, 18.25, .56, .44, .2, STONE, .12)
                w.box(s, 17.1, .5, .36, .16, STONE, .12)
    else:
        for i in (2, 4, 6):
            w = faces[i]
            w.panel(w.length/2, 18.1, w.length-.5, .3, STONE, .05)
    # Pointed main entrance.
    s = front.length/2
    front.panel(s, 2.35, 2.45, 2.9, STONE, .1)
    front.panel(s, 2.35, 1.85, 2.7, "38444a", .16)
    for a, b, tint, out in ((1.22, 2.0, STONE, .1), (.92, 1.5, "38444a", .16)):
        z = 5.25 if out == .1 else 5.05
        for p, q in zip([(a, 0), (a*.62, b*.6), (0, b), (-a*.62, b*.6)],
                        [(a*.62, b*.6), (0, b), (-a*.62, b*.6), (-a, 0)]):
            m.tri(front.pt(s, z, out), front.pt(s+p[0], z+p[1], out),
                  front.pt(s+q[0], z+q[1], out), tint)
    for i, w in enumerate(m.walls(neck)):
        if i % 2 == 0:
            opening(m, w, w.length/2, 20.3, 3.1, 0, .85, True, True)
        elif m.detail:
            w.panel(w.length/2, 21.9, w.length*.9, .22, STONE, .06)
    # Tall mansard, iron cresting and mast.
    lip, crown = octagon(NORTH, 3.2, 1.5), octagon(NORTH, 2.15, 1.0)
    m.prism(octagon(NORTH, 2.95, 1.42), 24.75, 25.05, WHITE, cap=False, bottom=True)
    m.prism(lip, 25.05, 25.35, "6b6459", cap=False, bottom=True)
    knee = octagon(NORTH, 2.8, 1.33)
    m.sides(lip, 25.35, knee, 26.1, ROOF)
    m.sides(knee, 26.1, crown, 28.9, ROOF)
    m.prism(octagon(NORTH, 2.35, 1.08), 28.9, 29.4, WHITE, cap="777a78", bottom=True)
    if m.detail:
        for a, b, c in zip(lip, knee, crown):
            m.beam((*a, 25.37), (*b, 26.12), .09, LEAD, 4)
            m.beam((*b, 26.12), (*c, 28.9), .09, LEAD, 4)
    kn = m.walls(knee)
    for i in (0, 2, 4, 6):
        w = kn[i]
        # Small louvred dormer standing clear of the sloping shingles.
        s = w.length/2
        w.box(s, 26.35, .85, .75, 1.25, "aa9f83", -.12)
        w.panel(s, 26.5, .5, .95, LOUVRE, .29)
        m.tri(w.pt(s-.55, 27.6, .27), w.pt(s+.55, 27.6, .27), w.pt(s, 28.25, .27), "aa9f83")
        for d in (-1, 1):
            p = (w.pt(s+d*.55, 27.6, .27), w.pt(s, 28.25, .27),
                 w.pt(s, 28.25, -.75), w.pt(s+d*.55, 27.6, -.75))
            m.quad(*(p if d > 0 else p[::-1]), "aa9f83")
    rail = octagon(NORTH, 2.15, 1.0)
    for px, py in rail:
        m.column(px, py, 29.4, .07, 1.5, IRON, 5, upper=.02)
    for z in (29.6, 30.25):
        if m.detail or z > 30:
            for a, b in zip(rail, rail[1:]+rail[:1]):
                m.wire((*a, z), (*b, z), .035, IRON)
    if m.detail:
        for a, b in zip(rail, rail[1:]+rail[:1]):
            n = 5
            for k in range(1, n):
                p = along(a, b, k/n)
                m.wire((*p, 29.4), (*p, 30.45), .025, IRON)
    px, py = L((-371.0, 255.7))
    m.column(px, py, 29.4, .1, 6.6, "e4e5e1", 7, upper=.055)
    m.column(px, py, 36, .11, .2, "d1b66a", 7)
    flag(m, px, py)


def flag(m, x, y):
    """Plain field and seven simplified stripes. The mast is from survey."""
    w, h, top = 2.5, 1.4, 35.75
    def at(u, v, d):
        bend = .22*(1-(2*u-1)**2)
        return x+.1+w*u, y+bend+d, top-h*v-.25*u
    cols = 3 if m.detail else 1
    for d, flip in ((.012, True), (-.012, False)):
        for k in range(7):
            tint = "a83640" if k % 2 == 0 else "ecebe4"
            for i in range(cols):
                a, b = i/cols, (i+1)/cols
                q = [at(a, (k+1)/7, d), at(b, (k+1)/7, d), at(b, k/7, d), at(a, k/7, d)]
                m.quad(*(q[::-1] if flip else q), tint)
        e = d*3
        q = [at(0, 4/7, e), at(1/3, 4/7, e), at(1/3, 0, e), at(0, 0, e)]
        m.quad(*(q[::-1] if flip else q), "35486f")


def south_tower(m):
    cut = 2.5*(2-2**.5)
    low, neck = octagon(SOUTH, 2.85, .12), octagon(SOUTH, 2.5, cut)
    m.prism(low, -1.5, 17.4, RED, cap=False)
    m.sides(low, 17.4, neck, 19.3, RED)
    m.prism(neck, 19.3, 23.3, RED, cap=False)
    x, y = L(SOUTH)
    for side in (-1, 1):
        m.box(x+side*2.75, y-2.7, -1.5, .8, .8, 9.2, RED)
        m.box(x+side*2.75, y-2.7, 7.7, .66, .66, 7.2, RED)
        if m.detail:
            for z in (7.7, 14.9):
                m.box(x+side*2.75, y-2.7, z, .86, .86, .2, STONE)
    if m.detail:
        for i in (1, 3, 5, 7):
            # White weathering on the four broach corners.
            a, b = low[i], low[(i+1) % 8]
            c, d = neck[(i+1) % 8], neck[i]
            lo = [along((*a, 17.4), (*d, 19.3), t) for t in (.62, .9)]
            hi = [along((*b, 17.4), (*c, 19.3), t) for t in (.62, .9)]
            w = m.wall(d, c)
            off = lambda p: (p[0]+.06*w.sn, p[1]-.06*w.cs, p[2]+.05)
            m.quad(off(lo[0]), off(hi[0]), off(hi[1]), off(lo[1]), WHITE)
    front = m.walls(low)[0]
    s = front.length/2
    for n, (z, h) in enumerate(FLOORS[1:]):
        opening(m, front, s, z, h, 82+n)
    opening(m, front, s, 2.35, 3.2, 0, 1.45)
    front.panel(s, 2.35, 1.25, 2.1, "77805f", .13)
    if m.detail:
        for d in (-.3, .3):
            front.panel(s+d, 3.0, .38, 1.3, GLASS, .16)
    for i, w in enumerate(m.walls(neck)):
        opening(m, w, w.length/2, 19.75, 2.75, 0, .78, True, True)
    lip = octagon(SOUTH, 2.95, 2.95*(2-2**.5))
    crown = octagon(SOUTH, 2.1, 2.1*(2-2**.5))
    m.prism(octagon(SOUTH, 2.7, 2.7*(2-2**.5)), 23.05, 23.35, WHITE, cap=False, bottom=True)
    m.prism(lip, 23.35, 23.75, WHITE, cap=False, bottom=True)
    m.sides(lip, 23.75, crown, 24.65, ROOF)
    m.prism(octagon(SOUTH, 2.3, 2.3*(2-2**.5)), 24.65, 25.05, WHITE, cap="a7a9a6", bottom=True)
    if m.detail:
        for a, b in zip(lip, crown):
            m.beam((*a, 23.77), (*b, 24.67), .08, LEAD, 4)


def flight(m, x0, x1, y0, y1, axis, top, foot, n):
    """Solid steps falling away from a landing. axis is the downhill way."""
    n = n if m.detail else 4
    for i in range(n):
        t, u = i/n, (i+1)/n
        z = top+(foot-top)*(i+1)/(n+1)
        if axis == "n":
            r = (x0, x1, y0+(y1-y0)*t, y0+(y1-y0)*u)
        elif axis == "s":
            r = (x0, x1, y1-(y1-y0)*u, y1-(y1-y0)*t)
        else:
            r = (x1-(x1-x0)*u, x1-(x1-x0)*t, y0, y1)
        a, b, c, d = r
        m.box(*L(((a+b)/2, (c+d)/2)), foot-1, b-a, d-c, z-foot+1, STONE, bottom=False)


def stairs(m):
    def landing(a, b, c, d, z):
        m.box(*L(((a+b)/2, (c+d)/2)), -1.5, b-a, d-c, z+1.5, STONE, bottom=False)
    def rails(pairs):
        for a, b in pairs:
            a, b = (*L(a[:2]), a[2]), (*L(b[:2]), b[2])
            n = 5 if m.detail else 2
            m.beam((a[0], a[1], a[2]+1), (b[0], b[1], b[2]+1), .045, IRON, 4)
            if m.detail:
                for k in range(n):
                    x, y, z = along(a, b, k/(n-1))
                    m.beam((x, y, z), (x, y, z+1), .035, IRON, 4)
    landing(-373.7, -368.6, 258.3, 259.6, 2.35)
    flight(m, -373.7, -368.6, 259.6, 262.8, "n", 2.35, -.1, 9)
    landing(-372.2, -368.7, 230.9, 233.3, 2.3)
    flight(m, -372.2, -368.7, 228.2, 230.9, "s", 2.3, .4, 8)
    landing(-390, -387.9, 243.3, 247, 2.5)
    flight(m, -393.6, -390, 243.9, 246.9, "w", 2.5, .35, 9)
    rails([((x, 259.6, 2.35), (x, 262.7, 0)) for x in (-373.6, -368.7)] +
          [((x, 230.9, 2.3), (x, 228.3, .5)) for x in (-372.1, -368.8)] +
          [((-390, y, 2.5), (-393.5, y, .4)) for y in (244, 246.8)])
    # West door.
    pts = ring(WALLS)
    w = m.wall(pts[12], pts[0])
    s = 8.65
    w.panel(s, 2.5, 1.75, 3.4, STONE, .09)
    w.panel(s, 2.5, 1.3, 2.35, "38444a", .13)
    w.panel(s, 4.95, 1.3, .7, GLASS, .13)
    m.light(*L((-371.1, 259.4)), 5.6, 7, "ffbf84", True)
    m.light(*L((-370.4, 232.6)), 5.9, 6, "ffbf84", True)
    m.light(*L((-388.6, 246.7)), 5.2, 5, "ffbf84", True)


def build(m):
    body = ring(WALLS)
    m.prism(body, 2.2, 16.6, RED, cap=False)
    base = ring([(x+(.12 if x > -365 else -.12), y+(.12 if y > 245 else -.12)) for x, y in WALLS])
    m.prism(base, -1.8, 2.2, PLINTH, cap=STONE)
    facade(m)
    roof(m)
    chimneys(m)
    north_tower(m)
    south_tower(m)
    stairs(m)
