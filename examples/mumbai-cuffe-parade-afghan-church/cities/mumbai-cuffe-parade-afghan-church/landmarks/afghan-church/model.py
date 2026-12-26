"""Church of St John the Evangelist, Colaba, known as the Afghan Church.

The origin is on the nave axis at the entrance front, which faces
east-northeast to the garden. +Y runs toward the chancel and +X is the tower side.
"""
from math import cos, pi, sin, tan

from art import ashlar, glass, metal, pavers, shingle, warm

PLACE = dict(
    name="Afghan Church",
    at=[72.81647577, 18.90655211],
    angle=114.22,
    group="attraction",
    view=[0, 20, 20, 18.35, 60, 210],
    detail=60,
    replace=[[[-10.4, 0], [-5.1, 0], [-5.1, -5.7], [4.9, -5.7], [4.9, 0], [12, 0], [12, 7.6],
              [10, 7.6], [10, 38.2], [5.6, 38.2], [5.6, 55.2], [-5.6, 55.2], [-5.6, 38.2], [-10.4, 38.2]]],
    lot=dict(
        ground=[[-14.5, -3], [2, -13], [20, -16], [20, 61], [-14.5, 61]],
        driveway=dict(path=[[0, -6.5], [0, -11]], width=4.6, color="a79c8b"),
    ),
)

STONE = ashlar("ad8f66")
SHADE = ashlar("8f7655")
TRIM = "d3c3a2"
QUOIN = "c5b592"
SPIRE = ashlar("b3a890")
BAND = "95897a"
TILE = shingle("a05a45")
RIDGE = "8d4937"
PANE = glass("36444d")
LAMP = warm("36444d")
LOUVER = "4b4038"
DOOR = "4a3427"
IRON = metal("34322f")
PATH = pavers("a79c8b")

HALF, AISLE = 5.3, 9.1            # outer faces of the nave and aisle walls
NAVE = 38.2
END, CHANCEL = 54.6, 4.85
BAY = NAVE / 8
LOW, LEAN = 6.4, 10.2             # aisle eave, and its roof against the nave
EAVE, TOP = 16.4, 22.3
CEAVE, CTOP = 15.7, 21.1
TX, TY = 8.55, 3.8                # tower centre
PARAPET, SPIRE0 = 36.0, 36.7
CROSS = 60.35                     # 198 feet


def head(s, spring, width, n):
    """Points along an equilateral pointed arch, right to left."""
    r = [(s - width / 2 + width * cos(pi / 3 * i / n), spring + width * sin(pi / 3 * i / n)) for i in range(n + 1)]
    return r + [(2 * s - x, z) for x, z in r[-2::-1]]


def lancet(m, w, s, z, width, h, tint, out=.08):
    n = 4 if m.detail else 1
    spring = z + h - width * .866
    w.panel(s, z, width, spring - z, tint, out)
    pts = head(s, spring, width, n)
    for a, b in zip(pts, pts[1:]):
        m.tri(w.pt(s, spring, out), w.pt(*a, out), w.pt(*b, out), tint)


def opening(m, w, s, z, width, h, tint=PANE, trim=.2, bars=True):
    if m.detail:
        lancet(m, w, s, z - trim * .5, width + 2 * trim, h + trim * 1.5, TRIM, .05)
        w.box(s, z - .3, width + .5, .3, .2, TRIM, .1)
    lancet(m, w, s, z, width, h, tint, .1)
    if m.detail and bars:
        k = max(2, round(h / 1.1))
        for i in range(1, k):
            w.panel(s, z + (h - width * .866) * i / k, width, .05, "59626a", .125)


