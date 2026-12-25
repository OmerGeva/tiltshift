"""Kirti College, Dadar West. Two classroom wings meet at a rounded entrance.

Local metres, +Y north. The entrance looks almost due south.
"""
from math import cos, sin, tan, radians, pi
from art import glass, metal, pavers, standing_seam, warm

# Plan. A and B are the headings of the outer walls, walked west wing first.
A, B = radians(-53), radians(47)
R = 9.65                      # rounded corner, tangent to both outer walls
CROSS = (-.3, -21.8)          # where the straight outer walls would meet
WEST, EAST = 79.7, 57.9       # straight lengths beyond the curve
DEEP_W, DEEP_E = 14.3, 12.9   # wing depths, ledges included
LEDGE, BACK = 1.05, .5        # wall set back behind the outer and court ledges

FLOORS = (.75, 4.5, 8.0, 11.5)
TOP = 15.0
RIDGE = 17.0


def move(p, heading, along, left=0):
    return (p[0]+along*cos(heading)-left*sin(heading),
            p[1]+along*sin(heading)+left*cos(heading))


def meet(p, a, q, b):
    t = ((q[0]-p[0])*sin(b)-(q[1]-p[1])*cos(b)) / (cos(a)*sin(b)-sin(a)*cos(b))
    return move(p, a, t)


REACH = R*tan((B-A)/2)
P = move(CROSS, A, -REACH)
Q = move(CROSS, B, REACH)
C = move(P, A, 0, R)
FRONT = (A+B)/2 - pi/2
HALF = (B-A)/2


def west(s, d):
    """s back from the curve along the west wing, d in from its outer line."""
    return move(P, A, -s, d)


def east(s, d):
    return move(Q, B, s, d)


def arc(t, r):
    return (C[0]+r*cos(FRONT+t), C[1]+r*sin(FRONT+t))


def bend(inset, n):
    return [arc(-HALF+2*HALF*i/n, R-inset) for i in range(n+1)]


def outer(inset, n=12):
    return [west(WEST, inset), *bend(inset, n), east(EAST, inset)]


def inner(d=0):
    """Court side, east end first. d shifts the line toward the court."""
    nook = meet(west(0, DEEP_W+d), A, east(0, DEEP_E+d), B)
    return [east(EAST, DEEP_E+d), nook, west(WEST, DEEP_W+d)]


NOOK = inner(-BACK)[1]
CUT_W = -((NOOK[0]-P[0])*cos(A)+(NOOK[1]-P[1])*sin(A))
CUT_E = (NOOK[0]-Q[0])*cos(B)+(NOOK[1]-Q[1])*sin(B)
BLUE_END = 57.5               # metal roof stops here on the west wing


# The attached teaching block closes the court. u runs southeast along its
# sawtooth front, v away from the court.
SAW = radians(-43)


def block(u, v):
    return move((7.3, 58.9), SAW, u, v)


BLOCK = [block(*p) for p in ((-30.3, 0), (32, 0), (32, 11.6), (46.9, 11.6), (46.9, 24.3),
                             (-40.6, 24.3), (-40.6, -8.2), (-30.3, -8.2))]
BLOCK_FLOORS = (.3, 4.0, 7.7)
BLOCK_TOP = 11.3

YARD = [block(-41.4, -9), block(-30.1, -9), block(-30.1, -.2), block(32.3, -.2)]
GROUND = [west(WEST+2.5, -2.5), west(12, -3), move(arc(-.55, R+7.5), 0, 0),
          arc(0, R+9.5), arc(.55, R+7.5), east(12, -3), east(EAST+1, -2.5),
          block(48, 10.5), block(48, 25.4), block(-41.7, 25.4), block(-41.7, -9.3)]
WALK = "b9ae9c"
GATE_END = arc(0, R+8.6)

PLACE = dict(
    name="Kirti M. Doongursee College Main Building",
    at=[72.8311855, 19.0209446],
    angle=0,
    group="attraction",
    view=[4, 4, 6, 18.5, 57, -16],
    detail=54,
    replace=[outer(0, 8) + inner(), BLOCK],
    lot=dict(ground=GROUND,
             driveway=dict(path=[arc(0, R+2.6), GATE_END], width=5.2, color="b9ae9c")),
)

