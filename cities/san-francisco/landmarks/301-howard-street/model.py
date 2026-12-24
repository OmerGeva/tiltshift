"""301 Howard Street. Local measurements in metres. See source.json.

A diamond tower that climbs away from the corner of Howard and Beale in
steps. Each step holds a curved glass bay. +Y is north.
"""
from math import asin, cos, hypot, sin
from art import curved_glass, glass, warm, window

PLACE = {'name': '301 Howard Street',
 'at': [-122.3942723, 37.7895263],
 'angle': 0,
 'group': 'building',
 'view': [0, 2, 44, 17.95, 55, 222],
 'detail': 54,
 'replace': [[[-11.77, -15.66], [-6.41, -21.45], [6.28, -21.42], [11.94, -15.55], [26.79, -0.5],
              [21.21, 5.8], [15.84, 11.21], [11.08, 16.08], [5.71, 21.88], [-5.07, 22.05],
              [-10.81, 16.1], [-18.05, 9.11], [-22.98, 4.18], [-26.77, -0.35]]]}

# Roofs measured by laser. Floors between them divide evenly.
A, B, C, D, S = 58, 73.5, 81.7, 90, 66
BASE = 7.7
FLOORS = ([BASE + (A - BASE) * i / 13 for i in range(13)] + [A + (B - A) * i / 4 for i in range(4)]
          + [B, (B + C) / 2, C, (C + D) / 2, D])

# Plain paint keeps the spandrels unlit after dark.
PANEL = '8a96a3'
DARK = glass('485766')
FRAME = '4b5661'
COPING = '7b858c'
GRANITE = '63736c'
BAY = curved_glass('6f9dbb')
ROOF = '92948f'
SCREEN = '7d878c'
OCCUPIED = [warm('5a6875'), window('54626f'), warm('4e5d6b')]


def arc(half, crest, radius, n):
    """Points west to east on a circle whose northernmost point is `crest`."""
    t = asin(half / radius)
    return [(radius * sin(t * (2 * i / n - 1)), crest - radius + radius * cos(t * (2 * i / n - 1)))
            for i in range(n + 1)]


