"""A striped office block between two banded drums, with three planted-back tiers."""
from math import atan2, cos, hypot, pi, sin, tau
from art import circle, edges, glass, metal, rectangle, warm, washed, window

PLACE = dict(name="130 Livingston Street", at=[-73.9887397, 40.6903921], angle=-23.2,
             group="tower", detail=84, view=[2, -1, 23, 17.95, 58, -50],
             anchor=[2, -1, 54.5], replace=[[0, 0, 9, 9]])

COAL, PALE, INK = "66656a", "c3bdb5", "34363c"
LIP, DECK, STEEL = "8f8c8a", "cfcac0", metal("b6bcbf")
PANES = [glass("6b8ba0"), glass("587689"), glass("86a0ae"), glass("4b6577")]
BASE, FLOOR = 8.1, 3.8

# Unit outward normal and distance for the five straight faces. Metres from
# airborne laser profiles, in a frame aligned with the Schermerhorn front.
N = (.0734, .9973)
W = (-.7325, .6808)
FACES = [((0, -1), 23.4), ((1, 0), 43.5), (N, 24.19), (W, 30.05), ((-1, 0), 42.1)]
DRUMS = [(-42.2, -14.1, 7.05), (35.8, 13.3, 6.6)]
# Set back from the face below, roof slab, parapet
TIERS = [(0, 34.7, 35.4), (2.1, 38.3, 39.0), (4.1, 42.0, 42.6), (6.5, 45.8, 46.4)]


def meet(p, q):
    (a, b), d = p
    (u, v), e = q
    k = a*v-b*u
    return ((d*v-b*e)/k, (a*e-d*u)/k)


def bend(before, corner, after, r, n):
    """Tangent arc joining two straight faces around a corner."""
    def unit(p):
        x, y = p[0]-corner[0], p[1]-corner[1]
        k = hypot(x, y)
        return x/k, y/k
    a, b = unit(before), unit(after)
    dot = a[0]*b[0]+a[1]*b[1]
    half = ((1-dot)/2)**.5
    cut = r*((1+dot)/2)**.5/half
    k = hypot(a[0]+b[0], a[1]+b[1])
    centre = [corner[i]+(a[i]+b[i])/k*r/half for i in (0, 1)]
    p, q = [[corner[i]+u[i]*cut for i in (0, 1)] for u in (a, b)]
    s = atan2(p[1]-centre[1], p[0]-centre[0])
    t = (atan2(q[1]-centre[1], q[0]-centre[0])-s) % tau
    return [(centre[0]+r*cos(s+t*i/n), centre[1]+r*sin(s+t*i/n)) for i in range(n+1)]


def plan(inset, radius):
    """Counterclockwise outline whose open ends stop inside the two drums."""
    s, e, n, w, _ = [(v, d-inset) for v, d in FACES]
    se, north = meet(s, e), meet(n, w)
    (ax, ay, _), (bx, by, _) = DRUMS
    left = (-42.1, s[1]*-1)
    right = (e[1], 7.6)
    top = (35.9, (n[1]-N[0]*35.9)/N[1])
    end = (-47.6, (w[1]-W[0]*-47.6)/W[1])
    if inset > 2.2:
        end = (-41.5, (w[1]-W[0]*-41.5)/W[1])
    if radius:
        a = bend(left, se, right, radius, 6)
        b = bend(top, north, end, radius*.72, 4)
    else:
        # Lower blocks stop short, exposing a rounded corner from the ground up.
        a = [(34.3, s[1]*-1), (34.3, -17), (39.6, -17), (39.6, -11.4), (e[1], -11.4)]
        def on(face, x, y, back):
            (u, v), d = face
            k = u*x+v*y-d+back
            return x-k*u, y-k*v
        nx, ny = north
        p, q = (nx+4.2, ny), (nx-3.1, ny-3.1*.93)
        b = [on(n, *p, 0), on(n, *p, 3.6), on(w, *q, 3.6), on(w, *q, 0)]
    return [left]+a+[right, (bx, by), top]+b+[end, (ax, ay)]


def inside(ring, x, y):
    hit = False
    for (a, b), (c, d) in edges(ring):
        if (b > y) != (d > y) and x < (c-a)*(y-b)/(d-b)+a:
            hit = not hit
    return hit


def pane(a, b, c):
    """A sparse, fixed pattern of occupied offices and reflections."""
    k = (a*37+b*61+c*17+a*b*7+b*c*3) % 41
    if k in (4, 11, 19, 30):
        return warm("76777a")
    if k in (8, 26):
        return window("7d878c")
    return PANES[k % 4]


