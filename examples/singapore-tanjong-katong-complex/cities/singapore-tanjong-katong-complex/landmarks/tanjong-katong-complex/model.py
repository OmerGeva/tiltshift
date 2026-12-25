"""Tanjong Katong Complex, Singapore. Four slit-windowed drums hold the corners
of a long low block, with raking fins and sunshades along the west side.
+Y runs up the building from Geylang Road to Sims Avenue."""
from math import cos, sin, tau
from art import circle, edges, glass, metal, pavers, warm

HX, HY, R = 18.7, 56.3, 8.95           # drum centres and radius
DRUM, WALL, SPINE = 18.5, 17.0, 20.2   # rim, parapet, raised roof
PITCH, BAYS = 9.4, 10

PLACE = dict(name="Tanjong Katong Complex", at=[103.894355, 1.316426],
             group="attraction", angle=10.8, view=[-3, -8, 7, 18.45, 58, 22],
             detail=60, replace=[[-27.65, -65.25, 27.65, 65.25]],
             lot=dict(ground=[-29.2, -66.4, 28.7, 66.4], surface="plaza"))

WHITE = "dcdad3"
PALE = "c9c8c4"
GREY = "8c8b90"
SHADE = "a9a9aa"
EDGE = "66707b"
DECK = "a8a49b"
SPINE_DECK = "b7b1a6"
SOFFIT = "7d7d7c"
DARK = glass("2f3a42")
SLIT = glass("28313a")
GLOW = warm("c4a274")
STEEL = metal("9ba3a7")


def shrink(ring, d):
    """Move the edges of a convex counterclockwise ring inward."""
    out = []
    for i, b in enumerate(ring):
        a, c = ring[i-1], ring[(i+1) % len(ring)]
        n = []
        for p, q in ((a, b), (b, c)):
            u, v = q[0]-p[0], q[1]-p[1]
            k = (u*u+v*v)**.5
            n.append((-v/k, u/k))
        s = d/(1+n[0][0]*n[1][0]+n[0][1]*n[1][1])
        out.append((b[0]+s*(n[0][0]+n[1][0]), b[1]+s*(n[0][1]+n[1][1])))
    return out


def tray(m, ring, z, floor, top, tint, deck, width=.45):
    """A walled roof. One face for each surface."""
    inner = shrink(ring, width)
    m.sides(ring, z, ring, top, tint)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), tint)
        m.quad((*d, floor), (*c, floor), (*c, top), (*d, top), tint)
    m.cap(inner, floor, deck)


def clip(ring, keep):
    """The part of a convex ring where keep() is positive."""
    out = []
    for p, q in edges(ring) if ring else ():
        a, b = keep(p), keep(q)
        if a >= 0:
            out.append(p)
        if a*b < -1e-9:
            t = a/(a-b)
            out.append((p[0]+t*(q[0]-p[0]), p[1]+t*(q[1]-p[1])))
    return out if len(out) > 2 else []


def drum(m, sx, sy):
    x, y = sx*HX, sy*HY
    n = 36 if m.detail else 24
    band = n//6
    lean = -sx*sy*n*.105/DRUM           # facets per metre, toward the entrance
    rim, inner = circle(x, y, R, n), circle(x, y, R-.42, n)
    for i, (a, b) in enumerate(edges(rim)):
        # Cut each flat facet along the diagonal paint lines.
        for k in range(-4, 11):
            face = [(0, 0), (1, 0), (1, DRUM), (0, DRUM)]
            for side, line in ((1, k*band), (-1, (k+1)*band)):
                face = clip(face, lambda q: side*(i+q[0]-lean*q[1]-line))
            points = [(a[0]+(b[0]-a[0])*u, a[1]+(b[1]-a[1])*u, z) for u, z in face]
            for j in range(1, len(points)-1):
                m.tri(points[0], points[j], points[j+1], WHITE if k % 2 else GREY)
    for (a, b), (c, d) in zip(edges(rim), edges(inner)):
        m.quad((*a, DRUM), (*b, DRUM), (*d, DRUM), (*c, DRUM), PALE)
        m.quad((*d, 17.45), (*c, 17.45), (*c, DRUM), (*d, DRUM), PALE)
    m.cap(inner, 17.45, DECK)

    # Twelve tall slits. The ones swallowed by the block are left out.
    for i in range(12):
        a = tau*(i+.5)/12
        c, s = cos(a), sin(a)
        if c*sx < .1 and s*sy < .1:
            continue
        def slab(z, h, w, tint, r=R+.06):
            u, v = -s*w/2, c*w/2
            px, py = x+r*c, y+r*s
            m.quad((px-u, py-v, z), (px+u, py+v, z), (px+u, py+v, z+h), (px-u, py-v, z+h), tint)
        slab(4.9, 10.9, .92, SLIT)
        k = (i*5+(sx+1)*3+(sy+1)*4) % 11
        if k in (1, 6):
            slab(5.3+(k == 6)*3.65, 2.5, .72, GLOW, R+.11)
        if m.detail:
            for z in (8.35, 12.0):
                slab(z, .42, .92, EDGE, R+.11)
        if i % 2 == 0:
            slab(.1, 3.1, 3.1, DARK, R+.16)
            if m.detail:
                slab(3.2, .22, 3.3, EDGE, R+.22)


