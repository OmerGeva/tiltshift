"""New England Aquarium, Central Wharf.

A 1969 board-formed concrete hall, the folded stainless steel west wing with
its lifted entry canopy, and the open-air marine mammal center on the harbor.
Heights are metres above the brick plaza at the west entrance.
"""
from math import sqrt, atan2, hypot, floor, ceil
from art import (glass, metal, curtain, window, warm, clear_glass, rectangle,
                 edges, along)
from details import flag

PAVILION = [(-17.6, -2.3), (-6.7, -4.3), (12.6, -7.4), (18.6, -3.8), (13.7, .8), (-1.8, 8.7), (-3, 7.4), (-11.7, 6.1)]
HALL = [(11.7, -24.5), (17.7, -25.1), (31.6, -21.9), (47.4, -27.8), (82.6, -20.4), (72.7, 26.6), (1.4, 11.5), (16.9, .8), (22.5, -11), (11, -15.7)]
MARINE = [(83.9, -17.4), (86, -20.8), (100.2, -15.2), (106.6, -6.5), (106.8, 0), (104, 6.2), (121.1, 10.5), (116.4, 33.4), (74.4, 28.3), (80.1, 1.1)]

PLACE = dict(name="New England Aquarium", at=[-71.0499247, 42.3592053], angle=0,
             group="attraction", view=[42, 0, 5, 18.25, 58, 98], anchor=[55, -4, 22],
             detail=84, replace=[PAVILION, HALL, MARINE])

CONCRETE = "b9afa0"
CAST = "a89e90"
SHADE = "8b8379"
JOINT = "978e81"
ROOF = "e6e5df"
CURB = "cfcac0"
STEEL = "b9c1c4"
STEEL2 = "a3adb2"
STEEL3 = "ccd2d3"
SOFFIT = "8f867b"
SEAM = "8f9a9f"
FRAME = "d5dcdc"
POST = "d9d8d2"
DARK = glass("394a54")
PANE = glass("5f8790")
LOBBY = curtain("5d8088")
LAMP = window("52646a")
AMBER = warm("55646a")
TANK = clear_glass("a9d6cf")
WHITE = "eeede7"
PLANT = "b4babb"
LOW = -1.5            # the wharf falls about a metre toward the north edge


def sub(a, b): return tuple(p-q for p, q in zip(a, b))
def dot(a, b): return sum(p*q for p, q in zip(a, b))
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def unit(a):
    d = sqrt(dot(a, a))
    return tuple(p/d for p in a)


def fan(m, pts, tint):
    for i in range(1, len(pts)-1):
        m.tri(pts[0], pts[i], pts[i+1], tint)


def scales(m, pts, course=1.85, length=3.2, tint=SEAM, w=.035):
    """Staggered panel joints clipped to a convex face, seen from outside.

    A warped wall is worked as triangles that count courses from one corner."""
    if not m.detail:
        return
    o = pts[0]
    for k in range(1, len(pts)-1):
        tri = (o, pts[k], pts[k+1])
        n = unit(cross(sub(tri[1], o), sub(tri[2], o)))
        u = unit((-n[1], n[0], 0)) if hypot(n[0], n[1]) > .02 else (1, 0, 0)
        v = cross(n, u)
        flat = [(dot(sub(p, o), u), dot(sub(p, o), v)) for p in tri]

        def at(a, b):
            return tuple(o[i]+u[i]*a+v[i]*b+n[i]*.035 for i in range(3))

        def span(axis, c):
            hit = []
            for p, q in edges(flat):
                if (p[axis]-c)*(q[axis]-c) < 0:
                    t = (c-p[axis])/(q[axis]-p[axis])
                    hit.append(p[1-axis]+(q[1-axis]-p[1-axis])*t)
            return (min(hit), max(hit)) if len(hit) > 1 else None
        us, vs = zip(*flat)
        for j in range(floor(min(vs)/course), ceil(max(vs)/course)):
            b = j*course
            s = span(1, b)
            if s and s[1]-s[0] > .3:
                m.quad(at(s[0], b-w), at(s[1], b-w), at(s[1], b+w), at(s[0], b+w), tint)
            shift = (j % 2)*length/2
            for i in range(floor((min(us)-shift)/length), ceil((max(us)-shift)/length)+1):
                a = shift+i*length
                r = span(0, a)
                if r:
                    c, d = max(b, r[0]), min(b+course, r[1])
                    if d-c > .3:
                        m.quad(at(a-w, c), at(a+w, c), at(a+w, d), at(a-w, d), tint)


