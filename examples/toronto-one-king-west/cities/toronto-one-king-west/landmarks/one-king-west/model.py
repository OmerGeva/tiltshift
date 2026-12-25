"""One King West: the 1914 Dominion Bank block and the slim 2005 tower.

+Y faces King Street, +X faces Yonge Street. Plans follow City Planning shape
2574. Tier elevations between the ground and the 176 m top are estimates.
"""
from math import pi

from art import ashlar, glass, leaf, metal, pavers, warm, window

PLACE = dict(
    name="One King West",
    at=[-79.37806, 43.64889],
    angle=16.65,
    view=[-4, -10, 78, 17.15, 62, 200],
    anchor=[-12.8, -11.1, 178],
    replace=[[[-20.2, -36.15], [-11.4, -36.15], [-11.4, -36.8], [11.6, -36.8],
              [11.6, 15.1], [-11.4, 15.1], [-11.4, 14.0], [-20.2, 14.0]]],
    lot=dict(ground=[-20.7, -38.2, 12.7, 17.1], surface="plaza"),
)

GRANITE = ashlar("aaa9a4")
GRANITE_TRIM = "b9b7b0"
TERRA = "ddd3bf"
TERRA_TRIM = "e9e0ce"
SPANDREL = "cbbfa9"
CORNICE = "8d8272"
PRECAST = "e6e2d8"
PANE = glass("40505c")
TOWER_PANE = glass("6d8b9b")
CROWN = glass("9fbcc3")
FLOOR_LINE = "dce5e4"
AWNING = "26304a"

W, E, S, N = -11.36, 11.54, -36.72, 15.03
SHAFT, ATTIC, EAVE, BANK_TOP = 15.9, 45.4, 53.6, 56.4
CX, CY = -12.8, -11.11
TOP, T1, T2, T3, T4 = 176.0, 158.0, 162.0, 166.0, 169.5
FLOOR = 3.06


def occupied(*key):
    """Repeatable sparse room pattern, shared by both detail levels."""
    h = 2166136261
    for k in key:
        h = ((h ^ (k + 37)) * 16777619) & 0xFFFFFFFF
    return ((h ^ (h >> 13)) * 1274126177 >> 9) % 100 < 17


def pane(key, dark):
    if not occupied(*key):
        return dark
    return window("87949a") if key[-1] % 3 else warm("8e979b")


# ---- The 1914 bank ---------------------------------------------------------

YONGE = [-31.4, -24.6, -19.1, -13.6, -8.15, -2.65, 2.85, 9.7]


def bank_faces(m):
    """Wall and bay list: centre along the wall, window width, panes, arch."""
    east = m.wall((E, S), (E, N))
    north = m.wall((E, N), (W, N))
    south = m.wall((W, S), (E, S))
    ends = [(-7.55, 1.5, 1), (-3.2, 2.3, 2), (.05, 2.3, 2), (3.35, 2.3, 2), (7.65, 1.5, 1)]
    return [
        (0, east, [(y - S, 2.5, 2) for y in YONGE]),
        (1, north, [(E - x, w, n) for x, w, n in ends[::-1]]),
        (2, south, [(x - W, w, n) for x, w, n in ends]),
    ]


