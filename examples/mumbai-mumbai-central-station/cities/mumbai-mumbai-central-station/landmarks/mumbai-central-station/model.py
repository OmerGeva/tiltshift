"""Mumbai Central, 1930. Entrance front on the negative Y side, trains leave along +X (north)."""
from math import pi, sqrt
from art import glass, lit, pavers, warm, washed

PLACE = dict(
    name="Mumbai Central Station", at=[72.81941140, 18.96997281], angle=84.3,
    group="attraction", view=[20, -12, 8, 18.05, 58, -50], detail=70,
    replace=[[(-20.8, -35), (15.8, -35), (15.8, -38.6), (200, -38.6),
              (200, 27.4), (103, 27.4), (103, 34.1), (-20.8, 34.1)]],
    lot=dict(ground=[(-22, -41), (75, -41), (75, -39.3), (200.8, -39.3),
                     (200.8, 28), (104, 28), (104, 35.1), (-22, 35.1)], surface="plaza"),
)

# Plan lines from the footprint record. Heights are estimates.
WEST, EAST, SOUTH, NORTH = 34.1, -31, -20.8, 20.3
DEEP = 10          # each end pavilion
TOP = 21.5
SHED = 103         # north end of the tall train shed
END = 200          # north end of the platform canopies

WHITE = "eeeae0"
PLAIN = "eeeae0"
TRIM = "faf6ec"
RED = "9c3a35"
DARK = glass("34434b")
STEEL = "7e8b92"
BLUE, PALE = "8fa9b8", "cdd0ca"


def rise(u):
    """Low four-centred arch with a slight point, on -1..1."""
    u = min(1, abs(u))
    return .87 * sqrt(1 - u * u) + .13 * (1 - u)


def arched(w, s, z, half, high, tint, out, a=-1, b=1, n=12):
    """Vertical strips under one shared arch curve, from a to b."""
    for i in range(n):
        u, v = a + (b - a) * i / n, a + (b - a) * (i + 1) / n
        w.model.quad(w.pt(s + u * half, z, out), w.pt(s + v * half, z, out),
                     w.pt(s + v * half, z + high * rise(v), out),
                     w.pt(s + u * half, z + high * rise(u), out), tint)


def great_window(m, w, s, z, tints):
    n = 12 if m.detail else 6
    arched(w, s, z - .35, 9, 6.6, TRIM, .2, n=2 * n)
    for (a, b), tint in zip([(-.985, -.5), (-.41, .41), (.5, .985)], tints):
        arched(w, s, z, 8.3, 5.65, tint, .3, a, b, n)
    w.box(s, z - .55, 18.4, .5, .3, TRIM, .25)
    if m.detail:
        for u in (-.86, -.74, -.62, -.27, -.137, 0, .137, .27, .62, .74, .86):
            w.panel(s + u * 8.3, z, .09, 5.65 * rise(u) - .05, "c9cfc6", .36)
        for k in (1.5, 3):
            for a, b in ((-.84, -.5), (-.41, .41), (.5, .84)):
                w.panel(s + (a + b) * 4.15, z + k, (b - a) * 8.3, .09, "c9cfc6", .37)


def pointed(m, w, s, z, width, high, tint=DARK):
    arched(w, s, z + high * .6, width / 2, high * .4, tint, .12, n=6 if m.detail else 2)
    w.panel(s, z, width, high * .6, tint, .12)


def small(m, w, s, z, lamp, width=1.2, high=2):
    w.panel(s, z, width, high, warm("7b8b8d") if lamp else DARK, .1)
    if m.detail:
        w.panel(s, z, .08, high, TRIM, .14)
        w.box(s, z - .14, width + .3, .3, .14, TRIM, .1)


def band(m, w, z, high, tint, deep=.3):
    w.box(w.length / 2, z, w.length + deep, deep, high, tint, 0)


def pylon(m, w, s):
    """Narrow red shaft with a pierced lattice and a small domed cap."""
    w.panel(s, .9, 2.1, 12.2, RED, .12)
    w.box(s, 12.4, 1.8, .7, 1, RED, .2)
    w.box(s, 12.2, 2.2, .9, .25, TRIM, .2)
    m.dome(*w.xy(s, .2), 13.4, .85, 1.35, RED, 12 if m.detail else 6, 4 if m.detail else 2)
    w.panel(s, 2.6, .95, 8.4, warm("d8cbb0"), .18)
    if m.detail:
        for i in range(12):
            w.panel(s, 2.9 + i * .69, .95, .16, "b9ac94", .23)
        w.panel(s, 2.6, .12, 8.4, "b9ac94", .24)


