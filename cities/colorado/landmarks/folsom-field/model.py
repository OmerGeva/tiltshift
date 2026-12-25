"""Folsom Field, Boulder. Original model on USGS 3DEP lidar measurements.

Plan coordinates are metres in the local survey frame, moved to the middle of
the field. Heights are metres above the playing surface, 1627 m elevation.
"""
from math import cos, sin, radians, hypot, pi
from zlib import crc32
from art import (along, convex_parts, ashlar, brick, ceramic, curtain, display, glass, lit,
                 metal, seats, turf, window)
from details import flag

def _bowl_cut():
    """Open the 32 m terrain mesh beneath the decks and the sunken field."""
    arc = [(62*cos(radians(a)), -35+62*sin(radians(a))) for a in range(180, 361, 15)]
    return convex_parts([(-62, 79)]+arc+[(62, 57.5), (35.5, 57.5), (35.5, 79)])


PLACE = dict(name='Folsom Field', at=[-105.26688019, 40.00945869], angle=0,
             group="attraction", view=[8, -4, 12, 17.1, 50, 28], detail=60,
             anchor=[0, -120, 40], replace=[], cut=_bowl_cut(), offset=-.33,
             clear=[[0, -10, 122, 182], [-30, -45, 95, 100], [42, -42, 90, 110]])

OX, OY = 181, 273            # field centre in the survey frame
CX, CY = 0, 238-OY           # centre of the curved south end

STONE = brick("cba384")
ROSE = brick("bd8877")
CREAM = ashlar("e2d3b8")
CONCRETE = "c6beb0"
TILE = ceramic("9f5a45")
DARK = "3d4247"
STEEL = metal("7e888c")
ROOF = "c9c2b4"
SILVER, GOLD = "c5c9cc", "cdb67e"


def at(x, y):
    return x-OX, y-OY


def ring(*points):
    return [at(*p) for p in points]


def rect(x0, x1, y0, y1):
    return ring((x0, y0), (x1, y0), (x1, y1), (x0, y1))


def polar(a, r):
    return CX+r*cos(radians(a)), CY+r*sin(radians(a))


def occupied(*key):
    """The same few rooms stay lit at both levels of detail."""
    return crc32(repr(key).encode()) % 100 < 20


def openings(m, w, z, h, n, size, key, start=0, end=None, out=.09, tint="35434c", frame=None):
    """One floor of windows. Far away the dark panes join, lit rooms do not."""
    end = w.length if end is None else end
    step = (end-start)/n
    if not m.detail:
        w.panel((start+end)/2, z, (end-start)-step+size, h, glass("6b6058"), out)
    for i in range(n):
        s = start+step*(i+.5)
        on = occupied(key, i)
        if m.detail and frame:
            w.panel(s, z-.22, size+.5, h+.5, frame, out-.045)
        if m.detail or on:
            w.panel(s, z, size, h, window("4c5355") if on else glass(tint), out+.04)


def gable(m, x0, x1, y0, y1, z, ridge, wall, axis="x", over=.5, at_=None):
    """Tiled ridge roof. The end walls close beneath it."""
    if axis == "x":
        c = (y0+y1)/2 if at_ is None else at_
        a, b, d, e = at(x0-over, y0-over), at(x1+over, y0-over), at(x1+over, y1+over), at(x0-over, y1+over)
        p, q = at(x0-over, c), at(x1+over, c)
        m.quad((*a, z), (*b, z), (*q, ridge), (*p, ridge), TILE)
        m.quad((*d, z), (*e, z), (*p, ridge), (*q, ridge), TILE)
        m.tri((*at(x1, y0), z), (*at(x1, y1), z), (*at(x1, c), ridge-.1), wall)
        m.tri((*at(x0, y1), z), (*at(x0, y0), z), (*at(x0, c), ridge-.1), wall)
    else:
        c = (x0+x1)/2 if at_ is None else at_
        a, b, d, e = at(x0-over, y0-over), at(x1+over, y0-over), at(x1+over, y1+over), at(x0-over, y1+over)
        p, q = at(c, y0-over), at(c, y1+over)
        m.quad((*b, z), (*d, z), (*q, ridge), (*p, ridge), TILE)
        m.quad((*e, z), (*a, z), (*p, ridge), (*q, ridge), TILE)
        m.tri((*at(x0, y0), z), (*at(x1, y0), z), (*at(c, y0), ridge-.1), wall)
        m.tri((*at(x1, y1), z), (*at(x0, y1), z), (*at(c, y1), ridge-.1), wall)


