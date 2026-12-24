"""Old Main, University Park, Pennsylvania.

Local x runs north-east along the lawn front and y north-west to the rear hall.
Heights are metres above 356.4 m, the pack's ground at the tower axis.
Plan extents, eaves, roof breaks and tower stages come from USGS lidar.
Window sizes, column diameters and mouldings are interpretations.
"""
from math import cos, sin, pi
from art import ashlar, brick, glass, lit_stone, pavers, shingle, warm, rectangle
from details import shrub

PLACE = dict(name='Old Main', at=[-77.8628037897713, 40.79644565651953], angle=45,
             group='attraction', view=[0, -2, 15, 18.75, 58, -24], detail=60,
             replace=[], anchor=[0, 0, 46.5])

STONE = ashlar('c9b592')
PALE = 'e9dfc8'
TRIM = 'f3ecdb'
TOWER = lit_stone('e9dfc9')
SLATE = shingle('7d8a84')
COPPER = '83a99b'
BRICK = brick('96513f')
DARK = glass('3b4a55')
ROOM = warm('e2b679')

BASE, FLOOR, EAVE, TOP = -3, 2, 14.3, 19.5
IN = .45                       # wall face behind the surveyed eave edge
CX = -.2                       # centre of the portico
WINGS = ((-30.35, 11.5), (29.9, 11.4))
STOREYS = ((2.5, 2.15, 1), (6.4, 2.5, 0), (10.75, 1.9, 0))


def chamfer(r, c, x=0, y=0):
    return [(x+a*r-(a*c if k else 0), y+b*r-(0 if k else b*c)) for a, b, k in
            ((-1, -1, 1), (1, -1, 1), (1, -1, 0), (1, 1, 0), (1, 1, 1), (-1, 1, 1),
             (-1, 1, 0), (-1, -1, 0))]


def opening(w, s, z, h, arched, key, width=1.2):
    """One sash window. The same rooms are lit at both levels of detail."""
    pane = ROOM if (key*37+key*key*11) % 23 < 5 else DARK
    if not w.model.detail:
        w.panel(s, z, width+.14, h, pane, .06)
        return
    w.panel(s, z-.12, width+.34, h+.27, TRIM, .05)
    if arched:
        w.arch(s, z, width, h, pane, .09, 6)
    else:
        w.panel(s, z, width, h, pane, .09)
    w.panel(s, z+h*.48, width, .085, TRIM, .12)
    w.panel(s, z, .06, h, TRIM, .12)
    w.box(s, z-.26, width+.5, .24, .16, PALE, .08)


def bays(w, places, seed, blind=(), door=None):
    for i, s in enumerate(places):
        for f, (z, h, arched) in enumerate(STOREYS):
            if door == i and f == 0:
                continue
            opening(w, s, z, h, arched, seed*31+i*7+f*3)
        if i in blind and w.model.detail:
            # Shallow relieving arch round the tall middle window.
            r, z = 1.02, 8.75
            pts = [w.pt(s-r, 6.1, .1), w.pt(s-r, z, .1)]
            pts += [w.pt(s-r*cos(pi*j/8), z+r*sin(pi*j/8), .1) for j in range(1, 9)]
            w.model.rail(pts+[w.pt(s+r, 6.1, .1)], .075, PALE, 4)


def dormer(w, s):
    """Pedimented roof window. The wall runs along the surveyed eave line."""
    m = w.model
    front, back, half, z, spring, peak = -.8, -3.8, .78, 14.5, 16.3, 17.2
    a, b = w.pt(s-half, z, front), w.pt(s+half, z, front)
    c, d = w.pt(s+half, spring, front), w.pt(s-half, spring, front)
    e = w.pt(s, peak, front)
    m.quad(a, b, c, d, TRIM)
    m.tri(d, c, e, TRIM)
    rear = w.pt(s, peak, back)
    e2 = w.pt(s, peak+.06, front+.14)
    for side in (-1, 1):
        p = w.pt(s+side*half, z, front)
        q = w.pt(s+side*half, spring, front)
        r = w.pt(s+side*half, spring, back+1.15)
        u = w.pt(s+side*(half+.12), spring-.06, front+.14)
        v = w.pt(s+side*(half+.12), spring-.06, back+1.1)
        if side > 0:
            m.tri(p, r, q, SLATE)
            m.quad(u, v, rear, e2, SLATE)
        else:
            m.tri(p, q, r, SLATE)
            m.quad(e2, rear, v, u, SLATE)
    w.panel(s, 14.98, .84, 1.3, DARK, front+.04)
    if m.detail:
        w.panel(s, 15.6, .84, .07, TRIM, front+.07)
        w.panel(s, 14.98, .06, 1.3, TRIM, front+.07)