def build(m):
    def street(a, b, seed):
        """Granite base with shop windows and a smaller upper row."""
        w = m.wall(a, b)
        n = max(1, round(w.length / 4.6))
        step = w.length / n
        for i in range(n):
            s = (i + .5) * step
            shop = warm('5d5a50') if (i * 3 + seed) % 5 == 0 else glass('40525a')
            w.panel(s, .45, step - 1.1, 3.55, shop, .1)
            w.panel(s, 5.15, step - 1.1, 1.75, DARK, .1)
            if m.detail:
                for k in (-1, 0, 1):
                    w.panel(s + k * (step - 1.1) / 3.02, .45, .1, 3.55, FRAME, .18)
                w.panel(s, 3.05, step - 1.1, .1, FRAME, .18)
        if m.detail:
            w.panel(w.length / 2, 4.4, w.length, .22, '7b8a83', .14)

    def facade(a, b, low, high, seed, parapet=.9):
        """Ribbon windows and pale spandrels behind a fine metal grid."""
        w = m.wall(a, b)
        L = w.length
        start = low
        if low < BASE:
            m.quad(w.pt(0, -2), w.pt(L, -2), w.pt(L, BASE), w.pt(0, BASE), GRANITE)
            start = BASE
        m.quad(w.pt(0, start), w.pt(L, start), w.pt(L, high + parapet), w.pt(0, high + parapet), PANEL)
        if L > 3 and low < BASE:
            street(a, b, seed)
        rooms = max(1, round(L / 3))
        bays = rooms * 2
        for k, z in enumerate(FLOORS[:-1]):
            if z < start - .01 or z > high - 1:
                continue
            h = FLOORS[k + 1] - z
            w.panel(L / 2, z + .95, L, h * .52, DARK, .1)
            if L < 3:
                continue
            for r in range(rooms):
                key = int(sin(r * 12.99 + k * 78.23 + seed * 37.72) * 43758.5) % 101
                if key < 13:
                    w.panel((r + .5) * L / rooms, z + 1.03, L / rooms - .3, h * .52 - .16,
                            OCCUPIED[key % 3], .18)
            if m.detail:
                w.panel(L / 2, z + .02, L, .1, FRAME, .25)
        if m.detail and L > 3:
            for i in range(bays + 1):
                w.panel(min(max(i * L / bays, .06), L - .06), start, .11, high + parapet - start, FRAME, .27)
        if parapet:
            p, q = w.pt(0, high + parapet, .3), w.pt(L, high + parapet, .3)
            r, t = w.pt(L, high + parapet, -.35), w.pt(0, high + parapet, -.35)
            m.quad(p, q, r, t, COPING)
            if m.detail:
                m.quad(w.pt(L, high, -.35), w.pt(0, high, -.35), t, r, COPING)
                m.quad(w.pt(0, high + parapet - .3, .3), w.pt(L, high + parapet - .3, .3), q, p, COPING)

    def screen(path, low, high, paint):
        """A thin parapet, drawn outside, inside and on top."""
        for a, b in zip(path, path[1:]):
            w = m.wall(a, b)
            L = w.length
            m.quad(w.pt(0, low), w.pt(L, low), w.pt(L, high), w.pt(0, high), paint)
            m.quad(w.pt(L, low, -.3), w.pt(0, low, -.3), w.pt(0, high, -.3), w.pt(L, high, -.3), SCREEN)
            m.quad(w.pt(0, high), w.pt(L, high), w.pt(L, high, -.3), w.pt(0, high, -.3), COPING)

    def drum(path, low, roof, top):
        """Reflective curved bay. Walk east to west so it faces north."""
        route = path[::-1]
        for a, b in zip(route, route[1:]):
            m.quad((*a, low), (*b, low), (*b, roof), (*a, roof), BAY)
            if m.detail:
                w = m.wall(a, b)
                for i in range(1, round((top - low) / 2)):
                    w.panel(w.length / 2, low + i * 2, w.length, .1, FRAME, .07)
                w.panel(.05, low, .07, top - low, FRAME, .07)
        screen(route, roof, top, BAY)

    n = 2 if m.detail else 1
    small, middle = arc(3.8, 19.9, 3.95, 10 * n), arc(7.9, 14.6, 10.7, 8 * n)
    # The largest curve continues behind the top step as a rooftop screen.
    large = arc(12.55, 9.5, 24.4, 8 * n)
    small[0], small[-1] = (-small[-1][0], 16.5), (small[-1][0], 16.5)
    middle[0], middle[-1] = (-7.9, 11.4), (7.9, 11.4)
    large[0], large[-1] = (-12.55, 6), (12.55, 6)

    # Oblique street faces and their projecting teeth, one step at a time.
    steps = [((4.7, 22.1), (9.9, 16.5), A), ((10.8, 16.5), (15.2, 11.4), B),
             ((16, 11.4), (20.9, 6), C), ((21.6, 6), (27.3, -.4), D)]
    facade((4.7, 22.1), (-4.7, 22.1), 0, A, 3)
    for i, (p, q, top) in enumerate(steps):
        west = [(-x, y) for x, y in (p, q)]
        facade(q, p, 0, top, 5 + i)
        facade(west[0], west[1], 0, top, 11 + i)
        if i:
            back, floor = steps[i - 1][1], steps[i - 1][2]
            inner = (small, middle, large)[i - 1][-1][0]
            for a, b, c in ((p, back, (inner, p[1])), ((-inner, p[1]), (-back[0], p[1]), (-p[0], p[1]))):
                if a == p:
                    facade(a, b, 0, floor, 1, 0)
                    facade(a, c, floor, top, 17 + i)
                else:
                    facade(b, c, 0, floor, 1, 0)
                    facade(a, c, floor, top, 21 + i)

    # Faces above the neighbouring podium, and the lower southern step.
    tip, south, low = (27.3, -1.2), (10.5, -17.9), (6.2, -22)
    facade(tip, (27.3, -.4), 0, D, 1)
    facade((-27.3, -.4), (-27.3, -1.2), 0, D, 1)
    facade((-27.3, -1.2), (-10.5, -17.9), 0, D, 27)
    facade(south, tip, 0, D, 31)
    facade((-10.5, -17.9), (-10, -17.9), 0, S, 1, 0)
    facade((10, -17.9), south, 0, S, 1, 0)
    facade((-10, -17.9), (-6.2, -22), 0, S, 33)
    facade((-6.2, -22), low, 0, S, 35)
    facade(low, (10, -17.9), 0, S, 37)
    facade((-10.5, -17.9), (-3.9, -17.9), S, D, 39)
    facade((3.9, -17.9), south, S, D, 41)
    facade((-3.9, -17.9), (0, -21.9), S, D, 43, 0)
    facade((0, -21.9), (3.9, -17.9), S, D, 45, 0)

    drum(small, A, B, B + 1)
    drum(middle, B, C, C + 1.3)
    drum(large, C, D, D + 2.2)

    m.cap([(-4.7, 22.1), (-9.9, 16.5), (9.9, 16.5), (4.7, 22.1)], A, ROOF)
    m.cap([(-10.8, 16.5), (-15.2, 11.4), (15.2, 11.4), (10.8, 16.5)] + small[::-1], B, ROOF)
    m.cap([(-16, 11.4), (-20.9, 6), (20.9, 6), (16, 11.4)] + middle[::-1], C, ROOF)
    m.cap([(-10, -17.9), (-6.2, -22), (6.2, -22), (10, -17.9)], S, ROOF)
    well = [(-22, 1.6), (-22, -1), (-15.2, -8.8), (-12.7, -5.8), (-18.6, 1.6)]
    m.cap([(-21.6, 6), (-27.3, -.4), (-27.3, -1.2), (-10.5, -17.9), (-3.9, -17.9), (0, -21.9),
           (3.9, -17.9), (10.5, -17.9), (27.3, -1.2), (27.3, -.4), (21.6, 6)] + large[::-1], D, ROOF, [well])
    m.sides(well[::-1], 87, well[::-1], D, SCREEN)
    m.cap(well, 87, '5c6467')
    for x, y in ((-20, -.6), (-16.2, -4.6)):
        m.column(x, y, 87, 1.7, 2.7, '9da3a1', 16 if m.detail else 8, cap='4b5254')

    # Rooftop screen: rest of the big curve, then two converging walls.
    end = arc(17.9, 9.5, 24.4, 16)
    screen([(12.55, 6.0)] + [p for p in end[::-1] if 12.7 < p[0] < 17.8] , D, D + 2.2, BAY)
    screen([p for p in end[::-1] if -17.8 < p[0] < -12.7], D, D + 2.2, BAY)
    screen([(-12.55, 6), next(p for p in end[::-1] if p[0] < -12.7)], D, D + 2.2, BAY)
    west = [min(p for p in end if p[0] > -17.8), (-4.9, -14.2)]
    east = [(4.9, -13.9), (12.6, -6.7), (10.6, -5.3), max(p for p in end if p[0] < 17.8)]
    screen(west, D, D + 2.2, SCREEN)
    screen(east, D, D + 2.2, SCREEN)
    screen([(-6.8, -14.7), (0, -21.9), (6.6, -14.7)], D, D + 2.2, SCREEN)

    # Lift and stair housings, turned with the street grid.
    m.box(-3.9, -2.3, D, 7.4, 5.2, 3.3, '9fa29e', -.8, top='989a96', bottom=False)
    m.box(7.7, -1.6, D, 5.3, 4.9, 3.3, '9fa29e', -.8, top='989a96', bottom=False)
    m.box(2.8, -5.9, D, 3, 3.2, 2, '929898', -.8, bottom=False)
    if m.detail:
        m.box(.5, .1, D, 4.2, 2, 1.3, '838c90', -.8, bottom=False)
        for x, y in ((-4.5, 4.1), (-10, .3), (6.4, -6.5), (1.6, -11.4), (3.6, -13.6), (-1, -14.7)):
            m.column(x, y, D, 1, 1.1, 'a5aaa8', 12, cap='697174')
        # Corner terrace rail and the window-washing arms seen above it.
        rail = [(-9, 16.9), (-4.4, 21.6), (4.4, 21.6), (9, 16.9)]
        for a, b in zip(rail, rail[1:]):
            m.beam((*a, A + 1.5), (*b, A + 1.5), .05, FRAME, 4)
            for i in range(5):
                x, y = (a[j] + (b[j] - a[j]) * i / 4 for j in (0, 1))
                m.beam((x, y, A), (x, y, A + 1.5), .05, FRAME, 4)
        for x, y, z in ((3.5, 20.8, A), (-3.5, 20.8, A), (-20, 4.5, D), (20, 4.5, D)):
            d = hypot(x, y)
            m.beam((x, y, z), (x, y, z + 2.2), .1, COPING, 5)
            m.beam((x, y, z + 2.2), (x + 2 * x / d, y + 2 * y / d, z + 2.3), .1, COPING, 5)
