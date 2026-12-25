"""SAP Center, San Jose. Two glass pyramids joined by a diagonal roof ridge.

Metres from the centre of the roof. The plan is close to a square 130.7 m wide,
turned 3.2 degrees. Every side repeats the same measured layout, reflected in
the northwest to southeast diagonal: a runs along a side from its glass
entrance corner to its truss corner, b runs outward. See source.json.
"""
from math import sqrt, asin, sin, cos, pi
from art import glass, warm, metal, standing_seam, along, edges

PLACE = dict(name="SAP Center", at=[-121.90123797, 37.33276856], angle=3.2,
             offset=0.9, group="arena", order=10,
             view=[4, -8, 12, 17.85, 57, -38], anchor=[0, 0, 38], detail=110,
             replace=[])

R2 = sqrt(2)
WALL, EAVE, ROOF = 64.6, 65.35, 60.3        # outward from the centre
LEDGE, TOP, CROWN = 23.5, 27.6, 28.5        # above the street plaza
APEX, PEAK, RIDGE = 70.0, 35.5, 36.7        # pyramid position, ridge heights
FIRST, BAY = -49.3, 10.34                   # facade posts, ten equal bays

STEEL = metal("eef0ec")
SIDING = metal("9b9d9b")
RIB = metal("858886")
LOUVER = metal("5f6466")
CONCRETE = "c9c3b4"
PLINTH = "b5afa2"
MEMBRANE = "dcddd8"
RIDGEMETAL = standing_seam("b9c3ca")
PANE = glass("5f8788")
PYRAMID = glass("86a9a2")
MULLION = metal("d5ddd9")
DARK = glass("2c383d")
BAND = metal("cfd0cb")
BELLY = metal("93969a")
LOBBY = warm("5d7f7c")
DOOR = warm("6d7a76")


def face(m, pts, out, tint):
    """Triangle or quad wound to face the direction out."""
    a, b, c = pts[:3]
    p, q = [b[i]-a[i] for i in range(3)], [c[i]-a[i] for i in range(3)]
    n = (p[1]*q[2]-p[2]*q[1], p[2]*q[0]-p[0]*q[2], p[0]*q[1]-p[1]*q[0])
    if sum(i*j for i, j in zip(n, out)) < 0:
        pts = pts[::-1]
    (m.tri if len(pts) == 3 else m.quad)(*pts, tint)


class Side:
    """North and south turn into each other, east and west are reflections."""
    def __init__(self, m, name):
        self.m, self.name = m, name
        self.axes = {"N": ((1, 0), (0, 1)), "E": ((0, 1), (1, 0)),
                     "S": ((-1, 0), (0, -1)), "W": ((0, -1), (-1, 0))}[name]

    def at(self, a, b, z=None):
        (i, j), (k, l) = self.axes
        p = (a*i+b*k, a*j+b*l)
        return p if z is None else (*p, z)

    def panel(self, a0, a1, z0, z1, b, tint):
        face(self.m, [self.at(a0, b, z0), self.at(a1, b, z0),
                      self.at(a1, b, z1), self.at(a0, b, z1)],
             (*self.axes[1], 0), tint)

    def box(self, a, b, z, w, d, h, tint, top=None):
        x, y = self.at(a, b)
        if self.name in "EW":
            w, d = d, w
        self.m.box(x, y, z, w, d, h, tint, top=top)

    def solid(self, ring, z, top, tint, cap=None):
        pts = [self.at(*p) for p in ring]
        if sum(p[0]*q[1]-q[0]*p[1] for p, q in edges(pts)) < 0:
            pts.reverse()
        self.m.prism(pts, z, top, tint, cap)


class Corner:
    """s runs across a cut corner, d outward along the diagonal."""
    def __init__(self, x, y):
        self.x, self.y = x, y

    def at(self, s, d, z):
        return ((d*self.x-s*self.y)/R2, (d*self.y+s*self.x)/R2, z)

    def out(self, up=0):
        return (self.x, self.y, up)


def plan(half, glazed, truss):
    """Square with two deep and two shallow corner cuts, counterclockwise."""
    g, t = glazed*R2-half, truss*R2-half
    return [(half, -g), (half, t), (t, half), (-g, half),
            (-half, g), (-half, -t), (-t, -half), (g, -half)]