def eave(m, ring):
    """Cornice in one piece, with its outside edge on the lidar drip line."""
    for w in m.walls(ring):
        w.box(w.length/2, EAVE-.42, w.length, .5, .42, TRIM, -.25)
        if m.detail:
            w.box(w.length/2, EAVE-.8, w.length-.5, .3, .38, PALE, -.42)
            w.box(w.length/2, 5.55, w.length-2*IN+.1, .1, .22, PALE, -IN+.03)


def slopes(m, x0, x1, y0, y1, r0, r1, s0, s1, z, paint):
    """Truncated hip from an eave rectangle to a smaller rectangle at height z."""
    low = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    high = [(r0, s0), (r1, s0), (r1, s1), (r0, s1)]
    m.sides(low, EAVE, high, z, paint)
    return high


def body(m):
    # Long range between the wings, and the rear hall.
    m.box(0, 0, BASE, 52, 17.3-2*IN, EAVE-BASE, STONE, top=False, bottom=False)
    m.cap(slopes(m, -30.35, 29.9, -8.65, 8.65, -30.35, 29.9, -2, 2, TOP, SLATE), TOP, COPPER)
    m.box(-.3, 18.5, BASE, 17-2*IN, 21, EAVE-BASE, STONE, top=False, bottom=False)
    m.cap(slopes(m, -8.8, 8.2, 2, 29.45, -2.2, 1.7, 2.01, 22.7, TOP, SLATE), TOP, COPPER)
    fronts = [m.wall((-24.6, -8.65), (-11.7, -8.65)), m.wall((11.3, -8.65), (24.2, -8.65))]
    rears = [m.wall((24.2, 8.65), (8.2, 8.65)), m.wall((-8.8, 8.65), (-24.6, 8.65))]
    hall = [m.wall((8.2, 8.65), (8.2, 29.45)), m.wall((8.2, 29.45), (-8.8, 29.45)),
            m.wall((-8.8, 29.45), (-8.8, 8.65))]
    for w in fronts+rears+hall:
        w.box(w.length/2, EAVE-.42, w.length, .5, .42, TRIM, -.25)
        if m.detail:
            w.box(w.length/2, EAVE-.8, w.length, .3, .38, PALE, -.42)
            w.box(w.length/2, 5.55, w.length, .1, .22, PALE, -IN+.03)

    def face(a, b):
        return m.wall(a, b)
    y = -8.65+IN
    # Window bays fall halfway between the surveyed dormers on the lawn side.
    bays(face((-24.6, y), (-11.7, y)), [1.4, 4.85, 8.35, 11.75], 1, (0, 1, 2, 3))
    bays(face((11.3, y), (24.2, y)), [1.45, 4.85, 8.35, 11.8], 2, (0, 1, 2, 3))
    for x in (-21.5, -18, -14.4):
        dormer(fronts[0], x+24.6)
    for x in (14.4, 17.8, 21.5):
        dormer(fronts[1], x-11.3)
    y = -y
    xs = (23.1, 19.8, 16.5, 13.1, 9.8)
    bays(face((24.2, y), (8.2, y)), [24.2-x for x in xs], 3)
    bays(face((-8.8, y), (-24.6, y)), [-8.8+x for x in reversed(xs)], 4)
    for x in (22.9, 19.8, 16.5, 13.2):
        dormer(rears[0], 24.2-x)
        dormer(rears[1], x-8.8)
    along = (9.8, 13.1, 16.4, 20, 23.4, 26.9)
    e = 8.2-IN
    bays(face((e, 8.65), (e, 29.45)), [v-8.65 for v in along], 5)
    bays(face((-8.8+IN, 29.45), (-8.8+IN, 8.65)), [29.45-v for v in along], 6)
    for v in along[:5]:
        dormer(hall[0], v-8.65)
        dormer(hall[2], 29.45-v)
    end = face((8.2, 29.45-IN), (-8.8, 29.45-IN))
    bays(end, [2.6, 5.55, 8.5, 11.45, 14.4], 7, door=2)
    door(end, 8.5, 1.6)
    for s in (6.6, 10.4):
        dormer(hall[1], s)


