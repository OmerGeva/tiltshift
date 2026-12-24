"""Gaylord Family Oklahoma Memorial Stadium · Norman, Oklahoma.

Local origin is the centre of the gridiron. Heights are metres above the
surveyed field (352.8 m), 0.45 m below the pack's interpolated ground there.
"""
from math import cos, hypot, pi, sin
from art import (
    along, brick, curtain, display, edges, glass, lit, lit_stone, metal, pavers,
    rectangle, seats, standing_seam, turf, window,
)

PLACE = {'name': 'Gaylord Family Oklahoma Memorial Stadium',
 'at': [-97.44232041, 35.20585578],
 'angle': 0,
 'group': 'attraction',
 'order': 1,
 'offset': -.45,
 'view': [0, -19, 12, 17.2, 52, 32],
 'detail': 95,
 'replace': [],
 'clear': [[0, -8, 218, 236]],
 # Open the terrain only beneath the bowl. The surrounding slope stays.
 'cut': [[(52, 107), (79, 80), (79, -77), (50, -106), (-50, -106), (-79, -77), (-79, 80), (-52, 107)]],
 'anchor': [0, 0, 60]}

RED = brick("a9573f")
STONE = lit_stone("dfd1b6")
CONCRETE = "c9c1b2"
SHADE = "3f3a38"
PANE = glass("41545d")
STEEL = metal("8b9296")
ROOF = standing_seam("565b63")
BENCH = seats("d3d0ca")
CRIMSON = seats("b97c7a")
DEEP = seats("96494c")

INNER = [(-31, -58), (-31, 58), (-27, 62), (27, 62), (31, 58), (31, -58), (27, -62), (-27, -62)]
# Lower deck: field edge, back edge, sections, red sections. Sidelines stay
# square to the field and three wedges turn each chamfered corner.
SECTIONS = [
    ([(-31, -58), (-31, 58)], [(-79.5, -58), (-79.5, 58)], 10, (0, 2, 4, 6, 8)),
    ([(-31, 58), (-30, 59)], [(-79.5, 58), (-79.5, 80.5)], 1, ()),
    ([(-30, 59), (-28, 61)], [(-79.5, 80.5), (-52, 108)], 3, (1,)),
    ([(-28, 61), (-27, 62)], [(-52, 108), (-27, 108)], 1, ()),
    ([(-27, 62), (27, 62)], [(-27, 108), (27, 108)], 3, (0, 2)),
    ([(27, 62), (28, 61)], [(27, 108), (52, 108)], 1, ()),
    ([(28, 61), (30, 59)], [(52, 108), (79.5, 80.5)], 3, (1,)),
    ([(30, 59), (31, 58)], [(79.5, 80.5), (79.5, 58)], 1, ()),
    ([(31, 58), (31, -58)], [(79.5, 58), (79.5, -58)], 10, (1, 3, 5, 7, 9)),
    ([(31, -58), (30, -59)], [(79.5, -58), (79.5, -78)], 1, ()),
    ([(30, -59), (28, -61)], [(79.5, -78), (50.5, -107)], 3, (1,)),
    ([(28, -61), (27, -62)], [(50.5, -107), (27, -107)], 1, ()),
    ([(27, -62), (-27, -62)], [(27, -107), (-27, -107)], 5, (0, 2, 4)),
    ([(-27, -62), (-28, -61)], [(-27, -107), (-50.5, -107)], 1, ()),
    ([(-28, -61), (-30, -59)], [(-50.5, -107), (-79.5, -78)], 3, (1,)),
    ([(-30, -59), (-31, -58)], [(-79.5, -78), (-79.5, -58)], 1, ()),
]
# Fraction of the lower bowl's depth against height, from the returns.
BOWL = [(0, 1.), (.27, 3.9), (.5, 7.4), (.75, 12.4), (1, 17.9)]


def level(profile, t):
    for (a, u), (b, v) in zip(profile, profile[1:]):
        if t <= b:
            return u+(v-u)*(t-a)/(b-a)
    return profile[-1][1]


