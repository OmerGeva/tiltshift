"""Memorial Field, Hanover, New Hampshire. An original model.

Local +Y follows the field, 12.55 degrees west of true north. Z=0 is the
surveyed playing surface. Crosby Street and its brick arcade are on the west.
"""
from math import cos, pi, radians, sin

import mapbox_earcut as earcut
import numpy as np

from art import (
    brick, display, glass, leaf, lit, metal, rectangle, seats, turf, window,
)

PLACE = dict(name="Memorial Field", at=[-72.284259, 43.701296], angle=12.55,
             group="attraction", view=[-14, -2, 6, 17.8, 52, 48], detail=60,
             replace=[], anchor=[-62, 1.2, 22.4], order=10)

BRICK = brick("a5614c")
BRICK_DARK = brick("8c5143")
CONCRETE = "c3bdb0"
SHADE = "4a4743"
TRIM = "d5d2c8"
STEEL = metal("8b9599")
DARK_STEEL = metal("39443f")
GREEN = "1f5a41"
ALUMINIUM = seats("b9bdbd")
CHAIRS = seats("27443a")
EAST_SEATS = seats("3d6653")
WHITE = "f1f2ea"
TRACK = "b0573f"
LANE = "dcb7a6"

# West stand, facade and press block, from lidar cross-sections
W0, W1 = -55.8, 56.7
FACE, PAVILION = -67.6, -68.7
P0, P1 = -6.4, 8.6
B0, B1 = -16.2, 18.7
WEST_GATES = [50.5, 40.5, 30.9, 21.4, 11.7, 1.4, -8.6, -18.8, -28.3, -38, -47.8]
EAST_GATES = [56.4, 43, 28, 10.3, -5, -19.2, -33.8, -48.3]


def rake(m, x0, x1, z0, z1, y0, y1, rows, paint, *, gates=(), gate=3., skip=3, floor=None,
         ends=None):
    """Benches rising from x0 to x1. Gates cut through the lowest rows."""
    way = 1 if x1 > x0 else -1
    e0, e1 = ends or (y0, y1)

    def line(t):
        a, b = y0+(e0-y0)*t, y1+(e1-y1)*t
        return x0+(x1-x0)*t, (a, b)

    def strip(p, q, low, high, a, b, tint):
        """A tread or a riser facing the field."""
        s = [(p, a, low), (p, b, low), (q, b, high), (q, a, high)]
        m.quad(*(s[::-1] if way > 0 else s), tint)

    n = rows if m.detail else 1
    step = (z1-z0)/rows
    for i in range(n):
        s, t = i/n, (i+1)/n
        (p, (a, b)), (q, _) = line(s), line(t)
        low, high = z0+(z1-z0)*s, z0+(z1-z0)*t
        spans = [(a, b)]
        if m.detail and i < skip and gates:
            cuts = sorted(gates)
            edges = [a]+[v for g in cuts for v in (g-gate/2, g+gate/2)]+[b]
            spans = list(zip(edges[::2], edges[1::2]))
        for c, d in spans:
            if m.detail:
                strip(p, p, low, high, c, d, paint)
                strip(p, q, high, high, c, d, paint)
            else:
                strip(p, q, low, high, c, d, paint)
    run = (x1-x0)/rows
    for g in gates:
        a, b = g-gate/2, g+gate/2
        back, top = x0+run*skip, z0+step*skip
        if not m.detail:
            # The same dark openings remain legible from far away.
            strip(x0+run*.4, back, z0+step*.4+.14, top+.14, a, b, SHADE)
            continue
        lip = z0-.1  # stairs climb from the opening to the walkway
        m.quad(*([(x0, a, lip), (back, a, floor), (back, b, floor), (x0, b, lip)][::way]),
               "8f8b83")
        strip(back, back, floor, top+step, a, b, CONCRETE)
        strip(back-way*.05, back-way*.05, floor, floor+2.05, a+.45, b-.45, SHADE)
        for y, side in ((a, 1), (b, -1)):
            m.box((x0+back)/2, y-side*.09, floor, abs(back-x0), .18, top+.62-floor, CONCRETE,
                  bottom=False)
        # Stairs climb each side of the gate.
        for y in (a-.75, b+.75):
            lift = step+.05
            strip(x0, x1, z0+lift, z1+.05, y-.48, y+.48, CONCRETE)


