"""USPS South Postal Annex on Fort Point Channel, 25 Dorchester Avenue.

Two joined mail halls, 447 m long. +Y runs north along the channel, +X faces
the water. The north hall is charcoal metal with staggered white bands and
bent intake pipes. The south hall is brick with concrete courses.
"""
from math import cos, pi, sin, tau
from art import brick, glass, metal, warm, window

# One tight outline around both halls. The notch on the channel side keeps the
# small yard booths, and the two bumps hold the sloping dock hoods.
MASK = [(-66, -422.6), (8, -422.6), (8, -339), (15, -339), (15, -256), (8, -256),
        (8, -152.2), (14.5, -152.2), (14.5, 28.2), (-69.2, 28.2), (-69.2, -152.2),
        (-66, -152.2)]
PLACE = dict(name="South Postal Annex", group="building", at=[-71.053742, 42.3506687],
             angle=-26.396, view=[0, -78, 14, 17.45, 60, -64], anchor=[-16, -60, 40],
             replace=[MASK], detail=95)

CHAR = "4a4a47"
CHAR_DARK = "393a39"
WHITE = "d9dbd9"
ROOF = "bfc3c1"
PATCH = "bccacd"
BRICK = brick("916555")
CONCRETE = "b9b09f"
DARK = "272b2d"
PANE = glass("4d6670")
LIT = window("5c7078")
YELLOW = "d3a035"
PIPE = metal("85827a")
BASE = -1.5                    # walls reach below the gently sloping yard