def door(w, s, z):
    if w.model.detail:
        w.box(s, z-.1, 2.3, .3, 3.5, PALE, .1)
        w.arch(s, z, 1.6, 3.1, TRIM, .3, 8)
        w.arch(s, z+2.05, 1.3, .95, ROOM, .33, 6)
        w.panel(s, z+.1, .05, 1.9, 'b7ac98', .34)
    else:
        w.panel(s, z, 1.7, 3.1, TRIM, .1)


def wings(m):
    for k, (x, wide) in enumerate(WINGS):
        x0, x1, y0, y1 = x-wide/2, x+wide/2, -12.9, 16
        ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        m.box(x, 1.55, BASE, wide-2*IN, 28.9-2*IN, EAVE-BASE, STONE, top=False, bottom=False)
        # A narrow ridge, 0.3 m below the copper deck of the long range.
        m.cap(slopes(m, x0, x1, y0, y1, x-.12, x+.12, -7.1, 10.2, 19.2, SLATE), 19.2, SLATE)
        eave(m, ring)
        south, east, north, west = m.walls(ring)
        inner = [(x0+IN, y0+IN), (x1-IN, y0+IN), (x1-IN, y1-IN), (x0+IN, y1-IN)]
        s, e, n, w = m.walls(inner)
        third = s.length/2
        bays(s, [third-3.35, third, third+3.35], 10+k, (1,))
        bays(n, [third-3.35, third, third+3.35], 12+k)
        ys = [-8.7, -5.2, -1.7, 1.8, 5.2, 8.7, 12.2]
        near = [-10.6, 10.9, 14]
        bays(e, [v-y0-IN for v in (ys if k else near)], 14+k)
        bays(w, [y1-IN-v for v in (near if k else ys)], 16+k)
        for f in (south, north):
            dormer(f, wide/2)
        for v in ys[1:6]:
            dormer(east if k else west, v-y0 if k else y1-v)
        dormer(west if k else east, y1-10.3 if k else 10.3-y0)
    for x in (-24.6, 24.6):
        m.box(x, -5.7, 15, 1.15, 2.2, 7.35, BRICK, bottom=False)
        m.box(x, -5.7, 22.35, 1.4, 2.45, .25, 'a76854')
    # Two broad stacks on the rear ridge, found in the lidar at 22.6 m.
    for y in (14.2, 22.05):
        m.box(.1, y, 17.5, 4.3, 1.8, 4.85, BRICK, bottom=False)
        m.box(.1, y, 22.35, 4.5, 2, .25, 'a76854')


def column(m, x, y):
    n = 14 if m.detail else 7
    if m.detail:
        m.box(x, y, FLOOR, 1.5, 1.5, .22, PALE, bottom=False)
        m.column(x, y, FLOOR+.22, .7, .25, TRIM, n, .62)
        m.column(x, y, 12.05, .52, .72, TRIM, n, .74, cap=False)
        m.box(x, y, 12.77, 1.5, 1.5, .23, TRIM, top=False)
    m.column(x, y, FLOOR+(.47 if m.detail else 0), .59, 11.6-(.47 if m.detail else 0),
             lit_stone('e9dfca'), n, .5, cap=False)


