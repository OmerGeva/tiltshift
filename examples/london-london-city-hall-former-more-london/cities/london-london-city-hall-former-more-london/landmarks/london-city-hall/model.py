"""Former City Hall, 110 The Queen's Walk, London, as it stood from 2002 to 2021."""
from math import cos, sin, tau
from art import circle, glass, metal, pavers, warm

# Local +Y faces the river. Each floor is a circle. The stack leans to the south.
FLOORS = [(4.2, 22.9, 2.9), (8.2, 24.0, 2.8), (12.2, 24.4, 2.0), (16.2, 24.3, .8),
          (20.2, 23.6, -.8), (24.2, 22.5, -2.7), (28.2, 21.0, -4.9),
          (32.2, 19.3, -7.2), (36.2, 17.4, -9.5), (40.2, 15.5, -11.4)]
BAYS = 72
LENS = (6, 7, 7, 6, 6, 4, 3, 3, 4)  # half width of the atrium glass, in bays
ROOF = (-11.7, 15.1, 42.9, 45.0)    # centre, radius, eaves, crown


def outline(grow=0, n=36):
    """Plan envelope of all the floors, wound counterclockwise."""
    ring = []
    for i in range(n):
        a = tau*i/n
        _, r, y = max(FLOORS, key=lambda f: f[1]+f[2]*sin(a))
        ring.append((round((r+grow)*cos(a), 2), round(y+(r+grow)*sin(a), 2)))
    return ring


PLACE = dict(name="London City Hall (former)", at=[-0.0786508, 51.5048102],
             group="attraction", angle=-8, view=[0, -2, 19, 17.95, 58, 232],
             detail=52, replace=[outline()],
             lot=dict(ground=outline(1.2), surface="plaza"))

GLASS = glass("5b7278")
SHADE = glass("a3b2b1")
ATRIUM = glass("46657a")
DARK = glass("2f3d43")
LIP = metal("d3d8d6")
MULLION = metal("b9c1c0")
LATTICE = metal("8fa3ae")
SOFFIT = metal("7c8584")
STONE = metal("cfccc3")
SOLAR = (glass("323b49"), glass("3b4554"))
SKYLIGHT = glass("9cc0c4")
PAVING = pavers("8b9196")
ROOM = warm("8f958c")


def ring_at(k, t, grow=0.):
    """Height, radius and centre part way up floor k."""
    a, b = FLOORS[k], FLOORS[k+1]
    z, r, y = (p+(q-p)*t for p, q in zip(a, b))
    return z, r+grow, y


def spot(level, bay):
    """Point at a bay line. Bay 0 is the middle of the river front."""
    z, r, y = level
    a = tau*(.25+bay/BAYS)
    return r*cos(a), y+r*sin(a), z


def chord(level, bay, step):
    """Point on a facet that spans several bays."""
    lo = bay//step*step
    t = (bay-lo)/step
    p, q = spot(level, lo), spot(level, lo+step)
    return tuple(u+(v-u)*t for u, v in zip(p, q))


def strip(m, low, high, i, j, tint):
    m.quad(spot(low, i), spot(low, j), spot(high, j), spot(high, i), tint)


