"""235 East 42nd Street, Manhattan, as it stood before the 2024 conversion.

Local south faces 42nd Street, east faces Second Avenue. Survey roof tiers sit
on a small grid of cells. Facades are the height differences between cells.
"""
from art import glass, metal, window

PLACE = dict(name="235 East 42nd Street", at=[-73.97256, 40.7504], angle=-28.9,
             group="attraction", view=[4, -4, 56, 17.2, 58, -10], detail=70,
             replace=[[(-22, -22), (30, -22), (30, 0), (15, 0), (15, 26), (-22, 26)]])

X = [-26.05, -19.05, -15, -2.6, 6.9, 19.45, 28.1, 34.5, 41.75]
Y = [-26.3, -19.35, -11, 3.9, 12.15, 14.7, 17.55, 20.6, 24.6, 27.5, 31.3, 34.45]
SCREEN, CORE = 124.7, 123.9
# Roof heights from the city survey. Rows run south to north, None is a neighbor.
TIERS = [
    [41.1]*8,
    [41.1, 57.8, 57.8, 57.8, 57.8, 57.8, 57.8, 41.1],
    [41.1, 76.1, SCREEN, SCREEN, SCREEN, SCREEN, 57.8, 41.1],
    [41.1, 76.1, 76.1, CORE, CORE] + [None]*3,
    [41.1, 65.8, 65.8, CORE, CORE] + [None]*3,
    [41.1, 65.8, 65.8, 65.8, 65.8] + [None]*3,
    [41.1, 58.7, 58.7, 58.7, 58.7] + [None]*3,
    [41.1, 48.2, 48.2, 48.2, 52.7] + [None]*3,
    [41.1, 41.1, 41.1, 41.1, 45.6] + [None]*3,
    [31.3, 31.3, 31.3, 31.3, 40.8] + [None]*3,
    [23.6, 23.6, 23.6, 23.6, 31.3] + [None]*3,
]
DECK = {SCREEN: 118.6, CORE: 122.4}   # Floors inside the open crown

FLOOR, STOREY, LOBBY = 6.4, 3.855, 6.4
CROWN = 118.2
GLASS = glass("4d626e")
PANES = [glass(c) for c in ("748791", "3a4b56", "8fa0a7", "5e7682", "a5aeab")]
ROOM = [window("c9c2ac"), window("a9aea8")]
SPANDREL = "454648"
ALUMINUM = metal("a7afb2")
GRANITE = "3d3835"
STEEL = metal("a49f94")
MARBLE = "ddd9ce"
PARTY = "76695d"
GRAVEL = "a89e90"


def scatter(*key):
    """A repeatable 0 to 100 value, so rooms never line up in rows."""
    h = 2166136261
    for k in key:
        h = ((h ^ k)*16777619) & 0xffffffff
        h ^= h >> 15
    return (h*2654435761 & 0xffffffff) % 10007 % 101


def height(i, j):
    if 0 <= j < len(TIERS) and 0 <= i < 8:
        return TIERS[j][i] or 0
    return 0


def runs():
    """Collect each straight elevation once, with its lower edge in steps."""
    for side in "SENW":
        across = side in "SN"
        for line in range(11 if across else 8):
            run = []
            for k in range(8 if across else 11):
                i, j = (k, line) if across else (line, k)
                di, dj = dict(S=(0, -1), N=(0, 1), E=(1, 0), W=(-1, 0))[side]
                hi, lo = height(i, j), height(i+di, j+dj)
                grid = X if across else Y
                if hi > lo+1:  # The core opens onto the tower deck
                    if run and run[-1][3] != hi:
                        yield side, line, run
                        run = []
                    run.append((grid[k], grid[k+1], lo, hi))
                elif run:
                    yield side, line, run
                    run = []
            if run:
                yield side, line, run


