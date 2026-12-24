"""1 East 42nd Street, the former Corn Exchange Bank Building.

Local -Y faces East 42nd Street. The narrow stone front rises between party
walls, with a rear step, a light court and a stack of rooftop housings.
"""
from math import cos, pi, sin
from art import ashlar, brick, glass, metal, warm, window

PLACE = dict(name="1 East 42nd Street", at=[-73.9800462, 40.7534944], angle=-29,
             group="building", detail=70, view=[0, -12, 37, 19.0, 36, 35],
             anchor=[0, -6, 75], replace=[[0, 0, 7, 12]])

W, E, S = -6.2, 6.55, -19.6
BODY = [(W, S), (E, S), (E, 3.8), (2.4, 3.8), (2.4, 12.3), (W, 12.3)]
TAIL = [(2.4, 3.8), (E, 3.8), (E, 17), (1.87, 17), (1.87, 20.9),
        (W, 20.9), (W, 12.3), (2.4, 12.3)]
DECK, REAR = 62.6, 43.8
SHAFT, FLOOR = 17, 3.46          # third floor sill line, storey height

stone = ashlar("d8bfa5")
pale = ashlar("ead9c3")
trim = "dcc6ae"
joint = "a58d78"
side = brick("dcc2aa")
clay = brick("bd8f74")
granite = "8f8a86"
frame = metal("8b8d8b")
tar = "74736f"
steel = metal("a9b1b3")
dark = metal("4b5355")
pane = glass("3d4a51")
room = window("6d7470")


def opening(m, w, s, z, wide, high, key, sill=True):
    """One sash window. The same rooms stay lit at both scales."""
    lit = (key*37 + key*key*11) % 41 < 7
    w.panel(s, z, wide, high, room if lit else pane, .07)
    if m.detail:
        w.panel(s, z+high*.5, wide, .09, frame, .11)
        w.panel(s, z, .07, high, frame, .10)
        if sill:
            w.box(s, z-.17, wide+.24, .24, .17, trim, .10)


def arch_ring(m, w, s, z, half, spring, band, out, tint):
    """Raised round-headed surround with a visible inner edge."""
    n = 14 if m.detail else 8
    def path(r):
        return ([(s+r, z)] + [(s+r*cos(pi*i/n), spring+r*sin(pi*i/n))
                              for i in range(n+1)] + [(s-r, z)])
    a, b = path(half), path(half+band)
    for i in range(len(a)-1):
        m.quad(w.pt(*a[i], out), w.pt(*b[i], out),
               w.pt(*b[i+1], out), w.pt(*a[i+1], out), tint)
        if m.detail:
            m.quad(w.pt(*a[i], .02), w.pt(*a[i], out),
                   w.pt(*a[i+1], out), w.pt(*a[i+1], .02), trim)
            m.quad(w.pt(*b[i], out), w.pt(*b[i], .02),
                   w.pt(*b[i+1], .02), w.pt(*b[i+1], out), tint)


def disc(m, w, s, z, r, out, tint):
    n = 14 if m.detail else 8
    ring = [w.pt(s+r*cos(2*pi*i/n), z+r*sin(2*pi*i/n), out) for i in range(n)]
    for i in range(1, n-1):
        m.tri(ring[0], ring[i], ring[i+1], tint)


def banking_hall(m, w):
    mid = w.length/2
    if m.detail:
        # Coursed masonry, interrupted by the three arches.
        for i in range(1, 15):
            z = .55+i*.72
            gaps = [(mid-2.98, mid+2.98)] if z < 7.6 else [
                (mid-2.2, mid+2.2)] if z < 10.2 else []
            if z < 4.75:
                gaps = [(mid-5.75, mid-3.25)] + gaps + [(mid+3.25, mid+5.75)]
            elif 7.9 < z < 9.9:
                gaps = [(mid-5.3, mid-3.7)] + gaps + [(mid+3.7, mid+5.3)]
            at = 0
            for a, b in gaps + [(w.length, 0)]:
                if a-at > .1:
                    w.panel((at+a)/2, z, a-at, .055, joint, .025)
                at = b
    for a, b in ((0, mid-5.55), (mid-3.45, mid-2.72),
                 (mid+2.72, mid+3.45), (mid+5.55, w.length)):
        w.panel((a+b)/2, 0, b-a, 1.15, granite, .05)
    w.arch(mid, .05, 4.7, 9.5, glass("34434b"), .04, 14 if m.detail else 8)
    w.panel(mid, .1, 2.0, 2.75, warm("87908c"), .09)
    arch_ring(m, w, mid, 0, 2.35, 7.2, .42, .20, pale)
    w.box(mid, 9.45, .75, .5, 1.25, pale, .22)
    for x in (mid-4.5, mid+4.5):
        w.arch(x, .05, 2.0, 4.35, glass("38444a"), .04, 10 if m.detail else 6)
        arch_ring(m, w, x, 0, 1.0, 3.4, .26, .16, pale)
        w.panel(x, 8.15, 1.6, 1.6, pale, .10)
        disc(m, w, x, 8.95, .56, .15, glass("2f3b42"))
    if m.detail:
        for x in (-.8, .8):
            w.panel(mid+x, .05, .09, 9, frame, .12)
        for z in (2.95, 6.3):
            w.panel(mid, z, 4.6, .12, frame, .13)
        for i in range(13):
            # Flat wedge stones, alternating like the banded surround.
            t, u = pi*(i+.07)/13, pi*(i+.93)/13
            m.quad(*[w.pt(mid+r*cos(q), 7.2+r*sin(q), .09) for r, q in
                     ((2.8, t), (3.55, t), (3.55, u), (2.8, u))],
                   "b9a08a" if i % 2 else pale)
    m.light(*w.xy(mid, 1.8), 3.2, 6, "ffd49a")


