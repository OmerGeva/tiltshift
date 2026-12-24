"""The 2300 block of Guadalupe Street, on the Drag · Austin, Texas.

One surveyed volume with ten adjoining fronts. South is -Y and the street is +X.
Heights come from lidar, less DATUM. The sidewalk climbs gently to the north.
"""
from art import ashlar, brick, clay, glass, metal, standing_seam, warm
from details import hip

PLACE = {'name': 'Guadalupe Street Storefronts',
 'at': [-97.7419381, 30.2871019],
 'angle': -4.85,
 'group': 'building',
 'order': 90,
 'view': [7, -2, 3.5, 18.9, 57, -108],
 'detail': 60,
 'replace': [[0, 0, 4, 4]],
 'anchor': [4, -8, 12.5]}

DATUM = .4
LOW = -2.2
PANE = glass("33454c")
SHADE = glass("26343a")
ROOM = warm("6b6250")
FRAME = "30363a"
ROOF = "bbb9b1"
REAR = "cfc6b4"


def ground(y):
    return .17+.0114*y


def h(value):
    return value-DATUM


def shed(m, x0, x1, y0, y1, rear, front, wall=REAR, roof=ROOF):
    """A flat-looking roof that drains to the alley on the west."""
    a, b = h(rear), h(front)
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.sides(ring, LOW, ring, 0, wall)
    p = [(x0, y0, a), (x1, y0, b), (x1, y1, b), (x0, y1, a)]
    q = [(x, y, 0) for x, y in ring]
    for i in range(4):
        j = (i+1) % 4
        m.quad(q[i], q[j], p[j], p[i], wall)
    m.quad(*p, roof)


def front(m, x, y0, y1, top, paint, cap=None, thick=.36):
    """The street wall, standing proud of the roof as a parapet."""
    m.box(x-thick/2, (y0+y1)/2, LOW, thick, y1-y0, h(top)-LOW, paint,
          top=cap or paint, bottom=False)
    return m.wall((x, y0), (x, y1))


def curb(m, x0, x1, y, rear, front, rise=.22):
    """A party wall that follows the fall of the higher roof beside it."""
    a, b = h(rear)+rise, h(front)+rise
    s, n = y-.13, y+.13
    m.quad((x0, s, a), (x1, s, b), (x1, n, b), (x0, n, a), REAR)
    m.quad((x0, s, a-.9), (x1, s, b-.9), (x1, s, b), (x0, s, a), REAR)
    m.quad((x1, n, b-.9), (x0, n, a-.9), (x0, n, a), (x1, n, b), REAR)
    m.quad((x0, n, a-.9), (x0, s, a-.9), (x0, s, a), (x0, n, a), REAR)


def shop(m, f, a, b, z, top, count, occupied=(), door=None, bulkhead=.42, out=.05):
    """Shopfront between two piers. Each pane keeps its light at every scale."""
    low = z+bulkhead
    step = (b-a)/count
    f.panel((a+b)/2, z, b-a, top-z, SHADE, out)
    for i in range(count):
        u = a+(i+.5)*step
        base = z+.06 if i == door else low
        if i in occupied:
            f.panel(u, base, step-.16, top-base-.12, ROOM, out+.05)
        elif m.detail:
            f.panel(u, base, step-.12, top-base-.12, PANE, out+.05)
        if m.detail and i:
            f.box(a+i*step, z, .075, .1, top-z, FRAME, out+.06)
    if m.detail:
        f.box((a+b)/2, z+(top-z)*.74, b-a, .1, .08, FRAME, out+.06)


def canopy(m, f, a, b, z, depth, tint, ties=0, rise=1.5, thick=.17, bulbs=0):
    """A thin steel shade, suspended over the sidewalk."""
    f.box((a+b)/2, z, b-a, depth, thick, tint, depth/2)
    if m.detail:
        for i in range(ties):
            u = a+(i+.5)*(b-a)/ties
            m.wire(f.pt(u, z+thick, depth-.15), f.pt(u, z+rise, .08), .026, "596064")
        for i in range(bulbs):
            u = a+(i+.5)*(b-a)/bulbs
            m.light(*f.pt(u, z-.08, depth*.55), 3.4, "ffc283", True)


def unit(m, x, y, z, w=1.8, d=1.5, top=1.0):
    """Packaged rooftop air handler."""
    m.box(x, y, z, w, d, top, "bfc3c0", top="a3aaa9", bottom=False)
    if m.detail:
        m.column(x, y, z+top, min(w, d)*.33, .12, "596267", 8)


