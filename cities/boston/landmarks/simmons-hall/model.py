"""Simmons Hall, 229 Vassar Street. A perforated aluminium wall 116 bays long.

One 40 in bay is the module for everything: three to a storey, 31 to the
parapet. The 2021 laser survey fixes the envelope, the two roof terraces and
the rooftop plant. Openings are counted in bays from the street.
"""
from random import Random
from art import (glass, window, warm, pavers, rectangle, clear_glass)

P = 1.0167                       # facade bay, both ways
N, D = 116, 16                   # bays along the street and through the block
BAR = .2                         # half the metal between two windows
DEEP = .43                       # window reveal
HALF, BACK = N*P/2, D*P/2

PLACE = dict(name="Simmons Hall", at=[-71.10152016, 42.35710848], angle=33.6,
             group="building", order=60, view=[0, 0, 13, 18.15, 62, -2], detail=70,
             replace=[[-1, 0, 119, 17.4]], anchor=[0, 0, 33])

SKIN = "cdcec9"
PALE, DULL = "d8dad9", "a9b0b3"
PANE = glass("36434e")
SKY = "93a3af"                   # open top row of the parapet
SOFFIT = "5d6468"
GREY, TAN, SAGE, ROSE = "858d93", "a39585", "868f8b", "b09a94"
RED, ORANGE, GOLD, BLUE, TEAL = "cf3529", "e2702c", "e9bf2f", "35568c", "4f8f86"
DECK, STONE, DUCT = "5b6063", "c5beb2", "cfd3d2"
LAMPLIGHT = ("ffd9a0", "ffe6bf", "f6c88a", "ffdfae")


def X(c): return c*P-HALF
def Y(k): return k*P-BACK


def top(c):
    return 22 if 27 <= c < 42 else 19 if 74 <= c < 84 else 31


# Openings as (first bay, last bay, first row, last row).
SOUTH = [(0, 9, 10, 18), (0, 2, 0, 5), (19, 37, 0, 7), (49, 61, 0, 6), (68, 80, 0, 11),
         (49, 55, 18, 26), (97, N, 16, 24), (112, N, 0, 5)]
NORTH = [(0, 7, 16, 24), (108, N, 14, 21), (68, 80, 2, 11)]
WEST = [(0, 4, 10, 18), (0, 6, 0, 5), (13, D, 16, 24)]
EAST = [(0, 4, 16, 24), (0, 6, 0, 5), (13, D, 14, 21)]

# Broad colour fields: bays, rows, chance, tints.
FIELDS = {
    "south": [(0, 7, 18, 31, .75, (GOLD, ORANGE, RED)), (28, 44, 7, 19, .62, (RED, RED, GOLD)),
              (44, 68, 6, 14, .5, (RED, GOLD, ORANGE)), (43, 57, 24, 30, .3, (GOLD, BLUE)),
              (74, 90, 8, 18, .4, (GOLD, TEAL, RED)), (94, N, 0, 16, .8, (RED, ORANGE, GOLD, RED)),
              (96, N, 24, 31, .7, (GOLD, GOLD, ORANGE)), (0, N, 0, 31, .1, (BLUE, TEAL, GOLD))],
    "west": [(0, D, 17, 31, .68, (GOLD, RED, ORANGE)), (0, D, 0, 17, .5, (TEAL, GOLD, TEAL))],
    "east": [(0, D, 0, 16, .42, (RED, RED, TEAL)), (0, D, 16, 31, .25, (RED, GOLD, BLUE))],
    "north": [(0, N, 0, 31, .2, (BLUE, TEAL, GOLD, RED))],
}


def runs(values):
    """Consecutive equal, truthy values as (value, start, end)."""
    start = 0
    for i in range(1, len(values)+1):
        if i == len(values) or values[i] != values[start]:
            if values[start]:
                yield values[start], start, i
            start = i