WALL = "d8d3c4"
WHITE = "e9e5d9"
SOFFIT = "aaa598"
GREY = "8b8780"
PALE = "b3aea3"
LINE = "efece2"
CONCRETE = "bdb8aa"
DECK = "a9a598"
PANE = glass("34434b")
LAMP = warm("77756c")
FRAME = "594a3e"
BLUE = standing_seam("3f84b4")
TRIM = "2f6b98"
STONE = "9d9181"
RED = "a8433a"
EARTH = "b58b63"


def band(m, near, far, low, high, tint, ends=True):
    """A projecting slab between two matching paths. far is on the open side."""
    for a, b, c, d in zip(near, near[1:], far, far[1:]):
        m.quad((*a, high), (*c, high), (*d, high), (*b, high), tint)
        m.quad((*c, low), (*d, low), (*d, high), (*c, high), tint)
        m.quad((*a, low), (*b, low), (*d, low), (*c, low), SOFFIT)
    if ends:
        a, c = near[0], far[0]
        m.quad((*a, low), (*c, low), (*c, high), (*a, high), tint)
        a, c = near[-1], far[-1]
        m.quad((*c, low), (*a, low), (*a, high), (*c, high), tint)


def parapet(m, path, z, h, thick=.24, tint=WHITE):
    """Outer face, coping and inside face. Path runs with outside on its right."""
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        s = w.length
        m.quad(w.pt(0, z), w.pt(s, z), w.pt(s, z+h), w.pt(0, z+h), tint)
        m.quad(w.pt(0, z+h), w.pt(s, z+h), w.pt(s, z+h, -thick), w.pt(0, z+h, -thick), CONCRETE)
        m.quad(w.pt(s, z, -thick), w.pt(0, z, -thick), w.pt(0, z+h, -thick),
               w.pt(s, z+h, -thick), CONCRETE)


def rooms(m, a, b, count, seed, street, floors=FLOORS, top=TOP):
    """One pane per bay and floor. The same rooms are lit at both scales."""
    w = m.wall(a, b)
    step = w.length/count
    for f, base in enumerate(floors):
        sill, high = (base+.95, 1.75) if street else (base+1.05, 1.5)
        for i in range(count):
            s = (i+.5)*step
            wide = step-1.05 if street else step-1.75
            on = (i*i*3+i*5+f*f*7+f*13+seed*5+i*f*11) % 19 < 3
            w.panel(s, sill, wide, high, LAMP if on else PANE, .05)
            if not m.detail:
                continue
            for k in (-1, 1):
                w.panel(s+k*wide/6, sill, .09, high, FRAME, .085)
            w.panel(s, sill+high*.68, wide, .07, FRAME, .08)
            if street:
                w.panel(s, sill-.13, wide+.16, .13, WHITE, .12)
            elif (i*5+f*3+seed) % 11 == 0:
                w.box(s+wide*.29, sill+.1, .85, .36, .56, "d5d4cd", .22)
    if m.detail:
        for i in range(count+1):
            s = min(max(i*step, .2), w.length-.2)
            if street:
                w.box(s, floors[0], .3, .5, top-floors[0], WHITE, .2, top=False)
            elif i % 3 == 0:
                w.panel(s, .3, .14, top-.4, GREY, .13)


def ledges(m):
    n = 14 if m.detail else 10
    band(m, outer(LEDGE, n), outer(0, n), FLOORS[1]-.26, FLOORS[1], CONCRETE)
    # Upper ledges stop at the entrance screens.
    for z in FLOORS[2:]:
        for path in (lambda d: [west(WEST, d), west(0, d), arc(-.77, R-d)],
                     lambda d: [arc(.77, R-d), east(0, d), east(EAST, d)]):
            band(m, path(LEDGE), path(0), z-.26, z, CONCRETE)
    court, edge = inner(-BACK), inner()
    for z in FLOORS[1:]:
        band(m, court, edge, z-.16, z+.02, CONCRETE)


def body(m):
    n = 14 if m.detail else 10
    ring = outer(LEDGE, n) + inner(-BACK)
    m.prism(ring, 0, TOP, WALL, cap=False)
    front, back = LEDGE, DEEP_E-BACK
    m.cap([east(CUT_E, front), east(EAST, front), east(EAST, back), NOOK], TOP, DECK)
    parapet(m, [east(CUT_E, front), east(EAST, front), east(EAST, back), NOOK], TOP, .95)
    back = DEEP_W-BACK
    m.cap([west(WEST, front), west(BLUE_END, front), west(BLUE_END, back), west(WEST, back)],
          TOP, DECK)
    parapet(m, [west(BLUE_END, back), west(WEST, back), west(WEST, front),
                west(BLUE_END, front)], TOP, 1.35)


