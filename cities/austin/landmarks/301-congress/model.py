"""301 Congress · Austin, Texas."""
from math import sqrt
from art import ashlar, brick, glass, lit_stone, metal, rectangle, turf, warm, window
from architecture import mechanical
from details import shrub

PLACE = {'name': '301 Congress',
 'at': [-97.7430013, 30.2655358],
 'angle': -17.89,
 'group': 'building',
 'view': [-8, -20, 40, 18, 58, 86],
 'detail': 67,
 'replace': [[0, 0, 3, 3]],
 'anchor': [10, -23.15, 95]}

# Heights below are metres above the survey datum on Congress (144.65 m NAVD88).
# The map's smoothed ground at the anchor is 0.58 m higher.
DATUM = -.58
AXIS = -23.15            # ridge of the atrium and tower
A, B, C = 15.1, 12.1, 8.75   # half depths of the three tiers
CLEFT = 2.35
RISE = 3.93
HEAD, PANE = 86.7, 2.38  # top window head and glass height

STONE = ashlar("cfb39b")
SMOOTH = "d8c0a9"
ROSE = ashlar("9a5c4b")
ROSE_DARK = "7c4437"
BLUE = glass("34658e")
DEEP = glass("2b5272")
ROOM = window("426f92")
RIB = metal("b9c4c8")
MEMBRANE = "dedbd2"
TAN = "a28d7b"


def west(m, x, lo, hi):
    return m.wall((x, hi), (x, lo))


def east(m, x, lo, hi):
    return m.wall((x, lo), (x, hi))


def rooms(m, w, bays, heads, seed, height=PANE, out=.13):
    """The same scattered occupied rooms in both levels of detail."""
    for i, head in enumerate(heads):
        for j, (a, b) in enumerate(bays):
            k = (i*37+j*59+i*j*11+seed*23) % 101
            if k < 15:
                n = max(2, round((b-a)/1.6))
                pane = (b-a)/n
                span = 1 if k % 3 else 2
                s = a+pane*(k % (n-span+1)+span/2)
                w.panel(s, head-height, pane*span-.1, height, ROOM, out)


def strips(m, w, lo, hi, piers, heads, seed, width=.95):
    """Horizontal glass set between granite spandrels and broad piers."""
    for head in heads:
        w.panel((lo+hi)/2, head-PANE, hi-lo, PANE, BLUE, .06)
    foot, top = heads[-1]-PANE, heads[0]
    for s in piers:
        w.panel(s, foot-.1, width, top-foot+.2, SMOOTH, .15)
    stops = [lo]+[v for s in piers for v in (s-width/2, s+width/2)]+[hi]
    bays = [(a, b) for a, b in zip(stops[::2], stops[1::2]) if b-a > .7]
    rooms(m, w, bays, heads, seed)
    if m.detail:
        for a, b in bays:
            n = max(2, round((b-a)/1.6))
            for j in range(1, n):
                for head in heads:
                    w.panel(a+(b-a)*j/n, head-PANE, .085, PANE, RIB, .19)


def heads(first, last):
    return [HEAD-RISE*k for k in range(first, last+1)]


def coping(m, a, b, roof, h=.85, t=.42, paint=SMOOTH):
    """Parapet inside the wall line from a to b."""
    w = m.wall(a, b)
    w.box(w.length/2, roof, w.length, t, h, paint, -t/2)


def gable(m, x, half, eave, foot=None, cut=None):
    """End pane under a 45 degree skylight."""
    peak = eave+half
    y = AXIS
    if foot is None:
        m.tri((x, y-half, eave), (x, y+half, eave), (x, y, peak), DEEP)
        return
    # The pane widens above the sloping shoulders beside the cleft.
    m.quad((x, y-cut, foot), (x, y+cut, foot), (x, y+cut, peak-cut), (x, y-cut, peak-cut), DEEP)
    m.tri((x, y-cut, peak-cut), (x, y+cut, peak-cut), (x, y, peak), DEEP)
    for s in (-1, 1):
        m.quad((x, y+s*cut, foot+70), (x, y+s*half, foot+70), (x, y+s*half, eave),
               (x, y+s*cut, peak-cut), DEEP)


