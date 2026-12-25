"""635 Sacramento Street. Local metres, +X along Sacramento Street. See source.json."""
from art import glass, metal, window

SHELL = [(-19.43, -12.87), (19.28, -12.87), (19.26, 12.77), (-19.11, 12.98)]
PLACE = {'name': '635 Sacramento Street',
 'at': [-122.40372275, 37.79351439],
 'angle': 9.527,
 'group': 'building',
 'view': [0, 0, 17, 18.7, 52, 150],
 'detail': 54,
 'replace': [[list(p) for p in SHELL]]}

BASE, ROOF, RIM = 6.0, 33.5, 34.5      # granite storey, roof deck, parapet
SILL, STOREY, HEAD = 6.6, 4.0, 2.25    # upper windows, seven storeys
PANEL, DARK, STONE = 'd3d1ca', metal('4d5562'), '59606b'
PANE, SHOP = glass('55748a'), glass('33434f')
FRAME, SEAM = metal('b9c3c8'), 'b4b3ae'
ROOMS = [window(c) for c in ('8d8068', '9a8a6c', '7c786c')]


def occupied(side, floor, room):
    """Whole rooms of two lights, scattered by floor, room and facade."""
    k = (side * 7919 + floor * 104729 + room * 1299709 + 40503) & 0xffffffff
    k = ((k ^ (k >> 13)) * 1274126177) & 0xffffffff
    return ((k ^ (k >> 16)) & 1023) < 175


