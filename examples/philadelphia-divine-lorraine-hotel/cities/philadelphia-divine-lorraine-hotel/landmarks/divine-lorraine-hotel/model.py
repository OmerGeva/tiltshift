"""The Divine Lorraine, 699 North Broad Street. Broad Street is on the negative Y side."""
from math import cos, sin, pi, hypot

from art import Wall, ashlar, brick, edges, glass, lit, metal, standing_seam, warm

# The outer walls, counterclockwise from the southwest corner by the light court.
W, E = -16.9, 16.4          # Broad Street front and rear
N, S, BACK = -15.3, 16.3, -12.9
C0, C1, CE = -2.1, 3.1, .5  # light court
MID = .5
FRONT = [(N, W), (S, W), (S, E), (BACK, E), (N, 1.5)]

PLACE = dict(
    name="Divine Lorraine Hotel", at=[-75.160075786, 39.966736525], angle=-99.5,
    group="attraction", view=[1, -5, 20, 19.3, 60, 62], detail=60,
    replace=[[list(p) for p in FRONT]],
    lot=dict(ground=[[-16.6, -19], [17.6, -19], [17.6, 17.2], [-13.6, 17.2], [-16.6, 1.7]],
             surface="plaza"),
)

BRICK = brick("a68c69")
SIDE = brick("9c8060")
BASE = brick("94795b")
COURT = brick("94634c")
TRIM = "bba685"
STONE = ashlar("d8d0be")
CORNICE = metal("6b6250")
IRON = metal("393a39")
ROOF = "bfc3c2"
SEAM = standing_seam("a9afae")
DECK = "b9ab92"
PANE = glass("35424c")
ROOM = warm("9c8560")
DOOR = metal("4a3d33")
RED = metal("8d3730")
TUBE = lit("e04a3a")

FLOOR = [1.0, 5.5, 9.5, 12.8, 16.1, 19.5, 22.9, 26.2, 29.7, 33.5]
CROWN = 33.45


def occupied(a, b, c=0):
    return (a*17+b*29+c*43+a*b*7) % 31 < 7


def poly(m, w, points, z0, z1, paint, cap=None):
    """A block standing out from a wall. Its hidden back face is left out."""
    p = [w.xy(s, o) for s, o in points]
    for a, b in zip(p, p[1:]):
        m.quad((*a, z0), (*b, z0), (*b, z1), (*a, z1), paint)
    if cap:
        m.cap(p, z1, cap)
    return p


def bump(s, half, flat, out, grow=0):
    return [(s-half-grow, 0), (s-flat-grow*.6, out+grow), (s+flat+grow*.6, out+grow), (s+half+grow, 0)]


def course(m, path, z, h, out, paint, closed=False, under=False):
    """A projecting band with mitred corners. The path has the outside on its right."""
    n = len(path)
    normal = []
    for a, b in (edges(path) if closed else zip(path, path[1:])):
        d = hypot(b[0]-a[0], b[1]-a[1])
        normal.append(((b[1]-a[1])/d, (a[0]-b[0])/d))
    outer = []
    for i, (x, y) in enumerate(path):
        if closed:
            p, q = normal[i-1], normal[i]
        else:
            p, q = normal[max(i-1, 0)], normal[min(i, n-2)]
        k = out/(1+p[0]*q[0]+p[1]*q[1])
        outer.append((x+(p[0]+q[0])*k, y+(p[1]+q[1])*k))
    pairs = list(zip(path, outer))
    for (a, u), (b, v) in (edges(pairs) if closed else zip(pairs, pairs[1:])):
        m.quad((*u, z), (*v, z), (*v, z+h), (*u, z+h), paint)
        m.quad((*u, z+h), (*v, z+h), (*b, z+h), (*a, z+h), paint)
        if under and m.detail:
            m.quad((*a, z), (*b, z), (*v, z), (*u, z), paint)
    if not closed:
        for (a, u), flip in ((pairs[0], False), (pairs[-1], True)):
            f = [(*a, z), (*u, z), (*u, z+h), (*a, z+h)]
            m.quad(*(f[::-1] if flip else f), paint)