def rake(m, near, far, profile, rows, count, paint, aisles=True):
    """Seating between two edges. The near edge runs clockwise around the field."""
    (a, b), (c, d) = near, far
    steps = [i/rows for i in range(rows+1)] if m.detail else [t for t, _ in profile]
    for k in range(count):
        p, q = k/count, (k+1)/count
        l0, r0, l1, r1 = along(a, b, p), along(a, b, q), along(c, d, p), along(c, d, q)
        tint = paint(k)
        for s, t in zip(steps, steps[1:]):
            low, top = level(profile, s), level(profile, t)
            u, v, w, x = along(l0, l1, s), along(r0, r1, s), along(r0, r1, t), along(l0, l1, t)
            if m.detail:
                m.quad((*u, low), (*v, low), (*v, top), (*u, top), tint)
                low = top
            m.quad((*u, low), (*v, low), (*w, top), (*x, top), tint)
        if m.detail and aisles:
            width = hypot(r1[0]-l1[0], r1[1]-l1[1])
            for s, t in zip([v for v, _ in profile], [v for v, _ in profile][1:]):
                e = .55/width
                def at(f, j):
                    return (*along(along(l0, l1, f), along(r0, r1, f), .5+e*j), level(profile, f)+.55)
                m.quad(at(s, -1), at(s, 1), at(t, 1), at(t, -1), CONCRETE)


def slab(m, x0, x1, z0, z1, south, north, thick, face):
    """Raker ends, sloping soffit and front fascia below a sideline deck."""
    s = 1 if x1 > x0 else -1
    def strip(a, b, c, d, tint):
        m.quad(*((a, b, c, d) if s > 0 else (d, c, b, a)), tint)
    strip((x0, south, z0-thick), (x0, north, z0-thick), (x1, north, z1-thick), (x1, south, z1-thick), CONCRETE)
    strip((x0, north, z0-thick), (x0, south, z0-thick), (x0, south, z0+.8), (x0, north, z0+.8), face)
    strip((x0, south, z0-thick), (x1, south, z1-thick), (x1, south, z1+.9), (x0, south, z0+.9), CONCRETE)
    strip((x1, north, z1-thick), (x0, north, z0-thick), (x0, north, z0+.9), (x1, north, z1+.9), CONCRETE)


def pointed(w, s, z, width, height, tint, out=.06, trim=None):
    """Gothic two-centred opening. The arch occupies the upper part."""
    m = w.model
    if trim:
        pointed(w, s, z, width+.9, height+.6, trim, out)
        out += .06
    rise = min(width*.78, height*.7)
    n = 5 if m.detail else 1
    side = [(width*(cos(j/n*pi/3)-.5), z+height-rise+rise*sin(j/n*pi/3)/sin(pi/3)) for j in range(n+1)]
    ring = [(-width/2, z), (width/2, z)] + side + [(-u, v) for u, v in side[-2::-1]]
    mid = w.pt(s, z+height*.4, out)
    for (u, v), (p, q) in zip(ring, ring[1:]+ring[:1]):
        if hypot(u-p, v-q) > .001:
            m.tri(mid, w.pt(s+u, v, out), w.pt(s+p, q, out), tint)


def windows(m, w, s, z, width, height, n, tint=PANE, out=.07, rails=2):
    """A row of dark panes with stone fins. A few fixed rooms stay occupied."""
    w.panel(s, z, width, height, tint, out)
    for j in range(n):
        if (j*7+int(s*3)+int(z)) % 9 == 0:
            w.panel(s-width/2+width*(j+.5)/n, z+.12, width/n-.5, height*.45, window("d8bd8c"), out+.03)
    if m.detail:
        for j in range(n+1):
            w.box(s-width/2+width*j/n, z-.35, .3, .35, height+.85, STONE, out+.12)
        for j in range(1, rails):
            w.panel(s, z+height*j/rails, width, .16, STONE, out+.06)


def gridiron(m):
    white = "f4f0df"
    m.cap(INNER, .16, turf("5d8344"))
    for j in range(10):
        m.cap(rectangle(0, (j-4.5)*9.144, 48.77, 9.144), .22, turf("628b47" if j % 2 else "567d3f"))
    for s in (-1, 1):
        m.cap(rectangle(0, s*50.292, 48.77, 9.144), .22, turf("55793f"))
        m.cap(rectangle(s*24.75, 0, .8, 111.2), .27, white)
        m.cap(rectangle(0, s*55.2, 48.7, .8), .27, white)
        # Goal posts, centred on the returns at both ends.
        m.column(0, s*57.2, .2, .2, 3, "e8bd3f", 6)
        m.wire((0, s*57.2, 3.1), (0, s*55.4, 3.35), .15, "f1c83f")
        m.wire((-2.82, s*55.4, 3.35), (2.82, s*55.4, 3.35), .14, "f1c83f")
        for k in (-2.82, 2.82):
            m.wire((k, s*55.4, 3.35), (k, s*55.4, 12.4), .13, "f1c83f")
    for j in range(-10, 11):
        m.cap(rectangle(0, j*4.572, 48.7, .22 if abs(j) < 10 else .34), .29, white)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for x in (-2.82, 2.82):
                    m.cap(rectangle(x, j*.9144, .7, .13), .29, white)
    # Field wall, with dark exits across the four chamfered corners.
    for i, (a, b) in enumerate(edges(INNER)):
        m.quad((*a, .11), (*b, .11), (*b, 1.05), (*a, 1.05), SHADE if i % 2 else "7d3035")