def slab(m, ring, facets, thick, tint, under=SOFFIT):
    """A folded plate. One set of triangles serves the roof and its soffit."""
    for tri, paint in facets:
        p = [ring[i] for i in tri]
        fan(m, p, paint)
        fan(m, [(x, y, z-thick) for x, y, z in p[::-1]], under)
        scales(m, p)
    for a, b in edges(ring):
        m.quad((a[0], a[1], a[2]-thick), (b[0], b[1], b[2]-thick), b, a, tint)


def mullions(m, a, b, z, za, zb, n, rail=None):
    """A glazing grid between two plan points."""
    if not m.detail:
        return
    for i in range(n+1):
        x, y = along(a, b, i/n)
        m.beam((x, y, z), (x, y, za+(zb-za)*i/n), .055, FRAME, 4)
    for q in rail or ():
        m.beam((*a, q), (*b, q), .05, FRAME, 4)


# ---- the 1969 hall ---------------------------------------------------------

SW, SE, NE, NW = (47.4, -27.7), (82.5, -20.3), (72.6, 26.5), (37.5, 19.1)
TURN = atan2(7.4, 35.1)


def hall(m):
    ring = [SW, SE, NE, NW]
    m.prism(ring, LOW, 16.95, CONCRETE, cap=ROOF)
    south, east, north, west = walls = m.walls(ring)
    # Parapet: a narrow concrete kerb around the white membrane.
    for w in walls:
        w.box(w.length/2, 16.9, w.length, .5, .38, CURB, -.25)
    if m.detail:
        for w in walls:
            for z in (5.6, 11.5):
                w.box(w.length/2, z, w.length, .07, .11, JOINT, .02)
            n = 5 if w.length > 40 else 4
            for i in range(1, n):
                w.box(w.length*i/n, LOW, .13, .07, 16.9-LOW, JOINT, .02)

    # Three service towers project toward the plaza side on the south face.
    for a, b in ((58.8, 63.55), (68.5, 72.65), (77.2, 81.4)):
        s = ((a+b)/2-SW[0])/(SE[0]-SW[0])*south.length
        south.box(s, LOW, 4.25, 1.15, 12-LOW, CAST, .55, CURB)
        south.panel(s, 3.2, .7, 7.6, DARK, 1.16)
    for i, z in enumerate((2.2, 5, 7.8, 10.6, 13.2)):
        south.panel(4.2, z, 4, .75, AMBER if i == 2 else DARK, .08)
    for i, s in enumerate((13, 23, 33)):
        south.panel(s, 13.1, 2.4, .9, LAMP if i == 1 else DARK, .08)

    # Twin hooded recesses on the wharf side, with tall fins between them.
    for x, on in ((60.4, 1), (51.3, 0)):
        s = (NE[0]-x)/(NE[0]-NW[0])*north.length
        north.panel(s, 1, 6.6, 12.3, SHADE, .05)
        north.panel(s, 6.6, 3.9, 6, DARK, .09)
        north.panel(s, 1.2, 3.9, 3.6, DARK, .09)
        north.panel(s-1, 1.4, 1.5, 2.6, AMBER if on else DARK, .12)
        north.box(s, 4.7, 4.25, 1.35, 4.9, CAST, .68, CURB)
        for q in (-3.5, 3.5):
            north.box(s+q, LOW, .8, .95, 15.2, CONCRETE, .45)
        if m.detail:
            for q in (-1.3, 0, 1.3):
                north.box(s+q, 5, .16, .1, 4.3, JOINT, 1.38)
    for z, h, on in ((12.7, .8, 0), (5.6, 2.2, 1)):
        north.panel(north.length-3.2, z, 4, h, LAMP if on else DARK, .08)
    for s in (4.5, 9):
        north.panel(s, 12.7, 2.4, .8, DARK, .08)

    # The upper floor's long recessed ribbon faces west over the new wing.
    west.panel(15.2, 11.75, 27, 1.75, SHADE, .05)
    for i in range(6):
        west.panel(4+i*4.5, 11.95, 3.8, 1.25, AMBER if i in (1, 4) else DARK, .1)
    for i in range(1, 6):
        west.box(1.75+i*4.5, 11.75, .5, .55, 1.75, CONCRETE, .22)
    west.box(15.2, 13.5, 27.3, .5, .32, CAST, .2)
    for i in range(4):
        west.panel(6.4+i*4.2, 7.3, 3.5, 2.5, (LAMP, DARK, PANE, LAMP)[i], .08)

    # Harbor side, above the marine mammal roofs.
    for i, s in enumerate((5, 13, 21, 34, 41)):
        east.panel(s, 13.1, 3.6, .9, LAMP if i in (1, 3) else DARK, .08)
    for i, s in enumerate((6, 40.5)):
        east.panel(s, 6.8, 2.8, 2.5, DARK if i else AMBER, .08)

    # Blank concrete penthouses, set beside the steel fold.
    m.prism([(49, -21.5), (58.1, -19.6), (57.1, -14.9), (48.1, -17)], 16.9, 21.25, CAST, cap=ROOF)
    m.prism([(62.3, -18.7), (71.3, -16.8), (70.3, -11.8), (61.2, -13.9)], 16.9, 21.05, CAST, cap=ROOF)
    m.column(66.4, -15.4, 21.05, .75, .35, SHADE, 10)
    for x, y in ((52, -19.4), (55, -18.6)):
        m.box(x, y, 21.25, 1.4, 1.4, .3, PLANT, TURN)