def bow(n):
    """The shallow balcony arc, 27.9 m each way and 5.6 m deep."""
    chord, rise, mid = 27.9, 5.6, 13.4
    r = (chord**2+rise**2)/(2*rise)
    span = asin(chord/r)
    return [(mid+r*sin(t), EAVE+r*cos(t)-(r-rise))
            for t in (-span+2*span*i/n for i in range(n+1))]


def roof(m):
    upper = plan(ROOF, 76.9, 80.9)
    m.prism(upper, LEDGE-.1, TOP, "d8d5ca", cap=False)
    # The membrane has a measured rise of 0.9 m toward the middle.
    rings = [(1, TOP), (.72, 28.0), (.36, 28.42)]
    for (k, z), (j, y) in zip(rings, rings[1:]):
        m.sides([(a*k, b*k) for a, b in upper], z,
                [(a*j, b*j) for a, b in upper], y, MEMBRANE)
    k, z = rings[-1]
    ring = [(a*k, b*k, z) for a, b in upper]
    for a, b in edges(ring):
        m.tri((0, 0, CROWN), a, b, MEMBRANE)
    m.edge(upper, TOP, .3, STEEL, 5 if m.detail else 3)
    eave = plan(EAVE, 80.5, 84.9)
    m.prism(eave, LEDGE-.65, LEDGE, STEEL, cap="dcdcd6", bottom=m.detail)

    # The long gable is 36.7 m high in the centre and falls to each pyramid.
    se = Corner(1, -1)
    for sign in (-1, 1):
        for d0, d1 in ((-APEX, 0), (0, APEX)):
            def top(d): return (0, d, RIDGE-(RIDGE-PEAK)*abs(d)/APEX)
            def foot(d): return (sign*7.75, 62.5*d/APEX, 27.75 if d else CROWN-.1)
            face(m, [se.at(*foot(d0)), se.at(*foot(d1)), se.at(*top(d1)), se.at(*top(d0))],
                 (sign, sign, 1), RIDGEMETAL)
        if m.detail:
            # Two flush grilles on each half, visible as darker rectangles.
            if sign > 0:
                for d in (-27, 22):
                    def on(d, t):
                        z = RIDGE-(RIDGE-PEAK)*abs(d)/APEX
                        return se.at(7.75*t+.05, d, z+(28.25-z)*t+.06)
                    face(m, [on(d-6, .68), on(d+6, .68), on(d+6, .3), on(d-6, .3)],
                         (1, 1, 1), metal("8c979c"))
    m.rail([se.at(0, -APEX, PEAK), se.at(0, 0, RIDGE), se.at(0, APEX, PEAK)],
           .16, STEEL, 4)

    # Skylights sit parallel to the ridge. Smaller vents keep surveyed places.
    for x, y in ((-6, -20), (-21.5, -4.5), (21.4, 4.6), (4.3, 21.5)):
        m.box(x, y, 28.1, 3.7, 3.7, 1.7, STEEL, pi/4, glass("a9bcbc"), bottom=False)
    for x, y in ((-46.9, -52.1), (-51.8, -47.2), (50.7, 44.9), (44.5, 51.1),
                 (-22.9, 52.8), (-53.5, 27.7)):
        if m.detail:
            for k in (-1, 0, 1):
                m.box(x+k*1.5, y-k*1.5, TOP, 1, 2.7, 1.45, "a5aaa9", pi/4, bottom=False)
        else:
            m.box(x, y, TOP, 5.2, 2.7, 1.45, "b0b4b2", -pi/4, bottom=False)
    if m.detail:
        for x, y in ((23.8, -52.8), (-25.1, -52.6), (5.8, -52.5), (-14.9, -42.1),
                     (19.9, -35.6), (-51, -26.8), (35.5, -19.9), (-40.8, -16.3),
                     (52.2, -5.5), (-51.2, 4.4), (-30.4, 15), (42, 15.1),
                     (52.5, 25.7), (-15, 30.5), (16, 41), (-4.6, 51.4), (26.4, 51.5)):
            m.column(x, y, 27.7, .72, 1.2, "bfc3c0", 8, .72)
            m.column(x, y, 28.9, 1.02, .38, "a3a8a6", 8, .5)