def lower_bowl(m):
    for near, far, count, red in SECTIONS:
        rake(m, near, far, BOWL, 24, count, lambda k: CRIMSON if k in red else BENCH, aisles=count > 1)
        if m.detail:
            # Vomitories share a cross-aisle about halfway up each section.
            for k in range(0, count, 2):
                def at(t, j):
                    p = along(near[0], far[0], t), along(near[1], far[1], t)
                    size = hypot(p[1][0]-p[0][0], p[1][1]-p[0][1])
                    return along(*p, (k+.5)/count+j/size)
                z = level(BOWL, .54)
                m.quad((*at(.54, -1.3), z), (*at(.54, 1.3), z), (*at(.54, 1.3), z+2.1), (*at(.54, -1.3), z+2.1), SHADE)
                m.quad((*at(.54, -1.3), z+2.1), (*at(.54, 1.3), z+2.1), (*at(.63, 1.3), z+2.1), (*at(.63, -1.3), z+2.1), CONCRETE)
    # Exposed back wall around the open north end.
    path = [(80.3, 61), (80.3, 80.8), (52.3, 108.8), (-52.3, 108.8), (-80.3, 80.8), (-80.3, 55.5)]
    inside = [(79.5, 61), (79.5, 80.5), (52, 108), (-52, 108), (-79.5, 80.5), (-79.5, 55.5)]
    for i, (a, b, c, d) in enumerate(zip(path, path[1:], inside, inside[1:])):
        w = m.wall(a, b)
        n = w.length
        w.panel(n/2, -3, n, 22.1, RED, 0)
        w.panel(n/2, 19.1, n, .7, STONE, .12)
        m.quad((*d, 17.9), (*c, 17.9), (*c, 19.8), (*d, 19.8), STONE)
        m.quad((*a, 19.8), (*b, 19.8), (*d, 19.8), (*c, 19.8), STONE)
        w.panel(n/2, 12.3, n, .4, STONE, .07)
        if i == 2:
            for s in (9, 20.3, 31.6, 73, 84.3, 95.6):
                windows(m, w, s, 7.7, 6.6, 3.3, 4)
        elif i in (1, 3):
            for s in (10, 20, 30):
                windows(m, w, s, 7.7, 5.4, 3.3, 3)
        if m.detail:
            for j in range(1, round(n/10.4)):
                if i == 2 and abs(j*n/round(n/10.4)-n/2) < 17:
                    continue
                w.box(j*n/round(n/10.4), 17.6, .7, .5, 2.8, STONE, .2)


def clock_tower(m):
    """North entrance. The sign courses and clock panel stay unlettered."""
    y = 111.2
    m.box(0, 108.1, 0, 32, 2, 23, RED, bottom=False, top=STONE)
    m.box(0, 108.2, -3, 19.6, 5.6, 33.8, RED, bottom=False, top="aaa297")
    m.box(0, 108.2, 30.8, 19.9, 5.9, 1.25, STONE)
    for x in (-7.2, 7.2):
        m.box(x, 108.35, -3, 2.7, 6.3, 34.6, RED, bottom=False, top=False)
        m.box(x, 108.35, 31.6, 3, 6.6, 2.1, STONE)
        m.box(x, 108.35, 14.9, 3.4, 7, 2.3, STONE)
        m.box(x, 108.35, 2, 3.4, 7, 3.7, STONE)
    w = m.wall((9.8, y), (-9.8, y))
    s = 9.8
    w.panel(s, 14.6, 11.3, 1.9, STONE, .09)
    w.panel(s, 11.4, 11.3, 3.2, STONE, .07)
    pointed(w, s, 3.3, 10.2, 10.1, PANE, .12)
    for j in (-1, 0, 1):
        w.box(s+j*2.55, 3.3, .42, .3, 9.4-abs(j)*1.1, STONE, .2)
    w.panel(s, 6.1, 10.2, .7, STONE, .27)
    for j in (-1, 0, 1):
        w.panel(s+j*2.7, 17.7, .35, 2.4, STONE, .08)
    w.panel(s, 20.7, 11.3, 8.8, STONE, .1)
    w.panel(s, 28.9, 11.3, 1.2, STONE, .1)
    dark = "44423f"
    def hand(angle, length, r):
        m.beam(w.pt(s-.6*sin(angle), 25-.6*cos(angle), .3), w.pt(s+length*sin(angle), 25+length*cos(angle), .3), r, dark, 4)
    hand(5.27, 2, .15)
    hand(.94, 3.1, .11)
    if m.detail:
        for j in range(12):
            a = j*pi/6
            m.beam(w.pt(s+3.1*sin(a), 25+3.1*cos(a), .2), w.pt(s+3.75*sin(a), 25+3.75*cos(a), .2), .08, dark, 4)


