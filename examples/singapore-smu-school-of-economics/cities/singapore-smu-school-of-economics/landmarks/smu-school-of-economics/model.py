"""SMU School of Economics, 90 Stamford Road, Singapore.

Local +X runs east-south-east along the two long bars. The Stamford Road front
is on the negative Y side, Bras Basah Road on the positive side, Bencoolen
Street at +X, where the ground outline steps in at the drop-off. The plan
extents come from one machine-inferred outline. Heights are estimates from
storey counts.
"""
from math import cos, pi, sin

from art import clay, glass, leaf, metal, pavers, warm

PLAN = [(-44.4, 10.3), (-33.5, 10.3), (-33.5, -20.5), (-19.2, -20.5), (-19.2, -30.9),
        (44.3, -30.9), (44.3, -5), (39.4, -5), (39.4, 10.3), (44.3, 10.3),
        (44.3, 30.9), (-44.4, 30.9)]
APRON = [(-45.4, 9.3), (-34.5, 9.3), (-34.5, -21.5), (-20.2, -21.5), (-20.2, -31.9),
         (45.3, -31.9), (45.3, -15), (44.5, -15), (44.5, -4.8), (39.6, -4.8),
         (39.6, 10.1), (44.5, 10.1), (44.5, 17), (45.3, 17), (45.3, 31.9), (-45.4, 31.9)]

PLACE = dict(name="SMU School of Economics", at=[103.84885082, 1.29797357], angle=-38.97,
             group="attraction", view=[0, 0, 11, 18.95, 58, 72], detail=52,
             replace=[PLAN], lot=dict(ground=APRON, surface="plaza"))

GRANITE = ["8f9093", "4b4f56", "a3a29f", "7b7d82", "565a61"]
SAND = ["cfb48d", "b99a73", "d8c19d", "c4a67d"]
TEAL = glass("6fae9f")
PANE = glass("35555a")
DARK = glass("26343a")
LAMP = warm("3d585a")
SOFFIT = "d9d5ca"
WHITE = "e6e3da"
BASE = "4d5e69"
EAVE = metal("757a80")
STEEL = metal("b9bfc2")
BLADE = metal("70787d")
CLAY = clay("a04e3d")
RIDGE = clay("87402f")
ROOF = "b4b2ab"
PLANT = leaf("63893c")

SOFF, MID, TOP, DECK = 13.4, 17.6, 21.4, 22.3      # cantilever, level 5, glass head, eaves
PODIUM = 4.6


def arc(x, y, r, a, b, n):
    return [(x + r * cos(pi * (a + (b - a) * i / n) / 180),
             y + r * sin(pi * (a + (b - a) * i / n) / 180)) for i in range(n + 1)]