def bank(m):
    ring = [(W, S), (E, S), (E, N), (W, N)]
    m.prism(ring, 0, SHAFT, GRANITE, cap=False)
    m.prism(ring, SHAFT, BANK_TOP - 1.0, TERRA, cap=pavers("b9b2a5"))

    def band(out, z, h, tint):
        m.box((W + E) / 2, (S + N) / 2, z, E - W + 2 * out, N - S + 2 * out, h, tint)

    band(.32, SHAFT - .5, .55, GRANITE_TRIM)
    band(.22, ATTIC - .15, .5, TERRA_TRIM)
    band(.4, EAVE, .55, TERRA_TRIM)
    band(1.0, EAVE + .55, .6, CORNICE)
    if m.detail:
        band(.14, .0, 1.0, "96958f")
        band(.12, 5.0, .28, GRANITE_TRIM)
        band(.12, SHAFT + 1.35, .2, TERRA_TRIM)
    # A plain parapet follows the four edges, leaving the terrace open.
    for x, y, w, d in [(W + .2, (S + N) / 2, .4, N - S), (E - .2, (S + N) / 2, .4, N - S),
                       ((W + E) / 2, S + .2, E - W, .4), ((W + E) / 2, N - .2, E - W, .4)]:
        m.box(x, y, EAVE + 1.15, w, d, BANK_TOP - EAVE - 1.15, TERRA_TRIM, bottom=False)

    step = (ATTIC - SHAFT - 1.7) / 8
    for f, wall, bays in bank_faces(m):
        for b, (s, w, panes) in enumerate(bays):
            z0 = SHAFT + 1.55
            if m.detail:
                m_w = w / panes
                for k in range(8):
                    z = z0 + k * step
                    for p in range(panes):
                        at = s - w / 2 + (p + .5) * m_w
                        wall.panel(at, z + .35, m_w - .28, step - 1.25, pane((f, b, k), PANE), .05)
                    wall.panel(s, z + step - .72, w - .1, .66, SPANDREL, .05)
            else:
                wall.panel(s, z0 + .2, w - .15, 8 * step - .5, "7f7f79", .05)
                for k in range(8):
                    if occupied(f, b, k):
                        wall.panel(s, z0 + k * step + .35, w - .4, step - 1.25,
                                   pane((f, b, k), PANE), .12)
            # Arcade of the old head office
            wall.arch(s, ATTIC + 1.1, 2.0, 5.3, PANE, .06, 8 if m.detail else 4)
            if m.detail:
                wall.box(s, ATTIC + .75, 2.7, .3, .3, TERRA_TRIM, out=.1)
                wall.box(s, ATTIC + 6.55, .5, .3, .75, TERRA_TRIM, out=.12)
                wall.panel(s, ATTIC + 3.9, 2.0, .14, TERRA_TRIM, .1)
        # Broad pilasters run unbroken between the window columns
        cuts = [0] + [s for s, _, _ in bays] + [wall.length]
        for i in range(len(cuts) - 1):
            a = cuts[i] + (bays[i - 1][1] / 2 + .3 if i else .15)
            c = cuts[i + 1] - (bays[i][1] / 2 + .3 if i < len(bays) else .15)
            if c - a < .5:
                continue
            wall.box((a + c) / 2, SHAFT + 1.4, c - a, .26, ATTIC - SHAFT - 1.7, TERRA, out=.06)
            if m.detail:
                for dx in (-.32, .32):
                    wall.box((a + c) / 2 + dx, ATTIC + .4, .4, .3, EAVE - ATTIC - .4, TERRA_TRIM, out=.1)
    if m.detail:
        for f, wall, _ in bank_faces(m):
            n = int(wall.length / 1.15)
            for i in range(n):
                wall.box((i + .5) * wall.length / n, EAVE + .2, .42, .5, .36, TERRA_TRIM, out=.62)
    yonge_base(m)
    king_base(m)
    south_base(m)


def framed(m, wall, s, z, w, h, tint=PANE, hood=True):
    wall.panel(s, z, w, h, tint, .05)
    if m.detail:
        for dx in (-w / 2 - .14, w / 2 + .14):
            wall.box(s + dx, z, .28, .24, h, GRANITE_TRIM, out=.06)
        wall.box(s, z - .28, w + .7, .4, .28, GRANITE_TRIM, out=.12)
        if hood:
            wall.box(s, z + h, w + .9, .6, .35, GRANITE_TRIM, out=.2)


