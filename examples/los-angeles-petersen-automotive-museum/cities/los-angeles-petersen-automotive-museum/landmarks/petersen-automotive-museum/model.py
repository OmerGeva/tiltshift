"""Petersen Automotive Museum at Wilshire and Fairfax, Los Angeles.

The origin is the middle of the 1962 block. Wilshire lies on the negative Y
side, Fairfax on the positive X side, and the parking decks run back along +Y.
Outlines, levels and the envelope of the steel follow the 2023 federal lidar.
The course of each ribbon is original.
"""
from math import cos, hypot, pi, radians, sin, tau

from art import (edges, glass, metal, rectangle, warm, washed)

BLOCK = [(-28.9, -21.9), (28.8, -21.9), (28.8, 24.8), (-28.9, 24.8)]
PODIUM = [(-28.4, 24.8), (42, 24.8), (47.7, 45.4), (16.6, 53.2), (16.6, 57.9),
          (-19.9, 67), (-21.9, 59.7), (-28.4, 38.5)]
UPPER = [(-19.9, 67), (14, 58.5), (37.3, 146), (61.6, 139.7), (62.6, 144), (55.4, 166.6),
         (28, 166.6), (26, 160), (3.5, 146.6), (0, 142.5)]
LOWER = [(14, 58.5), (16.6, 53.2), (47.7, 45.4), (73.9, 142.2), (61.6, 139.7), (37.3, 146)]
RAMPS = [(16.6, 154.4, 12.4, 222, 35), (65, 154.5, 12.4, -58, 135)]

PLACE = dict(
    name="Petersen Automotive Museum",
    at=[-118.361064598, 34.062530026],
    angle=172,
    group="attraction",
    view=[4, -3, 9, 18.3, 56, 164],
    detail=125,
    replace=[[(-28.9, -22), (28.8, -22), (31, 17), (42, 24.8), (47.7, 45.4), (73.7, 142.2),
              (77, 154), (72, 164.5), (55.4, 166.6), (28, 166.6), (16, 166.6), (5, 159),
              (4.2, 153), (0, 142.5), (-21.9, 59.7), (-28.4, 38.5)]],
    lot=dict(ground=[(-30.4, -26), (24, -28), (30.4, -26), (32.6, -10), (36.8, 0), (39.4, 12), (39.8, 20),
                     (43.8, 24), (50, 44), (55.6, 76), (75.2, 141.6), (79, 154), (73, 166), (56, 167.4),
                     (27, 167.4), (15, 167.4), (3, 160), (2.8, 153), (-1.4, 143), (-23.4, 60), (-29.9, 38.8)],
             surface="plaza"),
)

RED = washed("b5202c")
DEEP = washed("8d1722")
STEEL = metal("cfd2d5")
EDGE = metal("a9adb1")
ROOF = "d8d8d4"
GREY = "bcbdbb"
PALE = "cfcfca"
CONCRETE = "c6c4bd"
DECK = "a9abad"
SHADE = "4b4d50"
DARK = glass("35424c")
UNIT = "aeb2b3"

