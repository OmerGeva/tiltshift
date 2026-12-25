"""Philadelphia High School for Creative and Performing Arts, 901 South Broad Street.

The granite library of 1878 faces Broad Street on -Y. The school of 1997 stands
behind it on +Y. +X runs south. Plan and heights follow federal laser returns.
Openings are counted from photographs and spaced by eye.
"""
from math import cos, pi, sin, tau

from art import (ashlar, brass, edges, glass, metal, pavers,
                 rectangle, standing_seam, warm)


PLACE = dict(
    name="Philadelphia High School for Creative and Performing Arts",
    at=[-75.16559069, 39.9394389], angle=-99.6, group="attraction",
    view=[0, 6, 8, 18.55, 56, 112], detail=70,
    replace=[[(-33.4, -16.9), (33.4, -16.9), (33.4, 58.7), (-33.4, 58.7)]],
    lot=dict(ground=[(-41.8, -55.2), (41.8, -55.2), (41.8, -31), (34.2, -23.5), (34.2, 59),
                     (-34.2, 59), (-34.2, -23.5), (-41.8, -31)]))

GRANITE = ashlar("cbc1b3")
PALE = "d9d0c3"
SHADE = "a99f93"
DARK = "81796f"
FLUTE = "d3cabd"
ROOF = standing_seam("918f83")
MONITOR = standing_seam("86857b")
BLOCK = ashlar("ad9f8e")
BASE = "d8d2c6"
TAN = ashlar("d6c6ab")
BAND = "958b80"
MEMBRANE = "8b867c"
WHITE = "e6e6e0"
RED = metal("7c2a37")
GLASS = glass("3b454d")
DOOR = metal("66503d")
IRON = metal("2b2d2d")
STEEL = metal("a5a9a8")
CURB = "8d8c83"
LAWN = "7d9a58"
DRIVE = pavers("b7b0a2")
PAVING = pavers("c4bcb0")
FLOOR = 4.35
EAVE = 16.65


def occupied(*key):
    """The same few rooms stay lit at both levels of detail."""
    n = 17
    for k in key:
        n = (n*31+int(k)*7+11) % 9973
    return n % 9 < 2


def pane(m, side, s, z, w, h, key, out=.06, frame=DARK):
    side.panel(s, z, w, h, warm("d8b98a") if occupied(*key) else GLASS, out)
    if m.detail:
        side.panel(s, z, .09, h, frame, out+.04)
        side.panel(s, z+h*.5, w, .09, frame, out+.04)


def slope(m, a, b, tint):
    """A roof plane between two level lines, each given as x, y, x, y, z."""
    m.quad((a[0], a[1], a[4]), (a[2], a[3], a[4]), (b[2], b[3], b[4]), (b[0], b[1], b[4]), tint)


def gable(m, x0, x1, y0, y1, eave, top, tint):
    """Ridge parallel to Y."""
    c = (x0+x1)/2
    slope(m, (x1, y0, x1, y1, eave), (c, y0, c, y1, top), tint)
    slope(m, (x0, y1, x0, y0, eave), (c, y1, c, y0, top), tint)


def pediment(m, side, half, z, top, relief=False):
    """Raking cornice over a recessed triangle. The wall gives the eave line."""
    s = side.length/2
    p = side.pt
    band = .62
    inner = half-band*half/(top-z)
    for k in (-1, 1):
        a, b = p(s+k*half, z, .02), p(s, top, .02)
        c, d = p(s, top-band, .02), p(s+k*inner, z, .02)
        e, f = p(s, top-band, -.9), p(s+k*inner, z, -.9)
        if k > 0:
            m.quad(a, b, c, d, PALE)
            m.quad(d, c, e, f, DARK)
        else:
            m.quad(b, a, d, c, PALE)
            m.quad(c, d, f, e, DARK)
    m.tri(p(s-inner, z, -.9), p(s+inner, z, -.9), p(s, top-band, -.9), GRANITE)
    side.panel(s, z-.08, 2*half, .1, PALE, .03)
    if relief and m.detail:
        # A plain low triangle and discs stand for the carved foliage.
        h = (top-z)*.52
        w = inner*.5
        m.tri(p(s-w, z+.35, -.82), p(s+w, z+.35, -.82), p(s, z+.35+h, -.82), SHADE)
        for i in range(-3, 4):
            r = .42-.07*abs(i)
            ring = [p(s+i*w*.235+r*cos(tau*j/10), z+.72+(3-abs(i))*.09+r*sin(tau*j/10), -.76) for j in range(10)]
            for j in range(1, 9):
                m.tri(ring[0], ring[j], ring[j+1], PALE)


