"""Hotel Lexington. Local east runs along 48th Street, west faces the avenue."""
from math import pi
from art import (ashlar, brick, glass, metal, rectangle, scale, shingle, warm, washed)

PLACE = dict(name="Hotel Lexington", at=[-73.9730237, 40.7548935], angle=-29.04,
             group="building", replace=[[0, 0, 22, 18]], detail=70,
             view=[-6, 1, 64, 18.72, 50, 165], anchor=[-11.7, .2, 104])

BRICK = brick("80503f")
SPANDREL = "573a32"
STONE = ashlar("d3c9b7")
TAN = ashlar("dcc6a0")
WHITE = "dedbd2"
TILE = shingle("9c5040")
DECK = "8d857a"
PANE = glass("5a6872")
SHOP = glass("36424a")
ROOM = warm("ffce93")
BRONZE = metal("7a6440")
BLACK = "2c2926"
FLOOR = 2.93

W, E, S, N = -18.3, -5.1, -6.5, 6.9          # the main tower
WEST, EAST, SOUTH, NORTH = -26.6, 26.6, -15.1, 15.1
BAYS = (3.6, 6.6, 9.6)                      # both avenues' three-bay fronts


def sill(k):
    return 10.4 + FLOOR*(k-4)


def bay(m, f, s, lo, hi, seed, pair=False, arch=False, w=1.3, rear=False):
    """One window line. Lit rooms match at both scales; far rear panes merge."""
    z, top = sill(lo), sill(hi)+1.65
    f.panel(s, z, w+.2, top-z, "4d454a" if rear and not m.detail else SPANDREL, .04)
    for k in range(lo, hi+1):
        room = (k*37 + seed*17 + k*seed*5 + seed*seed) % 29 < 5
        if rear and not (room or m.detail):
            continue
        tint, z = (ROOM if room else PANE), sill(k)
        if arch and k == 21 and m.detail:
            f.arch(s, z, w, 2.1, tint, .1, 6)
        else:
            f.panel(s, z, w, 1.65, tint, .1)
        if m.detail:
            f.panel(s, z-.2, w+.3, .18, "b3a288", .13)
            if pair:
                f.panel(s, z, .24, 1.65, BLACK, .14)
            else:
                f.panel(s, z+.8, w, .09, BLACK, .14)


def parapet(m, f, top, a=0, b=None, high=True):
    """Pale terra cotta coping, with a taller block at each corner."""
    b = f.length if b is None else b
    f.box((a+b)/2, top-1.55, b-a, .45, 1.4, TAN, -.1)
    if high and b-a > 5:
        for s in (a+1.25, b-1.25):
            f.box(s, top-1.9, 2.5, .6, 2.15, TAN, -.1)
            if m.detail:
                # Ragged quoins stepping down into the brick.
                q = .5 if s < (a+b)/2 else -.5
                f.panel(s-q*1.7, top-3.6, .8, 1.7, TAN, .05)
                f.panel(s-q*2.1, top-4.7, .42, 1.1, TAN, .05)


def cornerstone(m, f, bays):
    """The fourth-floor limestone border laced with brick."""
    if not m.detail:
        return
    stops = [0, *bays, f.length]
    for a, b in zip(stops, stops[1:]):
        a, b = a+(.95 if a else .75), b-(.95 if b < f.length else .75)
        if b-a > .4:
            for j in range(3):
                f.panel((a+b)/2, 10.75+j*.62, b-a-.12*j, .3, BRICK, .04)
    for s in bays:
        f.panel(s, 12.14, 1.8, 1.2, STONE, .07)
        for i in range(4):
            f.panel(s+(i-1.5)*.36, 12.28, .2, .8, SPANDREL, .1)
        f.panel(s, 12.6, 1.6, .13, STONE, .13)
    for s in (.35, f.length-.35):
        f.panel(s, 12.6, .7, 1.6, STONE, .05)


def mass(m, x0, x1, y0, y1, z, top, paint=BRICK, roof=DECK):
    if z == 8.6 and y1 >= N:            # limestone runs through the fourth floor
        m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, 3.95, STONE, top=False, bottom=False)
        z = 12.55
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, paint, top=roof, bottom=False)


