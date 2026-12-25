"""Purdue Bell Tower. A brick shaft on arched limestone piers, with four clocks
and an open belfry under a ribbed pyramid.

Plan, orientation and levels come from USGS 3DEP lidar returns. Local axes are
square to the tower. Bay widths and small profiles are estimated.
"""
from math import cos, sin, pi, tau
from art import rectangle, brick, ashlar, washed, metal, glass, warm, pavers

PLACE = dict(
    name="Purdue Bell Tower",
    at=[-86.9140584, 40.4272742],
    angle=40,
    group="landmark",
    detail=24,
    replace=[],
    anchor=[0, 0, 49.5],
    view=[0, 0, 24.5, 19.15, 62, 22],
)

STONE = ashlar("d8cdb8")
TRIM = "cfc3ad"
SHADOW = "9c9180"
BRICK = brick("94503f")
PANEL = brick("8e4c3c")
WHITE = "ece8de"
SOFT = washed("e6dfd0")        # belfry surfaces that catch the interior lights
ROOF = metal("553a38")
RIB = metal("e7e3dc")
BRONZE = metal("4d4a40")
DARK = glass("2c2b2c")
INK = "2d3035"

COURSES = (14.4, 20.5, 26.6)   # surveyed string courses
TOP = 32.72                    # surveyed top of the brick shaft
SILL = 37.05
EAVE = 42.62
APEX = 47.8                    # intersection of the four surveyed roof planes
TIP = 48.77                    # published overall height, 160 ft


def square(r):
    return rectangle(0, 0, 2*r, 2*r)


def frustum(m, r, z, top, r2, paint, cap=False):
    m.prism(square(r), z, top, paint, cap=cap, roof=square(r2))


def band(m, r, z, h, paint, inner):
    """A projecting course with a visible soffit and upper ledge."""
    ring, hole = square(r), square(inner)
    m.sides(ring, z, ring, z+h, paint)
    m.cap(ring, z+h, paint, [hole])
    for (a, b), (c, d) in zip(zip(ring, ring[1:]+ring[:1]),
                              zip(hole, hole[1:]+hole[:1])):
        m.quad((*b, z), (*a, z), (*c, z), (*d, z), paint)


def spandrel(m, w, half, z, spring, rise, top, depth, paint, reveal, n):
    """The wall above an arch, open below, with its curved underside."""
    mid = w.length/2
    def at(j):
        t = pi*(1-j/n)
        return mid+half*cos(t), spring+rise*sin(t)
    for j in range(n):
        (a, za), (b, zb) = at(j), at(j+1)
        m.quad(w.pt(a, za), w.pt(b, zb), w.pt(b, top), w.pt(a, top), paint)
        m.quad(w.pt(b, zb, -depth), w.pt(a, za, -depth),
               w.pt(a, top, -depth), w.pt(b, top, -depth), reveal)
        m.quad(w.pt(a, za, -depth), w.pt(b, zb, -depth),
               w.pt(b, zb), w.pt(a, za), reveal)


def base(m):
    """Four stone corner piers around a passage open on every side."""
    m.box(0, 0, -.3, 5.5, 5.5, .46, pavers("9d8475"), bottom=False)
    gap = 1.02
    for sx in (-1, 1):
        for sy in (-1, 1):
            def pier(r, z, top, r2=None, paint=STONE, cap=False, g=gap):
                def ring(q):
                    c, w = (g+q)/2, q-g
                    return rectangle(sx*c, sy*c, w, w)
                m.prism(ring(r), z, top, paint, cap=cap, roof=ring(r2 or r))
            pier(3.12, -.4, 1.62, 2.88, cap=TRIM)
            pier(2.76, 1.62, 5.0)
            if m.detail:
                for z in (1.95, 2.72, 3.49, 4.26):
                    pier(2.83, z, z+.69, cap=TRIM, g=gap-.03)
            pier(3.0, 5.0, 5.44, cap=TRIM, g=gap-.04)
            pier(2.55, 5.44, 6.35)
    # Arched stage, carried across all four openings.
    ring = square(2.55)
    for w in m.walls(ring):
        mid = w.length/2
        for a, b in ((0, mid-gap), (mid+gap, w.length)):
            m.quad(w.pt(a, 6.35), w.pt(b, 6.35), w.pt(b, 8.2), w.pt(a, 8.2), STONE)
        for s, sign in ((mid-gap, 1), (mid+gap, -1)):
            p = [w.pt(s, 6.35), w.pt(s, 6.35, -1.45), w.pt(s, 8.2, -1.45), w.pt(s, 8.2)]
            m.quad(*(p if sign > 0 else p[::-1]), STONE)
        spandrel(m, w, gap, 5.44, 6.35, 1.02, 8.2, 1.45, STONE, SOFT, 10 if m.detail else 6)
        if m.detail:
            w.box(mid, 7.35, .3, .1, .5, TRIM, .02)
    m.quad(*[(*p, 7.9) for p in square(2.5)[::-1]], SOFT)
    band(m, 2.8, 8.18, .32, TRIM, 2.38)


