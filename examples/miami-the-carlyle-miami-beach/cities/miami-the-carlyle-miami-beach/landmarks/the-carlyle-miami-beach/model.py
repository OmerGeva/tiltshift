"""The Carlyle, 1250 Ocean Drive. Ocean Drive is on the negative Y side, 13th Street on +X."""

from math import cos, hypot, pi, sin

from art import glass, metal, warm

PLACE = dict(
    name="The Carlyle",
    at=[-80.13027, 25.78374],
    angle=82,
    view=[5.5, -1, 6.5, 19.95, 64, -117],
    replace=[[
        [-11.6, 21.3], [-11.6, 6.4], [-10.1, 4.45], [-3.3, 4.45], [-0.9, 7.0], [0.15, 7.0],
        [0.15, -2.5], [-3.6, -2.5], [-5.9, -6.5], [-6.15, -8.8], [-5.7, -12], [-4.95, -14.5],
        [-4.5, -18.2], [16.9, -18.2], [17.42, -16], [17.42, 21.3],
    ]],
    lot=dict(ground=[-12.5, -19.6, 18.2, 21.9], surface="plaza"),
)

WHITE = "f6f4ec"
MINT = "c4e6ce"
LEDGE = "cfe3b4"
SOFFIT = "dcebd9"
FLUTE = "ebeae3"
PINK = "e0aaa0"
YELLOW = "f4cf5c"
AMBER = "e2a324"
ROOF = "c9c7c1"
DECK = "8d8883"
FRAME = "e9e6dc"
PANE = glass("33454f")
DARK = glass("26333c")
LIT = warm("8d8f80")

# Heights above the sidewalk.
CANOPY, LOW, HIGH, TOP = 3.95, 7.35, 10.4, 12.85

# Wall line and eyebrow line, matched point for point. Counterclockwise.
SOUTH = [
    ((-10.9, 21.2), (-11.6, 21.2)), ((-10.9, 6.7), (-11.6, 6.4)), ((-10.5, 5.7), (-11.2, 5.1)),
    ((-9.5, 5.25), (-10.1, 4.45)), ((-3.6, 5.25), (-3.3, 4.45)), ((-2.9, 5.5), (-2.3, 4.9)),
    ((-2.2, 6.4), (-1.5, 6.0)), ((-1.4, 7.8), (-0.9, 7.0)), ((0.95, 7.8), (0.15, 7.0)),
    ((0.95, -3.35), (0.15, -2.5)), ((-3.7, -3.35), (-3.6, -2.5)), ((-4.2, -3.8), (-4.75, -3.2)),
    ((-4.6, -4.9), (-5.3, -4.5)), ((-5.15, -6.7), (-5.9, -6.5)), ((-5.38, -8.8), (-6.15, -8.8)),
    ((-5.3, -10.7), (-6.08, -10.6)), ((-4.95, -12), (-5.7, -12)), ((-4.4, -13.2), (-5.3, -13.3)),
    ((-4.05, -14.4), (-4.95, -14.5)), ((-4.05, -15.9), (-4.85, -16.2)), ((-3.8, -16.6), (-4.5, -17.2)),
    ((-3.2, -17), (-3.8, -17.85)), ((-2.6, -17.1), (-2.9, -18.05)), ((1.1, -17.1), (1.1, -18.05)),
]
NORTH = [
    ((11.0, -17.1), (11.0, -18.05)), ((15.4, -17.1), (15.6, -18.05)), ((16.1, -16.95), (16.5, -17.75)),
    ((16.65, -16.4), (17.15, -17.1)), ((16.85, -15.6), (17.42, -16.1)), ((16.85, -1.3), (17.42, -1.3)),
]
ALLEY = [((16.85, 10.9), (17.42, 10.9)), ((16.85, 21.2), (17.42, 21.2))]
WALL = [w for w, _ in SOUTH + NORTH + ALLEY]
PYLONS = (2.1, 6.05, 10.0)
PILASTERS = (-0.4, 3.0, 6.65, 10.3)


