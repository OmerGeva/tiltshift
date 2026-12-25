"""US Bank Tower, 633 West Fifth Street, Los Angeles.

A square crossed with circles. Broad curved fronts step back in pairs until
only a round drum and its folded crown remain. +X runs along Fifth Street,
the library side faces -Y. Heights start at the Fifth Street sidewalk.
"""
from math import atan2, cos, hypot, pi, sin, tau
from zlib import crc32

from art import circle, glass, leaf, lit, metal, pavers, rectangle, warm, window

FLOOR, START = 4.0, 12.0
W, D, Q = 20.45, 20.7, 12.0        # square half sizes, inner corner
DRUM = hypot(Q, Q)
TIERS = (192.0, 224.0, 245.0, 278.0, 291.5)
RIM, PAD = 307.4, 310.3

ANNEX = [(-17, 21), (22.2, 21), (31, 28.2), (31, 39.6), (-17, 39.6)]
FOOT = [(-20.6, -21), (-11, -28.3), (-3.6, -29.9), (3.6, -29.9), (11, -28.3), (20.6, -21),
        (20.6, -12), (23.9, -3.8), (23.9, 3.8), (20.6, 12), (20.6, 20.7), (22.2, 21),
        (31, 28.2), (31, 39.6), (-17, 39.6), (-17, 25), (-20.6, 21), (-20.6, 12),
        (-23.9, 3.8), (-23.9, -3.8), (-20.6, -12)]

PLACE = dict(name="US Bank Tower", at=[-118.25440767, 34.05105715], angle=-38,
             group="attraction", view=[0, 0, 155, 16.9, 60, 12], detail=60,
             replace=[FOOT],
             lot=dict(ground=[(-21.6, -21.5), (-11.5, -29.3), (-3.6, -30.9), (3.6, -30.9),
                              (11.5, -29.3), (21.6, -21.5), (21.6, -12.4), (24.9, -4), (24.9, 4),
                              (21.6, 12.3), (21.6, 19.9), (22.6, 19.9), (32, 27.7), (32, 40.6),
                              (-18, 40.6), (-18, 25.4), (-21.6, 21.5), (-21.6, 12.4),
                              (-24.9, 4), (-24.9, -4), (-21.6, -12.4)], surface="plaza"))

GRANITE = "e3dac5"
COPING = "ebe6d8"
ROOF = pavers("bdbcb3")
PANE = glass("639391")
BAND = glass("5f9d9b")
FRAME = metal("35474a")
FIN = lit("83b8a8")
STEEL = metal("a9b2b2")
TURF = leaf("6d9152")
OFFICE = window("ffdfa6")
COOL = window("e6ecd2")
LOBBY = warm("ffd696")


def roll(*key):
    return crc32(repr(key).encode()) / 2**32


def arc(half, sag, base, n):
    """Points on the -Y front from (-half, -base), bulging by sag."""
    r = (half*half + sag*sag) / (2*sag)
    cy, a = r-sag-base, atan2(half, r-sag)
    return [(r*sin(a*(2*i/n-1)), cy-r*cos(a*(2*i/n-1))) for i in range(n+1)]


def turn(points, quarters):
    for _ in range(quarters % 4):
        points = [(-y, x) for x, y in points]
    return points


def drum(first, n):
    return [(DRUM*cos(first+pi/8*i), DRUM*sin(first+pi/8*i)) for i in range(n+1)]


def offset(points, out):
    """Push an open run of points sideways, following its own normals."""
    result = []
    for i, p in enumerate(points):
        a, b = points[max(0, i-1)], points[min(len(points)-1, i+1)]
        k = hypot(b[0]-a[0], b[1]-a[1])
        result.append((p[0]+(b[1]-a[1])/k*out, p[1]-(b[0]-a[0])/k*out))
    return result


