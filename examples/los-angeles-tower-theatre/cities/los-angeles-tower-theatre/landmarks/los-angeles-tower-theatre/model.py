"""Tower Theatre, 1927, at South Broadway and West 8th Street.

Negative Y faces Broadway and negative X faces 8th Street. The clock tower
stands on that corner. Walls, roofs and heights follow the 2023 federal lidar.
All signs are blank.
"""
from math import cos, pi, sin

from art import (ashlar, circle, glass, metal, rectangle, warm, washed)

PLACE = dict(
    name="Tower Theatre",
    at=[-118.25451165, 34.04345577],
    angle=-127.8,
    group="attraction",
    view=[-2, -8, 13, 19.35, 46, 150],
    detail=60,
    replace=[[[-7.6, -22.7], [7.6, -22.7], [7.6, 22.7], [-7.6, 22.7]]],
    lot=dict(ground=[[-8.6, -23.7], [7.7, -23.7], [7.7, 22.8], [-8.6, 22.8]], surface="plaza"),
)

STONE = ashlar("e9dfca")
TRIM = "efe6d3"
CREAM = "dfd3bb"
SHADE = "c3b59b"
GREY = "a99b85"
GOLD = metal("bd7f3c")
BRONZE = metal("4b3a2e")
BLANK = "1d1b1e"
IRON = metal("34312f")
SLOT = glass("2b2f36")
PANE = glass("39434b")
ROOM = warm("4a4c4a")
STAINED = warm("6b5540")
DECK = "b9b7b0"
UNIT = metal("b4b8b8")
PARTY = "c6bba8"

W, E, S, N = -7.6, 7.7, -22.7, 22.7
CANOPY = 4.25
LEDGE = 15.5                      # top of the colonnade
SCREEN = 20.0                     # top of the set-back screen walls
TX, TY = -4.6, -19.68             # tower axis


def body(m):
    m.box((W + E) / 2, 0, 0, E - W, N - S, 14.1, STONE, top=DECK, bottom=False)
    # Colonnade storey, forward of the screens on both streets.
    m.box((W - 6.2) / 2, 3.05, 14.1, 1.4, 39.3, LEDGE - 14.1, STONE, top=TRIM, bottom=False)
    m.box(3.0, -22.2, 14.1, 9.4, 1.0, LEDGE - 14.1, STONE, top=TRIM, bottom=False)
    m.box(-5.85, 3.05, 14.1, .7, 39.3, SCREEN - 14.1, STONE, top=TRIM, bottom=False)
    m.box(3.0, -21.35, 14.1, 9.4, .7, SCREEN - 14.1, STONE, top=TRIM, bottom=False)
    m.box(-4.15, 22.35, 14.1, 2.7, .7, SCREEN - 14.1, STONE, top=TRIM, bottom=False)
    m.box(2.45, 22.5, 14.1, 10.5, .4, 1.4, PARTY, top=TRIM, bottom=False)


def roof(m):
    """Flat top with sloping flanks and a sloping rear, behind the screens."""
    a, b, c, d = -5.5, -3.65, 4.15, E
    f, k, r, z = -21.0, 14.8, 20.5, 17.9
    m.quad((b, f, z), (c, f, z), (c, k, z), (b, k, z), DECK)
    m.quad((a, f, 15.9), (b, f, z), (b, k, z), (a, k, 15.9), DECK)
    m.quad((c, f, z), (d, f, 14.7), (d, k, 14.7), (c, k, z), DECK)
    m.quad((b, k, z), (c, k, z), (c, r, 14.12), (b, r, 14.12), DECK)
    m.quad((a, k, 15.9), (b, k, z), (b, r, 14.12), (a, r, 14.12), DECK)
    m.quad((c, k, z), (d, k, 14.7), (d, r, 14.12), (c, r, 14.12), DECK)
    m.box(6.0, -15.6, 14.7, 3.4, 10.6, 4.15, PARTY, top="c9c7c1", bottom=False)
    # Mechanical units on the flat roof.
    for x, y, w, d, h in ((.1, -8.45, 4.7, 3.3, 2.9), (1.6, -13.0, 2.2, 5.6, 2.35),
                          (.2, 8.0, 4.6, 3.0, 2.6), (.3, 13.0, 5.2, 3.0, 2.45)):
        m.box(x, y, 17.95, w, d, h, UNIT, top="cfd1cf", bottom=False)
        if m.detail:
            for i in (-1, 1):
                m.column(x + i * w * .23, y, 17.95 + h, min(w, d) * .2, .12, IRON, 10)
    m.box(1.0, 3.0, 17.9, 1.4, 5.0, 1.0, UNIT, bottom=False)
    m.box(1.0, 11.0, 17.95, 1.0, 1.6, 1.2, UNIT, bottom=False)
    if m.detail:
        for x in (b, c):
            y0 = -14.5 if x < 0 else -10
            for h in (.6, 1.2):
                m.beam((x, y0, z + h), (x, k, z + h), .03, UNIT, 4)
            for i in range(10):
                y = y0 + (k - y0) * i / 9
                m.beam((x, y, z), (x, y, z + 1.2), .03, UNIT, 4)


