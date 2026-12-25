"""Soldier Field, Chicago. Metres in the axes of the 1924 colonnades. See source.json."""
from math import atan2, cos, hypot, pi, radians, sin
from art import (along, ashlar, curtain, display, edges, glass, lit, metal, rectangle, seats, turf,
                 window)

PLACE = dict(name='Soldier Field', at=[-87.61669077, 41.86231277], angle=4.25,
             group='attraction', order=9, view=[4, -2, 14, 16.98, 50, -52], detail=190,
             anchor=[0, 0, 50], replace=[],
             area=[(-103, 56), (-99, 158), (99, 158), (105, 56), (105, -56), (86, -104), (50, -142),
                   (0, -156), (-50, -142), (-86, -104), (-103, -56)])

STONE = ashlar('d3c8b1')
TRIM = ashlar('e4dac4')
PAVING = 'cdc7b8'
SKIN = metal('8e999d')
PALE = 'e4e7e4'
WHITE = 'f4f2e8'
CONCRETE = 'b9b6ab'
CLUB = '51606f'
GREY = 'a3a8a5'
DECK = 16.2       # top of the old stadium wall and promenade above the pitch
GROUND = -.5


# Radii from the middle of the pitch at 0, 6, 12 ... degrees off each long side.
# The north and south halves agree in the survey, so one half describes both.
EAST_B = [50, 50.6, 51.2, 52.2, 54, 56.2, 59.2, 62.8, 67.5]
EAST_C = [57, 57.5, 58.3, 59.5, 61.5, 63.8, 66.8, 70.8, 75.5]
EAST_D = [67.5, 68, 68.8, 70, 72.2, 75.1, 78.8, 83.3, 88.6, 95.6]
WEST_B = [52.7, 52.7, 53.2, 54.2, 56, 58.5, 61.2, 65.5, 69.8]
WEST_C = [65.7, 65.7, 66.5, 68.6, 69.8, 72.2, 76.8, 81.5, 86.5, 91.3]
WEST_D = [89.3, 89.5, 90.5, 92.8, 95.2, 98.8, 103, 107.8, 112.2, 117.2]
WEST_O = [101.5, 101.5, 102.5, 104.5, 107.2, 110.8, 114.8, 119, 123, 126.5, 129.1]
FIELD = [41.9, 41.8, 42.5, 43.8, 45, 47, 49.5, 52.5, 56.5, 62, 67, 69.5, 67.5, 66.5, 66, 65.6]
FIELD_W = [40.2, 40.3, 41, 41.8, 43.2, 45.2, 47.8, 50.5, 54.8, 59.8, 65.2, 70.6, 67.5, 66.5, 66, 65.6]


def polar(r, degrees):
    return r*cos(radians(degrees)), r*sin(radians(degrees))


def arc(half, tip=None, west=False):
    """Mirror a half table about the short axis. Runs south to north."""
    n = len(half)
    points = [polar(half[abs(i)], 6*i) for i in range(1-n, n)]
    if west:
        points = [(-x, y) for x, y in points]
    if tip:
        points = [(tip[0], -tip[1])]+points+[tip]
    return points


def resample(path, n):
    """n+1 points at equal distances, keeping both ends."""
    steps = [0]
    for a, b in zip(path, path[1:]):
        steps.append(steps[-1]+hypot(b[0]-a[0], b[1]-a[1]))
    result, k = [], 0
    for i in range(n+1):
        s = steps[-1]*i/n
        while k < len(path)-2 and s > steps[k+1]:
            k += 1
        result.append(along(path[k], path[k+1], (s-steps[k])/(steps[k+1]-steps[k])))
    return result


def at(path, heights):
    """Give each point a height. A number, or a list spread along the path."""
    if not isinstance(heights, (list, tuple)):
        return [(*p[:2], heights) for p in path]
    n = len(path)-1
    result = []
    for i, p in enumerate(path):
        u = i/n*(len(heights)-1)
        k = min(int(u), len(heights)-2)
        result.append((*p[:2], heights[k]+(heights[k+1]-heights[k])*(u-k)))
    return result


def strip(m, a, b, tint, flip=False):
    """Skin between two rails. Faces up or in when both run counterclockwise."""
    for i in range(len(a)-1):
        t = tint(i) if callable(tint) else tint
        if flip:
            m.quad(a[i+1], a[i], b[i], b[i+1], t)
        else:
            m.quad(a[i], a[i+1], b[i+1], b[i], t)


def inset(path, d):
    """Move a rail d metres away from the middle of the bowl."""
    result = []
    for x, y in (p[:2] for p in path):
        r = hypot(x, y)
        result.append((x*(1+d/r), y*(1+d/r)))
    return result


