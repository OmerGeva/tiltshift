"""BT Tower, 60 Cleveland Street, London. Shaft only: the podium block stays on the live map.

Local -Y faces Howland Street and +X faces Cleveland Mews.
"""
from math import cos, sin, tau
from art import circle, glass, lit, metal, warm, window

SIDES = 32
PLACE = dict(name="BT Tower", at=[-0.1388654, 51.5214506], angle=34,
             group="attraction", view=[0, 0, 96, 17.2, 62, -32], detail=65,
             replace=[circle(0, 0, 8.1, 16)],
             lot=dict(ground=circle(0, 0, 9.2, 24), surface="plaza"))

CONCRETE = "b3a78f"
CORE = "a9aba5"
PALE = "d6d8d3"
PANEL = metal("b4b8b3")
SPANDREL = metal("9ea7a3")
SOFFIT = "85898a"
DARK = "3b4144"
GLASS = glass("5f8c8a")
STEEL = metal("8d9496")
SCREEN = lit("4b46a6")
BEACON = lit("ff4a36")

FLOORS, FOOT, RISE = 16, 34.8, 4.6
TOP = FOOT + FLOORS * RISE
# Deck height and radius of each aerial gallery.
GALLERIES = [(110.9, 7.4), (116.4, 7.9), (123.4, 5), (127.2, 7.3), (133, 7.5), (139.8, 5)]


def at(i, r, z, n=SIDES):
    return r * cos(tau * i / n), r * sin(tau * i / n), z


def drum(m, r, z, top, tint, upper=None, n=SIDES):
    m.column(0, 0, z, r, top - z, tint, n, upper, cap=False)


def ledge(m, inner, outer, z, tint, down=False, n=SIDES):
    """A flat ring facing up, or down for a soffit."""
    for i in range(n):
        a, b, c, d = at(i, inner, z, n), at(i, outer, z, n), at(i + 1, outer, z, n), at(i + 1, inner, z, n)
        m.quad(*((d, c, b, a) if down else (a, b, c, d)), tint)


def pane(m, i, r, z, top, tint):
    """One bay just outside a glazed drum, inset between its mullions."""
    a, b = at(i + .1, r, z), at(i + .9, r, z)
    m.quad(a, b, (*b[:2], top), (*a[:2], top), tint)


def mullions(m, r, z, top, step=1, width=.13, upper=None):
    for i in range(0, SIDES, step):
        u = r if upper is None else upper
        a, b = at(i, r + .09, z), at(i, u + .09, top)
        s, c = sin(tau * i / SIDES) * width / 2, cos(tau * i / SIDES) * width / 2
        m.quad((a[0] + s, a[1] - c, z), (a[0] - s, a[1] + c, z),
               (b[0] - s, b[1] + c, top), (b[0] + s, b[1] - c, top), PANEL)


def shaft(m):
    drum(m, 5.33, 0, 30.6, CONCRETE, 4.5, SIDES if m.detail else 16)
    if m.detail:
        for z in (6, 12, 18, 24):  # Board-marked pours.
            drum(m, 5.36 - .83 * z / 30.6, z, z + .12, "998d78")
    drum(m, 4.5, 30.6, 31.2, SOFFIT, 8.35)
    drum(m, 8.35, 31.2, 33.7, PALE)
    ledge(m, 7.5, 8.35, 33.7, PALE)
    drum(m, 7.5, 33.7, FOOT, DARK)
    if m.detail:
        ledge(m, 7.5, 7.95, FOOT, SOFFIT, True)
    drum(m, 7.95, FOOT, TOP, GLASS)
    for f in range(FLOORS):
        z = FOOT + f * RISE
        drum(m, 8.04, z, z + 1.25, SPANDREL)
        if m.detail:
            drum(m, 8.03, z + 3.55, z + 3.67, PANEL)
        for i in range(SIDES):
            pick = (i * 13 + f * 29 + i * f * 7) % 41
            if pick < 5:
                pane(m, i, 8.02, z + 1.4, z + 3.5, (warm if pick < 3 else window)("8fb0a8"))
    drum(m, 8.04, TOP, TOP + .9, PANEL)
    mullions(m, 7.98, FOOT, TOP + .9, 1 if m.detail else 2)
    m.cap(circle(0, 0, 8.04, SIDES), TOP + .9, SOFFIT)


