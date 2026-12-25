"""P. D. Hinduja Hospital, inpatient building. The street is on the negative Y side.

Local +X is north, +Y is the sea. All dimensions are estimates in metres.
"""

from art import ashlar, glass, warm

PLACE = dict(
    name="Hinduja Hospital",
    at=[72.8383674, 19.0334309],
    angle=90,
    view=[0, 0, 33, 18.35, 60, -48],
    replace=[[(-19.5, -22.5), (19.5, -22.5), (19.5, 22.5), (-19.5, 22.5)]],
    lot=dict(ground=[-21, -24, 21, 24], surface="plaza"),
)

CREAM = "e6d9b8"
SHADE = "c9b98f"
JALI = "8f8163"
STONE = ashlar("b98478")
PANEL = "c9bda9"
MAROON = "7b2f2b"
ROOF = "b9b4a8"
DARK = glass("2b3440")
PANE = warm("8d8a78")

DECK = 21.0  # podium roof
FLOOR = 3.5
FLOORS = 12
EAVE = DECK + FLOORS * FLOOR
TOP = EAVE + 2.0
HX, HY, CUT = 19.5, 22.5, 2.4


def cross(inset=0.0, cut=0.9):
    """Four diagonal wings, longer toward street and sea. Counterclockwise."""
    k = inset * 2**0.5
    side, neck, tip = 11.49 - k, 5.49 - k, 28.51 - k
    p = ((tip + side) / 2, (tip - side) / 2)
    q = ((tip - neck) / 2, (tip + neck) / 2)
    c = cut * 0.5**0.5
    quarter = [(p[0] - c, p[1] - c), (p[0] - c, p[1] + c), (q[0] + c, q[1] - c), (q[0] - c, q[1] - c)]
    east = quarter + [(0, neck)] + [(-u, v) for u, v in quarter[::-1]] + [(-side, 0)]
    ring = east + [(-u, -v) for u, v in east]
    return [(v, -u) for u, v in ring]


def occupied(face, bay, floor, percent):
    """A repeatable scatter of lit rooms, shared by both detail levels."""
    def roll(b):
        n = (face * 73856093) ^ ((b + 7) * 19349663) ^ ((floor + 3) * 83492791)
        n = (n ^ (n >> 13)) * 1274126177 & 0xFFFFFFFF
        return (n ^ (n >> 16)) % 100 < percent
    return roll(bay) and not (roll(bay - 1) and roll(bay - 2))


def pairs(ring):
    return list(zip(ring, ring[1:] + ring[:1]))


def ledge(m, outer, inner, z, tint, down=False):
    for (a, b), (c, d) in zip(pairs(outer), pairs(inner)):
        q = [(*a, z), (*b, z), (*d, z), (*c, z)]
        m.quad(*(q[::-1] if down else q), tint)


def tower(m):
    outer, inner = cross(), cross(1.25, 0.4)
    m.sides(inner, DECK, inner, EAVE, SHADE)
    for f in range(FLOORS):
        z = DECK + f * FLOOR
        m.sides(outer, z + 0.25, outer, z + 1.95, CREAM)
        ledge(m, outer, inner, z + 1.95, CREAM)
        ledge(m, outer, inner, z + 0.25, SHADE, True)
        for i, (a, b) in enumerate(pairs(outer)):
            w = m.wall(a, b)
            if w.length < 3:
                continue
            # The pierced screen stops short of the maroon stair shafts.
            north = abs(a[1]) < 0.01 or abs(b[1]) < 0.01
            lo, hi = 0.35, w.length - 0.35
            if north and abs(a[1]) < 0.01:
                lo = 5.2
            elif north:
                hi = w.length - 5.2
            m.wall(a, b).panel((lo + hi) / 2, z + 0.85, hi - lo, 0.82, JALI, 0.03)
            if m.detail:
                n = max(3, round((hi - lo) / 1.05))
                for j in range(1, n):
                    w.panel(lo + (hi - lo) * j / n, z + 0.85, 0.2, 0.82, CREAM, 0.055)
                w.panel((lo + hi) / 2, z + 1.18, hi - lo, 0.15, CREAM, 0.055)
        for i, (a, b) in enumerate(pairs(inner)):
            w = m.wall(a, b)
            if w.length < 3:
                continue
            lo, hi = 0.4, w.length - 0.4
            if abs(a[1]) < 0.01:
                lo = 5
            elif abs(b[1]) < 0.01:
                hi = w.length - 5
            n = round((hi - lo) / 1.4)
            step = (hi - lo) / n
            if not m.detail:
                w.panel((lo + hi) / 2, z + 2.1, hi - lo, 1.3, "5e5a50", 0.03)
            for j in range(n):
                on = occupied(i, j, f, 13)
                if m.detail or on:
                    w.panel(lo + (j + 0.5) * step, z + 2.1, 0.86, 1.3, PANE if on else DARK, 0.06)
    # Deep blank parapet band around a sunken roof.
    m.sides(outer, EAVE - 0.05, outer, TOP, CREAM)
    ledge(m, outer, inner, EAVE - 0.05, SHADE, True)
    lip = cross(0.35, 0.8)
    ledge(m, outer, lip, TOP, CREAM)
    m.sides(lip[::-1], TOP - 0.9, lip[::-1], TOP, SHADE)
    m.cap(lip, TOP - 0.9, ROOF)


