"""Landmark Orchard, formerly Wheelock Place, on Singapore's Orchard Road.

Local +X runs along Orchard Road towards Paterson Road, +Y faces Orchard Road.
The origin is the middle of the office tower.
"""
from math import atan2, cos, hypot, pi, sin, tau
from art import (ashlar, circle, curved_glass, edges, glass, leaf, metal, turf,
                 warm, window)

CONE = (57.5, 48.5)
BAY = (60.4, 49.9)       # centre of the scooped corner behind the cone
P1, P2 = (62.5, 34.0), (50.0, 62.0)

PLACE = dict(name="Landmark Orchard (Wheelock Place)", at=[103.830565, 1.304754],
             group="attraction", angle=-27.2, view=[12, 6, 42, 18.0, 60, -112], detail=60,
             replace=[[[-40, -37], [-32, -46], [36, -46], [62.5, 34], [69, 43], [69.6, 51], [66, 58],
                       [58, 61], [50, 62], [36, 62], [36, 18.5], [-40, 18.5]]],
             lot=dict(ground=[[-41, -37.4], [-32.4, -47], [36.8, -47], [63.6, 33.4], [70.4, 42.4], [71, 51.4],
                              [67, 59], [58.4, 62.4], [50, 63.2], [34.8, 63.2], [34.8, 19.7],
                              [-41, 19.7]], surface="plaza"))

STONE = ashlar("cbb5a2")
COPING = "d8c6b5"
REVEAL = "7b6c62"
ROOF = "a9a69f"
PANE = glass("35535f")
TEAL = glass("4a8796")
SPANDREL = metal("8fb9bf")
FRAME = metal("bccbce")
WHITE = metal("e6e9e8")
DARK = metal("333c41")
LOUVRE = metal("66605b")
ROOM = warm("7d8b8b")
SHOP = window("8d938c")

ROOF_Z, TOP = 27.2, 28.2           # podium deck and parapet
GLASS_TOP, SHOULDER = 93.6, 44.4   # sixteen office floors at 4.1 m
FLOOR = 4.1


def scoop(centre, a, b, n):
    """A concave corner. Follows the arc clockwise from a to b."""
    x, y = centre
    r = hypot(a[0]-x, a[1]-y)
    s, e = atan2(a[1]-y, a[0]-x), atan2(b[1]-y, b[0]-x)
    while e > s:
        e -= tau
    return [a] + [(x+r*cos(s+(e-s)*i/n), y+r*sin(s+(e-s)*i/n)) for i in range(1, n)] + [b]


def lively(*key, every=8):
    """A fixed scatter of occupied rooms, equal at both levels of detail."""
    v = 17
    for k in key:
        v = (v*131 + k*k*37 + k*101 + 7) % 10007
    return v % every == 0


# Podium

def openings(m, a, b, n, key):
    """The stone screen. Tall shop bays under four rows of square windows."""
    w = m.wall(a, b)
    step = w.length/n
    for i in range(n):
        s = step*(i+.5)
        for row, (z, wide, high) in enumerate(((.9, 3.5, 7.2), (10.6, 2.9, 2.5), (14.9, 2.9, 2.5),
                                               (19.2, 2.9, 2.5), (23.3, 2.9, 2.3))):
            on = lively(key, i, row, every=3 if row == 0 else 8)
            if m.detail:
                w.panel(s, z, wide, high, REVEAL, .05)
                w.panel(s+.18, z, wide-.36, high-.42, PANE, .09)
                if row == 0:
                    w.panel(s, 4.5, wide, .3, FRAME, .14)
            else:
                w.panel(s, z, wide, high, PANE, .09)
            if on:
                w.panel(s+.18, z+.25, wide-1, min(high, 3.4)-.9, SHOP if row == 0 else ROOM, .13)


def service(m, a, b, n):
    w = m.wall(a, b)
    for i in range(n):
        for z in (10.6, 14.9, 19.2, 23.3):
            if i % 3 == 1:
                w.panel(w.length*(i+.5)/n, z, 2.4, 2.6, LOUVRE, .07)
            elif m.detail:
                w.panel(w.length*(i+.5)/n, z, 3, 2.8, "bda793", .05)


def bay_glass(m, path, key):
    """Curved shop glazing held between the ends of two stone walls."""
    for i, (a, b) in enumerate(zip(path, path[1:])):
        w = m.wall(a, b)
        s = w.length/2
        w.panel(s, .3, w.length, 4.7, PANE, .05)
        w.panel(s, 5.8, w.length, 18.9, TEAL, .05)
        for f, z in enumerate((9.2, 13.5, 17.8, 22.1)):
            w.panel(s, z, w.length, 1.25, SPANDREL, .1)
            if lively(key, i, f, every=7):
                w.panel(s, z-2.8, w.length*.86, 2.4, ROOM, .1)
        if m.detail:
            for z in (5.8, 24.6):
                w.panel(s, z, w.length, .18, FRAME, .16)
            for t in (.04, w.length/2):
                w.panel(t, 5.8, .1, 18.9, FRAME, .15)