def gates(m):
    """Low perimeter wall north of the bowl, measured to 6.8 m."""
    outer = [(92, 61), (92, 70.5), (104.7, 70.5), (104.7, 78.5), (68.5, 114.7), (15.5, 114.7), (15.5, 118.7),
             (-14.5, 118.7), (-14.5, 114.7), (-68, 114.7), (-91.5, 91), (-91.5, 55.5)]
    inner = [(-80.3, 55.5), (-80.3, 80.8), (-52.3, 108.8), (52.3, 108.8), (80.3, 80.8), (80.3, 61)]
    with m.drape():
        m.cap(outer+inner, .14, pavers("c4b29c"))
    for i, (a, b) in enumerate(zip(outer, outer[1:])):
        w = m.wall(a, b)
        n = w.length
        k = max(1, round(n/(6.2 if m.detail else 40)))
        if i == 6:
            continue
        w.box(n/2, .5, n, .34, 5.95, "4a4341", top=STONE)
        if m.detail:
            w.box(n/2, 5.95, n, .55, .53, STONE)
        for j in range(k+1):
            w.box(n*j/k, -1, 1.15, 1.15, 7.8, RED, top=STONE)


def west_stand(m):
    lo, hi = -63, 55.5
    rake(m, [(-68.8, lo), (-68.8, hi)], [(-103, lo), (-103, hi)], [(0, 21.3), (1, 41.3)], 22, 8, lambda k: CRIMSON)
    slab(m, -68.8, -103, 21.3, 41.3, lo, hi, 2, display("7b2d36"))
    m.box(-103.4, -3.75, 38.4, .8, 118.5, 3.8, CONCRETE)
    # Concourse block and exposed concrete frame behind the 1975 upper deck.
    m.box(-93.6, -3.75, -3, 26.8, 118.5, 19.8, SHADE, bottom=False, top="aaa294")
    # Close the rear walkway between the lower bowl and concourse block.
    m.box(-79.85, -3.75, 10, .8, 118.5, 9, CONCRETE, bottom=False)
    w = m.wall((-107, hi), (-107, lo))
    for j in range(13):
        w.box(118.5*j/12, -3, 1.5, 1.6, 23.7, RED)
    for z in (3.2, 9.4, 15.7):
        w.box(59.25, z, 118.5, .9, 1.5, STONE if z > 10 else RED)
    for side in (((-80.2, hi), (-107, hi)), ((-107, lo), (-80.2, lo))):
        w = m.wall(*side)
        for s in (.8, 13.4, 26):
            w.box(s, -3, 1.6, .8, 19.8, RED)
        for z in (3.2, 9.4, 15.7):
            w.box(13.4, z, 26.8, .5, 1.5, RED)
    m.box(-105.7, -6.5, 20.7, 5.2, 109, 3.8, STONE)
    m.wall((-108.3, 47), (-108.3, -60)).panel(53.5, 21.5, 107, 1.8, SHADE, .06)
    for j in range(9):
        y = lo+1.2+j*(hi-lo-2.4)/8
        m.box(-101, y, 16.8, 1.7, 1.2, 21.7, CONCRETE, top=False, bottom=False)
        if m.detail or j in (0, 8):
            m.box(-85, y, 16.8, 1.4, 1.2, 12.1, CONCRETE, top=False, bottom=False)
    # Press box over the back rows, held between two taller end walls.
    m.box(-106.1, -.65, 24.5, 6.2, 52.4, 28.1, "c8bda9", bottom=False)
    m.box(-100.9, -.65, 37.5, 4.2, 52.4, 15.1, STONE, top="b6b1a6", bottom=False)
    w = m.wall((-98.8, -26.8), (-98.8, 25.5))
    n = w.length
    for z, h, tint in ((40.1, 2, curtain("7995a0")), (43.4, 1.4, PANE), (46.1, 2, curtain("718b96")), (49.4, 1.7, "393c3e")):
        w.panel(n/2, z, n-.8, h, tint, .09)
        if m.detail:
            w.box(n/2, z-.35, n, .7, .3, STONE, .3)
            for j in range(1, 24):
                w.panel(j*n/24, z, .13, h, STONE, .13)
    for y in (-28.7, 27.4):
        m.box(-103.5, y, 24.5, 11.8, 3.8, 31.2, STONE, bottom=False)
        m.wall((-97.6, y-1.9), (-97.6, y+1.9)).panel(1.9, 40, 3, 14.4, "7d2b34", .07)
    m.box(-107.2, -1, -3, 6.2, 7.6, 61, STONE, bottom=False, top="aaa599")
    if m.detail:
        for j in range(12):
            m.box(-99.5, -23+j*4.05, 52.6, .7, .8, .55, "55585a")


