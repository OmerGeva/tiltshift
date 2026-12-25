"""Acrisure Stadium · North Shore, Pittsburgh.

Local axes: +y runs up the field (28 degrees west of north), z = 0 is the
surveyed field level. Outlines and roof levels were read from USGS lidar.
"""
from math import atan2, cos, hypot, pi, radians, sin, tau
import random

from art import (along, ashlar, circle, curtain, display, edges, glass, lit, metal,
                 pavers, rectangle, seats, standing_seam, turf)

PLACE = dict(name="Acrisure Stadium", at=[-80.0157268, 40.4467749], angle=28,
             group="attraction", view=[0, -6, 14, 16.95, 54, -14], detail=190,
             anchor=[0, 0, 52], replace=[])

TILT = radians(28)
GOLD = "eeb02e"
DEEP = "e2a024"
STEEL = metal("4a5866")
NAVY = metal("303c49")
PALE = metal("aab5be")
STONE = ashlar("d6c5a0")
SLAB = "b9b7ae"
AISLE = "d3cbb8"
STRUT = metal("dda436")


def site(x, y):
    """Survey-frame metres (east, north) to the stadium's own axes."""
    x, y = x+401, y+25
    return x*cos(TILT)+y*sin(TILT), -x*sin(TILT)+y*cos(TILT)


# Canopy edges, north to south, measured at the 47 m roof returns.
WEST = ([(-96.5, 102), (-104.7, 80), (-110, 60), (-113.7, 40), (-115.5, 20), (-116.7, 0),
         (-117, -20), (-115.7, -40), (-114.3, -60), (-107, -85.5)],
        [(-72, 89), (-77.4, 76), (-82.3, 58), (-85.8, 39), (-88, 20), (-89.5, 0),
         (-89.6, -20), (-88.7, -40), (-87, -58), (-80.5, -74)], 9.6)
EAST = ([(103.5, 90), (107, 75), (109.7, 60), (111.2, 40), (112, 20), (111.8, 0),
         (110.4, -20), (107.6, -40), (103, -63), (92, -98)],
        [(77.5, 78), (80.5, 67), (82.7, 55), (84.5, 38), (84.8, 20), (84.7, 0),
         (83.3, -20), (80, -40), (75.5, -60), (67, -84)], -11.6)

# Lower bowl, counterclockwise from the southwest. x, y, z at both edges.
FRONT = [(-33, -63, 2.1), (28, -63, 2.1), (38, -54, 2.1), (42, 0, 2.1), (41, 46, 2.1),
         (32, 61, 2.1), (-32, 61, 2.1), (-42, 52, 2.1), (-46, 0, 2.1), (-43, -54, 2.1)]
BACK = [(-46, -86, 9.2), (40, -88, 9.2), (59, -68, 10), (70, 0, 10.8), (67, 58, 10.8),
        (50, 91, 12), (-44, 97, 12.4), (-66, 75, 11), (-76, 0, 10.2), (-72, -66, 9.8)]


def at(path, t):
    """A point part-way along a polyline, by station."""
    t = max(0, min(.99999, t))*(len(path)-1)
    i = int(t)
    return along(path[i], path[i+1], t-i)


def strip(m, a, b, tint, flip=False):
    """Quads between two matching 3D polylines."""
    for (p, q), (r, s) in zip(zip(a, a[1:]), zip(b, b[1:])):
        if flip:
            m.quad(q, p, r, s, tint)
        else:
            m.quad(p, q, s, r, tint)


def rows(m, low, high, count, tint, flip=False):
    """Seating between two edges, stepped up close if count exceeds one."""
    steps = m.detail and count > 1
    n = count if steps else 1
    for k, ((a, b), (c, d)) in enumerate(zip(zip(low, low[1:]), zip(high, high[1:]))):
        if flip:
            a, b, c, d = b, a, d, c
        paint = seats(tint(k) if callable(tint) else tint)
        for i in range(n):
            p, q = along(a, c, i/n), along(b, d, i/n)
            r, s = along(a, c, (i+1)/n), along(b, d, (i+1)/n)
            if steps:
                m.quad(p, q, (*q[:2], s[2]), (*p[:2], r[2]), paint)
                p, q = (*p[:2], r[2]), (*q[:2], s[2])
            m.quad(p, q, s, r, paint)