def entrance(m, s):
    """Canted bay between a pair of drums. The name panel stays blank."""
    def p(x, y):
        return (-s*x, s*y) if s > 0 else (x, -y)
    def ring(*pts):
        return [p(*v) for v in pts]
    wall = 60.4
    # local x to the right when facing the building from the street
    top = ring((-10.4, 55.6), (-6.6, wall), (6.6, wall), (10.4, 55.6))
    m.prism(top, 11.6, WALL, WHITE, cap=DECK, bottom=True)
    for a in (-1, 1):
        pier = [(a*10.4, 55.6), (a*5.7, 55.6), (a*5.7, wall), (a*6.6, wall)]
        m.prism(order(ring(*pier)), 0, 11.6, WHITE, cap=False)
    back = order(ring((-5.7, 55.6), (5.7, 55.6), (5.7, 57.4), (-5.7, 57.4)))
    m.prism(back, 0, 11.6, DARK, cap=False)
    for z in (3.75, 7.45):
        m.box(*p(0, 58.75), z, 11.4, 2.7, 1.25, PALE)
    for a in (-1, 1):
        m.column(*p(a*4.45, 59.75), 0, .36, 11.6, EDGE, 10 if m.detail else 6, cap=False)
    # a few occupied rooms and the lobby
    face = m.wall(p(-5.7, 57.4), p(5.7, 57.4))
    for t, z, w, h in ((3.2, .3, 2.2, 2.7), (8.1, .3, 2.2, 2.7), (6.9, 5.2, 1.7, 1.9)):
        face.panel(t, z, w, h, GLOW, .06)
    if m.detail:
        for t in range(1, 6):
            face.panel(t*1.9, 0, .1, 11.5, STEEL, .09)
        front = m.wall(p(-6.6, wall), p(6.6, wall))
        front.panel(6.6, 12.35, 10.2, 3.7, PALE, .05)
        rail = [(*p(*v), WALL+1.0) for v in ((-9.9, 55.6), (-6.4, 60.1), (6.4, 60.1), (9.9, 55.6))]
        for a, b in zip(rail, rail[1:]):
            for d in (0, -.5):
                m.wire((a[0], a[1], a[2]+d), (b[0], b[1], b[2]+d), .035, STEEL)
        for v in (-6.4, -3.2, 0, 3.2, 6.4):
            q = p(v, 60.1)
            m.wire((*q, WALL), (*q, WALL+1), .035, STEEL)


def order(ring):
    area = sum(a[0]*b[1]-a[1]*b[0] for a, b in edges(ring))
    return ring if area > 0 else ring[::-1]


def rake(z):
    """Outer face of the west fins at a given height."""
    return -28.0+5.0*z/12.2


def fin(m, y):
    a, b = y-.27, y+.27
    prof = [(-28.0, 0), (-24.5, 0), (-20.7, 12.2), (-23.0, 12.2)]
    lo, hi = [(x, a, z) for x, z in prof], [(x, b, z) for x, z in prof]
    m.quad(*lo, PALE)
    m.quad(*hi[::-1], PALE)
    m.quad(hi[0], lo[0], lo[3], hi[3], EDGE)
    m.quad(lo[1], hi[1], hi[2], lo[2], SHADE)


def west(m):
    x = -20.7
    m.quad((x, 50, 0), (x, -50, 0), (x, -50, 12.2), (x, 50, 12.2), DARK)
    for z in (4.0, 8.1):
        m.box(x-.3, 0, z, .6, 97, .5, SHADE)
    edge = BAYS*PITCH/2
    for i in range(BAYS+1):
        y = -edge+i*PITCH
        inner = 0 < i < BAYS
        for d in ((-1.35, 1.35) if inner else (0,)):
            fin(m, y+d)
        if inner:                       # glazed slot between a pair of fins
            g = [(rake(z)+.75, z) for z in (4.7, 12.15)]
            m.quad((g[0][0], y+1.08, g[0][1]), (g[0][0], y-1.08, g[0][1]),
                   (g[1][0], y-1.08, g[1][1]), (g[1][0], y+1.08, g[1][1]), DARK)
            m.box(rake(4.5)+1.5, y, 4.3, 1.5, 2.16, .4, WHITE)
            if i in (3, 8):
                m.quad((g[0][0]-.06, y+.8, 5.2), (g[0][0]-.06, y-.8, 5.2),
                       (rake(7.4)+.66, y-.8, 7.4), (rake(7.4)+.66, y+.8, 7.4), GLOW)
    for i in range(BAYS):
        y = -edge+(i+.5)*PITCH
        lo = -PITCH/2+(1.62 if i else .27)
        hi = PITCH/2-(1.62 if i < BAYS-1 else .27)
        w, c = hi-lo, y+(lo+hi)/2
        for k, z in enumerate((4.75, 6.5, 8.05, 9.45, 10.75)):
            deep = 2.1 if k == 0 else 1.55
            m.box(rake(z)+.2+deep/2, c, z, deep, w, .34 if k == 0 else .22, WHITE)
        if i in (0, 3, 4, 8):
            m.box(x-.05, c-(1.2 if i % 2 else -1.1), .3, .08, 2.3, 2.7, GLOW)