def shaft(m):
    r = 2.4
    ring = square(r)
    levels = (8.5, *COURSES, TOP-.3)
    recess, half = .07, .92
    for w in m.walls(ring):
        mid = w.length/2
        for a, b in ((0, mid-half), (mid+half, w.length)):
            m.quad(w.pt(a, 8.5), w.pt(b, 8.5), w.pt(b, TOP-.2), w.pt(a, TOP-.2), BRICK)
        m.quad(w.pt(mid-half, 8.5, -recess), w.pt(mid+half, 8.5, -recess),
               w.pt(mid+half, TOP-.2, -recess), w.pt(mid-half, TOP-.2, -recess), PANEL)
        m.quad(w.pt(mid-half, 8.5), w.pt(mid-half, 8.5, -recess),
               w.pt(mid-half, TOP-.2, -recess), w.pt(mid-half, TOP-.2), PANEL)
        m.quad(w.pt(mid+half, 8.5, -recess), w.pt(mid+half, 8.5),
               w.pt(mid+half, TOP-.2), w.pt(mid+half, TOP-.2, -recess), PANEL)
        if m.detail:
            # Stone blocks step above and below each course in the centre bay.
            for z in COURSES:
                w.box(mid, z+.1, 1.5, .26, .24, TRIM, .02)
                w.box(mid, z-.46, 1.84, .26, .3, TRIM, -.07)
            w.box(mid, TOP-.62, 1.84, .26, .34, TRIM, -.07)
            w.box(mid, 8.48, 1.5, .26, .24, TRIM, .02)
    for z in COURSES:
        band(m, 2.68, z-.17, .27, TRIM, 2.24)
    band(m, 2.72, TOP-.28, .28, TRIM, 2.2)


def clock(m, w, z, r):
    """An unmarked dial: hour ticks and hands only, with no numerals."""
    mid = w.length/2
    n = 28 if m.detail else 16
    def at(a, q, d):
        return w.pt(mid+q*sin(a), z+q*cos(a), d)
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        m.tri(at(0, 0, .05), at(b, r*.93, .05), at(a, r*.93, .05), warm("f3ead3"))
        m.quad(at(a, r*.9, .08), at(b, r*.9, .08), at(b, r, .08), at(a, r, .08), INK)
    def bar(a, q0, q1, t, d):
        ca, sa = cos(a), sin(a)
        def p(q, s):
            return w.pt(mid+q*sa+s*ca, z+q*ca-s*sa, d)
        m.quad(p(q0, -t), p(q0, t), p(q1, t), p(q1, -t), INK)
    if m.detail:
        for i in range(12):
            bar(tau*i/12, r*.64, r*.84, r*.03, .075)
    bar(tau*(10+9/60)/12, -r*.12, r*.5, r*.055, .1)
    bar(tau*9/60, -r*.14, r*.76, r*.04, .12)


def clock_stage(m):
    r = 2.25
    m.prism(square(r), TOP, 36.55, WHITE, cap=False)
    frustum(m, r, 36.55, SILL, 2.1, WHITE, cap=WHITE)
    for w in m.walls(square(r)):
        mid = w.length/2
        clock(m, w, 35.12, .93)
        # Projecting speaker hood under each dial.
        a, b, c = .86, .68, 1.0
        top0, top1 = w.pt(mid-a, 33.42), w.pt(mid+a, 33.42)
        f0, f1 = w.pt(mid-a, 33.2, c), w.pt(mid+a, 33.2, c)
        g0, g1 = w.pt(mid-a, 33.08, c), w.pt(mid+a, 33.08, c)
        u0, u1 = w.pt(mid-b, 32.78), w.pt(mid+b, 32.78)
        m.quad(f0, f1, top1, top0, WHITE)
        m.quad(g0, g1, f1, f0, WHITE)
        m.quad(u0, u1, g1, g0, SHADOW)
        m.quad(u0, g0, f0, top0, WHITE)
        m.quad(g1, u1, top1, f1, WHITE)
        w.panel(mid, 33.62, 1.12, .27, DARK, .04)
        if m.detail:
            for s in (.62, w.length-.62):
                w.panel(s, 33.75, .045, 2.8, SHADOW, .03)
            w.panel(mid, 33.98, w.length, .04, SHADOW, .025)
            w.panel(mid, 36.5, w.length, .05, SHADOW, .025)


def bell(m, x, y, z, r):
    n = 12 if m.detail else 7
    m.lathe(x, y, [(r, z), (r*.82, z+r*.3), (r*.62, z+r*.95),
                   (r*.5, z+r*1.4), (.02, z+r*1.62)], BRONZE, n)
    m.box(x, y, z+r*1.55, .1, .1, 39.86-z-r*1.55, INK, bottom=False)
    if m.detail:
        m.column(x, y, z-.1, r*.16, r*.4, INK, 6)