def buttress(m, w, s, width, stages):
    """Stepped pier with sloping weatherings. Stages hold (top, depth)."""
    z = 0
    for i, (top, d) in enumerate(stages):
        e = stages[i + 1][1] if i + 1 < len(stages) else 0
        a, b = s - width / 2, s + width / 2
        t = top + (d - e) * 1.3
        p = lambda u, h, o: w.pt(u, h, o)
        m.quad(p(a, z, d), p(b, z, d), p(b, top, d), p(a, top, d), STONE)
        m.quad(p(a, z, 0), p(a, z, d), p(a, top, d), p(a, top, 0), STONE)
        m.quad(p(b, z, d), p(b, z, 0), p(b, top, 0), p(b, top, d), STONE)
        m.quad(p(a, top, d), p(b, top, d), p(b, t, e), p(a, t, e), QUOIN)
        for u, order in ((a, 1), (b, -1)):
            q = [p(u, top, e), p(u, top, d), p(u, t, e)][::order]
            m.tri(*q, STONE)
        if m.detail:
            n = max(1, int((top - z) / 1.0))
            for j in range(n):
                h = z + (top - z) * (j + .25) / n
                for u in (a + .14, b - .14):
                    w.panel(u, h, .28 if j % 2 else .2, .42, QUOIN, d + .02)
        z = top


def gable(m, y0, y1, half, z, top, tint=STONE):
    """A gable wall across the axis, standing just above the roof behind."""
    lift = .45
    a, b, c = (-half - .1, z), (half + .1, z), (0, top + lift)
    e, f = (-half - .1, z + lift), (half + .1, z + lift)
    for y, order in ((y0, 1), (y1, -1)):
        pts = [(x, y, h) for x, h in (a, b, f, c, e)][::order]
        for i in range(1, 4):
            m.tri(pts[0], pts[i], pts[i + 1], tint)
    m.quad((f[0], y0, f[1]), (f[0], y1, f[1]), (0, y1, c[1]), (0, y0, c[1]), TRIM)
    m.quad((e[0], y1, e[1]), (e[0], y0, e[1]), (0, y0, c[1]), (0, y1, c[1]), TRIM)
    for x, s in ((a[0], -1), (b[0], 1)):
        q = [(x, y0, z), (x, y1, z), (x, y1, z + lift), (x, y0, z + lift)][::s]
        m.quad(*q, TRIM)


def cross(m, x, y, z, h, r=.13, tint=TRIM, along=(1, 0)):
    m.box(x, y, z, 2 * r, 2 * r, h, tint, top=tint, bottom=False)
    dx, dy = along
    m.box(x, y, z + h * .58, h * .6 if dx else 2 * r, h * .6 if dy else 2 * r, 2 * r, tint)


def pitched(m, y0, y1, half, z, top):
    o = .35
    slope = (top - z) / half
    for s in (-1, 1):
        q = [(s * (half + o), y0, z - o * slope), (s * (half + o), y1, z - o * slope), (0, y1, top), (0, y0, top)]
        m.quad(*(q if s > 0 else q[::-1]), TILE)
        if m.detail:
            m.box(s * (half + .16), (y0 + y1) / 2, z - .5, .32, y1 - y0, .3, TRIM)
    m.box(0, (y0 + y1) / 2, top - .08, .36, y1 - y0, .22, RIDGE)


def nave(m):
    m.box(0, NAVE / 2, 0, 2 * HALF, NAVE, EAVE, STONE, top=False, bottom=False)
    pitched(m, .5, NAVE - .5, HALF, EAVE, TOP)
    gable(m, 0, .6, HALF, EAVE, TOP)
    gable(m, NAVE - .6, NAVE, HALF, EAVE, TOP)
    cross(m, 0, .3, TOP + .4, 1.6)
    m.box(0, NAVE - .3, TOP + .3, .7, .6, .9, SHADE, top=TRIM)
    # Clerestory. Two lancets to a bay, with a flat pier between bays.
    for side in (-1, 1):
        w = m.wall((HALF, 0), (HALF, NAVE)) if side > 0 else m.wall((-HALF, NAVE), (-HALF, 0))
        for i in range(8):
            if side > 0 and i == 0:
                continue                     # behind the tower
            y = BAY * (i + .5)
            c = y if side > 0 else NAVE - y
            for k in (-1, 1):
                if side > 0 and i == 1 and k < 0:
                    continue
                on = (i * 3 + (k > 0) + (side > 0) * 2) % 7 == 0
                opening(m, w, c + k * side * 1.12, 11.7, .82, 3.0, LAMP if on else PANE, .14)
            if i < 7:
                e = BAY * (i + 1)
                e = e if side > 0 else NAVE - e
                w.box(e, LEAN - .4, .7, .7, 4.9, STONE, 0, QUOIN)
        if m.detail:
            w.box(NAVE / 2, 11.05, NAVE - .1, .2, .16, TRIM)


