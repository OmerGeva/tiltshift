"""Red brick piers over black windows, stepping back from Duffield Street."""
from art import brick, glass, metal, pavers, rectangle, turf, warm, window

PLACE = dict(name="BRiQ", at=[-73.9841395, 40.6909419], angle=-2.781,
             group="tower", order=150, detail=84, view=[-2, 0, 34, 18.5, 55, 48],
             anchor=[0, 0, 75], replace=[[0, 0, 8, 8]])

RED, SLATE = brick("b8654e"), "687270"
BLACK, COPING = metal("33383a"), "8a4a38"
PANE, DECK = glass("54707d"), pavers("c3bcad")
ROOMS = (window("8b8f86"), window("7e8c92"), window("988f7c"))

# West face, south wall, tower face, east faces. North is +Y.
W, S, E, N = -13.26, -12.3, 13.28, 12.3
T, X, X2, Y = -8.4, 4.9, 8.3, 1.9
LOW, MID, HIGH, TOP, PLANT = 35.8, 38.7, 44.6, 63.35, 67.0
SHOP, REVEAL = 4.15, .24

# Finished floor levels. Eleven storeys, three at the steps, six above.
FLOORS = ([SHOP+(LOW-SHOP)*i/11 for i in range(11)]
          + [LOW+(HIGH-LOW)*i/3 for i in range(3)]
          + [HIGH+(TOP-HIGH)*i/6 for i in range(7)])
# Street bays from north to south, distance along the frontage and width.
BAYS = [(2.45, 2.5), (5.85, 1.8), (9.3, 1.8), (12.85, 2.4), (16.0, 1.8), (18.95, 1.8), (22.15, 2.5)]
# Terrace steps fall between the second, third and fourth bays.
STEP1, STEP2 = 1.2, 4.4


def opening(w, s, i, width, seed, out=.05, spandrel=False):
    """One black window unit, its louvre and a sparse, fixed pattern of lit rooms."""
    z, h = FLOORS[i], FLOORS[i+1]-FLOORS[i]
    if spandrel and w.model.detail:
        w.panel(s, z, width, .8, SLATE, out)
    w.panel(s, z+.8, width, h-1.0, BLACK, out)
    lit = (i*7+seed*5+i*seed*3) % 11 in (2, 6)
    w.panel(s, z+1.13, width-.16, h-1.42, ROOMS[(i+seed) % 3] if lit else PANE, out+.03)
    if w.model.detail and width > 1:
        n = 3 if width > 1.5 else 2
        for j in range(1, n):
            w.panel(s+width*(j/n-.5), z+1.13, .1, h-1.42, BLACK, out+.055)
        w.panel(s, z+1.13+(h-1.42)*.5, width-.16, .06, BLACK, out+.055)


def slit(w, s, low, high):
    for i in range(low, high):
        w.panel(s, FLOORS[i]+.55, .55, 1.85, BLACK, .05)


def parapet(m, ring, z, height, sides):
    """A brick upstand flush with the wall below, on the open sides only."""
    for i, w in enumerate(m.walls(ring)):
        if i in sides:
            w.box(w.length/2, z, w.length, .28, height, RED, -.14, COPING)


def street(m):
    """Seven recessed window bays between projecting brick piers."""
    face = W+REVEAL
    w = m.wall((face, N), (face, S))
    tops = [HIGH, HIGH, MID, LOW, LOW, LOW, LOW]
    cuts = [0]+[(a[0]+a[1]/2+b[0]-b[1]/2)/2 for a, b in zip(BAYS, BAYS[1:])]+[N-S]
    cuts[2:4] = [N-STEP2, N-STEP1]
    for k, (s, width) in enumerate(BAYS):
        top = tops[k]
        a, b = cuts[k], cuts[k+1]
        left, right = s-width/2, s+width/2
        head = top-.42
        for u, v, inner in ((a, left, left), (right, b, right)):
            w.panel((u+v)/2, SHOP, v-u, head-SHOP, RED, REVEAL)
            q = [w.pt(inner, SHOP, 0), w.pt(inner, SHOP, REVEAL), w.pt(inner, head, REVEAL), w.pt(inner, head, 0)]
            m.quad(*(q if inner == right else q[::-1]), RED)
        w.panel((a+b)/2, head, b-a, top+1.05-head, RED, REVEAL)
        m.quad(w.pt(left, head, REVEAL), w.pt(left, head, 0), w.pt(right, head, 0), w.pt(right, head, REVEAL), RED)
        for i in range(sum(z < top-.1 for z in FLOORS)):
            opening(w, s, i, width, k)
        if m.detail:
            # Vertical movement joints and the short stubs above the terrace wall.
            if k:
                w.panel(a, SHOP, .07, min(top, tops[k-1])-SHOP, "8d4532", REVEAL+.03)
                w.box(a, top+1.05, .42, .34, .45, RED, REVEAL-.17, COPING)
            for i in range(1, 14):
                if FLOORS[i] < top:
                    for u, v in ((a, left), (right, b)):
                        w.panel((u+v)/2, FLOORS[i]+.02, v-u, .06, "9b4e39", REVEAL+.02)
    shop(m, w)