def column(m, x, y, r=.9):
    if m.detail:
        n = 32
        low, high = [[(x+q*k*cos(tau*i/n), y+q*k*sin(tau*i/n)) for i in range(n)
                      for k in [.92 if i % 2 else 1]] for q in (r, r*.8)]
        m.sides(low, FLOOR, high, 12.6, FLUTE)
        m.column(x, y, 12.6, r*.8, .45, PALE, 16, r*1.12, cap=False)
        m.box(x, y, 13.05, r*2.3, r*2.3, .45, PALE, top=False)
    else:
        m.column(x, y, FLOOR, r, 8.7, FLUTE, 8, r*.8, cap=False)
        m.box(x, y, 13.05, r*2.3, r*2.3, .45, PALE, top=False, bottom=False)


def frieze(m, side, count, margin=.45):
    side.panel(side.length/2, 14.42, side.length, .13, PALE, .09)
    side.panel(side.length/2, 15.72, side.length, .18, DARK, .07)
    if not m.detail:
        return
    step = (side.length-2*margin)/count
    for i in range(count+1):
        s = margin+i*step
        for t in (-.26, 0, .26):
            side.panel(s+t, 14.55, .17, 1.15, PALE, .09)
        if i < count:
            side.panel(s+step/2, 14.68, step-1.15, .9, SHADE, .05)


