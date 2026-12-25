"""NYU Kimmel Center. Local +Y faces Washington Square, +X faces LaGuardia Place.

Massing follows city footprint and lidar planes. Window layout, materials and
the glass canopy are an original simplification from public photographs.
"""
from math import asin, cos, sin
from art import (ashlar, brick, clear_glass, curtain, curved_glass, glass, lit,
                 metal, warm, window)
from details import shrub

PLACE = dict(name="NYU Kimmel Center", at=[-73.9979208, 40.7297717], angle=-32.83,
             group="building", view=[0, 2, 23, 18.8, 58, -124], detail=100,
             replace=[[-.4, 2.5, 5, 5]])

STONE = ashlar("dcc398")
BASE = ashlar("d2b88f")
COPING = "cdbea3"
TRIM = "b9a78a"
CORE = brick("b58a68")
ROOF = "c4baa9"
DECK = "c9b99d"
PANE = glass("456a80")
DARK = glass("2f4854")
PALE = glass("a9c6cd")
FRAME = metal("8d989a")
LAMPS = (window("ffd9a0"), warm("ffcf94"), window("f4dfbd"))

W, E, S, N = -13.4, 12.9, -25.9, 25.7     # limestone body
FLOOR0, STOREY = 6.25, 4.32
CORNER = 2.5
EAST, NORTH, SOUTH = 17.3, 32.2, -32.1    # podium faces
# Height, then inset from the east, north, south and west faces.
SLOPE = [(36.5, .9, 1.4, 1.4, .5), (39.3, 1.5, 1.9, 1.7, .8), (41.3, 1.8, 2.5, 2.2, 1.1),
         (43.3, 2.4, 3.7, 3.3, 1.7), (45, 2.9, 4.2, 3.9, 2.2), (46.9, 3.4, 4.9, 4.8, 2.7)]


def octagon(e=0, n=0, s=0, w=0, c=2.4):
    a, b, x, y = W+w, E-e, S+s, N-n
    return [(a+c, x), (b-c, x), (b, x+c), (b, y-c), (b-c, y), (a+c, y), (a, y-c), (a, x+c)]


def occupied(face, row, bay):
    k = (face*37+row*53+bay*29+row*bay*17) % 23
    return LAMPS[k % 3] if k < 5 else None


def pair(m, w, s, z, face, row, bay, height=2.75, width=2.2):
    """Two tall panes beside a stone mullion, over a projecting sill."""
    light = occupied(face, row, bay)
    if not m.detail:
        w.panel(s, z, width, height, PANE, .05)
        if light:
            w.panel(s-width/4, z+.2, width*.4, height-.5, light, .09)
        return
    w.panel(s, z-.06, width+.2, height+.12, TRIM, .03)
    half = width/2-.11
    for k, side in enumerate((-1, 1)):
        x = s+side*(half/2+.11)
        w.panel(x, z, half, height, light if light and k == bay % 2 else PANE, .07)
        w.panel(x, z, half, .62, PALE, .1)
    w.box(s, z, .2, .22, height, TRIM, .08)
    w.box(s, z-.2, width+.34, .3, .15, COPING, .1)


def facade(m, w, face, bays, rows, blank=lambda r, b: False, margin=CORNER):
    step = (w.length-2*margin)/bays
    for r in rows:
        for b in range(bays):
            s, z = margin+step*(b+.5), FLOOR0+STOREY*r+.95
            state = blank(r, b)
            if state == "panel":
                w.panel(s, z-.15, 2.35, 3.05, TRIM, .03)
                if m.detail:
                    w.panel(s, z-.03, 2.11, 2.81, BASE, .06)
            elif not state:
                pair(m, w, s, z, face, r, b)
        if m.detail and (face or r > 1):  # Floor joints stop at the park recess.
            w.panel(w.length/2, FLOOR0+STOREY*r+.12, w.length-2*margin, .08, TRIM, .025)


