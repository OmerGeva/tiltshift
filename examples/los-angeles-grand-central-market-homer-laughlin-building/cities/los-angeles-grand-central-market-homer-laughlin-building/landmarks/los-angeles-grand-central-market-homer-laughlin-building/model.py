"""Grand Central Market: the 1898 Homer Laughlin Building, its market hall and the 1905 annex.

Broadway is on the negative Y side and Hill Street on the positive Y side.
"""
from art import brick, clay, glass, metal, warm


PLACE = dict(name="Grand Central Market", at=[-118.24899254, 34.05085527],
             group="attraction", angle=52.4, view=[0, -27, 11, 18.3, 59, -17],
             detail=62, replace=[[-18.8, -50.3, 18.6, 50.3]],
             lot=dict(ground=[-19.7, -51.3, 19.2, 51.3], surface="plaza"))

BRICK = brick("cfae80")
TERRA = "d9bd92"
TRIM = "e2cba4"
STUCCO = "b9835a"
RED = brick("8f4c40")
WHITE = "e9e4d8"
REAR = brick("b99a78")
CONCRETE = "b1aea6"
PALE = "bdbab2"
MUSTARD = "c9973f"
ROOF = "c9c5bb"
DECK = "98958d"
CREAM = "d8cf9f"
PIPE = metal("9c4a38")
STEEL = metal("3b3f40")
UNIT = metal("a3aaa8")
GREEN = "1f6a4f"
DARK = "26272a"
PANE = glass("47545d")
SHADE = glass("7c8a91")
SKYLIGHT = "dfe2dd"
LIT = [warm("a28d6c"), warm("917d64"), warm("b19a75")]

W, E, S, N = -18.8, 18.6, -49.9, -18.8
ROOM = [(11.5, 2.35), (14.9, 2.35), (18.3, 2.35)]


def pane(i, j, k):
    """Same rooms in both versions, about one in six."""
    n = (i*7+j*11+k*5+i*j*3) % 19
    return LIT[n] if n < 3 else SHADE if n in (7, 12) else PANE


def bays():
    """Five triple bays and the narrow one over the apartment entrance."""
    return [(3.48+6.26*i, 4.72, 3) for i in range(5)]+[(34.4, 3.3, 2)]