def library(m):
    # Raised floor, shared by the three porches and the recessed links.
    base = [(-33, -14.4), (-15.7, -14.4), (-15.7, -16.6), (15.7, -16.6), (15.7, -14.4), (33, -14.4),
            (33, 13.8), (-33, 13.8)]
    m.prism(base, 0, FLOOR, GRANITE, PAVING)
    walls = [(-32.65, -10), (32.65, -10), (32.65, 13.6), (-32.65, 13.6)]
    m.prism(walls, FLOOR, 13.5, GRANITE, cap=False)
    # Entablature follows every step of the plan.
    ent = [(-32.7, -14), (-21.2, -14), (-21.2, -10.06), (-15, -10.06), (-15, -16), (15, -16),
           (15, -10.06), (21.2, -10.06), (21.2, -14), (32.7, -14), (32.7, 13.65), (-32.7, 13.65)]
    m.prism(ent, 13.5, 15.9, GRANITE, cap=False)
    for x, w, y0 in ((-26.95, 11.5, -14), (0, 30, -16), (26.95, 11.5, -14)):
        m.quad((x-w/2, -10, 13.5), (x+w/2, -10, 13.5), (x+w/2, y0, 13.5), (x-w/2, y0, 13.5), SHADE)
    eave = [(-34, -14.95), (-20.2, -14.95), (-20.2, -10.75), (-16, -10.75), (-16, -16.95), (16, -16.95),
            (16, -10.75), (20.2, -10.75), (20.2, -14.95), (34, -14.95), (34, 14.5), (-34, 14.5)]
    m.prism(eave, 15.9, EAVE, PALE, ROOF, bottom=True)
    sides = m.walls(ent)
    for i, n in ((0, 6), (2, 3), (4, 14), (6, 3), (8, 6), (9, 13), (11, 13)):
        frieze(m, sides[i], n)

    for i in range(8):
        column(m, -14.1+i*28.2/7, -15.05)
    for k in (-1, 1):
        for i in range(4):
            column(m, k*(22.2+i*3.2), -13.05, .84)

    front = m.wall((-32.65, -10), (32.65, -10))
    mid = 32.65
    for x in (-4.03, 0, 4.03):
        front.panel(mid+x, FLOOR, 2.75, 5.0, PALE, .05)
        front.panel(mid+x, FLOOR, 2.05, 4.35, DOOR, .1)
        if m.detail:
            front.panel(mid+x, FLOOR, .06, 4.35, IRON, .14)
            for t in (-.52, .52):
                for j in range(5):
                    front.panel(mid+x+t, FLOOR+.25+j*.8, .62, .56, brass("84694c"), .13)
    for j, x in enumerate((-12.09, -8.06, 8.06, 12.09)):
        pane(m, front, mid+x, 4.95, 1.75, 3.5, (1, j), .08)
    for k in (-1, 1):
        for j in range(3):
            pane(m, front, mid+k*(23.8+j*3.2), 4.95, 1.55, 3.5, (2, k+3, j), .08)
        if m.detail:
            front.panel(mid+k*18.1, 10.7, 4.3, 1.9, SHADE, .05)
            front.panel(mid+k*18.1, 9.9, 4.9, .22, PALE, .07)
            front.panel(mid+k*18.1, 5.05, 4.3, 4.3, SHADE, .05)

    # North and south ends. Four piers make three window bays.
    for k in (-1, 1):
        x = k*32.88
        m.box(x, 1.25, 0, .5, 13.3, FLOOR+.03, GRANITE, top=False, bottom=False)
        m.box(k*32.8, 1.25, FLOOR, .5, 12.9, 11.55, GRANITE, top=False, bottom=False)
        side = m.wall((k*33.05, 1.25-k*6.45), (k*33.05, 1.25+k*6.45))
        for i in range(4):
            side.box(1.05+i*3.6, FLOOR, 1.35, .5, 9.15, PALE, .06)
        for i in range(3):
            s = 2.85+i*3.6
            pane(m, side, s, 5.5, 1.35, 3.9, (3, k+3, i))
            pane(m, side, s, 11.5, 1.2, 1.4, (4, k+3, i))
            pane(m, side, s, 1.3, 1.5, 2.1, (5, k+3, i), .16)
            if m.detail:
                side.panel(s, 9.95, 1.7, 1.0, SHADE, .05)
        frieze(m, side, 6)
        long = m.wall((k*32.65, 1.8-k*11.8), (k*32.65, 1.8+k*11.8))
        if m.detail:
            for y in (-7.7, 10.7):
                s = (y-1.8)*k+11.8
                long.panel(s, 10.9, 3.4, 2, SHADE, .06)
                long.panel(s, 9.9, 4.2, .2, PALE, .06)
        # The small side gable reaches out over its own eave.
        m.box(k*34.2, 1.25, 15.9, .7, 13.4, .75, PALE, top=False)
        end = m.wall((k*34.5, 1.25-k*6.6), (k*34.5, 1.25+k*6.6))
        pediment(m, end, 6.6, EAVE, 18.2)
        xs = (k*34.5, k*22)
        for t in (-1, 1):
            a = (xs[0], 1.25+t*6.6, xs[1], 1.25+t*6.6, EAVE)
            b = (xs[0], 1.25, xs[1], 1.25, 18.2)
            if k*t > 0:
                a, b = b, a
            slope(m, a, b, ROOF)


def library_roof(m):
    gable(m, -16, 16, -16.95, 14.5, EAVE, 19.95, ROOF)
    front = m.wall((-16, -16.95), (16, -16.95))
    pediment(m, front, 16, EAVE, 19.95, True)
    m.tri((16, 14.5, EAVE), (-16, 14.5, EAVE), (0, 14.5, 19.95), GRANITE)
    for k in (-1, 1):
        x0, x1 = sorted((k*20.2, k*34))
        gable(m, x0, x1, -14.95, 14.5, EAVE, 18.2, ROOF)
        pediment(m, m.wall((x0, -14.95), (x1, -14.95)), 6.9, EAVE, 18.2)
        m.tri((x1, 14.5, EAVE), (x0, 14.5, EAVE), (k*27.1, 14.5, 18.2), GRANITE)
        # Links pitch toward front and back, under the raised monitor.
        a, b = sorted((k*13, k*23))
        slope(m, (a, -10.75, b, -10.75, EAVE), (a, 1.6, b, 1.6, 18.45), ROOF)
        slope(m, (b, 14.5, a, 14.5, EAVE), (b, 1.6, a, 1.6, 18.45), ROOF)
        a, b = sorted((k*13.4, k*21.7))
        monitor(m, a, b, 18.3, 18.9)
    monitor(m, -13.4, 13.4, 18.75, 19.35)
    for x in (-10.1, 10.1):
        for y in (-6.6, 9.4):
            m.box(x, y, 16.9, 8.2, 3.5, 2.55, CURB, top=GLASS, bottom=False)
            if m.detail:
                for i in range(6):
                    m.box(x-4.05+i*1.62, y, 19.45, .13, 3.5, .1, WHITE, bottom=False)
                m.box(x, y, 19.45, 8.2, .13, .1, WHITE, bottom=False)
    for x, y, w, top in ((0, 1.5, 1.8, 21.85), (-14.7, 1.6, 1.5, 20.4), (14.7, 1.6, 1.5, 20.4),
                         (-23.8, 1.5, 1.9, 20.15), (23.8, 1.5, 1.9, 20.15), (-21.6, -6.6, 1.2, 19.4),
                         (21.6, -6.3, 1.2, 19.75), (-21.4, 10.6, 1.2, 19.4), (21.6, 8.8, 1.2, 19.75)):
        m.box(x, y, 16.7, w, w, top-17.05, GRANITE, top=False, bottom=False)
        m.box(x, y, top-.35, w+.3, w+.3, .35, PALE)
        if m.detail and w > 1.4:
            for side in m.walls(rectangle(x, y, w, w)):
                for t in (-.25, .25):
                    side.panel(w/2+t*w, top-1.05, w*.28, .55, IRON, .03)


