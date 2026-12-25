"""Memorial Stadium, Clemson University.

The local frame follows the field. +X runs toward the grass hill at the east
end and +Y toward the north stands. Heights start at the mapped field level.
"""
from math import atan2, cos, hypot, pi, sin

from art import (
    along, brick, circle, curtain, display, edges, glass, lit, metal, rectangle, seats, turf,
)

PLACE = dict(
    name="Memorial Stadium", at=[-82.84318689, 34.67874337], angle=14.2,
    group="attraction", order=1, view=[-10, 0, 14, 17.05, 50, -58], detail=130,
    replace=[], anchor=[-126.7, -.5, 42.5],
    area=[(-134, -60), (-88, -106), (0, -120), (84, -104), (99, -40), (99, 40),
          (94, 104), (0, 124), (-98, 104), (-134, 50)],
)

FLOOR = 3.25  # The real field is at 0. See source.json for the terrain reason.
RIM = FLOOR + 1.15
CONCRETE = "c9c1b2"
SHADE = "9d968a"
CREAM = "e3d8c2"
BRICK = brick("a9614a")
SILVER = seats("e2e1dc")
ORANGE = seats("df7a3b")
STEEL = metal("8d979d")
DARK = "3f4144"


def north(u): return 84.6 - .0024*u*u
def north_back(u): return 121.6 - .0022*u*u
def south(u): return -85.2 + .0022*u*u
def south_back(u): return -118.2 + .0021*u*u


def mix(a, b, t): return a + (b-a)*t


def rake(m, front, back, tint, rows):
    """Seats rise from front to back. Points are (x,y,z), clockwise round the bowl."""
    n = rows if m.detail else 1
    for (a, b), (p, q) in zip(zip(front, front[1:]), zip(back, back[1:])):
        for i in range(n):
            s, t = i/n, (i+1)/n
            l, r, u, v = along(a, p, s), along(b, q, s), along(a, p, t), along(b, q, t)
            if n > 1:
                m.quad(l, r, (r[0], r[1], v[2]), (l[0], l[1], u[2]), tint)
                l, r = (l[0], l[1], u[2]), (r[0], r[1], v[2])
            m.quad(l, r, v, u, tint)
            if n > 1 and a == front[0]:
                m.tri(along(a, p, s), l, u, CONCRETE)
            if n > 1 and b == front[-1]:
                m.tri(r, along(b, q, s), v, CONCRETE)


def drop(m, path, z, tint):
    """A wall below a line, facing the right of travel."""
    for a, b in zip(path, path[1:]):
        m.quad((a[0], a[1], z), (b[0], b[1], z), b, a, tint)


def aisle(m, a, b, width, tint="a9a69f", lift=.5, s=0, t=1):
    a, b = along(a, b, s), along(a, b, t)
    d = hypot(b[0]-a[0], b[1]-a[1])
    x, y = -(b[1]-a[1])/d*width/2, (b[0]-a[0])/d*width/2
    m.quad((a[0]+x, a[1]+y, a[2]+lift), (a[0]-x, a[1]-y, a[2]+lift),
           (b[0]-x, b[1]-y, b[2]+lift), (b[0]+x, b[1]+y, b[2]+lift), tint)