def rooftop(m):
    # Two banks of condenser fans.
    for x, y, w, n in ((45, 13.6, 4.9, 4), (53, 14.2, 7.4, 6)):
        m.box(x, y, 17.35, w, 3.2, .8, PLANT, TURN)
        if m.detail:
            for i in range(n):
                for v in (-.8, .8):
                    u = (i+.5)*w/n-w/2
                    m.column(x+u-v*.206, y+u*.206+v, 18.15, .46, .1, SHADE, 8)
    # Framed cooling plant and the open skylight frame.
    m.box(55, 3.4, 17, 4.4, 2.6, 2.4, PLANT, TURN)
    m.box(68.2, 1.2, 17, 2.6, 2.8, .7, clear_glass("b8cdd0"), TURN)
    for x, y, w, d, top in ((54.4, 3.8, 6.9, 5.4, 19.5), (68.2, 1.2, 3.6, 4.1, 21.2)):
        ring = rectangle(x, y, w, d, TURN)
        for p in ring:
            m.beam((*p, 16.9), (*p, top), .11, SHADE, 4)
        m.edge(ring, top, .11, SHADE, 4)
    # Round exhaust fans.
    for x, y in ((50.2, 10.5), (66.4, 13.2), (73.8, 1.7), (60.7, -3.6)):
        m.column(x, y, 16.95, .5, 1.7, PLANT, 10)
        m.column(x, y, 18.65, .95, .8, metal("9aa3a5"), 12, .8)
    # The large air handler added on the north edge.
    m.box(64, 14.8, 17.3, 7.6, 3.6, 3, "d4dadb", TURN)
    m.box(59.6, 14.8, 17.3, 1.7, 5.2, 2.2, WHITE, TURN)
    m.box(63.2, 19.9, 17.3, 8.4, 5, 1.3, SHADE, TURN)
    if m.detail:
        ring = rectangle(63.2, 19.9, 9.2, 5.8, TURN)
        for p in ring:
            m.beam((*p, 16.9), (*p, 20.2), .09, SHADE, 4)
        m.edge(ring, 20.2, .09, SHADE, 4)
        m.edge(ring, 18.8, .07, SHADE, 4)
        for x, y in ((40.7, 9), (43.3, 1.6), (42.8, 4), (45.4, -4.5), (47, -8.6), (78, -11), (77.2, -14)):
            m.box(x, y, 16.95, .8, .8, .55, PLANT, TURN)
    # The harbor flag.
    flag(m, 57.4, -15.7, 21.2, 9.5, 1.15)
    if not m.detail:
        x, y, z = 57.4, -15.7, 30.3
        for u0, u1, v0, v1, tint in ((0, 1.9, 0, 1.2, "395480"), (1.9, 4.6, 0, 1.2, "d98a80"), (0, 4.6, 1.2, 2.3, "d98a80")):
            q = [(x+u0, y, z-v1), (x+u1, y+.25, z-.3-v1), (x+u1, y+.25, z-.3-v0), (x+u0, y, z-v0)]
            m.quad(*q, tint)


