"""Stuccoed corner house at Fifth Avenue and East 27th, home of the Museum of Sex."""
from art import ashlar, glass, metal, warm, window

W, D, TOP = 30.53, 9.16, 19.26
PLACE = dict(name="Museum of Sex · 233 Fifth Avenue", at=[-73.987359, 40.744045],
             angle=-29.4, group="attraction", view=[-3, -1, 9.5, 20.35, 62, 72],
             detail=62, replace=[[0, 0, 24, 6]])

STUCCO = "a3938c"
SILL = "85756f"
GREEN = ashlar("55705f")
DEEP = ashlar("475f53")
JOINT = "35473e"
GRANITE = ashlar("a39a91")
COURSE = "8d6257"
IRON = metal("34373a")
CORNICE = metal("4a4a4b")
FRAME = metal("b4b7b4")
PANE = glass("3f4c54")
SHOW = glass("3a474d")
SHOP = warm("d8a765")
LIT = window("b9ab8c")

BASE = 7.55
EAVE = 17.75
# Sill and head of the third, fourth and fifth storeys. Windows shorten upward.
STOREYS = [(8.55, 10.95), (12.05, 14.0), (15.2, 16.75)]
FIFTH = [1.55, 4.55, 7.55]
# One bay stands apart at the corner, then eight run evenly along East 27th.
STREET = [2.4] + [6.8 + 2.95 * i for i in range(8)]
OCCUPIED = {("s", 0, 1), ("s", 1, 3), ("s", 1, 7), ("s", 2, 2), ("s", 2, 5), ("w", 1, 2), ("w", 2, 0)}


def rect(m, w, s0, s1, z0, z1, paint, out=0.):
    if s1 - s0 > .005 and z1 - z0 > .005:
        w.panel((s0 + s1) / 2, z0, s1 - s0, z1 - z0, paint, out)


def opening(m, w, s0, s1, z0, z1, wall, pane, out, depth):
    """Four reveals and a recessed pane."""
    a, b = out, out - depth
    p = w.pt
    m.quad(p(s0, z0, a), p(s1, z0, a), p(s1, z0, b), p(s0, z0, b), wall)
    m.quad(p(s0, z1, b), p(s1, z1, b), p(s1, z1, a), p(s0, z1, a), wall)
    m.quad(p(s0, z0, a), p(s0, z0, b), p(s0, z1, b), p(s0, z1, a), wall)
    m.quad(p(s1, z0, b), p(s1, z0, a), p(s1, z1, a), p(s1, z1, b), wall)
    rect(m, w, s0, s1, z0, z1, pane, b)


def band(m, w, s0, s1, z0, z1, holes, wall, out=0., depth=.22):
    """A strip of wall with real openings, listed left to right."""
    at = s0
    for a, b, lo, hi, pane in holes:
        rect(m, w, at, a, z0, z1, wall, out)
        rect(m, w, a, b, z0, lo, wall, out)
        rect(m, w, a, b, hi, z1, wall, out)
        opening(m, w, a, b, lo, hi, wall, pane, out, depth)
        at = b
    rect(m, w, at, s1, z0, z1, wall, out)


def upper(m, w, key, bays):
    cuts = [BASE, 11.5, 14.6, EAVE]
    for floor, (lo, hi) in enumerate(STOREYS):
        holes = [(s - .52, s + .52, lo, hi, LIT if (key, floor, i) in OCCUPIED else PANE)
                 for i, s in enumerate(bays)]
        band(m, w, 0, w.length, cuts[floor], cuts[floor + 1], holes, STUCCO)
        if m.detail:
            for s in bays:
                w.box(s, lo - .17, 1.34, .3, .17, SILL, .1)
                rect(m, w, s - .52, s + .52, (lo + hi) / 2 - .04, (lo + hi) / 2 + .04, FRAME, -.18)
                for e in (-.49, .49):
                    rect(m, w, s + e - .03, s + e + .03, lo, hi, FRAME, -.18)


def framed(m, w, s0, s1, z0, z1, out):
    """A slim pale metal surround on a show window."""
    if m.detail:
        for a, b, lo, hi in [(s0 - .07, s1 + .07, z0 - .07, z0), (s0 - .07, s1 + .07, z1, z1 + .07),
                             (s0 - .07, s0, z0, z1), (s1, s1 + .07, z0, z1)]:
            rect(m, w, a, b, lo, hi, FRAME, out + .025)


def joints(m, w, spans, out):
    """Bed joints stop at openings."""
    if m.detail:
        for z, runs in spans:
            for a, b in runs:
                rect(m, w, a, b, z, z + .045, JOINT, out + .015)