def yonge_base(m):
    wall = m.wall((E, S), (E, N))
    for i, y in enumerate(YONGE):
        s = y - S
        if i in (0, 7):  # the two solid corner bays
            framed(m, wall, s, 11.3, 1.5, 2.7)
            framed(m, wall, s, 6.7, 1.3, 2.4)
            wall.panel(s, .2, 1.9, 3.7, glass("2b3034"), .06)
            wall.box(s, 3.95, 3.0, .9, .5, GRANITE_TRIM, out=.35)
        else:
            wall.arch(s, 6.2, 3.1, 8.2, warm("6f6a5e") if i in (2, 3, 5) else PANE, .06,
                      12 if m.detail else 5)
            for dx in (-.85, .85):
                wall.panel(s + dx, 1.3, 1.15, 2.2, PANE, .05)
            a, c = s - 1.75, s + 1.75
            m.quad(wall.pt(a, 3.2, 1.0), wall.pt(c, 3.2, 1.0), wall.pt(c, 4.3, .06),
                   wall.pt(a, 4.3, .06), AWNING)
            if m.detail:
                m.quad(wall.pt(a, 4.29, .06), wall.pt(c, 4.29, .06), wall.pt(c, 3.19, 1.0),
                       wall.pt(a, 3.19, 1.0), AWNING)
                wall.box(s, 5.8, 3.7, .5, .35, GRANITE_TRIM, out=.16)
                for dx in (-.5, .5):
                    wall.box(s + dx, 6.2, .1, .1, 7.2, "5a564c", out=.1)
                for z in (8.6, 11.0):
                    wall.box(s, z, 3.0, .1, .14, "5a564c", out=.1)
                m.rail([wall.pt(s + 1.72 * c_, 12.85 + 1.72 * s_, .12) for c_, s_ in
                        ((1, 0), (.924, .383), (.707, .707), (.383, .924), (0, 1),
                         (-.383, .924), (-.707, .707), (-.924, .383), (-1, 0))], .13, GRANITE_TRIM, 4)
    # Blank banner panels at the corner, without lettering
    wall.panel(N - S - 1.7, 6.3, 1.5, 3.3, AWNING, .2)


def king_base(m):
    wall = m.wall((E, N), (W, N))
    at = lambda x: E - x
    # Recessed entrance loggia behind four columns
    wall.panel(at(.09), .15, 11.6, 9.0, glass("22282d"), .04)
    for x in (-3.2, .05, 3.35):
        wall.panel(at(x), .3, 2.2, 5.6, warm("6f6a5e"), .09)
    for x in (-5.05, -1.66, 1.84, 5.24):
        m.column(x, N + .45, .5, .5, 8.1, GRANITE_TRIM, 16 if m.detail else 8, upper=.43)
        if m.detail:
            m.box(x, N + .45, .1, 1.2, 1.2, .4, GRANITE_TRIM)
            m.box(x, N + .45, 8.6, 1.15, 1.15, .4, GRANITE_TRIM)
    m.box(.09, N + .55, 9.0, 12.73, 1.15, 1.35, GRANITE_TRIM)
    m.box(.09, N + 1.02, 10.35, 12.73, .2, .95, GRANITE_TRIM)
    for x in (-3.2, .05, 3.35):
        framed(m, wall, at(x), 10.6, 1.35, 3.3)
    for x in (-7.55, 7.65):
        framed(m, wall, at(x), 10.9, 1.35, 2.8, hood=False)
        framed(m, wall, at(x), 5.7, 1.35, 2.5, hood=False)
    wall.panel(1.0, 6.3, 1.2, 3.3, AWNING, .2)
    for i, x in enumerate((-4.2, .1, 4.4)):  # small plain flags
        a, b = (x, N + 1.1, 9.6), (x, N + 2.0, 11.9)
        m.beam(a, b, .05, metal("c4c6c4"), 4)
        tint = ("b8323a", AWNING, "b8323a")[i]
        c, d, e = (x, N + 1.2, 9.9), (x, N + 1.2, 8.7), (x, N + 2.0, 10.3)
        m.quad(c, d, e, b, tint)
        m.quad(b, e, d, c, tint)