def monitor(m, x0, x1, eave, top):
    ring = [(x0, -4.4), (x1, -4.4), (x1, 7.6), (x0, 7.6)]
    m.prism(ring, 17, eave, CURB, cap=False)
    slope(m, (x0, -4.4, x1, -4.4, eave), (x0, 1.6, x1, 1.6, top), MONITOR)
    slope(m, (x1, 7.6, x0, 7.6, eave), (x1, 1.6, x0, 1.6, top), MONITOR)
    m.tri((x1, -4.4, eave), (x1, 7.6, eave), (x1, 1.6, top), CURB)
    m.tri((x0, 7.6, eave), (x0, -4.4, eave), (x0, 1.6, top), CURB)


def flat(m, ring, z, roof, wall, cap, lip=.45, skip=()):
    """Flat roof behind a parapet. The laser return is the roof itself."""
    for i, (a, b) in enumerate(edges(ring)):
        top = roof if i in skip else roof+lip
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), wall)
    m.cap(ring, roof, cap)
    n = len(ring)
    x = sum(p[0] for p in ring)/n
    y = sum(p[1] for p in ring)/n
    inner = [(a+(.35 if a < x else -.35), b+(.35 if b < y else -.35)) for a, b in ring]
    for i, ((a, b), (c, d)) in enumerate(zip(edges(ring), edges(inner))):
        if i in skip:
            continue
        m.quad((*a, roof+lip), (*b, roof+lip), (*d, roof+lip), (*c, roof+lip), PALE)
        m.quad((*d, roof), (*c, roof), (*c, roof+lip), (*d, roof+lip), wall)


def studio(m, side, s, key):
    """A tall red frame, three lights wide, with a solid panel at each floor."""
    side.panel(s, 3.7, 3.5, 7.9, RED, .06)
    for j, (z, h) in enumerate(((4.0, 2.5), (6.65, 1.0), (8.45, 2.85))):
        lit = occupied(*key, j)
        if not m.detail and j != 1:
            side.panel(s, z, 3.0, h, GLASS, .1)
        for i in range(3):
            tint = warm("e0bd88") if lit and i != key[-1] % 3 else GLASS
            if m.detail or (lit and i != key[-1] % 3):
                side.panel(s+(i-1)*1.08, z, .82, h, tint, .14)
        if m.detail:
            side.panel(s, z+h*.5, 3.3, .1, RED, .17)
    if m.detail:
        side.panel(s, 11.6, 3.9, .3, BAND, .08)
        for t in (-.72, .72):
            side.panel(s+t, 1.15, .95, 1.05, GLASS, .11)


