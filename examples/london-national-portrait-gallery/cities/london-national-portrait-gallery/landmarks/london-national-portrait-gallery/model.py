"""National Portrait Gallery, London. The 1896 north front faces negative Y.

Positive X runs west along Orange Street, positive Y runs south towards the
National Gallery. Wing sizes are estimates checked against a generalized
OS OpenMap Local outline. No lettering, banners or portrait artwork.
"""

from math import cos, hypot, pi, sin

from art import Wall, ashlar, glass, metal, standing_seam, warm

# Wings, in metres. The main block is nine bays wide.
X0, X1, DEEP = -20.5, 20.5, 27.0
LOW = [(-27.2, 6.2), (-20.5, 6.2), (-20.5, 16.5), (-27.2, 16.5)]
EAST_A, EAST_B = (-37.4, 66.0), (-34.9, 27.5)
DUVEEN = [(24.0, 0.4), (62.0, -2.6), (63.1, 11.4), (24.0, 14.4)]

PLACE = dict(
    name="National Portrait Gallery",
    at=[-0.1281159, 51.5095492],
    angle=189.0,
    view=[1, 19, 7, 18.45, 56, 214],
    replace=[
        [
            (-20.5, 0), (20.5, 0), (20.5, 1.2), (24, 1.2), (24, 0.4),
            (62, -2.6), (63.1, 11.4), (24, 14.4), (20.5, 14.4), (20.5, 27),
            (-29, 27), (-31.4, 66), (-37.4, 66), (-37, 59), (-41, 54),
            (-36, 48), (-34.9, 27.5), (-36.2, 27.5), (-36.2, 16.5),
            (-27.2, 16.5), (-27.2, 6.2), (-20.5, 6.2),
        ]
    ],
    lot=dict(
        ground=[
            (-22, -8.2), (18.2, -8.2), (19.4, -1.4), (24, -0.4), (62.6, -3.4), (64, 12.2),
            (22, 15.2), (21.5, 28), (-27.9, 28), (-30.2, 67.2), (-39, 67.2),
            (-42.6, 54), (-38.2, 27), (-38.2, 14.6), (-29, 4),
        ],
        surface="plaza",
    ),
)

STONE = ashlar("ded6c6")
RUSTIC = ashlar("d3cab9")
WARMER = ashlar("d2c4a8")
TRIM = "ebe4d6"
SHADE = "b5ab9a"
GROOVE = "aaa191"
DARK = glass("26313a")
FRAME = "46382f"
BRONZE = metal("40342a")
LEAD = standing_seam("7c868c")
DECK = "8b8d8a"
IRON = metal("252d3c")
STEP = "a9a9a5"


def ring_arch(w, s, z, inner, outer, tint, out, n):
    """A raised half-round moulding around an opening."""

    def at(r, i, d):
        a = pi * i / n
        return w.pt(s + r * cos(a), z + r * sin(a), d)

    m = w.model
    for i in range(n):
        m.quad(at(inner, i, out), at(outer, i, out), at(outer, i + 1, out), at(inner, i + 1, out), tint)
        if m.detail:
            m.quad(at(outer, i, 0), at(outer, i + 1, 0), at(outer, i + 1, out), at(outer, i, out), tint)


def disc(w, s, z, r, tint, out, n=10):
    pts = [w.pt(s + r * cos(2 * pi * i / n), z + r * sin(2 * pi * i / n), out) for i in range(n)]
    for i in range(1, n - 1):
        w.model.tri(pts[0], pts[i], pts[i + 1], tint)


def band(w, z, h, depth, tint, grow=0.0):
    w.box(w.length / 2, z, w.length + 2 * grow, depth * 2, h, tint)