# Around the ribbons, from the east lane past Wilshire and down Fairfax:
# x, y, top of the wall, reach over the roof, height there, bulge at the foot, lowest edge
TRACK = [
    (-29.4, 7.4, 17.6, .3, 18.4, 0, 9), (-29.4, 5, 18, 9.5, 24.3, 0, 7), (-29.4, 1, 18.5, 13.5, 25.3, 0, 5.6),
    (-29.4, -5, 18.5, 13.7, 25, 0, 5.2), (-29.4, -11, 18.8, 12.5, 25.5, 0, 4.6), (-29.4, -16, 18.8, 9, 25.2, 0, 3.6),
    (-29.4, -20, 19.1, 3.5, 23, 0, 2.6), (-29, -23, 19.7, .8, 21, 0, 2), (-27.4, -24.6, 20, .4, 20.9, 0, 1.8),
    (-24, -24.9, 20, .4, 20.9, .1, 1.8), (-19, -24.7, 20, 1.5, 22.5, .1, 2.2), (-14, -24.2, 19.7, 4, 24.2, 0, 2.2),
    (-9, -23.4, 19.4, 6.7, 25.6, 0, 1.6), (-4, -22.9, 19.1, 11, 25.8, 0, 1.2), (2, -22.7, 18.9, 11.8, 24.8, .4, 1),
    (8, -22.8, 19, 11.9, 23.8, 1.6, 1), (14, -23.3, 19, 11.8, 24.6, 2.3, 1.2), (18, -23.9, 19.4, 8, 25, 2.5, 1.4),
    (22, -24.4, 20, 3.8, 24, 2.3, 1.6), (26, -24.7, 20, .6, 21.2, 1.6, 1.7), (28.7, -23.5, 20, .4, 20.9, 1, 1.6),
    (29.3, -20.6, 19.5, 1.5, 21.6, 1, 1.4), (29.3, -16, 19, 5, 23.6, 1.6, 1), (29.4, -10.5, 18.8, 8.5, 25.1, 2.8, .7),
    (29.6, -4, 18.7, 13, 25, 4, .5), (30, 2, 18.7, 15, 24, 5.4, .5), (30.5, 7, 18.5, 14.3, 23.2, 6.6, .6),
    (30.8, 11, 18.7, .8, 19.4, 7.3, .9), (31.2, 16, 18.3, .3, 18.6, 6.4, 1.6), (33.4, 20.3, 17.3, .2, 17.5, 4.4, 2.6),
    (37.6, 22.2, 16.2, .2, 16.4, 3, 3.6), (41.3, 23.9, 15.9, .2, 16.1, 1.4, 4.2), (42.9, 28, 15.6, .2, 15.8, .6, 4.6),
    (44.9, 34.5, 15, .2, 15.2, .3, 5), (47.3, 42, 13.9, .2, 14.1, .2, 5.6), (49, 51, 12.6, .2, 12.8, .1, 7.1),
    (50.9, 60, 11.5, .2, 11.7, 0, 7.6), (52.6, 68, 11, .2, 11.2, 0, 8.4), (54.4, 77, 10.7, .2, 10.9, 0, 9.4)]
BANDS = 11


def smooth(a, b, c, d, t):
    """Catmull-Rom through b and c."""
    return b+.5*t*(c-a+t*(2*a-5*b+4*c-d+t*(3*(b-c)+d-a)))


def stations(step):
    """Resample the track by distance. Ends with the distance and outward normal."""
    lengths = [hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(TRACK, TRACK[1:])]
    total, out = sum(lengths), []
    n = round(total/step)
    def at(s):
        i = 0
        while i < len(lengths)-1 and s > lengths[i]:
            s -= lengths[i]
            i += 1
        t = min(1, s/lengths[i])
        ends = [TRACK[max(0, i-1)], TRACK[i], TRACK[i+1], TRACK[min(len(TRACK)-1, i+2)]]
        return [smooth(*v, t) for v in zip(*ends)]
    for j in range(n+1):
        s = total*j/n
        p, a, b = at(s), at(max(0, s-.4)), at(min(total, s+.4))
        dx, dy = b[0]-a[0], b[1]-a[1]
        k = hypot(dx, dy)
        out.append((*p, s, dy/k, -dx/k))
    return out


def surface(q, t):
    """A point on the steel skin: up the wall, then in over the roof."""
    x, y, top, reach, crest, bulge, low, s, nx, ny = q
    reach = max(reach, .15)
    wall, hood = top-low, 1.12*hypot(reach, crest-top)
    d = t*(wall+hood)
    if d <= wall:
        z = low+d
        o = bulge*max(0, 1-z/top)**1.5
    else:
        f = min(1, (d-wall)/hood)
        z, o = top+(crest-top)*sin(f*pi/2), -reach*f**1.35
    return x+nx*o, y+ny*o, z