def broadway(m):
    f = m.wall((W, S), (E, S))
    mid = f.length/2
    marks = [0]+[.35+6.26*i for i in range(1, 6)]+[f.length]
    # Smooth lower floors, rebuilt after the 1960s cladding came off.
    for i, s in enumerate(marks[:-1]):
        f.box(max(.45, s), 0, .9 if i == 0 else 1.54, .42, 6.9, STUCCO, .2)
    f.box(34.52, 0, 5.76, .4, 6.9, STUCCO, .21)
    f.box(mid, 5.75, f.length, .4, 1.15, STUCCO, .2)
    f.box(mid, 9.6, f.length, .4, 1.0, STUCCO, .2)
    for i, (s, w, n) in enumerate(bays()):
        left = marks[i]
        f.box(max(.45, left), 6.9, .9 if i == 0 else 1.54, .4, 2.7, STUCCO, .2)
        for j in range(n):
            f.panel(s-w/2+w*(j+.5)/n, 6.9, w/n, 2.7, pane(i, j, 1), .02)
        if m.detail:
            for j in range(1, n):
                f.box(s-w/2+w*j/n, 6.9, .11, .16, 2.7, STEEL, .07)
            f.panel(s, 8.72, w, .09, STEEL, .06)
            f.box(s, 6.8, w+.2, .2, .13, TRIM, .45)
    f.box(f.length-.62, 6.9, 1.24, .4, 2.7, STUCCO, .2)
    # Open market bays. Stalls glow in small patches behind a steel transom.
    for i in range(5):
        s = bays()[i][0]
        f.panel(s, 0, 4.72, 4.5, DARK, .02)
        f.panel(s, 4.5, 4.72, 1.25, glass("2f3438"), .1)
        for j, (t, z, w, h) in enumerate(((-1.7, .95, .72, 1.05), (-.5, 2.75, .52, .5),
                                          (.55, 1.0, .85, .95), (1.75, 2.5, .6, .62))):
            if (i*3+j) % 4 != 1:
                f.panel(s+t, z, w, h, LIT[(i+j) % 3], .05)
        if m.detail:
            f.box(s, 4.42, 4.72, .16, .13, STEEL, .1)
            for t in (-1.18, 0, 1.18):
                f.panel(s+t, 4.5, .07, 1.25, STEEL, .13)
            for t in (-1.2, 1.2):
                f.box(s+t, 0, .1, .1, 4.45, STEEL, .09)
        m.light(*f.xy(s, 1.6), 2.6, 5.2, "ffcf92")
    f.arch(34.5, 0, 2.7, 5.0, "38302a", .44, 10 if m.detail else 5)
    f.panel(34.5, 3.05, .55, .5, LIT[0], .47)
    if m.detail:
        for j in range(7):
            f.panel(33.33+j*.39, .15, .05, 2.75, STEEL, .5)
        f.panel(34.5, 2.86, 2.6, .1, STEEL, .5)
        for s in (33.0, 36.0):
            f.box(s, 0, .24, .1, 3.65, TRIM, .45)

    # Buff brick shaft
    f.box(mid, 10.6, f.length, .56, .3, TERRA, .27)
    f.box(mid, 10.9, f.length, .4, .6, BRICK, .2)
    for a, b in ((13.85, 14.9), (17.25, 18.3), (20.65, 21.4)):
        f.box(mid, a, f.length, .36, b-a, BRICK, .18)
    for i, s in enumerate(marks[:-1]):
        f.box(max(.45, s), 10.9, .9 if i == 0 else 1.54, .42, 10.5, BRICK, .21)
    f.box(f.length-.62, 10.9, 1.24, .42, 10.5, BRICK, .21)
    for i, (s, w, n) in enumerate(bays()):
        for j in range(1, n):
            f.box(s-w/2+w*j/n, 11.5, .42, .28, 9.2, BRICK, .14)
        for k, (z, h) in enumerate(ROOM):
            for j in range(n):
                c = s-w/2+w*(j+.5)/n
                f.panel(c, z, w/n, h, pane(i, j, k+2), .02)
                if m.detail:
                    f.panel(c, z+h*.5, w/n-.42, .09, STEEL, .05)
            if m.detail:
                f.box(s, z-.15, w+.12, .2, .16, TERRA, .43)

    # Sixth floor colonnade below the dentilled cornice
    f.box(mid, 21.4, f.length+.3, .8, .35, TERRA, .34)
    f.box(mid, 24.25, f.length, .44, 1.0, TERRA, .2)
    for i, s in enumerate(marks[:-1]):
        at, w = max(.45, s), .9 if i == 0 else 1.54
        f.box(at, 21.75, w, .46, 2.5, TERRA, .21)
        if m.detail and i:
            f.box(at, 21.95, w-.55, .1, 2.0, TRIM, .47)
            f.box(at, 24.05, w+.14, .16, .2, TRIM, .47)
    f.box(f.length-.62, 21.75, 1.24, .46, 2.5, TERRA, .21)
    for i, (s, w, n) in enumerate(bays()):
        for j in range(n):
            f.panel(s-w/2+w*(j+.5)/n, 21.75, w/n, 2.5, pane(i, j, 5), .02)
        for j in range(1, n):
            x, y = f.xy(s-w/2+w*j/n, .2)
            m.column(x, y, 21.75, .2, 2.5, TRIM, 8 if m.detail else 4, .17, False)
            if m.detail:
                f.box(s-w/2+w*j/n, 24.09, .5, .42, .16, TRIM, .22)
    if m.detail:
        f.box(mid, 24.6, f.length, .1, .1, TRIM, .45)
        for i in range(62):
            f.box((i+.5)*f.length/62, 24.98, .3, .24, .25, TRIM, .53)
    f.box(mid, 25.25, f.length+.4, 1.0, .36, TRIM, .3)
    f.box(mid, 25.61, f.length, .42, 1.79, WHITE, .19)
    # Blank fabric blades, without words
    for s in marks[1:5]:
        x, y = f.xy(s, .95)
        m.box(x, y, 5.6, .09, .9, 3.5, GREEN)
    awning(m, f, 1.0, 31.1, 4.35, [.35+6.26*i for i in range(6)], 1.9)


def awning(m, f, a, b, z, hangers, rise):
    """Thin steel canopy with tie rods."""
    f.box((a+b)/2, z-.1, b-a, 2.05, .1, STEEL, 1.5)
    if m.detail:
        f.box((a+b)/2, z-.24, b-a, .1, .22, STEEL, 2.5)
        for s in hangers:
            s = min(max(s, a+.1), b-.1)
            f.box(s, z-.26, .1, 2.05, .16, STEEL, 1.5)
            m.wire(f.pt(s, z, 2.35), f.pt(s, z+rise, .45), .03, STEEL)