def lattice(m, x, peak, end, step, count):
    """Glazing bars parallel to both rakes. 'end' gives where each one stops."""
    for k in range(1, count+1):
        c = k*step
        for s in (-1, 1):
            m.wire((x, AXIS-s*c/2, peak-c/2), (x, AXIS+s*end(c), peak-c-end(c)), .055, RIB)


def skylight(m, x0, x1, half, eave, step, seed):
    """Gridded pitched glass with a pale ridge and curb."""
    y, peak = AXIS, eave+half
    for s in (-1, 1):
        m.quad((x0, y+s*half, eave), (x1, y+s*half, eave), (x1, y, peak), (x0, y, peak), DEEP)
        n = round((x1-x0)/step)
        def line(u, v, t, k):
            """A flat rib just clear of the slope."""
            d = half*(1-t)
            return (u, y+s*(d+k/sqrt(2)), eave+half*t+k/sqrt(2))
        if m.detail:
            for i in range(n+1):
                u = x0+(x1-x0)*i/n
                a, b = max(x0, u-.055), min(x1, u+.055)
                m.quad(line(a, 0, 0, .06), line(b, 0, 0, .06), line(b, 0, 1, .06), line(a, 0, 1, .06), RIB)
            for t in (.2, .4, .6, .8):
                m.quad(line(x0, 0, t-.008, .08), line(x1, 0, t-.008, .08),
                       line(x1, 0, t+.008, .08), line(x0, 0, t+.008, .08), RIB)
        # Edge beams along the rake, visible from Congress and Brazos.
        for u in (x0, x1):
            m.beam((u, y+s*half, eave), (u, y, peak), .17, RIB, 4)
    m.box((x0+x1)/2, y, peak-.05, x1-x0, .34, .17, RIB)


def shoulder(m, x0, x1, side, foot):
    """One end pier of the top tier, with the inner corner cut at 45 degrees."""
    def y(d):
        return AXIS+side*d
    prof = [(CLEFT, foot), (C, foot), (C, 88.95), (4.95, 88.95), (CLEFT, 86.35)]
    for x in (x0, x1):
        p = [(x, y(d), z) for d, z in prof]
        for i in range(1, 4):
            m.tri(p[0], p[i], p[i+1], STONE)
    for (a, za), (b, zb) in zip(prof[1:], prof[2:]+prof[:1]):
        m.quad((x0, y(a), za), (x1, y(a), za), (x1, y(b), zb), (x0, y(b), zb),
               STONE if za != zb and b == a or b == CLEFT == a else SMOOTH)


