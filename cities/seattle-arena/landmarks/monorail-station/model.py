"""Seattle Center Monorail station, an open steel shed over two parked trains.

Local z = 0 is the maintenance floor at NAVD88 39.2 m in the USGS 2021 survey.
Roof edges, skylights, platforms and beams follow straight survey lines, which
converge toward the guideway at the east end. South is the street side.
"""
from math import cos, pi, sin
from art import alabaster, clear_glass, glass, leaf, lit, metal, standing_seam, window

WEST, EAST = -25.8, 25.2        # roof ends, measured
SKY0, SKY1 = -13.4, 24.5        # skylight ends, measured
DECK, SOFFIT = 3.7, .27         # platform top measured, roof depth estimated
HALF = 1.4                      # skylight half width
TRACK = 1.72                    # half gap between platforms


def north(x): return 5.12+.02846*x       # north track axis
def south(x): return -3.93+.1069*x       # south track axis
def back(x): return 10.71+.0085*x        # north roof edge
def front(x): return south(x)-5.9        # south roof edge
def valley(x): return (north(x)+south(x))/2


PLACE = dict(
    name="Seattle Center Monorail Station", at=[-122.34972674, 47.62123712], angle=0,
    group="attraction", view=[2, -1, 3.6, 19.15, 60, -32], anchor=[0, 0, 9],
    replace=[[(WEST, front(WEST)), (EAST, front(EAST)), (EAST, back(EAST)), (WEST, back(WEST))]],
)

ROOF = standing_seam("c9c6bc")
STEEL = metal("2d3135")
UNDER = "85898a"
CONCRETE = "b6b3aa"
FLOOR = "a09f9a"
WALL = "8d8b84"
RAIL = "e8e8e2"
MESH = "cbcfcb"
YELLOW = "d9a533"
CREAM = "ebe6d6"
PANE = glass("344a53")
ROOM = window("ffdca0")
TUBE = lit("fff0d2")
BAYS = [-24.4+4.84*i for i in range(11)]


def strip(m, a, b, za, zb, x0, x1, tint, up=True):
    """A sloping plane between two survey lines, a south of b."""
    p = [(x0, a(x0), za), (x1, a(x1), za), (x1, b(x1), zb), (x0, b(x0), zb)]
    m.quad(*(p if up else p[::-1]), tint)


def slab(m, a, b, x0, x1, z, top, tint, side):
    m.prism([(x0, a(x0)), (x1, a(x1)), (x1, b(x1)), (x0, b(x0))], z, top, side, cap=tint, bottom=True)


def off(line, d): return lambda x: line(x)+d


def roof(m):
    e, r = 7.31, 7.45
    rows = [(front, 6.79), (off(south, -HALF), e), (off(south, HALF), e), (valley, 7.04),
            (off(north, -HALF), e), (off(north, HALF), e), (back, 6.7)]
    for i, ((a, za), (b, zb)) in enumerate(zip(rows, rows[1:])):
        if i in (1, 4):
            axis = south if i == 1 else north
            for u, v in ((WEST, SKY0), (SKY1, EAST)):
                strip(m, a, axis, e, r, u, v, ROOF)
                strip(m, axis, b, r, e, u, v, ROOF)
                strip(m, a, b, e-SOFFIT, e-SOFFIT, u, v, UNDER, False)
            # Curbs stand on both sides of the opening.
            m.quad((SKY0, a(SKY0), e-SOFFIT), (SKY0, a(SKY0), e), (SKY1, a(SKY1), e), (SKY1, a(SKY1), e-SOFFIT), STEEL)
            m.quad((SKY0, b(SKY0), e-SOFFIT), (SKY1, b(SKY1), e-SOFFIT), (SKY1, b(SKY1), e), (SKY0, b(SKY0), e), STEEL)
            continue
        # Every strip breaks at the skylight ends, so shared edges leave no cracks.
        for x0, x1 in ((WEST, SKY0), (SKY0, SKY1), (SKY1, EAST)):
            strip(m, a, b, za, zb, x0, x1, ROOF)
            strip(m, a, b, za-SOFFIT, zb-SOFFIT, x0, x1, UNDER, False)
    for (a, za), (b, zb) in zip(rows, rows[1:]):
        for x in (WEST, EAST):
            p = [(x, a(x), za-SOFFIT-.08), (x, b(x), zb-SOFFIT-.08), (x, b(x), zb), (x, a(x), za)]
            m.quad(*(p if x == EAST else p[::-1]), STEEL)
    for line, z, flip in ((front, 6.79, 1), (back, 6.7, 0)):
        for u, v in ((WEST, SKY0), (SKY0, SKY1), (SKY1, EAST)):
            p = [(u, line(u), z-.42), (v, line(v), z-.42), (v, line(v), z), (u, line(u), z)]
            m.quad(*(p if flip else p[::-1]), STEEL)