def corner_shop(m):
    """2354 · painted brick with a deep arcade at 24th Street."""
    grey, plaster = brick("858b8d"), "8b9091"
    y0, y1, z = 41.64, 58.7, 1.4-DATUM
    body = [(-22.02, 45.4), (-14.7, 45.4), (-14.7, 41.84), (-12.47, y0),
            (12.9, y0), (12.9, y1), (-22.02, y1)]
    m.prism(body, LOW, h(7.0), plaster, ROOF)
    m.box(13.82, (y0+y1)/2, h(4.75), 1.84, y1-y0, 2.3, plaster, top=ROOF)
    f = m.wall((14.73, y0), (14.73, y1))
    # Solid south bay, six openings, then the corner pier.
    m.box(13.82, y0+1.0, LOW, 1.83, 2.0, h(4.75)-LOW, grey, top=False, bottom=False)
    m.box(13.82, y1-.35, LOW, 1.83, .7, h(4.75)-LOW, grey, top=False, bottom=False)
    a, b = y0+2.0, y1-.7
    step = (b-a)/6
    for i in range(1, 6):
        m.box(13.9, a+i*step, LOW, 1.66, .72, h(4.75)-LOW, grey, top=False, bottom=False)
    inner = m.wall((12.9, a), (12.9, b))
    for i in range(6):
        s = (i+.5)*step
        shop(m, inner, s-step/2+.36, s+step/2-.36, z, h(4.6), 2,
             ((0,), (), (1,), (0, 1), (), (1,))[i], door=1 if i == 3 else None)
        if m.detail and i % 2 == 0:
            m.light(13.9, a+s, h(4.55), 3.5, "ffc283", True)
    f.panel((y1-y0)/2, h(7.0), y1-y0, .5, "c4c4bd", .06)
    f.box((y1-y0)*.55, h(5.55), 6.2, .16, .9, "3b4144", .1)
    north = m.wall((14.73, y1), (-22.02, y1))
    # Low parapet, returned around the roof.
    for wall in (north, m.wall((-22.02, y1), (-22.02, 45.4))):
        wall.box(wall.length/2, h(7.0), wall.length, .28, .5, "c4c4bd", -.14)
    m.box(.99, y0+.14, h(7.0), 26.92, .28, .5, "c4c4bd")
    m.box(14.59, (y0+y1)/2, h(7.0), .28, y1-y0, .5, "c4c4bd")
    if m.detail:
        north.box(9.0, LOW, .9, .16, h(7.0)-LOW, grey, .06)
        north.box(22.4, LOW, .9, .16, h(7.0)-LOW, grey, .06)
        north.panel(33.4, z-.2, 1.1, 2.15, "4b5052", .07)
        for x in (-14, -3, 8):
            m.column(x, 52, h(7.0), .16, .5, "aab0ae", 7)
    # Stair head and equipment beside the southern party wall.
    m.box(-1, 45.0, h(7.0), 4.1, 3.7, 2.42, "c9c8c0", top="b9b8b1", bottom=False)
    unit(m, -13.6, 56.4, h(7.0), 2.1, 1.7, .95)
    unit(m, -9.6, 47, h(7.0), 1.5, 1.4, 1.1)
    unit(m, -15.4, 49, h(7.0), 1.3, 1.3, .6)


