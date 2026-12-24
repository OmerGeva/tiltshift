"""Speedway pagoda, front straight and its grandstands · Speedway, Indiana.

Local +X points to the infield and +Y up the straight toward Turn 4. The
whole frame turns 0.68 degrees to match the surveyed axis. Heights are
relative to the pavement beside the tower.
"""
from math import sin
from art import (
    circle, curtain, display, floodlit, glass, lit, metal, pavement,
    pavers, rectangle, seats, silvered, standing_seam, turf, warm, washed,
)

PLACE = {
    'name': 'Indianapolis Motor Speedway Pagoda',
    'at': [-86.23815295, 39.79318068],
    'angle': .68,
    'group': 'attraction',
    'order': 1,
    'view': [-24, 0, 13, 17.95, 55, 44],
    'detail': 390,
    'replace': [],
    'anchor': [0, -2.65, 62],
    'area': [(-24, -33), (14, -33), (14, 32), (-24, 32)],
}

MID = -2.65                                  # tower, yard of bricks, flag stand
STEEL = metal("62676a")
CONCRETE = "bdb9ad"
ASPHALT = pavement("595d63")
ALUMINUM = seats("b9bec0")

# Survey stations, south to north.
GROUND = [(-404, -1.35), (-320, -1.1), (-282, -.8), (-242, -.65), (-122, -.45),
          (-2, 0), (118, .3), (238, .62), (318, .85), (430, 1.1)]
LEAN = [(-402, 28.8), (-390, 26.5), (-370, 20.9), (-350, 15.6), (-330, 10.8),
        (-310, 7.3), (-290, 4), (-270, 3), (-230, 2.1), (-190, 1.6), (-150, .6), (-120, 0)]
WALL = [(-404, -49.6), (-390, -55), (-370, -61), (-350, -64), (-330, -66),
        (-310, -67.4), (-290, -67.9), (430, -68.2)]
INNER = [(-404, -31), (-390, -36.5), (-370, -43), (-350, -46.4), (-330, -49),
         (-310, -51), (-290, -52), (-270, -52.4), (430, -52.4)]
CANOPY = [(-402, 23.9), (-300, 23.5), (-205, 23.35), (-25, 23.7), (247, 24.55)]
TRACK_RISE = [(-404, .4), (-350, .3), (-290, 0), (28, 0), (46, .1), (64, .3), (82, .4), (100, .2), (118, 0)]
PIT_RISE = [(-404, .1), (-290, 0), (28, .1), (46, .6), (64, .85), (82, 1.1), (100, .7), (118, .2), (136, 0)]
BEND = [-402, -390, -370, -350, -330, -310, -290, -270, -230, -190, -150, -120]


def at(table, v):
    """Straight interpolation between surveyed stations."""
    if v <= table[0][0]:
        return table[0][1]
    for (a, p), (b, q) in zip(table, table[1:]):
        if v <= b:
            return p+(q-p)*(v-a)/(b-a)
    return table[-1][1]


def ground(v): return at(GROUND, v)
def lean(v): return at(LEAN, v)


def ribbon(m, stops, left, right, tint):
    """A strip facing up, or away from the track edge when it is upright."""
    for a, b in zip(stops, stops[1:]):
        (p, h), (q, i), (r, j), (s, k) = left(a), right(a), right(b), left(b)
        m.quad((q, a, i), (r, b, j), (s, b, k), (p, a, h), tint)


def slab(m, stops, left, right, thick, top, under, edge):
    """A long roof or deck with visible soffit, edges and closed ends."""
    def low(f):
        return lambda v: (f(v)[0], f(v)[1]-thick)
    ribbon(m, stops, left, right, top)
    ribbon(m, stops, low(right), low(left), under)
    ribbon(m, stops, right, low(right), edge)
    ribbon(m, stops, low(left), left, edge)
    for v, turn in ((stops[0], 1), (stops[-1], -1)):
        p, q = left(v), right(v)
        ring = [(p[0], v, p[1]-thick), (q[0], v, q[1]-thick), (q[0], v, q[1]), (p[0], v, p[1])]
        m.quad(*ring[::turn], edge)


def terrace(m, stops, front, back, rows, tint):
    """Stepped seating. Front and back give (offset, height) at a station."""
    n = rows if m.detail else 1
    def edge(t, up=0):
        def point(v):
            (a, h), (b, k) = front(v), back(v)
            return a+(b-a)*t, h+(k-h)*min(1, t+up)
        return point
    west = front(stops[0])[0] > back(stops[0])[0]
    def lay(p, q, paint):
        ribbon(m, stops, *((q, p) if west else (p, q)), paint)
    for i in range(n):
        color = tint(i/n) if callable(tint) else tint
        if m.detail:
            lay(edge(i/n), edge(i/n, 1/n), color)
            lay(edge(i/n, 1/n), edge((i+1)/n), color)
        else:
            lay(edge(i/n), edge((i+1)/n), color)


def aisles(m, places, front, back, rows, width=1.1, tint="a19f98"):
    if not m.detail:
        return
    for v in places:
        (a, h), (b, k) = front(v), back(v)
        rise = (k-h)/rows+.05
        ring = [(a, v-width/2, h+rise), (b, v-width/2, k+rise),
                (b, v+width/2, k+rise), (a, v+width/2, h+rise)]
        m.quad(*(ring if b > a else ring[::-1]), tint)