def pavilion(m, y0, y1):
    x, y, wide = (SOUTH + NORTH) / 2, (y0 + y1) / 2, NORTH - SOUTH
    m.box(x, y, 0, wide, y1 - y0, 15.4, WHITE, bottom=False)
    m.box(x, y, 15.4, wide - .7, y1 - y0 - .7, TOP - 16.1, WHITE, top="b9b4a8", bottom=False)
    # Parapet ring leaves the flat roof readable from above.
    for a in (y0 + .55, y1 - .55):
        m.box(x, a, TOP - .8, wide - .7, .4, .8, PLAIN, bottom=False)
    for a in (SOUTH + .55, NORTH - .55):
        m.box(a, y, TOP - .8, .4, y1 - y0 - 1.5, .8, PLAIN, bottom=False)


def front(m):
    w = m.wall((SOUTH, EAST), (NORTH, EAST))
    mid = w.length / 2
    w.panel(mid, 5.4, 22.6, 8.2, RED, .1)
    great_window(m, w, mid, 6.4, [glass("93a89f"), warm("a3b8ac"), glass("93a89f")])
    w.clock(mid, 9.3, .95, .5, washed("fff2d0")) if m.detail else w.panel(mid, 8.45, 1.7, 1.7, washed("fff2d0"), .5)
    for d in (-9.6, 9.6):
        m.beam(w.pt(mid + d, 12.1, .1), w.pt(mid + d, 12.1, .3), .75, TRIM, 14 if m.detail else 6)
        cap = [w.pt(mid + d + .75 * u, 12.1 + .75 * v, .31) for u, v in
               ((-1, 0), (-.5, -.87), (.5, -.87), (1, 0), (.5, .87), (-.5, .87))]
        for i in range(1, 5):
            m.tri(cap[0], cap[i], cap[i + 1], TRIM)
    for d in (-16.7, 16.7):
        pylon(m, w, mid + d)
    band(m, w, 15.05, .4, RED, .5)
    band(m, w, 15.45, .35, TRIM, 1)
    band(m, w, 20.1, .22, RED, .3)
    a = m.wall((SOUTH, EAST + .35), (NORTH, EAST + .35))
    for i in range(9):
        small(m, a, mid + (i - 4) * 3.85, 16.9, i in (2, 6, 8), 1.2, 2.2)
    # Blank panels stand where the roof lettering is mounted.
    for d in (-7, 7):
        w.box(mid + d, TOP, 8.2, .16, 1.25, "a44b45", -.5)
    w.box(mid, TOP, 1.9, .8, .75, "b5423c", -.6)
    m.ellipsoid(*w.xy(mid, -.6), TOP + 1.75, 1, 1, 1, lit("dfe8ea"), 14 if m.detail else 7, 8 if m.detail else 4)

    # Deep entrance canopy, columns and pierced screens.
    y = -34.9
    m.box(.2, -33, 5.1, 31.2, 4.4, .45, "c9c2b5")
    m.box(.2, -32.6, 5.55, 28, 3.2, .85, WHITE, top="aaa59a", bottom=False)
    m.box(.2, y - .22, 5.05, 31.4, .16, .55, RED)
    m.box(.2, -32.9, 0, 31, 3.9, .14, "b8b1a5")
    p = m.wall((-15.4, -31), (15.8, -31))
    for i in range(7):
        s = 5.4 + i * 3.4
        if i % 2:
            p.panel(s, .15, 2.7, 4.3, warm("9fb8b6"), .12)
        else:
            p.panel(s, .15, 2.6, 4.3, "6f8f9c", .12)
            if m.detail:
                for k in range(1, 8):
                    p.panel(s, .15 + k * .54, 2.6, .1, "d7dcd6", .17)
                for k in range(-2, 3):
                    p.panel(s + k * .5, .15, .1, 4.3, "d7dcd6", .18)
    for i in range(6):
        cx, cy = p.xy(7.1 + i * 3.4, 3.2)
        m.column(cx, cy, .14, .34, 4.95, TRIM, 10 if m.detail else 5, cap=False)
        if m.detail:
            m.box(cx, cy, 4.45, 1.05, 1.05, .6, TRIM)
            m.box(cx, cy, .14, .9, .9, .5, RED)
    for s in (2.1, 29.1):
        m.box(*p.xy(s, 1.9), .14, 4, 3.6, 4.95, WHITE, top=False, bottom=False)
        m.light(*p.xy(s, 4.1), 3.8, 5, "ffca8c", True)
    for s in (10.5, 15.6, 20.7):
        m.light(*p.xy(s, 2.4), 4.5, 5, "e9efe6")
    for x in (-18.6, 18.2):
        m.light(x, EAST - 1.5, 7, 8, "ffd3a0")