def cross_window(w, s, z, width, h, light=False):
    """Ground-floor opening with a stone cross and a stepped flat arch."""
    w.panel(s, z, width, h, warm("8d785b") if light else DARK, 0.05)
    m = w.model
    if m.detail:
        w.box(s, z, 0.24, 0.3, h, TRIM)
        w.box(s, z + h * 0.62, width, 0.3, 0.2, TRIM)
        for side in (-1, 1):
            w.box(s + side * (width / 2 + 0.14), z, 0.28, 0.3, h, TRIM)
        w.box(s, z - 0.22, width + 0.7, 0.5, 0.22, TRIM)
    voussoirs(w, s, z + h, width)


def voussoirs(w, s, z, width):
    if not w.model.detail:
        w.panel(s, z, width + 1.0, 0.8, TRIM, 0.07)
        return
    for i in range(-3, 4):
        # The flat-arch stones rise to the middle and splay outwards.
        top = 1.15 - 0.15 * abs(i)
        step = (width + 0.5) / 7
        lean = i * 0.09
        a, b = s + i * step - step * 0.45, s + i * step + step * 0.45
        w.model.quad(
            w.pt(a, z, 0.1), w.pt(b, z, 0.1),
            w.pt(b + lean, z + top, 0.1), w.pt(a + lean, z + top, 0.1), TRIM,
        )


def arch_window(w, s, z=7.75, light=False, blind=False):
    """Paired lights under a round arch, with a plain portrait roundel."""
    m = w.model
    n = 12 if m.detail else 6
    pane = RUSTIC if blind else warm("8f7a5c") if light else DARK
    w.panel(s, z, 2.25, 2.75, pane, 0.05)
    w.arch(s, z + 2.75, 2.7, 1.36, SHADE, 0.06, n)
    ring_arch(w, s, z + 2.77, 1.28, 1.78, TRIM, 0.24, n)
    disc(w, s, z + 3.35, 0.44, TRIM, 0.13, 12 if m.detail else 6)
    for side in (-1, 1):
        w.box(s + side * 1.44, z - 0.1, 0.56, 0.46, 2.85, TRIM)
    if m.detail:
        disc(w, s, z + 3.35, 0.3, SHADE, 0.16, 10)
        for side in (-1, 1):
            w.box(s + side * 1.44, z + 2.52, 0.7, 0.6, 0.28, TRIM)
            m.column(*w.xy(s + side * 1.28, 0.27), z, 0.09, 2.5, STONE, 6, cap=False)
            m.column(*w.xy(s + side * 1.58, 0.27), z, 0.09, 2.5, STONE, 6, cap=False)
            w.box(s + side * 0.6, z + 1.35, 0.95, 0.14, 0.07, FRAME)
        w.box(s, z + 2.68, 2.4, 0.34, 0.16, TRIM)
    m.column(*w.xy(s, 0.16), z, 0.12, 2.7, TRIM, 6, cap=False)


def rustication(w, z, top, openings, step=0.62):
    """Horizontal joints, broken wherever a door or window sits."""
    if not w.model.detail:
        return
    while z < top:
        at = 0.0
        for s, half, low, high in sorted(openings) + [(w.length, 0, 0, 99)]:
            if not low <= z <= high:
                continue
            if s - half - at > 0.15:
                w.panel((at + s - half) / 2, z, s - half - at, 0.07, GROOVE, 0.03)
            at = s + half
        z += step


def cornice(w, z, modillions=True):
    """The deep bracketed cornice, parapet and coping of the 1896 block."""
    m = w.model
    band(w, z - 0.75, 0.3, 0.14, TRIM, 0.14)
    band(w, z + 0.45, 0.42, 0.95, TRIM, 0.95)
    if m.detail and modillions:
        band(w, z - 0.45, 0.28, 0.26, SHADE, 0.26)
        n = round(w.length / 1.15)
        for i in range(n):
            w.box(w.length * (i + 0.5) / n, z - 0.12, 0.3, 1.5, 0.56, TRIM)
    else:
        band(w, z - 0.45, 0.9, 0.3, SHADE, 0.3)