def aisle(m, a, b, width, lift, tint=AISLE):
    dx, dy = b[0]-a[0], b[1]-a[1]
    n = hypot(dx, dy)
    u, v = -dy/n*width/2, dx/n*width/2
    m.quad((a[0]-u, a[1]-v, a[2]+lift), (b[0]-u, b[1]-v, b[2]+lift),
           (b[0]+u, b[1]+v, b[2]+lift), (a[0]+u, a[1]+v, a[2]+lift), tint)


def football(m, x, y, z):
    white = "f7f5e8"

    def mark(u, v, w, d, lift=.09):
        m.cap(rectangle(x+u, y+v, w, d), z+lift, white)
    for j in range(10):
        m.cap(rectangle(x, y+(j-4.5)*9.144, 48.77, 9.144), z+.03, turf("4f8a41" if j % 2 else "5b984b"))
    for s in (-1, 1):
        m.cap(rectangle(x, y+s*50.29, 48.77, 9.144), z+.03, turf("3f7738"))
        mark(s*24.9, 0, 1.1, 111.6)
        mark(0, s*55.4, 48.8, 1.1)
        # Slingshot goals.
        g = y+s*54.86
        m.column(x, g+s*2, z, .2, 3.05, "f0cc3e", 6)
        m.wire((x, g+s*2, z+3), (x, g, z+3.05), .14, "f0cc3e")
        m.wire((x-2.82, g, z+3.05), (x+2.82, g, z+3.05), .14, "f0cc3e")
        for e in (-2.82, 2.82):
            m.wire((x+e, g, z+3.05), (x+e, g, z+13.7), .12, "f0cc3e")
    for j in range(-10, 11):
        mark(0, j*4.572, 48.4, .4 if j % 10 == 0 or j == 0 else .24)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for u in (-2.82, 2.82):
                    mark(u, j*.9144, .62, .13)


def bowl(m):
    m.cap([p[:2] for p in FRONT], 1.2, turf("56893f"))
    football(m, -1, 1, 1.2)
    front, back = FRONT+FRONT[:1], BACK+BACK[:1]
    strip(m, [(*p[:2], .2) for p in front], front, "39434b", True)
    rows(m, front, back, 11, lambda k: DEEP if k % 2 else GOLD, True)
    if m.detail:
        for k in range(10):
            a, b, c, d = front[k], front[k+1], back[k], back[k+1]
            n = max(2, round(hypot(d[0]-c[0], d[1]-c[1])/10.5))
            for i in range(n):
                t = i/n
                p, q = along(a, b, t), along(c, d, t)
                aisle(m, p, q, 1.05, .84)
                if i % 2:
                    aisle(m, along(p, q, .50), along(p, q, .66), 3, 1.12, "40454a")
        # Field tunnels in the two north corners and the club seats to the south.
        for a, b in (((-42, 52), (-66, 75)), ((36, 53), (58, 74))):
            aisle(m, (*along(a, b, .02), 2.5), (*along(a, b, .36), 5.4), 5, 1.05, "353c42")
        for u in (-20, -7, 6, 19):
            aisle(m, (u, -65, 2.7), (u*1.15, -80, 7.4), 9.5, 1.02, seats("59626a"))


