"""515 Congress · Austin, Texas. Dark finned tower, brick garage and corner block."""
from random import Random
from art import ashlar, brick, glass, metal, pavers, rectangle, standing_seam, warm, window

PLACE = {'name': '515 Congress',
 'at': [-97.7425687, 30.267477],
 'angle': -18.25,
 'group': 'building',
 'order': 73,
 'view': [-1, -2, 42, 18.2, 56, 50],
 'detail': 67,
 'replace': [[0, 0, 3, 3]],
 'anchor': [-7.5, 21, 103.5]}

# Metres from the site point. +X runs along Sixth, +Y up Congress.
W, E, S, N = -23.75, 8.6, -.1, 41.9
LOBBY, ROOF, FLOORS = 6.2, 97.9, 25
GE, GN, GTOP = 25.5, 37.6, 28.9      # garage
BS, BTOP, BASE = -43.4, 20.7, -2.2   # corner block
DECK = 16.5

BRONZE = metal("4a3b34")
FRAME = metal("2b2928")
PALE = "d9d8d2"


def tower(m):
    rise = (ROOF-LOBBY)/FLOORS
    ring = [(W, S), (E, S), (E, N), (W, N)]
    m.prism(rectangle((W+E)/2, (S+N)/2, E-W-1.6, N-S-1.6), BASE, LOBBY, glass("39423f"), cap=False)
    m.prism(ring, LOBBY, ROOF, glass("20262d" if m.detail else "262629"), cap="dedcd4", bottom=True)
    rng = Random(515)
    for k, w in enumerate(m.walls(ring)):
        n = 42 if k % 2 == 0 else 56
        step = w.length/n

        def low(s):
            """Hidden heights beside the terrace, corner block and garage."""
            if k == 0:
                return BTOP if s < 23 else DECK
            return GTOP if k == 1 and s < GN-S else LOBBY
        for i in range(FLOORS):
            z = LOBBY+i*rise
            # The garage hides most of the lower east face.
            a = GN-S if k == 1 and z+rise < GTOP else 0
            if k == 0 and z+rise < DECK:
                continue
            c, width = (a+w.length)/2, w.length-a
            w.panel(c, z, width, 1.17, metal("3b3032"), .06)
            if m.detail:
                for h in (.03, 1.14):
                    w.panel(c, z+h, width, .075, metal("80695a"), .1)
            # Short occupied runs. Both scales share these positions.
            j = rng.randrange(1, 9)
            while j < n-1:
                run = rng.choice((1, 1, 2, 2, 3, 5))
                on = rng.random() < (.42 if i % 6 in (1, 4) else .2)
                run = min(run, n-j)
                s = (j+run/2)*step
                if on and s-run*step/2 >= a and z > low(s)-1:
                    paint = window("3a3732") if rng.random() < .3 else warm("34322f")
                    w.panel(s, z+1.35, run*step-.12, rise-1.62, paint, .07)
                j += run+rng.randrange(2, 11)
        if m.detail:
            # Draw alternate fins. The full 0.76 m rhythm causes moire in motion.
            for j in range(0, n+1, 2):
                s = min(max(j*step, .08), w.length-.08)
                z = low(s)
                p, q = w.pt(s-.08, z), w.pt(s+.08, z)
                a, b = w.pt(s-.08, z, .27), w.pt(s+.08, z, .27)
                up = lambda v: (v[0], v[1], ROOF+.12)
                m.quad(p, a, up(a), up(p), BRONZE)
                m.quad(a, b, up(b), up(a), BRONZE)
                m.quad(b, q, up(q), up(b), BRONZE)
        w.panel(w.length/2, ROOF-.5, w.length, .5, BRONZE, .13)
        # Setback lobby and shops on the two open streets.
        if k > 1:
            bays = 5 if k == 2 else 6
            for j in range(bays+1):
                s = .5+(w.length-1)*j/bays
                if m.detail:
                    w.box(s, BASE, .9, .9, LOBBY-BASE, FRAME, -.48)
                else:
                    w.panel(s, BASE, .9, LOBBY-BASE, FRAME, -.03)
            for j in range(bays):
                s = .5+(w.length-1)*(j+.5)/bays
                lit = j in ((1, 2, 4) if k == 3 else (0, 3))
                w.panel(s, .5, w.length/bays-1.7, 4.3, warm("5e554a") if lit else glass("3c4849"), -.72)
                if m.detail:
                    w.panel(s, 3.65, w.length/bays-1.2, .14, FRAME, -.66)
                    for d in (-1.75, 0, 1.75):
                        w.panel(s+d, .3, .11, LOBBY-.4, FRAME, -.65)
                    m.light(*w.pt(s, 4.9, .5), 4.6, "ffd09a")