def aisles(m):
    for side, y0 in ((-1, 0), (1, 7)):
        x0, x1 = side * HALF, side * AISLE
        w = m.wall((AISLE, y0), (AISLE, NAVE)) if side > 0 else m.wall((-AISLE, NAVE), (-AISLE, y0))
        m.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, LOW), w.pt(0, LOW), STONE)
        for y, order in ((y0, side), (NAVE, -side)):
            q = [(x0, y, 0), (x1, y, 0), (x1, y, LOW), (x0, y, LEAN)][::order]
            m.quad(*q, STONE)
        o = .4
        dz = o * (LEAN - LOW) / (AISLE - HALF)
        q = [(x1 + side * o, y0 - .1, LOW - dz), (x1 + side * o, NAVE + .15, LOW - dz),
             (x0, NAVE + .15, LEAN), (x0, y0 - .1, LEAN)]
        m.quad(*(q if side > 0 else q[::-1]), TILE)
        for i in range(8):
            y = BAY * (i + .5)
            if side > 0 and i < 2 or side < 0 and i < 2:
                continue
            c = y - y0 if side > 0 else NAVE - y
            if side < 0 and i == 6:          # side door in the seventh bay
                opening(m, w, c, .2, 1.7, 3.6, DOOR, .3, False)
            else:
                for k in (-1, 0, 1):
                    on = (i * 5 + k * 3 + (side > 0)) % 9 == 0
                    opening(m, w, c + k * 1.18, 1.65, .72, 3.75, LAMP if on else PANE, .13)
        for i in range(2, 9):
            y = min(BAY * i, NAVE - .4)
            c = y - y0 if side > 0 else NAVE - y
            buttress(m, w, c, .75, [(2.3, .95), (4.7, .6)])
        w.box(w.length / 2, 0, w.length, .5, .55, SHADE)
        # End lancets beside the chancel.
        e = m.wall((x1, NAVE), (x0, NAVE)) if side > 0 else m.wall((x0, NAVE), (x1, NAVE))
        for k in (-1, 0, 1):
            opening(m, e, e.length / 2 + k * .85, 2.1, .55, 4.1 + (k == 0) * .7, PANE, .1)
    # Gabled bay at the front of the south aisle.
    x, a, b, z, t = -9.7, .3, 8.1, 6.6, 11.2
    mid = (a + b) / 2
    m.box((x - HALF) / 2, mid, 0, -x - HALF, b - a, z, STONE, top=False, bottom=False)
    m.tri((x, b, z), (x, a, z), (x, mid, t), STONE)
    m.quad((x, a - .2, z - .2), (-HALF, a - .2, z - .2), (-HALF, mid, t), (x, mid, t), TILE)
    m.quad((-HALF, b + .2, z - .2), (x, b + .2, z - .2), (x, mid, t), (-HALF, mid, t), TILE)
    for p in (a - .15, b + .15):
        m.beam((x, p, z), (x, mid, t + .2), .22, TRIM, 4)
    cross(m, x, mid, t + .2, 1.1, .1, TRIM, (0, 1))
    w = m.wall((x, b), (x, a))
    for k in (-1, 0, 1):
        opening(m, w, w.length / 2 + k * 1.4, 2.4, .95, 4.4 + (k == 0) * 1.5, LAMP if k == 1 else PANE, .22)
    for s in (.45, w.length - .45):
        buttress(m, w, s, .85, [(2.6, .8), (5.4, .45)])
    w.box(w.length / 2, 0, w.length, .4, .55, SHADE)


