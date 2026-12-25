"""The Clancy, 299 2nd Street. Metres: +X runs southeast along 2nd Street,
+Y runs northeast along Folsom Street. Z = NAVD88 elevation minus 14.6 m."""
from math import atan2, hypot, pi, sin
from art import brick, edges, glass, metal, pavers, window

ROOF, PARAPET, BASE, FLOORS = 49.5, 50.6, 9.4, 16
STEP = (ROOF - .6 - BASE) / FLOORS

TAN, CREAM, RUST = brick("ad9c80"), "d8cfbb", brick("8a5a48")
STONE, GREY, DECK = "cbc1ac", "a9a9a3", "b4b3ab"
PANE, LIT, SHOP = glass("577488"), window("708996"), glass("3d4c55")
STEEL, DARK = metal("a4adae"), metal("6d7577")


def bow(a, b, bulge, n=6):
    """Shallow curve bulging to the right of a-b."""
    (x, y), (u, v) = a, b
    d = hypot(u - x, v - y)
    nx, ny = (v - y) / d, (x - u) / d
    return [(x + (u-x)*i/n + nx*bulge*sin(pi*i/n), y + (v-y)*i/n + ny*bulge*sin(pi*i/n))
            for i in range(n + 1)]


SECOND = bow((-10.3, -18.6), (10.3, -18.4), 2.3)
FOLSOM = bow((21.2, -5.2), (20.8, 9.4), 1.4)
ALLEY = bow((-21.2, 9.9), (-20.7, -7.6), 1.0)
PLAN = ([(-19.6, -21.05), (-10.3, -21.05)] + SECOND +
        [(10.3, -21.1), (19.7, -21.1), (19.7, -14.3), (21.2, -14.3)] + FOLSOM +
        [(20.8, 17.8), (19.5, 17.8), (19.5, 22.5), (18.5, 22.5), (18.5, 25.6),
         (10.2, 25.6), (10.2, -.4), (-10.7, -.4), (-10.7, 16.1), (-5.4, 16.1),
         (-5.4, 25.6), (-21.2, 25.6)] + ALLEY + [(-20.7, -14.8), (-19.6, -14.8)])

PLACE = dict(name="The Clancy", at=[-122.3967354, 37.7860198], angle=-46.342,
             group="building", view=[0, 0, 25, 17.75, 58, 12], detail=54,
             replace=[[(-19, -20), (19, -20), (19, 24), (-19, 24)]])


def inset(ring, d):
    out = []
    for p, q, r in zip(ring[-1:] + ring[:-1], ring, ring[1:] + ring[:1]):
        a, b = hypot(q[0]-p[0], q[1]-p[1]), hypot(r[0]-q[0], r[1]-q[1])
        n = (-(q[1]-p[1])/a, (q[0]-p[0])/a)
        k = (-(r[1]-q[1])/b, (r[0]-q[0])/b)
        s = 1 + n[0]*k[0] + n[1]*k[1]
        out.append((q[0] + d*(n[0]+k[0])/s, q[1] + d*(n[1]+k[1])/s))
    return out


def occupied(face, col, floor):
    return (face*37 + col*53 + floor*71 + face*floor*13 + col*floor*29) % 101 < 21


def rooms(m, w, face, cols, width, z0=BASE, floors=FLOORS, first=0):
    for c, s in enumerate(cols):
        for f in range(first, floors):
            z = z0 + f*STEP + .55
            w.panel(s, z, width, 1.6, LIT if occupied(face, c, f) else PANE, .13)
            if m.detail:
                w.panel(s, z, .09, 1.6, CREAM, .18)
                w.panel(s, z - .17, width + .22, .17, CREAM, .16)


def deck(m, x0, x1, y0, y1, z, top, wall, cap, rim=.45):
    """A roofed volume with a real raised parapet."""
    o = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    i = [(x0+.3, y0+.3), (x1-.3, y0+.3), (x1-.3, y1-.3), (x0+.3, y1-.3)]
    m.sides(o, z, o, top + rim, wall)
    m.cap(o, top + rim, STONE, [i])
    m.sides(i[::-1], top, i[::-1], top + rim, wall)
    m.cap(i, top, cap)