def portico(m):
    x0, x1 = -11.7, 11.3
    xs = [x0+.95+i*(x1-x0-1.9)/7 for i in range(8)]
    for x in xs:
        column(m, x, -14.1)
    for x in (xs[0], xs[-1]):
        column(m, x, -11.15)
        m.box(x, -8.35, FLOOR, 1.15, .7, 11, PALE, top=False, bottom=False)
    # Entablature, projecting cornice and the plain attic standing behind it.
    m.box(CX, -11.45, 13, 22.2, 6.3, 1.5, lit_stone('e6dbc5'), top=False)
    m.box(CX, -11.7, 14.5, 23, 6.6, .6, TRIM)
    outer = [(-11.2, -14.45), (10.8, -14.45), (10.8, -5), (-11.2, -5)]
    hole = [(-10, -13.05), (9.6, -13.05), (9.6, -5), (-10, -5)]
    for a, b in zip(outer, outer[1:]+outer[:1]):
        if a[1] == b[1] == -5:
            continue
        m.quad((*a, 15.1), (*b, 15.1), (*b, 17.5), (*a, 17.5), lit_stone('e6dbc4'))
    for a, b in zip(hole, hole[1:]+hole[:1]):
        if a[1] == b[1] == -5:
            continue
        m.quad((*b, 15.1), (*a, 15.1), (*a, 17.5), (*b, 17.5), PALE)
    for x, y, w, d in ((CX, -13.75, 22, 1.4), (-10.6, -9.025, 1.2, 8.05), (10.2, -9.025, 1.2, 8.05)):
        m.quad(*[(*p, 17.5) for p in rectangle(x, y, w, d)], TRIM)
    # Low copper roof, rising from 17.5 to 18.4 m behind the walkway.
    a, b, y0, y1 = -8.75, 8.35, -11.35, -4
    m.quad((a, y0, 17.5), (b, y0, 17.5), (b, y1, 18.45), (a, y1, 18.45), COPPER)
    m.quad((a, y0, 15.1), (b, y0, 15.1), (b, y0, 17.5), (a, y0, 17.5), PALE)
    m.quad((b, y0, 15.1), (b, y1, 15.1), (b, y1, 18.45), (b, y0, 17.5), PALE)
    m.quad((a, y1, 15.1), (a, y0, 15.1), (a, y0, 17.5), (a, y1, 18.45), PALE)
    if m.detail:
        front = m.wall((x0, -14.6), (x1, -14.6))
        for x in xs:           # plain paterae, without the carved lettering or seals
            front.box(x-x0, 13.55, .62, .12, .62, PALE, .04)
        for i in range(38):
            front.box(.35+i*22.3/37, 14.26, .3, .5, .24, TRIM, .12)
        for s in (3, 20):
            front.box(s, 15.95, 1.0, .1, .9, PALE, -.12)
    back = m.wall((x0, -8.65+IN), (x1, -8.65+IN))
    mid = [(p+q)/2-x0 for p, q in zip(xs, xs[1:])]
    for i, s in enumerate(mid):
        for f, (z, h, arched) in enumerate(STOREYS):
            if f == 0 and 2 <= i <= 4:
                door(back, s, FLOOR)
            else:
                opening(back, s, z, h, arched, 700+i*5+f*3)
    for x in (xs[1], xs[3]*.5+xs[4]*.5, xs[6]):
        m.light(x, -11.5, 5.2, 7.5, 'ffc983')


def terrace(m):
    pave = pavers('a8604c')
    rim = 'd8ccb4'
    stone = ashlar('bfae90')
    # Upper terrace at 2.0 m, with the centre stepping forward to the stairs.
    plan = [(-25, -14), (-13.6, -14), (-13.6, -17.6), (13.2, -17.6), (13.2, -14),
            (24.4, -14), (24.4, -8), (-25, -8)]
    m.prism(plan, BASE, FLOOR, stone, cap=pave)
    for a, b in ((0, 1), (1, 2), (3, 4), (4, 5)):
        w = m.wall(plan[a], plan[b])
        w.box(w.length/2, FLOOR, w.length, .45, .55, rim, -.225)
    for a, b in ((-13.6, -4.6), (4.2, 13.2)):
        m.box((a+b)/2, -17.375, FLOOR, b-a, .45, .55, rim)
    n = 14 if m.detail else 5
    run, rise = 5.6/n, 2.7/n
    for i in range(n):
        y = -17.6-run*(i+.5)
        m.box(CX, y, BASE, 8.4, run, FLOOR-rise*(i+1)-BASE, stone, top=rim, bottom=False)
    for x in (-5.4, 5.0):
        m.box(x, -19.4, BASE, 1.8, 3.6, 4.2, stone, top=rim, bottom=False)
        m.box(x, -22.0, BASE, 1.8, 1.6, 3.35, stone, top=rim, bottom=False)
    if m.detail:
        for x in (-2.0, 1.6):
            m.beam((x, -17.8, 2.9), (x, -23, .35), .045, '40484a', 5)
            for t in (0, .33, .67, 1):
                y, z = -17.8-5.2*t, 2.9-2.55*t
                m.beam((x, y, z-1), (x, y, z), .04, '40484a', 4)
        # Bed planting, reaching about 2.8 m in the survey.
        for x, y in ((-22.5, -16), (-19, -16.2), (-16, -16), (16, -16), (19, -16.2), (22, -16),
                     (-11.5, -19), (-8.8, -19), (8.4, -19), (11, -19)):
            shrub(m, x, y, -.7, 1.5, '557b4e', 7)


def arch_head(w, s, z, r, top, half, thick, paint):
    """Wall over a real opening, with a round head and its soffit."""
    n = 8 if w.model.detail else 4
    pt = [(s-r*cos(pi*i/n), z+r*sin(pi*i/n)) for i in range(n+1)]
    for (a, b), (c, d) in zip(pt, pt[1:]):
        w.model.quad(w.pt(a, b), w.pt(c, d), w.pt(c, top), w.pt(a, top), paint)
        w.model.quad(w.pt(a, b), w.pt(a, b, -thick), w.pt(c, d, -thick), w.pt(c, d), PALE)


