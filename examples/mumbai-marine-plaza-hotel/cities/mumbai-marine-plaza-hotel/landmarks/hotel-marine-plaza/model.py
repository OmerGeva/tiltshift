"""Hotel Marine Plaza, 29 Marine Drive, Mumbai.

Marine Drive is on the negative Y side and the side street on the negative X
side. The glazed drum stands on the corner between them. Sizes are estimates.
"""
from math import cos, hypot, pi, radians, sin

from art import circle, glass, leaf, metal, pavers, rectangle, warm, washed, water

# Building outline at window level, counterclockwise. The drum closes the ring.
DRUM = (-14.63, -11.63)
RADIUS = 3.0
STREET = [(-13.6, -14.45), (-13.6, -15.0), (-9.6, -15.0), (-9.6, -15.5),
          (17.7, -15.5), (17.7, -9.5), (17.0, -9.5), (17.0, 14.5), (-18.5, 14.5),
          (-18.5, -6.6), (-18.0, -6.6), (-18.0, -10.6), (-17.45, -10.6)]

PLACE = dict(
    name="Hotel Marine Plaza",
    at=[72.823155, 18.9312],
    angle=-114,
    group="attraction",
    view=[-2, -2, 10, 19.6, 62, 142],
    detail=60,
    replace=[[[-14.6, -14.7], [-9.6, -15.5], [17.7, -15.5], [17.7, -9.5], [17, 14.5],
              [-18.5, 14.5], [-18.5, -6.6], [-17.6, -11.6], [-16.7, -13.7]]],
    lot=dict(ground=[[-16, -16.7], [-7.4, -16.7], [-7.4, -19.6], [6.2, -19.6], [6.2, -16.7],
                     [18.8, -16.7], [18.8, 15.6], [-19.7, 15.6], [-19.7, -12.4]],
             surface="plaza"),
)

WHITE = washed("ece8dc")
SHADE = "d8d3c5"
PLAIN = "ece8dc"
STONE = "8f8d86"
PANE = glass("416a8b")
ROOM = warm("4b7494")
FRAME = "263744"
DARK = glass("22313b")
BLUE = "2d6f9d"
DECK = pavers("b3a797")

BASE, SILL = 3.8, 5.1              # white fascia over the ground floor
PITCH, PANE_H = 3.3, 2.0           # five guest floors
FLOORS = [SILL + PITCH * i for i in range(5)]
HEAD = FLOORS[-1] + PANE_H         # 20.3
ROOF, TOP = 21.0, 22.2


def drum(n, r=RADIUS):
    a, b = radians(160), radians(290)
    return [(DRUM[0] + r * cos(a + (b - a) * i / n), DRUM[1] + r * sin(a + (b - a) * i / n))
            for i in range(1, n)]


def grow(ring, d):
    """Move every side of a closed ring outward and join them at the corners."""
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i - 1], ring[(i + 1) % len(ring)]
        u = hypot(p[0] - a[0], p[1] - a[1])
        v = hypot(b[0] - p[0], b[1] - p[1])
        n = ((p[1] - a[1]) / u, (a[0] - p[0]) / u)
        k = ((b[1] - p[1]) / v, (p[0] - b[0]) / v)
        s = d / (1 + n[0] * k[0] + n[1] * k[1])
        out.append((p[0] + s * (n[0] + k[0]), p[1] + s * (n[1] + k[1])))
    return out


def ribbon(m, lower, upper, z, top, tint, inner=None):
    """A wall strip along a path, with a ledge back to the inner path."""
    for (a, b), (c, d) in zip(zip(lower, lower[1:]), zip(upper, upper[1:])):
        m.quad((*a, z), (*b, z), (*d, top), (*c, top), tint)
    if inner:
        for (a, b), (c, d) in zip(zip(upper, upper[1:]), zip(inner, inner[1:])):
            m.quad((*a, top), (*b, top), (*d, top), (*c, top), tint)