def small_shops(m):
    """2350, 2348 and 2346 · three narrow fronts, each its own height."""
    x = 15.4
    shed(m, -15.18, x-.36, 34.9, 41.64, 5.35, 6.35)
    shed(m, -15.18, x-.36, 29.8, 34.9, 4.5, 5.95)
    shed(m, -18.78, x-.36, 24.1, 29.8, 5.0, 5.95)
    curb(m, -15.18, x-.36, 34.9, 5.35, 6.35)
    curb(m, -15.18, x-.36, 29.8, 5.12, 5.95)
    curb(m, -18.78, x-.36, 24.1, 5.3, 6.28)
    # Charcoal front, open shaded entry.
    z = ground(38)
    f = front(m, x, 34.9, 41.64, 6.8, "4a4e51", "777b7b")
    shop(m, f, .35, 6.4, z, h(3.75), 4, (2,), door=1)
    canopy(m, f, .05, 6.7, h(3.95), 1.7, "777f80", 2, 1.7, bulbs=2)
    f.box(2.8, h(5.0), 2.5, .12, 1.05, "a8b4b7", .07)
    # White stucco with a stepped cornice and flat pilasters.
    white = "eeeae0"
    z = ground(32.3)
    f = front(m, x, 29.8, 34.9, 7.3, white)
    m.box(x-.18, 32.35, h(7.3), .36, 3.5, .5, white, bottom=False)
    f.box(2.55, h(7.72), 3.8, .3, .16, "f8f4e9", .05)
    f.box(2.55, h(7.05), 5.05, .3, .17, "f8f4e9", .07)
    shop(m, f, .6, 4.5, z, h(3.65), 3, (0, 2), door=1)
    canopy(m, f, .05, 5.05, h(3.95), 1.7, "777f80", 2, 1.7, bulbs=1)
    f.box(2.55, h(4.95), 2.6, .22, 1.5, "343537", .12)
    if m.detail:
        for s in (.32, 4.78):
            f.box(s, h(4.15), .42, .14, 2.9, "f8f4e9", .06)
        f.panel(2.55, h(6.75), 3.9, .07, "d3cec2", .06)
    # Nearly black sign wall over clear display windows.
    z = ground(27)
    f = front(m, x, 24.1, 29.8, 7.2, "d8d4c9")
    f.box(2.85, h(4.05), 5.3, .2, 3.05, "302d30", .11)
    shop(m, f, .3, 5.4, z, h(3.65), 4, (1, 2), door=2, bulkhead=.3)
    canopy(m, f, .05, 5.65, h(3.75), 1.5, "646a6b", bulbs=1)
    unit(m, 1.2, 34.0, h(5.25), 1.6, 1.3, 1.2)
    unit(m, -8, 32, h(4.75), 1.3, 1.2, .8)
    unit(m, -7, 27.5, h(5.35), 1.5, 1.3, .7)


def arched_shop(m):
    """2338 · red brick, three bays and a low segmental gable."""
    red, dark = brick("a65f47"), brick("91503d")
    buff, trim = "c49b76", "e4d2b0"
    x, y0, y1 = 15.4, 3.2, 24.1
    shed(m, -18.78, x-.36, y0, y1, 4.72, 6.28)
    f = front(m, x, y0, y1, 7.7, red, trim)
    mid, half = 13.65, 4.35
    # Segmental head, one face in front, one at the rear and the metal cap.
    n = 10 if m.detail else 6
    curve = [(mid+half*(2*i/n-1), h(7.86+.92*(1-(2*i/n-1)**2))) for i in range(n+1)]
    base = h(7.7)
    for (a, za), (b, zb) in zip(curve, curve[1:]):
        m.quad((x+.06, a, base), (x+.06, b, base), (x+.06, b, zb), (x+.06, a, za), dark)
        m.quad((x-.36, b, base), (x-.36, a, base), (x-.36, a, za), (x-.36, b, zb), red)
        m.quad((x+.17, a, za), (x+.17, b, zb), (x-.44, b, zb), (x-.44, a, za), "b9bdb8")
        m.quad((x+.17, a, za-.14), (x+.17, b, zb-.14), (x+.17, b, zb), (x+.17, a, za), "b9bdb8")
    for y in (curve[0][0], curve[-1][0]):
        m.box(x-.1, y, h(7.7), .62, .72, .5, red, top=trim)
    # Buff sign panels are deliberately blank.
    piers = (.38, 6.1, 14.8, 20.5)
    for s in piers:
        f.box(s, LOW, .76, .26, h(7.55)-LOW, dark, .1)
    z = ground(mid)
    for a, b, occupied, door in ((.76, 5.72, (0, 2), None),
                                 (6.48, 14.42, (1, 4), 2), (15.18, 20.12, (1,), 2)):
        k = 5 if b-a > 6 else 3
        c, w = (a+b)/2, b-a
        shop(m, f, a+.1, b-.1, z, h(3.72), k, occupied, door)
        f.panel(c, h(4.12), w-.2, .72, glass("4b6764"), .07)
        f.box(c, h(5.3), w-.7, .13, 1.42, trim, .05)
        f.panel(c, h(5.42), w-.94, 1.18, buff, .13)
        if m.detail:
            f.panel(c, h(4.95), w, .13, dark, .06)
            for j in range(1, k):
                f.box(a+j*w/k, h(4.12), .07, .09, .72, FRAME, .08)
    canopy(m, f, .1, 20.8, h(3.8), 1.72, "68716f", 9, 1.55, bulbs=4)
    f.box(mid-y0, h(7.95), 1.5, .12, .42, trim, .1)
    for x1, y in ((8, 9.8), (8, 19.6), (-5, 19.4), (1, 6.4), (-7, 8.7)):
        unit(m, x1, y, h(5.45)+.053*x1, 1.8, 1.5, .95)