def tower(m):
    # Chamfered plinth with a low parapet, 10 m across.
    ring, inside = chamfer(5, 1.9), chamfer(4.55, 1.75)
    m.sides(ring, 17.5, ring, 22.5, TOWER)
    m.cap(ring, 22.5, TRIM, [inside[::-1]])
    m.sides(inside[::-1], 21.4, inside[::-1], 22.5, PALE)
    m.cap(inside, 21.4, 'cfc6b3')
    # Raised roofs that tie the plinth into the ridge on three sides.
    m.box(0, 0, 19.2, 16.8, 1.9, 1.4, SLATE, top=COPPER, bottom=False)
    m.box(.1, 6.5, 19.2, 2, 3.9, 1.5, SLATE, top=COPPER, bottom=False)
    # Clock stage.
    m.prism(chamfer(3.45, 1.15), 21.4, 27.3, TOWER, cap=False)
    m.prism(chamfer(3.6, 1.2), 21.4, 22.9, TOWER, cap=PALE)
    m.prism(chamfer(3.8, 1.25), 27.3, 27.65, TRIM, bottom=True)
    m.prism(chamfer(3.45, 1.15), 27.65, 28.3, TOWER, cap=PALE)
    for i in range(4):
        a = i*pi/2
        c, s = cos(a), sin(a)
        def turn(x, y):
            return x*c-y*s, x*s+y*c
        w = m.wall(turn(-2.3, -3.45), turn(2.3, -3.45))
        w.panel(2.3, 23.1, 1.25, 1.5, '4c5250', .06)
        if m.detail:
            for j in range(5):
                w.box(2.3, 23.2+j*.29, 1.25, .12, .09, PALE, .1)
            for side in (-1, 1):
                w.box(2.3+side*1.6, 22.9, .5, .24, 4.4, TRIM, .1)
            w.clock(2.3, 25.75, .92, .12)
            m.rail([w.pt(.95, 26.85, .2), w.pt(2.3, 27.6, .2), w.pt(3.65, 26.85, .2)], .11, TRIM, 5)
        else:
            w.panel(2.3, 24.95, 1.55, 1.6, lit_stone('fff2d0'), .08)
        # Belfry pier and the open arch between each pair.
        r, o, ch = 2.72, .82, 1.0
        pier = [turn(*p) for p in ((o, -r), (r-ch, -r), (r, -r+ch), (r, -o), (o, -o))]
        m.prism(pier, 28.3, 36.2, TOWER, cap=False)
        f = m.wall(turn(-o, -r), turn(o, -r))
        arch_head(f, o, 34.1, o, 36.2, o, r-o, TOWER)
        if m.detail:
            f.box(o, 28.3, 1.64, .16, .75, TRIM, -.1)
            for side in (-1, 1):
                for q in (1.12, 1.68):
                    m.column(*turn(side*q, -r-.12), 28.6, .2, 7.2, TRIM, 7, .17, cap=False)
                m.box(*turn(side*1.4, -r-.1), 28.3, 1.05, .5, .3, TRIM, a)
                m.box(*turn(side*1.4, -r-.1), 35.8, 1.05, .5, .3, TRIM, a)
    m.prism(chamfer(2.9, 1.05), 36.1, 36.65, TOWER, cap=False, bottom=True)
    m.prism(chamfer(3.35, 1.2), 36.65, 37.2, TRIM, bottom=True)
    n = 20 if m.detail else 10
    m.column(0, 0, 37.2, 2.65, .5, TOWER, n)
    m.dome(0, 0, 37.7, 2.5, 3, lit_stone('ddd4c0'), n, 6 if m.detail else 3)
    # Lantern and finial.
    m.column(0, 0, 40.45, 1.05, .4, TRIM, 10)
    m.column(0, 0, 40.85, .66, 2.3, TOWER, 8, cap=False)
    if m.detail:
        for i in range(8):
            a = pi*(i+.5)/4
            m.column(.74*cos(a), .74*sin(a), 40.85, .12, 2.3, TRIM, 5, cap=False)
    m.lathe(0, 0, [(.7, 43.1), (1.1, 43.25), (1.1, 43.45), (.62, 43.9), (.3, 44.5), (.1, 45.2),
                   (0, 45.62)], TRIM, 8)


def build(m):
    body(m)
    wings(m)
    terrace(m)
    portico(m)
    tower(m)