def body(m):
    notch = [(W, S), (E, S), (E, N), (6.8, N), (6.8, N-1.7), (-7, N-1.7), (-7, N), (W, N)]
    full = [(W, S), (E, S), (E, N), (W, N)]
    m.prism(notch, -1.5, 14.4, STONE, cap=False)
    m.quad((-7, N-1.7, 14.4), (-7, N, 14.4), (6.8, N, 14.4), (6.8, N-1.7, 14.4), TRIM)
    m.prism(full, 14.4, 32.25, STONE, cap=COPING)
    top = octagon()
    for i in range(8):
        m.quad((*top[i], 32.25), (*top[(i+1) % 8], 32.25), (*top[(i+1) % 8], 36.5), (*top[i], 36.5),
                PALE if i % 2 else STONE)
    m.cap(top, 36.5, COPING)

    # Glazed corners wrap round the stone and stop below the mansard.
    for x, y, r0 in ((W, N, 0), (E, N, 0), (E, S, 0), (W, S, 5)):
        sx, sy = (1 if x > 0 else -1), (1 if y > 0 else -1)
        cx, cy = x-sx*(CORNER/2-.1), y-sy*(CORNER/2-.1)
        z = FLOOR0+STOREY*r0
        m.box(cx, cy, z, CORNER, CORNER, 32.45-z, PALE, top=COPING, bottom=False)
        ring = [(cx-CORNER/2, cy-CORNER/2), (cx+CORNER/2, cy-CORNER/2),
                (cx+CORNER/2, cy+CORNER/2), (cx-CORNER/2, cy+CORNER/2)]
        for i, w in enumerate(m.walls(ring)):
            if i not in ((1 if sx > 0 else 3), (2 if sy > 0 else 0)):
                continue
            for r in range(r0, 6):
                zz = FLOOR0+STOREY*r+1
                w.panel(CORNER/2, zz, CORNER-.12, 2.15, PANE, .05)
                if occupied(i+7, r, int(x+y)) and r % 2:
                    w.panel(CORNER/2, zz+.25, CORNER*.72, 1.5, LAMPS[r % 3], .08)
                if m.detail:
                    w.box(CORNER/2, zz-.09, CORNER, .12, .09, FRAME, .06)
                    w.box(CORNER/2, zz+2.15, CORNER, .12, .09, FRAME, .06)

    # Park front, six bays. The two middle bays join into a tall upper window.
    north = m.wall((E, N), (W, N))
    def park(r, b):
        return (r < 2 and 1 <= b <= 4) or (r >= 5 and b in (2, 3))
    facade(m, north, 0, 6, range(7), park)
    north.panel(north.length/2, 28.7, 5.7, 7, DARK, .06)
    for k, z in ((-1, 29.2), (1, 33)):
        north.panel(north.length/2+k*1.4, z, 1.15, 2, LAMPS[1], .1)
    if m.detail:
        for x in (-2.85, -1.42, 0, 1.42, 2.85):
            north.box(north.length/2+x, 28.7, .13, .16, 7, FRAME, .1)
        for z in (28.6, 31, 32.2, 34.4, 35.65):
            north.box(north.length/2, z, 5.8, .18, .13, FRAME, .1)

    # Avenue front. Blind panels mark the theatre volume behind the wall.
    def avenue(r, b):
        b = 12-b                      # Count from the park end.
        if r < 2 and b >= 7 or r == 2 and b >= 10:
            return True               # Covered by the lower south wing.
        return "panel" if r in (2, 3) and (4 <= b <= 7 or 9 <= b <= 11) else False
    facade(m, m.wall((E, S), (E, N)), 1, 13, range(7), avenue)
    facade(m, m.wall((W, S), (E, S)), 2, 6, range(3, 7))
    facade(m, m.wall((W, N), (W, 18.7)), 3, 1, range(7), margin=1.3)
    facade(m, m.wall((W, -4.2), (W, S)), 4, 5, (6,), margin=1.7)