def exposed(w):
    """The stretch of a straight wall that is not buried in a drum."""
    s = [w.length*i/80 for i in range(81)]
    s = [t for t in s if all(hypot(w.xy(t)[0]-x, w.xy(t)[1]-y) > r-.15 for x, y, r in DRUMS)]
    return (s[0], s[-1]) if s else (0, 0)


def lip(w, a, b, z, top, body, thick=.32):
    """Outer, upper and inner faces of a roof parapet."""
    w.panel((a+b)/2, z, b-a, top-z, body, 0)
    p, q, u, v = w.pt(a, z, -thick), w.pt(b, z, -thick), w.pt(b, top, -thick), w.pt(a, top, -thick)
    w.model.quad(w.pt(a, top), w.pt(b, top), u, v, LIP)
    if w.model.detail:
        w.model.quad(q, p, v, u, body)


def ribbon(m, w, z, tone):
    w.panel(w.length/2, z+1.12, w.length, 1.76, tone, .05)
    if m.detail:
        w.panel(.05, z+1.12, .1, 1.76, STEEL, .09)


def striped(m, w, z, h, floor, face):
    """Pale brick courses run behind punched, two-light office windows."""
    start, stop = exposed(w)
    for j in range(4):
        w.panel((start+stop)/2, z+(j+.3)*h/4, stop-start, .41, PALE, .045)
    n = max(1, round((w.length-1.2)/4.45))
    step = (w.length-1.2)/n
    for j in range(n):
        x = .6+(j+.5)*step
        if not start+1.2 < x < stop-1.2:
            continue
        if m.detail:
            w.panel(x, z+1.02, 3.0, 1.92, INK, .09)
        w.panel(x, z+1.12, 2.8, 1.72, pane(floor, j, face), .13)
        if m.detail:
            w.panel(x+.35, z+1.12, .08, 1.72, STEEL, .165)


def shell(m, ring, z, slab, top, body=COAL):
    """Brick wall, narrow parapet and pale terrace, each with one owner."""
    m.prism(ring, z, slab, body, DECK)
    for w in m.walls(ring):
        a, b = exposed(w)
        if b-a > .1:
            lip(w, a, b, slab, top, body)