def shell(m, name):
    w = Side(m, name)
    start, end = -49.05, 54.9
    base = -6.4 if name == "N" else -1.4
    # Continuous corrugated cladding stands over a deeper concrete ground floor.
    w.panel(start, end, 4.6, LEDGE-.6, WALL, SIDING)
    w.panel(start, end, base, 4.6, WALL-.02, PLINTH)
    lower = -5 if name == "N" else 0
    for i in range(10):
        a = FIRST+BAY*(i+.5)
        if m.detail:
            shade = LOUVER if i in (0, 9) else RIB
            w.panel(a-4.55, a+4.55, 14.4, 15.25, WALL+.07, shade)
        # Shopfronts and service doors alternate behind the ground floor piers.
        if name in "ES" and not 6 < a < 21:
            w.panel(a-3.9, a+3.9, .35, 3.55, WALL+.06,
                    LOBBY if (i*3+len(name)+(name == "E")) % 7 == 1 else DARK)
        elif name == "N" and i in (7, 8, 9):
            w.panel(a-3.5, a+3.5, lower, lower+4.6, WALL+.06, LOUVER)
    if m.detail:
        for j in range(15):
            z = 5.7+j*1.16
            w.panel(start, end, z, z+.13, WALL+.045, RIB)
    for i in range(11):
        a = min(end-.35, FIRST+BAY*i+(.5 if i == 0 else 0))
        if m.detail:
            w.box(a, WALL+.18, base, .85, .62, LEDGE-.6-base, CONCRETE, top=False)
        else:
            w.panel(a-.45, a+.45, base, LEDGE-.6, WALL+.3, CONCRETE)

    # A sloping truss runs from the eave to the outer edge of the upper roof.
    def low(a): return w.at(a, EAVE-.3, LEDGE+.05)
    def high(a): return w.at(max(-47.9, min(53.9, a)), ROOF+.12, TOP-.1)
    out = (*w.axes[1], 1)
    for i in range(11):
        a = FIRST+BAY*i
        spans = [(low(a), high(a))]
        if i < 10:
            spans += [(low(a), high(a+BAY/2)), (high(a+BAY/2), low(a+BAY))]
        for p, q in spans:
            if m.detail:
                m.beam(p, q, .19, STEEL, 4)
            else:
                x, y = w.axes[0]
                e = .24
                face(m, [(p[0]-x*e, p[1]-y*e, p[2]), (p[0]+x*e, p[1]+y*e, p[2]),
                         (q[0]+x*e, q[1]+y*e, q[2]), (q[0]-x*e, q[1]-y*e, q[2])],
                     out, STEEL)

    # The curved balcony band, a pale upper panel over a darker tapering soffit.
    arc = bow(20 if m.detail else 10)
    inner = [(a, WALL) for a, _ in arc]
    lip = [(13.4+(a-13.4)*.97, WALL+(b-WALL)*.72) for a, b in arc]
    for i in range(len(arc)-1):
        p, q = arc[i:i+2]
        u, v = lip[i:i+2]
        normal = (*w.at((p[0]+q[0]-26.8)/50, 1), 0)
        face(m, [w.at(*p, 19.4), w.at(*q, 19.4), w.at(*q, 22.6), w.at(*p, 22.6)], normal, BAND)
        face(m, [w.at(*u, 17.3), w.at(*v, 17.3), w.at(*q, 19.4), w.at(*p, 19.4)],
             (*normal[:2], -.5), BELLY)
        face(m, [w.at(*inner[i], 17.3), w.at(*inner[i+1], 17.3), w.at(*v, 17.3), w.at(*u, 17.3)],
             (0, 0, -1), "77797a")
        face(m, [w.at(*p, 22.6), w.at(*q, 22.6), w.at(*inner[i+1], 22.6), w.at(*inner[i], 22.6)],
             (0, 0, 1), "e3e3dd")
        if m.detail:
            m.beam(w.at(p[0], p[1]+.04, 19.4), w.at(q[0], q[1]+.04, 19.4), .14, RIB, 4)
            m.beam(w.at(p[0], p[1], 22.6), w.at(q[0], q[1], 22.6), .13, STEEL, 4)
            if i % 2 == 0:
                m.beam(w.at(p[0], p[1]+.02, 19.5), w.at(p[0], p[1]+.02, 22.5), .06, RIB, 4)
    return w