def mansard(m):
    rings = [octagon(e, n, s, w, 2.4+.12*i) for i, (_, e, n, s, w) in enumerate(SLOPE)]
    levels = [row[0] for row in SLOPE]
    a, b, back = -7, 6.8, N-4.9
    tints = [curtain("4a6b7a"), PALE, glass("6f94a1"), glass("41606d"), PALE]
    for i, tint in enumerate(tints):
        lo, hi, z, t = rings[i], rings[i+1], levels[i], levels[i+1]
        for k in range(8):
            p, q, r, s = lo[k], lo[(k+1) % 8], hi[(k+1) % 8], hi[k]
            if k == 4 and i >= 2:       # The top terrace cuts through the park side.
                m.quad((*p, z), (b, p[1], z), (b, s[1], t), (*s, t), tint)
                m.quad((a, p[1], z), (*q, z), (*r, t), (a, s[1], t), tint)
                for x, flip in ((a, 0), (b, 1)):
                    f = [(x, p[1], z), (x, back, z), (x, back, t), (x, s[1], t)]
                    m.quad(*(f if flip else f[::-1]), DARK)
            else:
                m.quad((*p, z), (*q, z), (*r, t), (*s, t), tint)
        if m.detail:
            for k in (0, 1, 2, 3, 5, 6, 7) if i > 2 else range(8):
                p, q = lo[k], lo[(k+1) % 8]
                m.beam((*p, z), (*q, z), .07, FRAME, 4)
            for k in range(8):
                m.beam((*lo[k], z), (*hi[k], t), .07, FRAME, 4)
            # Repeated glazing bars follow every facet of the two long sides.
            for j in range(1, 13):
                y0 = lo[2][1]+(lo[3][1]-lo[2][1])*j/13
                y1 = hi[2][1]+(hi[3][1]-hi[2][1])*j/13
                m.beam((lo[2][0], y0, z), (hi[2][0], y1, t), .04, FRAME, 3)
            for j in range(1, 6):
                x0 = lo[0][0]+(lo[1][0]-lo[0][0])*j/6
                x1 = hi[0][0]+(hi[1][0]-hi[0][0])*j/6
                m.beam((x0, lo[0][1], z), (x1, hi[0][1], t), .04, FRAME, 3)
    ledge = rings[2][4][1]
    m.quad((a, back, 40.8), (b, back, 40.8), (b, ledge, 40.8), (a, ledge, 40.8), DECK)
    m.quad((b, back, 40.8), (a, back, 40.8), (a, back, 46.9), (b, back, 46.9), curtain("3d5b68"))
    m.cap(rings[5], 46.5, ROOF)
    top = rings[5]
    if m.detail:
        w = m.wall((b, back), (a, back))
        for k in range(1, 7):
            w.box(w.length*k/7, 40.8, .12, .14, 6.1, FRAME, .06)
        w.box(w.length/2, 43.6, w.length, .14, .12, FRAME, .06)
    for k in range(8):
        w = m.wall(top[k], top[(k+1) % 8])
        w.box(w.length/2, 46.35, w.length+.15, .3, .65, COPING, -.12)