def field(m):
    apron = [(-58, -30), (-45, -33.4), (-30, -36.2), (-15, -38), (0, -38.5), (15, -38), (30, -36.2),
             (45, -33.4), (58, -30), (62, -27), (64.5, -22.5), (65.5, -17), (65.5, 18.5), (64.5, 23.5),
             (62, 27.5), (58, 30)]
    apron += [(-u, v) for u, v in [(-45, 33.4), (-30, 36.2), (-15, 38), (0, 38.5), (15, 38),
                                   (30, 36.2), (45, 33.4), (58, 30)]]
    apron += [(-62.5, 28), (-66, 40), (-77, 26.5), (-66, 25), (-66, -25), (-77, -26.5), (-66, -40), (-62.5, -28)]
    grass = rectangle(0, 0, 116.6, 56.2)
    m.cap(apron, FLOOR, "55694f", [grass[::-1]])
    for i in range(10):
        m.cap(rectangle(-41.148+i*9.144, 0, 9.144, 48.77), FLOOR, turf("5b8d4a" if i % 2 else "669a52"))
    for s in (-1, 1):
        m.cap(rectangle(s*50.292, 0, 9.144, 48.77), FLOOR, turf("d37a3c"))
        m.cap(rectangle(s*56.58, 0, 3.44, 56.2), FLOOR, turf("5f924d"))
        m.cap(rectangle(0, s*26.24, 109.72, 3.72), FLOOR, turf("5f924d"))
    white = "f4f1e4"
    z = FLOOR+.09
    for i in range(-10, 11):
        m.cap(rectangle(i*4.572, 0, .42 if i % 5 == 0 else .26, 48.77), z, white)
    for s in (-1, 1):
        m.cap(rectangle(s*55.2, 0, .7, 50.2), z, white)
        m.cap(rectangle(0, s*24.75, 109.7, .7), z, white)
        # Posts stand at the surveyed bases. Upright height is the standard 35 ft.
        x = s*55.6
        gold = "f0cf45"
        m.wire((x, 0, FLOOR), (x, 0, FLOOR+3.05), .15, gold)
        m.wire((x, -2.82, FLOOR+3.05), (x, 2.82, FLOOR+3.05), .12, gold)
        for y in (-2.82, 2.82):
            m.wire((x, y, FLOOR+3.05), (x, y, FLOOR+13.7), .1, gold)
    if m.detail:
        for i in range(-49, 50):
            if i % 5:
                for y in (-6.1, 6.1):
                    m.cap(rectangle(i*.9144, y, .16, .7), z, white)


def lower(m):
    N = [-58, -45, -30, -15, 0, 15, 30, 45, 58]
    fn = [(u, 38.5-.00253*u*u, RIM) for u in N]
    bn = [(u*1.33, north(u*1.33), 18.7) for u in N]
    fs = [(-x, -y, z) for x, y, z in fn]
    bs = [(-u*1.26, south(u*1.26), 19) for u in N]
    for front, back in ((fn, bn), (fs, bs)):
        rake(m, front, back, SILVER, 13)
        drop(m, front, FLOOR, "8a5748")
        for end, sign in ((0, 1), (-1, -1)):
            a, b = front[end], back[end]
            line = [b, a] if sign > 0 else [a, b]
            drop(m, line, 5, CONCRETE)
        if m.detail:
            for (a, b), (p, q) in zip(zip(front, front[1:]), zip(back, back[1:])):
                for t in (0, .5):
                    if t or a != front[0]:
                        aisle(m, along(a, b, t), along(p, q, t), 1.2)
                aisle(m, along(a, b, .25), along(p, q, .25), 1.9, DARK, .75, .72, .81)
                aisle(m, along(a, b, .75), along(p, q, .75), 1.9, DARK, .75, .72, .81)

    # The lower corners stop at plaza level. A planted slope closes the east end.
    ne = ([(58, 30, RIM), (62, 27.5, RIM), (64.5, 23.5, RIM), (65.5, 18.5, RIM)],
          [(72.7, 61, 15), (82, 50, 11.8), (88.5, 34, 10.2), (92, 18.5, 9.2)])
    se = ([(65.5, -17, RIM), (64.5, -22.5, RIM), (62, -27, RIM), (58, -30, RIM)],
          [(92, -17, 9.2), (88.5, -32, 10), (83, -45, 11.6), (69, -61, 15)])
    west = ([(-66, -25, RIM), (-66, 0, RIM), (-66, 25, RIM)],
            [(-88.5, -25, 9), (-89.3, 0, 8.6), (-88.5, 25, 9)])
    nw = ([(-77, 26.5, 7), (-66, 40, 7.4), (-62.5, 28, RIM), (-58, 30, RIM)],
          [(-88.5, 25, 9), (-83, 50, 11.6), (-75, 61, 14.6), (-72.7, 61, 15)])
    sw = ([(-58, -30, RIM), (-62.5, -28, RIM), (-66, -40, 7.4), (-77, -26.5, 7)],
          [(-69, -61, 15), (-75, -61, 14.6), (-83, -50, 11.6), (-88.5, -25, 9)])
    for k, (front, back) in enumerate((ne, se, west, nw, sw)):
        rake(m, front, back, SILVER, 6)
        drop(m, front, FLOOR, "8a5748")
        # The outer edge steps down to the plaza.
        drop(m, back[::-1], 0 if k < 2 else 8, CREAM)
        if m.detail:
            for a, b in list(zip(front, back))[1:-1]:
                aisle(m, a, b, 1.1)
    for a, b, d, e in (((-66, 25), (-77, 26.5), RIM, 7), ((-77, -26.5), (-66, -25), 7, RIM)):
        m.quad((*a, FLOOR), (*b, FLOOR), (*b, e), (*a, d), "8a5748")
    for a, b, p, q in (((-66, 25, RIM), (-77, 26.5, 7), (-88.5, 25, 9), 1),
                       ((-66, -25, RIM), (-77, -26.5, 7), (-88.5, -25, 9), 0)):
        m.tri(*((a, p, b) if q else (a, b, p)), SILVER)
    hill = [(65.5, 18.5, RIM), (65.5, -17, RIM)], [(92, 18.5, 9), (92, -17, 9)]
    m.quad(hill[0][0], hill[0][1], hill[1][1], hill[1][0], turf("8f9a5c"))
    drop(m, hill[0], FLOOR, "8a5748")
    drop(m, hill[1][::-1], 0, CREAM)
    # Raised central club seating and the locker room entrance below it.
    m.box(-70, 0, FLOOR, 8.4, 8.5, 3.1, CONCRETE, top="aaa69c")
    m.wall((-65.8, -3.2), (-65.8, 3.2)).panel(3.2, FLOOR+.1, 6.4, 2.6, DARK, .1)