def second_floor(m, w):
    mid = w.length/2
    w.box(mid, 11.25, w.length, .3, .5, pale, .12)
    for i, (x, wide) in enumerate(((mid-4.5, 1.2), (mid-1.45, 1.05), (mid, 1.35),
                                   (mid+1.45, 1.05), (mid+4.5, 1.2))):
        opening(m, w, x, 12.3, wide, 2.15, 3+i)
    w.panel(mid, 14.95, w.length-.4, 1.0, pale, .08)
    if m.detail:
        for i in range(7):
            # Plain medallions stand in for the carved garland frieze.
            w.box(mid+(i-3)*1.75, 15.12, .42, .24, .62, trim, .12)
        for i in range(27):
            w.box(.25+i*(w.length-.5)/26, 15.98, .2, .3, .2, trim, .2)
    w.box(mid, 16.18, w.length+.3, .9, .3, trim, .4)
    w.box(mid, 16.48, w.length+.6, 1.2, .3, pale, .5)


def street_front(m, w):
    banking_hall(m, w)
    second_floor(m, w)
    mid, step = w.length/2, 2.95
    for f in range(13):
        z = SHAFT+f*FLOOR
        for b in range(4):
            opening(m, w, mid+(b-1.5)*step, z+.85, 1.3, 2.05, 17+f*5+b, f != 11)
    # Two-storey piers and scrolled brackets below the fifth-floor balcony.
    balcony = SHAFT+2*FLOOR
    for b in range(5):
        x = mid+(b-2)*step
        w.box(x, SHAFT-.2, .62, .3, balcony-SHAFT-.7, pale, .14)
        w.box(x, balcony-.95, .5, .8, .8, trim, .38)
    w.box(mid, balcony-.15, w.length-.2, 1.1, .3, pale, .53)
    if m.detail:
        w.box(mid, balcony+.85, w.length-.2, .26, .16, pale, .9)
        for i in range(29):
            x = .3+i*(w.length-.6)/28
            w.box(x, balcony+.15, .34 if i % 7 == 0 else .15, .16, .7, trim, .9)
    else:
        w.box(mid, balcony+.15, w.length-.2, .2, .86, trim, .9)
    # The thirteenth-floor sill course and the two-storey top order.
    w.box(mid, SHAFT+10*FLOOR+.2, w.length, .3, .22, pale, .12)
    top = SHAFT+11*FLOOR
    w.box(mid, top+.12, w.length+.2, .5, .38, pale, .2)
    for b in range(5):
        w.box(mid+(b-2)*step, top+.5, .85, .34, 6.2, stone, .16)
    if m.detail:
        for b in range(4):
            w.panel(mid+(b-1.5)*step, top+3.05, 1.5, .95, clay, .07)
            w.panel(mid+(b-1.5)*step, top+3.3, 1.1, .45, trim, .10)


def crown(m, w):
    mid = w.length/2
    w.box(mid, 61.75, w.length+.15, .5, .55, pale, .2)
    if m.detail:
        for i in range(15):
            w.box(.35+i*(w.length-.7)/14, 62.3, .32, .85, .38, trim, .42)
    w.box(mid, 62.68, w.length+.5, 1.2, .42, pale, .5)
    w.box(mid, 63.1, w.length+.7, 1.4, .25, trim, .55)
    w.box(mid, 63.35, w.length, .4, .85, stone, -.2)
    w.box(mid, 63.35, 1.3, .55, 1.3, pale, .05)