def base(m, west, south):
    # The second storey facing stands a little proud of the shop piers.
    lower, face = .04, .16
    L = west.length
    band(m, west, 0, L + lower, 0, 3.55, [(1.2, 7.35, .12, 3.4, SHOP)], DEEP, lower, .5)
    band(m, west, 0, L + face, 3.55, BASE, [(1.0, 7.3, 4.45, 7.05, SHOW)], GREEN, face, .4)
    framed(m, west, 1.0, 7.3, 4.45, 7.05, face)
    # Dark metal entrance between the two shop windows.
    for s, wide in ((3.05, .22), (5.25, .22)):
        west.box(s, .1, wide, .3, 3.3, IRON, -.25)
    rect(m, west, 3.16, 5.14, .12, 2.85, glass("4b4a45"), -.36)
    if m.detail:
        for s in (3.2, 4.15, 5.1):
            rect(m, west, s - .06, s + .06, .12, 2.85, IRON, -.32)
        rect(m, west, 3.16, 5.14, 2.8, 2.95, IRON, -.32)
        rect(m, west, 1.2, 7.35, .12, .4, IRON, -.33)

    E = 26.3
    shops = [(2.2, 7.1, .85, 3.4, SHOP), (8.7, 11.5, .85, 3.3, SHOP),
             (14.0, 15.1, .1, 2.35, IRON), (17.0, 19.2, 1.0, 2.35, SHOW),
             (21.6, 23.8, 1.0, 2.35, SHOW)]
    band(m, south, -lower, E, 0, 3.55, shops, DEEP, lower, .3)
    shows = [(2.2, 7.1, 4.45, 7.05, SHOW), (8.7, 11.5, 4.45, 7.05, SHOW)]
    shows += [(s - .55, s + .55, 4.65, 6.65, PANE) for s in (14.4, 17.3, 20.4, 23.4)]
    band(m, south, -face, E, 3.55, BASE, shows, GREEN, face, .3)
    for a, b, lo, hi, _ in shows[:2]:
        framed(m, south, a, b, lo, hi, face)
    # Undersides where the upper facing oversails.
    for w, a, b in ((west, 0, L + face), (south, -face, E)):
        p = w.pt
        m.quad(p(a, 3.55, 0), p(b, 3.55, 0), p(b, 3.55, face), p(a, 3.55, face), JOINT)
    # Pointed relief above the side door.
    m.tri(south.pt(13.85, 2.5, .09), south.pt(15.25, 2.5, .09), south.pt(14.55, 3.35, .09), IRON)
    # Paler stone at the office entrance.
    band(m, south, E, W, 0, BASE, [(27.2, 29.6, .1, 2.6, IRON)], GRANITE, .1, .7)
    rect(m, south, 27.85, 28.95, 4.65, 6.65, PANE, .125)

    joints(m, west, [(z, [(0, .92), (7.38, L)]) for z in (4.75, 5.35, 5.95, 6.55)] +
           [(4.15, [(0, L)]), (7.15, [(0, L)])], face)
    joints(m, west, [(z, [(0, 1.18), (7.37, L)]) for z in (.6, 1.2, 1.8, 2.4, 3.0)], lower)
    plain = [(0, 2.12), (7.18, 8.62), (11.58, 13.83), (14.97, 16.73), (17.87, 19.83), (20.97, 22.83), (23.97, E)]
    joints(m, south, [(z, plain) for z in (4.75, 5.35, 5.95, 6.55)] +
           [(4.15, [(0, E)]), (7.15, [(0, E)])], face)
    joints(m, south, [(z, [(0, 2.18), (7.12, 8.68), (11.52, 13.6), (15.4, 16.98), (19.22, 21.58), (23.82, E)])
                      for z in (.6, 1.2, 1.8, 2.4, 3.0)], lower)
    # Rounded red course caps the facing on both streets.
    t = .3
    m.box(0 - t / 2, -D / 2 - t / 2, BASE - .1, W + t, t, .24, COURSE)
    m.box(-W / 2 - t / 2, 0, BASE - .1, t, D, .24, COURSE)


def cornice(m, west, south):
    # Stepped profile wraps the corner and ends at each party line.
    for z, h, d in ((EAVE, .28, .14), (EAVE + .28, .57, .22), (EAVE + .85, .3, .78), (EAVE + 1.15, .36, .98)):
        m.box(-d / 2, -D / 2 - d / 2, z, W + d, d, h, CORNICE)
        m.box(-W / 2 - d / 2, 0, z, d, D, h, CORNICE)
    if m.detail:
        for w, n in ((west, 13), (south, 43)):
            for i in range(n):
                s = (i + .5) * w.length / n
                w.box(s, EAVE + .36, .2, .46, .49, metal("3b3b3d"), .43)