def finial(m, f, s, z):
    f.box(s, z-1.3, .34, .5, 1.7, TAN, .12)
    m.column(*f.xy(s, .12), z+.4, .27, .75, TAN, 5, .1)


def front(m, tiers, x0, x1, seed):
    """Three receding tiers above either 48th Street wing."""
    for (y, left, right, top), lo, hi, z in zip(tiers, (4, 17, 22), (16, 21, 25), (8.6, 47.6, 62.5)):
        inset = 0 if lo == 4 else .8
        mass(m, left, right, N-3, y-inset, z, top-1.05)
        f = m.wall((right, y-inset), (left, y-inset))
        if inset:
            for a, b in ((left, left+2.65), (right-2.65, right)):
                mass(m, a, b, y-inset, y, z, top-1.05)
                parapet(m, m.wall((b, y), (a, y)), top+.35, high=False)
            parapet(m, f, top-.2, 2.65, f.length-2.65, False)
        else:
            parapet(m, f, top)
        for i, s in enumerate(BAYS):
            s += x1-right if lo < 22 else 0
            s = s if right-left > 12 else (s-1.7 if i < 2 else s-1.8)
            if inset:
                s = min(max(s, 3.4), f.length-3.4)
            bay(m, f, s, lo, hi, seed+i, i == 1, True)
            if hi == 21 and m.detail:
                finial(m, f, s, top)
        for g in (m.wall((right, N), (right, y)), m.wall((left, y), (left, N))):
            parapet(m, g, top, high=False)


def turret(m, x, y):
    n = 8 if m.detail else 4
    turn = pi/8 if m.detail else pi/4
    m.column(x, y, 84.6, 1.7, 1.5, WHITE, n, 1.52, cap=False, phase=turn)
    m.column(x, y, 86.1, 1.52, 2.9, WHITE, n, cap=False, phase=turn)
    m.column(x, y, 89, 1.72, 2.7, TILE, n, .2, cap=False, phase=turn)
    m.column(x, y, 91.6, .3, 1, WHITE, 5, .06)


def shopfront(m, f, posts, seed):
    """Ground and second floors between slim angled piers, with an arcaded frieze."""
    for i, (a, b) in enumerate(zip(posts, posts[1:])):
        s, w = (a+b)/2, b-a-.62
        f.panel(s, .35, w, 2.55, ROOM if (i+seed) % 3 == 1 else SHOP, .05)
        f.panel(s, 4, w, 2.05, SHOP, .05)
        f.box(s, 2.95, w, .5, .55, BRONZE, .2)
        if m.detail:
            n = max(1, round((b-a)/.95))
            for j in range(n):
                f.arch(a+(j+.5)*(b-a)/n, 6.5, .6, .62, "a99e8d", .05, 4)
    f.box(f.length/2, 7.25, f.length, .3, .26, STONE, .1)
    for s in posts if m.detail else ():
        f.box(min(max(s, .25), f.length-.25), 0, .42, .4, 7.5, STONE, .12)
        if m.detail:
            t = min(max(s, .25), f.length-.25)
            f.box(t, 5.75, .66, .56, .42, TAN, .14)
            f.box(t, 7.5, .42, .42, .7, STONE, .14)