def tier(m, low, high, rows, color, aisles=1, flip=False):
    """Raked seating between two rails of 3D points, stepped close up."""
    chairs = seats(color)
    count = rows if m.detail else 1

    def rail(t, z):
        return [(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, a[2]+(b[2]-a[2])*z)
                for a, b in zip(low, high)]
    for i in range(count):
        s, t = i/count, (i+1)/count
        if m.detail:
            strip(m, rail(s, s), rail(s, t), chairs, flip)
            strip(m, rail(s, t), rail(t, t), chairs, flip)
        else:
            strip(m, rail(s, s), rail(t, t), chairs, flip)
    if m.detail and aisles:
        for i in range(aisles, len(low)-1, aisles):
            a, b = low[i], high[i]
            dx, dy = b[0]-a[0], b[1]-a[1]
            k = .55/max(hypot(dx, dy), .1)*(1 if flip else -1)
            u, v = -dy*k, dx*k
            h = (b[2]-a[2])/rows+.07
            m.quad((a[0]-u, a[1]-v, a[2]+h), (a[0]+u, a[1]+v, a[2]+h),
                   (b[0]+u, b[1]+v, b[2]+.07), (b[0]-u, b[1]-v, b[2]+.07), 'd0ccc0')


def gridiron(m, z=.8):
    """An American football field on the grass, 109.7 by 48.8 m, without lettering."""
    ring = [polar(r, 6*i) for i, r in enumerate(FIELD)]
    ring += [(-x, y) for x, y in (polar(r, 6*i) for i, r in reversed(list(enumerate(FIELD_W[:-1]))))]
    ring += [(x, -y) for x, y in ring[1:-1][::-1] if abs(y) > .1]
    m.cap(ring, z, turf('4d7d42'))
    for j in range(12):
        m.cap(rectangle(0, (j-5.5)*9.144, 48.8, 9.144), z+.05, turf('5e9450' if j % 2 else '558a49'))
    for s in (-1, 1):
        m.cap(rectangle(s*25.3, 0, 1.83, 113.4), z+.1, WHITE)
        m.cap(rectangle(0, s*55.8, 48.8, 1.83), z+.1, WHITE)
        m.wire((0, s*56.6, z), (0, s*56.6, z+3.05), .15, 'f0c945')
        m.wire((-2.82, s*56, z+3.05), (2.82, s*56, z+3.05), .13, 'f0c945')
        for e in (-1, 1):
            m.wire((e*2.82, s*56, z+3.05), (e*2.82, s*56, z+13.7), .11, 'f0c945')
    for j in range(-10, 11):
        if m.detail or j % 2 == 0:
            m.cap(rectangle(0, j*4.572, 48.8, .42 if j % 10 == 0 else .28), z+.1, WHITE)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for x in (-2.82, 2.82):
                    m.cap(rectangle(x, j*.9144, .7, .16), z+.1, WHITE)
    return ring


