"""Cannon Street station. +Y runs up the platforms, from the Thames to the street."""
from math import cos, pi, sin
from art import (ashlar, brick, curtain, glass, lit, metal, pavers,
                 rectangle)

# River bow from west to east, after the generalized survey outline.
BOW = [(-23.6, -123.5), (-17.6, -127.2), (-13, -131.1), (-6.7, -133), (0, -133.8),
       (6.4, -133.2), (12.4, -130.4), (17.9, -125.4), (20.4, -121.9), (23.6, -120.5)]
WEST, EAST = -30.8, 36.6          # Cannon Place, 67.4 m between faces
SOUTH, NORTH = 39.4, 126.4        # and 87 m deep
FLANK, WALL_END = 30.8, -13.5     # half width of the old train shed, end of its walls
UNDER = (-6, 10)                  # Upper Thames Street passes below here

BODY = [(-31, -127.6), (-17.6, -127.4), *BOW[2:8], (23.6, -121.9), (23.6, -127.6),
        (31, -127.6), (31, SOUTH), (EAST, SOUTH), (EAST, NORTH), (WEST-.2, NORTH)]
APRON = [(-32, -128.6), (-18, -128.4), (-13.4, -132.1), (-6.9, -134), (0, -134.8), (6.7, -134.2),
         (13, -131.3), (17, -128.6), (32, -128.6), (32, SOUTH-1), (EAST+1, SOUTH-1),
         (EAST+1, NORTH+1), (WEST-1.2, NORTH+1)]

PLACE = dict(name="Cannon Street Station", at=[-0.0907492, 51.5103837], angle=-16.53,
             group="attraction", view=[0, -4, 14, 16.95, 57, 28], detail=95,
             replace=[BODY], lot=dict(ground=APRON, surface="plaza"))

STOCK = brick("b88f5c")
DARK_STOCK = brick("a27a4c")
STONE = ashlar("d0c2a4")
PALE = ashlar("dcdacf")
WHITE = "dfe0da"
GRANITE = ashlar("8b7468")
LEAD = metal("a9b1b7")
RED = "a9473d"
STEEL = metal("8b8d8a")
DARK_STEEL = metal("4c5355")
OFFICE = curtain("67818b")
RIBBON = curtain("4d6069")
DARK = glass("2c3539")
VOID = "272a2b"
SEDUM = "8f7f63"
GRAVEL = "aaa89e"
LAWN = "71964c"
GILT = metal("c6a14f")


def bar(m, w, a, b, r, out, paint, n=4):
    """A round member in front of a wall, between two (distance, height) points."""
    m.beam(w.pt(*a, out), w.pt(*b, out), r, paint, n)