def cheek(m, v, points, tint, north):
    """Close the end of a stand. Points run counterclockwise seen from the south."""
    ring = points if not north else points[::-1]
    a = ring[0]
    for b, c in zip(ring[1:], ring[2:]):
        m.tri(*[(p, v, h) for p, h in (a, b, c)], tint)


def wall(m, stops, line, h, tint, thick=.5, base=-.7, bump=None):
    """A concrete barrier, lifted where the coarse map terrain swells."""
    top = lambda v: ground(v)+h+at(bump or TRACK_RISE, v)
    slab(m, stops, lambda v: (line(v)-thick/2, top(v)),
         lambda v: (line(v)+thick/2, top(v)), h-base, tint, tint, tint)


def span(a, b, step):
    n = max(1, round((b-a)/step))
    return [a+(b-a)*i/n for i in range(n+1)]


def paint_line(m, x, v, w, d, tint, lift=.2):
    m.cap(rectangle(x, v, w, d), lift, tint)


def racing_surface(m):
    run = [-404, -390, -370, -350, -330, -310, -290, 430]
    straight = [-290, 430]
    def line(table, off=0, z=.13):
        return lambda v: (at(table, v)+off, z)
    def lane(a, b, tint, stops=straight, z=.13):
        ribbon(m, stops, lambda v: (a, z), lambda v: (b, z), tint)
    white = "eeece2"
    # The map terrain is coarser than the survey, so paving drapes over it.
    with m.drape():
        ribbon(m, run, line(WALL), line(INNER), ASPHALT)
        ribbon(m, run, lambda v: (-75.7+lean(v)*.98, .1), line(WALL, 0, .1), turf("6c8656"))
        ribbon(m, run[:-1], line(INNER), line(INNER, 13.4), pavement("666a6e"))
        lane(-52.4, -50.9, pavers("aaa99d"))
        lane(-50.9, -44.1, pavement("62666b"))
        lane(-44.1, -38.8, "bfbbad")
        lane(-38.8, -28.5, "aaa79d")
        lane(-28.5, -17, "aaa79d", [-330, 43])
        lane(-28.5, -20, "aaa79d", [43, 142])
        ribbon(m, [-330, -310, -290], line(INNER, 13.4), lambda v: (-28.5, .13), "aaa79d")
        # Concourse beneath the street-side stands.
        ribbon(m, BEND+[247], lambda v: (-111+lean(v), .1), lambda v: (-75.7+lean(v)*.98, .1), "aca99e")
        lane(-109, -85, "aca99e", [258, 428], .1)
        # Tower plaza and the service walk behind the terrace.
        lane(-17, 27, pavers("c3bfb2"), [-34, 42])
        lane(-17, 5.5, "b3b0a5", [-330, -34])
        # The surviving strip of bricks at the line, with its white edge.
        for a, b in ((-67.8, -52.75), (-50.7, -39)):
            paint_line(m, (a+b)/2, MID, b-a, .92, pavers("a4543f"))
            paint_line(m, (a+b)/2, MID+.72, b-a, .34, white)
        # A brick walk runs east through the plaza on the same line.
        paint_line(m, 19.5, MID, 15, 1.8, pavers("a4543f"))
        if m.detail:
            for i in range(46):
                v = -282+i*15.4
                paint_line(m, -47.5, v, .22, 4.2, white)
                paint_line(m, -41.4, v+5, 4.8, .16, white)
    rise = [-290, 28, 46, 64, 82, 100, 118, 430]
    wall(m, run[:-1]+rise[1:], lambda v: at(WALL, v), 1.05, white, .55)
    wall(m, rise, lambda v: -52.45, .95, white, .42)
    wall(m, rise, lambda v: -50.95, .55, white, .36)
    wall(m, rise[:-1]+[420], lambda v: -38.8, .7, white, .36, bump=PIT_RISE)
    if m.detail:
        # Debris fence, leaning over the track.
        old = None
        for v in [-402, -390, -378, -366, -354, -342, -330]+span(-318, 426, 18.6):
            x, g = at(WALL, v)-.3, ground(v)
            post = [(x, v, g+.9), (x, v, g+4.7), (x+1.2, v, g+6)]
            m.beam(post[0], post[1], .085, STEEL, 3)
            m.beam(post[1], post[2], .07, STEEL, 3)
            if old:
                for p, q in zip(old[1:], post[1:]):
                    m.wire(p, q, .035, "7d8486")
            old = post


