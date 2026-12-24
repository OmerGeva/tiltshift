"""Empower Field at Mile High. Original geometry fitted to USGS 3DEP returns.

Z = 0 is the sunken pitch. Outside grade is 5 to 13 m above it, so the outer
walls start below the terrain. Every ring is sampled by bearing about the
pitch: E is 0 degrees, N is 90. The west side mirrors the east.
"""
from math import cos, hypot, pi, radians, sin
from art import (along, brick, clear_glass, curtain, display, floodlit, glass, lit,
                 metal, rectangle, seats, turf)

PLACE = dict(name='Empower Field at Mile High', at=[-105.020105, 39.743928], angle=0,
             group='attraction', order=1, view=[0, -4, 12, 16.8, 33, 28], detail=48,
             anchor=[0, 0, 63], replace=[])

SOUTH = -56.                     # the horseshoe opens beyond this bearing
GRASS = 1.95                      # the coarse terrain reaches 1.8 m under the pitch
ROW = 3.05                        # first row, above the field wall
SILVER = metal('c3cad0')
WHITE = 'e3e5e3'
FRAME = metal('dfe3e4')
STEEL = metal('8d979f')
DARK = '4d555d'
CONCRETE = 'cdc8bd'
NAVY = seats('46517a')
NAVY2 = seats('3c476d')

# Smoothed east/west averages of the survey, radii in metres.
CLUB = ((-56, 92), (-45, 86), (-30, 75.5), (-20, 70.5), (0, 67.5), (20, 71), (30, 76),
        (45, 86.5), (60, 95.5), (75, 95), (90, 93))
DECK = ((-56, 98.5), (-45, 94.5), (-30, 83.5), (-20, 79), (0, 76), (20, 78.5), (30, 84),
        (45, 95.5), (60, 103.5), (75, 103), (90, 101))
RIM = ((-56, 119), (-50, 119), (-40, 115.5), (-30, 113), (-20, 111), (0, 109.5), (20, 111.5),
       (30, 113.5), (45, 118.5), (60, 123.5), (75, 128.5), (90, 130.5))
RIM_Z = ((-56, 44.2), (-45, 45.2), (-30, 49.3), (-20, 51), (-8, 52.7), (0, 53), (8, 52.7), (20, 51), (30, 49), (40, 45.8),
         (50, 45), (62, 45.8), (75, 49.1), (83, 50.7), (90, 51.2))
CREST = ((-56, 113.5), (-50, 113), (-40, 108), (-30, 105.5), (-20, 102.5), (0, 100.5), (20, 103),
         (30, 106), (45, 111), (60, 115.5), (70, 120), (80, 122), (90, 122))
CREST_Z = ((-56, 52.8), (-50, 53.2), (-40, 55), (-30, 57.4), (-20, 59.8), (-8, 61.7), (0, 62.1), (8, 61.7), (20, 59.6),
           (30, 56.9), (40, 55), (50, 54.2), (60, 55.5), (70, 56.2), (78, 58), (84, 59.2), (90, 59.7))
OUTER = ((-56, 137.5), (-50, 141), (-45, 142.4), (-40, 142), (-35, 140), (-30, 137), (-25, 133),
         (-20, 126), (-15, 119), (-10, 115.3), (0, 115), (10, 115.3), (15, 119), (20, 127), (25, 133),
         (30, 137), (35, 141), (40, 142.8), (45, 143.4), (50, 143), (55, 141), (60, 136.5),
         (65, 132.5), (70, 131.8), (75, 134), (80, 135.3), (90, 135.3))


def look(table, a):
    if a > 90:
        a = 180-a
    for (p, u), (q, v) in zip(table, table[1:]):
        if a <= q:
            return u+(v-u)*max(0, a-p)/(q-p)
    return table[-1][1]


def at(a, r, z):
    return (r*cos(radians(a)), r*sin(radians(a)), z)


def pitch_wall(a, w=40, d=64, r=18, y=1):
    """Distance to the rounded rectangle around the grass."""
    c, s = abs(cos(radians(a))), sin(radians(a))
    lo, hi = 20, 90
    for _ in range(24):
        t = (lo+hi)/2
        u, v = max(0, t*c-w+r), max(0, abs(t*s-y)-d+r)
        lo, hi = (t, hi) if hypot(u, v) < r else (lo, t)
    return lo


