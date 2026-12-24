"""Highmark Stadium, the 2026 bowl west of Abbott Road · Orchard Park, New York."""
from math import cos, pi, sin
from art import (
    along, brick, display, glass, lit, metal, pavers, rectangle, seats,
    turf, warm, window,
)

PLACE = dict(
    name='Highmark Stadium',
    at=[-78.7920528, 42.7730278],
    angle=12,
    group='stadium',
    order=10,
    detail=150,
    replace=[],
    clear=[[0, 0, 226, 272]],
    view=[0, 4, 12, 16.85, 57, 205],
    anchor=[0, 0, 37],
)

# Published extents: 730 x 880 ft in plan, 116 ft above grade at the highest point.
A, B, TOP = 730*.3048/2, 880*.3048/2, 116*.3048
N = 72
FIELD = 1.4
OVAL = 2.65                    # roundness of the outer walls and canopy
NORTH = range(16, 20)          # facade bays of the main opening, centred on +Y
silver, pale = metal("a4abb0"), metal("b9bfc3")
fascia, dark, black = metal("8796a8"), metal("30353a"), metal("1f2327")
concrete, deck = "a9abaa", "8b8f91"


def spot(a, b, n, i):
    """Point i of N on a rounded rectangle. All rings share the same radial lines."""
    t = 2*pi*i/N
    c, s = cos(t), sin(t)
    r = (abs(c/a)**n+abs(s/b)**n)**(-1/n)
    return r*c, r*s


def ring(a, b, n=OVAL):
    return [spot(a, b, n, i) for i in range(N)]


def side(i):
    """1 along the sidelines, 0 behind each end zone."""
    return .5+.5*cos(4*pi*i/N)


def rim(i):
    """Outer edge of the canopy. It dips toward the end zones."""
    return TOP-1.5-7.4*(1-side(i))


def sag(z, i):
    """Upper decks follow the dip of the canopy."""
    return z-max(0, z-13)/21*6.6*(1-side(i))


def band(m, low, high, tint, step, skip=()):
    """Join two rings of XYZ points, facing away from the field."""
    for i in range(0, N, step):
        if i in skip:
            continue
        j = (i+step) % N
        m.quad(low[i], low[j], high[j], high[i], tint(i) if callable(tint) else tint)


def lift(plan, z):
    return [(*p, z(i) if callable(z) else z) for i, p in enumerate(plan)]


def tier(m, near, far, z, h, color, rows, step, aisle=2):
    """A continuous raked deck, stepped close up, with light radial aisles."""
    def at(i, t, up=0):
        return (*along(near[i], far[i], t), sag(z+(h-z)*t, i)+up)
    for k in range(rows if m.detail else 1):
        n = rows if m.detail else 1
        s, t = k/n, (k+1)/n
        for i in range(0, N, step):
            j = (i+step) % N
            tint = seats(color(i, k))
            a, b, c, d = at(i, s), at(j, s), at(j, t), at(i, t)
            if m.detail:
                e, f = (*a[:2], d[2]), (*b[:2], c[2])
                m.quad(b, a, e, f, tint)
                a, b = e, f
            m.quad(b, a, d, c, tint)
    if m.detail:
        up = (h-z)/rows+.07
        for i in range(0, N, aisle):
            p, q = at(i, 0, up), at(i, 1, up)
            dx, dy = q[0]-p[0], q[1]-p[1]
            w = .5/(dx*dx+dy*dy)**.5
            u, v = -dy*w, dx*w
            m.quad((p[0]+u, p[1]+v, p[2]), (p[0]-u, p[1]-v, p[2]),
                   (q[0]-u, q[1]-v, q[2]), (q[0]+u, q[1]+v, q[2]), "b9bbb8")