def east_stand(m):
    lo, hi = -63.5, 61
    rake(m, [(75.5, hi), (75.5, lo)], [(84.6, hi), (84.6, lo)], [(0, 22.7), (1, 26.3)], 7, 9, lambda k: DEEP)
    slab(m, 75.5, 84.6, 22.7, 26.3, lo, hi, 1.8, display("7b2d36"))
    rake(m, [(85, hi), (85, lo)], [(108, hi), (108, lo)], [(0, 34.6), (1, 50.5)], 18, 9, lambda k: DEEP)
    slab(m, 85, 108, 34.6, 50.5, lo, hi, 1.8, display("7b2d36"))
    m.box(108.5, -1.25, 48, 1, 124.5, 3.4, STONE)
    # Main brick volume, with the club lounge between the two upper tiers.
    m.box(94.5, -1.25, -3, 30, 124.5, 23.9, RED, bottom=False, top="aaa294")
    m.box(99, -1.25, 20.9, 21, 124.5, 13.6, RED, bottom=False, top="aaa294")
    m.box(86.9, -1.25, 24.4, 3.2, 122, 8.8, curtain("5c7f87"), bottom=False, top=CONCRETE)
    if m.detail:
        w = m.wall((85.3, hi-1), (85.3, lo+1))
        for j in range(28):
            w.panel(w.length*j/27, 26.3, .18, 6.6, STONE, .05)
    m.box(109, -1.25, 34.5, 1, 124.5, 1.9, STONE)
    for j in range(9):
        y = lo+3+j*(hi-lo-6)/8
        # Buttress heads carry a plain crimson pennant along the skyline.
        m.box(106.3, y, 34.5, 1.5, 1, 13.6, CONCRETE, top=False, bottom=False)
        m.box(109.1, y, 46.6, .9, 1, 6, STONE)
        m.column(109.1, y, 52.6, .11, 5.4, "e4e0d5", 5, .07)
        m.quad((109.1, y, 56.3), (109.1, y+2.4, 56.1), (109.1, y+2.4, 57.5), (109.1, y, 57.8), "a43440")
        m.quad((109.1, y, 57.8), (109.1, y+2.4, 57.5), (109.1, y+2.4, 56.1), (109.1, y, 56.3), "a43440")
    # End elevations: broad piers around open concourses.
    for a, b in (((109.5, hi), (79.5, hi)), ((79.5, lo), (109.5, lo))):
        w = m.wall(a, b)
        north = a[1] > 0
        for s in (9, 20):
            u = s if north else 30-s
            w.panel(u, 3.8, 6.4, 5.4, SHADE, .07)
            w.panel(u, 11.4, 6.4, 4, SHADE, .07)
            w.panel(u, 17.2, 6.4, 2.1, PANE, .07)
        u = 11 if north else 19
        w.panel(u, 24.2, 12, 3.1, "5b4c48", .07)
        for z in (10.1, 16.2, 21.6):
            w.panel(15, z, 30, .42, STONE, .1)
        w.panel(10 if north else 20, 29.5, 20, .42, STONE, .1)
    # Street face. Four towers bracket glazed clubs and a bowed central bay.
    for y, d, out, top in ((55.1, 5.4, 4.9, 41.6), (-56.8, 7.4, 4.9, 41.6), (21.9, 9.8, 6, 46.1), (-28, 10, 6, 46.1)):
        m.box(109.4+out/2, y, -3, out, d, top-1, RED, bottom=False, top=False)
        m.box(109.4+out/2, y, top-5, out+.35, d+.35, 5, STONE)
        w = m.wall((109.4+out, y-d/2), (109.4+out, y+d/2))
        w.panel(d/2, 1, d, 5.2, STONE, .09)
        for s in (.18, .82) if d > 6 else (.5,):
            w.panel(d*s, 6.2, .5, top-11.2, STONE, .1)
        for z in (12.5, 19, 25.5):
            w.panel(d/2, z, d, .4, STONE, .13)
    for a, b in ((-53.1, -33), (26.8, 52.4)):
        w = m.wall((109.5, a), (109.5, b))
        n = w.length
        m.box(111.9, (a+b)/2, -3, 4.8, n, 10.8, RED, bottom=False, top=STONE)
        p = m.wall((114.3, a), (114.3, b))
        k = round(n/5)
        for j in range(k):
            pointed(p, (j+.5)*n/k, 3.2, 2.9, 3.6, SHADE, .08)
            w.panel((j+.5)*n/k, 9.2, n/k-1.4, 4.7, SHADE, .07)
            w.panel((j+.5)*n/k, 16, n/k-1.4, 3.9, SHADE, .07)
        w.box(n/2, 14.3, n, 1.6, .8, STONE, .8)
        w.box(n/2, 21.6, n, 2.2, .8, STONE, 1.1)
        w.box(n/2, 26.9, n, 3, 8.2, STONE, 1.5)
        f = m.wall((112.5, a), (112.5, b))
        windows(m, f, n/2, 28.1, n-.6, 5.9, 12, rails=2)
    bow = [(115.1+1.9*(1-((y+3)/20)**2), y) for y in (-23+40*j/7 for j in range(8))]
    m.prism([(109, -23)]+bow+[(109, 17)], -3, 35.4, RED, "aaa294")
    for j, (a, b) in enumerate(zip(bow, bow[1:])):
        w = m.wall(a, b)
        n = w.length
        w.panel(n/2, 35.4, n, 2, RED, 0)
        w.panel(n/2, 37.4, n, 4.5, STONE, 0)
        q = m.wall((b[0]-.8, b[1]), (a[0]-.8, a[1]))
        q.panel(q.length/2, 35.4, q.length, 6.5, STONE, 0)
        m.quad((a[0]-.8, a[1], 41.9), (*a, 41.9), (*b, 41.9), (b[0]-.8, b[1], 41.9), STONE)
        pointed(w, n/2, 3.2, 3.2, 4.2, SHADE, .08)
        w.panel(n/2, 8.1, n, .8, STONE, .08)
        for f in range(5):
            z = 9.7+f*5.5
            w.panel(n/2, z, n-1.7, 4.5, PANE, .08)
            if (j*3+f*5) % 8 == 1:
                w.panel(n/2-.9, z+.3, 1.6, 2, window("d5b988"), .12)
            if m.detail:
                w.panel(n/2, z, .22, 4.5, STONE, .13)
                w.panel(n/2, z+2.6, n-1.7, .16, STONE, .13)
                w.panel(n/2, z-.8, n-1.4, .45, STONE, .13)
        w.box(0, 8.9, .85, .8, 28.4, RED, .15)
        if j == 6:
            w.box(n, 8.9, .85, .8, 28.4, RED, .15)