def east(m):
    x = 20.6
    m.quad((x, -50, 0), (x, 50, 0), (x, 50, 12.2), (x, -50, 12.2), PALE)
    for z in (1.0, 5.0, 9.0):
        m.quad((x+.06, -46.8, z), (x+.06, 46.8, z), (x+.06, 46.8, z+2.1), (x+.06, -46.8, z+2.1), DARK)
    edge = BAYS*PITCH/2
    for i in range(BAYS+1):
        m.box(x+.55, -edge+i*PITCH, 0, 1.1, .6, 12.2, WHITE, top=False, bottom=False)
    for i, k in ((1, 0), (2, 2), (5, 1), (7, 0), (8, 1)):
        y = -edge+(i+.35)*PITCH
        z = 1.1+4*k
        m.quad((x+.12, y-1.2, z), (x+.12, y+1.2, z), (x+.12, y+1.2, z+1.9), (x+.12, y-1.2, z+1.9), GLOW)


def top_floor(m):
    ring = [(-23.4, -46.8), (-18.4, -51.2), (-10.3, -55.6), (10.3, -55.6),
            (17.6, -51.2), (22.2, -46.8), (22.2, 46.8), (17.6, 51.2),
            (10.3, 55.6), (-10.3, 55.6), (-18.4, 51.2), (-23.4, 46.8)]
    m.cap(ring[::-1], 12.2, SOFFIT)
    tray(m, ring, 12.2, 16.25, WALL, WHITE, DECK)
    # Five slits over every sunshade bay on both long sides.
    for side, x in ((-1, -23.4), (1, 22.2)):
        for i in range(BAYS):
            y = -BAYS*PITCH/2+(i+.5)*PITCH
            for k in range(5):
                t = y+(k-2)*1.28
                on = (i*7+k*3+(side > 0)*4) % 17 == 2
                a, b = (t+.26, t-.26) if side < 0 else (t-.26, t+.26)
                px = x+side*.06
                m.quad((px, a, 13.15), (px, b, 13.15), (px, b, 15.75), (px, a, 15.75),
                       GLOW if on else SLIT)


def roof(m):
    z = 16.25
    spine = [(-7.5, -47), (7.5, -47), (10.5, -44), (10.5, 41), (6.2, 46.2),
             (-3.4, 46.2), (-7.5, 42)]
    tray(m, spine, z, 19.55, SPINE, WHITE, SPINE_DECK, .4)
    # White raised roof at the Geylang Road end, plant court at the other.
    m.box(.4, -22, 19.55, 12.2, 27, 1.75, PALE, top="eceae4", bottom=False)
    m.box(-1.8, 33.5, 19.55, 6.6, 6.2, 1.6, WHITE, top="eceae4", bottom=False)
    m.box(6.6, 27, 19.55, 5.2, 9, 1.2, SHADE, bottom=False)
    # Dark glazed gutter beside the spine, then the west terrace.
    m.box(-10.2, 0, z, 3.4, 84, .5, SOFFIT, top=DARK, bottom=False)
    m.box(15.2, 27.5, z, 6.4, 8.2, 2.1, WHITE, top="eceae4", bottom=False)
    m.box(15.2, -30, z, 5.0, 12, 1.5, SHADE, bottom=False)
    for i in range(6):
        m.box(-17.7, -37.5+15*i, z, 2.6, 4.2, .85, SHADE, bottom=False)
    x, y = HX, HY                       # condensers on the northeast drum
    for u, v in ((-3.2, 1.4), (0, 2.1), (3.1, .8), (1.2, -2.6)):
        m.box(x+u, y+v, 17.45, 2.1, 1.5, .95, STEEL, bottom=False)
    for i in range(5):
        m.box(2.5, -3+i*4.5, 19.55, 3, 2, 1.0, STEEL, bottom=False)
    if m.detail:
        for i in range(8):
            m.box(.4, -33.5+i*3.3, 21.3, 11.6, .16, .12, SHADE, bottom=False)
        for i in range(12):
            m.box(-10.2, -38.5+7*i, 16.75, 3.4, .22, .1, STEEL, bottom=False)


def build(m):
    m.box(0, 0, .02, 57.4, 132.2, .07, pavers("bdb3a4"), bottom=False)
    for sx in (-1, 1):
        for sy in (-1, 1):
            drum(m, sx, sy)
    for s in (-1, 1):
        entrance(m, s)
    west(m)
    east(m)
    top_floor(m)
    roof(m)
    for x in (-3.6, 3.6):
        m.tree(x, -63.7, .09, 6.5, "palm")
    for y in (-60.9, 60.9):
        m.light(0, y, 3.4, 7, "ffd39a")