def deck(m, stations, rows, flip=0, base=None, aisle=.62):
    """Bench seating between radial stations (front, z, back, top).

    Stations run clockwise around the field. Every section keeps its bench
    tone and its aisles, and the far version keeps the same rake.
    """
    for i, (s, t) in enumerate(zip(stations, stations[1:])):
        (a, za, p, ta), (b, zb, q, tb) = s, t
        tint = seats(SILVER if (i+flip) % 2 else GOLD)
        if not m.detail:
            m.quad((*a, za), (*b, zb), (*q, tb), (*p, ta), tint)
            continue
        def edge(k, u, lift=0):
            f, g = along(a, p, k), along(b, q, k)
            zf, zg = za+(ta-za)*k, zb+(tb-zb)*k
            x, y = along(f, g, u)
            return x, y, zf+(zg-zf)*u+lift
        for j in range(rows):
            k, l = j/rows, (j+1)/rows
            up = (ta-za)/rows
            m.quad(edge(k, 0), edge(k, 1), edge(k, 1, up), edge(k, 0, up), tint)
            m.quad(edge(k, 0, up), edge(k, 1, up), edge(l, 1), edge(l, 0), tint)
        wide = hypot(q[0]-p[0], q[1]-p[1])
        c = aisle/wide
        lift = (ta-za)/rows+.05
        m.quad(edge(0, 0, lift), edge(0, c, lift), edge(1, c, lift), edge(1, 0, lift), CONCRETE)
        m.quad(edge(0, .5-c/2, lift), edge(0, .5+c/2, lift), edge(1, .5+c/2, lift), edge(1, .5-c/2, lift), CONCRETE)
    if base is not None:
        for s, flipside in ((stations[0], True), (stations[-1], False)):
            a, za, p, ta = s
            face = [(*a, base), (*p, base), (*p, ta), (*a, za)]
            m.quad(*(face[::-1] if flipside else face), CONCRETE)


def band(m, line, low, high, tint):
    """Vertical strip. The visible side is to the right of the walk."""
    for (a, z0, z1), (b, y0, y1) in zip([(p, l, h) for p, l, h in zip(line, low, high)],
                                        [(p, l, h) for p, l, h in zip(line[1:], low[1:], high[1:])]):
        m.quad((*a, z0), (*b, y0), (*b, y1), (*a, z1), tint)


def flat(m, inner, outer, z, tint):
    for a, b, p, q in zip(inner, inner[1:], outer, outer[1:]):
        m.quad((*a, z), (*b, z), (*q, z), (*p, z), tint)


def football(m, z):
    white = "f4f2e6"
    apron = [(-32.2, 58.9), (-32.2, -36)] + [polar(a, 32.2) for a in range(190, 351, 16)] + [(32.2, -36), (32.2, 58.9)]
    m.cap(apron, z, turf("2f8160"))
    z += .07
    for j in range(10):
        y = (j-5)*9.144
        m.quad((-24.38, y, z), (24.38, y, z), (24.38, y+9.144, z), (-24.38, y+9.144, z),
               turf("4c8a43" if j % 2 else "437d3d"))
    for s in (-1, 1):
        m.box(0, s*50.292, z-.05, 48.76, 9.144, .05, turf("3a7038"), bottom=False)
    z += .07
    def line(x, y, w, d):
        m.quad((x-w/2, y-d/2, z), (x+w/2, y-d/2, z), (x+w/2, y+d/2, z), (x-w/2, y+d/2, z), white)
    for s in (-1, 1):
        line(s*25.2, 0, 1.6, 112.9)
        line(0, s*55.7, 48.8, 1.6)
    for j in range(-10, 11):
        if m.detail or j % 2 == 0:
            line(0, j*4.572, 48.8, .3 if abs(j) < 10 else .42)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for x in (-23.7, -6.1, 6.1, 23.7):
                    line(x, j*.9144, .75, .16)
    gold = "ecd06c"
    for s in (-1, 1):
        y = s*54.86
        m.wire((0, y+s*2, z), (0, y+s*2, z+2.6), .16, gold)
        m.wire((0, y+s*2, z+2.6), (0, y, z+3.05), .14, gold)
        m.wire((-2.82, y, z+3.05), (2.82, y, z+3.05), .12, gold)
        for x in (-2.82, 2.82):
            m.wire((x, y, z+3.05), (x, y, z+13), .1, gold)


def ramps(m):
    """Paved service gaps either side of the north boxes."""
    paving = "bdb9b0"
    m.quad((*at(148, 331.5), .36), (*at(155, 331.5), .36), (*at(155, 352), .36), (*at(148, 352), .36), paving)
    m.quad((*at(204, 331.5), .36), (*at(216.6, 331.5), .36), (*at(216.6, 352), .36), (*at(204, 352), .36), paving)
    band(m, [at(119, 352), at(155, 352)], [0, 0], [8, 3.6], CONCRETE)
    band(m, [at(204, 352), at(217, 352)], [0, 0], [2.4, 3], CONCRETE)