def gap(q, k):
    """Middle and half width of an opening. It pinches shut where ribbons join."""
    s, height = q[7], q[2]-q[6]
    v = k/BANDS
    swell = min(1, height/14)*(sin(pi*min(1, .16+v*.84))**.8)
    wave = swell*(.066*sin(s*.196+3.1*v+.6)+.03*sin(s*.39-4.2*v+1.9))
    if k == 0 or k == BANDS:
        return v+(wave if k == 0 else 0), 0
    beat = .84+.9*sin(s*(.105+.017*(k*5 % 7)/3)+k*2.3)
    half = .0315*max(0, min(1, beat))**.5
    # Few, broad bands on the low tail beyond the corner.
    tail = max(0, min(1, (13.2-height)/3)) if s > 100 else 0
    return v+wave, half*(1+tail*.9 if k % 3 == 1 else 1-tail)


def lining(path, i, t, p):
    """The inner face, one ribbon thickness behind the steel."""
    a, b = path[max(0, i-1)], path[min(len(path)-1, i+1)]
    ux, uy, uz = (v-u for u, v in zip(surface(a, t), surface(b, t)))
    vx, vy, vz = (v-u for u, v in zip(surface(path[i], max(0, t-.02)), surface(path[i], min(1, t+.02))))
    x, y, z = uy*vz-uz*vy, uz*vx-ux*vz, ux*vy-uy*vx
    k = .32/max(.001, hypot(x, y, z))
    return p[0]-x*k, p[1]-y*k, p[2]-z*k


def ribbons(m):
    path = stations(2.6 if m.detail else 5.4)
    for k in range(BANDS):
        rows = []
        for i, q in enumerate(path):
            (a, g), (b, h) = gap(q, k), gap(q, k+1)
            t, u = max(0, a+g), min(1, b-h)
            low, top = surface(q, t), surface(q, u)
            rows.append((low, top, lining(path, i, t, low), lining(path, i, u, top), h, q))
        for a, b in zip(rows, rows[1:]):
            m.quad(a[0], b[0], b[1], a[1], STEEL)
            hood = max(a[1][2], b[1][2]) > 17.6
            free = hood or 118 < a[5][7] < 165
            # The unclad back shows red through the hoods and at the flared corner.
            if free:
                m.quad(a[3], b[3], b[2], a[2], RED)
            if m.detail and (a[4] or b[4] or k == BANDS-1):
                m.quad(a[1], b[1], b[3], a[3], EDGE)


def supports(m):
    """Branching pipes between the roof edge and the free steel."""
    for i, q in enumerate(stations(6.1)):
        reach = q[3]
        if reach < 3 or (not m.detail and i % 2):
            continue
        x, y, nx, ny = q[0], q[1], q[8], q[9]
        foot = (x-nx*(1.6+reach*.33), y-ny*(1.6+reach*.33), 17.9)
        wall = q[2]-q[6]
        hood = 1.12*hypot(reach, q[4]-q[2])
        for f in ((.3, .62, .96) if m.detail else (.7,)):
            tip = surface(q, (wall+f*hood)/(wall+hood))
            m.beam(foot, (tip[0]-nx*.2, tip[1]-ny*.2, tip[2]-.42), .15, RED, 3)


def rim(m, ring, z, h, tint, inner=None):
    """A parapet with its own thickness."""
    for a, b in zip(ring, ring[1:]+ring[:1]):
        parapet(m, a, b, z, h, tint, inner or tint)


def parapet(m, a, b, z, h, tint, inner):
    """One length of upstand. The outside lies to the right of A to B."""
    wall = m.wall(a, b)
    c, d = wall.xy(0, -.35), wall.xy(wall.length, -.35)
    m.quad((*a, z), (*b, z), (*b, z+h), (*a, z+h), tint)
    m.quad((*d, z), (*c, z), (*c, z+h), (*d, z+h), inner)
    m.quad((*a, z+h), (*b, z+h), (*d, z+h), (*c, z+h), inner)