def south_base(m):
    wall = m.wall((W, S), (E, S))
    for i, x in enumerate((-7.55, -3.2, .05, 3.35, 7.65)):
        framed(m, wall, x - W, 10.9, 1.45, 2.9)
        framed(m, wall, x - W, 5.9, 1.45, 2.6, warm("6f6a5e") if i == 2 else PANE, hood=False)
        wall.panel(x - W, .3, 1.7, 3.4, glass("30373b"), .05)


def terrace(m):
    """Set-back rooftop suites, atrium skylight and garden above the cornice."""
    z, top, low = BANK_TOP - 1, 64.6, 59.6
    stucco, deck = "d6d0c3", pavers("bdb6a8")
    m.box(.76, -11.12, z, 12.44, 40.6, top - z, stucco, top=deck, bottom=False)
    for y, d in ((5.04, 6.7), (-5.76, 6.7), (-16.56, 6.7), (-26.3, 8.78)):
        m.box(8.44, y, z, 2.93, d, low - z, stucco, top=deck, bottom=False)
        wall = m.wall((9.91, y - d / 2), (9.91, y + d / 2))
        wall.panel(d / 2, z + .5, d - 1, 2.7, TOWER_PANE, .04)
    for x, y, w, d in ((1.15, 11.01, 11.6, 3.66), (2.93, -33.3, 8.1, 3.76), (-5.5, -33.4, 5.0, 3.6)):
        m.box(x, y, z, w, d, low - z, stucco, top=deck, bottom=False)
    # Glazed band around the upper setback
    for a, b in (((6.98, -31.42), (6.98, 9.18)), ((6.98, 9.18), (-5.46, 9.18)), ((-5.46, -31.42), (6.98, -31.42))):
        wall = m.wall(a, b)
        n = 12 if wall.length > 20 else 4
        wall.panel(wall.length / 2, low + .7, wall.length - 1, 2.8, TOWER_PANE, .05)
        for i in range(n):
            if occupied(6, i, int(wall.length)):
                wall.panel((i + .5) * wall.length / n, low + .8, wall.length / n * .7, 2.5, window("87949a"), .1)
    m.box(-3.42, -10.26, top, 4.07, 21.5, .75, glass("7f97a0"), bottom=False)
    m.box(-.84, -24.6, top, 9.23, 6.5, .9, stucco, top=leaf("657a50"), bottom=False)
    for x, y, w, d, h in ((3.4, -14.0, 3.4, 5.0, 1.9), (1.8, 2.4, 2.6, 2.6, 1.7), (-3.4, 3.0, 2.0, 5.6, 1.4)):
        m.box(x, y, top, w, d, h, metal("aeb2b0"), bottom=False)
        if m.detail:
            m.box(x, y, top + h, w * .7, d * .7, .12, "596166", bottom=False)
    if m.detail:
        for i in range(1, 15):
            m.box(-3.42, -21 + i * 21.5 / 15, top + .75, 4.07, .14, .1, "eceae3", bottom=False)
        for x, y in ((3.0, -5.3), (1.2, -7.2), (4.8, 6.6), (5.3, -20.0)):
            m.column(x, y, top, .55, 1.2, metal("b9bcb8"), 10)


# ---- The 2005 tower --------------------------------------------------------

LENS_HALF = [(0, 25.52), (.67, 25.39), (1.25, 25.02), (1.56, 24.52), (1.94, 23.63), (3.8, 19.12),
             (5.25, 14.47), (6.3, 9.7), (6.92, 4.87)]
_q = LENS_HALF + [(7.12, 0)] + [(u, -v) for u, v in LENS_HALF[::-1]]
LENS = [(CX + u, CY + v) for u, v in (_q + [(-u, v) for u, v in _q[-2:0:-1]])][::-1]

STEPS = [(7.34, 18.45), (5.54, 18.45), (5.54, 21.65), (3.74, 21.65), (3.74, 24.95), (1.2, 24.95)]