def bowl(m):
    ring = gridiron(m)
    # The lowest bank runs all the way round. Its back rail meets four sides.
    west = resample(arc(WEST_B, (-45.1, 62.1), True), 22)
    east = resample(arc(EAST_B, (46, 54)), 20)
    north = [(48, 66), *[polar(r, a) for r, a in ((85, 60), (85, 66), (84.8, 72), (83, 78), (82, 84),
             (82.4, 90), (83, 96), (84, 102), (84.2, 108), (85, 114))], (-44.5, 71)]
    south = [(x, -y) for x, y in north]
    parts = [(at(east, 3.6), 8), (at(north, [4.6, 5.6, 5.6, 5.6, 5.2]), 8.5),
             (at(west[::-1], 4.4), 13.7), (at(south[::-1], [5.2, 5.6, 5.6, 5.6, 4.6]), 8.5)]

    def edge(p):
        a = atan2(p[1], p[0])
        best = 0
        for q, r in edges(ring):
            u, v = atan2(q[1], q[0]), atan2(r[1], r[0])
            if v < u:
                v += 2*pi
            w = a if a >= u else a+2*pi
            if u <= w <= v and v-u < 1:
                best = along(q, r, (w-u)/(v-u))
        return best or p
    back = [p for path, _ in parts for p in path]
    back.append(back[0])
    front = [edge(p) for p in back]
    if m.detail:
        strip(m, at(front, .7), at(front, 2), '3f5263', True)
    tier(m, [(*p, 2 if m.detail else .75) for p in front], back, 5, GREY, 2, True)
    for path, z in parts:
        # Concourse wall behind the lowest bank. Dark behind the west seats.
        wall = at(path, z)
        strip(m, path, wall, curtain('4b5b66') if z > 13 else CONCRETE, True)
    n = len(west)-1
    c = resample(arc(WEST_C, (-47.3, 81.5), True), n)
    d = resample(arc(WEST_D, (-45.6, 117), True), n)
    dz = [38]+[37.3]*7+[38]
    tier(m, at(west, 13.7), at(c, 20), 6, CLUB)
    strip(m, at(c, 20), at(c, 23.6), CONCRETE)
    tier(m, at(c, 23.6), at(d, dz), 10, GREY)
    if m.detail:
        for i in range(2, n-1, 2):      # stairs from the upper concourse
            a, b = c[i], d[i]
            x, y = along(a, b, .12)
            m.box(x, y, 24.4, 1.8, 2.4, 1.5, '45494c', atan2(b[1]-a[1], b[0]-a[0]))
    n = len(east)-1
    e = resample(arc(EAST_C, (48.3, 67.5)), n)
    f = resample(arc(EAST_D, (53.2, 86.5)), n)
    tier(m, at(east, 8), at(e, 9.9), 2, CLUB, flip=True)
    strip(m, at(e, 9.9), at(e, 16.3), curtain('50616d'), True)
    tier(m, at(e, 16.3), at(f, [20.6]+[21.7]*6+[20.6]), 5, GREY, flip=True)
    # Deep end banks. Their upper rails follow the open back and the roof.
    tops = [(53.2, 86.5, 13.8), (52, 90, 14.2), (44.5, 100, 16.2), (34.5, 106, 17), (23.5, 112.8, 19.6),
            (12.6, 119.5, 22.2), (9.6, 129.6, 26.4), (0, 131.5, 27.4), (-10, 132.7, 28.1),
            (-20, 133.3, 28.8), (-31, 133.8, 29.6), (-42.4, 134.2, 30.3)]
    tier(m, at(north, 8.6), tops, 14, GREY, flip=True)
    tier(m, at(south, 8.6), [(53.2, -86.5, 13.8), (52, -90, 14.2), (44.8, -100.7, 16.3), (34.9, -107.3, 17.8),
         (23.5, -110.5, 18.4), (11.7, -111.6, 18.7), (-1, -111.7, 18.6), (-11.6, -111.2, 18.4),
         (-23, -110.2, 18.3), (-32, -109.8, 18.5), (-41, -109.3, 18.8), (-43.8, -116, 20.8)], 11, GREY)
    if m.detail:                         # openings along the cross aisle
        for s in (-1, 1):
            for i in range(-3, 4):
                x = i*11.2+1
                m.box(x, s*94.6, 12.1, 2.1, 2.6, 1.4, '464b4f')
    # The tall cut ends of the west stand, and the open back of the north bank.
    for s in (-1, 1):
        y = [(62.1, 4.4), (97, DECK), (119, 38), (121.6, 42), (117, 43.4), (117, 39), (81.5, 24.9),
             (81.5, 21.2), (62.1, 15)]
        x = [-45.1, -45.3, -45.4, -45.2, -45.6, -45.6, -47.3, -47.3, -45.1]
        shape = [(u, s*v, w) for u, (v, w) in zip(x, y)]
        for a, b in edges(shape):
            if shape[7] in (a, b):
                continue
            for u, v in ((a, b), (b, a)) if m.detail else (((a, b) if s > 0 else (b, a)),):
                m.tri(shape[7], u, v, SKIN)
        # Diagonal rails where the end banks tuck beneath the club seats.
        rail = [(46, s*54, 3.6), (48.3, s*67.5, 8.5), (53.2, s*86.5, 13.8)]
        roof = [(46, s*54, 8), (48.3, s*67.5, 16.3), (53.2, s*86.5, 20.6)]
        strip(m, rail, roof, CONCRETE, s > 0)
    # Narrow walks fill the slots between the west stand and the end banks.
    m.quad((-46, 59, 4.3), (-44.2, 71, 5.1), (-42.4, 134.2, DECK), (-45.5, 134.2, DECK), PAVING)
    m.quad((-44.2, -71, 5.1), (-46, -59, 4.3), (-45.5, -128, DECK-1), (-43.6, -128, DECK-1), PAVING)
    corner = [(-43.8, -116, 20.8), (-41, -109.3, 18.8), (-30, -109.8, 18.4)]
    strip(m, at(corner, 3), corner, SKIN)
    m.quad((-44.5, -71, 3), (-43.8, -116, 3), (-43.8, -116, 20.8), (-44.5, -71, 8.6), SKIN)
    back = tops[6:]
    strip(m, at(back, DECK-2), back, SKIN, True)
    m.quad((-44.5, 71, 4), (-42.4, 134.2, 8), (-42.4, 134.2, 30.3), (-44.5, 71, 8.6), SKIN)
    m.quad((-42.4, 134.2, 8), (-44.5, 71, 4), (-44.5, 71, 8.6), (-42.4, 134.2, 30.3), SKIN)