def cannon_place(m):
    x, y = (WEST+EAST)/2, (SOUTH+NORTH)/2
    low, top, floor = 8, 39.5, 31.5/8
    inset = 1.1
    ring = [(WEST+inset, SOUTH), (EAST-inset, SOUTH), (EAST-inset, NORTH-inset), (WEST+inset, NORTH-inset)]
    # Ticket hall is set back under the 21 m northern cantilever.
    m.box(x, y-7.5, 0, EAST-WEST-3, NORTH-SOUTH-15, low, PALE, top=False, bottom=False)
    m.box(1, 111.6, 0, 50, .4, low, curtain("86b9c7"), top=False, bottom=False)
    m.prism(ring, low, top-.6, OFFICE, cap=SEDUM)
    m.cap([(a, b) for a, b in ring][::-1], low, STEEL)
    # Stone Underground entrance with its rounded street corner.
    p = [(WEST+1.4, 111), (-14, 111), (-14, 122.5)] + [
        (WEST+5.4-4*sin(t*pi/8), 118.5+4*cos(t*pi/8)) for t in range(5)]
    m.prism(p, 0, 6.2, PALE)
    for a, b in ((p[2], p[3]), (p[-1], p[0])):
        w = m.wall(a, b)
        w.panel(w.length/2, .3, w.length*.68, 4.2, DARK, .06)
        w.panel(w.length/2, 3.5, w.length*.74, .7, "39434d", .1)
    if m.detail:
        for i in range(4):
            m.box(1, 112.4+i*.45, 0, 28, .9, .9-.22*i, PALE, bottom=False)
        for i in range(10):
            m.box(-11+i*4.6, 119, low-.06, .25, 9, .04, lit("e8f1ed"))

    # Expressed trusses, eleven bays by eight floors, facing Cannon Street.
    front = m.wall((EAST, NORTH), (WEST, NORTH))
    n, bay = 11, front.length/11
    for j in range(9):
        r = .42 if j in (0, 8) else .24
        if m.detail or j % 2 == 0:
            bar(m, front, (0, low+j*floor), (front.length, low+j*floor), r, 0, STEEL)
    for i in range(n+1):
        if m.detail or i % 2 == 1 or i in (0, n):
            bar(m, front, (i*bay, low), (i*bay, top), .5 if i in (0, n) else .26, 0, STEEL)
    if m.detail:
        for i in range(n):
            for j in range(8):
                up = i >= n/2
                a, b = (i+.08)*bay, (i+.92)*bay
                z0, z1 = low+(j+.1)*floor, low+(j+.9)*floor
                bar(m, front, (a, z0 if up else z1), (b, z1 if up else z0), .1, -.12, STEEL, 3)
    # The north edge has a rounded dark duct below the truss.
    m.beam((WEST, NORTH-1, low-.35), (EAST, NORTH-1, low-.35), .75, DARK_STEEL, 6 if m.detail else 4)

    # Each long side reads 21 + 12 + 21 + 12 + 21 m: X frames either side of cores.
    for w in (m.wall((WEST, NORTH), (WEST, SOUTH)), m.wall((EAST, SOUTH), (EAST, NORTH))):
        for s in (0, w.length):
            bar(m, w, (s, low), (s, top), .5, 0, STEEL)
        bar(m, w, (0, low), (w.length, low), .55, -.1, DARK_STEEL)
        bar(m, w, (0, top-.3), (w.length, top-.3), .3, -.1, STEEL)
        for s in (21, 54):
            w.box(s+6, low-2, 11.6, 1.5, top-low+2, "777a78", -.55)
            for j in range(8 if m.detail else 0):
                w.panel(s+6, low+j*floor+.3, 10.6, 2.9, "5b5d5b", .24)
        for s in (0, 33, 66):
            for lean in (0, 1):
                a, b = s+.6, s+20.4
                for shift in ((-.9, .9) if m.detail else (0,)):
                    bar(m, w, ((b if lean else a)+shift*.8, low+.8), ((a if lean else b)+shift*.8, top-1.2),
                        .3 if m.detail else .5, .12, STEEL)
            if m.detail:
                for j in range(1, 8):
                    w.panel(s+10.5, low+j*floor-.25, 20, .4, "abb6b7", -inset+.05)

    # Sedum roof, two atrium roofs across the building, a low rim and plant.
    for a, b, c, d in ((x, SOUTH+.3, 66, .6), (x, NORTH-1.4, 66, .6), (WEST+1.4, y, .6, 86), (EAST-1.4, y, .6, 86)):
        m.box(a, b, top-.6, c, d, .6, STEEL, bottom=False)
    for yy in (99.4, 66.4):
        for xx in (-13.5, 19.3):
            m.box(xx, yy, top-.6, 24, 10, .45, glass("71828a"), bottom=False)
            for k in range(7 if m.detail else 0):
                m.box(xx-12+4*k, yy, top-.15, .2, 10, .1, LEAD, bottom=False)
        m.box(x, yy, top-.6, 6, 9, .55, GRAVEL, bottom=False)