def inset(ring, d):
    """Move a counterclockwise ring inward by d metres."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i - 1], ring[(i + 1) % len(ring)]
        u, v = hypot(x - a, y - b), hypot(c - x, e - y)
        n = (-(y - b) / u, (x - a) / u)
        k = (-(e - y) / v, (c - x) / v)
        s = d / max(0.4, 1 + n[0] * k[0] + n[1] * k[1])
        out.append((x + (n[0] + k[0]) * s, y + (n[1] + k[1]) * s))
    return out


def simple(m, path):
    """Drop every other point of the soft curves in the overview."""
    if m.detail or len(path) < 20:
        return path
    return [p for i, p in enumerate(path) if i not in (2, 5, 12, 14, 16, 18, 20)]


def ledge(m, pairs, z, thick=0.24):
    """A cantilevered concrete eyebrow between the wall line and its outer lip."""
    pairs = simple(m, pairs)
    for (a, c), (b, d) in zip(pairs, pairs[1:]):
        m.quad((*c, z), (*d, z), (*b, z), (*a, z), LEDGE)
        m.quad((*a, z - thick), (*b, z - thick), (*d, z - thick), (*c, z - thick), SOFFIT)
        m.quad((*c, z - thick), (*d, z - thick), (*d, z), (*c, z), LEDGE)
    for (a, c), flip in ((pairs[0], False), (pairs[-1], True)):
        q = [(*a, z - thick), (*c, z - thick), (*c, z), (*a, z)]
        m.quad(*(q[::-1] if flip else q), LEDGE)


def strip(m, path, z, top, tint):
    for a, b in zip(path, path[1:]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def opening(m, wall, s, z, w, h, lit=False, leaves=2):
    """Steel casement: pale frame, dark or occupied pane, slim glazing bars."""
    if m.detail:
        wall.panel(s, z, w, h, FRAME, 0.03)
        k = w / leaves
        for i in range(leaves):
            c = s + (i - (leaves - 1) / 2) * k
            wall.panel(c, z + 0.07, k - 0.12, h - 0.14, LIT if lit else PANE, 0.06)
            wall.panel(c, z + 0.07, 0.035, h - 0.14, FRAME, 0.08)
            for t in (1 / 3, 2 / 3):
                wall.panel(c, z + h * t, k - 0.12, 0.035, FRAME, 0.08)
    else:
        wall.panel(s, z, w, h, LIT if lit else PANE, 0.05)


def disc(m, x, y, z, r, thick, depth):
    """Half-round eyebrow facing Ocean Drive."""
    n = 10 if m.detail else 6
    rim = [(x - r * cos(pi * i / n), y - depth * sin(pi * i / n)) for i in range(n + 1)]
    m.prism(rim, z - thick, z, LEDGE, bottom=True)


def shell(m):
    # The white wall is banded with mint behind the windows on both upper floors.
    bands = [(CANOPY, 5.3, WHITE), (5.3, LOW, MINT), (LOW, 8.45, WHITE), (8.45, HIGH, MINT),
             (HIGH, 11.7, WHITE), (11.7, 12.1, MINT), (12.1, TOP - 0.12, WHITE), (TOP - 0.12, TOP, LEDGE)]
    south, north = [w for w, _ in SOUTH], [w for w, _ in NORTH]
    alley = [w for w, _ in ALLEY]
    south = simple(m, south)
    whole = south + north + alley
    for z, top, tint in bands:
        # Court, side yard, front and 13th Street carry the bands. The alley wall is plain.
        strip(m, south, z, top, tint)
        strip(m, north, z, top, tint)
        strip(m, alley, z, top, tint)
    strip(m, [alley[-1], south[0]], 0, TOP, WHITE)
    strip(m, [south[-1], north[0]], CANOPY, 14.15, WHITE)
    strip(m, [north[-1], alley[0]], 0, 13.2, WHITE)
    # Parapet with a real inner face around the roof terrace.
    inner = inset(whole, 0.3)
    for i, (a, b) in enumerate(zip(whole, whole[1:] + whole[:1])):
        c, d = inner[i], inner[(i + 1) % len(inner)]
        z = {len(south) - 1: 14.15, len(south) + len(north) - 1: 13.2}.get(i, TOP)
        m.quad((*a, z), (*b, z), (*d, z), (*c, z), LEDGE)
        m.quad((*d, 11.45), (*c, 11.45), (*c, z), (*d, z), WHITE)
        if z > TOP:
            m.quad((*a, TOP), (*c, TOP), (*c, z), (*a, z), WHITE)
            m.quad((*d, TOP), (*b, TOP), (*b, z), (*d, z), WHITE)
    m.cap(inner, 11.45, DECK)

    for z in (LOW, HIGH):
        ledge(m, SOUTH, z)
        ledge(m, NORTH, z)
        ledge(m, ALLEY, z)
    # The canopy reaches farther out over the porch.
    deep = [(w, (x, y - 0.75 * max(0, min(1, (-16.9 - y) / 1.1)))) for w, (x, y) in SOUTH + NORTH]
    ledge(m, deep, CANOPY, 0.3)
    ledge(m, ALLEY, CANOPY)


def front(m):
    for i, x in enumerate(PYLONS):
        # Mint shaft with a recessed white fluted strip and a stepped crown.
        for side in (-1, 1):
            m.box(x + side * 0.74, -17.22, CANOPY, 0.52, 0.5, 14.8 - CANOPY, MINT, bottom=False)
        m.box(x, -17.12, CANOPY, 0.98, 0.34, 9.75, FLUTE, bottom=False)
        m.box(x, -17.2, 13.7, 0.98, 0.46, 1.1, MINT)
        m.box(x, -17.1, 14.8, 0.95, 0.6, 0.5, MINT, bottom=False)
        disc(m, x, -17.45, 13.75, 0.86, 0.26, 0.68)
        if m.detail:
            for k in range(-3, 4):
                m.box(x + k * 0.14, -17.31, CANOPY, 0.06, 0.06, 9.5, WHITE, top=False, bottom=False)
            for k in range(-2, 3):
                m.box(x + k * 0.19, -17.42, 14.8, 0.09, 0.06, 0.5, LEDGE, bottom=False)
        m.beam((x, -17.05, 15.2), (x, -17.05, 19.4), 0.055, metal("a9adb0"), 5 if m.detail else 4)
        # Pale green uplight at the foot of each shaft.
        m.light(x, -17.75, CANOPY + 0.5, 3.4, "c4ffd6")
    # A small plain striped flag on the middle pole.
    x = PYLONS[1] + 0.06
    for k in range(5):
        tint = "b8444a" if k % 2 == 0 else "f2efe8"
        z = 18.2 + k * 0.18
        for side in (0, 1):
            q = [(x, -17.05, z), (x + 1.5, -17.3, z - 0.18), (x + 1.5, -17.3, z), (x, -17.05, z + 0.18)]
            m.quad(*(q[::-1] if side else q), tint)

    face = m.wall((-3, -17.1), (15.4, -17.1))
    for floor, z in enumerate((5.35, 8.5)):
        for bay, x in enumerate((-0.2, 4.07, 8.03, 12.35)):
            opening(m, face, x + 3, z, 1.8, 1.5, (floor, bay) in ((0, 1), (1, 3)))
        for x in (4.07, 8.03):
            disc(m, x, -17.1, z + 1.9, 1.0, 0.24, 0.74)
            face.panel(x + 3, z - 0.1, 1.95, 0.08, MINT, 0.05)
    # Curved corner windows on both ends.
    for floor, z in enumerate((5.35, 8.5)):
        for corner, ring in enumerate((WALL[18:23], WALL[25:29])):
            for a, b in zip(ring, ring[1:]):
                w = m.wall(a, b)
                span = min(w.length, 1.25)
                opening(m, w, w.length / 2, z, span, 1.5, floor == 0 and corner == 1, 1)
    # Pierced screens, reduced to an original plain lattice.
    for x in (4.07, 8.03):
        face.panel(x + 3, 12.35, 1.25, 1.45, MINT, 0.05)
        face.panel(x + 3, 12.52, 0.93, 1.11, "7fa895", 0.07)
        if m.detail:
            for k in range(1, 4):
                face.panel(x + 3 - 0.465 + k * 0.232, 12.52, 0.07, 1.11, MINT, 0.09)
                face.panel(x + 3, 12.52 + k * 0.277 - 0.035, 0.93, 0.07, MINT, 0.10)
    for x in (-0.2, 4.07, 8.03, 12.35):
        face.panel(x + 3, 11.7, 0.95, 0.4, "7fa895", 0.05)
        if m.detail:
            for k in range(-2, 3):
                face.panel(x + 3 + k * 0.19, 11.7, 0.07, 0.4, MINT, 0.07)
    # Blank rail where the letters stand on the canopy.
    m.box(6.05, -18.35, CANOPY, 4.8, 0.09, 0.2, "d8a6a0", bottom=False)


def thirteenth(m):
    """North side. Three bays stand between four pilasters."""
    for y in PILASTERS:
        m.box(16.87, y, 0, 0.42, 1.15, 13.8, MINT, bottom=False)
        if m.detail:
            for k in (-0.3, 0, 0.3):
                m.box(17.09, y + k, 0.5, 0.06, 0.1, 13.0, WHITE, bottom=False)
    face = m.wall((16.85, -17), (16.85, 21.2))
    for bay, y in enumerate((1.3, 4.83, 8.48)):
        for z in (CANOPY, LOW, HIGH):
            m.box(17.12, y, z - 0.24, 0.6, 2.15, 0.24, LEDGE)
        for floor, z in enumerate((2.0, 5.35, 8.5)):
            opening(m, face, y + 17, z, 1.45, 1.55, (bay, floor) in ((0, 1), (2, 2)))
        face.panel(y + 17, 11.0, 0.9, 1.7, MINT, 0.04)
        face.panel(y + 17, 11.12, 0.66, 1.46, WHITE, 0.06)
    for floor, z in enumerate((5.35, 8.5)):
        for k, (y, w) in enumerate(((-11.6, 0.75), (-9.4, 0.75), (-6.7, 1.6), (-3.6, 1.6), (12.5, 1.5), (16, 0.7), (19.5, 1.5))):
            opening(m, face, y + 17, z, w, 1.5, (floor, k) in ((0, 3), (1, 0), (1, 5)), 1 if w < 1 else 2)
    for k, (y, w) in enumerate(((-7.9, 0.75), (-5.7, 0.75), (-3.2, 0.9), (12.5, 1.5), (16, 0.7), (19.5, 1.5))):
        opening(m, face, y + 17, 2.0, w, 1.55, k == 3, 1 if w < 1 else 2)


def ground_floor(m):
    # Closed ground storey behind the porch. The dining room lies inside it.
    body = [w for w, _ in (SOUTH[:18] if m.detail else simple(m, SOUTH)[:12])] + [(-3.6, -13.3), (15.3, -13.3), (15.3, -11.9), (16.85, -11.9), (16.85, 21.2)]
    for a, b in zip(body, body[1:]):
        m.quad((*a, 0), (*b, 0), (*b, CANOPY), (*a, CANOPY), WHITE)
    # Raised porch floor, ceiling and entry steps.
    porch = [(-4.5, -13.2), (-4.15, -14.4), (-4.15, -16.2), (-3.4, -17.2), (15.4, -17.2),
             (16.5, -16.7), (16.85, -15.6), (16.85, -11.9), (15.3, -11.9), (15.3, -13.2)]
    m.prism(porch, 0, 0.55, WHITE, cap="b9a596")
    m.cap([(x, y) for x, y in porch][::-1], CANOPY - 0.28, SOFFIT)
    for k in range(3):
        m.box(6.05, -17.35 - 0.3 * k, 0, 3.0, 0.3, 0.42 - 0.14 * k, "cbb9ab", bottom=False)
    back = m.wall((-3.6, -13.3), (15.3, -13.3))
    for i, (x, w) in enumerate(((-1.6, 3.0), (2.3, 3.0), (9.8, 3.0), (13.5, 2.8))):
        back.panel(x + 3.6, 1.05, w, 2.4, FRAME, 0.03)
        for k in range(3):
            tint = LIT if (i * 3 + k) % 4 in (0, 1) else DARK
            back.panel(x + 3.6 + (k - 1) * w / 3, 1.13, w / 3 - 0.1, 2.24, tint, 0.06)
    back.panel(6.05 + 3.6, 0.55, 3.0, 2.95, "e8cfae", 0.03)
    for k in (-1, 0, 1):
        back.panel(6.05 + 3.6 + k * 0.92, 0.62, 0.8, 2.75, LIT if k == 0 else DARK, 0.06)
    side = m.wall((16.85, -11.9), (16.85, -8.5))
    opening(m, side, 1.6, 1.0, 2.1, 2.4, True, 2)
    for x, y in ((-3.55, -16.4), (0.5, -16.75), (4.25, -16.75), (7.85, -16.75), (11.7, -16.75), (15.95, -16.2)):
        m.column(x, y, 0.55, 0.3, CANOPY - 0.8, MINT, 12 if m.detail else 7, cap=False)
        if m.detail:
            m.column(x, y, CANOPY - 0.55, 0.36, 0.28, WHITE, 12, cap=False)
    # Porch balustrade with round rosettes between plain posts.
    runs = [((-3.3, -17.05), (4.3, -17.05)), ((7.8, -17.05), (15.4, -17.05)),
            ((16.7, -15.6), (16.7, -12.1)), ((-4.1, -13.4), (-4.1, -16.1))]
    for a, b in runs:
        w = m.wall(a, b)
        w.box(w.length / 2, 1.38, w.length, 0.22, 0.12, LEDGE)
        n = round(w.length / 1.27)
        for i in range(n):
            s = w.length * (i + 0.5) / n
            if m.detail:
                for k in (-0.52, -0.36, 0.36, 0.52):
                    w.box(s + k, 0.55, 0.09, 0.12, 0.83, MINT, top=False)
                rim = [(s + 0.35 * cos(2 * pi * j / 12), 0.96 + 0.38 * sin(2 * pi * j / 12)) for j in range(12)]
                hub = [(s + 0.17 * cos(2 * pi * j / 12), 0.96 + 0.18 * sin(2 * pi * j / 12)) for j in range(12)]
                for j in range(12):
                    p, q, r, t = rim[j], rim[(j + 1) % 12], hub[(j + 1) % 12], hub[j]
                    m.quad(w.pt(*p, 0.06), w.pt(*q, 0.06), w.pt(*r, 0.06), w.pt(*t, 0.06), PINK)
                    m.quad(w.pt(*q, -0.06), w.pt(*p, -0.06), w.pt(*t, -0.06), w.pt(*r, -0.06), PINK)
            else:
                w.panel(s, 0.6, 0.68, 0.74, PINK, 0.07)
        if not m.detail:
            w.box(w.length / 2, 0.55, w.length, 0.1, 0.83, MINT, top=False)
    # Two broad awnings leave the entry clear.
    for left, right in ((-4.6, 4.5), (7.6, 16.6)):
        a, b = (-18.55, 3.62), (-20.55, 2.82)
        cuts = [left, left + 2.4, left + 2.9, right - 2.9, right - 2.4, right]
        for k, (p, q) in enumerate(zip(cuts, cuts[1:])):
            tint = AMBER if k in (1, 3) else YELLOW
            top = [(p, b[0], b[1]), (q, b[0], b[1]), (q, a[0], a[1]), (p, a[0], a[1])]
            m.quad(*top, tint)
            m.quad(*[(x, y, z - 0.05) for x, y, z in top[::-1]], tint)
            m.quad((p, b[0], b[1] - 0.28), (q, b[0], b[1] - 0.28), (q, b[0], b[1]), (p, b[0], b[1]), "fbf3dc")
            m.quad((q, b[0], b[1] - 0.28), (p, b[0], b[1] - 0.28), (p, b[0], b[1]), (q, b[0], b[1]), "fbf3dc")
    for x in (0.5, 6.05, 11.7):
        m.light(x, -15.6, 2.9, 6, "ffc07a")
        m.light(x, -18.6, 2.3, 4.5, "ffc07a")


def penthouse(m):
    """Setback storey, lift and stair heads, louvred plant screen."""
    wall = [(-3.0, -10.25), (13.7, -10.25), (13.7, 21.1), (-4.3, 21.1), (-4.3, 7.9), (2.05, 7.9),
            (2.05, -3.6), (-3.0, -3.6)]
    lip = [(-3.9, -11.15), (14.35, -11.15), (14.35, 21.15), (-5.0, 21.15), (-5.0, 7.05), (1.3, 7.05),
           (1.3, -3.0), (-3.9, -3.0)]
    strip(m, wall + wall[:1], 11.45, 13.55, WHITE)
    m.prism(lip, 13.52, 13.84, WHITE, bottom=True)
    m.prism([(-3.0, -10.25), (13.7, -10.25), (13.7, -3.6), (-3.0, -3.6)], 13.84, 14.3, WHITE, cap=ROOF)
    m.prism([(13.7, -3.6), (13.7, 21.1), (-4.3, 21.1), (-4.3, 7.9), (2.05, 7.9), (2.05, -3.6)],
            13.84, 15.12, WHITE, cap=ROOF)
    terrace = m.wall(wall[0], wall[1])
    for i in range(6):
        for k in (-0.55, 0.55):
            terrace.panel(1.6 + i * 2.7 + k, 11.55, 1.0, 1.85, LIT if (i, k) in ((1, -0.55), (4, 0.55)) else DARK, 0.05)
    side = m.wall(wall[1], wall[2])
    for i in range(9):
        side.panel(2 + i * 3.4, 12.0, 1.5, 1.35, LIT if i in (2, 7) else DARK, 0.05)
    m.box(-5.25, 18.45, 11.45, 5.2, 5.5, 7.3, WHITE, top=ROOF, bottom=False)
    m.box(-9.1, 18.75, 11.45, 2.6, 4.9, 3.75, WHITE, top=ROOF, bottom=False)
    m.box(7.05, -4.55, 14.3, 2.75, 3.45, 4.81, WHITE, top=ROOF, bottom=False)
    # Louvres hide the equipment from 13th Street.
    grey = "9a938b"
    for x, y, w, d in ((9.1, -0.45, 9.0, 0.12), (13.5, 8.8, 0.12, 18.6), (4.6, 4.8, 0.12, 10.4), (1.0, 10.1, 7.2, 0.12)):
        if m.detail:
            for k in range(4):
                m.box(x, y, 15.17 + k * 0.34, w, d, 0.23, grey)
            n = round(max(w, d) / 3)
            for k in range(n + 1):
                t = k / n - 0.5
                m.box(x + (w - 0.12) * t if w > d else x, y + (d - 0.12) * t if d > w else y, 15.12, 0.09, 0.09, 1.3, "7e7872", bottom=False)
        else:
            m.box(x, y, 15.12, w, d, 1.3, grey, bottom=False)
    for x, y, w, d, h in ((0.4, 11.4, 2.8, 2.6, 1.6), (8.0, 4.6, 2.8, 1.6, 1.5), (7.6, 8.4, 2.2, 1.2, 1.4), (11.8, 3.2, 1.3, 5.0, 1.15),
                          (11.6, 12.2, 1.4, 4.2, 1.1), (6.9, 12.0, 1.3, 2.6, 1.0), (5.2, 17.6, 5.0, 0.8, 0.9), (0.6, 18.6, 3.0, 1.2, 0.8)):
        m.box(x, y, 15.12, w, d, h, metal("b9bcba"), bottom=False)
        if m.detail and w * d > 3:
            m.column(x, y, 15.12 + h, 0.42, 0.12, "6b6f70", 10)
    # Rear roof terrace: tile deck with planters. Front terrace: a few loungers.
    m.box(-7.6, 10.9, 11.47, 5.2, 8.6, 0.05, "c98a70", bottom=False)
    for x, y, w, d in ((-10.2, 10.9, 0.5, 8.0), (-7.4, 5.95, 4.8, 0.5)):
        m.box(x, y, 11.45, w, d, 0.55, WHITE, bottom=False)
        m.box(x, y, 12.0, w - 0.1, d - 0.1, 0.45, "6f9554", bottom=False)
    if m.detail:
        for x in (-1.8, 0.4, 3.2, 8.2, 12.2, 14.2):
            m.box(x, -14.2, 11.45, 0.7, 1.9, 0.35, "f0ece2", bottom=False)


def court(m):
    """Windows around the side yard, court and alley. Positions are estimated."""
    ring = [w for w, _ in SOUTH]
    bow = [(m.wall(ring[i], ring[i + 1]), n) for i, n in ((3, 3), (8, 3), (9, 2), (0, 5), (12, 1), (14, 1), (16, 1))]
    index = 0
    for wall, n in bow:
        for floor, z in enumerate((1.6, 5.35, 8.5)):
            for i in range(n):
                index += 1
                opening(m, wall, wall.length * (i + 0.5) / n, z, min(1.4, wall.length * 0.72), 1.5,
                        (index * 7 + floor) % 11 in (0, 5), 2 if wall.length > 2 else 1)
    alley = m.wall((16.85, 21.2), (-10.9, 21.2))
    for floor, z in enumerate((1.9, 5.35, 8.5)):
        for i in range(6):
            opening(m, alley, 2.6 + i * 4.5, z, 1.2, 1.4, (floor * 5 + i * 3) % 13 in (1, 6))
    # Planted side yard inside the lot.
    m.box(-8.7, -10.6, 0, 3.4, 9.2, 0.55, MINT, bottom=False)
    m.box(-8.7, -10.6, 0.55, 3.1, 8.9, 0.35, "5f8a4c", bottom=False)
    for x, y, h in ((-8.4, -13.2, 6.2), (-9.2, -9.6, 5.4), (-7.9, -7.2, 4.6)):
        m.tree(x, y, 0.5, h, "palm")


def build(m):
    shell(m)
    ground_floor(m)
    front(m)
    thirteenth(m)
    penthouse(m)
    court(m)
