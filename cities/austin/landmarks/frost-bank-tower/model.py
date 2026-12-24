"""Frost Bank Tower · Austin, Texas."""
from math import cos, pi, sin
from art import (
    along, ashlar, brick, glass, glow, metal, mirror, rectangle, warm, washed, window,
)

PLACE = {'name': 'Frost Bank Tower',
 'at': [-97.74263626, 30.26646017],
 'angle': -17.77,
 'group': 'building',
 'order': 6,
 'view': [-9, -9, 66, 17.36, 50, 63],
 'detail': 67,
 'replace': [[-0.25, -0.08, 3, 3]],
 'anchor': [-15, -13, 160]}

# Axis of the shaft, half width of a projecting bay.
X, Y, BAY = -15.15, -13.4, 12.2

STONE = ashlar("ddd2bd")
TRIM = "e9e0cf"
ROOF = "c9c1b1"
DARK = glass("3d4c57")
STEEL = metal("b9ccd1")
SILVER = washed("e4f1f0")
BLUE = mirror("4d7fa8")


def turn(i, s, out):
    """Face i of the shaft: s runs along it, out is the distance from the axis."""
    c, d = ((1, 0), (0, 1), (-1, 0), (0, -1))[i]
    return X+s*c+out*d, Y+s*d-out*c


def cross(bay, corner, w=BAY):
    """Square plan with one broad bay stepping out of each side."""
    return [turn(i, s, o) for i in range(4)
            for s, o in ((-w, corner), (-w, bay), (w, bay), (w, corner), (corner, corner))]


def curtainwall(w, z, top, strips=(), coping=True):
    """Silver piers and a coping. The glass material draws its own storeys."""
    for s in strips:
        w.panel(s, z, 1.35, top-z, STEEL, .16)
    if coping:
        w.panel(w.length/2, top-.42, w.length, .42, STEEL, .2)


def tier(m, plan, z, top, ends):
    """Only the parts that stop at this level get a coping."""
    m.prism(plan, z, top, BLUE, ROOF)
    for i, w in enumerate(m.walls(plan)):
        long = w.length > 20
        if long:
            strips = [.68, 7.9, w.length-7.9, w.length-.68]
        elif w.length > 5:
            strips = [w.length-.68] if i % 5 == 3 else [.68]
        else:
            strips = []
        curtainwall(w, z, top, strips, (i % 5 > 2) == (ends == "corners") and ends != "none")


def parapet(m, plan, inner, deck, top, tint):
    """Low wall around a parking deck, open to the sky."""
    m.cap(plan, top, TRIM, [inner[::-1]])
    m.sides(inner[::-1], deck, inner[::-1], top, tint)
    m.cap(inner, deck, ROOF)


def slots(m, w, z, top, n, skip=0, bars=3, margin=1.6):
    """Tall paired garage openings. Every 'skip'th place is a solid pier."""
    step = (w.length-2*margin)/n
    for j in range(n):
        if skip and j % skip == skip-1:
            continue
        s = margin+step*(j+.5)
        w.panel(s, z, step*.5, top-z, DARK, .07)
        if m.detail:
            for k in range(1, bars+1):
                w.panel(s, z+(top-z)*k/(bars+1)-.13, step*.5, .26, metal("8d989b"), .12)


def shops(m, w, a, b, n, z, top, lit_at=()):
    """Street openings between projecting stone piers."""
    step = (b-a)/n
    for j in range(n):
        s = a+step*(j+.5)
        w.panel(s, z, step*.74, top-z, window("66716f") if j in lit_at else DARK, .08)
        if m.detail:
            w.panel(s, z+(top-z)*.68, step*.74, .24, STEEL, .14)
            w.panel(s, z, .14, (top-z)*.68, STEEL, .13)
    if m.detail:
        for j in range(n+1):
            w.box(min(max(a+step*j, .6), w.length-.6), -1.5, step*.2, .7, top+2.1, STONE, .2)