def bowl(m):
    angles = [360, 348, 336, 324, 312, 300, 288, 276, 264, 252, 240, 228, 216, 204, 192, 180]
    # Continuous lower benches on three sides, from field wall to the walkway.
    lower = []
    for y in (330, 311, 293, 275, 257):
        lower.append((at(213, y), 1.3, at(242, y), 11.8))
    for a in angles:
        r = 31.8+11.2*max(0, sin(radians(360-a)))**2   # covered apron at the south
        lower.append((polar(a, r), 1.3+(r-31.8)*.27, polar(a, 61), 11.6))
    for y in (257, 275, 293, 311, 330, 352):
        lower.append((at(149.2, y), 1.3, at(120, y), 11.6))
    deck(m, lower, 17, base=0)
    front = [s[0] for s in lower]
    band(m, front, [-.6]*len(front), [s[1] for s in lower], "36423f")
    curve = [polar(a, 30.6) for a in angles]
    inner = [s[0] for s in lower[5:5+len(angles)]]
    # The dark apron stays blank.
    for a, b, p, q, s, t in zip(curve, curve[1:], inner, inner[1:], lower[5:], lower[6:]):
        m.quad((*a, .45), (*b, .45), (*q, t[1]+.02), (*p, s[1]+.02), "30353a")
    # Walkway, then the upper deck from the club to the south-west gate.
    back = [s[2] for s in lower]
    def out(p, d):
        if p[1] >= CY:
            return p[0]+(d if p[0] > 0 else -d), p[1]
        k = hypot(p[0]-CX, p[1]-CY)
        return CX+(p[0]-CX)*(k+d)/k, CY+(p[1]-CY)*(k+d)/k
    rim = [out(p, 3) for p in back]
    flat(m, back, rim, 11.65, CONCRETE)
    # West rim beneath the press box.
    west = rim[-7:]
    band(m, west, [4]*7, [13]*7, CONCRETE)
    band(m, west[::-1], [11.65]*7, [13]*7, CONCRETE)

    crest = {360: (86, 24.2), 348: (86, 24), 336: (84.5, 23.4), 324: (79.5, 21.7), 312: (79.5, 21.4),
             300: (80, 21), 288: (80.5, 20.4), 276: (81.5, 20.3), 264: (82.2, 20.4), 252: (82.6, 20.7),
             240: (85, 21.3), 228: (86, 21.6), 216: (86.3, 21.8), 204: (86.5, 22), 194: (86.5, 22.2)}
    upper = [(at(244, y), 13, at(267, y), 24.2) for y in (318, 298, 278, 258)]
    upper += [(polar(a, 63.5), 12.9, polar(a, r), z) for a, (r, z) in crest.items()]
    deck(m, upper, 13, flip=1, base=6)
    lip = [s[0] for s in upper]
    band(m, lip, [11.6]*len(lip), [13.4]*len(lip), "d5b985")
    # Entry portals open from the walkway.
    for i, s in enumerate(upper[1:-1]):
        if m.detail or i % 2 == 0:
            a, z, p, t = s
            x, y = along(a, p, .16)
            m.box(x, y, 12.2, 3, 3.4, 3.2, DARK, _face(a, p), bottom=False)
    # Outside wall of the horseshoe, brick bays between concrete piers.
    tail = upper[7:]
    line = [s[2] for s in tail]
    tops = [s[3] for s in tail]
    line_in = [along(s[2], s[0], .015) for s in tail]
    band(m, line[::-1], [7]*len(line), [t+1.1 for t in tops[::-1]], CONCRETE)
    band(m, line_in, tops, [t+1.1 for t in tops], CONCRETE)
    walk = line[::-1]
    for i, (a, b) in enumerate(zip(walk, walk[1:])):
        w = m.wall(a, b)
        n = 3
        h = min(tops[::-1][i], tops[::-1][i+1])
        for j in range(n):
            s = w.length*(j+.5)/n
            if m.detail or j == 1:
                w.panel(s, 9, w.length/n-1.5, h-11.9, STONE if j == 1 else brick("93584a"), .06)
            if m.detail:
                w.box(w.length*j/n, 9, .8, .55, h-8.6, CREAM, .2)
                if j != 1:
                    lamp = occupied("rim", i, j)
                    w.panel(s, 14.2, 1.8, 2.5, window("4c5355") if lamp else glass("3a444a"), .13)
        if i % 2 == 1:
            w.panel(w.length/2, 9, 4.2, 6.3, DARK, .2)
    # Blank ribbon display on short posts above the crest.
    start = [s for s in upper[4:]]
    strip = [along(s[2], s[0], .03) for s in start]
    low = [s[3]+1.35 for s in start]
    band(m, strip, low, [z+1.15 for z in low], display("314a63"))
    band(m, strip[::-1], low[::-1], [z+1.15 for z in low[::-1]], DARK)
    if m.detail:
        for p, z in zip(strip, low):
            m.box(*p, z-1.4, .25, .25, 1.4, STEEL)


def _face(a, b):
    from math import atan2
    return atan2(b[1]-a[1], b[0]-a[0])