# ---- the 1998 west wing -----------------------------------------------------

def pavilion(m):
    """Ticket hall and harbor seals beneath a plate lifted toward the city."""
    v = [(-17.5, -2.3, 10.2), (-6.7, -4.2, 6.5), (12.6, -7.3, 5.3), (18.5, -3.8, 4.7), (-3, 7.2, 5.4), (-11.6, 6, 6.2)]
    slab(m, v, [((0, 1, 5), STEEL3), ((1, 4, 5), STEEL), ((1, 3, 4), STEEL), ((1, 2, 3), STEEL2)], .42, STEEL2)
    # Paired raking columns hold the western point.
    for foot, head in (((-9.4, .2, -.3), (-13.1, -1.4, 7.8)), ((-8.4, 1.6, -.3), (-11.4, 3.4, 6.4)),
                       ((-7.6, -.4, -.3), (-8.4, -3, 6.7)), ((-6.8, 1.2, -.3), (-6.3, 4, 5.3))):
        m.beam(foot, head, .36, POST, 8 if m.detail else 5)
    ring = [(-3.6, -2.6), (10.6, -5), (13.4, -3.2), (-.6, 4.6)]
    m.prism(ring, -.9, 4.4, LOBBY, cap=False)
    for (a, b), n in zip(edges(ring), (8, 2, 8, 4)):
        mullions(m, a, b, 0, 4.4, 4.4, n, (2.7,))
    # The glazed lantern breaks through the plate and leans as it climbs.
    base = [(-1.5, -1.3), (2.9, -2.1), (3.3, -.3), (.8, 1), (-1.6, .4)]
    head = [(-1.9, -1.5), (3.1, -2.4), (3.7, -.2), (.9, 1.3), (-2, .6)]
    top = [12.3, 11.6, 11.5, 11.9, 12.3]
    for i in range(5):
        j = (i+1) % 5
        m.quad((*base[i], 5), (*base[j], 5), (*head[j], top[j]), (*head[i], top[i]), TANK)
        m.beam((*base[i], 5), (*head[i], top[i]), .11, FRAME, 4)
        m.beam((*head[i], top[i]), (*head[j], top[j]), .1, FRAME, 4)
        if m.detail:
            for t in (.36, .68):
                a, b = (tuple(along((*base[k], 5), (*head[k], top[k]), t)) for k in (i, j))
                m.beam(a, b, .06, FRAME, 4)
            m.beam((*base[i], 5), along((*base[j], 5), (*head[j], top[j]), .68), .045, FRAME, 4)
    fan(m, [(*p, z) for p, z in zip(head, top)], TANK)
    m.light(1, -1, 7.5, 7, "ffe3b0")
    m.light(-9, 0, 3, 11, "ffc27a")


GALLERY = [(1.5, 11.4), (17, .9), (37.6, 2.9), (39.7, 9), (37.5, 19.1)]


