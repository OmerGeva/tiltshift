"""Church of the Redeemer, Bloor Street West at Avenue Road, Toronto.

The street front faces -Y. Plan, bearing and overall height come from the City
massing record. Roof levels, openings and stonework are original estimates.
"""
from math import cos, pi, sin

from art import ashlar, brass, convex_parts, edges, glass, metal, shingle, warm

PLAN = [[-12.45, 15.66], [-12.46, -2.9], [-8.15, -2.9], [-8.15, -18.69], [8.15, -18.69],
        [8.16, -2.46], [12.93, -2.47], [12.93, 15.66], [5.39, 15.66], [2.04, 18.69],
        [-2.6, 18.49], [-5.88, 15.67]]
STEPS = [[-7.1, -22.4], [8, -22.4], [8, -18.69], [-7.1, -18.69]]

PLACE = dict(name="Church of the Redeemer", at=[-79.39396314, 43.6690769], angle=16.364,
             group="attraction", view=[0, -3, 7.5, 19.75, 60, 18], detail=62,
             replace=[PLAN, STEPS],
             lot=dict(surface="plaza",
                      ground=[[-9.2, -23.4], [9.2, -23.4], [9.2, -3.6], [13.9, -3.6], [13.9, 16.7],
                              [6, 16.7], [2.4, 19.7], [-3, 19.5], [-6.3, 16.7], [-13.4, 16.7],
                              [-13.4, -3.9], [-9.2, -3.9]]))

STONE = ashlar("b3a184")
DARK = ashlar("978670")
DRESSED = ashlar("cdb994")
SLATE = shingle("7d807c")
PATINA = metal("8fae9b")
GLASS = glass("39424c")
GLOW = warm("c79a64")
RED = "8c332e"
REVEAL = "5d2422"
LEAD = "b8a888"
STEP = ashlar("bdb6a8")
GRANITE = "3d4043"
IRON = metal("33383a")
BELL = brass("4d5148")

RIDGE, PITCH = 13.0, .98          # nave and transept share one ridge level
CROSS = 4.4                       # transept ridge, north of the plan centre
FLOOR = 1.12                      # top of the street steps


def south(u, v): return u, v
def west(u, v): return v, -u
def east(u, v): return -v, u


def extrude(m, ring, v0, v1, paint, side=None, at=south, back=True):
    """A profile in (across, up), counterclockwise from the front, given depth."""
    p = lambda q, v: (*at(q[0], v), q[1])
    for cell in convex_parts(ring):
        for i in range(1, len(cell)-1):
            a, b, c = cell[0], cell[i], cell[i+1]
            m.tri(p(a, v0), p(b, v0), p(c, v0), paint)
            if back:
                m.tri(p(a, v1), p(c, v1), p(b, v1), paint)
    for a, b in edges(ring):
        m.quad(p(a, v0), p(a, v1), p(b, v1), p(b, v0), side or paint)


def pointed(s, z, w, h, n):
    """Outline of an equilateral pointed arch, h high overall."""
    spring = z+h-w*.866
    right = [(s-w/2+w*cos(pi/3*i/n), spring+w*sin(pi/3*i/n)) for i in range(n+1)]
    left = [(s+w/2-w*cos(pi/3*i/n), spring+w*sin(pi/3*i/n)) for i in range(n-1, -1, -1)]
    return [(s-w/2, z), (s+w/2, z)] + right + left


def lancet(m, wall, s, z, w, h, paint, out=.05, trim=.2, cill=True):
    n = 4 if m.detail else 2
    def fill(ring, tint, d):
        a = wall.pt(*ring[0], d)
        for b, c in zip(ring[1:], ring[2:]):
            m.tri(a, wall.pt(*b, d), wall.pt(*c, d), tint)
    if trim:
        fill(pointed(s, z-.02, w+2*trim, h+1.7*trim, n), DRESSED, out)
    fill(pointed(s, z, w, h, n), paint, out+.05)
    if m.detail and cill:
        wall.box(s, z-.2, w+2*trim+.12, .26, .2, DRESSED, .06)


def hood(m, wall, s, z, w, h, r=.1, out=.12):
    """Projecting moulding over an arch, turned out at its feet."""
    if not m.detail:
        return
    arc = pointed(s, z, w, h, 5)[2:]
    pts = [wall.pt(*q, out) for q in arc]
    m.rail([wall.pt(arc[0][0]+.34, arc[0][1], out)]+pts+[wall.pt(arc[-1][0]-.34, arc[-1][1], out)],
           r, DRESSED, 4)