def grandstand(m, stand, side):
    outer, inner, reach = stand
    # Points run north to south. The east stand mirrors its face winding.
    flip = side < 0
    near = [(x+reach, y) for x, y in inner]
    near[-1] = (inner[-1][0]+reach*.55, inner[-1][1]+2)
    rear = [along(o, i, .10) for o, i in zip(outer, inner)]
    skirt = [along(o, i, .07) for o, i in zip(outer, inner)]
    lift = lambda path, z: [(*p, z) for p in path]

    # Concourse and club block below the raised deck.
    ring = skirt+near[::-1]
    if side > 0:
        ring = ring[::-1]
    recess = [along(n, r, .1) for n, r in zip(near, rear)]
    m.cap(ring, 22.8, SLAB)
    glassy = curtain("55707f")
    walls = list(zip(skirt, skirt[1:]))
    for k, (a, b) in enumerate(walls):
        if side > 0:
            a, b = b, a
        w = m.wall(a, b)
        ends = k in (0, len(walls)-1)
        w.panel(w.length/2, -1, w.length, 7.2, STONE, 0)
        w.panel(w.length/2, 6.2, w.length, 16.6, STONE if ends else glassy, 0)
        w.panel(w.length/2, 21.6, w.length, 2.3, PALE, .22)
        if not ends:
            w.panel(w.length/2, 5.7, w.length, .9, PALE, .2)
        n = 3
        for j in range(n):
            s = w.length*(j+.5)/n
            w.panel(s, 1.2, 4.3, 3.6, glass("34444f"), .1)
            if m.detail and not ends:
                w.box(w.length*j/n, 1.6, .75, .7, 20, STEEL, .3)
                w.panel(s, 6.2, .24, 15.4, STEEL, .16)
        if m.detail and not ends:
            for z in (9.9, 13.8, 17.7):
                w.panel(w.length/2, z, w.length, .5, PALE, .18)
    for p, q in ((skirt[0], near[0]), (near[-1], skirt[-1])):
        if side > 0:
            p, q = q, p
        w = m.wall(q, p)
        w.panel(w.length/2, -1, w.length, 23.8, STONE, 0)
        if m.detail:
            for z in (6, 11, 16):
                w.panel(w.length/2, z, w.length*.72, 1.5, glass("40505a"), .08)

    # Suites face the field between a concrete balcony and the ribbon board.
    face = recess if not flip else recess[::-1]
    lip = near if not flip else near[::-1]
    for (a, b), (c, d) in zip(zip(face, face[1:]), zip(lip, lip[1:])):
        w = m.wall(a, b)
        w.panel(w.length/2, 8, w.length, 5.8, SLAB, 0)
        w.panel(w.length/2, 13.8, w.length, 3.6, curtain("4c626d"), 0)
        w.panel(w.length/2, 17.4, w.length, .8, PALE, .05)
        w.panel(w.length/2, 18.2, w.length, 3.6, curtain("4c626d"), 0)
        w.panel(w.length/2, 21.8, w.length, 1.8, SLAB, 0)
        v = m.wall(c, d)
        v.panel(v.length/2, 23.4, v.length, .8, PALE, 0)
        v.panel(v.length/2, 24.2, v.length, 1.1, display("d99b2b"), .05)
        if m.detail:
            for j in range(1, 4):
                w.panel(w.length*j/4, 13.8, .4, 8, PALE, .08)

    # Raked upper deck: seats on top, dark steel beneath, open below the rear.
    low, high = lift(near, 25.4), lift(rear, 45.6)
    rows(m, low, high, 1, lambda k: DEEP if k % 2 else GOLD, flip)
    under, over = lift(near, 23.4), lift(rear, 43.4)
    strip(m, under, over, NAVY, not flip)
    strip(m, over, lift(rear, 49.2), STEEL, not flip)
    strip(m, over, lift(rear, 49.2), NAVY, flip)
    for i, order in ((0, flip), (-1, not flip)):
        q = [under[i], over[i], high[i], low[i]]
        m.quad(*(q if order else q[::-1]), PALE)
    if m.detail:
        n = 20
        for j in range(1, n):
            a, b = at(low, j/n), at(high, j/n)
            aisle(m, a, b, .95, .1)
        # Recent replacement seats are mostly gold with scattered black ones.
        rand = random.Random(28)
        for _ in range(80):
            t, r = rand.uniform(.015, .97), rand.uniform(.04, .93)
            q = [along(at(low, e), at(high, e), f)
                 for e, f in ((t, r), (t+.009, r), (t+.009, r+.045), (t, r+.045))]
            q = [(x, y, z+.13) for x, y, z in q]
            m.quad(*(q[::-1] if flip else q), seats("33363a"))

    # The roof is a thin, nearly level ribbon of white panels.
    top, tip = lift(outer, 49.8), lift(inner, 50.3)
    strip(m, top, tip, standing_seam("eef1f1"), not flip)
    strip(m, lift(outer, 49.1), lift(inner, 49.3), NAVY, flip)
    strip(m, lift(outer, 49.1), top, PALE, not flip)
    strip(m, lift(inner, 49.3), tip, PALE, flip)
    for i, order in ((0, not flip), (-1, flip)):
        q = [(*outer[i], 49.1), (*inner[i], 49.3), tip[i], top[i]]
        m.quad(*(q if order else q[::-1]), PALE)

    # Masts, ties and the gold struts that carry the deck's outer edge.
    n = 15
    for j in range(n+1):
        t = (j+.12)/(n+.24)
        o, i = at(outer, t), at(inner, t)
        foot, head = along(o, i, .3), along(o, i, .17)
        base = along(o, i, .36)
        if m.detail or j % 2 == 0:
            m.beam((*base, 22.7), (*along(o, i, .07), 43.8), .5, STRUT, 4)
            m.beam((*head, 49.7), (*along(o, i, .15), 54.6), .42, NAVY, 4)
            m.beam((*along(o, i, .15), 54.5), (*along(o, i, .62), 50.4), .2, NAVY, 3)
            m.beam((*along(o, i, .15), 54.5), (*along(o, i, -.03), 47.6), .2, NAVY, 3)
        if m.detail:
            m.beam((*base, 22.7), (*along(o, i, .52), 36.6), .36, STRUT, 4)
            m.beam((*along(o, i, -.03), 47.6), (*along(o, i, .1), 43.4), .22, NAVY, 3)
            aisle(m, (*along(o, i, .03), 49.9), (*along(o, i, .97), 50.35), .34, .1, "a5b0b8")
    m.rail([(*along(o, i, -.03), 47.6) for o, i in zip(outer, inner)], .3, NAVY, 4)
    # Floodlights hang in a regular row on the inner edge.
    count = 26
    for j in range(count):
        if not m.detail and j % 2:
            continue
        a, b = at(inner, (j+.5)/count), at(inner, (j+.7)/count)
        p = (a[0]-side*.35, a[1])
        m.box(*p, 48.0, .5, 1.7, 1.0, lit("fff4d6"), atan2(b[1]-a[1], b[0]-a[0])+pi/2, top=NAVY)
        if j % 5 == 2:
            m.light(p[0]-side*2, p[1], 48, 17, "fff0cc")