def chancel(m):
    d = END - NAVE
    m.box(0, NAVE + d / 2, 0, 2 * CHANCEL, d, CEAVE, STONE, top=False, bottom=False)
    pitched(m, NAVE, END - .5, CHANCEL, CEAVE, CTOP)
    gable(m, END - .6, END, CHANCEL, CEAVE, CTOP)
    m.box(0, END - .35, CTOP + .3, .8, .7, 1.3, SHADE, top=TRIM)
    for side in (-1, 1):
        w = m.wall((CHANCEL, NAVE), (CHANCEL, END)) if side > 0 else m.wall((-CHANCEL, END), (-CHANCEL, NAVE))
        for i in range(3):
            c = d * (i + .5) / 3
            opening(m, w, c, 7.0, 1.35, 6.2, LAMP if side < 0 and i == 1 else PANE, .28)
        for c in (.45, d / 3, 2 * d / 3, d - .45):
            buttress(m, w, c, .85, [(5.9, .95), (12.4, .55)])
        w.box(d / 2, 6.2, d, .24, .2, TRIM)
        w.box(d / 2, 0, d, .6, .7, SHADE)
    # The great window over the altar, about 25 by 12 feet.
    w = m.wall((CHANCEL, END), (-CHANCEL, END))
    c = CHANCEL
    opening(m, w, c, 6.5, 3.75, 7.6, PANE, .4, False)
    for k in (-1.25, 0, 1.25):
        lancet(m, w, c + k, 6.7, .8, 4.3 + (k == 0) * .5, LAMP if k == 0 else PANE, .14)
    if m.detail:
        for i in range(1, 6):
            w.panel(c - 1.875 + 3.75 * i / 6, 6.5, .1, 4.4, TRIM, .17)
        for k in (-.95, .95, 0):
            z = 12.3 if k == 0 else 11.3
            for i in range(8):
                p, q = pi * i / 4, pi * (i + 1) / 4
                m.beam(w.pt(c + k + .5 * cos(p), z + .5 * sin(p), .16), w.pt(c + k + .5 * cos(q), z + .5 * sin(q), .16), .05, TRIM, 4)
    for s in (.5, 2 * CHANCEL - .5):
        buttress(m, w, s, .95, [(5.9, .9), (12.4, .5)])
    w.box(c, 5.7, 2 * CHANCEL, .24, .2, TRIM)
    w.box(c, 0, 2 * CHANCEL, .6, .7, SHADE)


def square(x, y, h):
    return [(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)]