def paddock(m):
    """The long, double-deck stand across from the tower."""
    run = BEND+[-25, 110, 247]
    def off(x, z): return lambda v: (x+lean(v), ground(v)+z)
    def top(x, z): return lambda v: (x+lean(v), at(CANOPY, v)+z)
    # A single opaque canopy, with glazed bays behind it.
    slab(m, run, top(-102.4, -1.13), top(-87.25, 0), .42, standing_seam("aebbc2"), "8d979b", metal("d4d8d8"))
    slab(m, run, top(-109.5, -1.62), top(-102.55, -1.42), .22, glass("84979f"), "718591", STEEL)
    lower = off(-79.4, 1.45), off(-101, 6.3)
    upper = off(-87.3, 12), off(-101.6, 18.1)
    terrace(m, run, *lower, 26, ALUMINUM)
    terrace(m, run, *upper, 14, seats("8fa0ab"))
    bays = [v for v in span(-392, 240, 15.05)]
    aisles(m, bays, *lower, 26)
    aisles(m, bays, *upper, 14)
    # Front walk, upper lip and the underside of the upper deck.
    ribbon(m, run, off(-79.4, 1.45), off(-75.8, 1.4), CONCRETE)
    ribbon(m, run, off(-75.8, 1.4), off(-75.8, -.5), CONCRETE)
    slab(m, run, off(-87.3, 12.05), off(-85.95, 12.05), .75, CONCRETE, "7b7f80", metal("ced1ce"))
    ribbon(m, run, off(-87.3, 11.3), off(-101.6, 16.7), "717677")
    # Two rear concourses and a glazed suite line.
    slab(m, run, off(-109.5, 13.1), off(-101.6, 14.2), .4, CONCRETE, "737777", metal("a9adab"))
    ribbon(m, run, off(-101.6, 18.1), off(-101.6, 14.2), glass("40565e"))
    ribbon(m, run, off(-101.2, 6.3), off(-101.2, -.6), "8d8d86")
    ribbon(m, run, off(-102.1, 14.2), off(-102.1, 20), glass("51666d"))
    for v, north in ((run[0], False), (run[-1], True)):
        x, g = lean(v), ground(v)
        cheek(m, v, [(x-101, g-.6), (x-75.8, g-.6), (x-75.8, g+1.4), (x-79.4, g+1.45), (x-101, g+6.3)], CONCRETE, north)
        cheek(m, v, [(x-101.6, g+16.7), (x-87.3, g+11.3), (x-87.3, g+12), (x-101.6, g+18.1)], CONCRETE, north)
    # Steel frame. The exposed back is part of its silhouette from the street.
    for i, v in enumerate(span(-398, 243, 14.9 if m.detail else 45)):
        x, g, roof = lean(v), ground(v), at(CANOPY, v)
        m.box(x-109.1, v, g-.6, .5, .5, roof-1.8-g+.6, STEEL, top=False, bottom=False)
        m.box(x-101.8, v, g-.6, .55, .55, roof-1.7-g+.6, STEEL, top=False, bottom=False)
        if m.detail:
            m.beam((x-101.8, v, roof-5.2), (x-93, v, roof-1.05), .2, STEEL, 4)
            m.beam((x-109.1, v, g+7), (x-101.8, v, g+13.1), .16, STEEL, 4)
            m.box(x-91.5, v, g-.2, .5, .5, 13, STEEL, top=False, bottom=False)
    # Projecting stair and lift towers behind the canopy.
    for v in (-380, -323, -234, -143, 16, 66):
        x, g = lean(v), ground(v)
        m.box(x-113.7, v, g-.6, 8.4, 7.2, 24.2, "b8b6ac", top="c9c7be", bottom=False)
        m.box(x-113.7, v, g+23.6, 9.4, 8, .7, "cfcec6")
        if m.detail:
            for k in range(5):
                m.box(x-117.95, v, g+2.7+k*4.1, .12, 4.2, 1.7, warm("a78a5b") if (k+v)%3 == 0 else glass("46555a"), bottom=False)
    # Street gates pass below the lower deck.
    gates = m.wall((-101.25, 240), (-101.25, -115))
    for i in range(12):
        gates.panel(14+i*29.7, -.3, 7, 3.7, warm("8f7850") if i%4 == 1 else "3b4244", .1)
    if m.detail:
        for v in span(-385, 235, 31):
            m.box(lean(v)-96.5, v, at(CANOPY, v)-1.6, .5, 2.6, .18, lit("ffe2ac"))
    for v in span(-370, 230, 60):
        m.light(lean(v)-84, v, ground(v)+5, 14, "ffd9a0")


