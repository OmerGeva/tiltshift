"""Jordan-Hare Stadium · Auburn, Alabama.

Heights in this recipe are metres above the 194.6 m survey datum used while
measuring. build() moves the finished mesh onto local ground at the pin.
"""
from math import atan2, cos, hypot, pi, sin, tau
from art import (
    Paint, along, brick, curtain, display, edges, glass, lit, metal, rectangle, seats, turf,
)

DATUM = -.35
PLACE = {'name': 'Jordan-Hare Stadium',
 'at': [-85.48914083, 32.60222],
 'angle': -31,
 'group': 'attraction',
 'view': [0, 2, 14, 16.85, 47, 62],
 'detail': 120,
 'replace': [],
 'anchor': [0, 0, 56]}

ALUMINUM, BENCH = "c4c9ca", "b9b6aa"
CONCRETE, SHADE, DARK = "c8c1b2", "a49e92", "4a4c50"
NAVY, ORANGE = "20304f", "c65a32"
STEEL, PANEL = metal("8b9296"), metal("a4aaae")
BRICK, STONE = brick("a5573f"), "d8cfbd"

# One quarter of the bowl, from an end line round to midfield. Each station has
# the field wall, the cross aisle and the back row with its height.
NORTH = [((0, 62), (0, 80), (0, 107), 21.7), ((18, 62), (18, 80), (22, 107), 21.7),
         ((35, 62), (36, 80), (42, 107), 21.9), ((38.5, 59), (44, 77.5), (55, 103.3), 21.6),
         ((41, 56.5), (51, 73), (65, 97.2), 21), ((43, 53.5), (57, 66), (76, 82), 21),
         ((44.5, 48), (61, 56), (81, 65), 19.2), ((46, 36), (64.5, 40), (83, 44), 16.9),
         ((48, 18), (66.5, 20), (84, 22), 16.1), ((49, 0), (67, 0), (84, 0), 15.8)]
SOUTH = [((0, -62), (0, -80), (0, -104), 20.2), ((18, -62), (18, -80), (22, -104), 20.2),
         ((34, -62), (35, -80), (40, -102.5), 19.4), ((37, -60), (43, -78), (53, -98.8), 19),
         ((39, -57.5), (50, -74), (63, -93.6), 19.2), ((41, -54), (57, -66), (74, -81), 20),
         ((43.5, -48), (61, -56), (80, -66), 18.8)] + [
         ((a[0], -a[1]), (b[0], -b[1]), (c[0], -c[1]), z) for a, b, c, z in NORTH[7:]]
# Front and back edges of the two upper decks.
WEST = ([(-69.3, 67.5), (-71.8, 57), (-74.8, 45), (-76.8, 27), (-78.3, 0), (-77.6, -24), (-75.5, -45), (-72.8, -57), (-70.8, -65.5)],
        [(-97.5, 76.2), (-102.3, 60), (-105.5, 45), (-108, 24), (-109.5, 0), (-108.4, -22), (-106.4, -42), (-103.6, -57), (-100, -73)])
EAST = ([(68.3, -75.5), (73, -60), (77, -42), (79.7, -24), (80.7, 0), (79.7, 24), (77.3, 42), (73.5, 60), (70, 74.5)],
        [(95.7, -89.2), (104, -59), (107.8, -39), (110, -20), (111, 0), (110, 20), (108, 40), (104.3, 61), (97.5, 87)])


def mirrored(p): return -p[0], p[1]


def bowl_ring():
    """Counterclockwise from the middle of the north end."""
    flip = lambda s: (*map(mirrored, s[:3]), s[3])
    return ([flip(s) for s in NORTH] + [flip(s) for s in SOUTH[:-1][::-1]] +
            SOUTH[1:] + NORTH[:-1][::-1][:-1])


def sample(path, n):
    """Equal steps along a polyline."""
    sizes = [hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(path, path[1:])]
    out, i, start = [], 0, 0
    for k in range(n+1):
        t = sum(sizes)*k/n
        while i < len(sizes)-1 and t > start+sizes[i]:
            start += sizes[i]
            i += 1
        out.append(along(path[i], path[i+1], min(1, (t-start)/sizes[i])))
    return out


