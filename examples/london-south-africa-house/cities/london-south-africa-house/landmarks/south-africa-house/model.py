"""South Africa House, Trafalgar Square, 1931 to 1933.

+X is east and +Y north. The long front faces the square on the negative X
side. A drum turns the sharp corner between the square and the Strand. The
east side is the party line with Golden Cross House, which stays on the map.
"""
from math import cos, pi, radians, sin, tau

from art import ashlar, circle, glass, metal, warm

XW, YN, XE = -9.4, 24.6, 10.1          # west wall, north wall, party line
CX, CY, R = -5.0, -22.9, 4.4           # drum at the south corner
TURN = radians(33.3)                   # bearing of the Strand front
DX, DY = cos(TURN), sin(TURN)
TX, TY = CX + R * DY, CY - R * DX      # where the drum meets the Strand front
SE = (XE, TY + (XE - TX) * DY / DX)
FIRST, LAST = pi, pi * 1.5 + TURN      # sweep of the drum
MID, PITCH = 3.3, 2.95                 # centre of the portico, window spacing
NORTH = [MID + 5.55 + PITCH * (i + .5) for i in range(5)]
SOUTH = [MID - 5.55 - PITCH * (i + .5) for i in range(5)]
NICHE = SOUTH[-1] - PITCH

BASE, ORDER, EAVES, TERRACE = 6.0, 15.9, 19.4, 20.0
ATTIC, DECK, RAIL = 26.5, 27.0, 28.2
AW, AN, AS = -7.7, 22.9, -15.3         # attic walls, set back behind a terrace

OUTLINE = [(XW, YN), (XW, CY)] + [
    (round(CX + R * cos(FIRST + (LAST - FIRST) * i / 8), 2),
     round(CY + R * sin(FIRST + (LAST - FIRST) * i / 8), 2)) for i in range(1, 9)] + [SE, (XE, YN)]

PLACE = dict(
    name="South Africa House",
    at=[-0.12679, 51.50828],
    angle=0,
    group="attraction",
    view=[-1, -1, 13, 18.75, 60, 52],
    detail=60,
    replace=[OUTLINE],
    lot=dict(ground=[[-10.9, 25.6], [-10.9, 10], [-12.3, 10], [-12.3, -3.4], [-10.9, -3.4], [-10.9, -24],
                     [-9, -27.4], [-5, -28.9], [-1.6, -27.6], [10.2, -19.8], [10.2, 25.6]],
             surface="plaza"),
)

STONE = ashlar("ddd8cb")
PLAIN = "ddd8cb"
TRIM = "e6e1d5"
WORN = "bdb8ac"                        # weathered tops of the cornices
SHADE = "aaa598"
JOINT = "b7b1a4"
ROOF = "8b8c89"
GRANITE = "8f8f8c"
BRONZE = "3a3934"
PANE = glass("35414a")
ROOM = warm("35414a")                  # the same pane by day, lit at night
POLE = metal("e2e2de")


def room(k):
    """A fixed scatter of occupied rooms, shared by both levels."""
    return (k * 7919 + k * k * 31) % 11 < 2


def body(r=R, west=XW, n=14):
    arc = [(CX + r * cos(FIRST + (LAST - FIRST) * i / n), CY + r * sin(FIRST + (LAST - FIRST) * i / n))
           for i in range(n + 1)]
    return [(west, YN)] + arc + [SE, (XE, YN)]