def gridiron(m):
    """American football markings without lettering or team artwork."""
    white = "eef2e8"
    z = FIELD
    m.cap(ring(32, 63, 7)[::1 if m.detail else 2], z-.12, turf("5b8a4b"))
    n = 12
    for k in range(n):
        m.cap(rectangle(0, (k-5.5)*9.144, 48.77, 9.144), z, turf("5c9a4c" if k % 2 else "69a857"))
    for s in (-1, 1):
        m.cap(rectangle(s*24.9, 0, .7, 111.2), z+.05, white)
        m.cap(rectangle(0, s*55.2, 50.5, .7), z+.05, white)
        m.cap(rectangle(0, s*45.72, 48.77, .3), z+.05, white)
        # Goal posts stand behind each end line.
        y = s*54.9
        gold = metal("e2c14c")
        m.wire((0, y+s*1.6, z), (0, y+s*1.6, z+2.6), .16, gold)
        m.wire((0, y+s*1.6, z+2.6), (0, y, z+3.05), .13, gold)
        m.wire((-2.82, y, z+3.05), (2.82, y, z+3.05), .1, gold)
        for x in (-2.82, 2.82):
            m.wire((x, y, z+3.05), (x, y, z+13.7), .08, gold)
    for k in range(-4, 5):
        if m.detail or k % 2 == 0:
            m.cap(rectangle(0, k*9.144, 48.77, .24), z+.05, white)
    if m.detail:
        for k in range(-9, 10, 2):
            m.cap(rectangle(0, k*4.572, 48.77, .13), z+.05, white)


def bowl(m, step):
    red, navy, blend = "a93b41", "33476f", "7d3a4b"
    wall = ring(33, 64, 7)
    t1 = ring(54, 84, 4.4)
    f2, t2 = ring(52.5, 82.5, 4.4), ring(65, 95, 3.4)
    f3, t3 = ring(62.5, 92.5, 3.4), ring(92, 115, 2.7)
    low = lambda z: (lambda i: sag(z, i))
    # Bands face the field, so their order is reversed.
    def inward(plan, a, b, tint):
        band(m, lift(plan, b), lift(plan, a), tint, step)
    inward(wall, 0, 2.6, "3a4a68")
    tier(m, wall, t1, 2.6, 10.4, lambda i, k: red, 6, step)
    inward(t1, low(10.4), low(13.8), glass("36424e"))
    tier(m, f2, t2, 14, 18.4, lambda i, k: navy, 4, step)
    inward(f2, low(12.9), low(14), pale)
    inward(t2, low(18.4), low(22), glass("36424e"))
    tier(m, f3, t3, 21.6, 31, lambda i, k: navy if k < 2 and m.detail else blend, 6, step)
    inward(f3, low(20.4), low(21.6), pale)
    # Undersides of the two hanging decks.
    band(m, lift(f2, low(12.9)), lift(t1, low(13.2)), deck, step)
    band(m, lift(f3, low(20.4)), lift(t2, low(20.8)), deck, step)
    # A few occupied suites, the same rooms in both versions.
    for i in range(N):
        if i*7 % 11 in (0, 4) and i % 18 not in (8, 9, 10):
            for plan, z in ((t1, 11.1), (t2, 19.2)):
                if (i+(plan is t2)) % 2:
                    continue
                a, b = plan[i], plan[(i+1) % N]
                if step == 2:
                    k = i-i % 2
                    a, b = plan[k], plan[(k+2) % N]
                p, q = along(a, b, .3), along(a, b, .3+.32/step)
                p, q = [(u*.993, v*.993) for u, v in (p, q)]
                m.quad((*q, sag(z, i)), (*p, sag(z, i)), (*p, sag(z, i)+1.6),
                       (*q, sag(z, i)+1.6), warm("a98f69"))
    # Video boards hang over both end zones.
    for s in (-1, 1):
        y = s*82
        m.box(0, y+s*1.1, 13.2, 45, 2, 8.6, black)
        a, b = ((22, y), (-22, y)) if s > 0 else ((-22, y), (22, y))
        m.quad((*b, 13.7), (*a, 13.7), (*a, 21.3), (*b, 21.3), display("3c5c86"))