def south_ring(m):
    """The 2016 bowl end: one faceted roof over open brick concourses."""
    a = [(-80, -63), (-72, -67), (-72, -78), (-48, -102.3), (48, -102.3), (71, -78), (71, -67), (79, -63.5)]
    b = [(-93.8, -63), (-93.8, -75), (-93.8, -88), (-58, -124), (58, -124), (93.6, -88), (93.6, -75), (93.6, -63.5)]
    wall = [(-91.8, -63), (-91.8, -75), (-91.8, -87.2), (-57.2, -122), (57.2, -122), (91.6, -87.2), (91.6, -75), (91.6, -63.5)]
    back = [(-79.8, -63), (-79.8, -70), (-79.8, -78.1), (-50.6, -107.3), (50.6, -107.3), (79.8, -78.1), (79.8, -70), (79.8, -63.5)]
    suite = curtain("667c84")
    for i in range(7):
        p, q, r, s = a[i], a[i+1], b[i+1], b[i]
        m.quad((*s, 23.2), (*r, 23.2), (*q, 24.4), (*p, 24.4), ROOF)
        m.quad((*p, 23.5), (*q, 23.5), (*r, 22.3), (*s, 22.3), "8d8982")
        m.quad((*s, 22.3), (*r, 22.3), (*r, 23.2), (*s, 23.2), "4a4c50")
        m.quad((*q, 23.5), (*p, 23.5), (*p, 24.4), (*q, 24.4), "4a4c50")
        # Suites close the back of the lower bowl under the roof.
        p, q = back[i], back[i+1]
        m.quad((*q, 17.6), (*p, 17.6), (*p, 23.4), (*q, 23.4), suite)
        w = m.wall(wall[i], wall[i+1])
        n = w.length
        w.panel(n/2, -3, n, 25.6, SHADE, -2.4)
        for z, h, tint in ((6.6, 1.7, RED), (13.1, 1.7, RED), (19.4, 1, RED)):
            if not m.detail:
                w.panel(n/2, z, n, h, tint, 0)
                w.panel(n/2, z+h-.45, n, .45, STONE, .06)
                continue
            w.box(n/2, z, n, .7, h, tint, -.35, top=CONCRETE)
            w.panel(n/2, z+h-.45, n, .45, STONE, .06)
            m.quad((*w.xy(0, -.7), z), (*w.xy(0, -2.4), z), (*w.xy(n, -2.4), z), (*w.xy(n, -.7), z), "77716a")
        k = max(1, round(n/8.4))
        for j in range(k+1):
            if j == k and i < 6 and i not in (2, 3, 4):
                continue
            if m.detail:
                w.box(n*j/k, -3, 1.25, 1.3, 25.3, RED, -.2)
                w.panel(n*j/k, .5, 1.3, 3.6, STONE, .5)
            else:
                w.panel(n*j/k, -3, 1.25, 25.3, RED, .45)
        for j in range(k):
            u = n*(j+.5)/k
            w.panel(u, -2, n/k, 5.6, RED, -.3)
            if m.detail:
                w.panel(u, 3.6, n/k-2.2, 2.6, PANE, -.2)
                w.panel(u, 15.4, n/k, .12, STEEL, -.1)