def school(m):
    # Four bays stand forward at each corner, under a wide ledge.
    low = [(-32.4, 20.5), (32.4, 20.5), (32.4, 58.3), (18.5, 58.3), (18.5, 57), (-18.5, 57),
           (-18.5, 58.3), (-32.4, 58.3)]
    m.prism(low, 0, 2.95, BASE, cap=False)
    m.prism(low, 2.95, 13.55, BLOCK, cap=False)
    for k in (-1, 1):
        x0, x1 = sorted((k*18.5, k*33))
        ledge = [(x0, 20.2), (x1, 20.2), (x1, 58.75), (x0, 58.75)]
        m.prism(ledge, 13.55, 14.3, PALE, BAND, bottom=True)
        # Lower wings bridge from the old east wall to the new school.
        x0, x1 = sorted((k*20.5, k*28.85))
        m.prism([(x0, 13.5), (x1, 13.5), (x1, 20.6), (x0, 20.6)], 0, 14, BLOCK, BAND)
        outer = m.wall((k*28.85, 17.05-k*3.55), (k*28.85, 17.05+k*3.55))
        studio(m, outer, 3.55, (6, k+3))
        side = m.wall((k*32.4, 39.4-k*18.9), (k*32.4, 39.4+k*18.9))
        for i in range(5):
            studio(m, side, 4.8+i*7.05, (7, k+3, i))
        side.panel(18.9, 12.35, 37.8, .22, BAND, .07)
        rear = m.wall((max(k*18.5, k*32.4), 58.3), (min(k*18.5, k*32.4), 58.3))
        for i in range(2):
            studio(m, rear, 3.6+i*6.7, (8, k+3, i))
        rear.panel(6.95, 12.35, 13.9, .22, BAND, .07)

    middle = m.wall((18.5, 57), (-18.5, 57))
    for i in range(5):
        studio(m, middle, 4.3+i*7.1, (9, i))
    upper = [(-30.55, 21.6), (30.55, 21.6), (30.55, 57.15), (-30.55, 57.15)]
    flat(m, upper, 13.5, 18.9, TAN, MEMBRANE, skip=(0,))
    for k in (-1, 1):
        m.box(k*25.55, 21.78, 18.9, 10, .35, .45, TAN, top=PALE, bottom=False)
    for f, side in enumerate(m.walls(upper)):
        if f == 0:
            continue
        side.panel(side.length/2, 17.05, side.length, .55, BAND, .05)
        n = 5 if f != 2 else 8
        for i in range(n):
            s = side.length*(i+.5)/n
            side.panel(s, 15.0, 4.1, 1.75, GLASS, .07)
            for j in range(4):
                if occupied(10, f, i, j):
                    side.panel(s-1.54+j*1.03, 15.05, .9, 1.65, warm("dfbf8f"), .11)
                if m.detail and j:
                    side.panel(s-2.05+j*1.03, 15.0, .09, 1.75, STEEL, .14)

    # A white pitched roof joins the two buildings on the library's axis.
    m.prism([(-20.5, 14.2), (20.5, 14.2), (20.5, 21.7), (-20.5, 21.7)], 13.5, 18.9, TAN, MEMBRANE)
    gable(m, -9.6, 9.6, 14.2, 30.7, 18.9, 21.1, WHITE)
    m.tri((-9.6, 14.2, 18.9), (9.6, 14.2, 18.9), (0, 14.2, 21.1), WHITE)
    flat(m, [(11.9, 20.2), (20.1, 20.2), (20.1, 28.6), (11.9, 28.6)], 18.9, 23, TAN, MEMBRANE, 1.1)
    m.box(.2, 25.6, 19, 2, 2, 3.6, GRANITE)

    pent = [(-20.3, 30.7), (24, 30.7), (24, 44.2), (20.3, 44.2), (20.3, 49.9),
            (-20.3, 49.9), (-20.3, 44.2), (-23.3, 44.2), (-23.3, 37), (-20.3, 37)]
    m.prism(pent, 18.9, 23.4, TAN, MEMBRANE)
    for side in m.walls(pent):
        side.panel(side.length/2, 23.1, side.length, .34, PALE, .05)
        if m.detail and side.length > 15:
            side.panel(side.length/2, 21.2, side.length, .4, BAND, .04)
    flat(m, [(16.2, 38.4), (24.04, 38.4), (24.04, 44.24), (16.2, 44.24)], 23.4, 27.6, TAN, MEMBRANE, .4)
    equipment(m)


