"""Flow Miami, opened in 2019 as Caoba, with its garage and pool deck."""
from math import hypot
from art import glass, leaf, metal, pavers, rectangle, turf, warm, water


# Local frame: +X toward NE 1st Avenue, +Y toward the 7th Street promenade.
PLACE = dict(name="Flow Miami (Caoba)", at=[-80.19248157, 25.78085487],
             group="attraction", angle=1.85, view=[-20, -8, 66, 18, 62, 218],
             anchor=[-2, -8, 146], detail=60,
             replace=[[(-90.3, -30.5), (-17.5, -30.5), (-17.5, -28.4), (15.4, -28.4),
                       (13.5, 10.9), (13.5, 17), (-90.3, 17)]])

WHITE, TRIM, SOFFIT = "e9e8e3", "f5f4ef", "c9cbca"
GREY, CHARCOAL, DARK = "8c939b", "414852", "2c333c"
PANE, BAY = glass("33475a"), glass("263b50")
RAIL = metal("59626b")
LAMP = warm("ffd29a")

BELT, FIRST, FLOOR, FLOORS, DECK, PARAPET = 33., 36.8, 2.945, 33, 134.6, 135.6
POOL_DECK = 31.7

# Survey outline of the shaft. The avenue front is skewed by about four degrees.
SHAFT = [(-17.75, -26.5), (-9, -26.5), (-9, -25.85), (3, -25.85), (3, -26.5),
         (13.25, -26.5), (11.4, -1.3), (13, -1.3), (12.2, 10.35), (0, 10.35),
         (0, 9.45), (-6.4, 9.45), (-6.4, 10.35), (-17.75, 10.35), (-17.75, 1),
         (-16.85, 1), (-16.85, -13), (-17.75, -13)]

# Per facade edge: painted bands, full glass bays and window columns as (s, width).
FRONTS = {
    0: dict(bay=[(1.85, 3.4)], win=[(5.1, 1.5), (7.5, 1.2)]),
    2: dict(band=(6, 12, GREY), bay=[(5.15, 3.9)], win=[(1.6, 1.3), (9.1, 1.4), (10.9, 1)]),
    4: dict(win=[(1.7, 1.5), (4.2, 1.5), (6.7, 1.5), (9, 1.1)]),
    5: dict(bay=[(2.1, 3.3), (15.9, 4.6), (23.6, 2.9)], band=(21.9, 6.7, GREY),
            win=[(5.7, 1.5), (8.4, 1.5), (11.4, 1.5), (20.1, 1.4)]),
    7: dict(bay=[(2.95, 3.5), (9.65, 4)], win=[(6.1, .9)]),
    8: dict(bay=[(1.85, 3.6)], win=[(5.6, 1.6), (8.3, 1.6), (10.8, 1)]),
    10: dict(band=(3.2, 6.4, CHARCOAL), win=[(1.5, 1), (3.5, 1)]),
    12: dict(band=(2.3, 4.6, CHARCOAL), bay=[(2.4, 4)], win=[(6.1, .9)]),
    13: dict(bay=[(1.8, 3.5)], win=[(5.2, 1.4), (7.8, 1.4)]),
    15: dict(band=(7, 14, GREY), bay=[(2.2, 3.8), (12.4, 2.8)], win=[(6, 1.4), (8.7, 1.4)]),
    17: dict(bay=[(11.6, 3.2)], win=[(2.7, 1.4), (5.4, 1.4), (8.1, 1.4)]),
}
FRONTS[12]["glass"] = [(9.55, 3.5)]  # corner bay with its own floor lines

# Balcony stacks, west south east north.
BALCONIES = [(-18.25, -3.2, -16.85, .9), (-18.3, -14.2, -16.85, -10),
             (-19.05, -26.5, -17.75, -23), (-19.05, -28.1, -14.2, -26.5),
             (-6, -27.3, -1.7, -25.85), (12.95, -26.75, 14.5, -22.7),
             (12.15, -13.1, 13.45, -8), (11.55, -4, 13.2, -.75), (12.7, -.15, 14.25, 3.8),
             (-10.9, 10.35, -7.85, 11.95), (-7.6, 10.35, -4.6, 11.3)]

