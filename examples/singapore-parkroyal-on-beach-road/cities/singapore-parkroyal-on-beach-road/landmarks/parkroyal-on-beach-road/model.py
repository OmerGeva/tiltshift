"""The curved hotel slab on Beach Road. The street is on the negative Y side.

Angles run along the arc, from the north-east end to the south-west end.
Offsets are metres out from the front or rear wall.
"""

from math import asin, cos, pi, radians, sin

from art import glass, lit, metal, pavers, warm

CX, FRONT = -9.5, -9.1  # middle of the arc and its front wall
R, DEPTH, HALF, BAYS = 155.0, 17.0, radians(25), 36
CY = FRONT - R
STEP = 2 * HALF / BAYS
ROOMS, PITCH, FLOORS = 8.2, 3.05, 4
DECK = ROOMS + PITCH * FLOORS  # 20.4, balcony level
ROOF = 24.5
SIGN = 30.0

WHITE = "eeefec"
PANEL = "cbc9c1"
RECESS = "d5d6d2"
SHADE = "a58f86"
DARK = "2c3135"
GREY = "8d9294"
TEAL = glass("2f7a70")
OCCUPIED = warm("84aa9c")


def at(a, r):
    return (CX + r * sin(a), CY + r * cos(a))


def arc(r, a0=-HALF, a1=HALF, n=BAYS):
    return [at(a0 + (a1 - a0) * i / n, r) for i in range(n + 1)]


def band(r0, r1, a0=-HALF, a1=HALF, n=BAYS):
    """Counterclockwise outline between two radii."""
    return arc(r0, a0, a1, n) + arc(r1, a0, a1, n)[::-1]


CANOPY = [(CX - 18.5, -26.1), (CX + 18.5, -26.1), (CX + 18.5, -10.0), (CX - 18.5, -10.0)]


def core_ring():
    """Stair core on the north-east end, set back from the street front."""
    def p(out, r):
        x, y = at(-HALF, r)
        return (x - out * cos(HALF), y - out * sin(HALF))
    return [p(0, R + 4.6), p(0, R + DEPTH), p(4.2, R + DEPTH), p(4.2, R + 4.6)]


FOOT = arc(R - 0.4, n=12) + arc(R + DEPTH + 0.4, n=12)[::-1]

PLACE = dict(
    name="PARKROYAL on Beach Road",
    at=[103.860465, 1.299917],
    angle=-136.9,
    group="attraction",
    view=[CX, -8, 10, 18.35, 58, 153],
    replace=[FOOT, CANOPY, core_ring()],
    lot=dict(
        ground=[(-83, -29), (-60, -29), (CX - 21, -28), (CX + 45, -28), (64, -29),
                (71, -8), (45, 7), (15, 11), (-34, 11), (-64, 5), (-90, -8)],
        surface="plaza",
    ),
)


def face(m, side, a0, a1, o0, z0, o1, z1, tint):
    """One outward panel. It leans when the two offsets differ."""
    lo, hi = (R - o0, R - o1) if side < 0 else (R + DEPTH + o0, R + DEPTH + o1)
    if side > 0:
        a0, a1 = a1, a0
    m.quad((*at(a0, lo), z0), (*at(a1, lo), z0), (*at(a1, hi), z1), (*at(a0, hi), z1), tint)


def flat(m, side, a0, a1, inner, outer, z, tint, up=True):
    r0, r1 = (R - outer, R - inner) if side < 0 else (R + DEPTH + inner, R + DEPTH + outer)
    ring = [at(a0, r0), at(a1, r0), at(a1, r1), at(a0, r1)]
    m.quad(*[(*p, z) for p in (ring if up else ring[::-1])], tint)


def cheek(m, side, a, points, tint, start):
    """A radial side, seen from the start or end of the arc."""
    pts = [(*at(a, R - o if side < 0 else R + DEPTH + o), z) for o, z in points]
    if (side < 0) != start:
        pts = pts[::-1]
    for i in range(1, len(pts) - 1):
        m.tri(pts[0], pts[i + 1], pts[i], tint)


def occupied(side, floor, bay):
    return (bay * 37 + floor * 53 + bay * floor * 11 + (19 if side > 0 else 0)) % 100 < 24