def strip(m, stations, inner, outer, paint):
    """A ring surface, seen from above or from outside. Rows run along it."""
    a = [inner(q) for q in stations]
    b = [outer(q) for q in stations]
    for i in range(len(a)-1):
        m.quad(a[i], b[i], b[i+1], a[i+1], paint) if not (isinstance(paint, type(NAVY)) and paint.kind == 89) \
            else m.quad(a[i+1], a[i], b[i], b[i+1], paint)


def skin(m, stations, low, high, paint):
    """An outward-facing band, wound for counterclockwise bearings."""
    a = [low(q) for q in stations]
    b = [high(q) for q in stations]
    for i in range(len(a)-1):
        m.quad(a[i], a[i+1], b[i+1], b[i], paint)


def inward(m, stations, low, high, paint):
    skin(m, stations[::-1], low, high, paint)


def ray(table, dr=0, z=0, top=None):
    if top is None:
        return lambda a: at(a, look(table, a)+dr, z)
    return lambda a: at(a, look(table, a)+dr, look(top, a)+z)


def football(m):
    white = 'f5f3e6'
    z, y0 = GRASS, 1
    n = 64 if m.detail else 32
    ring = [at(360*i/n, pitch_wall(360*i/n), 0)[:2] for i in range(n)]
    m.cap(ring, z-.1, 'a9aaa2')
    m.cap(rectangle(0, y0, 70, 122), z, turf('4f8544'))
    for j in range(10):
        m.cap(rectangle(0, y0+(j-4.5)*9.144, 48.77, 9.144), z+.1, turf('639a4d' if j % 2 else '588e47'))
    for s in (-1, 1):
        m.cap(rectangle(0, y0+s*50.29, 48.77, 9.144), z+.1, turf('d0683a'))
        m.cap(rectangle(s*25.1, y0, 1.5, 112.7), z+.16, white)
        m.cap(rectangle(0, y0+s*55.6, 48.7, 1.5), z+.16, white)
        gold = 'f0cf55'
        m.beam((0, y0+s*56.9, z), (0, y0+s*56.9, z+3.05), .2, gold, 4)
        m.wire((0, y0+s*56.9, z+3), (0, y0+s*54.9, z+3.05), .13, gold)
        m.wire((-2.82, y0+s*54.9, z+3.05), (2.82, y0+s*54.9, z+3.05), .12, gold)
        for x in (-2.82, 2.82):
            m.wire((x, y0+s*54.9, z+3.05), (x, y0+s*54.9, z+13.7), .11, gold)
    for j in range(-10, 11):
        m.cap(rectangle(0, y0+j*4.572, 48.7, .4 if j % 2 == 0 else .24), z+.17, white)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for x in (-23.6, -2.82, 2.82, 23.6):
                    m.cap(rectangle(x, y0+j*.9144, .7, .15), z+.17, white)


def aisle(m, a, r0, z0, r1, z1, w=.6):
    """A pale stair a hand's breadth above the seating rake."""
    da = [w/r/pi*180 for r in (r0, r1)]
    m.quad(at(a-da[0], r0, z0), at(a-da[1], r1, z1), at(a+da[1], r1, z1), at(a+da[0], r0, z0), 'c9c6c0')


def portal(m, a, r, z, w=2.6, d=2.6, h=1.6):
    x, y, _ = at(a, r, 0)
    m.box(x, y, z-.8, d, w, h+.8, 'd8d5cd', radians(a), bottom=False)