def upper(m, sign):
    """Sideline deck, its suite level, concrete frames and enclosed concourse."""
    if sign > 0:
        f, b, x0, x1, y0, y1, z0, z1, top = north, north_back, -83, 79.5, -96.5, 92, 30.5, 53.7, 55.5
    else:
        f, b, x0, x1, y0, y1, z0, z1, top = south, south_back, -76, 72.5, -87, 82, 29.4, 49, 50.6
    n = 12
    ts = [i/n for i in range(n+1)]
    if sign < 0:
        ts = ts[::-1]
    front = [(mix(x0, x1, t), f(mix(x0, x1, t)), z0) for t in ts]
    back = [(mix(y0, y1, t), b(mix(y0, y1, t)), z1) for t in ts]
    rake(m, front, back, SILVER, 13)
    lip = [(x, y, z0+.7) for x, y, _ in front]
    drop(m, lip, z0-2, CONCRETE)
    # The parapet has an outer face and a visible inner return.
    crest = [(x, y, top) for x, y, _ in back]
    drop(m, crest, z1, CONCRETE)
    drop(m, crest[::-1], z1-2, CONCRETE)
    under = [(x, y, z0-2) for x, y, _ in front], [(x, y, z1-2) for x, y, _ in back]
    for i in range(n):
        m.quad(under[0][i+1], under[0][i], under[1][i], under[1][i+1], SHADE)
    for i, order in ((0, 1), (n, -1)):
        a, c = front[i], back[i]
        p = [(a[0], a[1], z0-2), (c[0], c[1], z1-2), (c[0], c[1], top), (a[0], a[1], z0+.7)]
        m.quad(*(p[::-1] if order > 0 else p), CONCRETE)

    def span(t, z):
        return [(*along(front[i][:2], back[i][:2], t), z) for i in range(n+1)]
    # Glazed suites sit under the overhang and carry an unlettered ribbon board.
    inner = span(.07, z0-2)
    for i, (p, q) in enumerate(zip(inner, inner[1:])):
        m.quad((*p[:2], 18.4), (*q[:2], 18.4), q, p, curtain("56636b"))
    # Walkway behind the last row of the lower stand.
    rear = [(u*k, f(u*k)) for k in ((1.33,) if sign > 0 else (1.26,))
            for u in (-58, -45, -30, -15, 0, 15, 30, 45, 58)]
    walk = rear+[p[:2] for p in (inner[::-1] if sign > 0 else inner)]
    m.cap(walk if area(walk) > 0 else walk[::-1], 18.5, "b5aea1")
    board = [(x, y-sign*.12, z0-.2) for x, y, _ in front]
    drop(m, board, z0-1.7, display("b0532f"))
    # The concourse follows the same curve, set in from the outer rows.
    outer = span(.56, 23.2)
    wall = [p[:2] for p in outer][::-1]
    drop(m, outer[::-1], 0, CONCRETE)
    for i in range(n):
        m.quad((*inner[i][:2], 23.2), (*inner[i+1][:2], 23.2), outer[i+1], outer[i], SHADE)
    for i, order in ((0, 1), (n, -1)):
        a, c = inner[i][:2], outer[i][:2]
        q = [(*c, 0), (*a, 0), (*a, 23.2), (*c, 23.2)]
        m.quad(*(q if order > 0 else q[::-1]), CONCRETE)
    # Slab edges, open bays, brick base and the deep columns below the raker beams.
    for i, (p, q) in enumerate(zip(wall, wall[1:])):
        w = m.wall(p, q)
        mid = w.length/2
        w.panel(mid, 0, w.length, 13.8 if sign > 0 else 15, BRICK, .1)
        w.box(mid, 21.8, w.length+.3, 1.6, 1.5, CREAM, .6)
        if m.detail:
            for k in (0, 1):
                w.panel(w.length*(.25+k/2), 16.1, w.length*.38, 4.3, DARK, .15)
            if i % 3 == 1:
                w.panel(mid, 11.2 if sign > 0 else 13, 4.6, 2.5, DARK, .18)
    for i in range(n+1):
        # Side walls hold the end frames slightly in from the raker faces.
        a, c = front[i], back[i]
        if i in (0, n):
            j = 1 if i == 0 else n-1
            a, c = along(a, front[j], .07), along(c, back[j], .07)
        t = .56
        x, y = along(a[:2], c[:2], t)
        ang = atan2(c[1]-a[1], c[0]-a[0])
        soffit = mix(z0, z1, t)-2
        m.box(x, y, 23.2, 2.6, 1.15, soffit-23.6, CONCRETE, ang, top=False, bottom=False)
        # A tapered raker continues outside the column to the last row.
        wx, wy = -sin(ang)*.5, cos(ang)*.5
        ex, ey = along(a[:2], c[:2], .985)
        ez = mix(z0, z1, .985)-2
        l, r = (x+wx, y+wy), (x-wx, y-wy)
        el, er = (ex+wx, ey+wy), (ex-wx, ey-wy)
        m.quad((*r, soffit-2.6), (*er, ez-.7), (*er, ez), (*r, soffit), CONCRETE)
        m.quad((*el, ez-.7), (*l, soffit-2.6), (*l, soffit), (*el, ez), CONCRETE)
        m.quad((*l, soffit-2.6), (*el, ez-.7), (*er, ez-.7), (*r, soffit-2.6), CONCRETE)
    if m.detail:
        for i in range(n):
            for t in (0, .5):
                if i or t:
                    aisle(m, along(front[i], front[i+1], t), along(back[i], back[i+1], t), 1.1)
            p, q = along(front[i], front[i+1], .25), along(back[i], back[i+1], .25)
            aisle(m, p, q, 1.8, DARK, .85, .05, .11)
    # Slender finials stand along the rear parapet.
    for i in range(0, n+1, 1 if sign > 0 else 2):
        x, y = along(front[i][:2], back[i][:2], .995)
        m.wire((x, y, top), (x, y, top+4.4), .1, "d5d5cc")