def aerials(m):
    n = SIDES if m.detail else 16
    drum(m, 3.55, TOP + .9, 144.2, CORE, 3.35, n)
    for z, r in GALLERIES:
        drum(m, 3.5, z - .85, z - .3, SOFFIT, r - .1, n)
        drum(m, r, z - .3, z + .75, PALE, n=n)
        ledge(m, 3.4, r, z + .75, SOFFIT, n=n)
        if m.detail:
            for i in range(0, SIDES, 2):
                a, b = at(i, r + .02, z - .1), at(i + .12, r + .02, z - .1)
                m.quad(a, b, (*b[:2], z + .65), (*a[:2], z + .65), DARK)
            rail = [at(i, r - .12, z + 1.65, 16) for i in range(16)]
            for i in range(16):
                m.wire(rail[i], rail[(i + 1) % 16], .035, "9da4a4")
                m.wire((*rail[i][:2], z + .75), rail[i], .03, "9da4a4")
    # Empty dish frames stand between the wide decks since the 2011 removal.
    for low, high in ((111.6, 115.6), (117.1, 126.4), (127.9, 132.2), (133.7, 137.4)):
        for i in range(8):
            if (i * 5 + int(low)) % 8 in (2, 5):
                continue
            a, b = at(i, 6.7, low, 8), at(i + .3, 6.7, low, 8)
            m.beam(a, (*a[:2], high), .1, STEEL, 3)
            if m.detail:
                m.beam(b, (*b[:2], high), .08, STEEL, 3)
                steps = round((high - low) / 1.4)
                for j in range(steps):
                    p, q = low + (high - low) * j / steps, low + (high - low) * (j + 1) / steps
                    m.wire((*a[:2], p), (*b[:2], q), .04, "8d9496")
                    m.wire((*a[:2], q), (*b[:2], q), .04, "8d9496")
    if m.detail:
        for z in range(112, 144, 3):
            drum(m, 3.62, z, z + .16, "7f8584", n=16)
        for i in (1, 6, 11):
            x, y, _ = at(i, 3.75, 0, 16)
            m.beam((x, y, TOP + 1), (x, y, 143.5), .09, DARK, 3)
    for i in range(3):
        m.box(*at(i, 7.6, 117.15, 3), .3, .3, .35, BEACON)