def metal_roofs(m):
    # West wing: a long shallow gable over the top classrooms.
    a, b = CUT_W, BLUE_END
    lo, hi = LEDGE-.65, DEEP_W-BACK+.45
    mid, eave, peak = (lo+hi)/2, TOP+.12, TOP+1.1
    street = [(*west(b, lo), eave), (*west(a, lo), eave), (*west(a, mid), peak), (*west(b, mid), peak)]
    court = [(*west(a, hi), eave), (*west(b, hi), eave), (*west(b, mid), peak), (*west(a, mid), peak)]
    m.quad(*street, BLUE)
    m.quad(*court, BLUE)
    m.tri((*west(b, hi), eave), (*west(b, lo), eave), (*west(b, mid), peak), WHITE)
    m.tri((*west(a, lo), eave), (*west(a, hi), eave), (*west(a, mid), peak), WHITE)
    for d in (lo, hi):
        m.beam((*west(b, d), eave), (*west(a, d), eave), .13, TRIM, 4)

    # The fan above the entrance falls to either side of a ridge on the axis.
    n = 14 if m.detail else 10
    ux, uy = -sin(FRONT), cos(FRONT)

    def lift(p):
        return RIDGE-.15*abs((p[0]-C[0])*ux+(p[1]-C[1])*uy)

    rim = [west(CUT_W, LEDGE-.65), *bend(LEDGE-.65, n), east(CUT_E, LEDGE-.65)]
    half = len(rim)//2
    for side in (rim[:half+1], rim[half:]):
        for p, q in zip(side, side[1:]):
            m.tri((*p, lift(p)), (*q, lift(q)), (*NOOK, lift(NOOK)), BLUE)
    wall = [west(CUT_W, LEDGE), *bend(LEDGE, n), east(CUT_E, LEDGE)]
    for p, q in zip(wall, wall[1:]):
        m.quad((*p, TOP), (*q, TOP), (*q, lift(q)-.05), (*p, lift(p)-.05), WHITE)
    for p, q in ((wall[-1], NOOK), (NOOK, wall[0])):
        m.quad((*p, TOP), (*q, TOP), (*q, lift(q)-.05), (*p, lift(p)-.05), WHITE)
    for p, q in zip(rim, rim[1:]):
        m.beam((*p, lift(p)), (*q, lift(q)), .15, TRIM, 4)


def tanks(m):
    for i, d in enumerate((4.0, 6.5, 9.0)):
        x, y = east(CUT_E+3.2, d)
        m.box(x, y, TOP, 2.2, 2.2, .35, CONCRETE, B)
        m.column(x, y, TOP+.35, .92, 1.25, "25292b", 12 if m.detail else 7, .84)
        if m.detail:
            m.column(x, y, TOP+1.6, .3, .13, "31373a", 8)
    x, y = east(EAST-6, 6)
    m.box(x, y, TOP, 5.2, 4.3, 1.35, WALL, B, CONCRETE)


def screens(m):
    """Two tall panels, each split by crossing lines into light and dark facets."""
    low, high = FLOORS[1], TOP+.45
    n = 8 if m.detail else 4
    r = R-.3
    for side in (-1, 1):
        a, b = (.2, .76) if side > 0 else (-.76, -.2)
        for i in range(n):
            u, v = i/n, (i+1)/n
            p, q = arc(a+(b-a)*u, r), arc(a+(b-a)*v, r)

            def cut(t):
                one, two = low+(high-low)*t, high-(high-low)*t
                return min(one, two), max(one, two)
            (u1, u2), (v1, v2) = cut(u), cut(v)
            for z1, z2, z3, z4, tint in ((low, low, v1, u1, PALE), (u1, v1, v2, u2, GREY),
                                         (u2, v2, high, high, PALE)):
                m.quad((*p, z1), (*q, z2), (*q, z3), (*p, z4), tint)
            m.quad((*p, high), (*q, high), (*arc(a+(b-a)*v, R-LEDGE), high),
                   (*arc(a+(b-a)*u, R-LEDGE), high), CONCRETE)
            if m.detail:
                e, g = arc(a+(b-a)*u, r+.05), arc(a+(b-a)*v, r+.05)
                m.beam((*e, u1), (*g, v1), .06, LINE, 4)
                m.beam((*e, u2), (*g, v2), .06, LINE, 4)
        # Return faces. The one beside the white bay is splayed.
        near, away = side*.2, side*.76
        for t, s, flip in ((near, side*.15, side > 0), (away, away, side < 0)):
            p, q = arc(s, R-LEDGE+.03), arc(t, r)
            if not flip:
                p, q = q, p
            m.quad((*p, low), (*q, low), (*q, high), (*p, high), WHITE)