def bowl(m, horseshoe, south):
    """Lower tier all round, with the club tier and upper deck on three sides."""
    closed = horseshoe+south[1:]
    front = {a: pitch_wall(a) for a in closed}
    inward(m, closed, lambda a: at(a, front[a], -.5), lambda a: at(a, front[a], ROW), '35528c')

    strip(m, horseshoe, lambda a: at(a, front[a], ROW), ray(CLUB, 0, 9.4), NAVY)
    inward(m, horseshoe, ray(CLUB, 0, 9.4), ray(CLUB, 0, 14.9), glass('4a5968'))
    # The narrow ribbon board has no lettering.
    inward(m, horseshoe, ray(CLUB, -.4, 14.9), ray(CLUB, -.4, 16.1), lit('c4703c'))
    inward(m, horseshoe, ray(CLUB, -.4, 16.1), ray(CLUB, -.4, 17), WHITE)
    strip(m, horseshoe, ray(CLUB, -.4, 16.8), ray(DECK, 2, 20.4), NAVY2)
    inward(m, horseshoe, ray(DECK, 2, 20.4), ray(DECK, 2, 28.2), glass('46525f'))
    strip(m, horseshoe[::-1], ray(DECK, 0, 28.2), ray(DECK, 2, 28.2), DARK)
    inward(m, horseshoe, ray(DECK, 0, 28.2), ray(DECK, 0, 30.3), WHITE)
    strip(m, horseshoe, ray(DECK, 0, 29.8), ray(RIM, -1.2, -1.9, RIM_Z), NAVY)
    inward(m, horseshoe, ray(RIM, -1.2, -1.9, RIM_Z), ray(RIM, -1.2, 0, RIM_Z), SILVER)
    strip(m, horseshoe, ray(RIM, -1.2, 0, RIM_Z), ray(RIM, 0, 0, RIM_Z), WHITE)

    # South stand. It is lower, and separated from the horseshoe by passages.
    def back(a):
        d = abs(a-270)
        return (127.2, 24.6) if d > 14 else (113.5+13.7*max(0, d-10)/4, 20.2+4.4*max(0, d-10)/4)
    strip(m, south, lambda a: at(a, front[a], ROW), lambda a: at(a, 97, 12.1), NAVY)
    core = [a for a in south if 241 <= a <= 299]
    strip(m, south, lambda a: at(a, 97, 12.1), lambda a: at(a, 100, 13.1), CONCRETE)
    inward(m, core, lambda a: at(a, 100, 13.1), lambda a: at(a, 100, 14.6), WHITE)
    strip(m, core, lambda a: at(a, 100, 14.2), lambda a: at(a, *back(a)), NAVY2)
    wings = [[a for a in core if a <= 256], [a for a in core if a >= 284]]
    for wing in wings:
        skin(m, wing, lambda a: at(a, 128.4, 20.9), lambda a: at(a, 128.4, 25.4), WHITE)
        strip(m, wing, lambda a: at(a, 127.2, 25.4), lambda a: at(a, 128.4, 25.4), WHITE)
        inward(m, wing, lambda a: at(a, 127.2, 24.4), lambda a: at(a, 127.2, 25.4), WHITE)
        skin(m, wing, lambda a: at(a, 114, 15.7), lambda a: at(a, 128.4, 20.9), DARK)
        skin(m, wing, lambda a: at(a, 114, 13), lambda a: at(a, 114, 15.7), brick('8b6557'))
        for a in wing[::1 if m.detail else 3]:
            m.beam(at(a, 115, 13.2), at(a, 125.5, 20), .32, STEEL, 4 if m.detail else 3)
    for a, face in ((core[0], -1), (core[-1], 1)):
        pts = [at(a, 100, 13), at(a, 114, 13), at(a, 128.4, 20.9), at(a, 128.4, 25.4), at(a, 100, 14.6)]
        pts = pts if face < 0 else pts[::-1]
        for i in (1, 2, 3):
            m.tri(pts[0], pts[i], pts[i+1], WHITE)
    # A skin behind the video board closes the middle.
    mid = [a for a in core if 256 <= a <= 284]
    skin(m, mid, lambda a: at(a, 114, 13), lambda a: at(a, 114, 20.2), brick('8b6557'))

    if m.detail:
        for a in horseshoe[::2]:
            c, d, r, rz = (look(t, a) for t in (CLUB, DECK, RIM, RIM_Z))
            f = front[a]
            aisle(m, a, f+.2, ROW+.18, c-.2, 9.56)
            aisle(m, a, c, 17.05, d+1.8, 20.55)
            aisle(m, a, d+.3, 30.1, r-1.5, rz-1.72)
            if SOUTH+2 < a < 180-SOUTH-2:
                portal(m, a, d+5.5, 29.8+(rz-31.7)*5.5/(r-1.2-d))
                portal(m, a, f+(c-f)*.63, ROW+(9.4-ROW)*.63, 3, 3, 1.3)
        for a in core[1:-1:2]:
            r, z = back(a)
            aisle(m, a, 100.2, 14.4, r-.2, z+.16)
        for a in south[1:-1:2]:
            aisle(m, a, front[a]+.2, ROW+.18, 96.8, 12.25)
            portal(m, a, 88, ROW+(12.1-ROW)*(88-front[a])/(97-front[a]), 3, 3, 1.3)