def west_rim(m):
    """The overhanging western skin and the open steel frame along its top."""
    n = 22
    d = resample(arc(WEST_D, (-45.6, 117), True), n)
    o = resample(arc(WEST_O, (-45.2, 121.6), True), n)
    top = [43.4, 46.2, 47.4, 48, 48.4, 48.5, 48.5, 48.5, 48.4, 48, 47.4, 46.2, 43.4]
    crown = [42, 43.7, 44.2, 44.7, 45, 45, 45, 45, 45, 44.7, 44.2, 43.7, 42]
    seat = [38]+[37.3]*7+[38]

    def cut(t):
        return [along(a, b, t) for a, b in zip(d, o)]
    low, zb = at(d, seat), at(d, top)
    a, b = at(cut(.33), [z-.55 for z in top]), at(cut(.67), [z+1.35 if z > 43 else z+.5 for z in crown])
    edge = at(o, crown)
    strip(m, low, at(cut(.62), [z-3.6 for z in crown]), CONCRETE)
    strip(m, at(cut(.62), [z-3.6 for z in crown]), b, SKIN)
    strip(m, zb, a, PALE)
    strip(m, [(x, y, z-1.15) for x, y, z in zb], zb, PALE)
    if m.detail:
        strip(m, [(x, y, z-1.15) for x, y, z in zb], [(x, y, z-.8) for x, y, z in a], SKIN, True)
        strip(m, a, [(x, y, z-.8) for x, y, z in a], PALE)
    strip(m, b, edge, PALE)
    # Ribs cross the gap about every 12 m, as in the returns.
    for i in range(1, n):
        m.beam((a[i][0], a[i][1], a[i][2]-.35), (b[i][0], b[i][1], b[i][2]-.2), .34, PALE, 4 if m.detail else 3)
        if m.detail and i % 2 == 0:
            m.beam(low[i], (zb[i][0], zb[i][1], zb[i][2]-1), .2, PALE, 4)
    # A lamp bank in every second bay. The same lamps stay lit at a distance.
    for i in range(2, n-2, 2):
        p, q = zb[i], zb[i+1]
        u, v = along(p, q, .18), along(p, q, .82)
        x, y = inset([u, v], -.12)
        m.quad((*x, u[2]-1), (*y, v[2]-1), (*y, v[2]-.25), (*x, u[2]-.25), lit('fff3d8'))
    # Profile of the long metal soffit, back to the promenade inside the colonnade.
    rails = [edge]
    profile = ((.08, .955), (4.2, .8), (12.6, .55), (18.5, .27), (23, 0))
    for t, z in profile if m.detail else profile[::2]:
        path = [p if i in (0, n) else inset([p], -t)[0] for i, p in enumerate(o)]
        for i, end in ((0, -1), (n, 1)):
            path[i] = (-45.2, end*(121.6-t*1.07))
        rails.append([(x, y, DECK+(h[2]-DECK)*z) for (x, y), h in zip(path, edge)])
    for p, q in zip(rails, rails[1:]):
        strip(m, p, q, SKIN)
    for x, y in ((-91.1, -6.2), (-91.1, 31)):
        m.wire((x, y, 47.5), (x, y, 48.93), .06, PALE)


# The glass side, roof and screens, from the north tip round to the south.
ROOF_IN = [(10.4, 122), (23.5, 113.6), (34.5, 106.6), (45, 99.6), (52, 90), (56.1, 77.3)]
ROOF_IN += [polar(EAST_D[abs(i)], 6*i) for i in range(8, -9, -1)]
ROOF_IN += [(56.1, -77.3), (52, -90), (44.8, -100.7), (34.9, -107.3), (23.5, -110.5), (11.7, -111.6),
            (-1, -111.8), (-11.6, -111.4), (-23, -110.6), (-32, -110.1), (-41, -109.6)]
ROOF_OUT = [polar(r, a) for r, a in ((129.4, 85), (126.8, 78), (124.5, 72), (122, 66), (119.5, 60), (115.5, 54),
            (108.2, 48), (102.2, 42), (97, 36), (92.8, 30), (90, 24), (87.8, 18), (85.8, 12), (84.8, 6),
            (84.8, 0), (84.8, -6), (85.8, -12), (87.8, -18), (90, -24), (92.8, -30), (97.2, -36),
            (102.6, -42), (108.6, -48), (116, -54), (122.2, -60), (126.2, -66), (127.8, -72), (128.2, -78),
            (127.4, -84), (125.4, -90), (123.6, -96), (122.4, -101), (121.6, -105), (120.8, -108.4))]