def entrance(m):
    # White centre bay with one tall louvred stair window.
    w = m.wall(arc(-.15, R-LEDGE+.05), arc(.15, R-LEDGE+.05))
    s = w.length/2
    w.panel(s, FLOORS[1], w.length, TOP-FLOORS[1]+.3, WHITE, .02)
    w.panel(s, 6.25, 1.25, 6.4, PANE, .06)
    w.panel(s, 8.17, 1.25, .64, LAMP, .075)
    for i in range(11 if m.detail else 4):
        z = 6.25+6.28*i/(10 if m.detail else 3)
        w.box(s, z, 1.42, .32, .12, FRAME, .16)
    if m.detail:
        for z in (6.2, 7.95, 9.7, 11.45, 13.2, 14.4):
            for k in (-1, 1):
                w.panel(s+k*(w.length/4+.33), z, w.length/2-.68, .05, GREY, .04)

    # Blank canopy fascia. It narrows toward the front.
    z, h = FLOORS[1]-.36, .84
    a, b = arc(-.42, R-.2), arc(.42, R-.2)
    tip = arc(0, R+2.35)
    heading = FRONT+pi/2
    c, d = move(tip, heading, -3.55), move(tip, heading, 3.55)
    ring = [a, c, d, b]
    m.prism(ring, z, z+h, CONCRETE, bottom=True)
    m.wall(c, d).panel(3.55, z+.1, 6.7, h-.2, GREY, .04)

    # Steps, doors and plain noticeboards below it.
    count = 5 if m.detail else 2
    for i in range(count):
        out = 2.45-1.6*i/count
        top = FLOORS[0]*(i+1)/count
        x, y = arc(0, R-LEDGE+out/2)
        m.box(x, y, 0, 7.4, out, top, STONE, heading, bottom=False)
    g = m.wall(arc(-.45, R-LEDGE+.36), arc(.45, R-LEDGE+.36))
    s = g.length/2
    g.box(s, FLOORS[0], g.length, .34, 3.3, "c8bca5", -.17)
    for k in (-1, 1):
        g.panel(s+k*1.75, FLOORS[0], 1.55, 2.55, FRAME, .03)
        g.panel(s+k*1.75, FLOORS[0]+.12, 1.3, 2.3, LAMP if k < 0 else PANE, .06)
        if m.detail:
            g.panel(s+k*1.75, FLOORS[0]+.12, .08, 2.3, FRAME, .09)
            g.panel(s+k*3.15, FLOORS[0]+1.05, .95, 1.25, "7d7466", .04)
    m.light(*arc(0, R+1.5), 3.4, 6.5, "ffd8a0")