def equipment(m):
    # Chiller with two fans, then smaller units at their surveyed places.
    m.box(.2, 36.7, 23.4, 7.8, 6.3, .7, IRON)
    m.box(.2, 36.7, 24.1, 7.4, 5.8, 3.3, STEEL, top=BAND)
    for x in (-1.7, 2.1):
        m.column(x, 36.7, 27.4, 1.5, .4, STEEL, 16 if m.detail else 8, cap=IRON)
    for x, y, z, w, d, h in ((-9.6, 37.3, 23.4, 5.4, 2.5, 2.4), (-14.9, 42, 23.4, 1.8, 2.4, 1.3),
                             (4.6, 41.2, 23.4, 8.6, 1.5, .9), (12.5, 33.2, 23.4, 1.5, 9.8, .8),
                             (10.6, 38.4, 23.4, 4.8, 1.5, .8),
                             (-26.2, 28.8, 18.9, 2.1, 8.6, 1.65), (-26.2, 49.8, 18.9, 2.1, 6.8, 1.65)):
        m.box(x, y, z, w, d, h, STEEL)
    if m.detail:
        for x in (-16, -8.4, -3, 2.5, 8, 14, 20, 25):
            m.column(x, 53.6, 18.9, .48, .8, STEEL, 10, .62)
            m.column(x, 53.6, 19.7, .66, .3, WHITE, 10, .3)
        for x, y in ((-8, 46), (6, 46.5), (12, 44), (-14, 33.5), (-28.6, 40), (27, 34), (27, 48)):
            m.column(x, y, 18.9 if abs(x) > 24 else 23.4, .4, .9, STEEL, 8, .5)


GRADE = ((-55, 0), (-54, .45), (-50, .92), (-41, 1.32), (-32, 1.76), (-24, 2.0), (-14, 2.0))


def grade(y):
    for (a, p), (b, q) in zip(GRADE, GRADE[1:]):
        if y <= b:
            return p+(q-p)*max(0, y-a)/(b-a)
    return 2.0


def drive_line(n):
    """Half an oval, open to Broad Street. Its line follows a dip in the laser ground."""
    return [(27.3*cos(pi*i/n), -54+25*sin(pi*i/n)) for i in range(n+1)]