def elevation(m, side, line, run, seed):
    a, b, top = run[0][0], run[-1][1], run[0][3]
    at = dict(S=Y, N=Y[1:], W=X, E=X[1:])[side][line]
    p, q = {"S": ((a, at), (b, at)), "N": ((b, at), (a, at)),
            "E": ((at, a), (at, b)), "W": ((at, b), (at, a))}[side]
    wall = m.wall(p, q)
    flip = side in "NW"
    parts = sorted(((b-v, b-u) if flip else (u-a, v-a)) + (lo,) for u, v, lo, _ in run)

    def base(s):
        return next(lo for u, v, lo in parts if s <= v+.001)

    party = (side == "W" and line == 0) or \
            (side == "E" and line == 4) or \
            (side == "N" and line == 2 and top < 100)
    if party:
        # Lot-line walls. Glass starts only above the stepped brick neighbor.
        for u, v, lo in parts:
            wall.panel((u+v)/2, lo, v-u, (min(top, 83) if top > 100 else top)-lo, PARTY, 0)
        if top < 100:
            wall.box(wall.length/2, top-.15, wall.length, .3, .4, ALUMINUM)
            return
        parts = [(u, v, 83) for u, v, _ in parts]
    elif side == "N" and line == 2:
        parts = [(u, v, 83 if lo < 60 else lo) for u, v, lo in parts]
    wall.box(wall.length/2, top-.15, wall.length, .3, .4, ALUMINUM)

    crown = top > 100
    limit = CROWN if crown else top
    parts = [(u, v, max(lo, LOBBY)) for u, v, lo in parts]
    for u, v, lo in parts:
        wall.panel((u+v)/2, lo, v-u, limit-lo, GLASS, 0)
        if crown:
            wall.panel((u+v)/2, limit, v-u, top-limit, "3a3f44", 0)

    n = max(1, round(wall.length/2.94))
    pitch = wall.length/n
    # Spandrels and aluminum sills follow every storey.
    floors = [FLOOR+i*STOREY for i in range(29)]
    for f, z in enumerate(floors):
        if z > limit-1:
            break
        for u, v, lo in parts:
            if z < lo-.2:
                continue
            mid, w = (u+v)/2, v-u
            wall.panel(mid, z, w, 1.42, SPANDREL, .14)
            if m.detail:
                wall.panel(mid, z+1.42, w, .13, ALUMINUM, .2)
                wall.panel(mid, z-.06, w, .12, ALUMINUM, .2)
        for i in range(n):
            s = (i+.5)*pitch
            if z < base(s)-.2 or z+3.7 > limit+.3:
                continue
            for half in (0, 1):
                key = scatter(i*2+half, f, seed)
                lit = key < 11
                if lit or (m.detail and key > 62):
                    wall.panel(s+(half-.5)*pitch*.48, z+1.5, pitch*.42, 2.2,
                               ROOM[key % 2] if lit else PANES[key % 5], .07)
    if top < 100 and m.detail:
        wall.panel(wall.length/2, top-.75, wall.length, .6, SPANDREL, .14)
    for i in range(n+1):
        s = min(max(i*pitch, .09), wall.length-.09)
        lo = max(base(s), min(base(max(0, s-.2)), base(min(s+.2, wall.length))))
        if m.detail:
            wall.box(s, lo, .17, .34, top-lo, ALUMINUM, .15)
            if i < n:
                mid = (i+.5)*pitch
                low = base(mid)
                wall.panel(mid, low, .11, limit-low, ALUMINUM, .105)
        else:
            wall.panel(s, lo, .2, top-lo, ALUMINUM, .24)


def roofs(m):
    for j, row in enumerate(TIERS):
        i = 0
        while i < 8:
            h, k = row[i], i
            while i < 8 and row[i] == h:
                i += 1
            if h:
                z = DECK.get(h, h)
                m.quad((X[k], Y[j], z), (X[i], Y[j], z), (X[i], Y[j+1], z),
                       (X[k], Y[j+1], z), "736e67" if h > 100 else GRAVEL)