def colonnade(m, w, a, b, n, dark=()):
    """Blind arcade on twisted shafts, below a frieze of dark shields."""
    c, wide = (a + b) / 2, b - a
    w.box(c, 12.25, wide, .5, .16, TRIM)
    w.box(c, 12.78, wide, .7, .16, TRIM)
    w.box(c, LEDGE - .1, wide, .5, .25, TRIM)
    step = wide / n
    if not m.detail:
        w.panel(c, 12.41, wide, .37, GREY, .05)
        w.panel(c, 12.94, wide, 1.6, CREAM, .05)
        for i in range(0, n, 2):
            w.panel(a + (i + .5) * step, 13.0, step, 1.45, SHADE, .1)
        w.panel(c, 14.85, wide, .3, "6b645c", .06)
        return
    for i in range(n + 1):
        s = min(max(a + i * step, a + .06), b - .06)
        w.box(s, 12.94, .13, .3, 1.35, TRIM, top=False)
        w.box(s, 14.62, .17, .36, .8, TRIM, top=False)
        w.box(s, 12.41, .16, .36, .37, TRIM, top=False)
    for i in range(n):
        s = a + (i + .5) * step
        w.arch(s, 12.94, step - .14, 1.6, SLOT if i in dark else SHADE, .06, 5)
        w.panel(s, 14.83, step * .5, .4, BLANK, .09)
        w.panel(s, 12.47, step * .5, .25, GREY, .06)


def screens(m, side, front):
    """Framed upper walls. The five 8th Street billboards stay blank."""
    n = 5
    for i in range(n):
        s = .7 + 37.8 * (i + .5) / n
        w = 37.8 / n
        side.panel(s, 16.35, w - .75, 2.85, "77827f", .06)
        side.box(s - w / 2 + .1, LEDGE, .55, .22, 4.1, TRIM)
        if m.detail:
            for z in (16.2, 19.15):
                side.box(s, z, w - .5, .16, .17, CREAM)
    side.box(38.4, LEDGE, .55, .22, 4.1, TRIM)
    side.box(19.65, 19.45, 39.3, .34, .32, TRIM)
    front.box(4.7, 19.45, 9.4, .34, .32, TRIM)
    for s in (.65, 9.0):
        front.box(s, LEDGE, .55, .22, 3.95, TRIM)
    if m.detail:
        front.box(4.8, 19.15, 7.9, .16, .17, CREAM)
        for w, n in ((side, 32), (front, 8)):
            for i in range(n):
                w.box((i + .5) * w.length / n, SCREEN, .42, .3, .2, TRIM, out=-.2)


def opening(m, w, s, size=1., lit=False, pediment=False):
    """Tall framed window with a hood, sill and gilded shell."""
    wide = .95 * size
    w.panel(s, 6.35, wide + .75, 2.95 * size, GREY, .06)
    w.panel(s, 6.6, wide, 2.35 * size, ROOM if lit else PANE, .11)
    top = 6.35 + 2.95 * size
    w.box(s, top, wide + 1.1, .55, .2, GREY)
    w.box(s, 6.0, wide + 1.1, .7, .35, GREY)
    half, peak = (wide + 1.1) / 2, .75 if pediment else .5
    m.tri(w.pt(s - half, top + .2, .24), w.pt(s + half, top + .2, .24), w.pt(s, top + .2 + peak, .24), GREY)
    if m.detail:
        w.box(s, 5.55, wide + .5, .4, .45, GREY)
        for e in (-1, 1):
            w.box(s + e * (wide / 2 + .2), 6.35, .2, .26, 2.95 * size, CREAM, top=False)
            m.beam(w.pt(s + e * half, top + .24, .2), w.pt(s, top + .24 + peak, .2), .07, CREAM, 4)
        w.panel(s, 7.7, wide, .05, GREY, .13)
        x, y = w.xy(s, .3)
        m.column(x, y, 6.35, .2, .25, GOLD, 8)
        m.dome(x, y, 6.6, .32, .42, GOLD, 8, 3)