def video_board(m):
    x0, x1, y0, y1 = -31, 30.8, -117.8, -111.8
    ring = [(x0+1.2, y0), (x1-1.2, y0), (x1, y0+2.4), (x1, y1), (x0, y1), (x0, y0+2.4)]
    m.prism(ring, 23, 42.2, STONE, "bdb6a8")
    m.box(-.1, -114.8, 42.2, 48, 5.4, 2.7, STONE, bottom=False)
    m.box(-.1, -114.8, 44.9, 16.7, 4.6, 1.2, STONE, bottom=False)
    w = m.wall((x1, y1), (x0, y1))
    w.panel(30.9, 26.4, 60, 15.2, "2f3032", .06)
    w.panel(30.9, 27, 58.6, 14, display("55303a"), .14)
    s = m.wall((x0, y0), (x1, y0))
    for u in (13.9, 30.9, 47.9):
        s.panel(u, 26.2, 14.8, 11.6, "4c4f52", .08)
        if m.detail:
            for j in (-1, 0, 1):
                s.panel(u+j*3.7, 26.2, .2, 11.6, STEEL, .12)
            s.panel(u, 31.8, 14.8, .2, STEEL, .12)
    for u in (5.4, 22.4, 39.4, 56.4):
        s.box(u, 23.5, 1.7, .8, 15, RED, .3, top=STONE)
    for u in (5.4, 22.4, 39.4, 56.4):
        s.box(u, 38.5, 1.3, .6, 7.8 if 20 < u < 40 else 5.6, STONE, .25)
    for x in (-4, 0, 4):
        m.column(x, -114.8, 46.1, .1, 6.6, "e4e0d5", 5, .06)