def street(m):
    south, east, west, north = Y[0], X[-1], X[0], Y[-1]
    # Main lobby near the middle of 42nd Street, set back behind steel piers.
    c, half, deep = 7.8, 16.6, 2.2
    for u, v in ((west, c-half), (c+half, east)):
        m.wall((u, south), (v, south)).panel((v-u)/2, -1, v-u, 5.5, glass("29333a"), 0)
    m.quad((c-half, south+deep, -1), (c+half, south+deep, -1),
           (c+half, south+deep, 4.5), (c-half, south+deep, 4.5), glass("33414a"))
    m.quad((c-half, south+deep, 4.5), (c+half, south+deep, 4.5),
           (c+half, south, 4.5), (c-half, south, 4.5), "8d877c")
    for s in (-1, 1):
        x = c+s*half
        wall = m.wall((x, south), (x, south+deep)) if s < 0 else m.wall((x, south+deep), (x, south))
        wall.panel(deep/2, -1, deep, 5.5, MARBLE, 0)
        m.box(c+s*14.3, south+1.15, -1, 4.1, 1.5, 5.5, MARBLE, top=False, bottom=False)
    for x in (-12.1, -4.05, 4.05, 12.1):
        m.box(c+x, south+.45, -1, .95, .9, 5.5, STEEL, top=False, bottom=False)
    lobby = m.wall((c-half, south+deep), (c+half, south+deep))
    for i in (3, 4, 6, 8, 10, 11):
        lobby.panel(half+(i-7.5)*2.02, .15, 1.75, 2.3, window("87908f"), .08)

    avenue = m.wall((east, south), (east, Y[3]))
    avenue.panel(avenue.length/2, -1, avenue.length, 5.5, glass("29333a"), 0)
    rear = m.wall((X[5], north), (west, north))
    rear.panel(rear.length/2, -1, rear.length, 5.5, "4a4744", 0)
    # Dark granite fascia between the shops and the curtain wall. No lettering.
    front = m.wall((west, south), (east, south))
    for wall in (front, avenue, rear):
        wall.box(wall.length/2, 4.5, wall.length, .3, 1.9, GRANITE, .02)
        wall.box(wall.length/2, 6.32, wall.length, .42, .16, ALUMINUM, .06)
    for wall, bays in ((front, 8), (avenue, 4), (rear, 6)):
        for i in range(bays+1):
            s = min(max(wall.length*i/bays, .4), wall.length-.4)
            if wall is front and abs(west+s-c) < half:
                continue
            wall.box(s, -1, .8, .3, 5.5, STEEL if wall is not rear else GRANITE, .05, False)
    for i, tint in ((0, "69706f"), (1, "69706f"), (3, "343c40"), (4, "343c40")):
        rear.panel(rear.length*(i+.5)/6, .1, 5, 3.9, tint, .08)
    for wall, spots in ((front, (3.6, 58.5, 64)), (avenue, (3.8, 18.9, 26.4))):
        for s in spots:
            wall.panel(s, .5, 1.9, 2.4, window("7d878a"), .08)
    if not m.detail:
        return
    for i in range(-6, 7):
        if i % 3:
            m.box(c+i*2.02, south+deep-.2, 0, .09, .12, 4.5, ALUMINUM, top=False, bottom=False)
    m.box(c, south+deep-.22, 2.55, 24.6, .14, .12, ALUMINUM)
    for wall, bays in ((front, 24), (avenue, 12)):
        for i in range(bays):
            s = wall.length*(i+.5)/bays
            if wall is front and abs(west+s-c) < half+.5:
                continue
            wall.box(s, 0, .09, .12, 4.5, ALUMINUM, .09, False)
    for wall in (rear,):
        for i in (0, 1):
            for z in (1, 1.9, 2.8):
                wall.panel(wall.length*(i+.5)/6, z, 5, .09, "505655", .14)
    for x in (-9.5, 25):
        m.beam((x, south-.2, 6), (x, south-3.9, 9.3), .07, ALUMINUM, 5)
    for x in (-8, 0, 8):
        m.light(c+x, south+.4, 4.2, 6, "ffd09a")