def roof(m):
    core = [(-19.9, -4.2), (-3.9, -4.2), (-3.9, 18.7), (-17.8, 18.7), (-17.8, 4.5), (-19.9, 4.5)]
    south = [(-10.4, -20.1), (9, -20.1), (9, -11.1), (-3.9, -11.1), (-3.9, -4.2), (-10.4, -4.2)]
    m.prism(core, -1.5, 49.9, CORE, cap=ROOF)
    m.prism(south, 46.4, 49.9, CORE, cap=ROOF)
    # Glass stair in the west recess. Its roof climbs toward the south.
    x, y0, y1 = -19.6, 4.5, 17.6
    lo, hi = 41.4, 47
    white = glass("dbe8ea")
    m.quad((x, y1, 6), (x, y0, 6), (x, y0, hi), (x, y1, lo), white)
    m.quad((-17.8, y1, 6), (x, y1, 6), (x, y1, lo), (-17.8, y1, lo), white)
    m.quad((x, y1, lo), (x, y0, hi), (-17.8, y0, hi), (-17.8, y1, lo), PALE)
    for i in range(4):
        z = 28.2+i*3.6
        a, b = (y1-.4, y0+.4) if i % 2 else (y0+.4, y1-.4)
        z0, z1 = z, z+2.3
        if a < b:
            a, b, z0, z1 = b, a, z1, z0
        m.quad((x-.05, a, z0), (x-.05, b, z1), (x-.05, b, z1+1.2), (x-.05, a, z0+1.2),
               glass("84aec6"))
    # Mechanical spine measured by the lidar, with simplified ducts.
    m.box(-1.1, 5.2, 46.45, 1.3, 17, 1.5, metal("9b9f9d"), bottom=False)
    m.box(-.5, -.2, 46.45, 3.2, 5.6, 2.9, metal("858b8a"), bottom=False)
    m.box(-.9, 12.8, 46.45, 4.8, 1, 1.9, metal("a9aca8"), bottom=False)
    if m.detail:
        for y in (3.8, 6.4, 9, 11.4):
            m.box(-1.1, y, 47.9, 2, .7, 1.3, metal("757e7f"), bottom=False)
        for bx, by, z, w, d in ((-12, 14.5, 49.9, 1.3, 1.3), (-14.8, 10.2, 49.9, 1.1, 1.1),
                                (-8.4, 16.2, 49.9, 1.4, 1), (-8.6, -9, 49.9, 1.3, 1.3),
                                (6.4, 16, 46.5, 1.1, 1.1), (5.8, -4, 46.5, 1.2, 1.2)):
            m.box(bx, by, z, w, d, .5, metal("a5aaa7"), bottom=False)
        for ring in (core, south):
            for i, w in enumerate(m.walls(ring)):
                if (ring is core and i == 0) or (ring is south and i in (3, 4)):
                    continue
                w.box(w.length/2, 49.8, w.length, .28, .45, COPING, -.1)


def street(m, w, bays, face, margin=.7, skip=()):
    """Deep shop bays between plain limestone piers."""
    step = (w.length-2*margin)/bays
    for b in range(bays):
        if b in skip:
            continue
        s = margin+step*(b+.5)
        w.panel(s, .55, step*.68, 3.7, DARK, .05)
        if occupied(face, 1, b):
            w.panel(s, 1.1, step*.42, 2.4, LAMPS[b % 3], .09)
        if m.detail:
            w.box(s, .4, step*.74, .3, .16, COPING, .1)
            w.box(s, .55, .1, .16, 3.7, FRAME, .08)
            w.box(s, 4.25, step*.74, .24, .18, TRIM, .08)