def rear(m):
    w = m.wall((NORTH, WEST), (SOUTH, WEST))
    mid = w.length / 2
    w.panel(mid, .8, 23.6, 12.7, RED, .08)
    w.panel(mid, .2, 21.4, 5.5, PLAIN, .14)
    great_window(m, w, mid, 6.4, [glass("6f8b89"), warm("7e9c98"), glass("6f8b89")])
    if m.detail:
        for d in (-5.4, 0, 5.4):
            for q in (-1, 1):
                w.panel(mid + d + q * .95, 6.7, .3, 2.7 if d else 4.4, "a8504c", .33)
    for z in (13.9, 17.55, 20.75):
        band(m, w, z, .3, RED, .25)
    a = m.wall((NORTH, WEST - .35), (SOUTH, WEST - .35))
    for row, z in enumerate((15.45, 18.5)):
        for i in range(14):
            small(m, a, 1.9 + i * 2.87, z, (i * 5 + row * 3) % 11 in (2, 7), 1.05, 1.75)
            if m.detail and i % 3:
                a.box(1.9 + i * 2.87, z - .1, .75, .5, .5, "c5c6c0", .35)
        w.box(mid, z + 1.95, w.length - 1.5, .9, .1, "5a6a78", .25)
    for d in (-15.8, 15.8):
        pointed(m, w, mid + d, 6.5, 1.5, 3.5)
        w.panel(mid + d, 3.6, 1.8, 2, RED, .12)
        w.panel(mid + d, .9, 1.4, 1.9, DARK, .12)
    w.box(mid + 5, TOP - .1, 25, .18, 1.9, "e4e1d9", -.5)


def returns(m):
    """End walls of both pavilions, facing south and north."""
    for y0, y1, seed in ((EAST, EAST + DEEP, 0), (WEST - DEEP, WEST, 3)):
        south = m.wall((SOUTH, y1), (SOUTH, y0))
        north = m.wall((NORTH, y0), (NORTH, y1))
        for k, w in enumerate((south, north)):
            for z in (15.05, 20.1):
                band(m, w, z, .3, RED, .24)
            up = m.wall((SOUTH + .35, y1), (SOUTH + .35, y0)) if not k else m.wall((NORTH - .35, y0), (NORTH - .35, y1))
            rows = ((16.7, up), (13, w)) if seed == 0 else ((18.4, up), (15.55, up), (12.4, w))
            for r, (z, face) in enumerate(rows):
                for i in range(3):
                    small(m, face, 2.1 + i * 2.9, z, (i + r * 2 + k + seed) % 7 == 3, 1, 1.75)


def slope(m, x0, x1, ya, za, yb, zb, tints, n):
    for i in range(n):
        a, b = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n
        m.quad((a, ya, za), (b, ya, za), (b, yb, zb), (a, yb, zb), tints[i % len(tints)])


def post(m, w, s, z, width, high, out):
    """A full post up close, a flat strip in the overview."""
    if m.detail:
        w.box(s, z, width, .4, high, STEEL, out)
    else:
        w.panel(s, z, width, high, STEEL, out + .2)


def concourse(m):
    """Steel-trussed hall between the two pavilions, with side lunettes."""
    y0, y1 = EAST + DEEP, WEST - DEEP
    ridge, x = 16.6, (SOUTH + NORTH) / 2
    tint = ["b8af9e", "b1a897"]
    m.box(x, (y0 + y1) / 2, 0, NORTH - SOUTH, y1 - y0, 11.6, WHITE, top=False, bottom=False)
    n = 10
    for i in range(n):
        a, b = y0 + (y1 - y0) * i / n, y0 + (y1 - y0) * (i + 1) / n
        m.quad((SOUTH - .5, a, 11.5), (x, a, ridge), (x, b, ridge), (SOUTH - .5, b, 11.5), tint[i % 2])
        m.quad((x, a, ridge), (NORTH + .5, a, 11.5), (NORTH + .5, b, 11.5), (x, b, ridge), tint[i % 2])
    m.box(x, (y0 + y1) / 2, ridge - .35, 2.4, y1 - y0 - 6, .95, "a29985")
    w = m.wall((SOUTH, y1), (SOUTH, y0))
    band(m, w, 7.2, .35, RED)
    for i in range(5):
        s = w.length * (i + .5) / 5
        arched(w, s, 7.9, 3.2, 2.9, TRIM, .08, n=10 if m.detail else 5)
        for a, b in ((-.95, -.36), (-.29, .29), (.36, .95)):
            arched(w, s, 8.1, 2.95, 2.45, DARK if (i + (a > 0)) % 3 else warm("8d9b95"), .14, a, b, 4 if m.detail else 2)
        for d in (-1.8, 1.8):
            pointed(m, w, s + d, 1.4, 1.7, 3.9, warm("7b8b8d") if (i * 2 + (d > 0)) % 5 == 1 else DARK)
    # North lunettes sit above the shed roof line.
    for y in ((EAST + WEST) / 2 - 12, (EAST + WEST) / 2 + 12):
        m.box(NORTH - 3, y, 11.4, 7, 7.4, 1.6, PLAIN, top="a29985", bottom=False)
    if m.detail:
        for y in (y0 + 6, y1 - 6):
            m.column(x + 8, y, 14, .5, 1.6, "8f887a", 8)


