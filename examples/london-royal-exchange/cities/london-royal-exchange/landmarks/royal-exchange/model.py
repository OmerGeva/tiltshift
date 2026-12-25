"""The Royal Exchange, City of London. William Tite, 1844, with the set-back
upper floors and glazed court roof added around 1990.

The portico faces Bank junction on the negative Y side and the clock tower
stands on positive Y. X runs toward Cornhill. The plan widens toward the tower.
"""
from math import atan2, cos, hypot, pi, sin, tau

from art import (ashlar, brass, edges, glass, lit_stone, metal,
                 pavers, rectangle, standing_seam, warm, washed)

PLACE = dict(
    name="Royal Exchange", at=[-0.0872539, 51.5136201], angle=-79.1,
    group="attraction", view=[0, -6, 15, 17.75, 58, 52], detail=105,
    replace=[[(-17.7, -45.7), (17.6, -45.6), (27, 35.2), (26.5, 38.9), (24.2, 42.5), (19.5, 44.5),
              (-19, 44.5), (-24.1, 42.4), (-26.4, 39.3), (-26.8, 37.5)]],
    lot=dict(ground=[(-18.3, -46.2), (18.2, -46.2), (27.6, 35.2), (27.1, 39.2), (24.6, 43), (19.7, 45.1),
                     (-19.4, 45.1), (-24.5, 42.9), (-26.9, 39.4), (-27.4, 37.5)], surface="plaza"))

STONE = ashlar("d3c9b4")
PALE = ashlar("e2dac8")
EDGE = "e6decd"
SHAFT = "ddd5c4"                        # columns and pilasters, without block joints
SHADE = "b3a78f"
DEEP = "6f675a"
PANE = glass("35424b")
ROOM = warm("4a4b47")
SHOP = warm("574a3a")
FRAME = "ddd6c6"
LEAD = standing_seam("a5a69f")
DECK = "a39a87"
PATH = "bcb29d"
IRON = metal("2b2d2e")
GILT = brass("d8a63c")
COPPER = metal("7fa596")

BASE, EAVE, ROOF = 14.6, 17.4, 25.8     # entablature, main cornice, upper roof
FRONT, BACK = -35.0, 44.5
STEP = 1.95                             # portico floor
ARC = 8.5
BAYS = 13


def outline():
    """Outer wall, counterclockwise, and what each edge carries."""
    w, e = 18.4, 26.9
    lean = atan2(e - w, 70)
    fx = e + 9.5 * (e - w) / 70
    # fillet between the flank and the back wall
    turn = pi / 2 + lean
    t = ARC * sin(turn / 2) / cos(turn / 2)
    sx, sy = fx - t * sin(lean), BACK - t * cos(lean)
    cx, cy = fx - t, BACK - ARC
    pts, kind = [(-w, FRONT), (w, FRONT)], ["front", "flank"]
    step = turn / 3
    # Three window bays round each corner. A flat centre and a pier between.
    angles = [0]
    for i in range(3):
        angles += [step * (i + .2), step * (i + .8)]
    angles.append(turn)
    arc = [(cx + ARC * cos(a - lean), cy + ARC * sin(a - lean)) for a in angles]
    names = ["pier", "corner"] * 3 + ["pier"]
    pts += arc
    kind += names + ["east"]
    pts += [(-x, y) for x, y in arc[::-1]]
    kind += names[::-1] + ["flank"]
    return pts, kind