def canopy(m, step):
    """A heated steel ring with a shallow drainage valley and an open centre."""
    under = lift(ring(A-1.8, B-1.8), lambda i: rim(i)-5)
    belly = lift(ring(A, B), lambda i: rim(i)-3.1)
    nose = lift(ring(A-.7, B-.7), lambda i: rim(i)-.8)
    edge = lift(ring(A-3, B-3), rim)
    valley = lift(ring(A-17, B-17, 2.6), lambda i: rim(i)-.9)
    lip = lift(ring(67, 88, 2.5), lambda i: rim(i)+1.5)
    soffit = [(x, y, z-1.5) for x, y, z in lip]
    band(m, under, belly, fascia, step)
    band(m, belly, nose, fascia, step)
    band(m, nose, edge, pale, step)
    band(m, edge, valley, silver, step)
    band(m, valley, lip, metal("aeb4b8"), step)
    band(m, lip, soffit, dark, step)
    band(m, soffit, under, metal("596168"), step)
    # Field lighting is tucked beneath the inner lip.
    for i in range(0, N, 2):
        if abs(cos(2*pi*i/N)) < .42:
            continue
        (a, b, c), (d, e, f) = soffit[i], soffit[(i+2 if step == 2 else i+1) % N]
        k = .5 if step == 2 else 1
        d, e, f = a+(d-a)*k, b+(e-b)*k, c+(f-c)*k
        m.quad((d*.99, e*.99, f-.75), (a*.99, b*.99, c-.75), (a*.99, b*.99, c+.15),
               (d*.99, e*.99, f+.15), lit("fff4dc"))
        if i % 4 == 0:
            m.light(a*.72, b*.72, 8, 27, "fff0d2")
    if m.detail:
        for i in range(N):
            p, q, r = edge[i], valley[i], lip[i]
            for u, v in ((p, q), (q, r)):
                m.wire((*u[:2], u[2]+.09), (*v[:2], v[2]+.09), .07, "a1a8ad")
            if i % 2 == 0:
                # Low vents and anchors follow the valley.
                m.box(*q[:2], q[2]-.1, 1.3, .8, .8, "959da2", 2*pi*i/N, bottom=False)
                # Propped-cantilever struts behind the last row of seats.
                x, y = spot(91, 114, 2.7, i)
                m.wire((x, y, sag(29, i)), (x*.9, y*.9, rim(i)-1.4), .3, "707980")
    # Slim lightning masts.
    for i in range(3, N, 12):
        x, y, z = valley[i]
        m.wire((x, y, z), (x, y, min(z+3.2, TOP)), .09, "7e878d")