def gallery(m):
    """The low exhibit gallery along the north edge, and its glazed joint."""
    m.prism(GALLERY, LOW, 4.8, CAST, cap=ROOF)
    walls = m.walls(GALLERY)
    for w in (walls[0], walls[1], walls[4]):
        w.box(w.length/2, 4.75, w.length, .32, .35, CURB, -.16)
    north = walls[4]
    for i in range(9):
        s = 2.4+i*3.95
        north.panel(s, 2.1, 3.3, 1.35, (DARK, LAMP, PANE, DARK, DARK, AMBER, PANE, DARK, DARK)[i], .06)
        if i % 3 == 1:
            north.panel(s, LOW+.7, 1.8, 2.5, SHADE, .06)
    walls[0].panel(8.5, -.2, 13, 3.9, LOBBY, .06)
    for x, y in ((9.7, 9.1), (14.3, 11.4), (22.4, 10), (24.8, 4.4), (28.5, 12.6)):
        m.box(x, y, 4.8, 1, 1, .45, SHADE, .6)
    m.box(31.4, 15.8, 4.8, 2.4, 2.5, 1.7, PLANT, TURN)

    # Blue glass and open trusses span the gap back to the entry plate.
    a, b, c, d = (-2.4, 7, 5.35), (13.2, -1, 4.85), (16.4, 1.3, 4.9), (1.9, 11.1, 4.9)
    m.quad(a, b, c, d, clear_glass("82bfd6"))
    m.quad(d, c, b, a, clear_glass("82bfd6"))
    n = 7
    for i in range(n+1):
        p, q = along(a, b, i/n), along(d, c, i/n)
        m.beam(p, q, .12, FRAME, 4)
        if m.detail and i < n:
            m.beam(p, along(d, c, (i+1)/n), .07, FRAME, 4)
            mid = along(along(a, b, (i+.5)/n), along(d, c, (i+.5)/n), .5)
            low = (mid[0], mid[1], mid[2]-1)
            m.beam(p, low, .05, FRAME, 4)
            m.beam(q, low, .05, FRAME, 4)
    m.light(7, 5, 3, 8, "9fdcff")