def bay(m, a, b, name, z0, z1, top, curved):
    """One bay of facade: stone from z0 to z1, windows on every floor below top."""
    wall = m.wall(a, b)
    s = wall.length
    if not curved:
        profile = [(0, 0), (1, 0)]
        panes = [(.24, .76)]
    elif m.detail:
        # A faceted oriel flanked by two slots in the flat granite pier.
        profile = [(0, 0), (.28, 0), (.375, .62), (.625, .62), (.72, 0), (1, 0)]
        panes = [(.13, .255), (.285, .37), (.38, .62), (.63, .715), (.745, .87)]
    else:
        profile = [(0, .1), (.3, .4), (.7, .4), (1, .1)]
        panes = [(.3, .7)]

    def out(t):
        for (t0, d0), (t1, d1) in zip(profile, profile[1:]):
            if t <= t1:
                return d0+(d1-d0)*(t-t0)/(t1-t0)
        return profile[-1][1]

    for (t0, d0), (t1, d1) in zip(profile, profile[1:]):
        m.quad(wall.pt(t0*s, z0, d0), wall.pt(t1*s, z0, d1),
               wall.pt(t1*s, z1, d1), wall.pt(t0*s, z1, d0), GRANITE)

    def sheet(t0, t1, z, h, paint, gap=.07):
        m.quad(wall.pt(t0*s, z, out(t0)+gap), wall.pt(t1*s, z, out(t1)+gap),
               wall.pt(t1*s, z+h, out(t1)+gap), wall.pt(t0*s, z+h, out(t0)+gap), paint)

    floors = []
    k = max(0, round((z0-START)/FLOOR+.49))
    while START+k*FLOOR+3.2 <= top:
        if START+k*FLOOR >= z0-.01:
            floors.append(k)
        k += 1
    for k in floors:
        z, r = START+k*FLOOR+.8, roll(name, k)
        busy = r < .085 + .09*(roll("floor", k) > .86)
        paint = (COOL if roll(k, name) > .6 else OFFICE) if busy else PANE
        if m.detail:
            # Usually only part of the bay is occupied.
            half = busy and curved and roll(name, k, "half") < .55
            for i, (t0, t1) in enumerate(panes):
                sheet(t0, t1, z, 2.35, PANE if half and i not in (1, 2) else paint)
        elif busy:
            for t0, t1 in panes:
                sheet(t0, t1, z, 2.1, paint, .22)
    if not m.detail:
        # Pairs of floors share one pane with the same share of glass.
        for i in range(0, len(floors), 2):
            pair = floors[i:i+2]
            z = START+pair[0]*FLOOR+.8
            for t0, t1 in panes:
                sheet(t0-(.09 if curved else 0), t1+(.09 if curved else 0), z, 2.35*len(pair), PANE)


def front(m, points, name, z0, z1, curved=True, band=False):
    """A run of bays. Curved fronts finish in a smooth strip of green glass."""
    top = z1-4.4 if band else z1-.8
    for i, (a, b) in enumerate(zip(points, points[1:])):
        bay(m, a, b, f"{name}{i}", z0, top if band else z1, top, curved)
    if band:
        ring(m, points, z1, top)


def fine(points):
    """Split the chords of a curved front once, bowed out to clear its bays."""
    pushed, middle = offset(points, .5), []
    for a, b in zip(pushed, pushed[1:]):
        middle.append(offset([a, b], .2))
    result = [pushed[0]]
    for (a, b), end in zip(middle, pushed[1:]):
        result += [((a[0]+b[0])/2, (a[1]+b[1])/2), end]
    return result


def ring(m, points, z1, z0):
    pushed = fine(points)
    pushed[0], pushed[-1] = points[0], points[-1]
    for i, (a, b) in enumerate(zip(pushed, pushed[1:])):
        m.quad((*a, z0), (*b, z0), (*b, z1), (*a, z1), GRANITE)
        side = m.wall(a, b)
        s = side.length
        side.panel(s/2, z0+.45, s-.02, 2.75, BAND, .06)
        if m.detail:
            for t in (.02, .34, .67):
                side.panel(t*s, z0+.45, .13, 2.75, FRAME, .1)


def outline(points):
    pushed = fine(points)
    return [points[0]] + pushed[1:-1] + [points[-1]]