def parapet(m, ring, z, h, thick=0.5):
    for a, b in zip(ring, ring[1:] + ring[:1]):
        w = Wall(m, a, b)
        w.box(w.length / 2, z, w.length, thick, h, STONE, -thick / 2)
        w.box(w.length / 2, z + h, w.length + 0.2, thick + 0.2, 0.18, TRIM, -thick / 2)
        if m.detail and w.length > 12:
            n = max(2, round(w.length / 4.5))
            for i in range(n + 1):
                w.box(0.4 + (w.length - 0.8) * i / n, z, 0.6, thick + 0.16, h + 0.26, TRIM, -thick / 2)


def lantern(m, x, y, z, w, d, curb, rise):
    """Glazed ridge roof with hipped ends above a top-lit gallery."""
    m.box(x, y, z, w, d, curb, TRIM, top=False, bottom=False)
    a, b = x - w / 2, x + w / 2
    c, e = y - d / 2, y + d / 2
    t, u, hip = z + curb, z + curb + rise, d * 0.35
    pane = glass("56686e")
    m.quad((a, c, t), (b, c, t), (b - hip, y, u), (a + hip, y, u), pane)
    m.quad((b, e, t), (a, e, t), (a + hip, y, u), (b - hip, y, u), pane)
    m.tri((b, c, t), (b, e, t), (b - hip, y, u), pane)
    m.tri((a, e, t), (a, c, t), (a + hip, y, u), pane)
    m.box(x, y, u - 0.06, w - 2 * hip, 0.24, 0.16, TRIM)
    if m.detail:
        n = max(3, round(w / 1.7))
        for i in range(1, n):
            q = a + w * i / n
            inset = min(1, (q - a) / hip, (b - q) / hip)
            top = t + rise * inset
            m.beam((q, c, t + 0.05), (q, y + (c - y) * (1 - inset), top + 0.05), 0.05, TRIM, 3)
            m.beam((q, e, t + 0.05), (q, y + (e - y) * (1 - inset), top + 0.05), 0.05, TRIM, 3)


BAYS = (-17.1, -12.6, -8.7, -4.8, 0, 4.8, 8.7, 12.6, 17.1)


def main_block(m):
    ring = [(X0, 0), (X1, 0), (X1, DEEP), (X0, DEEP)]
    m.prism(ring, 0, 7.1, RUSTIC, cap=False)
    m.prism(ring, 7.1, 17.2, STONE, cap=DECK)
    front = m.wall(ring[0], ring[1])
    openings = []
    for i, x in enumerate(BAYS):
        s = x - X0
        if i in (1, 2, 3):
            # Three new doorways, left open to a lit hall. The door reliefs are omitted.
            w = 2.15
            front.panel(s, 0.95, w, 4.0, warm("5a4433"), 0.05)
            voussoirs(front, s, 4.95, w)
            for side in (-1, 1):
                front.box(s + side * (w / 2 - 0.2), 0.95, 0.4, 0.44, 4.0, BRONZE)
                if m.detail:
                    front.box(s + side * (w / 2 + 0.16), 0.95, 0.32, 0.36, 4.0, TRIM)
            openings.append((s, w / 2 + 0.75, 0, 6.2))
        else:
            cross_window(front, s, 1.9, 2.0, 3.05, light=i == 6)
            openings.append((s, 1.6, 1.6, 6.1))
        arch_window(front, s, light=i in (2, 5, 8))
        if m.detail:
            for side in (-0.75, 0.75):
                disc(front, s + side, 6.62, 0.24, DARK, 0.06, 8)
            front.panel(s, 14.75, 1.1, 0.42, DARK, 0.05)
    rustication(front, 1.2, 6.2, openings)
    # A blank string course holds the place of the name above the doors.
    front.box(BAYS[2] - X0, 6.13, 7.2, 0.14, 0.26, TRIM)

    east = m.wall((X0, 6.2), (X0, 0))
    cross_window(east, 3.1, 1.9, 2.0, 3.05)
    rustication(east, 1.2, 6.2, [(3.1, 1.6, 1.6, 6.1)])
    side = m.wall((X0, 16.5), (X0, 0))
    for i, s in enumerate((2.9, 7.7, 13.2)):
        arch_window(side, s, light=i == 1, blind=i == 0)
        if m.detail:
            side.panel(s, 14.75, 1.1, 0.42, DARK, 0.05)

    west = m.wall(ring[1], ring[2])
    for w in (front, m.wall(ring[3], ring[0]), west):
        band(w, 6.95, 0.34, 0.24, TRIM, 0.24)
        band(w, 14.3, 0.18, 0.12, TRIM, 0.12)
        cornice(w, 16.2)
    if m.detail:
        for w in (front, side):
            band(w, 10.45, 0.16, 0.08, TRIM, 0.08)
        band(front, 0, 0.95, 0.16, SHADE, 0.16)
        for k in range(12):
            for x, turn in ((X0, 1), (X1, -1)):
                long = 0.95 if k % 2 else 0.6
                front.box(x - X0 + turn * long / 2, 7.45 + k * 0.56, long, 0.14, 0.46, TRIM)
        for s in (BAYS[0] + 2.25 - X0, BAYS[4] - 2.45 - X0, BAYS[4] + 2.45 - X0, BAYS[8] - 2.25 - X0):
            front.box(s, 0.95, 0.1, 0.2, 15.0, "6d6a65")
    parapet(m, ring, 17.07, 2.0)

    # Three ranges of top-lit galleries behind the parapet.
    for y, d, rise in ((5.1, 5.6, 1.45), (11.2, 3.8, 1.0), (17.2, 5.8, 1.45)):
        for x, w in ((-14.2, 10.2), (-1.6, 12.4), (12.0, 12.2)):
            lantern(m, x, y, 17.2, w, d, 0.65, rise)