def rows(m, a, b, c, d, z, h, count, tint):
    """Benches from edge A-B up to the longer edge C-D."""
    low = z
    count = count if m.detail else 1
    for i in range(count):
        s, t = i/count, (i+1)/count
        p, q, u, v = along(a, c, s), along(b, d, s), along(a, c, t), along(b, d, t)
        top = z+t*(h-z)
        if m.detail:
            m.quad((*p, low), (*q, low), (*q, top), (*p, top), tint)
            low = top
        m.quad((*p, low), (*q, low), (*v, top), (*u, top), tint)
        low = top


def strip(m, a, b, z, h, tint, both=False):
    """An upright sheet whose face looks to the right of A to B."""
    z = z if isinstance(z, tuple) else (z, z)
    h = h if isinstance(h, tuple) else (h, h)
    v = (*a, z[0]), (*b, z[1]), (*b, h[1]), (*a, h[0])
    m.quad(*v, tint)
    if both:
        m.quad(*v[::-1], tint)


def field(m):
    # About 1.2 m above the returns so the coarse terrain stays below the turf.
    ring = [s[0] for s in bowl_ring()]
    inner = [(x*.86, y*.91) for x, y in ring]
    m.cap(inner, 1.55, turf("5c8a47"))
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, 2.5), (*b, 2.5), (*d, 1.55), (*c, 1.55), turf("5c8a47"))
    white, z = "f4f3e6", 1.67
    if m.detail:
        for j in range(0, 10, 2):
            m.cap(rectangle(0, (j-4.5)*9.144, 48.77, 9.144), 1.6, turf("67964f"))
        for j in range(-10, 11):
            m.cap(rectangle(0, j*4.572, 48.77, .3 if j % 2 else .4), z, white)
        for x in (-6.1, 6.1):
            for j in range(-10, 10):
                m.cap(rectangle(x, (j+.5)*4.572, .7, .2), z, white)
    else:
        for j in range(-5, 6):
            m.cap(rectangle(0, j*9.144, 48.77, .4), z, white)
    for s in (-1, 1):
        m.cap(rectangle(s*25.2, 0, 1.6, 113), z, white)
        m.cap(rectangle(0, s*55.7, 48.8, 1.6), z, white)
        # Hedges between the sideline and the stands.
        for y in (-34, -11, 12, 35):
            m.box(s*39.6, y, 1.3, 1.5, 20.5, 1.2, "3f6839", bottom=False)
        y, gold = s*57.1, "f0cf4b"
        m.wire((0, y, 1.3), (0, s*54.9, 4.4), .13, gold)
        m.wire((-2.82, s*54.9, 4.4), (2.82, s*54.9, 4.4), .11, gold)
        for x in (-2.82, 2.82):
            m.wire((x, s*54.9, 4.4), (x, s*54.9, 14.1), .1, gold)


def bowl(m):
    ring = bowl_ring()
    silver = seats(ALUMINUM)
    for i, (p, q) in enumerate(edges(ring)):
        (a, b, c, h), (d, e, f, k) = p, q
        strip(m, d, a, .3, 2.95, ORANGE)
        rows(m, a, d, b, e, 2.2, 8.1, 7, silver)
        # The back of each section can slope, so its rows carry two end heights.
        n = 10 if m.detail else 1
        for j in range(n):
            s, t = j/n, (j+1)/n
            u, v, w, x = along(b, c, s), along(e, f, s), along(b, c, t), along(e, f, t)
            z = [8.1+r*(g-8.1) for r, g in ((s, h), (s, k), (t, h), (t, k))]
            if m.detail:
                m.quad((*u, z[0]), (*v, z[1]), (*v, z[3]), (*u, z[2]), silver)
                z[0], z[1] = z[2], z[3]
            m.quad((*u, z[0]), (*v, z[1]), (*x, z[3]), (*w, z[2]), silver)
        if m.detail:
            for t in (0, .5) if hypot(a[0]-d[0], a[1]-d[1]) > 9 else (0,):
                A, B, C, H = along(a, d, t), along(b, e, t), along(c, f, t), h+t*(k-h)
                size = hypot(c[0]-f[0], c[1]-f[1])
                w = .5/size
                for lo, hi, z, y in ((A, B, 3.1, 8.4), (B, C, 9.2, H+.6)):
                    side = (d[0]-a[0], d[1]-a[1])
                    r = hypot(*side)
                    o = side[0]/r*.45, side[1]/r*.45
                    m.quad((lo[0]-o[0], lo[1]-o[1], z), (lo[0]+o[0], lo[1]+o[1], z),
                           (hi[0]+o[0], hi[1]+o[1], y), (hi[0]-o[0], hi[1]-o[1], y), "a3a8a9")
            # Portal at the cross aisle.
            r = atan2(e[1]-b[1], e[0]-b[0])
            M, N = along(b, e, .5), along(c, f, .5)
            t = 2.4/hypot(N[0]-M[0], N[1]-M[1])
            x, y = along(M, N, t)
            m.box(x, y, 8, 2.6, 3.4, 2.3, ORANGE, r, top="55504c", bottom=False)
        # Open ends and corners stand on an exposed steel frame.
        if abs(c[1]+f[1])/2 < 74:
            continue
        rim, rkm = h+1.4, k+1.4
        strip(m, c, f, (h-1, k-1), (rim, rkm), NAVY)
        strip(m, f, c, (k, h), (rkm, rim), NAVY)
        g, l = along(c, b, .62), along(f, e, .62)
        m.quad((*c, h-1), (*g, 10.6), (*l, 10.6), (*f, k-1), DARK)
        strip(m, g, l, -1, 10.6, SHADE)
        for t in (0, .5) if m.detail else (0,):
            C, G, H = along(c, f, t), along(g, l, t), h+t*(k-h)-1
            m.beam((*C, -1), (*C, H), .28, STEEL, 3)
            if m.detail:
                m.beam((*C, 8), (*along(C, G, .75), H*.62), .18, STEEL, 3)
        for z in (7.8, 13.6) if m.detail else (13.6,):
            mid, end = along(c, g, .45), along(f, l, .45)
            m.quad((*c, z+.5), (*f, z+.5), (*end, z+.5), (*mid, z+.5), SHADE)
            strip(m, c, f, z, z+.8, STEEL, True)