def scoreboard(m):
    """The 2024 south display, about 35.7 by 12.2 m, on four outer columns."""
    span = [270+12.2*(1-2*i/6) for i in range(7)]
    face = [polar(a, 83.2) for a in span]
    rear = [polar(a, 85.5) for a in span]
    lo, hi = 24.4, 36.6
    n = len(span)
    band(m, face, [lo]*n, [hi]*n, display("49657a"))
    back = rear[::-1]
    band(m, back, [lo]*n, [lo+1.3]*n, "272b2e")
    band(m, back, [lo+1.3]*n, [hi-1.7]*n, metal("858b8e"))
    band(m, back, [hi-1.7]*n, [hi+.5]*n, metal("cfd0cc"))
    flat(m, face, rear, hi+.5, "b9bbb8")
    band(m, face, [hi]*n, [hi+.5]*n, DARK)
    flat(m, face[::-1], rear[::-1], lo, DARK)
    for a, b in ((face[-1], rear[-1]), (rear[0], face[0])):
        m.quad((*a, lo), (*b, lo), (*b, hi+.5), (*a, hi+.5), DARK)
    for a in (259, 266, 274, 281):
        m.box(*polar(a, 85), 9, .9, .9, 15.6, "2c3033", radians(a), top=False, bottom=False)
    for i in (0, 4):
        w = m.wall(back[i], back[i+2])
        w.panel(w.length/2, lo+3.2, 9.1, 4.7, display("41505c"), .45)
    w = m.wall(back[2], back[4])
    w.panel(w.length/2, lo+1.3, w.length*.94, 9.2, metal("c4c7c6"), .4)


def light_bank(m, a, b, base, top, rows=3):
    """Floodlight rack on slender posts. Lamps look left of the walk."""
    w = m.wall(b, a)
    n = 4 if m.detail else 2
    for i in range(n):
        x, y = w.xy(w.length*(i+.5)/n)
        m.box(x, y, base, .4, .4, top-base, STEEL, w.angle)
    size = rows*.95
    w.box(w.length/2, top-size, w.length, .5, size, STEEL)
    for j in range(rows):
        if m.detail:
            count = round(w.length/1.3)
            for i in range(count):
                w.panel(w.length*(i+.5)/count, top-size+.17+j*.95, .85, .62, lit("fff3d6"), .3)
        else:
            w.panel(w.length/2, top-size+.3+j*.95, w.length*.97, .35, lit("fff3d6"), .3)
    m.light(*w.xy(w.length/2, 2), top-size/2, 20, "fff0d0")


def press_box(m):
    x0, x1, y0, y1 = 110, 120.6, 240, 300
    m.prism(rect(x0, x1, y0, y1), 5, 28.8, CONCRETE, cap=False)
    e = m.wall(at(x1, y0), at(x1, y1))
    for j in range(6):
        e.panel(30, 12.75+j*2.7, 58.6, 1.9, curtain("33434d"), .08)
    count = 14 if m.detail else 5
    for i in range(count+1):
        e.box(30*2*i/count*.985+.45, 11.8, .4, .5, 17, CREAM if i in (0, count) else "8a8d8b", .15)
    # Roof falls towards the field, with a short slope behind the ridge.
    a, b, c, d = at(121.8, 239.3), at(121.8, 300.7), at(109.4, 300.7), at(109.4, 239.3)
    p, q = at(114.5, 239.3), at(114.5, 300.7)
    m.quad((*a, 28.8), (*b, 28.8), (*q, 32.6), (*p, 32.6), TILE)
    m.quad((*c, 29.6), (*d, 29.6), (*p, 32.6), (*q, 32.6), TILE)
    for y, s in ((240, 1), (300, -1)):
        f = [(*at(110, y), 28.8), (*at(120.6, y), 28.8), (*at(114.5, y), 32.4), (*at(110, y), 29.7)]
        m.quad(*(f if s > 0 else f[::-1]), CONCRETE)
    m.prism(rect(103, 109.3, 291, 300), 5, 35.2, CONCRETE, ROOF)
    m.prism(rect(103.4, 108.7, 291.4, 295.6), 35.2, 37.8, CONCRETE, ROOF)
    for y, top in ((314, 54.6), (209.3, 49.4)):
        x, yy = at(99, y)
        m.column(x, yy, 6, .55, top-7, STEEL, 8, .32)
        light_bank(m, (x+.8, yy+2.6), (x+.8, yy-2.6), top-7, top, 7)