def wing(m):
    """Cafe, shop and main entrance, folded from flat steel planes."""
    # Eave and valley points of the plate, west to east.
    p = dict(tip=(17, .9, 11.8), ne=(37.6, 2.9, 9.7), a=(22.6, -10.9, 8.8), b=(25.4, -11.2, 8.5),
             v=(29.2, -10.7, 7.8), c=(25.6, -12.6, 8.4), d=(27.7, -21, 10.5), e=(42.3, -19.3, 12.7),
             f=(41.2, -14.5, 11.1), g=(44.3, -13.2, 11.4), h=(43.4, -11, 10.6),
             w=(11.9, -17.1, 9.8), s=(11.8, -24.4, 11.7), t=(22.3, -24, 10.3))

    def q(*names): return [p[n] for n in names]
    # Entrance canopy: a thin plate thrown out toward the plaza.
    canopy = q("tip", "a", "b", "v", "h", "ne")
    slab(m, canopy, [((0, 1, 5), STEEL3), ((1, 2, 5), STEEL), ((2, 3, 5), STEEL), ((3, 4, 5), STEEL2)], .42, STEEL2)
    # Cafe and shop roof.
    for names, tint in (("vgh", STEEL2), ("vfg", STEEL2), ("vef", STEEL), ("dev", STEEL),
                        ("cdv", STEEL), ("bcv", STEEL2), ("wdc", STEEL2), ("wsd", STEEL)):
        ring = q(*names)
        fan(m, ring, tint)
        scales(m, ring)
    m.tri(p["s"], p["t"], p["d"], STEEL2)

    # Raked steel walls. The southwest prow is the tallest plane of the wing.
    w, s, t, d, e, c, b, v = (p[k][:2] for k in "wstdecbv")
    prow = [(11.1, -19.2), (10.7, -25.1), (17.7, -25), (27.9, -21.9), (42.4, -19.8)]
    top = [(*w, 9.8), (*s, 11.7), (*t, 10.3), (*d, 10.5), (*e, 12.7)]
    for i, tint in enumerate((STEEL3, STEEL, STEEL, STEEL2)):
        f = [(*prow[i], -.4), (*prow[i+1], -.4), top[i+1], top[i]]
        fan(m, f, tint)
        scales(m, f)
    # Cafe windows and the brow over them on the harbor side.
    lo, hi = (28.4, -22.05), (42, -20.2)
    m.quad((*lo, 7.6), (*hi, 7.6), (*hi, 11), (*lo, 9.9), LOBBY)
    m.quad((27.7, -21, 10.5), (28.2, -22.9, 9.9), (42.3, -21.2, 11.7), (42.3, -19.3, 12.7), STEEL)
    m.quad((42.3, -19.3, 12.5), (42.3, -21.2, 11.5), (28.2, -22.9, 9.7), (27.7, -21, 10.3), SOFFIT)
    mullions(m, lo, hi, 7.6, 9.9, 11, 9)
    # Service terrace behind the lower steel screen.
    yard = [(31.5, -21.8), (42, -23.6), (46.9, -25.2), (46, -18.7)]
    m.prism(yard, -.4, 8.4, STEEL, cap=ROOF)
    scales(m, [(*yard[0], -.4), (*yard[1], -.4), (*yard[1], 8.4), (*yard[0], 8.4)])

    # The plaza front is glass: a leaning bay, then the recessed lobby.
    bay = [(11.4, -18.9), (18.3, -12.7), (20.4, -14.1), (13, -18.6)]
    crown = [(10.9, -17), (18.8, -13), (20.6, -14.2), (11.9, -17.1)]
    m.quad((*bay[0], -.2), (11.3, -20.2, -.2), (11.8, -19.1, 9.7), (*crown[0], 9.2), PANE)
    # Individual rooms behind the leaning glass keep the same pattern far away.
    lit_panes = {(1, 0): AMBER, (2, 0): AMBER, (4, 1): LAMP, (1, 2): LAMP, (5, 0): AMBER}
    rim = lambda t, k: tuple(along((*along(bay[1], bay[0], t), -.2), (*along(crown[1], crown[0], t), 8.6+.6*t), k))
    for i in range(6):
        for j in range(3):
            t0, t1, k0, k1 = i/6, (i+1)/6, (0, .33, .62)[j], (.33, .62, 1)[j]
            m.quad(rim(t0, k0), rim(t1, k0), rim(t1, k1), rim(t0, k1), lit_panes.get((i, j), PANE))
    m.quad((*bay[2], -.2), (*bay[1], -.2), (*crown[1], 8.6), (*crown[2], 8.6), PANE)
    m.quad((10.9, -17, 9.2), (11.8, -19.1, 9.75), (*crown[2], 8.95), (*crown[1], 8.6), STEEL3)
    for i in range(7):
        t0 = i/6
        m.beam((*along(bay[0], bay[1], t0), -.2), (*along(crown[0], crown[1], t0), 9.2-.6*t0), .08, FRAME, 4)
    if m.detail:
        for k in (.33, .62):
            lift = [(*along(bay[i], crown[i], k), -.2+k*(9.4 if i == 0 else 8.8)) for i in (0, 1)]
            m.beam(*lift, .06, FRAME, 4)
    side = [(*c, -.4), (20.4, -14.1, -.4), (20.4, -14.1, 9.05), (*c, 8.4)]
    fan(m, side, STEEL2)
    scales(m, side)
    lobby = [(26, -12.4), (29.4, -11.1), (43.2, -11.2), (38, 2.4), (28, 1.6)]
    m.prism(lobby[:4]+[lobby[4]], -.6, 7.3, LOBBY, cap=False)
    mullions(m, lobby[4], lobby[0], -.1, 7.3, 7.3, 9, (3, 5.2))
    for x, y, z in ((21.4, -5.6, 9.3), (24.2, 1.2, 10.4)):
        m.column(x, y, -.5, .34, z+.5, POST, 10 if m.detail else 6)
    # Clerestory between the entry plate and the concrete hall.
    clear = [(43.4, -11), (44, -11), (39.7, 9), (35.9, 7.4), (37.8, 2.7)]
    m.prism(clear, 4.8, 8.5, PANE, cap=clear_glass("b4cdd2"))
    m.light(27, -4, 4, 13, "ffd08c")
    m.light(14, -14, 4, 8, "ffcf94")


