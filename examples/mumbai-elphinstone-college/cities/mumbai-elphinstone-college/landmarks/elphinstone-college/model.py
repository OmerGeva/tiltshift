"""Elphinstone College, Fort, Mumbai. Trubshawe and Murzban, 1888.

The origin is the middle of the courtyard block. Mahatma Gandhi Road is on the
negative Y side, which faces east, and +X runs north towards the library.
The overall plan is approximate. Heights and openings are judged by eye.
"""
from math import cos, pi, sin

from art import ashlar, clay, edges, glass, metal, rectangle, setts, warm

HX, HY = 38.92, 26.36              # half length along the street, half depth
STREET, REAR, SIDE = 19.05, 14.47, 12.0   # wing depths
PAV = 11.0                         # corner pavilions, square
MID = 9.0                          # half width of the central block
TOWER = 4.6                        # half width of the tower
TOWER_BACK = -13.2
PORCH = -HY - 3.0

PLACE = dict(
    name="Elphinstone College",
    at=[72.83099763, 18.92712856],
    angle=91.25,
    group="attraction",
    view=[4, -14, 13, 18.95, 60, -128],
    detail=60,
    replace=[[-HX, -HY, HX, HY]],
    lot=dict(ground=[[-HX - 1, -HY - 1.2], [-4.2, -HY - 1.2], [-4.2, PORCH - .6], [4.2, PORCH - .6],
                     [4.2, -HY - 1.2], [HX + 1, -HY - 1.2], [HX + 1, HY + 1], [-HX - 1, HY + 1]],
             surface="plaza"),
)

STONE = ashlar("a08a64")
DARK = ashlar("6f5b3e")
CREAM = "d9caa8"
PALE = ashlar("cdbd9a")
SHADE = "4a4033"
TILE = clay("ac5c40")
RIDGE = clay("9c4c33")
IRON = metal("3a3a38")
PANE = glass("414a4c")
LAMP = warm("414a4c")              # the same glass by day, an occupied room at night
FRAME = "ddd6c4"
LEAD = "837d70"

G, F1, F2, EAVE = 0.0, 6.2, 12.0, 17.0