def two_storey(m):
    """2322–2330 · brown brick, a tiled shade and four studio windows."""
    brown, stone, red = brick("8b7663"), "ded2b8", clay("a4513e")
    x, y0, y1 = 15.4, -18.7, 3.2
    grey = "b8b8b2"
    # Low rear rooms around the taller main block.
    m.box(-12.8, -15.8, LOW, 16.2, 5.8, h(4.6)-LOW, "b9a893", top="cfc8ba", bottom=False)
    m.box(-8.45, -11.35, LOW, 7.5, 3.1, h(4.6)-LOW, "b9a893", top="cfc8ba", bottom=False)
    m.box(-8.35, 1.1, LOW, 7.7, 4.2, h(4.8)-LOW, "b9a893", top="cfc8ba", bottom=False)
    main = [(-4.7, y0), (x-.36, y0), (x-.36, y1), (-4.5, y1), (-4.5, -1),
            (-12.2, -1), (-12.2, -9.8), (-4.7, -9.8)]
    m.prism(main, LOW, h(9.6), brown, grey)
    # Slim parapet along each side and the rear.
    m.box(5.2, y0+.14, h(9.6), 19.8, .28, .4, brown, top=stone, bottom=False)
    m.box(5.2, y1-.14, h(9.6), 19.4, .28, .4, brown, top=stone, bottom=False)
    f = front(m, x, y0, y1, 10, brown, stone)
    c = 10.65
    gable = [(c-5.7, 10), (c-1.3, 10.78), (c-1.3, 10.98), (c+1.3, 10.98), (c+1.3, 10.78), (c+5.7, 10)]
    for back, sign in ((.02, 1), (-.36, -1)):
        pts = [f.pt(s, h(q), back) for s, q in gable]
        for i in range(1, 5):
            tri = (pts[0], pts[i], pts[i+1])
            m.tri(*(tri[::-1] if sign > 0 else tri), brown)
    for (a, za), (b, zb) in zip(gable, gable[1:]):
        if a != b:
            m.quad(f.pt(a, h(za), .1), f.pt(b, h(zb), .1), f.pt(b, h(zb), -.42), f.pt(a, h(za), -.42), stone)
            m.quad(f.pt(a, h(za)-.13, .1), f.pt(b, h(zb)-.13, .1), f.pt(b, h(zb), .1), f.pt(a, h(za), .1), stone)
    f.box(c, h(9.5), 3.3, .1, .52, stone, .06)
    z = ground(-7.8)
    bay = (y1-y0)/4
    for i in range(4):
        s = (i+.5)*bay
        w = bay-1.04
        # Upper windows: four broad openings, three lights wide.
        f.panel(s, h(5.9), w, 2.28, SHADE, .05)
        for j in range(3):
            u = s+(j-1)*w/3
            if (i, j) in ((0, 1), (1, 2), (3, 0), (3, 1)):
                f.panel(u, h(5.97), w/3-.12, 2.1, ROOM, .1)
            elif m.detail:
                f.panel(u, h(5.97), w/3-.09, 2.1, PANE, .1)
            if m.detail and j:
                f.box(u-w/6, h(5.9), .08, .11, 2.28, FRAME, .1)
        f.box(s, h(5.72), w+.2, .18, .2, stone, .08)
        shop(m, f, s-w/2, s+w/2, z, h(3.55), 4, ((0, 3), (1,), (1, 2, 3), (2,))[i],
             door=(1, 2, 1, 3)[i])
        f.panel(s, h(3.95), w, .52, SHADE, .06)
        if i != 3:
            f.box(s, h(4.72), w-.5, .14, .78, "e8e4d9", .09)
        if m.detail:
            f.box(s, h(6.95), w, .11, .075, FRAME, .1)
            f.panel(s, h(4.52), w+.1, .14, brick("725e4e"), .055)
    # Sloping tile shade, its pale soffit and red timber brackets.
    a, b, z0, z1 = -.25, 22.15, h(8.36), h(8.82)
    m.quad(f.pt(a, z0, 1.12), f.pt(b, z0, 1.12), f.pt(b, z1, .03), f.pt(a, z1, .03), red)
    m.quad(f.pt(a, z0-.17, 1.12), f.pt(b, z0-.17, 1.12), f.pt(b, z0, 1.12), f.pt(a, z0, 1.12), "aa4d3d")
    m.quad(f.pt(b, z0-.17, 1.12), f.pt(a, z0-.17, 1.12), f.pt(a, z0-.1, .03), f.pt(b, z0-.1, .03), "eee5d2")
    for s, d in ((a, 1), (b, -1)):
        p = [f.pt(s, z0-.17, 1.12), f.pt(s, z0, 1.12), f.pt(s, z1, .03), f.pt(s, z0-.1, .03)]
        m.quad(*(p if d > 0 else p[::-1]), "aa4d3d")
    if m.detail:
        for i in range(13):
            f.box(.45+i*(21/12), z0-.4, .15, .82, .25, "8a4437", .43)
        for i in (0, 1, 3, 4):
            s = .35+i*(21.2/4)
            f.box(s, h(9.2), .38, .1, .56, stone, .06)
        for i in range(8):
            f.panel(1.4+i*2.73, h(9.4), .2, .2, stone, .06)
    canopy(m, f, .3, 21.6, h(3.67), 1.35, "555c5c", 8, 1.3, bulbs=4)
    unit(m, -7.3, -5.6, h(9.1)+.5, 3.4, 2.0, 1.9)
    unit(m, 9, 1.0, h(9.6), 1.7, 1.5, 1.05)
    unit(m, 9, -2.2, h(9.6), 1.5, 1.3, .85)
    unit(m, 2, -5, h(9.6), 1.4, 1.4, .75)
    unit(m, -8, -13.6, h(4.6), 2.2, 2.4, 1.3)