NORTH_FRONT = [(56, 91), (38, 95), (15, 99), (-18, 102), (-40, 103), (-54, 103)]
NORTH_BACK = [(69, 120), (43, 127), (17.5, 130.3), (-19, 132), (-43.5, 131), (-58.6, 125.5)]


def north(m):
    """The uncovered end deck, with a gap at each corner."""
    low = [(*p, 24) for p in NORTH_FRONT]
    high = [(*p, 40) for p in NORTH_BACK]
    rows(m, low, high, 1, lambda k: DEEP if k % 2 else GOLD, True)
    base = [along(f, b, .74) for f, b in zip(NORTH_FRONT, NORTH_BACK)]
    ledge = [along(f, b, .74) for f, b in zip(low, high)]
    for a, b in zip(base, base[1:]):
        w = m.wall(a, b)
        w.panel(w.length/2, -1, w.length, 9, STONE, 0)
        w.panel(w.length/2, 8, w.length, 20, curtain("566d79"), 0)
        w.panel(w.length/2, 28, w.length, 5, STEEL, 0)
        for j in range(3):
            s = w.length*(j+.5)/3
            w.panel(s, 1.6, 4.2, 4, glass("34444f"), .1)
            if m.detail:
                w.box(w.length*j/3, 1.5, .8, .8, 29, STEEL, .35)
        for z in ((8, 13, 18, 23, 27.6) if m.detail else (8, 27.6)):
            w.panel(w.length/2, z, w.length, .7, PALE, .16)
    under = [(x, y, z-1.4) for x, y, z in ledge]
    strip(m, under, [(x, y, 38.4) for x, y, _ in high], NAVY)
    strip(m, [(x, y, 38.4) for x, y, _ in high], [(x, y, 41.4) for x, y, _ in high], PALE)
    strip(m, high, [(x, y, 41.4) for x, y, _ in high], PALE, True)
    for a, b in zip(NORTH_FRONT[::-1], NORTH_FRONT[-2::-1]):
        w = m.wall(a, b)
        w.panel(w.length/2, 10.5, w.length, 5.2, SLAB, 0)
        w.panel(w.length/2, 15.7, w.length, 5.2, curtain("4c626d"), 0)
        w.panel(w.length/2, 20.9, w.length, 1.9, SLAB, 0)
        w.panel(w.length/2, 22.8, w.length, 1.2, display("d99b2b"), .06)
    for i, ring in ((0, False), (-1, True)):
        f, b, h, l = NORTH_FRONT[i], base[i], high[i], low[i]
        k = ledge[i]
        side = [(*f, -1), (*b, -1), k, l]
        m.quad(*(side[::-1] if ring else side), STONE)
        fin = [under[i], (*h[:2], 38.4), h, k]
        m.quad(*(fin[::-1] if ring else fin), PALE)
    if m.detail:
        n = 16
        for j in range(1, n):
            a, b = at(low, j/n), at(high, j/n)
            aisle(m, a, b, .95, .1)
            if j % 3 == 2:
                aisle(m, along(a, b, .3), along(a, b, .43), 3, .2, "40454a")
        for j in range(18):
            a = at(low, (j+.5)/18)
            b = at(high, (j+.5)/18)
            c = along(a, b, .95)
            m.wire((*b[:2], 41.3), (*b[:2], 45.4), .1, PALE)
            m.quad((*b[:2], 43.9), (b[0]+1.9, b[1]+.4, 43.9), (b[0]+1.9, b[1]+.4, 45.2),
                   (*b[:2], 45.2), "d9a02f" if j % 2 else "2e3338")
            m.beam((*along(a, b, .75)[:2], 28), (*c[:2], 37.4), .32, STRUT, 4)