def strip(m, path, z, top, tint):
    """An open run of wall. The outside is to the right of the path."""
    for a, b in zip(path, path[1:]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def granite(m, ring, top=23.4):
    n = 20 if m.detail else 8
    for i in range(n):
        tint = GRANITE[(i * 7 + i // 3) % 5 if m.detail else i % 2]
        m.sides(ring, top * i / n, ring, top * (i + 1) / n, tint)
    m.cap(ring, top, "8f9093")


def upper(m, x0, x1, y0, y1, faces, seed):
    """Two cantilevered glass storeys below the eaves, on three open sides."""
    def ring(d):
        return [(x0 - d, y0 - d), (x1 + d, y0 - d), (x1 + d, y1 + d), (x0 - d, y1 + d)]
    low, high = ring(0), ring(.55)
    m.quad(*[(*p, SOFF) for p in low[::-1]], SOFFIT)
    for r, z, t, tint in [(low, SOFF, 14.9, TEAL), (low, 14.9, 17.1, PANE), (low, 17.1, MID, SOFFIT),
                          (high, MID, 18.8, TEAL), (high, 18.8, TOP, PANE), (low, TOP, DECK, "3c4348")]:
        m.sides(r, z, r, t, tint)
    m.quad(*[(*p, MID) for p in high[::-1]], SOFFIT)
    m.quad(*[(*p, TOP) for p in high], EAVE)
    for k in faces:
        a, b, c, d = low[k], low[(k + 1) % 4], high[k], high[(k + 1) % 4]
        w, h = m.wall(a, b), m.wall(c, d)
        n = max(2, round(w.length / 4))
        for i in range(n):
            for f, (face, z, tall) in enumerate(((w, 14.95, 2.1), (h, 18.85, 2.5))):
                step = face.length / n
                if (i * 3 + i // 4 + f * 4 + k * 2 + seed) % 7 < 2:
                    face.panel((i + .5) * step, z, step - .25, tall, LAMP, .05)
                if m.detail and i:
                    face.panel(i * step, SOFF if not f else MID, .1, 3.7, STEEL, .08)
        # Horizontal sun blades shade the lower of the two storeys.
        for z in ((15.5, 16.2, 16.9) if m.detail else (16.4,)):
            p, q = w.pt(0, z, .08), w.pt(w.length, z, .08)
            r, s = w.pt(w.length + .3, z, 1.0), w.pt(-.3, z, 1.0)
            m.quad(s, r, q, p, BLADE)
            if m.detail:
                m.quad(p, q, r, s, BLADE)
            m.quad(s, r, (*r[:2], z + .1), (*s[:2], z + .1), BLADE)
        if m.detail:
            h.panel(h.length / 2, 18.76, h.length, .09, STEEL, .07)


def drums(m, x0, x1, side, count, seed):
    """The rippling sandstone and glass storeys held above the open walk."""
    n = 10 if m.detail else 6
    step, back, base = (x1 - x0) / count, 18.6, 22.6
    lift = lambda t: base + 3.1 * sin(pi * t) ** .8
    front, kinds = [], []
    for i in range(count):
        for j in range(n):
            front.append((x0 + step * (i + j / n), lift(j / n) if j else base))
            kinds.append(.42 < (j + .5) / n < .9)
    front.append((x1, base))
    path = [(x, y * side) for x, y in front]
    hull = [(x0, back * side)] + path + [(x1, back * side)]
    if side < 0:
        run = path
    else:
        run, kinds = path[::-1], kinds[::-1]
        hull = hull[::-1]
    # The quads of a wall face out when the path runs with the outside on its right.
    ends = [[hull[0], run[0]], [run[-1], hull[-1]]]
    bands = 9 if m.detail else 2
    for piece in ends + [run]:
        for s, (a, b) in enumerate(zip(piece, piece[1:])):
            m.quad((*a, PODIUM), (*b, PODIUM), (*b, 5.9), (*a, 5.9), BASE)
            if piece is run and kinds[s]:
                continue
            for i in range(bands):
                z, t = (5.9 + (SOFF - 5.9) * k / bands for k in (i, i + 1))
                m.quad((*a, z), (*b, z), (*b, t), (*a, t), SAND[(i * 3 + i // 4) % 4])
    under(m, hull, PODIUM)
    # Outward-leaning bay windows, one to each ripple.
    s = 0
    bay = 0
    while s < len(kinds):
        if not kinds[s]:
            s += 1
            continue
        e = s
        while e < len(kinds) and kinds[e]:
            e += 1
        part = run[s:e + 1]
        def out(d):
            return [(x, y + d * side) for x, y in part]
        for za, zb, da, db, tint in [(5.7, 6.4, .35, .4, TEAL), (6.4, 9.0, .4, .65, PANE),
                                     (9.0, 10.3, .65, .8, TEAL), (10.3, SOFF, .8, 1.1, PANE)]:
            for i, ((a, b), (c, d)) in enumerate(zip(zip(out(da), out(da)[1:]), zip(out(db), out(db)[1:]))):
                m.quad((*a, za), (*b, za), (*d, zb), (*c, zb), tint)
        for p, back_ in ((0, 1), (-1, 0)):
            a, b, c = part[p], out(.35)[p], out(1.1)[p]
            q = [(*a, 5.7), (*b, 5.7), (*c, SOFF), (*a, SOFF)]
            m.quad(*(q if back_ else q[::-1]), PANE)
        if (bay + seed) % 2 == 0:
            i = min(1, len(part) - 2)
            a, b = out(.52)[i], out(.52)[i + 1]
            c, d = out(.74)[i], out(.74)[i + 1]
            m.quad((*a, 6.6), (*b, 6.6), (*d, 8.8), (*c, 8.8), LAMP)
        bay += 1
        s = e


def under(m, ring, z):
    """A ceiling seen from the street."""
    start = len(m.faces)
    m.cap(ring, z, SOFFIT)
    m.faces[start:] = [(a, c, b, tint) for a, b, c, tint in m.faces[start:]]


def columns(m, x0, x1, side, count):
    n = 10 if m.detail else 4
    for i in range(count):
        x = x0 + (x1 - x0) * i / (count - 1)
        m.column(x, 27.6 * side, .06, .55, SOFF - .06, WHITE, n, cap=False)
        if i < count - 1:
            m.column(x + (x1 - x0) / (count - 1) * .5, 23.4 * side, .06, .5, PODIUM - .06, WHITE, n, cap=False)


def eaves(m, x0, x1, y0, y1, inner):
    """A thin sheet with a tapered edge, well outside the glass."""
    lo = [(x0 + 1, y0 + 1), (x1 - 1, y0 + 1), (x1 - 1, y1), (x0 + 1, y1)]
    hi = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    if not inner:
        lo = [(x0 + 1, y0), (x1 - 1, y0), (x1 - 1, y1 - 1), (x0 + 1, y1 - 1)]
    m.prism(lo, DECK, DECK + .4, EAVE, cap=False, roof=hi, bottom=True)
    m.prism(hi, DECK + .4, DECK + .75, STEEL, cap="c9c7c0")


def tiled(m, x0, x1, profile, slits, gable):
    """A single red slope rising toward the court, with closed gables."""
    for (y0, z0), (y1, z1) in zip(profile, profile[1:]):
        q = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1)]
        m.quad(*(q if y1 > y0 else q[::-1]), CLAY)
    foot = DECK + .7
    for x, east in ((x0 + .5, False), (x1 - .5, True)):
        for (y0, z0), (y1, z1) in zip(profile, profile[1:]):
            q = [(x, y0, foot), (x, y1, foot), (x, y1, z1 - .1), (x, y0, z0 - .1)]
            m.quad(*(q if (y1 > y0) == east else q[::-1]), gable)
    y, z = profile[-1]
    q = [(x1 - .5, y, foot), (x0 + .5, y, foot), (x0 + .5, y, z), (x1 - .5, y, z)]
    m.quad(*(q if profile[0][0] < y else q[::-1]), TEAL)
    (ya, za), (yb, zb) = max(zip(profile, profile[1:]), key=lambda s: s[1][1])
    def at(t, up=.07):
        return ya + (yb - ya) * t, za + (zb - za) * t + up
    for i in range(slits):
        c = x0 + (x1 - x0) * (i + .5) / slits
        for dx in ((-.75, .75) if m.detail else (0,)):
            w = .45 if m.detail else 1.1
            (p, u), (q, v) = at(.45), at(.8)
            r = [(c + dx - w, p, u), (c + dx + w, p, u), (c + dx + w, q, v), (c + dx - w, q, v)]
            m.quad(*(r if yb > ya else r[::-1]), DARK)
    if m.detail:
        for t in (0, .5):
            p, u = at(t, .1)
            q, v = at(t + .03, .1)
            r = [(x0, p, u), (x1, p, u), (x1, q, v), (x0, q, v)]
            m.quad(*(r if yb > ya else r[::-1]), RIDGE)


def stamford(m):
    drums(m, -14, 41, -1, 5, 0)
    upper(m, -18, 43, -28.4, -16.5, (0, 1, 3), 1)
    eaves(m, -19.2, 44.3, -30.9, -14.6, True)
    columns(m, -12.5, 41, -1, 5)
    tiled(m, -17, 39.5, [(-28.6, 23.1), (-20.5, 26.1), (-12.6, 28.0)], 7, WHITE)
    m.box(12, -12.55, PODIUM, 52, 4, 18.45, TEAL, top=ROOF, bottom=False)


def bras_basah(m):
    drums(m, -41, 41, 1, 7, 1)
    upper(m, -43, 43, 18.5, 28.4, (1, 2, 3), 3)
    eaves(m, -44.4, 44.3, 16.6, 30.9, False)
    columns(m, -41, 41, 1, 7)
    tiled(m, -41, 41, [(28.4, 23.1), (24, 24.7), (19.6, 26.0)], 9, WHITE)
    m.box(3.5, 14.8, PODIUM, 72, 7.6, 17.8, TEAL, top=ROOF, bottom=False)
    for i in range(6 if m.detail else 3):
        x = -14 + i * (7 if m.detail else 17.5)
        m.box(x, 12.2, 22.4, 5 if m.detail else 12, 1.1, .9, PLANT, bottom=False)


def court(m):
    """Ground storey, the planted court on its roof, and the glazed link."""
    ring = [(-14, -19), (38, -19), (38, 19), (-39, 19), (-39, 13), (-14, 13)]
    m.sides(ring, .06, ring, PODIUM, DARK)
    m.cap(ring, PODIUM, pavers("b8aea0"))
    for w, n in zip(m.walls(ring), (13, 9, 18, 0, 0, 0)):
        for i in range(n):
            s = w.length * (i + .5) / n
            if (i * 5 + n) % 7 < 2:
                w.panel(s, .3, 2.3, 2.9, LAMP, .07)
            elif m.detail and i % 3 == 0:
                w.panel(s, .06, 2.2, 4.5, WHITE, .07)
    m.box(7, -7.6, PODIUM, 24, 2, .8, PLANT, bottom=False)
    # Rooms seen across the court.
    for w, seed in ((m.wall((20, -10.5), (-6, -10.5)), 2), (m.wall((-6, 11), (20, 11)), 4)):
        for f in range(4):
            z = 5.6 + f * 4.2
            w.panel(13, z, 25.6, 2.5, PANE, .05)
            for i in range(6):
                if (i * 3 + f * 5 + seed) % 7 < 2:
                    w.panel(2.6 + i * 4.2, z + .1, 3.6, 2.3, LAMP, .1)
    n = 8 if m.detail else 4
    # Concave curtain wall between the two stone ends on Bencoolen Street.
    curve = [(43.2 - 1.7 * sin(pi * i / n), -5 + 10 * i / n) for i in range(n + 1)]
    ring = [(20, -10.5), (39, -10.5), (39, -5)] + curve + [(39, 5), (39, 11), (20, 11)]
    under(m, ring, 8.6)
    for z, t, tint in [(8.6, 9.9, TEAL), (9.9, 12.4, PANE), (12.4, 14.0, TEAL), (14.0, 16.8, PANE),
                       (16.8, 20.6, TEAL)]:
        m.sides(ring, z, ring, t, tint)
    m.cap(ring, 20.6, ROOF)
    m.box(29.2, .25, PODIUM, 18.4, 21.4, 4, TEAL, top=False, bottom=False)
    for i in (1, 2):
        k = i * n // 4
        a, b = curve[k], curve[k + n // 4]
        w = m.wall(a, b)
        w.panel(w.length / 2, 10.0 if i == 1 else 14.1, w.length * .86, 2.3, LAMP, .06)
    for z in ((13.0, 17.1, 17.8) if m.detail else (17.1,)):
        for a, b in zip(curve, curve[1:]):
            m.quad((*a, z), (a[0] + .9, a[1], z), (b[0] + .9, b[1], z), (*b, z), STEEL)
            if m.detail:
                m.quad((*b, z), (b[0] + .9, b[1], z), (a[0] + .9, a[1], z), (*a, z), STEEL)
    for y in (-2.6, 3.4):
        m.column(41, y, .06, .5, 8.54, WHITE, 10 if m.detail else 5, cap=False)
    m.box(41.6, 0, 4.7, 4.6, 9.6, .18, TEAL)
    # Rooftop plant between the bars.
    m.box(25.5, 4.5, 20.6, 8, 8, 5.2, WHITE, bottom=False)
    m.box(33.5, 1, 20.6, 7, 10, 3.6, metal("7c8288"), bottom=False)
    m.box(27, -5.5, 20.6, 10, 5, 3.0, "cbc8bf", bottom=False)
    if m.detail:
        for z in (21.3, 22.1, 22.9, 23.6):
            m.box(33.5, 1, z, 7.12, 10.12, .14, EAVE, top=EAVE)
        m.box(38, -2, 20.6, .9, 7, .8, PLANT, bottom=False)
    m.light(40, 0, 4.2, 7, "ffd79f")


def stone_ends(m):
    n = 5 if m.detail else 2
    r = 2.6
    def rounded(x0, x1, y0, y1, cx, cy):
        """Only the corner facing the glazed gap is rounded."""
        pts = []
        for x, y, a in ((x0, y0, 180), (x1, y0, 270), (x1, y1, 0), (x0, y1, 90)):
            if (x, y) == (cx, cy):
                pts += arc(x + (r if x == x0 else -r), y + (r if y == y0 else -r), r, a, a + 90, n)
            else:
                pts.append((x, y))
        return pts
    granite(m, rounded(28, 44.1, -14.5, -5, 44.1, -5))
    granite(m, rounded(30, 44.1, 11, 16.5, 44.1, 11))
    granite(m, rounded(-44.2, -27, 10.5, 16.5, -44.2, 10.5))
    # Narrow louvred stairs beside each stone end.
    for x, y, d in ((40, -15.5, 1.9), (40, 17.5, 1.9), (-40, 17.5, 1.9)):
        m.box(x, y, .06, 5, d, DECK - .06, DARK, top=False, bottom=False)
        if m.detail:
            e = 1 if x > 0 else -1
            for i in range(9):
                m.box(x + e * 2.75, y, 5.5 + i * 1.8, .8, d - .2, .1, STEEL)
    # Blank nameplate. No lettering.
    m.box(-44.33, 14.7, 2.3, .2, 3.0, 1.0, metal("c0924a"))
    m.box(-44.33, 14.9, 3.36, .2, 2.6, .4, "3b3a5c")


def screen(m, path, z, out):
    """A curved shelf of climbing plants on the outside of a balcony."""
    cx, cy = path[0]
    a = path[1]
    strip(m, a, z, z + 1.5, PLANT)
    if m.detail:
        strip(m, a[::-1], z, z + 1.5, PLANT)
    for (p, q), (r, s) in zip(zip(a, a[1:]), zip(out, out[1:])):
        m.quad((*r, z + .1), (*s, z + .1), (*q, z + .1), (*p, z + .1), WHITE)
        m.quad((*p, z), (*q, z), (*s, z), (*r, z), SOFFIT)
    if m.detail:
        for i, (x, y) in enumerate(a):
            m.wire((x, y, z - .9), (x, y, z + 1.6), .05, STEEL)
        for i, ((x, y), (u, v)) in enumerate(zip(a, a[1:])):
            # Uneven trailing growth below the shelf.
            drop = .35 + .5 * ((i * 7 + int(z)) % 5) / 4
            k = 1.012
            p, q = [(cx + (g - cx) * k, cy + (h - cy) * k) for g, h in ((x, y), (u, v))]
            m.quad((*p, z - drop), (*q, z - drop * .6), (*q, z + 1.1), (*p, z + 1.2), leaf("739a45"))


def tower(m):
    n = 36 if m.detail else 16
    c, d = (-17.6, -7.6), (-22.4, 1.6)
    # Sandstone theatre drum facing the junction.
    ring = arc(*c, 13, 0, 360, n)[:-1]
    courses = 11 if m.detail else 4
    for i in range(courses):
        m.sides(ring, 13.4 * i / courses, ring, 13.4 * (i + 1) / courses, SAND[(i * 3 + i // 4) % 4])
    m.cap(ring, 13.4, pavers("b8aea0"))
    door = arc(*c, 13.12, 198, 246, 4 if not m.detail else 8)
    strip(m, door, .06, 4.6, WHITE)
    strip(m, door, 4.6, 8.0, PANE)
    for i in ((1, 3, 5) if m.detail else (0, 1, 2)):
        w = m.wall(door[i], door[i + 1])
        w.panel(w.length / 2, .06, min(1.5, w.length), 3.0, LAMP if i % 4 == 1 else DARK, .06)
    # Balconied office lobe on the Bras Basah side.
    lobe = arc(*d, 9.4, 90, 262, n // 2)
    shelf = arc(*d, 10.7, 90, 262, n // 2)
    m.cap(lobe, DECK, ROOF)
    strip(m, lobe, 0, PODIUM, DARK)
    for f in range(4):
        z = PODIUM + f * 4.42
        strip(m, lobe, z, z + 2.0, WHITE)
        strip(m, lobe, z + 2.0, z + 3.5, PANE)
        strip(m, lobe, z + 3.5, z + 4.42, WHITE)
        if f:
            screen(m, (d, shelf), z, lobe)
        else:
            strip(m, shelf, z, z + 1.2, TEAL)
            for p, q, r, s in zip(shelf, shelf[1:], lobe, lobe[1:]):
                m.quad((*p, z), (*q, z), (*s, z), (*r, z), SOFFIT)
                m.quad((*r, z + .1), (*s, z + .1), (*q, z + .1), (*p, z + .1), WHITE)
        k = (f * 5 + 2) % 11
        at = lambda t: arc(*d, 9.4, 90, 262, 12)[t]
        w = m.wall(at(k), at(k + 1))
        w.panel(w.length / 2, z + 2.1, w.length * .8, 1.3, LAMP, .16)
    # White drum, its planted rail and the glazed crown.
    r = 11.2
    body = arc(*c, r, 0, 360, n)[:-1]
    m.sides(body, 13.4, body, 26.0, WHITE)
    m.cap(body, 26.0, ROOF)
    face = arc(*c, r + .06, 150, 285, n // 2)
    strip(m, face, 14.0, 17.0, PANE)
    for i, a in enumerate((172, 194, 216, 238, 260)):
        w = m.wall(*arc(*c, r + .02, a, a + 11, 1))
        w.panel(w.length / 2, 21.6, w.length, 1.0, LAMP if i in (1, 4) else PANE, .05)
    rail, inner = arc(*c, r + 1.2, 120, 290, n // 2), arc(*c, r, 120, 290, n // 2)
    screen(m, (c, rail), 24.8, inner)
    crown = arc(*c, 9.8, 0, 360, n)[:-1]
    m.sides(crown, 26.0, crown, 30.6, WHITE)
    glazed = arc(*c, 9.88, 120, 205, n // 3)
    strip(m, glazed, 26.6, 29.4, TEAL)
    strip(m, arc(*c, 9.88, 208, 285, n // 3), 27.4, 28.7, EAVE)
    w = m.wall(glazed[2], glazed[3])
    w.panel(w.length / 2, 26.8, w.length * .9, 2.4, LAMP, .08)
    # Curved canopy leaves over the theatre terrace.
    for a, b, z in ((176, 214, 18.0), (206, 244, 17.0), (236, 276, 18.6)):
        k = 5 if m.detail else 3
        p, q = arc(*c, 14.2, a, b, k), arc(*c, r, a, b, k)
        for (e, f), (g, h) in zip(zip(p, p[1:]), zip(q, q[1:])):
            m.quad((*e, z + .5), (*f, z + .5), (*h, z), (*g, z), EAVE)
            m.quad((*g, z - .15), (*h, z - .15), (*f, z + .35), (*e, z + .35), SOFFIT)
            m.quad((*e, z + .35), (*f, z + .35), (*f, z + .5), (*e, z + .5), STEEL)
        if m.detail:
            for x, y in p[1:-1:2]:
                m.wire((x, y, 13.4), (x, y, z + .35), .08, STEEL)
    strip(m, arc(*c, 13.05, 168, 285, n // 2), 13.4, 14.5, TEAL)
    # Glass-sided stair wrapping down the drum.
    k = 12 if m.detail else 5
    a, b = arc(*c, 13.05, 212, 156, k), arc(*c, 14.6, 212, 156, k)
    for i in range(k):
        z, t = 13.4 - 8.4 * i / k, 13.4 - 8.4 * (i + 1) / k
        p, q, r_, s = a[i], b[i], b[i + 1], a[i + 1]
        m.quad((*p, z), (*s, t), (*r_, t), (*q, z), WHITE)
        m.quad((*q, z - .5), (*r_, t - .5), (*s, t - .5), (*p, z - .5), SOFFIT)
        m.quad((*r_, t - .5), (*q, z - .5), (*q, z + 1.1), (*r_, t + 1.1), TEAL)
    # Service block, its walls blank, and the pointed roof sheet above it all.
    m.box(-18, 7.2, 13.4, 19, 9.6, 16.0, WHITE, bottom=False, top=ROOF)
    if m.detail:
        for i in range(4):
            m.box(-27.55, 5.4, 26.4 + i * .5, .16, 4.4, .2, EAVE)
    tip = [(-33.4, -20.4, 1.0), (-11.5, -18.8, .2), (-7.6, -7, 0), (-9.4, 3.4, 0), (-28.4, 4.4, .3)]
    under_, over = [(x, y, 30.3 + h) for x, y, h in tip], [(x, y, 30.75 + h) for x, y, h in tip]
    for i in range(1, 4):
        m.tri(over[0], over[i], over[i + 1], "a9abab")
        m.tri(under_[0], under_[i + 1], under_[i], EAVE)
    for i in range(5):
        j = (i + 1) % 5
        m.quad(under_[i], under_[j], over[j], over[i], STEEL)
    m.box(-13.5, 6.4, 29.4, 7, 5.0, 3.4, WHITE, bottom=False, top="c9c7c0")
    m.light(-28, -15, 3.2, 6, "ffd79f")


def build(m):
    m.cap(APRON, .06, pavers("aca69c"))
    court(m)
    stamford(m)
    bras_basah(m)
    stone_ends(m)
    tower(m)
    for x in (-6, 14, 34):
        m.light(x, -23.5, 4.1, 6, "ffd79f")
        m.light(x, 23.5, 4.1, 6, "ffd79f")