def arc(k, u, ends, n):
    return [(u+k*v*v, v) for v in (mix(-ends, ends, i/n) for i in range(n+1))]


def club(m):
    """West concourse, curved club building and its canopy."""
    deck = [(-128, -31), (-119, -38), (-119, -77), (-90, -80), (-79, -74), (-69, -61), (-75, -61),
            (-83, -50), (-88.5, -25), (-89.3, 0), (-88.5, 25), (-83, 50), (-75, 61), (-72.7, 61),
            (-79, 70), (-89, 80), (-98, 76), (-112, 68), (-116, 54), (-125, 46), (-128, 27)]
    m.prism(deck[::-1] if area(deck) < 0 else deck, 0, 11.2, CREAM, "bdb4a4")
    # Street arcade. Brick piers and blank gates under a pale band.
    for y0, y1, n in ((5.6, 41, 6), (-30, -6.6, 4)):
        m.box(-130.85, (y0+y1)/2, 0, 5.9, y1-y0, 7.2, BRICK, top="bdb4a4", bottom=False)
        street = m.wall((-133.8, y1), (-133.8, y0))
        street.box(street.length/2, 5.6, street.length, .5, 1.7, CREAM, .2)
        for i in range(n):
            street.panel(street.length*(i+.5)/n, .15, 3.7, 4.5, DARK, .1)
    for p, q in (((-128, 27), (-128, -31)), ((-119, -38), (-119, -77)), ((-125, 46), (-128, 27)),
                 ((-116, 54), (-125, 46)), ((-112, 68), (-116, 54))):
        w = m.wall(p, q)
        w.panel(w.length/2, 0, w.length, 8.9, BRICK, .12)
        if m.detail:
            w.panel(w.length/2, 11.2, w.length, 1.05, metal("565c60"), .02)

    n = 12
    inner, front, rear = arc(.0048, -86.2, 43, n), arc(.0045, -97, 60, n), arc(.0039, -106, 62, n)
    hall = front[::-1]+rear
    hall = hall if area(hall) > 0 else hall[::-1]
    m.prism(hall, 11.2, 25.5, BRICK, "c9c8c1")
    # Club glazing faces the field behind seats. Pale bands divide the brick rear.
    for a, b in zip(front, front[1:]):
        w = m.wall(a, b)
        w.panel(w.length/2, 20.4, w.length, 5, curtain("5d7883"), .1)
        w.panel(w.length/2, 11.2, w.length, 6, DARK, .1)
    for i, (a, b) in enumerate(zip(rear[::-1], rear[::-1][1:])):
        w = m.wall(a, b)
        for z, h in ((11.2, .8), (16.7, .9), (24, 1.6)):
            w.panel(w.length/2, z, w.length, h, CREAM, .14)
        if i % 2 == 0:
            w.panel(w.length/2, 18.2, w.length*.62, 4.8, curtain("5a8b98"), .12)
        elif m.detail:
            w.panel(w.length/2, 20.6, w.length, .5, CREAM, .12)
    # The balcony tapers toward the boards at its two ends.
    a = [(x, y, 16.8) for x, y in inner]
    b = [(x-.4, y*1.08, 20.6) for x, y in arc(.0045, -96.2, 43, n)]
    # South to north keeps the back of the balcony on the left.
    rake(m, a, b, ORANGE, 5)
    drop(m, [(x, y, 17.9) for x, y, _ in a], 15.2, display("c96435"))
    for i in range(n):
        m.quad((*a[i+1][:2], 15.2), (*a[i][:2], 15.2), (*b[i][:2], 16.6), (*b[i+1][:2], 16.6), SHADE)
    # Canopy with outriggers, blank flags and its slight central overhang.
    c = arc(.0048, -86.4, 45, n)
    d = arc(.0045, -98.2, 48, n)
    roof = c+d[::-1]
    roof = roof if area(roof) > 0 else roof[::-1]
    m.prism(roof, 27.5, 28.2, metal("aeb4b5"), bottom=True)
    for i in range(n+1):
        p, q = c[i], d[i]
        if m.detail:
            m.beam((*along(p, q, .82), 20.6), (*along(p, q, .1), 27.5), .2, STEEL, 4)
            m.beam((*q, 25.5), (*q, 27.5), .2, STEEL, 4)
        flag(m, *along(p, q, .22), 28.2, 6.2, ("d9702f", "f2eee2", "66508a")[i % 3])
    for s in (-1, 1):
        # Stair ends and unmarked video boards.
        m.box(-84.8, s*55.5, 11.2, 8, 8.5, 12.1, BRICK, s*.52, top="c9c8c1", bottom=False)
        # Each wall runs south to north, so its outer face looks to the field.
        w = m.wall((-79.8, 45.4), (-84.2, 53.6)) if s > 0 else m.wall((-84.2, -53.6), (-79.8, -45.4))
        w.box(w.length/2, 14.8, w.length+.6, .8, 8.6, STEEL)
        w.panel(w.length/2, 15.3, w.length-.3, 7.6, display("c25a34"), .5)

    # Rear lobby, plant rooms and link to the oculus.
    wing = rectangle(-113.2, -.5, 15.4, 41)
    m.prism(wing, 11.2, 25.4, BRICK, "c9c8c1")
    for w in m.walls(wing):
        if w.sn > .5:
            continue
        for z, h in ((11.2, .9), (16.2, .9), (24, 1.4)):
            w.panel(w.length/2, z, w.length, h, CREAM, .12)
        w.panel(w.length/2, 12.5, w.length*.94, 3.1, curtain("669aa5"), .1)
        k = 4 if w.length > 30 else 1
        for i in range(k):
            s = w.length*(i+.5)/k
            w.panel(s, 17.6, 4.2, 6, curtain("5a8b98"), .1)
            if m.detail:
                w.panel(s, 20.4, 4.2, .3, "d9d8cf", .16)
    for y in (20.8, -22.6):
        m.box(-111.6, y, 11.2, 10.6, 6.8, 18, BRICK, bottom=False, top="c9c8c1")
        for z in (17, 23.8, 28.3):
            m.box(-111.6, y, z, 10.8, 7, .9, CREAM, bottom=False)
    m.box(-112.4, -.8, 25.4, 16.6, 11.8, 5, metal("b9bfc1"), bottom=False)