def atrium_building(m):
    """White ribbon-window offices above the platforms, over Upper Thames Street."""
    base, top, floors = 13.2, 36, 6
    floor = (top-base)/floors
    ring = [(-FLANK+.4, WALL_END), (-7, WALL_END), (-4.5, WALL_END+4), (4.5, WALL_END+4),
            (7, WALL_END), (FLANK-.4, WALL_END), (FLANK-.4, SOUTH-.1), (-FLANK+.4, SOUTH-.1)]
    m.prism(ring, base, top, WHITE, cap=GRAVEL)
    walls = m.walls(ring)
    for k, w in enumerate(walls):
        if k == 6:
            continue
        for j in range(floors):
            z = base+j*floor+1.25
            if k in (1, 2, 3):
                w.panel(w.length/2, z-.5, w.length-.15, floor-.6, RIBBON)
            elif k in (5, 7):
                # Granite stair bay toward the street, pale ribbons to the south.
                w.panel(13.3 if k == 5 else w.length-13.3, z, 25, 1.75, RIBBON)
            else:
                w.panel(w.length/2, z, w.length-.8, 1.75, RIBBON)
    for sx in (-1, 1):
        m.box(sx*(FLANK-.1), 27, 0, 1.6, 21, top+.4, GRANITE, bottom=False)
        for j in range(8 if m.detail else 0):
            m.box(sx*(FLANK-.1), 27, 3+j*4.2, 1.75, 21.1, .55, "77807f", top=False, bottom=False)
    # Garden paving continues into the glazed notch.
    m.box(0, WALL_END+2, 21.6, 13, 4.2, 1, pavers("c0b8a7"), bottom=False)
    # Low rooftop plant, screens and stair heads.
    for a, b, w, d, h in ((-13, 20, 22, 15, 2.1), (14, 22, 17, 13, 1.8), (19, 0, 8, 6, 1.5), (-20, 0, 8, 6, 1.5)):
        m.box(a, b, top, w, d, h, "c3c5c0", bottom=False)
        if m.detail:
            for t in (-.25, .25):
                m.box(a+t*w, b, top+h, w*.28, d*.6, .35, DARK_STEEL, bottom=False)
    m.box(0, 4, top, 8, 10, .8, glass("8fa1a6"), bottom=False)
    if m.detail:
        for k in range(6):
            m.beam((-24+k*2.1, 34, top), (-24+k*2.1, 34, top+3.4), .07, DARK_STEEL, 3)


def viaduct(m):
    """Brick undercroft with a real opening for the street beneath the station."""
    deck = 9
    for y0, y1 in ((-127, UNDER[0]), (UNDER[1], SOUTH)):
        m.box(0, (y0+y1)/2, 0, 2*FLANK-1, y1-y0, deck, DARK_STOCK, bottom=False)
    a, b = UNDER
    m.box(0, (a+b)/2, 6.2, 2*FLANK-1, b-a, deck-6.2, "77736a")
    # Walls enclosing the platforms behind the office block.
    m.box(0, (WALL_END+SOUTH)/2, deck, 2*FLANK-1.2, SOUTH-WALL_END, 4.3, "6b6a66", top=False, bottom=False)
    # Mouth of the station: a dark back wall, tracks and pale island platforms.
    m.box(0, -99, deck, 58, .5, 5, VOID, top=False, bottom=False)
    m.box(0, -113, deck, 46, 28, .06, "62584f", bottom=False)
    for x in (-18.6, -6.2, 6.2, 18.6):
        m.box(x, -113.2, deck, 5.4, 27.4, 1, "b3afa5", bottom=False)
        for y in (-122, -112, -103):
            m.column(x, y, deck+1, .4, 4, WHITE, 6, cap=False)
        if m.detail:
            m.box(x, -113, 13.4, .5, 26, .05, lit("f3e6c6"))
    # River face: a green parapet at track level above plain dark openings.
    face = m.wall((-23.5, -127), (23.5, -127))
    face.box(face.length/2, deck-1.5, face.length, .5, 2.1, "74825c", -.05)
    for i in range(4):
        face.panel(face.length*(i+.5)/4, .3, 8.2, 6.2, VOID, .06)
    if m.detail:
        for i in range(17):
            face.panel(1.5+i*2.75, deck-1.5, .18, 2.1, "8c9a72", .23)
        for x in (-13.4, -11.4, -1, 1, 11.4, 13.4):
            for side in (-.35, .35):
                m.box(x+side*2, -113, deck+.06, .12, 28, .14, STEEL, bottom=False)


