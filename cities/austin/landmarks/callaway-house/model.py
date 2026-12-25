"""The Callaway House · student residence, Austin, Texas."""
from art import brick, curtain, glass, lit_stone, metal, pavers, rectangle, standing_seam, turf, warm, water
from details import hip

# Local axes follow the street grid. The survey joins this block to University
# House and a small hip-roofed neighbour, so the cuts stop at the lot lines.
PLACE = dict(name="The Callaway House Austin", at=[-97.7434384, 30.2845942], angle=-4.9,
             group="building", order=99, view=[-2, 14, 24, 18.1, 56, 214], detail=67,
             buildingCut=[[-3.8, 23.4, 86, 52.8],
                          [(-46.8, -24.6), (-.15, -24.6), (-.15, -3), (-46.8, -3)],
                          [(-36.95, -38.85), (-8.3, -38.85), (-8.3, -24.6), (-36.95, -24.6)]],
             anchor=[-22.5, 28, 63])

DECK, ROOF, FLOORS = 21.6, 53.6, 11
RISE = (ROOF-DECK)/FLOORS
CREAM, TAUPE, CLAY = "d3c1a6", "a08f80", "9a5443"
PANE = "4f6f80"
TRIM = lit_stone("e2d6c1")
BRICK = brick("8f4636")
SCREEN = metal("63393f")

TOWER = [(-33.5, -21.4), (-9.1, -21.4), (-9.1, -14.4), (-3.3, -14.4), (-3.3, -4),
         (-18.2, -4), (-21.2, -1), (-21.2, 9), (-17.2, 13), (-13.5, 13), (-11.5, 10.4),
         (13, 10.4), (14.8, 13), (17.8, 10), (17.8, -2.7), (28.2, -2.7), (28.2, 2), (34, 2),
         (34, 25.5), (29.5, 30), (-33.5, 30), (-38, 25.5), (-38, -17.4)]


def occupied(face, floor, bay):
    """The same rooms are lit in the near and distant meshes."""
    return (face*17+floor*29+bay*41+floor*bay*7) % 23 < 5


def opening(m, w, face, j, bay, s, width):
    """One bedroom window. Distant dark rooms are drawn by their floor's infill."""
    on = occupied(face, j, bay)
    z = DECK+j*RISE+.82
    if on or m.detail:
        w.panel(s, z, width, 1.55, (warm if on else glass)(PANE), .1)


def rooms(m, w, face, *, stripe=True, dark=False):
    """Paired windows share a taupe infill. Clay strips divide the long walls."""
    n = max(1, round(w.length/7.7))
    step = w.length/n
    strips = [i for i in range(1, n) if stripe and i % 3 == (1 if n < 6 else 2)]
    for i in strips:
        w.panel(i*step, DECK, 1.7, RISE*(FLOORS-1), CLAY, .06)
    if dark:
        w.panel(w.length/2, ROOF-2*RISE, w.length-.5, RISE*1.72, TAUPE, .045)
    for j in range(FLOORS):
        z = DECK+j*RISE+.82
        for i in range(n):
            s = (i+.5)*step
            w.panel(s, z, 4.75 if not m.detail else 2.0, 1.55,
                    TAUPE if m.detail else "7d7d7a", .075)
            for k in (0, 1):
                opening(m, w, face, j, 2*i+k, s+(k-.5)*3.35, 1.42)
        if m.detail:
            for i in strips:
                if j < FLOORS-1:
                    opening(m, w, face, j, 40+i, i*step, .95)
    joints(m, w)


def corner(m, w, face):
    """Clay window bays on the clipped street corners."""
    w.panel(w.length/2, DECK-3.8, w.length, ROOF-DECK+3.8, CLAY, .05)
    for j in range(FLOORS):
        if not m.detail and not occupied(face, j, 1):
            w.panel(w.length/2, DECK+j*RISE+.72, 2.5, 1.75, glass(PANE), .1)
        elif m.detail:
            w.panel(w.length/2, DECK+j*RISE+.62, 2.75, 1.95, TRIM, .085)
        opening(m, w, face, j, 1, w.length/2, 2.5)
        if m.detail:
            w.panel(w.length/2, DECK+j*RISE+.82, .1, 1.55, TRIM, .13)
    joints(m, w)


def joints(m, w):
    if m.detail:
        for j in range(FLOORS):
            w.panel(w.length/2, DECK+j*RISE-.1, w.length, .2, "bfae95", .09)


def coping(m, ring, z, h, paint, t=.36):
    for w in m.walls(ring):
        w.box(w.length/2, z, w.length, t, h, paint, -t/2+.09)


