"""Oriole Park at Camden Yards.

Coordinates below are the survey pack's own metres (east, north) with
elevations in metres above datum, exactly as measured from the USGS returns.
settle() moves the finished mesh to PLACE, a node of the ground grid.
"""
from math import atan2, cos, hypot, pi, sin
from art import (along, brick, circle, clay, convex_parts, curtain, display, edges, glass,
                 lit, metal, pavers, rectangle, seats, standing_seam, turf, warm, washed)

HOME = (32, 448, 5.25)
SEAT, STEEL, ROOF = seats("2f5f4b"), metal("2c5148"), standing_seam("3f6f63")
DARK, FASCIA = "203b35", "2b5146"
BRICK, STONE, CONCRETE = brick("b26449"), "ddd0b6", "bfb8a8"
PANE, ROOM = glass("2b3c40"), warm("7d7a62")
TRACK, GRASS, STRIPE, DIRT = clay("a9694b"), turf("4f9150"), turf("62a55c"), clay("b9774f")
WHITE = washed("fffaf0")
FIELD, GRADE, DECK = 5.25, 10.95, 27.75

# Inner edge of the sunscreen roof, from left field around home to right.
ROOFLINE = [(38.6, 536.2), (-14.5, 533), (-56.8, 503), (-50.3, 396), (-47.7, 379),
            (-41.5, 361.5), (-30, 346.5), (-13, 336.8), (6, 333.2), (24, 335.4),
            (39, 340.6), (120, 377.8)]


def ring(d):
    """Parallel to the roof edge, d metres outward, trimmed at the two ends."""
    out = []
    for i, p in enumerate(ROOFLINE):
        segs = [(ROOFLINE[j], ROOFLINE[j+1]) for j in (i-1, i) if 0 <= j < len(ROOFLINE)-1]
        ns = []
        for (x, y), (u, v) in segs:
            s = hypot(u-x, v-y)
            ns.append(((v-y)/s, (x-u)/s))
        if len(ns) == 1:
            n = ns[0]
            q = (p[0]+n[0]*d, p[1]+n[1]*d)
            (x, y), (u, v) = segs[0]
            t = (p[0]-q[0])/(u-x)
            out.append((p[0], q[1]+(v-y)*t))
        else:
            (a, b), (c, e) = ns
            k = d/(1+a*c+b*e)
            out.append((p[0]+(a+c)*k, p[1]+(b+e)*k))
    return out


CLUB, SUITE, UPPER, BACK, EAVE, OUTER = map(ring, (-15, -10, -11, 8, 10.4, 15.5))
# The field wall as rebuilt for 2025, then foul ground counterclockwise.
LAWN = [(-8.5, 387), (-4.5, 379), (-1, 375.7), (5, 374.6), (16.5, 374.5), (37.3, 382.5),
        (54, 391.7), (92, 407.5), (99.7, 405.8), (101.9, 411.2), (100.7, 443.3), (99.8, 464),
        (77.3, 487.8), (66.5, 500.8), (40.3, 500.6), (18, 500.4), (-8.5, 502.3),
        (-14.7, 489.2), (-11.8, 433), (-11.3, 410)]
WALLS = [1]*7+[1.1, 5.8, 6.4, 2.1, 2.1, 2.1, 2.1, 2.1, 2.44, 2.44, 1.1, 1.1, 1]
FRONT = [(40.2, 508, 9), (-10.5, 504, 8.2), (-15.4, 489, 6.3), (-9.9, 396, 6.1), (-9, 386, 6.1),
         (-5.3, 378.5, 6.1), (-1.5, 375, 6.1), (3.5, 374, 6.1), (10, 373.8, 6.1),
         (17, 373.9, 6.1), (27, 377.8, 6.1), (84, 403.3, 6.1), (92, 406.8, 6.2)]
REAR = [(40.2, 519.8, GRADE)]+[(*p, GRADE) for p in ring(-16.5)[1:-1]]+[(96.5, 385.5, GRADE), (100.1, 405.2, GRADE)]
BOWL = [p[:2] for p in REAR]+[(101.9, 411.2), (100.8, 443.4), (113, 447.6), (114, 468),
        (87.5, 498.3), (69.5, 520.5), (40.3, 517.6)]
SITE = OUTER[:-1]+[(120, OUTER[-1][1]), (131, OUTER[-1][1]), (131, 508), (104, 551), (38.6, 551)]