def flank_walls(m):
    """The two surviving train shed walls, with a tall arcade above blind arches."""
    top, bays = 21.5, 12
    for side in (-1, 1):
        x = side*(FLANK-.7)
        a, b = -121, WALL_END
        m.box(x, (a+b)/2, 9, 1.4, b-a, top-9, STOCK, bottom=False)
        w = m.wall((-FLANK, b), (-FLANK, a)) if side < 0 else m.wall((FLANK, a), (FLANK, b))
        w.box(w.length/2, 0, w.length, .5, 9, STOCK, -.25)
        w.box(w.length/2, 9, w.length, .5, .45, STONE, 0)
        w.box(w.length/2, top-.4, w.length, 1.9, .5, STONE, -.7)
        pitch = (w.length-8)/bays
        for i in range(bays):
            river = i if side > 0 else bays-1-i
            s = (8 if side > 0 else 0)+(i+.5)*pitch
            n = 8 if m.detail else 3
            if m.detail:
                w.arch(s, 11.1, 5.2, 8.4, STONE, .05, n)
            w.arch(s, 11.4, 4.3, 7.7, DARK, .1, n)
            w.arch(s, .3, 5.3, 7.2, DARK if river % 3 == 1 else "745a3d", .08, n)
            if m.detail:
                w.box(s-pitch/2, 9.4, .9, .5, 11.4, STOCK, .15)
                w.panel(s, 14.4, 4.3, .22, STONE, .14)
                w.panel(s, 11.5, .16, 6.8, STONE, .15)
                if (river*7+(side > 0)*3) % 5 == 0:
                    w.panel(s, 11.5, 4, 2.8, lit("d9ad72"), .13)
        # Round opening beside each tower.
        s = 5 if side > 0 else w.length-5
        for r, paint, out in ((1.35, STONE, .05), (1, DARK, .1)):
            c, k = w.pt(s, 17, out), 12 if m.detail else 6
            for i in range(k):
                p = [w.pt(s+r*cos(2*pi*t/k), 17+r*sin(2*pi*t/k), out) for t in (i, i+1)]
                m.tri(c, *p, paint)


def river_building(m):
    """Two glazed office floors slung between the walls, below the roof garden."""
    x = FLANK-1.4
    south = BOW
    lower = [*south, (23.6, -119.8), (x, -119.8), (x, WALL_END), (-x, WALL_END), (-x, -119.8), (-23.6, -119.8)]
    inner = [(a*.985, b+.7) for a, b in south]
    lower_glass = [*inner, *lower[len(south):]]
    m.prism(lower, 14, 16.8, WHITE, cap=GRAVEL)
    m.cap(lower[::-1], 14, "77766f")
    m.prism(lower_glass, 16.8, 18.7, RIBBON, cap=False)
    lip = [*[(a*.99, b+.35) for a, b in south], *lower[len(south):]]
    m.prism(lip, 18.7, 19.4, "8d9595", cap=pavers("b9b4a8"))
    for patch in ([(-19, -123.5), (-13.5, -128.5), (-8, -130.5), (-8, -127.2), (-13.5, -126.8)],
                  [(3, -131.5), (11, -129.3), (16, -125), (13.5, -123.5), (9.5, -126.6), (3, -126.6)]):
        m.prism(patch, 19.4, 19.55, LAWN)
    upper = [(-19.5, -121.5), (-13, -125.6), (9.5, -125.6), (19.5, -117.5), (x-3, -115.5), (x-3, WALL_END),
             (-x+3, WALL_END), (-x+3, -117.5)]
    m.prism(upper, 19.4, 21.6, RIBBON, cap=False)
    m.prism(upper, 21.6, 22.6, "a9afae", cap=pavers("c0b8a7"))
    if m.detail:
        for ring, z, h in ((lower_glass, 16.8, 1.9), (upper, 19.4, 2.2)):
            for w in m.walls(ring)[:9 if ring is lower_glass else 4]:
                k = max(1, round(w.length/2.4))
                for i in range(k):
                    w.panel(w.length*(i+.5)/k, z, .13, h, LEAD, .05)
        for w in m.walls(upper)[:5]:
            w.box(w.length/2, 22.6, w.length, .06, .95, glass("b6c4c6"))
    # Glazed gutters along both walls.
    for side in (-1, 1):
        m.box(side*(x-1.5), -66, 18, 3, 103, 2.7, DARK_STEEL, bottom=False)
        if m.detail:
            for y in range(-112, -16, 12):
                m.box(side*(x-1.5), y, 20.7, 2.8, .3, .2, LEAD, bottom=False)