def north_stand(m):
    """The separate, flat-roofed upper stand beyond the cross street."""
    a, b = 258.5, 428
    run = [a, 318, b]
    def off(x, z): return lambda v: (x, ground(v)+z)
    slab(m, run, off(-107.4, 18.55), off(-94.3, 18.85), .5, "e9e7df", "9a9c98", metal("d5d5cd"))
    lower, upper = (off(-85.7, 1.4), off(-102, 6.1)), (off(-87.2, 12), off(-93.7, 15.25))
    terrace(m, run, *lower, 18, ALUMINUM)
    terrace(m, run, *upper, 9, seats("8e979a"))
    aisles(m, span(266, 421, 9.7), *upper, 9, .9, "cfc9ae")
    slab(m, run, off(-87.2, 12.05), off(-86.5, 12.05), .7, CONCRETE, "7b7f80", metal("ced1ce"))
    ribbon(m, run, off(-87.2, 11.35), off(-93.7, 14.55), "717677")
    slab(m, run, off(-109.4, 15.25), off(-93.7, 15.25), .6, CONCRETE, "737777", metal("a9adab"))
    ribbon(m, run, off(-106.8, 15.25), off(-106.8, 18.1), glass("536970"))
    ribbon(m, run, off(-85.7, 1.4), off(-85.7, -.6), CONCRETE)
    for v, north in ((a, False), (b, True)):
        g = ground(v)
        cheek(m, v, [(-102, g-.6), (-85.7, g-.6), (-85.7, g+1.4), (-102, g+6.1)], CONCRETE, north)
        cheek(m, v, [(-93.7, g+14.65), (-87.2, g+11.35), (-87.2, g+12), (-93.7, g+15.25)], CONCRETE, north)
    for v in span(a+.5, b-.5, 13 if m.detail else 42):
        g = ground(v)
        for x, h in ((-106.9, 18.1), (-94.6, 18.4)):
            m.box(x, v, g-.6, .5, .5, h+.6, STEEL, top=False, bottom=False)
    for v in (270, 281, 335, 384):
        g = ground(v)
        m.box(-111, v, g-.6, 3.4, 3.2, 20.5, "bfbcb2", top="cfccc2", bottom=False)
    if m.detail:
        for v in span(268, 420, 25.3):
            m.box(-103.8, v, ground(v)+18.6, 1.5, 1.5, .65, "aeb0aa", bottom=False)


def terrace_north(m):
    """Lower bowl, checked club seats and dark-roofed suites on the pit side."""
    a, b = 43.5, 427.5
    run = [a, 143, 238, 318, b]
    def off(x, z): return lambda v: (x, ground(v)+z)
    stripe = ["5e8a83", "86a9b1", "b65b4e", "d6b85f"]
    def color(t): return ALUMINUM if t >= .2 else seats(stripe[int(t*20)])
    front, back = off(-30.2, .65), off(-3, 10.45)
    # Color starts partway along; the remaining lower rows are bare metal.
    terrace(m, [a, 143, 230], front, back, 30, ALUMINUM)
    if m.detail:
        terrace(m, [230, 318, b], front, back, 30, color)
    else:
        def cut(t): return lambda v: (-30.2+27.2*t, ground(v)+.65+9.8*t)
        for s, t, tint in ((0, .1, seats("70999a")), (.1, .2, seats("c58c57")), (.2, 1, ALUMINUM)):
            terrace(m, [230, 318, b], cut(s), cut(t), 1, tint)
    aisles(m, span(a+4, b-4, 11), front, back, 30, .95)
    # Two-storey hospitality building closest to the tower.
    g = ground(92)
    m.box(8.6, 92.8, g-.6, 25.4, 94.4, 16.2, washed("aeaca2"), top="4e5257", bottom=False)
    m.box(8.6, 92.8, g+15.6, 25.9, 94.8, .55, metal("595e61"), top="4c5156")
    face = m.wall((-4.1, 139.5), (-4.1, 46.1))
    face.panel(face.length/2, g+10.3, face.length, 4.7, curtain("4a6a72"), .08)
    if m.detail:
        for i in range(25):
            face.box(i*face.length/24, g+10.2, .22, .5, 5.2, STEEL, .18)
    rear = m.wall((21.3, 46), (21.3, 139.6))
    n = 13
    for i in range(n):
        u = (i+.5)*rear.length/n
        for k, z in enumerate((.3, 6, 11)):
            tint = "4e5354" if k == 0 else warm("9d7e55") if (i*3+k*4)%8 == 0 else glass("4d626a")
            rear.panel(u, g+z, 4.4, 3.2 if k == 0 else 2.6, tint, .06)
    for i in range(6):
        m.box(10.5, 56+i*14.5, g+16.1, 3, 5, 1.2, "8f9494", bottom=False)
    m.box(17, 53, g+16.1, 5.5, 8, 5, "85898a", bottom=False)
    # Club deck and suites, broken where the stairs come through.
    gaps = [188.5, 232.8, 278, 322.6, 368.4]
    starts, ends = [147]+[v+1.25 for v in gaps], [v-1.25 for v in gaps]+[427]
    for s, t in zip(starts, ends):
        stops = [s, t]
        slab(m, stops, off(-.4, 21.3), off(21.4, 20.75), .55, "50545a", "777c7c", metal("b7bbb8"))
        lo, hi = off(-8.4, 14.55), off(-1.9, 17.3)
        if m.detail:
            count = max(2, round((t-s)/3.9))
            for i in range(count):
                p, q = s+(t-s)*i/count, s+(t-s)*(i+1)/count
                terrace(m, [p, q], lo, hi, 6, lambda k, i=i: seats("50565a" if (int(k*3)+i)%2 else "a3a9a9"))
        else:
            terrace(m, stops, lo, hi, 1, seats("797f81"))
        ribbon(m, stops, off(-8.4, 13.7), lo, metal("d3d4ce"))
        ribbon(m, stops, off(0, 13.7), off(-8.4, 13.7), "777a78")
        # Dark, partly occupied club behind the seats.
        ribbon(m, stops, off(-1.9, 17.3), off(.2, 17.3), CONCRETE)
        ribbon(m, stops, off(.2, 20.75), off(.2, 17.3), glass("456069"))
        ribbon(m, stops, off(-3, 13.7), off(-3, 10.45), glass("38484e"))
        mid, g = (s+t)/2, ground((s+t)/2)
        m.box(10.8, mid, g-.6, 20.6, t-s, 21.2, washed("aaa89f"), top=False, bottom=False)
        w = m.wall((21.1, s), (21.1, t))
        n = max(2, round((t-s)/(5.5 if m.detail else 22)))
        for i in range(n):
            u = (i+.5)*(t-s)/n
            if m.detail:
                w.panel(u, g+14.3, 3.4, 2.9, warm("9d7e55") if (i*5+int(s))%7 == 0 else glass("4d626a"), .06)
                w.panel(u, g+.2, 4.1, 4.4, "4e5354", .06)
                w.box(i*(t-s)/n, g-.4, .45, .7, 20.6, "8b8b84", .3)
        for i in range(max(1, round((t-s)/15))):
            v = s+(t-s)*(i+.5)/max(1, round((t-s)/15))
            if m.detail:
                m.box(14, v, g+20.9, 4, 3, .95, "a0a4a3", bottom=False)
        cheek(m, s, [(-8.4, g+13.7), (0, g+13.7), (0, g+17.3), (-1.9, g+17.3), (-8.4, g+14.55)], CONCRETE, False)
        cheek(m, t, [(-8.4, g+13.7), (0, g+13.7), (0, g+17.3), (-1.9, g+17.3), (-8.4, g+14.55)], CONCRETE, True)
    for v, north in ((a, False), (b, True)):
        g = ground(v)
        cheek(m, v, [(-30.2, g-.6), (-3, g-.6), (-3, g+10.45), (-30.2, g+.65)], CONCRETE, north)
    ribbon(m, [a, 143, b], off(-3, 10.45), off(0, 10.45), CONCRETE)
    for v in span(170, 410, 48):
        m.light(-6, v, ground(v)+16, 13, "ffd9a0")


