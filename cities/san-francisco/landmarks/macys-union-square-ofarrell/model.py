"""The O'Connor, Moffatt store of 1928 and its 1949 west wing, now Macy's.

X runs east along O'Farrell Street, Y runs north along Stockton Street.
Zero is 16.4 m on the survey's vertical datum, the middle of the sloping site.
"""
from math import cos, pi, sin
from hashlib import blake2s
from art import ashlar, ceramic, glass, metal, warm, washed, window

W, E, S, N = -50.75, 49.45, -20.55, 20.7
PLAN = [(W, S), (E, S), (E, N), (W, N)]
PLACE = dict(name="Macy's Union Square", at=[-122.4071399, 37.7868408], angle=8.97,
             group="building", view=[4, -2, 20, 18, 47, -54], detail=54,
             replace=[PLAN])

# Pier centres. The single, triple and double bays differ in width.
WING = [-46.9, -40.4, -33.9, -27.4, -20.9, -14.4, -7.9]
SOUTH = [-6.4, .6, 7.6, 12.6, 19, 25.35, 31.85, 38.2, 44.7, 48.1]
EAST = [-19.55, -16.05, -9.65, -3.25, 3.25, 9.65, 16.05, 19.45]
ROWS = [(6.65, 9.95), (11.65, 14.95), (16.65, 19.4), (21.05, 23.8), (25.45, 28.2)]
BELT, LEDGE, LOW, COPING, ROOF = 29.8, 38.7, 38.65, 42.1, 43.15

STONE = ashlar("d0c6b5")
PALE = ceramic("ddd5c5")
SHADE = ceramic("aaa191")
OCHRE = ceramic("a9822f")
MARBLE = ceramic("2c443a")
BLACK = metal("2b2d2e")
STUCCO = "d5d1c6"
DECK = "a5a7a2"
GRAVEL = "918f87"
PANES = [glass(c) for c in ("8ea8a4", "a7b7b2", "6f898b", "566c72", "93aaa6", "7c9294")]


def pick(*key):
    """A fixed, well mixed number for choosing lights and glass tints."""
    return int.from_bytes(blake2s("/".join(map(str, key)).encode()).digest()[:4], "big")


def cols(a, b):
    """Window centres and widths. Wide bays have three, one has two."""
    gap = b-a
    if gap < 4.4:
        return [((a+b)/2, 1.75)]
    if gap < 5.5:
        return [((a+b)/2-.94, 1.46), ((a+b)/2+.94, 1.46)]
    side, mid = .17*gap, .325*gap
    return [((a+b)/2-(mid+side)/2-.36, side), ((a+b)/2, mid),
            ((a+b)/2+(mid+side)/2+.36, side)]


def rib(w, s, z, top, width, depth, tint, roof=False):
    """The three visible faces of a pier. Its back is inside the wall."""
    m, h = w.model, width/2
    m.quad(w.pt(s-h, z, depth), w.pt(s+h, z, depth), w.pt(s+h, top, depth), w.pt(s-h, top, depth), tint)
    m.quad(w.pt(s-h, z, 0), w.pt(s-h, z, depth), w.pt(s-h, top, depth), w.pt(s-h, top, 0), tint)
    m.quad(w.pt(s+h, z, depth), w.pt(s+h, z, 0), w.pt(s+h, top, 0), w.pt(s+h, top, depth), tint)
    if roof:
        shelf(w, s, top, width, depth, 0, tint)


def shelf(w, s, z, width, depth, h, tint):
    """A front lip of height h and the ledge on top of it."""
    m, r = w.model, width/2
    if h:
        m.quad(w.pt(s-r, z, depth), w.pt(s+r, z, depth), w.pt(s+r, z+h, depth), w.pt(s-r, z+h, depth), tint)
    m.quad(w.pt(s-r, z+h, depth), w.pt(s+r, z+h, depth), w.pt(s+r, z+h, 0), w.pt(s-r, z+h, 0), tint)