def garden(m):
    z = 22.6
    lawns = [[(-21, -113), (-14, -119), (-6, -119), (-6, -92), (-21, -86)],
             [(-21, -82), (-6, -88), (-6, -58), (-21, -58)],
             [(-21, -53), (-6, -53), (-6, -31), (-17, -31), (-21, -37)],
             [(6, -118), (9, -118), (20, -109), (20, -84), (6, -90)],
             [(6, -86), (20, -80), (20, -56), (6, -56)],
             [(6, -51), (20, -51), (20, -38), (13, -34), (6, -34)]]
    for ring in lawns:
        m.prism(ring, z, z+.15, LAWN)
    # Long glazed strip between the planted beds.
    m.box(0, -74, z, 6.4, 78, .35, PALE, bottom=False)
    for y in (-100, -74, -48):
        m.box(0, y, z+.35, 4.2, 21, .35, glass("77949f"), bottom=False)
        for k in range(-3, 4) if m.detail else ():
            m.box(0, y+3*k, z+.7, 4.2, .14, .08, LEAD, bottom=False)
    greens = ("52753f", "668344", "7c6950", "456539")
    # Mixed beds soften the strip, the outer walks and the northern paving.
    beds = [(-4.7, -74, 2.2, 80), (4.7, -74, 2.2, 80), (-15, -26.5, 9, 3.4), (6, -21, 7, 4), (-6, -20, 5, 5)]
    for a, b, w, d in beds:
        m.box(a, b, z, w, d, .35, "6d8250", bottom=False)
    for i in range(44):
        side = -1 if i % 2 else 1
        y = -113+1.8*i
        r = 1.15+.35*((i*5) % 4)/3
        if m.detail:
            m.ellipsoid(side*(4.5+(i % 3)*.5), y, z, r, r*1.3, .85+.3*(i % 3), greens[i % 4], 6, 3)
        elif i % 5 == 0:
            m.box(side*4.7, y, z, 2.4, 4.6, 1.4, greens[i % 4], bottom=False)
    for a, b, w, d in ((-22, -98, 1.2, 26), (21.6, -96, 1.2, 24), (-13, -56, 13, 1.2), (13, -53.6, 13, 1.2),
                       (-22, -45, 1.2, 16), (21.6, -67, 1.2, 20)):
        m.box(a, b, z, w, d, 1, "4c703b", bottom=False)
    # Stair pavilions on the west side and the round lift head by the offices.
    if m.detail:
        for i in range(26):
            a, b, w, d = beds[2+i % 3]
            u, v = (i*.618) % 1-.5, (i*.29+.1) % 1-.5
            m.ellipsoid(a+u*w*.8, b+v*d*.8, z+.2, .9, .8, .7+.2*(i % 3), (*greens, "a5654d")[i % 5], 6, 3)
    for a, b in ((-23, -108), (-23, -62)):
        m.box(a, b, z, 3.2, 4.4, 2.8, DARK_STEEL, bottom=False)
    m.column(16.5, -22, z, 3.4, 3.2, DARK_STEEL, 16 if m.detail else 8, cap=GRAVEL)