def podium(m):
    # Congress and Fourth: a 19.7 m base with a loggia cut under the west screen.
    lift = 8.8
    west, south, east, north = -52, -41.7, -4.5, 28.4
    ring = [(west, south), (east, south), (east, north), (west, north)]
    a, b = -36.6, 1.4
    recess = [(west, south), (east, south), (east, north), (west, north),
              (west, b), (west+5.4, b), (west+5.4, a), (west, a)]
    m.prism(recess, -3.4, lift, STONE, cap=False)
    m.prism(ring, lift, 19.7, STONE, ROOF)
    m.quad((west, a, lift), (west, b, lift), (west+5.4, b, lift), (west+5.4, a, lift), TRIM)
    m.quad((west, a, .12), (west+5.4, a, .12), (west+5.4, b, .12), (west, b, .12), "b9ada0")
    w = m.wall((west+5.4, b), (west+5.4, a))
    for j in range(8):
        w.panel(w.length*(j+.5)/8, .3, w.length/8-.5, 7.6,
                window("6f8480") if j in (1, 2, 3, 5) else DARK, .08)
    for j in range(9):
        y = a+(b-a)*j/8
        m.box(west+.8, y, -2, 1.6, 1.5, lift+2, STONE, top=False, bottom=False)
    walls = m.walls(ring)
    for w in (walls[0], walls[3]):
        w.panel(w.length/2, lift-.45, w.length, .7, TRIM, .2)
        w.panel(w.length/2, 19, w.length, .7, TRIM, .2)
    shops(m, walls[0], 1, 25.4, 5, .1, 7.3, (1, 3))
    shops(m, walls[0], 26.4, 47, 4, .1, 7.3, (0, 1, 2))
    shops(m, walls[3], 1, 26, 6, .5, 5.6, (1, 4))
    # Slots flank the glass screens on both streets.
    for wall, runs in ((walls[0], [(0, 25.6, 9)]),
                       (walls[3], [(0, 29.8, 10), (54.2, 70.1, 5)])):
        for p, q, n in runs:
            slots(m, m.wall(wall.xy(p), wall.xy(q)), 9.9, 18.4, n)
    # Tall translucent screens rise clear of the roof and glow at night.
    screen = warm("b3c9c4")
    for p, q, z, top in (((west-.75, -1.6), (west-.75, -25.1), 9.6, 25.9),
                         ((-26.1, south-.65), (-4.5, south-.65), 9, 22.86)):
        w = m.wall(p, q)
        c = w.length/2
        w.box(c, z, w.length, .5, top-z, glass("9db4b6"), -.25, top=TRIM)
        for j in range(3):
            w.panel(w.length*(j+.5)/3, z+.5, w.length/3-1.7, top-z-1.1, screen, .05)
        for j in range(4):
            w.box(.35+(w.length-.7)*j/3, z-.6, .7, 1.1, top-z+.6, TRIM, .1)
        w.box(c, z-.6, w.length, .9, .6, TRIM, .1)
        if m.detail:
            for k in range(1, 6):
                w.panel(c, z+(top-z)*k/6, w.length, .16, STEEL, .12)
            for j in range(1, 12):
                w.panel(w.length*j/12, z, .12, top-z, STEEL, .14)
    for v in (-1.95, -9.55, -17.15, -24.75):
        m.box(-47.9, v, 19.7, 9.2, .45, 6.2, TRIM, bottom=False)