def outline(width, h, point, n):
    """Half-plane profile of an arch, from the right foot over to the left."""
    half = width / 2
    if point:                      # two arcs, struck from beyond the centre
        r = width * .8
        rise = (r * r - (r - half) ** 2) ** .5
        top = []
        for i in range(n // 2 + 1):
            z = rise * i / (n // 2)
            top.append((half - r + (r * r - z * z) ** .5, z))
        top = top + [(-s, z) for s, z in top[-2::-1]]
    else:
        rise = half
        top = [(half * cos(pi * i / n), half * sin(pi * i / n)) for i in range(n + 1)]
    return [(s, h - rise + z) for s, z in top]


def opening(m, w, s, z, width, h, paint, out=.05, point=False, n=None):
    n = n or (8 if m.detail else 2 if width < 1.2 else 4)
    top = outline(width, h, point, n)
    ring = [(-width / 2, 0), (width / 2, 0)] + top
    for a, b in zip(ring[1:], ring[2:] + ring[:1]):
        if a != b:
            m.tri(w.pt(s, z, out), w.pt(s + a[0], z + a[1], out), w.pt(s + b[0], z + b[1], out), paint)


def surround(m, w, s, z, width, h, t=.32, out=.1, point=False, banded=True):
    """Voussoirs in alternating pale and dark stone."""
    n = 8
    inner = outline(width, h, point, n)
    outer = outline(width + 2 * t, h + t, point, n)
    for i in range(n):
        p = [outer[i], outer[i + 1], inner[i + 1], inner[i]]
        m.quad(*[w.pt(s + a, z + b, out) for a, b in p], DARK if banded and i % 2 else CREAM)


def occupied(face, floor, bay):
    """A fixed, irregular pattern shared by both detail levels."""
    return (face * 37 + floor * 61 + bay * 53 + bay * bay * 17) % 19 in (1, 5, 11, 14)


def window(m, w, s, z, width, h, lit, point=False, fine=True):
    paint = LAMP if lit else PANE
    if fine or m.detail:
        opening(m, w, s, z, width, h, paint, .06, point)
    else:
        w.panel(s, z, width, h - width * .12, paint, .06)
    if not (m.detail and fine):
        return
    surround(m, w, s, z, width, h, .24, .1, point)
    w.panel(s, z, .1, h * .97, FRAME, .11)
    w.panel(s, z + h - width * .62, width, .11, FRAME, .115)
    w.panel(s, z - .2, width + .45, .2, CREAM, .13)


def balustrade(m, w, a, b, z, h=1.05, out=.1, fine=True):
    """Pierced stone parapet with a solid base and coping."""
    mid, long = (a + b) / 2, b - a
    if not (m.detail and fine):
        w.box(mid, z, long, .3, h, PALE, out)
        return
    w.box(mid, z, long, .34, .25, PALE, out)
    w.box(mid, z + h - .2, long, .4, .2, PALE, out)
    n = max(2, round(long / .8))
    for i in range(n):
        w.box(a + long * (i + .5) / n, z + .25, .3, .2, h - .45, PALE, out, False)


def band(w, a, b, z, h, out, paint=PALE):
    if not w.model.detail and out < .4:
        w.panel((a + b) / 2, z, b - a, h, paint, out)
        return
    w.box((a + b) / 2, z, b - a, 2 * out, h, paint)


def pinnacle(m, x, y, z, top, r, cap):
    """Square turret, pyramidal stone cap and cross finial."""
    m.box(x, y, z, 2 * r, 2 * r, top - z, PALE, bottom=False)
    if m.detail:
        m.box(x, y, top - .1, 2 * r + .4, 2 * r + .4, .3, PALE)
    ring = rectangle(x, y, 2 * r + .1, 2 * r + .1)
    for a, b in edges(ring):
        m.tri((*a, top + .2), (*b, top + .2), (x, y, top + cap), LEAD)
    m.box(x, y, top + cap - .35, .17, .17, 1.35, LEAD, bottom=False)
    m.box(x, y, top + cap + .35, .62, .17, .18, LEAD)
    if m.detail:
        m.box(x, y, top + cap + .35, .17, .62, .18, LEAD)
        for w in m.walls(rectangle(x, y, 2 * r, 2 * r)):
            opening(m, w, r, top - 1.55, r * .9, 1.2, SHADE, .03, True, 4)


def hip(m, x0, y0, x1, y1, z, top, inset, ridge=None):
    """Tiled roof rising to a point, or to a ridge along Y."""
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    a, b = (cx, cy - (ridge or 0), top), (cx, cy + (ridge or 0), top)
    p = [(x0 + inset, y0 + inset, z), (x1 - inset, y0 + inset, z),
         (x1 - inset, y1 - inset, z), (x0 + inset, y1 - inset, z)]
    m.tri(p[0], p[1], a, TILE)
    m.tri(p[2], p[3], b, TILE)
    if ridge:
        m.quad(p[1], p[2], b, a, TILE)
        m.quad(p[3], p[0], a, b, TILE)
        m.box(cx, cy, top - .1, .4, 2 * ridge + .3, .3, RIDGE)
    else:
        m.tri(p[1], p[2], a, TILE)
        m.tri(p[3], p[0], a, TILE)


def shell(m):
    """Three storeys round the courtyard, below one continuous tiled roof."""
    ix, front, back = HX - SIDE, -HY + STREET, HY - REAR
    outer = [(-HX, -HY), (HX, -HY), (HX, HY), (-HX, HY)]
    court = [(-ix, front), (ix, front), (ix, back), (-ix, back)]
    m.sides(outer, 0, outer, EAVE, STONE)
    m.sides(court[::-1], 0, court[::-1], EAVE, STONE)
    rx, y0, y1, top = HX - SIDE / 2, -HY + STREET / 2, HY - REAR / 2, 20.1
    ridge = [(-rx, y0), (rx, y0), (rx, y1), (-rx, y1)]
    m.sides(outer, EAVE, ridge, top, TILE)
    m.sides(court[::-1], EAVE, ridge[::-1], top, TILE)
    m.cap(court, .06, setts("9a917f"))


def pavilion(m, side):
    """Street corner tower with a blind arcade and a pyramid roof."""
    x0, x1 = sorted((side * (HX + .15), side * (HX - PAV)))
    y0, y1 = -HY - .15, -HY + PAV
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    top = 20.6
    m.sides(ring, 0, ring, top, STONE)
    m.cap(ring, top, LEAD)
    walls = m.walls(ring)
    faces = [(walls[0], 7), (walls[1] if side > 0 else walls[3], 8)]
    for w, code in faces:
        code += side
        for k, s in enumerate((w.length * .3, w.length * .7)):
            opening(m, w, s, .1, 2.7, 4.7, SHADE, .06)
            window(m, w, s, F1 + 1.0, 2.7, 4.0, occupied(code, 1, k))
            if m.detail:
                surround(m, w, s, .1, 2.7, 4.7, .42, .11)
        # first-floor balcony on brackets
        w.box(w.length / 2, F1 - .15, w.length - 1.6, 1.6, .3, PALE, .7)
        balustrade(m, w, .8, w.length - .8, F1 + .15, .95, 1.35)
        if m.detail:
            for i in range(6):
                w.box(1.4 + (w.length - 2.8) * i / 5, F1 - .85, .3, .95, .7, PALE, .45)
        for k in range(3):
            window(m, w, w.length * (.27 + .23 * k), F2 + .9, 1.75, 3.5, occupied(code, 2, k), True)
    for w in walls:
        band(w, 0, w.length, F2 - .55, .75, .18)
        band(w, 0, w.length, EAVE + .05, .25, .16)
        # The frieze stays pale in the overview so the crown keeps its tone.
        w.panel(w.length / 2, EAVE + .3, w.length, 2.6, PALE, .05)
        if m.detail:
            for i in range(8):
                opening(m, w, 1.5 + (w.length - 3) * (i + .5) / 8, EAVE + .55, .68, 1.95, DARK, .09, n=6)
        band(w, 0, w.length, top - .45, .5, .28)
    hip(m, x0, y0, x1, y1, top + .05, 28.6, .3)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    m.box(cx, cy, 28.3, .2, .2, 3.1, IRON)
    m.box(cx, cy, 29.9, .75, .12, .14, IRON)
    if m.detail:
        m.box(cx, cy, 29.2, .5, .5, .16, IRON)
    for x in (x0 + .45, x1 - .45):
        for y in (y0 + .45, y1 - .45):
            pinnacle(m, x, y, F2 if y < cy else EAVE, 22.8, .72, 2.5)


def arcades(m):
    """The two wings of the street front, each with two bays of three arches."""
    w = m.wall((-HX, -HY), (HX, -HY))
    span = (HX - PAV - MID) / 2
    for side in (-1, 1):
        for bay in range(2):
            mid = HX + side * (MID + span * (bay + .5))
            code = 11 + 3 * side + bay
            for k in range(3):
                s = mid + (k - 1) * 2.72
                opening(m, w, s, .1, 2.0, 4.6, SHADE, .05)
                window(m, w, s, F1 + 1.05, 2.0, 3.9, occupied(code, 1, k))
                if m.detail:
                    surround(m, w, s, .1, 2.0, 4.6, .34, .1)
                    for e in (-1.18, 1.18):
                        w.box(s + e, 0, .24, .3, 3.5, CREAM, .1, False)
                        w.box(s + e, 3.45, .42, .42, .28, CREAM, .1)
            for k in range(5):
                window(m, w, mid + (k - 2) * 1.68, F2 + 1.0, 1.12, 3.0, occupied(code, 2, k))
            if m.detail:
                for k in range(2):     # carved roundels, left plain
                    c = mid + (k - .5) * 2.72
                    pts = [(c + .3 * cos(pi * i / 4), 5.15 + .3 * sin(pi * i / 4)) for i in range(8)]
                    for p, q in edges(pts):
                        m.tri(w.pt(c, 5.15, .09), w.pt(*p, .09), w.pt(*q, .09), CREAM)
        a, b = sorted((HX + side * MID, HX + side * (HX - PAV)))
        band(w, a, b, F1 - .3, .35, .16)
        band(w, a, b, F2 - .55, .75, .16)
        band(w, a, b, EAVE - .35, .5, .32)
        balustrade(m, w, a, b, EAVE + .15, 1.1)
        # The pier between the bays carries its own small pinnacle.
        x = side * (MID + span)
        m.box(x, -HY - .18, 0, .95, .7, EAVE, STONE, top=False)
        pinnacle(m, x, -HY - .1, EAVE, 19.9, .55, 2.0)


def centre(m):
    """Four-storey block with a terrace, and the great tower in front."""
    x, y0, y1, top = MID, -HY - .35, -HY + STREET + .3, 22.6
    ring = [(-x, y0), (x, y0), (x, y1), (-x, y1)]
    m.sides(ring, 0, ring, top, STONE)
    m.cap(ring, top, LEAD)
    walls = m.walls(ring)
    w = walls[0]
    for j, s in enumerate((2.3, 2 * x - 2.3)):
        opening(m, w, s, .1, 2.0, 4.6, SHADE, .06)
        if m.detail:
            surround(m, w, s, .1, 2.0, 4.6, .34, .11)
        for k in range(2):
            c = s + (k - .5) * 1.55
            window(m, w, c, F1 + 1.05, 1.1, 3.7, occupied(20 + j, 1, k))
            window(m, w, c, F2 + 1.0, 1.1, 3.1, occupied(20 + j, 2, k))
            window(m, w, c, EAVE + 1.0, 1.1, 3.4, occupied(20 + j, 3, k), True)
    for j in (1, 3):
        for k, s in enumerate((4.2, 14.8)):
            window(m, walls[j], s, EAVE + 1.4, 1.7, 3.2, occupied(23 + j, 3, k), True)
    for k in range(6):                 # courtyard side
        for f, z in enumerate((.6, F1 + .6, F2 + .6, EAVE + 1.0)):
            window(m, walls[2], 2 * x * (k + .5) / 6, z, 1.7, 3.6, occupied(27, f, k), fine=False)
    for v in walls:
        band(v, 0, v.length, top - .4, .5, .3)
        balustrade(m, v, 0, v.length, top + .1, 1.15, -.15)
    for z in (F1 - .3, F2 - .55, EAVE - .3):
        band(w, 0, 2 * x, z, .55, .18)
    for sx in (-1, 1):
        pinnacle(m, sx * (x - .5), y0 + .5, 0 if m.detail else F2, 25.6, .7, 2.6)
        pinnacle(m, sx * (x - .5), y1 - .5, top, 25.6, .7, 2.6)
    tower(m, y0 - .35)
    porch(m, y0 - .35)


def tower(m, y0):
    t, y1, top = TOWER, TOWER_BACK, 31.4
    ring = [(-t, y0), (t, y0), (t, y1), (-t, y1)]
    m.sides(ring, 0, ring, top, STONE)
    m.cap(ring, top, LEAD)
    walls = m.walls(ring)
    w, mid = walls[0], t
    for k in range(3):
        s = mid + (k - 1) * 2.05
        window(m, w, s, F1 + 1.6, 1.35, 3.3, occupied(30, 1, k), True)
        window(m, w, s, F2 + .9, 1.4, 3.5, occupied(30, 2, k), True)
    for k in range(2):
        window(m, w, mid + (k - .5) * 2.3, EAVE + .8, 1.55, 3.9, occupied(30, 3, k), True)
    w.panel(mid, F2 - .5, 2 * t - 1.6, .65, CREAM, .24)    # blank name panel
    for z in (F1 - .3, F2 - .55, EAVE - .3):
        band(w, 0, 2 * t, z, .55, .18)
    # half-round oriel balcony below the belfry windows
    prev = None
    for r, z in ((.25, 21.0), (1.0, 21.9), (1.5, 22.7), (1.6, 23.8)):
        arc = [w.pt(mid + r * cos(pi * i / 6), z, r * sin(pi * i / 6)) for i in range(7)]
        if prev:
            for i in range(6):
                m.quad(prev[i + 1], prev[i], arc[i], arc[i + 1], PALE)
        prev = arc
    rim = [w.pt(mid, 23.75)] + prev
    for a, b in zip(rim[1:], rim[2:]):
        m.tri(rim[0], a, b, LEAD)
    # Upper stage: tall mullioned lights between panels of blind lancets.
    for j, v in enumerate(walls):
        c = v.length / 2
        v.panel(c, 24.1, v.length - 1.6, 5.4, PALE, .06)
        width = 2.9
        for k in range(3):
            s = c + (k - 1) * .95
            opening(m, v, s, 25.3, .72, 3.6, LAMP if occupied(40 + j, 4, k) else PANE, .1, True)
        if m.detail:
            for z in (26.4, 27.5):
                v.panel(c, z, width, .13, FRAME, .13)
            n = 3 if v.length < 10 else 5
            for e in (-1, 1):
                room = v.length / 2 - 1.1 - width / 2
                for k in range(n):
                    s = c + e * (width / 2 + .15 + room * (k + .5) / n)
                    opening(m, v, s, 25.0, room / n * .55, 3.7, DARK, .1, True, 4)
        band(v, 0, v.length, 23.75, .35, .2)
        band(v, 0, v.length, 29.6, .3, .2)
        v.panel(c, 29.9, v.length, 1.1, PALE, .06)
        band(v, 0, v.length, top - .4, .5, .35)
    hip(m, -t, y0, t, y1, top + .1, 38.0, .25, 2.7)
    for x in (-t + .35, t - .35):
        for y in (y0 + .35, y1 - .35):
            m.box(x, y, top - 9 if y < -20 else top - 8.7, 1.65, 1.65, 9 if y < -20 else 8.7, PALE,
                  top=False, bottom=False)
            pinnacle(m, x, y, top, 33.6, .78, 2.9)


def porch(m, y0):
    """Small gabled entrance porch with a pointed doorway."""
    a, b, top = 2.6, PORCH, 6.6
    m.box(0, (y0 + b) / 2, 0, 2 * a, y0 - b, top, STONE, bottom=False)
    ring = [(-a, b), (a, b), (a, y0), (-a, y0)]
    for i, w in enumerate(m.walls(ring)[:2] + m.walls(ring)[3:]):
        c = w.length / 2
        width = 2.5 if i == 0 else 1.0
        opening(m, w, c, .1, width, 4.9 if i == 0 else 3.6, SHADE, .05, True)
        if m.detail:
            surround(m, w, c, .1, width, 4.9 if i == 0 else 3.6, .4, .1, True)
        band(w, 0, w.length, top - .5, .55, .16)
        balustrade(m, w, 0, w.length, top, .85, 0)
    m.tri((-1.5, b - .1, top), (1.5, b - .1, top), (0, b - .1, top + 2.6), PALE)
    m.tri((1.5, b + .35, top), (-1.5, b + .35, top), (0, b + .35, top + 2.6), PALE)
    for s in (-1, 1):
        p = [(s * 1.5, b - .1, top), (s * 1.5, b + .35, top), (0, b + .35, top + 2.6), (0, b - .1, top + 2.6)]
        m.quad(*(p if s > 0 else p[::-1]), PALE)
        m.box(s * (a - .2), b + .2, 0, .75, .75, 7.8, PALE, bottom=False)
        for q, r in edges(rectangle(s * (a - .2), b + .2, .8, .8)):
            m.tri((*q, 7.8), (*r, 7.8), (s * (a - .2), b + .2, 9.3), LEAD)
    m.light(0, b - .5, 3.2, 5, "ffc78a")


def flank(m, side):
    """Plainer return elevation, with a run of arches on each floor."""
    y0 = -HY + PAV
    a, b = ((HX, y0), (HX, HY)) if side > 0 else ((-HX, HY), (-HX, y0))
    w = m.wall(a, b)
    n = 13
    for k in range(n):
        s = w.length * (k + .5) / n
        j = k if side > 0 else n - 1 - k
        for f, (z, width, h) in enumerate(((1.0, 1.75, 3.9), (F1 + 1.05, 1.75, 3.7), (F2 + 1.0, 1.55, 3.1))):
            window(m, w, s, z, width, h, occupied(50 + side, f, j), fine=m.detail)
    for z, h, out in ((F1 - .3, .35, .16), (F2 - .55, .75, .16), (EAVE - .35, .5, .32)):
        band(w, 0, w.length, z, h, out)
    balustrade(m, w, 0, w.length, EAVE + .15, 1.1, fine=False)


def back(m):
    w = m.wall((HX, HY), (-HX, HY))
    for k in range(20):
        s = w.length * (k + .5) / 20
        for f, z in enumerate((1.0, F1 + 1.05, F2 + 1.0)):
            window(m, w, s, z, 1.7, 3.2, occupied(60, f, k), fine=False)
            if m.detail:
                w.panel(s, z - .2, 2.1, .2, CREAM, .08)
    for z in (F1 - .3, F2 - .4):
        band(w, 0, w.length, z, .4, .14)
    band(w, 0, w.length, EAVE - .35, .5, .32)
    # Courtyard sides, kept to plain galleries.
    ix, front, rear = HX - SIDE, -HY + STREET, HY - REAR
    for j, (a, b, n) in enumerate((((ix, front), (-ix, front), 14), ((-ix, rear), (ix, rear), 14),
                                   ((-ix, front), (-ix, rear), 5), ((ix, rear), (ix, front), 5))):
        v = m.wall(a, b)
        for k in range(n):
            if j == 0 and abs(v.length * (k + .5) / n - ix) < MID + .8:
                continue           # behind the central block
            for f, z in enumerate((.6, F1 + .6, F2 + .6)):
                window(m, v, v.length * (k + .5) / n, z, 2.3, 4.0, occupied(70 + j, f, k), fine=False)
        for z in (F1 - .3, F2 - .4, EAVE - .35):
            band(v, 0, v.length, z, .4, .12)


def stair(m):
    """The low tiled turret behind the north flank."""
    x1, y1, a, top = HX + .5, HY + .1, 8.4, 19.4
    ring = [(x1 - a, y1 - a), (x1, y1 - a), (x1, y1), (x1 - a, y1)]
    m.sides(ring, EAVE - .5, ring, top, STONE)
    for w in m.walls(ring):
        band(w, 0, w.length, top - .3, .4, .3)
    hip(m, x1 - a, y1 - a, x1, y1, top + .1, 24.0, -.35)
    m.box(x1 - a / 2, y1 - a / 2, 23.8, .16, .16, 2.0, IRON)


def build(m):
    m.prism([tuple(p) for p in PLACE["lot"]["ground"]], 0, .04, setts("a39a88"))
    shell(m)
    arcades(m)
    for side in (-1, 1):
        pavilion(m, side)
        flank(m, side)
    centre(m)
    stair(m)
    back(m)