def shafts(m):
    for s in (-1, 1):
        ring = [(5, -3.3), (10.4, -3.3), (12.4, -1.3), (12.4, 1.3), (10.4, 3.3), (5, 3.3)]
        ring = [(s * x, s * y) for x, y in ring]
        m.prism(ring, DECK, 67.4, MAROON, cap="95605a")
        w = m.wall(ring[2], ring[3])
        for f in range(FLOORS):
            z = DECK + f * FLOOR + 1.5
            if m.detail:
                w.panel(1.3, z - 0.12, 0.86, 1.54, "d8d0c0", 0.03)
            w.panel(1.3, z, 0.62, 1.3, PANE if f % 5 == 2 else DARK, 0.06)
    # Lift overrun between the two shafts, and small plant on the wings.
    m.box(0, 0, TOP - 0.9, 9.8, 6.6, 2.5, SHADE, top=ROOF)
    for x, y in ((9, 10.6), (-9, 10.6), (9, -10.6), (-9, -10.6)):
        m.box(x, y, TOP - 0.9, 2.6, 2, 1.1, "9a9c9a", angle=0.785)


def podium(m):
    ring = [
        (-HX + CUT, -HY), (HX - CUT, -HY), (HX, -HY + CUT), (HX, HY - CUT),
        (HX - CUT, HY), (-HX + CUT, HY), (-HX, HY - CUT), (-HX, -HY + CUT),
    ]
    m.sides(ring, 0, ring, DECK + 1.2, STONE)
    lip = [(x * 0.98, y * 0.98) for x, y in ring]
    ledge(m, ring, lip, DECK + 1.2, "c79a8d")
    m.sides(lip[::-1], DECK, lip[::-1], DECK + 1.2, "a07368")
    m.cap(lip, DECK, ROOF)
    for i, (a, b) in enumerate(pairs(ring)):
        w = m.wall(a, b)
        if w.length < 5:
            continue
        end = i in (2, 6)  # faces under the stair shafts
        n = 12 if end else 10
        slot = 3.4 if end else 0
        half = (w.length - 1.6 - slot) / n
        for j in range(n):
            s = 0.8 + (j + 0.5) * half + (slot if j >= n / 2 else 0)
            # Pale infill between the stone piers, one strip per bay.
            w.panel(s, 4.5, half - 0.7, 14.3, PANEL, 0.03)
            for f in range(4):
                z = 5.3 + f * 4
                on = occupied(i + 40, j, f, 18)
                w.panel(s, z, half - 0.7, 1.75, PANE if on else DARK, 0.07)
                if m.detail:
                    w.panel(s, z, 0.09, 1.75, "57524b", 0.1)
                    w.panel(s, z - 0.16, half - 0.6, 0.16, "a9776c", 0.1)
            w.panel(s, 0.5, half - 0.9, 2.9, "4a4541" if j % 4 else DARK, 0.05)
        if end:
            # Service slot continuing the shaft to the ground.
            w.panel(w.length / 2, 0.4, 2.5, 19.3, "55443f", 0.04)
            for f in range(5):
                w.panel(w.length / 2, 3.4 + f * 4, 2.5, 0.9, PANEL, 0.08)
        if m.detail:
            w.box(w.length / 2, 3.75, w.length - 0.4, 0.3, 0.3, "a9776c", 0.12)
    # Street canopy, blank sign panel and the capped skybridge opening.
    m.box(6, -HY - 0.55, 3.5, 12, 1.1, 0.35, CREAM)
    m.box(-12.2, -HY - 0.2, 3.6, 7.5, 0.4, 1.15, "ddd8cc")
    m.box(-5.4, -HY - 0.5, 8.4, 4.2, 1.0, 3.7, CREAM)
    m.box(-5.4, -HY - 1.02, 9.5, 3.5, 0.08, 1.9, DARK)
    # Podium terrace: low plant and planters clear of the wings.
    for s in (-1, 1):
        m.box(16.6 * s, 0.0 + 3.5 * s, DECK, 2.4, 4.2, 1.7, "a5a59f")
        m.box(-1 * s, 18.6 * s, DECK, 6, 2, 1.5, "a5a59f")
        if m.detail:
            for d in (-1.2, 0, 1.2):
                m.box(16.6 * s, 3.5 * s + d, DECK + 1.7, 1.5, 0.8, 0.25, "6f7473")


def build(m):
    m.box(0, 0, 0.02, 41.6, 47.6, 0.08, "bdb6a9")
    podium(m)
    tower(m)
    shafts(m)