def local(path):
    return [(x-HOME[0], y-HOME[1]) for x, y in path]


PLACE = dict(name="Oriole Park at Camden Yards", at=[-76.62162913, 39.28403528],
             group="sport", order=1, view=[-4, -14, 10, 17.05, 52, 38], detail=110,
             anchor=[-8, -10, 38], replace=[], cut=convex_parts(local(SITE)),
             clear=[local(SITE)])


def quad(m, a, b, c, d, tint, up=None):
    """One face, turned so its visible side looks along 'up'."""
    if up:
        u = [q-p for p, q in zip(a, c)]
        v = [q-p for p, q in zip(b, d)]
        n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
        if sum(p*q for p, q in zip(n, up)) < 0:
            a, b, c, d = d, c, b, a
    m.quad(a, b, c, d, tint)


def band(m, path, z, top, tint, *, inward=False, only=None):
    for i, (a, b) in enumerate(zip(path, path[1:])):
        if only is None or i in only:
            if inward:
                a, b = b, a
            m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def shelf(m, a, b, z, tint, top=None, down=False, only=None):
    top = z if top is None else top
    for i in range(len(a)-1):
        if only is None or i in only:
            quad(m, (*a[i], z), (*a[i+1], z), (*b[i+1], top), (*b[i], top), tint,
                 (0, 0, -1 if down else 1))


def rake(m, front, back, rows, *, aisle=8.4, only=None):
    """Risers and treads between two surveyed lines, crossed by pale aisles."""
    for i in range(len(front)-1):
        if only is not None and i not in only:
            continue
        a, b, p, q = front[i], front[i+1], back[i], back[i+1]
        n = rows if m.detail else 1
        for j in range(n):
            c, d = along(a, p, j/n), along(b, q, j/n)
            e, f = along(a, p, (j+1)/n), along(b, q, (j+1)/n)
            if n == 1:
                m.quad(c, d, f, e, SEAT)
                continue
            m.quad(c, d, (*d[:2], f[2]), (*c[:2], e[2]), DARK)
            m.quad((*c[:2], e[2]), (*d[:2], f[2]), f, e, SEAT)
        if m.detail:
            width = hypot(q[0]-p[0], q[1]-p[1])
            k = max(1, round(width/aisle))
            lift = (p[2]-a[2])/n+.06
            for j in range(k):
                s, h = (j+.5)/k, .55/width
                pts = [along(a, b, s-h), along(a, b, s+h), along(p, q, s+h), along(p, q, s-h)]
                quad(m, *[(x, y, z+(lift if t < 2 else .08)) for t, (x, y, z) in enumerate(pts)],
                     CONCRETE, (0, 0, 1))


def raised(path, z):
    return [(*p, z) for p in path]


def inset(path, d):
    out = []
    for i, (x, y) in enumerate(path):
        (a, b), (c, e) = path[i-1], path[(i+1) % len(path)]
        s, t = hypot(x-a, y-b), hypot(c-x, e-y)
        n, k = ((b-y)/s, (x-a)/s), ((y-e)/t, (c-x)/t)
        g = d/(1+n[0]*k[0]+n[1]*k[1])
        out.append((x+(n[0]+k[0])*g, y+(n[1]+k[1])*g))
    return out


def clip(path, nx, ny, lo, hi):
    for s, limit in ((1, lo), (-1, -hi)):
        out = []
        for p, q in edges(path):
            u, v = s*(p[0]*nx+p[1]*ny)-limit, s*(q[0]*nx+q[1]*ny)-limit
            if u >= 0:
                out.append(p)
            if u*v < 0:
                out.append(along(p, q, u/(u-v)))
        path = out
    return path