def end_wall(m, outline, y, north, tint):
    """A closed stand end. The outline goes counterclockwise in x and z."""
    ends = np.array([len(outline)], dtype=np.uint32)
    for i, j, k in earcut.triangulate_float64(np.array(outline, dtype=float), ends).reshape(-1, 3):
        a, b, c = ((*outline[v][:1], y, outline[v][1]) for v in (i, j, k))
        if north:
            b, c = c, b
        m.tri(a, b, c, tint)


def arch_path(s, z, width, height, n):
    """Counterclockwise opening with a round head."""
    r = width/2
    return [(s-r, z), (s+r, z)]+[(s+r*cos(pi*i/n), z+height-r+r*sin(pi*i/n)) for i in range(n+1)]


def arcade(m, a, b, z, top, arches, tint):
    """A brick wall with real openings up close and dark arches at a distance."""
    w = m.wall(a, b)
    if not m.detail:
        w.panel(w.length/2, z, w.length, top-z, tint, 0)
        for s, low, width, height in arches:
            w.arch(s, low, width, height, SHADE, out=.09, n=5)
        return w
    points = [(0, z), (w.length, z), (w.length, top), (0, top)]
    ends = [4]
    for hole in arches:
        path = arch_path(*hole, 10)
        points += path
        ends.append(len(points))
        for (s, p), (t, q) in zip(path, path[1:]+path[:1]):
            m.quad(w.pt(s, p), w.pt(s, p, -.85), w.pt(t, q, -.85), w.pt(t, q), BRICK_DARK)
        # A shallow ring of voussoirs
        s, low, width, height = hole
        r, spring = width/2, low+height-width/2
        for i in range(8):
            c = [(s+k*cos(pi*j/8), spring+k*sin(pi*j/8)) for k, j in
                 ((r, i), (r+.36, i), (r+.36, i+1), (r, i+1))]
            m.quad(*[w.pt(*p, .05) for p in c], "7b4538")
    for tri in earcut.triangulate_float64(np.array(points, dtype=float),
                                          np.array(ends, dtype=np.uint32)).reshape(-1, 3):
        m.tri(*[w.pt(*points[i]) for i in tri], tint)
    return w


def floodlight(m, x, y, base, top, axis, width=4.1):
    """A pole and two rows of lamps, with the top at the lidar return."""
    a = radians(axis)
    if top-base > 5:
        m.column(x, y, base, .3, top-base-.5, STEEL, 8 if m.detail else 5, upper=.17)
    else:
        m.column(x, y, base, .13, top-base-.4, STEEL, 5)
    # The lamps face the middle of the ground.
    toward = 1 if (-x)*(-sin(a))+(-y)*cos(a) > 0 else -1
    nx, ny = -sin(a)*toward, cos(a)*toward
    for k in range(2):
        z = top-.72-k*.92
        m.box(x, y, z, width, .22, .16, STEEL, a)
        n = 5 if m.detail else 1
        for i in range(n):
            u = ((i+.5)/n-.5)*width
            m.box(x+u*cos(a)+nx*.27, y+u*sin(a)+ny*.27, z+.06, width/n*.74, .36, .66,
                  lit("fff3d8"), a)
    m.light(x+nx, y+ny, top-.8, 26, "fff0d0", True)


def oval(r, half, n):
    return [(sign*r*cos(i*pi/n), sign*(half+r*sin(i*pi/n))) for sign in (1, -1)
            for i in range(n+1)]