def pit_building(m, a, b, stands):
    """Garage doors, ribbon window and small roof stands beside pit lane."""
    mid, d, g = (a+b)/2, b-a, ground((a+b)/2)
    m.box(-10.2, mid, g-.5, 14.6, d, 4.5, washed("c4c0b2"), top=False, bottom=False)
    m.box(-10.9, mid, g+3.8, 21, d, .5, metal("d6d6cf"), top=CONCRETE)
    # Inclined timing-suite glass.
    lower, upper = -20.6, -21.2
    def line(x, z): return lambda v: (x, g+z)
    ribbon(m, [a, b], line(-20.45, 5), line(-20.35, 4.3), glass("4e978d"))
    ribbon(m, [a, b], line(upper+.2, 7.9), line(-20.45, 5), curtain("2f5c60"))
    m.box(-15, mid, g+4.3, 9.8, d-.2, 3.7, washed("aaa99f"), top=False, bottom=False)
    m.box(-10.8, mid, g+7.95, 21.6, d+.4, .65, metal("d8d9d3"), top="c8c5ba")
    doors = m.wall((-17.5, b), (-17.5, a))
    n = round(d/4.6)
    if m.detail:
        for i in range(n):
            doors.panel((i+.5)*d/n, g+.15, 3.7, 3.05, "e3e1d7" if i%7 else "4f5a5d", .07)
        for i in range(round(d/7.6)+1):
            m.box(-20.7, a+d*i/round(d/7.6), g+4.3, .3, .2, 3.6, STEEL)
        for s in (-20.9, -.3):
            m.rail([(s, a, g+9.65), (s, b, g+9.65)], .05, STEEL, 3)
    else:
        doors.panel(d/2, g+.15, d-2, 3.05, "d4d2c8", .07)
    for s, t in stands:
        front, back = (lambda v: (-18.2, g+9)), (lambda v: (-11.4, g+12.35))
        terrace(m, [s, t], front, back, 8, seats("c5c9c8"))
        aisles(m, span(s+6, t-6, 13), front, back, 8, .9)
        m.quad((-11.4, s, g+8.5), (-11.4, t, g+8.5), (-11.4, t, g+12.35), (-11.4, s, g+12.35), "959b9b")
        m.quad((-18.2, t, g+8.5), (-18.2, s, g+8.5), (-18.2, s, g+9), (-18.2, t, g+9), CONCRETE)
        for v, north in ((s, False), (t, True)):
            cheek(m, v, [(-18.2, g+8.5), (-11.4, g+8.5), (-11.4, g+12.35), (-18.2, g+9)], CONCRETE, north)
        if m.detail:
            for v in span(s+8, t-8, 15.5):
                m.box(-5.6, v, g+8.6, 2.8, 4.2, 1.2, "9aa09e", bottom=False)
            m.rail([(-11.3, s, g+13.3), (-11.3, t, g+13.3)], .05, STEEL, 3)