def field(m):
    m.cap(LAWN, FIELD, TRACK)
    grass = inset(LAWN, 4.4)
    m.cap(grass, FIELD+.05, GRASS)
    # The returns show the mound at (17.2, 405.7) and the infield 12.5 degrees
    # north of east. Regulation distances complete the diamond.
    a = 12.5*pi/180
    def at(u, v):
        return 7.3+u*cos(a)-v*sin(a), 390.15+u*sin(a)+v*cos(a)
    if m.detail:
        for j in range(-1, 9):
            strip = clip(grass, cos(a), sin(a), 75+j*13.2, 75+j*13.2+6.6)
            if len(strip) > 2:
                m.cap(strip, FIELD+.09, STRIPE)
    mound = at(13.04, 13.04)
    n = 30 if m.detail else 14
    arc = [(mound[0]+28.96*cos(a+t), mound[1]+28.96*sin(a+t))
           for t in (-.36+(pi/2+.72)*i/n for i in range(n+1))]
    m.cap(arc+[at(-1.4, 29), at(-1.4, -1.4), at(29, -1.4)], FIELD+.14, DIRT)
    m.cap([at(1.5, 1.5), at(26.6, 1.5), at(26.6, 26.6), at(1.5, 26.6)], FIELD+.19, GRASS)
    m.cap(circle(*at(0, 0), 3.96, 20 if m.detail else 10), FIELD+.21, DIRT)
    m.column(*mound, FIELD+.19, 2.74, .25, DIRT, 16 if m.detail else 8, 1.3)
    pole = at(0, 101.5), at(96.93, 0)
    for p in pole:
        m.column(*p, FIELD, .2, 24, lit("f0a13c"), 6 if m.detail else 4)
        w = m.wall(at(0, 0), p)
        m.quad(w.pt(1, FIELD+.3, .13), w.pt(w.length, FIELD+.3, .13),
               w.pt(w.length, FIELD+.3, -.13), w.pt(1, FIELD+.3, -.13), WHITE)
    if m.detail:
        for u, v in ((27.43, 0), (27.43, 27.43), (0, 27.43)):
            m.cap(circle(*at(u, v), 3, 14), FIELD+.215, DIRT)
            m.box(*at(u, v), FIELD+.22, .5, .5, .12, WHITE, a, bottom=False)
        m.box(*mound, FIELD+.44, .16, .62, .06, WHITE, a+pi/4, bottom=False)
        for s in (-1, 1):
            m.cap(circle(*at(7.5+6*s, 7.5-6*s-7.5 if s > 0 else 13.5), 1.7, 10), FIELD+.12, DIRT)
    # Walls own the drop from each seating or plaza edge to the track.
    for i, ((p, q), h) in enumerate(zip(edges(LAWN), WALLS)):
        w = m.wall(p, q)
        w.box(w.length/2, FIELD, w.length+.2, .4, h, DARK, .2, top="d88a3e" if h > 2 else "51786c")