def base(m):
    ring = [(WEST, SOUTH), (21.8, SOUTH), (21.8, -6.7), (EAST, -6.7),
            (EAST, NORTH), (WEST, NORTH)]
    m.prism(ring, -1, 8.6, STONE, cap=DECK)
    # Street parapets of the low retail corners.
    for a, b in [((WEST, NORTH), (WEST, N)), ((WEST, S), (WEST, SOUTH)),
                 ((W, NORTH), (WEST, NORTH)), ((EAST, NORTH), (18.75, NORTH))]:
        f = m.wall(a, b)
        f.box(f.length/2, 8.3, f.length, .4, 1.7, STONE, -.2)
    thirds = (.25, 2.2, 6, 8)
    shopfront(m, m.wall((WEST, NORTH), (WEST, N)), thirds, 0)
    shopfront(m, m.wall((WEST, S), (WEST, SOUTH)), thirds, 1)
    shopfront(m, m.wall((W, NORTH), (WEST, NORTH)), thirds, 0)
    shopfront(m, m.wall((E, NORTH), (W, NORTH)), (2.4, 4.6, 8.6, 10.8), 2)
    shopfront(m, m.wall((18.75, NORTH), (5.5, NORTH)), (2.4, 4.6, 8.6, 10.8), 1)
    # Upper windows in the smooth limestone under each wing.
    for a, b in [((E, NORTH), (W, NORTH)), ((18.75, NORTH), (5.5, NORTH))]:
        f = m.wall(a, b)
        for s in BAYS:
            f.panel(s, 7.75, 1.3, 1.6, PANE, .05)
        for s in (1.2, 12):
            f.panel(s, .7, 1.1, 2.1, SHOP, .05)
            f.panel(s, 4, 1.1, 1.8, PANE, .05)

    # Lexington Avenue portal: one great arch under a blind arcade.
    f = m.wall((WEST, N), (WEST, S))
    c = f.length/2
    f.arch(c, -.2, 4.9, 6.7, TAN, .06, 12 if m.detail else 6)
    f.arch(c, -.1, 3.9, 6.1, SHOP, .12, 12 if m.detail else 6)
    f.panel(c, .1, 3, 2.7, ROOM, .16)
    f.box(c, 3, 5.6, 2.7, .55, BRONZE, 1.35)
    for s in (c-3.6, c+3.6):
        f.panel(s, .6, 1.2, 1.9, SHOP, .06)
        f.panel(s, 4, 1.1, 1.7, PANE, .06)
        f.panel(s, 7.75, 1.2, 1.6, PANE, .06)
    for s in (c-4.8, c-2.65, c+2.65, c+4.8):
        f.box(s, 0, .5, .45, 7.1, STONE, .15)
        f.box(s, 7.1, .62, .55, .45, TAN, .18)
    f.box(c, 7.2, 9.8, .35, .24, TAN, .12)
    f.box(c, 9.4, 5.2, .4, .45, STONE, .15)
    if m.detail:
        for j in range(5):
            f.arch(c+(j-2)*.94, 7.6, .62, 1.7, PANE if j in (0, 4) else "b5aa98", .07, 5)
        for j in range(6):
            f.box(c+(j-2.5)*.94, 7.5, .16, .22, 1.95, STONE, .13)
        for s in (c-5.7, c+5.7):       # bare flagstaffs
            m.beam(f.pt(s, 6.2, .1), f.pt(s, 10.2, 3.2), .08, BRONZE, 4)

    # Covered hotel entrance in the 48th Street light court.
    f = m.wall((5.5, NORTH), (E, NORTH))
    for j, s in enumerate((1.8, 5.3, 8.8)):
        f.panel(s, .1, 2.6, 3.2, ROOM, .06)
        f.panel(s, .1, .9 if j == 1 else .5, 2.4, SHOP, .11)
        for t in ((-.8, 0, .8) if j == 1 else (-.6, .6)):
            f.panel(s+t, 4.55, .62, 1.5, PANE, .06)
        if m.detail:
            for t in range(4):
                f.arch(s+(t-1.5)*.8, 6.5, .58, .62, "a99e8d", .05, 4)
    for s in (.2, 3.55, 7.05, 10.4):
        f.box(s, 0, .55, .5, 8.7, STONE, .15)
        f.box(s, 2.8, .68, .62, .6, metal("c79a4c"), .18)
    f.box(5.3, 7.3, 10.6, .35, .28, STONE, .12)
    f.box(5.3, 3.55, 16, 3.4, .85, BLACK, 1.8, "6b665e")
    if m.detail:
        for j in range(15):
            f.panel(5.3+(j-7)*1.06, 3.68, .5, .58, metal("b7954f"), 3.54)
        for z in (9.1, 9.75):
            f.panel(5.3, z, 10.2, .09, metal("b8b2a4"), .02)
        for j in range(15):
            f.panel(.4+j*.7, 8.6, .06, 1.2, metal("b8b2a4"), .02)
    for s in (1.8, 5.3, 8.8):
        m.light(*f.pt(s, 3, 1.8), 3.2, "ffc785")

    # Quiet brick service bay beside 142 East 48th Street.
    f = m.wall((EAST, NORTH), (18.75, NORTH))
    f.panel(3.2, -.5, 6.2, 9, BRICK, .04)
    f.arch(4.7, 0, 2.3, 4.2, STONE, .09, 7)
    f.arch(4.7, 0, 1.6, 3.6, SHOP, .14, 7)
    f.arch(1.9, 4.6, 1.8, 2.5, STONE, .09, 6)
    for s in (1.55, 2.25):
        f.arch(s, 4.8, .56, 1.9, PANE, .14, 5)
    # A blank version of the vertical corner sign.
    m.box(WEST-.55, NORTH+.55, 3.6, 1.1, .3, 5.4, washed("c66a58"), pi*.75)