ROOF_Z = [37.6, 38, 38.8, 39.8, 40.6, 41.4, 42, 42.3, 42.6, 42.9, 43, 43, 43, 43, 43, 43, 43, 43, 43, 42.9,
          42.6, 42.3, 42, 41.4, 40.6, 40, 39.2, 38.2, 37.1, 36.2, 35.4, 34.6, 33.9, 33.2]


def east_side(m):
    n = len(ROOF_OUT)
    inner, outer, tops = ROOF_IN, ROOF_OUT, ROOF_Z
    first, last = 5, 23                 # raised lip above the suites
    face = [(*p, z) for p, z in zip(inner, tops)]
    # Roof edge leans in from the widest line of the glass.
    rim = [(*q, z-.7) for q, z in zip(inset(outer, -2.2), tops)]
    strip(m, face, rim, 'dcdeda')
    lip = [46.2-.0004*max(0, abs(i-14)*6-12)**2.1 for i in range(first, last+1)]
    a = [(*p, z) for p, z in zip(inner[first:last+1], lip)]
    b = [(*p, z-1.1) for p, z in zip(inset(inner[first:last+1], 4.4), lip)]
    c = [(*p[:2], z-.35) for p, z in zip(b, tops[first:last+1])]
    strip(m, a, b, 'eceae3')
    strip(m, b, c, PALE)
    for i, s in ((0, -1), (-1, 1)):
        p, q, r = a[i], b[i], c[i]
        base = (*p[:2], tops[first if i == 0 else last]-.4)
        m.quad(*((q, p, base, r) if s < 0 else (p, q, r, base)), PALE)
    # Five suite floors with pale slab edges, all facing the pitch.
    floors = 5 if m.detail else 3
    for k in range(floors):
        def level(t):
            return [(*p, 20.6+(z-20.6)*t) for p, z in zip(inner[first:last+1], lip)]
        u, v, w = level(k/floors), level((k+.27)/floors), level((k+1)/floors)
        strip(m, u, v, PALE)
        strip(m, v, w, curtain('435260'))
    for path in (range(0, first+1), range(last, n)):
        u = [(*inner[i], 13 if i > 1 else 20) for i in path]
        v = [(*inner[i], 25) for i in path]
        w = [(*inner[i], tops[i]) for i in path]
        strip(m, u, v, '4a5358')
        strip(m, v, w, PALE)
    # Convex glass: narrow clear bands alternate with paler shingled glass.
    form = [(0, -.5), (.12, 0), (.27, .45), (.42, .5), (.55, .3), (.7, -.15), (.85, -1), (1, -2.2)]

    def out(t):
        for (s, d), (u, e) in zip(form, form[1:]):
            if t <= u:
                return d+(e-d)*(t-s)/(u-s)
    foot = [DECK-.4 if i < 23 or i > 100 else DECK-3 if i < 25 else 1.6 for i in range(n)]

    def band(t):
        return [(*q, z+(h-z)*t) for q, z, h in zip(inset(outer, out(t)), foot, [z-.7 for z in tops])]
    levels = 6 if m.detail else 3
    for k in range(levels):
        u, v, w = band(k/levels), band((k+.42)/levels), band((k+1)/levels)
        strip(m, u, v, curtain('4b7570'), True)
        strip(m, v, w, glass('b5d8ca'), True)
    # The two tapering tips.
    for i, s in ((0, -1), (n-1, 1)):
        p, q, z = inner[i], outer[i], tops[i]
        a, b = (*p, 14), (*q, 14)
        c, d = (*inset([q], -2.2)[0], z-.7), (*p, z)
        m.quad(*((b, a, d, c) if s < 0 else (a, b, c, d)), SKIN)
    # Screens stand clear of the end banks. Their pictures are left blank.
    for a, b, low, top in (((44.2, 99.2), (10, 121), 27.5, 41.7), ((-41, -109), (-1, -111.4), 26.2, 38.6)):
        wall = m.wall(a, b)
        w = wall.length
        wall.box(w/2, low, w, 3.6, top-low, metal('4b555b'), -1.85, top='d6d9d5')
        wall.panel(w/2, low+1.4, w-3, top-low-2.6, display('2c5a63'), .04)
        for j in range(5):
            wall.panel(w*(j+.5)/5, top-.95, 3.1, .55, lit('fff3d8'), .08)
    # Rooftop plant and the antenna frame that marks the highest return.
    plant = [(57.7, 91.2, 3, 5.4, 44.9), (68, 76.2, 5, 5, 43.5), (71, 66.7, 5.6, 6, 43.8),
             (72.7, 57.5, 4.6, 5, 43.8), (57.7, -91.2, 3, 6, 45.1), (68.5, -75.2, 5, 3.6, 45.4),
             (68.7, -64.3, 2.8, 5, 46.5), (73.4, -63, 1.2, 2.2, 45.1)]
    for x, y, w, d, z in plant if m.detail else plant[:-1]:
        m.box(x, y, 40.2, w, d, z-40.2, 'cfd4d2', atan2(y, x)*.6, bottom=False)
    for x in (71.6, 74.2):
        for y in (-2.2, 0, 2.2) if m.detail else (-2.2, 2.2):
            m.box(x, y, 42.5, .5, .9, 6.5, PALE, bottom=False)
    for z in (44.6, 47.6) if m.detail else (47.6,):
        m.box(72.9, 0, z, 3.1, 5.2, .35, PALE)
    if m.detail:
        for i in range(-7, 8):
            r = EAST_D[abs(i)]+9.5
            m.column(*polar(r, 6*i), 42.4, .7, 1.1, 'c5cbca', 8)