def bay(m, w, side, start, end, lights, first=0):
    """One window group, repeated on all seven office storeys."""
    step = (end - start) / lights
    for f in range(7):
        z = SILL + f * STOREY
        w.panel((start + end) / 2, z, end - start, HEAD, PANE, .1)
        for i in range(lights):
            if occupied(side, f, first + i // 2):
                w.panel(start + (i + .5) * step, z + .1, step - .16, HEAD - .2,
                        ROOMS[(f + first + i // 2 + side) % 3], .2)
        if m.detail:
            w.panel((start + end) / 2, z + .62, end - start, .07, FRAME, .27)
            for i in range(lights + 1):
                w.panel(start + i * step, z, .1, HEAD, FRAME, .3)


def shell(m):
    south, east, north, west = m.walls(SHELL)
    m.sides(SHELL, -3, SHELL, RIM, PANEL)
    inner = [(-18.95, -12.4), (18.8, -12.4), (18.78, 12.3), (-18.65, 12.5)]
    m.cap(SHELL, RIM, 'c4c3be', [inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], RIM, 'a5a4a0')
    m.cap(inner, ROOF, '625e5c')

    # Sacramento Street: an unbroken window ribbon inside a dark frame.
    n = north.length
    bay(m, north, 0, 1.0, n - 1.0, 30)
    for s in (.45, n - .45):
        north.box(s, BASE, .9, .5, RIM - BASE, DARK, .12)
    north.box(n / 2, RIM - 1.0, n - 1.8, .42, 1.06, DARK, .12)
    # Spring Street: framed first bay, then two plain panel bays.
    bay(m, west, 1, 1.9, 8.7, 6)
    bay(m, west, 1, 11.2, 16.9, 5, 10)
    bay(m, west, 1, 19.2, 24.0, 4, 20)
    for s, width in ((.8, 1.6), (9.9, 1.8)):
        west.box(s, BASE, width, .5, RIM - BASE, DARK, .12)
    # The court side has seven narrow windows. The rear leaves the stair blank.
    for i in range(7):
        s = east.length / 2 + (i - 3) * 2.95
        bay(m, east, 2, s - 1.05, s + 1.05, 2, i)
    for k, (a, b, lights) in enumerate(((1.2, 6.8, 5), (17.8, 22.4, 4), (23.6, 30.0, 6), (31.6, 37.6, 5))):
        bay(m, south, 3, a, b, lights, k * 10)

    if m.detail:
        # Panel joints cross the spandrels, aligned to every other mullion.
        for f in range(8):
            z = SILL + HEAD + (f - 1) * STOREY if f else BASE + .1
            h = STOREY - HEAD if 0 < f < 7 else (.5 if not f else RIM - 1.05 - z)
            for i in range(1, 15):
                north.panel(1 + i * (n - 2) / 15, z, .06, h, SEAM, .06)
        for s in (4.2, 6.5, 11.2, 14.0, 16.9, 19.2, 21.6, 24.0):
            west.panel(s, RIM - 1.5, .06, 1.5, SEAM, .06)

    # Street storey: dark stone returns round Spring Street as far as pier two.
    north.panel(n / 2, -3, n, BASE + 3, STONE, .16)
    west.panel(5.4, -3, 10.8, BASE + 3, STONE, .16)
    north.box(n / 2, BASE - .55, n + .6, .6, .6, DARK, .2)
    west.box(5.4, BASE - .55, 10.8, .6, .6, DARK, .2)
    pitch = n / 5
    for b in range(5):
        c = (b + .5) * pitch
        if b == 2:
            entrance(m, north, c)
            continue
        north.panel(c, 1.1, pitch - 1.7, 4.0, SHOP, .3)
        if b in (1, 4):
            north.panel(c - 1.95, 1.5, 1.7, 2.5, ROOMS[1], .38)
        if m.detail:
            for i in range(5):
                north.box(c + (i - 2) * (pitch - 1.7) / 4, 1.1, .12, .16, 4.0, FRAME, .36)
            north.panel(c, 4.05, pitch - 1.7, .1, FRAME, .46)
    west.panel(5.3, 1.5, 6.8, 3.5, SHOP, .3)
    west.panel(14.05, 1.8, 5.7, 2.9, SHOP, .12)
    west.panel(21.6, 1.8, 4.8, 2.9, SHOP, .12)
    if m.detail:
        for a, b, k, out in ((1.9, 8.7, 6, .38), (11.2, 16.9, 5, .2), (19.2, 24.0, 4, .2)):
            for i in range(1, k):
                west.panel(a + i * (b - a) / k, 1.8, .1, 2.9, FRAME, out)


def entrance(m, w, c):
    """A tall opening with an original plain bronze screen."""
    w.panel(c, -.6, 5.6, 5.85, SHOP, .3)
    w.panel(c, -.3, 1.9, 2.5, ROOMS[1], .38)
    w.box(c, 2.6, 5.8, 1.3, .22, DARK, .8)
    if m.detail:
        for i in range(7):
            w.box(c + (i - 3) * .9, 2.85, .1, .16, 2.4, metal('8b7a62'), .4)
        for z in (3.6, 4.5):
            w.panel(c, z, 5.5, .1, metal('8b7a62'), .5)
        for s in (-1, 0, 1):
            w.panel(c + s * .95, -.6, .1, 3.1, FRAME, .46)


def links(m):
    """Enclosed bridges and the low passage that meet 550 California."""
    for lo, hi in ((13.4, 20.8), (29.2, 33.0)):
        m.box(-10.3, -15.98, lo, 2.7, 6.2, hi - lo, 'bdbbb4', top='77736f')
        if m.detail:
            for x in (-11.7, -8.9):
                m.box(x, -15.98, hi - 2.7, .1, 4.4, 1.3, PANE)
    m.box(.6, -15.98, -3, 5.4, 6.2, 8.5, 'b7b5ae', top='77736f')
    m.box(6.5, -15.7, -3, 6.3, 3.6, 7.9, 'aaa8a2', top='77736f')


def rooftop(m):
    # Lift core and south stair head, as separate laser-measured volumes.
    m.box(-4.5, .45, ROOF, 6.0, 7.0, 4.65, 'aaa7a1', top='74706d', bottom=False)
    m.box(-5.0, -3.8, ROOF, 1.8, 1.5, 2.6, '99968f', bottom=False)
    m.box(-5.2, -11.75, ROOF, 6.5, 2.7, 3.4, 'b5b2ab', top='74706d', bottom=False)
    for x, y, w, d, h in ((3.6, 3.6, 1.2, 1.2, 1.8), (5.5, .4, 2.6, 1.0, 1.3), (3.0, -1.4, 1.6, 1.4, 1.0)):
        m.box(x, y, ROOF, w, d, h, metal('b9bdbd'), bottom=False)
    if m.detail:
        m.box(-3.2, 3.98, ROOF, 1.0, .12, 2.1, metal('626a6d'))
        m.box(3.0, .9, ROOF + .3, .4, 4.0, .4, metal('a5aaa9'))
        for x, y in ((-10, 7), (11.5, 6.5), (12.5, 3.2), (-9.5, -4.8), (10.2, -4.9), (1.5, 9)):
            m.column(x, y, ROOF, .28, .75, metal('a5aaa9'), 8)


def build(m):
    shell(m)
    links(m)
    rooftop(m)