def podium(m):
    front = scoop(BAY, P1, P2, 14)
    side = scoop((-40, 18.5), (-30, 18.5), (-40, 8.5), 8)
    ring = [(-40, -37), (-32, -46), (36, -46)] + front + [(36, 62), (36, 18.5)] + side
    m.sides(ring, 0, ring, TOP, STONE)
    m.cap(ring, ROOF_Z, ROOF)
    # Inner face and coping of the parapet.
    k = len(ring)
    inner = []
    for i, (x, y) in enumerate(ring):
        (ax, ay), (bx, by) = ring[i-1], ring[(i+1) % k]
        u, v = hypot(x-ax, y-ay), hypot(bx-x, by-y)
        n1, n2 = (-(y-ay)/u, (x-ax)/u), (-(by-y)/v, (bx-x)/v)
        q = .55/max(.35, 1+n1[0]*n2[0]+n1[1]*n2[1])
        inner.append((x+q*(n1[0]+n2[0]), y+q*(n1[1]+n2[1])))
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, TOP), (*b, TOP), (*d, TOP), (*c, TOP), COPING)
        m.quad((*d, ROOF_Z), (*c, ROOF_Z), (*c, TOP), (*d, TOP), STONE)
    openings(m, (36, -46), P1, 13, 3)
    openings(m, P2, (36, 62), 3, 5)
    openings(m, (-32, -46), (36, -46), 11, 11)
    openings(m, (-40, 8.5), (-40, -37), 8, 13)
    openings(m, (-40, -37), (-32, -46), 2, 17)
    service(m, (36, 62), (36, 18.5), 7)
    service(m, (36, 18.5), (-30, 18.5), 11)
    # Car park entrance from the lane beside Liat Towers.
    lane = m.wall((36, 18.5), (-30, 18.5))
    lane.panel(60.5, .15, 6.4, 3.6, DARK, .09)
    bay_glass(m, front, 19)
    bay_glass(m, side, 23)
    # Planted edge, plant rooms and vents. Positions on the deck are estimates.
    m.box(41.3, -7, ROOF_Z, 2.6, 56, .8, COPING, -.3199, top=turf("6f8d54"), bottom=False)
    for x, y, w, d, h in ((-26, -33, 13, 9, 3.1), (4, -36, 18, 7, 2.7), (41, 38, 6, 10, 2.6)):
        m.box(x, y, ROOF_Z, w, d, h, "bdb8af", top="98978f", bottom=False)
        if m.detail:
            for t in (-.28, 0, .28):
                m.box(x+t*w, y, ROOF_Z+h, w*.17, min(d*.5, 3), .7, LOUVRE, bottom=False)
    if m.detail:
        for i in range(12):
            t = -25+i*4.6
            m.ellipsoid(41.3+t*sin(.3199), -7+t*cos(.3199), ROOF_Z+1.3, 1.2, 1.3, .9+.25*(i % 3),
                        leaf("587c48"), n=6, rows=4)


# Office tower

def octagon(h, c=6.5):
    return [(c-h, -h), (h-c, -h), (h, c-h), (h, h-c), (h-c, h), (c-h, h), (-h, h-c), (-h, c-h)]


def half(z):
    """The glass walls lean in from the deck to the crown."""
    return 16.0-2.2*(z-ROOF_Z)/(GLASS_TOP-ROOF_Z)


def patch(m, side, z, top, s, e, tint, out):
    """Part of a leaning tower wall, from fraction s to e."""
    def at(t, h):
        ring = octagon(half(h))
        (ax, ay), (bx, by) = ring[side], ring[(side+1) % 8]
        n = hypot(bx-ax, by-ay)
        return ax+(bx-ax)*t+out*(by-ay)/n, ay+(by-ay)*t-out*(bx-ax)/n, h
    m.quad(at(s, z), at(e, z), at(e, top), at(s, top), tint)