def grow(ring, d):
    """Offset a convex counterclockwise ring outward by d metres."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i - 1], ring[(i + 1) % len(ring)]
        l1, l2 = hypot(x - a, y - b), hypot(c - x, e - y)
        n1, n2 = ((y - b) / l1, (a - x) / l1), ((e - y) / l2, (x - c) / l2)
        k = d / (1 + n1[0] * n2[0] + n1[1] * n2[1])
        out.append((x + (n1[0] + n2[0]) * k, y + (n1[1] + n2[1]) * k))
    return out


def flat(m, inner, outer, z, tint, up=True):
    for (a, b), (c, d) in zip(edges(inner), edges(outer)):
        p = [(*a, z), (*c, z), (*d, z), (*b, z)]
        m.quad(*(p if up else p[::-1]), tint)


def moulding(m, ring, steps):
    """Stacked courses. Each is (offset, bottom, top, tint)."""
    last = 0
    for out, z, top, tint in steps:
        r, low = grow(ring, out), grow(ring, last)
        if out > last:
            flat(m, low, r, z, SHADE, False)
        elif out < last:
            flat(m, r, low, z, tint)
        m.sides(r, z, r, top, tint)
        last = out


def post(w, s, z, width, depth, h, tint, top=False, base=0):
    """A pier on a wall. Hidden faces are left out."""
    a, b, c, d = [(s - width / 2, base), (s - width / 2, base + depth),
                  (s + width / 2, base + depth), (s + width / 2, base)]
    for (p, q), (r, t) in ((a, b), (b, c), (c, d)):
        w.model.quad(w.pt(p, z, q), w.pt(r, z, t), w.pt(r, z + h, t), w.pt(p, z + h, q), tint)
    if top:
        w.model.quad(*[w.pt(p, z + h, q) for p, q in (b, c, d, a)], tint)


def pilaster(m, w, s, width=1.2, depth=.5):
    post(w, s, 0, width, depth, BASE, SHAFT)
    if m.detail:
        post(w, s, 0, width + .3, depth + .16, 1.9, STONE, True)
        post(w, s, 13.25, width + .2, depth + .1, .55, EDGE)
        post(w, s, 13.8, width + .5, depth + .24, .8, EDGE)


def bay(m, w, s, i, wide=1.0, rich=False):
    """Shop arch and mezzanine, then a tall round-headed window."""
    lamp = (i * 7 + i * i) % 11
    shop = SHOP if lamp in (0, 3, 4, 7, 8) else PANE
    room = ROOM if lamp in (2, 8) else PANE
    n = 8 if m.detail else 4
    if m.detail:
        w.arch(s, .1, 3.95 * wide, 7.65, EDGE, .1, n)
        w.arch(s, .1, 3.25 * wide, 7.15, PANE, .18, n)
        w.arch(s, 8.95, 2.75 * wide, 4.7, EDGE, .1, 6)
        w.arch(s, 9.4, 1.8 * wide, 3.75, room, .18, 6)
    else:
        w.arch(s, .1, 3.35 * wide, 7.2, PANE, .1, n)
        w.arch(s, 9.4, 1.8 * wide, 3.75, room, .1, 3)
    w.panel(s, .5, 2.8 * wide, 3.7, shop, .25)
    w.panel(s, 4.35, 3.25 * wide, .8, STONE, .3)
    if m.detail:
        w.panel(s, 5.15, .16, 2, FRAME, .3)
        for t in (-.8, .8):
            w.panel(s + t * wide, .5, .12, 5.5, FRAME, .3)
        w.panel(s, 9.4, .13, 3.7, FRAME, .24)
        w.panel(s, 11.5, 1.8 * wide, .13, FRAME, .25)
        post(w, s, 6.9, .6, .5, 1.15, EDGE, True)
        post(w, s, 8.75, 2.7 * wide, .4, .3, EDGE, True)
        post(w, s, 12.95, .5, .42, .9, EDGE, True)
        if rich:
            for t in (-1.15, 1.15):
                post(w, s + t * wide, 9.05, .35, .35, 3.3, PALE, True)


def walls(m, ring, kind):
    m.sides(ring, 0, ring, BASE, STONE)
    k = 0
    for (a, b), what in zip(edges(ring), kind):
        w = m.wall(a, b)
        if what == "flank":
            pitch = (w.length - 1.6) / BAYS
            for i in range(BAYS):
                bay(m, w, .8 + pitch * (i + .5), k, rich=5 <= i <= 7)
                k += 1
            for i in range(BAYS + 1):
                pilaster(m, w, .8 + pitch * i, 1.55 if 5 <= i <= 8 else 1.2, .85 if 5 <= i <= 8 else .5)
        elif what == "corner":
            bay(m, w, w.length / 2, k, .82)
            k += 1
        elif what == "pier":
            pilaster(m, w, w.length / 2, .85)
        elif what == "east":
            pitch = w.length / 7
            for i in range(7):
                bay(m, w, pitch * (i + .5), k, .94, i in (2, 3, 4))
                k += 1
            for i in (1, 6):
                pilaster(m, w, pitch * i)
            for i in (2, 3, 4, 5):
                x, y = w.xy(pitch * i, .45)
                column(m, x, y, 0, 1.9, .68)


def cornice(m, ring):
    moulding(m, ring, [(.55, BASE, 15.5, PALE), (.45, 15.5, 16.35, STONE),
                       (.95, 16.35, 16.75, EDGE), (1.45, 16.75, EAVE, EDGE)])
    top = grow(ring, 1.45)
    m.cap(top, EAVE, PATH)
    if m.detail:
        for (a, b) in edges(ring):
            w = m.wall(a, b)
            n = int(w.length / 2.3)
            for i in range(n):
                post(w, w.length * (i + .5) / n, 16.35, .42, .8, .4, PALE, base=.5)


def balustrade(m, ring, kind):
    outer, inner = grow(ring, .3), grow(ring, -.15)
    skip = {"front"}
    for (a, b), (c, d), what in zip(edges(outer), edges(inner), kind):
        if what in skip:
            continue
        w = m.wall(a, b)
        m.quad((*a, EAVE), (*b, EAVE), (*b, 19.4), (*a, 19.4), PALE)
        m.quad((*d, EAVE), (*c, EAVE), (*c, 19.4), (*d, 19.4), STONE)
        m.quad((*a, 19.4), (*b, 19.4), (*d, 19.4), (*c, 19.4), EDGE)
        n = {"flank": BAYS, "east": 7, "corner": 1}.get(what, 0)
        for i in range(n):
            s = w.length * (i + .5) / n
            if what == "flank" and 5 <= i <= 7 or what == "east" and 2 <= i <= 4:
                continue
            wide = w.length / n - 1.5 if what != "corner" else 2.5
            w.panel(s, 17.95, wide, 1.0, SHADE, .05)
            if m.detail:
                for j in range(5):
                    w.panel(s - wide / 2 + wide * (j + .5) / 5, 17.95, .26, 1.0, EDGE, .1)
        if what == "flank":
            # The heavy linked stacks over the middle three bays.
            pitch = (w.length - 1.6) / BAYS
            for i in range(5, 9):
                w.box(.8 + pitch * i, EAVE, 1.9, 1.7, 4.0, PALE, -.45)
                w.box(.8 + pitch * i, 21.4, 2.2, 2.0, .35, EDGE, -.45)
            for i in (5, 7):
                w.box(.8 + pitch * (i + .5), 19.4, pitch - 1.9, .8, 1.35, PALE, -.3)


def column(m, x, y, z, foot, r):
    """Giant Corinthian order. The capital is a simple flare and slab."""
    n = 12 if m.detail else 6
    m.box(x, y, z, 1.9, 1.9, foot, PALE, bottom=False)
    z += foot
    if m.detail:
        m.column(x, y, z, r * 1.25, .35, EDGE, n)
    m.column(x, y, z, r, 13.2 - z, SHAFT, n, r * .86, cap=False)
    m.column(x, y, 13.2, r * .88, 1.05, EDGE, 8 if m.detail else 4, r * 1.35, False, 0 if m.detail else pi / 4)
    if m.detail:
        m.column(x, y, 13.7, r * 1.12, .12, SHADE, 8, r * 1.2)
        m.box(x, y, 14.25, 1.9, 1.9, .35, EDGE, top=False)


SLOPE = (22.6 - 18.0) / 14.6


def portico(m):
    y0 = -42.35
    # Thirteen granite steps between blocks, then the paved floor.
    n = 13 if m.detail else 3
    for i in range(n):
        y, h = -45.5 + 3.5 * i / n, STEP * (i + 1) / n
        m.quad((-11.6, y, h - STEP / n), (11.6, y, h - STEP / n), (11.6, y, h), (-11.6, y, h), "b1aa9c")
        m.quad((-11.6, y, h), (11.6, y, h), (11.6, y + 3.5 / n, h), (-11.6, y + 3.5 / n, h), "c5beaf")
    for side in (-1, 1):
        m.box(side * 12.7, -43.75, 0, 2.2, 3.5, STEP, STONE, bottom=False)
    m.box(0, -38.5, 0, 27.6, 7.0, STEP, STONE, top=pavers("bdb5a4"), bottom=False)
    for i in range(8):
        x = 3.55 * (i - 3.5)
        column(m, x, -40.7, STEP, .75, .69)
        if i in (0, 2, 5, 7):
            column(m, x, -37.4, STEP, .75, .69)

    # The screen wall with three tall arches.
    w = m.wall((-18.4, FRONT), (18.4, FRONT))
    c = w.length / 2
    m.quad(w.pt(c - 13.2, STEP, .06), w.pt(c + 13.2, STEP, .06), w.pt(c + 13.2, BASE, .06),
           w.pt(c - 13.2, BASE, .06), lit_stone("cdbd9e"))
    for t in (-7.9, 0, 7.9):
        k = 10 if m.detail else 5
        width, h = (5.0, 10.9) if t == 0 else (4.5, 9.7)
        w.arch(c + t, STEP, width + 1.1, h + .6, EDGE, .14, k)
        w.arch(c + t, STEP, width, h, DEEP if t == 0 else SHADE, .22, k)
        if t == 0:
            w.arch(c, STEP, 3.4, 7.4, SHOP, .3, k)
            if m.detail:
                for u in (-.57, .57):
                    w.panel(c + u, STEP, .12, 6.4, IRON, .36)
                w.panel(c, 5.9, 3.4, .3, PALE, .36)
        else:
            w.panel(c + t, STEP, 1.8, 3.2, SHOP, .3)
            w.panel(c + t, 5.7, 1.8, 2.4, PANE, .3)
            m_disc(w, c + t, 9.65, .85, PANE, .32, k)
            if m.detail:
                for u in (-1.6, 1.6):
                    w.panel(c + t + u, STEP + .9, .8, 5.0, PANE, .3)
                for u in (-1.05, 1.05):
                    post(w, c + t + u, STEP, .3, .55, 6.2, PALE)
                w.panel(c + t, 5.2, 1.8, .45, EDGE, .38)
                m_disc(w, c + t, 9.65, .3, EDGE, .4, 8)
    for t in (-17.4, -14.4, 14.4, 17.4) if m.detail else (-17.4, 17.4):
        pilaster(m, w, c + t, 1.35, .55)
    if m.detail:
        for t in (-15.9, 15.9):
            w.panel(c + t, 9.2, 1.35, 2.9, EDGE, .1)
            w.panel(c + t, 9.45, 1.0, 2.4, SHADE, .16)
            for i in range(5):
                w.panel(c + t, 2.6 + i * 1.25, 1.7, .07, SHADE, .06)

    # Entablature. The frieze is left blank.
    y1 = -34.4
    for out, z, h, tint in ((0, BASE, .95, PALE), (-.08, 15.55, .95, EDGE),
                            (.45, 16.5, .35, PALE), (1.05, 16.85, .55, EDGE)):
        d = y1 - (-41.55 - out)
        m.box(0, y1 - d / 2, z, 2 * (13.45 + out), d, h, tint, top=False)
    if m.detail:
        for i in range(25):
            m.box(1.13 * (i - 12), -42.25, 16.5, .42, .5, .35, PALE, top=False)
        for side in (-1, 1):
            for i in range(6):
                m.box(side * 14.15, -41.2 + 1.15 * i, 16.5, .5, .42, .35, PALE, top=False)

    # Pediment and the leaded roof running back to the upper storey.
    half, apex, back = 14.6, 22.6, -28.3
    m.tri((-half + .6, -41.3, EAVE), (half - .6, -41.3, EAVE), (0, -41.3, apex - .2), STONE)
    m.quad((-14.5, -42.6, EAVE), (14.5, -42.6, EAVE), (14.5, -41.3, EAVE), (-14.5, -41.3, EAVE), EDGE)
    for s in (-1, 1):
        def face(*p, tint):
            m.quad(*(p if s < 0 else p[::-1]), tint)
        lo, hi, deep = (s * half, 18.0), (0, apex), .62
        f = -42.7
        face((lo[0], f, lo[1] - deep), (0, f, hi[1] - deep), (0, f, hi[1]), (lo[0], f, lo[1]), tint=EDGE)
        face((lo[0], -41.25, lo[1] - deep), (0, -41.25, hi[1] - deep), (0, f, hi[1] - deep),
             (lo[0], f, lo[1] - deep), tint=SHADE)
        face((lo[0], f, lo[1]), (0, f, hi[1]), (0, back, hi[1]), (lo[0], back, lo[1]), tint=LEAD)
        face((lo[0], back, EAVE), (lo[0], f, EAVE), (lo[0], f, lo[1]), (lo[0], back, lo[1]), tint=EDGE)
        if m.detail:
            for i in range(12):
                x = s * (1.1 + 1.08 * i)
                m.box(x, -42.0, apex - deep - .3 - abs(x) * SLOPE, .4, 1.0, .32, PALE, top=False)
            for i in range(1, 5):
                x = s * half * i / 5
                z = apex - abs(x) * SLOPE + .06
                m.wire((x, f + .1, z), (x, back, z), .05, "8b8c87")
    figures(m)

    # Carved blocks beside the pediment, with plain panels.
    for s in (-1, 1):
        m.box(s * 16.75, -33.7, EAVE, 3.9, 3.0, 2.85, PALE, bottom=False)
        m.box(s * 16.75, -33.7, 20.25, 4.3, 3.4, .35, EDGE)
        if m.detail:
            m.box(s * 16.75, -35.2, 18.0, 2.9, .14, 1.7, SHADE)
    # Flagstaff, Saint George's cross.
    m.column(0, -40.2, 22.3, .13, 10.9, washed("eeeae0"), 6 if m.detail else 4, .07)
    m.column(0, -40.2, 33.2, .19, .25, GILT, 6 if m.detail else 4, .05)
    for a, b, tint in ((0, .78, "f4f1ea"), (.78, 1.2, "c33a37"), (1.2, 2.0, "f4f1ea")):
        for flip in (1, -1):
            p = [(.1, -40.2, 30.9 + a), (3.1, -39.9, 30.6 + a), (3.1, -39.9, 30.6 + b), (.1, -40.2, 30.9 + b)]
            m.quad(*p[::flip], washed(tint))
    for y in (-40.26, -40.0):
        p = [(1.25, y, 30.79), (1.65, y + .04, 30.75), (1.65, y + .04, 32.75), (1.25, y, 32.79)]
        m.quad(*(p if y < -40.2 else p[::-1]), washed("c33a37"))
    for x in (-10.6, -3.5, 3.5, 10.6):
        m.light(x, -39, 3.2, 7, "ffd097")


def m_disc(w, s, z, r, tint, out, n):
    ring = [w.pt(s + r * cos(tau * i / n), z + r * sin(tau * i / n), out) for i in range(n)]
    for i in range(1, n - 1):
        w.model.tri(ring[0], ring[i], ring[i + 1], tint)


def figures(m):
    """Seventeen figures of the 1844 pediment, reduced to upright shapes."""
    m.box(0, -41.65, EAVE, 3.1, .7, .75, EDGE, bottom=False)
    n = 5 if m.detail else 3
    person(m, 0, -41.75, 18.15, .58, 3.0, n)
    # Standing groups near the middle, seated and stooping ones outward, then cargo.
    cast = [(1.5, 1, .34), (2.35, .95, .4), (3.1, 1, .3), (4.35, .92, .38), (5.1, .97, .3),
            (6.2, .72, .6), (7.35, .86, .36), (8.3, .62, .55), (9.5, .55, .5), (10.6, .7, .7)]
    for i, (x, tall, r) in enumerate(cast):
        if not m.detail and i % 3:
            continue
        for s in (-1, 1):
            u = s * (x + (.22 if s > 0 and i % 3 else 0))
            h = min(2.35, apex_at(u) - EAVE - .5) * (tall if s > 0 or i % 2 else 1.75 - tall)
            person(m, u, -41.7, EAVE, r, h, n, i)


def person(m, x, y, z, r, h, n, turn=0):
    """Robe, shoulders and head."""
    m.column(x, y, z, r, h * .62, EDGE, n, r * .78, False, turn)
    m.column(x, y, z + h * .62, r * .78, h * .16, EDGE, n, r * .95, False, turn)
    if m.detail:
        m.column(x, y, z + h * .78, r * .95, h * .07, EDGE, n, .1, False, turn)
        m.column(x, y - .04, z + h * .82, .15, h * .18, EDGE, 5, .13)
    else:
        m.column(x, y, z + h * .78, r * .95, h * .22, EDGE, n, 0, False, turn)


def apex_at(x):
    return 22.6 - .62 - abs(x) * SLOPE


def windowed(m, w, spots, z=EAVE, seed=0):
    """Two small office windows, one above the other."""
    for i, s in enumerate(spots):
        lamp = (i * 5 + seed * 3 + i * i) % 9
        for j, (dz, h) in enumerate(((2.0, 2.1), (5.2, 1.3))):
            on = lamp == (1 if j else 4)
            if m.detail:
                w.panel(s, z + dz - .18, 1.6, h + .36, EDGE, .06)
            w.panel(s, z + dz, 1.15, h, ROOM if on else PANE, .12)


def attic(m):
    """Upper floors from the 1980s, set back behind the balustrade."""
    def x(y):
        return 18.4 + (y - FRONT) * 8.5 / 70 - 4.1
    west, east = -28.3, 35.2
    curve = 6 if m.detail else 3
    def cove(cx, cy, r, a, b):
        return [(cx + r * cos(a + (b - a) * i / curve), cy + r * sin(a + (b - a) * i / curve))
                for i in range(curve + 1)]
    right = [(x(west), west), (x(east - 3.6), east - 3.6)]
    right += cove(x(east), east, 3.6, -pi / 2, -pi)[1:]
    right += [(x(east) - 3.6, east + 1.2), (13.0, east + 1.2)]
    right += cove(9.2, east + 1.2, 3.8, 0, -pi / 2)[1:]
    right += [(6.6, east - 2.6), (6.6, 30.4)]
    ring = right + [(-a, b) for a, b in right[::-1]]
    m.sides(ring, EAVE, ring, 25.1, PALE)
    for a, b in edges(ring):
        w = m.wall(a, b)
        # a shallow coping, joined closely enough for the small angles
        m.quad(w.pt(-.1, 25.1, .22), w.pt(w.length + .1, 25.1, .22), w.pt(w.length + .1, ROOF, .22),
               w.pt(-.1, ROOF, .22), EDGE)
        m.quad(w.pt(0, 25.1, 0), w.pt(w.length, 25.1, 0), w.pt(w.length, 25.1, .22), w.pt(0, 25.1, .22), SHADE)
        m.quad(w.pt(0, ROOF, .22), w.pt(w.length, ROOF, .22), w.pt(w.length, ROOF, -.4), w.pt(0, ROOF, -.4), EDGE)
    m.cap(ring, ROOF - .12, DECK)

    for i, s in enumerate((1, -1)):
        a, b = (x(west), west), (x(east - 3.6), east - 3.6)
        w = m.wall(a, b) if s > 0 else m.wall((-b[0], b[1]), (-a[0], a[1]))
        n = 11
        windowed(m, w, [w.length * (j + .5) / n for j in range(n)], seed=i)
        for j in range(n + 1):
            q = min(max(w.length * j / n, .5), w.length - .5)
            if m.detail or j % 2:
                post(w, q, EAVE, .8, .38, 7.7, STONE)
            if m.detail:
                w.box(q, ROOF, 1.0, .7, .45, EDGE, -.1)
        w = m.wall((s * x(east) - s * 3.6, east + 1.2), (s * 13, east + 1.2))
        if s < 0:
            w = m.wall((-13, east + 1.2), (-x(east) + 3.6, east + 1.2))
        windowed(m, w, [w.length / 2], seed=4 + i)
        for px, py in ((13.0, east + 1), (x(east) - 3.7, east + 1), (x(east) - 3.4 + 3, east - 3.6)):
            urn(m, s * px, py, ROOF, .8)
    w = m.wall((6.6, 30.4), (-6.6, 30.4))
    windowed(m, w, [2.2, 6.6, 11], seed=7)

    # The four broad stacks above the portico roof.
    for s in (-1, 1):
        m.box(s * 10.5, -27.6, EAVE, 7.6, 2.6, 8.4, PALE, top=PATH, bottom=False)
        for dx in (-2.7, 2.7):
            m.box(s * 10.5 + dx, -27.4, ROOF, 2.0, 2.4, 1.25, PALE, bottom=False)
            m.box(s * 10.5 + dx, -27.4, 27.05, 2.4, 2.8, .35, EDGE)
        if m.detail:
            w = m.wall((s * 10.5 - 3.8, -28.9), (s * 10.5 + 3.8, -28.9))
            w.arch(3.8, 21.4, 2.4, 2.9, SHADE, .06, 8)
            w.arch(3.8, 21.4, 2.1, 2.7, PALE, .1, 8)
    if m.detail:
        for s in (-1, 1):
            for yy, h in ((-19, .25), (4, .25), (23, .25)):
                m.box(s * 13.6, yy, ROOF - .12, 7.5, .5, .06, PATH, bottom=False)
            m.box(s * 13.4, 1, ROOF - .12, .5, 50, .05, PATH, bottom=False)
        for px, py, q, d in ((15.4, 28.5, 1.8, 1.2), (12.2, 30.6, 1.5, 1.5), (15.6, 31, 1.3, 1.3),
                             (16.6, 12, .7, 6), (-13.5, 27, 1.6, 1.1), (4.5, -23, 3.4, .8), (-5, -23.4, 2.4, .8)):
            m.box(px, py, ROOF - .1, q, d, .45, "8c8d88", top="cfd3d0", bottom=False)
        for yy in (-31.2, -29.6):
            m.box(16.4, yy + 1.2, EAVE, 2.0, 1.1, 1.3, metal("a9aca8"), bottom=False)


def urn(m, x, y, z, k=1.0):
    if m.detail:
        m.box(x, y, z, .8 * k, .8 * k, .7 * k, PALE, bottom=False)
        m.lathe(x, y, [(.2 * k, z + .7 * k), (.45 * k, z + 1.2 * k), (.3 * k, z + 1.6 * k), (.02, z + 2.3 * k)], EDGE, 6)
    else:
        m.column(x, y, z, .5 * k, 2.3 * k, PALE, 4, .1, cap=False)


def court(m):
    """Low glazed vault over the covered court, and the smaller one behind it."""
    glassy, slab = glass("60736f"), metal("aeaca5")
    z = ROOF - .12
    shape = [(9.3, 0), (9.3, 1.1), (8.5, 2.15), (7.0, 2.8), (5.6, 3.1), (2.0, 3.6)]
    shape = shape + [(-a, b) for a, b in shape[::-1]]
    if not m.detail:
        shape = [(9.3, 0), (9.3, 1.1), (7.0, 2.8), (2.0, 3.6), (-2.0, 3.6), (-7.0, 2.8), (-9.3, 1.1), (-9.3, 0)]
    slabs = {(5.6, 2.0), (-2.0, -5.6), (7.0, 2.0), (-2.0, -7.0)}

    def vault(y0, y1, k, hood, crown, roof, ribs):
        # The hip clips the section, so its top edge stays level across the end.
        ends = [(0, 0), (0, 1.1), (.7, 2.15), (1.7, 2.8), (3.1, 3.6)]
        if not m.detail:
            ends = [(0, 0), (0, 1.1), (1.7, 2.8), (3.1, 3.6)]
        mid = len(ends) - 1
        rows = [(y0 + d, v) for d, v in ends] + [(y1 - d, v) for d, v in ends[::-1]]

        def at(j, i):
            y, top = rows[j]
            px, pz = shape[i]
            return px * k, y, z + min(pz, top) * k

        for j in range(len(rows) - 1):
            for i in range(len(shape) - 1):
                span = (shape[i][0], shape[i + 1][0])
                tint = roof if j == mid and span in slabs else crown if j == mid and abs(span[0]) <= 5.6 else hood
                m.quad(at(j, i), at(j, i + 1), at(j + 1, i + 1), at(j + 1, i), tint)
        if m.detail:
            for r in range(ribs + 1):
                y = rows[mid][0] + (rows[mid + 1][0] - rows[mid][0]) * r / ribs
                line = [at(mid, i) for i in range(len(shape))]
                for a, b in zip(line[1:], line[2:-1]):
                    m.wire((a[0], y, a[2] + .06), (b[0], y, b[2] + .06), .055, "566964")
            for i in range(3, len(shape) - 3):
                a, b = at(mid, i), at(mid + 1, i)
                m.wire((a[0], a[1], a[2] + .06), (b[0], b[1], b[2] + .06), .09, "4c5b58")

    vault(-17.8, 20.4, 1.0, glassy, glassy, slab, 17)
    lead = metal("727a84")
    vault(20.9, 29.6, .86, lead, glass("4a5a64"), glass("4a5a64"), 4)


def dial(m, w, s, z, r, out):
    """Black clock face with gilt marks and hands, without numerals."""
    n = 16 if m.detail else 8
    m_disc(w, s, z, r * 1.2, PALE, out, n)
    m_disc(w, s, z, r, "23282d", out + .06, n)

    def hand(angle, a, b, t, depth):
        u, v = sin(angle), cos(angle)
        p = [(a, -t), (b, -t), (b, t), (a, t)]
        m.quad(*[w.pt(s + d * u - e * v, z + d * v + e * u, depth) for d, e in p][::-1], washed("eabf55"))
    if m.detail:
        for i in range(12):
            hand(tau * i / 12, r * .74, r * .94, .05, out + .11)
    hand(tau * 10.15 / 12, -.15, r * .52, .085, out + .15)
    hand(tau * 9 / 60, -.2, r * .82, .06, out + .18)


def ringed(m, y, z, w, d, h, tint, top=None):
    m.box(0, y, z, w, d, h, tint, top=top)


def tower(m):
    y = 41.0
    flood = lit_stone("ded3bd")
    # Statue stage.
    ringed(m, y, EAVE, 6.4, 6.4, 10.0, flood, False)
    for j, w in enumerate(m.walls(rectangle(0, y, 6.4, 6.4))):
        for s in (.65, 5.75):
            post(w, s, EAVE, 1.1, .35, 10.0, PALE)
        k = 8 if m.detail else 4
        if m.detail:
            w.arch(3.2, 20.0, 2.9, 6.6, EDGE, .08, k)
        w.arch(3.2, 20.3, 2.3, 5.9, DEEP if j == 2 else PANE, .16, k)
        if j != 2 and m.detail:
            for i in range(6):
                w.panel(3.2, 20.7 + i * .72, 2.2, .12, SHADE, .22)
        if j == 2:
            # Gresham, a plain standing figure.
            px, py = w.xy(3.2, .42)
            m.box(px, py, 19.9, 1.7, 1.0, .75, EDGE)
            person(m, px, py, 20.65, .6, 3.6, 6)
    ringed(m, y, 27.4, 7.2, 7.2, .5, PALE)
    ringed(m, y, 27.9, 8.0, 8.0, .55, EDGE)

    # Clock stage with a scroll and urn at each corner.
    ringed(m, y, 28.45, 5.5, 5.5, 5.0, flood, False)
    for w in m.walls(rectangle(0, y, 5.5, 5.5)):
        dial(m, w, 2.75, 31.0, 1.42, .1)
        m.light(*w.xy(2.75, 1.6), 29.2, 6, "ffdcae")
    for a in (1, 3, 5, 7):
        x1, y1 = cos(a * pi / 4), sin(a * pi / 4)
        m.box(4.3 * x1, y + 4.3 * y1, 28.45, 1.1, 1.1, 1.9, PALE, a * pi / 4, bottom=False)
        if m.detail:
            m.box(3.95 * x1, y + 3.95 * y1, 30.35, .8, .8, 1.5, EDGE, a * pi / 4, bottom=False)
            m.column(4.3 * x1, y + 4.3 * y1, 30.35, .3, .9, EDGE, 6, .06)
    ringed(m, y, 33.45, 6.1, 6.1, .5, EDGE)

    # Open belfry. Paired columns stand on the diagonals.
    ringed(m, y, 33.95, 5.3, 5.3, .75, PALE)
    core = [(cos(pi / 8 + i * pi / 4) * 2.3, y + sin(pi / 8 + i * pi / 4) * 2.3) for i in range(8)]
    m.sides(core, 34.7, core, 40.8, flood)
    for i, w in enumerate(m.walls(core)):
        if i % 2:
            w.arch(w.length / 2, 35.1, 1.15, 5.0, "393b3b", .08, 6 if m.detail else 3)
    for a in (1, 3, 5, 7):
        for d in (-.27, .27):
            b = a * pi / 4 + d
            px, py = 2.85 * cos(b), y + 2.85 * sin(b)
            m.column(px, py, 34.7, .36, 5.5, SHAFT, 8 if m.detail else 4, .31, False)
            m.column(px, py, 40.2, .32, .6, EDGE, 6 if m.detail else 4, .5, False)
    for r, z, h, tint in ((3.35, 40.8, .7, PALE), (3.9, 41.5, .5, EDGE)):
        m.column(0, y, z, r, h, tint, 8, phase=pi / 8)
        m.cap([(a, b) for a, b in reversed([(r * cos(pi / 8 + i * pi / 4), y + r * sin(pi / 8 + i * pi / 4))
                                             for i in range(8)])], z, SHADE)
    # Drum, consoles and dome.
    n = 16 if m.detail else 8
    m.lathe(0, y, [(2.05, 42.0), (1.9, 42.3), (1.9, 44.3), (2.2, 44.4), (2.6, 44.75), (2.6, 45.1), (2.1, 45.2)], flood, n)
    for i in range(8):
        a = i * pi / 4 + pi / 8
        if m.detail:
            m.box(2.35 * cos(a), y + 2.35 * sin(a), 42, 1.0, .42, 1.3, EDGE, a, bottom=False)
            m.box(2.1 * cos(a), y + 2.1 * sin(a), 43.3, .55, .36, .95, EDGE, a, bottom=False)
    if m.detail:
        for a in range(4):
            px, py = cos(a * pi / 2), sin(a * pi / 2)
            m.box(1.75 * px, y + 1.75 * py, 42.6, .5, .8, 1.3, "393b3b", a * pi / 2, bottom=False)
    m.dome(0, y, 45.2, 2.1, 2.75, flood, n, 6 if m.detail else 3)
    m.lathe(0, y, [(.75, 47.75), (.55, 48.1), (.28, 48.7), (.13, 50.2), (.09, 52.4)], COPPER, 8 if m.detail else 4)
    m.ellipsoid(0, y, 51.0, .27, .27, .27, GILT, 6, 4)
    grasshopper(m, y)

    # The two flanking turrets and the carved parapet between them.
    for s in (-1, 1):
        m.box(s * 7.6, 43.7, EAVE, 1.9, 1.7, 4.2, PALE, bottom=False)
        m.box(s * 7.6, 43.7, 21.6, 2.3, 2.1, .4, EDGE)
        urn(m, s * 7.6, 43.7, 22.0, 1.15)
        # The sweeping console from turret to shaft.
        path = [(6.65, 17.4), (6.65, 19.6), (5.4, 20.1), (4.3, 21.3), (3.2, 23.4), (3.2, 17.4)]
        front = [(s * a, 43.7, b) for a, b in path]
        back = [(s * a, 42.7, b) for a, b in path]
        for i in range(1, 5):
            f, g = (front[0], front[i], front[i + 1]), (back[0], back[i], back[i + 1])
            m.tri(*(f if s < 0 else f[::-1]), PALE)
            m.tri(*(g if s > 0 else g[::-1]), PALE)
            if i < 4:
                q = (front[i], front[i + 1], back[i + 1], back[i])
                m.quad(*(q if s < 0 else q[::-1])[::-1], EDGE)
    w = m.wall((7.6, 44.8), (-7.6, 44.8))
    m.box(0, 44.55, EAVE, 13.6, .9, 2.3, PALE, bottom=False)
    if m.detail:
        for s in (2.9, 7.6, 12.3):
            w.panel(s, 17.8, 3.1, 1.6, SHADE, .24)
            m_disc(w, s, 18.6, .62, EDGE, .32, 10)


def grasshopper(m, y):
    """The gilded vane, set along the length of the building."""
    z = 53.25
    m.beam((0, y - 1.35, z + .1), (0, y + .95, z), .13, GILT, 5 if m.detail else 3, .24)
    m.beam((0, y + .95, z), (0, y + 1.45, z + .2), .24, GILT, 5 if m.detail else 3, .08)
    for s in (-1, 1):
        m.wire((s * .1, y - .1, z), (s * .16, y - .75, 53.95), .06, GILT)
        m.wire((s * .16, y - .75, 53.95), (s * .1, y - 1.35, z - .3), .06, GILT)
        m.wire((s * .06, y + 1.4, z + .2), (s * .2, y + 1.95, z + .45), .035, GILT)
    m.wire((0, y, 52.3), (0, y, z), .06, GILT)


def build(m):
    ring, kind = outline()
    walls(m, ring, kind)
    cornice(m, ring)
    balustrade(m, ring, kind)
    attic(m)
    court(m)
    portico(m)
    tower(m)
    for x, y in ((21.6, -14), (24.6, 10), (-21.6, -14), (-24.6, 10), (12, 45.6), (-12, 45.6)):
        m.light(x, y, 3.2, 6, "ffcf96")