def shell(m, stations):
    """The undulating silver envelope, club lobes and raking upper-deck soffit."""
    fine = stations if m.detail else stations
    skin(m, fine, ray(RIM, .3, -4.8, RIM_Z), ray(RIM, 0, 0, RIM_Z), SILVER)
    skin(m, fine, ray(RIM, -11, 30.4), ray(RIM, .3, -4.8, RIM_Z), DARK)
    strip(m, fine, ray(RIM, -11.2, 30.5), ray(OUTER, 0, 30.5), 'c8cac6')
    # Wavy metal band, glazed galleries leaning out towards it, promenade, base.
    skin(m, fine, ray(OUTER, -.4, 26.8), ray(OUTER, 0, 31.1), SILVER)
    inward(m, fine, ray(OUTER, 0, 30.5), ray(OUTER, 0, 31.1), SILVER)
    skin(m, fine, ray(OUTER, -4.4, 13.5), ray(OUTER, -.5, 26.8), curtain('52636f'))
    strip(m, fine, ray(OUTER, -4.6, 13.6), ray(OUTER, .9, 13.6), CONCRETE)
    skin(m, fine, ray(OUTER, .9, 12.2), ray(OUTER, .9, 13.6), WHITE)
    skin(m, fine, ray(OUTER, -.6, 1), ray(OUTER, -.6, 12.2), brick('8b6557'))
    # Four slightly raised, set-back mechanical roofs on the lobes.
    for lo, hi in ((-55, -24), (23, 53), (127, 157), (204, 235)):
        part = [lo+(hi-lo)*i/8 for i in range(9)]
        skin(m, part, ray(OUTER, -3.2, 30.5), ray(OUTER, -3.2, 34.2), metal('6b747b'))
        strip(m, part, ray(RIM, -4, 34.2), ray(OUTER, -3.2, 34.2), 'd2d3cd')
        for a, s in ((lo, 1), (hi, -1)):
            p, q = look(RIM, a)-4, look(OUTER, a)-3.2
            v = [at(a, p, 30.5), at(a, q, 30.5), at(a, q, 34.2), at(a, p, 34.2)]
            m.quad(*(v if s > 0 else v[::-1]), metal('6b747b'))
    # Blocks tucked under the rim at the middle of the long sides and the north.
    for c, half, low, high in ((0, 7, 107, 113.8), (180, 7, 107, 113.8), (90, 9, 127, 132.8)):
        part = [c-half+half*2*i/4 for i in range(5)]
        skin(m, part, lambda a: at(a, high, 30.5), lambda a: at(a, high, 38.8), SILVER)
        strip(m, part, lambda a: at(a, low, 38.8), lambda a: at(a, high, 38.8), 'c8cac6')
        for a, s in ((part[0], 1), (part[-1], -1)):
            v = [at(a, low, 30.5), at(a, high, 30.5), at(a, high, 38.8), at(a, low, 38.8)]
            m.quad(*(v if s > 0 else v[::-1]), SILVER)
    # Open ends of the horseshoe: a pale wedge above a flat silver lobe wall.
    for a, s in ((stations[0], 1), (stations[-1], -1)):
        c, d, r, rz, o = (look(t, a) for t in (CLUB, DECK, RIM, RIM_Z, OUTER))

        def fan(points, paint):
            points = points if s > 0 else points[::-1]
            hub = points[0]
            for p, q in zip(points[1:], points[2:]):
                m.tri(hub, p, q, paint)
        fan([at(a, d, 28.2), at(a, r-11, 30.4), at(a, r+.3, rz-4.8), at(a, r, rz), at(a, r-1.2, rz), at(a, d, 30.3)], WHITE)
        fan([at(a, d+2, 13), at(a, o-4.4, 13), at(a, o-.4, 26.8), at(a, o, 31.1), at(a, d+2, 30.4)], SILVER)
        fan([at(a, c, 9), at(a, d+2, 9), at(a, d+2, 20.4), at(a, c, 16.8)], brick('8b6557'))
        fan([at(a, d, 2), at(a, o-.6, 2), at(a, o-.6, 13.6), at(a, d, 13.6)], brick('8b6557'))
        if m.detail:
            for k in (2, 9, 16):
                m.beam(at(a-s*.4, d+k, 13), at(a-s*.4, d+k+3, 29), .35, STEEL, 4)

    if m.detail:
        # White steel grid on the bulging glass. Two uprights to a segment.
        for k in range(1, 7):
            t = k/7
            skin(m, fine, ray(OUTER, -4.2+3.9*t, 13.32+13.3*t), ray(OUTER, -4.2+3.9*t, 13.68+13.3*t), FRAME)
        for p, q in zip(fine, fine[1:]):
            for t in (0, .5):
                a = p+(q-p)*t
                r = (look(OUTER, p)*(1-t)+look(OUTER, q)*t)*(cos(radians(q-p)/2) if t else 1)
                w = .17/r/pi*180
                m.quad(at(a-w, r-4.1, 13.6), at(a+w, r-4.1, 13.6), at(a+w, r-.2, 26.8), at(a-w, r-.2, 26.8), FRAME)
        # Metal cladding joints and raking frames below the deck.
        for a in fine[1:-1:2]:
            r, rz = look(RIM, a), look(RIM_Z, a)
            m.beam(at(a, r-8, 30.5), at(a, r-.5, rz-4.9), .3, STEEL, 4)
        # Glazed gates at plaza level, below the promenade.
        for c in (0, 180, 90, 70, 110, 20, 160, -20, 200, -40, 220, 40, 140):
            r = look(OUTER, c)
            for j in range(-2, 3):
                a = c+j*1.55
                u = look(OUTER, a)-.45
                w = 1.45/r/pi*180
                m.quad(at(a-w, look(OUTER, a-w)-.38, 5), at(a+w, look(OUTER, a+w)-.38, 5),
                       at(a+w, look(OUTER, a+w)-.38, 10.4), at(a-w, look(OUTER, a-w)-.38, 10.4), glass('506575'))