def tower(m):
    m.prism(octagon(half(ROOF_Z)), ROOF_Z, GLASS_TOP, TEAL, WHITE, roof=octagon(half(GLASS_TOP)))
    base = GLASS_TOP-16*FLOOR
    for side in range(8):
        n = 9 if side % 2 == 0 else 4
        for f in range(16):
            z = base+f*FLOOR
            if side % 2 == 0 and z < SHOULDER-1:
                continue
            patch(m, side, z+2.75, z+FLOOR, 0, 1, SPANDREL, .05)
            for i in range(n):
                if lively(side+2, f, i, every=9):
                    patch(m, side, z+.25, z+2.6, (i+.08)/n, (i+.92)/n, ROOM, .07)
            if m.detail:
                patch(m, side, z+.02, z+.16, 0, 1, FRAME, .1)
        if m.detail:
            low = SHOULDER if side % 2 == 0 else ROOF_Z
            for i in range(n+1):
                t = min(max(i/n, .006), .994)
                patch(m, side, low, GLASS_TOP, t-.045/n, t+.045/n, FRAME, .12)
    # Stone shoulders on four sides leave the glazed corners running to the deck.
    for q in range(4):
        c, s = cos(q*pi/2), sin(q*pi/2)

        def turn(x, y):
            return x*c-y*s, x*s+y*c
        low = [turn(*p) for p in ((-9.5, -17.9), (9.5, -17.9), (9.5, -14), (-9.5, -14))]
        high = [turn(*p) for p in ((-9, -16.1), (9, -16.1), (9, -14), (-9, -14))]
        m.prism(low, ROOF_Z, SHOULDER, STONE, COPING, roof=high)
        for f in range(4):
            z = ROOF_Z+1.5+f*FLOOR
            for i in range(6):
                x = -7.3+i*2.92

                def at(u, h):
                    return (*turn(u, -17.98+1.8*(h-ROOF_Z)/(SHOULDER-ROOF_Z)), h)
                tint = ROOM if lively(q+31, f, i, every=8) else PANE
                m.quad(at(x-.72, z), at(x+.72, z), at(x+.72, z+1.7), at(x-.72, z+1.7), tint)
    crown(m)


def crown(m):
    n = 36 if m.detail else 24
    m.prism(circle(0, 0, 14.4, n), GLASS_TOP-.5, 96.7, WHITE, cap=False, bottom=True)
    m.column(0, 0, 96.7, 14.4, 11.5, WHITE, n, upper=.35)

    def at(a, r, out=.09):
        return r*cos(a), r*sin(a), 96.7+11.5*(14.4-r)/14.05+out
    # The ring of dark ventilation slots around the conical cap.
    for i in range(36):
        a = tau*(i+.5)/36
        m.quad(at(a-.045, 10.4), at(a+.045, 10.4), at(a+.045, 7.5), at(a-.045, 7.5), DARK)
    if m.detail:
        for r in (12.5, 5.2, 2.7):
            for i in range(n):
                m.wire(at(tau*i/n, r), at(tau*(i+1)/n, r), .04, FRAME)
        m.edge(circle(0, 0, 14.45, n), 95.1, .08, FRAME, 4)
    m.column(0, 0, 108.2, .16, .8, WHITE, 6)


# Entrance cone

def cone(m):
    x, y = CONE
    n = 24
    foot, tip = 6.1, 48.0

    def r(z):
        return 12*(tip-z)/(tip-foot)

    def at(i, z, out=.04):
        a = tau*i/n
        return x+(r(z)+out)*cos(a), y+(r(z)+out)*sin(a), z
    # Entrance hall below the raised skirt.
    m.column(x, y, 0, 10.4, 5, PANE, n, cap=False)
    for i in range(n):
        a = tau*(i+.5)/n
        facing = -.95 < a-tau*(a > pi) < 2.35
        if facing and i % 3 != 1:
            w = m.wall((x+10.5*cos(a-.1), y+10.5*sin(a-.1)), (x+10.5*cos(a+.1), y+10.5*sin(a+.1)))
            w.panel(w.length/2, .4, w.length, 2.9, SHOP, .05)
    m.prism(circle(x, y, 12.35, n), 4.9, foot, WHITE, bottom=True)
    for a in (-.75, -.1, .95, 1.6, 2.3):
        m.beam((x+12.6*cos(a), y+12.6*sin(a), 0), (x+11.5*cos(a), y+11.5*sin(a), 5), .55, WHITE, 4)
    m.lathe(x, y, [(r(z), z) for z in (foot, 17, 28.6)], curved_glass("4c94a1"), n)
    m.lathe(x, y, [(r(z), z) for z in (28.6, 38, 44.1)], curved_glass("72b3bb"), n)
    for z in (17, 28.6, 38):
        m.column(x, y, z-.17, r(z)+.16, .34, WHITE, n)
    levels = [foot+i*2.18 for i in range(18)]
    for i in range(n):
        upper = 44.1 if i % 3 == 0 else 38 if i % 3 == 1 and m.detail else 28.6
        if m.detail or i % 3 == 0:
            m.wire(at(i, foot, .08), at(i, upper, .08), .055, FRAME)
    if m.detail:
        for z in levels[1:]:
            for i in range(n):
                m.wire(at(i, z, .08), at(i+1, z, .08), .04, FRAME)
    # Open dark collar and white point.
    m.column(x, y, 44.1, r(44.1), 1.3, DARK, 12, upper=r(45.4), cap=False)
    m.column(x, y, 45.4, r(45.4)+.14, tip-45.4, WHITE, 12, upper=0)
    m.light(x+11*cos(.7), y+11*sin(.7), 3.6, 13, "ffd49a")


def build(m):
    podium(m)
    tower(m)
    cone(m)