def tower(m):
    base = 13.4
    x0, x1 = -15., 38.5
    m.prism(rectangle((x0+x1)/2, AXIS, x1-x0, 2*A), base, 68.3, STONE, MEMBRANE)
    # The Brazos end of the middle tier is split by the cleft as well.
    mid = [(-18, AXIS-B), (41, AXIS-B), (41, AXIS-CLEFT), (x1, AXIS-CLEFT),
           (x1, AXIS+CLEFT), (41, AXIS+CLEFT), (41, AXIS+B), (-18, AXIS+B)]
    m.prism(mid, base, 80.1, STONE, MEMBRANE)
    m.prism(rectangle((x1-18)/2, AXIS, x1+18, 2*C), 80.1, 88.05, STONE, MEMBRANE)
    for a, b in ((-21, -18), (x1, 43.9)):
        for side in (-1, 1):
            shoulder(m, a, b, side, base)

    pitch = (x1-x0)/8
    grid = [x0+pitch*i for i in range(9)]
    for side in (-1, 1):
        def long(half, a, b, piers, hs, seed, lo=.04, hi=.04):
            y = AXIS+side*half
            w = m.wall((a, y), (b, y)) if side < 0 else m.wall((b, y), (a, y))
            f = (lambda u: u-a) if side < 0 else (lambda u: b-u)
            ends = sorted((f(a+lo), f(b-hi)))
            strips(m, w, *ends, sorted(f(u) for u in piers), hs, seed)
        t = 7 if side < 0 else 41
        # Glass wraps each outside corner and stops short of each inside one.
        long(A, x0, x1, grid[1:-1], heads(5, 18), t)
        long(B, -18, 41, grid, heads(2, 4), t+3)
        long(C, -21, 43.9, grid, heads(0, 1), t+5)
        long(B, -18, x0, [], heads(5, 18), t+9, hi=.55)
        long(B, x1, 41, [], heads(5, 18), t+11, lo=.45)
        long(C, -21, -18, [], heads(2, 18), t+13, hi=.55)
        long(C, 41, 43.9, [], heads(2, 18), t+15, lo=.55)

        def end(x, front, inner, outer, hs, seed, gap):
            a, b = sorted((AXIS+side*inner, AXIS+side*outer))
            w = (west if front else east)(m, x, a, b)
            # Distance along the wall from the inside corner.
            near = (side > 0) != front
            lo, hi = (gap, w.length-.04) if near else (.04, w.length-gap)
            strips(m, w, lo, hi, [], hs, seed)
            return w, near
        for x, y, z, front in ((x0, -18, -21, True), (x1, 41, 43.9, False)):
            q = t+(17 if front else 31)
            end(x, front, B, A, heads(5, 18), q, .5)
            end(y, front, C, B, heads(2, 18), q+2, .5)
            w, near = end(z, front, CLEFT, C, heads(1, 18), q+4, 1.6)
            # Top pane follows the cut corner.
            def p(d, h, out=.06):
                s = d-CLEFT
                return w.pt(s if near else w.length-s, h, out)
            sill = HEAD-PANE
            m.quad(p(3.95, sill), p(C-.04, sill), p(C-.04, HEAD), p(5.35, HEAD), BLUE)
            m.tri(p(3.95, sill), p(5.35, HEAD), p(3.95, HEAD-1.4), BLUE)
            if m.detail:
                for d in (5.55, 7.15):
                    m.quad(p(d-.04, sill, .1), p(d+.04, sill, .1), p(d+.04, HEAD, .1), p(d-.04, HEAD, .1), RIB)
        # Low parapets on every terrace.
        y = AXIS+side*A
        for half, a, b, roof in ((A, x0, x1, 68.3), (B, -18, 41, 80.1), (C, -18, x1, 88.05)):
            y = AXIS+side*half
            coping(m, *((a, y), (b, y))[::1 if side < 0 else -1], roof, .9)
        for x, d0, d1, roof, front in ((x0, B, A, 68.3, 1), (x1, B, A, 68.3, 0),
                                       (-18, C, B, 80.1, 1), (41, C, B, 80.1, 0)):
            lo, hi = sorted((AXIS+side*d0, AXIS+side*d1))
            coping(m, *(((x, hi), (x, lo)) if front else ((x, lo), (x, hi))), roof, .9)

    # Glass runs down both clefts and out along the roof as one skylight.
    for x, front, foot in ((-18.06, True, 16.6), (x1+.06, False, base)):
        gable(m, x, 4.7, 89, foot=foot, cut=CLEFT)
        w = (west if front else east)(m, x, AXIS-CLEFT, AXIS+CLEFT)
        for s in (.05, 1.57, 2.35, 3.13, 4.65) if m.detail else (2.35,):
            w.panel(s, foot, .09, 87-foot, RIB, .09)
        if m.detail:
            for k in range(19):
                for h in (HEAD-RISE*k, HEAD-RISE*k-1.5):
                    if h > foot:
                        w.panel(CLEFT, h, 4.7, .08, RIB, .07)
            lattice(m, x+(-.12 if front else .12), 93.7, lambda c: (9.7-c)/2, 2.2, 3)
        for k in (3, 8, 12):
            w.panel(1.96 if front else 2.74, HEAD-RISE*k-PANE, .7, PANE, ROOM, .05)
    skylight(m, -18.06, x1+.06, 4.7, 89, 1.9, 1)
    if m.detail:
        for u, d in ((-9, 6.6), (12, -6.6), (27, 6.6)):
            m.box(u, AXIS+d, 88.05, 1.1, .8, .55, "a7a8a4", bottom=False)