def tower_roof(m):
    ring = [(W, S), (E, S), (E, N), (W, N)]
    for w in m.walls(ring):
        w.box(w.length/2, ROOF, w.length, .3, .32, "d3d0c6", -.17)
    m.box(-7.5, 21.4, ROOF, 9.7, 21.7, 3.25, "bfbbb0", top="dedbd1")
    m.box(-5.1, 21.2, ROOF+3.25, 2.2, 13.4, 1.05, "aaa89f", top="85888a")
    m.box(-1.15, 20.4, ROOF, 2.5, 8.7, 1.35, "b2b3ae", top="7e8486")
    if not m.detail:
        return
    for i in range(12):
        m.box(-5.1, 15.2+i*1.08, ROOF+4.3, 1.9, .22, .13, "c7c8c2")
    for i in range(4):
        m.column(-1.15, 17.3+i*2.1, ROOF+1.35, .76, .22, "4e5659", 10)
        m.column(-10.2, 13.4+i*1.5, ROOF+3.25, .27, .7, "8e918e", 7)
    for x, y, s in [(-17.7, 35.8, 1.1), (3.1, 34.7, .9), (2.8, 27.2, .9), (-13.8, 5.6, .8),
                    (-18.6, 9.4, 1), (-13.6, 34.3, 1.2), (4.9, 9.8, .7)]:
        m.box(x, y, ROOF, s, s*1.25, .65, "a5a7a2", top="cac9c1")
    for x, y in [(-22.8, 41), (7.7, 41), (7.7, .8), (-22.8, .8)]:
        m.column(x, y, ROOF+.3, .05, 1.3, "80807a", 5)


def garage(m):
    tan = brick("bd9a70")
    trim = "cbb18c"
    plan = [(E, S), (GE, S), (GE, GN), (E, GN)]
    m.prism(plan, BASE, GTOP-.75, tan, cap="e4e3dd")
    walls = m.walls(plan)
    for k, w in enumerate(walls):
        w.box(w.length/2, GTOP-.75, w.length, .34, .75, tan, -.17, top=trim)
    # Eight decks sit behind mostly blank brick. The commissioned mural is omitted.
    side, front = walls[1], walls[2]
    if m.detail:
        for z in (5.35, 9.05, 12.55, 16.05, 19.55, 23.05, 26.55):
            side.panel(side.length/2, z, side.length, .07, "997c5b", .035)
            front.panel(front.length/2, z, front.length, .07, "997c5b", .035)
        for s, z in [(28.5, 6.2), (32.6, 6.2), (31, 20.2), (31, 23.7)]:
            side.panel(s, z, 1.9, 1.15, "4f4b45", .06)
        for i in range(7):
            side.box(6+i*3.1, GTOP-3.3, .16, .3, 2.6, trim, .1)
    # Ramp opening at the east, then a narrow shop beside the tower.
    front.panel(6.15, -.4, 9.2, 4.75, "24221f", .06)
    front.panel(6.15, 2.95, 9.2, .42, FRAME, .16)
    front.box(6.15, -.6, .55, .9, 4.9, tan, .3)
    front.box(6.15, 4.35, 9.8, .3, .42, trim, .1)
    front.box(.75, -1, .45, 4.2, 2, tan, 2.1)
    front.panel(13.65, .3, 3.5, 3.05, warm("51473d"), .06)
    front.box(13.65, 3.35, 4.1, 1.15, .78, "303132", .57)
    for s in (3.8, 8.5):
        m.light(*front.pt(s, 3.6, .7), 4.5, "ffdca8")
        if m.detail:
            front.panel(s, 3.55, 3.3, .16, warm("e8dab9"), .09)
    if m.detail:
        for s in (12.4, 13.65, 14.9):
            front.panel(s, .3, .1, 3.05, FRAME, .11)
    # The screened frame and services on the white roof.
    z = GTOP-.75
    frame = metal("666a6a")
    a, b, c, d = 12.3, 21.2, 14.2, 30.2
    for p, q in [((a, d), (b, d)), ((b, d), (b, 22)), ((a, d), (a, c))]:
        m.beam((*p, z+.62), (*q, z+.62), .17, frame, 5)
    m.box(19.2, 27.6, z, 2.6, 2.1, .95, "b8bab7", top="777d7e")
    m.box(20, 24.1, z, 1.7, 2.7, 1.05, "aaaead", top="6c7375")
    if m.detail:
        for x, y in [(11.1, 35.3), (23.6, 17.2), (22.9, 9.2), (23.4, 31.5), (15.4, 5.4)]:
            m.box(x, y, z, 1.05, 1.2, .62, "a2a5a1", top="cfcfc9")
        for i in range(8):
            m.box(24.55, 3.2+i*4.4, z, .35, .35, .42, "b45c49")