def ondaatje(m):
    """The rooftop restaurant and plant above the infill beside the National Gallery."""
    m.box(-1.5, 23.9, 17.2, 34, 5.0, 3.0, metal("b9bdb9"), top=False, bottom=False)
    m.quad((-18.7, 21.2, 20.2), (15.7, 21.2, 20.2), (15.7, 26.6, 21.3), (-18.7, 26.6, 21.3), LEAD)
    m.quad((15.5, 26.4, 20.2), (-18.5, 26.4, 20.2), (-18.7, 26.6, 21.3), (15.7, 26.6, 21.3), metal("9ba3a4"))
    for x, turn in ((-18.6, -1), (15.6, 1)):
        p = [(x, 21.3, 20.2), (x, 26.5, 20.2), (x, 26.5, 21.27)]
        m.tri(*(p if turn > 0 else p[::-1]), metal("9ba3a4"))
    south = m.wall((15.5, 26.4), (-18.5, 26.4))
    n = 11
    for i in range(n):
        s = south.length * (i + 0.5) / n
        south.panel(s, 17.8, 2.7, 2.2, warm("a08a68") if i in (2, 3, 6, 9) else glass("4c6470"), 0.05)
    north = m.wall((-18.5, 21.4), (15.5, 21.4))
    north.panel(17, 18.1, 32, 1.5, glass("5c717a"), 0.05)
    m.box(17.9, 23.4, 17.2, 4.2, 5.6, 4.6, metal("a7adab"))
    if m.detail:
        for i in range(5):
            m.box(17.9, 20.56, 18.0 + i * 0.65, 3.4, 0.1, 0.16, "7a8080")
        for i in range(n + 1):
            south.box(south.length * i / n, 17.4, 0.16, 0.26, 2.8, TRIM)