def arcaded(m, w, bays, seed, *, skip=()):
    """Red base, black canopies with pointed heads and two window storeys."""
    step = w.length/bays
    w.panel(w.length/2, -1.5, w.length, 6.0, ROSE, .05)
    w.panel(w.length/2, 4.5, w.length, .75, "3c3a3b", .1)
    for j in range(bays):
        s = (j+.5)*step
        if j in skip:
            continue
        shop = warm("6d5842") if (j*5+seed) % 4 == 0 else glass("2c3a42")
        w.panel(s, .35, step*.68, 3.1, shop, .09)
        a, b = w.pt(s-step*.34, 3.45, .09), w.pt(s+step*.34, 3.45, .09)
        m.tri(a, b, w.pt(s, 4.4, .09), shop)
        for v in (-.24, .24):
            glow = (j*7+seed+(v > 0)*3) % 6 == 0
            w.panel(s+v*step, 5.95, step*.40, 2.45, ROOM if glow else DEEP, .07)
        if m.detail:
            w.panel(s, .35, .1, 3.1, "4c4644", .13)
            for v in (-.24, .24):
                w.panel(s+v*step, 5.95, .08, 2.45, RIB, .11)
            # Gabled fabric over the opening.
            e, f = w.pt(s-step*.36, 3.35, 1.15), w.pt(s+step*.36, 3.35, 1.15)
            top, tip = w.pt(s, 4.75, .12), w.pt(s, 4.55, 1.15)
            m.quad(e, tip, top, w.pt(s-step*.36, 3.55, .12), "343437")
            m.quad(tip, f, w.pt(s+step*.36, 3.55, .12), top, "343437")
            if j % 2 == 0:
                m.light(*w.pt(s, 2.9, 1.1), 4.2, "ffc98b")


def slits(m, w, bays):
    """Narrow third-storey windows below the podium parapet."""
    step = w.length/bays
    for j in range(bays):
        w.panel((j+.5)*step, 11.0, step*.78, 1.15, DEEP, .06)
        if m.detail:
            w.panel((j+.5)*step, 11.0, .1, 1.15, RIB, .1)


