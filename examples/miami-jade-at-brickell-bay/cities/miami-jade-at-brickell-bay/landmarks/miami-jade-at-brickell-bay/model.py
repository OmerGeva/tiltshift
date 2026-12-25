"""Jade at Brickell Bay. Local -Y faces Brickell Bay Drive, +Y faces the bay."""
from math import cos, sin, tau
from art import glass, leaf, metal, pavers, warm, water

def front(x):
    """Bayside glass line. It runs parallel to the slanted seawall."""
    return 37.0 + .184*x


PLACE = dict(
    name="Jade at Brickell Bay", at=[-80.189335, 25.760271], angle=-103.2, group="attraction",
    view=[0, 2, 74, 17.6, 60, 246], detail=60,
    replace=[[(-37.6, -36.6), (37.6, -36.6), (37.9, front(37.9)+1.6), (-37.9, front(-37.9)+1.6)]],
    lot=dict(ground=[(-40.6, -51), (40.6, -51), (40.6, front(40.6)+10.4), (-40.6, front(-40.6)+10.4)],
             surface="plaza"))

WHITE, SHADE = "f3f1ea", "dcdcd6"
ROOF = "cfd0cb"
RAIL = glass("58aaa7")
PANE = glass("3f7d88")
DEEP = glass("35607a")
DARK = metal("5b6265")
SCREEN = metal("aab1b1")
SAIL = metal("8d989c")
TRAVERTINE = pavers("e6dccb")
SLATE = "8b8e8d"
HEDGE = leaf("5f8a45")
ROOM = warm("789a97")

FLOORS = [25.5+2.968*k for k in range(38)]      # last slab at 135.3 m
LOW = [8.9, 11.9, 14.9, 18.0, 21.7]
TOP = 143.1


def flip(points, s):
    """Mirror about the tower axis and keep the outline counterclockwise."""
    return points if s > 0 else [(-x, y) for x, y in points[::-1]]


def slab(m, edge, z, rail=True, thick=.34):
    """One balcony plate. The first and last points of the edge touch the wall."""
    pairs = list(zip(edge, edge[1:]))
    for a, b in pairs:
        m.quad((*a, z-thick), (*b, z-thick), (*b, z), (*a, z), WHITE)
        if rail:
            m.quad((*a, z), (*b, z), (*b, z+1.06), (*a, z+1.06), RAIL)
    if m.detail:
        m.cap(edge, z, SHADE)
        soffit(m, edge, z-thick)


def soffit(m, ring, z):
    c = ring[0]
    for a, b in zip(ring[1:], ring[2:]):
        m.tri((*c, z), (*b, z), (*a, z), WHITE)


def occupied(level, bay, side):
    n = (level*7919 + bay*104729 + side*15485863 + 31) & 0xffffffff
    n = ((n ^ n >> 13)*1274126177) & 0xffffffff
    return (n ^ n >> 16) % 100 < 13


def bays(m, a, b, z0, z1, n, side, floors, posts=True, tint=PANE):
    """Full-height glazing with white posts and a few occupied rooms."""
    w = m.wall(a, b)
    w.panel(w.length/2, z0, w.length, z1-z0, tint, 0)
    step = w.length/n
    if posts and m.detail:
        for i in range(1, n):
            w.panel(i*step, z0, .34 if i % 2 else .16, z1-z0, WHITE, .05)
    for k, z in enumerate(floors):
        for i in range(n):
            if z0 <= z and z+2.5 < z1 and occupied(k, i, side):
                w.panel((i+.5)*step, z+.12, step*.74, 2.25, ROOM, .1)


def plain(m, a, b, z0, z1, tint=WHITE):
    m.quad((*a, z0), (*b, z0), (*b, z1), (*a, z1), tint)