def tower(m):
    mass(m, W, E, S, N, 60, 75)
    mass(m, W, E, S, N, 75, 85.2, TAN)
    ring = [(W, S), (E, S), (E, N), (W, N)]
    for side, f in enumerate(m.walls(ring)):
        c = f.length/2
        # Brick inlays at the angles, three shadowed loggia arches between.
        for s in (1.45, f.length-1.45):
            for z, h in ((76, 1.7), (78.6, 2.4), (82, .5)):
                f.panel(s, z, 1.5, h, BRICK, .04)
        for i in range(3):
            s = c+(i-1)*3
            if side == 0:
                f.panel(s, 82, 1.8, 1, BRICK, .04)
                continue
            f.arch(s, 76.1, 1.7, 4.4, BLACK, .06, 8 if m.detail else 4)
            for t in (-.42, .42) if m.detail else ():
                f.arch(s+t, 81.6, .55, 1.25, BLACK, .06, 5 if m.detail else 2)
            if m.detail:
                f.box(s, 75.8, 2.1, .4, .25, STONE, .15)
        if m.detail:
            for i in range(4):
                f.panel(c+(i-1.5)*3, 76.4, .75, 5, BRICK, .05)
        f.box(c, 84.3, f.length+.4, .45, .35, TAN, .1)
        # White pierced terrace rail between the turrets.
        f.box(c, 84.9, f.length-5.4, .28, 1.45, WHITE, -.15)
        if m.detail:
            for i in range(5):
                f.box(c+(i-2)*1.75, 86.3, .28, .3, .5, WHITE, -.15)
                if i < 4:
                    u = c+(i-1.5)*1.75
                    m.tri(f.pt(u-.7, 85.1, .03), f.pt(u+.7, 85.1, .03), f.pt(u, 86.1, .03), "a9a79f")
        turret(m, *f.xy(1.55, -1.55))
    # Arcaded drum, tiled pyramid and stone lantern.
    x, y = -11.7, .25
    drum = rectangle(x, y, 9.5, 9.6)
    m.prism(drum, 85.2, 88.7, BRICK, cap=False)
    for f in m.walls(drum):
        f.box(f.length/2, 88.4, f.length+.5, .5, .45, TAN, .1)
        for s in (2.4, 4.3, 5.2, 7.1) if m.detail else ():
            f.arch(s, 86.5, .62, 1.45, PANE, .06, 5 if m.detail else 2)
    m.prism(rectangle(x, y, 10.1, 10.2), 88.85, 97.4, TILE, cap=False,
            roof=rectangle(x, y, 3.2, 3.2))
    n = 8
    m.column(x, y, 97.2, 2.05, 1.35, WHITE, n, phase=pi/8)
    m.column(x, y, 98.55, 1.5, 2.6, WHITE, n, phase=pi/8)
    m.column(x, y, 101.15, 1.12, 1.6, WHITE, n, cap=False, phase=pi/8)
    m.column(x, y, 102.75, 1.25, .5, WHITE, n, .55, phase=pi/8)
    for f in m.walls(rectangle(x, y, 2.78, 2.78)):
        f.arch(1.39, 98.7, .55, 2.05, BLACK, .04, 5 if m.detail else 2)
        f.panel(1.39, 101.3, .42, 1.25, BLACK, -.3)