def crown(m):
    """Screen walls around the plant, with the cooling towers left visible."""
    lo, mid = DECK[SCREEN], DECK[CORE]
    x0, x1, x2, x3 = X[2], X[3], X[5], X[6]
    s, n, back = Y[2], Y[3], Y[5]
    t, inner = .3, "565a5b"
    # Inner faces. The outer curtain wall is drawn with the elevations.
    for a, b, z, top in [((x3-t, s+t), (x0+t, s+t), lo, SCREEN),
                         ((x0+t, s+t), (x0+t, n-t), lo, SCREEN),
                         ((x0+t, n-t), (x1, n-t), lo, SCREEN),
                         ((x2, n-t), (x3-t, n-t), lo, SCREEN),
                         ((x3-t, n-t), (x3-t, s+t), lo, SCREEN),
                         ((x1, n), (x2, n), lo, mid),
                         ((x1+t, n), (x1+t, back-t), mid, CORE),
                         ((x1+t, back-t), (x2-t, back-t), mid, CORE),
                         ((x2-t, back-t), (x2-t, n), mid, CORE)]:
        w = m.wall(a, b)
        w.panel(w.length/2, z, w.length, top-z, inner, 0)
    # A six-cell cooling tower and a smaller one, placed by the city survey.
    m.box(.4, -5.7, lo+.7, 22.2, 5.9, 4.1, "aaa698", top="bdb9ab", bottom=False)
    m.box(24, -8.1, lo+.5, 4.6, 3.4, 3.1, "b5b2a7", bottom=False)
    fans = [(-8.9+i*3.72, -5.7, lo+4.8, 1.55) for i in range(6)] + [(24, -8.1, lo+3.6, 1.2)]
    for x, y, z, r in fans:
        m.column(x, y, z, r, .3, "8b8b85", 12 if m.detail else 8, cap="2f3538")
        if m.detail:
            for k in range(3):
                w = r*.92
                dx, dy = [(1, 0), (.5, .866), (-.5, .866)][k]
                m.beam((x-dx*w, y-dy*w, z+.36), (x+dx*w, y+dy*w, z+.36), .1, "9da19e", 4)
            m.column(x, y, z+.3, .28, .22, "b0b2ad", 8)
    # Pale air handlers and ducts on the raised core.
    m.box(3.2, 11.3, mid, 7.6, 2.6, 1.9, "d8d4c8", bottom=False)
    m.box(12, 10.3, mid, 8.2, 3.6, 1.6, "e0ddd2", bottom=False)
    m.box(23.8, -1.4, lo, 4.8, 4.8, 3.4, "8a7768", bottom=False)
    if m.detail:
        m.box(8, 10.9, mid+.2, 2.6, 1.3, 1, "a9aaa4", bottom=False)
        m.box(6, 6.3, mid, 1.9, 1.5, 1.2, "9a9b95", bottom=False)
        for x in (13.5, 16.5, 19.5):
            m.beam((x, -10.4, lo+3.7), (x, 3.4, lo+3.7), .13, "5a4b42", 4)
        for y in (-9, -3, 2.5):
            m.beam((12.6, y, lo+3.9), (20.6, y, lo+3.9), .13, "5a4b42", 4)
        m.beam((14, -9, lo+4.2), (20, 2.6, lo+4.2), .2, "77695e", 4)
    for x, y in ((x0+.5, s+.5), (x3-.5, s+.5)):
        m.beam((x, y, SCREEN), (x, y, SCREEN+2), .05, "33383a", 4)


def terraces(m):
    """Coping rails and small vents on the two 42nd Street setbacks."""
    if not m.detail:
        return
    for z, inset, path in (
            (41.1, 0, [(-25.5, 10), (-25.5, -25.8), (41.2, -25.8), (41.2, 3.4)]),
            (57.8, 0, [(-18.5, -11.5), (-18.5, -18.8), (34, -18.8), (34, 3.4)])):
        m.rail([(*p, z+1.05) for p in path], .035, ALUMINUM, 4)
        for (a, b), (c, d) in zip(path, path[1:]):
            n = max(2, round((abs(c-a)+abs(d-b))/5))
            for i in range(n):
                x, y = a+(c-a)*i/n, b+(d-b)*i/n
                m.beam((x, y, z), (x, y, z+1.05), .03, ALUMINUM, 4)
    for x, y, z in ((-22.5, -8, 41.1), (-22.6, 17, 41.1), (-10, -14.5, 57.8),
                    (20, -13.2, 57.8), (31.5, -5, 57.8), (38.2, -10, 41.1),
                    (-16, 9, 76.1), (2, 19, 58.7)):
        m.box(x, y, z, .9, .7, .55, "c7c2b5", bottom=False)


def build(m):
    for seed, (side, line, run) in enumerate(runs()):
        elevation(m, side, line, run, seed)
    roofs(m)
    street(m)
    crown(m)
    terraces(m)