def low_return(m):
    """The single-storey stepped bay between the main block and old entrance."""
    m.prism(LOW, 0, 7.1, RUSTIC, cap="8f9492")
    north = m.wall(LOW[0], LOW[1])
    east = m.wall(LOW[3], LOW[0])
    cross_window(north, 3.2, 1.9, 1.9, 3.05, light=True)
    for i, s in enumerate((2.9, 7.6)):
        cross_window(east, s, 1.9, 1.9, 3.05, light=i == 1)
    rustication(north, 0.6, 6.2, [(3.2, 1.55, 1.6, 6.1)])
    rustication(east, 0.6, 6.2, [(2.9, 1.55, 1.6, 6.1), (7.6, 1.55, 1.6, 6.1)])
    for w in (north, east):
        band(w, 6.75, 0.42, 0.42, TRIM, 0.42)
        if m.detail:
            n = round(w.length / 0.8)
            for i in range(n):
                w.box(w.length * (i + 0.5) / n, 6.4, 0.26, 0.6, 0.36, SHADE)


def old_entrance(m):
    """Pedimented block on St Martin's Place with a round-arched doorway."""
    west, east, a, b = X0, -36.2, 16.5, 27.5
    mid = (a + b) / 2
    # Stair hall behind, a little taller, with a low lead roof.
    hall = [(-30.0, a), (west, a), (west, b), (-30.0, b)]
    m.prism(hall, 0, 12.3, STONE, cap=False)
    inner = [(-29.2, a + 1.1), (west, a + 1.1), (west, b - 1.1), (-29.2, b - 1.1)]
    m.prism(hall, 12.3, 14.4, LEAD, cap="7d8485", roof=inner)
    flank = m.wall(hall[0], hall[1])
    band(flank, 11.8, 0.5, 0.35, TRIM, 0.0)
    for i in range(4):
        flank.panel(1.9 + i * 2.2, 9.6, 1.0, 1.35, "8e8b82", 0.05)

    ring = [(east, a), (-30.0, a), (-30.0, b), (east, b)]
    m.prism(ring, 0, 7.3, RUSTIC, cap=False)
    m.prism(ring, 7.3, 11.0, STONE, cap=False)
    front = m.wall(ring[3], ring[0])
    north = m.wall(ring[0], ring[1])
    mids = front.length / 2
    n = 16 if m.detail else 8
    # East doorway. The royal arms in the arch are left as a plain tympanum.
    front.panel(mids, 0.3, 3.9, 3.6, warm("5a4433"), 0.05)
    front.arch(mids, 3.9, 3.9, 1.95, SHADE, 0.06, n)
    ring_arch(front, mids, 3.9, 1.95, 2.45, TRIM, 0.3, n)
    ring_arch(front, mids, 3.9, 2.45, 3.2, WARMER, 0.16, n)
    front.box(mids, 3.65, 4.0, 0.3, 0.34, TRIM)
    front.box(mids, 0.3, 0.28, 0.3, 3.4, TRIM)
    for turn in (-1, 1):
        front.box(mids + turn * 2.2, 0.3, 0.5, 0.6, 3.6, TRIM)
    rustication(front, 0.6, 7.0, [(mids, 3.25, 0, 7.05)])
    # North doorway in the flank.
    m1 = north.length / 2
    north.panel(m1, 0.6, 2.0, 2.7, DARK, 0.05)
    north.arch(m1, 3.3, 2.0, 1.0, SHADE, 0.06, n)
    ring_arch(north, m1, 3.3, 1.0, 1.5, TRIM, 0.22, n)
    rustication(north, 0.6, 7.0, [(m1, 1.6, 0, 5.0)])
    for w, count in ((front, 5), (north, 3)):
        band(w, 7.1, 0.34, 0.24, TRIM, 0.24)
        band(w, 10.5, 0.62, 0.55, TRIM, 0.55)
        for i in range(count):
            s = w.length * (i + 0.5) / count
            if i % 2:
                w.panel(s, 8.0, 1.05, 1.7, DARK, 0.06)
            else:
                disc(w, s, 8.95, 0.74, TRIM, 0.1, 14 if m.detail else 8)
                if m.detail:
                    disc(w, s, 8.95, 0.54, SHADE, 0.13, 12)
        for i in range(count + 1):
            s = min(max(w.length * i / count, 0.3), w.length - 0.3)
            w.box(s, 7.44, 0.42, 0.3, 3.0, TRIM)
            if m.detail:
                w.box(s, 10.1, 0.6, 0.44, 0.34, TRIM)
        if m.detail:
            k = round(w.length / 0.42)
            for i in range(k):
                w.box(w.length * (i + 0.5) / k, 10.28, 0.2, 0.72, 0.2, SHADE)
    # Gable roof and pediment.
    lo, hi, over = 11.12, 13.75, 0.6
    e, r = east - over, -29.6
    m.tri((east, b, lo), (east, a, lo), (east, mid, hi - 0.2), WARMER)
    for y in (a - over, b + over):
        if y < mid:
            m.quad((e, y, lo), (r, y, lo), (r, mid, hi), (e, mid, hi), LEAD)
        else:
            m.quad((r, y, lo), (e, y, lo), (e, mid, hi), (r, mid, hi), LEAD)
        m.beam((e + 0.25, y, lo + 0.08), (e + 0.25, mid, hi + 0.06), 0.3, TRIM, 4)