def decks(m, cx, cy, w, d, angle, top, floors, base=-1):
    """An open circulation ramp, shown as pale parapets around shaded floors."""
    m.box(cx, cy, base, w-1.2, d-1.2, top-base-1, glass("3b4852"), angle, top=metal("7b8791"), bottom=False)
    step = (top-2.4)/floors
    for j in range(1, floors+1):
        m.box(cx, cy, 2.2+j*step-1.5, w, d, 1.5, PALE, angle, top=metal("7b8791"))
    if m.detail:
        ring = rectangle(cx, cy, w-.3, d-.3, angle)
        for wall in m.walls(ring):
            n = max(1, round(wall.length/9))
            for j in range(n+1):
                wall.box(wall.length*j/n, base, .8, .5, top-base-.6, STEEL)


def corners(m):
    # Pedestrian ramps reach out beyond the northwest and northeast corners.
    decks(m, *site(-524.5, 76.8), 46, 14.7, radians(138.2-28), 26.4, 5)
    decks(m, *site(-334, 104), 50, 14.4, radians(2-28), 26.6, 5)
    # Low roofs and stair towers beside the ends of the roofed stands.
    nw = [site(*p) for p in ((-526, 22), (-507, 20), (-499, 42), (-511, 59), (-525, 42))]
    ne = [site(*p) for p in ((-393, 80), (-369, 80), (-362, 104), (-372, 111), (-393, 111))]
    for ring, top in ((nw, 26.6), (ne, 22.8)):
        m.prism(ring, -1, top, STONE, metal("76828c"))
        for w in m.walls(ring):
            w.panel(w.length/2, top-1.6, w.length, 1.6, PALE, .15)
            if m.detail and w.length > 9:
                for z in (4, 9.5, 15):
                    w.panel(w.length/2, z, w.length*.7, 2.7, glass("41525d"), .1)
    for x, y, w, d, a, top in ((-528, 24, 16, 8, 0, 35.8), (-366, 104, 10.4, 8.4, 0, 36.2),
                               (-315, 71.5, 15.2, 8.6, 11, 36), (-497, -108, 12, 10.5, 12, 34.6)):
        x, y = site(x, y)
        a = radians(a-28)
        m.box(x, y, -1, w, d, top+1, STONE, a, top="a9aaa5", bottom=False)
        m.box(x, y, top, w+.4, d+.4, .7, PALE, a)
        if m.detail:
            for wall in m.walls(rectangle(x, y, w, d, a)):
                for z in (9, 18, 27):
                    wall.panel(wall.length/2, z, wall.length, .22, "a99b7d", .06)
    # Glazed club entry on the east frontage and a narrow west service range.
    for x, y, w, d, a, top in ((-309.7, 47, 44, 14.5, 106, 26.8), (-507, -87, 32, 9.5, 112, 26)):
        x, y = site(x, y)
        ring = rectangle(x, y, w, d, radians(a-28))
        m.prism(ring, -1, top, curtain("55707f"), metal("8e989f"))
        for wall in m.walls(ring):
            wall.panel(wall.length/2, -1, wall.length, 6, STONE, .08)
            wall.panel(wall.length/2, top-1.5, wall.length, 1.5, PALE, .16)
            n = max(1, round(wall.length/7))
            for j in range(n):
                wall.panel(wall.length*(j+.5)/n, 1.6, 4, 3.1, glass("34444f"), .15)
                if m.detail:
                    wall.box(wall.length*j/n, -1, .7, .6, top, STEEL, .2)
    # Corner video board above the northwest seats.
    x, y = site(-501.5, 34)
    a = radians(68-28)
    m.box(x, y, 26, 17.5, 1.8, 15.6, NAVY, a)
    w = m.wall(*rectangle(x, y, 17.5, 1.8, a)[:2])
    w.panel(8.75, 29, 16.4, 11.6, display("4b6f80"), .1)