def doors(m, w, a, z, n=5, step=2.35):
    w.panel(a-n*step/2-.3, a+n*step/2+.3, z, z+3.2, WALL+.07, DARK)
    for i in range(n):
        x = a+(i-(n-1)/2)*step
        if i % 2 == 0:
            w.panel(x-.88, x+.88, z+.1, z+2.55, WALL+.13, DOOR)


def stairs(m, w, mid):
    """Paired flights beside the facade, meeting on the 5.5 m landing."""
    lo, hi, z = WALL+1.7, WALL+5.65, 5.5
    half, run = 5.85, 9.15
    w.box(mid, (WALL+hi)/2, z-.55, half*2, hi-WALL, .55, CONCRETE)
    for sign in (-1, 1):
        n = 11 if m.detail else 4
        for i in range(n):
            w.box(mid+sign*(half+run*(i+.5)/n), (lo+hi)/2, z*(1-(i+1)/n)-.65,
                  run/n, hi-lo, z/n+.65, CONCRETE)
        for b in (lo, hi):
            path = [w.at(mid+sign*half, b, z+1.05), w.at(mid+sign*(half+run), b, 1.05)]
            if b == hi:
                path.insert(0, w.at(mid, b, z+1.05))
            m.rail(path, .09, STEEL, 4 if m.detail else 3)
    if m.detail:
        for a in (-5, 5):
            w.box(mid+a, hi-.5, -1, .7, .7, z+.45, CONCRETE, top=False)
    doors(m, w, mid, z)


