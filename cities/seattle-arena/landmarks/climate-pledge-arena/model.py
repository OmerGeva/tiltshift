"""Climate Pledge Arena, Seattle Center.

Local z = 0 is the plaza at 37.5 m in the USGS 2021 survey. The roof is four
hyperbolic paraboloids between four level-plan ridges. Every ruling is straight,
so the seams below follow the same measured surface.
"""
from art import along, glass, lit, metal, washed, window

PLACE = dict(name="Climate Pledge Arena", at=[-122.35397871, 47.62209984],
             angle=-.3, group="attraction", replace=[],
             view=[0, -10, 9, 17.6, 60, 38], anchor=[0, 0, 41])

HALF = 61.5          # eave, measured
CORE = 51.5          # inner edge of the white rim, measured
PEAK, RIDGE, HIP = 35.56, 16.32, 10.68   # surface at 0, (51.5, 0), (51.5, 51.5)
EAVE, TIP = 12.38, 8.66                  # surface at (61.5, 0), (61.5, 61.5)
WALL = 51.0          # glass line under the eave, estimated
FASCIA = .85

WHITE = "e6e6e0"
SOFFIT = washed("dcdcd4")
CONCRETE = "e4e2da"
TILE = metal("aaa9a1")
SPINE = metal("4f7c7c")
FRAME = metal("353b3f")
STEEL = metal("d5dcdc")
GREEN = lit("67dc4d")


def surface(u, v):
    """Height at distances u and v from the two ridges."""
    if max(u, v) <= CORE:
        s, t = u/CORE, v/CORE
        return PEAK+(RIDGE-PEAK)*(s+t)+(HIP-2*RIDGE+PEAK)*s*t
    w = max(u, v)
    k = min(u, v)/w
    p = (w-CORE)/(HALF-CORE)
    inner = RIDGE+(HIP-RIDGE)*k
    outer = EAVE+(TIP-EAVE)*k
    return inner+(outer-inner)*p


def turn(side, u, out):
    """Side 0 south, 1 east, 2 north, 3 west. u runs along that side."""
    return [(u, -out), (out, u), (-u, out), (-out, -u)][side]


def eave(u):
    return EAVE+(TIP-EAVE)*abs(u)/HALF


def soffit(u):
    return eave(u)-FASCIA


def roof(m):
    n = 8
    q = [CORE*i/n for i in range(n+1)]
    for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
        def p(u, v, lift=0):
            return sx*u, sy*v, surface(u, v)+lift
        for a, b in zip(q, q[1:]):
            for c, d in zip(q, q[1:]):
                f = [p(a, c), p(b, c), p(b, d), p(a, d)]
                m.quad(*(f if sx*sy > 0 else f[::-1]), TILE)
        if m.detail:
            for i in range(1, 17):
                k = CORE*i/17
                m.wire(p(k, 1.9, .05), p(k, CORE, .05), .055, "85877f")
                m.wire(p(1.9, k, .05), p(CORE, k, .05), .055, "85877f")
    for side in range(4):
        def at(u, out, z):
            return (*turn(side, u, out), z)
        for s in (-1, 1):
            b, c = at(0, HALF, EAVE), at(s*HALF, HALF, TIP)
            for i in range(6):
                k, l = i/6, (i+1)/6
                f = [at(s*w*t, w, z0+(z1-z0)*t) for t, w, z0, z1 in
                     ((k, CORE, RIDGE, HIP), (k, HALF, EAVE, TIP),
                      (l, HALF, EAVE, TIP), (l, CORE, RIDGE, HIP))]
                m.quad(*(f if s > 0 else f[::-1]), WHITE)
            # Broad fascia and the sheltered underside.
            e, f = at(0, HALF, EAVE-FASCIA), at(s*HALF, HALF, TIP-FASCIA)
            m.quad(*((e, f, c, b) if s > 0 else (f, e, b, c)), WHITE)
            g = at(0, WALL, EAVE-FASCIA)
            h = at(s*WALL, WALL, TIP-FASCIA)
            m.quad(*((e, g, h, f) if s > 0 else (f, h, g, e)), SOFFIT)
        # Raised green spine on the ridge, clear of the roof below.
        w, h = 1.85, .52
        z0 = PEAK+(RIDGE-PEAK)*5/CORE
        hi = [at(-w, 5, z0+h), at(-w, CORE, RIDGE+h), at(w, CORE, RIDGE+h), at(w, 5, z0+h)]
        lo = [at(x, o, z-h-.75) for x, o, z in
              ((-w, 5, z0+h), (-w, CORE, RIDGE+h), (w, CORE, RIDGE+h), (w, 5, z0+h))]
        m.quad(*hi, SPINE)
        for i, j in ((0, 1), (1, 2), (2, 3)):
            m.quad(lo[i], lo[j], hi[j], hi[i], SPINE)