def rooms(m, side):
    """Four floors of guest rooms, each a precast hood around a set-back pane."""
    for floor in range(FLOORS + 1):
        z = ROOMS + floor * PITCH
        last = floor == FLOORS
        for i in range(BAYS):
            a = -HALF + i * STEP
            b = a + STEP
            l, r = a + STEP * 0.12, b - STEP * 0.12
            if m.detail:
                face(m, side, a, b, 0.3, z - 0.18, 0.3, z + 0.18, WHITE)
                flat(m, side, a, b, 0, 0.3, z + 0.18, WHITE)
            if last:
                # The top row is a solid balcony front with a sloping cap.
                face(m, side, l, r, 0.32, z + 0.2, 0.68, z + 1.35, PANEL)
                face(m, side, l, r, 0.68, z + 1.35, 0.05, z + 1.72, WHITE)
                if m.detail:
                    side_view = [(0, z + 0.2), (0.32, z + 0.2), (0.68, z + 1.35), (0.05, z + 1.72)]
                    cheek(m, side, l, side_view, PANEL, True)
                    cheek(m, side, r, side_view, PANEL, False)
                continue
            pane = OCCUPIED if occupied(side, floor, i) else TEAL
            inset = STEP * 0.09
            face(m, side, l + inset, r - inset, 0.06, z + 1.38, 0.06, z + 2.58, pane)
            if not m.detail:
                face(m, side, l, r, 0.5, z + 0.28, 0.72, z + 1.3, PANEL)
            else:
                face(m, side, l, r, 0.32, z + 0.28, 0.72, z + 0.72, PANEL)
                face(m, side, l, r, 0.72, z + 0.72, 0.72, z + 1.3, PANEL)
                flat(m, side, l, r, 0, 0.72, z + 1.3, WHITE)
                side_view = [(0, z + 0.28), (0.32, z + 0.28), (0.72, z + 0.72), (0.72, z + 1.3)]
                cheek(m, side, l, side_view, PANEL, True)
                cheek(m, side, r, side_view, PANEL, False)
                jamb = [(0, z + 1.3), (0.72, z + 1.3), (0, z + 2.8)]
                for edge, start in ((l, True), (r, False)):
                    cheek(m, side, edge, jamb, WHITE, start)
                    cheek(m, side, edge, jamb, SHADE, not start)
                mid = (l + r) / 2
                if side < 0:
                    face(m, side, mid - STEP * 0.012, mid + STEP * 0.012, 0.09, z + 1.38, 0.09, z + 2.58, WHITE)
    if not m.detail:
        # Broad bands stand in for the slab edges.
        for floor in range(FLOORS + 1):
            z = ROOMS + floor * PITCH
            for i in range(0, BAYS, 3):
                a = -HALF + i * STEP
                face(m, side, a, a + 3 * STEP, 0.3, z - 0.18, 0.3, z + 0.18, WHITE)
    if m.detail:
        for i in range(BAYS + 1):
            a = -HALF + i * STEP
            w = STEP * 0.045
            face(m, side, a - w, a + w, 0.34, ROOMS, 0.34, DECK, WHITE)
            pier = [(0, ROOMS), (0.34, ROOMS), (0.34, DECK), (0, DECK)]
            cheek(m, side, a - w, pier, WHITE, True)
            cheek(m, side, a + w, pier, WHITE, False)


def street_floors(m):
    """Lobby and shops below the room grid, partly behind the canopy."""
    for i in range(BAYS):
        a = -HALF + i * STEP
        l, r = a + STEP * 0.07, a + STEP * 0.93
        lobby = 13 <= i <= 22
        low = warm("b99a72") if lobby and i % 3 != 1 else glass("35464b")
        face(m, -1, l, r, 0.06, 0.75, 0.06, 4.0, low)
        face(m, -1, l, r, 0.06, 5.0, 0.06, 7.5, warm("a9a391") if i % 7 == 2 else glass("4a5d60"))
        if m.detail:
            face(m, -1, a, a + STEP, 0.09, 0.02, 0.09, 0.7, DARK)
            for t in (0.36, 0.64):
                x = a + STEP * t
                face(m, -1, x - STEP * 0.02, x + STEP * 0.02, 0.1, 5.0, 0.1, 7.5, WHITE)


def slab(m):
    body = band(R, R + DEPTH)
    m.prism(body, 0, ROOMS, "c4c5c1", cap=False)
    m.prism(body, ROOMS, DECK, RECESS, cap="b3b4b0")
    street_floors(m)
    for side in (-1, 1):
        rooms(m, side)
    # Balcony level, set back under a projecting roof.
    m.prism(band(R + 2, R + DEPTH - 2, -HALF * 0.995, HALF * 0.995), DECK, ROOF - 0.8, WHITE, cap=False)
    for side in (-1, 1):
        for i in range(1, BAYS):
            a = -HALF + i * STEP
            if i % 2:
                face(m, side, a - STEP * 0.06, a + STEP * 0.06, -1.95, DECK + 0.7, -1.95, ROOF - 0.8, DARK)
            elif m.detail:
                face(m, side, a - STEP * 0.05, a + STEP * 0.05, -1.88, DECK, -1.88, ROOF - 0.8, "dfe0dc")
    roof = band(R + 0.7, R + DEPTH - 0.7)
    m.prism(roof, ROOF - 0.8, ROOF, metal("dfe2e3"), cap="a9adad", bottom=True)
    # Plain end walls close the arc.
    for s in (-1, 1):
        a = s * HALF
        x0, y0 = at(a, R - 0.75)
        x1, y1 = at(a, R + DEPTH + 0.75)
        m.box((x0 + x1) / 2 + s * 0.2 * cos(a), (y0 + y1) / 2 - 0.2 * sin(HALF),
              0, DEPTH + 1.5, 0.5, ROOF - 0.35, WHITE, pi / 2 - a, bottom=False)