def belfry(m):
    p, s, w = 1.84, 1.17, .46
    for sx in (-1, 1):
        for sy in (-1, 1):
            # The corner itself is open, with a post on either side.
            for x, y in ((sx*p, sy*s), (sx*s, sy*p)):
                # Interior light catches three sides and leaves the outside dark.
                out = (sx, 0) if abs(x) > abs(y) else (0, sy)
                for wall in m.walls(rectangle(x, y, w, w)):
                    dark = wall.sn*out[0]-wall.cs*out[1] > .5
                    wall.panel(w/2, SILL, w, 40.88-SILL, WHITE if dark else SOFT, 0)
                if m.detail:
                    m.box(x, y, SILL, w+.14, w+.14, .2, WHITE, bottom=False)
                    m.box(x, y, 40.68, w+.14, w+.14, .2, WHITE)
    for sign in (-1, 1):
        # Tie beams run past the posts and close around each corner.
        m.box(0, sign*p, 39.82, 4.4, .34, .36, WHITE)
        m.box(sign*p, 0, 39.82, .34, 4.4-2*.52, .36, WHITE)
    m.box(0, 0, 39.86, 3.4, .22, .24, SOFT)
    for x, y, z, r in ((-.72, -.48, 38.28, .58), (.62, -.5, 38.75, .43),
                       (.66, .55, 38.9, .36), (-.55, .62, 39.0, .31)):
        bell(m, x, y, z, r)
        if m.detail:
            m.box(x, y/2, 39.88, .14, abs(y)+.14, .16, INK)
    # Arched entablature. Its ceiling and soffits show from the mall.
    r, half, depth = 2.24, .9, .68
    for w in m.walls(square(r)):
        mid = w.length/2
        for a, b in ((0, mid-half), (mid+half, w.length)):
            m.quad(w.pt(a, 40.88), w.pt(b, 40.88), w.pt(b, 42.05), w.pt(a, 42.05), WHITE)
        spandrel(m, w, half, 40.88, 40.88, .9, 42.05, depth, WHITE, SOFT,
                 10 if m.detail else 6)
        # Underside of the corner blocks.
    for sx in (-1, 1):
        for sy in (-1, 1):
            c, d = (half+r)/2, r-half
            m.quad(*[(*q, 40.88) for q in rectangle(sx*c, sy*c, d, d)[::-1]], SOFT)
    m.quad(*[(*q, 41.98) for q in square(r-.05)[::-1]], SOFT)
    frustum(m, 2.36, 42.0, 42.3, 2.42, WHITE)
    band(m, 2.68, 42.28, EAVE-42.28, WHITE, 2.3)
    m.quad(*[(*q, 42.0) for q in square(2.36)[::-1]], WHITE)


def roof(m):
    r = 2.44
    z1 = 46.9
    slope = (APEX-EAVE)/r
    r1 = r-(z1-EAVE)/slope
    frustum(m, r, EAVE, z1, r1, ROOF)
    # Pale standing ribs follow the slope and die into the hips.
    a, b = square(r), square(r1)
    for p, q in zip(a, b):
        m.beam((*p, EAVE+.03), (*q, z1+.03), .075, RIB, 5 if m.detail else 3)
    for w in m.walls(a):
        mid = w.length/2
        for k in (-2, -1, 0, 1, 2):
            s = k*r/3
            run = min(r-abs(s), r-r1)
            t = .032
            p = lambda ds, d, up: w.pt(mid+s+ds, EAVE+d*slope+up, -d)
            m.quad(p(-t, 0, .1), p(t, 0, .1), p(t, run, .1), p(-t, run, .1), RIB)
            if m.detail:
                m.quad(p(-t, 0, 0), p(-t, 0, .1), p(-t, run, .1), p(-t, run, 0), RIB)
                m.quad(p(t, 0, .1), p(t, 0, 0), p(t, run, 0), p(t, run, .1), RIB)
    # Flared cap and turned mast.
    for (r2, z2), (r3, z3) in zip(((.5, 46.84), (.3, 47.25), (.15, 47.65)),
                                  ((.3, 47.25), (.15, 47.65), (.08, 47.98))):
        frustum(m, r2, z2, z3, r3, RIB)
    m.lathe(0, 0, [(.065, 47.96), (.065, 48.08), (.11, 48.12), (.11, 48.24), (.06, 48.28),
                   (.1, 48.33), (.09, 48.43), (.045, 48.48), (.012, TIP)],
            RIB, 8 if m.detail else 4)


def build(m):
    base(m)
    shaft(m)
    clock_stage(m)
    belfry(m)
    roof(m)
    m.light(0, 0, 37.35, 3.2, "ffe2b0")
    m.light(0, 0, .3, 5, "ffd39a")