def body_ring():
    ne = STEPS
    nw = [(-u, v) for u, v in STEPS[::-1]]
    sw = [(-u, -v) for u, v in STEPS]
    se = [(u, -v) for u, v in STEPS[::-1]]
    east = [(7.34, -6.7), (6.4, -6.7), (6.4, 6.7), (7.34, 6.7)]
    return [(CX + u, CY + v) for u, v in ne + nw + sw + se + east]


def tower_bays():
    """(a, b, lowest level, top): each window column, wall to its right."""
    out = []
    for sv in (1, -1):
        for su in (1, -1):
            low = 66 if su > 0 else 21
            for u0, u1, v in ((5.62, 7.24, 18.45), (3.82, 5.44, 21.65), (1.94, 3.64, 24.95)):
                a, b = (su * u0, sv * v), (su * u1, sv * v)
                out.append((a, b, low, T1) if su * sv < 0 else (b, a, low, T1))
            for v0, v1, u in ((17.45, 18.35, 7.34), (19.95, 21.55, 5.54), (23.15, 24.85, 3.74)):
                a, b = (su * u, sv * v0), (su * u, sv * v1)
                out.append((a, b, low, T1) if su * sv > 0 else (b, a, low, T1))
            for v0, v1, top in ((12.08, 14.85, T2), (6.69, 9.46, T3)):
                v0 += .05
                a, b = (su * 7.34, sv * v0), (su * 7.34, sv * v1)
                out.append((a, b, low, top) if su * sv > 0 else (b, a, low, top))
    out.append(((-7.34, 1.38), (-7.34, -1.38), 21, T4))
    return [((CX + a[0], CY + a[1]), (CX + b[0], CY + b[1]), lo, top) for a, b, lo, top in out]


def lens_floors(m):
    """Floor lines and occupied rooms wherever the glass lens is exposed."""
    n = int((TOP - 24) / FLOOR)
    for i, (a, b) in enumerate(zip(LENS, LENS[1:] + LENS[:1])):
        u, v = (a[0] + b[0]) / 2 - CX, (a[1] + b[1]) / 2 - CY
        if abs(v) > 24.6:
            low = 21
        elif u > 0 and abs(v) < 6.8:
            low = 66
        elif u < 0 and abs(v) < 6.8:
            low = T4
        elif abs(v) < 12:
            low = T3
        elif abs(v) < 17:
            low = T2
        else:
            low = T1
        wall = m.wall(a, b)
        for k in range(n):
            z = TOP - 1.2 - (k + 1) * FLOOR
            if z < low:
                break
            if m.detail:
                wall.panel(wall.length / 2, z, wall.length, .32, FLOOR_LINE, .05)
            if wall.length > 2 and occupied(17, i, k):
                wall.panel(wall.length * (.3 if k % 2 else .7), z + .5, min(2.1, wall.length * .5),
                           FLOOR - .9, pane((17, i, k), CROWN), .1)
        if m.detail and wall.length > 2:
            for t in (.25, .5, .75):
                wall.panel(wall.length * t, low, .12, TOP - .6 - low, FLOOR_LINE, .06)