def east_side(m):
    """Club and suite building of 2003, with an open concourse below."""
    front = ring((270.2, 318), (270.2, 281), (270, 262), (268, 240), (266, 221),
                 (262, 206), (256, 194), (251.5, 185.5))
    rear = ring((294, 318), (294, 281), (294, 262), (292.4, 240), (287.6, 221),
                (285, 206), (282.3, 192), (278, 174))
    inset = [along(b, a, .24) for a, b in zip(front, rear)]
    south = ring((258, 175.5))
    n = len(front)
    # Recessed base, then the two suite storeys hanging above it.
    m.prism(inset+south+front[::-1], 6, 23.5, "77665b", cap=False)
    m.prism(rear+south+front[::-1], 22.6, 38.4, ROSE, cap=False, bottom=True)
    # Field front. Two glazed bands, stepped back under a cream parapet.
    tops = [41.4]*n
    band(m, front, [38.4]*n, tops, CREAM)
    proud = [along(a, b, -.006) for a, b in zip(front, rear)]
    for lo, hi, tint in ((24, 28.4, CREAM), (28.4, 31.4, curtain("3d5564")), (31.4, 34.6, CREAM),
                         (34.6, 37.6, curtain("3d5564")), (37.6, 41.4, CREAM)):
        band(m, proud, [lo]*n, [hi]*n, tint)
    if m.detail:
        for a, b in zip(proud, proud[1:]):
            w = m.wall(a, b)
            k = max(2, round(w.length/4.4))
            for i in range(k):
                for z in (28.4, 34.6):
                    w.panel(w.length*(i+.5)/k, z, .16, 3, "d9d2c3", .05)
    # Flat equipment roof beside the long tiled slope on the street side.
    eave = [along(b, a, -.02) for a, b in zip(front, rear)]
    ridge = [along(b, a, .22) for a, b in zip(front, rear)]
    inner = [along(b, a, .5) for a, b in zip(front, rear)]
    flat(m, inner[::-1], front[::-1], 41, ROOF)
    for i in range(n-1):
        m.quad((*ridge[i], 43.3), (*ridge[i+1], 43.3), (*eave[i+1], 38.4), (*eave[i], 38.4), TILE)
        m.quad((*inner[i], 41), (*inner[i+1], 41), (*ridge[i+1], 43.3), (*ridge[i], 43.3), TILE)
    # The middle rises another storey above the press and club level.
    crown = ring((270.4, 281), (270.2, 262), (268.2, 240), (266.4, 221.5), (287, 221.5), (291.6, 240), (293.4, 262), (293.4, 281))
    m.prism(crown, 38, 46.2, CREAM, ROOF)
    band(m, [along(a, b, -.004) for a, b in zip(crown[:4], crown[4:][::-1])], [42]*4, [44.6]*4, curtain("3d5564"))
    # Street front. Paired windows in a rose stone grid between cream belts.
    street = rear[::-1]
    for i, (a, b) in enumerate(zip(street, street[1:])):
        w = m.wall(a, b)
        k = max(2, round(w.length/6.2))
        for z in (22.6, 30.4, 37.6):
            w.panel(w.length/2, z, w.length, .75, CREAM, .1)
        for j, z in enumerate((25.1, 32.8)):
            openings(m, w, z, 3.5, k*2, 1.55, ("street", i, j), frame=None)
        if m.detail:
            for j in range(k+1):
                w.panel(w.length*j/k, 22.6, .42, 15.5, CREAM, .12)
        # Steel frame around the open concourse.
        for j in range(k if m.detail else max(1, k//2)):
            c = k if m.detail else max(1, k//2)
            x, y = w.xy(w.length*(j+.5)/c, -.6)
            m.box(x, y, 6, .75, .75, 16.8, "656865", w.angle, top=False, bottom=False)
        if m.detail:
            w.box(w.length/2, 17.6, w.length, .4, .55, "656865", -.6)
            for j in range(0, k-1, 2):
                p, q = w.pt(w.length*(j+.5)/k, 18, -.6), w.pt(w.length*(j+1.5)/k, 22.6, -.6)
                m.beam(p, q, .2, "656865", 4)
    # Twin gabled towers frame the tall limestone entry.
    for y0, y1, x1, ridge_z in ((234.4, 246.4, 295.4, 53.6), (256.2, 267.6, 295.9, 53.4)):
        m.prism(rect(280.5, x1, y0, y1), 6, 49.2, STONE, cap=False)
        gable(m, 280.5, x1, y0, y1, 49.2, ridge_z, STONE)
        w = m.wall(at(x1, y0), at(x1, y1))
        for j, z in enumerate((27.5, 34.4, 43.2)):
            openings(m, w, z, 2.6, 2, 1.15, ("tower", y0, j), 3.2, 8.8, frame=CREAM)
    m.prism(rect(281, 294.6, 246.4, 256.2), 6, 48.4, ROSE, cap=False)
    gable(m, 281, 294.6, 246.4, 256.2, 48.4, 50.6, ROSE, "y", 0)
    mid = m.wall(at(294.6, 246.4), at(294.6, 256.2))
    openings(m, mid, 31.4, 5, 2, 1.9, "mid", 1.8, 8, frame=CREAM)
    mid.box(4.9, 29.6, 7, 1.6, 1.1, CREAM, .8)
    mid.box(4.9, 38.8, 5, 1.4, 1, CREAM, .7)
    m.prism(rect(290, 297.2, 243, 259.6), 6, 27.4, CREAM, "d7ccb8")
    gate = m.wall(at(297.2, 243), at(297.2, 259.6))
    gate.panel(8.3, 7, 7.6, 17.8, brick("9a6250"), .06)
    gate.arch(8.3, 7.6, 4.3, 15, window("55584f"), .14, 10 if m.detail else 5)
    if m.detail:
        for x in (-.75, .75):
            gate.panel(8.3+x, 7.6, .14, 14, CREAM, .19)
        for z in (11, 14.5, 18):
            gate.panel(8.3, z, 4.3, .14, CREAM, .2)
        for s in (2.2, 14.4):
            for z in (10, 15, 20):
                gate.panel(s, z, .95, 1.9, glass("3f5058"), .1)
    # Taller bays at the ends of the curve.
    m.prism(rect(277.4, 294.6, 309.6, 319), 6, 45.6, STONE, cap=False)
    gable(m, 277.4, 294.6, 309.6, 319, 45.6, 49.2, STONE)
    w = m.wall(at(294.6, 309.6), at(294.6, 319))
    for j, z in enumerate((13, 19, 26, 33, 39.5)):
        openings(m, w, z, 2.7, 2, 1.4, ("north bay", j), 2, 7.4, frame=CREAM)
    end = ring((255.4, 186), (257.8, 175.2), (270.4, 173.6), (272.2, 182.4), (263, 186.6))
    m.prism([end[0], end[1], end[2], end[3], end[4]], 6, 45.4, STONE, cap=False)
    a, b, c, d, e = [(*p, 45.4) for p in end]
    p, q = (*at(258.4, 181.4), 49.4), (*at(270, 178), 46.6)
    for tri in ((a, b, p), (b, c, q), (b, q, p), (c, d, q), (d, e, q), (e, p, q), (e, a, p)):
        m.tri(*tri, TILE)
    w = m.wall(end[1], end[2])
    for j, z in enumerate((13, 19, 26, 33, 39)):
        openings(m, w, z, 2.7, 3, 1.4, ("south bay", j), 1.6, w.length-1.6, frame=CREAM)
    # Roof plant and the two field light racks.
    m.prism(rect(273.5, 280.4, 241, 254), 46.2, 50, STEEL, ROOF)
    light_bank(m, at(280.2, 286), at(280.2, 310), 41, 50.6)
    light_bank(m, at(267.6, 195), at(274, 215.5), 41, 50.4)


def champions(m):
    """North-east corner complex and the small stand set into its terrace."""
    arc = [(238.8, 355), (242.5, 349.5), (245.8, 344), (248, 338), (249.2, 328.5)]
    m.prism(ring((240, 384), (237.6, 361), *arc, (274, 328.5), (274, 384)), -4, 28.3, STONE, cap=False)
    m.cap(ring((240, 374), (237.6, 361), *arc, (274, 328.5), (274, 374)), 28.35, "d2c8b5")
    low = ring((237.6, 361), *arc)
    for i, (a, b) in enumerate(zip(low, low[1:])):
        w = m.wall(a, b)
        w.panel(w.length/2, 27.4, w.length, 1.5, CREAM, .12)
        for j, z in enumerate((16.6, 22.2)):
            openings(m, w, z, 3.4, 2, 1.9, ("arc", i, j), frame=CREAM)
        # Terrace parapet
        w.box(w.length/2, 28.3, w.length, .35, 1.1, STONE)
    # North range with the long tiled ridge.
    m.prism(rect(241, 279, 372.8, 385), -4, 30, STONE, cap=False)
    gable(m, 241, 279, 372.8, 385, 30, 34.6, STONE, over=.4, at_=377)
    # West pavilion, turned towards the field.
    pavilion = ring((222, 366.5), (236.4, 355.6), (243.6, 366.4), (243.6, 386), (227, 386))
    m.prism(pavilion, -4, 33, STONE, cap=False)
    c = (*at(234.6, 372), 37.8)
    n = (*at(236.4, 382), 38.4)
    ring3 = [(*p, 33) for p in pavilion]
    s = (*along(pavilion[0], pavilion[1], .5), 36.4)
    a, b, d, e, f = ring3
    m.tri(a, b, s, STONE)
    for tri in ((b, d, c), (b, c, s), (d, e, n), (d, n, c), (e, f, n), (f, a, c), (f, c, n), (a, s, c)):
        m.tri(*tri, TILE)
    w = m.wall(pavilion[0], pavilion[1])
    for i in range(3):
        w.panel(4.6+i*4.4, 17, 2.9, 10, window("55584f") if i == 1 else glass("2f3e47"), .1)
        if m.detail:
            for z in (20.2, 23.5):
                w.panel(4.6+i*4.4, z, 2.9, .2, CREAM, .16)
    w.panel(w.length/2, 14.9, w.length, .7, CREAM, .1)
    # East range, its taller corner towers and the lower street gallery.
    m.prism(rect(273, 288.4, 343, 373), -4, 30, STONE, cap=False)
    gable(m, 273, 288.4, 343, 373, 30, 34.5, STONE, "y", .3, 282.5)
    m.prism(rect(288.4, 292, 343, 373), -4, 14, CREAM, "d7ccb8")
    m.prism(rect(288.4, 290, 343, 373), 14, 19.6, CREAM, "d7ccb8")
    m.prism(rect(273, 290.4, 328, 343), -4, 36, STONE, cap=False)
    gable(m, 273, 290.4, 328, 343, 36, 39.2, STONE)
    m.prism(rect(290.4, 294, 328, 339), 4, 17.4, CREAM, "d7ccb8")
    m.prism(rect(278.4, 291.6, 373.4, 387.4), -4, 41, STONE, cap=False)
    peak = (*at(285, 380.4), 44.4)
    crown = [(*p, 41) for p in rect(277.8, 292.2, 372.8, 388)]
    for a, b in zip(crown, crown[1:]+crown[:1]):
        m.tri(a, b, peak, TILE)
    walls = [("ne", (279, 385), (243.6, 385), 8, (3, 8, 13, 18, 24)), ("nw", (243.6, 386), (227, 386), 4, (3, 8, 13, 18, 24, 29)),
             ("w", (227, 386), (222, 366.5), 4, (3, 8, 13, 18, 24, 29)), ("e", (290, 343), (290, 373), 8, (15.6,)),
             ("g", (292, 343), (292, 373), 8, (8.2,)), ("se", (290.4, 328), (290.4, 343), 4, (20, 26, 31.5)),
             ("s", (273, 328), (290.4, 328), 4, (14, 20, 26, 31.5)), ("s2", (250, 328.5), (273, 328.5), 6, (16.5, 22.2)),
             ("te", (291.6, 373.4), (291.6, 387.4), 3, (3, 9, 15, 21, 27, 34)), ("tn", (291.6, 387.4), (278.4, 387.4), 3, (3, 9, 15, 21, 27, 34)),
             ("u", (288.4, 343), (288.4, 373), 8, (22.6, 26.4)), ("p", (294, 328), (294, 339), 3, (8.4, 13))]
    for key, a, b, k, floors in walls:
        w = m.wall(at(*a), at(*b))
        for z in floors:
            openings(m, w, z, 2.5, k, 1.75, (key, z), .8, w.length-.8, frame=CREAM)
    # Link to the club building.
    m.prism(rect(281, 287, 319, 328), 27.6, 31.4, CREAM, "d7ccb8", bottom=True)
    # Fan of benches on a tall concrete base.
    near = [(217, 351), (219.5, 344), (223, 338), (226.5, 333.5), (229.5, 330)]
    fan = ring((219, 356), (232, 353.8), (239.6, 347.6), (244.6, 339.6), (246, 330.5))
    toe = ring((216, 349), (215.4, 343), (215.4, 338), (215.6, 334), (216.5, 330.5))
    stations = [(a, z, b, 14.6) for a, z, b in zip(toe[::-1], (6, 6.4, 7.6, 9.4, 11.4), fan[::-1])]
    deck(m, stations, 11, flip=1, aisle=.9)
    m.prism(toe[::-1]+fan, -4, 5.8, CONCRETE, cap=False)
    outer = toe[::-1]
    band(m, outer[::-1], [5.8]*5, [z+.9 for z in (11.4, 9.4, 7.6, 6.4, 6)], CONCRETE)
    band(m, [fan[0], toe[0]], [5.8]*2, [15.2, 12.3], CONCRETE)
    band(m, [toe[-1], fan[-1]], [5.8]*2, [6.9, 15.2], CONCRETE)
    m.cap(ring((219, 356), (232, 353.8), (239.6, 347.6), (244.6, 339.6), (246, 330.5), (249.2, 330.5),
               (248, 338), (245.8, 344), (242.5, 349.5), (238.8, 355), (236.4, 355.6), (226, 363.4))[::1], 13.6, CONCRETE)
    band(m, ring((226, 363.4), (219, 356)), [-2]*2, [14]*2, CONCRETE)
    w = m.wall(at(215.4, 343), at(215.4, 338))
    w.panel(2.5, 0, 3.2, 3.4, DARK, .1)


def north_end(m):
    """Dal Ward center and the low end-zone boxes."""
    for x0, x1, side in ((144, 167.6, -1), (190.4, 212, 1)):
        c = 163.6 if side < 0 else 194.6
        ring_ = rect(x0, x1, 360, 386)
        m.prism(ring_, -1, 17, STONE, cap=False)
        # Asymmetric gables fall towards the outer sides.
        inside, outside = (x1, x0) if side < 0 else (x0, x1)
        for y, s in ((360, 1), (386, -1)):
            f = [(*at(x0, y), 17), (*at(x1, y), 17), (*at(x1, y), 17.2 if side > 0 else 23.3),
                 (*at(c, y), 25.2), (*at(x0, y), 17.2 if side < 0 else 23.3)]
            f = f if s > 0 else f[::-1]
            for i in range(1, 4):
                m.tri(f[0], f[i], f[i+1], STONE)
        lo, hi = 359.4, 386.6
        o = outside+side*.6
        q = [(*at(o, lo), 16.9), (*at(c, lo), 25.4), (*at(c, hi), 25.4), (*at(o, hi), 16.9)]
        m.quad(*(q if side < 0 else q[::-1]), TILE)
        q = [(*at(c, lo), 25.4), (*at(inside, lo), 23.4), (*at(inside, hi), 23.4), (*at(c, hi), 25.4)]
        m.quad(*(q if side < 0 else q[::-1]), TILE)
        wall = [(*at(inside, 360), 17), (*at(inside, 386), 17), (*at(inside, 386), 23.4), (*at(inside, 360), 23.4)]
        m.quad(*(wall if side < 0 else wall[::-1]), STONE)
        w = m.wall(at(x0, 360), at(x1, 360))
        for j, z in enumerate((6.4, 11, 15.8)):
            openings(m, w, z, 2.5, 5, 2, ("dal", x0, j), 1.6, w.length-1.6, frame=CREAM)
        w = m.wall(at(x1, 386), at(x0, 386))
        for j, z in enumerate((7, 12)):
            openings(m, w, z, 2.4, 5, 1.8, ("dal n", x0, j), 1.6, w.length-1.6, frame=CREAM)
        for p, q in (((x0, 386), (x0, 360)),) if side < 0 else (((x1, 360), (x1, 386)),):
            w = m.wall(at(*p), at(*q))
            for j, z in enumerate((6.4, 11.6)):
                openings(m, w, z, 2.4, 5, 1.8, ("dal side", x0, j), 1.6, w.length-1.6, frame=CREAM)
        m.prism(rect(*((165, 168) if side < 0 else (190, 193)), 358.6, 361.2), 17, 27.4, STONE, CREAM)
    # Middle range and north gallery.
    m.prism(rect(167.6, 190.4, 360, 374), 1, 20.6, STONE, ROOF)
    m.prism(rect(167.6, 190.4, 374, 384), 1, 19, STONE, cap=False)
    gable(m, 167.6, 190.4, 374, 384, 19, 23, STONE, over=.2, at_=377)
    m.prism(rect(168.6, 189.4, 365.4, 368.6), 20.6, 23.4, STEEL, ROOF)
    m.prism(rect(154.6, 202.6, 386, 390), -1, 16, STONE, "d7ccb8")
    w = m.wall(at(202.6, 390), at(154.6, 390))
    openings(m, w, 9.6, 3.6, 11, 2.7, "gallery", .8, w.length-.8, frame=CREAM)
    # Balconied front above the boxes.
    m.prism(rect(155, 204, 352.6, 360), -1, 18.4, STONE, "d7ccb8")
    w = m.wall(at(155, 352.6), at(204, 352.6))
    for j, z in enumerate((8, 13)):
        openings(m, w, z, 3.2, 12, 2.7, ("balcony", j), .8, w.length-.8, frame=CREAM)
    for z in (7.1, 12, 17.7):
        w.panel(w.length/2, z, w.length, .65, CREAM, .16)
    # The older north display, measured in the survey.
    x0, x1 = 171, 188.4
    m.prism(rect(x0, x1, 358.6, 360), 22.6, 30.6, DARK, bottom=True)
    b = m.wall(at(x0, 358.6), at(x1, 358.6))
    b.panel(b.length/2, 23.5, b.length-.6, 6.7, display("49657a"), .06)
    for x in (173, 186.4):
        m.box(*at(x, 359.4), 18, .7, .7, 4.8, STEEL, bottom=False)
    for x in (174, 178, 182, 186):
        flagpole = at(x, 361)
        m.column(*flagpole, 20.6, .09, 15.6, "ece8da", 6, .05)
    # Three groups of boxes and benches.
    for i, (u, v) in enumerate(((155, 168), (168, 191), (191, 204))):
        stations = [(at(v, 333), 1.2, at(v, 351), 7), (at(u, 333), 1.2, at(u, 351), 7)]
        rows = 9 if i != 1 else 7
        for j in range(rows if m.detail else 1):
            n = rows if m.detail else 1
            k, l = j/n, (j+1)/n
            y0, y1 = 333+18*k, 333+18*l
            za, zb = 1.2+5.8*k, 1.2+5.8*l
            tint = seats("5a5c5a") if i == 1 else seats("d8d3c5")
            a, b = at(u, y0), at(v, y0)
            c, d = at(v, y1), at(u, y1)
            if m.detail:
                m.quad((*a, za), (*b, za), (*b, zb), (*a, zb), CONCRETE)
                m.quad((*a, zb), (*b, zb), (*c, zb), (*d, zb), tint)
            else:
                m.quad((*a, za), (*b, za), (*c, zb), (*d, zb), tint)
        if m.detail:
            for x in (u, v):
                m.box(*at(x, 342), 0, .5, 18, 3, CONCRETE, bottom=False)
    m.quad((*at(155, 333), -.5), (*at(204, 333), -.5), (*at(204, 333), 1.3), (*at(155, 333), 1.3), "36423f")
    m.quad((*at(155, 351), 7), (*at(204, 351), 7), (*at(204, 352.6), 7), (*at(155, 352.6), 7), CONCRETE)
    for x, s in ((155, -1), (204, 1)):
        q = [(*at(x, 333), -.5), (*at(x, 352.6), -.5), (*at(x, 352.6), 7), (*at(x, 351), 7), (*at(x, 333), 1.2)]
        q = q if s > 0 else q[::-1]
        for i in range(1, 4):
            m.tri(q[0], q[i], q[i+1], CONCRETE)


def build(m):
    football(m, .38)
    ramps(m)
    bowl(m)
    scoreboard(m)
    press_box(m)
    east_side(m)
    champions(m)
    north_end(m)
