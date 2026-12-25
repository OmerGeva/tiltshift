"""College Park, the former Eaton's College Street store in Toronto.

+X runs north along Yonge Street, so Yonge is on the negative Y side and
College Street crosses the +X end. Plan points come from the City massing.
"""

from math import cos, hypot, pi, sin
from zlib import crc32

from art import ashlar, brass, glass, leaf, metal, warm

# Survey rings, all counterclockwise.
SE, NE, NW = (7.93, -34.21), (70.74, -34.16), (72.51, 39.74)
SW, SI, SJ = (-2.16, 41.53), (-2.69, 19.94), (9.21, 19.65)
STORE = [SE, NE, NW, SW, SI, SJ]
ATTIC = [(8.0, -31.2), (67.72, -31.16), (69.42, 39.82), SW, SI, SJ]
W0, W1, W2, W3 = (-83.16, -34.28), (7.93, -34.21), (8.38, -15.56), (-78.26, -13.49)
W4, W5, W6 = (-78.12, -7.7), (-82.53, -7.58), (-82.23, 5.06)
A2 = (8.81, 2.88)
LINK = [(-3.09, 3.17), A2, SJ, SI]

PLACE = dict(
    name="College Park",
    at=[-79.38337847, 43.66053002],
    angle=107.6,
    group="attraction",
    view=[2, 0, 20, 17.75, 56, -133],
    detail=52,
    replace=[[W0, SE, NE, NW, SW, SI, (-3.09, 3.17), W6]],
    lot=dict(
        ground=[(-84.4, -35.4), (71.9, -35.4), (73.7, 40.9), (-3.3, 42.7),
                (-3.9, 6.2), (-83.4, 6.2)],
        surface="plaza",
    ),
)

# Heights above the pavement. Only TOP is surveyed.
STRING, CAPITAL, CORNICE, ATTIC_TOP, TOP = 9.6, 31.2, 37.0, 46.0, 56.2
WING, FLATS = 16.2, 44.6

STONE = ashlar("d9ccb3")
SMOOTH = "dfd3bb"
SHADE = "bfb199"
CARVED = "a99b83"
GRANITE = "4a403c"
BRONZE = metal("4d5a52")
CREST = "5d5f58"
CONCRETE = "cdbda3"
ROOF_RED = "79605a"
GRAVEL = "aaa297"
STEEL = metal("8b5647")
DUCT = metal("b9bbb8")
DARK = glass("3c4a50")
GLOW = warm("5c6467")


def chance(*key):
    return crc32(repr(key).encode()) % 100


def ledge(m, path, depth, z, h, tint):
    """A mitred projecting course along an open run of walls."""
    out = []
    for i, p in enumerate(path):
        near = [(path[j], path[j + 1]) for j in (i - 1, i) if 0 <= j < len(path) - 1]
        n = []
        for a, b in near:
            d = hypot(b[0] - a[0], b[1] - a[1])
            n.append(((b[1] - a[1]) / d, (a[0] - b[0]) / d))
        u, v = sum(q[0] for q in n) / len(n), sum(q[1] for q in n) / len(n)
        k = depth / (u * u + v * v)
        out.append((p[0] + u * k, p[1] + v * k))
    for a, b, c, d in zip(path, path[1:], out, out[1:]):
        m.quad((*c, z), (*d, z), (*d, z + h), (*c, z + h), tint)
        m.quad((*a, z + h), (*c, z + h), (*d, z + h), (*b, z + h), tint)
        m.quad((*a, z), (*b, z), (*d, z), (*c, z), tint)
    a, c = path[0], out[0]
    m.quad((*a, z), (*c, z), (*c, z + h), (*a, z + h), tint)
    a, c = path[-1], out[-1]
    m.quad((*c, z), (*a, z), (*a, z + h), (*c, z + h), tint)
    return out