def shaft(m):
    broad = arc(W, 8.55, D, 6)
    small = arc(Q, 3.2, D, 4)
    cheek = arc(Q, 3.15, W, 4)
    z1, z2, z3, z4, z5 = TIERS
    for half, tag in ((0, "s"), (2, "n")):
        def put(points):
            return turn(points, half)
        side = turn(cheek, half+1)
        front(m, put(broad), tag+"broad", 28 if half else START, z1, band=True)
        front(m, put(small), tag+"mid", z1, z3, band=True)
        front(m, side, tag+"side", START, z4, band=True)
        front(m, put([(-W, -D), (-(W+Q)/2, -D), (-Q, -D)]), tag+"l", z1, z2, False)
        front(m, put([(Q, -D), ((W+Q)/2, -D), (W, -D)]), tag+"r", z1, z2, False)
        front(m, put([(W, -D), (W, -(D+Q)/2), (W, -Q)]), tag+"e", START, z2, False)
        front(m, put([(-W, -Q), (-W, -(D+Q)/2), (-W, -D)]), tag+"w", START, z2, False)
        front(m, put([(Q, -D), (Q, -(D+Q)/2), (Q, -Q)]), tag+"ce", z2, z3, False)
        front(m, put([(-Q, -Q), (-Q, -(D+Q)/2), (-Q, -D)]), tag+"cw", z2, z3, False)
        front(m, put([(Q, -Q), ((W+Q)/2, -Q), (W, -Q)]), tag+"be", z2, z4, False)
        front(m, put([(-W, -Q), (-(W+Q)/2, -Q), (-Q, -Q)]), tag+"bw", z2, z4, False)
        front(m, put(drum(5*pi/4, 4)), tag+"drum", z3, z5, band=True)
        front(m, put(drum(-pi/4, 4)), tag+"top", z4, z5, band=True)

        # Terraces, each cut around the form that continues above it.
        m.cap(put(outline(broad) + small[::-1]), z1, ROOF)
        for x in (-1, 1):
            m.cap(put(rectangle(x*(W+Q)/2, -(D+Q)/2, W-Q, D-Q)), z2, ROOF)
        m.cap(put(outline(small) + drum(5*pi/4, 4)[::-1]), z3, ROOF)
        m.cap(outline(side) + turn(drum(-pi/4, 4), half)[::-1], z4, TURF if not half else ROOF)


def base(m):
    """Tall ground storeys with glazed fronts and a thin entrance canopy."""
    broad, cheek = arc(W, 8.55, D, 6), arc(Q, 3.15, W, 4)
    runs = [(broad, "s"), ([(W, -D), (W, -Q)], ""), (turn(cheek, 1), "e"), ([(W, Q), (W, D)], ""),
            ([(-W, D), (-W, Q)], ""), (turn(cheek, 3), "w"), ([(-W, -Q), (-W, -D)], "")]
    for points, face in runs:
        smooth = offset(points, .12)
        smooth[0], smooth[-1] = points[0], points[-1]
        for i, (a, b) in enumerate(zip(smooth, smooth[1:])):
            m.quad((*a, 0), (*b, 0), (*b, START), (*a, START), GRANITE)
            side = m.wall(a, b)
            s = side.length
            entry = face == "s" and i in (2, 3)
            side.panel(s/2, .45, s*.7, 7.9, LOBBY if entry else PANE, .08)
            if m.detail:
                for t in (.15, .38, .62, .85):
                    side.panel(t*s, .45, .2, 7.9, FRAME, .13)
                side.panel(s/2, 3.7, s*.7, .2, FRAME, .13)
                side.panel(s/2, 9.6, s*.8, .28, COPING, .1)
    # Underside where the bays oversail the lobby is hidden by this course.
    if m.detail:
        for points, _ in runs:
            for a, b in zip(points, points[1:]):
                side = m.wall(a, b)
                side.box(side.length/2, START-.45, side.length, 1.0, .5, COPING, .22)
    m.box(0, -28.4, 4.45, 15, 3.4, .32, FRAME)
    for x in (-5, 0, 5):
        m.light(x, -28.9, 3.8, 6.5, "ffd08c")