def escape(m, w):
    """Dark balconies over the middle bays, with a long one at the fourth floor."""
    runs = [(4.35, 19.3, 24.6), (8.2, 14.5, 20.2), (11.75, 14.5, 29.3), (14.9, 14.5, 20.2)]
    for z, a, b in runs:
        inner = .16 if z < BASE else .02
        w.box((a + b) / 2, z, b - a, 1.0, .07, IRON, inner + .5)
        if not m.detail:
            continue
        o = inner + 1.0
        for h in (.5, .95):
            m.rail([w.pt(a, z + h, inner), w.pt(a, z + h, o), w.pt(b, z + h, o), w.pt(b, z + h, inner)], .025, IRON, 3)
        count = round((b - a) / .42)
        for i in range(count + 1):
            s = a + (b - a) * i / count
            m.beam(w.pt(s, z, o), w.pt(s, z + .95, o), .014, IRON, 3)
        for i in range(round((b - a) / 2.6) + 1):
            s = a + .15 + (b - a - .3) * i / round((b - a) / 2.6)
            m.beam(w.pt(s, z - .75, inner), w.pt(s, z, o), .03, IRON, 3)
    if m.detail:
        for z0, z1, s0, s1 in ((4.42, 8.2, 22.4, 19.6), (8.27, 11.75, 16.2, 19.2), (11.82, 14.9, 19.2, 16.2)):
            for out in (.45, .95):
                m.beam(w.pt(s0, z0, out), w.pt(s1, z1, out), .035, IRON, 4)
            for i in range(1, 12):
                t = i / 12
                s, z = s0 + (s1 - s0) * t, z0 + (z1 - z0) * t
                m.beam(w.pt(s, z, .45), w.pt(s, z, .95), .022, IRON, 3)


def roof(m):
    z = TOP - .16
    x, y = W / 2, D / 2
    # Very shallow crickets drain a nearly flat membrane.
    hips = [(-x, -y, z - .14), (x, -y, z - .14), (x, y, z), (-x, y, z)]
    a, b = (-8.5, 2.7, z + .05), (5.5, 2.7, z + .05)
    for p, q, r, paint in [(hips[0], b, a, "8e9192"), (hips[0], hips[1], b, "8e9192"),
                           (hips[1], hips[2], b, "989a99"), (hips[2], hips[3], b, "a3a4a1"),
                           (hips[3], a, b, "a3a4a1"), (hips[3], hips[0], a, "9b9d9c")]:
        m.tri(p, q, r, paint)
    # Cooling units stand towards the rear.
    for u, v, w, d, h in ((10.0, .1, 1.7, 2.5, 1.25), (12.9, .3, 2.0, 2.2, 1.45)):
        m.box(u, v, z - .1, w, d, h, metal("a9afb0"), top="8b9293")
        if m.detail:
            m.column(u, v, z - .1 + h, .55, .14, IRON, 10)
            m.box(u, v - d / 2 - .02, z + .2, w * .78, .04, h * .55, metal("626a6d"))
    if m.detail:
        for u, v in ((-3.2, 3.1), (3.6, 1.4), (7.4, 3.3)):
            m.column(u, v, z - .1, .11, .7, metal("77797a"), 6)
        path = [(-x + .25, y - .3), (-x + .25, -y + .25), (x - .3, -y + .25)]
        for h in (.5, .95):
            m.rail([(*p, TOP + h) for p in path], .02, IRON, 3)
        for p, q, n in ((path[0], path[1], 5), (path[1], path[2], 17)):
            for i in range(n + 1):
                u, v = p[0] + (q[0] - p[0]) * i / n, p[1] + (q[1] - p[1]) * i / n
                m.beam((u, v, TOP - .2), (u, v, TOP + .95), .022, IRON, 3)


def build(m):
    x, y = W / 2, D / 2
    west = m.wall((-x, y), (-x, -y))
    south = m.wall((-x, -y), (x, -y))
    upper(m, west, "w", FIFTH)
    upper(m, south, "s", STREET)
    base(m, west, south)
    cornice(m, west, south)
    for w in (west, south):
        rect(m, w, 0, w.length, EAVE, TOP - .1, STUCCO)
    # Blank party walls.
    for a, b in (((x, -y), (x, y)), ((x, y), (-x, y))):
        w = m.wall(a, b)
        rect(m, w, 0, w.length, 0, TOP - .1, "94857d")
    escape(m, south)
    roof(m)
    # Shop light on the pavement.
    m.light(-x - 1.6, 0, .3, 5.5, "ffc788")
    m.light(-x + 4.6, -y - 1.5, .3, 5, "ffc788")