def area(ring):
    return sum(a*d-b*c for (a, b), (c, d) in edges(ring))/2


def oculus(m):
    """Two facing shells with a sloping crown, open on the street and field axes."""
    x, y, r = -126.7, -.5, 6.2
    skin, liner = metal("c7ced2"), "a9b0b4"
    n = 9 if m.detail else 6
    gap = .27

    def crown(a): return 36.1+4.9*cos(a)
    for start in (gap, pi+gap):
        aa = [start+(pi-2*gap)*i/n for i in range(n+1)]
        for a, b in zip(aa, aa[1:]):
            p, q = [(x+r*cos(t), y+r*sin(t)) for t in (a, b)]
            u, v = [(x+(r-.55)*cos(t), y+(r-.55)*sin(t)) for t in (a, b)]
            m.quad((*p, 0), (*q, 0), (*q, crown(b)), (*p, crown(a)), skin)
            m.quad((*v, 19), (*u, 19), (*u, crown(a)), (*v, crown(b)), liner)
            m.quad((*p, crown(a)), (*q, crown(b)), (*v, crown(b)), (*u, crown(a)), skin)
        for t, order in ((aa[0], 1), (aa[-1], -1)):
            p, u = [(x+k*cos(t), y+k*sin(t)) for k in (r, r-.55)]
            q = [(*u, 0), (*p, 0), (*p, crown(t)), (*u, crown(t))]
            m.quad(*(q if order > 0 else q[::-1]), skin)
    m.cap(circle(x, y, r-.5, 18), 19.2, "9da4a7")
    w = m.wall((x-r+.55, y+1.9), (x-r+.55, y-1.9))
    w.panel(1.9, 15.5, 3.8, 3.7, "a7adaf", 0)
    # A blank screen and visitor balcony sit in the opening.
    w.panel(1.9, 22.3, 3.4, 5.6, glass("536a75"), 0)
    w.box(1.9, 19.2, 4.6, 1.6, 1.1, "cdd2d3", .3)
    # Pale portal with an orange reveal.
    g = m.wall((x-r-.7, y+4.4), (x-r-.7, y-4.4))
    for s in (1, 7.8):
        g.box(s, 0, 2, 3.2, 15.4, skin, -1)
    g.box(4.4, 13.4, 4.8, 3.2, 2, skin, -1)
    g.panel(4.4, .1, 4.8, 13.3, "df6a2d", -.5)
    g.panel(4.4, .1, 3, 11, curtain("51666f"), -.4)