def rib(m, wall, rim):
    """A pier that leaves the wall and curves out below the top row."""
    path = [(0, -1), (0, 26), (.12, 32), (.38, 37.5), (.68, 41), (.91, 43.4)]
    if not m.detail:
        path = [path[i] for i in (0, 1, 3, 5)]
    dx, dy = rim[0]-wall[0], rim[1]-wall[1]
    size = hypot(dx, dy)
    nx, ny = dx/size, dy/size
    def pt(s, z, side, deep=0):
        return (wall[0]+nx*(size*s+.7-deep)-ny*side*.55, wall[1]+ny*(size*s+.7-deep)+nx*side*.55, z)
    for (s, z), (t, h) in zip(path, path[1:]):
        d = 1.9
        m.quad(pt(s, z, 1), pt(s, z, -1), pt(t, h, -1), pt(t, h, 1), CONCRETE)
        m.quad(pt(s, z, -1), pt(s, z, -1, d), pt(t, h, -1, d), pt(t, h, -1), SHADE)
        m.quad(pt(s, z, 1, d), pt(s, z, 1), pt(t, h, 1), pt(t, h, 1, d), SHADE)


def mast(m, rim, inward):
    x, y = rim
    axis = atan2(inward[1], inward[0])-pi/2
    m.box(x, y, 43, .5, .5, 15, STEEL, axis, top=False, bottom=False)
    m.box(x, y, 57.8, 3.7, .5, 2.9, "59626a", axis)
    ux, uy = cos(axis), sin(axis)
    ox, oy = -uy*.32, ux*.32
    def face(a, b, z, h):
        m.quad(*[(x+ox+ux*s, y+oy+uy*s, t) for s, t in ((b, z), (a, z), (a, h), (b, h))], lit("fff4d6"))
    for z in (58.05, 59.0, 59.95) if m.detail else (58.6,):
        for j in range(2 if m.detail else 1):
            face(-1.7+j*1.75, -.05+j*1.75, z, z+.6) if m.detail else face(-1.7, 1.7, z, z+1.2)
    m.light(x+inward[0], y+inward[1], 59.2, 13, "fff3d6", True)