def buttress(m, wall, s, w, deep, stages):
    z = 0
    for k, top in enumerate(stages):
        d = deep*(1-.3*k)
        wall.box(s, z, w, d, top-z, STONE, d/2)
        # Weathered offset, sloping back to the wall face.
        a, b = s-w/2, s+w/2
        rear = deep*(1-.3*(k+1)) if k+1 < len(stages) else 0
        m.quad(wall.pt(a, top, d+.02), wall.pt(b, top, d+.02), wall.pt(b, top+.42, rear),
               wall.pt(a, top+.42, rear), DRESSED)
        z = top


def roof(m):
    e = 8.42
    z = RIDGE-e*PITCH
    extrude(m, [(-e, z), (e, z), (0, RIDGE)], -18.0, CROSS, SLATE, back=False)
    # Transept, clear of the stone gables below its verges.
    h = 5.9
    z = RIDGE-h*PITCH
    # Thin slopes leave the stone gable ends and their upper lights in view.
    for q in (-1, 1):
        ring = [(q*h-CROSS, z), (-CROSS, RIDGE), (-CROSS, RIDGE-.32), (q*(h-.32)-CROSS, z)]
        extrude(m, ring if q > 0 else ring[::-1], -12.5, 12.95, DARK, SLATE, west)
    # Hipped continuation above the two corner porches.
    y0, y1 = CROSS-h, -3.14
    z1 = RIDGE-(CROSS-y1)*PITCH
    for q, x in ((-1, 12.7), (1, 13.15)):
        a, b, c, d, f = [(q*u, v, w) for u, v, w in ((x, y1, z1), (7.3, y1, z1), (5.7, y0, z),
                                                      (x-1.8, y0, z), (x, y0, z1))]
        if q < 0:
            m.quad(a, b, c, d, SLATE)
            m.tri(f, a, d, SLATE)
        else:
            m.quad(b, a, d, c, SLATE)
            m.tri(a, f, d, SLATE)
        m.box(q*(x+7.3)/2, (y0+y1)/2, z1-.16, x-7.3, y0-y1, .16, DARK, top=False)
        if m.detail:
            m.beam(a, d, .075, PATINA, 4)
    # Chancel and faceted apse.
    apex, back, ze = (-.1, 10.9, RIDGE), (0, CROSS, RIDGE), 7.05
    rim = [(5.95, CROSS), (5.75, 15.8), (2.15, 18.95), (-2.7, 18.75), (-6.15, 15.8), (-6.15, CROSS)]
    rim = [(*p, ze) for p in rim]
    m.quad(rim[0], rim[1], apex, back, SLATE)
    for a, b in zip(rim[1:4], rim[2:5]):
        m.tri(a, b, apex, SLATE)
    m.quad(rim[4], rim[5], back, apex, SLATE)
    m.prism([p[:2] for p in rim], ze-.2, ze, DARK, cap=False, bottom=True)
    # Low vestry roofs falling north on either side.
    for x0, x1 in ((-12.5, -5.5), (5.1, 12.95)):
        extrude(m, [(-15.85, 3.86), (-10, 6.2), (-10, 6.4), (-15.85, 4.06)], x0, x1, DARK, SLATE, west)
    m.box(9.4, 12.6, 5.25, 1.1, 1.1, .45, metal("9ba09b"), top=GLASS)
    if m.detail:
        up = RIDGE+.04
        m.beam((0, -17.2, up), (0, 10.9, up), .1, PATINA, 4)
        m.beam((-12.5, CROSS, up), (12.95, CROSS, up), .1, PATINA, 4)
        for p in rim[1:5]:
            m.beam(p, apex, .08, PATINA, 4)
        for q in (-1, 1):
            m.beam((0, CROSS, up), (q*7.9, CROSS-7.9, RIDGE-7.9*PITCH+.03), .07, PATINA, 4)
            for i in range(9):   # snow guards above the nave eaves
                m.box(q*7.75, -16.8+i*1.5, RIDGE-7.75*PITCH, .22, .1, .24, IRON)