def museum(m):
    m.prism(BLOCK, 0, 17.9, RED, ROOF)
    if m.detail:
        front, west, _, east = m.walls(BLOCK)
        # Ground floor glazing sits behind the lowest ribbons.
        for i in range(8):
            front.panel(29.5+i*2.15, .5, 2, 3.9, warm("b39a78") if i in (2, 5) else DARK, .06)
        for i in range(7):
            west.panel(9+i*3.1, .4, 2.85, 3.6, warm("a98f70") if i in (1, 4) else DARK, .06)
        for i in range(10):
            east.panel(1.6+i*2.9, .3, .12, 17.3, DEEP, .05)
    # Raised central roof, two links and the plant enclosure behind them.
    m.box(-.25, -4.2, 17.9, 30.1, 13.6, 3.6, GREY, top=ROOF, bottom=False)
    for x in (-8.3, 8):
        m.box(x, 4.95, 17.9, 4, 4.7, 3.6, GREY, top=ROOF, bottom=False)
    ring = rectangle(-.25, 14.95, 49.7, 15.3)
    m.prism(ring, 17.9, 22.25, PALE, ROOF)
    rim(m, ring, 22.25, 2.3, PALE, GREY)
    m.box(6, 18.5, 22.25, 22.2, 6.5, 4.2, GREY, top=ROOF, bottom=False)
    m.box(9, 24.6, 12.3, 5.9, 4.1, 11.1, PALE, top=GREY, bottom=False)
    m.box(8.4, 29.2, 12.3, 8.35, 5.1, 14.1, PALE, top=GREY, bottom=False)
    for x, y, w, d, h in ((-17, 19.1, 8.2, 2.8, 2), (-3.5, 11.4, 6.6, 4.4, 1.8), (-20.2, 10, 3, 2.5, 1.6)):
        m.box(x, y, 22.25, w, d, h, UNIT, bottom=False)
    for x, y, w, d, h in ((-8.7, 27.2, 3.4, 3.8, 4.2), (2, 27, 3, 3.6, 4.2), (-3.2, 26.7, 6, 3.2, 2.2)):
        m.box(x, y, 12.3, w, d, h, UNIT, bottom=False)
    if m.detail:
        for x in (-22.5, -16, 16, 21):
            m.box(x, 14, 22.25, 2.2, 3, 1.3, UNIT, bottom=False)
        back = m.wall((17.1, 21.76), (-5.1, 21.76))
        for i in range(5):
            back.panel(2.6+i*4.2, 24.6, 2.6, 1.2, SHADE, .05)


def terrace(m):
    for (a, b), tint in zip(edges(PODIUM), (GREY, RED, PALE, PALE, PALE, PALE, PALE, PALE)):
        m.quad((*a, 0), (*b, 0), (*b, 12.3), (*a, 12.3), tint)
        parapet(m, a, b, 12.3, .7, tint, GREY)
    m.cap(PODIUM, 12.3, ROOF)
    # Stair and lift head at the lane, then the red screen carrying the ribbon tail.
    m.prism([(-21.9, 59.5), (-11, 56.9), (-9.1, 64.2), (-19.9, 66.9)], 12.3, 18.2, PALE, ROOF)
    m.prism([(46.8, 45.7), (47.4, 45.5), (53.4, 76.9), (52.8, 77.1)], 5.9, 10.3, RED)


def storeys(m, a, b, top, levels, tint=CONCRETE):
    """Open parking floors: solid rails over shaded slots."""
    wall = m.wall(a, b)
    s = wall.length/2
    m.quad((*a, 0), (*b, 0), (*b, top-1.1), (*a, top-1.1), SHADE)
    for z in levels:
        wall.panel(s, z-.45, wall.length, min(1.5, top+.45-z), tint, .14)
    if m.detail:
        n = max(2, round(wall.length/11))
        for i in range(n+1):
            wall.panel(min(wall.length-.35, max(.35, wall.length*i/n)), 0, .55, top, tint, .1)