def street_windows(m, w):
    """8th Street: 1, 3, three tall arches, 3, then 1. S grows toward Broadway."""
    def at(y):
        return N - y
    opening(m, w, at(-19.6), 1.15, pediment=True)
    for i, y in enumerate((-14.3, -10.8, -7.3)):
        opening(m, w, at(y), lit=i == 1)
    for i, y in enumerate((-2.9, 0, 2.9)):
        s = at(y)
        w.arch(s, 6.3, 2.15, 4.35, GREY, .06, 12 if m.detail else 6)
        w.arch(s, 6.55, 1.45, 3.75, ROOM if i == 2 else PANE, .11, 10 if m.detail else 6)
        w.box(s, 5.85, 2.4, .7, .45, GREY)
        if m.detail:
            for e in (-.9, .9):
                x, y0 = w.xy(s + e, .16)
                m.column(x, y0, 6.3, .11, 3.2, CREAM, 6)
            for k in (-.36, 0, .36):
                w.panel(s + k, 6.55, .06, 3.3, GOLD, .14)
            for k in range(4):
                w.panel(s, 7.25 + k * .65, 1.45, .06, GOLD, .15)
            x, y0 = w.xy(s, .3)
            m.dome(x, y0, 6.3, .34, .6, GOLD, 8, 3)
    for i, y in enumerate((7.3, 10.8, 14.3)):
        opening(m, w, at(y), lit=i == 0)
    opening(m, w, at(18.6), pediment=True)


def storefronts(m, w):
    """Glazed bays under the 8th Street canopy, with lattice panels between."""
    for i in range(5):
        s = N + 11.5 - i * 6.0
        w.panel(s, .25, 4.4, 3.0, BRONZE, .04)
        for k in range(3):
            w.panel(s + (k - 1) * 1.42, .4, 1.32, 2.65, ROOM if (i + k) % 3 else PANE, .08)
    for s in (2.6, 7.0):
        w.panel(s, .5, 2.6, 2.6, "a2927a", .04)
    w.box(N, 0, N * 2, .16, .3, GREY)


def broadway(m, w):
    """W runs from the 8th Street corner. Its middle lies near s 7.8."""
    c = 7.8
    n = 20 if m.detail else 10
    w.arch(c, 4.7, 7.1, 5.2, GREY, .08, n)
    w.arch(c, 4.7, 6.3, 4.8, CREAM, .13, n)
    w.arch(c, 4.7, 5.6, 4.45, STAINED, .18, n)
    for e in (-1.05, 1.05):
        w.panel(c + e, 4.7, .16, 4.15, "9c7b57", .24)
    if m.detail:
        for z in (5.5, 6.3, 7.1, 7.9):
            half = min(2.7, (max(0, 2.75 ** 2 - max(0, z - 6.35) ** 2)) ** .5)
            w.panel(c, z, half * 2, .06, IRON, .22)
        for e in (-2.0, -.35, .35, 2.0):
            w.panel(c + e, 4.7, .05, 3.5 if abs(e) > 1 else 4.3, IRON, .21)
        for i in range(17):                      # roped arch molding
            a = pi * i / 16
            m.beam(w.pt(c + 3.35 * cos(a), 6.35 + 3.35 * sin(a), .13),
                   w.pt(c + 3.35 * cos(a), 6.35 + 3.35 * sin(a), .32), .13, GREY, 5)
    # Entrance and the lattice arches on both sides.
    w.panel(c, .1, 5.3, 2.75, BRONZE, .04)
    for i in range(4):
        w.panel(c + (i - 1.5) * 1.27, .2, 1.17, 2.5, ROOM if i in (1, 2) else PANE, .08)
    for mid in (2.6, 12.9):
        for i in range(3):
            s = mid + (i - 1) * 1.05
            w.arch(s, .5, .92, 2.75, "a2927a", .05, 5)
            if m.detail:
                for k in range(4):
                    for e in (-1, 1):
                        m.beam(w.pt(s - .4 * e, .7 + k * .5, .07), w.pt(s + .4 * e, 1.2 + k * .5, .07), .015, IRON, 3)
    # Niche with a gilded urn, breaking the line of the colonnade.
    w.box(c - .1, 12.1, 3.0, 1.1, .75, TRIM)
    w.box(c - .1, 11.5, 1.5, .6, .6, CREAM)
    w.box(c - .1, 12.85, 2.7, .5, 3.15, TRIM)
    w.arch(c - .1, 12.9, 1.1, 2.75, SHADE, .28, 8)
    w.arch(c - .1, 15.2, 2.9, 1.75, TRIM, .28, 10)
    x, y = w.xy(c - .1, .4)
    if m.detail:
        for e in (-.95, .95):
            w.box(c - .1 + e, 12.85, .55, .9, 2.8, TRIM)
            w.box(c - .1 + e, 15.65, .75, 1.1, .25, CREAM)
        m.lathe(x, y, [(.22, 12.85), (.14, 13.1), (.38, 13.6), (.42, 14.1), (.25, 14.4), (.3, 14.55), (0, 15.1)], GOLD, 10)
        w.panel(c - .1, 15.95, .5, .6, "3f4a78", .33)
    m.column(*w.xy(c - .1, 0), 16.75, .3, .85, TRIM, 6, 0)