def sponge(m, wall, n, crest, holes, name):
    """A true lattice in front of recessed glass, cut by the large openings."""
    rng = Random("simmons "+name)

    def here(c, r):
        return (0 <= c < n and 0 <= r < crest(c) and
                not any(a <= c < b and u <= r < v for a, b, u, v in holes))

    def face(a, b, u, v, tint, out=0):
        m.quad(wall.pt(a, u, out), wall.pt(b, u, out), wall.pt(b, v, out), wall.pt(a, v, out), tint)

    back = -DEEP if m.detail else -.12
    # Glass follows each row of the building, merged where rows repeat.
    spans = [tuple((a, b) for _, a, b in runs([here(c, r) for c in range(n)])) for r in range(31)]
    crowns = [tuple((a, b) for _, a, b in runs([here(c, r) and crest(c) == r+1 for c in range(n)]))
              for r in range(31)]
    for row, u, v in runs(spans):
        for a, b in row:
            face(a*P, b*P, u*P, v*P, PANE, back)
    for r, row in enumerate(crowns):
        for a, b in row:
            face(a*P, b*P, r*P+BAR, (r+1)*P-BAR, SKY, back+.02)
    # Upright and level metal, each with its returns up close.
    for i in range(n+1):
        for (lo, hi), u, v in runs([(here(i-1, r), here(i, r)) if here(i-1, r) or here(i, r) else 0
                                    for r in range(31)]):
            a, b = i*P-BAR*lo, i*P+BAR*hi
            face(a, b, u*P, v*P, SKIN)
            if m.detail:
                if lo: m.quad(wall.pt(a, u*P, back), wall.pt(a, u*P), wall.pt(a, v*P), wall.pt(a, v*P, back), SKIN)
                if hi: m.quad(wall.pt(b, u*P), wall.pt(b, u*P, back), wall.pt(b, v*P, back), wall.pt(b, v*P), SKIN)
    for r in range(32):
        for (lo, hi), a, b in runs([(here(c, r-1), here(c, r)) if here(c, r-1) or here(c, r) else 0
                                    for c in range(n)]):
            u, v = r*P-BAR*lo, r*P+BAR*hi
            face(a*P, b*P, u, v, SKIN)
            if m.detail:
                if lo: m.quad(wall.pt(a*P, u, back), wall.pt(b*P, u, back), wall.pt(b*P, u), wall.pt(a*P, u), SKIN)
                if hi: m.quad(wall.pt(a*P, v), wall.pt(b*P, v), wall.pt(b*P, v, back), wall.pt(a*P, v, back), SKIN)
    # Rooms are three bays by three. The same ones are occupied at any distance.
    for r in range(0, 30, 3):
        for c in range(n % 3 // 2, n-2, 3):
            use, pick, shade = rng.random(), rng.random(), rng.random()
            if not all(here(c+i, r+j) and crest(c+i) > r+j+1 for i in range(3) for j in range(3)):
                continue
            if use < .17:
                face(c*P, (c+3)*P, r*P, (r+3)*P, window(LAMPLIGHT[int(shade*4)]), back+.03)
            elif use < .36 and m.detail:
                face(c*P, (c+3)*P, r*P, (r+3)*P, glass("73828b"), back+.03)
            for a, b, u, v, chance, tints in FIELDS[name]:
                if a <= c+1 < b and u <= r+1 < v:
                    if pick < chance:
                        jambs(m, wall, c, r, tints[int(shade*len(tints))], back)
                    break
    # Solid panels drift across the wall in short diagonals.
    for _ in range(n*31//62):
        c, r, turn = rng.randrange(n), rng.randrange(1, 29), rng.choice((-1, 1))
        for j in range(rng.choice((1, 2, 2, 3))):
            if m.detail or j == 0:
                a, b = c+j*turn, r+j
                if here(a, b) and crest(a) > b+1:
                    face(a*P+.02, (a+1)*P-.02, b*P+.02, (b+1)*P-.02, (PALE, DULL)[(a+b) % 2], .012)


def jambs(m, wall, c, r, tint, back):
    u, v = r*P, (r+3)*P
    if not m.detail:
        # From afar only a sliver of each painted reveal survives.
        for i in range(3):
            a = (c+i)*P+BAR
            m.quad(wall.pt(a, u, -.08), wall.pt(a+.2, u, -.08), wall.pt(a+.2, v, -.08), wall.pt(a, v, -.08), tint)
        return
    for i in range(3):
        a, b = (c+i)*P+BAR+.012, (c+i+1)*P-BAR-.012
        m.quad(wall.pt(a, u, -.02), wall.pt(a, u, back), wall.pt(a, v, back), wall.pt(a, v, -.02), tint)
        m.quad(wall.pt(b, u, back), wall.pt(b, u, -.02), wall.pt(b, v, -.02), wall.pt(b, v, back), tint)


def hollow(m, x0, x1, y0, y1, r0, r1, tint, sides):
    """Lining of an opening. `sides` names the walls that close it."""
    a, b, z, h = X(x0), X(x1), r0*P, r1*P
    c, d = y0, y1
    if "n" in sides: m.quad((a, d, z), (b, d, z), (b, d, h), (a, d, h), tint)
    if "s" in sides: m.quad((b, c, z), (a, c, z), (a, c, h), (b, c, h), tint)
    if "w" in sides: m.quad((a, c, z), (a, d, z), (a, d, h), (a, c, h), tint)
    if "e" in sides: m.quad((b, d, z), (b, c, z), (b, c, h), (b, d, h), tint)
    m.quad((a, d, h), (b, d, h), (b, c, h), (a, c, h), SOFFIT)
    if r0: m.quad((a, c, z), (b, c, z), (b, d, z), (a, d, z), "8b9091")


def punched(m, wall, spots, frame=SKIN):
    """Loose square windows on the smooth metal walls."""
    for i, (s, z, w) in enumerate(spots):
        wall.panel(s, z, w, w, window("c8c2b0") if i % 4 == 1 else glass("6d8796"), .05)
        if m.detail:
            wall.panel(s, z-.12, w+.24, .12, frame, .06)


def blob(m, wall, points, lamp=False):
    """The free-form lounge windows, drawn as (bay, row) corners."""
    q = [wall.pt(c*P, r*P, .035) for c, r in points]
    for i in range(1, len(q)-1):
        m.tri(q[0], q[i], q[i+1], window("c9bfa6") if lamp else glass("3f6078"))
    if m.detail:
        for a, b in zip(q, q[1:]+q[:1]):
            m.beam(a, b, .09, DULL, 4)
        lo, hi = min(r for _, r in points), max(r for _, r in points)
        mid = sum(c for c, _ in points)/len(points)
        m.beam(wall.pt(mid*P, (lo+.4)*P, .06), wall.pt(mid*P, (hi-.4)*P, .06), .05, DULL, 4)


def storefront(m, c0, c1, rows, canopy):
    """Street-level glass under a green awning, with mesh panels above."""
    y, a, b = -BACK+.9, X(c0), X(c1)
    hollow(m, c0, c1, -BACK, y, 0, rows, "a9b1b4", "nwe")
    w = m.wall((a, y), (b, y))
    n = round((c1-c0)/2)
    for i in range(n):
        s = w.length*(i+.5)/n
        w.panel(s, .25, w.length/n-.14, canopy-.5, window("cdbb98") if i % 3 == 1 else glass("40535a"), .04)
        if m.detail and rows*P-canopy > 1:
            w.panel(s, canopy+.45, w.length/n-.1, rows*P-canopy-.7, "b3bbbd", .05)
    leaf = clear_glass("8fc1ab")
    m.quad((a, -BACK-2.1, canopy-.55), (b, -BACK-2.1, canopy-.55), (b, y, canopy+.25), (a, y, canopy+.25), leaf)
    m.beam((a, -BACK-2.1, canopy-.55), (b, -BACK-2.1, canopy-.55), .07, "5f8c7c", 4)
    if m.detail:
        for i in range(n+1):
            x = a+(b-a)*i/n
            m.beam((x, -BACK-2.1, canopy-.52), (x, y, canopy+.28), .045, "5f8c7c", 4)


def openings(m):
    south, north = -BACK, BACK
    deep = Y(4)
    hollow(m, 0, 9, south, deep, 10, 18, GREY, "ne")
    hollow(m, 97, N, south, deep, 16, 24, ROSE, "nw")
    punched(m, m.wall((X(0), deep), (X(9), deep)), [(2.6, 15.6, 1.4), (6.4, 14.2, 1.1), (7.3, 11.1, 1.2)])
    punched(m, m.wall((X(97), deep), (X(N), deep)),
            [(3.2, 17.7, 1.3), (5.1, 21.5, 1.1), (7.8, 18, 1.8), (8, 21.6, 1.2), (12.8, 18.4, 1.3), (15.4, 21.2, 1.1)])
    hollow(m, 49, 55, south, south+1.5, 18, 26, ROSE, "nwe")
    punched(m, m.wall((X(49), south+1.5), (X(55), south+1.5)), [(1.5, 24, 1.6), (4.4, 22.3, 1.1), (1.7, 19.3, 1.1), (4, 19, 1.1)])
    hollow(m, 0, 7, Y(13), north, 16, 24, GREY, "se")
    hollow(m, 108, N, Y(13), north, 14, 21, ROSE, "sw")
    # Corner entries.
    hollow(m, 0, 2, south, Y(6), 0, 5, "7d8488", "ne")
    hollow(m, 112, N, south, Y(6), 0, 5, "9aa1a4", "nw")
    w = m.wall((X(112), Y(6)), (X(N), Y(6)))
    w.panel(1.15, .1, 1.6, 2.6, warm("ffd79b"), .05)
    w.panel(3, .1, 1.5, 2.6, glass("3e4f58"), .05)
    w = m.wall((X(112), Y(6)), (X(112), south))
    w.panel(4.5, .1, 2.4, 2.6, glass("3e4f58"), .05)
    m.box(HALF+1.2, Y(3.2), 4.56, 6.4, 6.7, .25, "c9ccca")
    m.column(HALF+3.9, Y(.6), 0, .09, 4.56, DULL, 8)
    m.light(HALF-1.6, Y(2.4), 4.3, 6, "ffd29a", True)
    storefront(m, 19, 37, 7, 3.55)
    storefront(m, 49, 61, 6, 3.1)


def portal(m):
    """The passage under the middle tower, up a broad stair to a glass lobby."""
    a, b, h, floor = X(68), X(80), 11*P, 1.9
    for x, p, q in ((a, -BACK, BACK), (b, BACK, -BACK)):
        m.quad((x, p, 0), (x, q, 0), (x, q, h), (x, p, h), TAN)
    m.quad((a, BACK, h), (b, BACK, h), (b, -BACK, h), (a, -BACK, h), SOFFIT)
    for i in range(12 if m.detail else 3):
        n = 12 if m.detail else 3
        y0 = -BACK+.4+4.2*i/n
        m.box((a+b)/2, (y0+BACK)/2, floor*i/n, b-a, BACK-y0, floor/n, "b9b6ae", bottom=False)
    y = Y(9)
    m.box((a+b)/2, y+1.6, floor, b-a, 3.2, 3.1, glass("5e7c86"), top="8f9a9c", bottom=False)
    w = m.wall((a, y), (b, y))
    for i in (1, 4):
        w.panel((i+.5)*w.length/6, floor+.15, 1.8, 2.6, window("d6c6a6"), .04)
    if m.detail:
        for i in range(7):
            w.box(min(max(i*w.length/6, .06), w.length-.06), floor, .1, .12, 3.1, DULL, .06)
        for x in (a+4, b-4):
            m.rail([(x, -BACK+.5, .95), (x, -BACK+4.6, floor+.95)], .04, DULL, 4)
    punched(m, m.wall((b, BACK), (b, -BACK)), [(12.6, 7, 1), (13.8, 3.4, 1.2), (9.6, 8.6, .9)])
    m.light((a+b)/2, Y(7), 6, 8, "ffd6a0")


def solar(m, x, y, w, d, a=0):
    z = 32.1
    m.box(x, y, z, w, d, .14, glass("50697a"), a, top=glass("5f7f8d"))
    if m.detail:
        wall = m.wall(*rectangle(x, y, w, d, a)[:2])
        for i in range(1, 5):
            m.beam(wall.pt(w*i/5, z+.17), wall.pt(w*i/5, z+.17, -d), .05, DUCT, 4)
        m.beam(wall.pt(0, z+.17, -d/2), wall.pt(w, z+.17, -d/2), .05, DUCT, 4)
        for p in rectangle(x, y, w-.4, d-.4, a):
            m.box(*p, 30.5, .14, .14, 1.6, DULL, a, top=False, bottom=False)


def roofs(m):
    y = BACK-.55
    decks = [(0, 27, 31, True, False), (27, 42, 22, False, False), (42, 74, 31, False, False),
             (74, 84, 19, False, False), (84, N, 31, False, True)]
    for a, b, rows, west, east in decks:
        p, q, z = X(a), X(b), rows*P
        floor = z-1.02
        m.quad((p, -y, floor), (q, -y, floor), (q, y, floor), (p, y, floor), DECK)
        for s in (-1, 1):
            m.box((p+q)/2, s*(BACK-.275), floor, q-p, .55, 1.02, SKIN, top=PALE, bottom=False)
        for on, x in ((west, p+.275), (east, q-.275)):
            if on: m.box(x, 0, floor, .55, 2*y, 1.02, SKIN, top=PALE, bottom=False)
    # Smooth tower walls above the terraces, each a different metal.
    for c, r, tint, spots in (
            (27, 22, TAN, [(3, 23.6, 1.3), (6.8, 26.4, 1.2), (11.5, 24, 1.4), (13.6, 27.2, 1.1)]),
            (-42, 22, GREY, [(2.6, 27, 1.2), (5.4, 23.5, 1.5), (10.2, 23.4, 1.6), (13.4, 26.6, 1.1)]),
            (74, 19, SAGE, [(2.8, 21, 1.3), (7, 25.4, 1.2), (9.2, 20.8, 1.4), (13.2, 27.6, 1.1)]),
            (-84, 19, ROSE, [(3.4, 26.6, 1.1), (6, 20.8, 1.4), (10.3, 24.2, 1.2), (12.9, 20.4, 1.2)])):
        x = X(abs(c))
        w = m.wall((x, -BACK), (x, BACK)) if c > 0 else m.wall((x, BACK), (x, -BACK))
        base, edge = r*P-1.02, 31*P-1.02
        w.panel(w.length/2, base, w.length, edge-base, tint, 0)
        if m.detail:
            rng = Random(c)
            for i in range(9):
                s, z = 1+1.6*rng.randrange(9), base+1.2*rng.randrange(6)
                w.panel(s+.35, z+.1, 2.4 if s < 13 else 1.5, 1.14, DULL if i % 3 == 0 else tint, .02)
            # An open guard replaces the parapet on these edges.
            for z in (.55, 1.0):
                m.beam(w.pt(.5, edge+z, -.12), w.pt(w.length-.5, edge+z, -.12), .035, DULL, 4)
            for i in range(9):
                s = .6+(w.length-1.2)*i/8
                m.beam(w.pt(s, edge, -.12), w.pt(s, edge+1, -.12), .035, DULL, 4)
        punched(m, w, spots)
    # Terrace paving changes tone along a slant. A low glazed form sits on the west one.
    y -= .02
    z1, z2 = 22*P-1.0, 19*P-1.0
    m.cap([(X(34), -y), (X(42), -y), (X(42), y), (X(31.5), y)], z1, pavers(STONE))
    m.cap([(X(77.5), -y), (X(84), -y), (X(84), y), (X(82), y)], z2, pavers(STONE))
    ring = [(-23.6, 3.2), (-21.4, 1.5), (-18.2, 2.4), (-16.9, 5.0), (-19.6, 6.2), (-22.8, 5.2)]
    m.prism(ring, z1, z1+1.75, glass("55777a"), cap=glass("6f9693"),
            roof=[(-20.3+(x+20.3)*.72, 3.9+(v-3.9)*.72) for x, v in ring])
    # Plant and panel frames at their surveyed positions.
    z = 30.5
    solar(m, -47.9, -3.2, 7.2, 7)
    solar(m, 5.9, -1.3, 6.4, 5.6, .63)
    solar(m, 6.6, 4.2, 8.2, 3.7, .63)
    solar(m, 35.8, 3.3, 5.6, 9)
    for x, v, w, d, h in ((-44.5, 2.7, 4.1, 4.5, 3.4), (-7.8, -3.4, 4.2, 4.2, 3.2), (47.1, 3.5, 3.8, 4.4, 3.2),
                          (-51.4, 4.1, 7.6, 3, 1.8), (-7.6, 1.7, 6.4, 3.6, 1.8), (50.6, 2.8, 2.9, 8, 1.8),
                          (-35.2, 5, 3.2, 3.4, 1.5), (13.1, 4.2, 2.6, 4.4, 1.6), (29.8, 4.4, 2.6, 3.4, 1.5)):
        m.box(x, v, z, w, d, h, DUCT, bottom=False)
        if m.detail:
            m.box(x, v, z+h, w*.62, d*.62, .16, DULL, bottom=False)
    for x, v, d in ((-38.3, -1.5, 10), (-34.6, -2.6, 7), (-32.6, -1.5, 9), (-13, 0, 11), (-.6, -.4, 9.5),
                    (11.2, -2.6, 7), (30.8, -2.4, 7.4), (42.6, -.6, 11), (54.4, -.8, 10.6), (56.7, 4, 3)):
        m.box(x, v, z+.3, .75, d, .7, DUCT)
        if m.detail:
            m.column(x, v-d/2, z+.3, .42, 1.25, DUCT, 8)


def build(m):
    corners = [(-HALF, -BACK), (HALF, -BACK), (HALF, BACK), (-HALF, BACK)]
    south, east, north, west = m.walls(corners)
    for w in (south, east, north, west):
        w.panel(w.length/2, -1.2, w.length, 1.2, "8f9596", 0)
    # Walk every wall from its left end as seen from outside.
    turn = [(N-b, N-a, u, v) for a, b, u, v in NORTH]
    west_holes = [(D-b, D-a, u, v) for a, b, u, v in WEST]
    sponge(m, south, N, top, SOUTH, "south")
    sponge(m, east, D, lambda c: 31, EAST, "east")
    sponge(m, north, N, lambda c: top(N-1-c), turn, "north")
    sponge(m, west, D, lambda c: 31, west_holes, "west")
    openings(m)
    portal(m)
    roofs(m)
    blob(m, south, [(11, 19), (13, 19), (15, 23.2), (14.4, 23.6), (12, 23.4), (11, 21.4)])
    blob(m, south, [(20, 10.5), (23, 10.5), (21.6, 14.6), (20, 15)], True)
    blob(m, south, [(63.4, 15.4), (65.4, 15.4), (65.4, 18.4), (64.2, 20.6), (61.6, 20.6), (61.6, 18.4)])
    blob(m, south, [(92.6, 13), (94, 12.4), (94, 17), (91.6, 15.8)])
    for wall, spots in ((south, [(8, 25), (69, 22.4), (109, 28), (109, 13), (83, 5)]), (east, [(9, 9)]),
                        (west, [(5, 19)]), (north, [(14, 26), (37, 12), (58, 24), (93, 17)])):
        for i, (c, r) in enumerate(spots):
            wall.panel((c+.8)*P, r*P, 1.6*P, 1.5*P, window("c8c2b0") if i == 1 else glass("4a687d"), .035)
    # Low wall round the service court beside the tracks.
    for x, y, w, d in ((-18, BACK+3.35, 25, .3), (-30.4, BACK+1.7, .3, 3.3), (-5.6, BACK+1.7, .3, 3.3)):
        m.box(x, y, -.4, w, d, 2.2, "a7a59e", bottom=False)