def wing(m):
    """Lower theatre wing with a sloping glass rim at its south end."""
    path = [(SOUTH, SOUTH+1.2, 15, 18.5), (-12.5, -12.5, 15, 18.5),
            (-5.5, -5.5, 11, 14), (-1.3, -1.3, 11, 14)]
    x, x1, left, inner = EAST, EAST-1.2, W+.5, E
    pitch = curtain("6d929d")
    for (y0, r0, e0, t0), (y1, r1, e1, t1) in zip(path, path[1:]):
        m.quad((x, y0, -1.5), (x, y1, -1.5), (x, y1, e1), (x, y0, e0), BASE)
        m.quad((x, y0, e0), (x, y1, e1), (x1, r1, t1), (x1, r0, t0), pitch)
        m.quad((inner, r0, t0), (x1, r0, t0), (x1, r1, t1), (inner, r1, t1), DECK)
        if m.detail:
            n = max(2, round((y1-y0)/2.4))
            for j in range(n+1):
                t = j/n
                mix = lambda p, q: p+(q-p)*t
                m.beam((x, mix(y0, y1), mix(e0, e1)), (x1, mix(r0, r1), mix(t0, t1)), .055, FRAME, 4)
            m.beam((x1, r0, t0), (x1, r1, t1), .08, FRAME, 4)
            m.beam((x+.05, y0, e0), (x+.05, y1, e1), .17, COPING, 4)
    y, ridge = SOUTH, SOUTH+1.2
    m.quad((left, y, -1.5), (x, y, -1.5), (x, y, 15), (left, y, 15), BASE)
    m.quad((left, y, 15), (x, y, 15), (x1, ridge, 18.5), (left, ridge, 18.5), pitch)
    m.quad((left, ridge, 18.5), (x1, ridge, 18.5), (x1, S, 18.5), (left, S, 18.5), DECK)
    for p in ([(left, S), (left, ridge)],):
        m.quad((*p[0], -1.5), (*p[1], -1.5), (*p[1], 18.5), (*p[0], 18.5), BASE)
    m.quad((left, ridge, -1.5), (left, y, -1.5), (left, y, 15), (left, ridge, 18.5), BASE)
    m.quad((x, -1.3, 6), (inner, -1.3, 6), (inner, -1.3, 11), (x, -1.3, 11), PALE)
    m.quad((x, -1.3, 11), (inner, -1.3, 11), (inner, -1.3, 14), (x1, -1.3, 14), PALE)

    east, south = m.wall((x, y), (x, -1.3)), m.wall((left, y), (x, y))
    for f, w, n in ((5, east, 8), (6, south, 8)):
        street(m, w, n, f)
        step = (w.length-1.4)/n
        for b in range(n):
            pair(m, w, .7+step*(b+.5), 7.5, f, 2, b, 2.5, 2)
        w.box(w.length/2, 5.25, w.length+.2, .4, .95, COPING, .05)
    if m.detail:
        for j in range(1, 13):
            t = left+(x-left)*j/13
            m.beam((t, y, 15), (min(t, x1), ridge, 18.5), .055, FRAME, 4)
        m.beam((left, ridge, 18.5), (x1, ridge, 18.5), .08, FRAME, 4)
        m.beam((left, y-.05, 15), (x, y-.05, 15), .17, COPING, 4)
        for sx, sy, w, d in ((-4, -28.6, 3.6, 1.4), (4.4, -28.6, 3.6, 1.4), (14.4, -17, 1.5, 3.4)):
            m.box(sx, sy, 18.5, w, d, .3, DARK, bottom=False)


def podium(m):
    z = FLOOR0
    ring = [(12.8, -1.3), (EAST, -1.3), (EAST, 30.3), (15.6, 30.3), (15.6, NORTH), (5.6, NORTH),
            (5.6, 25.6), (-5.7, 25.6), (-5.7, NORTH), (-15.4, NORTH), (-15.4, 30.3),
            (-19.3, 30.3), (-19.3, 18.6), (12.8, 18.6)]
    m.prism(ring, -1.5, z, BASE, cap=DECK)
    outer = [m.wall(ring[i], ring[i+1]) for i in (1, 2, 3, 4, 8, 9, 10)]
    for w in outer:
        w.box(w.length/2, 5.2, w.length+.3, .4, 1.25, COPING, .02)
        if m.detail:                       # Clear guard at the terrace edge.
            w.panel(w.length/2, 6.45, w.length-.5, .95, clear_glass("a9cfcc"), -.25)
            w.box(w.length/2, 7.4, w.length-.5, .09, .08, FRAME, -.25)
    street(m, outer[0], 9, 7, skip=(3, 4, 5))
    for w, s in ((outer[3], 7.9), (outer[4], 1.9)):
        w.panel(s, .4, 2.5, 4.2, DARK, .05)

    # Theatre entrance on the avenue, under a shallow curved canopy.
    w = outer[0]
    c = w.length/2
    w.panel(c, .1, 9.8, 4.1, DARK, .06)
    for s in (-3.3, 0, 3.3):
        w.panel(c+s, .35, 1.7, 2.6, LAMPS[0], .1)
    n = 10 if m.detail else 5
    def bow(t):
        return (EAST+.1+1.7*(1-t*t), c-1.3+5.7*t)
    arc = [bow(-1+2*i/n) for i in range(n+1)]
    m.prism([(EAST, c-7)]+arc+[(EAST, c+4.4)], 4.5, 5.1, COPING, bottom=True)
    if m.detail:
        for s in (-4.9, -1.65, 1.65, 4.9):
            w.box(c+s, 0, .5, .4, 4.4, BASE, .1)
        for i, y in enumerate((1.5, 5.2, 9, 12.6, 16.2, 19.8, 23.5, 26.8)):
            m.box(15.6, y, z, 1.1, 1.1, .6, "85796a", bottom=False)
            shrub(m, 15.6, y, z+.6, .7+.08*(i % 3), "5c8550", 7)