def mansard(m, foot, eave, flat, top):
    x0, x1, y0, y1 = foot
    a, b, c, d = flat
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], eave, top, TILE, cap=DECK,
            roof=[(a, c), (b, c), (b, d), (a, d)])


def build(m):
    base(m)
    tower(m)
    # Avenue wing, stepping back at the 16th, 21st and 25th floors.
    for x, top, z, lo, hi in ((WEST, 48.7, 8.6, 4, 16), (-23.4, 63.6, 47.6, 17, 21),
                              (-20.6, 75.2, 62.5, 22, 25)):
        mass(m, x, W+1, S, N, z, top-1.05)
        f = m.wall((x, N), (x, S))
        for i, s in enumerate(BAYS):
            bay(m, f, s+.1, lo, hi, 3+i, i == 1, True)
            if hi == 21 and m.detail:
                finial(m, f, s+.1, top)
        parapet(m, f, top)
        for a, b in [((W, N), (x, N)), ((x, S), (W, S))]:
            parapet(m, m.wall(a, b), top, high=False)
    front(m, [(NORTH, W, E, 48.7), (12.1, W, E, 63.6), (9.35, W, E, 75.2)], W, E, 11)
    front(m, [(NORTH, 5.5, 18.75, 48.7), (12.5, 5.5, 18.75, 63.6),
              (8.95, 6.85, 16.6, 75.2)], 5.5, 18.75, 23)

    # Long rear range and the south wing, under red tiled mansards.
    mass(m, E, 18.75, S, N, 8.6, 76.9)
    mansard(m, (E-.1, 18.75, S-.15, N+.15), 76.9, (E-.1, 17.1, -3.65, 4.3), 82.1)
    mass(m, W, E, SOUTH, S+1, 8.6, 75.4)
    mansard(m, (W-.15, E+.15, SOUTH-.1, S), 75.4, (-15.4, -7.8, -12.5, S), 81.6)
    # Eastern steps, with a small gabled range behind them.
    for y, top in ((7.05, 54.8), (4.7, 60.2), (2.7, 65.8)):
        mass(m, 18.7, EAST, S, y, 8.6, top-.7)
        f = m.wall((EAST, y), (18.75, y))
        parapet(m, f, top, high=False)
    mass(m, 18.7, EAST, S, .5, 60, 73.3)
    ridge, gable = -2.95, 80
    for x0, x1 in ((18.7, EAST),):
        m.quad((x0, S, 73.3), (x1, S, 73.3), (x1, ridge, gable), (x0, ridge, gable), TILE)
        m.quad((x1, .5, 73.3), (x0, .5, 73.3), (x0, ridge, gable), (x1, ridge, gable), TILE)
        m.tri((x1, S, 73.3), (x1, .5, 73.3), (x1, ridge, gable), BRICK)
    # Second pavilion and its square bulkhead.
    pav = rectangle(12.05, 1.5, 9.1, 7.85)
    m.prism(pav, 74, 83.4, TAN, cap=False)
    m.prism(scale(pav, 1.05, -.6, -.075), 83.4, 90.6, TILE, cap=False,
            roof=rectangle(11.9, 1.4, .25, .25))
    mass(m, 16.1, 19, .5, 4, 74, 88.2, BRICK, TAN)
    for f in m.walls(pav):
        f.box(f.length/2, 82.9, f.length+.3, .4, .5, STONE, .1)
        for i in range(3):
            f.arch(f.length*(i+1)/4, 79.3, 1, 2.4, SHOP, .05, 6 if m.detail else 2)

    # Light-court and rear windows. The rear rhythm is an estimate.
    f = m.wall((5.5, N), (E, N))
    for i in range(4):
        bay(m, f, 1.4+i*2.6, 4, 25, 31+i)
    cornerstone(m, f, (1.4, 4, 6.6, 9.2))
    for a, b, seed in [((W, N), (WEST, N), 41), ((WEST, S), (W, S), 45)]:
        f = m.wall(a, b)
        for i, (d, hi) in enumerate(((2.25, 16), (4.6, 21), (6.9, 25))):
            s = f.length-d if seed == 41 else d
            bay(m, f, s, 4, hi, seed+i)
        cornerstone(m, f, sorted(f.length-d if seed == 41 else d for d in (2.25, 4.6, 6.9)))
    for x, away, seed, top in ((W, True, 51, 25), (E, False, 55, 25),
                               (5.5, True, 61, 21), (18.75, False, 65, 21)):
        f = m.wall((x, NORTH), (x, N)) if away else m.wall((x, N), (x, NORTH))
        bays = []
        for i, (d, hi) in enumerate(((2.25, 16), (4.5, 21), (6.9, top))):
            s = d if away else f.length-d
            bay(m, f, s, 4, hi, seed+i)
            bays.append(s)
        cornerstone(m, f, sorted(bays))
    for a, b, bays, hi, seed in [((W, S), (W, SOUTH), (2, 4.4, 6.8), 25, 71),
                                 ((E, SOUTH), (E, S), (1.8, 4.2, 6.6), 25, 75),
                                 ((E, S), (18.75, S), (2.4, 5.4, 8.4, 11.4, 14.4, 17.4, 20.4), 25, 81),
                                 ((18.75, S), (EAST, S), (2.4, 5.4), 24, 91),
                                 ((EAST, 7.05), (18.75, 7.05), (2.3, 5.4), 17, 95)]:
        f = m.wall(a, b)
        for i, s in enumerate(bays):
            bay(m, f, s, 4, hi, seed+i, rear=True)
    f = m.wall((EAST, S), (EAST, .5))
    for i in range(2):
        bay(m, f, 2.2+i*2.7, 20, 24, 98+i, rear=True)
    for a, b in [((WEST, N), (WEST, S)), ((E, NORTH), (W, NORTH)), ((18.75, NORTH), (5.5, NORTH))]:
        cornerstone(m, m.wall(a, b), BAYS)

    # Blank party wall and two tall flues above the neighboring roof.
    f = m.wall((W, SOUTH), (E, SOUTH))
    f.box(1.7, 46, 2, 2.1, 36.3, BRICK, 1.05, "4b4039")
    f.box(9.9, 46, 4, 1.5, 36.3, BRICK, .75, "4b4039")
    f.panel(5.2, 71.2, 4.6, 3.2, TAN, .05)
    if m.detail:
        for s, w, d in ((1.7, 2, 2.1), (9.9, 4, 1.5)):
            f.box(s, 81.6, w+.3, d+.3, .35, TAN, d/2)
        f.panel(5.2, 71.9, 1.5, 1.5, BRICK, .09)
        f.box(6.6, 75.4, 13.4, .2, .2, metal("5d7a62"), .2)
        g = m.wall((5.5, N), (E, N))
        g.box(5.3, 76.7, 10.6, .25, .22, metal("5d7a62"), .2)
    # Sparse mechanical plant seen in the open roof fields.
    m.box(3.4, -.6, 82.1, 1.7, 1.3, 1.1, metal("c3c4bf"), bottom=False)
    m.box(-9.4, -10.8, 81.6, 1.5, 1.1, 1, metal("aaa9a2"), bottom=False)
    for a, b in [((-15.4, S), (-15.4, -12.5)), ((-15.4, -12.5), (-7.8, -12.5)),
                 ((-7.8, -12.5), (-7.8, S)), ((17.1, 4.3), (E, 4.3)), ((E, -3.65), (17.1, -3.65))]:
        f = m.wall(a, b)
        f.box(f.length/2, 81.6, f.length, .25, .9, "b7aa95", -.12)
    if m.detail:
        for x, y in ((-13.4, -9.3), (-12.2, -11)):
            m.column(x, y, 81.6, .12, .8, WHITE, 5)
            m.column(x, y, 82.4, .15, .3, WHITE, 8, .65)