def skylight(m, axis):
    """A translucent half barrel with light ribs, one straight sweep."""
    n, base, rise = 10 if m.detail else 6, 7.32, 1.06
    def at(x, i, k=1):
        t = pi*i/n
        return (x, axis(x)-k*1.36*cos(t), base+k*rise*sin(t))
    for i in range(n):
        # Two thin sheets give the milky look of the real panels.
        for k in (1, .95):
            m.quad(at(SKY0, i, k), at(SKY1, i, k), at(SKY1, i+1, k), at(SKY0, i+1, k), clear_glass("f4f8f7"))
    count = 29 if m.detail else 14
    for j in range(count+1):
        x = SKY0+(SKY1-SKY0)*j/count
        w = .06 if m.detail else .08
        for i in range(n):
            m.quad(at(x-w, i, 1.025), at(x+w, i, 1.025), at(x+w, i+1, 1.025), at(x-w, i+1, 1.025), "dadcd7")
    for s in (-1, 1):
        m.beam((SKY0, axis(SKY0)+s*1.4, base+.03), (SKY1, axis(SKY1)+s*1.4, base+.03), .07, "d3d5d0", 4)
        # Fluorescent tubes line both edges of the opening, one per bay.
        for x in BAYS[2:-1]:
            u, v = x+.5, x+4.1
            y = off(axis, s*1.33)
            m.quad(*[(a, y(a), z) for a, z in ((u, 7.1), (v, 7.1), (v, 7.22), (u, 7.22))][::s], TUBE)


def frames(m):
    """Curved outer posts and a central row of T posts carry the roof beams."""
    for i, x in enumerate(BAYS):
        ends = ((back, -1.05, north, HALF, 6.7), (front, 1.05, south, -HALF, 6.79))
        for edge, inset, axis, lip, z in ends:
            y, reach = edge(x)+inset, axis(x)+lip
            s = 1 if reach > y else -1
            m.box(x, y, DECK, .3, .34, z-DECK-.85, STEEL)
            m.beam((x, y, z-.9), (x, y+s*.75, z-.36), .15, STEEL, 4)
            m.beam((x, y+s*.6, z-.38), (x, reach, 6.92), .13, STEEL, 4)
            if m.detail:
                m.beam((x, y+s*.7, z-.38), (x, edge(x)+.05*s, z-.36), .11, STEEL, 4)
        y = valley(x)
        m.box(x, y, DECK, .38, .38, 2.85, STEEL)
        for axis, lip in ((north, -HALF), (south, HALF)):
            s = 1 if axis is north else -1
            m.beam((x, y, 6.62), (x, axis(x)+lip, 6.9), .13, STEEL, 4)
            if m.detail:
                m.beam((x, y+s*.1, 6), (x, y+s*.85, 6.56), .12, STEEL, 4)
        if i < len(BAYS)-1:
            c = x+2.42
            if m.detail:
                for line, z in ((off(valley, 1.8), 6.75), (off(valley, -1.8), 6.75),
                                (off(north, 3.3), 6.7), (off(south, -3.3), 6.72)):
                    m.box(c, line(c), z, 1.8, .11, .07, TUBE)


def fence(m, line, x0, x1, z=DECK):
    """White mesh barrier, simplified to one pale sheet between posts."""
    a, b = (x0, line(x0)), (x1, line(x1))
    w = m.wall(a, b)
    if not m.detail:
        w.box(w.length/2, z+.05, w.length, .07, 1.07, MESH, top=RAIL)
    else:
        w.box(w.length/2, z+.12, w.length, .035, .92, MESH)
        w.box(w.length/2, z+1.04, w.length, .09, .08, RAIL)
        n = max(1, round(w.length/2.42))
        for i in range(n+1):
            w.box(w.length*i/n, z, .08, .1, 1.08, RAIL)