def portal(m, w):
    """Tall framed window, four punched rooms and the inverted pyramid."""
    n, mid, face = w.length, w.length / 2, .45
    for s in (.65, n - .65):
        w.box(s, SILL, 1.3, .5, 8.7, WHITE, .2)
    span = n - 2.6
    w.panel(mid, SILL, span, 8.6, PANE, .19)
    for i, k in ((0, 0), (0, 3), (1, 1), (2, 2)):
        w.panel(1.3 + span * (k + .5) / 4, FLOORS[i] + .12, span / 4 - .25, 1.8, ROOM, .22)
    if m.detail:
        for i in range(1, 4):
            w.panel(1.3 + span * i / 4, SILL, .08, 8.6, FRAME, .25)
        for i in range(3):
            for z in ((FLOORS[i] + PANE_H,) if i == 2 else (FLOORS[i] + PANE_H, FLOORS[i] + PITCH)):
                if z < 13.6:
                    w.panel(mid, z, span, .08, FRAME, .26)
    for i in range(3 if m.detail else 1):
        if m.detail:
            w.box(mid, 13.6 + .34 * i, n + .1 + .3 * i, .7 + .3 * i, .34, WHITE, .3)
        else:
            w.box(mid, 13.6, n + .5, 1.1, 1.02, WHITE, .3)
    # The upper wall leaves four real openings.
    z0, z1 = 14.62, 22.0
    half, gap = .95, 1.55
    left, right = mid - gap - half, mid + gap + half
    w.panel(mid, z0, n, z1 - z0, PANE, .18)
    for a, b in ((0, left - half), (left + half, right - half), (right + half, n)):
        w.box((a + b) / 2, z0, b - a, .5, z1 - z0, WHITE, face - .25)
    for s in (left, right):
        for a, b in ((z0, FLOORS[3]), (FLOORS[3] + PANE_H, FLOORS[4]), (HEAD, z1)):
            w.box(s, a, 2 * half, .5, b - a, WHITE, face - .25)
    w.panel(left, FLOORS[4] + .1, 1.7, 1.8, ROOM, .22)
    w.panel(right, FLOORS[3] + .1, 1.7, 1.8, ROOM, .22)
    l, r = w.pt(mid - 1.35, z1, face + .02), w.pt(mid + 1.35, z1, face + .02)
    foot, nose = w.pt(mid, 18.7, face + .02), w.pt(mid, z1 + .35, face + .85)
    m.tri(l, foot, nose, WHITE)
    m.tri(foot, r, nose, WHITE)
    m.tri(l, nose, r, WHITE)
    # A low segmental parapet closes the top.
    k = 8 if m.detail else 4
    arc = [(n * i / k, z1 + .8 * sin(pi * i / k)) for i in range(k + 1)]
    for (a, p), (b, q) in zip(arc, arc[1:]):
        front = [w.pt(a, z1, .2), w.pt(b, z1, .2), w.pt(b, q, .2), w.pt(a, p, .2)]
        back = [w.pt(a, ROOF, -.2), w.pt(b, ROOF, -.2), w.pt(b, q, -.2), w.pt(a, p, -.2)]
        m.quad(*front, WHITE)
        m.quad(*back[::-1], WHITE)
        m.quad(front[3], front[2], back[2], back[3], WHITE)


def rooms(m, a, b, cuts, lights):
    """Dark mullions and a few occupied rooms along one ribbon of windows."""
    w = m.wall(a, b)
    if m.detail:
        for z in FLOORS:
            for s in cuts:
                w.panel(s, z, .08, PANE_H, FRAME, .05)
    stops = [0, *cuts, w.length]
    for floor, bay in lights:
        p, q = stops[bay], stops[bay + 1]
        w.panel((p + q) / 2, FLOORS[floor] + .1, q - p - .16, PANE_H - .2, ROOM, .035)


def awning(m, w, s, width=2.3):
    n = 7 if m.detail else 1
    for i in range(n):
        a, b = s - width / 2 + width * i / n, s - width / 2 + width * (i + 1) / n
        tint = ("f0eee6" if i % 2 else BLUE) if m.detail else "7fa3ba"
        m.quad(w.pt(a, 2.5, .95), w.pt(b, 2.5, .95), w.pt(b, 3.75, -.1), w.pt(a, 3.75, -.1), tint)
        m.quad(w.pt(a, 2.2, .95), w.pt(b, 2.2, .95), w.pt(b, 2.5, .95), w.pt(a, 2.5, .95), tint)
    w.panel(s, .7, width - .3, 1.9, DARK, .04)