def entrance(m, c, floor, main):
    """Glazed corner and the white space frame standing in front of it."""
    if main:
        half, back, front, count = 10.9, 80.35, 84.7, 3
        rows, nodes = [23.3, 13.85, 4.6], [18.35, 9.2]
    else:
        half, back, front, count = 7.05, 84.45, 88.5, 2
        rows, nodes = [23.0, 13.9, 4.7], [18.5, 9.3]
    low = nodes[-1] if floor > 2 else rows[-1]
    inner = [-half+2*half*i/count for i in range(count+1)]
    outer = [(a+b)/2 for a, b in zip(inner, inner[1:])]
    flat = c.out()

    # Few occupied panels show through the otherwise dark atrium glass.
    face(m, [c.at(-half, back, low), c.at(half, back, low),
             c.at(half, back, 23), c.at(-half, back, 23)], flat, PANE)
    levels = [z for z in (4.6, 9.2, 13.85, 18.4, 23) if z >= low]
    for k, (z, y) in enumerate(zip(levels, levels[1:])):
        n = count*2
        for i in range(n):
            if (i*3+k*2+(floor > 2)) % 5 == 1:
                x, q = [-half+2*half*(i+t)/n for t in (.08, .92)]
                face(m, [c.at(x, back+.05, z+.35), c.at(q, back+.05, z+.35),
                         c.at(q, back+.05, y-.35), c.at(x, back+.05, y-.35)], flat, LOBBY)
    # Recessed doors below, concrete lintel and jambs above the concourse.
    m_low = -5.6 if (c.x, c.y) == (1, 1) else floor-1.2
    if (c.x, c.y) == (1, 1):
        face(m, [c.at(-half, back, m_low), c.at(half, back, m_low),
                 c.at(half, back, low), c.at(-half, back, low)], flat, PLINTH)
    else:
        face(m, [c.at(-half, back-.6, m_low), c.at(half, back-.6, m_low),
                 c.at(half, back-.6, low), c.at(-half, back-.6, low)], flat, DARK)
        n = 6 if main else 4
        for i in range(n):
            x, q = [-half+2*half*(i+t)/n for t in (.16, .84)]
            if i % 2 == 0 or main:
                face(m, [c.at(x, back-.52, floor+.1), c.at(q, back-.52, floor+.1),
                         c.at(q, back-.52, floor+2.65), c.at(x, back-.52, floor+2.65)],
                     flat, DOOR)
        for s in inner:
            m.beam(c.at(s, back-.2, m_low), c.at(s, back-.2, low), .45, CONCRETE, 4)
    m.beam(c.at(-half, back, low), c.at(half, back, low), .42, CONCRETE, 4)

    r, sides = (.2, 5) if m.detail else (.23, 3)
    active = [z for z in rows if z >= low]
    for z in active:
        m.beam(c.at(-half, back+.3, z), c.at(half, back+.3, z), r, STEEL, sides)
    for z in nodes:
        near = [y for y in active if abs(y-z) < 5]
        for i, s in enumerate(outer):
            p = c.at(s, front, z)
            for x in inner[i:i+2]:
                for y in near:
                    m.beam(p, c.at(x, back+.3, y), r, STEEL, sides)
        m.beam(c.at(outer[0], front, z), c.at(outer[-1], front, z), r, STEEL, sides)
        for s, x in ((outer[0], inner[0]), (outer[-1], inner[-1])):
            m.beam(c.at(s, front, z), c.at(x, back+.3, z), r, STEEL, sides)
    for s in (-half, half):
        m.beam(c.at(s, back+.1, low), c.at(s, back+.1, 23.2), .3, STEEL, 4)
    if m.detail:
        n = 12 if main else 8
        for i in range(1, n):
            s = -half+2*half*i/n
            m.wire(c.at(s, back+.08, low), c.at(s, back+.08, 23), .05, MULLION)
        for k in range(1, 9):
            z = low+(23-low)*k/9
            m.wire(c.at(-half, back+.08, z), c.at(half, back+.08, z), .04, MULLION)

    if not main:
        # Sloping corner truss joins the perimeter trusses.
        for s in outer:
            for x in (s-half/2, s+half/2):
                m.beam(c.at(s, 80.95, TOP-.1), c.at(x, 84.6, LEDGE+.05), .2, STEEL,
                       4 if m.detail else 3)
        return
    # The pyramid front follows one plane from its apex to the eave.
    tip, hips = c.at(0, APEX, PEAK), []
    for sign in (-1, 1):
        a, b = c.at(sign*8.45, 76.9, TOP), c.at(sign*12, 80.45, LEDGE)
        rear = c.at(sign*7.75, 62.5, 27.75)
        # The glazed sides return to the opaque roof ridge.
        face(m, [tip, a, rear], (*c.at(sign, 0, 1)[:2], 1), PYRAMID)
        m.rail([tip, a, b], .24, STEEL, 5 if m.detail else 3)
        m.beam(tip, rear, .17, STEEL, 4 if m.detail else 3)
        hips.append((a, b, rear))
    (a, b, _), (p, q, _) = hips
    face(m, [tip, a, p], c.out(1), PYRAMID)
    face(m, [a, b, q, p], c.out(1), PYRAMID)
    m.beam(b, q, .32, STEEL, 5 if m.detail else 3)
    k = (PEAK-LEDGE)/(80.45-APEX)
    def slope(s, d): return c.at(s, d+.05, PEAK-(d-APEX)*k+.05)
    if m.detail:
        def reach(d): return 8.45*(d-APEX)/6.9 if d < 76.9 else 8.45+d-76.9
        for i in range(-5, 6):
            s = i*2
            m.wire(slope(s, APEX+abs(s)*6.9/8.45 if abs(s) < 8.45 else 76.9+abs(s)-8.45),
                   slope(s, 80.4), .055, STEEL)
        for d in (72, 74, 76, 78, 79.3):
            m.wire(slope(-reach(d), d), slope(reach(d), d), .055, STEEL)
        for a, _, rear in hips:
            for t in (.2, .4, .6, .8):
                p, q = along(rear, tip, t), along(rear, a, t)
                m.wire((p[0], p[1], p[2]+.05), (q[0], q[1], q[2]+.05), .05, STEEL)
    m.light(*c.at(0, back+3, floor+3), 13, "ffd6a0")