def slab(m, a, b, width, thick, paint, side):
    """Inclined rectangular concrete member between two (u, out, z) centres."""
    def ring(p, w):
        u, o, z = p
        return [(*turn(side, u+x, o+y), z) for x, y in
                ((-w/2, thick/2), (w/2, thick/2), (w/2, -thick/2), (-w/2, -thick/2))]
    lo, hi = ring(a, width[0]), ring(b, width[1])
    for i in range(4):
        j = (i+1) % 4
        m.quad(lo[i], lo[j], hi[j], hi[i], paint)


def supports(m):
    for side in range(4):
        for u in (-36, -18, 18, 36) if side else ():
            slab(m, (u, 53.6, -1), (u, 57.8, soffit(u)+.03), (1.15, 1.8), 1.25, CONCRETE, side)
        if side == 0:
            continue    # The south tripod is enclosed by the atrium.
        # The big tripod: one leg to the plaza and two spread below the eave.
        w = 2.1
        prof = [(57, 11.5), (62, 10.0), (77.6, .3), (77.6, -1.2), (73.2, -1.2), (59.5, 7.2), (57, 8)]
        for s in (-1, 1):
            pts = [(*turn(side, s*w, o), z) for o, z in prof]
            for i, j, k in ((0, 1, 5), (0, 5, 6), (1, 2, 5), (2, 4, 5), (2, 3, 4)):
                t = (pts[i], pts[j], pts[k])
                m.tri(*(t if s < 0 else t[::-1]), CONCRETE)
        for i in range(len(prof)):
            j = (i+1) % len(prof)
            (a, b), (c, d) = prof[i], prof[j]
            m.quad((*turn(side, -w, a), b), (*turn(side, w, a), b),
                   (*turn(side, w, c), d), (*turn(side, -w, c), d), CONCRETE)
        # Warm uplight on the three exposed tripods.
        m.light(*turn(side, 0, 66), 4.5, 11, "ffe0b0")
        for s in (-1, 1):
            slab(m, (s*10.5, 56.2, -1), (s*1.9, 58.4, soffit(2)+.03), (3.1, 3.4), 1.9, CONCRETE, side)
        for u in (-36, -18, 18, 36):
            m.light(*turn(side, u, 56), 5.8, 8, "ffd7a0")
    for x in (-1, 1):
        for y in (-1, 1):
            a = [(x*53.5+i, y*53.5+j) for i, j in ((-.7, -.7), (.7, -.7), (.7, .7), (-.7, .7))]
            b = [(x*57+i, y*57+j) for i, j in ((-.9, -.9), (.9, -.9), (.9, .9), (-.9, .9))]
            m.prism(a, -1, soffit(57)+.03, CONCRETE, cap=False, roof=b)


def facade(m):
    """Historic curtain wall: a low concourse and dark upper glazing."""
    bays = 24
    step = 2*WALL/bays
    low, high = glass("34434a"), glass("4b3431")
    for side in range(4):
        def at(u, z, out=0):
            return (*turn(side, u, WALL+out), z)
        for s in (-1, 1):
            for z, zz, paint in ((-1, 4.1, low), (4.1, None, high)):
                f = [at(0, z), at(s*WALL, z),
                     at(s*WALL, zz or TIP-FASCIA), at(0, zz or EAVE-FASCIA)]
                m.quad(*(f if s > 0 else f[::-1]), paint)
        for i in range(bays):
            u = -WALL+(i+.5)*step
            # Uneven concourse rooms, fixed at both levels of detail.
            if (i*7+side*5) % 11 in (0, 3, 4, 8):
                w = step*.43
                m.quad(at(u-w, .35, .06), at(u+w, .35, .06), at(u+w, 3.2, .06),
                       at(u-w, 3.2, .06), window("a08a68"))
        if not m.detail:
            continue
        for i in range(1, bays):
            u = -WALL+i*step
            top = EAVE-FASCIA+(TIP-EAVE)*abs(u)/WALL
            m.box(*turn(side, u, WALL+.1), -.6, .16, .16, top+.6, FRAME, top=False, bottom=False)
        for z in (3.7, 6.1):
            w, d = (2*WALL, .14) if side % 2 == 0 else (.14, 2*WALL)
            m.box(*turn(side, 0, WALL+.12), z, w, d, .15, FRAME)
        if side:
            for u in (-27, 27):
                doors(m, side, u, WALL)