def garage(m):
    # North wing behind the corner shop, then the full depth of the block to Brazos.
    north = [(-39.7, 7.9), (-3, 7.9), (-3, 28.4), (-39.7, 28.4)]
    m.prism(north, -3.4, 33.1, STONE, cap=False)
    parapet(m, north, [(-39.2, 8.4), (-3.5, 8.4), (-3.5, 27.9), (-39.2, 27.9)], 31.85, 33.1, STONE)
    w = m.walls(north)
    slots(m, w[2], 22.2, 31.6, 13, 5)
    slots(m, w[3], 22.2, 31.6, 7, 0)
    slots(m, m.wall(w[1].xy(7), w[1].xy(20.5)), 9.6, 31, 4, 0, 7)
    east = [(-4.5, -41.7), (49.9, -41.7), (49.9, 14.4), (-4.5, 14.4)]
    m.prism(east, -3.4, 33.1, STONE, cap=False)
    parapet(m, east, [(-4, -41.2), (49.4, -41.2), (49.4, 13.9), (-4, 13.9)], 30.6, 33.1, STONE)
    south, brazos, back, _ = m.walls(east)
    slots(m, south, 9.6, 20.6, 18, 0, 4, 2.7)
    slots(m, south, 22.4, 31.7, 18, 0, 3, 2.7)
    slots(m, brazos, 9.6, 20.6, 19, 5, 4, 3)
    slots(m, brazos, 22.4, 31.7, 19, 5, 3, 3)
    slots(m, m.wall(back.xy(0), back.xy(47)), 14.8, 31.4, 15, 5, 5)
    for w, n, on in ((south, 9, (1, 4, 5)), (brazos, 9, (2, 6))):
        shops(m, w, 3, w.length-2, n, 0, 7.2, on)
        for z in (7.75, 21.1, 32.4):
            w.panel(w.length/2, z, w.length, .7, TRIM, .2)
    # Two stair heads mark the Brazos corners.
    m.box(46.8, 12, 30.6, 5.6, 4.1, 5.1, STONE, top=ROOF, bottom=False)
    m.box(46.2, -39.8, 30.6, 6.6, 3.5, 5.1, STONE, top=ROOF, bottom=False)
    # The cooling plant sits in an open pen among the parking bays.
    pen = rectangle(29.95, -13.35, 11.3, 24.7)
    hole = rectangle(29.95, -13.35, 10.5, 23.9)
    m.prism(pen, 30.6, 37.05, "bfbdb4", cap=False)
    m.cap(pen, 37.05, TRIM, [hole[::-1]])
    m.sides(hole[::-1], 32.6, hole[::-1], 37.05, "85898a")
    m.cap(hole, 32.6, "6c7376")
    for v in (-19.2, -7.5):
        m.box(29.95, v, 32.6, 7.2, 9.6, 3.6, "a5abab", bottom=False)
        if m.detail:
            for p in (-1.75, 1.75):
                for q in (-3.1, 0, 3.1):
                    m.column(29.95+p, v+q, 36.2, 1.3, .18, "4b565c", 8)
    if m.detail:
        for j in range(16):
            m.box(46.6, -34.6+2.75*j, 30.61, 5, .14, .03, "eee9dd", bottom=False)
        for j in range(8):
            m.box(20.7+2.75*j, 11.3, 30.61, .14, 5, .03, "eee9dd", bottom=False)
        for j in range(12):
            m.box(-36+2.75*j, 25.3, 31.86, .14, 5, .03, "eee9dd", bottom=False)


def neighbours(m):
    """Separate low buildings on Fifth, inside the same survey outline."""
    cream, red = "e8dfcf", "9d5a48"
    m.prism([(-52, 28.4), (-2.7, 28.4), (-2.7, 43.3), (-52, 43.3)], -3.4, 14.4, cream, "a9a79f")
    fifth, congress = m.wall((-2.7, 43.3), (-52, 43.3)), m.wall((-52, 43.3), (-52, 28.4))
    for w, xs in ((fifth, [4+5.9*j for j in range(8)]), (congress, [2.6+3.25*j for j in range(4)])):
        w.panel(w.length/2, .4, w.length, 4.6, "a89c8a", .06)
        w.panel(w.length/2, 5, w.length, .4, cream, .22)
        w.panel(w.length/2, 9.5, w.length, .22, cream, .14)
        w.panel(w.length/2, 13.6, w.length, .35, red if w is congress else cream, .16)
        for j, s in enumerate(xs):
            for k, z in enumerate((6.1, 10.2)):
                shut = (j+k) % 3 == 0
                w.panel(s, z, 1.2, 2.4, "d8d3c6" if shut else DARK, .08)
                if m.detail:
                    w.panel(s, z-.17, 1.5, .17, red, .14)
    for j in range(4):
        congress.panel(2.2+3.5*j, 1.2, 2.5, 2.7, window("5d6664") if j % 2 else DARK, .1)
    for j in range(3):
        fifth.panel(47-4.4*j, 1.4, 3.2, 2.5, window("5d6664") if j == 1 else DARK, .1)
    m.box(-9, 31.5, 14.4, 4.2, 3.4, 2.9, cream, top="a9a79f", bottom=False)
    # The alley stays open. These depths and roofs follow the point cloud.
    for x, x2, y, top, wall, n in ((3.6, 27.6, 15.6, 10.3, brick("cbb489"), 5),
                                   (27.6, 40.4, 17.5, 12.9, brick("b7927a"), 3),
                                   (40.4, 51.9, 25, 5.9, brick("9c7a66"), 3)):
        plan = [(x, y), (x2, y), (x2, 43.3), (x, 43.3)]
        m.prism(plan, -3.4, top, wall, "a3a29c")
        w = m.wall((x2, 43.3), (x, 43.3))
        w.panel(w.length/2, top-.65, w.length, .5, TRIM, .18)
        step = w.length/n
        for j in range(n):
            s = step*(j+.5)
            w.panel(s, .9, step*.7, 2.9, window("5d6664") if j == 1 else DARK, .08)
            if top > 8:
                for p in (-.2, .2):
                    w.panel(s+p*step, 5.5, step*.24, 2.5, DARK, .08)
        if m.detail:
            w.panel(w.length/2, 4.2, w.length, .3, TRIM, .3)
    w = m.wall((51.9, 25), (51.9, 43.3))
    for j in range(4):
        w.panel(2.4+4.4*j, .8, 2.7, 2.7, DARK, .08)
    m.box(46.1, 20.2, -1, 11.4, 9, 1.4, "a99a86")
    if m.detail:
        for x, y, h in ((32, 24, 1.3), (36, 34, 1.1), (12, 31, 1.2), (18, 22, .9)):
            m.box(x, y, 12.9 if x > 27 else 10.3, 2.6, 1.9, h, "bfc2bf", bottom=False)
        for x, y in ((43.4, 21.5), (48.6, 18.7)):
            m.column(x, y, 2.9, 2.5, .8, "e5dfd1", 4, .2)
            m.column(x, y, .4, .09, 2.6, "7d7a74", 4, cap=False)