def garage(m, w, face, base, skip=()):
    """Offset louvered and ribbed screens in front of four parking levels."""
    n = max(1, round(w.length/8.1))
    step = w.length/n
    tall = (18.7-base)/4
    for i in range(n):
        s = (i+.5)*step
        if i in skip:
            w.panel(s, base, step, 18.7-base, BRICK, .16)
            continue
        gap = (i*2+face) % 4
        for j in range(4):
            z = base+j*tall
            if j == gap:
                # Open tray: concrete guard, with some pools of garage light.
                w.panel(s, z, step-.3, 1.05, "aaa194", .12)
                if (i+face) % 2 == 0:
                    w.panel(s-step*.18, z+1.75, step*.36, .8, warm("8a7356"), .1)
                continue
            w.panel(s, z+.05, step-.24, tall-.1, SCREEN if (i+j) % 3 else metal("704449"), .3)
            if m.detail:
                if i % 2:
                    for k in range(1, 6):
                        w.panel(s, z+k*tall/6, step-.3, .17, "8f6663", .35)
                else:
                    for k in range(1, 8):
                        w.panel(s+(k/8-.5)*(step-.3), z+.1, .12, tall-.2, "875c5b", .35)
        w.box(i*step+.12, base, .3, .5, 18.9-base, "b5b1a9", .3)


def shopfront(m, w, face, top, span, lit_from=0):
    """Dining hall and lobby glazing behind square concrete columns."""
    n = max(1, round(w.length/4.05))
    step = w.length/n
    for i in range(n):
        lamp = i >= lit_from and (i*5+face) % 7 < 3
        w.panel((i+.5)*step, .75, step-.5, top-1.15, (warm if lamp else glass)("536a70"), .09)
        if m.detail:
            w.panel((i+.5)*step, .75, .12, top-1.15, "343c3e", .13)
            w.panel((i+.5)*step, 3.45, step-.5, .12, "343c3e", .13)
        if i % 2 == 0 and span[0] < i*step < span[1]:
            w.box(i*step+.2, -2.5, .62, .62, top+2.5, "b9b4aa", 2.1)


def podium(m):
    floor = pavers("b9ad9c")
    base = [(-41.5, -23.4), (-4.9, -23.4), (-4.9, -14.4), (-3.3, -14.4), (-3.3, -3),
            (37.6, -3), (37.6, 47.5), (-41.5, 47.5)]
    m.prism(base, -4, 17.7, "5b5250", "b8b4ab")
    walls = m.walls(base)
    # Plain party walls facing the neighbours on the south side.
    walls[0].panel(walls[0].length/2, -4, walls[0].length, 25.6, CREAM, .05)
    for i in (2, 3, 4):
        walls[i].panel(walls[i].length/2, -4, walls[i].length, 21.7, CREAM, .05)
    for i, z, skip in ((5, 5.3, (0,)), (6, 6.9, (9,)), (7, 3.8, (4,))):
        w = walls[i]
        w.panel(w.length/2, -4, w.length, 4.7, BRICK, .07)
        garage(m, w, i, z, skip)
        w.box(w.length/2, 17.7, w.length, .3, 1.05, SCREEN, .1)
    shopfront(m, walls[5], 5, 4.9, (21, 51), 2)
    shopfront(m, walls[6], 6, 5.0, (0, 52))
    w = walls[7]
    n = 9
    for i in range(n):
        w.panel((i+.5)*w.length/n, 1.2, 5.5, 2.2, glass("454c4e"), .1)
    # The street canopy steps up toward the entrance on 22nd Street.
    m.box(39.55, 33, 4.72, 3.9, 30, .42, "bcb7ac")
    m.box(25.2, 49.5, 4.72, 32.6, 4, .42, "bcb7ac")
    m.box(-3, 49.5, 6.3, 23.8, 4, .42, "bcb7ac")
    for x in (-12, -4, 4, 14, 24, 34):
        m.light(x, 49.2, 4.4, 5, "ffc985", m.detail)
    for y in (24, 34, 44):
        m.light(39.4, y, 4.3, 5, "ffc985", m.detail)
    # Raised amenity level, courtyard and pool terrace.
    m.prism([(-41.5, -23.4), (-9.1, -23.4), (-9.1, -21.4), (-33.5, -21.4), (-38, -17.4), (-41.5, -17.4)],
            17.7, DECK, CREAM, "c2b8a8")
    m.prism([(-21.2, -4), (-3.3, -4), (-3.3, -3), (17.8, -3), (17.8, 13), (-21.2, 13)], 17.7, DECK, CREAM, floor)
    m.prism([(3.8, 30), (34, 30), (34, 44.8), (3.8, 44.8)], 17.7, DECK, "766b65", floor)