def southern_shops(m):
    """2310–2316 · a white shop, a painted brick shop and a narrow stone front."""
    x = 15.4
    shed(m, -12.5, x-.36, -34.4, -18.7, 4.72, 5.48)
    shed(m, -5.36, x-.36, -40.67, -34.4, 3.9, 4.65)
    m.box(-15.2, -37.15, LOW, 5.8, 5.6, h(2.4)-LOW, REAR, top="a9a69c", bottom=False)
    m.box(-8.8, -35.4, LOW, 6.8, 1.9, h(2.9)-LOW, REAR, top="a9a69c", bottom=False)
    white = "ece9e0"
    z = ground(-22.7)
    f = front(m, x, -26.6, -18.7, 5.72, white)
    f.box(3.95, h(5.52), 7.9, .34, .2, "faf7ee", .12)
    f.panel(3.95, h(3.45), 6.7, .92, SHADE, .05)
    for j in range(5):
        f.panel(1.25+j*1.35, h(3.5), 1.2, .82, ROOM if j == 3 else PANE, .1)
    shop(m, f, .6, 7.3, z, h(3.25), 5, (1, 3), door=2)
    salmon = brick("c57c65")
    z = ground(-30.5)
    f = front(m, x, -34.4, -26.6, 5.76, salmon, "d89a82")
    shop(m, f, .7, 4.9, z, h(4.35), 3, (0, 2), door=1, bulkhead=.25)
    shop(m, f, 5.6, 7.25, z, h(4.35), 1, (), bulkhead=.4)
    f.box(3.0, h(4.68), 3.1, .15, .66, "4b5545", .09)
    if m.detail:
        f.panel(3.9, h(5.5), 7.8, .1, "a7624f", .05)
        for s in (.35, 5.25, 7.45):
            f.box(s, LOW, .5, .12, h(4.5)-LOW, salmon, .05)
    z = ground(-37.5)
    f = front(m, x, -40.67, -34.4, 5.72, ashlar("bba580"), "555858")
    f.box(3.13, h(3.25), 4.7, .16, 2.15, "9c4b47", .09)
    f.box(3.13, h(5.5), 6.27, .3, .22, "555858", .1)
    shop(m, f, .85, 5.4, z, h(3.1), 3, (1,), door=2)
    for y in (-28.4, -22.7):
        m.light(x+.5, y, h(4.4), 3.6, "ffbe7e", True)
    for x1, y, height in ((-8.4, -25.2, 1.2), (-8.3, -22.2, 1.2), (3, -25.9, .45), (-6, -31.7, .55)):
        unit(m, x1, y, h(5.02), 1.9, 1.7, height)