def laughlin(m):
    ring = [(W, S), (E, S), (E, N), (W, N)]
    well = [(-14.7, -36.9), (13.1, -36.9), (13.1, -31.5), (-14.7, -31.5)]
    top = 25.4
    m.quad((W, N, 0), (W, S, 0), (W, S, top), (W, N, top), RED)
    m.quad((E, S, 0), (E, N, 0), (E, N, top), (E, S, top), RED)
    m.quad((W, S, 0), (E, S, 0), (E, S, top), (W, S, top), BRICK)
    m.quad((E, N, 0), (W, N, 0), (W, N, top), (E, N, top), REAR)

    def slope(x0, x1, y0, y1, z0, z1, tint=ROOF):
        m.quad((x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1), tint)
    slope(W, E, S, -36.9, 26.65, top)
    slope(W, E, -31.5, -24.9, top, 26.1)
    slope(W, E, -24.9, N, 26.1, top)
    slope(W, -14.7, -36.9, -31.5, top, top)
    slope(13.1, E, -36.9, -31.5, top, top)
    # Open atrium with galleries, over the market's glazed ridge
    m.sides(well[::-1], 6.5, well[::-1], top, "c8b79d")
    ridge(m, -14.7, 13.1, -36.9, -31.5, 6.5, 7.55)
    for j, g in enumerate(m.walls(well[::-1])):
        if g.length < 10:
            continue
        for k, z in enumerate((10.9, 14.3, 17.7, 21.1)):
            if m.detail:
                g.box(g.length/2, z, g.length, .3, 1.0, "d9cbb2", .15)
            for i in range(7):
                lit = (i*5+k*3+j*7) % 11 == 0
                if m.detail or lit:
                    g.panel(2+i*3.96, z+1.05, 1.0, 1.55, LIT[k % 3] if lit else DARK, .04)
    for x in (W+.18, E-.18):
        m.box(x, (S+N)/2, top-.1, .36, N-S, 2.1, RED, top=WHITE, bottom=False)
    # Raised northeast roof and its two stair and lift heads
    m.box(15.6, (S+N)/2, 25.3, 5.0, N-S-.1, 1.55, RED, top=ROOF, bottom=False)
    m.box(16.25, -41.2, 26.8, 4.6, 6.4, 3.2, RED, top=DECK, bottom=False)
    a, b, c, d = 15.4, 18.3, -28, -19
    m.quad((a, c, 28.1), (b, c, 29.7), (b, d, 29.7), (a, d, 28.1), DECK)
    m.quad((a, d, 26.8), (a, c, 26.8), (a, c, 28.1), (a, d, 28.1), RED)
    m.quad((b, c, 26.8), (b, d, 26.8), (b, d, 29.7), (b, c, 29.7), RED)
    m.quad((a, c, 26.8), (b, c, 26.8), (b, c, 29.7), (a, c, 28.1), RED)
    m.quad((b, d, 26.8), (a, d, 26.8), (a, d, 28.1), (b, d, 29.7), RED)
    # Flagpole set behind the Broadway parapet
    m.beam((-1.5, -47.2, 26.2), (-1.5, -47.2, 33.6), .1, STEEL, 5, .06)
    if m.detail:
        m.column(-1.5, -47.2, 33.55, .16, .2, STEEL, 6)
        for z in (25.8, 26.15, 26.5):
            m.wire((W+.4, N-.1, z), (12.9, N-.1, z), .045, PIPE)
        for i in range(9):
            x = W+.4+i*3.91
            m.wire((x, N-.1, 25.4), (x, N-.1, 26.5), .045, PIPE)
        for x, y in ((-12, -43), (-5, -42), (3, -43.2), (8, -28), (-7, -26)):
            m.box(x, y, 25.5, .8, .8, 1.25, UNIT, bottom=False)
    # Rear rooms above the hall
    f = m.wall((E, N), (W, N))
    for k, z in enumerate((7.9, 11.5, 14.9, 18.3, 21.9)):
        for i in range(12):
            s = 2+i*3.03
            f.panel(s, z, 1.36, 2.15, pane(i, 3, k+3), .05)
            if m.detail:
                f.panel(s, z+1.03, 1.36, .08, STEEL, .08)
                f.box(s, z-.14, 1.6, .16, .14, TRIM, .08)