def parking(m):
    m.cap(UPPER, 9.1, DECK)
    m.cap(LOWER, 5.9, DECK)
    storeys(m, UPPER[-1], UPPER[0], 10.2, (.45, 3.3, 6.2, 9.15))
    storeys(m, UPPER[5], UPPER[6], 10.2, (.45, 3.3, 6.2, 9.15))
    # Fairfax is screened in red like the museum.
    m.quad((*LOWER[2], 0), (*LOWER[3], 0), (*LOWER[3], 5.9), (*LOWER[2], 5.9), RED)
    parapet(m, LOWER[2], LOWER[3], 5.9, 1.1, RED, CONCRETE)
    if m.detail:
        face = m.wall(LOWER[2], LOWER[3])
        face.panel(12, 0, 8, 4.3, SHADE, .07)
        for i in range(2, 13):
            face.panel(face.length*i/13, .2, .12, 6.7, DEEP, .05)
    # Parapets seen from the decks, and the step between the two levels.
    for a, b in ((UPPER[-1], UPPER[0]), (UPPER[5], UPPER[6])):
        parapet(m, a, b, 9.1, 1.1, CONCRETE, CONCRETE)
    for a, b in ((UPPER[1], UPPER[2]), (UPPER[2], UPPER[3])):
        m.quad((*a, 5.9), (*b, 5.9), (*b, 9.1), (*a, 9.1), CONCRETE)
        parapet(m, a, b, 9.1, 1.1, CONCRETE, CONCRETE)
    for x, y, r, first, last in RAMPS:
        spiral(m, x, y, r, first, last)
    if m.detail:
        stalls(m)
    for i in range(7):
        x, y = 1.6+i*2.7, 84.7+i*10
        m.wire((x, y, 9.1), (x, y, 13.4), .09, UNIT)
        m.box(x, y, 13.4, 1.6, .4, .16, UNIT)
        m.light(x, y, 12.6, 9, "ffe2b8")


def spiral(m, x, y, r, first, last):
    """A round ramp off the upper deck, falling along its outer lane."""
    n = 22 if m.detail else 11
    def at(a, radius):
        return x+radius*cos(radians(a)), y+radius*sin(radians(a))
    m.column(x, y, 5, 5.4, 4.1, CONCRETE, 16 if m.detail else 10, cap=DECK)
    turn = (last-first)/n
    for i in range(n):
        a, b = first+i*turn, first+(i+1)*turn
        za, zb = 9.1-3.4*i/n, 9.1-3.4*(i+1)/n
        if turn < 0:
            a, b, za, zb = b, a, zb, za
        p, q, u, v = at(a, r), at(b, r), at(a, 5.4), at(b, 5.4)
        m.quad((*u, za), (*p, za), (*q, zb), (*v, zb), DECK)
        m.quad((*p, 0), (*q, 0), (*q, zb-2.1), (*p, za-2.1), SHADE)
        m.quad((*p, za-2.1), (*q, zb-2.1), (*q, zb+1), (*p, za+1), CONCRETE)
        c, d = at(a, r-.35), at(b, r-.35)
        m.quad((*d, zb), (*c, za), (*c, za+1), (*d, zb+1), CONCRETE)
        m.quad((*p, za+1), (*q, zb+1), (*d, zb+1), (*c, za+1), CONCRETE)
        # One floor lower, the same lane shows as a second rail.
        g, h = at(a, r+.12), at(b, r+.12)
        m.quad((*g, max(.1, za-5.3)), (*h, max(.1, zb-5.3)), (*h, zb-3.9), (*g, za-3.9), CONCRETE)


def stalls(m):
    """Painted bays on both open decks."""
    ux, uy = .259, .966
    for ox, oy, z, rows, n in ((-15, 73, 9.1, (0, 14.6, 29.2), 20), (22, 65, 5.9, (0, 13, 25.4), 20)):
        for d in rows:
            for i in range(n):
                x, y = ox+d*uy+i*2.75*ux, oy-d*ux+i*2.75*uy
                m.quad((x-1.9*uy-.07*ux, y+1.9*ux-.07*uy, z+.05), (x+1.9*uy-.07*ux, y-1.9*ux-.07*uy, z+.05),
                       (x+1.9*uy+.07*ux, y-1.9*ux+.07*uy, z+.05), (x-1.9*uy+.07*ux, y+1.9*ux+.07*uy, z+.05), "e6e6e1")


def build(m):
    museum(m)
    terrace(m)
    parking(m)
    ribbons(m)
    supports(m)
    # A low red pool in front of the lit wall.
    for x, y in ((-18, -24), (4, -24), (22, -27), (33, -8), (37, 10)):
        m.light(x, y, 2, 7, "c8323a")