def bay(w, a, b, key, gothic):
    m = w.model
    parts = cols(a, b)
    mid, clear = (a+b)/2, parts[-1][0]+parts[-1][1]/2-parts[0][0]+parts[0][1]/2
    rows = ROWS+[(30.15, 32.6), (34.25, 37.3)]
    for r, (z, top) in enumerate(rows):
        if not m.detail:
            w.panel(mid, z, clear, top-z, glass("7d9391"), .1)
        for c, (s, width) in enumerate(parts):
            roll = pick(key, r, c)
            on = roll % 8 == 0
            if not m.detail:
                if on:
                    w.panel(s, z, width, top-z-(.35 if r == 6 else 0), window("7f8f8b"), .17)
                continue
            paint = window("7f8f8b") if on else PANES[(roll >> 8) % len(PANES)]
            if r == 6 and gothic:
                w.arch(s, z-.05, width+.42, top-z+.24, PALE, .07, 8)
                w.arch(s, z, width, top-z, paint, .13, 8)
            else:
                w.panel(s, z-.06, width+.2, top-z+.14, PALE, .07)
                w.panel(s, z, width, top-z, paint, .13)
            w.panel(s, z+(top-z)*.5, width, .11, "615f56", .18)
    w.panel(mid, 32.72, clear, 1.4, OCHRE, .1)
    if not m.detail:
        return
    for z, top in ROWS:
        shelf(w, mid, z-.28, clear+.1, .24, .22, SHADE)
    for z in (32.6, 34.02):
        shelf(w, mid, z, clear, .2, .13, "59614b")
    # Carved squares between floors, one per window or one in the middle.
    carved = parts if len(parts) == 2 else [parts[len(parts)//2]]
    for z in (10.75, 15.75, 20.15, 24.55, 28.95):
        for s, _ in carved:
            w.panel(s, z-.38, .8, .76, SHADE, .08)
            w.panel(s, z-.2, .4, .4, PALE, .13)
    # Slim mullions rise through every floor.
    for (s, u), (t, v) in zip(parts, parts[1:]):
        rib(w, (s+u/2+t-v/2)/2, 6.5, 38.4 if gothic else LEDGE, .3, .27, STONE)
    if not gothic:
        return
    # Blind tracery below the ledge, then the ogee gable over the wide window.
    for s, width in parts:
        n = max(2, round(width/.6))
        for i in range(n):
            x, h = s+width*((i+.5)/n-.5), width/n*.36
            w.panel(x, 37.78, 2*h, .4, SHADE, .1)
            m.tri(w.pt(x-h, 38.18, .1), w.pt(x+h, 38.18, .1), w.pt(x, 38.55, .1), SHADE)
    if len(parts) != 2:
        s, width = parts[len(parts)//2]
        h = width*.42
        for sign in (-1, 1):
            m.beam(w.pt(s+sign*h, 37.35, .34), w.pt(s+sign*.18, 38.35, .36), .1, PALE, 4)
        m.beam(w.pt(s, 38.2, .38), w.pt(s, 39.75, .38), .27, PALE, 4, .05)


def facade(w, piers, ends, key, gothic):
    """Piers and bays along one wall, from the belt to the parapet."""
    m = w.model
    for i, (a, b) in enumerate(zip(piers, piers[1:])):
        bay(w, a, b, f"{key}{i}", gothic)
        # The upper ledge breaks at every Gothic pier and runs on over the wing.
        shelf(w, (a+b)/2, LEDGE-.22, b-a-(.9 if gothic else 0), .42, .22, SHADE)
    for s in piers:
        rib(w, s, 6.5, BELT, 1.5, .36, STONE)
        if gothic:
            rib(w, s, BELT, 39.3, 1.02, .4, PALE)
            if m.detail:
                rib(w, s, BELT+.2, 39.9, .42, .62, PALE)
            m.column(*w.xy(s, .12), 39.3, .68, .85, PALE, 6, cap=False)
            m.column(*w.xy(s, .12), 40.15, .68, .5, SHADE, 6, .26)
        else:
            rib(w, s, BELT, LEDGE-.2, 1.3, .32, STONE)
    a, b = ends
    if key == "stockton":
        a -= .47
    elif gothic:
        b += .47
    shelf(w, (a+b)/2, BELT-.3, b-a, .47, .3, SHADE)


def street_level(w, piers, key):
    """Dark marble over tall shop windows. Doors sit below the awnings."""
    # Bands run past the wall end so both streets meet at the corner.
    def band(out): return (0, w.length+out) if key == "south" else (-out, w.length)
    for z, h, out, tint in ((3.45, 2.65, .3, MARBLE), (6.1, .4, .5, PALE),
                            (3.2, .25, .42, metal("7d6a50"))):
        a, b = band(out)
        shelf(w, (a+b)/2, z, b-a, out, h, tint)
    for i, (a, b) in enumerate(zip(piers, piers[1:])):
        roll = pick("shop", key, i) % 5
        w.panel((a+b)/2, -3, b-a-.9, 6.1, glass("3f5254"), .08)
        # Separate display windows. Some stay dark after closing.
        n = max(1, round((b-a-.9)/2.6))
        for j in range(n):
            s = a+.45+(b-a-.9)*(j+.5)/n
            if (roll+j) % 5 not in (1, 3):
                w.panel(s, .95, (b-a-.9)/n-.35, 1.75, warm("a99f88"), .15)
    if w.model.detail:
        for s in piers:
            rib(w, s, -3, 3.2, .95, .26, BLACK)


def awning(w, s, width, out, z, top):
    """A black barrel canopy over a store entrance."""
    m, n = w.model, 10 if w.model.detail else 6
    arc = [(s-width/2*cos(pi*i/n), z+(top-z)*sin(pi*i/n)) for i in range(n+1)]
    for (a, u), (b, v) in zip(arc, arc[1:]):
        m.quad(w.pt(a, u, out), w.pt(b, v, out), w.pt(b, v, .3), w.pt(a, u, .3), "303335")
        m.tri(w.pt(s, z, out), w.pt(b, v, out), w.pt(a, u, out), "25282a")
    m.light(*w.xy(s, out*.6), z-.3, 3.2, "ffc98a")


def block(m, x0, x1, y0, y1, z, top, wall=STUCCO, roof=DECK):
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z, top, wall, roof)


def roofs(m):
    # Low deck of the wing. The higher roofs stand on it.
    m.cap([(W, S), (-7.9, S), (-7.9, N), (W, N)], LOW, GRAVEL)
    face = ashlar("c8bca9")
    y0, x1 = -20.2, 49.1
    # Parapet and gutter of the 1928 store, then a shallow slope to the flat.
    a, b = (-7.9, y0), (x1, y0)
    m.quad((*a, LEDGE), (*b, LEDGE), (*b, COPING), (*a, COPING), face)
    m.quad((*b, LEDGE), (x1, N, LEDGE), (x1, N, COPING), (*b, COPING), face)
    i, j, u, v = -19.6, 48.5, -15.9, 44.2
    m.quad((v, N, LOW), (-7.9, N, LOW), (-7.9, N, ROOF), (v, N, ROOF), STUCCO)
    m.quad((x1, N, LOW), (v, N, LOW), (v, N, ROOF), (x1, N, COPING), STUCCO)
    m.quad((-7.9, N, LOW), (-7.9, u, LOW), (-7.9, u, ROOF), (-7.9, N, ROOF), STUCCO)
    m.quad((-7.9, u, LOW), (-7.9, i, LOW), (-7.9, i, 41.95), (-7.9, u, ROOF), STUCCO)
    m.quad((*a, COPING), (*b, COPING), (j, i, COPING), (-7.9, i, COPING), SHADE)
    m.quad((*b, COPING), (x1, N, COPING), (j, N, COPING), (j, i, COPING), SHADE)
    m.quad((-7.9, i, 41.95), (j, i, 41.95), (v, u, ROOF), (-7.9, u, ROOF), DECK)
    m.quad((j, i, 41.95), (j, 16.7, 41.95), (v, 16.7, ROOF), (v, u, ROOF), DECK)
    m.cap([(-7.9, u), (v, u), (v, N), (-7.9, N)], ROOF, DECK)
    # A light well cuts the northeast corner down to the lower level.
    p, q = 46.3, 42.6
    m.quad((p, 16.7, q), (p, N, q), (v, N, ROOF), (v, 16.7, ROOF), DECK)
    m.quad((p, 16.7, LOW), (j, 16.7, LOW), (j, N, LOW), (p, N, LOW), "74766f")
    m.quad((p, N, LOW), (p, 16.7, LOW), (p, 16.7, q), (p, N, q), STUCCO)
    m.quad((j, 16.7, LOW), (p, 16.7, LOW), (p, 16.7, q), (j, 16.7, 41.95), STUCCO)
    m.quad((j, 16.7, LOW), (j, N, LOW), (j, N, COPING), (j, 16.7, COPING), STUCCO)

    # The red roof along O'Farrell and the plain parapet of the wing.
    block(m, -46.4, -14.3, -19.6, -3.6, LOW, 42.4, STUCCO, "7d4a41")
    block(m, -14.3, -7.9, -19.6, -12.35, LOW, 41.8)
    block(m, W, -7.9, y0, -19.6, LOW, COPING, face, SHADE)
    block(m, W, W+.4, -19.6, -3.65, LOW, COPING, STUCCO, SHADE)
    block(m, W, W+.4, 6.35, N, LOW, COPING, STUCCO, SHADE)

    # Penthouses, plinths and tanks.
    block(m, W, -43.6, -3.65, 6.35, LOW, 42.7, "dcdad2", "e0dfd9")
    block(m, -30.2, -7.9, 12.9, N, LOW, 43.1)
    block(m, -27.3, -14.2, 13.9, N, 43.1, 49.3, "d9d7cf", "c5c6c2")
    block(m, -8.1, 0, 15.2, N, 43.1, 48.4)
    block(m, 0, 8.6, 14, N, ROOF, 48, "d9d7cf")
    block(m, -7.85, -.1, 3.6, 10.3, ROOF, 47.4)
    block(m, -7.4, 1.9, 10.3, 13.4, ROOF, 46.2)
    block(m, -15, -7.9, -3.65, 3.85, LOW, 47.4)
    block(m, -7.85, 7.9, -13.05, 3.6, ROOF, 47.5, "dedcd4", "c7cac5")
    block(m, 12.1, 25.9, -3.45, 10.25, ROOF, 47.4, "d9d7cf", "b9bbb6")
    n = 20 if m.detail else 10
    m.column(-3.7, 6.65, 47.4, 3.05, 5.75, "c9c7bd", n, cap="b9b7ae")
    m.column(-11.5, .25, 47.4, 2.65, 5.65, "c9c7bd", n, cap="b9b7ae")
    for x in (17.3, 20.8):
        m.column(x, 6.35, 47.4, 1.65, 3.45, metal("a8a49a"), n, cap="8d6f5d")
    # Large ducts and air handlers on the low deck.
    block(m, -41.6, -38.7, 5.15, 14.5, LOW, 41.85, metal("b7b9b5"))
    block(m, -35, -32.4, 5.15, 14.5, LOW, 41.85, metal("b7b9b5"))
    block(m, -40.4, -33.7, 15.5, 20.1, LOW, 43.2, "b9b9b1")
    block(m, -26.2, -21.8, -3.25, 3.65, LOW, 43.3, "c2c1b8")
    if not m.detail:
        return
    block(m, -48.7, -46.1, 17.4, 20.1, LOW, 43.8, "b9b9b1")
    block(m, -30.2, -29.6, -3, 12.9, LOW, 41.5)
    block(m, -29.6, -27.4, -3.1, 3, LOW, 41.8, "aaaba5")
    block(m, -20.4, -18.9, 5.9, 8.4, LOW, 40.5, "aaaba5")
    for x in (-18.3, -16.4):
        m.beam((x, -3, 39.2), (x, 12.5, 39.2), .3, metal("bfc1bd"), 6)
    block(m, 19.2, 21.2, .7, 3.1, 47.4, 48.7, "b3b5b0")
    block(m, 15.6, 25.1, 11, 12.4, ROOF, 45, metal("b3b5b0"))
    for x, y in ((41.8, 5), (41.8, 8.1)):
        block(m, x-.7, x+.7, y-.7, y+.7, ROOF, 44, "b3b5b0")
    # An open frame around the equipment on the east roof.
    block(m, 33.9, 36.1, 4.4, 9, ROOF, 44.5, metal("9da19e"))
    ring = [(32.9, 3.25), (37.1, 3.25), (37.1, 10.1), (32.9, 10.1)]
    for x, y in ring:
        m.beam((x, y, ROOF), (x, y, 45.9), .1, BLACK, 4)
    m.edge(ring, 45.9, .11, BLACK, 4)
    for s, c in ((-5, 2), (0, 1), (4, 2)):  # fans on the south penthouse
        m.column(s, -4-c, 47.5, .5, .7, metal("a7a9a5"), 8)


def corner(m):
    """A blank blade sign and a clock hang from the street corner."""
    a, k = -pi/4, .5**.5
    def at(d): return E+d*k, S-d*k
    m.box(*at(2.15), 10.2, 2.3, .72, 14.5, metal("5a3a35"), a)
    for z in (11.3, 15.3, 19.3, 23.3):
        m.box(*at(.55), z, 1.3, .4, .5, metal("5a3a35"), a)
    m.box(E-.25, S+.25, -3, 1.1, 1.1, 6.3, BLACK)
    m.box(*at(2.15), 7.1, 1.5, 1.5, 2.25, BLACK)
    m.column(*at(2.15), 9.35, .95, .5, BLACK, 4, .3, phase=pi/4)
    if m.detail:
        x, y = at(2.15)
        for i in range(4):
            c, s = round(cos(i*pi/2)), round(sin(i*pi/2))
            def face(u, z, out): return x+c*out-s*u, y+s*out+c*u, z
            ring = [(.62*cos(pi*j/7), 8.3+.62*sin(pi*j/7)) for j in range(14)]
            for (u, z), (v, t) in zip(ring, ring[1:]+ring[:1]):
                m.tri(face(0, 8.3, .8), face(u, z, .8), face(v, t, .8), washed("eeeade"))
            m.quad(face(-.05, 8.3, .85), face(.05, 8.3, .85), face(.05, 8.78, .85), face(-.05, 8.78, .85), "282a2b")
            m.quad(face(0, 8.25, .85), face(.36, 8.25, .85), face(.36, 8.35, .85), face(0, 8.35, .85), "282a2b")
        m.beam((48.4, -19.5, COPING), (48.4, -19.5, 47.5), .07, metal("c5c2b8"), 5)


def checker(w, a, b):
    """Raised terra cotta squares on the parapet, set out like a chessboard."""
    n = round((b-a)/1.55)
    for row in range(3):
        for i in range(n):
            w.panel(a+(b-a)*(i+.5+(row % 2)*.5-.25)/n, 39.35+row*.86, .6, .6, PALE, .06)


def build(m):
    south, east = m.wall((W, S), (E, S)), m.wall((E, S), (E, N))
    for (a, b), tint in zip(((PLAN[0], PLAN[1]), (PLAN[1], PLAN[2]), (PLAN[2], PLAN[3]),
                             (PLAN[3], PLAN[0])), (STONE, STONE, STUCCO, STUCCO)):
        m.quad((*a, -3), (*b, -3), (*b, LEDGE), (*a, LEDGE), tint)
    for w, a, b in ((south, (-7.9, -20.2), (49.1, -20.2)), (east, (49.1, -20.2), (49.1, N))):
        m.quad((*w.xy(w.length), LEDGE), (*b, LEDGE), (*a, LEDGE),
               (*w.xy(42.85 if w is south else 0), LEDGE), SHADE)

    wing = [x-W for x in WING]
    store = [x-W for x in SOUTH]
    stockton = [y-S for y in EAST]
    facade(south, [.9]+wing, (0, 43.6), "wing", False)
    facade(south, store, (43.6, south.length), "store", True)
    facade(east, stockton, (0, east.length), "stockton", True)
    street_level(south, [.6]+wing[:-1]+[43.5]+store[1:], "south")
    street_level(east, stockton, "east")
    awning(south, -24.4-W, 5.2, 3.9, 2.9, 5.3)
    awning(south, 28.9-W, 5.4, 3.7, 2.7, 4.75)
    awning(east, -.05-S, 6.2, 4.3, 3, 5.4)
    roofs(m)
    corner(m)
    if m.detail:
        checker(m.wall((W, -20.2), (49.1, -20.2)), .5, 99.3)
        checker(m.wall((49.1, -20.2), (49.1, N)), .5, 40.4)