def tower(m):
    m.prism(body_ring(), 0, T1, PRECAST, cap=pavers("c9c3b7"))
    # Shoulders retreat in three short steps, uncovering the glass lens.
    for su in (1, -1):
        for v0, v1, u0, z0, z1 in ((6.7, 17.4, 3.9, T1, T2), (6.7, 12.0, 5.2, T2, T3)):
            for sv in (1, -1):
                m.box(CX + su * (u0 + 7.34) / 2, CY + sv * (v0 + v1) / 2, z0, 7.34 - u0, v1 - v0,
                      z1 - z0, PRECAST, bottom=False)
    m.box(CX - 6.67, CY, T1, 1.34, 13.4, T4 - T1, PRECAST, bottom=False)

    # The lens, from the street noses to its thin crown
    m.prism(LENS, 12, TOP - .55, CROWN, cap=False)
    m.prism([(CX + (x - CX) * 1.012, CY + (y - CY) * 1.004) for x, y in LENS],
            TOP - .55, TOP, "eef0ec", cap=False)
    inner = [(CX + (x - CX) * .92, CY + (y - CY) * .974) for x, y in LENS]
    outer = [(CX + (x - CX) * 1.012, CY + (y - CY) * 1.004) for x, y in LENS]
    k = len(LENS)
    for i in range(k):
        j = (i + 1) % k
        m.quad((*outer[i], TOP), (*outer[j], TOP), (*inner[j], TOP), (*inner[i], TOP), "eef0ec")
        m.quad((*inner[j], TOP - 2.2), (*inner[i], TOP - 2.2), (*inner[i], TOP), (*inner[j], TOP), "d9d8d0")
    m.cap(inner, TOP - 2.2, pavers("c2b9aa"))
    m.box(-10.0, -11.6, TOP - 2.2, 3.6, 5.6, 1.9, "d5d3cb", bottom=False)
    m.box(-10.0, -11.6, TOP - .3, 2.4, 4.2, .12, "525b61", bottom=False)
    m.box(-14.8, -13.0, TOP - 2.2, 2.4, 5.0, 1.7, metal("c3c7c6"), bottom=False)
    if m.detail:
        for dx in (-.6, .6):
            for dy in (-1.6, 0, 1.6):
                m.column(-14.8 + dx, -13.0 + dy, TOP - .5, .46, .1, "474f55", 10)
        m.box(-17.5, -13.2, TOP - 2.2, 1.0, 2.2, 1.2, metal("a9aeae"), bottom=False)
        for y in (-27, -23, -19.5, -3, 0.5, 4):
            m.box(CX, y, TOP - 2.2, .9, .9, .35, "e9e8e2", bottom=False)
    lens_floors(m)

    for b, (a, c, low, top) in enumerate(tower_bays()):
        wall = m.wall(a, c)
        n = int((top - low) / FLOOR)
        base = top - .5 - n * FLOOR
        if not m.detail:
            wall.panel(wall.length / 2, base, wall.length - .06, n * FLOOR, "9eaeb3", .04)
        for k in range(n):
            z = base + k * FLOOR
            light = occupied(9, b, k)
            if m.detail or light:
                wall.panel(wall.length / 2, z + .75, wall.length - .06, FLOOR - 1.0,
                           pane((9, b, k), TOWER_PANE), .1)
    tower_base(m)


def tower_base(m):
    """Glazed King Street front and plain service front to the south."""
    for a, b in (((-11.45, 13.95), (-20.1, 13.95)), ((-20.1, -36.07), (-11.45, -36.07))):
        wall = m.wall(a, b)
        # Fill the stepped corner below the first residential setback.
        y = (a[1] + (9.0 if a[1] > 0 else -29.0)) / 2
        m.box(-15.77, y, 0, 8.66, abs(a[1] - y) * 2, 17.4, PRECAST, top=pavers("c9c3b7"), bottom=False)
        for i in range(4):
            wall.panel(1.25 + i * 2.05, 5.2, 1.85, 10.6, glass("6b8590"), .05)
            wall.panel(1.25 + i * 2.05, .3, 1.85, 4.2, warm("6f6a5e") if i in (1, 2) else PANE, .05)
        wall.box(wall.length / 2, 4.55, wall.length, .5, .5, GRANITE_TRIM, out=.2)
        if m.detail:
            for z in (8.1, 11.1, 14.0):
                wall.box(wall.length / 2, z, 8.1, .12, .16, "d8d8d0", out=.09)


def build(m):
    m.box(-4, -10.55, .02, 33.2, 55.1, .06, pavers("aaa59c"), bottom=False)
    bank(m)
    terrace(m)
    tower(m)