def opening(m, w, s, z, width, h, arch=False, room=False, out=.05, trim=True):
    pane = ROOM if room else PANE
    if arch and (m.detail or width > 1.5):
        n = 6 if m.detail else 4
        if m.detail and trim:
            w.arch(s, z-.05, width+.46, h+.28, TRIM, out, n)
            w.arch(s, z, width, h, pane, out+.05, n)
        else:
            w.arch(s, z, width, h, pane, out, n)
    else:
        w.panel(s, z, width, h, pane, out)
        if m.detail and trim:
            w.panel(s, z+h, width+.4, .3, TRIM, out)
    if m.detail and trim:
        w.panel(s, z-.2, width+.36, .2, TRIM, out+.06)
        if h > 1.3:
            w.panel(s, z+h*.47, width, .07, TRIM, out+.08)


def railing(m, w, path, z, h=.95):
    if not m.detail:
        return
    p = [w.xy(s, o) for s, o in path]
    for a, b in zip(p, p[1:]):
        for k in (.08, .5, 1):
            m.wire((*a, z+h*k), (*b, z+h*k), .032, IRON)
        steps = max(2, round(hypot(b[0]-a[0], b[1]-a[1])/.5))
        for i in range(steps):
            q = tuple(u+(v-u)*i/steps for u, v in zip(a, b))
            m.wire((*q, z), (*q, z+h), .02, IRON)


def balcony(m, w, s, z, width=3.05, depth=.95):
    p = [(s-width/2, 0), (s-width/2, depth), (s+width/2, depth), (s+width/2, 0)]
    if not m.detail:
        w.panel(s, z-.22, width, .22, CORNICE, depth)
        m.cap([w.xy(t, o) for t, o in p], z, TRIM)
    else:
        xy = poly(m, w, p, z-.22, z, CORNICE, TRIM)
        m.cap(xy[::-1], z-.22, CORNICE)
    railing(m, w, p, z)