def body(m):
    m.box(0, -10, 0, 15.8, 16.4, 4.9, STONE, top=False, bottom=False)
    m.box(.24, CROSS, 0, 24.86, 11.2, 7.3, STONE, top=False, bottom=False)
    for x0, x1, y in ((-12.2, -7.7, -2.7), (7.7, 12.68, -2.3)):
        m.box((x0+x1)/2, (y-1)/2, 0, x1-x0, -1-y, 5.6, STONE, top=False, bottom=False)
    for x0, x1 in ((-12.2, -5), (5, 12.68)):
        m.box((x0+x1)/2, 12.7, 0, x1-x0, 5.55, 4.05, STONE, top=False, bottom=False)
    # Sloping tops of the vestry end walls.
    for at, face, k in ((west, -12.2, -1), (east, -12.68, 1)):
        ring = [(k*15.47, 3.95), (k*10, 3.95), (k*10, 6.2), (k*15.47, 4.02)]
        extrude(m, ring if k < 0 else ring[::-1], face, face+.4, STONE, at=at)
    m.prism([(5.45, 9), (5.3, 15.55), (1.98, 18.55), (-2.53, 18.36), (-5.7, 15.55), (-5.7, 9)],
            0, 6.9, STONE, cap=False)
    # Transept gables stand between the walls and the roof underside.
    for at, face, c in ((west, -12.2, -CROSS), (east, -12.68, CROSS)):
        extrude(m, [(c-5.6, 7.2), (c+5.6, 7.2), (c, RIDGE-.32)], face, face+.4, STONE, at=at, back=False)


def sides(m):
    """Lancets and buttresses along Avenue Road, the courtyard and the apse."""
    for q, wall in ((0, m.wall((-7.9, -1.8), (-7.9, -18.2))), (1, m.wall((7.9, -18.2), (7.9, -1.8)))):
        for i in range(4):
            s = 2.75+i*3.78
            s = s if q else 16.4-s
            for k in (-1, 1):
                lancet(m, wall, s+k*.62, 1.75, .66, 2.75, GLOW if (i+2*q) % 4 == 1 else GLASS, trim=.15)
            if i < 3:
                buttress(m, wall, s+(1.89 if q else -1.89), .7, .72, (2.4, 3.9))
    for wall, c in ((m.wall((-12.2, 10), (-12.2, -1.2)), 5.6), (m.wall((12.68, -1.2), (12.68, 10)), 5.6)):
        lancet(m, wall, c, 3.0, .95, 6.1, GLOW, trim=.24)
        for k in (-1, 1):
            lancet(m, wall, c+k*2.1, 3.0, .75, 4.1, GLASS)
            lancet(m, wall, c+k*3.75, 3.0, .6, 3.2, GLASS)
            if m.detail:
                lancet(m, wall, c+k*.55, 10.0, .3, 1.15, GLASS, trim=.1, cill=False)
        if m.detail:
            lancet(m, wall, c, 10.0, .32, 1.6, GLASS, trim=.1, cill=False)
            wall.box(c, 2.55, 11.2, .22, .22, DRESSED, .08)
        for s in (.5, 10.7):
            buttress(m, wall, s, .8, .24, (3.1, 5.6))
    # Street door in the Avenue Road porch, with a matching courtyard window.
    porch = m.wall((-12.2, -2.7), (-7.9, -2.7))
    lancet(m, porch, 2.75, .35, 1.3, 2.75, RED, trim=.26, cill=False)
    lancet(m, porch, .95, 1.5, .5, 1.9, GLASS, trim=.14)
    lancet(m, m.wall((7.9, -2.3), (12.68, -2.3)), 2.6, 1.3, .7, 2.4, GLASS)
    for wall, spots in ((m.wall((-12.2, 15.47), (-12.2, 10)), (1.7, 3.8)),
                        (m.wall((12.68, 10), (12.68, 15.47)), (1.7, 3.8)),
                        (m.wall((-5.8, 15.47), (-12.2, 15.47)), (1.7, 3.2, 4.7)),
                        (m.wall((12.68, 15.47), (5.4, 15.47)), (1.9, 3.6, 5.3))):
        for i, s in enumerate(spots):
            lancet(m, wall, s, 1.3, .62, 1.9, GLASS if i != 1 else GLOW, trim=.13)
    apse = [(5.3, 15.55), (1.98, 18.55), (-2.53, 18.36), (-5.7, 15.55)]
    for a, b in zip(apse, apse[1:]):
        wall = m.wall(a, b)
        lancet(m, wall, wall.length/2, 2.7, .9, 3.5, GLOW if a[0] == 1.98 else GLASS)
        for s in (.15, wall.length-.15):
            wall.box(s, 0, .5, .5, 5.9, DARK, .08)