def tower(m):
    core = 2.95
    m.prism(square(TX, TY, core), 0, PARAPET, STONE, cap=False)
    # Corner piers step in at each stage.
    for z0, z1, h, w in ((0, 8.0, 3.45, 1.55), (8.0, 15.2, 3.35, 1.45), (15.2, 21.6, 3.22, 1.35),
                         (21.6, 26.3, 3.1, 1.25), (26.3, PARAPET, 3.02, .85)):
        for a in (-1, 1):
            for b in (-1, 1):
                x, y, g = TX + a * (h - w / 2), TY + b * (h - w / 2), z1 - .55
                m.box(x, y, z0, w, w, g - z0, STONE, top=False, bottom=False)
                r = [(x + u, y + v) for u, v in ((-w/2, -w/2), (w/2, -w/2), (w/2, w/2), (-w/2, w/2))]
                k = .13
                s = [(p - a * k * (p * a > x * a), q - b * k * (q * b > y * b)) for p, q in r]
                m.prism(r, g, z1, QUOIN, cap=QUOIN, roof=s)
                if m.detail and z0 < 26:
                    n = int((g - z0) / 1.0)
                    for j in range(n):
                        z = z0 + .3 + j * (g - z0 - .3) / n
                        t = .5 if j % 2 else .32
                        m.box(x + a * (w/2 - t/2 + .03), y + b * (w/2 - t/2 + .03), z, t, t, .42, QUOIN, bottom=False)
    for z in (6.9, 15.0, 21.2, 26.2):
        m.prism(square(TX, TY, core + .13), z, z + .22, TRIM, bottom=True)
    m.prism(square(TX, TY, 3.6), 0, .7, SHADE)
    r = core
    faces = [m.wall((TX - r, TY - r), (TX + r, TY - r)), m.wall((TX + r, TY - r), (TX + r, TY + r)),
             m.wall((TX + r, TY + r), (TX - r, TY + r)), m.wall((TX - r, TY + r), (TX - r, TY - r))]
    for i, w in enumerate(faces):
        c = r
        if i < 2:
            # Blind arcade above the door stage.
            w.box(c, 9.05, 3.0, .24, .2, TRIM)
            for k in range(7 if m.detail else 0):
                s = c - 1.29 + k * .43
                lancet(m, w, s, 7.3, .4, 1.65, TRIM, .05)
                lancet(m, w, s, 7.3, .25, 1.45, SHADE, .08)
        if i == 0:
            for a, b in ((0, .72), (.55, .4), (-.55, .4), (.34, .4), (-.34, .4)):
                if a == 0 or m.detail:
                    n = 12 if a == 0 else 8
                    dz = {.55: .15, -.55: .15, .34: -.5, -.34: -.5}.get(a, 0)
                    o = .06 if a == 0 else .09 + abs(a) * .02
                    pts = [w.pt(c + a + b * cos(2 * pi * j / n), 12.0 + dz + b * sin(2 * pi * j / n), o) for j in range(n)]
                    for j in range(1, n - 1):
                        m.tri(pts[0], pts[j], pts[j + 1], TRIM if a == 0 else SHADE)
        if i != 3:
            for k in (-.95, .95):
                opening(m, w, c + k, 16.2, .62, 2.9, LOUVER, .12)
        opening(m, w, c, 22.2, .7, 2.5, LOUVER, .16)
        # Belfry, three tall louvered lancets on shafts.
        for k in (-1.25, 0, 1.25):
            lancet(m, w, c + k, 27.9, 1.12, 6.5, TRIM, .05)
            lancet(m, w, c + k, 28.1, .66, 5.8, LOUVER, .09)
            if m.detail:
                for j in range(1, 11):
                    w.panel(c + k, 28.1 + j * .46, .66, .07, "78695a", .12)
        if m.detail:
            for k in (-1.875, -.625, .625, 1.875):
                m.column(*w.xy(c + k, .16), 27.7, .12, 5.6, TRIM, 6)
                m.column(*w.xy(c + k, .16), 33.2, .2, .2, TRIM, 6)
            for k in range(11):
                lancet(m, w, c - 2.0 + k * .4, 35.0, .28, .7, SHADE, .1)
    m.prism(square(TX, TY, core + .22), 35.75, 36.1, TRIM, bottom=True)
    m.prism(square(TX, TY, 3.32), 36.1, SPIRE0, SPIRE, cap=False, bottom=True)
    spire(m)


def octagon(h):
    t = h * tan(pi / 8)
    return [(TX + x, TY + y) for x, y in ((-t, -h), (t, -h), (h, -t), (h, t), (t, h), (-t, h), (-h, t), (-h, -t))]