def rotunda(m, x, y, phase):
    """An open spiral ramp under a scalloped white tent roof."""
    n = 16 if m.detail else 8
    m.column(x, y, -1, 9.5, 27, STONE, 12, cap=False)
    for j in range(5):
        z = 5+j*5
        r = 20 if j < 4 else 19.4
        m.column(x, y, z, r, 1.3, "9aa6ae", n, cap=metal("8b959d"), phase=phase)
        m.cap(circle(x, y, r, n, phase)[::-1], z, "596570")
    m.column(x, y, -1, 17.5, 3.6, STONE, n, cap=metal("8b959d"), phase=phase)
    for j in range(8):
        a = phase+tau*j/8
        p, q = (x+18.4*cos(a), y+18.4*sin(a)), (x+13*cos(a), y+13*sin(a))
        m.column(*p, -1, .48, 26.4, STEEL, 5, cap=False)
        m.beam((*q, 26), (*q, 31), .3, STEEL, 4)
    if m.detail:
        for j in range(8):
            a = phase+tau*(j+.5)/8
            m.light(x+15*cos(a), y+15*sin(a), 14 if j % 2 else 24, 8, "ffcf8c")
    # Eight ridges with a soft sag between them.
    white = ("f4f0e4", "e6e2d6")
    levels = [(14.4, 30.3), (9.6, 32.6), (4.6, 34.2), (0, 34.9)]
    for (r1, z1), (r2, z2) in zip(levels, levels[1:]):
        def ring(r, z):
            return [(x+r*(1 if i % 2 == 0 else .92)*cos(phase+pi*i/8),
                     y+r*(1 if i % 2 == 0 else .92)*sin(phase+pi*i/8),
                     z+(0 if i % 2 == 0 else .45*r/14.4)) for i in range(16)]
        a, b = ring(r1, z1), ring(r2, z2)
        for i, ((p, q), (s, t)) in enumerate(zip(edges(a), edges(b))):
            tint = white[i % 2]
            m.quad(p, q, t, s, tint) if r2 else m.tri(p, q, s, tint)
            if r1 > 14:
                m.tri(q, p, (x, y, 31.6), "c9c8c0")


def gantry(m, x, y, length, a):
    """A four-chord steel portal beside the main board."""
    def p(s, t, z):
        return x+s*cos(a)-t*sin(a), y+s*sin(a)+t*cos(a), z
    for s in (-1, 1):
        for t in (-1.2, 1.2):
            m.beam(p(s*(length/2-.6), t, 9), p(s*(length/2-.6), t, 23.7), .32, PALE, 4)
    for t in (-1.2, 1.2):
        for z in (18.6, 23.6):
            m.beam(p(-length/2, t, z), p(length/2, t, z), .32, PALE, 4)
        n = 6
        for j in range(n if m.detail else 0):
            u, v = length*(j/n-.5), length*((j+1)/n-.5)
            m.beam(p(u, t, 18.6 if j % 2 else 23.6), p(v, t, 23.6 if j % 2 else 18.6), .2, PALE, 3)