def crest(m, path, z):
    """Dark anthemion cresting, as a low rail and simple leaves."""
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        w.box(w.length / 2, z, w.length, 0.16, 0.42, CREST, out=-0.15)
        if m.detail:
            n = round(w.length / 1.35)
            for i in range(n):
                s, tall = w.length * (i + 0.5) / n, 1.15 if i % 2 else 0.8
                p, q, r = w.pt(s - 0.55, z + 0.35, -0.15), w.pt(s + 0.55, z + 0.35, -0.15), w.pt(s, z + tall, -0.15)
                m.tri(p, q, r, CREST)
                m.tri(q, p, r, CREST)


def dentils(m, a, b, z, out):
    if m.detail:
        w = m.wall(a, b)
        w.row(round(w.length / 1.15), z, 0.42, 0.5, CARVED, 0.3, out)


def shop(m, w, s, width, key):
    """Bronze shopfront with no lettering."""
    w.panel(s, 0, width, 6.2, GRANITE, 0.08)
    n = max(2, round(width / 2.1))
    pane = (width - 0.7) / n
    for i in range(n):
        x = s - width / 2 + 0.35 + pane * (i + 0.5)
        w.panel(x, 0.6, pane - 0.16, 3.5, GLOW if chance(key, i) < 52 else DARK, 0.16)
    w.panel(s, 4.3, width - 0.7, 1.0, glass("2f3b3d"), 0.16)
    if m.detail:
        w.box(s, 5.75, width + 0.1, 0.36, 0.4, BRONZE, 0.1)


def portal(m, w, s, width=6.4):
    """Classical stone surround, brass doors and a blank curved canopy."""
    w.box(s, 0, width + 2.2, 0.7, 8.1, SMOOTH, 0.05)
    w.panel(s, 0.05, width - 0.6, 6.5, GRANITE, 0.45)
    w.panel(s, 0.1, width - 1.2, 3.1, warm("8b7a58"), 0.52)
    w.panel(s, 4.4, width - 1.2, 1.8, DARK, 0.52)
    canopy(m, w, s, width - 0.7, 3.6, 0.45)
    if m.detail:
        w.box(s, 7.7, width + 2.8, 1.1, 0.4, SMOOTH, 0.1)
        for i in range(7):
            w.panel(s + (i / 6 - 0.5) * (width - 1.2), 0.1, 0.13, 3.1, brass("b18b49"), 0.6)


def canopy(m, w, s, width, z, out):
    n = 8 if m.detail else 4
    arc = [(s - width / 2 * cos(pi * i / n), out + 1.5 * sin(pi * i / n)) for i in range(n + 1)]
    for (a, c), (b, d) in zip(arc, arc[1:]):
        p, q = w.xy(a, c), w.xy(b, d)
        m.quad((*p, z), (*q, z), (*q, z + 0.6), (*p, z + 0.6), metal("aeb1af"))
        m.quad((*q, z), (*p, z), (*p, z + 0.6), (*q, z + 0.6), metal("85898a"))
    m.light(*w.xy(s, out + 1), z - 0.2, 4.5, "ffd09a")