def corner_block(m):
    """Silver piers, ribbed spandrels and a thin overhanging roof."""
    silver = metal("bfc3c5")
    louver = metal("5b5a5e")
    stone = ashlar("d8d2c7")
    main = [(W, BS), (GE, BS), (GE, -21), (-.4, -21), (-.4, S), (W, S)]
    m.prism(main, BASE, 4.9, stone, cap=False)
    m.prism(main, 4.9, BTOP-.38, glass("567276"), cap=False)
    # The occupied terrace links the block to the garage, one floor lower.
    m.box((GE-.4)/2, (S-21)/2, BASE, GE+.4, 21+S, DECK-BASE, stone, top=pavers("cfc1a8"))
    over = [(W-.75, BS-.75), (GE+.35, BS-.75), (GE+.35, -21), (-.4, -21), (-.4, S), (W-.75, S)]
    m.prism(over, BTOP-.38, BTOP, silver, cap="dcdcd7", bottom=True)
    rise = (BTOP-.38-4.9)/4
    for k, w in enumerate(m.walls(main)):
        n = {0: 9, 1: 4, 5: 8}.get(k)
        if n is None:
            w.panel(w.length/2, DECK, w.length, BTOP-.4-DECK, louver, .05)
            if k == 2:
                w.row(9, DECK+.4, 2.4, 2, glass("48666c"), .5, .09)
            continue
        step = w.length/n
        for i in range(4):
            z = 4.9+i*rise
            w.panel(w.length/2, z, w.length, 1.28, louver, .06)
            if m.detail:
                for h in (.3, .58, .86):
                    w.panel(w.length/2, z+h, w.length, .055, "77767a", .09)
            for j in range(n):
                s = (j+.5)*step
                for t in (-1, 1):
                    # Rooms vary by half bay instead of lighting whole floors.
                    code = (j*7+i*5+t*3+k*4) % 13
                    if code in (0, 4, 7, 9):
                        w.panel(s+t*step*.235, z+1.36, step*.41, rise-1.45,
                                window("6f7c74") if code == 4 else warm("64766f"), .07)
                if m.detail:
                    for t in (-.355, -.12, .12, .355):
                        w.panel(s+t*step, z+1.28, .075, rise-1.28, silver, .1)
        w.panel(w.length/2, BTOP-1.45, w.length, 1.07, louver, .11)
        for j in range(n+1):
            s = min(max(j*step, .32), w.length-.32)
            if m.detail:
                w.box(s, 4.9, .64, .5, BTOP-.38-4.9, silver, .14)
            else:
                w.panel(s, 4.9, .64, BTOP-.38-4.9, silver, .2)
            if m.detail and j < n:
                w.box((j+.5)*step, 4.9, .14, .34, BTOP-.38-4.9, silver, .1)
        # Street-level shopfronts under the continuous thin canopy.
        for j in range(n):
            s = (j+.5)*step
            on = (j*5+k) % 7 in (0, 3, 5)
            w.panel(s, .55, step-1.15, 3.35, warm("665f50") if on else glass("41494a"), .06)
            if m.detail:
                w.panel(s, 3.2, step-1.15, .1, FRAME, .1)
                for t in (-.2, 0, .2):
                    w.panel(s+t*step, .55, .08, 3.35, FRAME, .11)
                if k != 1 and j % 2 == 0:
                    m.light(*w.pt(s, 4.2, 1.1), 4.5, "ffd29a")
        if k != 1:
            w.box(w.length/2, 4.55, w.length, 1.75, .28, metal("8e7a66"), .88)