def wing(m):
    """Two-storey offices beside platform one, with a red-lined veranda."""
    x0, x1, y0, y1 = NORTH, 74, -36, -28
    m.box((x0 + x1) / 2, (y0 + y1) / 2, 0, x1 - x0, y1 - y0, 10.4, WHITE, top="b1ab9e", bottom=False)
    m.box(45, -37.2, 4.3, 58, 2.7, .3, "c9c2b5")
    m.box(45, -38.55, 4.2, 58, .12, .5, RED)
    w = m.wall((x0, y0), (x1, y0))
    band(m, w, 9.3, .28, RED, .3)
    band(m, w, 10.4, .5, PLAIN, .35)
    for i in range(12):
        s = 2.3 + i * 4.47
        w.panel(s, .2, 2.1, 3.1, warm("8f9f9c") if i in (3, 8) else DARK, .1)
        pointed(m, w, s, 5.6, 1.9, 3, warm("7b8b8d") if i in (1, 6, 10) else DARK)
        cx, cy = w.xy(s + 2.2, 2.2)
        if cx < 74:
            if m.detail:
                m.box(cx, cy, 0, .28, .28, 4.3, TRIM, top=False, bottom=False)
            else:
                w.panel(s + 2.2, 0, .28, 4.3, TRIM, 2.3)
        if m.detail:
            w.panel(s, 5.6, .09, 2.9, TRIM, .16)
            w.panel(s, 7.1, 1.9, .09, TRIM, .16)
            w.box(s, 5.42, 2.3, .35, .16, TRIM, .12)
    for x in (32, 47, 62):
        m.light(x, -37.3, 3.9, 4, "ffcf97")