def south_wing(m):
    """The shallow wing that completes the National Gallery's east side."""
    w = m.wall(EAST_A, EAST_B)
    # The wall runs from the south end to the old entrance.
    L = w.length
    back = -6.0
    ring = [w.xy(0, back), w.xy(0), w.xy(L), w.xy(L, back)]
    ring = ring if area(ring) > 0 else ring[::-1]
    m.prism(ring, 0, 11.6, WARMER, cap="8c908e")
    bow, r = 12.6, 5.3
    south, north = (0.0, 6.4), (L - 11.0, L)

    def pilaster(s, out):
        w.box(s, 1.6, 0.95, 0.5, 8.1, TRIM, out)
        w.box(s, 9.0, 1.25, 0.8, 0.8, TRIM, out)
        if m.detail:
            w.box(s, 1.2, 1.2, 0.7, 0.4, TRIM, out)

    for lo, hi, out in ((*south, 1.1), (*north, 1.1)):
        mid = (lo + hi) / 2
        w.box(mid, 0, hi - lo, out + 0.6, 11.6, WARMER, (out - 0.6) / 2, top="8c908e")
        w.box(mid, 9.95, hi - lo + 0.9, out + 1.2, 1.3, TRIM, (out - 0.2) / 2)
        w.box(mid, 11.6, hi - lo, 1.0, 1.5, TRIM, out - 0.5)
        w.box(mid, 0, hi - lo + 0.24, 0.5, 1.2, SHADE, out)
        for s in (lo + 0.7, hi - 0.7) if hi - lo < 8 else (lo + 0.7, lo + 2.2, hi - 2.2, hi - 0.7):
            pilaster(s, out)
        s = mid
        w.panel(s, 2.2, 1.5, 2.3, DARK, out + 0.06)
        w.panel(s, 5.9, 1.5, 2.5, warm("8d785b") if lo else DARK, out + 0.06)
        if m.detail:
            w.box(s, 5.6, 2.1, 0.4, 0.24, TRIM, out)
            w.box(s, 8.4, 2.1, 0.4, 0.24, TRIM, out)
    # Recessed links on both sides of the bow.
    for lo, hi in ((south[1], bow - r), (bow + r, north[0])):
        if hi - lo < 1.2:
            continue
        w.box((lo + hi) / 2, 9.95, hi - lo, 0.9, 1.3, TRIM)
        n = max(1, round((hi - lo) / 3.2))
        for i in range(n):
            s = lo + (hi - lo) * (i + 0.5) / n
            door = i == n // 2
            w.panel(s, 0.4 if door else 2.2, 1.5, 3.4 if door else 2.3, warm("5a4433") if door else DARK, 0.06)
            w.panel(s, 5.9, 1.5, 2.5, DARK, 0.06)
    # The half-round colonnade.
    steps = 14 if m.detail else 8

    def curve(radius, i, count):
        a = pi * i / count
        return w.xy(bow - radius * cos(a), radius * sin(a))

    def drum(radius, z, top, tint, cap):
        pts = [curve(radius, i, steps) for i in range(steps + 1)]
        pts = pts if area(pts) > 0 else pts[::-1]
        m.prism(pts, z, top, tint, cap=cap)

    drum(r, 0, 1.5, SHADE, TRIM)
    drum(r - 1.0, 1.5, 9.4, WARMER, False)
    drum(r, 9.3, 9.95, TRIM, False)
    drum(r + 0.35, 9.95, 11.25, TRIM, TRIM)
    drum(r - 0.4, 11.25, 13.0, TRIM, LEAD)
    under = [curve(r, i, steps) for i in range(steps + 1)]
    m.cap(under if area(under) < 0 else under[::-1], 9.3, SHADE)
    for i in range(6):
        x, y = curve(r - 0.5, i + 0.5, 6)
        m.column(x, y, 1.5, 0.45, 7.2, TRIM, 10 if m.detail else 6, upper=0.39, cap=False)
        m.column(x, y, 8.6, 0.42, 0.75, TRIM, 8 if m.detail else 5, upper=0.62, cap=False)
    for i in range(5):
        a, b = curve(r - 0.94, i + 0.75, 6), curve(r - 0.94, i + 1.25, 6)
        g = Wall(m, a, b)
        if i < 5:
            g.panel(g.length / 2, 5.6, 1.3, 2.6, warm("8d785b") if i in (1, 3) else DARK, 0.12)
    # Balustrade between the raised end blocks.
    for lo, hi in ((south[1], bow - r), (bow + r, north[0])):
        if hi - lo < 1.2:
            continue
        w.box((lo + hi) / 2, 12.55, hi - lo, 0.4, 0.2, TRIM, -0.1)
        if m.detail:
            n = round((hi - lo) / 0.42)
            for i in range(n):
                w.box(lo + (hi - lo) * (i + 0.5) / n, 11.6, 0.18, 0.2, 0.95, TRIM, -0.1)
        else:
            w.box((lo + hi) / 2, 11.6, hi - lo, 0.2, 0.95, SHADE, -0.1)
    lead = [w.xy(0.6, -5.4), w.xy(0.6, -0.9), w.xy(L - 0.6, -0.9), w.xy(L - 0.6, -5.4)]
    top = [w.xy(2.4, -3.3), w.xy(2.4, -3.0), w.xy(L - 2.4, -3.0), w.xy(L - 2.4, -3.3)]
    if area(lead) < 0:
        lead, top = lead[::-1], top[::-1]
    m.prism(lead, 11.6, 13.2, LEAD, roof=top)