def ground(m):
    n = 28 if m.detail else 12
    inner, lane, half = 31., 1.07, 50.8
    outer = inner+8*lane
    # The pack's 32 m ground grid climbs at the northwest bend, so thin layers follow it.
    with m.drape():
        m.cap(rectangle(.15, -10, 81.7, 163), .09, "8d8b86")
        m.cap(oval(outer, half, n), .19, TRACK, [oval(inner, half, n)])
        # The straights run on past the bends for sprint starts.
        m.cap(rectangle(-35.3, 61, 8.5, 20), .14, TRACK)
        m.cap(rectangle(35.3, -72.5, 8.5, 36), .14, TRACK)
        m.cap(oval(inner, half, n), .19, turf("4a7a50"))
        south = [(-inner*cos(pi*i/n), -half-inner*sin(pi*i/n)) for i in range(n+1)]
        m.cap([p for p in south if p[1] < -59], .28, TRACK)
        for i in (range(9) if m.detail else (0, 4, 8)):
            edge = inner+i*lane
            m.cap(oval(edge+.09, half, n), .24, LANE, [oval(edge-.09, half, n)])
        m.cap(rectangle(-inner-4*lane, -48, 8*lane, .3), .36, WHITE)
        # American football, 120 by 53 1/3 yards. No lettering or emblem is drawn.
        w, h = 48.77, 109.73
        border = 1.83
        m.cap(rectangle(0, 0, w+2*border, h+2*border), .28, WHITE, [rectangle(0, 0, w, h)])
        m.cap(rectangle(0, 0, w, 91.44), .28, turf("4f8355"))
        for s in (-1, 1):
            m.cap(rectangle(0, s*50.29, w, 9.144), .28, turf("28563f"))
        for i in range(21):
            y = (i-10)*4.572
            m.cap(rectangle(0, y, w, .24 if i % 20 else .34), .36, WHITE)
            if m.detail and i % 20:
                for x in (-6.1, 6.1):
                    m.cap(rectangle(x, y, .18, 1.2), .41, WHITE)
    for s in (-1, 1):
        y = s*56.6
        m.column(0, y, .4, .16 if m.detail else .2, 2.7, GREEN, 6)
        m.beam((0, y, 3.05), (0, s*54.86, 3.45), .09, "e5c83c", 5)
        m.beam((-2.82, s*54.86, 3.45), (2.82, s*54.86, 3.45), .09, "e5c83c", 5)
        for x in (-2.82, 2.82):
            m.beam((x, s*54.86, 3.45), (x, s*54.86, 11.7), .08, "e5c83c", 5)


def west_stand(m):
    # Seating banks and the walkway between them
    m.quad((-40.9, W1, 0), (-40.9, W0, 0), (-40.9, W0, 2.15), (-40.9, W1, 2.15), GREEN)
    m.quad((-41.7, W0, 2.15), (-40.9, W0, 2.15), (-40.9, W1, 2.15), (-41.7, W1, 2.15), CONCRETE)
    rake(m, -41.7, -49.4, 2.15, 6.75, W0, W1, 10, ALUMINIUM)
    m.quad((-52.4, W0, 6.75), (-49.4, W0, 6.75), (-49.4, W1, 6.75), (-52.4, W1, 6.75), "a9a59b")
    rake(m, -52.4, -65.2, 6.95, 14.2, W0, W1, 15, ALUMINIUM, gates=WEST_GATES, skip=4, floor=5.6)
    m.quad((-52.4, W1, 6.75), (-52.4, W0, 6.75), (-52.4, W0, 6.95), (-52.4, W1, 6.95), CONCRETE)
    m.quad((FACE, W0, 14.2), (-65.2, W0, 14.2), (-65.2, W1, 14.2), (FACE, W1, 14.2), "b4afa4")
    # Dark chairback seats below the press rooms, parted by the stairs
    n = 5 if m.detail else 1
    dx, dz = 12.8/15, 7.25/15
    stairs = sorted(g+k for g in WEST_GATES for k in (-2.25, 2.25) if B0+1 < g+k < B1-1)
    cuts = [B0+.6]+[v for y in stairs for v in (y-.5, y+.5)]+[B1-.6]
    for a, b in zip(cuts[::2], cuts[1::2]):
        for i in range(n):
            j, k = 4+i*5/n, 4+(i+1)*5/n
            p, q, lo, hi = -52.4-dx*j+.05, -52.4-dx*k+.05, 6.95+dz*j+.06, 6.95+dz*k+.06
            if m.detail:
                m.quad((p, b, lo), (p, a, lo), (p, a, hi), (p, b, hi), CHAIRS)
                lo = hi
            m.quad((p, b, lo), (p, a, lo), (q, a, hi), (q, b, hi), CHAIRS)
    # Closed ends in concrete, with the bents picked out
    section = [(FACE, -.5), (-40.9, -.5), (-40.9, 2.9), (-41.7, 2.95), (-49.4, 7.6), (-52.4, 7.75),
               (-65.2, 15.0), (FACE, 15.0)]
    for y, north in ((W0, False), (W1, True)):
        s = 1 if north else -1
        end_wall(m, section, y+s*.32, north, CONCRETE)
        end_wall(m, section, y, not north, CONCRETE)
        for (a, p), (b, q) in zip(section[2:], section[3:]):
            m.quad((b, y if s > 0 else y-.32, q), (a, y if s > 0 else y-.32, p),
                   (a, y+.32 if s > 0 else y, p), (b, y+.32 if s > 0 else y, q), TRIM)
        if m.detail:
            w = m.wall((FACE, W0-.32), (-40.9, W0-.32)) if s < 0 else m.wall((-40.9, W1+.32), (FACE, W1+.32))
            for x, top in ((-63.6, 11.8), (-59.3, 9.4), (-55, 7), (-50.7, 5), (-46.4, 3.5)):
                u = x-FACE if s < 0 else -40.9-x
                w.panel(u, .2 if s < 0 else 1.2, 3.3, top-(.2 if s < 0 else 1.2), SHADE, .05)
        # Brick end piers finish the arcade.
        m.box(-66.7, y-s*.65, -.4, 2.1, 2.1, 15.9, BRICK, top=TRIM)


