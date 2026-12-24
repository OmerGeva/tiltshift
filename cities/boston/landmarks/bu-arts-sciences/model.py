"""725 Commonwealth Avenue, the west block of Boston University's long
limestone range. Local +X runs east along the avenue. The street is south.
"""
from math import asin, sin, cos, pi, tau
from art import ashlar, glass, warm, metal, rectangle

PLACE = dict(name="BU College of Arts and Sciences", group="building", order=60,
             at=[-71.10559754, 42.35028629], angle=-9.1928,
             view=[-2, -3, 13, 18.35, 60, 33], anchor=[-38.05, -.35, 47], detail=70,
             # Only the nine survey volumes of this block. The lower link starts
             # at x=42.4 and stays in the city, like the chapel to the west.
             replace=[[(-44.2, -11.3), (42.2, -11.3), (42.2, 10.3), (-44.2, 10.3)]],
             # A neighbouring survey model, anchored 100 m west, also has a
             # 23.9 m piece inside this block. Clip that piece alone. The step
             # in the cut keeps the end wall of the link to the chapel.
             buildingCut=[[(-40.25, -11.6), (-6.5, -11.6), (-6.5, 11.1), (-40.25, 11.1)],
                          [(-44.6, -11.6), (-40.25, -11.6), (-40.25, 10.52), (-44.6, 10.52)]])

STONE = ashlar("ebe1cd")
TRIM = "f1e9d8"
SHADE = "c3b7a2"
PLINTH = "a69c8b"
TEAL = metal("5b8f8a")
LATTICE = "4c7a75"
PANE = glass("3f5a68")
ROOM = warm("5f6a62")
GRAVEL = "b9b2a4"
DARK = "73777c"
WHITE = "eceeec"
STEEL = metal("9aa5a8")
BASE = -1.6
BELT = 5.05


def occupied(floor, bay, side):
    """The same scattered rooms are lit in both levels of detail."""
    return (floor*13+bay*29+side*17+floor*bay*6) % 31 < 6


def head(m, s, width, top, pointed):
    """Upper edge of an opening, from the left springing to the right."""
    if not pointed:
        return [(s-width/2, top), (s+width/2, top)]
    n = 4 if m.detail else 2
    rise = width*.86
    # Two arcs struck from the springing line meet at a point.
    radius = (width*width/4+rise*rise)/width
    sweep = asin(rise/radius)
    left = [(s-width/2+radius*(1-cos(sweep*i/n)), top-rise+radius*sin(sweep*i/n)) for i in range(n)]
    return left+[(s, top)]+[(2*s-a, z) for a, z in left[::-1]]


def opening(w, s, z, width, top, pointed, fill, depth):
    """Side reveals and one flat backing. Everything inside sits in front."""
    m = w.model
    d = -depth if m.detail else -.03
    edge = head(m, s, width, top, pointed)
    a, b = s-width/2, s+width/2
    if m.detail:
        path = [(a, z), *edge, (b, z)]
        for (p, q), (r, t) in zip(path, path[1:]+path[:1]):
            if abs(p-r)+abs(q-t) > .001:
                m.quad(w.pt(p, q), w.pt(r, t), w.pt(r, t, d), w.pt(p, q, d), SHADE)
    spring = edge[0][1]
    m.quad(w.pt(a, z, d), w.pt(b, z, d), w.pt(b, spring, d), w.pt(a, spring, d), fill)
    for (p, q), (r, t) in zip(edge, edge[1:]):
        if pointed:
            m.tri(w.pt(s, spring, d), w.pt(r, t, d), w.pt(p, q, d), fill)


def skin(w, z0, z1, columns, depth=.5, start=0, end=None):
    """One stone face with real holes. A column holds openings, bottom up."""
    m = w.model
    at = start
    end = w.length if end is None else end

    def face(a, b, low, high):
        if b-a > .001 and high-low > .001:
            m.quad(w.pt(a, low), w.pt(b, low), w.pt(b, high), w.pt(a, high), STONE)
    for s, width, holes in sorted(columns, key=lambda c: c[0]):
        a, b = s-width/2, s+width/2
        face(at, a, z0, z1)
        low = z0
        for i, (z, top, pointed, fill) in enumerate(holes):
            face(a, b, low, z)
            high = holes[i+1][0] if i+1 < len(holes) else z1
            opening(w, s, z, width, top, pointed, fill, depth)
            if pointed:
                for (p, q), (r, t) in zip(*(lambda e: (e, e[1:]))(head(m, s, width, top, True))):
                    m.quad(w.pt(p, q), w.pt(r, t), w.pt(r, high), w.pt(p, high), STONE)
                low = high
            else:
                low = top
        face(a, b, low, z1)
        at = b
    face(at, end, z0, z1)