def deck(m, plan, west):
    bays = 14
    front, back = (sample(p, bays) for p in plan)
    wall = [along(b, a, 8.4/hypot(a[0]-b[0], a[1]-b[1])) for a, b in zip(front, back)]
    deep = [along(b, a, 23.4/hypot(a[0]-b[0], a[1]-b[1])) for a, b in zip(front, back)]
    room = [along(a, b, .13) for a, b in zip(front, back)]
    suites = curtain("4d6270")
    for i in range(bays):
        a, b, c, d = front[i], front[i+1], back[i], back[i+1]
        # Midspan aisle and the lighter lower benches seen from above.
        e, f = along(a, c, .27), along(b, d, .27)
        # Face winding: the west path runs south, the east path runs north.
        rows(m, a, b, e, f, 27.7, 32.4, 4, seats(ALUMINUM))
        rows(m, e, f, c, d, 32.4, 45.2, 11, seats(BENCH))
        m.quad((*b, 25.8), (*a, 25.8), (*c, 43.6), (*d, 43.6), SHADE)
        strip(m, b, a, 25.6, 28.5, NAVY)
        if m.detail:
            strip(m, a, b, 27.6, 28.5, CONCRETE)
            strip(m, along(b, a, 0), a, 25.4, 25.62, ORANGE)
        strip(m, c, d, 43.4, 47.5, CONCRETE)
        strip(m, d, c, 45.1, 47.5, CONCRETE)
        p, q = along(c, a, .02), along(d, b, .02)
        m.quad((*p, 47.5), (*c, 47.5), (*d, 47.5), (*q, 47.5), STONE)
        # Club and suite level below the deck.
        p, q = room[i], room[i+1]
        strip(m, q, p, 12, 17.2, SHADE)
        strip(m, q, p, 17.2, 21, suites)
        strip(m, q, p, 21, 22, CONCRETE)
        strip(m, q, p, 22, 26.6, suites)
        # Outside wall.
        p, q = wall[i], wall[i+1]
        size = hypot(q[0]-p[0], q[1]-p[1])
        m.quad((*p, 28), (*q, 28), (*deep[i+1], 28), (*deep[i], 28), SHADE)
        face = m.wall(p, q)
        middle, end = i in (6, 7), i in (0, 1, 2, 11, 12, 13)
        if west:
            strip(m, p, q, -1, 28, CONCRETE if end else DARK)
            if end:
                face.panel(size/2, 5, size*.8, 5.6, DARK, .06)
                if m.detail:
                    for z in (13.5, 18.5, 23.5):
                        face.panel(size/2, z, 3.2, 1.2, glass("454e55"), .06)
            else:
                for z in (11, 16, 21, 26):
                    o = .3 if middle else 4.5
                    u, v = along(p, c, o/8.4), along(q, d, o/8.4)
                    strip(m, u, v, z, z+1.5, CONCRETE)
                    if not middle:
                        m.quad((*p, z+.3), (*u, z+.3), (*v, z+.3), (*q, z+.3), SHADE)
                        m.quad((*q, z), (*v, z), (*u, z), (*p, z), SHADE)
        else:
            strip(m, p, q, 11, 28, CONCRETE)
            strip(m, p, q, -1, 11, BRICK)
            if not middle:
                face.panel(size/2, 14.5, size*.78, 6.8, DARK, .08)
                if m.detail:
                    face.panel(size/2, 7, size*.7, 3.6, "56616d", .08)
                    for z in (14.5, 17.8):
                        face.panel(size/2, z, size*.78, .75, STONE, .16)
                    face.panel(size/2, 16.9, size*.78, .5, CONCRETE, .16)
        if m.detail:
            for t in (0, .5):
                P, Q = along(a, b, t), along(c, d, t)
                size = hypot(b[0]-a[0], b[1]-a[1])
                o = (b[0]-a[0])/size*.4, (b[1]-a[1])/size*.4
                m.quad((P[0]-o[0], P[1]-o[1], 29), (P[0]+o[0], P[1]+o[1], 29),
                       (Q[0]+o[0], Q[1]+o[1], 46.4), (Q[0]-o[0], Q[1]-o[1], 46.4), "a19d92")
            x, y = along(along(a, b, .5), along(c, d, .5), .21)
            r = atan2(b[1]-a[1], b[0]-a[0])
            m.box(x, y, 29.8, 2.2, 3.4, 3.1, CONCRETE, r, top="55585a", bottom=False)
    for i, (p, q) in enumerate(zip(wall, back)):
        rib(m, p, q)
    # Closed ends of the raked slab, above the open corner stands.
    for j, turn in ((0, False), (bays, True)):
        a, c = front[j], back[j]
        v = [(*a, 25.6), (*c, 43.4), (*c, 47.5), (*along(a, c, .96), 46), (*a, 28.5)]
        for s in ((0, 1, 2), (0, 2, 3), (0, 3, 4)):
            s = s if turn else s[::-1]
            m.tri(*[v[k] for k in s], CONCRETE)
            m.tri(*[v[k] for k in s[::-1]], CONCRETE)
        a, c = room[j], wall[j]
        strip(m, *((c, a) if not turn else (a, c)), 0, (28, 26.5) if not turn else (26.5, 28), CONCRETE, True)
    line = back
    for y in (-51.3, -46.7, -42, -6.9, -2.3, 2.3, 6.9, 42, 46.7, 51.3):
        for a, b in zip(line, line[1:]):
            lo, hi = sorted((a[1], b[1]))
            if lo <= y < hi:
                x, _ = along(a, b, (y-a[1])/(b[1]-a[1]))
                s = 1 if west else -1
                mast(m, (x+s*.1, y), (s, 0))
                break