def spans(start, end, step):
    """Whole facets, with a short one at the edge of the atrium."""
    i = start
    while i < end:
        j = min(end, (i//step+1)*step)
        yield i, j
        i = j


def occupied(k, room):
    return (room*room*3+room*11+k*k*7+k*room*5) % 23 < 4


def offices(m, k):
    step = 1 if m.detail else 2
    half = LENS[k]
    lip = .24 if m.detail else .1
    low = ring_at(k, 0, lip)
    rows = [(low, ring_at(k, .1, lip*.9), LIP),
            (ring_at(k, .1, lip*.9), ring_at(k, .45, lip*.55), SHADE),
            (ring_at(k, .45, lip*.55), ring_at(k, 1), GLASS)]
    if not m.detail:
        rows = [(low, ring_at(k, .45, lip*.55), SHADE), rows[2]]
    for i, j in spans(half, BAYS-half, step):
        for a, b, tint in rows:
            strip(m, a, b, i, j, tint)
        if m.detail:
            strip(m, ring_at(k, 0, -.5), low, i, j, SOFFIT)
    if m.detail:
        a, b = ring_at(k, .1, lip*.9+.05), ring_at(k, 1, .05)
        for i in range(half, BAYS-half+1):
            m.wire(spot(a, i), spot(b, i), .075, MULLION)
    # Offices are lit in pairs of bays, the same ones at either distance.
    a, b = ring_at(k, .5, lip*.5+.07), ring_at(k, .93, .1)
    for room in range((half+1)//2, (BAYS-half)//2):
        if occupied(k, room):
            i, j = room*2+.12, room*2+1.88
            m.quad(chord(a, i, step), chord(a, j, step), chord(b, j, step), chord(b, i, step), ROOM)


def atrium(m, k):
    """Smooth, stepped sheet of triangulated glass above the river."""
    half = LENS[k]
    low, high = ring_at(k, 0), ring_at(k, 1)
    for i, j in spans(-half, half, 1 if m.detail else 2):
        strip(m, low, high, i, j, ATRIUM)
    a, b = ring_at(k, 0, .07), ring_at(k, 1, .07)
    if m.detail:
        for i in range(-half, half):
            ends = (a, b) if (i+k) % 2 else (b, a)
            m.wire(spot(ends[0], i), spot(ends[1], i+1), .08, LATTICE)
        for i in range(-half, half, 2):
            m.wire(spot(a, i), spot(a, i+2), .07, LATTICE)
        for i in (-half, half):
            m.beam(spot(a, i), spot(b, i), .16, LIP, 4)
    # A few glimpses of the lit ramp inside.
    lo, hi = ring_at(k, .3, .1), ring_at(k, .62, .1)
    for i in range(-half+1, half-1):
        if (i*i+k*5+i*3) % 11 == 0:
            strip(m, lo, hi, i+.15, i+.85, ROOM)


def base(m):
    m.cap(outline(.9), .06, PAVING)
    n = 36 if m.detail else 24
    m.column(0, 2.4, .06, 20.2, 4.2, DARK, n, cap=False)
    # Underside of the first floor.
    z, r, y = FLOORS[0]
    m.cap(circle(0, y, r+.1, n, tau/4)[::-1], z, SOFFIT)
    for i in range(n):
        if (i*7+i*i) % 9 == 0:
            a, b = tau*(i+.1)/n, tau*(i+.9)/n
            p = [(20.3*cos(t), 2.4+20.3*sin(t)) for t in (a, b)]
            m.quad((*p[0], .7), (*p[1], .7), (*p[1], 3.5), (*p[0], 3.5), ROOM)
    for i in range(18 if m.detail else 9):
        a = tau*i/(18 if m.detail else 9)
        m.beam((20.9*cos(a), 2.5+20.9*sin(a), .06), (22.2*cos(a), 2.9+22.2*sin(a), 4.2),
               .3, LIP, 6 if m.detail else 3)
    for a in (.05, .2, .32, .45, .7, .85):
        m.light(21.5*cos(tau*a), 2.6+21.5*sin(tau*a), 2.6, 5.5, "ffd6a0")


def roof(m):
    y, radius, eaves, crown = ROOF
    n = BAYS if m.detail else 36

    def height(r):
        return eaves+(crown-.12-eaves)*(1-(r/radius)**2)

    def at(r, a, up=0.):
        a = tau*(.25+a)
        return r*cos(a), y+r*sin(a), height(r)+up

    # Recessed gallery and terrace beneath a skirt of angled solar panels.
    z, r, c = FLOORS[-1]
    m.cap(circle(0, c, r, n, tau/4), z, STONE)
    m.column(0, y, z, 13.7, eaves-z, DARK, n, cap=False, phase=tau/4)
    for i in range(n):
        a, b = i/n, (i+1)/n
        def skirt(t, r, z):
            t = tau*(.25+t)
            return r*cos(t), y+r*sin(t), z
        front = min(i, n-1-i) < n*4/BAYS
        m.quad(skirt(a, 15.55, 41.75), skirt(b, 15.55, 41.75), skirt(b, radius, eaves), skirt(a, radius, eaves),
               ATRIUM if front else SOLAR[i % 2])
        m.quad(skirt(a, 13.7, 42.3), skirt(b, 13.7, 42.3), skirt(b, 15.55, 41.75), skirt(a, 15.55, 41.75), SOFFIT)
    steps = (radius, 10.4, 5.6)
    for hi, lo in zip(steps, steps[1:]):
        for i in range(n):
            a, b = i/n, (i+1)/n
            m.quad(at(hi, a), at(hi, b), at(lo, b), at(lo, a), STONE)
    for i in range(0, n, 2):
        m.tri(at(5.6, i/n), at(5.6, (i+1)/n), at(0, 0), STONE)
        m.tri(at(5.6, (i+1)/n), at(5.6, (i+2)/n), at(0, 0), STONE)
    # Concentric solar rings, open towards the river and around the middle.
    rows = 7 if m.detail else 3
    width = (14.0-3.6)/rows
    for j in range(rows):
        lo = 3.6+j*width
        hi = lo+width-.16
        count = max(16, round(tau*hi/2.4/4)*4) if m.detail else 24
        for i in range(count):
            a, b = i/count, (i+1)/count
            middle = min((a+b)/2, 1-(a+b)/2)
            if middle < .06+.5/(lo+1):
                continue
            m.quad(at(hi, a, .14), at(hi, b, .14), at(lo, b, .14), at(lo, a, .14), SOLAR[(i+j) % 2 if m.detail else 0])
    # Central glass lantern and the triangular skylights in the open strip.
    tip = (0, y, crown)
    lantern = [at(1.9, i/6, .02) for i in range(6)]
    for p, q in zip(lantern, lantern[1:]+lantern[:1]):
        m.tri(p, q, tip, SKYLIGHT)
    for r, a in ((12.6, .03), (12.6, -.03), (9.6, .0), (6.6, .035), (5.2, -.04)):
        p, q, s = at(r+.9, a+.012, .16), at(r-.9, a+.02, .16), at(r-.5, a-.03, .16)
        m.tri(p, q, s, SKYLIGHT)


def build(m):
    base(m)
    for k in range(9):
        offices(m, k)
        atrium(m, k)
    roof(m)