def wing(m, half, edge, posts):
    """A steel wing with a raised deck, translucent soffit and open ends."""
    w, side, inner = 12.2, half, half-3.15
    core = 9.35                                   # glass box half-width
    outer = rectangle(0, MID, 2*w, 2*side)
    lip = rectangle(0, MID, 2*w-6.3, 2*inner)
    soffit = floodlit("e4dcc2")
    m.sides(outer, edge, lip, edge+.42, "d3d0c4")
    m.cap(lip, edge+.42, "aaa79e")
    m.sides(outer, edge-.38, outer, edge, STEEL)
    under = [[(x, y) for x, y in reversed(ring)] for ring in (outer, lip)]
    m.sides(under[0], edge-.38, under[1], edge-.95, soffit)
    m.cap(under[1], edge-.95, "777875")
    # Tapered steel ribs mark the cadence of the pale panels.
    if m.detail:
        for s in (-1, 1):
            n = round(2*side/4.4)
            for i in range(n+1):
                v = MID-side+2*side*i/n
                m.beam((s*9.1, min(max(v, MID-inner), MID+inner), edge-1.02), (s*12.05, v, edge-.5), .2, STEEL, 4, .1)
            for u in (-6, -2, 2, 6):
                m.beam((u, MID+s*inner, edge-1.02), (u, MID+s*(side-.12), edge-.5), .2, STEEL, 4, .1)
                m.beam((u, MID+s*(core+4), edge-1.12), (u, MID+s*inner, edge-1.12), .18, STEEL, 4)
            # Balcony railings stop at the glass box.
            y0, y1 = MID+s*core, MID+s*(inner-.05)
            path = [(-9, y0), (-9, y1), (9, y1), (9, y0)]
            for h in (.75, 1.3):
                m.rail([(*p, edge+h) for p in path], .045, metal("b9bdbc"), 3)
            for u in (-9, -3, 3, 9):
                m.beam((u, y1, edge+.4), (u, y1, edge+1.3), .05, STEEL, 3)
    for depth, floor in posts:
        for s in (-1, 1):
            for u in ((-7.4, -2.5, 2.5, 7.4) if m.detail else (-7.4, 7.4)):
                m.box(u, MID+s*depth, floor, .42, .42, edge-.9-floor, STEEL, top=False, bottom=False)