def bay(m, w, s, tag):
    """The faceted window bays facing Broad Street."""
    shape = bump(s, 1.6, .87, 1.2)
    p = poly(m, w, shape, 5.75, 29.4, BRICK)
    low = [w.xy(t, o) for t, o in bump(s, .95, .5, .3)]
    big = [w.xy(t, o) for t, o in bump(s, 1.72, .95, 1.32)]
    for i in range(3):  # stone corbel
        m.quad((*low[i], 4.75), (*low[i+1], 4.75), (*big[i+1], 5.35), (*big[i], 5.35), STONE)
        m.quad((*big[i], 5.35), (*big[i+1], 5.35), (*big[i+1], 6.0), (*big[i], 6.0), STONE)
    m.cap(big, 6.0, STONE)
    for z, h, g in ((9.05, .42, .3), (29.2, .36, .24)):
        poly(m, w, bump(s, 1.6, .87, 1.2, g), z, z+h, CORNICE, CORNICE)
    railing(m, w, bump(s, 1.6, .87, 1.2, .1), 29.56, .8)
    for i, (a, b) in enumerate(zip(p, p[1:])):
        f = Wall(m, a, b)
        for k in range(1, 8):
            opening(m, f, f.length/2, FLOOR[k]+.75, 1.08 if i == 1 else .68, 1.85,
                    room=occupied(k, tag, i//2), trim=i == 1)
            if m.detail and k > 1:
                f.panel(f.length/2, FLOOR[k]+.1, f.length*.62, .36, TRIM, .04)


def turret(m, w, s, tag, base=9.4):
    """Slim faceted shafts between the iron balconies on the other three sides."""
    shape = bump(s, 1.35, .62, 1.15)
    p = poly(m, w, shape, 5.4 if base > 5 else 1, 33.2, SIDE)
    poly(m, w, bump(s, 1.35, .62, 1.15, .22), 4.85, 5.4, STONE, STONE)
    poly(m, w, bump(s, 1.35, .62, 1.15, .28), 9.05, 9.5, CORNICE, CORNICE)
    poly(m, w, bump(s, 1.35, .62, 1.15, .42), 33.0, 33.75, CORNICE, CORNICE)
    f = Wall(m, p[1], p[2])
    for k in range(1, 9):
        room = occupied(k, tag, 5)
        if k % 2:
            opening(m, f, f.length/2, FLOOR[k]+.95, .72, 1.5, room=room, trim=False)
        elif m.detail:  # oval lights
            ring = [f.pt(f.length/2+.36*cos(pi*i/4), FLOOR[k]+1.7+.68*sin(pi*i/4), .05) for i in range(8)]
            for i in range(1, 7):
                m.tri(ring[0], ring[i], ring[i+1], ROOM if room else PANE)
        else:
            f.panel(f.length/2, FLOOR[k]+1.1, .6, 1.2, ROOM if room else PANE)


def column_of_rooms(m, w, s, tag, door=False, width=1.15, floors=range(1, 9)):
    for k in floors:
        z, top = FLOOR[k], k == 8
        arch = door or k in (1, 8)
        opening(m, w, s, z+(.12 if door else .8), width, 2.4 if door else 1.8, arch, occupied(k, tag))
        if door and k != 2:
            balcony(m, w, s, z)
        if top and m.detail:
            w.box(s, z+2.95, .3, .16, .42, TRIM, .08)


def cornice_blocks(m, w, z, gap, h=.4, d=.42, start=.4):
    if m.detail:
        n = int((w.length-2*start)/gap)
        for i in range(n+1):
            s = start+(w.length-2*start)*i/n
            p = [(s-.11, 0), (s-.11, d), (s+.11, d), (s+.11, 0)]
            poly(m, w, p, z-h, z, TRIM)


def portico(m, w, s):
    """The main entrance: four columns, a plain entablature and pediment."""
    for i, (width, d) in enumerate(((7.4, 2.9), (6.7, 2.4), (6.0, 1.9))):
        w.box(s, .3*i, width, d, .3, STONE, d/2)
    for t in (-2.25, 2.25):
        w.box(s+t, .9, 1.45, 1.1, .75, STONE, .75)
        for u in (-.36, .36):
            m.column(*w.xy(s+t+u, .9), 1.65, .2, 2.75, STONE, 8 if m.detail else 5, .17, cap=False)
    w.box(s, 4.4, 6.0, 1.45, .75, STONE, .72)
    pediment(m, w, s, 5.15, 6.3, 1.3, 1.55, STONE, STONE)
    opening(m, w, s, .95, 2.5, 3.3, True, True, trim=True)
    if m.detail:
        w.panel(s, .95, .1, 2.1, DOOR, .16)
        w.panel(s, 2.95, 2.5, .13, DOOR, .16)


def pediment(m, w, s, z, width, h, d, face, roof):
    a, b, c = (w.pt(s-width/2, z+.14, d), w.pt(s+width/2, z+.14, d), w.pt(s, z+h, d))
    a2, b2, c2 = (w.pt(s-width/2, z+.14), w.pt(s+width/2, z+.14), w.pt(s, z+h))
    w.box(s, z, width, d, .14, roof, d/2)
    m.tri(a, b, c, face)
    m.tri(b2, a2, c2, face)
    m.quad(a, c, c2, a2, roof)
    m.quad(b, b2, c2, c, roof)
    if m.detail:
        for p, q in ((a, c), (c, b)):
            m.beam(p, q, .11, roof, 4)


def side_door(m, w, s):
    w.box(s, 0, 2.9, 1.1, .5, STONE, .55)
    w.box(s, .5, 2.4, .65, .5, STONE, .35)
    for t in (-1.0, 1.0):
        w.box(s+t, 1.0, .5, .55, 2.95, STONE, .28)
    w.box(s, 3.95, 2.8, .65, .5, STONE, .33)
    pediment(m, w, s, 4.45, 3.1, .95, .75, STONE, STONE)
    opening(m, w, s, 1.0, 1.5, 2.8, True, False, trim=False)


def arch_screen(m, y, z0, crown, top, depth, front):
    """A brick wall across the court with one great open arch."""
    half, r, n = (C1-C0)/2, 2.35, 12 if m.detail else 8
    spring = crown-r
    arc = [(MID-r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
    line = [(MID-r, z0)]+arc+[(MID+r, z0)]
    for face, flip in ((y, False), (y+depth, True)):
        def q(*p):
            v = [(x, face, z) for x, z in p]
            (m.quad if len(v) == 4 else m.tri)(*(v[::-1] if flip else v), BRICK if front else COURT)
        q((C0, z0), (MID-r, z0), (MID-r, spring), (C0, spring))
        q((MID+r, z0), (C1, z0), (C1, spring), (MID+r, spring))
        for i, ((a, b), (c, d)) in enumerate(zip(arc, arc[1:])):
            u, v = (C0 if i == 0 else a), (C1 if i == n-1 else c)
            q((a, b), (c, d), (v, top), (u, top))
            if i == 0:
                q((C0, spring), (a, b), (u, top))
            if i == n-1:
                q((c, d), (C1, spring), (C1, top))
    for (a, b), (c, d) in zip(line, line[1:]):  # reveal
        m.quad((a, y, b), (a, y+depth, b), (c, y+depth, d), (c, y, d), BASE)
    if front:
        for (a, b), (c, d) in zip(arc, arc[1:]):  # raised voussoirs
            def grow(x, z, k):
                return (MID+(x-MID)*k, y-.09, spring+(z-spring)*k)
            m.quad(grow(a, b, 1), grow(c, d, 1), grow(c, d, 1.1), grow(a, b, 1.1), TRIM)
        m.box(MID, y-.2, crown-.1, .5, .4, 1.25, TRIM)


def entrance_bridge(m):
    front = Wall(m, (C0, W), (C1, W))
    s = MID-C0
    # A roof terrace over the ground floor, then two open storeys stacked.
    for y, front_side in ((W, True), (-11.6, False)):
        arch_screen(m, y, 5.7, 15.9, 19.5, .6, front_side)
        arch_screen(m, y, 19.5, 28.8, 32.2, .6, front_side)
    under = [(C0, W+.6), (C1, W+.6), (C1, -11.6), (C0, -11.6)]
    for z, up in ((16.3, False), (19.5, True), (29.1, False)):
        m.cap(under if up else under[::-1], z, DECK if up else COURT)
    for z in (17.0, 29.75):  # arcades
        for i in range(4):
            opening(m, front, s+(i-1.5)*1.18, z, .74, 1.7, True, z < 20 and i in (0, 2))
        course(m, [(C0, W), (C1, W)], z-.45, .2, .16, TRIM)
    course(m, [(C0, W), (C1, W)], 19.25, .4, .35, CORNICE)
    railing(m, front, [(.3, .15), (2*s-.3, .15)], 19.65)
    # Stone balustrade
    front.box(s, 6.45, 2*s, .4, .22, STONE, -.1)
    front.box(s, 5.7, 2*s, .4, .16, STONE, -.1)
    for i in range(9 if m.detail else 5):
        n = 9 if m.detail else 5
        front.box(2*s*(i+.5)/n, 5.86, .24, .26, .6, STONE, -.1)
    # Low glazed ridge across the passage
    a, b, ridge = W-.45, -10.9, -14.2
    m.box(MID, (a+b)/2, 32.0, C1-C0, b-a, .35, CORNICE)
    x0, x1, z = C0, C1, 32.35
    m.quad((x0, a, z), (x1, a, z), (x1, ridge-.8, 33.7), (x0, ridge-.8, 33.7), SEAM)
    m.quad((x1, b, z), (x0, b, z), (x0, ridge+.8, 33.7), (x1, ridge+.8, 33.7), SEAM)
    m.quad((x0, ridge-.8, 33.7), (x1, ridge-.8, 33.7), (x1, ridge+.8, 33.7), (x0, ridge+.8, 33.7), SEAM)
    m.box(MID, ridge, 33.7, 1.8, 1.6, .6, glass("6c8784"), top=False)
    m.prism([(MID-.95, ridge-.85), (MID+.95, ridge-.85), (MID+.95, ridge+.85), (MID-.95, ridge+.85)],
            34.3, 34.85, SEAM, roof=[(MID-.1, ridge-.1), (MID+.1, ridge-.1), (MID+.1, ridge+.1), (MID-.1, ridge+.1)])


def broad_street(m):
    w = Wall(m, (N, W), (S, W))
    at = lambda x: x-N
    for j, side in enumerate((-1, 1)):
        for i, d in enumerate((6.0, 12.7)):
            x = MID+side*d
            bay(m, w, at(x), 3*j+i)
            opening(m, w, at(x), 1.35, 1.9, 3.0, True, occupied(j, i, 2))
        x = MID+side*9.35
        side_door(m, w, at(x))
        for k in range(1, 9):
            opening(m, w, at(x), FLOOR[k]+.6, 1.3 if k < 8 else 1.2, 2.0, k in (1, 2, 5, 8), occupied(k, j, 3))
            if k in (3, 4, 6, 7):
                w.box(at(x), FLOOR[k]+.25, 1.9, .34, .2, TRIM, .17)
                railing(m, w, [(at(x)-.8, .3), (at(x)+.8, .3)], FLOOR[k]+.45, .8)
        for d in (6.0, 12.7):
            opening(m, w, at(MID+side*d), FLOOR[8]+.55, 1.3, 2.1, True, occupied(j, 8, int(d)))
        # Paired terracotta piers at the corners, without their figures
        for d in (3.15, 3.8, 15.0, 15.55):
            w.box(at(MID+side*d), 29.75, .4, .4, 3.1, TRIM, .2)
        for d in (3.45, 15.25):
            w.box(at(MID+side*d), 29.2, 1.15, .5, .5, TRIM, .25)
    portico(m, w, at(MID))
    entrance_bridge(m)


def sides(m):
    south = Wall(m, (S, W), (S, E))
    straight = Wall(m, (N, 1.5), (N, W))
    bent = Wall(m, (BACK, E), (N, 1.5))

    def north(y):
        return (straight, 1.5-y) if y < 1.5 else (bent, (E-y)/(E-1.5)*bent.length)

    for tag, place in ((11, lambda y: (south, y-W)), (17, north)):
        for i, y in enumerate((-13.7, -.6, 13.6)):
            column_of_rooms(m, *place(y), tag+i)
        for i, y in enumerate((-10.4, -4.2, 3.6, 9.5)):
            column_of_rooms(m, *place(y), tag+4+i, door=True)
        for i, y in enumerate((-7.3, 6.5)):
            turret(m, *place(y), tag+9+i)
        for i, y in enumerate((-13.7, -10.4, -7.3, -4.2, -.6, 3.6, 6.5, 9.5, 13.6)):
            w, s = place(y)
            opening(m, w, s, 1.45, 1.5 if i % 2 == 0 else 1.1, 2.8 if i % 2 == 0 else 2.2, i % 2 == 0,
                    occupied(tag, i, 1))
    rear = Wall(m, (S, E), (BACK, E))
    at = lambda x: S-x
    for i, x in enumerate((13.9, 7.0, -7.6, -10.7)):
        column_of_rooms(m, rear, at(x), 31+i)
    for i, x in enumerate((-2.6, 2.0)):
        column_of_rooms(m, rear, at(x), 37+i, door=True)
    for i, x in enumerate((-4.8, 4.2)):
        turret(m, rear, at(x), 41+i)
    shaft = bump(at(-.3), 1.05, .6, .7)
    p = poly(m, rear, shaft, 5.4, 32.9, SIDE)
    f = Wall(m, p[1], p[2])
    for k in range(1, 9):
        opening(m, f, f.length/2, FLOOR[k]+.8, .85, 1.75, room=occupied(k, 43), trim=False)
    for i, x in enumerate((13.9, 7.0, 1.0, -2.6, -7.6, -10.7)):
        opening(m, rear, at(x), 1.5, 1.2, 2.3, True, i == 3)
    # Rear flue
    p = [(at(11.6), 0), (at(11.6), 1.1), (at(9.4), 1.1), (at(9.4), 0)]
    poly(m, rear, p, 0, 38.8, SIDE, IRON)


def court(m):
    ring = [(C0, -11), (C0, CE), (C1, CE), (C1, -11)]  # faces look into the court
    for j, (a, b) in enumerate(zip(ring, ring[1:])):
        w = Wall(m, a, b)
        if j == 1:
            stops = (1.4, 3.8)
        else:
            stops = (2.0, 9.6)
            s = 5.7
            p = poly(m, w, bump(s, 1.3, .7, .7), 5.7, 32.8, COURT, COURT)
            f = Wall(m, p[1], p[2])
            for k in range(1, 9):
                opening(m, f, f.length/2, FLOOR[k]+.8, .85, 1.7, room=occupied(k, j, 6), trim=False)
        for i, s in enumerate(stops):
            for k in range(1, 10):
                opening(m, w, s, FLOOR[k]+.75, .95, 1.55, room=occupied(k, i, j+7), trim=False)


def shell(m):
    wings = [(N, W), (C0, W), (C0, CE), (C1, CE), (C1, W), (S, W), (S, E), (BACK, E), (N, 1.5)]
    m.prism(FRONT, 0, 5.7, BASE, DECK)
    for a, b in edges(wings):
        front = a[1] == b[1] == W
        inner = a[0] in (C0, C1) and b[0] in (C0, C1)
        tint = COURT if inner else BRICK if front else SIDE
        m.quad((*a, 5.7), (*b, 5.7), (*b, CROWN), (*a, CROWN), tint)
    outside = [(C1, W), (S, W), (S, E), (BACK, E), (N, 1.5), (N, W), (C0, W)]
    course(m, FRONT, 0, 1.0, .14, STONE, True)
    course(m, FRONT, 5.1, .28, .14, TRIM, True)
    course(m, outside, 9.05, .42, .34, CORNICE, under=True)
    for z in (15.75, 22.5) if m.detail else ():
        course(m, outside, z, .22, .09, TRIM)
    course(m, outside, 29.2, .22, .14, TRIM)
    course(m, outside, 33.0, .45, .66, CORNICE, under=True)
    for a, b in zip(outside, outside[1:]):
        cornice_blocks(m, Wall(m, a, b), 33.0, 1.0)

    # Attic storey, set in behind the main cornice with faceted corners
    k = .25
    attic = [(C1, W+2.6), (C1+2.2, W+k), (S-2.4, W+k), (S-k, W+2.6), (S-k, E-2.2), (S-2.2, E-k),
             (BACK+1.6, E-k), (BACK-.3, E-2.4), (N+k, 1.5), (N+k, W+2.6), (N+2.4, W+k),
             (C0-2.2, W+k), (C0, W+2.6)]
    loop = attic+[(C0, CE), (C1, CE)]
    m.sides(loop, CROWN, loop, 36.05, SIDE)
    # The flat top of the cornice behind the attic's cut corners
    for ring in ([(C1, W), (S, W), (S, W+2.9), (C1, W+2.9)], [(N, W), (C0, W), (C0, W+2.9), (N, W+2.9)],
                 [(S-2.8, E-2.8), (S, E-2.8), (S, E), (S-2.8, E)],
                 [(BACK-.4, E-2.8), (BACK+2.2, E-2.8), (BACK+2.2, E), (BACK, E)]):
        m.cap(ring, CROWN, CORNICE)
    course(m, attic, 35.75, .4, .42, CORNICE, under=True)
    course(m, [(C0, W+2.6), (C0, CE), (C1, CE), (C1, W+2.6)], 35.85, .3, .3, CORNICE)
    for i, (a, b) in enumerate(zip(attic, attic[1:])):
        w = Wall(m, a, b)
        if w.length < 4:
            opening(m, w, w.length/2, 33.95, .9, 1.45, True, occupied(i, 9))
            continue
        if i in (1, 10):
            spots = [(-2.7, True), (0, False), (2.7, True)]
        else:
            n = round(w.length/3.0)
            spots = [((j+.5-n/2)*w.length/n, True) for j in range(n)]
        for j, (s, arch) in enumerate(spots):
            opening(m, w, w.length/2+s, 33.95, 1.25, 1.45, arch, occupied(j, i, 9))
            if m.detail:
                w.box(w.length/2+s-1.35, CROWN, .32, .18, 2.3, TRIM, .09)
        cornice_blocks(m, w, 35.75, 1.2, .26, .28)

    # Stepped false fronts above both wings
    for x, a, b in ((-8.7, N+2.4, C0-2.2), (9.7, C1+2.2, S-2.4)):
        c, width = (a+b)/2, b-a
        m.box(c, W+.65, 36.15, width, .9, 2.1, BRICK, top=False, bottom=False)
        m.box(c, W+.65, 38.25, width+.7, 1.6, .38, CORNICE)
        w = Wall(m, (a, W+.2), (b, W+.2))
        s = x-a
        opening(m, w, s, 36.45, 1.5, 1.15, True, False)
        for t in (-3.7, -1.65, 1.65, 3.7):
            if 0 < s+t < width:
                w.box(s+t, 36.15, .38, .2, 2.1, TRIM, .1)
        m.box(x, W+.75, 38.63, 3.3, 1.1, 1.75, BRICK, top=False, bottom=False)
        p = Wall(m, (x-2.1, W-.25), (x+2.1, W-.25))
        front = Wall(m, (x-2.1, W+1.5), (x+2.1, W+1.5))
        pediment(m, front, 2.1, 40.38, 4.2, 1.62, 1.8, BRICK, CORNICE)
        if m.detail:
            q = Wall(m, (x-1.65, W+.2), (x+1.65, W+.2))
            q.panel(1.65, 38.95, 1.9, 1.05, TRIM, .05)
            for t in (.2, 3.1):
                q.box(t, 38.63, .34, .16, 1.75, TRIM, .08)


def roof(m):
    """Low curved roofs rise from the attic and join a higher range at the rear."""
    rise = [(0, 0), (1.5, 1.0), (3.4, 2.15), (5, 2.95), (6.6, 3.4), (8.2, 4.05), (30, 4.05)]

    def edge(y):
        return N+.1 if y <= 1.5 else N+.1+(y-1.5)/(E-1.5)*(BACK-N)

    def height(x, y):
        lane = max(C0-x, x-C1, 0)
        d = min(x-edge(y), S-.1-x, hypot(lane, max(y-CE, 0)))
        if y > 12:
            d = min(d, 8.2-(y-12)*.7)
        d = max(d, 0)
        for (a, b), (c, e) in zip(rise, rise[1:]):
            if d <= c:
                return 36.12+b+(e-b)*(d-a)/(c-a)
        return 40.17

    stations = (0, .24, .5, .76, 1)
    rows = (W+.7, W+2.6, CE, 2.4, 4.2, 6.4, 8.8, 12, E-2.3, E-.3)
    grid = []
    for i, y in enumerate(rows):
        n, c0, c1, s = edge(y), C0, C1, S-.1
        if i == 0:
            n, c0, c1, s = N+2.1, C0-1.9, C1+1.9, S-2.1
        xs = [n+(c0-n)*t for t in stations]+[c1+(s-c1)*t for t in stations]
        if i == len(rows)-1:  # stay behind the cut rear corners
            n, s = BACK+1.8, S-2.3
            xs = [n+(c0-n)*t for t in stations]+[c1+(s-c1)*t for t in stations]
        if i == 0:
            zs = [height(x, rows[1]) for x in [edge(rows[1])+(C0-edge(rows[1]))*t for t in stations]]
            zs += zs[::-1]
        else:
            zs = [height(x, y) for x in xs]
            if i == len(rows)-1:
                zs[0] = zs[-1] = 36.12
        grid.append([(x, y, z) for x, z in zip(xs, zs)])
    for i, (a, b) in enumerate(zip(grid, grid[1:])):
        for j in range(9):
            if j == 4 and i < 2:
                continue
            m.quad(a[j], a[j+1], b[j+1], b[j], ROOF)
    # Upper rear wall, one storey taller than the sides
    x0, x1 = -11.0, 13.8
    m.box((x0+x1)/2, E-.42, 36.1, x1-x0, .5, 2.7, SIDE, top=False, bottom=False)
    m.box((x0+x1)/2, E-.42, 38.8, x1-x0+.6, 1.1, .3, CORNICE)
    rear = Wall(m, (x1, E-.17), (x0, E-.17))
    for i in range(9):
        opening(m, rear, 1.5+i*2.72, 36.6, 1.05, 1.55, True, occupied(i, 2, 8))
    for x in (-2.7, 1.5, 4.5):
        m.box(x, E-.6, 38.9, 1.5, .8, 2.0, SIDE, top=CORNICE, bottom=False)


def equipment(m):
    # Lift housing at the northeast corner, the highest point
    m.box(-8.55, 14.0, 37.6, 3.5, 4.5, 6.2, "c4b69b", top=False, bottom=False)
    m.box(-8.55, 14.0, 43.8, 3.8, 4.8, .2, CORNICE)
    if m.detail:
        Wall(m, (-6.8, 16.25), (-10.3, 16.25)).panel(1.75, 41.4, 1.1, 1.3, PANE)
    # Service decks cut into the outer roof slopes, with condensers
    for side, x in ((-1, -11.3), (1, 12.1)):
        m.box(x, -6.0, 37.0, 2.5, 16.5, 1.75, DECK)
        m.box(x-side*.25, 3.4, 38.75, 1.7, 2.0, .9, DECK)
        n = 7
        for i in range(n):
            y = -13+i*1.6
            m.box(x-side*.3, y, 38.75, 1.0, 1.3, 1.1, "a9adab", bottom=False)
            if m.detail:
                m.column(x-side*.3, y, 39.85, .4, .05, IRON, 8)
        c = MID+side*6.9
        m.box(c, 5.6, 38.6, 2.4, 2.4, 1.6, "b9bcba", bottom=False)
        m.box(c, 5.6, 40.2, 1.1, 1.1, .75, "9ea3a2", bottom=False)
        m.column(c-side*.3, 2.9, 37.6, .75, 1.5, "b9bcba", 10 if m.detail else 6)
    for i, (x, y) in enumerate(((-2, 9.5), (.8, 8.4), (2.6, 11.7), (5.4, 11.1), (8.6, 10.2), (-5.6, 9), (10.6, 13.4))):
        if m.detail or i % 2 == 0:
            m.column(x, y, 39.0, .22, 2.0, "9b9f9e", 6 if m.detail else 4)
            if m.detail:
                m.column(x, y, 41.0, .38, .22, "9b9f9e", 6)


def sign_frames(m):
    """Open steel scaffolds with three blank rows. No letters."""
    for side, x in ((-1, -14.2), (1, 15.2)):
        y0, y1 = -15.0, -4.6
        low = 36.4
        n = 7
        for i in range(n):
            y = y0+(y1-y0)*i/(n-1)
            m.beam((x, y, low), (x, y, 43.4), .07, IRON, 4)
            if m.detail or i % 2 == 0:
                m.beam((x-side*2.6, y, 37.6), (x, y, 41.0), .055, IRON, 3)
            if m.detail and i < n-1:
                y2 = y0+(y1-y0)*(i+1)/(n-1)
                m.wire((x, y, low), (x, y2, 39.0), .04, IRON)
                m.wire((x-side*2.6, y, 37.6), (x-side*2.6, y2, 37.6), .05, IRON)
        for z, a, b in ((37.6, 1.6, 1.6), (39.7, 0, 0), (41.8, 2.1, 2.1)):
            p, q = y0+a, y1-b
            m.box(x+side*.14, (p+q)/2, z, .1, q-p, 1.3, RED)
            for h in (z-.06, z+1.3):
                m.box(x+side*.2, (p+q)/2, h, .1, q-p, .08, TUBE)


def build(m):
    shell(m)
    broad_street(m)
    sides(m)
    court(m)
    roof(m)
    equipment(m)
    sign_frames(m)
    m.light(MID, W-1.4, 3.2, 6, "ffd39a")