def floodlights(m, stations):
    """The rolling lighting truss leans inward from the rim of the deck."""
    def edge(dr, dz):
        return [ray(CREST, dr, dz, CREST_Z)(a) for a in stations]
    tip, tail, keel = edge(0, 0), edge(4.6, -1.5), edge(1.6, -2.9)
    if m.detail:
        for path, r in ((tip, .27), (tail, .27), (keel, .27)):
            m.rail(path, r, STEEL, 4)
        for i in range(len(tip)-1):
            j = i+1
            m.beam(tip[i], tail[j] if i % 2 else tail[i], .14, STEEL, 3)
            m.beam(keel[i], tip[j], .14, STEEL, 3)
            m.beam(tail[i], keel[j], .14, STEEL, 3)
    else:
        for a, b in ((tail, tip), (tip, keel), (keel, tail)):
            for i in range(len(a)-1):
                m.quad(a[i], b[i], b[i+1], a[i+1], STEEL)
    # Lamp trays occupy the pitch side of the truss, with real gaps at supports.
    for i in range(0, len(tip)-1):
        p, q = (along(tip[i], tip[i+1], t) for t in (.12, .88))
        a = radians((stations[i]+stations[i+1])/2)
        dx, dy = .32*cos(a), .32*sin(a)
        m.quad((q[0]-dx, q[1]-dy, q[2]-1.75), (p[0]-dx, p[1]-dy, p[2]-1.75),
               (p[0]-dx, p[1]-dy, p[2]-.45), (q[0]-dx, q[1]-dy, q[2]-.45), lit('fff3d8'))
    step = 3 if m.detail else 1
    for i in range(0, len(stations), step):
        a = stations[i]
        foot = ray(RIM, -.5, -.3, RIM_Z)(a)
        n = 4 if m.detail else 3
        m.beam(foot, tail[i], .42, FRAME, n)
        if m.detail:
            m.beam(ray(RIM, -4.5, -4, RIM_Z)(a), keel[i], .34, FRAME, n)
    lamps = [SOUTH+4+(284.*i/15) for i in range(16)]
    for a in lamps:
        x, y, z = ray(CREST, -.7, -1.1, CREST_Z)(a)
        m.light(x, y, z, 11, 'fff1d2', True)
    for x in (-20, 20):
        for y in (-36, 1, 38):
            m.light(x, y, GRASS+.7, 38, 'fff0cd')


def pennant(m, x, y, z, h, tint):
    m.beam((x, y, z), (x, y, z+h), .13, FRAME, 3)
    m.quad((x+.1, y, z+h-2.1), (x+3.1, y+.7, z+h-2.3), (x+3.1, y+.7, z+h-.5), (x+.1, y, z+h-.2), tint)
    m.quad((x+.1, y+.03, z+h-.2), (x+3.1, y+.73, z+h-.5), (x+3.1, y+.73, z+h-2.3), (x+.1, y+.03, z+h-2.1), tint)