def south_building(m):
    """Athletic offices and south entrance. All sign fields remain blank."""
    face = -155.5
    m.box(-.25, -140.25, -3, 67.5, 30.5, 21.1, RED, bottom=False, top="b9b3a8")
    m.box(-25.2, -137, 18.1, 17.5, 24, 3.7, RED, bottom=False, top="c9c5bb")
    m.box(24.8, -137, 18.1, 17.5, 24, 3.7, RED, bottom=False, top="c9c5bb")
    m.box(-.7, -133.5, 18.1, 31, 16, 4, STONE, bottom=False, top=glass("8794a0"))
    if m.detail:
        for j in range(1, 6):
            m.box(-16.2+31*j/6, -133.5, 22.1, .3, 16, .16, STEEL, bottom=False)
        for j in (-1, 0, 1):
            m.box(-.7, -133.5+j*4, 22.1, 31, .3, .12, STEEL, bottom=False)
    for s in (-1, 1):
        m.box(s*38.3, -133.5, -3, 8.5, 17, 7.7, RED, bottom=False, top=STONE)
        x = s*37.5
        m.box(x, -149.8, -3, 10.4, 14.4, 26.7, RED, bottom=False, top="c9c5bb")
        m.box(x, -149.8, 19.7, 10.75, 14.75, 4, STONE, top="c9c5bb")
        for u in (-1, 1):
            for v in (-1, 1):
                m.box(x+u*4, -149.8+v*6, 23.7, 2.6, 2.6, 2.1, STONE, bottom=False)
        out = m.wall((x+5.2, -157), (x+5.2, -142.6)) if s > 0 else m.wall((x-5.2, -142.6), (x-5.2, -157))
        front = m.wall((x-5.2, -157), (x+5.2, -157))
        for w in (front, out):
            n = w.length
            w.panel(n/2, .5, n, 3.3, STONE, .07)
            w.panel(n/2, 13.6, n, 1, STONE, .07)
            pointed(w, n/2, 1.5, n*.5, 17, STONE, .1)
            if m.detail:
                for u in (-1, 1):
                    w.panel(n/2+u*n*.085, 3.8, .12, 11, "a89c87", .14)
    # Three arched bays on either side of a stone oriel.
    w = m.wall((-32.3, face), (32.3, face))
    n = w.length
    w.panel(n/2, .5, n, 3, STONE, .06)
    w.panel(n/2, 9.6, n, .9, STONE, .07)
    w.panel(n/2, 16.6, n, 1.5, STONE, .1)
    for j in range(3):
        for u in (4+j*6.7, n-4-j*6.7):
            pointed(w, u, 1.2, 4, 7.6, PANE, .1, STONE)
            windows(m, w, u, 11.2, 4.9, 2.7, 5)
            if j:
                v = u-3.35 if u < n/2 else u+3.35
                w.box(v, -1, .8, .8, 20.3, RED, .3, top=STONE)
    m.box(-.25, -156.9, -3, 23, 3, 21.4, RED, bottom=False, top=STONE)
    for x in (-9.6, 9.1):
        m.box(x, -157, -3, 4.2, 3.9, 23, RED, bottom=False, top=False)
        m.box(x, -157, 19.6, 4.5, 4.2, 2.6, STONE)
        m.box(x, -157, 8.8, 4.4, 4.1, 1, STONE)
    w = m.wall((-7.5, -158.4), (7, -158.4))
    n = w.length
    w.panel(n/2, .5, n, 2.2, STONE, .05)
    pointed(w, n/2, 1.2, 8, 7.1, PANE, .1, STONE)
    for j in (-1, 1):
        w.panel(n/2+j*1.6, 1.2, .3, 5.4, STONE, .22)
    w.box(n/2, 9.4, 8.6, 1.4, .8, STONE, .5)
    w.box(n/2, 10.2, 9.5, 1.8, 11.6, STONE, .7)
    for j in range(7):
        pointed(w, n/2+(j-3)*1.25, 11.6, .82, 5.8, window("c9ad7b") if j in (2, 5) else PANE, 1.68)
        if m.detail:
            w.box(n/2+(j-3)*1.25, 21.8, .4, .5, 1, STONE, 1.3)
            pointed(w, n/2+(j-3)*1.25, 18.9, .75, 2, SHADE, 1.68)


def masts(m):
    for x, y, top in ((-72.2, 104.5, 61.5), (72.8, 101.3, 61.6), (-80.2, -110, 61), (83.6, -115.5, 59.8)):
        m.column(x, y, -1, .72, top-1, STEEL, 8 if m.detail else 4, .34)
        r = hypot(x, y)
        u, v = y/r, -x/r
        w = m.wall((x+3.5*u, y+3.5*v), (x-3.5*u, y-3.5*v))
        if (-x*w.sn+y*w.cs) < 0:
            w = m.wall((x-3.5*u, y-3.5*v), (x+3.5*u, y+3.5*v))
        if not m.detail:
            w.box(3.5, top-8.6, 7, .4, 8.6, "646a6e", .55)
        for j in range(6):
            z = top-8.6+j*1.53
            if m.detail:
                w.box(3.5, z, 7, .4, .95, "646a6e", .55)
            w.panel(3.5, z+.16, 6.6, .62, lit("fff3d4"), .8)
            if m.detail:
                for k in range(1, 7):
                    w.panel(k, z, .22, .95, "646a6e", .84)
        m.light(x*.97, y*.97, top-4, 13, "fff0cf")
    for x in (-20, 20):
        for y in (-42, -14, 14, 42):
            m.light(x, y, 5, 30, "fff1d2")


def build(m):
    gridiron(m)
    lower_bowl(m)
    gates(m)
    clock_tower(m)
    west_stand(m)
    east_stand(m)
    south_ring(m)
    video_board(m)
    south_building(m)
    masts(m)