# Rooftop screen, lidar plan and height of its sweeping rim.
CROWN = [(8.5, -9, 143.7), (7.9, -4.6, 143.8), (8.6, -.5, 144.1), (9, 3.2, 144.2), (8.7, 6.4, 144.3),
         (7, 8.4, 144.4), (3.8, 8.7, 144.4), (-.2, 7.9, 144.4), (-3.7, 6.7, 144.4),
         (-6.6, 5.2, 144.3), (-9.3, 3.7, 144.1), (-11.3, 1.5, 144.1), (-12.2, -1.6, 144),
         (-12.2, -5, 143.8), (-12.6, -9, 143.7), (-13.9, -11.8, 143.6), (-14.4, -14.6, 143.4),
         (-13.9, -17.6, 143.3), (-12.1, -20.2, 143.2), (-9.7, -22.3, 143), (-6.8, -23.8, 142.8),
         (-3.6, -24.5, 142.7), (-.4, -24.5, 142.7), (2.8, -23.7, 142.8), (5.5, -21.9, 143.1),
         (7.5, -19.6, 143.2), (8.9, -16.9, 143.3), (9.3, -13.4, 143.5)]


def slab(m, w, s, e, n, z, h, tint, top=None, bottom=True):
    m.box((w+e)/2, (s+n)/2, z, e-w, n-s, h, tint, top=top, bottom=bottom)