def roof_gear(m):
    # Long solar arrays on both sides of the sign block.
    for first, last in ((1, 6), (6.4, 11), (11.4, 16), (26.8, 31), (31.4, 35)):
        a0, a1 = -HALF + first * STEP, -HALF + last * STEP
        for r0, r1 in ((R + 2.2, R + 7), (R + 7.9, R + 14.2)):
            n = 5 if m.detail else 2
            m.prism(band(r0, r1, a0, a1, n), ROOF + 0.25, ROOF + 0.42, glass("2b3742"))
            if m.detail:
                mid = (r0 + r1) / 2
                m.prism(band(mid - 0.05, mid + 0.05, a0, a1, n), ROOF + 0.42, ROOF + 0.45, GREY)
    # The blank sign block follows the curve, right of centre.
    a0, a1 = -HALF + 17 * STEP, -HALF + 26 * STEP
    block = band(R + 3, R + 12.5, a0, a1, 9)
    m.prism(block, ROOF, SIGN, "e6e5df", cap="8f9493")
    m.box(*at(a0 - STEP * 0.75, R + 10), ROOF, 5.4, 5, 3.9, WHITE, -a0)
    trim = lambda s, e, z0, z1: m.prism(band(R + 2.9, R + 2.98, s, e, 6), z0, z1, "c3c4bf")
    for z in (ROOF + 1.0, SIGN - 0.6):
        trim(a0 + STEP * 0.6, a1 - STEP * 0.6, z, z + 0.1)
    if m.detail:
        for i in range(1, 18):
            a = a0 + (a1 - a0) * i / 18
            face(m, -1, a - 0.00018, a + 0.00018, -2.97, ROOF, -2.97, SIGN, "b9bab5")
        # Open steel framing over the block.
        for i in range(10):
            a = a0 + (a1 - a0) * i / 9
            m.beam((*at(a, R + 3.3), SIGN + 0.45), (*at(a, R + 12.2), SIGN + 0.45), 0.07, "c3c8c9", 4)
        for r in (R + 3.3, R + 7.7, R + 12.2):
            path = [(*p, SIGN + 0.45) for p in arc(r, a0, a1, 9)]
            m.rail(path, 0.07, "c3c8c9", 4)
        # Maintenance rail along the rear roof edge.
        for z in (0.55, 1.05):
            m.rail([(*p, ROOF + z) for p in arc(R + DEPTH - 1, n=18)], 0.035, "a3a9aa", 3)
        for x, y in arc(R + DEPTH - 1, n=18):
            m.box(x, y, ROOF, 0.07, 0.07, 1.05, "a3a9aa", bottom=False)
        # Condensers on the balcony deck.
        for bay in (4.5, 5.5, 6.2, 13.3, 14.1, 20.4):
            a = -HALF + bay * STEP
            m.box(*at(a, R + 1.2), DECK, 1.1, 0.7, 1.9, "bfc2bf", -a, bottom=False)


def core(m):
    ring = core_ring()[::-1]
    # Keep the outline counterclockwise for outward walls.
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(ring, ring[1:] + ring[:1]))
    ring = ring if area > 0 else ring[::-1]
    m.prism(ring, 0, ROOF + 0.9, WHITE, cap="63675f")

    def p(out, r):
        x, y = at(-HALF, r)
        return (x - out * cos(HALF), y - out * sin(HALF))
    # Tall dark stair window on the end face.
    c, d = p(4.25, R + 11.2), p(4.25, R + 9.0)
    m.quad((*c, 3), (*d, 3), (*d, ROOF - 1.8), (*c, ROOF - 1.8), glass("27323b"))
    if m.detail:
        e, f = p(4.3, R + 11.2), p(4.3, R + 9.0)
        for i in range(1, 7):
            z = 3 + i * 2.8
            m.quad((*e, z), (*f, z), (*f, z + 0.14), (*e, z + 0.14), GREY)
    m.box(*p(2.1, R + DEPTH - 0.3), ROOF + 0.9, 4.2, 0.5, 1.9, WHITE, HALF)
    # Telecom masts.
    masts = [(1.0, 6), (3.3, 6.4), (1.2, 9), (3.4, 10), (1.1, 12.6), (3.2, 14)]
    for i, (out, r) in enumerate(masts if m.detail else masts[::2]):
        x, y = p(out, R + r)
        m.box(x, y, ROOF + 0.9, 0.12, 0.12, 3.6, "b9bebf", bottom=False)
        m.box(x, y - 0.2, ROOF + 2.4, 0.42, 0.26, 2.2, "dcdfde", i * 0.8)