def capsule(x, y, w, d, a, n):
    """A rounded bar with its long side at angle A."""
    r, k = d/2, w/2-d/2
    pts = [(s*k+r*cos(o+pi*i/n), r*sin(o+pi*i/n)) for s, o in ((1, -pi/2), (-1, pi/2)) for i in range(n+1)]
    return [(x+u*cos(a)-v*sin(a), y+u*sin(a)+v*cos(a)) for u, v in pts]


def ramp(m, x, y, w, d, a, ground, link):
    n = 5 if m.detail else 2
    out, core = capsule(x, y, w, d, a, n), capsule(x, y, w-1.8, d-1.8, a, n)
    m.sides(core, -1, core, 26, DARK)
    levels = 6
    for i in range(levels):
        z = ground+3.3+(24.4-ground-3.3)*i/(levels-1)
        m.sides(out, z, out, z+1.75, CONCRETE)
        if m.detail:
            m.cap(out[::-1], z, SHADE)
            if i < levels-1:
                m.cap(out, z+1.75, SHADE)
    m.sides(out, 26, out, 27.8, CONCRETE)
    m.cap(out, 27.8, STONE)
    m.cap(capsule(x, y, w-2, d-2, a, n), 27.9, SHADE)
    m.box(x, y, 27.8, w-d-1, 2.4, 1.3, CONCRETE, a, bottom=False)
    p, q = link
    size = hypot(q[0]-p[0], q[1]-p[1])
    m.box((p[0]+q[0])/2, (p[1]+q[1])/2, 24.6, size, 4.6, 3.2, CONCRETE, atan2(q[1]-p[1], q[0]-p[0]))


def south_board(m):
    m.box(-1.65, -107.6, 26, 62.7, 5, 20.1, PANEL, top="b7bbbd")
    m.wall((29.7, -105.1), (-33, -105.1)).panel(31.35, 27.4, 57.9, 17.4, display("536b86"), .12)
    # Blank crest and the curved support behind it.
    m.box(-2.5, -107.7, 46.1, 21, 5.6, 9.6, NAVY, top="4a5874", bottom=False)
    for s in (-1, 1):
        m.quad(*[(-2.5+s*u, -107.7+s*v, z) for u, v, z in
                 ((9.2, 2.95, 47.4), (-9.2, 2.95, 47.4), (-9.2, 2.95, 54.4), (9.2, 2.95, 54.4))], PANEL)
    n = 10 if m.detail else 5
    arc = [(-1-12.8*cos(pi*i/n), -110-7.3*sin(pi*i/n)) for i in range(n+1)]
    m.prism(arc, 6, 46, PANEL)
    m.prism(arc, -1, 6, BRICK, cap=False)
    if m.detail:
        for z in (19, 33):
            for a, b in zip(arc, arc[1:]):
                m.beam((*a, z), (*b, z), .16, "7e868b", 3)
    for x in (-31, -23, -16, 15, 21, 28):
        m.box(x, -108.4, -1, 1.2, 1.6, 27, STEEL, top=False, bottom=False)


def north_board(m):
    """Completed in 2025, after the lidar flight. The frame is an estimate."""
    m.box(0, 111, 35.4, 57, 5, 17.8, PANEL, top="b7bbbd")
    m.wall((-28.5, 108.5), (28.5, 108.5)).panel(28.5, 37.4, 46.94, 14.33, display("536b86"), .12)
    m.box(0, 113.2, 32.6, 42, 9.6, 2.8, STONE)
    for y in (109.6, 117.4):
        for x in (-19.5, -6.5, 6.5, 19.5):
            m.box(x, y, -1.4, 1.2, 1.2, 34, STONE, top=False, bottom=False)
    for z in (4.8, 10.4, 16, 21.6, 27.2):
        m.box(0, 113.5, z, 41, 9, .9, STONE)