def area(ring):
    return sum(a * d - b * c for (a, b), (c, d) in zip(ring, ring[1:] + ring[:1])) / 2


def duveen(m):
    """The restrained 1933 Orange Street wing and its recessed link."""
    m.box(22.25, 7.6, 0, 3.5, 13.0, 13.4, RUSTIC, top=DECK)
    link = m.wall((20.5, 1.1), (24.0, 1.1))
    link.panel(1.75, 0.3, 1.7, 3.2, DARK, 0.05)
    link.panel(1.75, 5.2, 1.5, 6.6, glass("3a4a54"), 0.05)
    m.prism(DUVEEN, 0, 14.0, STONE, cap=DECK)
    walls = m.walls(DUVEEN)
    for w in walls:
        band(w, 0, 1.1, 0.14, SHADE, 0.14)
        band(w, 12.7, 0.5, 0.4, TRIM, 0.4)
        if m.detail:
            band(w, 5.6, 0.22, 0.1, TRIM, 0.1)
            band(w, 12.35, 0.35, 0.18, SHADE, 0.18)
    parapet(m, DUVEEN, 13.9, 1.1)
    front = walls[0]
    for i in range(5):
        s = front.length * (i + 0.5) / 5
        lit_room = i == 1
        front.panel(s, 1.7, 1.9, 3.0, DARK, 0.05)
        front.panel(s, 6.4, 1.9, 4.4, warm("8d785b") if lit_room else DARK, 0.05)
        if m.detail:
            for z, h in ((1.7, 3.0), (6.4, 4.4)):
                for side in (-1, 1):
                    front.box(s + side * 1.08, z, 0.26, 0.26, h, TRIM)
                front.box(s, z + h, 2.42, 0.26, 0.26, TRIM)
                front.box(s, z - 0.2, 2.5, 0.4, 0.2, TRIM)
                front.box(s, z, 0.09, 0.16, h, FRAME)
                for k in range(1, 4):
                    front.box(s, z + h * k / 4, 1.9, 0.14, 0.06, FRAME)
    end = walls[1]
    for s in (4, 10):
        end.panel(s, 6.4, 1.6, 3.4, DARK, 0.05)
    # Long top light, stair head and plant.
    lean = -3.0 / hypot(38.0, 3.0)
    for i in range(3):
        x = 31.0 + i * 11.6
        lantern(m, x, 6.6 + (x - 24) * lean, 14.0, 9.4, 5.4, 0.7, 1.3)
    m.box(26.0, 11.6, 14.0, 3.0, 3.4, 2.3, metal("a7adab"))