def drum(m, x, y, r, index, tiers):
    ring = circle(x, y, r, 28)
    m.prism(ring, -2.6, 45.8, COAL, DECK)
    sides = m.walls(ring)
    for w in sides:
        if not inside(tiers[3], *w.xy(w.length/2)):
            lip(w, 0, w.length, 45.8, 46.4, COAL)
    for f in range(10):
        z = BASE+f*FLOOR
        cover = tiers[0] if f < 7 else tiers[f-6]
        for j, w in enumerate(sides):
            if not inside(cover, *w.xy(w.length/2, .1)):
                # Offices span two facets, so lights do not flicker by facet.
                ribbon(m, w, z-(f > 7)*.12, pane(f+2, j//2, index+7))
    for j, w in enumerate(sides):
        if not inside(tiers[0], *w.xy(w.length/2, .1)):
            w.panel(w.length/2, .3, w.length-.25, 6.3,
                    warm("7e7568") if j % 7 == 3 else glass("40545f"), .05)


def street(m, ring):
    """Double-height glazing set behind a line of black columns."""
    inner = plan(1.7, 0)
    m.prism(inner, -2.6, BASE, INK, cap=False)
    m.cap(ring[::-1], BASE, INK)
    for i, (w, v) in enumerate(zip(m.walls(ring), m.walls(inner))):
        if w.length < 12 or i in (6, 7, 13, 14):
            continue
        n = round(v.length/5.9)
        for j in range(n):
            x = (j+.5)*v.length/n
            tone = warm("958571") if (j*3+i) % 7 == 2 else glass("4c626d")
            v.panel(x, .25, v.length/n-.6, 6.6, tone, .05)
            if m.detail:
                v.panel(x, 3.7, v.length/n-.6, .22, INK, .09)
                v.panel(x, .25, .12, 6.6, STEEL, .11)
        n = round(w.length/5.9)
        for j in range(n+1):
            x, y = w.xy(.6+j*(w.length-1.2)/n, -.62)
            m.column(x, y, -2.6, .48, BASE+2.6, INK, 10 if m.detail else 4, cap=False)
        w.panel(w.length/2, BASE, w.length, .4, INK, .08)


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .22, "4a5055", 10)
    m.column(x, y, z+.22, r*.33, .07, STEEL, 6)


def roof(m):
    z = 45.8
    n, w = (N, FACES[2][1]-11.9), (W, FACES[3][1]-12)
    a, b = meet(((0, -1), 11.7), w), meet(n, w)
    west = (-20.8, (w[1]-W[0]*-20.8)/W[1])
    house = [(-20.8, -11.7), (18.9, -11.7), (18.9, (n[1]-N[0]*18.9)/N[1]), b, west]
    m.prism(house, z, 50.4, washed("77767a"), "686562")
    for v in m.walls(house):
        v.box(v.length/2, 50.4, v.length, .3, .55, "a2a2a3", -.15)
    upper = [(-8, -9), (13.6, -9), (13.6, 1.2), (8.4, 1.2), (8.4, 8.7), (-8, 8.7)]
    m.prism(upper, 50.4, 52.1, "858385", "71685f")
    for x, y, u, v in [(-16.4, 1.3, 2.4, 2.8), (-12.7, 1.7, 2.4, 2.8),
                       (-16.2, -3.6, 2.2, 2.6), (-12.8, -3.4, 2.3, 2.5),
                       (-6.2, 10.7, 3, 2), (-1.6, 10.6, 3, 2)]:
        m.box(x, y, 50.4, u, v, 1.8 if y < 5 else 1.5, "c1c5c2", bottom=False)
        if m.detail:
            fan(m, x, y, 52.2 if y < 5 else 51.9, .72)
    # Tan roof tank on its low stand, just west of the plant room.
    m.column(-26, -7.2, z, 3.1, 4.4, "8c7b64", 20)
    m.column(-26, -7.2, 50.2, 3.2, .45, "d2ae73", 20, upper=.35)
    # Two cooling plants behind a slim perimeter screen.
    for y in (-4.6, 4.7):
        m.box(26.4, y, z, 8.6, 8.2, 6.1, "8e9698", top="d0d4d1", bottom=False)
        for j in range(4):
            for k in range(2):
                fan(m, 23.3+j*2.07, y-1.8+k*3.6, z+6.1, .86) if m.detail else None
        if m.detail:
            for v in m.walls(rectangle(26.4, y, 8.6, 8.2)):
                for j in range(5):
                    v.panel(v.length/2, z+.8+j, v.length-.3, .24, "555f64", .05)
    m.box(31.5, 0, z, .3, 21, 4.8, "83898b", bottom=False)
    m.box(25.4, -10.9, z, 12.4, .3, 4.8, "83898b", bottom=False)
    # Low condenser lines follow the two plaza-side parapets.
    for face, first, last in ((N, -9, 28), (W, -3, 25)):
        d = (FACES[2] if face is N else FACES[3])[1]-9.1
        t = (face[1], -face[0])
        turn = atan2(t[1], t[0])
        count = 9 if face is N else 7
        for j in range(count):
            s = first+(j+.5)*(last-first)/count
            if face is W:
                s = -s+1
            x, y = face[0]*d+t[0]*s, face[1]*d+t[1]*s
            m.box(x, y, z, 3.1, 1.45, 1.2, "565d62", turn, "747b7e", bottom=False)
            if m.detail:
                for q in (-.8, .8):
                    fan(m, x+q*t[0], y+q*t[1], z+1.2, .5)


def build(m):
    tiers = [plan(inset, r) for (inset, _, _), r in zip(TIERS, (0, 6, 5, 4))]
    street(m, tiers[0])
    for k, (ring, (_, slab, top)) in enumerate(zip(tiers, TIERS)):
        z = (BASE, -2.6, 38.3, 42.0)[k]
        shell(m, ring, z, slab, top)
        for i, w in enumerate(m.walls(ring)):
            x, y = w.xy(w.length/2, .2)
            if any(hypot(x-a, y-b) < r*.92 for a, b, r in DRUMS):
                continue
            curved = k and w.length < 3
            for f in range(8 if k == 1 else 7 if k == 0 else 1):
                level = BASE+f*FLOOR if k < 2 else z
                if k == 1 and f < 7 and (not curved or inside(tiers[0], x, y)):
                    continue
                if curved:
                    ribbon(m, w, level, pane(f+k, i//2, 5))
                elif w.length > 4.5:
                    striped(m, w, level, FLOOR if level < 34 else 3.6, f+k*7, i)
                else:
                    for j in range(4):
                        w.panel(w.length/2, level+(j+.3)*.95, w.length, .41, PALE, .045)
    for i, (x, y, r) in enumerate(DRUMS):
        drum(m, x, y, r, i, tiers)
    roof(m)