def pagoda(m):
    raw = washed("b5b1a5")
    aqua, dark = glass("4fa79c"), glass("23525a")
    # Concrete cores show on both narrow sides and rise above the scoreboards.
    for s in (-1, 1):
        m.box(0, MID+s*8.05, -.5, 6.9, 10.8, 43.45, raw, top="c4c1b7", bottom=False)
        if m.detail:
            for z in range(7, 43, 12):
                m.box(0, MID+s*13.44, z, 6.8, .035, .09, "918e85", bottom=False)
    m.box(0, MID, -.5, 6.4, 5.4, 40.2, raw, top="8d8c86", bottom=False)
    # Lobby below, then a glass volume between each pair of wings.
    m.box(1, MID, -.4, 21, 18.7, 4.4, glass("365b60"), top=False, bottom=False)
    box = rectangle(0, MID, 22.3, 18.7)
    m.prism(box, 4, 39.8, dark, "8c8f8d", bottom=True)
    levels = [8.95, 13.5, 20.8, 28.1, 35.4]
    faces = m.walls(box)
    for k, face in enumerate(faces):
        n = 8 if k%2 else 5
        span_, cell = face.length, face.length/n
        broad = k%2 == 1
        for i, z in enumerate(levels):
            high = (12.1, 19.4, 26.7, 34, 38.7)[i]
            face.panel(span_/2, z, span_, .95, aqua, .06)
            middle = z+(high-z)*.5
            if i in (3,):
                face.panel(span_/2, middle-.55, span_, 1.15, aqua, .06)
            if i == 4:
                face.panel(span_/2, high-1.05, span_, 1.05, aqua, .06)
            # Individual occupied rooms, identical at both detail levels.
            for j in range(n):
                for floor in range(2 if 0 < i < 4 else 1):
                    if (j*7+i*5+floor*3+k*4)%9 < 2:
                        z0 = z+1.15 if floor == 0 else middle+.85
                        top = middle-.75 if floor == 0 and 0 < i < 4 else high-(1.2 if i == 4 else .25)
                        face.panel((j+.5)*cell, z0, cell-.3, max(.8, top-z0), warm("a88b57"), .07)
            if m.detail:
                for j in range(1, n):
                    face.box(j*cell, z, .07, .07, high-z, metal("7eaaa4"), .1)
                if broad and 0 < i < 4:
                    face.box(span_/2, middle, span_, .1, .12, STEEL, .1)
    # Four long wings step in evenly as the tower rises.
    wing(m, 29.2, 13.1, [(24.1, 0), (16.6, 0)])
    wing(m, 25.55, 20.38, [(20.6, 13.5), (15.7, 13.5)])
    wing(m, 21.9, 27.68, [(17, 20.8)])
    wing(m, 18.2, 35, [(14.6, 28.1)])
    # Flared scoring boards wrap the glass. Abstract cells replace numbers.
    base, crown = rectangle(0, MID, 22.7, 19.1), rectangle(0, MID, 23.7, 20.1)
    m.sides(base, 38.75, crown, 41.8, "202529")
    m.sides(crown[::-1], 41.8, rectangle(0, MID, 23.1, 19.5)[::-1], 41.8, "363b3e")
    m.sides(rectangle(0, MID, 23.1, 19.5)[::-1], 39.8, rectangle(0, MID, 23.1, 19.5)[::-1], 41.8, "474c4e")
    for k, face in enumerate(m.walls(crown)):
        n = 10 if k%2 else 8
        for j in range(n):
            if k%2 == 0 and 2 < j < 5:
                continue
            u = face.length*(.07+.86*(j+.5)/n)
            face.panel(u, 40.45, .95, .55, display("ef7838"), .06)
            if m.detail:
                face.panel(u, 39.65, .55, .38, "d8d9d2", -.1)
    # Open upper terrace and its shallow, open-centred roof.
    for s in (-1, 1):
        for u in (-2.9, 2.9):
            m.box(u, MID+s*5.7, 39.8, .55, .55, 6.4, STEEL, top=False, bottom=False)
            m.box(u, MID+s*1.6, 39.8, .45, .45, 6.4, STEEL, top=False, bottom=False)
    outer = rectangle(0, MID, 17.4, 24)
    inner = rectangle(0, MID, 7.2, 14.2)
    eye = rectangle(0, MID, 5.8, 12.4)
    soffit = floodlit("e4dcc2")
    m.sides(outer, 45.9, inner, 46.62, "d9d6ca")
    m.cap(inner, 46.62, "c9c6bb", [eye])
    m.sides(eye[::-1], 45.7, eye[::-1], 46.62, STEEL)
    m.sides(outer, 45.48, outer, 45.9, STEEL)
    m.sides(outer[::-1], 45.48, inner[::-1], 45.6, soffit)
    m.cap(inner[::-1], 45.6, "7d7d78", [eye[::-1]])
    for v in (-2.05, 2.05):
        m.box(0, MID+v, 45.75, 5.8, .5, .7, STEEL)
    if m.detail:
        for s in (-1, 1):
            for i in range(7):
                v = (i/6-.5)
                m.beam((s*3.6, MID+v*14, 45.3), (s*8.6, MID+v*23.6, 45.45), .2, STEEL, 4, .1)
            for u in (-6, -2, 2, 6):
                m.beam((u*.55, MID+s*7, 45.3), (u, MID+s*11.9, 45.45), .2, STEEL, 4, .1)
        m.edge(rectangle(0, MID, 21.6, 17.8), 42.45, .05, metal("b9bdbc"), 3)
    # Four poles. The tallest tip is a direct survey return.
    for x, y, tip, tint in ((2.6, -5.4, 60.8, None), (2.9, 0, 56.6, "39557c"),
                            (-2.4, 4, 55.2, "eeeae0"), (-2.5, -7.5, 52.8, "39557c")):
        m.column(x, y, 43, .15, tip-43, "f0ede2", 6, .08)
        long, tall = (4.3, 2.5) if tint is None else (3.4, 2.1)
        stripes = 7 if tint is None and m.detail else 1
        n = 4 if m.detail else 1
        def cloth(s, h):
            return (x+.13+s*long, y+.38*sin(s*5.4)*s, tip-.25-h*tall-.22*s)
        for i in range(n):
            for j in range(stripes):
                paint = tint or ("c94b45" if j%2 == 0 else "f3efe3")
                q = [cloth(i/n, (j+1)/stripes), cloth((i+1)/n, (j+1)/stripes), cloth((i+1)/n, j/stripes), cloth(i/n, j/stripes)]
                m.quad(*q, paint)
                m.quad(*q[::-1], paint)
        if tint is None:
            q = [cloth(0, .54), cloth(.4, .54), cloth(.4, 0), cloth(0, 0)]
            for d, ring in ((-.05, q), (.05, q[::-1])):
                m.quad(*[(a, b+d, c) for a, b, c in ring], "34507c")
    # Timing suite below the tower, one deck lower than the wings.
    a, b = -29.5, 21
    m.box(-15, (a+b)/2, 3.8, 14.2, b-a, .5, metal("d6d6cf"), top=CONCRETE)
    m.box(-15.2, (a+b)/2, -.5, 5.4, b-a, 4.3, washed("c4c0b2"), top=False, bottom=False)
    m.box(-15.7, (a+b)/2, 4.3, 9.6, b-a-.4, 4, washed("aaa99f"), top=False, bottom=False)
    ribbon(m, [a, b], lambda v: (-20.75, 5.2), lambda v: (-20.6, 4.3), glass("4fa79c"))
    ribbon(m, [a, b], lambda v: (-21.2, 8.2), lambda v: (-20.75, 5.2), curtain("2a5960"))
    m.box(-16.6, (a+b)/2, 8.2, 10.4, b-a+.6, .7, metal("d8d9d3"), top="c8c5ba")
    doors = m.wall((-17.9, b), (-17.9, a))
    for j in range(5 if m.detail else 1):
        n = 5 if m.detail else 1
        doors.panel((j+.5)*(b-a)/n, .1, (b-a)/n-1.4, 3.1, "dadbd3" if j != 2 or not m.detail else "384f54", .07)
    if m.detail:
        for z in (9.45, 9.95):
            m.rail([(-11.8, b+.1, z), (-21.6, b+.1, z), (-21.6, a, z)], .05, metal("b9bdbc"), 3)
        for v in span(a, b, 8.4):
            m.beam((-21.6, v, 8.9), (-21.6, v, 9.95), .05, STEEL, 3)
        for j in range(1, 11):
            m.box(-21.1, a+(b-a)*j/11, 4.4, .2, .1, 3.8, STEEL)
    # Plaza doors under the east wing.
    entry = m.wall((11.55, MID-9), (11.55, MID+9))
    for i in range(5):
        entry.panel(1.8+i*3.6, .1, 3, 2.9, warm("9f8354") if i == 2 else glass("4b7475"), .08)
    # Round winner's platform and the narrow bridge to the next stand.
    m.column(-16.9, 25.7, -.3, 6.1, 3.95, silvered("aeb3b2"), 28 if m.detail else 14, cap="c8c5b9")
    m.column(-16.9, 25.7, 3.65, 6.25, .3, metal("e0dfd7"), 28 if m.detail else 14, cap="c8c5b9")
    if m.detail:
        for z in (4.5, 5):
            m.edge(circle(-16.9, 25.7, 5.9, 20), z, .045, metal("c4c8c7"), 3)
    m.box(-.7, 35, 3.6, 3.7, 17.5, .5, CONCRETE)
    for v in (30.5, 39):
        m.box(-.7, v, -.4, .7, .7, 4, CONCRETE, top=False, bottom=False)
    for s in (-1, 1):
        for y in (-22, 20, -12, 9):
            m.light(s*11, MID+y*.5, 12.2, 8, "ffdca3")
        for h, z in ((23, 12.1), (19, 19.4), (15, 26.7), (12, 34)):
            m.light(0, MID+s*h, z-.6, 6.5, "ffd99c")