def bowl(m):
    rake(m, FRONT, REAR, 8)
    # Setback between the 2025 fence and the seats behind it.
    gap = [(-14.7, 489.2), (-8.5, 502.3), (18, 500.4), (40.3, 500.6), (40.3, 508),
           (-10.5, 504), (-15.4, 489)]
    m.cap(gap[::-1], 7.5, "35564a")
    band(m, [p[:2] for p in FRONT[:3]], 6, 9, DARK, inward=True)
    # Dugout roofs interrupt the front rows.
    for a, b in (((-11.6, 414), (-8.9, 389)), ((15.8, 374.3), (37.2, 382.4))):
        w = m.wall(a, b)
        w.box(w.length/2, FIELD, w.length, 3.1, 2.1, FASCIA, 1.4, top="3f7362")
        if m.detail:
            back = m.wall(b, a)
            back.panel(back.length/2, FIELD+.35, back.length-1, 1.25, "17211f", .2)
    wide = [i for i in range(11) if i not in (5, 6, 7)]
    # Main concourse, recessed in shade below the club and suites.
    band(m, SUITE, GRADE, 15.9, "33433e", inward=True)
    shelf(m, CLUB, SUITE, 15.9, "8d8a7f", down=True)
    band(m, CLUB, 15.9, 17.6, FASCIA, inward=True)
    rake(m, raised(CLUB, 17.6), raised(SUITE, 20), 3, only=wide)
    band(m, SUITE, 20, 23.7, PANE, inward=True, only=wide)
    # Press and suite glazing comes forward behind home plate.
    band(m, CLUB, 17.6, 23.7, PANE, inward=True, only=(5, 6, 7))
    shelf(m, CLUB, UPPER, 23.7, "6a7771", only=(5, 6, 7))
    band(m, UPPER, 23.7, 24.95, FASCIA, inward=True)
    shelf(m, UPPER, SUITE, 23.7, "777a72", down=True)
    rake(m, raised(UPPER, 24.85), raised(BACK, 37), 11, aisle=9.6)
    band(m, BACK, 34, 37.9, FASCIA)
    band(m, BACK, DECK, 34, "3c4c47")
    # LED ribbons, without any lettering or graphics.
    for i in range(11):
        w = m.wall(CLUB[i+1], CLUB[i])
        w.panel(w.length/2, 16.45, w.length, .85, display("35627a"), .09)
        # Occupied suites are a fixed scatter across the glazed storeys.
        line = CLUB if i in (5, 6, 7) else SUITE
        w = m.wall(line[i+1], line[i])
        n = max(1, round(w.length/4.2))
        for j in range(n):
            u = (j+.5)*w.length/n
            if (5*j+3*i) % 7 in (0, 3):
                w.panel(u, 20.7, 2.7, 2.1, ROOM, .06)
            if m.detail:
                w.panel(u+w.length/n/2-.12, 20, .24, 3.7, FASCIA, .1)
    # Closed ends of the three stacked decks.
    for k, normal in ((0, (1, 0, 0)), (-1, (1, 0, 0))):
        s, e, f, u, b, o = (line[k] for line in (SUITE, CLUB, CLUB, UPPER, BACK, OUTER))
        quad(m, (*e, 15.9), (*s, 15.9), (*s, 20), (*e, 17.6), FASCIA, normal)
        quad(m, (*u, 23.7), (*b, 33.8), (*b, 37), (*u, 24.85), FASCIA, normal)
        quad(m, (*s, GRADE), (*o, GRADE), (*o, DECK), (*s, 23.7), BRICK, normal)
        quad(m, (*s, 23.7), (*b, DECK), (*b, 34), (*b, 33.8), "46554f", normal)
    # The brick ends facing the picnic plaza and Eutaw Street.
    for k, turn in ((0, 1), (-1, 0)):
        a, b = SUITE[k], OUTER[k]
        w = m.wall(a, b) if turn else m.wall(b, a)
        for j in range(3):
            s = w.length*(j+.5)/3
            w.arch(s, GRADE, 5.6, 6.9, "26302f", .1, 8 if m.detail else 3)
            w.panel(s, 19.2, w.length/3, .4, STONE, .1)
            if (j > 0) == bool(turn) or j == 1:
                w.panel(s, 20.6, 4.2, 2.6, ROOM if j == 1 else PANE, .1)
    p, q = REAR[-1], FRONT[-1]
    quad(m, (*q[:2], 5), (*p[:2], 5), p, q, CONCRETE, (0, 1, 0))
    p, q = REAR[0], FRONT[0]
    quad(m, (*q[:2], 5), (*p[:2], 5), p, q, CONCRETE, (1, 0, 0))


def canopy(m):
    top, low = 42.35, 41.05
    shelf(m, ROOFLINE, EAVE, top, ROOF, low)
    shelf(m, ROOFLINE, EAVE, top-.75, "49645c", low-.55, down=True)
    band(m, ROOFLINE, top-.75, top, FASCIA, inward=True)
    band(m, EAVE, low-.55, low, FASCIA)
    for k in (0, -1):
        a, b = ROOFLINE[k], EAVE[k]
        quad(m, (*a, top-.75), (*b, low-.55), (*b, low), (*a, top), FASCIA, (1, 0, 0))
    for i in range(11):
        a, b = EAVE[i], EAVE[i+1]
        n = max(1, round(hypot(b[0]-a[0], b[1]-a[1])/(9.4 if m.detail else 24)))
        for j in range(n+(i == 10)):
            t = j/n
            e, r, k = along(a, b, t), along(ROOFLINE[i], ROOFLINE[i+1], t), along(BACK[i], BACK[i+1], t)
            m.beam((*e, DECK), (*e, low-.5), .28, STEEL, 4)
            if m.detail:
                m.beam((*k, 36.6), (*along(k, r, .85), top-.9), .17, STEEL, 3)
                m.beam((*e, 34.4), (*k, 37.2), .15, STEEL, 3)
                if j < n:
                    f = along(a, b, (j+1)/n)
                    m.wire((*e, 34.4), (*f, low-.6), .08, STEEL)
    # Three long light bridges stand over the outer eave.
    for a, b in (((37.4, 544.6), (-13.7, 542.2)), ((-63.4, 451.2), (-57.8, 387.6)),
                 ((22.7, 326), (91.9, 354.8))):
        w = m.wall(b, a)
        n = round(w.length/(6.4 if m.detail else 22))
        for z in (54.2, 56.7):
            m.beam(w.pt(0, z), w.pt(w.length, z), .2, STEEL, 4)
        for j in range(n+1):
            s = w.length*j/n
            if not j % 2 or not m.detail:
                m.beam(w.pt(s, DECK if a[1] < 300 else 40.6), w.pt(s, 56.7), .25, STEEL, 4)
            if m.detail and j < n:
                m.beam(w.pt(s, 54.2 if j % 2 else 56.7), w.pt(s+w.length/n, 56.7 if j % 2 else 54.2),
                       .11, STEEL, 3)
        k = 6
        for j in range(k):
            s = w.length*(j+.5)/k
            width = w.length/k-2.4
            w.box(s, 54.5, width, .4, 2.1, "44544f", .5)
            for row in range(3 if m.detail else 1):
                w.panel(s, 54.65+row*.67, width-.4, .48 if m.detail else 1.7, lit("fff3d8"), .74)
            if m.detail:
                for g in range(1, 6):
                    w.panel(s+width*(g/6-.5), 54.55, .22, 1.95, "44544f", .78)
        m.light(*w.pt(w.length/2, 53, 8), 34, "ffeecb")