def podium(m):
    s, n = -41.0, -8.05
    # Street storeys step back by a narrow terrace on Congress and Third.
    low = [(-50.8, -37.75), (-48.1, -37.75), (-48.1, s), (50.5, s), (50.5, -37.7),
           (53.2, -37.7), (53.2, -7.3), (-2.4, -7.3), (-2.4, -.4), (-50.8, -.4),
           # Leave room for the recessed entrance.
           (-50.8, -17.95), (-47.5, -17.95), (-47.5, -28.35), (-50.8, -28.35)]
    m.prism(low, -3, 9.2, STONE, TAN)
    m.prism([(-48, AXIS-A), (50.5, AXIS-A), (50.5, n), (-48, n)], 9.2, 13.4, STONE, TAN)
    walls = m.walls(low)
    arcaded(m, walls[2], 15, 1)
    arcaded(m, walls[5], 5, 2, skip=(4,))
    north_front = west(m, -50.8, -17.95, -.4)
    south_front = west(m, -50.8, -37.75, -28.35)
    arcaded(m, north_front, 3, 3)
    arcaded(m, south_front, 2, 5)
    for w in (walls[0], walls[1], walls[3], walls[4]):
        w.panel(w.length/2, -1.5, w.length, 6, ROSE, .05)
    slits(m, m.wall((-48, AXIS-A), (50.5, AXIS-A)), 15)
    slits(m, west(m, -48, AXIS-A, -28.5), 2)
    slits(m, west(m, -48, -17.8, n), 2)
    slits(m, east(m, 50.5, AXIS-A, n), 5)
    for a, b in list(zip(low, low[1:]))[:6]:
        coping(m, a, b, 9.2, 1.0)
    coping(m, (-50.8, -.4), (-50.8, -17.95), 9.2, 1.0)
    coping(m, (-50.8, -28.35), (-50.8, -37.75), 9.2, 1.0)
    for a, b in (((-48, AXIS-A), (-15, AXIS-A)), ((38.5, AXIS-A), (50.5, AXIS-A)),
                 ((50.5, AXIS-A), (50.5, n)), ((50.5, n), (38.5, n)), ((-15, n), (-48, n)),
                 ((-48, n), (-48, -17.8)), ((-48, -28.5), (-48, AXIS-A))):
        coping(m, a, b, 13.4)
    # Atrium roof, then the red gable facing Congress.
    x = -47.9
    gable(m, x, 5.35, 13.45)
    skylight(m, x, -21, 5.35, 13.45, 1.9, 2)
    m.quad((-21.04, AXIS-CLEFT, 13.4), (-21.04, AXIS+CLEFT, 13.4),
           (-21.04, AXIS+CLEFT, 16.45), (-21.04, AXIS-CLEFT, 16.45), DEEP)
    if m.detail:
        lattice(m, x-.1, 18.8, lambda c: 5.35-c, 2.14, 4)
    portal(m)
    # Third-storey roof garden toward Brazos.
    with_garden = [(47.2, -15, 4.6, 9.4), (47.2, -31.5, 4.6, 10.6)]
    for u, v, w, d in with_garden:
        m.box(u, v, 13.4, w, d, .16, "5f8a4c", top=turf("6e9a51"), bottom=False)
        if m.detail:
            for k in (-1, 1):
                shrub(m, u+1.4, v+k*d*.36, 13.6, .85)
                m.box(u-.9, v+k*1.5, 13.56, 1.5, .6, .42, "eee9dc", bottom=False)
            m.light(u, v, 15, 5.2, "ffd19a")
    # Lean-to glass where the podium meets the older shops.
    m.quad((-50.4, -.4, 9.9), (-20, -.4, 9.9), (-20, 2.4, 12.2), (-50.4, 2.4, 12.2), DEEP)
    m.tri((-50.4, -.4, 9.9), (-50.4, 2.4, 12.2), (-50.4, 2.4, 9.9), DEEP)
    m.quad((-50.8, -.4, -3), (-50.8, 2.6, -3), (-50.8, 2.6, 12.2), (-50.8, -.4, 9.9), STONE)
    if m.detail:
        for i in range(17):
            u = -50.4+1.9*i
            m.wire((u, -.4, 9.98), (u, 2.4, 12.28), .05, RIB)
        for u, v in ((-44, -3), (-38, -5), (-30, -3.4)):
            m.box(u, v, 9.2, 1.2, .9, .6, "b9b6ad", bottom=False)


def portal(m):
    """Three receding red frames around the glazed street entrance."""
    def pt(x, d, z):
        return (x, AXIS+d, z)

    def outline(half, spring):
        return [(-half, -2), (-half, spring), (0, spring+half), (half, spring), (half, -2)]
    outer = [(-5.2, -2), (-5.2, 10.1), (0, 15.3), (5.2, 10.1), (5.2, -2)]
    x, back = -51.3, -47.0
    for (a, za), (b, zb) in zip(outer, outer[1:]):
        m.quad(pt(x, a, za), pt(x, b, zb), pt(back, b, zb), pt(back, a, za), ROSE)
    m.quad(pt(back, -5.2, 10.1), pt(back, 5.2, 10.1), pt(back, 5.2, 9.2), pt(back, -5.2, 9.2), ROSE)
    m.tri(pt(back, -5.2, 10.1), pt(back, 0, 15.3), pt(back, 5.2, 10.1), ROSE)
    ring = outer
    for i, (half, spring) in enumerate(((3.75, 7.6), (3.3, 7.35), (2.85, 7.1))):
        inner = outline(half, spring)
        for (a, b, c, d) in zip(ring, ring[1:], inner[1:], inner):
            m.quad(pt(x, *a), pt(x, *b), pt(x, *c), pt(x, *d), ROSE if i == 0 else "8a4f40")
        for a, b in zip(inner, inner[1:]):
            m.quad(pt(x, *a), pt(x, *b), pt(x+.4, *b), pt(x+.4, *a), ROSE_DARK)
        ring = inner
        x += .4
    p = [pt(x, *q) for q in ring]
    pane = warm("6b7a78")
    for i in range(1, 4):
        m.tri(p[0], p[i], p[i+1], pane)
    if m.detail:
        bar = metal("c4c9c7")
        w = west(m, x, AXIS-2.85, AXIS+2.85)
        for s in (.05, 1.42, 2.85, 4.28, 5.65):
            w.panel(s, .25, .11, 6.8 if s != 2.85 else 7.9, bar, .06)
        w.panel(2.85, 3.0, 5.7, .22, bar, .08)
        for k in (-1, 1):
            m.wire(pt(x-.09, -k*2.85, 5.3), pt(x-.09, k*.95, 9.0), .07, bar)
            m.wire(pt(x-.09, k*2.85, 7.1), pt(x-.09, 0, 9.95), .07, bar)
        for k in (-1, 1):
            u, v = -54.4, AXIS+k*6.6
            m.column(u, v, .25, .62, 1.2, metal("aeb3b2"), 4, .98, cap="5b4a3b", phase=.785)
            m.tree(u, v, 1.4, 3.1, "oak")
    m.light(-52.6, AXIS, 4.2, 8, "ffcf96")