def entrance(m):
    a, b, y = -5.7, 5.6, 31.1
    mid, half = (a+b)/2, (b-a)/2
    front = m.wall((b, y), (a, y))
    m.quad((b, y, -1.5), (a, y, -1.5), (a, y, 3.3), (b, y, 3.3), DARK)
    for i in range(6):
        if i in (1, 3, 4):
            front.panel(front.length*(i+.5)/6, .35, 1.35, 2.5, LAMPS[i % 3], .06)
        if m.detail:
            front.box(front.length*(i+.5)/6-.9, 0, .1, .16, 3.2, FRAME, .08)
    m.box(mid, 31.5, 3.2, 2*half, 2.4, .55, metal("9d8f7b"))
    # A segmental glass vault runs from the marquee back to the limestone wall.
    rise = 3.7
    radius = (half*half+rise*rise)/(2*rise)
    span, base = asin(half/radius), 3.75
    n = 14 if m.detail else 8
    def at(i):
        t = -span+2*span*i/n
        return mid+radius*sin(t), base+radius*cos(t)-(radius-rise)
    tint, end = curved_glass("6d9a98"), y+.1
    for i in range(n):
        (x0, z0), (x1, z1) = at(i), at(i+1)
        m.quad((x0, end, z0), (x1, end, z1), (x1, 24, z1), (x0, 24, z0), tint)
        m.quad((x1, end, base), (x0, end, base), (x0, end, z0), (x1, end, z1), glass("527c80"))
    if m.detail:
        for depth in (end, 29.2, 27.4, 25.7):
            m.rail([(at(i)[0], depth, at(i)[1]) for i in range(n+1)], .065, metal("c5d1cf"), 4)
        for i in range(0, n+1, 2):
            px, pz = at(i)
            m.beam((px, end, pz), (px, 25.7, pz), .045, metal("c5d1cf"), 4)
            m.beam((px, end+.04, base), (px, end+.04, pz), .035, metal("c5d1cf"), 4)

    # Glazed recess behind the bowed balcony.
    back = m.wall((6.8, N-1.7), (-7, N-1.7))
    back.panel(back.length/2, 6.3, back.length, 8.1, DARK, .05)
    for s in (2.2, 7, 11.4):
        back.panel(s, 11.2, 1.6, 2.4, LAMPS[1], .1)
    k = 12 if m.detail else 6
    edge = [(-6.5*cos(3.14159*i/k), N+2.6*sin(3.14159*i/k)) for i in range(k+1)][::-1]
    m.prism(edge+[(-6.5, N-1.7), (6.5, N-1.7)], 10.1, 10.5, metal("a3b1b0"), cap=DECK, bottom=True)
    for p, q in zip(edge, edge[1:]):
        m.quad((*p, 10.1), (*q, 10.1), (*q, 11.65), (*p, 11.65), clear_glass("9ccbd0"))
        if m.detail:
            m.beam((*p, 11.65), (*q, 11.65), .045, FRAME, 4)
            m.beam((*p, 10), (p[0]*.93, N, 9.5), .1, metal("93a09e"), 4)
    m.light(mid, 33, 2.8, 7, "ffd8a0")
    m.light(18.6, 14.5, 3.6, 5, "ffd8a0")


def build(m):
    body(m)
    mansard(m)
    roof(m)
    wing(m)
    podium(m)
    entrance(m)