def arches(m, w, z, top, *, bay=9.2, seed=0, skip=()):
    """Brick piers, tall concourse arches and paired openings between stone belts."""
    n = max(1, round(w.length/bay))
    step = w.length/n
    c = w.length/2
    for h, size in ((19.6, .42), (top-.75, .75)):
        w.box(c, h, w.length, .32, size, STONE, .16)
    if m.detail:
        w.box(c, z, w.length, .3, .9, STONE, .15)
    for j in range(n):
        s = step*(j+.5)
        wide = min(6.1, step-1.5)
        if m.detail and wide > 2:
            w.arch(s, z, wide+.8, 8.15, STONE, .1, 8)
        w.arch(s, z, wide, 7.7, "26302f", .16, 8 if m.detail else 3)
        if m.detail:
            w.panel(s, z+3.65, wide, .3, STEEL, .22)
            if (j+seed) % 3 == 0:
                w.panel(s, z+.3, wide*.62, 2.5, ROOM, .2)
        for k in (-1, 1):
            tone = ROOM if (3*j+k+seed) % 5 == 0 else PANE
            w.panel(s+k*wide*.27, 21.1, wide*.42, 3.9, tone, .08)
            if m.detail:
                w.panel(s+k*wide*.27, 20.8, wide*.42+.5, .28, STONE, .13)
                w.panel(s+k*wide*.27, 23, wide*.42, .16, STEEL, .13)


def pavilion(m, x, y, width, depth, eave, peak, angle=0, *, gate=False, portal=False):
    """A brick stair tower with a broad green hipped cap."""
    plan = rectangle(x, y, width-1.4, depth-1.4, angle)
    m.prism(plan, 8, eave-2.2, BRICK, cap=False)
    m.prism(plan, eave-2.2, eave, "31403c", cap=False)
    eaves = rectangle(x, y, width, depth, angle)
    m.prism(eaves, eave-.45, eave, FASCIA, cap=False, bottom=True)
    r = max(0, max(width, depth)-min(width, depth))/2
    ux, uy = (cos(angle), sin(angle)) if width > depth else (-sin(angle), cos(angle))
    p, q = (x-ux*r, y-uy*r, peak), (x+ux*r, y+uy*r, peak)
    for a, b in edges(eaves):
        near = [min((p, q), key=lambda t: hypot(t[0]-c[0], t[1]-c[1])) for c in (a, b)]
        if near[0] == near[1]:
            m.tri((*a, eave), (*b, eave), near[0], ROOF)
        else:
            m.quad((*a, eave), (*b, eave), near[1], near[0], ROOF)
    for i, w in enumerate(m.walls(plan)):
        c = w.length/2
        for z in (19.6, eave-2.65):
            if m.detail:
                w.box(c, z, w.length+.35, .35, .43, STONE, .17)
            else:
                w.panel(c, z, w.length, .43, STONE, .1)
        if portal and i == 0:
            continue
        size = min(4.6, w.length*.5)
        w.arch(c, GRADE, size, 7.3, "26302f", .12, 7 if m.detail else 3)
        w.panel(c, 21.2, size*.72, 5.2, PANE, .1)
        if m.detail:
            for z in (22.8, 24.4):
                w.panel(c, z, size*.72, .15, STONE, .15)
            w.panel(c, 21.2, .16, 5.2, STONE, .15)
            for s in (.55, w.length-.55):
                w.panel(s, eave-2.2, .5, 1.75, STONE, .05)
            if i in (0, 3) and gate:
                w.box(c, GRADE+3.5, size+1.4, 2, .3, STEEL, 1)
                m.light(*w.pt(c, GRADE+3.2, 2), 6, "ffc985")