def fenestrate(m, w, z, floors, rise, bays, width, height, seed, trim, pane="3b454b"):
    """Dark sashes with a few occupied rooms repeated at both scales."""
    step = w.length/bays
    for i in range(floors):
        for j in range(bays):
            on = (i*29+j*47+seed) % 9 == 0
            s, h = (j+.5)*step, z+i*rise
            w.panel(s, h, width, height, window("55616a") if on else glass(pane), .07)
            if m.detail:
                w.panel(s, h-.16, width+.3, .17, trim, .13)
                w.panel(s, h, .09, height, trim, .11)


def shops(m):
    """Older commercial row, kept simpler than the tower. Facades are interpreted."""
    red, buff, pale = brick("a5654a"), brick("b98a68"), "d9cbb4"
    # Six-storey corner building at Fourth Street.
    m.prism([(-52.1, 29), (-1.4, 29), (-1.4, 44.4), (-52.1, 44.4)], -2, 25.7, buff, MEMBRANE)
    front = west(m, -52.1, 29, 44.4)
    street = m.wall((-1.4, 44.4), (-52.1, 44.4))
    rear = east(m, -1.4, 29, 44.4)
    for w, n, q in ((front, 4, 3), (street, 12, 5), (rear, 4, 8)):
        fenestrate(m, w, 6.9, 5, 3.72, n, 2.3, 2.05, q, pale)
        w.panel(w.length/2, 5.5, w.length, .5, pale, .12)
        for j in range(n):
            w.panel((j+.5)*w.length/n, 1.9, w.length/n*.76, 3.2,
                    warm("7a6247") if (j+q) % 4 == 0 else glass("343c40"), .09)
        w.box(w.length/2, 25.7, w.length, .5, .75, pale, 0)
    for u, v, a, b, h in ((-35.6, 32.4, 3.1, 5.6, 3.7), (-8.4, 32.6, 9.6, 5.4, 3.7), (-9.6, 38.6, 5, 2.6, 2.9)):
        m.box(u, v, 25.7, a, b, h, "cfccc3", bottom=False)
    # Three-storey nineteenth-century front.
    m.prism([(-51.9, 14.9), (-1.7, 14.9), (-1.7, 29), (-51.9, 29)], -2, 16.3, red, MEMBRANE)
    w = west(m, -51.9, 14.9, 29)
    for z, h in ((5.6, .45), (10.3, .3), (15.5, .4)):
        w.panel(w.length/2, z, w.length, h, pale, .15)
    w.box(w.length/2, 16.3, w.length, .7, .95, "8a5140", .1)
    n = 6
    for j in range(n):
        u = (j+.5)*w.length/n
        w.panel(u, 1.5, w.length/n*.78, 3.4, warm("7b6143") if j in (1, 4) else glass("333a3d"), .09)
        for z, h in ((6.5, 3.1), (11.1, 3.6)):
            p = window("55616a") if (j*3+int(z)) % 8 == 1 else glass("39444b")
            if m.detail:
                w.arch(u, z, 1.35, h, p, .08, 6)
                w.panel(u, z, .08, h-.6, pale, .12)
            else:
                w.panel(u, z, 1.35, h-.2, p, .08)
        if j:
            w.box(j*w.length/n, 6, .4, .3, 9.5, "8f543f", .1)
    fenestrate(m, east(m, -1.7, 14.9, 29), 6.4, 2, 4.6, 5, 1.5, 2.2, 4, pale)
    m.box(-30, 21.8, 16.3, 3.2, 7, 2.6, "c9c6bd", bottom=False)
    for u in (-44, -37.4, -22.5):
        m.box(u, 22.4, 16.3, 2.4, 2.4, .35, "c8c5bc", top=glass("303b42"), bottom=False)
    # Two lower storefronts share a shallow ridge.
    ring = [(-52, 2.6), (-15.5, 2.6), (-15.5, 14.9), (-52, 14.9)]
    m.prism(ring, -2, 11.0, buff, False)
    for a, b in ((2.6, 8.2), (14.9, 8.2)):
        m.quad((-51.6, a, 11), (-15.5, a, 11), (-15.5, b, 12), (-51.6, b, 12), MEMBRANE)
    m.tri((-15.5, 2.6, 11), (-15.5, 14.9, 11), (-15.5, 8.2, 12), pale)
    for lo, hi, paint, q in ((2.6, 8.2, "c9b190", 1), (8.2, 14.9, brick("9c5d48"), 2)):
        w = west(m, -52, lo, hi)
        w.box(w.length/2, -2, w.length, .3, 14.5+q*.35, paint, .15)
        w.box(w.length/2, 12.2+q*.35, w.length, .55, .35, pale, .25)
        w.panel(w.length/2, 1.3, w.length*.84, 3.3, warm("846442") if q == 1 else glass("33393b"), .36)
        w.box(w.length/2, 4.9, w.length*.94, 1.5, .16, "4b4a47" if q == 1 else "7e3f35", .95)
        for j in range(3):
            w.panel((j+.5)*w.length/3, 6.7, 1.1, 2.8,
                    window("55616a") if j == q else glass("39444b"), .36)
    m.box(-22, 5.2, 11.4, 5, 3.2, 2.4, "b9b7b0", bottom=False)
    if m.detail:
        for u, v in ((-45.5, 9.6), (-41.8, 5), (-36, 4.6), (-30, 10.8)):
            m.box(u, v, 11.5, 2.3, 1.5, 1.05, "9da09d", bottom=False)
    # Rear rooms on the alley.
    m.prism([(-15.5, 9.6), (-1.6, 9.6), (-1.6, 14.9), (-15.5, 14.9)], -2, 15.4, red, "b9b6ae")
    m.prism([(-15.5, -.4), (-1.6, -.4), (-1.6, 9.6), (-15.5, 9.6)], -2, 9.8, "b7a48e", "b9b6ae")
    fenestrate(m, east(m, -1.6, 9.6, 14.9), 6.4, 2, 4.2, 2, 1.4, 2, 2, pale)
    m.box(-8.3, 12.3, 15.4, 3.6, 2.7, .3, "a9a69e", top=glass("303b42"), bottom=False)