def shaft(m):
    # Two eastern steps stop at 71.7 and 79.6 m.
    low = [(7.7, -34.1), (15, -34.1), (15, 7.1), (7.7, 7.1)]
    m.prism(low, 28, 71.7, BLUE, ROOF)
    for i, w in enumerate(m.walls(low)[:3]):
        if i == 1:
            for a, b in ((0, 8.5), (32.9, 41.2)):
                curtainwall(m.wall(w.xy(a), w.xy(b)), 30, 71.7, [.68 if a == 0 else 7.6])
        else:
            curtainwall(w, 30, 71.7, [w.length-.68 if i == 0 else .68])
    a, b = Y-BAY, Y+BAY
    bay = [(9, a), (17.25, a), (17.25, b), (9, b)]
    m.prism(bay, 28, 79.6, BLUE, ROOF)
    for i, w in enumerate(m.walls(bay)[:3]):
        curtainwall(w, 30, 79.6,
                    [.68, 7.9, 16.5, 23.72] if i == 1 else [w.length-.68 if i == 0 else .68])
    for j in range(4):
        m.column(13.4, Y-8.4+5.6*j, 79.6, 1.75, .5, "6a7478", 10)
    # Lower Congress bay behind the screen.
    face = [(-43.3, a), (-39, a), (-39, b), (-43.3, b)]
    m.prism(face, 19, 31.9, BLUE, ROOF)
    curtainwall(m.walls(face)[3], 19.7, 31.9, [.68, 7.9, 16.5, 23.72])
    # Broad bays climb past the square shoulders on every side.
    tier(m, cross(24.45, 22.9), 19, 95.2, "corners")
    tier(m, cross(24.45, 19.4), 95.2, 104.2, "bays")
    tier(m, cross(22.05, 19.4), 104.2, 117.7, "none")
    # Pale ledges ring the open corners and are lit after dark.
    for i in range(4):
        for sign in (-1, 1):
            p, q = turn(i, sign*BAY, 19.4), turn(i, sign*19.4, 19.4)
            w = m.wall(p, q) if sign > 0 else m.wall(q, p)
            for z in (97.9, 102.45, 107, 111.55, 116.1):
                w.panel(w.length/2, z, w.length, 1.15, glow("bfd3cf"), .3)
    # Above the last shoulder only the four bays continue, with canted tops.
    for i in range(4):
        base = [(-BAY, 12), (-BAY, 22.05), (BAY, 22.05), (BAY, 12)]
        head = [(-11.45, 12), (-11.45, 21.1), (11.45, 21.1), (11.45, 12)]
        a, b = [turn(i, *p) for p in base], [turn(i, *p) for p in head]
        m.sides(a, 117.7, a, 122.4, BLUE)
        m.sides(a, 122.4, b, 126.9, mirror("3f6d99"))
        curtainwall(m.wall(a[1], a[2]), 117.7, 122.4, [.68, 7.9, 16.5, 23.72], False)
        for s in (-1, -.352, .352, 1):
            for u in (-.6, .6):
                m.wire((*turn(i, s*11.6+u, 22.15), 122.4), (*turn(i, s*10.85+u, 21.2), 126.9), .1, SILVER)
        m.wire((*b[1], 126.9), (*b[2], 126.9), .22, SILVER)
    m.cap(cross(21.1, 17.35, 11.45), 126.7, ROOF)