def facade(m, step):
    def lean(t):
        """Walls tip outward from the ground to the canopy."""
        return ring(A-7+5*t, B-7+5*t)
    foot, base, belt = lean(0), lean(.24), lean(.47)
    head = lift(ring(A-1.8, B-1.8), lambda i: rim(i)-5)
    foot, base, belt = lift(foot, -3), lift(base, 7.4), lift(belt, 13.4)
    entry = [i for i in NORTH if i % step == 0]
    tones = [metal(c) for c in ("bfc3c4", "a9aeb0", "c9cccb", "b4b9bb")]
    band(m, foot, base, brick("4a4344"), step, entry)
    band(m, base, belt, dark, step, entry)
    band(m, belt, head, lambda i: tones[(i//step*step) % 4], step, entry)
    # Black blades mark every structural bay from grade to canopy.
    for i in range(0, N, step):
        if i in NORTH and i != NORTH[0]:
            continue
        nx, ny = cos(2*pi*i/N), sin(2*pi*i/N)
        tx, ty, w, out = -ny*.32, nx*.32, 1, .85
        lo, hi = foot[i], head[i]
        def p(q, s, o):
            return q[0]+tx*s+nx*o, q[1]+ty*s+ny*o, q[2]
        m.quad(p(lo, -w, out), p(lo, w, out), p(hi, w, out), p(hi, -w, out), black)
        if m.detail:
            for s in (-1, 1):
                a, b = (0, out) if s < 0 else (out, 0)
                m.quad(p(lo, s, a), p(lo, s, b), p(hi, s, b), p(hi, s, a), black)
    # Glazed doors and lobbies between the brick bays.
    for i in range(N):
        if i in NORTH or i % 3 == 1:
            continue
        k = i//step*step
        r, s = foot[k], foot[(k+step) % N]
        u, v = base[k], base[(k+step) % N]
        def at(t, z):
            t = (i-k+t)/step
            q = (z+3)/10.4
            x, y = along(along(r[:2], s[:2], t), along(u[:2], v[:2], t), q)
            return x*1.0022, y*1.0022, z
        ground = 2.1*max(0, sin(2*pi*i/N))
        on = i*5 % 13 in (2, 7)
        if m.detail or on:
            m.quad(at(.2, ground), at(.8, ground), at(.8, 5.6), at(.2, 5.6),
                   window("56636b") if on else glass("354650"))
    # The north opening: glass lobby, terrace and open upper concourse.
    a, b = NORTH[0], NORTH[-1]+1
    y0 = foot[18][1]-5.5
    left, right = head[b], head[a]
    x0, x1 = left[0], right[0]
    roof = min(left[2], right[2])
    m.quad((x1, y0, 9.2), (x0, y0, 9.2), (x0, y0, roof), (x1, y0, roof), glass("28323a"))
    front = head[18][1]-1.2
    depth = front-y0
    # The lobby glass stands near the street, below the deeper terrace.
    lobby = front-3.2
    m.quad((x1, lobby, -1), (x0, lobby, -1), (x0, lobby, 9.2), (x1, lobby, 9.2), glass("3a4a55"))
    m.box((x0+x1)/2, y0+depth/2, 9.2, x1-x0, depth, 1.3, black, top="8d9190")
    m.box((x0+x1)/2, y0+depth/2, roof-1.6, x1-x0, depth, 1.6, black, top=False)
    for x in (x0, x1):
        m.box(x, y0+depth/2, -2, .8, depth, roof+2, black, top=False, bottom=False)
    # The roof edge bows slightly beyond the straight opening.
    for i in range(a, b, step):
        p, q = head[i], head[i+step]
        m.quad((p[0], front, roof-1.6), (q[0], front, roof-1.6), q, p, black)
    for k in range(1, 8):
        x = x0+(x1-x0)*k/8
        if m.detail or k % 2 == 0:
            m.box(x, y0+.35, 10.5, .5, .7, roof-11.5, dark, top=False, bottom=False)
            m.box(x, lobby+.3, -1, .4, .6, 10.2, dark, top=False, bottom=False)
    for k in (1, 4, 6):
        x = x0+(x1-x0)*(k+.5)/8
        m.quad((x+1.8, lobby+.12, 3), (x-1.8, lobby+.12, 3), (x-1.8, lobby+.12, 7), (x+1.8, lobby+.12, 7),
               window("6d7472"))
    if m.detail:
        m.wire((x0, front, 11.5), (x1, front, 11.5), .07, "aab1b4")


def grounds(m):
    """Only the immediate walk at the foot of the walls, with small beds."""
    g = 1 if m.detail else 2
    with m.drape():
        inner = ring(A-8, B-8)[::g]
        m.cap(ring(A+2.5, B+2.5)[::g], .1, pavers("bfbfb9"), [inner[::-1]])
    if m.detail:
        for i in range(0, N, 6):
            x, y = spot(A+1, B+1, OVAL, i+1.5)
            m.light(x, y, 4+1.8*max(0, y/B), 9, "ffd6a0")


def build(m):
    step = 1 if m.detail else 2
    grounds(m)
    gridiron(m)
    bowl(m, step)
    facade(m, step)
    canopy(m, step)