def annex(m, plan, top, sides, seed=0, z=GRADE):
    m.prism(plan, 8, top, BRICK, CONCRETE)
    for i, w in enumerate(m.walls(plan)):
        if i in sides:
            arches(m, w, z, top, seed=seed+i)


def exterior(m):
    for i, (a, b) in enumerate(zip(OUTER, OUTER[1:])):
        w = m.wall(a, b)
        m.quad(w.pt(0, 8), w.pt(w.length, 8), w.pt(w.length, DECK), w.pt(0, DECK), BRICK)
        if i != 5 and i != 0:
            arches(m, w, GRADE if i > 1 else 11.1, DECK, seed=i)
        w.box(w.length/2, DECK, w.length, .3, 1, STONE, -.15)
    shelf(m, BACK, OUTER, DECK, CONCRETE)
    # Office and service blocks project beyond the regular arcade.
    annex(m, [(-2.6, 548), (38.6, 548.5), (38.6, 562.6), (-2.6, 561.4)], DECK, (1, 2, 3), 1, 11.7)
    annex(m, [(-75.8, 524.4), (-66.5, 515), (-28.8, 545.5), (-35.5, 554)], 26, (0, 2, 3), 2)
    annex(m, [(47.2, 311), (98, 313.6), (97.4, 326.4), (47.2, 324.4)], DECK, (0, 1, 2, 3), 3)
    m.prism([(47.2, 324), (53.5, 324), (53.5, 333), (47.2, 331)], 8, DECK, BRICK, CONCRETE)
    # Home plate gate, a broad block with a central tower.
    turn = atan2(-34, 38)
    annex(m, rectangle(-42.6, 334.4, 45, 14, turn), DECK, (0, 1, 3), 1, 10.5)
    pavilion(m, -44.3, 332.5, 15.5, 13, 32.4, 38, turn, gate=True, portal=True)
    gate = m.wall(*rectangle(-44.3, 332.5, 14.1, 11.6, turn)[:2])
    gate.arch(gate.length/2, 10.4, 6.6, 14.5, PANE, .3, 10 if m.detail else 4)
    if m.detail:
        for s in (-1.7, 0, 1.7):
            gate.panel(gate.length/2+s, 10.4, .16, 11.6, STEEL, .37)
        for z in (14, 17.4, 20.8):
            gate.panel(gate.length/2, z, 6.6, .2, STEEL, .38)
    for args in ((-8.5, 556.6, 8.8, 8.4, 31.2, 38), (44.4, 558.3, 9, 9.2, 32, 34.6),
                 (-74.1, 457.6, 9.2, 14.2, 32, 36.1, .055), (-69, 380.1, 8.8, 14, 32, 36, .055),
                 (4.3, 313.5, 17.2, 10, 30.8, 36, -.02), (91.4, 343.6, 10.8, 8.4, 30.8, 38),
                 (117, 350.8, 9.2, 9.2, 32, 34.6)):
        pavilion(m, *args, gate=True)