def flag(m, x, y, z, h, tint):
    m.wire((x, y, z), (x, y, z+h), .09, "e0e0d8")
    if m.detail:
        a, b = (x, y, z+h-.1), (x+1.1, y+1.9, z+h-.35)
        c, d = (x+1.1, y+1.9, z+h-1.65), (x, y, z+h-1.5)
        m.quad(d, c, b, a, tint)
        m.quad(a, b, c, d, tint)


def lights(m):
    """Four surveyed clusters, each with two tall masts facing the field."""
    for x, y, a, base, top in ((-91.4, 71.2, .96, 8, 59), (86.6, 74.6, 2.18, 8, 61),
                               (-82.2, -70.6, 2.27, 8, 62), (77.9, -72.2, .84, 8, 61.5)):
        for s in (-3.2, 3.2):
            u, v = x+s*cos(a), y+s*sin(a)
            m.beam((u, v, 0), (u, v, top-1), .42, STEEL, 6 if m.detail else 4, .25)
            w = m.wall((u-2.4*cos(a), v-2.4*sin(a)), (u+2.4*cos(a), v+2.4*sin(a)))
            if w.sn*-x-w.cs*-y < 0:
                w = m.wall(w.b, w.a)
            w.box(2.4, top-6, 4.8, .5, 6, "626a6e")
            if m.detail:
                for i in range(4):
                    w.panel(2.4, top-5.75+i*1.45, 4.4, .75, lit("fff3da"), .32)
            else:
                w.panel(2.4, top-5.6, 4.4, 3, lit("fff3da"), .32)
            m.light(*w.xy(2.4, 1), top-3, 15, "fff0d2")
        if m.detail:
            m.beam((x-3.2*cos(a), y-3.2*sin(a), 45), (x+3.2*cos(a), y+3.2*sin(a), 45), .15, STEEL, 4)