def sash(w, s, z, width, top, lit, depth, bars=1):
    """Glass over the teal backing, with slim steel glazing bars."""
    m = w.model
    d = -depth+.04 if m.detail else .02
    w.panel(s, z+.1, width-.2, top-z-.2, ROOM if lit else PANE, d)
    if m.detail:
        for i in range(bars):
            w.panel(s+width*((i+1)/(bars+1)-.5), z+.1, .07, top-z-.2, TEAL, d+.03)
        w.panel(s, z+(top-z)*.42, width-.2, .07, TEAL, d+.03)


def tall(w, s, width, floors, bay, side, depth=.5):
    """A shaft of windows and lattice spandrels under one pointed head."""
    m = w.model
    d = -depth+.04 if m.detail else .02
    for f, (z, top) in enumerate(floors):
        lit = occupied(f+1, bay, side)
        if f < len(floors)-1:
            sash(w, s, z, width, top, lit, depth, 2)
            if m.detail:
                gap = floors[f+1][0]-top
                w.panel(s, top+.08, width-.12, gap-.16, LATTICE, d)
                for i in (-1, 0, 1):
                    # Plain lozenges stand in for the pierced pattern.
                    x, y, r = s+i*width*.29, top+gap/2, gap*.3
                    m.quad(w.pt(x-r, y, d+.03), w.pt(x, y-r, d+.03),
                           w.pt(x+r, y, d+.03), w.pt(x, y+r, d+.03), TEAL)
            continue
        edge = head(m, s, width-.24, top-.14, True)
        spring = edge[0][1]
        paint = ROOM if lit else PANE
        w.panel(s, z+.1, width-.24, spring-z-.1, paint, d)
        for (p, q), (r, t) in zip(edge, edge[1:]):
            m.tri(w.pt(s, spring, d), w.pt(r, t, d), w.pt(p, q, d), paint)
        if m.detail:
            for i in (-1, 1):
                w.panel(s+i*width/6, z+.1, .07, top-z-.95, TEAL, d+.03)
            for y in (z+(top-z)*.34, spring):
                w.panel(s, y, width-.24, .08, TEAL, d+.03)


def hood(w, s, width, top):
    """A thin drip mould following the pointed head."""
    if not w.model.detail:
        return
    outer = head(w.model, s, width+.5, top+.38, True)
    inner = head(w.model, s, width+.06, top+.03, True)
    for (a, b), (c, d) in zip(zip(outer, outer[1:]), zip(inner, inner[1:])):
        w.model.quad(w.pt(*c, .16), w.pt(*d, .16), w.pt(*b, .16), w.pt(*a, .16), TRIM)
        w.model.quad(w.pt(*a, .16), w.pt(*b, .16), w.pt(*b), w.pt(*a), TRIM)


def finial(w, s, z, top, size=.5):
    w.box(s, z, size, size, top-1.5-z, STONE, .12)
    x, y = w.xy(s, .12)
    w.model.column(x, y, top-1.5, size*.7, 1.5, TRIM, 4, 0, phase=pi/4+w.angle)


def coping(m, a, b, z, top, t=.42):
    """Parapet inside the wall line, continuing the stone face below it."""
    w = m.wall(a, b)
    w.box(w.length/2, z, w.length, t, top-z, STONE, -t/2, TRIM)


def course(w, a, b, z, h, out=.14, tint=TRIM):
    w.box((a+b)/2, z, b-a, out, h, tint, out/2)


FLOORS = [(5.7, 9.1), (10.4, 13.9), (15.2, 19.3)]