def platforms(m):
    # The west concourse joins all three platforms behind the bumpers.
    inner, outer = off(back, -.55), off(front, .55)
    slab(m, outer, inner, WEST+.4, SKY0-.2, DECK-.4, DECK, FLOOR, CONCRETE)
    x0, x1 = SKY0-.2, EAST
    lanes = [(outer, off(south, -TRACK)), (off(south, TRACK), off(north, -TRACK)), (off(north, TRACK), inner)]
    for i, (a, b) in enumerate(lanes):
        slab(m, a, b, x0, x1, DECK-.4, DECK, FLOOR, CONCRETE)
    # Uncovered east ends, measured separately.
    ends = [(-11, off(south, -TRACK), 35), (off(south, TRACK), off(north, -TRACK), 34.2),
            (off(north, TRACK), 14.2, 33.9)]
    for a, b, far in ends:
        a, b = [(lambda x, v=v: v) if isinstance(v, (int, float)) else v for v in (a, b)]
        slab(m, a, b, x1, far, DECK-.4, DECK, FLOOR, CONCRETE)
        for x in (28.4, 33):
            for y in (a(x)+.6, b(x)-.6):
                m.box(x, y, 0, .36, .36, DECK-.4, CONCRETE)
        m.box(far-.05, (a(far)+b(far))/2, DECK, .07, b(far)-a(far), 1.1, MESH, top=RAIL)
    fence(m, lambda x: -10.92, x1, 35)
    fence(m, lambda x: 14.12, x1, 33.9)
    m.box(x1+.05, (inner(x1)+14.2)/2, DECK, .07, 14.2-inner(x1), 1.1, MESH, top=RAIL)
    m.box(x1+.05, (outer(x1)-11)/2, DECK, .07, outer(x1)+11, 1.1, MESH, top=RAIL)
    # Yellow boarding edge on the island only.
    for a, b in ((off(south, TRACK), off(south, TRACK+.55)), (off(north, -TRACK-.55), off(north, -TRACK))):
        strip(m, a, b, DECK+.025, DECK+.025, x0, 34.1, YELLOW)
    fence(m, off(inner, -.08), WEST+.5, EAST)
    fence(m, off(outer, .08), -13, EAST)
    for axis in (north, south):
        for d in (-TRACK-.09, TRACK+.09):
            # Openings line up with train doors.
            for a, b in ((x0, -8), (-5.8, 1.6), (3.8, 11.2), (13.4, 20.8), (23, 34)):
                fence(m, off(axis, d), a, b)
        m.box(x0-.05, axis(x0), DECK, .09, 2*TRACK+.2, 1.1, MESH, top=RAIL)
        m.box(x0+.5, axis(x0), 2.95, .7, 1.1, .85, "3c4043")
    # West rail and simple fare gates at the concourse.
    m.box(WEST+.5, (outer(WEST)+inner(WEST))/2, DECK, .07, inner(WEST)-outer(WEST), 1.1, MESH, top=RAIL)
    for i in range(5):
        y = valley(-15.5)+(i-2)*1.05
        m.box(-15.5, y, DECK, 1.5, .24, .98, "b9bdbd")
        m.box(-15.5, y, DECK+.55, 1.25, .26, .05, lit("6787ff"))
    # Attendant booth, a blank white box with dark glazing.
    m.box(-17.4, -6.7, DECK, 1.5, 1.5, 2.35, RAIL)
    m.box(-17.4, -6.7, DECK+1, 1.54, 1.54, .95, PANE, top=False, bottom=False)