def front(m):
    """Bloor Street gable, its three portals and the open bellcote."""
    lift = .42    # the parapet shows above the slates
    foot = RIDGE-8.15*PITCH+lift
    neck = RIDGE-1.95*PITCH+lift
    f = -18.42
    extrude(m, [(-8.15, 0), (8.15, 0), (8.15, foot), (1.95, neck), (-1.95, neck), (-8.15, foot)],
            f, f+.75, STONE)
    for q in (-1, 1):
        a, b = (q*8.25, foot-.1), (q*1.9, neck+.05)
        ring = [a, (a[0], a[1]+.26), (b[0], b[1]+.26), b]
        extrude(m, ring[::-1] if q < 0 else ring, f-.12, f+.9, DRESSED)
    wall = m.wall((-8.15, f), (8.15, f))
    c = 8.15
    for s in (.55, 15.75):
        buttress(m, wall, s, 1.05, .27, (3.4, 5.0))
        # Return faces of the clasping corner buttresses.
        m.box(s-c, -17.75, 0, 1.12, 1.0, 4.9, STONE, bottom=False)

    # Portals.
    for d, w, h, tr in ((0, 1.9, 4.25, .55), (-3.35, 1.4, 3.15, .42), (3.35, 1.4, 3.15, .42)):
        s = c+d
        lancet(m, wall, s, FLOOR, w+2*tr, h+1.6*tr, DARK, out=.02, trim=.24, cill=False)
        lancet(m, wall, s, FLOOR, w, h, RED, out=.12, trim=tr*.45, cill=False)
        hood(m, wall, s, FLOOR, w+2*tr+.5, h+1.6*tr+.42, .1, .14)
        door = h-w*.866-.05
        # The tympanum glows faintly above the timber leaves.
        lancet(m, wall, s, FLOOR+door+.14, w*.78, w*.866-.22, GLOW, out=.15, trim=0, cill=False)
        if m.detail:
            wall.panel(s, FLOOR, .06, door, REVEAL, .2)
            wall.box(s, FLOOR+door, w, .1, .12, REVEAL, .17)
            for k in (-1, 1):
                for j in range(2):
                    x = s+k*w*.25+(j-.5)*w*.2
                    wall.panel(x, FLOOR+.95, w*.13, door*.44, GLASS, .2)
                    wall.panel(x, FLOOR+.2, w*.13, .55, REVEAL, .2)
    for d in (-1.95, 1.95):
        x, y = wall.xy(c+d, .34)
        if m.detail:
            wall.box(c+d, FLOOR+2.4, .1, .34, .1, IRON, .18)
        m.ellipsoid(x, y, FLOOR+2.3, .19, .19, .19, warm("fff0d2"), 6, 4)
        m.light(x, y, FLOOR+2.35, 4.2, "ffd49a")

    # Principal windows and string courses.
    lancet(m, wall, c, 6.55, 1.75, 4.3, GLOW, out=.08, trim=.42)
    hood(m, wall, c, 6.55, 2.85, 5.25)
    for d in (-2.95, 2.95):
        lancet(m, wall, c+d, 6.75, .72, 2.35, GLASS, out=.08, trim=.42)
        hood(m, wall, c+d, 6.75, 1.8, 3.35)
    if m.detail:
        wall.box(c, 6.02, 9.1, .22, .2, DRESSED, .1)
        wall.box(c, 11.62, 2.5, .22, .18, DRESSED, .1)
        for k in (-.29, .29):
            wall.panel(c+k, 6.55, .08, 2.9, LEAD, .17)
        for z in (7.35, 8.15, 8.95):
            wall.panel(c, z, 1.7, .05, LEAD, .165)
        for i in range(3):
            a = pi*i/3+pi/6
            m.beam(wall.pt(c-.55*cos(a), 9.75-.55*sin(a), .17),
                   wall.pt(c+.55*cos(a), 9.75+.55*sin(a), .17), .035, LEAD, 3)
        ring = [wall.pt(c+.58*cos(pi*i/5), 9.75+.58*sin(pi*i/5), .17) for i in range(10)]
        m.rail(ring, .045, LEAD, 3, True)

    # Notice board left as a plain, unlettered panel.
    wall.box(1.95, 1.35, 1.6, .14, 1.75, RED, .16)
    if m.detail:
        m.tri(wall.pt(1.05, 3.1, .24), wall.pt(2.85, 3.1, .24), wall.pt(1.95, 3.55, .24), REVEAL)

    bellcote(m)

    # Street steps, planter and dark granite wall.
    n = 7
    for i in range(n if m.detail else 3):
        t = i/(n-1) if m.detail else i/2
        y = -22.35+t*2.1
        m.box(.45, (y-18.3)/2, 0, 11.0, -18.3-y, FLOOR*(i+1)/(n if m.detail else 3), STEP, bottom=False)
    m.box(-6.15, -20, 0, 1.9, 3.1, 1.0, GRANITE, top="667a4d", bottom=False)
    m.box(7.05, -19.9, 0, 1.9, 3.3, 1.55, GRANITE, top=STEP, bottom=False)
    if m.detail:
        for x in (-4.95, -1.7, 2.6, 5.85):
            a, b = (x, -22.2, 1.05), (x, -20.0, FLOOR+.95)
            m.rail([(x, -22.2, .1), a, b, (x, -20.0, FLOOR)], .035, metal("b9bdbd"), 4)