def videoboard(m):
    """The 2022 board. Published size on the surveyed site of its predecessor."""
    x, y = 95.6, .5
    m.box(x, y, 14.1, 2.8, 38.4, 17.2, metal("596168"), top=metal("767f85"))
    west = m.wall((x-1.4, y+19.2), (x-1.4, y-19.2))
    west.panel(19.2, 15.3, 37, 15.2, display("ce5c30"), .12)
    west.panel(4.4, 15.3, 6.8, 15.2, display("60468a"), .2)
    east = m.wall((x+1.4, y-19.2), (x+1.4, y+19.2))
    east.panel(19.2, 14.6, 37.4, 16.2, metal("8a959a"), .1)
    if m.detail:
        for i in range(1, 8):
            east.panel(i*4.8, 14.6, .22, 16.2, "666f74", .18)
        for z in (18.6, 22.7, 26.8):
            east.panel(19.2, z, 37.4, .2, "666f74", .24)
    for i in range(5):
        m.box(x, y-15.6+i*7.8, 0, 1.9, 2.2, 14.1, BRICK, top=False, bottom=False)


def access(m):
    # Footbridges meet the backs of both stands.
    for x, y0, y1, z0, z1, w in ((-1.8, 104, 176.5, 26.8, 22.9, 7), (-1.3, -103, -146, 22.4, 22.9, 6.4)):
        s = 1 if y1 > y0 else -1
        l, r = x-s*w/2, x+s*w/2
        q = [(l, y0, z0), (r, y0, z0), (r, y1, z1), (l, y1, z1)]
        m.quad(*q, "b9b1a2")
        low = [(a, b, c-1.3) for a, b, c in q]
        m.quad(*low[::-1], SHADE)
        for i, j in ((1, 2), (2, 3), (3, 0)):
            p, t = q[i], q[j]
            m.quad(low[i], low[j], (*t[:2], t[2]+1), (*p[:2], p[2]+1), CREAM)
            m.quad((*t[:2], t[2]+1), (*p[:2], p[2]+1), p, t, CREAM)
        for k in ((.4, .69, .975) if s > 0 else (.5,)):
            m.box(x, mix(y0, y1, k), 0, 3.6, 1.2, mix(z0, z1, k)-1.3, CONCRETE, top=False, bottom=False)
    # A stair landing steps down to the northern plaza.
    m.box(-1.8, 178.6, 0, 7, 4.2, 19.1, CONCRETE, top="b9b1a2", bottom=False)
    # Stair and lift tower at the northwest end of the north deck.
    m.box(-100.2, 85.1, 0, 12.2, 7.6, 32.8, CONCRETE, .43, top="cfcac0", bottom=False)
    if m.detail:
        for z in (12, 18, 24):
            m.box(-100.2, 85.1, z, 12.4, 7.8, 2.2, DARK, .43, top=False, bottom=False)


def build(m):
    field(m)
    lower(m)
    upper(m, 1)
    upper(m, -1)
    club(m)
    oculus(m)
    lights(m)
    videoboard(m)
    access(m)