def corner_tower(m):
    """2300–2304 · dark metal sign wall and a hipped corner turret."""
    white, cream = "eae7df", "d9d5cc"
    x, y0, y1 = 15.55, -61.67, -40.67
    m.prism([(-15.34, y0), (x-.36, y0), (x-.36, y1), (-5.36, y1), (-5.36, -40.2), (-15.34, -40.2)],
            LOW, h(4.2), cream, "b8b5ac")
    f = front(m, x, -53.9, y1, 5.0, white)
    n = 13.23
    f.box(6.75, h(4.05), 11.6, .75, 3.32, "343a3e", .42, top="555b5e")
    if m.detail:
        for j in range(1, 5):
            f.panel(.95+j*2.32, h(4.05), .035, 3.32, "1c2225", .815)
        for j in range(1, 3):
            f.panel(6.75, h(4.05)+j*1.1, 11.6, .035, "1c2225", .815)
    z = ground(-47)
    for i in range(4):
        a = .4+i*(n-.4)/4
        shop(m, f, a, a+2.72, z, h(3.1), 2, ((1,), (0,), (), (0, 1))[i],
             door=1 if i == 2 else None, bulkhead=.35)
    canopy(m, f, .8, 12.7, h(3.4), 1.85, "8a8b87", 0, bulbs=3)
    if m.detail:
        for i in range(5):
            s = 1.8+i*2.48
            m.beam(f.pt(s, h(3.6), 1.7), f.pt(s, h(5.0), .84), .045, "4f575a", 5)
    # The tall white return sits just in front of the square turret.
    g = front(m, x, -57.3, -53.9, 6.8, white)
    z = ground(-58)
    shop(m, g, .4, 3.0, z, h(3.0), 2, (1,))
    tx, ty, w = 12.75, -59.05, 5.2
    m.box(tx, ty, LOW, w, w, h(8.75)-LOW, white, top=False, bottom=False)
    hip(m, tx, ty, h(8.72), 6.5, 6.5, 1.5, standing_seam("858d91"))
    m.box(tx, ty, h(8.55), 6.5, 6.5, .17, "767f83")
    plan = [(tx-w/2, ty-w/2), (tx+w/2, ty-w/2), (tx+w/2, ty+w/2), (tx-w/2, ty+w/2)]
    for i, q in enumerate(m.walls(plan)):
        q.panel(w/2, h(7.25), 1.15, .92, SHADE, .05)
        if i == 0:
            q.panel(w/2, h(7.31), .98, .8, ROOM, .1)
        if m.detail:
            for s in (.75, w-.75):
                p, r = q.pt(s, h(7.7), .06), .24
                a, b, c, d = (q.pt(s-r, h(7.7), .06), q.pt(s, h(7.7)-r, .06),
                              q.pt(s+r, h(7.7), .06), q.pt(s, h(7.7)+r, .06))
                m.quad(a, b, c, d, "9b8587")
    south = m.wall((tx-w/2, ty-w/2), (tx+w/2, ty-w/2))
    shop(m, south, .5, 4.7, ground(-62), h(2.95), 3, (0, 2), door=1)
    east = m.wall((tx+w/2, ty-w/2), (tx+w/2, ty+w/2))
    shop(m, east, .5, 2.9, ground(-61), h(2.95), 2, (0,))
    # Low plaza canopy at the corner of 23rd Street.
    m.box(13.9, -62.35, h(3.25), 5.0, 1.4, .3, "a29b91", top=ROOF)
    m.box(15.95, -60.4, h(3.25), .9, 2.5, .3, "a29b91", top=ROOF)
    p = m.wall((-15.34, y0), (10.1, y0))
    for a, b, occupied in ((14.5, 18.5, (1,)), (19.5, 24.5, (0, 2))):
        shop(m, p, a, b, ground(-62), h(2.9), 3, occupied)
    p.box(12.72, h(4.2), 25.44, .25, .38, cream, -.13)
    for x1, y, w1, d1, height in ((-8.5, -53.7, 2.4, 2.2, 2.25), (-8.6, -49.8, 2, 3, 1.1),
                                 (6.7, -47.6, 2.2, 2.2, 2.3), (4, -50.4, 2, 1.5, 1.3),
                                 (6.5, -44, 1.6, 1.4, 1.2), (6.8, -55.6, 1.5, 1.3, 1.2)):
        unit(m, x1, y, h(4.2), w1, d1, height)


def build(m):
    corner_shop(m)
    small_shops(m)
    arched_shop(m)
    two_storey(m)
    southern_shops(m)
    corner_tower(m)