def southwest(m):
    """The support building fitted to the southwest corner."""
    high = [(-72, -101.3), (-63.8, -108.8), (-52.5, -113.2), (-38.3, -114.8), (-38.3, -103.6), (-50.5, -99.8), (-64.5, -92.8)]
    low = [(-70, -104.5), (-62.5, -114.5), (-52.5, -121.4), (-38.8, -127.8), (-26.3, -128), (-26.3, -110.6), (-38.3, -110.6), (-55, -108)]
    pane = curtain("5a7180")
    for plan, base, top, bands in ((low, -1, 21.4, (3, 9, 15)), (high, 5, 29.1, (23,))):
        m.prism(plan, base, top, BRICK, cap="c9c9c3")
        for face in m.walls(plan)[:5 if plan is low else 4]:
            for z in bands:
                face.panel(face.length/2, z, face.length*.84, 3.9, pane, .1)
                if m.detail:
                    for j in range(1, max(2, round(face.length/4))):
                        n = max(2, round(face.length/4))
                        face.box(face.length*(.08+.84*j/n), z, .7, .4, 3.9, BRICK, .12)
            face.panel(face.length/2, top-1.5, face.length, 1.1, STONE, .12)


def gates(m):
    """Low brick entry line on the west side."""
    for a, b in (((-100.5, 86), (-107.3, 62)), ((-107.3, 62), (-111.2, 42)), ((-114.6, 20), (-114.6, -19))):
        n = round(hypot(b[0]-a[0], b[1]-a[1])/5)
        r = atan2(b[1]-a[1], b[0]-a[0])
        for j in range(n+1):
            m.box(*along(a, b, j/n), 4, 1.3, 1.3, 6.2, BRICK, r, top=False, bottom=False)
        x, y = along(a, b, .5)
        m.box(x, y, 10.1, hypot(b[0]-a[0], b[1]-a[1])+1.8, 2.6, .9, STONE, r)
    m.box(-114.7, 31.5, 4, 8.8, 19, 6, BRICK, top="8f918e", bottom=False)
    m.box(-114.7, 31.5, 10, 9.4, 19.6, .5, STONE, top="8f918e")
    if m.detail:
        for j in range(4):
            m.wall((-119.1, 41), (-119.1, 22)).panel(2.4+j*4.7, 5.6, 2.9, 3.3, DARK, .08)


def build(m):
    field(m)
    bowl(m)
    deck(m, WEST, True)
    deck(m, EAST, False)
    # Brick entry block on the east facade, with an empty sign frame.
    m.box(105.4, 0, 0, 5.6, 21, 30.5, BRICK, top=STONE, bottom=False)
    entry = m.wall((108.2, -10.5), (108.2, 10.5))
    entry.panel(10.5, 18, 10.5, 9.4, NAVY, .1)
    entry.panel(10.5, 18.6, 9.3, 8.2, brick("b4644a"), .2)
    for s in (3.2, 10.5, 17.8):
        entry.panel(s, 5.5, 4.6, 5, DARK, .1)
    for args in ((-78.7, 83, 25, 11, 1.107, 5.6, ((-79, 79), (-82, 70))),
                 (77, 97, 29, 12, -.82, 5.8, ((85, 88), (90, 80))),
                 (-79.2, -83.2, 27, 9.8, -1.12, 3.4, ((-82, -78), (-85, -68))),
                 (75.5, -98.7, 31, 12.5, .753, 4.4, ((82, -92), (87, -82)))):
        ramp(m, *args)
    south_board(m)
    north_board(m)
    southwest(m)
    gates(m)
    for x, y in ((-20, -34), (20, -34), (-20, 0), (20, 0), (-20, 34), (20, 34)):
        m.light(x, y, 9, 34, "fff1cc")
    drop = lambda p: (p[0], p[1], p[2]+DATUM)
    m.faces[:] = [(drop(a), drop(b), drop(c), tint) for a, b, c, tint in m.faces]
    m.wires[:] = [(drop(a), drop(b), r, tint) for a, b, r, tint in m.wires]
    m.lights[:] = [(x, y, z+DATUM, *rest) for x, y, z, *rest in m.lights]