def canopies(m):
    """Low bronze canopy on 8th Street and the deeper marquee on Broadway."""
    m.box(-8.62, 0, 3.55, 2.04, 45.4, CANOPY - 3.55, BRONZE)
    m.box(-9.6, 0, CANOPY, .12, 45.4, .4, BRONZE, bottom=False)
    x0, x1, y0 = -8.4, 8.2, -26.4
    m.box((x0 + x1) / 2, (y0 + S) / 2, 2.95, x1 - x0, S - y0, 1.6, BRONZE)
    front = m.wall((x0, y0), (x1, y0))
    west = m.wall((x0, S), (x0, y0))
    east = m.wall((x1, y0), (x1, S))
    for w, s, d in ((front, 2.35, 4.1), (front, 8.3, 7.0), (front, 14.25, 4.1), (west, 1.85, 2.9), (east, 1.85, 2.9)):
        w.panel(s, 3.25, d, 1.0, BLANK, .06)
        if m.detail:
            for z in (3.12, 4.25):
                w.box(s, z, d + .2, .14, .1, metal("7a5b3c"))
    front.box(8.3, 4.55, 4.3, .4, .55, BRONZE, out=-.1)
    front.panel(8.3, 4.62, 3.8, .4, BLANK, .14)
    if m.detail:
        for r, e in ((.5, 0), (.36, -1.4), (.36, 1.4)):
            m.ellipsoid(8.3 + x0 + e, y0 + .1, 5.2 + r * .3, r, .16, r * 1.1, BRONZE, 8, 4)
        for i in range(36):
            u = (i + .5) * (x1 - x0) / 36
            if abs(u - 8.3) > 2.2:
                m.box(x0 + u, y0 + .08, 4.55, .26, .1, .32, BRONZE, bottom=False)
        for i in range(76):
            m.box(-9.6, S + .4 + i * .595, CANOPY + .4, .1, .3, .2, BRONZE, bottom=False)
        for w in (west, east):
            for i in range(8):
                w.box(.25 + i * .47, 4.55, .26, .1, .32, BRONZE, out=-.08)
    else:
        m.box((x0 + x1) / 2, y0 + .08, 4.55, x1 - x0, .1, .26, BRONZE, bottom=False)
    for x in (x0 + .2, x0 + 4.6, x0 + 12.0, x1 - .2):
        m.box(x, y0, 2.9, .4, .3, 2.0, BRONZE)
        m.column(x, y0, 4.9, .28, .85, BRONZE, 6, .03)
    for x, y in ((-3.8, -24.6), (4.0, -24.6), (-8.8, -11), (-8.8, 1), (-8.8, 13)):
        m.light(x, y, 2.6, 4.5, "ffcb8c")