def lower(m):
    """Maintenance level, retaining walls and the two concrete beams."""
    m.cap([(WEST+.7, front(WEST)+.9), (EAST, front(EAST)+.9), (EAST, back(EAST)-.9), (WEST+.7, back(WEST)-.9)], .05, "5e605f")
    inner, outer = off(back, -.8), off(front, .8)
    for x0, x1, a, b in ((WEST+.7, EAST, off(inner, -.25), inner), (WEST+.7, EAST, outer, off(outer, .25))):
        slab(m, a, b, x0, x1, 0, DECK-.4, WALL, WALL)
    slab(m, outer, inner, WEST+.7, WEST+.95, 0, DECK-.4, WALL, WALL)
    # Service doors and high glazing on the north and west walls.
    w = m.wall((EAST, inner(EAST)), (WEST+.7, inner(WEST+.7)))
    for i in range(10):
        s = 2.7+i*4.84
        if i in (2, 6):
            w.box(s, .05, 2.6, .1, 2.6, "6f7776", out=.03)
        else:
            w.box(s, 1.75, 2.4, .08, .85, ROOM if i in (1, 7) else PANE, out=.03)
        if m.detail:
            w.box(s+2.42, 0, .32, .2, DECK-.4, CONCRETE, out=.06)
    if m.detail:
        w = m.wall((WEST+.7, inner(WEST)), (WEST+.7, outer(WEST)))
        for i in range(4):
            w.box(3+i*4.8, .05, 1.1, .1, 2.25, "6f7776", out=.03)
    for axis in (north, south):
        slab(m, off(axis, -.46), off(axis, .46), SKY0+.4, 35.5, 1.48, 3, "c2bfb5", "aaa79e")
        for x in (-9.6, 0, 9.6, 19.2, 30.8):
            m.box(x, axis(x), 0, .7, .8, 1.48, CONCRETE)
    for x in BAYS[2::2]:
        m.box(x, valley(x), 0, .5, .5, DECK-.4, CONCRETE)
    # Low planting hides the south wall, where the real grade is higher.
    n = 12
    for i in range(n):
        x0, x1 = -12.1+37*i/n, -12.1+37*(i+1)/n
        y = lambda x: max(-12.7, front(x)-.9)
        h = 1.45+.25*sin(i*2.3)
        m.prism([(x0, y(x0)), (x1, y(x1)), (x1, front(x1)+.7), (x0, front(x0)+.7)], 0, h, leaf("58724b"))


def train(m, axis, x0, x1, band, occupied):
    """Four joined cars. The rounded cabs have wide glass and no markings."""
    z = [1.63, 2.55, 2.98, 3.85, 5.2, 5.6, 5.89]
    half = [1.42, 1.53, 1.55, 1.55, 1.46, 1.32, .92]
    tip = [.75, .3, .12, 0, .62, .8, 1.35]
    skirt = metal("8d989d")
    paint = [skirt, band, CREAM, PANE, CREAM, "d8d7cf"]
    slope = (axis(x1)-axis(x0))/(x1-x0)
    def p(x, j, k): return (x, axis(x)+k*half[j], z[j])
    nose = 1.65
    for j in range(6):
        for s in (-1, 1):
            q = [p(x0+nose, j, s), p(x1-nose, j, s), p(x1-nose, j+1, s), p(x0+nose, j+1, s)]
            m.quad(*(q if s < 0 else q[::-1]), paint[j])
            for end, d in ((x0, 1), (x1, -1)):
                q = [p(end+d*tip[j], j, s*.7), p(end+d*nose, j, s), p(end+d*nose, j+1, s), p(end+d*tip[j+1], j+1, s*.7)]
                m.quad(*(q if s*d < 0 else q[::-1]), paint[j])
        for end, d in ((x0, 1), (x1, -1)):
            q = [p(end+d*tip[j], j, .7), p(end+d*tip[j], j, -.7), p(end+d*tip[j+1], j+1, -.7), p(end+d*tip[j+1], j+1, .7)]
            m.quad(*(q if d > 0 else q[::-1]), "3b4448" if j == 0 else paint[j])
    a, b = x0+1.35, x1-1.35
    m.quad(p(a, 6, -1), p(b, 6, -1), p(b, 6, 1), p(a, 6, 1), "dedcd3")
    for i in range(1, 4):
        x = x0+(x1-x0)*i/4
        for s in (-1, 1):
            m.box(x, axis(x)+s*1.44, 1.75, .3, .27, 3.72, "3f474b")
    # Side posts divide the window band. A few panes are lit in both views.
    n = 24
    for s in (-1, 1):
        lines = [(x0+nose, axis(x0+nose)), (x1-nose, axis(x1-nose))]
        w = m.wall(*(lines if s < 0 else lines[::-1]))
        for i in range(n+1):
            t = w.length*i/n
            if m.detail or i % 3 == 0:
                w.model.quad(w.pt(t-.07, 3.85, 1.575), w.pt(t+.07, 3.85, 1.575),
                             w.pt(t+.07, 5.2, 1.485), w.pt(t-.07, 5.2, 1.485), CREAM)
            if i < n and i in occupied:
                u, v = t+.16, t+w.length/n-.16
                w.model.quad(w.pt(u, 4.05, 1.56), w.pt(v, 4.05, 1.56),
                             w.pt(v, 5.05, 1.495), w.pt(u, 5.05, 1.495), ROOM)
    if m.detail:
        for end, d in ((x0, 1), (x1, -1)):
            for k in (-.35, 0, .35):
                m.beam((end+d*.02, axis(end)+k*2.1, 3.88), (end+d*.62, axis(end)+k*2, 5.18), .035, "42494c", 4)
        for i in range(8):
            x = x0+3+(x1-x0-6)*i/7
            m.box(x, axis(x), 5.89, .8, .9, .12, "c4c6c1")