def facade(m):
    base, top = .1, 13.0
    holes = lambda n, length, first: [
        a for i in range(n) for s in [first+(length-first)*(i+.5)/n]
        for a in ((s, .4, 3.0, 6.7), (s, 8.75, 3.0, 2.75))]
    # Each wing has nine bays. The outermost metres are blank brick.
    north = arcade(m, (FACE, W1), (FACE, P1), base, top, holes(9, W1-P1-.7, 2.1), BRICK)
    length = P0-W0
    south_holes = [(length-s, z, w, h) for s, z, w, h in holes(9, length-.7, 2.1)]
    south = arcade(m, (FACE, P0), (FACE, W0), base, top, south_holes, BRICK)
    centre = arcade(m, (PAVILION, P1), (PAVILION, P0), base, top,
                    [((P1-P0)/2, .4, 4.9, 11.1)], BRICK)
    for y, a, b in ((P1, (FACE, P1), (PAVILION, P1)), (P0, (PAVILION, P0), (FACE, P0))):
        m.wall(a, b).panel(.55, base, 1.1, top-base, BRICK, 0)
    for w, trims in ((north, 9), (south, 9), (centre, 0)):
        mid = w.length/2
        w.box(mid, 13.0, w.length, .5, .85, TRIM, out=.12)
        w.box(mid, 13.85, w.length, .75, .38, "9ba3a5", out=.24)
        w.box(mid, 14.23, w.length, .32, .5, TRIM, out=.0)
        if trims:
            w.box(mid, 7.75, w.length, .16, .3, "b9826d", out=.08)
    # A dim concourse sits behind the openings.
    m.quad((-63.2, W1, 0), (-63.2, W0, 0), (-63.2, W0, 12.6), (-63.2, W1, 12.6), "77716a")
    if m.detail:
        m.quad((-63.2, W0, 12.6), (FACE+.9, W0, 12.95), (FACE+.9, W1, 12.95), (-63.2, W1, 12.6),
               "77716a")
        for w, group in ((north, holes(9, W1-P1-.7, 2.1)[::2]), (south, south_holes[::2]),
                         (centre, [((P1-P0)/2, .4, 4.9, 11.1)])):
            for i, (s, z, width, h) in enumerate(group):
                # Iron gates
                for k in range(7):
                    u = s+(k/6-.5)*(width-.12)
                    m.wire(w.pt(u, 1., -.3), w.pt(u, 4.4, -.3), .025, "20261f")
                m.wire(w.pt(s-width/2, 4.4, -.3), w.pt(s+width/2, 4.4, -.3), .035, "20261f")
        # Vines climb a few piers. Their pattern is illustrative.
        vine = [(-.85, .9), (.9, .9), (.7, 3.2), (.95, 5.2), (.8, 6.4), (1.9, 7.5), (.9, 7.6),
                (.5, 8.6), (-.3, 7.9), (-1.5, 8.2), (-1.7, 7.2), (-.8, 6.2), (-.9, 3.9), (-.55, 2.4)]
        for w, places in ((north, (7.1, 12.2, 27.2, 42.3)), (south, (5.9, 21.4, 31.8, 36.9))):
            for i, s in enumerate(places):
                flip, reach = (-1 if i % 2 else 1), (1, .72, .9, .6)[i]
                path = [(s+flip*u, .9+(z-.9)*reach) for u, z in vine][::flip]
                for tri in earcut.triangulate_float64(np.array(path), np.array([len(path)],
                                                      dtype=np.uint32)).reshape(-1, 3):
                    m.tri(*[w.pt(*path[j], .09) for j in tri], leaf(("55703f", "66793f")[i % 2]))
    for y in (52, 41, 30, 19, 1.1, -14, -25, -36, -47):
        m.light(-65.4, y, 5.4, 8 if y != 1.1 else 10, "ffc583", True)
    # Guard rail around the upper walkway, omitted across the press block
    for a, b in ((W1-1.8, B1), (B0, W0+1.8)):
        m.wire((FACE+.1, a, 15.4), (FACE+.1, b, 15.4), .06, "3f4a4d")
        if m.detail:
            m.wire((FACE+.1, a, 15.05), (FACE+.1, b, 15.05), .035, "3f4a4d")
            count = 13
            for i in range(count+1):
                y = a+(b-a)*i/count
                m.wire((FACE+.1, y, 14.5), (FACE+.1, y, 15.4), .045, "3f4a4d")