def giant_order(m, a, b, bays, doors, side):
    """Four floors of triple windows between fluted pilasters."""
    w = m.wall(a, b)
    end = 1.75
    pitch = (w.length - 2 * end) / bays
    z0, rise = STRING + 0.45, 5.2
    for i in range(bays + 1):
        s = end + pitch * i
        wide = 3.5 if i in (0, bays) else 2.9
        w.box(s, STRING, wide, 1.0, CAPITAL - STRING, STONE, out=-0.5, top=False)
        # Paired scrolls read as one capital from street distance.
        w.box(s, CAPITAL - 1.15, wide + 0.3, 1.2, 0.85, SMOOTH, out=-0.5)
        if m.detail:
            for d in (-1, 1):
                w.panel(s + d * (wide / 2 - 0.25), CAPITAL - 1.1, 0.55, 0.7, CARVED, 0.14)
            for f in range(5):
                w.panel(s + (f - 2) * wide / 6.2, STRING + 0.9, 0.16, 18.9, SHADE, 0.03)
            w.box(s, STRING - 0.95, 0.75, 0.7, 0.7, BRONZE, 0.3)
    for i in range(bays):
        s = end + pitch * (i + 0.5)
        clear = pitch - 2.9
        pane = clear / 3
        w.panel(s, z0, clear, 20.7, DARK, -0.94)
        for floor in range(4):
            z = z0 + rise * floor
            for k in range(3):
                if chance(side, i, floor, k // 2) < 24:
                    w.panel(s + (k - 1) * pane, z + 0.1, pane - 0.3, 3.55, GLOW, -0.88)
            if floor < 3:
                w.panel(s, z + 3.65, clear, 1.55, SMOOTH, -0.8)
                if m.detail:
                    for k in range(3):
                        w.panel(s + (k - 1) * pane, z + 3.95, pane - 0.75, 0.95, SHADE, -0.75)
            if m.detail:
                w.panel(s, z + 2.55, clear, 0.12, BRONZE, -0.84)
        for d in (-0.5, 0.5):
            if m.detail:
                w.box(s + d * pane, z0, 0.5, 0.4, 20.7, SMOOTH, -0.72, top=False)
            else:
                w.panel(s + d * pane, z0, 0.5, 20.7, SMOOTH, -0.6)
        # Entablature roundels sit above the bay centres.
        medallion(m, w, s, 34.15, 0.95)
        if i in doors:
            portal(m, w, s)
        else:
            shop(m, w, s, pitch - 0.75, (side, i))


def medallion(m, w, s, z, r):
    n = 10 if m.detail else 6
    p = [w.pt(s + r * cos(2 * pi * i / n), z + r * sin(2 * pi * i / n), 0.09) for i in range(n)]
    for i in range(1, n - 1):
        m.tri(p[0], p[i], p[i + 1], CARVED)


def attic(m, a, b, bays, side):
    w = m.wall(a, b)
    pitch = w.length / bays
    for i in range(bays):
        s = pitch * (i + 0.5)
        single = i in (0, bays - 1)
        for d in ((0,) if single else (-1.1, 1.1)):
            lit_room = chance(side, "attic", i) < 34
            w.panel(s + d, 38.4, 1.5, 3.4, GLOW if lit_room else DARK, 0.06)
        if i:
            w.panel(pitch * i, 39.1, 1.35, 1.8, CARVED, 0.07)
        if m.detail and not single:
            w.panel(s, 43.05, 1.9, 0.6, CARVED, 0.1)
    if m.detail:
        w.panel(w.length / 2, 42.75, w.length - 1, 0.12, SHADE, 0.06)
        w.panel(w.length / 2, 43.85, w.length - 1, 0.12, SHADE, 0.06)


def side_windows(m, w, columns, floors, side, width=1.35):
    for s in columns:
        for z, h in floors:
            tint = GLOW if chance(side, round(s), z) < 27 else DARK
            w.panel(s, z, width, h, tint, 0.06)
            if m.detail:
                w.panel(s, z - 0.22, width + 0.3, 0.2, SHADE, 0.08)


def store(m):
    m.sides(STORE, 0, STORE, STRING, STONE)
    inner = [(7.93, -33.21), (69.76, -33.17), (71.51, 39.76), SW, SI, SJ]
    m.sides(inner, STRING, inner, CAPITAL, STONE)
    m.cap(STORE, STRING, SMOOTH)
    m.sides(STORE, CAPITAL, STORE, CORNICE, STONE)
    # Shadowed underside of the entablature above the recessed bays.
    for a, b, c, d in ((SE, NE, inner[1], inner[0]), (NE, NW, inner[2], inner[1])):
        m.quad((*a, CAPITAL), (*d, CAPITAL), (*c, CAPITAL), (*b, CAPITAL), SHADE)
    m.cap(STORE, CORNICE, GRAVEL)
    front = [SE, NE, NW]
    ledge(m, front, 0.4, STRING - 0.25, 0.4, SMOOTH)
    ledge(m, front, 0.25, 32.35, 0.3, SHADE)
    rim = ledge(m, front, 1.0, 36.3, 0.75, SMOOTH)
    crest(m, rim, 37.05)
    giant_order(m, SE, NE, 8, (1, 6), "yonge")
    giant_order(m, NE, NW, 9, (3, 7), "college")
    for a, b in ((SE, NE), (NE, NW)):
        dentils(m, a, b, 35.8, 0.16)

    m.sides(ATTIC, CORNICE, ATTIC, ATTIC_TOP, STONE)
    m.cap(ATTIC, ATTIC_TOP - 0.55, ROOF_RED)
    top = ATTIC[:3]
    ledge(m, top, 0.75, 44.35, 0.6, SMOOTH)
    rim = ledge(m, top, 0.4, ATTIC_TOP - 0.35, 0.35, SMOOTH)
    crest(m, rim, ATTIC_TOP)
    attic(m, ATTIC[0], ATTIC[1], 8, "yonge")
    attic(m, ATTIC[1], ATTIC[2], 9, "college")
    for a, b in ((ATTIC[0], ATTIC[1]), (ATTIC[1], ATTIC[2])):
        dentils(m, a, b, 43.9, 0.14)

    # Plain party walls, with grouped office windows near the streets.
    west = m.wall(NW, SW)
    floors = [(10.6 + 5.2 * i, 3.0) for i in range(5)] + [(38.4, 3.2)]
    side_windows(m, west, (5.4, 7.6, 9.8), floors, "west")
    south = m.wall(SJ, SE)
    floors = [(19.0 + 5.2 * i, 2.8) for i in range(4)] + [(39.2, 2.8)]
    side_windows(m, south, (37.4, 39.6, 41.8, 45.8, 48.0), floors, "south")
    court = m.wall(SI, SJ)
    side_windows(m, court, (3, 5.5, 8), [(16 + 5.2 * i, 2.2) for i in range(4)], "court")
    yard = m.wall(SW, SI)
    for i in range(6):
        yard.panel(2.1 + i * 3.5, 0.5, 2.9, 4.6, GLOW if chance("yard", i) < 40 else DARK, 0.06)


def wing_bay(m, w, s, width, key, door=False):
    if door:
        portal(m, w, s, 5.4)
    else:
        shop(m, w, s, width - 0.9, key)
    for d in (-1.35, 0, 1.35):
        w.panel(s + d, 7.0, 0.78, 1.7, GLOW if chance(key, "low") < 22 else DARK, 0.06)
    w.box(s - width / 2, STRING, 3.0, 0.5, 5.7, STONE, 0.2)
    n = 3
    for k in range(n):
        x = s + (k - 1) * 1.72
        w.panel(x, 10.2, 1.15, 3.2, GLOW if chance(key, k // 2) < 24 else DARK, 0.06)
        if m.detail:
            w.box(x + 0.86, 10.1, 0.3, 0.3, 5.0, SMOOTH, 0.1, top=False)
            for f in (-0.3, 0, 0.3):
                w.panel(x + f, 13.7, 0.11, 1.35, SHADE, 0.06)
    if m.detail:
        w.box(s - width / 2, STRING - 0.95, 0.65, 0.65, 0.65, BRONZE, 0.3)


def arch(m, w, s):
    """Roman-arched principal entry. Figurative keystone carving is omitted."""
    out = 0.7
    w.box(s, 0, 14, 1.4, 17.4, STONE, 0)
    w.box(s, 17.0, 14.6, 2.1, 0.5, SMOOTH, 0)
    crest(m, [w.xy(s - 7.2, 1.0), w.xy(s + 7.2, 1.0)], 17.5)
    steps = 14 if m.detail else 8
    w.arch(s, 0, 8.6, 14.0, SMOOTH, out + 0.07, steps)
    w.arch(s, 0, 7.5, 13.4, SHADE, out + 0.14, steps)
    w.arch(s, 0, 6.5, 12.8, GRANITE, out + 0.21, steps)
    w.arch(s, 5.2, 4.7, 6.9, warm("505b5c"), out + 0.28, steps)
    w.panel(s, 0.1, 5.7, 3.4, warm("8b7a58"), out + 0.28)
    w.box(s, 13.5, 0.9, 0.8, 1.7, SMOOTH, out + 0.1)
    canopy(m, w, s, 6.4, 4.0, out + 0.2)
    for d in (-5.6, 5.6):
        x, y = w.xy(s + d, out + 0.75)
        m.column(x, y, 6.2, 0.42, 1.5, warm("c8c5aa"), 8 if m.detail else 4, cap=BRONZE)
        m.light(x, y, 6.8, 5, "ffc887")
        if m.detail:
            m.column(x, y, 7.7, 0.55, 0.6, BRONZE, 8, upper=0.12)
            m.column(x, y, 5.6, 0.2, 0.6, BRONZE, 8, upper=0.5)
            m.beam((x, y, 8.3), w.pt(s + d, 13.4, out), 0.045, BRONZE, 4)
    if m.detail:
        w.panel(s, 14.9, 13, 0.12, SHADE, out + 0.05)
        w.panel(s, 16.2, 13, 0.12, SHADE, out + 0.05)
        for i in range(18):
            w.panel(s + (i - 8.5) * 0.72, 15.3, 0.34, 0.6, SHADE, out + 0.05)
        for i in range(-1, 2):
            w.panel(s + i * 1.18, 5.2, 0.1, 6.2, BRONZE, out + 0.34)
        w.panel(s, 8.2, 4.7, 0.9, BRONZE, out + 0.34)
        for i in range(7):
            w.panel(s + (i - 3) * 0.95, 0.1, 0.13, 3.4, brass("b18b49"), out + 0.35)


def wing(m):
    ring = [W0, W1, W2, W3, W4, W5]
    m.sides(ring, 0, ring, WING, STONE)
    m.cap(ring, WING - 0.5, "9c8b7d")
    run = [W5, W0, W1]
    ledge(m, run, 0.35, STRING - 0.25, 0.35, SMOOTH)
    ledge(m, run, 0.55, 15.5, 0.7, SMOOTH)
    east = m.wall(W0, W1)
    # Seven southern bays, the arch, then one more bay beside the store.
    width = 62 / 7
    for i in range(7):
        wing_bay(m, east, width * (i + 0.5), width, ("wing", i), door=i == 3)
    arch(m, east, 69.2)
    for i in range(2):
        wing_bay(m, east, 76.3 + 7.4 * (i + 0.5), 7.4, ("north", i))
    south = m.wall(W5, W0)
    for i in range(3):
        wing_bay(m, south, 8.9 * (i + 0.5), 8.9, ("end", i), door=i == 1)

    # Roof terrace: pavilion, plant and planting seen in the City aerial.
    m.box(-28, -20.8, WING - 0.5, 10.5, 9.5, 3.5, CONCRETE, -0.024, top=GRAVEL)
    m.box(-65, -25, WING - 0.5, 9, 4.2, 2.5, "e3e3dd", -0.024)
    m.box(-55, -25, WING - 0.5, 5, 3.4, 1.9, "d2d3cf", -0.024)
    m.box(-9, -18.7, WING - 0.45, 20, 4.8, 0.2, "8f7560", -0.024)
    if m.detail:
        fence = m.wall((-52, -27.5), (-36, -27.8))
        fence.box(8, WING - 0.5, 16, 0.1, 1.7, "79614e")
        for i in range(9):
            m.dome(-44 + i * 5.1, -17.0 - (i % 2) * 0.6, WING - 0.5, 0.95,
                   1.3 + 0.5 * (i % 3), leaf("5f7d45"), 6, 2)
        for i in range(4):
            m.box(-65 + (i - 1.5) * 2, -25, WING + 2, 1.4, 1.4, 0.35, "8c9293", -0.024)


def flats(m):
    """The 1978 apartment slab still occupies the back of the wing."""
    ring = [W6, W5, W4, W3, W2, A2]
    m.sides(ring, 0, ring, FLATS, CONCRETE)
    m.cap(ring, FLATS - 0.6, GRAVEL)
    for a, b, side in ((W3, W2, "east"), (A2, W6, "west")):
        w = m.wall(a, b)
        edge, columns = 2.6, 17
        pitch = (w.length - 2 * edge) / columns
        for row in range(10):
            z = 17.0 + row * 2.68
            w.panel(w.length / 2, z, w.length - 2 * edge, 1.65, DARK, 0.05)
            for i in range(columns):
                s = edge + pitch * (i + 0.5)
                pick = chance(side, i, row)
                if pick < 30:
                    half = pitch * 0.4
                    w.panel(s + (half / 2 if pick % 2 else -half / 2), z + 0.45, half, 1.2, GLOW, 0.12)
                if m.detail:
                    w.panel(s, z, pitch - 0.8, 0.4, "857c6c", 0.12)
            if m.detail:
                w.box(w.length / 2, z - 0.2, w.length - 2 * edge, 0.3, 0.2, CONCRETE, 0.1)
        for i in range(columns + 1):
            s = edge + pitch * i
            if m.detail:
                w.box(s, 16.8, 0.8, 0.44, 26.7, CONCRETE, 0, top=False)
            else:
                w.panel(s, 16.8, 0.8, 26.7, CONCRETE, 0.22)
    west = m.wall(A2, W6)
    for i in range(26):
        s = 5 + i * 3.25
        west.panel(s, 10.3, 1.9, 2.4, GLOW if chance("rear", i) < 25 else DARK, 0.06)
    for i in range(9):
        west.panel(7 + i * 9.6, 0.4, 7.6, 3.6, GLOW if chance("rear shop", i) < 45 else DARK, 0.06)
    end = m.wall(W6, W5)
    shop(m, end, 6.8, 8.2, "end shop")
    for d in (-1.35, 0, 1.35):
        end.panel(6.8 + d, 7.0, 0.78, 1.7, DARK, 0.06)
        end.panel(6.8 + d, 10.2, 1.0, 3.2, DARK, 0.06)
    ledge(m, [W6, W5], 0.35, STRING - 0.25, 0.35, SMOOTH)
    pent = [(-43.32, -10.99), (-14.02, -11.7), (-13.81, -2.96), (-43.1, -2.26)]
    m.prism(pent, FLATS - 0.6, 48.4, CONCRETE, GRAVEL)
    if m.detail:
        for x in (-70, -58, -2):
            m.box(x, -4, FLATS - 0.6, 2.2, 2.2, 1.2, DUCT, -0.024)
        for x, y in ((-37, -7), (-29, -6), (-21, -7)):
            m.column(x, y, 48.4, 0.7, 0.8, DUCT, 8)


def link(m):
    m.sides(LINK, 0, LINK, 13.2, CONCRETE)
    m.cap(LINK, 12.8, GRAVEL)
    # The glazed atrium is held to the surveyed outline of the link.
    w = m.wall(SI, LINK[0])
    w.panel(w.length / 2, 0.3, w.length - 1.2, 7.8, glass("56777a"), 0.08)
    for i in range(6):
        s = 2 + i * 2.55
        w.panel(s, 9.2, 1.7, 2.1, GLOW if i in (1, 4) else DARK, 0.08)
        if m.detail:
            w.panel(s + 1.2, 0.3, 0.14, 7.8, BRONZE, 0.16)
    if m.detail:
        w.panel(w.length / 2, 4.2, w.length - 1.2, 0.16, BRONZE, 0.16)


def roofscape(m):
    base = ATTIC_TOP - 0.55
    # The western side is grey gravel, the corner is reddish membrane.
    m.cap([(34.0, 7.0), (68.1, 6.3), (68.9, 39.5), (34.4, 40.3)], base + 0.08, GRAVEL)
    hall = [(8.45, -12.24), (33.13, -12.83), (33.9, 19.06), SJ]
    m.prism(hall, base, 50.5, CONCRETE, "b4aca2")
    if m.detail:
        m.edge(hall, 50.55, 0.16, metal("789387"), 4)
    corner = [(17.09, -27.71), (44.96, -28.38), (45.47, -6.81), (33.28, -6.51),
              (33.13, -12.83), (17.45, -12.45)]
    m.prism(corner, base, 49.4, CONCRETE, ROOF_RED)

    # Cooling plant sits in a walled well, the highest surveyed volume.
    outer = [SI, (33.9, 19.06), (34.4, 40.65), SW]
    inner = [(2.0, 24.6), (30.0, 23.95), (30.25, 35.2), (2.25, 35.85)]
    m.sides(outer, base, outer, TOP, CONCRETE)
    m.cap(outer, TOP, "a2968a", holes=[inner])
    m.sides(inner[::-1], 52.6, inner[::-1], TOP, SHADE)
    m.cap(inner, 52.6, "6d6761")
    for i in range(5):
        x = 5.0 + i * 5.5
        m.box(x, 29.9, 52.6, 2.9, 8.6, 2.7, metal("8996a0"), -0.024)
        if m.detail:
            for d in (-2.6, 0, 2.6):
                m.column(x, 29.9 + d, 55.3, 1.05, 0.25, "4e5961", 10)

    # Open steel screen north of the plant.
    pts = [(35.0, 28.5), (47.0, 28.2), (47.3, 39.9), (35.3, 40.2)]
    for i, p in enumerate(pts):
        q = pts[(i + 1) % 4]
        m.beam((*p, base), (*p, 54.6), 0.2, STEEL, 4)
        for z in (54.6, 50.2):
            m.beam((*p, z), (*q, z), 0.18, STEEL, 4)
        m.beam((*p, 50.2), (*q, 54.6), 0.12, STEEL, 4)
        m.beam((*q, 50.2), (*p, 54.6), 0.12, STEEL, 4)
    m.beam((*pts[0], 54.6), (*pts[2], 54.6), 0.14, STEEL, 4)
    m.beam((*pts[1], 54.6), (*pts[3], 54.6), 0.14, STEEL, 4)

    # Long duct, skylight, condensers and the corner plant.
    m.box(41.5, -4.2, base, 13, 1.5, 1.2, DUCT, -0.024)
    m.box(36.0, 0.9, base, 2.0, 8.6, 1.3, DUCT, -0.024)
    m.box(53.5, 1.6, base, 4.4, 8.0, 0.9, SHADE, -0.024, top=DARK)
    m.box(64.4, 21.5, base, 3.2, 2.6, 1.8, "dddcd5", -0.024)
    m.box(51.5, 34.5, base, 6.4, 7.2, 2.3, DUCT, -0.024)
    m.box(23.6, -20.5, 49.4, 6.2, 4.2, 1.6, DUCT, -0.024)
    m.box(19.5, -25, 49.4, 2.4, 2.4, 0.9, metal("83a596"), -0.024)
    if m.detail:
        for i in range(5):
            m.box(59.6 - i * 2.2, 26.5, base, 1.2, 1.2, 1.1, "c7c8c3", -0.024)
            m.box(60.6, 13.2 + i * 2.2, base, 1.1, 1.1, 1.1, "c7c8c3", -0.024)
        for x, y in ((58.5, -14), (54.5, -8.5), (62, -20), (50, -22)):
            m.column(x, y, base, 0.55, 1.0, DUCT, 8)
        m.box(33, -21.5, 49.4, 9.5, 0.9, 0.8, DUCT, 0.35)
        m.box(28, -26.2, 49.4, 5, 1.2, 0.9, DUCT, -0.024)
    for x, y in ((62.0, -27.5), (63.5, 35.8), (12.0, -27.5)):
        m.beam((x, y, base), (x, y, 54.4), 0.09, metal("d9d8d0"), 4)
        for a, b, tint in ((0.1, 0.7, "b93a35"), (0.7, 1.9, "eeeae0"), (1.9, 2.5, "b93a35")):
            p, q = (x - a, y), (x - b, y)
            m.quad((*p, 52.9), (*q, 52.9), (*q, 54.2), (*p, 54.2), tint)
            m.quad((*q, 52.9), (*p, 52.9), (*p, 54.2), (*q, 54.2), tint)


def build(m):
    store(m)
    wing(m)
    flats(m)
    link(m)
    roofscape(m)
