"""Metal-fronted loft on East 22nd Street with a diagonal roofscape."""
from art import brick, glass, leaf, metal, standing_seam, window

PLACE = dict(name="18 East 22nd Street", at=[-73.9885688, 40.7400335],
             angle=-29.45, group="building", view=[0, 5, 11, 20.2, 32, 232],
             detail=52, replace=[[0, 0, 5, 14]])

WIDTH, DEPTH, ROOF = 8.18, 20.4, 17.53
FRONT, BACK = 10.0, -10.2
BASE, STOREY = 3.6, 3.35
# Centre from the east edge, then width. The middle studio window is wider.
BAYS = (1.425, 1.75), (4.09, 2.98), (6.755, 1.75)
LIT = {(0, 1), (1, 0), (2, 2)}


def sloped(m, ring, heights, side, top):
    """A convex volume on the roof with a separate height at each corner."""
    n = len(ring)
    for i in range(n):
        j = (i + 1) % n
        m.quad((*ring[i], ROOF), (*ring[j], ROOF), (*ring[j], ROOF + heights[j]),
               (*ring[i], ROOF + heights[i]), side)
    points = [(*p, ROOF + h) for p, h in zip(ring, heights)]
    for i in range(1, n - 1):
        m.tri(points[0], points[i], points[i + 1], top)


def street_front(m):
    steel, dark, edge = "616b74", "3e464d", "77828b"
    wall = m.wall((WIDTH / 2, FRONT), (-WIDTH / 2, FRONT))
    wall.box(WIDTH / 2, 0, WIDTH, .12, ROOF, dark, out=.06, top=False)
    for s in (.275, WIDTH - .275):
        wall.box(s, 0, .55, .22, 17.0, steel, out=.17)
    # Street level: two dark shopfront bays and a recessed-looking entrance.
    for s, w in BAYS[:2]:
        wall.panel(s, .62, w, 2.3, glass("40515a"), .15)
        wall.box(s, .1, w, .1, .48, steel, out=.17)
    wall.panel(6.755, .1, 1.3, 2.6, "2e3436", .15)
    wall.box(WIDTH / 2, 3.12, WIDTH, .34, .42, steel, out=.23)

    for floor in range(4):
        z = BASE + STOREY * floor
        for s in (2.45, 5.73):
            wall.box(s, z - .06, .3, .16, 3.2, steel, out=.18, top=False)
        for bay, (s, w) in enumerate(BAYS):
            occupied = (floor, bay) in LIT
            if occupied and bay == 1:
                wall.panel(s - w / 4, z + .1, w / 2, 2.42, window("a7a48f"), .15)
                wall.panel(s + w / 4, z + .1, w / 2, 2.42, glass("849a9f"), .15)
            else:
                wall.panel(s, z + .1, w, 2.42,
                           window("a7a48f") if occupied else glass("849a9f"), .15)
            if m.detail:
                for x in (s - w / 2 + .045, s + w / 2 - .045):
                    wall.box(x, z + .1, .09, .08, 2.42, edge, out=.17)
                wall.box(s, z + 2.47, w, .1, .09, edge, out=.18)
                wall.box(s, z + 2.64, w - .2, .06, .4, steel, out=.16)
        if floor < 3:
            wall.box(WIDTH / 2, z + 3.12, WIDTH, .42, .19, edge, out=.26)
            if m.detail:
                wall.box(WIDTH / 2, z + 3.03, WIDTH - .5, .28, .09, steel, out=.2)
                for s in (2.45, 5.73):
                    wall.box(s, z + 2.6, .22, .2, .43, edge, out=.31)

    # Bracketed top cornice. Its height stays in the overview.
    wall.box(WIDTH / 2, 16.72, WIDTH, .3, .78, steel, out=.17)
    wall.box(WIDTH / 2, 17.5, WIDTH, .72, .24, edge, out=.24)
    wall.box(WIDTH / 2, 17.74, WIDTH, .58, .24, steel, out=.17)
    if m.detail:
        for i in range(12):
            wall.box(.35 + i * .68, 17.18, .2, .22, .32, edge, out=.42)
        for s in (.12, WIDTH - .12, .43, WIDTH - .43):
            for i in range(38):
                wall.box(s, .5 + i * .42, .065, .035, .065, edge, out=.295)