def shed(m):
    """Two pitched spans over the tracks with a lower aisle on each side."""
    x0, x1 = NORTH + .1, SHED
    n = 26
    stripe = [BLUE, PALE]
    for a, b in ((-21, 1.5), (1.5, 24)):
        c = (a + b) / 2
        slope(m, x0, x1, a, 9.7, c, 13.6, stripe, n)
        slope(m, x0, x1, c, 13.6, b, 9.7, stripe, n)
        m.box((x0 + x1) / 2, c, 13.45, x1 - x0 - 4, 1.7, .65, "a8b3b5", bottom=False)
        # Sheeted north gable above the open track mouth.
        m.quad((x1, a, 5.2), (x1, b, 5.2), (x1, b, 9.7), (x1, a, 9.7), "a9c3cf")
        m.tri((x1, a, 9.7), (x1, b, 9.7), (x1, c, 13.6), "a9c3cf")
        m.quad((x1 - 3, a, 0), (x1 - 3, b, 0), (x1 - 3, b, 5.2), (x1 - 3, a, 5.2), "39434a")
        for i in range(9 if m.detail else 5):
            y = a + (b - a) * i / (8 if m.detail else 4)
            high = 4.4 + 3.8 * (1 - abs(y - c) / (c - a))
            m.quad((x1 + .16, y - .12, 5.2), (x1 + .16, y + .12, 5.2),
                   (x1 + .16, y + .12, 5.2 + high), (x1 + .16, y - .12, 5.2 + high), STEEL)
    slope(m, x0, 74, -28.2, 8.1, -21, 9.1, stripe, 17)
    slope(m, 74, x1, -38.4, 7.3, -21, 9.1, stripe, 9)
    slope(m, x0, x1, 24, 9.1, WEST, 7.6, stripe, n)
    # Gutters close the small steps between tall spans and aisles.
    for y, out in ((-21, -1), (24, 1)):
        m.box((x0 + x1) / 2, y + out * .05, 9, x1 - x0, .2, .8, STEEL)
    for y0, y1, z0, z1 in ((-38.4, -21, 7.3, 9.1), (24, WEST, 9.1, 7.6)):
        m.quad((x1, y0, 5), (x1, y1, 5), (x1, y1, z1), (x1, y0, z0), "a9c3cf")
        m.quad((x1 - 3, y0, 0), (x1 - 3, y1, 0), (x1 - 3, y1, 5), (x1 - 3, y0, 5), "39434a")
    # Track side: masonry base, open glazing band and steel posts.
    for w, high, inset in ((m.wall((x1, WEST), (x0, WEST)), 7.6, .5),
                           (m.wall((74, -38.4), (x1, -38.4)), 7.3, .5)):
        w.panel(w.length / 2, 0, w.length, high, "46525a", -inset)
        w.box(w.length / 2, 0, w.length, .3, 2.6, PLAIN, -.2)
        w.box(w.length / 2, high - .5, w.length, .25, .5, STEEL, -.1)
        k = round(w.length / 5.2)
        for i in range(k + 1):
            post(m, w, .2 + (w.length - .4) * i / k, 0, .35, high, -.05)
        for i in range(k):
            s = .2 + (w.length - .4) * (i + .5) / k
            if i % 4 == 1:
                w.panel(s, 3, 2.6, 1.5, warm("8d9b95"), -inset + .1)
            if m.detail:
                w.model.beam(w.pt(s - 2.4, 5, -.1), w.pt(s, high - .5, -.1), .07, STEEL, 3)
                w.model.beam(w.pt(s, high - .5, -.1), w.pt(s + 2.4, 5, -.1), .07, STEEL, 3)


def canopies(m):
    """Lower platform roofs beyond the shed."""
    x0, x1 = SHED, END
    m.box((x0 + x1) / 2, -5.5, .02, x1 - x0, 65.5, .08, "8b857b", bottom=False)
    for y, half in ((-33.6, 4.6), (-21, 4.8), (1.5, 4.8), (22.4, 4.8)):
        m.box((x0 + x1) / 2, y, .1, x1 - x0, 2 * half - 1.2, .85, "b0a99c", bottom=False)
        slope(m, x0 + .2, x1, y - half, 4.7, y, 5.5, [BLUE, PALE], 16)
        slope(m, x0 + .2, x1, y, 5.5, y + half, 4.7, [BLUE, PALE], 16)
        for x in (x0 + .2, x1):
            tri = [(x, y - half, 4.7), (x, y + half, 4.7), (x, y, 5.5)]
            m.tri(*(tri if x == x1 else tri[::-1]), STEEL)
        for q in (-1, 1):
            m.box((x0 + x1) / 2, y + q * half, 4.5, x1 - x0, .14, .25, STEEL, top=False, bottom=False)
        for i in range(10 if m.detail else 4):
            x = x0 + 5 + i * (87 / (9 if m.detail else 3))
            m.box(x, y, .95, .35, .35, 4.3, STEEL, top=False, bottom=False)
    for y in (-28.9, -27.4, -15, -13.5, -6.5, -5, 7.8, 9.3, 14.6, 16.1):
        if m.detail:
            m.box((x0 + x1) / 2, y, .1, x1 - x0, .1, .14, "6b5a50", bottom=False)


def rooftop(m):
    for y, spots in ((EAST + DEEP / 2, (-13, 11)), (WEST - DEEP / 2, (-9, 14))):
        for x in spots:
            m.box(x, y + 1, TOP - .7, 4, 3.2, 2, PLAIN, top="c4bfb3", bottom=False)
        if m.detail:
            for d in (-3.6, -1.6, 3):
                m.column(spots[0] + 8 + d, y + 1.6, TOP - .7, .75, 1.5, "39444a", 10)
            for i in range(5):
                m.box(-3 + i * 2.6, y - 1.8, TOP - .7, 1.1, .8, .8, "b9bcb8")


def build(m):
    m.box(-1, -36.6, .02, 41, 8.4, .07, pavers("b9b2a6"), bottom=False)
    pavilion(m, EAST, EAST + DEEP)
    pavilion(m, WEST - DEEP, WEST)
    front(m)
    rear(m)
    returns(m)
    concourse(m)
    wing(m)
    shed(m)
    canopies(m)
    rooftop(m)