def doors(m, side, u, out):
    for k in range(4):
        x, y = turn(side, u+(k-1.5)*1.7, out+.2)
        w, d = (1.35, .12) if side % 2 == 0 else (.12, 1.35)
        m.box(x, y, -.2, w, d, 2.5, glass("829da3"), top=FRAME, bottom=False)


def atrium(m):
    """2021 south entrance hall, placed and sloped from the survey returns."""
    e = 60.5
    back, side, front, tip = -61.0, -61.0, -80.8, -89.4
    B, A = (0, back, 11.4), (0, tip, 7.3)
    M = (0, -75.2, 9.55)
    blue = glass("4a92a5")
    grey = metal("8d9291")
    pane = glass("4f8289")

    def z_at(s, x, y):
        """Upper surface of a grey facet, x >= 0."""
        a, b, c = (B, M, (e, front, 6.5)) if inside(x, y) else (B, (e, front, 6.5), (e, side, 6.45))
        return plane(a, b, c, x, y)

    def inside(x, y):
        return (y-back)*e < (front-back)*x

    for s in (-1, 1):
        K, F = (s*e, side, 6.45), (s*e, front, 6.5)

        def tri(a, b, c, paint):
            m.tri(*((a, b, c) if s > 0 else (a, c, b)), paint)
        tri(M, F, B, grey)
        tri(F, K, B, grey)
        tri(M, A, F, blue)
        # Narrow clerestory between the hall and the historic eave.
        f = [B, K, (s*e, side, TIP-FASCIA+.04), (0, side, EAVE-FASCIA)]
        m.quad(*(f if s > 0 else f[::-1]), glass("50696d"))
        # Tall glazing, with a fixed uneven pattern of lit bays in the hall.
        for p, q in (((0, tip, 7.3), F), (F, K)):
            f = [(p[0], p[1], -.2), (q[0], q[1], -.2), q, p]
            m.quad(*(f if s > 0 else f[::-1]), pane)
            m.rail([p, q], .24, WHITE, 4)
            low = [(p[0], p[1], -1.1), (q[0], q[1], -1.1), (q[0], q[1], -.2), (p[0], p[1], -.2)]
            m.quad(*(low if s > 0 else low[::-1]), "aaa9a2")
            n = 15 if p[0] == 0 else 6
            nx, ny = (q[1]-p[1]), -(q[0]-p[0])
            k = .06*s/(nx*nx+ny*ny)**.5
            for i in range(n):
                if (i*5+(s > 0)*3) % 8 not in (0, 3, 6):
                    continue
                g = []
                for t, z in ((.1, .3), (.9, .3), (.9, 4.9), (.1, 4.9)):
                    x, y, _ = along(p, q, (i+t)/n)
                    g.append((x+nx*k, y+ny*k, z))
                m.quad(*(g if s > 0 else g[::-1]), window("8aa39a"))
            for i in range(n+1):
                if m.detail or i in (0, n):
                    x, y, z = along(p, q, i/n)
                    m.box(x, y, -.2, .2, .2, z+.1, STEEL, top=False, bottom=False)
            if m.detail:
                for z in (2.6, 5.1):
                    m.wire((*p[:2], z), (*q[:2], z), .055, STEEL)
        # The hall returns to the historic wall beneath the corner eave.
        hi = TIP-FASCIA+.03
        for p, q, n in (((s*e, side), (s*e, -WALL), 4), ((s*e, -WALL), (s*WALL, -WALL), 4)):
            f = [(*p, -1.1), (*q, -1.1), (*q, hi), (*p, hi)]
            m.quad(*(f if s > 0 else f[::-1]), pane)
            if m.detail:
                for i in range(n+1):
                    x, y = along(p, q, i/n)
                    m.box(x, y, -.2, .2, .2, hi+.2, STEEL, top=False, bottom=False)
                for z in (2.6, 5.1):
                    m.wire((*p, z), (*q, z), .07, STEEL)
        if m.detail:
            # Glazing bars on the triangular skylight.
            for i in range(1, 11):
                t = i/11
                m.wire(raised(along(M, F, t)), raised(along(A, F, t)), .06, "d4e5e6")
            m.wire(raised(along(M, A, .5)), raised(F), .05, "d4e5e6")
        # Stepped photovoltaic bands on each folded grey plane.
        for y0, y1, x0, x1 in ((-66.1, -63.4, 28, 57), (-69.3, -66.6, 30, 57),
                               (-72.5, -69.8, 37, 57), (-75.7, -73.0, 44, 57),
                               (-70.8, -68.6, 3, 17), (-73.4, -71.2, 3, 27),
                               (-75.8, -73.7, 10, 38)):
            cuts = [x0+(x1-x0)*i/6 for i in range(7)] if m.detail else [x0, x1]
            gap = .16 if m.detail else 0
            for a, b in zip(cuts, cuts[1:]):
                f = [(s*x, y, z_at(s, x, y)+.24) for x, y in
                     ((a, y0), (b-gap, y0), (b-gap, y1), (a, y1))]
                m.quad(*(f if s > 0 else f[::-1]), glass("26313d"))
        # Entrance canopy beside the central fold, another on the short side.
        x, y = s*8.2, -88.7
        slope = s*.142
        m.box(x, y-1.1, 2.75, 7.2, 3.0, .38, WHITE, slope)
        for k in range(4):
            m.box(x+(k-1.5)*1.65, y+.05, -.2, 1.3, .16, 2.6,
                  glass("7e999e"), slope, bottom=False)
        m.light(x, y-1.5, 2.6, 7, "ffd9a0")
        m.box(s*(e+1.1), -69, 2.75, 2.2, 18, .38, WHITE)
        if m.detail:
            for k in range(9):
                m.box(s*(e+.12), -77+k*2, -.2, .16, 1.35, 2.6, glass("7e999e"), bottom=False)
    # The lone triangular skylight, located by its survey voids.
    sky = [(x, y, z_at(1, x, y)+.2) for x, y in ((7.5, -63.6), (26, -69.8), (26, -63.6))]
    m.tri(*sky, blue)
    if m.detail:
        m.rail(sky, .11, WHITE, 4, True)
    for x in (-44, -22, 22, 44):
        m.light(x, -72, 4.8, 13, "ffd5a0")