def forecourt(m):
    """Entrance bridge and steps, lightwells and the iron railings."""
    mid = BAYS[2]
    # The landing sits above a broad flight that turns towards Charing Cross Road.
    for i in range(6):
        z = 0.95 - 0.16 * i
        grow = 0.42 * i
        ring = [(mid - 6.0 - grow, -0.1), (mid - 6.0 - grow, -5.2 - grow), (mid + 6.0, -5.2 - grow), (mid + 6.0, -0.1)]
        if not m.detail and i % 2:
            continue
        m.prism(ring, 0, z, STEP, cap="bdbcb6" if i == 0 else STEP)
    m.box(mid + 7.0, -6.2, 0, 3.2, 1.0, 1.25, "8d908f")
    m.box(mid + 7.0, -6.2, 1.25, 3.4, 0.5, 0.75, "20242a")
    for x in (mid - 3.9, mid, mid + 3.9):
        m.light(x, -0.7, 4.6, 4.2, "ffc98a")
    m.light(-37.0, 22, 3.6, 4.2, "ffc98a")

    def fence(path):
        for a, b in zip(path, path[1:]):
            w = Wall(m, a, b)
            w.box(w.length / 2, 0, w.length, 0.4, 0.5, RUSTIC)
            if m.detail:
                for z in (0.65, 1.75):
                    w.box(w.length / 2, z, w.length, 0.06, 0.06, IRON)
                n = max(1, round(w.length / 0.55))
                for i in range(n + 1):
                    m.beam(w.pt(w.length * i / n, 0.5, 0), w.pt(w.length * i / n, 2.05, 0), 0.03, IRON, 3)
                for i in range(max(2, round(w.length / 4) + 1)):
                    s = w.length * i / max(1, round(w.length / 4))
                    w.box(s, 0.5, 0.16, 0.16, 1.75, IRON)
            else:
                for z in (0.95, 1.75):
                    m.wire(w.pt(0, z, 0), w.pt(w.length, z, 0), 0.05, IRON)

    fence([(-1.6, -0.3), (-1.6, -5.2), (17.6, -5.2), (17.6, -0.3)])
    fence([(-16.9, -0.3), (-16.9, -3.6), (-20.6, -3.4), (-30.6, 7.4), (-36.6, 14.6)])
    fence([(-38.4, 29.0), (-39.4, 45.6)])
    # The sunken learning-centre courts read as dark paving.
    for x0, x1, y0, y1 in ((-1.3, 17.3, -4.9, -0.3), (-20.3, -17.2, -3.1, -0.3)):
        m.cap([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 0.14, "6b6d6c")


def build(m):
    main_block(m)
    ondaatje(m)
    low_return(m)
    old_entrance(m)
    south_wing(m)
    duveen(m)
    forecourt(m)