def bellcote(m):
    y0, y1 = -18.66, -16.95
    # Lower stage sits astride the gable, with a louvred light.
    extrude(m, [(-2.05, 10.7), (2.05, 10.7), (2.05, 12.55), (1.72, 13.1), (1.72, 13.95),
                (-1.72, 13.95), (-1.72, 13.1), (-2.05, 12.55)], y0, y1, STONE)
    # One continuous frame around the open arch and up into the steep cap.
    w = .62
    arch = pointed(0, 14.0, 2*w, 3.2, 4 if m.detail else 2)[2:]
    extrude(m, [(-1.6, 13.9), (-w, 13.9), *arch[::-1], (w, 13.9), (1.6, 13.9), (1.42, 15.6),
                (1.42, 17.05), (0, 19.8), (-1.42, 17.05), (-1.42, 15.6)], y0+.12, y1-.12, STONE)
    # Stone slabs of the little roof reach the surveyed top at 20 m.
    for q in (-1, 1):
        ring = [(q*1.72, 16.72), (0, 20.0), (0, 19.66), (q*1.5, 16.72)]
        extrude(m, ring if q > 0 else ring[::-1], y0-.1, y1+.1, DARK)
    wall = m.wall((-2, y0), (2, y0))
    lancet(m, wall, 2, 12.15, .9, 1.05, DRESSED, trim=.16)
    if m.detail:
        for i in range(3):
            wall.panel(2, 12.28+i*.2, .72-i*.17, .08, IRON, .13)
        for side in (m.wall((-2, y0+.12), (2, y0+.12)), m.wall((2, y1-.12), (-2, y1-.12))):
            hood(m, side, 2, 14.0, 1.6, 3.52, .08, .08)
        for q in (-1, 1):
            m.box(q*1.62, (y0+y1)/2, 13.8, .5, 1.85, .2, DRESSED)
            m.box(q*1.12, (y0+y1)/2, 13.98, .78, 1.72, 1.35, STONE)
            m.box(q*1.5, (y0+y1)/2, 16.62, .5, 1.95, .24, DRESSED)
        ring = [(.34*cos(pi*i/4), y0+.03, 18.15+.34*sin(pi*i/4)) for i in range(8)]
        m.rail(ring, .05, DRESSED, 3, True)
        m.beam((-w, -17.8, 16.02), (w, -17.8, 16.02), .07, IRON, 5)
    m.lathe(0, -17.8, [(.5, 15.05), (.36, 15.3), (.29, 15.75), (.12, 15.95)], BELL, 12 if m.detail else 6)
    # Weathervane.
    m.beam((0, -17.8, 19.75), (0, -17.8, 22.0), .045, IRON, 4)
    m.beam((-.38, -17.8, 21.05), (.38, -17.8, 21.05), .04, IRON, 3)
    m.box(.32, -17.8, 21.3, .5, .05, .3, IRON)


def build(m):
    body(m)
    roof(m)
    sides(m)
    front(m)
    m.light(-9.9, -4.0, 2.7, 3.6, "ffcf96")