def garage(m):
    """Closed parking structure with offset sloping top decks and a service core."""
    x0, xm, x1, y0, y1, yn = 15.3, 34.3, 53.3, 1.2, 36.2, 44.1
    deck, line = "c0bcb3", "d8c36a"
    south, wall, peak = 17.7, STONE, .95
    m.prism([(x0, -7.3), (48, -7.3), (48, y0), (x0, y0)], -2, south, wall, deck)
    for a, b, z0 in ((x0, xm, 17.6), (xm, x1, 20.9)):
        m.quad((a, y0, z0), (b, y0, z0), (b, y1, 19.35), (a, y1, 19.35), deck)
        m.quad((a, y1, 19.35), (b, y1, 19.35), (b, yn, 19.35), (a, yn, 19.35), deck)
    # Outer walls carry one parapet line above each slope.
    def side(x, z0):
        m.quad((x, y0, -2), (x, y1, -2), (x, y1, 19.35+peak), (x, y0, z0+peak), wall)
        m.quad((x, y1, -2), (x, yn, -2), (x, yn, 19.35+peak), (x, y1, 19.35+peak), wall)
    side(x0, 17.6)
    side(x1, 20.9)
    m.quad((x1, yn, -2), (x0, yn, -2), (x0, yn, 19.35+peak), (x1, yn, 19.35+peak), wall)
    m.quad((xm, y0, 17.6), (x1, y0, 17.6), (x1, y0, 20.9+peak), (xm, y0, 20.9+peak), wall)
    m.quad((48, y0, -2), (x1, y0, -2), (x1, y0, 17.7), (48, y0, 17.7), wall)
    m.tri((xm, y0, 17.6), (xm, y1, 19.35), (xm, y0, 20.9), "a9a49a")
    for face, n in ((east(m, x1, y0, yn), 7), (m.wall((x1, yn), (x0, yn)), 6),
                    (east(m, 48, -7.3, y0), 1), (west(m, x0, y0, yn), 7)):
        step = face.length/n
        face.panel(face.length/2, -1, face.length, 5.6, ROSE, .06)
        for j in range(n):
            s = (j+.5)*step
            face.panel(s, .9, step*.66, 3.0, "6e5a50", .1)
            for i in range(4):
                face.panel(s, 6.0+i*3.25, step*.72, 1.55, "b08f7b", .06)
                if m.detail:
                    face.panel(s, 6.0+i*3.25, step*.72, .14, "8d7160", .1)
    # Cooling units at the north end and the elevator block along the alley.
    m.box(26, 40.4, 19.35, 17.6, 6.6, 2.2, "9b9c98", top="7a7c7a", bottom=False)
    for i in range(4):
        m.column(20+4*i, 40.4, 21.55, 1.45, .3, "50565a", 12 if m.detail else 6)
    m.box(12.9, 2.2, -2, 3.4, 16.8, 25.8, STONE, top=TAN, bottom=False)
    m.box(15.9, .6, 17.6, 2.4, 13.6, 3.4, SMOOTH, top=TAN, bottom=False)
    m.box(7.5, -4, -2, 8.6, 5.2, 7.1, ROSE, top="8d7768", bottom=False)
    if m.detail:
        def z(x, y):
            return (17.6 if x < xm else 20.9)+(19.35-(17.6 if x < xm else 20.9))*(min(y, y1)-y0)/(y1-y0)
        for a, b in ((x0+.4, x0+5.4), (xm-5, xm-.2), (xm+.2, xm+5), (x1-5.4, x1-.4)):
            for i in range(12):
                y = 3+2.75*i
                m.quad((a, y, z(a, y)+.05), (b, y, z(a, y)+.05), (b, y+.13, z(a, y)+.06), (a, y+.13, z(a, y)+.06), line)
        for y in (5, 14, 23, 32):
            m.column(xm, y, 19.3, .09, 5, "76797a", 5)
            m.box(xm, y, 24.3, 1.7, .3, .14, "76797a")
            m.light(xm, y, 23.9, 8, "ffe2b4")


def build(m):
    podium(m)
    tower(m)
    shops(m)
    garage(m)
    # Move from the lidar datum to the map ground at the anchor.
    def drop(p):
        return (p[0], p[1], p[2]+DATUM)
    m.faces = [(drop(a), drop(b), drop(c), paint) for a, b, c, paint in m.faces]
    m.wires = [(drop(a), drop(b), r, paint) for a, b, r, paint in m.wires]
    m.lights = [(x, y, z+DATUM, *rest) for x, y, z, *rest in m.lights]
    m.trees = [(x, y, z+DATUM, *rest) for x, y, z, *rest in m.trees]