def leaf(m, i, sign, points, slope, foot, grid, tint):
    """One flat face of a folded corner blade. Points are along-face, height."""
    q = []
    for s, z in points:
        q.append((*turn(i, sign*s, foot[0]-(z-foot[1])*slope), z))
    if sign > 0:
        m.quad(*q, tint)
    else:
        m.quad(*q[::-1], tint)
    if grid and m.detail:
        across, up = grid
        for k in range(1, up):
            m.wire(along(q[0], q[3], k/up), along(q[1], q[2], k/up), .085, SILVER)
        for k in range(1, across):
            m.wire(along(q[0], q[1], k/across), along(q[3], q[2], k/across), .085, SILVER)
    m.wire(q[3], q[2], .2, SILVER)
    m.wire(q[1], q[2], .24, SILVER)
    m.wire(q[0], q[3], .14, SILVER)


def crown(m):
    """Three nested sets of folded corners around an open slot on each side."""
    pale, middle, bright = washed("8db3bc"), glow("9dc4c3"), glow("b0d3cf")
    for i in range(4):
        for sign in (-1, 1):
            leaf(m, i, sign, [(BAY, 117.7), (19.4, 117.7), (17.4, 126.9), (11.45, 126.9)],
                 .215, (19.4, 117.7), (3, 6), BLUE)
            leaf(m, i, sign, [(4.5, 126.7), (17.42, 126.7), (15.85, 134.2), (4.5, 131)],
                 .215, (19.4, 117.7), (7, 3), pale)
            leaf(m, i, sign, [(2.8, 126.7), (15.1, 126.7), (10.9, 143.6), (2.8, 138.8)],
                 .25, (15.1, 126.7), (5, 7), middle)
            leaf(m, i, sign, [(1.45, 126.7), (12.4, 126.7), (4.75, 157.5), (1.45, 152)],
                 .25, (12.4, 126.7), (5, 13), bright)
        # Blank sign housing, leaning back from the parapet. No emblem.
        foot = [turn(i, *p) for p in ((-7.3, 17.3), (-7.3, 19.3), (7.3, 19.3), (7.3, 17.3))]
        head = [turn(i, *p) for p in ((-6.35, 17.2), (-6.35, 18.2), (6.35, 18.2), (6.35, 17.2))]
        m.prism(foot, 126.7, 134.3, mirror("7798a6"), STEEL, head)
        for s, t in ((-7.3, -6.35), (-3.6, -3.3), (3.6, 3.3), (7.3, 6.35)):
            m.wire((*turn(i, s, 19.4), 126.8), (*turn(i, t, 18.3), 134.3), .2, SILVER)
        disc = [(2.75*cos(pi*k/8), 130.6+2.75*sin(pi*k/8)) for k in range(16)]
        rim = [(*turn(i, s, 18.95-(z-130.6)*.145), z) for s, z in disc]
        hub = (*turn(i, 0, 18.95), 130.6)
        for k in range(16):
            m.tri(hub, rim[k], rim[(k+1) % 16], washed("c4d0cf"))
        # White bracing is visible between the tallest blades.
        if m.detail:
            for k in range(7):
                z = 132.5+2.7*k
                o = 12.1-(z-126.7)*.25
                l, r = (*turn(i, -1.45, o), z), (*turn(i, 1.45, o), z)
                mid = (*turn(i, 0, o), z+1.25)
                m.wire(l, mid, .17, SILVER)
                m.wire(mid, r, .17, SILVER)
        m.light(*turn(i, 0, 10), 139, 6, "cfe9e4")
    m.prism(rectangle(X, Y, 9, 9), 126.7, 146, "aebbb9", cap=False)
    m.cap(rectangle(X, Y, 14.7, 14.7), 146.1, "737d80")
    m.box(X-1.5, Y+1.2, 146.1, 4.6, 3.6, 2.2, "a9b1b0", bottom=False)
    m.column(X+1.5, Y-1.6, 146.1, .8, 8.6, "d9dfdc", 4, .35)


def build(m):
    podium(m)
    garage(m)
    neighbours(m)
    shaft(m)
    crown(m)
    for y in (-32, -22.5, -13, -3.5):
        m.light(-50, y, 6.4, 9, "ffcf89")
    for x in (-21, -10):
        m.light(x, -43.5, 6, 8, "ffcf89")