def roof(m):
    seam, fascia = standing_seam("dcdccb"), metal("8f918a")
    timber, pale = "94785f", "b59b79"
    m.box(0, -.15, ROOF - .02, WIDTH, DEPTH - .3, .03, "85827b", bottom=False)
    # Warm roof surface and the raised deck behind the street parapet.
    m.box(0, 5.65, ROOF + .01, WIDTH - .3, 2.5, .06, "b09a80", bottom=False)
    m.box(0, 8.33, ROOF, WIDTH - .24, 2.86, .43, "a58b70", bottom=False)
    for x in (-WIDTH / 2 + .09, WIDTH / 2 - .09):
        m.box(x, -.1, ROOF, .18, 20.0, .3, "75665b", bottom=False)
    m.box(0, BACK + .1, ROOF, WIDTH, .2, .3, "75665b", bottom=False)

    # Two diagonal monitors descend southeast. Lidar fixes their major planes.
    first = [(-3.95, 1.93), (-3.95, -8.2), (-3.07, -8.2), (.89, -.59)]
    heights = [1.0 - .24 * ((x + 2.1) * .88 - (y - .85) * .47) for x, y in first]
    sloped(m, first, heights, fascia, seam)
    a, b, c, d = (-2.5, -7.85), (-.55, -8.87), (3.15, -1.77), (1.2, -.75)
    sloped(m, [a, b, c, d], [1.5, .45, .45, 1.5], fascia, seam)
    north = m.wall(d, a)
    for i in range(6):
        s = north.length * (i + .5) / 6
        north.panel(s, ROOF + .55, 1.16, .78,
                    window("9fa99b") if i == 2 else glass("647f86"), .05)

    # Timber stair enclosure, with a flat rear and stepped-down front.
    p, q, r, s = (-1.5, .95), (.9, .05), (1.9, 3.65), (-.4, 4.55)

    def across(t):
        return (tuple(u + (v - u) * t for u, v in zip(p, s)),
                tuple(u + (v - u) * t for u, v in zip(q, r)))
    profile = (0, 2.6), (.42, 2.45), (.82, 1.4), (1, 1.35)
    for i, ((t, h), (u, k)) in enumerate(zip(profile, profile[1:])):
        left, right = across(t)
        far_left, far_right = across(u)
        m.quad((*left, ROOF + h), (*right, ROOF + h), (*far_right, ROOF + k),
               (*far_left, ROOF + k), pale if i != 1 else timber)
        m.quad((*right, ROOF), (*far_right, ROOF), (*far_right, ROOF + k),
               (*right, ROOF + h), timber)
        m.quad((*far_left, ROOF), (*left, ROOF), (*left, ROOF + h),
               (*far_left, ROOF + k), timber)
    m.quad((*p, ROOF), (*q, ROOF), (*q, ROOF + 2.6), (*p, ROOF + 2.6), timber)
    m.quad((*r, ROOF), (*s, ROOF), (*s, ROOF + 1.35), (*r, ROOF + 1.35), timber)
    if m.detail:
        for i in range(5):
            t = .47 + i * .07
            h = 2.45 - (t - .42) / .4 * 1.05
            left, right = across(t)
            m.beam((*left, ROOF + h + .03), (*right, ROOF + h + .03), .045, pale, 4)

    # Low ribbed cover, planters and the two slender parapet poles.
    m.box(2.95, .75, ROOF, 1.45, 1.35, .55, metal("808987"), bottom=False)
    for x, y, h in ((1.05, 7.75, .95), (2.35, 7.75, 1.05), (1.05, 8.95, .7),
                    (2.35, 8.95, .9), (-1.0, 8.6, .35)):
        m.box(x, y, ROOF + .43, .9, .7, .42, timber, bottom=False)
        if h > .5:
            m.box(x, y, ROOF + .85, .7, .5, h - .42, leaf("74805a"), bottom=False)
    for x in (.2, 2.9):
        m.column(x, 9.75, ROOF + .4, .035, 1.6, metal("aeb6b8"), 5)
    if m.detail:
        for i in range(5):
            m.box(2.4 + i * .275, .75, ROOF + .55, .06, 1.35, .05, "a4aca9", bottom=False)
        for i in range(9):
            m.box(0, 7.1 + i * .3, ROOF + .43, WIDTH - .3, .025, .012, timber, bottom=False)


def build(m):
    m.box(0, (FRONT + BACK) / 2, 0, WIDTH, FRONT - BACK, ROOF, brick("805f50"), top=False)
    street_front(m)
    roof(m)
    # The rear is estimated from ordinary loft construction.
    rear = m.wall((-WIDTH / 2, BACK), (WIDTH / 2, BACK))
    for floor in range(5):
        z = .85 if not floor else BASE + STOREY * (floor - 1) + .75
        for bay, s in enumerate((1.45, 4.09, 6.73)):
            on = (floor, bay) in {(1, 2), (3, 0)}
            rear.panel(s, z, 1.35, 1.95, window("969582") if on else glass("56686d"), .04)
            if m.detail:
                rear.box(s, z - .13, 1.6, .16, .13, "a49a8b", out=.08)
                rear.box(s, z + .95, 1.35, .05, .06, metal("505b61"), out=.06)