def head(m):
    # Lower saucer, a dark recess, then two observation floors.
    drum(m, 3.35, 143.2, 144, SOFFIT, 8.2)
    drum(m, 8.4, 144, 145.9, PANEL)
    ledge(m, 7.2, 8.4, 145.9, SOFFIT)
    drum(m, 7.2, 145.9, 147.4, DARK)
    ledge(m, 7.2, 8.35, 147.4, SOFFIT, True, SIDES if m.detail else 16)
    drum(m, 8.35, 147.4, 149.1, PANEL, 8.45)
    drum(m, 8.4, 149.1, 150.6, glass("6d7f8c"), 8.5)
    drum(m, 8.5, 150.6, 151.8, PANEL, 8.55)
    drum(m, 8.5, 151.8, 153.8, GLASS, 8.6)
    # The former revolving restaurant is the widest floor.
    drum(m, 8.6, 153.8, 154.3, SOFFIT, 9.75)
    drum(m, 9.9, 154.3, 156, PALE)
    drum(m, 9.8, 156, 158.4, GLASS)
    drum(m, 9.9, 158.4, 160.2, PANEL)
    drum(m, 9.75, 160.2, 162.1, DARK, 9.3)
    # Blank wraparound display.
    drum(m, 9.4, 162.2, 166.95, SCREEN)
    m.cap(circle(0, 0, 9.4, SIDES), 166.95, "777d7e")
    for i in range(SIDES):
        if (i * 11) % 17 < 5:
            pane(m, i, 9.86, 156.1, 158.3, warm("8fb0a8"))
        if (i * 7 + 3) % 19 < 4:
            pane(m, i, 8.62, 151.9, 153.7, window("8fb0a8"))
        if (i * 5 + 1) % 23 < 4:
            pane(m, i, 8.54, 149.2, 150.5, warm("8f9ca8"))
    if m.detail:  # Thin soffits, seen only from below.
        ledge(m, 9.7, 9.9, 154.3, SOFFIT, True)
        ledge(m, 9.2, 9.4, 162.2, DARK, True)
        ledge(m, 6.1, 6.55, 172.2, SOFFIT, True)
        mullions(m, 8.45, 144, 145.85, 1, .07)
        mullions(m, 8.46, 147.4, 153.8, 1, .1, 8.64)
        mullions(m, 9.88, 154.35, 160.2, 1, .1)
    mullions(m, 9.76, 160.2, 162.1, 1 if m.detail else 2, .2, 9.4)
    # Open equipment deck and the radar-room drum.
    drum(m, 3.6, 166.95, 171.4, CORE, n=SIDES if m.detail else 16)
    drum(m, 3.6, 171.4, 172.2, SOFFIT, 6.2)
    drum(m, 6.55, 172.2, 177, metal("c3c8c7"))
    m.cap(circle(0, 0, 6.55, SIDES), 177, "8e9494")
    if m.detail:
        mullions(m, 6.54, 172.2, 177, 1, .05)
        drum(m, 6.6, 174.6, 174.67, STEEL)
        rail = [at(i, 9.0, 168.1, 16) for i in range(16)]
        for i in range(16):
            m.wire(rail[i], rail[(i + 1) % 16], .04, "a5acac")
            m.wire((*rail[i][:2], 166.95), rail[i], .04, "a5acac")
    for i, h in ((1, 4.4), (2, 3.6), (6, 2.4), (9, 3.9), (13, 2.2)):
        x, y, _ = at(i, 8.3, 0, 16)
        m.beam((x, y, 166.95), (x, y, 166.95 + h), .1, STEEL, 3)
    for i in (5, 7, 12):
        x, y, _ = at(i, 7.9, 0, 16)
        m.column(x, y, 166.95, .2, 1.3, "e4e6e2", 8, .5)


def mast(m):
    def corner(k, z):
        r = .95 + (z - 177) * .075
        return at(k + .5, r * 1.414, z, 4)

    levels = [177, 178.9, 180.8, 182.7, 184.6]
    for low, high in zip(levels, levels[1:]):
        for k in range(4):
            m.beam(corner(k, low), corner(k, high), .12, STEEL, 4 if m.detail else 3)
            m.beam(corner(k, high), corner(k + 1, high), .08, STEEL, 3)
            if m.detail:
                m.beam(corner(k, low), corner(k + 1, high), .055, STEEL, 3)
                m.beam(corner(k + 1, low), corner(k, high), .055, STEEL, 3)
    for z, w in ((181.3, 3.6), (184.6, 3.5)):
        m.box(0, 0, z, w, w, .16, STEEL)
        if m.detail:
            for s in (-1, 1):
                m.box(s * w / 2, 0, z + .9, .06, w, .06, STEEL)
                m.box(0, s * w / 2, z + .9, w, .06, .06, STEEL)
                for t in (-1, 1):
                    m.box(s * w / 2, t * w / 2, z - .9, .22, .22, 1.9, PALE)
    m.beam((1.2, .9, 184.7), (1.2, .9, 189), .09, STEEL, 4)
    m.beam((-1.1, -.8, 184.7), (-1.1, -.8, 188.3), .08, STEEL, 4)
    m.box(0, 0, 184.76, .4, .4, .5, BEACON)


def build(m):
    shaft(m)
    aerials(m)
    head(m)
    mast(m)