def plane(a, b, c, x, y):
    det = (b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
    r = ((b[1]-c[1])*(x-c[0])+(c[0]-b[0])*(y-c[1]))/det
    s = ((c[1]-a[1])*(x-c[0])+(a[0]-c[0])*(y-c[1]))/det
    return r*a[2]+s*b[2]+(1-r-s)*c[2]


def raised(p, h=.07):
    return p[0], p[1], p[2]+h


def crown(m):
    """Vent crown and four outward leaning sign frames, left blank."""
    white = "d3d4ce"
    m.box(0, 0, 32, 8, 8, 4.0, white, bottom=False)
    m.box(0, 0, 35.9, 4.0, 10.4, 2.0, white)
    m.box(0, 0, 35.92, 10.4, 4.0, 2.0, white)
    for x in (-1, 1):
        for y in (-1, 1):
            m.box(x*2.9, y*2.9, 36, 1.7, 1.7, 1.9, metal("a9b0ad"))
    for side in range(4):
        def at(u, z, lift=0):
            """Point on the sign plane, 6.2 m out at its foot, 8.4 at the top."""
            t = (z-34.3)/(38.8-34.3)
            return (*turn(side, u, 6.2+2.2*t+lift), z)
        slab(m, (0, 4.6, 34.6), (0, 6.5, 36.6), (5.8, 7.4), 1.0, white, side)
        for u in (-4.2, -1.4, 1.4, 4.2):
            m.beam(at(u, 34.3), at(u, 38.72), .11, FRAME, 4)
            m.beam((*turn(side, u*.7, 4.0), 35.6), at(u, 36.6), .11, FRAME, 4)
        for z in (34.4, 38.7):
            m.beam(at(-4.25, z), at(4.25, z), .11, FRAME, 4)
        # Abstract light bars, deliberately without lettering.
        for z, h, half, paint in ((37.45, .62, 3.95, GREEN), (36.3, .62, 3.95, GREEN),
                                  (35.35, .36, 2.5, lit("4c8bea"))):
            f = [at(-half, z, .16), at(half, z, .16), at(half, z+h, .16), at(-half, z+h, .16)]
            m.quad(*f, paint)
            m.quad(*[at(u, k, .02) for u, k in
                     ((half, z), (-half, z), (-half, z+h), (half, z+h))], FRAME)


def build(m):
    facade(m)
    roof(m)
    supports(m)
    atrium(m)
    crown(m)