def tower(m):
    levels = LOW + FLOORS
    # Closed plan of the glass and walls, one mirrored half at a time.
    for s in (1, -1):
        def run(a, b):
            return flip([a, b], s)
        k = 0 if s > 0 else 5
        # Street side: the wall of small kitchen windows and the curved wing.
        plain(m, *run((18.5, -34.8), (22.6, -34.8)), 0, 147.3)
        bays(m, *run((22.6, -34.8), (30.5, -34.4)), 0, 139.2, 3, 1+k, levels)
        plain(m, *run((22.6, -34.8), (30.5, -34.4)), 139.2, 147.3)
        bays(m, *run((30.5, -34.4), (36.2, -31.8)), 0, 142.6, 2, 2+k, levels)
        bays(m, *run((36.2, -31.8), (36.2, -25.2)), 0, 142.6, 2, 3+k, levels)
        plain(m, *run((36.2, -25.2), (35, -24.4)), 0, 142.6)
        # End wall, two solid blades with a strip of glass between.
        plain(m, *run((35, -24.4), (35, -19.4)), 0, 147.5)
        plain(m, *run((35, -19.4), (35, -17.2)), 0, 147.5, DEEP)
        plain(m, *run((35, -17.2), (35, -13.6)), 0, 147.5)
        bays(m, *run((35, -13.6), (35, -10.8)), 21, 142.6, 1, 4+k, levels, tint=DEEP)
        # Bay side.
        bays(m, *run((35, -10.8), (28.4, -8.6)), 21, 142.6, 3, 5+k, levels)
        bays(m, *run((22, -11.4), (20, -11.4)), 21, TOP, 1, 6+k, levels, False, DEEP)
        bays(m, *run((20, -11.4), (10.6, -10.5)), 21, 146.7, 4, 7+k, levels)
        bays(m, *run((9, -10.4), (.8, -10.2)), 21, TOP, 4, 8+k, levels)
        bays(m, *run((.8, -31.4), (9.05, -31.4)), 0, TOP, 4, 9+k, levels)
        plain(m, *run((17.55, -32), (18.5, -32)), 0, 147, PANE)

        def solid(x0, y0, x1, y1, z0, z1, tint=WHITE, cap=None):
            m.box(s*(x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, tint, top=cap or tint, bottom=False)

        # White structural blades and fins.
        solid(22, -14.8, 28.4, -7.5, 21, 149.1, cap=ROOF)
        solid(9, -13.5, 10.6, -7.9, 21, 150.4)
        m.prism(flip([(9.05, -33), (17.55, -33.95), (17.55, -26), (9.05, -26)], s), 0, 154.8, WHITE, ROOF)

        # Curved balconies. Coarser arcs remain in the overview at every floor.
        if m.detail:
            west = [(22.4, -34.8), (22.4, -36.7), (27.6, -36.5), (32.6, -35.2), (38, -33.1),
                    (37.4, -30.6), (37.4, -28), (38, -25.4), (35.2, -24.6)]
            east = [(35.1, -11.6), (38, -9.6), (34.8, -7.75), (31.4, -6.6), (25.8, -6.1), (25.8, -7.5)]
        else:
            west = [(22.4, -36.7), (38, -33.4), (38, -25.4)]
            east = [(38, -9.6), (32.4, -6.8), (25.8, -6.1)]
        for z in LOW + FLOORS + [139.2]:
            slab(m, flip(west, s), z)
            if z not in (LOW[-1], 139.2) and z > 21:
                slab(m, flip(east, s), z)
        for z in (139.2, TOP):
            short = [(31.2, -9.4), (31.2, -6.6), (25.8, -6.1), (25.8, -7.5)]
            slab(m, flip(short, s), z)
        if m.detail:
            for z in LOW[1:] + FLOORS:
                for x in (19.5, 21.2):
                    a, b = run((x-.48, -34.8), (x+.48, -34.8))
                    m.wall(a, b).panel(.48, z+1, .96, 1.25, PANE, .05)
            # Expressed piers of the street wings.
            for x, y in ((25.1, -34.9), (30.4, -34.6)):
                m.box(s*x, y, 0, .75, .7, 142.6, WHITE, top=False, bottom=False)
            m.box(s*32, -9.75, 21, .8, .7, 121.6, WHITE, top=False, bottom=False)
        if m.detail:
            for z in LOW[1:-1] + FLOORS + [139.2]:
                slab(m, flip([(.8, -31.4), (.8, -33.85), (9.05, -33.4), (9.05, -31.4)], s), z)
        for z in FLOORS + [139.2, TOP]:
            outer = [(20.6, -11.4), (20.2, -9.4), (15.4, -8.85), (10.6, -8.5), (10.6, -10.5)]
            inner = [(9, -10.4), (9, -8.35), (.8, -8.0), (.8, -10.2)]
            if not m.detail:
                outer = [(20.2, -9.4), (10.6, -8.5)]
            slab(m, flip(outer, s), z)
            if z < TOP and m.detail:
                slab(m, flip(inner, s), z)

        # Roof tiers, all taken from the survey.
        m.cap(flip([(0, -31.4), (9.05, -31.4), (18.5, -34.8), (30.5, -34.4), (36.2, -31.8), (36.2, -25.2),
                    (35, -24.4), (35, -10.8), (28.4, -8.6), (22, -11.4), (20, -11.4), (0, -10.2)], s), 142.6, ROOF)
        solid(28.4, -24.5, 35, -14.5, 142.6, 147.5, cap=ROOF)
        solid(30.4, -32, 33, -24.5, 142.6, 147.1, cap=ROOF)
        solid(18.5, -34.8, 30.5, -30, 142.6, 147.3, cap=ROOF)
        solid(21.8, -33, 29.3, -29.9, 147.3, 150.4, cap=ROOF)
        solid(17.5, -30, 28.4, -19.5, 142.6, 153.1, cap=ROOF)
        solid(9.05, -26.2, 17.6, -17, 142.6, 153.1, cap=ROOF)
        solid(10.6, -11.8, 20, -9.4, 146.7, 147.2, metal("a4adad"))
        solid(2.95, -24.4, 6.95, -17.4, 150, 157.3, SHADE, ROOF)
        # The opening through the top of each bayside blade.
        a, b = run((27.6, -7.5), (25.6, -7.5))
        m.wall(a, b).panel(1, 144.2, 2, 3.1, DARK, .04)
        crown_sail(m, s)

    if not m.detail:
        # The central bays share one plate per floor behind the white fins.
        for z in LOW[1:-1] + FLOORS + [139.2]:
            slab(m, [(-9.05, -33.4), (9.05, -33.4)], z)
        for z in FLOORS + [139.2]:
            slab(m, [(9, -8.2), (-9, -8.2)], z)

    # Centre of the crown.
    m.box(0, -21, 142.6, 18.2, 13.4, 7.4, WHITE, top=ROOF, bottom=False)
    m.box(0, -32.4, 146.5, 18.2, 1.9, .9, WHITE)
    m.box(0, -32.5, 0, 1.6, 2.8, 149.3, WHITE, bottom=False)
    m.box(0, -10.6, 21, 1.6, 5.4, 129.4, WHITE, bottom=False)
    m.box(0, -9.8, 147.3, 21.2, 2.4, 3.1, WHITE)
    if m.detail:
        for s in (1, -1):
            m.box(s*4.6, -8.57, 149, 5.6, .06, .28, DARK, bottom=False)
            a, b = flip([(10.6, -33.18), (16, -33.78)], s)
            m.wall(a, b).panel(2.7, 152.6, 5.4, .3, DARK, .05)
    ring = [(12.2*cos(tau*i/28), -21+5.85*sin(tau*i/28)) for i in range(28)]
    if not m.detail:
        ring = ring[::2]
    for (a, b), (c, d) in zip(ring, ring[1:]+ring[:1]):
        z, w = (159.7+1.8*(x/12.2)**2 for x in (a, c))
        m.quad((a, b, 149), (c, d, 149), (c, d, w), (a, b, z), metal("d5d9d8"))
        m.quad((c*.97, (d+21)*.95-21, 149), (a*.97, (b+21)*.95-21, 149),
               (a*.97, (b+21)*.95-21, z), (c*.97, (d+21)*.95-21, w), SCREEN)
        m.quad((a, b, z), (c, d, w), (c*.97, (d+21)*.95-21, w), (a*.97, (b+21)*.95-21, z), WHITE)
        if m.detail:
            for h in (152.6, 154.2, 155.8, 158.4):
                m.quad((a*1.004, b, h), (c*1.004, d, h), (c*1.004, d, h+.3), (a*1.004, b, h+.3), SCREEN)
    m.box(.77, -16.2, 149, .2, .2, 15.9, metal("d6d9da"), bottom=False)


def crown_sail(m, s):
    """Pointed metal canopy rising from the oval screen to the end of the roof."""
    def z(x):
        return 156.9 + .1*max(0, (x-8)/3) + 1.55*max(0, (x-14)/14.4)**1.5
    stations = [(8, -15, -27), (13, -15.5, -26.3), (18, -16.3, -24.6), (23, -17.8, -22.6), (28.4, -19.9, -20.3)]
    if not m.detail:
        stations = stations[::2]
    for (x, a, b), (u, c, d) in zip(stations, stations[1:]):
        for h, up in ((0, True), (-.45, False)):
            ring = [(s*x, b), (s*u, d), (s*u, c), (s*x, a)]
            p = [(*q, z(abs(q[0]))+h) for q in ring]
            if up != (s > 0):
                p = p[::-1]
            m.quad(*p, SAIL if up else DARK)
        for p, q in (((x, b), (u, d)), ((u, c), (x, a))):
            p, q = flip([p, q], s)
            m.quad((*p, z(abs(p[0]))-.45), (*q, z(abs(q[0]))-.45), (*q, z(abs(q[0]))), (*p, z(abs(p[0]))), SAIL)
    for x, y in ((14.5, -17.6), (14.5, -24), (20.5, -20.5)):
        if m.detail:
            m.beam((s*x, y, 153), (s*(x+4), -20.4, z(x+4)-.45), .16, DARK, 4)
            m.beam((s*x, y, 153), (s*x, y, z(x)-.45), .16, DARK, 4)


# Left and right edge of every bayside balcony, in metres from the tower axis.
BAYS = [(-37, -31.3), (-30, -21.6), (-20.4, -12.1), (-10.4, -3.4), (3.6, 12), (14, 20.7), (22.4, 29), (30.9, 37)]


def podium(m):
    west = -11.5
    lower = [(-37, west), (37, west), (37, front(37)), (-37, front(-37))]
    upper = [(-37, west), (37, west), (37, 21), (33.6, 21), (33.6, front(33.6)-3.6),
             (-33.6, front(-33.6)-3.6), (-33.6, 21), (-37, 21)]
    m.prism(lower, 0, 18, WHITE, TRAVERTINE)
    m.prism(upper, 18, 21.3, WHITE, TRAVERTINE)

    # Set-back top homes behind an open white frame.
    a, b = (33.6, front(33.6)-3.6), (-33.6, front(-33.6)-3.6)
    bays(m, (a[0], a[1]+.05), (b[0], b[1]+.05), 18, 21, 24, 21, [18.2], m.detail)
    for a, b in (((37, 21), (37, front(37))), ((37, front(37)), (-37, front(-37))), ((-37, front(-37)), (-37, 21))):
        w = m.wall(a, b)
        w.box(w.length/2, 20.6, w.length, .9, .55, WHITE, -.45)
    edges = [-37] + [(p[1]+q[0])/2 for p, q in zip(BAYS, BAYS[1:])] + [37]
    for x in edges:
        if abs(x) > .3:
            m.box(x*.985, front(x)-1.9, 18, 1.1, 3.4, 2.7, WHITE, bottom=False)
    # Bayside homes: tall glass, white cross walls and sail-shaped balconies.
    for i, (l, r) in enumerate(BAYS):
        w = m.wall((r, front(r)), (l, front(l)))
        for z, h in ((3.1, 5.4), (9.2, 2.4), (12.2, 5.3)):
            w.panel(w.length/2, z, w.length, h, glass("4a99a1"), .05)
            if m.detail:
                for j in range(1, 5):
                    w.panel(w.length*j/5, z, .12, h, WHITE, .09)
                if h > 4:
                    w.panel(w.length/2, z+2.7, w.length, .16, WHITE, .1)
            for j in range(3):
                if occupied(int(z), j, i+30):
                    w.panel(w.length*(j+.5)/3, z+.15, w.length*.26, 2.2, ROOM, .12)
        for z in (8.9, 11.9, 17.95):
            mid, deep = (l+r)/2, (2.3, .5) if i < 4 else (.5, 2.3)
            edge = [(r, front(r)), (r, front(r)+deep[0]), (mid, front(mid)+1.95),
                    (l, front(l)+deep[1]), (l, front(l))]
            if i in (0, 7):      # the corner homes turn onto the side street
                right = [(37, 32.5), (39.2, 35), (39.7, front(39.7)+.6), (36.4, front(36.4)+2.1),
                         (30.9, front(30.9)+2.2), (30.9, front(30.9))]
                left = [(-31.3, front(-31.3)), (-31.3, front(-31.3)+2.2), (-35, front(-35)+1.9),
                        (-39.2, front(-39.2)+.5), (-38.8, 26.5), (-37, 24.5)]
                edge = right if i else left
            slab(m, edge if m.detail else edge[1:-1] if i in (0, 7) else [edge[1], edge[-2]], z)
    # Corner glazing on both ends.
    for a, b, k in (((37, 33), (37, front(37)), 41), ((-37, front(-37)), (-37, 25), 43)):
        w = m.wall(a, b)
        for z, h in ((3.1, 5.4), (9.2, 2.4), (12.2, 5.3)):
            w.panel(w.length/2, z, w.length*.92, h, glass("4a99a1"), .05)

    # Side elevations: louvred parking, three tall pylons and a balcony stack.
    for s in (1, -1):
        lo, hi = (25.2, 31.4) if s > 0 else (14.8, 21.8)
        a, b = flip([(37, lo), (37, hi)], s)
        w = m.wall(a, b)
        bays(m, w.xy(0, .06), w.xy(w.length, .06), 3, 18, 3, 24+s, [3.1, 6.1, 8.9, 11.9, 14.9], m.detail)
        for z in (3.1, 6.1, 8.9, 11.9, 14.9, 17.95):
            edge = [(37, lo), (38.4, lo+.6), (38.8, (lo+hi)/2), (38.4, hi-.6), (37, hi)]
            slab(m, flip(edge if m.detail else [edge[1], edge[-2]], s), z)
        for y in (1.6, 7.5, 13.4):
            m.box(s*34.2, y, 0, 6.8, 3.2, 24, WHITE, top=False, bottom=False)
            m.box(s*34.2, y, 24, 6.7, 3.1, .95, RAIL, top=False, bottom=False)
            m.box(s*34.2, y, 24.95, 6.95, 3.35, .35, WHITE, top=SLATE)
            if m.detail:
                a, b = flip([(37.6, y-.2), (37.6, y+.2)], s)
                m.wall(a, b).panel(.2, 1.5, .4, 21.8, DARK, .04)
        for y, d in ((-4.6, 8.6), (4.55, 2.5), (10.45, 2.5)):
            a, b = flip([(37, y-d/2), (37, y+d/2)], s)
            w = m.wall(a, b)
            w.panel(d/2, 4.6 if y < 0 else 3.4, d*.9, 13.4 if y < 0 else 14.6, DARK, .05)
            if y < 0:      # garage doorway
                w.panel(d/2, 0, 6.2, 3.7, DARK, .06)
            if m.detail:
                for j in range(5):
                    if y > 0 or j:
                        w.panel(d/2, 3.4+j*3, d*.9, 1.7, SCREEN, .1)

    # Glazed lift hall on the axis.
    hall = [(-2.9, 26.8), (3.2, 26.8), (3.2, 39.4), (-2.9, 36.9)]
    m.prism(hall, 0, 26.4, WHITE, SLATE)
    for w in m.walls(hall)[1:]:
        n = max(2, round(w.length/3))
        low = 1 if abs(w.sn) < .7 else 21.6
        for i in range(n):
            w.panel(w.length*(i+.5)/n, low, w.length/n*.8, 25.2-low, DEEP, .05)
        if m.detail and low < 2:
            for j in range(1, 8):
                w.panel(w.length/2, low+j*3, w.length, .22, WHITE, .09)


def garden(m):
    """The recreation deck, seen clearly from every neighboring tower."""
    z = 21.36
    pool = water("35b8c9")
    for ring, tint in (
            ([(18.2, 11.9), (25.6, 11.9), (25.6, 23.2), (18.2, 23.2)], pool),
            ([(7.7, 23.2), (27, 23.2), (27, 31), (7.7, 28.6)], pool),
            ([(-27, 15.4), (-16.9, 15.4), (-16.9, 23), (-27, 20.7)], water("7fd0cc")),
            ([(-3.9, .8), (3.8, .8), (3.8, 20), (-3.9, 20)], water("40585a"))):
        if m.detail:
            cx, cy = (sum(p[i] for p in ring)/4 for i in (0, 1))
            if tint is not pool:
                m.cap([(cx+(x-cx)*1.08, cy+(y-cy)*1.08) for x, y in ring], z, "c3bcae")
        m.cap(ring, z+.06, tint)
    walk = [(-33.4, front(-33.4)-6), (33.4, front(33.4)-6), (33.4, front(33.4)-3.8), (-33.4, front(-33.4)-3.8)]
    m.cap(walk, z, SLATE)
    a, b = walk[2], walk[3]
    plain(m, a, b, 21.3, 22.4, RAIL)
    for x, y, w, d, h in ((-18.2, .6, 12.6, 7.6, 4), (15.8, -1.2, 16, 5.4, 4), (33.6, 23.4, 5.6, 4.6, 3.8),
                          (-6.6, 14, 2, 11, .8), (7, 10, 2, 9, .8), (-10, 25.5, 4.4, 2.6, .7)):
        m.box(x, y, 21.3, w, d, h, HEDGE if x != -10 else leaf("a8577c"), bottom=False)
    for x, y in ((-7.5, 18.2), (-8.8, 10.6), (-8.1, 4.4), (8.8, 19.2), (8.2, 10.9), (8.5, 4.7)):
        m.tree(x, y, 21.3, 11.6, "palm")
    if m.detail:
        for x, y in ((-11.5, 6.6), (-15, 6.6), (-18.5, 6.6), (12.6, 7.6), (15.4, 17), (11.8, 17)):
            m.box(x, y, 23.6, 2.7, 2.7, .12, WHITE)
            for i in (-1, 1):
                m.box(x+i*1.2, y+1.2, 21.3, .1, .1, 2.3, WHITE, top=False, bottom=False)
        for i in range(8):
            m.box(28.6, 13.4+i*1.25, 21.3, 1.9, .62, .4, "6b6862", bottom=False)
            m.box(-25.8+i*1.2, 25.2+i*.1, 21.3, .62, 1.9, .4, "6b6862", bottom=False)
    for x, y in ((21.9, 18), (17, 26), (-22, 19), (0, 10)):
        m.light(x, y, 22, 6, "8fdcd8")


def grounds(m):
    # Raised private terraces between the bayside homes and the public baywalk.
    for l, r in ((-37, -3), (3.4, 38)):
        ring = [(l, front(l)), (r, front(r)), (r, front(r)+8.2), (l, front(l)+8.2)]
        m.prism(ring, 0, 2.5, WHITE, TRAVERTINE)
        a, b = ring[2], ring[3]
        w = m.wall(a, b)
        w.box(w.length/2, 2.5, w.length, 1.1, .75, HEDGE, -.7)
        if m.detail:
            w.panel(w.length/2, .1, w.length, 1.1, HEDGE, .06)
            for i in range(1, 4):
                t = i/4
                x = l+(r-l)*t
                m.box(x, front(x)+4.2, 2.5, .8, 7.4, .9, HEDGE, bottom=False)
    for x in (-33, -24, -14, -4.6, 5, 16, 25, 34.6):
        m.tree(x, front(x)+6.4, 2.5, 9 if abs(x) > 6 else 12, "palm")
    # Street base, planters and the entrance canopy.
    for s in (1, -1):
        m.box(s*23, -37.6, 0, 17.6, 5.6, 3.1, WHITE, top=HEDGE, bottom=False)
        m.box(s*23, -37.9, 5.8, 17, 4, .3, WHITE)
        for x in (15.4, 30.6):
            m.box(s*x, -39.4, 3.1, .5, .5, 2.7, WHITE, top=False, bottom=False)
        m.light(s*5, -43, 4.4, 5.5, "ffd6a0")
    for x, y in ((-33, -49.3), (-26, -49.3), (-19, -49.3), (-13, -49.6), (12.7, -49.7), (30.4, -43.4), (34.6, -45)):
        m.tree(x, y, 0, 8.6, "palm")
    # Private drop-off drive. It climbs about 2 m under the canopy from either side.
    m.box(0, -42, 0, 20, 13, 2.1, SHADE, top=TRAVERTINE, bottom=False)
    m.box(0, -48.1, 2.1, 20, .8, .7, HEDGE, bottom=False)
    for a, b, c, d in (((-31, -47.5), (-10, -47.5), (-10, -40.5), (-31, -40.5)),
                       ((23, -50.6), (10, -47.5), (10, -40.5), (27.4, -47.2))):
        low = [(a, .06), (b, 2.1), (c, 2.1), (d, .06)]
        ring = [(*p, z) for p, z in low]
        if a[0] > 0:
            ring = ring[::-1]
        m.quad(*ring, TRAVERTINE)
        for p, q in ((a, b), (c, d)):
            if a[0] > 0:
                p, q = q, p
            zp, zq = (2.1 if abs(v[0]) == 10 else .06 for v in (p, q))
            m.quad((*p, 0), (*q, 0), (*q, zq), (*p, zp), SHADE)
    m.box(0, -40.8, 7.9, 20, 14.4, .8, WHITE)
    for x in (-8.8, 8.8):
        for y in (-46.8, -39.5):
            m.column(x, y, 2.1, .42, 5.8, WHITE, 10 if m.detail else 5, cap=False)
    w = m.wall((-8.6, -33.95), (8.6, -33.95))
    w.panel(8.6, 2.1, 17.2, 5.8, PANE, 0)
    for i in (1, 2, 4):
        w.panel(17.2*(i+.5)/6, 2.3, 2.4, 3, warm("d8bd8c"), .06)
    if m.detail:
        for i in range(1, 6):
            w.panel(17.2*i/6, 2.1, .18, 5.8, WHITE, .1)


def build(m):
    tower(m)
    podium(m)
    garden(m)
    grounds(m)