def spire(m):
    """An octagon broached from a square, with a slight flare at the foot."""
    base, z1, h1, z2 = square(TX, TY, 3.4), 41.6, 2.2, 57.3
    ring = octagon(h1)
    for i in range(4):
        a, b = base[i], base[(i + 1) % 4]
        p, q, n = ring[2 * i], ring[2 * i + 1], ring[(2 * i + 2) % 8]
        m.quad((*a, SPIRE0), (*b, SPIRE0), (*q, z1), (*p, z1), SPIRE)
        m.tri((*b, SPIRE0), (*n, z1), (*q, z1), SPIRE)
    m.prism(ring, z1, z2, SPIRE, roof=octagon(.22))
    m.cap(base[::-1], SPIRE0, SPIRE)
    size = lambda z: h1 + (.22 - h1) * (z - z1) / (z2 - z1)
    for z in (44.4, 50.4):
        m.prism(octagon(size(z) + .06), z, z + .75, BAND, roof=octagon(size(z + .75) + .06), bottom=True)
    # A gabled opening on each main face.
    for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0)):
        at = lambda u, o: (TX + dx * o - dy * u, TY + dy * o + dx * u)
        w = m.wall(at(-.7, 2.95), at(.7, 2.95))
        z, e, t = 37.4, 40.7, 42.4
        m.quad(w.pt(0, z), w.pt(1.4, z), w.pt(1.4, e), w.pt(0, e), SPIRE)
        m.tri(w.pt(0, e), w.pt(1.4, e), w.pt(.7, t), SPIRE)
        for s, order in ((0, 1), (1.4, -1)):
            m.quad(*[w.pt(s, z, -1.4), w.pt(s, z), w.pt(s, e), w.pt(s, e, -1.4)][::order], SPIRE)
            q = [w.pt(s, e), w.pt(.7, t), w.pt(.7, t, -1.6), w.pt(s, e, -1.6)][::-order]
            m.quad(*q, TRIM)
        lancet(m, w, .7, 38.0, .62, 3.1, LOUVER, .05)
    m.column(TX, TY, z2, .24, .6, TRIM, 8, .5 if m.detail else .4)
    cross(m, TX, TY, z2 + .6, CROSS - z2 - .6, .12, TRIM)


def pierced(m, w, arches, top, thick=.55):
    """A wall with open pointed arches. Each arch is (centre, width, height)."""
    n = 4 if m.detail else 2
    for out, order in ((0, 1), (-thick, -1)):
        def face(*pts):
            pts = [w.pt(s, z, out) for s, z in pts][::order]
            for i in range(1, len(pts) - 1):
                m.tri(pts[0], pts[i], pts[i + 1], STONE)
        s0 = 0
        for s, width, h in arches:
            a, b = s - width / 2, s + width / 2
            face((s0, 0), (a, 0), (a, top), (s0, top))
            for p, q in zip(*(lambda r: (r, r[1:]))(head(s, h - width * .866, width, n))):
                face(q, p, (p[0], top), (q[0], top))
            s0 = b
        face((s0, 0), (w.length, 0), (w.length, top), (s0, top))
    for s, width, h in arches:
        pts = head(s, h - width * .866, width, n)
        pts = [(s + width / 2, 0)] + pts + [(s - width / 2, 0)]
        for p, q in zip(pts, pts[1:]):
            m.quad(w.pt(*p, 0), w.pt(*p, -thick), w.pt(*q, -thick), w.pt(*q, 0), TRIM)
        if m.detail:
            for p, q in zip(pts[1:-1], pts[2:-1]):
                m.beam(w.pt(*p, .04), w.pt(*q, .04), .11, TRIM, 4)