def occupied(edge, column, floor):
    """The same rooms are lit in both levels of detail."""
    return (edge*37+column*53+floor*29+(floor*column) % 7*11+(floor//3)*(edge+5)*17) % 101 < 13


def shaft(m):
    m.prism(SHAFT, 0, DECK, WHITE, cap="d9dad7")
    if not m.detail:
        m.sides(SHAFT, DECK, SHAFT, PARAPET, TRIM)
        m.sides(SHAFT[::-1], DECK, SHAFT[::-1], PARAPET, TRIM)
    for i, face in enumerate(m.walls(SHAFT)):
        # Low parapet around the roof.
        s = face.length/2
        if m.detail:
            face.box(s, DECK-.35, face.length+.3, .42, PARAPET-DECK+.35, TRIM, .04)
        spec = FRONTS.get(i)
        if not spec:
            continue
        if "band" in spec:
            c, w, tint = spec["band"]
            face.panel(c, BELT, w, DECK-BELT-.4, tint, .03)
        columns(m, face, i, spec)
        amenity(m, face)


def columns(m, face, i, spec):
    height = FLOORS*FLOOR
    bays = [(c, w, k < len(spec.get("bay", ()))) for k, (c, w) in
            enumerate(list(spec.get("bay", ()))+list(spec.get("glass", ())))]
    for k, (c, w, _) in enumerate(bays):
        face.panel(c, FIRST, w, height-.3, BAY, .06)
        for f in range(FLOORS):
            z = FIRST+f*FLOOR
            if m.detail:
                face.panel(c, z-.12, w, .3, TRIM, .1)
            if occupied(i, k, f):
                side = -.25 if (f+k) % 2 else .25
                face.panel(c+side*w, z+.35, w*.42, 2.1, LAMP, .12)
        if m.detail:
            for t in ((-.5, 0, .5) if w < 3.7 else (-.5, -.17, .17, .5)):
                face.panel(c+t*(w-.1), FIRST, .1, height-.3, RAIL, .13)
    for k, (c, w) in enumerate(spec["win"], 4):
        # The uppermost storeys are drawn together by dark recessed strips.
        strip = FIRST+23*FLOOR
        face.panel(c, strip+.4, w+.1, 10*FLOOR-1, CHARCOAL, .055)
        for f in range(FLOORS):
            on = occupied(i, k, f)
            if m.detail or on or f < 23 and w > 1.3:
                face.panel(c, FIRST+f*FLOOR+.85, w, 1.6, LAMP if on else PANE, .085)
            if m.detail and w > 1.2 and not on:
                face.panel(c, FIRST+f*FLOOR+.85, .08, 1.6, RAIL, .11)


def amenity(m, face):
    """Tall glazing on the tenth floor, between white piers above the terrace."""
    n = max(1, round(face.length/3.3))
    step = face.length/n
    for j in range(n):
        lamp = (j*3+int(face.length)) % 5 == 1
        face.panel((j+.5)*step, BELT+.2, step-.75, 2.85, LAMP if lamp else BAY, .13)


def balconies(m):
    for k, (w, s, e, n) in enumerate(BALCONIES):
        x, y = (w+e)/2, (s+n)/2
        # Find the open sides. The attached side has no rail.
        sides = [((w, s), (e, s)), ((e, s), (e, n)), ((e, n), (w, n)), ((w, n), (w, s))]
        hidden = {0: 1, 1: 1, 2: 1, 3: 2, 4: 2, 5: 3, 6: 3, 7: 3, 8: 3, 9: 0, 10: 0}[k]
        for f in range(FLOORS):
            z = FIRST+f*FLOOR-.13
            if m.detail:
                m.box(x, y, z, e-w, n-s, .24, TRIM if 2 < k < 9 or k < 3 else SOFFIT)
                for j, (a, b) in enumerate(sides):
                    if j == hidden:
                        continue
                    m.beam((*a, z+1.22), (*b, z+1.22), .045, RAIL, 3)
                    # Pickets blend into a fine dark band at map scale.
                    m.wire((*a, z+.72), (*b, z+.72), .018, RAIL)
                    m.wire((*a, z+.45), (*b, z+.45), .018, RAIL)
            else:
                v = rectangle(x, y, e-w, n-s)
                m.quad(*[(*p, z+.24) for p in v], TRIM)
                a, b = sides[(hidden+2) % 4]
                m.quad((*a, z-.1), (*b, z-.1), (*b, z+.4), (*a, z+.4), TRIM)
    if m.detail:
        # Dark divider between the paired north stacks.
        m.box(-7.72, 11.1, BELT+3, .22, 1.5, DECK-BELT-3.4, CHARCOAL)


def crown(m):
    cx, cy = -2, -8
    inner = []
    for x, y, z in CROWN:
        r = hypot(x-cx, y-cy)
        inner.append((x-(x-cx)/r*.55, y-(y-cy)/r*.55, z))
    n = len(CROWN)
    for i in range(n):
        j = (i+1) % n
        (x, y, z), (u, v, w) = CROWN[i], CROWN[j]
        (a, b, _), (c, d, _) = inner[i], inner[j]
        m.quad((x, y, DECK), (u, v, DECK), (u, v, w), (x, y, z), WHITE)
        m.quad((c, d, DECK), (a, b, DECK), (a, b, z), (c, d, w), SOFFIT)
        m.quad((x, y, z), (u, v, w), (c, d, w), (a, b, z), TRIM)
    # Mechanical plant below the open rim.
    slab(m, -8, -19.5, -4.35, 1, DECK, 6.6, "b4b9ba", bottom=False)
    slab(m, -4.35, -20, -2.4, 2, DECK, 8.3, "d5d7d5", bottom=False)
    slab(m, -2.4, -12, 1.4, 0, DECK, 6, "c4c8c8", bottom=False)
    slab(m, -3, .5, 8, 7.2, DECK, 6.4, "c9cccb", bottom=False)
    slab(m, -3, 2.4, 6.3, 5, DECK+6.4, 2.1, WHITE, bottom=False)
    slab(m, -1.2, -19.2, 6.4, -13.3, DECK, 6.6, "9da4a7", bottom=False)
    for y in (-10.7, -7.7, -4.7, -1.7):
        slab(m, 1.7, y-1.2, 5.8, y+1.2, DECK+3.6, 2.7, "aab0b2", bottom=m.detail)
        if m.detail:
            m.column(3.75, y, DECK+6.3, .8, .16, DARK, 10)
    for x in (.75, 4.5):
        m.column(x, -16.25, DECK+6.6, 1.5, .35, CHARCOAL, 14 if m.detail else 8)
        if m.detail:
            m.column(x, -16.25, DECK+6.95, .4, .12, SOFFIT, 8)


def tower_base(m):
    """Eight apartment storeys below the projecting white terrace."""
    for i, face in enumerate(m.walls(SHAFT)):
        spec = FRONTS.get(i)
        # The garage and pool podium meets the west front.
        if not spec or i in (13, 15, 17):
            continue
        L = face.length
        face.panel(L/2, 0, L, 5.9, CHARCOAL, .03)
        if "band" in spec and i != 5:
            face.panel(L/2, 5.9, L, 25.7, CHARCOAL if i > 7 else GREY, .03)
        for k, (c, w) in enumerate(list(spec.get("bay", ()))+list(spec.get("glass", ()))+spec["win"]):
            wide = w > 2
            w = w if wide else w+.35
            face.panel(c, 6.3, w, 25, BAY if wide else PANE, .07)
            for f in range(8):
                z = 6.3+f*3.17
                if m.detail:
                    face.panel(c, z-.18, w, .3 if wide else .42, TRIM if wide else CHARCOAL, .1)
                if occupied(i+3, k, f+40):
                    face.panel(c, z+.35, w*.6, 2.1, LAMP, .12)
            if m.detail:
                for t in ((-.33, 0, .33) if wide else (0,)):
                    face.panel(c+t*w, 6.3, .09, 25, RAIL, .13)
        # Shopfronts between broad piers, some of them open late.
        n = max(1, round(L/4))
        for j in range(n):
            face.panel((j+.5)*L/n, .35, L/n-.9, 4.1, LAMP if (i+j*2) % 5 == 0 else BAY, .07)
    # Sloping east line follows the avenue in both the terrace and its underside.
    belt = [(-17.6, -28.4), (15.35, -28.4), (14.5, -9), (13.55, 11.1), (-17.6, 11.1)]
    m.prism(belt, 31.65, BELT, TRIM, cap="b9bcb9", bottom=True)
    m.prism([(-17.2, -30.9), (15.2, -30.9), (15.1, -26.3), (-17.2, -26.3)], 5.2, 5.85,
            CHARCOAL, cap="777f85", bottom=True)
    if m.detail:
        for a, b in zip(belt, belt[1:]):
            m.beam((*a, BELT+1.05), (*b, BELT+1.05), .04, RAIL, 3)
            m.wire((*a, BELT+.55), (*b, BELT+.55), .02, RAIL)
        for x in range(-15, 15, 6):
            m.box(x, -30.4, 0, .5, .5, 5.2, WHITE, top=False, bottom=False)
    m.light(14.4, -14, 3.5, 7, "ffd6a0")
    m.light(6, 12.5, 3.5, 7, "ffd6a0")


def garage(m):
    W, E = -90.3, -17.55
    body = [(W, -30.5), (E, -30.5), (E, 14.2), (W, 14.2)]
    m.prism(body, 0, POOL_DECK, WHITE, cap=pavers("c4beb1"))
    for face in m.walls(body):
        face.box(face.length/2, POOL_DECK, face.length, .35, 1.05, TRIM, -.18)
    south, _, north, _ = m.walls(body)
    # An original, generic alternation of painted panels on two blank garage walls.
    tones = ("a9afb4", "6f7780", "8d949b")
    cell = south.length/17
    for i in range(17):
        for j in range(5):
            if (i+j) % 2:
                south.panel((i+.5)*cell, 9.6+j*4.3, cell, 4.3, tones[(i*2+j*j) % 3], .04)
        if m.detail and i % 2:
            south.panel((i+.5)*cell, 2, 2.6, 3, CHARCOAL, .04)
    cell = north.length/26
    for i in range(26):
        for j in range(5):
            if (i+j) % 2:
                north.panel((i+.5)*cell, 19+j*2.5, cell, 2.5, tones[(i+j*2) % 3], .04)
    # White zigzag bracing in front of the checks.
    if m.detail:
        step = north.length/20
        for i in range(20):
            a, b = (18.7, 31.3) if i % 2 else (31.3, 18.7)
            m.beam(north.pt(i*step, a, .18), north.pt((i+1)*step, b, .18), .2, TRIM, 4)
    # Lower charcoal volume along the promenade.
    slab(m, W, 14.2, 1.2, 16.9, 0, 18.4, CHARCOAL, "6a7178", False)
    slab(m, E, 10.5, 1.2, 14.2, 0, 18.4, CHARCOAL, "6a7178", False)
    front = m.wall((1.2, 16.9), (W, 16.9))
    n = 15
    step = front.length/n
    for i in range(n):
        s = (i+.5)*step
        front.panel(s, .3, step-1, 4.7, LAMP if i in (1, 4, 5, 9, 12) else BAY, .05)
        for z in (7.2, 10.8, 14.4):
            if m.detail:
                front.panel(s, z, step-.9, 2.3, DARK, .05)
            if m.detail:
                front.panel(s, z+1.05, step-.9, .1, GREY, .08)
    if not m.detail:
        for z in (7.2, 10.8, 14.4):
            front.panel(front.length/2, z, front.length-1, 2.3, DARK, .05)
    m.quad((-2, 16.9, 5.95), (13.2, 16.9, 5.95), (13.5, 10.35, 5.95), (-2, 10.35, 5.95), "858c91")
    m.box(6.2, 16.8, 5.3, 14.2, .25, .7, CHARCOAL)
    m.box(13.25, 13.6, 5.3, .25, 6.5, .7, CHARCOAL)
    if m.detail:
        m.quad((-2, 10.35, 5.3), (13.5, 10.35, 5.3), (13.2, 16.9, 5.3), (-2, 16.9, 5.3), SOFFIT)
        for x in (3.2, 8, 12.9):
            m.box(x, 16.55, 0, .45, .45, 5.3, CHARCOAL, top=False, bottom=False)


def funnel(m, cx, flip):
    """Curved white hood around a skylight, mirrored on the pavilion roof."""
    ring = [(5, 2.2), (3.6, 3.6), (.6, 4), (-2.6, 3.4), (-4.7, 1.3), (-4.9, -1.6),
            (-3.5, -3.6), (-1.4, -3.5), (.9, -1.6), (3.4, 0)]
    ring = [(cx+x*flip, 3+y) for x, y in ring]
    if flip < 0:
        ring = ring[::-1]
    c = (cx-1*flip, 3.6)
    inner = [(x+(c[0]-x)*.13, y+(c[1]-y)*.13) for x, y in ring]
    m.sides(ring, 36.2, ring, 40.5, TRIM)
    m.sides(inner[::-1], 36.25, inner[::-1], 40.5, SOFFIT)
    for i in range(len(ring)):
        j = (i+1) % len(ring)
        m.quad((*ring[i], 40.5), (*ring[j], 40.5), (*inner[j], 40.5), (*inner[i], 40.5), TRIM)
    m.box(cx-1*flip, 4, 36.2, 3.2, 2.2, 1.7, "aeb4b6", bottom=False)


def pool_deck(m):
    z = POOL_DECK
    # Clubhouse pavilion with two roof funnels and an open shaded walk.
    slab(m, -74.4, -2.2, -32.4, 10.2, z, 4.5, WHITE, TRIM, False)
    walk = m.wall((-74.4, -2.2), (-32.4, -2.2))
    for i in range(12):
        walk.panel((i+.5)*3.5, z+.2, 2.9, 2.7, LAMP if i in (2, 3, 7, 10) else BAY, .05)
    funnel(m, -63.2, 1)
    funnel(m, -43.8, -1)
    slab(m, -90, -6.4, E_WALK, -2.2, z+3.2, .3, TRIM, bottom=m.detail)
    slab(m, -90.1, -14, -87, -6.4, z+3.2, .3, TRIM, bottom=m.detail)
    slab(m, -20.6, -22, E_WALK, -6.4, z+3.2, .3, TRIM, bottom=m.detail)
    if m.detail:
        for x in range(-87, -18, 6):
            m.box(x, -6, z, .28, .28, 3.2, WHITE, top=False, bottom=False)
        for y in (-21.5, -16.5, -11.5):
            m.box(-20.2, y, z, .28, .28, 3.2, WHITE, top=False, bottom=False)
    # Pool with a planted notch in its north edge.
    basin = [(-72.4, -22.8), (-34.5, -22.8), (-34.5, -10.6), (-48.7, -10.6), (-48.7, -15.9),
             (-58.3, -15.9), (-58.3, -10.6), (-72.4, -10.6)]
    m.cap(basin, z+.09, water("48bfc5"))
    if m.detail:
        for face in m.walls(basin):
            face.box(face.length/2, z, face.length, .4, .16, TRIM, .2)
    # Lawns and beds.
    for w, s, e, n in ((-31.5, -23.5, -22, -9), (-30, 0, -21, 12.5), (-84.5, 0, -77, 12.5),
                       (-86, -24.5, -75.5, -9)):
        m.quad((w, s, z+.07), (e, s, z+.07), (e, n, z+.07), (w, n, z+.07), turf("78924f"))
    slab(m, -56.5, -14.9, -50.4, -10.8, z, .5, "aaa797", leaf("5d7b45"), False)
    slab(m, -89.6, -29.9, -18.4, -28.5, z, 1.7, leaf("587643"), bottom=False)
    slab(m, -73.5, 11.4, -33.5, 13.2, z, 1.6, leaf("587643"), bottom=False)
    # Cabana roofs on the south side of the pool.
    for x in (-64.6, -41.7):
        slab(m, x-6.4, -28.2, x+6.4, -25.6, z+2.7, .2, TRIM)
        if m.detail:
            for d in (-6.1, -2, 2, 6.1):
                m.box(x+d, -25.8, z, .16, .16, 2.7, WHITE, top=False, bottom=False)
    if m.detail:
        for i in range(10):
            x = -70.8+i*3.75
            m.box(x, -24.2, z+.12, .8, 1.9, .3, TRIM)
        for x, y in ((-29.4, -13), (-29.4, -16), (-29.4, -19), (-24.5, -13), (-24.5, -16), (-24.5, -19)):
            m.column(x, y, z+2, 1.15, .35, "e6d9bf", 8, 0)
            m.box(x, y, z, .09, .09, 2, RAIL, top=False, bottom=False)
    for x, y in ((-84, -9.6), (-77.4, -9.5), (-29.6, -10.1), (-23, -9.9),
                 (-84, -22), (-77.5, -21.6), (-29.6, -22.3), (-23.4, -22.3)):
        m.tree(x, y, z, 8.4, "palm")
    for x, y, h in ((-53.2, -12, 6.6), (-75, -26.8, 6.4), (-56.4, -26.8, 6.6), (-51.4, -26.8, 6.6),
                    (-32.4, -27.2, 6.6), (-88, -26.6, 6), (-28.2, 8.4, 6.2), (-85.2, 5.4, 6.2)):
        m.tree(x, y, z, h)
    for x in (-68.6, -64.4, -61, -56.5, -50.3, -46.5, -42.3, -38.4):
        m.tree(x, 12.3, z, 5.6)
    m.light(-53, -8, z+2.5, 12, "ffd9a8")
    m.light(-26, -16, z+2.5, 8, "ffd9a8")


E_WALK = -17.8


def build(m):
    garage(m)
    pool_deck(m)
    shaft(m)
    tower_base(m)
    balconies(m)
    crown(m)