def court_block(m):
    """Plain massing for the attached college block. Only its court front has relief."""
    m.prism(BLOCK, 0, BLOCK_TOP, WALL, cap=DECK)
    parapet(m, BLOCK+BLOCK[:1], BLOCK_TOP, .8)
    for i, (a, b) in enumerate(zip(BLOCK, BLOCK[1:]+BLOCK[:1])):
        if i:
            count = max(2, round(m.wall(a, b).length/4.7))
            rooms(m, a, b, count, i+2, False, BLOCK_FLOORS, BLOCK_TOP)
    # Angled white blades hide narrow windows. The two halves mirror each other.
    mid, half, step = .85, 5, 4.35
    for side in (-1, 1):
        for i in range(6):
            def at(t, out):
                return block(mid+side*(half+(i+t)*step), -out)
            blade = [at(0, 0), at(.7, 1.55), at(.7, 0)]
            m.prism(blade if side > 0 else blade[::-1], 3.7, BLOCK_TOP+.8, WHITE, bottom=True)
            a, b = (at(.71, 0), at(1, 0)) if side > 0 else (at(1, 0), at(.71, 0))
            w = m.wall(a, b)
            for f, z in enumerate(BLOCK_FLOORS[1:]):
                w.panel(w.length/2, z+.95, 1.1, 1.75, LAMP if (i*5+f*3+side) % 9 == 0 else PANE, .06)
            a, b = (at(.1, 0), at(.8, 0)) if side > 0 else (at(.8, 0), at(.1, 0))
            w = m.wall(a, b)
            w.panel(w.length/2, 1.3, 2.4, 1.5, PANE, .05)
    # Stair tower with a grey bowed centre and small square windows.
    top = 15.3
    for side in (-1, 1):
        x, y = block(mid+side*3.75, .75)
        m.box(x, y, 0, 2.3, 4.5, top, WHITE, SAW, CONCRETE)
    n = 6 if m.detail else 4
    bow = [block(mid-2.65+5.3*i/n, -1.1-.75*sin(pi*i/n)) for i in range(n+1)]
    m.prism(bow+[block(mid+2.65, 2.9), block(mid-2.65, 2.9)], 3.6, top-.15, GREY, cap=DECK)
    w = m.wall(block(mid-2.6, -1.9), block(mid+2.6, -1.9))
    for z in (5.0, 8.4, 11.9):
        w.panel(2.6, z, 1.15, 1.1, PANE, .04)
    band(m, [block(mid-3.3, 0), block(mid+3.3, 0)], [block(mid-3.3, -3.4), block(mid+3.3, -3.4)],
         3.3, 3.85, CONCRETE)
    w = m.wall(block(mid-2.6, 0), block(mid+2.6, 0))
    w.panel(2.6, .1, 4.6, 3.0, FRAME, .05)


def ground(m):
    # Bare playing court between the wings, then the paved approach.
    nook = inner(.3)
    m.cap([nook[1], nook[0], *YARD[::-1], nook[2]], .06, EARTH)
    m.cap([arc(-.7, R-LEDGE), arc(-.55, R+7), arc(0, R+8.8), arc(.55, R+7), arc(.7, R-LEDGE)],
          .07, pavers("b8ad9b"))
    w = m.wall(arc(0, R+2.4), GATE_END)
    m.quad(w.pt(0, .1, 2.6), w.pt(w.length, .1, 2.6), w.pt(w.length, .1, -2.6),
           w.pt(0, .1, -2.6), WALK)
    # Low red planters at the foot of the building.
    for k in (-1, 1):
        p = arc(k*.72, R+.75)
        m.box(*p, 0, 4.4, 1.2, .55, RED, FRONT+k*.72+pi/2, "4f6b3b")
        if m.detail:
            for j in (-1.4, -.4, .7, 1.6):
                x, y = move(p, FRONT+k*.72+pi/2, j)
                m.ellipsoid(x, y, .95, .62, .55, .62, "55793f", 6, 4, j)
    court = inner(4.2)
    w = m.wall(court[2], court[1])
    for i, s in enumerate((9, 21, 33, 46, 58)):
        x, y = w.xy(s)
        m.box(x, y, 0, 2.6, 2.6, .4, RED, w.angle, "6b5a40")
        m.tree(x, y, .35, 9.2+(i*37 % 5)*.7)
    for x, y, h in ((*west(16, -1.4), 8.3), (*east(14, -1.4), 8.7)):
        m.tree(x, y, 0, h)


def build(m):
    body(m)
    ledges(m)
    rooms(m, west(WEST, LEDGE), west(0, LEDGE), 18, 1, True)
    rooms(m, east(0, LEDGE), east(EAST, LEDGE), 13, 4, True)
    court = inner(-BACK)
    rooms(m, court[0], court[1], 11, 2, False)
    rooms(m, court[1], court[2], 17, 6, False)
    for a, b, seed in ((east(EAST, LEDGE), court[0], 3), (court[2], west(WEST, LEDGE), 5)):
        rooms(m, a, b, 2, seed, False)
    court_block(m)
    metal_roofs(m)
    tanks(m)
    screens(m)
    entrance(m)
    ground(m)