def party_walls(m, walls):
    # Three bays return west, facing the low front of the neighboring block.
    for f in range(4, 13):
        z = SHAFT+f*FLOOR+.85
        for b in range(3):
            opening(m, walls[5], walls[5].length-1.5-b*2.3, z, 1.15, 2.0, 101+f*7+b*3)
            if f > 7:
                opening(m, walls[1], 1.05+b*1.75, z, 1.0, 2.0, 211+f*5+b*7)
        if m.detail and f == 11:
            for b in range(3):
                walls[5].panel(walls[5].length-1.5-b*2.3, z+2.4, 1.25, .8, clay, .07)
    # Rear rooms look over the step and light court.
    for f in range(13):
        z = SHAFT+f*FLOOR+.85
        for b in range(3):
            if z > REAR:
                opening(m, walls[4], 1.5+b*2.8, z, 1.25, 2.0, 307+f*5+b*3, False)
            opening(m, walls[3], 1.5+b*2.7, z, 1.2, 2.0, 401+f*7+b*5, False)


def parapet(m):
    for x, y, w, d, h in ((W+.17, -15.8, .34, 7.6, 1.6), (E-.17, -15.8, .34, 7.6, 1.6),
                          (W+.17, .15, .34, 24.3, .7), (E-.17, -4.1, .34, 15.8, .7),
                          (2.23, 8.05, .34, 8.5, .7), (-1.9, 12.13, 7.92, .34, .7)):
        m.box(x, y, DECK, w, d, h, side, top=trim, bottom=False)


def rooftop(m):
    # Lidar steps, regularized into a stair housing, plant room and tower.
    m.box(-4.05, -7, DECK, 2.3, 10, 4.4, side, top=tar, bottom=False)
    m.box(4.45, -8.1, DECK, 2.8, 7.8, 6.7, side, top="c9cac5", bottom=False)
    a, b, y0, y1, z = -2.9, 3.05, -12, -4.2, 72
    room_ring = [(a, y0), (b, y0), (b, y1), (a, y1)]
    m.prism(room_ring, DECK, z, side, cap=False)
    c = .6
    m.tri((a, y0, z), (b, y0, z), (c, y0, 73.3), side)
    m.tri((b, y1, z), (a, y1, z), (c, y1, 73.3), side)
    m.quad((a, y0, z), (c, y0, 73.3), (c, y1, 73.3), (a, y1, z), tar)
    m.quad((c, y0, 73.3), (b, y0, z), (b, y1, z), (c, y1, 73.3), tar)
    front = m.walls(room_ring)[0]
    front.panel(front.length/2, 69.2, 3.4, 1.35, clay, .05)
    m.box(4.5, -4.0, DECK, 2.8, .35, 9.8, side, bottom=False)
    m.box(.4, -2.35, DECK, 11, 2.95, 5.6, dark, top=tar, bottom=False)
    # Twin-fan cooling tower on an open steel stand.
    for x in (-.4, 5.4):
        for y in (0, 3.0):
            m.box(x, y, DECK, .28, .28, 5.6, dark, top=False, bottom=False)
    m.box(2.5, 1.5, 68.2, 6.4, 3.5, 3.0, steel, top=dark)
    for x in (.9, 4.1):
        m.column(x, 1.5, 71.2, 1.38, .5, steel, 16 if m.detail else 8, cap=dark)
        if m.detail:
            m.column(x, 1.5, 71.7, .3, .08, steel, 8)
            for i in range(3):
                m.box(x, 1.5, 71.7, 2.5, .2, .04, steel, i*pi/3, bottom=False)
    m.box(-3.3, 1.2, DECK, 3.2, 3, 3.4, dark, top=steel, bottom=False)
    m.box(-1.6, 7.8, DECK, 2.2, 1.9, .9, "8b8178", bottom=False)
    if m.detail:
        for i in range(5):
            m.box(2.5, -.27, 68.5+i*.52, 6, .06, .18, dark, bottom=False)
        for x, y in ((-3.5, -17), (0, -15.2), (3.9, -16.6)):
            m.box(x, y, DECK, .8, .8, .7, steel, bottom=False)


def build(m):
    walls = m.walls(BODY)
    for i, w in enumerate(walls):
        tint = stone if i == 0 else side
        m.quad(w.pt(0, 0, 0), w.pt(w.length, 0, 0),
               w.pt(w.length, DECK, 0), w.pt(0, DECK, 0), tint)
    m.cap(BODY, DECK, "a8a49c")
    m.prism(TAIL, 0, 10.7, side, cap=tar)
    m.box(-1.9, 14, 10.7, 8.6, 3.4, REAR-10.7, side, top=tar, bottom=False)
    m.box(-4.1, 16.7, 10.7, 4.2, 2, 14.8, side, top=tar, bottom=False)
    street_front(m, walls[0])
    party_walls(m, walls)
    parapet(m)
    crown(m, walls[0])
    rooftop(m)