def fold(m):
    """The steel skin climbs the old facade and runs back across the roof."""
    a, b, c, d, e = (42.3, -14.6, 18.8), (43.1, -18.2, 19.2), (61.2, -13.9, 20.5), (74.8, -10.8, 21.5), (74.2, -1.9, 20.9)
    for ring, tint in (((a, b, e), STEEL3), ((b, c, e), STEEL3), ((c, d, e), STEEL)):
        fan(m, ring, tint)
        scales(m, ring)
    base = 16.9
    for p, q in ((e, a), (b, c), (c, d), (d, e)):
        m.quad((p[0], p[1], base), (q[0], q[1], base), q, p, STEEL2)
    # The vertical fall in front of the hall.
    f, g, h = (41.2, -14.5, 11.1), (42.3, -19.3, 12.7), (45.6, -18.8, 12.7)
    n = (44.6, -13.3, 11.2)
    for ring, tint in (((f, a, b, g)[::-1], STEEL3), ((g, h, (45.4, -17.7, 19.3), b), STEEL2),
                       ((n, f, a, (44.5, -13.7, 18.9)), STEEL2)):
        fan(m, list(ring), tint)
        scales(m, list(ring))


# ---- the marine mammal center ------------------------------------------------

def marine(m):
    # Pool deck and low plant roof against the hall.
    m.prism([(80.5, 2.2), (93.9, 5), (91.4, 15.3), (90, 25), (89.8, 26.9), (75.4, 23.7)], LOW, 3.15, CAST, cap=ROOF)
    for x, y, w, d, h in ((81.6, 14.6, 4, 3, 2), (84, 9.3, 3, 2.6, 1.3), (83.6, 18.6, 5.4, 1.6, .9), (87.6, 14.4, 1.5, 4.4, 1)):
        m.box(x, y, 3.15, w, d, h, PLANT, TURN)
    north = [(74.5, 28.1, 5.8), (75.4, 23.7, 5), (89.8, 26.9, 4.1), (89, 31.3, 4.9)]
    link = [(89, 31.3, 5.3), (90, 25, 5.2), (91.4, 15.3, 4), (93.9, 5, 4.1), (102.4, 6.7, 5.4), (98, 33, 6.3)]
    for ring in (north, link):
        for f in ([(0, 1, 2, 3)] if ring is north else [(0, 1, 5), (1, 2, 5), (2, 4, 5), (2, 3, 4)]):
            pts = [ring[i] for i in f]
            fan(m, pts, WHITE)
            fan(m, [(x, y, z-.2) for x, y, z in pts[::-1]], CURB)
        for a, b in edges(ring):
            m.quad((*a[:2], a[2]-.2), (*b[:2], b[2]-.2), b, a, CURB)
    for i in range(1, 5):
        for (a, b) in ((north[0], north[3]), (link[0], link[5])):
            x, y, z = along(a, b, (i-.5)/4)
            m.beam((x, y-.5, LOW), (x, y-.5, z-.3), .13, POST, 5)
    m.prism([(75.6, 23.8), (89.6, 26.9), (97.2, 28.2), (96.9, 31.6), (75, 27)], LOW, 3.6, DARK, cap=ROOF)

    # Exhibit enclosure: a curved low wall, clear panels and white posts.
    ring = [(84, -16.8), (93, -16.2), (99.6, -14.5), (102.4, -12.4), (104.6, -9), (105.8, -5.8), (105.6, 0), (103.6, 3.8), (80.8, 1)]
    m.prism(ring, -.6, .95, CAST, cap=water_deck)
    for (a, b), n in zip(edges(ring), (4, 3, 2, 2, 2, 3, 2, 0, 0)):
        if not n:
            continue
        m.quad((*a, .95), (*b, .95), (*b, 3.6), (*a, 3.6), TANK)
        for i in range(n):
            x, y = along(a, b, i/n)
            m.beam((x, y, .95), (x, y, 4.6), .13, POST, 6 if m.detail else 4)
    m.edge(ring, 3.6, .09, POST, 4)

    # A lower eave wraps the bay under the broad translucent roof.
    inner = [(83.4, -15.8, 5.9), (97.8, -13.8, 5.2), (101.8, -10.6, 5.2), (103.8, -4, 5), (103.4, 3.8, 4.9)]
    outer = [(86, -20.6, 3.9), (100.2, -15.2, 4.4), (105.2, -9.8, 4), (106.7, -.6, 3.8), (104.4, 5, 3.9)]
    for i in range(4):
        f = [inner[i], outer[i], outer[i+1], inner[i+1]]
        fan(m, f, PLANT)
        fan(m, [(x, y, z-.14) for x, y, z in f[::-1]], CURB)
    # Lifted canopy with a crease from the hall to the harbor corner.
    roof = [(80.4, .9, 6.4), (84, -17.2, 10.7), (97.4, -14.9, 10.7), (101.6, -12.8, 10.6), (105, -9.4, 10.2), (104, -2, 8.3), (103.4, 5.8, 8.1)]
    for f, tint in (((0, 1, 2, 3, 4, 5), WHITE), ((0, 5, 6), "e2e4e0")):
        pts = [roof[i] for i in f]
        fan(m, pts, tint)
        fan(m, [(x, y, z-.22) for x, y, z in pts[::-1]], "d9d6cb")
    for a, b in edges(roof):
        m.quad((*a[:2], a[2]-.22), (*b[:2], b[2]-.22), b, a, FRAME)
    for i in range(6):
        t = (i+.3)/5.6
        a, b = along(roof[0], roof[5], t), along(roof[1], roof[4], t)
        if m.detail:
            a, b = ((x, y, z-.5) for x, y, z in (a, b))
            m.beam(a, b, .17, "a67c52", 4)
    for x, y, z in ((84.6, -14.4, 9.8), (90.6, -13.6, 9.8), (96.6, -12.4, 9.7), (101.8, -9.6, 9.6), (102.4, -2.4, 7.9), (102.2, 4, 7.7), (92, 2.4, 6.8)):
        m.beam((x, y, .9), (x, y, z), .2, POST, 8 if m.detail else 5)
    m.light(95, -8, 3, 6, "ffd9a0")

    # White event tent at the end of the wharf.
    e1, e2, r1, r2, f1, f2 = (103.1, 6.9, 3.9), (98.2, 29.5, 3.9), (111.7, 8.6, 6.6), (107, 31.4, 6.6), (120.9, 10.5, 3.6), (116.3, 33.3, 3.5)
    m.quad(e2, e1, r1, r2, WHITE)
    m.quad(r2, r1, f1, f2, WHITE)
    g = lambda q: (q[0], q[1], -.6)
    for a, b in ((e2, e1), (f1, f2)):
        m.quad(g(a), g(b), b, a, "dedfd9")
    for a, r, b in ((e1, r1, f1), (f2, r2, e2)):
        fan(m, [g(a), g(b), b, r, a], "dedfd9")
    for a, b, n in ((f1, f2, 5), (e2, e1, 5), (e1, f1, 4), (f2, e2, 4)):
        w = m.wall(a[:2], b[:2])
        for i in range(n):
            w.panel((i+.5)*w.length/n, .3, 2.7, 2.5, AMBER if (i+n) % 4 == 2 else PANE, .06)
    if m.detail:
        for i in range(6):
            for a, b in (((e1, e2), (r1, r2)), ((f1, f2), (r1, r2))):
                p, q = along(*a, i/5), along(*b, i/5)
                m.beam((*p[:2], p[2]+.03), (*q[:2], q[2]+.03), .05, CURB, 4)


water_deck = "9fb4b5"


def build(m):
    hall(m)
    rooftop(m)
    pavilion(m)
    gallery(m)
    wing(m)
    fold(m)
    marine(m)