def avenue(m):
    # Sixteen matching bays, then three broader bays beside the pavilion.
    w = m.wall((-40.9, -11.5), (18.3, -11.5))
    pitch = 3.52
    bays = [w.length/2+(i-7.5)*pitch for i in range(16)]
    skin(w, BASE, 20.0, [(s, 2.1, [(1.7, 4.3, False, TEAL), (5.7, 19.3, True, TEAL)]) for s in bays])
    skin(w, 20.0, 25.0, [(s, 1.65, [(20.9, 24.0, False, TEAL)]) for s in bays], .32)
    for i, s in enumerate(bays):
        sash(w, s, 1.7, 2.1, 4.3, occupied(0, i, 0), .5, 2)
        tall(w, s, 2.1, FLOORS, i, 0)
        sash(w, s, 20.9, 1.65, 24.0, occupied(4, i, 0), .32)
    coping(m, (-40.9, -11.5), (18.3, -11.5), 25, 26.3)
    course(w, 0, w.length, BELT, .28)
    course(w, 0, w.length, BASE, 2.45, .18, PLINTH)

    v = m.wall((18.3, -11.9), (32.4, -11.9))
    three = [4.0, 7.65, 11.3]
    skin(v, BASE, 20.2, [(1.15, .85, [(6.5, 8.9, False, TEAL), (11.2, 13.6, False, TEAL),
                                      (16.0, 18.4, False, TEAL)])] +
         [(s, 2.3, [(1.7, 4.3, False, TEAL), (5.7, 19.3, True, TEAL)]) for s in three])
    pairs = [s+k*.68 for s in three for k in (-1, 1)]
    skin(v, 20.2, 25, [(1.15, .85, [(20.9, 24, False, TEAL)])] +
         [(s, .88, [(20.9, 24, False, TEAL)]) for s in pairs], .32)
    for i, s in enumerate(three):
        sash(v, s, 1.7, 2.3, 4.3, occupied(0, i+16, 0), .5, 2)
        tall(v, s, 2.3, FLOORS, i+16, 0)
        hood(v, s, 2.3, 19.3)
    for i, s in enumerate(pairs):
        sash(v, s, 20.9, .88, 24, occupied(4, i//2+16, 0), .32, 0)
    for f, z in enumerate((6.5, 11.2, 16.0, 20.9)):
        sash(v, 1.15, z, .85, z+(3.1 if f == 3 else 2.4), f == 1, .32 if f == 3 else .5, 0)
    coping(m, (18.3, -11.9), (32.4, -11.9), 25, 27.7)
    course(v, 0, v.length, BELT, .28)
    course(v, 0, v.length, BASE, 2.45, .18, PLINTH)
    # The small return where the taller screen steps forward.
    m.quad((18.3, -11.5, BASE), (18.3, -11.9, BASE), (18.3, -11.9, 25), (18.3, -11.5, 25), STONE)


def pavilion(m):
    w = m.wall((32.4, -12), (43, -12))
    s = w.length/2
    rows = [(6.3, 8.8), (11, 13.5), (15.8, 18.3), (20.9, 23.6)]
    sides = [(s+k*3.55, .95, [(a, b, False, TEAL) for a, b in rows]) for k in (-1, 1)]
    skin(w, BASE, 29.9, sides+[(s, 2.6, [(.75, 4.5, True, SHADE), (5.7, 24.3, True, TEAL)])], .6)
    tall(w, s, 2.6, [(5.7, 9.1), (10.4, 13.9), (15.2, 18.9), (20.2, 24.3)], 20, 0, .6)
    hood(w, s, 2.6, 24.3)
    for k in (-1, 1):
        for f, (a, b) in enumerate(rows):
            sash(w, s+k*3.55, a, .95, b, occupied(f+1, 20+k, 0), .6, 0)
        finial(w, s+k*2.05, 24.6, 32.1)
    # Shallow gable between the finials.
    outline = [(s-1.8, 29.9), (s+1.8, 29.9), (s+1.8, 30.7), (s, 31.3), (s-1.8, 30.7)]
    for side, out in ((1, 0), (-1, -.45)):
        pts = [w.pt(a, z, out) for a, z in outline][::side]
        for i in (1, 2, 3):
            m.tri(pts[0], pts[i], pts[i+1], STONE)
    for a, b in zip(outline[1:], outline[2:]+outline[:1]):
        m.quad(w.pt(*a), w.pt(*a, -.45), w.pt(*b, -.45), w.pt(*b), TRIM)
    course(w, 0, s-2.1, BELT, .28)
    course(w, s+2.1, w.length, BELT, .28)
    course(w, 0, s-1.9, BASE, 2.45, .18, PLINTH)
    course(w, s+1.9, w.length, BASE, 2.45, .18, PLINTH)
    doorway(w, s, .75, 2.6, 4.5, .6)
    for i in range(5):
        w.box(s, BASE, 5.2, 3.1-.42*i, .75-BASE-.15*(4-i), PLINTH if i < 4 else TRIM, (3.1-.42*i)/2)
    for k in (-1, 1):
        w.box(s+k*2.85, BASE, .5, 3.2, 1.35-BASE, STONE, 1.6, TRIM)
    # Upper walls above the main roof and the neighbour's lower roof.
    m.quad((32.4, 10.8, 24), (32.4, -12, 24), (32.4, -12, 29.9), (32.4, 10.8, 29.9), STONE)
    m.quad((43, -12, 20), (43, -4.9, 20), (43, -4.9, 29.9), (43, -12, 29.9), STONE)
    m.quad((43, -12, BASE), (43, -11.4, BASE), (43, -11.4, 20), (43, -12, 20), STONE)
    m.quad((43, -4.9, 18), (42.4, -4.9, 18), (42.4, -4.9, 29.9), (43, -4.9, 29.9), STONE)
    m.quad((42.4, -4.9, 18), (42.4, 10.8, 18), (42.4, 10.8, 29.9), (42.4, -4.9, 29.9), STONE)
    m.cap([(32.4, -12), (43, -12), (43, -4.9), (42.4, -4.9), (42.4, 10.8), (32.4, 10.8)], 29.9, GRAVEL)
    e = m.wall((42.4, -4.9), (42.4, 10.8))
    for i, y in enumerate((1.5, 5.2, 9.0, 12.8)):
        window(e, y, 24.8, 1.5, 2.8, i == 2)
    for a, b in [((32.4, -12), (35.9, -12)), ((39.5, -12), (43, -12)), ((43, -12), (43, -4.9)),
                 ((42.4, -4.9), (42.4, 10.8)), ((42.4, 10.8), (32.4, 10.8)), ((32.4, 10.8), (32.4, -12))]:
        if m.detail:
            coping(m, a, b, 29.9, 30.2, .36)


def doorway(w, s, z, width, top, depth):
    m = w.model
    d = -depth+.05 if m.detail else .03
    w.panel(s, z, width-.3, top-z-1.75, "4b3b31", d)
    if m.detail:
        w.panel(s, z, .08, top-z-1.75, "2f2620", d+.03)
        w.panel(s, top-1.7, width-.7, .55, ROOM, d)
        hood(w, s, width, top)
        m.light(*w.xy(s, 1.2), z+2.4, 6, "ffc98d")


def window(w, s, z, width, h, lit):
    """Surface-mounted sash for the plain sides."""
    w.panel(s, z, width, h, ROOM if lit else PANE, .07)
    if w.model.detail:
        w.panel(s, z-.09, width+.18, h+.18, TEAL, .035)
        w.panel(s, z+.02, .07, h-.04, TEAL, .1)
        w.box(s, z-.22, width+.3, .22, .14, TRIM, .11)


def plaza(m):
    """West end, facing the chapel square."""
    w = m.wall((-44.4, 10.5), (-44.4, 2.5))
    skin(w, BASE, 26.6, [(4, 2.3, [(0, 4.2, True, SHADE), (5.7, 23.9, True, TEAL)])], .6)
    tall(w, 4, 2.3, [(5.7, 9.1), (10.4, 13.9), (15.2, 18.9), (20.2, 23.9)], 3, 2, .6)
    hood(w, 4, 2.3, 23.9)
    doorway(w, 4, 0, 2.3, 4.2, .6)
    for k in (-1, 1):
        finial(w, 4+k*1.75, 5.4, 29.5, .44)
    coping(m, (-44.4, 10.5), (-44.4, 2.5), 26.6, 27.6)
    for a, b in ((0, 2), (6, 8)):
        course(w, a, b, BELT, .28)
        course(w, a, b, BASE, 2.45, .18, PLINTH)
    # The broad mass under the spire carries two blind lancets.
    v = m.wall((-43.8, 2.5), (-43.8, -3.4))
    skin(v, BASE, 25, [(s, 1.05, [(6, 24.6, True, SHADE)]) for s in (2.05, 3.85)], .3)
    course(v, 0, v.length, BELT, .28)
    course(v, 0, v.length, BASE, 2.45, .18, PLINTH)
    m.box(-42.35, -.45, 25, 2.9, 5.9, 3.6, STONE, bottom=False)
    m.box(-43.6, -.45, 28.6, .4, 4, .6, STONE, top=TRIM, bottom=False)
    for a, b in (((-44.4, 2.5), (-43.8, 2.5)), ((-43.8, -3.4), (-40.9, -3.4))):
        m.quad((*a, BASE), (*b, BASE), (*b, 26.6), (*a, 26.6), STONE)
    # A single stack of windows, with a blank corner toward the avenue.
    u = m.wall((-40.9, -3.4), (-40.9, -11.5))
    rows = [(5.9, 8.2), (10, 12.3), (14.1, 16.4), (18.2, 20.5), (22.2, 24.4)]
    skin(u, BASE, 25, [(3.1, 1.4, [(a, b, False, TEAL) for a, b in rows])], .35)
    for f, (a, b) in enumerate(rows):
        sash(u, 3.1, a, 1.4, b, f == 2, .35)
    course(u, 0, u.length, BELT, .28)
    course(u, 0, u.length, BASE, 2.45, .18, PLINTH)
    coping(m, (-40.9, -3.4), (-40.9, -11.08), 25, 27)


def spire(m):
    x, y = -38.05, -.35
    m.box(x, y, 25, 5.7, 5.7, 9.4, STONE, bottom=False)
    m.box(x, y, 34.4, 5.95, 5.95, .28, TRIM)
    phase = pi/8
    r = 2.72
    m.column(x, y, 34.68, r, 5.1, STONE, 8, phase=phase, cap=False)
    m.column(x, y, 39.66, r+.16, .22, TRIM, 8, phase=phase)
    face = r*cos(pi/8)
    for k in range(4):
        a = k*tau/4
        c, s = cos(a), sin(a)
        # Pierced lancet on each main face, kept unlit.
        half = r*sin(pi/8)
        w = m.wall((x+face*c+half*s, y+face*s-half*c), (x+face*c-half*s, y+face*s+half*c))
        mid = w.length/2
        edge = head(m, mid, 1.15, 39.2, True)
        w.panel(mid, 35.3, 1.15, edge[0][1]-35.3, "5f594f", .04)
        for (p, q), (g, t) in zip(edge, edge[1:]):
            m.tri(w.pt(mid, edge[0][1], .04), w.pt(g, t, .04), w.pt(p, q, .04), "5f594f")
        if m.detail:
            w.panel(mid, 35.3, .13, 3.6, TRIM, .08)
            for i in range(5):
                z = 35.75+i*.68
                for d in (-.29, .29):
                    m.quad(w.pt(mid+d-.2, z, .07), w.pt(mid+d, z-.2, .07),
                           w.pt(mid+d+.2, z, .07), w.pt(mid+d, z+.2, .07), SHADE)
            b = m.wall(*[(x+2.85*(c*i-s*j), y+2.85*(s*i+c*j)) for i, j in ((1, -1), (1, 1))])
            for i in (-1, 0, 1):
                q, z = b.length/2+i*1.3, 33.4
                m.quad(b.pt(q-.24, z, .04), b.pt(q, z-.3, .04), b.pt(q+.24, z, .04), b.pt(q, z+.3, .04), SHADE)
            b.panel(b.length/2, 30.2, .8, 2.1, "5f594f", .04)
        # Stepped buttress and pinnacle on the diagonal.
        a += tau/8
        u, v = x+2.95*cos(a), y+2.95*sin(a)
        m.box(u, v, 34.68, 1.05, 1.05, 2.5, STONE, a, bottom=False)
        m.column(u, v, 37.18, .74, 1.75, TRIM, 4, 0, phase=a+pi/4)
    # The stone courses step in lightly up the pyramid.
    n = 9 if m.detail else 1
    for i in range(n):
        low, high = 2.82*(1-i/n), 2.82*(1-(i+1)/n)
        z = 39.88+6.42*i/n
        m.column(x, y, z, low+(.05 if m.detail else 0), 6.42/n, STONE if i % 2 else TRIM, 8,
                 high, cap=False, phase=phase)


def rear(m):
    # Arrangement estimated. No clear photograph of this side was found.
    w = m.wall((32.4, 10.5), (-44.4, 10.5))
    m.quad(w.pt(0, BASE), w.pt(w.length, BASE), w.pt(w.length, 26.6), w.pt(0, 26.6), STONE)
    for i in range(20):
        s = 4.1+i*3.62
        for f, (z, h) in enumerate(((1.7, 2.4), (6.3, 2.6), (11, 2.6), (15.8, 2.6), (20.9, 2.8))):
            window(w, s, z, 1.7, h, occupied(f, i, 1))
    course(w, 0, w.length, BELT, .28)
    coping(m, (32.4, 10.5), (-44.4, 10.5), 26.6, 27.6)
    v = m.wall((42.4, 10.8), (32.4, 10.8))
    m.quad(v.pt(0, BASE), v.pt(v.length, BASE), v.pt(v.length, 29.9), v.pt(0, 29.9), STONE)
    for i in range(2):
        for f, z in enumerate((6.3, 11, 15.8, 20.9)):
            window(v, 3+i*4, z, 1.5, 2.6, occupied(f+1, i+21, 1))


def roofs(m):
    m.cap([(-40.9, -11.5), (32.4, -11.5), (32.4, -7.6), (-5.4, -7.6), (-5.4, -3.1), (-40.9, -3.1)], 25, GRAVEL)
    if m.detail:
        # The taller screen sits a little ahead of the roof edge.
        m.quad((18.3, -11.9, 25), (32.4, -11.9, 25), (32.4, -11.5, 25), (18.3, -11.5, 25), GRAVEL)
    m.quad((-40.9, -3.1, 25), (-5.4, -3.1, 25), (-5.4, -3.1, 26.6), (-40.9, -3.1, 26.6), SHADE)
    m.quad((-5.4, -3.1, 25), (-5.4, -7.6, 25), (-5.4, -7.6, 26.6), (-5.4, -3.1, 26.6), SHADE)
    m.quad((-5.4, -7.6, 25), (32.4, -7.6, 25), (32.4, -7.6, 26.6), (-5.4, -7.6, 26.6), SHADE)
    m.cap([(-43.8, 2.5), (-43.8, -3.1), (-5.4, -3.1), (-5.4, -7.6), (4.6, -7.6), (4.6, 10.5),
           (-44.4, 10.5), (-44.4, 2.5)], 26.6, GRAVEL)
    m.cap(rectangle(18.5, 1.45, 27.8, 18.1), 26.6, DARK)
    # Observatory deck and three domes.
    m.box(10.65, -.55, 26.6, 12.1, 9.1, 2.6, WHITE, bottom=False)
    for x, y, r, z, top in ((4.9, -.4, 2.6, 30.1, 32.5), (16.6, -.4, 1.75, 30.0, 31.7), (25.4, -4.4, 1.2, 27.7, 28.9)):
        m.column(x, y, 26.6, r, z-26.6, WHITE, 20 if m.detail else 10, cap=False)
        m.dome(x, y, z, r, top-z, metal(WHITE), 20 if m.detail else 10, 5 if m.detail else 3)
        if m.detail:
            m.column(x, y, z-.1, r+.08, .16, STEEL, 20)
            # Closed shutter, following the curve.
            arc = [pi*(.08+.42*i/5) for i in range(6)]
            for p, q in zip(arc, arc[1:]):
                pts = [(x+j*r*.17, y-(r+.05)*cos(t), z+(top-z+.05)*sin(t)) for t, j in ((p, -1), (p, 1), (q, 1), (q, -1))]
                m.quad(*pts, "c3cacc")
    # Mechanical enclosures from the survey. Colours follow the overhead view.
    m.box(-19.25, -8.1, 25, 5.9, 3.8, 2.7, DARK, bottom=False)
    m.box(-38.3, -6.9, 25, 3, 4, .8, metal("7fae98"), bottom=False)
    m.box(34.75, 5.5, 29.9, 1.9, 8.8, 1.3, metal("a9bdb4"), bottom=False)
    if not m.detail:
        return
    m.box(35.3, -1.2, 29.9, 1.8, 2.4, 1.5, STEEL, bottom=False)
    m.box(9.05, -6.3, 26.6, 3.7, 2.4, 2.1, WHITE, bottom=False)
    for x, y, w, d, z, h in ((-13.8, -8, 3.2, 1.1, 25, 1.4), (2.15, -9.2, 2.3, 1.6, 25, 1.8),
                             (-31, -7.8, 1, 1.9, 25, 1), (-34.9, 7.8, 1, .9, 26.6, 1.1),
                             (-24.5, 6, 2.6, 1.6, 26.6, 1.1), (1.8, 4.6, 1.5, 2.8, 26.6, 1.2)):
        m.box(x, y, z, w, d, h, STEEL, bottom=False)
        m.box(x, y, z+h, w*.7, d*.7, .1, DARK, bottom=False)
    # Service dish.
    m.column(-13.9, -5.7, 25, .1, 1, STEEL, 6)
    m.column(-13.9, -5.7, 26, .25, .3, WHITE, 14, 1.05)


def build(m):
    avenue(m)
    pavilion(m)
    plaza(m)
    spire(m)
    rear(m)
    roofs(m)