def scoreboard(m):
    """Post-2023 video board over the south stand, facing the pitch."""
    low, top, y = 20.9, 43., -117.
    w = 69.4
    m.box(0, y, low, w, 5.4, top-low, metal('d4d8da'), top='c9ccca')
    # Active picture is 225 x 72 ft. Left as a muted, abstract light field.
    m.wall((w/2, y+2.7), (-w/2, y+2.7)).panel(w/2, low+.1, 68.58, 21.95, display('49648e'), .14)
    rear = m.wall((-w/2, y-2.7), (w/2, y-2.7))
    rear.panel(w/2, 24.6, 27.2, 14.6, '2c3a58', 1.25)
    rear.box(w/2, 24.6, 27.2, 1.1, 14.6, '2c3a58', .65)
    for s in (12.1, w-12.1):
        rear.panel(s, 21.8, 17.8, 17.4, 'c26d4b', .22)
    # Pylon trusses carry the board to the promenade.
    for x in (-34.2, -15, 15, 34.2):
        for d in (0, 2.6):
            m.beam((x, y-3.7-d, 13), (x, y-3.7-d, top), .3, STEEL, 4 if m.detail else 3)
        if m.detail:
            for k in range(8):
                z0, z1 = 13+k*3.75, 16.75+k*3.75
                a, b = (y-3.7, y-6.3) if k % 2 else (y-6.3, y-3.7)
                m.beam((x, a, z0), (x, b, z1), .15, STEEL, 3)
        pennant(m, x, y-3.7, top, 5.6, 'c7643f' if abs(x) > 20 else '425d92')
    m.box(0, y-3.4, 13, 2.8, 1.6, 11.6, SILVER, bottom=False)
    if m.detail:
        for z in (27, 32, 37):
            for s in (3.4, w-3.4):
                rear.panel(s, z, 6.2, .18, DARK, .1)
        for z in (21.4, 40.6):
            m.beam((-34.2, y-3.7, z), (34.2, y-3.7, z), .2, STEEL, 4)
    # Pale panels at the outer shoulders of the south stand.
    for x in (-41, 41):
        m.box(x, -120.6, 25.4, 9.5, .7, 5.3, WHITE, bottom=True)
        for dx in (-3.5, 3.5):
            m.beam((x+dx, -120.6, 23), (x+dx, -120.6, 25.5), .2, STEEL, 3)


def promenade(m, stations):
    """South entrance: broad curved canopy over a recessed glass lobby."""
    def edge(a):
        return 128.4+1.6*cos(radians(a-270)*3)
    strip(m, stations, lambda a: at(a, 99.6, 13.05), lambda a: at(a, edge(a), 13.05), CONCRETE)
    skin(m, stations, lambda a: at(a, edge(a), 11.6), lambda a: at(a, edge(a)+.1, 13.6), WHITE)
    inward(m, stations, lambda a: at(a, edge(a)-.3, 13.05), lambda a: at(a, edge(a)-.3, 13.6), WHITE)
    strip(m, stations[::-1], lambda a: at(a, 121, 11.6), lambda a: at(a, edge(a), 11.6), DARK)
    mid = [a for a in stations if 254 <= a <= 286]
    sides = [[a for a in stations if a <= mid[0]], [a for a in stations if a >= mid[-1]]]
    skin(m, mid, lambda a: at(a, 122.5, 2), lambda a: at(a, 122.5, 11.6), curtain('63808c'))
    for part in sides:
        skin(m, part, lambda a: at(a, 122.5, 2), lambda a: at(a, 122.5, 11.6), brick('8b6557'))
    for a in stations[1:-1:2]:
        x, y, _ = at(a, edge(a)-1.7, 0)
        m.column(x, y, 2, .55, 9.6, 'cfd0cc', 8 if m.detail else 4, cap=False)
    if m.detail:
        for a in mid:
            m.beam(at(a, 122.4, 5), at(a, 122.4, 11.6), .14, FRAME, 4)
        skin(m, mid, lambda a: at(a, 122.7, 8.5), lambda a: at(a, 122.7, 8.8), FRAME)
        for part in sides:
            for p, q in list(zip(part, part[1:]))[::2]:
                m.quad(at(p, 122.7, 5), at(q, 122.7, 5), at(q, 122.7, 10), at(p, 122.7, 10), glass('4f6470'))


def build(m):
    n = 72 if m.detail else 36
    span = 180-2*SOUTH
    horseshoe = [SOUTH+span*i/n for i in range(n+1)]
    k = 20 if m.detail else 10
    # Exact breaks keep passages and seating edges identical at both scales.
    south = [236., 241.]+[241+58*i/k for i in range(1, k)]+[299., 304.]
    football(m)
    bowl(m, horseshoe, south)
    shell(m, horseshoe)
    floodlights(m, horseshoe)
    scoreboard(m)
    promenade(m, south)