def courtyard(m):
    m.box(-9.5, 3.5, DECK, 13, 8.6, .12, "987052", bottom=False)
    for x, y, w, d in ((-17.8, 4, 3, 7), (1.6, -.8, 6, 1.7), (13.8, 4.5, 3.4, 8), (6.5, 5, 4, 3)):
        m.box(x, y, DECK, w, d, .55, "62605b", top=turf("8c9461"), bottom=False)
        if m.detail:
            m.tree(x, y, DECK+.55, 3.2, "oak")
    m.box(7.5, -2.9, DECK, 20, .08, 1.15, glass("93b4b8"))
    m.light(-9, 3, DECK+2.6, 6, "ffc384", m.detail)
    m.light(8, 2, DECK+2.6, 5, "ffc384", m.detail)
    if m.detail:
        for i in range(4):
            x = -14+3*i
            m.box(x, 3.4+(i % 2)*2, DECK+.12, 1.8, .8, .75, "cfa77a", bottom=False)
            m.column(x+1.4, 2, DECK+.12, .42, .7, "d9683a" if i % 2 else "aebac1", 8)


def terrace(m):
    # Amenity pavilion with its pale standing-seam roof.
    pav = rectangle(-10.2, 37.6, 26.6, 10.8)
    m.prism(pav, 17.7, 25.5, "9a5a49", cap=False)
    for i, w in enumerate(m.walls(pav)):
        if i == 0:
            continue
        n = max(1, round(w.length/3.4))
        for j in range(n):
            lamp = (j*3+i) % 5 == 0
            w.panel((j+.5)*w.length/n, 21.8, w.length/n-.35, 3, (warm if lamp else glass)("52727d"), .08)
    m.box(-10.2, 37.7, 25.5, 28.1, 12, .55, metal("a9b4b6"), top=standing_seam("aeb8b9"))
    # Pool and spa occupy the surveyed gap in the laser returns.
    m.box(21, 38.8, DECK, 11.6, 6.5, .22, "e6dfcf", bottom=False)
    m.box(21, 38.8, DECK+.22, 10, 5, .06, water("4fb2c4"), bottom=False)
    m.box(14.1, 38.8, DECK, 1.7, 2.5, .3, "e6dfcf", top=water("65c4d0"), bottom=False)
    m.light(21, 38.8, DECK+1.2, 6, "6fdde4")
    m.box(19, 44.7, DECK, 30, .08, 1.15, glass("93b4b8"))
    m.box(33.9, 37.4, DECK, .08, 14.6, 1.15, glass("93b4b8"))
    # Clay-red steel trellis along the 22nd Street edge.
    for x in range(11, 33, 7):
        for y in (42.2, 44.4):
            m.box(x, y, DECK, .2, .2, 3.4, "8f4a43")
    for y in (42.2, 44.4):
        m.box(21.5, y, 24.9, 21.8, .2, .28, "9c5148")
    if m.detail:
        for i in range(25):
            m.box(11+i*.875, 43.3, 25.18, .13, 2.8, .14, "a65a50")
        for i in range(6):
            m.box(16+i*1.9, 34.2, DECK, .75, 1.9, .4, "efe9da", bottom=False)
        # Parking stalls on the open deck at the northwest corner.
        for i in range(6):
            m.box(-36, 31.5+i*2.65, 17.7, 5, .12, .04, "f0ebe0", bottom=False)


def stairs(m):
    # Two plain brick shafts face the south. Their broad sides are the end walls.
    for ring in ([(-9.1, -23.5), (-4.9, -23.5), (-4.9, -14.4), (-9.1, -14.4)],
                 [(28.2, -3), (37.7, -3), (37.7, 2), (28.2, 2)]):
        m.prism(ring, -4, 58.1, BRICK, "d9d5cb")
        coping(m, ring, 58.1, .5, "c5bbac")
        w = max(m.walls(ring), key=lambda f: f.length)
        w.panel(w.length*.72, 55.8, 1.7, .7, "3c3533", .06)
        if m.detail:
            for f in m.walls(ring):
                for j in range(12):
                    f.panel(f.length/2, DECK+j*RISE, f.length, .09, "74382c", .05)
    # The entrance stair rises through a translucent lantern and tilted roof.
    x0, x1, y0, y1 = -27.4, -17.6, 20.4, 36
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, 17.7, 55.6, BRICK, cap=False)
    def top(y):
        return 60.35+(y-y0)/(y1-y0)*1.1
    glow = curtain("a9bfc4")
    for (a, b), (c, d) in zip(ring, ring[1:]+ring[:1]):
        m.quad((a, b, 55.6), (c, d, 55.6), (c, d, top(d)), (a, b, top(b)), glow)
    edge = [(x0-.7, y0-.5), (x1+.7, y0-.5), (x1+.7, y1+1), (x0-.7, y1+1)]
    low = [(x, y, top(y)-.05) for x, y in edge]
    high = [(x, y, top(y)+.35) for x, y in edge]
    m.quad(*high, "dcdad2")
    m.quad(*low[::-1], "6e6863")
    for i in range(4):
        k = (i+1) % 4
        m.quad(low[i], low[k], high[k], high[i], metal("5c5f61"))
    w = m.wall((x1, y1), (x0, y1))
    if m.detail:
        for i in range(8):
            w.panel((i+.5)*w.length/8, 55.6, .1, 5.6, "7c898b", .05)
    e = m.wall((x1, 30), (x1, 36))
    for j in range(11):
        e.panel(1.1, DECK+j*RISE+.5, 1.2, 1.9, (warm if j % 4 == 1 else glass)("60757c"), .07)