def press_block(m):
    x0, x1, base, roof = -66.9, -60.3, 11.2, 19.35
    m.box((x0+x1)/2, (B0+B1)/2, base, x1-x0, B1-B0, roof-base, BRICK, top="777a78", bottom=False)
    parapet = [((x0+x1)/2, B0+.15, x1-x0, .3), ((x0+x1)/2, B1-.15, x1-x0, .3),
               (x1-.15, (B0+B1)/2, .3, B1-B0-.6), (x0+.15, (B0+P0)/2, .3, P0-B0-.6),
               (x0+.15, (B1+P1)/2, .3, B1-P1-.6)]
    for x, y, w, d in parapet:
        m.box(x, y, roof, w, d, .32, "a4553f", bottom=False)
    # Upper room and the projecting Crosby Street pavilion
    y, d = (P0+P1)/2, P1-P0
    m.box((PAVILION-63)/2, y, 13.0, -63-PAVILION, d, 8.55, BRICK, top=False, bottom=False)
    m.box((PAVILION-63)/2, y, 21.55, -63-PAVILION+.4, d+.4, .4, TRIM, top="6d7373")
    w = m.wall((x1, B0), (x1, B1))
    # Two continuous glazed floors between solid brick ends
    a, b = 6.9, 28.0
    w.panel((a+b)/2, 13.15, b-a, 5.55, "dfe1dc", .05)
    n = 14
    pitch = (b-a)/n
    bright = {(0, 2), (0, 5), (0, 6), (0, 10), (1, 1), (1, 4), (1, 8), (1, 9), (1, 12)}
    for f, (z, h) in enumerate(((13.95, 1.65), (16.75, 1.65))):
        w.panel((a+b)/2, z-.72, b-a-.2, .62, "4c5a56", .1)
        if not m.detail:
            w.panel((a+b)/2, z, b-a-.2, h, glass("5f8391"), .1)
        for i in range(n):
            on = (f, i) in bright
            if on or m.detail:
                w.panel(a+(i+.5)*pitch, z, pitch-.13, h,
                        window("c6b48d") if on else glass("5f8391"), .15)
    w.box((a+b)/2, 18.6, b-a+.3, .5, .28, TRIM, out=.2)
    top = m.wall((-63, P0), (-63, P1))
    top.panel(d/2, 19.62, d-1.0, 1.55, TRIM, .05)
    for i, tint in enumerate((glass("48616b"), window("c9ae7c"), glass("48616b"))):
        top.panel(d/2+(i-1)*4.6, 19.8, 4.2, 1.15, tint, .11)
    # Louvred plant on both sides, below the central roof
    for y in (-10.3, 12.6):
        m.box(-64.3, y, roof, 3.1, 4.9, 1.7, DARK_STEEL, bottom=False)
        if m.detail:
            face = m.wall((-62.75, y-2.45), (-62.75, y+2.45))
            for k in range(5):
                face.panel(2.45, roof+.2+k*.3, 4.6, .12, "6c7774", .04)
    for y in (-14.2, 16.7):
        floodlight(m, -61.4, y, roof, 22.2, 90, 2.9)