def grounds(m):
    # The lawn climbs two metres from Broad Street. The live map keeps the side yards.
    def half(y):
        # The yard entrances cut both back corners of the terrace.
        return 41.5 if y <= -31 else 34 if y >= -23.5 else 41.5-(y+31)

    ys = sorted({y for y, _ in GRADE} | {-31, -23.5})
    for a, b in zip(ys, ys[1:]):
        p, q, u, v = grade(a), grade(b), half(a), half(b)
        m.quad((-u, a, p), (u, a, p), (v, b, q), (-v, b, q), LAWN)
        m.quad((u, a, 0), (v, b, 0), (v, b, q), (u, a, p), GRANITE)
        m.quad((-v, b, 0), (-u, a, 0), (-u, a, p), (-v, b, q), GRANITE)

    path = drive_line(32 if m.detail else 12)
    for wide, lift, tint in ((3.1, .07, PALE), (2.75, .11, DRIVE)) if m.detail else ((2.75, .1, DRIVE),):
        rim = []
        for i, (x, y) in enumerate(path):
            c, s = cos(pi*i/(len(path)-1)), sin(pi*i/(len(path)-1))
            row = []
            for t in (wide, -wide):
                yy = y+t*s
                row.append((x+t*c, yy, grade(yy)+lift))
            rim.append(row)
        for (a, b), (c, d) in zip(rim, rim[1:]):
            m.quad(b, a, c, d, tint)
    m.box(0, -25.3, 1.9, 27.5, 4.4, .2, PAVING, bottom=False)

    # Two flights with a landing between them.
    if m.detail:
        for i in range(7):
            m.box(0, (-23.2+i*.4-16.6)/2, 2+i*.18, 25.6, 6.6-i*.4, .18, PALE, bottom=False)
        for i in range(5):
            m.box(0, (-18.6+i*.4-16.6)/2, 3.26+i*.2, 19.6, 2-i*.4, .2, PALE, bottom=False)
    else:
        m.box(0, -19.3, 2, 25.6, 5.4, .65, PALE, bottom=False)
        m.box(0, -18.7, 2.65, 25.6, 4.2, .61, PALE, bottom=False)
        m.box(0, -17.2, 3.26, 19.6, 1.2, .6, PALE, bottom=False)
    for k in (-1, 1):
        m.box(k*11.3, -17.6, 2, 3, 2, FLOOR-2, GRANITE, top=PAVING, bottom=False)
        if m.detail:
            for x in (3.2, 8.9):
                m.beam((k*x, -23, 2.95), (k*x, -20.6, 4.15), .05, IRON, 4)
                m.beam((k*x, -20.6, 4.15), (k*x, -17, 5.25), .05, IRON, 4)
                for y, z, h in ((-23, 2, .95), (-20.6, 3.2, .95), (-17, 4.3, .95)):
                    m.beam((k*x, y, z), (k*x, y, z+h), .05, IRON, 4)
            # Porch lamp standards stand between the end columns.
            m.column(k*12.1, -14.9, FLOOR, .16, 2.9, IRON, 8, .08)
            m.column(k*12.1, -14.9, FLOOR+2.9, .2, .55, warm("ffd49a"), 8, .28)
            m.column(k*12.1, -14.9, FLOOR+3.45, .32, .25, IRON, 8, .05)
        m.light(k*12.1, -14.9, FLOOR+3.1, 6.5, "ffd096")
        m.light(k*27, -12.2, FLOOR+3.4, 6, "ffd096")
    m.light(0, -13, FLOOR+5.2, 8.5, "ffd096")
    if m.detail:
        # Iron rail along the porch edges.
        for a, b, y in ((-32.6, -16.2, -14.1), (16.2, 32.6, -14.1)):
            for h in (.25, 1.5):
                m.wire((a, y, FLOOR+h), (b, y, FLOOR+h), .035, IRON)
            n = 27
            for i in range(n+1):
                x = a+(b-a)*i/n
                m.wire((x, y, FLOOR), (x, y, FLOOR+1.65), .022, IRON)

    # Flagpole at its laser position north of the steps.
    m.column(-15, -26, 1.95, .13, 11.2, WHITE, 8, .07)
    m.column(-15, -26, 13.15, .16, .2, brass("c9a659"), 6, .05)
    for i in range(7):
        z = 11.0+i*.25
        for flip in (0, 1):
            p, q = (-14.9, -26), (-14.9+2.9, -26.35)
            if flip:
                p, q = q, p
            m.quad((*p, z), (*q, z), (*q, z+.25), (*p, z+.25), "a83a40" if i % 2 == 0 else "eeeae2")

    for y in (-26.05, -26.02):
        p, q = ((-14.9, y), (-13.7, y-.15))
        if y > -26.04:
            p, q = q, p
        m.quad((*p, 11.8), (*q, 11.8), (*q, 12.75), (*p, 12.75), "34466e")

    # Street fence between square granite posts. The drive openings stay clear.
    posts = [x for x in range(-41, 42, 6)]
    for a, b in zip(posts, posts[1:]):
        if any(a < k*27.3+3 and b > k*27.3-3 for k in (-1, 1)):
            continue
        for h in (.35, 1.35):
            m.wire((a, -53.8, .5+h), (b, -53.8, .5+h), .045, IRON)
        if m.detail:
            for i in range(1, 12):
                x = a+(b-a)*i/12
                m.wire((x, -53.8, .5), (x, -53.8, 2.1), .025, IRON)
    for x in posts:
        if abs(abs(x)-27.3) < 3.6:
            continue
        m.box(x, -53.8, .3, .5, .5, 2.0, IRON, bottom=False)
    for k in (-1, 1):
        for t in (-3.4, 3.4):
            m.box(k*27.3+t, -53.8, .2, .9, .9, 2.5, GRANITE, bottom=False)

    # Trees inside the fence, from peaks in the leaf-on survey.
    for x, y, top in ((-39, -38, 15.2), (-35.3, -44, 14.9), (-34, -51, 14.7), (26.3, -26.2, 13.6),
                      (34.5, -31, 15.8), (34.5, -37.4, 16), (34.5, -43.6, 16.2), (36, -50, 15.4)):
        z = grade(y)
        m.tree(x, y, z, top-z, "oak")


def build(m):
    library(m)
    library_roof(m)
    school(m)
    grounds(m)