def gable(m, x, y, s):
    """One temple at the end of a colonnade. The ridge points to the lake or city."""
    tile = 'b9694a'
    w, d = 18.1, 16.3
    if m.detail:
        m.box(x, y, 26.6, w-1.2, d-1.2, 1.7, STONE, top=False)
        m.box(x, y, 28.3, w-.6, d-.6, 1.5, STONE, top=False)
    else:
        m.box(x, y, 26.6, w-.6, d-.6, 3.2, STONE, top=False)
    m.box(x, y, 29.8, w+.3, d+.3, .85, TRIM)
    a, b = x-w/2, x+w/2
    p, q = y-d/2, y+d/2
    z, h = 30.65, 33.1
    m.quad((a, p, z), (b, p, z), (b, y, h), (a, y, h), tile)
    m.quad((b, q, z), (a, q, z), (a, y, h), (b, y, h), tile)
    m.tri((b, p, z), (b, q, z), (b, y, h), TRIM)
    m.tri((a, q, z), (a, p, z), (a, y, h), TRIM)
    for u in (a+.4, b-.4):
        m.box(u, y, h-.2, .8, .7, 1.6, TRIM, bottom=False)
        if m.detail:
            m.beam((u, p, z+.25), (u, y, h+.2), .26, TRIM, 4)
            m.beam((u, q, z+.25), (u, y, h+.2), .26, TRIM, 4)
            for v in (p+.3, q-.3):
                m.box(u, v, z, .7, .6, 1, TRIM, bottom=False)
    # Columns gather in pairs at the corners.
    for v in (-6.3, -3.1, 2.8, 6.1):
        for u in (-7.7, 7.6):
            doric(m, x+u, y+v)
    for u in (-3.9, 3.9):
        doric(m, x+u, y+s*6.1)


def doric(m, x, y):
    z = 17.1
    if not m.detail:
        m.column(x, y, z, .95, 9.5, TRIM, 4, .85, cap=False)
        return
    m.column(x, y, z, .93, 8.8, TRIM, 10, .76, cap=False)
    m.column(x, y, z+8.8, .76, .4, TRIM, 10, 1.08, cap=False)
    m.box(x, y, z+9.2, 2.1, 2.1, .3, TRIM, top=False)


def colonnades(m):
    dark = glass('51615b')
    for e in (-1, 1):
        x = e*95
        m.box(x, 0, GROUND, 12.2, 77.2, 17.6, STONE, top=PAVING, bottom=False)
        m.box(e*102.8, 0, GROUND, 3.5, 77.2, 8, STONE, top=PAVING, bottom=False)
        for i in range(20):
            for u in (-4.05, 4.15) if m.detail else (4.15,):
                doric(m, x+e*u, (i-9.5)*3.717)
        for z, h, d, tint in ((26.6, 1.7, 10.6, STONE), (28.3, 1.6, 10.4, STONE), (29.9, .75, 12, TRIM)):
            m.box(x, 0, z, d, 77.2, h, tint, top='c2bba9' if z > 29 else False)
        face = m.wall((e*101.1, -e*38.6), (e*101.1, e*38.6))
        foot = m.wall((e*104.55, -e*38.6), (e*104.55, e*38.6))
        for i in range(0, 20, 1 if m.detail else 2):
            s = 38.6+(i-9.5)*3.717
            face.panel(s, 10.4, 1.5, 2.7, window('8b7853') if i in (4, 13) else dark, .05)
            if m.detail:
                foot.panel(s, 3.6, 1.1, 1.5, dark, .05)
        if m.detail:
            face.box(38.6, 16.4, 77.2, .5, .7, TRIM, .1)
            foot.box(38.6, 7, 77.2, .4, .5, TRIM, .1)
        for s in (-1, 1):
            y = s*47
            m.box(e*95.4, y, GROUND, 18.3, 16.7, 17.6, STONE, top=PAVING, bottom=False)
            gable(m, e*95.4, y, s)
            wall = m.wall((e*104.55, y-e*8.35), (e*104.55, y+e*8.35))
            wall.panel(8.35, 2.3, 3, 4.6, '4e6b55', .06)
            wall.panel(8.35, 9.6, 2.2, 4.6, dark, .06)
            if m.detail:
                wall.box(8.35, 7, 4.4, .5, .55, TRIM, .2)
                wall.box(8.35, 16.4, 16.9, .5, .7, TRIM, .1)
                for u in (3, 13.7):
                    wall.panel(u, 3.6, 1.1, 1.5, dark, .05)