def shop(m, w):
    """Black shopfront, a few warm rooms and a shallow entrance canopy."""
    w.panel(w.length/2, -3, w.length, SHOP+3, BLACK, REVEAL)
    for k in range(8):
        step = (w.length-.8)/8
        s = .4+step*(k+.5)
        w.panel(s, .35, step-.38, 2.75, warm("8f7a60") if k in (1, 4, 5) else PANE, REVEAL+.04)
        if m.detail:
            w.panel(s, .35, .08, 2.75, BLACK, REVEAL+.07)
            w.panel(s, 2.5, step-.38, .08, BLACK, REVEAL+.07)
    w.box(4.4, 3.35, 5.8, 1.1, .22, metal("555b5c"), REVEAL+.55)
    w.panel(w.length/2, SHOP-.14, w.length, .14, "80868a", REVEAL+.05)


def forward(m):
    """The street volume and its three terraces."""
    f = W+REVEAL
    m.quad((f, N, SHOP), (f, S, SHOP), (f, S, LOW), (f, N, LOW), SLATE)
    m.quad((f, N, LOW), (f, STEP1, LOW), (f, STEP1, MID), (f, N, MID), SLATE)
    m.quad((f, N, MID), (f, STEP2, MID), (f, STEP2, HIGH), (f, N, HIGH), SLATE)
    south = m.wall((W, S), (T, S))
    south.panel(south.length/2, -3, south.length, LOW+4.05, RED, 0)
    slit(south, 2.9, 2, 11)
    north = m.wall((T, N), (W, N))
    north.panel(north.length/2, -3, north.length, HIGH+4.05, RED, 0)
    for y0, y1, z, up in ((S, STEP1, LOW, MID), (STEP1, STEP2, MID, HIGH), (STEP2, N, HIGH, None)):
        m.cap([(W+.28, y0), (T, y0), (T, y1), (W+.28, y1)], z, DECK)
        # Inside face and coping of the street parapet.
        m.quad((W+.28, y0, z), (W+.28, y1, z), (W+.28, y1, z+1.05), (W+.28, y0, z+1.05), RED)
        m.quad((W, y0, z+1.05), (W+.28, y0, z+1.05), (W+.28, y1, z+1.05), (W, y1, z+1.05), COPING)
        if up:
            m.wall((W, y1), (T, y1)).panel((T-W)/2, z, T-W, up-z+1.05, RED, 0)
        if m.detail:
            m.box(-9.2, (y0+y1)/2, z, .7, (y1-y0)*.5, .6, "5a5d57", top="71805a", bottom=False)
    m.box((W+T)/2+.14, S+.14, LOW, T-W-.28, .28, 1.05, RED, top=COPING, bottom=False)
    m.box((W+T)/2+.14, N-.14, HIGH, T-W-.28, .28, 1.05, RED, top=COPING, bottom=False)
    for y, z in ((STEP1, MID), (STEP2, HIGH)):
        m.quad((W, y, z+1.05), (T, y, z+1.05), (T, y+.28, z+1.05), (W, y+.28, z+1.05), COPING)
        m.quad((T, y+.28, z), (W+.28, y+.28, z), (W+.28, y+.28, z+1.05), (T, y+.28, z+1.05), RED)