def build(m):
    curved = {p for r in (SECOND, FOLSOM, ALLEY) for p in zip(r, r[1:])}
    inner = inset(PLAN, .4)
    # Dark ballasted roof behind a pale parapet.
    m.cap(PLAN, PARAPET, CREAM, [inner])
    m.sides(inner[::-1], ROOF, inner[::-1], PARAPET, STONE)
    m.cap(inner, ROOF, DECK)
    crown = BASE + 14*STEP
    for face, (a, b) in enumerate(edges(PLAN)):
        w, bowed = m.wall(a, b), (a, b) in curved
        n = w.length
        court = -11 < min(a[0], b[0]) and max(a[0], b[0]) < 10.5 and min(a[1], b[1]) > -1
        m.quad(w.pt(0, -4), w.pt(n, -4), w.pt(n, BASE), w.pt(0, BASE), STONE)
        body = CREAM if bowed or court else TAN
        m.quad(w.pt(0, BASE), w.pt(n, BASE), w.pt(n, crown), w.pt(0, crown), body)
        m.quad(w.pt(0, crown), w.pt(n, crown), w.pt(n, PARAPET), w.pt(0, PARAPET), CREAM)
        if bowed:
            rooms(m, w, face, [n/2], n - .75)
            w.box(n/2, PARAPET + .75, n + .12, .7, .28, STEEL, .15)
            for s in (0, n):
                w.box(s, PARAPET, .14, .14, .75, STEEL, -.1)
            if m.detail:
                for f in range(FLOORS):
                    w.panel(n/2, BASE + f*STEP + .55, .1, 1.6, CREAM, .18)
            continue
        if n < 4:
            if n > 2.8 and not court:
                rooms(m, w, face, [n/2], 1.3)
        elif court:
            k = round(n / 4.1)
            low = 11 if a[0] < -10 and b[0] < -10 else 0
            rooms(m, w, face, [n*(i+.5)/k for i in range(k)], 1.9, first=low)
        elif n < 7:
            rooms(m, w, face, [n*.52], 1.75)
        else:
            k = 2 if n < 12 else 4
            cols = [n*(i+.5)/k for i in range(k)] if k > 2 else [n*.32, n*.68]
            # Rust brick strips tie the paired rooms into tall vertical bays.
            for s in cols:
                w.panel(s, BASE + .3, 2.35, crown - BASE - .3, RUST, .05)
            rooms(m, w, face, cols, 1.75)
        if not court and n > 2:
            w.box(n/2, PARAPET - .25, n + .9, 1.0, .25, STEEL, .5)
            w.panel(n/2, BASE - .35, n, .5, CREAM, .2)
            if m.detail:
                w.panel(n/2, crown - .15, n, .3, STONE, .2)
                for i in range(max(2, round(n/1.6)) + 1):
                    w.box(n*i/max(2, round(n/1.6)), PARAPET - 1.05, .12, .8, .8, STEEL, .4)
                for f in range(1, 14):
                    w.panel(n/2, BASE + f*STEP + .12, n, .13, "94836a", .035)

    # Survey steps: lower guest wing, lobby roof, courtyard strip and corner bases.
    deck(m, -10.7, -5.4, -.4, 16.1, -1, 36.1, CREAM, DECK)
    w = m.wall((-5.4, -.4), (-5.4, 16.1))
    rooms(m, w, 61, [2.1, 6.2, 10.3, 14.4], 1.9, floors=10)
    deck(m, -5.4, 10.2, -.4, 11, -1, 9.0, STONE, GREY)
    deck(m, 7.5, 10.2, 11, 25.6, -1, 5.0, STONE, GREY)
    deck(m, 19.7, 22.1, -21.1, -15, -3, 10.0, STONE, GREY)
    deck(m, -21.2, -19.6, -21, -14.8, -4, 5.0, STONE, GREY)
    deck(m, -10.3, 3.8, -22.6, -18.3, -4, 9.0, STONE, GREY)
    # Entrance canopy along 2nd Street.
    m.box(.3, -22.2, 4.1, 19.4, 4.0, .4, STEEL)

    # Block 9 courtyard: paving, low planters and slender trees.
    m.box(1.05, 18.3, -.5, 12.9, 14.6, 1.25, pavers("8f9698"), bottom=False)
    lobby = m.wall((7.4, 11), (-5.3, 11))
    lobby.row(4, 1.1, 6.6, 2.7, lambda i: LIT if i == 1 else SHOP, .5, .1)
    m.box(1, 21.9, .75, 11, 1.4, .8, GREY, top="50633f", bottom=False)
    m.box(-4.6, 18.5, .75, 1.3, 9.5, .8, GREY, top="50633f", bottom=False)
    for x, y in ((-1.6, 21.6), (3.6, 21.6)):
        m.tree(x, y, 1.5, 5.5, "Betula pendula")

    # Tall ground floor openings, stepped with the sloping sidewalks.
    shops = [((-19.6, -21.05), (-10.3, -21.05), 3, 0, 3.9),
             ((-10.3, -22.6), (3.8, -22.6), 5, .4, 3.5),
             ((3.8, -18.95), (10.3, -18.95), 0, .8, 3),
             ((10.3, -21.1), (19.7, -21.1), 3, 1.4, 3.6),
             ((22.1, -21.1), (22.1, -15), 2, 1.5, 3.5),
             ((21.2, -14.3), (21.2, -5.2), 3, 1.3, 3.8),
             ((20.8, 9.4), (20.8, 17.8), 3, 1.3, 3.8),
             ((-21.2, 25.6), (-21.2, 9.9), 4, -2.1, 3.7)]
    for j, (a, b, k, z, h) in enumerate(shops):
        if not k:
            continue
        w = m.wall(a, b)
        bay = w.length / k
        w.row(k, z, h, bay - .8, lambda i: LIT if (i + j) % 3 == 0 else SHOP, 0, .14)
        if h < 3.7 or j in (0, 3):
            w.row(k, z + 5, 2.2, bay - 1.5, PANE, 0, .14)
        if m.detail:
            for i in range(k):
                w.box(bay*(i+.5), z + h, bay - .6, .35, .22, DARK, .2)
                w.panel(bay*(i+.5), z, .1, h, STEEL, .19)
    for ring, z in ((FOLSOM, 1.4), (ALLEY, -1.9)):
        for i, (a, b) in enumerate(zip(ring, ring[1:])):
            w = m.wall(a, b)
            w.panel(w.length/2, z, w.length - .6, 3.7, LIT if i in (1, 4) else SHOP, .14)
            w.panel(w.length/2, z + 5, w.length - .9, 2, PANE, .14)

    # Elevator penthouses and the taller northwest rooftop enclosure.
    deck(m, -11.3, -.9, -8.4, -1.4, ROOF, 55.2, "b7a385", GREY, 1.0)
    deck(m, -11, -5.5, 17.3, 24.8, ROOF, 55.6, "b7a385", GREY, .8)
    deck(m, -20.5, -12.8, 19.6, 25.1, ROOF, 52.4, "c5bba6", GREY, .6)
    m.column(-6.8, -5, 55.2, 1.0, 1.5, DARK, 10)
    m.box(15.7, 21.3, ROOF, 3.4, 3.0, 1.0, GREY, bottom=False)
    m.box(16.4, 5.7, ROOF, 2.2, 3.0, .9, GREY, bottom=False)
    if m.detail:
        # Maintenance path and exhaust fans, located from laser returns.
        path = [(-13.1, 18.3), (-16.8, 13.8), (-16.2, -11.0), (-4.6, -16.9), (7.8, -16.6),
                (7.8, -5.1), (12.7, -2.9), (12.5, 6.5), (11.6, 21.2), (13.6, 25.1)]
        for (x, y), (u, v) in zip(path, path[1:]):
            m.box((x+u)/2, (y+v)/2, ROOF + .02, hypot(u-x, v-y), .5, .06,
                  "817f78", atan2(v-y, u-x), bottom=False)
        for x, y in ((-14.0, 11.6), (-13.7, 2.7), (-13.7, -5.9), (-10.7, -12.6), (-6.1, -12.6),
                     (2.3, -8.4), (2.5, -12.5), (11.2, -11.9), (13.9, -5.4), (14.0, 3.2),
                     (13.6, 12.2), (17.9, -14.7), (14.3, -14.2), (-17.3, -15.2)):
            m.column(x, y, ROOF, .55, .9, DARK, 8)