def promenade(m):
    """The 1924 outer wall. Straight sides, a rounded south end and a level walk."""
    turns = [180+180*i/27 for i in range(28)]
    curve = [((97.5+2.6*abs(sin(radians(a))))*cos(radians(a)),
              -55.4+(97.5+2.6*abs(sin(radians(a))))*sin(radians(a))) for a in turns]
    ends = [55.4+14.65*i for i in range(8)]
    west = [(-97.5, y) for y in ends[::-1]]
    east = [(97.5, y) for y in ends]
    paths = [west, curve, east]

    def lean(path, d):
        return [(x-d*(1 if x > 0 else -1), y) if y > -55 else
                (x*(1-d/hypot(x, y+55.4)), -55.4+(y+55.4)*(1-d/hypot(x, y+55.4))) for x, y in path]
    # The walk stops against the bowl. A service court stays open to the south.
    inner = [(-45.3, 97.6)]+[inset([p], -23)[0] for p in resample(arc(WEST_O, None, True), 14)[::-1]]
    inner += [(-45.2, -97.6), (-44.5, -128)]
    court = [(-34, -135.4), (-18, -138.6), (0, -139.3), (14, -137.6), (24, -132), (30, -125)]
    side = [(x, y) for x, y in inset(ROOF_OUT[:26], -1.6)][::-1]
    hole = inner+court+side+[(9.6, 130), (-42.4, 134.2)]
    m.cap(west+curve[1:-1]+[(97.5, -55.4)]+east[1:]+[(97.5, 157.95), (-97.5, 157.95)], DECK, PAVING, [hole])
    around = [(-45.2, -97.6), (-44.5, -128)]+court
    strip(m, at(around, 1.6), at(around, DECK), STONE)
    m.cap([*around[1:], (30, -106), (-44.5, -106)], 3.2, CONCRETE)
    m.quad((97.5, 157.95, GROUND), (-97.5, 157.95, GROUND), (-97.5, 157.95, DECK), (97.5, 157.95, DECK), STONE)
    green = glass('426953')
    for path in paths:
        thin = lean(path, .85)
        strip(m, at(path, GROUND), at(path, 17.1), STONE, True)
        strip(m, at(path, 17.1), at(thin, 17.1), TRIM, True)
        if m.detail:
            strip(m, at(thin, 17.1), at(thin, DECK), STONE, True)
    for path, step in ((west, 1), (curve, 1), (east, 1)):
        for i, (a, b) in enumerate(zip(path, path[1:])):
            wall = m.wall(a, b)
            w = wall.length
            for u in (-.25, .25) if m.detail else (0,):
                wall.panel(w*(.5+u), 9.3, 1.9, 4.7, green, .06)
            if m.detail:
                wall.box(w/2, 8, w, .3, .45, TRIM, .1)
                wall.box(w/2, 15.6, w, .36, .5, TRIM, .12)
                for u in (-.31, -.19, .19, .31):
                    wall.panel(w*(.5+u), 4.5, .8, 1.9, green, .06)
    # Entry piers, with green doors. The south gate is wider.
    for a in (208.5, 236.5, 270, 303.5, 331.5):
        r = 97.8+2.6*abs(sin(radians(a)))
        c, s = cos(radians(a)), sin(radians(a))
        wide = 15 if a == 270 else 5.4
        t = radians(a)+pi/2
        m.box(r*c, -55.4+r*s, GROUND, wide, 3, 19, STONE, t, TRIM, False)
        m.box((r-.2)*c, -55.4+(r-.2)*s, 18.5, wide-1.6, 2.2, 1.9, TRIM, t, bottom=False)
        u, v = -s, c
        q = r+1.5
        wall = m.wall((q*c-u*wide/2, -55.4+q*s-v*wide/2), (q*c+u*wide/2, -55.4+q*s+v*wide/2))
        for k in ((-4.6, 0, 4.6) if a == 270 else (0,)):
            wall.panel(wide/2+k, 2.4, 2.2, 4.4, '4f7655', .06)
            wall.panel(wide/2+k, 9.3, 2.1, 4.7, green, .06)
            if m.detail:
                wall.box(wide/2+k, 6.9, 3.4, .5, .5, TRIM, .2)
    # Flagpoles stand about every 14.5 m on the straight walls and 6.7 degrees round the end.
    poles = [(e*96, y) for e in (-1, 1) for y in (77.5, 92.3, 107, 121.9, 138, 151.2)]
    poles += [(96.7*cos(radians(a)), -55.4+98*sin(radians(a)))
              for a in (191.9, 198.6, 205.5, 212.4, 219.5, 233.1, 240, 246.7, 253.5, 260, 266.8, 273.8, 287.5,
                        293.6, 300.4, 314.4, 320.7, 327.5, 341.5, 348)]
    for x, y in poles:
        m.wire((x, y, DECK), (x, y, 30.1), .12, WHITE)
        m.quad((x, y, 28.3), (x+2.6, y, 28.3), (x+2.6, y, 29.7), (x, y, 29.7), 'e7dfcf')
        m.quad((x+2.6, y, 28.3), (x, y, 28.3), (x, y, 29.7), (x+2.6, y, 29.7), 'e7dfcf')
    for i in range(25):
        a = 189.3+6.75*i
        x, y = polar(90.6, a)
        y -= 55.4
        m.wire((x, y, DECK), (x, y, 21.4), .11, '5b6769')
        if m.detail or i % 3 == 0:
            m.box(x, y, 21.2, .55, .55, .7, lit('ffe3b0'), bottom=False)
    # Grass rises from the walk to meet the back of the north bank.
    low = [(-43, 143.5), (-20, 148), (0, 149.5), (20, 148.4), (40, 144.5), (58, 137.4), (70, 128)]
    high = [(-42.4, 134.5, 20), (-20, 134.8, 22.2), (0, 135, 23.2), (20, 135, 23.4), (40, 132, 23.4),
            (55, 125, 23.2), (64.5, 116.4, 20.5)]
    strip(m, at(low, DECK+.05), high, turf('6d8f4c'), True)
    m.quad((-43, 143.5, DECK), (-42.4, 134.5, DECK), (-42.4, 134.5, 20), (-43, 143.5, DECK+.05), SKIN)
    m.tri((64.5, 116.4, DECK), (70, 128, DECK), (64.5, 116.4, 20.5), SKIN)
    # Service terrace behind the north screen.
    outer = [(9.6, 134.6), (25, 134.6), (40, 131.6), (55, 124.6), (64.2, 116)]
    near = [(9.6, 129.6), (25.8, 122), (37.9, 116.5), (48.8, 109.8), (58.5, 101.8)]
    strip(m, at(outer, 25.5), at(near, 25.5), 'aeb0a5', True)
    strip(m, at(outer, DECK), at(outer, 25.5), SKIN, True)
    m.quad((58.5, 101.8, DECK), (64.2, 116, DECK), (64.2, 116, 25.5), (58.5, 101.8, 25.5), SKIN)
    m.quad((9.6, 134.6, DECK), (9.6, 129.6, DECK), (9.6, 129.6, 26.4), (9.6, 134.6, 25.5), SKIN)
    # Planted wedge beside the north-east glass.
    a = [(71, 120), (79, 108.5), (85.5, 92), (87.6, 73)]
    b = [(69.6, 118), (75.5, 106.5), (80.6, 91), (84.6, 73)]
    ridge = [(70.4, 119, 18), (77.2, 107.6, 20.6), (82.6, 91.5, 21), (86, 73, 17.4)]
    strip(m, at(a, DECK), ridge, turf('6d8f4c'))
    strip(m, ridge, at(b, DECK), turf('6d8f4c'))
    # Stairs to the north-west gate, between two low walls.
    m.quad((-61, 119, DECK+.06), (-52.5, 119, DECK+.06), (-52.5, 142, DECK+.06), (-61, 142, DECK+.06), '9d9d98')
    for x in (-61.4, -52):
        m.box(x, 130.4, DECK, .7, 23, 1.4, TRIM, bottom=False)


def build(m):
    promenade(m)
    colonnades(m)
    bowl(m)
    west_rim(m)
    east_side(m)
    for s in (-1, 1):
        for y in (-52, -17, 17, 52):
            m.light(s*21, y, 14, 34, 'fff1d2')
        for y in (-47, -16, 16, 47):
            m.light(s*103.6, y, 9, 13, 'ffd9a0')