def tower(m):
    main = [(T, S), (X, S), (X, N), (T, N)]
    m.prism(main, -3, TOP, RED, DECK)
    parapet(m, main, TOP, 1.25, (0, 1, 2, 3))
    west = m.wall((T, N), (T, S))
    for k, (s, width, first) in enumerate(((2.3, 1.7, 14), (6.0, 2.2, 14), (8.8, .85, 12),
                                          (11.8, 1.3, 11), (16.1, 3.0, 11), (22.3, 1.7, 11))):
        for i in range(first, 20):
            opening(west, s, i, width, k+3, spandrel=True)
    south = m.wall((T, S), (X, S))
    slit(south, 6.9, 2, 20)
    east = m.wall((X, S), (X, Y))
    for k, s in enumerate((2.0, 5.4, 8.8, 12.1)):
        for i in range(20):
            opening(east, s, i, 2.1, k+8, spandrel=True)
    # The rear wing reaches one level above the main deck.
    wing = [(2.2, Y), (X2, Y), (X2, N), (2.2, N)]
    m.prism([(X, Y), (X2, Y), (X2, N), (X, N)], -3, TOP, RED, cap=False)
    m.prism(wing, TOP, PLANT, RED, "b5b5ae")
    parapet(m, wing, PLANT, 1.2, (0, 1, 2, 3))
    m.box((X+X2)/2, 1.35, -3, X2-X, 1.1, MID+3, RED, top=DECK, bottom=False)
    rear = m.wall((X2, Y), (X2, N))
    for k, s in enumerate((2.0, 5.2, 8.4)):
        for i in range(20):
            opening(rear, s, i, 1.9, k+13, spandrel=True)
    # Stair and lift houses, then the long cooling units on the wing.
    m.box(-2.45, 7.0, TOP, 4.9, 6.9, 10.2, RED, top="d4d0c5", bottom=False)
    m.box(1.1, 7.1, TOP, 2.2, 7.1, 6.85, RED, top="c7c2b7", bottom=False)
    for x, y, w, d, h in ((4.2, 7.0, 1.3, 5.6, 1.5), (6.6, 8.3, 1.5, 3.4, 1.9)):
        m.box(x, y, PLANT, w, d, h, metal("9aa19f"), top="c9ccc7", bottom=False)
    if m.detail:
        m.box(6.6, 4.4, PLANT, 1.3, 1.6, 1.1, metal("7e8685"), bottom=False)
        for y in (7.2, 9.4):
            m.column(6.6, y, PLANT+1.9, .5, .16, "4a5254", 10)
        # Shared deck: planted boxes at the edge, tables and a small shelter.
        for x, y, w, d in ((-7.5, -8.4, .7, 4.8), (-7.5, -1.6, .7, 4.4), (4.0, -8.6, .7, 4.2),
                           (4.0, -2.4, .7, 3.8), (-1.8, -11.5, 6.6, .7)):
            m.box(x, y, TOP, w, d, .65, "6b675f", top="6f8059", bottom=False)
        for x, y, w, d in ((-4.8, -6.6, 1.1, 2.0), (.8, -7.6, 2.0, 1.1), (-1.6, -3.0, 1.9, 1.1), (-5.0, 1.0, 1.1, 1.9)):
            m.box(x, y, TOP, w, d, .45, "6f665b", bottom=False)


def rear_yard(m):
    """Single storey retail across the back of the lot with private terraces."""
    z = 3.05
    ring = [(X, S), (E, S), (E, N), (X2, N), (X2, .8), (X, .8)]
    m.cap(ring, z, DECK)
    for w in m.walls(ring)[:3]:
        w.panel(w.length/2, -3, w.length, z+3, RED, 0)
        w.box(w.length/2, z, w.length, .24, 1.0, RED, -.12, COPING)
    m.box((X+E)/2, -4.6, z, E-X-.3, .24, 1.5, RED, top=COPING, bottom=False)
    m.box((X2+E)/2, .8, z, E-X2-.3, .24, 1.5, RED, top=COPING, bottom=False)
    m.quad((9.6, 2, z+.06), (12.6, 2, z+.06), (12.6, 10.6, z+.06), (9.6, 10.6, z+.06), turf("77925a"))


def build(m):
    street(m)
    forward(m)
    tower(m)
    rear_yard(m)