def east_stand(m):
    # The south part is shallower, next to the neighboring practice hall.
    split = -27.6
    f0, f1, b0, b1 = -60.5, 68.3, -57.2, 65.5
    m.quad((41.2, f0, -.4), (41.2, f1, -.4), (41.2, f1, 2.1), (41.2, f0, 2.1), GREEN)
    m.cap([(41.2, f0), (44.1, f0+.6), (44.1, f1-.5), (41.2, f1)], 2.1, "a9a59b")
    slope = (7.35-2.2)/(56.3-44.1)
    for y0, y1, back, rows, e in ((f0+.6, split, 53, 10, (b0, split)),
                                  (split, f1-.5, 56.3, 14, (split, b1))):
        z = 2.2+slope*(back-44.1)
        g = [v for v in EAST_GATES if y0+2 < v < y1-2]
        rake(m, 44.1, back, 2.2, z, y0, y1, rows, EAST_SEATS, gates=g, skip=4, floor=1.6, ends=e)
        edge = 57.5 if back > 54 else 53.6
        m.quad((back, e[0], z), (edge, e[0], z), (edge, e[1], z), (back, e[1], z), "a9a59b")
        m.quad((edge, e[0], -.4), (edge, e[1], -.4), (edge, e[1], z), (edge, e[0], z),
               "aaa69c")
        m.box(edge-.1, (e[0]+e[1])/2, z, .2, e[1]-e[0], .9, GREEN, bottom=False)
        if m.detail:
            m.wire((edge, e[0], z+1.15), (edge, e[1], z+1.15), .045, "56625e")
            back_wall = m.wall((edge, e[0]), (edge, e[1]))
            count = round((e[1]-e[0])/6.2)
            back_wall.row(count, .2, z-1.3, 4.6, SHADE, margin=.8, out=.05)
        if back > 54:
            step = [(53.6, -.4), (57.5, -.4), (57.5, z), (56.3, z), (53.6, 2.2+slope*9.5)]
            end_wall(m, step, split, False, CONCRETE)
        for y, f, north in ((e[0], y0, False), (e[1], y1, True)):
            if y == split:
                continue
            # Ends lean slightly because the stand is not square to its seats.
            line = [(41.2, f-(.6 if not north else -.5)), (44.1, f), (back, y), (edge, y)]
            heights = [2.1, 2.2, z, z+.9]
            for (p, u), (q, v) in zip(zip(line, heights), zip(line[1:], heights[1:])):
                face = [(*p, -.4), (*q, -.4), (*q, v+.5), (*p, u+.5)]
                m.quad(*(face[::-1] if north else face), CONCRETE)
                m.quad(*(face if north else face[::-1]), CONCRETE)


def south_end(m):
    # Portable bleachers on the south bend, present in the survey
    x0, x1 = -26.5, 25.2
    n = 7 if m.detail else 1
    for i in range(n):
        a, b = -60.9-5.7*i/n, -60.9-5.7*(i+1)/n
        p, q = .55+2.1*i/n, .55+2.1*(i+1)/n
        if m.detail:
            m.quad((x1, a, p), (x0, a, p), (x0, a, q), (x1, a, q), ALUMINIUM)
            p = q
        m.quad((x1, a, p), (x0, a, p), (x0, b, q), (x1, b, q), ALUMINIUM)
    m.quad((x0, -66.6, .3), (x1, -66.6, .3), (x1, -66.6, 2.96), (x0, -66.6, 2.96), "7d8584")
    m.quad((x1, -66.6, 2.6), (x0, -66.6, 2.6), (x0, -66.6, 2.96), (x1, -66.6, 2.96), "7d8584")
    m.quad((x1, -60.9, .3), (x0, -60.9, .3), (x0, -60.9, .55), (x1, -60.9, .55), "7d8584")
    for x, s in ((x0, -1), (x1, 1)):
        t = [(x, -66.6, .3), (x, -60.9, .3), (x, -60.9, .6), (x, -66.6, 2.96)]
        m.quad(*(t if s > 0 else t[::-1]), "7d8584")
    # Scoreboard with blank panels
    y = -92.75
    for x in (-3.9, 0, 3.9):
        m.box(x, y, -.4, .42, .42, 5.6, DARK_STEEL, top=False, bottom=False)
    m.box(0, y, 5.05, 11, .55, 4.95, GREEN)
    w = m.wall((5.5, y+.275), (-5.5, y+.275))
    w.panel(7.35, 5.95, 6.5, 3.75, display("2c5d53"), .06)
    w.panel(2.1, 5.95, 3.5, 3.75, "183a2d", .06)
    if m.detail:
        for x, z, width in ((1.2, 8.7, .75), (3.0, 8.7, .75), (2.1, 7.4, 1.7), (1.2, 6.3, .6),
                            (3.0, 6.3, .6)):
            w.panel(x, z, width, .55, lit("8d2e22"), .11)


def build(m):
    ground(m)
    west_stand(m)
    facade(m)
    press_block(m)
    east_stand(m)
    south_end(m)
    floodlight(m, -47.57, -60.0, -.4, 19.1, 125)
    floodlight(m, 49.0, -62.0, -.4, 18.9, 54)
    floodlight(m, -50.0, 66.5, .4, 21.1, 46)
    for x in (-13, 13):
        for y in (-42, 0, 42):
            m.light(x, y, 11, 34, "e9e6cd")