def canopy(m):
    x, y = -.6, -17.4
    m.box(x, y, 4.0, 12.2, 3.8, .5, PLAIN)
    m.box(x, y, 4.5, 12.8, 4.2, .6, PLAIN)
    front = m.wall((x - 6.1, -19.3), (x + 6.1, -19.3))
    if m.detail:
        front.row(20, 4.12, .26, .28, "71848f", .3, .02)
        for s in (-5.2, 5.2):
            m.wire((x + s, -19.0, 5.1), (x + s, -15.9, 7.0), .035, FRAME)
        for s in (-4.4, 4.4):
            m.box(x + s, -15.75, 0, .8, .7, 4.0, WHITE)
            m.beam((x + s, -15.9, 2.6), (x + s, -18.4, 4.0), .14, SHADE, 4)
    m.box(x, -15.55, 0, 8.2, .5, 3.9, DARK)
    door = m.wall((x - 4.1, -15.8), (x + 4.1, -15.8))
    door.panel(4.1, .1, 2.2, 2.5, warm("8b7348"), .03)
    if m.detail:
        for s in (1, 2, 3, 5.2, 6.2, 7.2):
            door.panel(s, .1, .07, 3.6, "8d9a9f", .04)
        door.panel(4.1, 2.6, 8.2, .1, "8d9a9f", .05)
    m.light(x, -17.6, 1.6, 3.2, "ffc98c")


def cabana(m):
    """Round roof pavilion with a wide saucer, open toward the pool."""
    x, y = -13.9, -10.9
    n = 28 if m.detail else 14
    m.column(x, y, ROOF, 3.7, .18, "3c4145", n)
    r, z0, z1 = 2.75, ROOF + .18, 23.55
    # The solid half faces the street.
    k = n // 2
    a0, a1 = radians(125), radians(325)
    arc = [a0 + (a1 - a0) * i / k for i in range(k + 1)]
    for a, b in zip(arc, arc[1:]):
        p, q = ((x + r * cos(t), y + r * sin(t)) for t in (a, b))
        m.quad((*p, z0), (*q, z0), (*q, z1), (*p, z1), WHITE)
        p, q = ((x + (r - .2) * cos(t), y + (r - .2) * sin(t)) for t in (a, b))
        m.quad((*q, z0), (*p, z0), (*p, z1), (*q, z1), warm("eadfc6"))
    for a in (-35, 10, 80, 125):
        m.column(x + 2.55 * cos(radians(a)), y + 2.55 * sin(radians(a)), z0, .2, z1 - z0, WHITE,
                 10 if m.detail else 5, cap=False)
    m.lathe(x, y, [(0, z1), (2.8, z1), (2.8, 24.15), (3.75, 24.3), (3.75, 24.5), (4.1, 24.55),
                   (4.1, 24.75), (2.6, 24.85), (2.55, 25.4), (.45, 25.6), (.32, 25.75),
                   (.32, 26.35), (.5, 26.4), (.5, 26.55), (.36, 26.6), (.36, 26.8), (0, 26.8)]
            if m.detail else
            [(0, z1), (2.8, z1), (2.8, 24.2), (4.1, 24.5), (4.1, 24.75), (2.6, 24.85),
             (2.55, 25.4), (.4, 25.6), (.4, 26.8), (0, 26.8)], WHITE, n)
    if m.detail:                      # portholes toward the sea and the side street
        for a in (radians(190), radians(260)):
            c, s = cos(a), sin(a)
            for rad, out, tint in ((.42, r + .02, SHADE), (.32, r + .05, FRAME)):
                ring = [(x + out * c - rad * cos(t) * s, y + out * s + rad * cos(t) * c,
                         22.72 + rad * sin(t)) for t in [2 * pi * i / 14 for i in range(14)]]
                for i in range(1, 13):
                    m.tri(ring[0], ring[i], ring[i + 1], tint)
    m.light(x + 1.5, y + 1.5, 23.2, 5, "ffce8a")