def entrance(m):
    """Southwest terrace, steps, lit curved canopy and an unlettered sign frame."""
    x0, x1, z0 = -25.6, -13, DECK-.35
    y0, y1 = front(-19)+.55, -17.2
    m.quad((x0, y1, z0), (x1, y1, z0), (x1, y0, DECK), (x0, y0, DECK), CONCRETE)
    for x, s in ((x0, -1), (x1, 1)):
        q = [(x, y1, 0), (x, y0, 0), (x, y0, DECK), (x, y1, z0)]
        m.quad(*(q if s > 0 else q[::-1]), CONCRETE)
    n = 20 if m.detail else 7
    for i in range(n):
        top = z0*(n-i)/(n+1)
        run = (24-17.2)/n
        ya = y1-run*i
        m.box((x0+x1)/2, ya-run/2, 0, x1-x0, run, top, "c0bcb1", bottom=False)
    for x in (x0+.2, x1-.2, (x0+x1)/2):
        m.beam((x, y1, z0+.95), (x, -23.8, 1.1), .045, STEEL, 4)
        for t in (0, .5, 1):
            y, z = y1+(-23.8-y1)*t, z0+(.12-z0)*t
            m.box(x, y, z, .07, .07, 1, STEEL)
    # The canopy curls down from the roof edge in separate translucent panels.
    count, k = 8, 5 if m.detail else 3
    left, right = -25.4, -13.2
    for i in range(count):
        a = left+(right-left)*i/count+.05
        b = left+(right-left)*(i+1)/count-.05
        for j in range(k):
            def q(x, j):
                t = pi/2*j/k
                return (x, front(x)-1.35*sin(t), 5.83+1.05*cos(t))
            m.quad(q(a, j+1), q(b, j+1), q(b, j), q(a, j), alabaster("e9d8ae"))
    m.beam((left, front(left)-1.36, 5.82), (right, front(right)-1.36, 5.82), .07, STEEL, 4)
    for x in (left, right):
        m.beam((x, front(x)-1.3, 5.82), (x, front(x), 5.9), .06, STEEL, 4)
    m.light(-19.3, front(-19.3)-1.6, 5.4, 6.5, "ffd08a")
    # Two blank tiers on an open frame. The real lettering is left out.
    for c, w, z in ((-18.6, 4.3, 8.05), (-18.6, 6.9, 7.05)):
        a, b = c-w/2, c+w/2
        y = lambda x: front(x)+.5
        for d, back_side in ((-.06, 0), (.06, 1)):
            q = [(a, y(a)+d, z), (b, y(b)+d, z), (b, y(b)+d, z+.8), (a, y(a)+d, z+.8)]
            m.quad(*(q[::-1] if back_side else q), "a94435")
        for h in (z, z+.8):
            m.beam((a, y(a), h), (b, y(b), h), .055, STEEL, 4)
        for x in (a, b):
            m.box(x, y(x), z, .1, .13, .8, STEEL)
    for x in (-21.6, -18.6, -15.6):
        m.beam((x, front(x)+.5, 6.75), (x, front(x)+.5, 8.05), .06, STEEL, 4)
        m.beam((x, front(x)+1.9, 6.85), (x, front(x)+.5, 7.9), .05, STEEL, 4)


def lamps(m):
    for x, y in ((29.5, -10.4), (31.5, 2.35), (28.5, 13.6)):
        m.box(x, y, DECK, .11, .11, 3.4, RAIL)
        m.column(x, y, DECK+3.4, .3, .14, metal("d8dad6"), 8)
        m.light(x, y, DECK+3.3, 4.2, "ffe0ae", True)


def build(m):
    lower(m)
    platforms(m)
    frames(m)
    train(m, north, -11.9, 24.1, "a8413c", {2, 3, 9, 14, 20})
    train(m, south, -6.7, 29.4, "5d9bb0", {1, 6, 7, 12, 17, 18, 22})
    roof(m)
    entrance(m)
    lamps(m)
    skylight(m, north)
    skylight(m, south)