def grown(ring, d):
    """Offset outward with mitred corners, but never past the party line."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i - 1], ring[(i + 1) % len(ring)]
        u, v = x - a, y - b
        p, q = c - x, e - y
        s, t = (u * u + v * v) ** .5, (p * p + q * q) ** .5
        n1, n2 = (v / s, -u / s), (q / t, -p / t)
        k = d / max(.35, 1 + n1[0] * n2[0] + n1[1] * n2[1])
        out.append((min(XE, x + (n1[0] + n2[0]) * k), y + (n1[1] + n2[1]) * k))
    return out


def band(m, ring, z, h, d, tint=TRIM, top=None):
    """A projecting course: its face, its upper ledge and its soffit."""
    o = grown(ring, d)
    n = len(ring)
    for i in range(n):
        j = (i + 1) % n
        if ring[i][0] > XE - .01 and ring[j][0] > XE - .01:
            continue
        a, b, c, e = o[i], o[j], ring[i], ring[j]
        m.quad((*a, z), (*b, z), (*b, z + h), (*a, z + h), tint)
        m.quad((*a, z + h), (*b, z + h), (*e, z + h), (*c, z + h), top or tint)
        if m.detail or d > .4:
            m.quad((*b, z), (*a, z), (*c, z), (*e, z), SHADE)


def balustrade(m, path, z, h=1.15, every=PITCH):
    """Stone posts and balusters under a continuous rail."""
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        s = w.length / 2
        x, y = w.xy(s)
        m.box(x, y, z + h - .18, w.length + .1, .42, .18, TRIM, w.angle, WORN, m.detail)
        if m.detail:
            m.box(x, y, z, w.length, .36, .2, TRIM, w.angle, bottom=False)
        n = max(1, round(w.length / every))
        # Curved runs share one post between neighbors.
        for i in range(n + 1 if w.length > 3 else 1):
            x, y = w.xy(w.length * i / n)
            m.box(x, y, z + .2 * m.detail, .55 if w.length > 3 else .2, .34, h - .18 - .2 * m.detail,
                  TRIM, w.angle, False, False)
        if m.detail:
            step = w.length / n
            k = max(2, round((step - .5) / .42))
            for i in range(n):
                for j in range(k):
                    x, y = w.xy(step * i + .3 + (step - .6) * (j + .5) / k)
                    m.column(x, y, z + .2, .085, h - .38, TRIM, 4, cap=False)
        else:
            for i in (1, -1):
                a, b = (w.pt(0, z, .04 * i), w.pt(w.length, z, .04 * i))[::i]
                m.quad(a, b, (*b[:2], z + h - .18), (*a[:2], z + h - .18), "c3beb2")


def sash(m, w, s, z, width, h, lit=False, sill=True, out=.05):
    pane = ROOM if lit else PANE
    if m.detail:
        w.panel(s, z - .12, width + .36, h + .28, TRIM, out)
        w.panel(s, z, width, h, pane, out + .04)
        for i in (1, 2):
            w.panel(s - width / 2 + width * i / 3, z, .05, h, BRONZE, out + .07)
        n = max(2, round(h / .62))
        for i in range(1, n):
            w.panel(s, z + h * i / n - .025, width, .05, BRONZE, out + .075)
        if sill:
            w.box(s, z - .26, width + .5, .4, .16, TRIM)
    else:
        w.panel(s, z, width, h, pane, out + .04)


def arched(m, w, s, z, width, h, lit=False):
    pane = ROOM if lit else PANE
    if m.detail:
        w.arch(s, z - .15, width + .46, h + .38, TRIM, .05, 10)
        w.arch(s, z, width, h, pane, .10, 10)
        for i in (1, 2):
            w.panel(s - width / 2 + width * i / 3, z, .05, h - width * .2, BRONZE, .13)
        for i in range(1, 5):
            w.panel(s, z + (h - width / 2) * i / 4, width, .05, BRONZE, .135)
        w.box(s, z + h + .02, .34, .4, .5, TRIM)
        w.box(s, z - .3, width + .6, .44, .18, TRIM)
    else:
        w.arch(s, z, width, h, pane, .10, 4)


def bays(m, w, stations, key, niche=None):
    """Four lower storeys. The first floor is the tall, arched one."""
    for i, s in enumerate(stations):
        k = key + i * 5
        sash(m, w, s, 1.5, 1.45, 3.1, room(k))
        if i != niche:
            arched(m, w, s, 7.2, 1.5, 3.5, room(k + 1))
            sash(m, w, s, 16.75, 1.4, 1.65, room(k + 3), sill=False)
        sash(m, w, s, 12.2, 1.45, 2.5, room(k + 2))


def attic(m, w, stations, key):
    for i, s in enumerate(stations):
        sash(m, w, s, 20.9, 1.35, 2.15, room(key + 3 * i))
        sash(m, w, s, 23.9, 1.35, 1.9, room(key + 3 * i + 1))


def courses(m, ring):
    """Channelled joints around the ground floor."""
    if not m.detail:
        return
    for w in m.walls(ring):
        if w.a[0] > XE - .01 and w.b[0] > XE - .01:
            continue
        for i in range(8):
            w.panel(w.length / 2, .95 + i * .62, w.length, .07, JOINT, .02)


def quoins(m, w, s, z, top):
    if m.detail:
        for i in range(int((top - z) / .62)):
            w.panel(s, z + .4 + i * .62, 1.15, .06, JOINT, .025)


def column(m, x, y, z, r, h, ionic=False):
    cap = .55 if ionic else 1.15
    if not m.detail:
        m.column(x, y, z, r, h - cap, PLAIN, 6, r * .86, cap=False)
        m.column(x, y, z + h - cap, r * .92, cap, TRIM, 6, r * 1.42, cap=False)
        return
    n = 14
    m.box(x, y, z, r * 2.7, r * 2.7, .22, TRIM)
    m.column(x, y, z + .22, r * 1.25, .2, TRIM, n)
    m.column(x, y, z + .42, r, h - .42 - cap, PLAIN, n, r * .86, cap=False)
    if ionic:
        m.box(x, y, z + h - cap, r * 2.0, r * 2.5, .3, TRIM)
    else:
        m.column(x, y, z + h - cap, r * .92, cap * .5, TRIM, n, r * 1.18, cap=False)
        m.column(x, y, z + h - cap * .5, r * 1.02, cap * .36, TRIM, n, r * 1.42)
        for i in range(8):
            a = tau * i / 8
            for up, q in ((.12, 1.12), (.5, 1.3)):
                m.box(x + r * q * cos(a), y + r * q * sin(a), z + h - cap * (1 - up), .16, .16, .3, TRIM, a)
    m.box(x, y, z + h - .22, r * 2.8, r * 2.8, .22, TRIM)


def around(m, a, r, width=3):
    """A flat wall touching the drum at one angle."""
    x, y = CX + r * cos(a), CY + r * sin(a)
    u, v = -sin(a) * width / 2, cos(a) * width / 2
    return m.wall((x - u, y - v), (x + u, y + v)), width / 2


def drum(m):
    """Recessed wall behind five Corinthian columns, with a door below."""
    for deg in (207, 235, 263, 290):
        w, s = around(m, radians(deg), 3.1)
        if deg == 235:
            arched(m, w, s, 6.7, 1.3, 3.6)
        else:
            sash(m, w, s, 6.9, 1.2, 2.9, deg == 263)
        sash(m, w, s, 11.7, 1.2, 2.6, deg == 207)
    for i in range(5):
        a = radians(190 + 26 * i)
        column(m, CX + 3.95 * cos(a), CY + 3.95 * sin(a), BASE + .35, .46, ORDER - BASE - .35)
    for deg in (194, 217, 283):
        w, s = around(m, radians(deg), R)
        sash(m, w, s, 4.0, 1.0, 1.15, deg == 217, sill=False, out=.09)
        sash(m, w, s, .8, 1.0, 2.0, sill=False, out=.09)
    w, s = around(m, radians(248), R)
    w.box(s, 0, 2.3, .5, 3.4, TRIM)
    w.panel(s, .1, 1.5, 2.8, BRONZE, .28)
    w.box(s, 3.4, 2.7, .8, .3, TRIM)
    sash(m, w, s, 4.1, 1.0, 1.05, sill=False, out=.09)


def portico(m):
    """Entrance block, four Corinthian columns and the balcony over them."""
    x, half = -11.3, 5.7
    m.box((x + XW) / 2, MID, 0, XW - x, half * 2, BASE + .1, STONE, bottom=False)
    m.box((x + XW) / 2 - .1, MID, BASE + .1, XW - x + .2, half * 2 + .4, .3, TRIM)
    w = m.wall((x, MID + half), (x, MID - half))
    if m.detail:
        for i in range(8):
            w.panel(half, .95 + i * .62, half * 2, .07, JOINT, .02)
    w.arch(half, 0, 3.0, 4.6, TRIM, .06, 12 if m.detail else 6)
    w.arch(half, 0, 2.3, 4.2, BRONZE, .10, 12 if m.detail else 6)
    w.panel(half, 2.9, 1.7, .5, ROOM, .13)
    for s in (half - 3.6, half + 3.6):
        w.arch(s, 3.6, 1.2, 1.2, PANE, .08, 8 if m.detail else 5)
        sash(m, w, s, .8, 1.2, 1.9, s > half)
    for y in (-4.75, -1.65, 1.65, 4.75):
        column(m, x + .8, MID + y, BASE + .4, .5, ORDER - BASE - .4)
    # The frieze is left blank.
    m.box((x + XW) / 2 + .05, MID, ORDER, XW - x - .1, half * 2, EAVES - ORDER, PLAIN)
    m.box((x + XW) / 2, MID, ORDER + .75, XW - x + .1, half * 2 + .2, .14, TRIM)
    m.box((x + XW) / 2 - .25, MID, EAVES, XW - x + .5, half * 2 + 1, TERRACE - EAVES, TRIM, top=WORN)
    e = x - .15
    balustrade(m, [(XW - .2, MID + half + .15), (e, MID + half + .15), (e, MID - half - .15),
                   (XW - .2, MID - half - .15)], TERRACE, 1.25)
    # Windows on the main wall behind the columns.
    w = m.wall((XW, MID + half), (XW, MID - half))
    for i, s in enumerate((half - 3.2, half, half + 3.2)):
        sash(m, w, s, 6.8, 1.5, 3.5, i == 1)
        sash(m, w, s, 11.9, 1.5, 2.6, i == 2)
    m.light(x - .5, MID, 3.2, 5, "ffc98c")


def concave(n):
    """The attic curves inward behind the drum."""
    a, b = (AW, AS), (5.1, -19.75)
    c = (.1, -13.0)
    return [tuple(a[k] * (1 - t) ** 2 + 2 * c[k] * t * (1 - t) + b[k] * t * t for k in (0, 1))
            for t in (i / n for i in range(n + 1))]


def upper(m):
    n = 9                              # three windows sit on these segments
    curve = concave(n)
    corner = (XE, curve[-1][1] + (XE - curve[-1][0]) * DY / DX)
    front, back = AW - .6, AW + 1.7
    porch, half = 5.6, 3.9
    tail = curve + [corner, (XE, AN)]
    pavilion = [(AW, AN), (AW, MID + porch), (front, MID + porch)]
    close = [(front, MID - porch), (AW, MID - porch)]
    low = pavilion + [(front, MID + half), (back, MID + half), (back, MID - half), (front, MID - half)] + close + tail
    ring = pavilion + close + tail
    top = 25.5
    m.prism(low, TERRACE, top, STONE, cap=False)
    m.prism(ring, top, DECK - .02, STONE, cap=False)
    m.quad((front, MID - half, top), (front, MID + half, top), (back, MID + half, top), (back, MID - half, top), SHADE)
    # Loggia between the two Ionic columns.
    for y in (-1.45, 1.45):
        column(m, front + .5, MID + y, TERRACE, .36, top - TERRACE, True)
    w = m.wall((back, MID + half), (back, MID - half))
    for i, s in enumerate((half - 2.6, half, half + 2.6)):
        sash(m, w, s, 20.5, 1.3, 2.2, i == 0)
        sash(m, w, s, 23.4, 1.5, 1.7, i == 1, sill=False)
    # West, north, concave and Strand windows.
    w = m.wall((AW, AN), (AW, AS))
    attic(m, w, [AN - y for y in NORTH[:4] + SOUTH[:4]], 101)
    w = m.wall((XE, AN), (AW, AN))
    attic(m, w, [w.length * (i + .5) / 5 for i in range(5)], 151)
    w = m.wall(curve[-1], corner)
    attic(m, w, [w.length * .3, w.length * .74], 181)
    for i in (1, 4, 7):
        w = m.wall(curve[i], curve[i + 1])
        attic(m, w, [w.length / 2], 190 + i)
    quoins(m, m.wall((AW, AN), (AW, AS)), .6, TERRACE + 1, ATTIC)
    quoins(m, m.wall((AW, AN), (AW, AS)), AN - AS - .6, TERRACE + 1, ATTIC)
    plain = [(AW, AN)] + tail
    band(m, plain, ATTIC, DECK - ATTIC, .5, TRIM, WORN)
    m.cap(plain, DECK - .02, ROOF)
    edge = grown(plain, .15)
    balustrade(m, [edge[0], (edge[0][0], MID + porch + .2)], DECK, RAIL - DECK)
    balustrade(m, [(edge[1][0], MID - porch - .2)] + edge[1:n + 3], DECK, RAIL - DECK)
    balustrade(m, [edge[-1], edge[0]], DECK, RAIL - DECK)
    # Pediment with a blank medallion.
    z, rise, wide, x0 = ATTIC, 2.55, porch + .45, front - .45
    m.box((x0 + AW) / 2 + .6, MID, z, AW - x0 + 1.2, wide * 2, .45, TRIM)
    z += .45
    a, b, c = (MID + wide, z), (MID - wide, z), (MID, z + rise)
    inner = front - .05
    m.tri((inner, *a), (inner, *b), (inner, *c), PLAIN)
    for p, sign in ((a, 1), (b, -1)):
        q = (p[0], p[1] + .32)
        d = (c[0], c[1] + .32)
        s, e = ((p, c), (q, d))
        face = [(x0, *s[0]), (x0, *s[1]), (x0, *e[1]), (x0, *e[0])]
        lid = [(x0, *q), (x0, *d), (AW + 1.5, *d), (AW + 1.5, *q)]
        under = [(x0, *p), (inner, *p), (inner, *c), (x0, *c)]
        for shape, tint in ((face, TRIM), (lid, WORN), (under, SHADE)):
            m.quad(*(shape if sign > 0 else shape[::-1]), tint)
    rear = AW + 1.5
    m.tri((rear, *b), (rear, *a), (rear, c[0], c[1] + .32), PLAIN)
    k = 16 if m.detail else 8
    for i in range(k):
        p, q = tau * i / k, tau * (i + 1) / k
        m.tri((inner - .06, MID, z + 1.0), (inner - .06, MID - .72 * cos(p), z + 1 + .72 * sin(p)),
              (inner - .06, MID - .72 * cos(q), z + 1 + .72 * sin(q)), TRIM)


def rooftop(m):
    """Set-back plant storey, vents, aerial, and the flag on the drum."""
    m.box(-.6, 2.0, DECK, 9.0, 19, 2.7, STONE)
    m.box(-.6, 2.0, DECK + 2.7, 9.4, 19.4, .25, TRIM, top=ROOF)
    for x, y, a, b, h in ((6.4, 15, 2.6, 3.4, 1.1), (6.6, 4, 2, 4.4, 1.0), (3, 17.5, 1.8, 1.8, .9)):
        m.box(x, y, DECK, a, b, h, "9b9d9a")
    thin = .05 if m.detail else .08
    m.beam((-3.6, 9.6, DECK + 2.9), (-3.6, 9.6, 33.6), thin, POLE, 4)
    for z, half in ((33.4, .8), (32.6, .65), (31.8, .5)):
        m.beam((-3.6, 9.6 - half, z), (-3.6, 9.6 + half * .4, z), thin * .7, POLE, 4)
    x, y, top = -6.0, -24.0, 33.4
    m.column(x, y, TERRACE, .32, .5, TRIM, 8)
    m.beam((x, y, TERRACE + .5), (x, y, top), .11, POLE, 6, .06)
    m.dome(x, y, top, .14, .16, metal("d8b457"), 6, 2)
    flag(m, x + .1, y, top - 2.4)


def flag(m, x, y, z, long=3.3, high=2.1):
    """Simplified national colors, drawn on both faces."""
    u, v = .92, .39
    for side in (1, -1):
        def shape(points, tint, out):
            q = [(x + u * s * long + v * out * side, y + v * s * long - u * out * side, z + t * high)
                 for s, t in points]
            q = q if side > 0 else q[::-1]
            for i in range(1, len(q) - 1):
                m.tri(q[0], q[i], q[i + 1], tint)
        shape([(0, 0), (1, 0), (1, 1), (0, 1)], "f2f0e8", .01)
        shape([(.22, .67), (1, .67), (1, 1), (.0, 1)], "d2432f", .03)
        shape([(0, 0), (1, 0), (1, .33), (.22, .33)], "26408f", .03)
        shape([(.3, .4), (1, .4), (1, .6), (.3, .6)], "2a7d55", .04)
        shape([(0, .08), (.42, .5), (0, .92)], "2a7d55", .05)
        shape([(0, .26), (.24, .5), (0, .74)], "2a2a2a", .07)


def lower(m):
    n = 14 if m.detail else 8
    full = body(n=n)
    recess = body(3.1, n=n)
    quoin = -20.7
    sx, sy = TX + 1.4 * DX, TY + 1.4 * DY
    middle = [(XW, YN), (XW, quoin), (CX - 3.1, quoin)] + recess[1:-2] + [
        (sx - 1.3 * DY, sy + 1.3 * DX), (sx, sy), SE, (XE, YN)]
    m.prism(full, 0, BASE, STONE, cap=TRIM)
    m.prism(middle, BASE, ORDER, STONE, cap=False)
    m.prism(full, ORDER, TERRACE - .02, STONE, cap=False, bottom=True)
    band(m, full, 0, .7, .12, GRANITE)
    band(m, full, BASE, .35, .2)
    band(m, full, ORDER, .28, .14)
    band(m, full, EAVES, TERRACE - EAVES, .6, TRIM, WORN)
    m.cap(full, TERRACE - .02, ROOF)
    courses(m, full)

    west = m.wall((XW, YN), (XW, CY))
    bays(m, west, [YN - y for y in NORTH[::-1]], 1)
    bays(m, west, [YN - y for y in SOUTH + [NICHE]], 31, niche=5)
    s = YN - NICHE                     # the carved figure is left out
    west.arch(s, 7.0, 1.9, 4.1, TRIM, .05, 10 if m.detail else 5)
    west.arch(s, 7.2, 1.5, 3.7, SHADE, .09, 10 if m.detail else 5)
    north = m.wall((XE, YN), (XW, YN))
    bays(m, north, [north.length * (i + .5) / 5 for i in range(5)], 61)
    strand = m.wall((TX, TY), SE)
    bays(m, strand, [3.1 + 3.35 * i for i in range(4)], 82)
    quoins(m, west, .6, BASE, EAVES)
    quoins(m, west, YN - quoin - .6, BASE, ORDER)
    quoins(m, north, north.length - .6, BASE, EAVES)

    edge = grown(full, .25)
    balustrade(m, [edge[0], (edge[0][0], MID + 6)], TERRACE)
    balustrade(m, [(edge[1][0], MID - 6)] + edge[1:-1], TERRACE)
    balustrade(m, [edge[-1], edge[0]], TERRACE)
    # Low parapets around the basement light wells.
    for a, b in ((23.6, 10.2), (-3.6, -19.6)):
        balustrade(m, [(-10.55, a), (-10.55, b)], 0, 1.0)


def build(m):
    lower(m)
    drum(m)
    portico(m)
    upper(m)
    rooftop(m)