def ridge(m, a, b, s, n, z, top):
    y, e = (s+n)/2, .7
    m.quad((a, s, z), (b, s, z), (b-e, y, top), (a+e, y, top), SKYLIGHT)
    m.quad((b, n, z), (a, n, z), (a+e, y, top), (b-e, y, top), SKYLIGHT)
    m.tri((a, n, z), (a, s, z), (a+e, y, top), SKYLIGHT)
    m.tri((b, s, z), (b, n, z), (b-e, y, top), SKYLIGHT)
    if m.detail:
        k = int((b-a)/2.2)
        for i in range(1, k):
            x = a+(b-a)*i/k
            m.wire((x, s, z+.04), (x, y, top+.04), .035, "a9afad")
            m.wire((x, n, z+.04), (x, y, top+.04), .035, "a9afad")


def hall(m):
    m.box(0, -8, 0, 37.3, 21.6, 6.45, "b7ad98", top=DECK, bottom=False)
    m.box(0, 11.25, 0, 37.3, 16.9, 8.25, "b7ad98", top="aaa59b", bottom=False)
    ridge(m, -14, 17, -18.7, -14.8, 6.47, 7.55)
    ridge(m, -14, 17, -1.2, 2.75, 6.47, 7.5)
    ridge(m, -14, 17, 15.4, 19.65, 8.27, 9.45)
    m.box(-2.05, 7.05, 8.25, 6.5, 7.5, 3.67, CREAM, top="8b857a", bottom=False)
    for y in (6.1, 9.3, 12.5):
        m.box(9.6, y, 8.9, 4.6, 2.75, 2.6, UNIT, top="868f8d")
        if m.detail:
            for x in (8.5, 10.7):
                m.column(x, y, 11.5, .75, .14, STEEL, 10, cap=DARK)
    m.box(9.6, 9.3, 8.25, 4.8, 9.6, .65, "7e8280", bottom=False)
    m.box(-14.4, 4.5, 8.9, 5.6, 2.9, 2.3, UNIT)
    if m.detail:
        m.box(-14.4, 4.5, 8.25, 5.2, .3, .66, STEEL, bottom=False)
        m.box(-8.7, 4.6, 8.8, 5.8, .8, .7, UNIT)
        m.beam((-4, 8, 11.9), (-4, 8, 13.4), .28, UNIT, 8)
        for z in (8.8, 9.3):
            m.wire((-18.5, 2.85, z), (18.5, 2.85, z), .035, PIPE)
        for i in range(10):
            x = -18.5+i*4.11
            m.wire((x, 2.85, 8.25), (x, 2.85, 9.3), .035, PIPE)
    # Potted planting on the former reading terrace
    pots = [(-10.6, 12.8, 3.3, 8.25, "maple"), (-7, 13.2, 3.2, 8.25, "maple"),
            (-1.3, 13.2, 3.4, 8.25, "maple"), (-6.3, -10.2, 5.0, 6.45, "maple"),
            (1.2, -12.2, 7.7, 6.45, "palm"), (5.7, -8.2, 7.4, 6.45, "palm"),
            (13.2, -2.6, 4.8, 6.45, "maple")]
    for x, y, h, z, kind in pots:
        m.column(x, y, z, .45, .65, clay("a67d62"), 8 if m.detail else 5, .6)
        m.tree(x, y, z+.45, h-.45, kind)
    # Loading docks on the service lane
    f = m.wall((-18.65, 14.8), (-18.65, -18.8))
    for i, s in enumerate((5, 11.6, 18.2, 24.8)):
        f.panel(s, .55, 4, 3.6, DARK if i != 2 else "6f7472", .04)
        if m.detail:
            f.box(s, 4.2, 4.5, 1.1, .16, STEEL, .5)
            f.box(s, .15, 4.3, .3, .4, "8b8881", .12)


def framed(m, f, spans, floors, tint, seed, lights):
    """Deep concrete grid with four steel-framed lights to a bay."""
    for i, (s, w) in enumerate(spans):
        for k, (z, h) in enumerate(floors):
            for j in range(lights):
                f.panel(s-w/2+w*(j+.5)/lights, z, w/lights, h, pane(i+seed, j, k+1), .02)
            if m.detail:
                for j in range(1, lights):
                    f.box(s-w/2+w*j/lights, z, .1, .14, h, STEEL, .07)
                f.panel(s, z+h*.72, w, .08, STEEL, .06)
                f.box(s, z-.12, w, .14, .13, PALE, .42)