def inset(ring, d):
    """Move the edges of a square-cornered, counterclockwise outline inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        (px, py), (nx, ny) = ring[i-1], ring[(i+1) % len(ring)]
        sx = sy = 0
        for ax, ay, bx, by in ((px, py, x, y), (x, y, nx, ny)):
            if abs(bx-ax) > abs(by-ay): sy = d if bx > ax else -d
            else: sx = -d if by > ay else d
        out.append((x+sx, y+sy))
    return out


def block(m, ring, z, roof, top, wall, coping):
    """A hall with a real parapet close up, and a plain lid at a distance."""
    if not m.detail:
        m.prism(ring, z, top, wall, cap=ROOF)
        return
    m.prism(ring, z, top, wall, cap=False)
    inner = inset(ring, .55)
    m.cap(ring, top, coping, [inner])
    m.sides(inner[::-1], roof, inner[::-1], top, coping)
    m.cap(inner, roof, ROOF)


def area(m, x0, x1, y0, y1, z, top, wall, roof=ROOF):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, wall, top=roof, bottom=False)


def band(w, a, b, z, h, tint, out=.1):
    w.panel((a+b)/2, z, b-a, h, tint, out)


def disc(w, s, z, r, tint, out, n):
    c = w.pt(s, z, out)
    p = [w.pt(s+r*cos(tau*i/n), z+r*sin(tau*i/n), out) for i in range(n)]
    for i in range(n):
        w.model.tri(c, p[i], p[(i+1) % n], tint)


def north_hall(m):
    main = [(-42.8, -152.2), (10.85, -152.2), (10.85, 27.3), (-42.8, 27.3)]
    m.prism(main, BASE, 32.2, CHAR, cap=ROOF)
    # The taller screen turns the southeast corner.
    m.prism([(-1, -152.2), (10.85, -152.2), (10.85, -108.8), (4.5, -108.8),
             (4.5, -147.4), (-1, -147.4)], 32.2, 35.9, CHAR, cap=ROOF)

    # Channel front. Distances run north from the southern corner.
    w = m.wall((10.85, -152.2), (10.85, 27.3))
    y = lambda north: north+152.2
    end = w.length
    band(w, 0, y(-67), 25.3, 2.1, WHITE)
    band(w, 0, y(-52), 21.8, .8, WHITE)
    band(w, 0, end, 17.6, 2.1, WHITE)
    band(w, 0, y(-47), 13.8, .8, WHITE)
    band(w, 0, end, 9.8, .9, WHITE)
    for a, b, z, h in ((-133, -124, 19.7, 2.1), (-86, -73, 19.7, 2.1), (-105, -91, 10.7, 3.1)):
        band(w, y(a), y(b), z, h, PATCH, .13)
    # Small square lights cluster on the white courses.
    openings = [(-145, 25.6), (-137, 25.6), (-129, 25.6), (-101, 25.6),
                (-137, 18.1), (-129, 18.1), (-101, 18.1), (-94, 18.1), (-84, 18.1), (-77, 18.1),
                (-69, 18.1), (-27, 18.1), (-18, 18.1), (-8, 18.1), (0, 18.1), (11, 18.1), (20, 18.1),
                (-137, 11.4), (-101, 11.4), (-87, 11.4), (-20, 12.2), (-3, 12.2), (11, 12.2), (20, 12.2),
                (-2, 24.6), (10, 21.6)]
    for i, (at, z) in enumerate(openings):
        lamp = i in (3, 9, 16, 22)
        if m.detail or lamp or i % 2:
            w.panel(y(at), z, 1.55, 1.95, LIT if lamp else PANE, .2)
    ports = (-93, -86, -82, -75, -71, -65, -56, -52, -48.5, -42, -39, -32, -28.5, -25, -20,
             -16.5, -12, 10, 15.5, 19)
    for i, at in enumerate(ports):
        if m.detail: disc(w, y(at), 26.3, 1.02, "b6bcb9", .16, 12)
        disc(w, y(at), 26.3, .8, LIT if i in (4, 13) else PANE, .22, 12 if m.detail else 6)
    # Bent intake pipes in two pairs, mouths turned north. One pair sits by the step
    # in the roofline, the other is centred on the surveyed stair head at y=-37.5.
    for at in (-118.5, -110, -41.75, -33.25):
        for z in (28.4, 21.3, 14.7, 9.4):
            x = 10.85
            n = 9 if m.detail else 5
            if m.detail:
                m.beam((x, at, z), (x+.22, at, z), 1.12, DARK, n)
                m.beam((x+.1, at, z), (x+1.15, at+.35, z), .85, PIPE, n)
            m.beam((x+.95, at-.5, z), (x+1.75, at+2.7, z+.12), .85, PIPE, n)
            p = [(x+1.75+.83*cos(tau*i/n), at+2.66-.2*cos(tau*i/n), z+.12+.83*sin(tau*i/n))
                 for i in range(n)]
            for i in range(n):
                m.tri((x+1.75, at+2.66, z+.12), p[(i+1) % n], p[i], DARK)
            q = [(x+.95+.83*cos(tau*i/n), at-.46, z+.83*sin(tau*i/n)) for i in range(n)]
            for i in range(n):
                m.tri((x+.95, at-.46, z), q[i], q[(i+1) % n], PIPE)

    # Truck docks below the long white fascia.
    area(m, 10.85, 12.7, -133.5, -28.5, 7.1, 8.2, WHITE, WHITE)
    m.quad((10.85, -28.5, 7.1), (12.7, -28.5, 7.1), (12.7, -133.5, 7.1), (10.85, -133.5, 7.1), CHAR_DARK)
    for i in range(20):
        at = -130.9+i*5.25
        tint = warm("7a7466") if i in (3, 4, 11, 17) else DARK if i % 3 else "8f9491"
        w.panel(y(at), 1.2, 4.1, 4.4, tint, .12)
        if m.detail:
            w.box(y(at), .7, 4.3, .5, .5, "4a4742", .2)
    # Public entrance at the northern corner.
    band(w, y(1.5), end, BASE, 11.3, WHITE, .15)
    for at, wide in ((5.4, 5.6), (13, 5.6)):
        w.panel(y(at), .3, wide, 7.3, glass("34424a"), .22)
        if m.detail:
            for z in (2.7, 5.1): w.panel(y(at), z, wide, .16, "aeb5b5", .28)
    w.box(y(17.4), 0, 1.0, .7, 8.4, "2d5c9e", .8)
    m.prism([(10.85, 20.2), (13, 22.2), (13.6, 23.9), (13.8, 26.4), (13.4, 27.2), (10.85, 27.3)],
            6.3, 7.2, WHITE, bottom=True)
    w.panel(y(23.5), .2, 5.8, 3.3, warm("7d7a6d"), .22)
    w.box(y(23.4), 3.8, 7.2, 3.6, .75, "b8352f", 1.9)

    # Side street front, facing 245 Summer Street.
    w = m.wall((10.85, 27.3), (-42.8, 27.3))
    band(w, 0, w.length, 17.6, 2.1, WHITE)
    band(w, 0, w.length, BASE, 8.6, WHITE)
    for i in range(7):
        s = 5+i*7.2
        w.panel(s, 24.6 if i % 2 else 21.4, 1.4, 1.9, LIT if i == 4 else PANE, .2)
        w.panel(s+1.4, 15.0, 1.4, 1.9, PANE, .2)
        if m.detail: w.panel(s, 1.6, 1.5, 3.0, PANE, .2)

    # Rail side, above the low wing.
    w = m.wall((-42.8, 27.3), (-42.8, -152.2))
    band(w, 0, w.length, 25.3, 2.1, WHITE)
    band(w, 0, w.length, 17.6, 2.1, WHITE)
    for i in range(14):
        w.panel(8+i*12.4, 18 if i % 3 else 25.6, 1.6, 1.9, LIT if i in (2, 9) else PANE, .2)

    # The low wing is broken into four roofs by raised cross walls.
    m.prism([(-68.4, -152.2), (-42.8, -152.2), (-42.8, 27.4), (-68.4, 27.4)], BASE, 10.6, CHAR, cap=ROOF)
    for a, b in ((-28.4, -24.6), (-74.1, -70.3), (-119.8, -116.2)):
        area(m, -67.2, -45.7, a, b, 10.6, 13.2, CHAR)
    area(m, -57.2, -52.1, -130.6, -122.1, 10.6, 14.6, CHAR_DARK, "a7aaa6")
    w = m.wall((-68.4, 27.4), (-68.4, -152.2))
    band(w, 0, w.length, 7.6, 1.6, WHITE)
    for i in range(18):
        w.panel(5+i*10, .4, 5.4, 4.6, warm("76705f") if i in (5, 12) else CHAR_DARK, .12)
    band(m.wall((-42.8, 27.4), (-68.4, 27.4)), 0, 25.6, 7.6, 1.6, WHITE)


def north_roof(m):
    z = 32.2
    # Five asymmetric roof monitors.
    for a, b, c, top in ((4.1, 10.55, 12.55, 36.2), (-23.4, -16.75, -14.65, 35.8),
                         (-50.65, -44.05, -41.95, 35.8), (-78.15, -71.45, -69.45, 35.8),
                         (-105.65, -99.05, -96.95, 35.8)):
        l, r, e = -27.2, -7.9, 33.0
        m.quad((l, a, e), (r, a, e), (r, b, top), (l, b, top), WHITE)
        m.quad((r, c, e), (l, c, e), (l, b, top), (r, b, top), metal("9ba19f"))
        m.quad((l, a, z), (r, a, z), (r, a, e), (l, a, e), WHITE)
        m.quad((r, c, z), (l, c, z), (l, c, e), (r, c, e), WHITE)
        for x, s in ((r, 1), (l, -1)):
            p = [(x, a, z), (x, c, z), (x, c, e), (x, b, top), (x, a, e)][::s]
            for i in range(1, 4): m.tri(p[0], p[i], p[i+1], WHITE)
    # Lift and stair heads line the channel side.
    for a, b, c, d, top in ((-4.8, 4.8, -3.9, 3.9, 36.9), (-4.9, 4.7, -42.2, -32.8, 37.1),
                            (-5, 4.65, -101.3, -92.3, 36.3), (-27.2, -23.1, -90.8, -88.5, 36.3)):
        area(m, a, b, c, d, z, top, CHAR)
    # Mechanical floor and open cooling tower at the taller south end.
    area(m, -36.5, 4.4, -143.3, -133.1, z, 39.0, CHAR)
    area(m, -5.1, 4.4, -133.1, -124.3, z, 36.7, CHAR)
    area(m, -30.6, -11.4, -126.8, -112.7, z, 39.4, CHAR_DARK, "9a9d99")
    area(m, -11.4, -3.7, -124.3, -115.3, z, 39.4, CHAR_DARK, "9a9d99")
    area(m, -18.8, -12.1, -124.5, -117.3, 39.4, 44.8, metal("a9adab"), "8d918f")
    # Yellow roof-edge rail, and a dish on the northern corner.
    m.box(10.2, -40.8, 33.1, .3, 135.6, .42, YELLOW)
    m.box(-16, 26.7, 33.1, 52, .3, .42, YELLOW)
    c = (8.6, 24.6, 35.4)
    n = 12 if m.detail else 7
    # The bowl opens to the southeast, tipped upward.
    u, v, f = (.707, .707, 0), (-.354, .354, .866), (.612, -.612, .5)
    rim = [tuple(c[k]+1.7*(u[k]*cos(tau*i/n)+v[k]*sin(tau*i/n)) for k in range(3)) for i in range(n)]
    back = tuple(c[k]-.6*f[k] for k in range(3))
    for i in range(n):
        j = (i+1) % n
        m.tri(back, rim[i], rim[j], "d8dad5")
        m.tri(back, rim[j], rim[i], "aeb2ad")
    m.beam((8.6, 24.6, z), back, .16, PIPE, 5)
    if not m.detail:
        return
    for i in range(16):
        m.box(10.2, -107+i*8.8, z, .24, .24, .9, YELLOW)
    for i in range(6):
        m.box(-40+i*9.4, 26.7, z, .24, .24, .9, YELLOW)
    # Grey walkway pads beside the monitors. Positions are approximate.
    for x, y, w, d in ((-35.5, -47, .8, 130), (-20.8, 18, 29.4, .8), (-6.3, -46, .7, 128),
                       (-20.9, -58, 28.4, .7)):
        m.box(x, y, z, w, d, .07, "93989a", bottom=False)
    for x, y, w, d, h in ((-23.9, -28.3, 6.4, 2.1, 2.9), (3.3, -54.5, 2, 2, 2.3), (2.6, -51.2, 3.4, 2, 2.3),
                          (-1.2, -122.3, 4.4, 1.8, 3), (-39, 1.1, 1.8, 2.6, 1.6), (5.8, -22.8, 2.2, 1.8, 1.4),
                          (6.4, -89.5, 1, 1.9, 2.1), (-16.4, 16.5, 2, 2.2, 1.6), (6.5, -42.9, 2, 1.5, 1.7)):
        m.box(x, y, z, w, d, h, "aeb1ac", bottom=False)
    for x, y, top in ((-26, -119.8, 39.4), (-21.8, -119.8, 39.4), (-15.45, -120.9, 44.8)):
        m.column(x, y, top, 1.7, .8, PIPE, 12, cap=DARK)
    for face in m.walls([(-18.8, -124.5), (-12.1, -124.5), (-12.1, -117.3), (-18.8, -117.3)]):
        face.panel(face.length/2, 40.4, face.length-.8, 3.4, DARK, .08)


def south_hall(m):
    ring = [(-61.8, -419.3), (9.2, -419.3), (9.2, -165.2), (4.2, -165.2), (4.2, -152.2), (-61.8, -152.2)]
    block(m, ring, BASE, 19.0, 20.3, BRICK, CONCRETE)
    faces = m.walls(ring)
    for i, w in enumerate(faces[:3]+faces[5:]):
        band(w, 0, w.length, 17.9, 2.4, CONCRETE)
        band(w, 0, w.length, 12.7, 1.0, CONCRETE)
        band(w, 0, w.length, 7.6, 1.2, CONCRETE)
    # Channel docks under a deep concrete hood.
    w = faces[1]
    n = 42
    step = w.length/n
    m.box(9.95, -292.3, 6.0, 1.5, 248, 1.6, CONCRETE)
    for i in range(n):
        s = (i+.5)*step
        tint = warm("7b7464") if i % 11 == 4 else DARK if i % 4 else "857f74"
        w.panel(s, 1.1, step-1.35, 4.2, tint, .12)
        if m.detail:
            w.box(s+step/2, BASE, .75, .7, 7.4, CONCRETE, .3)
            w.box(s, .6, step-1.5, .4, .45, "4a4742", .2)
    for s, z, wide, high, tint in ((20, 14.2, 1.6, 2.6, DARK), (61, 9.4, 1.6, 2.6, DARK), (88, 14.6, 1.7, 1.7, PANE),
                                   (124, 9.4, 1.6, 2.6, DARK), (150, 14.6, 1.7, 1.7, LIT), (187, 9.4, 1.6, 2.6, DARK),
                                   (205, 14.8, 1.2, 1.4, PANE), (224, 9.4, 1.6, 2.6, DARK), (233, 14.6, 2.4, 1.8, PANE),
                                   (247, 14.4, 1.6, 2.2, LIT), (249, 9.6, 1.5, 2.3, DARK)):
        w.panel(s, z, wide, high, tint, .12)
    # Two sloping dock hoods from the survey.
    for a, b, hi, lo in ((-337.9, -334, 10.6, 7.0), (-260.4, -256.8, 11.2, 7.2)):
        x, e, u = 9.2, 14.4, 4.4
        m.quad((x, a, hi), (e, a, lo), (e, b, lo), (x, b, hi), metal("a5a69f"))
        m.quad((x, b, u), (e, b, u), (e, a, u), (x, a, u), DARK)
        m.quad((e, a, u), (e, b, u), (e, b, lo), (e, a, lo), CONCRETE)
        m.quad((x, a, u), (e, a, u), (e, a, lo), (x, a, hi), CONCRETE)
        m.quad((e, b, u), (x, b, u), (x, b, hi), (e, b, lo), CONCRETE)
    # South end docks.
    w = faces[0]
    for a, b in ((-37.9, -35), (-33.9, -25.1), (-23.8, -15.1), (-14, -5)):
        area(m, a, b, -422.2, -419.3, 4.9, 6.2, CONCRETE, CONCRETE)
        m.quad((a, -419.3, 4.9), (b, -419.3, 4.9), (b, -422.2, 4.9), (a, -422.2, 4.9), DARK)
        w.panel((a+b)/2+61.8, .8, b-a-.8, 4.0, DARK, .12)
    # Nine angled stair bays give the rail side its rhythm.
    west = faces[5]
    for i, top in enumerate((-164.9, -195, -225.2, -256.15, -286.35, -316.6, -347.5, -377.7, -407.9)):
        bay = [(-61.2, top), (-61.8, top), (-65.25, top-5.9), (-61.8, top-8), (-61.2, top-8)]
        m.prism(bay, BASE, 23.4, BRICK, cap=False)
        m.prism(bay, 23.4, 25, CONCRETE, cap=ROOF)
        if m.detail:
            m.wall(bay[1], bay[2]).panel(3.4, 2, 1.1, 19, glass("34424a"), .1)
        if i < 8:
            middle = -152.2-(top-19)
            for k in (-1, 1):
                west.panel(middle+k*4.6, 9.4, 1.6, 2.6, DARK, .12)
                west.panel(middle+k*4.6, 14.4, 1.6, 2.2, LIT if (i*3+k) % 7 == 2 else PANE, .12)
            west.panel(middle, .8, 12, 4.6, warm("7b7464") if i in (2, 6) else DARK, .12)

    # Set-back upper floor and its shaded loggia.
    top = [(-42.8, -196.7), (-34.65, -196.7), (-34.65, -236.6), (-3.85, -236.6), (-3.85, -176),
           (6, -176), (6, -169.3), (-1.6, -169.3), (-1.6, -152.2), (-42.8, -152.2)]
    block(m, top, 19.0, 26.4, 28.0, BRICK, CONCRETE)
    walls = m.walls(top)
    for i in (0, 1, 2, 3, 4, 5, 7, 9):
        band(walls[i], 0, walls[i].length, 25.7, 2.3, CONCRETE)
    area(m, -4.7, 2.7, -188.5, -176, 19.0, 22.6, BRICK)
    area(m, -4.7, -1.45, -247.1, -188.5, 19.0, 22.6, CONCRETE)
    for i in range(6):
        walls[3].panel(4.6+i*7.6, 22.8, 6.2, 2.7, warm("6f6a5c") if i == 3 else DARK, .12)
    for i in range(4):
        walls[2].panel(4+i*7.6, 21.4, 5.8, 3.6, DARK, .12)
        walls[9].panel(6+i*10.8, 21.4, 7.6, 3.4, LIT if i == 2 else PANE, .12)
    for i in range(3):
        walls[7].panel(3.2+i*5.4, 21.6, 1.8, 3.6, DARK, .12)
    # Brick stair towers with stepped concrete heads.
    for y0, y1, hi, lo in ((-408.7, -402.4, 26.2, 24.4), (-337.4, -331.2, 25.2, 23.7),
                           (-253.4, -247.1, 25.8, 24.2), (-186.2, -179.7, 33.8, 32.3)):
        for a, b, h in ((-9.1, -4.15, hi), (-4.15, -.3, lo)):
            area(m, a, b, y0, y1, 19.0, h-1.5, BRICK, CONCRETE)
            area(m, a-.06, b+(.06 if b > -1 else 0), y0-.06, y1+.06, h-1.5, h, CONCRETE)
    for a, b, c, d, h in ((-61.75, -58.3, -365.8, -359.6, 23.1), (-61.75, -58.3, -274.5, -268.4, 23.7),
                          (-49.55, -42.85, -196.4, -192.1, 23.2), (-49.2, -42.2, -419.25, -415.3, 23.9)):
        area(m, a, b, c, d, 19.0, h, CONCRETE)
    area(m, -17, -9.4, -196.1, -190, 26.4, 29.9, "a7aaa6", WHITE)
    if m.detail:
        area(m, -53.3, -50.8, -349, -346.6, 19.0, 20.6, "a7aaa6")
        area(m, -16.3, -11.9, -200, -198.1, 26.4, 28.5, "a7aaa6")
        for x, y, w, d in ((-50.5, -217, .8, 118), (-26, -276.4, 48.2, .8), (-52, -345, .8, 122),
                           (.2, -345, .8, 122)):
            m.box(x, y, 19.0, w, d, .07, "93989a", bottom=False)


def build(m):
    north_hall(m)
    north_roof(m)
    south_hall(m)