def outfield(m):
    # Terraced bullpens, stepping up toward the picnic plaza.
    pens = [(40.3, 500.8), (66.4, 500.8), (66.4, 508.5), (40.3, 508.5)]
    m.cap(pens, 6.3, GRASS)
    high = [(40.3, 508.5), (66.4, 508.5), (69.5, 520.5), (40.3, 517.6)]
    m.cap(high, 8.1, GRASS)
    def drop(a, b, z, top, tint):
        w = m.wall(a, b)
        w.box(w.length/2, z, w.length, .3, top-z, tint)
    drop((40.3, 508.5), (67, 508.5), 5, 9, DARK)
    drop((40.3, 517.6), (69.5, 520.5), 5, 11.9, BRICK)
    drop((40.3, 500.8), (40.3, 517.6), 5, 11.6, BRICK)
    if m.detail:
        for y, z in ((504.6, 6.3), (513, 8.1)):
            for x in (45, 61):
                m.column(x, y, z, 1.5, .18, DIRT, 10, .7)
            m.quad((44, y-1.7, z+.04), (62, y-1.7, z+.04), (62, y+1.7, z+.04), (44, y+1.7, z+.04), DIRT)
    # Batter's-eye lawn and the rooftop bar behind it.
    m.cap([(66.4, 500.8), (77.3, 487.8), (87.5, 498.3), (69.5, 520.5), (66.4, 508.5)], 6.35, GRASS)
    eye = [(88.6, 498.8), (109, 500), (111.5, 510), (98.2, 521.5), (69.4, 521.5)]
    m.prism(eye, 5, 16.5, DARK, "a58b6d")
    bar = [(91, 501), (108, 501.4), (110, 510), (97.5, 520.4), (81.5, 520.4)]
    m.prism(bar, 16.5, 20.5, FASCIA, "5a6663")
    m.wall(bar[-1], bar[0]).panel(11, 16.9, 18, 2.4, PANE, .08)
    if m.detail:
        m.rail(raised([eye[-1], eye[0], eye[1]], 17.6), .07, STEEL, 3)
        for j in range(5):
            m.light(*along((74, 518.8), (88.5, 500.8), (j+.5)/5), 18.3, 2.6, "ffc67c", True)
    # Bleachers curl from the batter's eye to the tall right-field wall.
    a, b, c = (77.3, 487.8, 7.7), (99.9, 464, 7.7), (101, 443.6, 7.4)
    p, q, r = (87.5, 498.3, 12.3), (114, 468, 12.2), (113, 447.6, 11.2)
    rake(m, [c, b, a], [r, q, p], 7)
    rim = [r[:2], q[:2], p[:2]]
    for (u, v), (s, t) in ((rim[:2], (r[2], q[2])), (rim[1:], (q[2], p[2]))):
        m.quad((*u, 8), (*v, 8), (*v, t+.9), (*u, s+.9), DARK)
        m.quad((*v, t), (*u, s), (*u, s+.9), (*v, t+.9), DARK)
    quad(m, (*a[:2], 5), (*p[:2], 5), p, a, DARK, (-1, 1, 0))
    quad(m, (*c[:2], 5), (*r[:2], 5), r, c, DARK, (0, -1, 0))
    wall = m.wall((101.9, 411.2), (100.7, 443.3))
    # Wall's playing face, on the left of the path.
    face = m.wall((100.7, 443.3), (101.9, 411.2))
    face.panel(16, 6.7, 28, 3.9, display("23423c"), .08)
    if m.detail:
        for j in range(8):
            face.panel(2+4*j, 6.7, .14, 3.9, STEEL, .12)
        for z in (7.9, 9.2):
            face.panel(16, z, 28, .08, STEEL, .12)
        m.rail(raised([wall.a, wall.b], 12.6), .07, STEEL, 3)
    # Raised right-field corner section, beneath the end of the club deck.
    lo, hi = [(99.4, 374.6, 14.2), (106.4, 413.4, 14.2)], [(119.6, 383, 18.2), (119.6, 417, 18.2)]
    rake(m, lo, hi, 6)
    path = [lo[0], hi[0], hi[1], lo[1]]
    for u, v in edges(path):
        m.quad((*u[:2], GRADE), (*v[:2], GRADE), v, u, BRICK)
    street = m.wall(hi[0][:2], hi[1][:2])
    for j in range(5):
        street.arch(3.6+6.7*j, GRADE, 4.4, 4.8, "2b3533", .1, 7 if m.detail else 3)
        if j in (1, 2, 4):
            street.panel(3.6+6.7*j, GRADE+.5, 3.2, 2.2, ROOM, .15)
    for j in range(4 if m.detail else 2):
        y = 420+j*(6 if m.detail else 18)
        m.column(109, y, GRADE, .1, 13, "e9e6da", 5)
        if m.detail:
            tint = ("d97b35", "2f5d50")[j % 2]
            for c in (((109, y, 21.9), (111.7, y+.5, 21.7), (111.7, y+.5, 23.4), (109, y, 23.6)),):
                m.quad(*c, tint)
                m.quad(*c[::-1], tint)
    # Picnic trees measured in the returns.
    for x, y, h in ((70, 556, 7), (78, 553, 8), (86, 548, 8.6), (70, 540, 6), (78, 541, 7.6),
                    (84, 536, 8), (91, 532, 9.4), (94, 541, 8), (96, 526, 8.4)):
        if y < 550:
            m.tree(x, y, GRADE, h)
    if m.detail:
        for x, y in ((50, 526), (58, 531), (66, 527), (50, 538), (60, 542)):
            m.column(x, y, GRADE+2.1, 1.7, .6, "df8437", 8, .1)
            m.column(x, y, GRADE, .07, 2.2, STEEL, 4, cap=False)
            m.column(x, y, GRADE, .8, .75, "7b6856", 8)