def annex(m):
    w, e, s, n = -18.4, 19.0, 19.7, 49.9
    m.box((w+e)/2, (s+n)/2, 0, e-w, n-s, 17.1, CONCRETE, top=ROOF, bottom=False)
    m.box(-16.45, 17.3, 0, 3.9, 5.0, 18.0, CONCRETE, top=ROOF, bottom=False)
    # Hill Street. The narrow northern bay leads to the offices.
    f = m.wall((e, n), (w, n))
    size = (f.length-1.7)/6
    centres = [.8+size*(i+.5) for i in range(6)]
    floors = [(8.4, 3.3), (12.6, 3.4)]
    for i in range(6):
        f.box(.4 if i == 0 else .8+size*i, 0, .8, .44, 17.1, CONCRETE, .2)
    f.box(f.length-.5, 0, 1.0, .44, 18.15, MUSTARD, .2)
    for a, b in ((6.7, 8.4), (11.7, 12.6), (16, 18.15)):
        f.box(f.length/2-.5, a, f.length-1, .38, b-a, CONCRETE, .18)
    framed(m, f, [(c, size-.8) for c in centres], floors, CONCRETE, 2, 4)
    for i, c in enumerate(centres):
        f.panel(c, 0, size-.8, 6.7, DARK, .02)
        f.panel(c, 4.7, size-.8, 2.0, glass("30363a"), .06)
        for j, (t, z, q, h) in enumerate(((-1.6, 1.0, .8, 1.1), (.2, 2.9, .6, .55), (1.6, 1.1, .7, 1.0))):
            if (i*2+j) % 4 != 2:
                f.panel(c+t, z, q, h, LIT[(i+j) % 3], .05)
        if m.detail:
            f.box(c, 4.6, size-.8, .16, .16, STEEL, .1)
            for t in (-1.3, 0, 1.3):
                f.box(c+t, 0, .1, .1, 6.7, STEEL, .09)
        if i:
            m.light(*f.xy(c, 1.6), 2.8, 5, "ffd29a")
    for i in (2, 3, 5):
        x, y = f.xy(.8+size*i, .9)
        m.box(x, y, 7.75, .09, .85, 3.6, GREEN)
    awning(m, f, 6.1, 35.4, 7.48, [.8+size*i for i in range(1, 7)], -1.5)
    # Garden side facing the older building
    f = m.wall((-14.5, s), (e, s))
    size = f.length/5
    for i in range(6):
        f.box(min(max(.35, i*size), f.length-.35), 8.25, .7, .36, 8.85, CONCRETE, .18)
    for a, b in ((8.25, 9.4), (12.1, 13.3), (16.1, 17.1)):
        f.box(f.length/2, a, f.length, .32, b-a, CONCRETE, .16)
    framed(m, f, [((i+.5)*size, size-.7) for i in range(5)], [(9.4, 2.7), (13.3, 2.8)], CONCRETE, 5, 3)
    # South side toward the parking lane
    f = m.wall((w, n), (w, s))
    for i in range(6):
        c = 3.2+i*4.9
        for k, z in enumerate((8.6, 12.8)):
            f.panel(c, z, 2.9, 2.9, pane(i, k, 6), .05)
            if m.detail:
                f.panel(c, z+2.05, 2.9, .1, STEEL, .08)
                f.panel(c, z, .09, 2.05, STEEL, .08)
                f.box(c, z-.16, 3.1, .2, .16, PALE, .1)
        if i in (1, 3, 4):
            f.panel(c, 2.4, 2.9, 3.1, DARK, .05)
    # Roof edges, the long glazed slot and plant
    for x in (w+.15, e-.15):
        m.box(x, (s+n)/2, 17, .3, n-s, 1.12, CONCRETE, bottom=False)
    m.box(-.8, 34.6, 17.1, 27, 5, .48, PALE, top=glass("55646b"), bottom=False)
    m.box(17.55, 40.2, 17.1, 2.6, 18.6, 3.45, CONCRETE, top=DECK, bottom=False)
    m.box(13.7, 25, 17.1, 2.0, 8, 1.9, CONCRETE, top=DECK, bottom=False)
    for x, y, a, b, h in ((-13, 29.7, 3.8, 3.2, 1.7), (-13.2, 42, 3.8, 5.2, 1.75)):
        m.box(x, y, 17.1, a, b, h, metal("78948a"), bottom=False)
        if m.detail:
            m.column(x, y, 17.1+h, .95, .14, STEEL, 10, cap=DARK)
    if m.detail:
        for i in range(1, 11):
            m.box(-14.3+27*i/11, 34.6, 17.57, .12, 5, .08, PALE, bottom=False)


def build(m):
    laughlin(m)
    hall(m)
    annex(m)
    broadway(m)