def terrace(m):
    n = 32 if m.detail else 14
    # Raised pool with clear floor panels above the atrium. Shape by eye.
    px, py = -1.5, -2.5
    m.column(px, py, ROOF, 6.3, .75, "c9c2b4", n, cap="8b6670")
    m.cap(circle(px, py, 5.4, n), ROOF + .8, water("3f96a8"))
    m.cap(circle(px + 2.9, py - 3.5, 1.7, n // 2), ROOF + .84, water("73bccb"))
    if m.detail:
        for x, y, w, d in ((-3.4, -1.9, 2.0, 1.4), (-1.1, -1.9, 2.0, 1.4),
                           (-3.4, -.2, 2.0, 1.4), (-1.1, -.2, 2.0, 1.4),
                           (-3.4, 1.5, 2.0, 1.0), (-1.1, 1.5, 2.0, 1.0)):
            m.cap(rectangle(x, y, w, d), ROOF + .84, water("62b7a4"))
        ring = circle(px, py, 6.15, 16)
        m.edge(ring, ROOF + 1.7, .035, metal("a9b0b3"), 3)
        for p in ring:
            m.beam((*p, ROOF + .75), (*p, ROOF + 1.7), .03, metal("a9b0b3"), 3)
        for x in (6.2, 7.8, 10.2, 11.8):
            m.box(x, -11.6, ROOF + .25, .7, 1.8, .14, "e9ebec")
            m.box(x, -12.4, ROOF + .3, .7, .14, .7, BLUE)
    for x, y, w, d in ((9.6, -14.4, 13.5, .9), (-8.4, -13.7, 3.4, .8), (16.2, -3, .8, 10)):
        m.box(x, y, ROOF, w, d, .95, leaf("55733f"), bottom=False)
    # Service rooms and solar heaters toward the back.
    m.box(8, 10, ROOF, 9, 5.6, 2.7, WHITE, top="bdb8aa")
    m.box(-4, 11.2, ROOF, 5, 3.4, 2.2, WHITE, top="bdb8aa")
    if m.detail:
        m.box(8, 7.17, ROOF, 1.1, .08, 2.1, "59646a")
        for x in (5.8, 9.4):
            m.column(x, 10, ROOF + 2.7, 1.0, 1.0, "d9d8d2", 12)
        for x, y in ((13.8, 4.2), (13.8, 6.4)):
            m.box(x, y, ROOF, 1.7, 1.4, 1.2, "a9adab", top="6f7675")
    for y in (6.4, 9.2, 12):
        m.quad((-16.6, y - .9, ROOF + .3), (-9.4, y - .9, ROOF + .3),
               (-9.4, y + .7, ROOF + 1.45), (-16.6, y + .7, ROOF + 1.45), glass("2b3a4c"))
        m.quad((-16.6, y + .72, ROOF), (-9.4, y + .72, ROOF), (-9.4, y + .72, ROOF + 1.45),
               (-16.6, y + .72, ROOF + 1.45), "8d7561")
        m.quad((-9.4, y + .72, ROOF), (-16.6, y + .72, ROOF), (-16.6, y + .72, ROOF + 1.45),
               (-9.4, y + .72, ROOF + 1.45), "8d7561")


def build(m):
    ring = STREET + drum(8 if m.detail else 5)
    k = len(STREET)
    out = grow(ring, .16)

    ground = PLACE["lot"]["ground"]
    m.prism(ground, 0, .08, pavers("a7a49b"))

    # Ground floor, continuous fascia, then glass up to the roof.
    m.prism(grow(ring, -.3), .08, BASE, STONE, cap=False)
    lip = grow(ring, .32)
    m.prism(lip, BASE, SILL, WHITE, bottom=True)
    m.prism(ring, SILL, HEAD, PANE, cap=False)
    for z in FLOORS[:-1]:
        ribbon(m, out[:k], out[:k], z + PANE_H, z + PITCH, WHITE, ring[:k])
    # Upper band, sloping cornice and coping. The drum keeps a plain rim.
    ribbon(m, out[:k], out[:k], HEAD, 21.0, WHITE)
    flare = grow(ring, .55)
    ribbon(m, out[:k], flare[:k], 21.0, 21.75, WHITE, ring[:k])
    ribbon(m, ring[:k], ring[:k], 21.75, TOP, WHITE)
    curve = out[k - 1:] + out[:1]
    ribbon(m, curve, curve, HEAD, TOP, WHITE, ring[k - 1:] + ring[:1])
    inner = grow(ring, -.35)
    m.cap(ring, TOP, WHITE, holes=[inner])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, WHITE)
    m.cap(inner, ROOF, DECK)

    # Curtain wall on the corner.
    if m.detail:
        arc = ring[k - 1:] + ring[:1]
        for a, b in zip(arc, arc[1:]):
            w = m.wall(a, b)
            w.panel(0.04, SILL, .07, HEAD - SILL, FRAME, .04)
            for z in FLOORS:
                w.panel(w.length / 2, z + PANE_H, w.length, .06, FRAME, .045)
                if z < FLOORS[-1]:
                    w.panel(w.length / 2, z + PITCH, w.length, .06, FRAME, .045)

    # Marine Drive.
    rooms(m, (-13.6, -15.0), (-9.6, -15.0), (.7, 3.2), ((0, 1), (3, 1)))
    rooms(m, (-9.6, -15.5), (-5.9, -15.5), (.6, 2.9), ((1, 1), (4, 1)))
    portal(m, m.wall((-5.9, -15.5), (4.7, -15.5)))
    rooms(m, (4.7, -15.5), (17.7, -15.5), (3, 3.9, 4.6, 7.4, 8.3, 9.1, 12.1),
          ((0, 3), (1, 0), (2, 6), (4, 3)))
    rooms(m, (17.7, -15.5), (17.7, -9.5), (.9, 4.8), ((2, 1),))
    # Side street.
    rooms(m, (-18.0, -6.6), (-18.0, -10.6), (.8, 3.3), ((1, 1), (4, 1)))
    rooms(m, (-18.5, -2.9), (-18.5, -6.6), (.8, 3.1), ((2, 1),))
    portal(m, m.wall((-18.5, 6.6), (-18.5, -2.9)))
    rooms(m, (-18.5, 14.5), (-18.5, 6.6), (3.1, 4, 4.8), ((0, 0), (3, 3)))
    # Plainer sides away from the streets, bay spacing estimated.
    for a, b, bays, lights in (((17.0, -9.5), (17.0, 14.5), 6, ((0, 1), (2, 4), (3, 2))),
                               ((17.0, 14.5), (-18.5, 14.5), 9, ((0, 6), (1, 2), (3, 7), (4, 4)))):
        w = m.wall(a, b)
        step = w.length / bays
        for i in range(bays + 1):
            wide = 1.5 if 0 < i < bays else .9
            s = min(max(step * i, .45), w.length - .45)
            w.box(s, SILL, wide, .24, HEAD - SILL, WHITE, .06)
        for floor, bay in lights:
            w.panel(step * (bay + .5), FLOORS[floor] + .1, step - 1.7, PANE_H - .2, ROOM, .035)

    canopy(m)
    front = m.wall((-13.6, -15.2), (17.7, -15.2))
    for s in (6.0, 20.6, 24.9, 29.2):
        awning(m, front, s)
    awning(m, m.wall((-13.6, -14.7), (-9.6, -14.7)), 1.9)
    side = m.wall((-18.2, 14.5), (-18.2, -6.6))
    for s in (3.2, 10.4, 14.2, 18.6):
        awning(m, side, s)
    if m.detail:
        for x, w in ((-11.6, 3.2), (9.2, 4.6), (15.2, 4.6)):
            m.box(x, -16.25, .08, w, .6, .75, leaf("4d6d3a"), bottom=False)
    cabana(m)
    terrace(m)