def terraces(m, sides):
    # Raised northwest arrival court with a broad flight to the parking field.
    c = Corner(-1, 1)
    court = [(-49.7, 64), (-48.8, 70), (-50.8, 74.2), (-55.8, 73.7),
             (-73.3, 56.5), (-73.8, 49.2), (-64, 49.2)]
    m.prism(court, -.5, 5.4, PLINTH, "cbc6ba")
    n = 9 if m.detail else 3
    for i in range(n):
        d = 91.2+7.4*(i+.5)/n
        p = c.at(0, d, 0)
        m.box(p[0], p[1], 2.1, 7.4/n+.01, 18, 3.3-1.5*(i+1)/n, CONCRETE, pi*.75)
    # North landing, with stairs falling northwest and the truck dock beyond.
    m.prism([(20.3, 64.7), (20.3, 67), (14.2, 78.3), (-5.8, 68.2), (-5.8, 64.7)],
            -6.2, 5.45, PLINTH, "cbc6ba")
    n = 16 if m.detail else 5
    x, y, a = 4.2, 73.25, .4676
    for i in range(n):
        t = 13.3*(i+.5)/n
        h = 5.45-6.3*(i+1)/n
        m.box(x-sin(a)*t, y+cos(a)*t, -2.2, 22.4, 13.3/n+.01, h+2.2, CONCRETE, a)
    doors(m, sides["N"], 6, 5.45)
    # Two west bridges cross the lower service lane.
    w = sides["W"]
    w.solid([(-7.8, WALL), (-7.8, 73.8), (3.5, 73.8), (3.5, 71.8), (12.5, 71.8),
             (12.5, 73.8), (23.7, 73.8), (23.7, WALL)], 4.75, 5.4, CONCRETE, "cbc6ba")
    n = 7 if m.detail else 2
    for a, width in ((-2.15, 11.3), (18.1, 11.2)):
        for i in range(n):
            w.box(a, 73.8+5.6*(i+.5)/n, 2.7, width, 5.6/n, 2.7-1.5*(i+1)/n, CONCRETE)
        for side in (-1, 1):
            e = a+side*width/2
            m.rail([w.at(e, 66, 6.4), w.at(e, 73.8, 6.4), w.at(e, 79.4, 4.9)],
                   .09, STEEL, 4 if m.detail else 3)
        if m.detail:
            w.box(a, 72.6, -.5, width, .8, 5.25, PLINTH)
    doors(m, w, 8, 5.4, 7)
    m.light(*w.at(8, 70, 8.5), 9, "ffd6a0")


def forecourt(m):
    # Seven striped entry pylons remain blank. The bay spacing was surveyed.
    c = Corner(1, -1)
    for i in range(7):
        x, y, _ = c.at((i-3)*3.67, 87, 0)
        if m.detail:
            for j in range(5):
                m.column(x, y, -.5 if j == 0 else j*1.16, .3, 1.16+.5*(j == 0),
                         "e9e9e3" if j % 2 == 0 else "70797a", 8, cap="e9e9e3" if j == 4 else False)
        else:
            m.column(x, y, -.5, .3, 6.3, "c4c8c5", 4)
    # Blank cloth on the east flagpoles.
    for y, tone in ((-34.9, "b8453f"), (-29.4, "e8e6dc")):
        m.column(68.9, y, -.6, .13, 17.8, STEEL, 6 if m.detail else 4, .08)
        for sign in (-1, 1):
            face(m, [(68.95, y+.1, 14.7), (68.95, y+2.7, 14.4),
                     (68.95, y+2.7, 16.2), (68.95, y+.1, 16.6)], (sign, 0, 0), tone)
    # Unlettered street display projecting from the south wall.
    m.box(28.4, -68.6, 8, 5.9, 7, 5.2, metal("41494d"))
    if m.detail:
        for x in (25.42, 31.38):
            sign = -1 if x < 28 else 1
            face(m, [(x, -71.7, 8.4), (x, -66.4, 8.4), (x, -66.4, 12.8), (x, -71.7, 12.8)],
                 (sign, 0, 0), DARK)


def build(m):
    roof(m)
    sides = {name: shell(m, name) for name in "NESW"}
    stairs(m, sides["S"], 12.75)
    stairs(m, sides["E"], 13.3)
    terraces(m, sides)
    entrance(m, Corner(1, -1), 0, True)
    entrance(m, Corner(-1, 1), 5.4, True)
    entrance(m, Corner(1, 1), 0, False)
    entrance(m, Corner(-1, -1), 0, False)
    forecourt(m)