def scoreboard(m):
    """2026 centre-field board. The frame's site and axis come from the survey."""
    x, y = 103.5, 486.6
    ux, uy = .6825, -.7309
    def at(s, d=0):
        return x+ux*s-uy*d, y+uy*s+ux*d
    a, b = at(-17.7), at(17.7)
    w = m.wall(a, b)
    if (w.xy(0, 1)[0]-a[0]) > 0:
        w = m.wall(b, a)
    c = w.length/2
    for s in (-14, -5, 5, 14):
        for d in (-1.4, -4.6):
            w.box(c+s, 8, .8, .8, 14, STEEL, d)
            if m.detail and d == -4.6:
                m.beam(w.pt(c+s, 13, d), w.pt(c+s, 34, -1.6), .25, STEEL, 4)
    w.box(c, 20.6, 35.4, 1.9, 20.9, DARK, -1.1)
    w.panel(c, 21.2, 34.8, 19.7, display("2d5a70"), .02)
    if m.detail:
        # A plain two-tone screen reads as a display without copying a graphic.
        w.panel(c-5.5, 22.2, 22.4, 14.2, display("3f7d5c"), .07)
        w.panel(c+11.7, 22.2, 10, 17.4, display("263f58"), .07)
        w.panel(c-5.5, 37.2, 22.4, 2.4, display("c77b35"), .07)
        back = m.wall(w.b, w.a)
        for j in range(8):
            back.panel(2.2+4.4*j, 21, .3, 20, STEEL, 2.12)
        for z in (25.5, 31, 36.5):
            back.panel(c, z, 34.6, .3, STEEL, 2.12)
    w.box(c, 41.5, 9.4, 1.6, 1.1, FASCIA, -1.1)
    w.box(c, 42.6, 5.6, 1.4, .8, FASCIA, -1.1)
    m.beam(w.pt(c, 45.1, -1.6), w.pt(c, 45.1, -.55), 2.2, FASCIA, 20 if m.detail else 8)
    centre = w.pt(c, 45.1, -.5)
    if m.detail:
        w.clock(c, 45.1, 2.1, -.48)
    else:
        rim = [w.pt(c+2.1*cos(t*pi/4), 45.1+2.1*sin(t*pi/4), -.45) for t in range(8)]
        for p, q in edges(rim):
            m.tri(centre, p, q, washed("fff2d0"))
    m.light(*w.pt(c, 30, 7), 18, "8fb8c8")


def plaza(m):
    """Street-level concourse and the closed block of Eutaw Street."""
    m.cap(SITE, GRADE, pavers("b7a48e"), holes=[BOWL[::-1]])
    east = SITE[len(OUTER)-1:]
    for p, q in zip(east, east[1:]):
        m.quad((*p, 8), (*q, 8), (*q, GRADE), (*p, GRADE), STONE)
    for y in range(392, 506, 19 if m.detail else 38):
        m.column(126, y, GRADE, .09, 4.4, STEEL, 5)
        m.light(126, y, GRADE+4.5, 7.5, "ffc583", True)


def settle(m):
    x, y, z = HOME
    move = lambda p: (p[0]-x, p[1]-y, p[2]-z)
    m.faces[:] = [(move(a), move(b), move(c), t) for a, b, c, t in m.faces]
    m.lights[:] = [(*move(p), *p[3:]) for p in m.lights]
    m.trees[:] = [(*move(p), *p[3:]) for p in m.trees]
    m.wires[:] = [(move(a), move(b), r, t) for a, b, r, t in m.wires]


def build(m):
    plaza(m)
    field(m)
    bowl(m)
    exterior(m)
    canopy(m)
    outfield(m)
    scoreboard(m)
    settle(m)