def frustum_faces(z0, h0, z1, h1):
    """Point on one battered tower face. U runs left to right, T upward."""
    def at(k, u, z, out=0):
        t = (z - z0) / (z1 - z0)
        h = h0 + (h1 - h0) * t + out
        c, s = [(1, 0), (0, 1), (-1, 0), (0, -1)][k]
        return (TX + u * c + h * s, TY + u * s - h * c, z)
    return at


def shaft(m, z0, h0, z1, h1, pylon0, pylon1, recess, slots, base, head):
    """Four battered corner pylons around a recessed, slotted core."""
    core0, core1 = h0 - recess, h1 - recess
    m.prism(rectangle(TX, TY, core0 * 2, core0 * 2), z0, z1, STONE, cap=False,
            roof=rectangle(TX, TY, core1 * 2, core1 * 2))
    m.box(TX, TY, z1 - .02, h1 * 2, h1 * 2, .04, TRIM)
    for a in (-1, 1):
        for b in (-1, 1):
            low = rectangle(TX + a * (h0 - pylon0 / 2), TY + b * (h0 - pylon0 / 2), pylon0, pylon0)
            top = rectangle(TX + a * (h1 - pylon1 / 2), TY + b * (h1 - pylon1 / 2), pylon1, pylon1)
            m.prism(low, z0, z1, STONE, cap=False, roof=top)
    at = frustum_faces(z0, core0, z1, core1)
    for k in range(4):
        inner = (h0 - pylon0, h1 - pylon1)
        for i in range(slots):
            def u(z, e):
                t = (z - z0) / (z1 - z0)
                w = 2 * (inner[0] + (inner[1] - inner[0]) * t)
                return w * ((i + .5 + e * .26) / slots - .5)
            p, q = z0 + base, z1 - head
            m.quad(at(k, u(p, -1), p, .04), at(k, u(p, 1), p, .04), at(k, u(q, 1), q, .04), at(k, u(q, -1), q, .04), SLOT)
        def mid(z):
            t = (z - z0) / (z1 - z0)
            return inner[0] + (inner[1] - inner[0]) * t
        # Frieze at the head, inside the pylons.
        p, q = z1 - head + .1, z1
        m.quad(at(k, -mid(p), p, recess * .6), at(k, mid(p), p, recess * .6),
               at(k, mid(q), q, recess * .6), at(k, -mid(q), q, recess * .6), CREAM)
        yield k, at, mid


def urn(m, x, y, z, h, tint):
    m.lathe(x, y, [(r * h, z + t * h) for r, t in
                   (((.14, 0), (.25, .28), (.26, .55), (.13, .72), (.17, .8), (0, 1)) if m.detail
                    else ((.18, 0), (.26, .5), (0, 1)))], tint, 8 if m.detail else 5)


def tower(m):
    m.box(TX, TY, 13.9, 5.95, 5.95, .5, STONE, bottom=False)
    for k, at, mid in shaft(m, 14.4, 2.85, 23.2, 2.25, 1.65, 1.25, .42, 3, .9, 1.0):
        # Gilded rods rise between the slots and past the shoulder.
        for e in (-1 / 6, 1 / 6):
            p, q = at(k, mid(14.7) * 2 * e, 14.7, .22), at(k, mid(22.9) * 2 * e, 23.9, .22)
            m.beam(p, q, .1, GOLD, 6 if m.detail else 4)
            if m.detail:
                m.ellipsoid(q[0], q[1], q[2] + .15, .17, .17, .3, GOLD, 6, 4)
                m.ellipsoid(p[0], p[1], p[2] + .7, .2, .2, .75, GOLD, 6, 4)
    for a in (-1, 1):
        for b in (-1, 1):
            urn(m, TX + a * 1.87, TY + b * 1.87, 23.2, 1.75, TRIM)
    for _ in shaft(m, 23.2, 1.75, 27.0, 1.62, .85, .78, .2, 4, .25, .75):
        pass
    # Clock stage: broad faces with cut corners.
    def cut(h, c):
        return [(TX + x, TY + y) for x, y in ((-h + c, -h), (h - c, -h), (h, -h + c), (h, h - c),
                                               (h - c, h), (-h + c, h), (-h, h - c), (-h, -h + c))]
    m.prism(cut(1.6, .6), 27.0, 29.5, STONE, cap=TRIM)
    for w in m.walls(cut(1.6, .6))[::2]:
        s = w.length / 2
        n = 24 if m.detail else 12
        x, y = w.xy(s, 0)
        ring = [w.pt(s + 1.1 * cos(2 * pi * i / n), 28.3 + 1.1 * sin(2 * pi * i / n), .1) for i in range(n)]
        back = [w.pt(s + 1.1 * cos(2 * pi * i / n), 28.3 + 1.1 * sin(2 * pi * i / n), -.35) for i in range(n)]
        for i in range(n):
            j = (i + 1) % n
            m.tri(w.pt(s, 28.3, .1), ring[i], ring[j], TRIM)
            m.quad(ring[j], ring[i], back[i], back[j], TRIM)
        if m.detail:
            w.clock(s, 28.3, .9, .14)
        else:
            face = [w.pt(s + .9 * cos(2 * pi * i / n), 28.3 + .9 * sin(2 * pi * i / n), .14) for i in range(n)]
            for i in range(n):
                m.tri(w.pt(s, 28.3, .14), face[i], face[(i + 1) % n], washed("fff2d0"))
            for u, v in ((-.4, .24), (.63, .3)):
                m.beam(w.pt(s, 28.3, .2), w.pt(s + u, 28.3 + v, .2), .05, "354052", 3)
    # The rebuilt crown.
    n = 8
    rings = [(1.3, 29.5), (1.22, 30.0), (.95, 30.5), (.62, 31.05), (.4, 31.2), (.34, 31.4), (0, 31.6)]
    m.lathe(TX, TY, [(r * 1.06, z) for r, z in rings], STONE, n)
    if m.detail:
        for x, y in circle(TX, TY, 1.38, 4, pi / 4):
            urn(m, x, y, 29.5, .9, TRIM)