def south(m):
    # Raised plaza over the Great Hall, between the two rotundas.
    deck = [(-46, -86), (-72, -66), (-64, -88), (-62, -113), (-46, -119), (32, -119),
            (48, -113), (50, -92), (59, -68), (40, -88)]
    m.prism(deck, -1, 9.2, STONE, pavers("cbbd9f"))
    for i in (3, 4, 5):
        w = m.wall(deck[i], deck[i+1])
        w.panel(w.length/2, 8.1, w.length, 1.9, PALE, .3)
        n = max(2, round(w.length/6.5))
        for j in range(n):
            w.panel(w.length*(j+.5)/n, 1.8, 4.9, 5, curtain("5b6b70"), .12)
            if m.detail:
                w.box(w.length*j/n, -1, .9, .8, 9, STONE, .4)
    # Two broad stairs and a glazed main entry, kept clear of sign lettering.
    for u in (-34, 21):
        for j in range(9 if m.detail else 3):
            f = 9/(9 if m.detail else 3)
            m.box(u, -119.6-(j+.5)*1.25*f, -1, 13, 1.25*f, 1+9.2-(j+1)*.72*f, "c9c1ae", bottom=False)
    m.box(-7, -121.5, 6.6, 25, 5, .7, PALE)
    for u in (-18, 4):
        m.column(u, -123.3, -1, .4, 7.6, STEEL, 6, cap=False)

    # Main board: corrugated back, dark blank sign band and field-side screen.
    a = radians(-4.2)
    cx, cy = -8.2, -108.9

    def p(s, t):
        return cx+s*cos(a)-t*sin(a), cy+s*sin(a)+t*cos(a)
    clad = standing_seam("a9b3bd")
    for s in (-20, -7, 7, 20):
        m.box(*p(s, 0), 9.2, 2, 4.6, 5.2, STONE, a, bottom=False, top=False)
    m.box(*p(0, .4), 9.2, 32, 3.4, 4.8, STONE, a, bottom=False)
    m.box(*p(0, 0), 14.2, 46, 6.4, 16.8, clad, a, top="8f999f")
    m.box(*p(0, 0), 31, 16, 6.8, 2.5, clad, a, top="8f999f")
    m.box(*p(0, -3.5), 21, 46.4, .7, 3.6, "2b3036", a)
    back = m.wall(p(23, 3.2), p(-23, 3.2))
    back.panel(23, 17.6, 29.2, 8.5, display("5d8796"), .15)
    for s in (5, 41):
        back.panel(s, 17.6, 6.2, 8.5, display("9c7a35"), .15)
    back.panel(23, 15, 43, 1.6, display("9c7a35"), .15)
    back.panel(23, 27.1, 43, 2.4, "343b42", .15)
    if m.detail:
        front = m.wall(p(-23, -3.2), p(23, -3.2))
        for s in (8.5, 21.5, 36.5):
            front.panel(s, 16.2, 9, 1.8, "7b858d", .1)
        for s in (3.5, 29.5, 43):
            m.column(*p(s-23, -4.2), 9.2, .28, 22 if s != 29.5 else 34, PALE, 6)
    # Open stair tower on the river side reaches the highest return.
    for s in (-7.6, -4.6):
        m.beam((*p(s, -5.4), 9.2), (*p(s, -5.4), 42.4), .34, PALE, 4)
    m.beam((*p(-7.6, -5.4), 42.2), (*p(-4.6, -5.4), 42.2), .34, PALE, 4)
    m.box(*p(-6.1, -4.8), 9.2, 2.5, 1.1, 27, "444d55", a)
    if m.detail:
        for j in range(8):
            m.box(*p(-6.1, -5.5), 12+j*3.4, 3, .5, .45, PALE, a)
    gantry(m, *site(-394, -140), 14, radians(25.8-28))
    gantry(m, *site(-321, -107.5), 16, radians(25.8-28))
    rotunda(m, *site(-426, -150), radians(5))
    rotunda(m, *site(-293.3, -88.3), radians(5))
    for u in (-52, -35, 16, 32):
        m.light(u, -121, 5, 12, "ffd394")


def concourse(m):
    """The walkway behind the lower rows, open to the sky at the corners."""
    def behind(stand):
        outer, inner, reach = stand
        return [along((x+reach, y), o, .16) for o, (x, y) in zip(outer, inner)]
    ring = ([(-46, -90), (40, -92)] + behind(EAST)[::-1] + [(74, 96)]
            + [along(a, b, .2) for a, b in zip(NORTH_FRONT, NORTH_BACK)] + [(-78, 96)] + behind(WEST))
    m.cap(ring, 9.0, "a9a89f", [[p[:2] for p in BACK]])


def build(m):
    concourse(m)
    bowl(m)
    for stand, side in ((WEST, -1), (EAST, 1)):
        grandstand(m, stand, side)
    north(m)
    corners(m)
    south(m)