def porch(m):
    x0, x1, y, top = -5.0, 4.8, -5.5, 6.1
    c = (x0 + x1) / 2
    f = m.wall((x0, y), (x1, y))
    e = f.length / 2
    pierced(m, f, [(e - 2.75, 1.9, 4.5), (e, 2.6, 5.3), (e + 2.75, 1.9, 4.5)], top)
    pierced(m, m.wall((x1, y), (x1, 0)), [(2.75, 3.3, 5.3)], top)
    pierced(m, m.wall((x0, 0), (x0, y)), [(2.75, 3.3, 5.3)], top)
    m.box(c, y / 2, top, x1 - x0 + .3, -y + .15, .22, TRIM)
    m.box(c, y / 2, .02, x1 - x0 - .1, -y - .1, .3, "a99d88", bottom=False)
    # Parapet, with an arcaded band, around a flat roof.
    for a, b in (((x0, y), (x1, y)), ((x1, y), (x1, 0)), ((x0, 0), (x0, y))):
        w = m.wall(a, b)
        w.box(w.length / 2, top + .22, w.length, .3, .75, STONE, -.15, TRIM)
        if m.detail:
            n = int(w.length / .62)
            for i in range(n):
                s = w.length * (i + .5) / n
                if a[1] == b[1] and abs(s - w.length / 2) < 1.9:
                    continue
                lancet(m, w, s, top + .27, .4, .56, TRIM, .03)
                lancet(m, w, s, top + .27, .26, .44, SHADE, .05)
    # Small gable over the middle arch.
    g = m.wall((c - 1.9, y - .12), (c + 1.9, y - .12))
    z0, z1 = 5.75, 8.7
    m.tri(g.pt(0, z0), g.pt(3.8, z0), g.pt(1.9, z1), STONE)
    m.tri(g.pt(3.8, z0, -.5), g.pt(0, z0, -.5), g.pt(1.9, z1, -.5), STONE)
    for a, b in ((3.8, 1.9), (1.9, 0)):
        h = lambda s: z1 if s == 1.9 else z0
        m.quad(g.pt(a, h(a), .08), g.pt(a, h(a), -.55), g.pt(b, h(b), -.55), g.pt(b, h(b), .08), TRIM)
    if m.detail:
        lancet(m, g, 1.9, 6.3, .95, 1.25, TRIM, .03)
        lancet(m, g, 1.9, 6.42, .65, .92, SHADE, .06)
        for a, b in ((0, 1.9), (3.8, 1.9)):
            m.beam(g.pt(a, z0 if a != 1.9 else z1, .05), g.pt(b, z1, .05), .1, TRIM, 4)
    for x in (x0 + .3, x1 - .3):
        m.box(x, y - .2, 0, .85, .5, 4.7, STONE, top=QUOIN)
    for i in range(2):
        m.box(c, y - .5 - .35 * (1 - i), 0, 8.2 - i * .5, .8, .15 + .15 * i, "b7aa93", bottom=False)
    # Doorway and a lamp inside the porch.
    w = m.wall((-HALF, 0), (HALF, 0))
    opening(m, w, HALF, .3, 2.5, 4.3, DOOR, .35, False)
    m.light(c, -2.7, 3.6, 5.5, "ffc787")


def front(m):
    w = m.wall((-HALF, 0), (HALF, 0))
    opening(m, w, HALF, 7.6, 1.35, 9.0, LAMP, .32)
    for k, tint in ((-2.55, PANE), (2.55, LAMP)):
        opening(m, w, HALF + k, 7.6, 1.05, 6.9, tint, .26)
    if m.detail:
        # Blind arches between the lights.
        for k in (-3.9, -1.38, 1.38, 3.9):
            lancet(m, w, HALF + k, 7.6, .85, 6.6, TRIM, .03)
            lancet(m, w, HALF + k, 7.6, .55, 6.35, STONE, .045)
    n = 16 if m.detail else 8
    for r, o, t in ((.72, .06, TRIM), (.5, .1, SHADE)):
        p = [w.pt(HALF + r * cos(2 * pi * i / n), 18.9 + r * sin(2 * pi * i / n), o) for i in range(n)]
        for i in range(1, n - 1):
            m.tri(p[0], p[i], p[i + 1], t)
    buttress(m, w, .5, .95, [(7.4, .75), (13.6, .4)])


def grounds(m):
    m.box(0, -8.6, .02, 4.6, 4.8, .06, PATH, bottom=False)
    for x, y, h, kind in ((-11.2, -2.4, 11, "pine"), (-13, 15, 11, "oak"), (-12.8, 31, 9.5, "palm"),
                          (16, 16, 10.5, "palm"), (16.3, 25, 9.5, "palm"), (15.2, 40, 11, "oak"),
                          (15.5, -9.5, 12, "oak"), (-11.5, 48, 10, "oak")):
        m.tree(x, y, 0, h, kind)
    for x in (-3.1, 3.1):
        m.column(x, -9, 0, .07, 3.2, IRON, 6)
        m.column(x, -9, 3.2, .16, .45, warm("e9d6b0"), 6, .22)
        m.light(x, -9, 3.4, 4.5, "ffc787")


def build(m):
    nave(m)
    aisles(m)
    chancel(m)
    tower(m)
    porch(m)
    front(m)
    grounds(m)