def annex(m):
    """Low rear wing with an open plant court and three cooling towers."""
    m.prism(ANNEX, 0, 26.6, GRANITE, ROOF)
    for a, b in zip(ANNEX, ANNEX[1:]+ANNEX[:1]):
        if a[1] == b[1] == 21:
            continue
        side = m.wall(a, b)
        s = side.length
        side.box(s/2, 26.6, s, .6, 3.0, GRANITE, -.3, COPING)
        if m.detail:
            n = max(1, round(s/6))
            for i in range(n):
                side.panel((i+.5)*s/n, 18.6, s/n*.62, 4.4, FRAME, .06)
    for x in (12.2, 19.8, 27.2):
        m.box(x, 34.9, 26.6, 6.4, 6.4, 1.7, STEEL)
        m.column(x, 34.9, 28.3, 2.75, 1.0, STEEL, 16 if m.detail else 8, cap=FRAME)
        if m.detail:
            for a in range(4):
                m.beam((x, 34.9, 29.4), (x+2.5*cos(a*pi/2+.3), 34.9+2.5*sin(a*pi/2+.3), 29.4), .14, STEEL, 4)
    m.box(-7, 34.5, 26.6, 9, 4.6, 2.2, STEEL)


def crown(m):
    """Twenty-four folds, alternately granite and green glass, lit after dark."""
    z = TIERS[-1]
    m.cap(fine(drum(0, 16))[:-1], z, ROOF)
    step = tau/24
    tips = [(17.5 if i % 2 else 17.0) for i in range(24)]
    rim, floor = [], RIM-1.4
    for i in range(24):
        a, r = i*step, tips[i]
        left, tip, right = [(q*cos(t), q*sin(t)) for q, t in
                            ((14.95, a-step/2), (r, a), (14.95, a+step/2))]
        paint = FIN if i % 2 else COPING
        for p, q in ((left, tip), (tip, right)):
            m.quad((*p, z), (*q, z), (*q, RIM), (*p, RIM), paint)
            if m.detail:
                side = m.wall(p, q)
                s = side.length
                for j in range(1, 6 if i % 2 else 4):
                    h = z+(RIM-z)*j/(6 if i % 2 else 4)
                    side.panel(s/2, h, s*.98, .16, FRAME if i % 2 else GRANITE, .05)
        if i % 2 and m.detail:
            m.beam((*tip, z), (*tip, RIM), .16, FRAME, 4)
        rim += [left, tip]
    inner = circle(0, 0, 13.9, 24, -step/2)
    m.cap(rim, RIM, COPING, holes=[inner[::-1]])
    for a, b in zip(inner, inner[1:]+inner[:1]):
        m.quad((*b, floor), (*a, floor), (*a, RIM), (*b, RIM), GRANITE)
    m.cap(inner, floor, ROOF)

    # Blank sign frames keep the two brackets, with no lettering.
    for start in (228, 51):
        run = [(17.95*cos((start+d)*tau/360), 17.95*sin((start+d)*tau/360)) for d in range(0, 79, 13 if m.detail else 26)]
        for h in (298.4, 304.7):
            m.rail([(*p, h) for p in run], .2, FRAME, 4)
        for i, (a, b) in enumerate(zip(run, run[1:])):
            if i < (2 if m.detail else 1):
                m.wall(a, b).box(m.wall(a, b).length/2, 298.4, m.wall(a, b).length, .35, 6.3, metal("78474a"))
        for p in run[2 if m.detail else 1:]:
            m.beam((*p, 298.4), (*p, 304.7), .16, FRAME, 4)

    # Raised helipad, plant boxes and a small windsock.
    n = 32 if m.detail else 16
    m.column(0, 0, floor, 8.4, PAD-.5-floor, STEEL, n, cap=False)
    m.column(0, 0, PAD-.5, 10.3, .5, STEEL, n, cap="b8544e")
    m.cap(circle(0, 0, 9.65, n), PAD+.03, "e9e8e1")
    for a, w in ((.6, 3.0), (2.5, 2.2), (4.2, 2.6)):
        m.box(11.9*cos(a), 11.9*sin(a), floor, w, 1.8, 1.6, STEEL, a+pi/2)
    x, y = 12.9*cos(3.3), 12.9*sin(3.3)
    m.beam((x, y, floor), (x, y, PAD+.2), .1, STEEL, 4)
    m.beam((x, y, PAD), (x-1.7, y+.6, PAD-.25), .3, "de6a3a", 4, .14)


def build(m):
    base(m)
    annex(m)
    shaft(m)
    crown(m)