def volutes(m):
    """Banded half columns that carry the screens into the tower."""
    for x, y in ((-1.5, -21.95), (-6.45, -16.35)):
        m.column(x, y, LEDGE, .5, 3.0, STONE, 12 if m.detail else 6)
        for z in (15.7, 16.9):
            m.box(x, y, z, 1.15, 1.15, .6, STONE)
        m.dome(x, y, 18.5, .62, .9, TRIM, 10 if m.detail else 6, 4 if m.detail else 2)


def blade(m):
    """The blank vertical sign, edge-on to Broadway."""
    x, a, b = -7.5, -24.45, -22.8
    m.box(x, (a + b) / 2, 8.5, .42, b - a, 13.4, "2e2724")
    m.box(x, (a + b) / 2, 21.9, .42, (b - a) * .7, .35, "2e2724", bottom=False)
    m.box(x, (a + b) / 2, 22.25, .42, (b - a) * .35, .25, "2e2724", bottom=False)
    for z in (10.0, 13.0, 16.0, 19.0, 21.3):
        inward = -22.4 if z < 14 else TY - 2.1
        m.beam((x, b, z), (-6.9, inward, z), .05, IRON, 4)
    if m.detail:
        for y in (a, b):
            m.box(x, y, 8.45, .5, .08, 13.5, metal("6d5440"))
        m.box(x, (a + b) / 2, 8.4, .5, b - a, .1, metal("6d5440"))
        for k in range(3):
            m.box(-7.45, -22.95 - k * .3, 7.9 - (2 - k) * -.1 - .3, .5, .3, .7 - k * .12, TRIM)


def rear(m):
    w = m.wall((E, N), (W, N))
    w.panel(3.0, 0, 2.6, 3.0, "6b6459", .05)
    w.panel(10.5, 0, 1.2, 2.2, "6b6459", .05)
    if m.detail:
        w.box(3.0, 3.0, 3.0, .24, .2, GREY)
        w.box(E, 13.9, E * 2 - .1, .2, .2, TRIM)


def build(m):
    side = m.wall((W, N), (W, S))
    front = m.wall((W, S), (E, S))
    body(m)
    roof(m)
    colonnade(m, side, .05, 39.2, 60)
    colonnade(m, front, 5.95, 6.4, 1)
    colonnade(m, front, 9.05, 15.2, 10, dark=(1, 2, 4, 5, 7, 8))
    screens(m, m.wall((-6.2, N), (-6.2, -16.6)), m.wall((-1.7, -21.7), (E, -21.7)))
    street_windows(m, side)
    storefronts(m, side)
    broadway(m, front)
    canopies(m)
    tower(m)
    volutes(m)
    blade(m)
    rear(m)