def rooftop(m):
    m.box(23, 17.2, ROOF, 6, 6, 3, "c9c4ba", top="e2dfd7", bottom=False)
    m.box(-27, 14, ROOF, 5.4, 11, 2, "c9c4ba", top="e2dfd7", bottom=False)
    m.box(-31.2, 25.8, ROOF, 4.4, 4.4, 2.1, "c9c4ba", top="e2dfd7", bottom=False)
    m.box(24, 25.6, ROOF, 5.4, 4, 2.1, "c9c4ba", top="e2dfd7", bottom=False)
    rows = ((-5, 23, 5), (3.5, 23, 5), (10.8, 23, 9), (-28.5, -12.5, 8), (-14.5, -11.5, 3))
    for x, y, n in rows:
        if m.detail:
            for i in range(n):
                m.box(x+i*1.2, y, ROOF+.2, .75, 2.7, 1.15, "8d9595", top="626b6d", bottom=False)
        else:
            m.box(x+(n-1)*.6, y, ROOF, n*1.2, 2.7, 1.2, "8d9595", bottom=False)
    if m.detail:
        for x, y, w, d in ((-10, 17, 11, .5), (8, 16.4, 11, .5), (-29.5, 0, .5, 11), (28, 10, .5, 8)):
            m.box(x, y, ROOF, w, d, .5, "b8b8b1", bottom=False)
        for x, y in ((-14, 26), (8, 27), (30, 21), (-34, 5), (-33, -9), (-21, -17)):
            m.box(x, y, ROOF, 1.5, 1.3, .9, "a9aaa4", bottom=False)


def house(m):
    """Low neighbour swallowed by the same survey outline, kept deliberately plain."""
    wall = "c9bda9"
    m.box(-27.3, -31.75, -3, 16.6, 13.1, 11, wall, top=False)
    hip(m, -27.3, -31.75, 8, 17.6, 14.0, 4.3, "766f63")
    m.box(-13.5, -30.4, -3, 10.8, 11.2, 10.65, wall, top="dedbd1")
    hip(m, -12.5, -27.8, 7.7, 8, 5.6, 1.5, "766f63")
    for i, w in enumerate(m.walls(rectangle(-27.3, -31.75, 16.6, 13.1))):
        if i in (0, 3):
            for j in range(2):
                for k in range(4):
                    w.panel((k+.5)*w.length/4, 1.7+j*3.1, 1.2, 1.6,
                            (warm if (i+j*2+k) % 5 == 0 else glass)("56666c"), .06)


def build(m):
    podium(m)
    m.prism(TOWER, 17.7, ROOF, CREAM, "dfdcd3")
    coping(m, TOWER, ROOF, .95, TRIM)
    walls = m.walls(TOWER)
    for i in (0, 4, 6, 13, 17, 19, 21):
        rooms(m, walls[i], i, dark=i in (0, 21), stripe=i in (0, 17, 19, 21))
    for i in (18, 20, 22):
        corner(m, walls[i], i)
    # Courtyard side of the north wing, divided by its glazed open stair.
    a, b = TOWER[10], TOWER[11]
    rooms(m, m.wall(a, (1.2, a[1])), 10, stripe=False)
    rooms(m, m.wall((8.5, b[1]), b), 11, stripe=False)
    court = m.wall(a, b)
    court.panel(14.6, DECK, 3.6, ROOF-DECK+.7, glass("5f8790"), .1)
    court.panel(18.2, DECK, 3.5, ROOF-DECK+.95, BRICK, .12)
    for j in range(FLOORS):
        if j % 3 != 1:
            court.panel(14.6, DECK+j*RISE+1.7, 2.5, .55, warm("8aa3a2"), .14)
        if m.detail:
            court.panel(14.6, DECK+j*RISE, 3.6, .22, "b9b9b1", .15)
    # Narrow end elevations toward San Antonio Street.
    for i, s in ((3, 3.2), (3, 8), (14, 7.5), (14, 2.5)):
        w = walls[i]
        for j in range(FLOORS):
            opening(m, w, i, j, int(s), s if s < w.length-1 else w.length/2, 1.15)
    joints(m, walls[3])
    joints(m, walls[14])
    stairs(m)
    courtyard(m)
    terrace(m)
    rooftop(m)
    house(m)