def canopy(m):
    west, east, south = CX - 18.5, CX + 18.5, -26.1
    ring = CANOPY[:2] + arc(R + 0.1, front_angle(18.5), -front_angle(18.5), 10)
    m.prism(ring, 5.3, 7.1, metal("bcc4c6"), cap="969c9b", bottom=False)
    m.cap([(x, y) for x, y in ring][::-1], 5.3, "e4dfd4")
    for z in (5.22, 7.02):
        m.box(CX, south - 0.03, z, 37.3, 0.3, 0.18, "4b5357")
        for x in (west, east):
            m.box(x, (south - 10) / 2, z, 0.3, -10 - south, 0.18, "4b5357")
    if m.detail:
        # A fine screen covers the fascia. Diagonals suggest its pattern.
        for i in range(37):
            x = west + 0.5 + i
            for a, b in ((-0.42, 0.42), (0.42, -0.42)):
                m.quad((x + a - 0.03, south - 0.02, 5.45), (x + a + 0.03, south - 0.02, 5.45),
                       (x + b + 0.03, south - 0.02, 6.98), (x + b - 0.03, south - 0.02, 6.98), "dde2e2")
        for i in range(24):
            m.box(CX, -24.8 + i * 0.55, 5.12, 33, 0.12, 0.13, "8e6440", top=False)
    # Planted round columns in pale bowls.
    for x in (-13.5, -4.5, 4.5, 13.5):
        m.column(CX + x, -23.6, 0.05, 1.25, 0.65, "c8c6bd", 12, upper=1.65)
        m.column(CX + x, -23.6, 0.7, 1.15, 4.6, "6d7442", 12, cap=False)
        if m.detail:
            for k in range(14):
                a = 2 * pi * k / 14
                px, py = CX + x + 1.22 * cos(a), -23.6 + 1.22 * sin(a)
                m.box(px, py, 0.7, 0.07, 0.07, 4.6, "a98a4c", a, top=False, bottom=False)
    for x in (-9, 0, 9):
        m.box(CX + x, -18, 5.08, 2.2, 0.35, 0.1, lit("ffd9a0"))


def front_angle(x):
    """Angle where the front wall passes a given distance from the middle."""
    return asin(x / R)


def forecourt(m):
    m.cap([(CX - 20, -27), (CX + 20, -27), *arc(R - 0.2, front_angle(20), -front_angle(20), 8)],
          0.07, pavers("a9a49b"))
    # Planter against the lobby glass.
    a = front_angle(15)
    m.prism(band(R - 1.5, R - 0.35, -a, -a * 0.15, 6), 0.07, 0.75, DARK, cap="55693c")
    m.prism(band(R - 1.5, R - 0.35, a * 0.15, a, 6), 0.07, 0.75, DARK, cap="55693c")
    # Low blank sign wall in a planted bed beside the canopy.
    m.prism([(CX + 21, -26.6), (CX + 35, -26.2), (CX + 35, -22), (CX + 21, -22)], 0, 0.55, "b9b7af", cap="58713d")
    m.box(CX + 28, -25.2, 0.55, 9.5, 0.4, 1.0, "aeb0ab")
    if m.detail:
        for i in range(9):
            m.dome(CX + 22 + i * 1.5, -23.1 + 0.4 * sin(i * 2), 0.5, 0.75, 0.85 + 0.2 * cos(i), "5f7b40", 7, 3)
    # Flagpoles, with plain cloth.
    for i, tint in enumerate(("b8383c", "d2a63a", "b8383c", "b8383c", "e8e6e0")):
        x, y = CX + 22.5 + i * 2.8, -20.8
        m.column(x, y, 0, 0.09, 11.5, "c5cacb", 6 if m.detail else 4, upper=0.06)
        for s in (0, 0.03):
            quad = [(x + 0.08, y + s, 9.0), (x + 1.0, y - 0.25 + s, 8.6), (x + 1.1, y - 0.25 + s, 10.6), (x + 0.08, y + s, 11.2)]
            m.quad(*(quad[::-1] if s else quad), tint)
    for i in range(6):
        a = -HALF + (3 + i * 1.7) * STEP
        m.tree(*at(a, R - 5.5), 0, 6.5 + (i % 3) * 0.7, "oak")


def build(m):
    slab(m)
    roof_gear(m)
    core(m)
    canopy(m)
    forecourt(m)