def tower(m, x, y):
    """A 7 m square water tower: channelled shaft, open belfry, lead dome and vane."""
    def block(w, z, h, paint, top=None):
        m.box(x, y, z, w, w, h, paint, top=top, bottom=w > 7.3)
    block(7.4, 0, 9, STOCK)
    block(7.9, 9, .7, STONE)
    block(7.2, 9.7, 11.4, STOCK)
    block(7.9, 21.1, .8, STONE)
    block(7.1, 21.9, 2.2, STOCK)
    block(7.6, 24.1, .5, STONE)
    s, half, foot, spring, head = 2.1, 3.4, 24.6, 28.6, 30.6
    for a in (-1, 1):
        for b in (-1, 1):
            m.box(x+a*(half-s/2), y+b*(half-s/2), foot, s, s, head-foot, STOCK, top=False, bottom=False)
    n, r = 8 if m.detail else 4, half-s
    m.box(x, y, head-.05, 6.7, 6.7, .1, "57462f")
    ring = rectangle(x, y, 6.8, 6.8)
    for w in m.walls(ring):
        c = w.length/2
        for i in range(n):
            p = [(c+r*cos(pi*t/n), spring+r*sin(pi*t/n)) for t in (i, i+1)]
            m.quad(w.pt(*p[1]), w.pt(*p[0]), w.pt(p[0][0], head), w.pt(p[1][0], head), STOCK)
            if m.detail:
                q = [(c+(r+.35)*cos(pi*t/n), spring+(r+.35)*sin(pi*t/n)) for t in (i, i+1)]
                m.quad(w.pt(*p[1], .06), w.pt(*p[0], .06), w.pt(*q[0], .06), w.pt(*q[1], .06), STONE)
        w.box(c, foot, 2*r, .16, 1.15, RED, -.4)
        if m.detail:
            for i in range(5):
                w.panel(c-r+(i+.5)*2*r/5, foot+.25, .16, .65, "5e2925", -.3)
            w.box(c, spring+r, .55, .25, .7, STONE, .08)
            for e in (1.05, w.length-1.05):
                w.box(e, spring-.2, 2.1, .3, .3, STONE, .05)
            w.panel(c, 22.3, 3, 1.2, DARK_STOCK, .19)
            w.panel(c, 1, 3, 4.6, DARK_STOCK, .33)
            for j in range(9):
                w.panel(c, 10.7+j*1.15, 7.2, .1, "765735", .23)
    block(7.1, 30.6, .8, STOCK)
    block(8.5, 31.4, .55, STONE)
    block(7.3, 31.95, .75, STOCK)

    # Square dome with softened corners, carrying a red louvred lantern.
    def rounded(w):
        c = w*.29
        return [(x+a, y+b) for a, b in ((-c, -w/2), (c, -w/2), (w/2, -c), (w/2, c),
                                        (c, w/2), (-c, w/2), (-w/2, c), (-w/2, -c))]
    steps = 5 if m.detail else 3
    rows = [(6.7*cos(t/steps*1.27), 32.7+3.1*sin(t/steps*1.27)/sin(1.27)) for t in range(steps+1)]
    for (w0, z0), (w1, z1) in zip(rows, rows[1:]):
        m.prism(rounded(w0), z0, z1, LEAD, cap=False, roof=rounded(w1))
    m.box(x, y, 35.6, 1.8, 1.8, .85, RED, top=False, bottom=False)
    m.box(x, y, 36.4, 2.5, 2.5, .15, RED)
    spire = [(2.4, 36.55), (1.3, 37.2), (.65, 38), (.24, 39.1)]
    for (w0, z0), (w1, z1) in zip(spire, spire[1:]):
        m.prism(rectangle(x, y, w0, w0), z0, z1, LEAD, cap=False, roof=rectangle(x, y, w1, w1))
    m.beam((x, y, 39), (x, y, 41.15), .09, DARK_STEEL, 3)
    m.beam((x-.9, y, 40.8), (x+.9, y, 40.8), .09, GILT, 3)
    m.box(x-.8, y, 40.6, .7, .08, .45, GILT)
    if m.detail:
        m.beam((x-.6, y, 40), (x+.6, y, 40), .04, GILT, 3)
        m.beam((x, y-.6, 40), (x, y+.6, 40), .04, GILT, 3)


def build(m):
    viaduct(m)
    flank_walls(m)
    river_building(m)
    garden(m)
    atrium_building(m)
    cannon_place(m)
    for x in (-27.2, 27.2):
        tower(m, x, -123.9)