def terrace(m):
    seam = standing_seam("7f878c")
    # Low clerestory and the north-falling metal roof.
    x0, x1, y0, y1, hi, lo = -12.9, 9.6, -20.9, -10.3, 23.8, 21.3
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.quad((x0, y0, hi), (x1, y0, hi), (x1, y1, lo), (x0, y1, lo), seam)
    m.quad((x0, y0, DECK), (x1, y0, DECK), (x1, y0, hi), (x0, y0, hi), "a3a5a3")
    m.quad((x1, y0, DECK), (x1, y1, DECK), (x1, y1, lo), (x1, y0, hi), glass("4c6066"))
    m.quad((x1, y1, DECK), (x0, y1, DECK), (x0, y1, lo), (x1, y1, lo), glass("4c6066"))
    m.quad((x0, y1, DECK), (x0, y0, DECK), (x0, y0, hi), (x0, y1, lo), "a3a5a3")
    f = m.wall((x1, y1), (-.4, y1))
    for j in range(4):
        f.panel(1.4+j*2.35, DECK+.2, 2.05, 3.2, warm("5d625c") if j in (0, 3) else glass("3f5358"), .07)
    # Parapet and stair at the alley, dark trellis across the court.
    m.box(GE-.2, -10.5, DECK, .35, 20.7, 1.15, "d6cfc1")
    m.box(GE-1.65, -2.6, DECK, 2.55, 4.6, 4.2, "d8d1c3", top="e4e2da")
    if m.detail:
        for j in range(12):
            m.box(10.6+j*1.05, -10.8, DECK+2.75, .13, 3.6, .17, FRAME)
        for y in (-12.4, -9.2):
            m.beam((10.2, y, DECK+2.68), (22.6, y, DECK+2.68), .09, FRAME, 4)
            for x in (10.4, 16.4, 22.4):
                m.column(x, y, DECK, .08, 2.7, FRAME, 5)
        for j, (x, y) in enumerate([(3.2, -3.3), (8.7, -5.7), (13.2, -3.2), (18.2, -6), (12.6, -16), (16.8, -18), (20.9, -15.4)]):
            m.column(x, y, DECK, .55, .74, "6b625a", 8)
            if j < 4:
                m.column(x, y, DECK+.74, .05, 1.5, "d3d1c9", 5)
                m.column(x, y, DECK+2.1, 1.15, .42, "b84a3f", 8, .06)
            for t in (-1, 1):
                m.box(x+t*.95, y, DECK, .5, .5, .45, "4d5353")
        for x in (6, 15):
            m.light(x, -6, DECK+2.6, 5.5, "ffc98d")


def block_roof(m):
    duct = metal("a4abad")
    z = BTOP
    # Large round ducts beside the west office wing.
    m.beam((-14, -20.5, z+1.2), (-12.2, -2.4, z+1.2), .62, duct, 8)
    m.rail([(-12, -23.2, z+1), (-12, -28.1, z+1), (-3.2, -28.1, z+1), (-3.2, -22.8, z+1)], .52, duct, 7)
    for x, y, w, d, h in [(-8.2, -25.5, 5.4, 2.4, 1.3), (3.4, -24.4, 7.6, 2.7, 1.9),
                          (19.6, -33.8, 6.6, 2.5, 2.3), (23.4, -30.2, 2.9, 5, 3.1),
                          (3.6, -30.2, 5.2, 2, 1.1), (-3, -5.7, 3.6, 6.8, 1.15)]:
        m.box(x, y, z, w, d, h, "b5b8b4", top="d8d8d2")
    if not m.detail:
        return
    for j in range(5):
        m.box(-10.9, -5.2-j*2.4, z, 1.7, 1.5, 1.05, "9ea5a5", top="c9ccc9")
    for j in range(3):
        m.column(17.6+j*2, -33.8, z+2.3, .72, .2, "50595b", 10)
        m.column(1.3+j*2.1, -24.4, z+1.9, .7, .2, "50595b", 10)
    for x, y in [(-18, -35.5), (-14.2, -35.7), (-7, -33.4), (4.8, -36.8), (11.4, -29), (13.5, -38.2), (-19.6, -12.8), (9.3, -39.7)]:
        m.box(x, y, z, 1.25, 1, .7, "a2a6a4", top="cfd0ca")
    for a, b in [((8.3, -22), (8.3, -36)), ((8.3, -36), (15.6, -36))]:
        m.beam((*a, z+.28), (*b, z+.28), .13, "8f9696", 4)


def build(m):
    tower(m)
    tower_roof(m)
    garage(m)
    corner_block(m)
    terrace(m)
    block_roof(m)