def trackside(m):
    # Four-sided scoring pylon, with blank illuminated rows.
    x, y, g = -51.75, -133.9, ground(-133.9)
    m.box(x, y, g-.2, 1.5, 1.5, 4, "dddcd4", bottom=False)
    m.box(x, y, g+3.7, 1.95, 1.95, 25.7, "22272b")
    m.box(x, y, g+29.4, 2.05, 2.05, .3, metal("959b9c"))
    rows = 33 if m.detail else 9
    pitch = 23.4/rows
    for face in m.walls(rectangle(x, y, 1.95, 1.95)):
        for i in range(rows):
            face.panel(1.25, g+4.6+i*pitch, .95, pitch*.55, display("f0a646"), .04)
            if m.detail:
                face.panel(.42, g+4.6+i*pitch, .34, pitch*.55, "dad9cd", .04)
    # Truss at the start and the flag stand on the outside wall.
    v, z = 8, 6.15
    for u in (-69.3, -51.9):
        m.box(u, v, -.2, .45, .45, 7.4, STEEL, bottom=False)
    if m.detail:
        for d in (-.45, .45):
            for h in (z, z+1.15):
                m.beam((-69.3, v+d, h), (-51.9, v+d, h), .09, metal("c7caca"), 4)
        for i in range(9):
            u = -69.3+i*17.4/9
            m.beam((u, v-.45, z+(i%2)*1.15), (u+17.4/9, v-.45, z+(1-i%2)*1.15), .055, STEEL, 3)
            m.box(u+1, v, z+.1, .7, .55, .5, lit("fff0cb") if i%3 == 0 else "3c4144")
    else:
        m.box(-60.6, v, z, 17.4, .9, 1.2, metal("8e9495"))
    m.box(-68.9, MID, 6.2, 4.8, 2.6, .4, metal("e2e1d9"))
    for u in (-70.7, -67.4):
        m.beam((-68.7, MID, .7), (u, MID, 6.2), .16, STEEL, 4)
    m.box(-68.9, MID, 9.2, 4.8, 2.6, .25, metal("e2e1d9"))
    for u in (-71.1, -66.7):
        for d in (-1.1, 1.1):
            m.box(u, MID+d, 6.6, .13, .13, 2.6, STEEL, top=False, bottom=False)
    m.light(-60, 8, 6, 18, "fff0cf")


def build(m):
    racing_surface(m)
    paddock(m)
    north_stand(m)
    terrace_north(m)
    pit_building(m, -106, -34.5, [(-103, -37)])
    pit_building(m, -207.5, -136, [(-205.5, -139)])
    pit_building(m, -329, -238, [(-308, -243)])
    # Open passages to the garages, bridged at the upper deck.
    for a, b in ((-136, -106), (-238, -207.5)):
        mid, g = (a+b)/2, ground((a+b)/2)
        m.box(-10.8, mid, g+7.2, 20, b-a, .9, metal("c9cac4"), top="bab8ae")
        m.box(-9.5, mid, g+3.8, 15, b-a, .45, CONCRETE)
        for v in (a+5, b-5):
            m.box(-9.5, v, g-.5, 14, 1.4, 7.7, washed("b3afa3"), top=False, bottom=False)
        m.box(-9.5, mid, g+8.1, 6.4, 6.4, .6, glass("44555b"), bottom=False)
    pagoda(m)
    trackside(m)
