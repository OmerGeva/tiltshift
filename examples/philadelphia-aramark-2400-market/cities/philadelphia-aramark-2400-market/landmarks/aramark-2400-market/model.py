"""2400 Market Street, a 1920s motor plant with five glass floors above it."""
from art import ashlar, brick, clear_glass, glass, metal, standing_seam, warm

# Survey axes. U runs across the block and V along the river, both in metres.
# The model turns about the middle of the plan.
CU, CV = 16, 34


def q(points):
    return [(u-CU, v-CV) for u, v in points]


FOOT = [(-13.4, -34), (38.1, -34), (38.1, -17), (41.3, -17), (41.3, 69.5), (46, 69.5),
        (46, 102.5), (-4.1, 102.5), (-4.1, 0), (-13.4, 0)]
LOT = [(-15.2, -37), (39.2, -37), (39.2, -18), (42.2, -18), (42.2, 69.2), (46.3, 69.2), (46.3, 103.6), (45.2, 103.6),
       (45.2, 108), (37, 108), (37, 103.6), (-5.4, 103.6), (-8.4, 77), (-12, 50),
       (-16.2, 20), (-16.8, 0), (-16.8, -18), (-15.2, -18)]

PLACE = dict(name="2400 Market Street", at=[-75.17935092, 39.9535789],
             group="attraction", angle=-9.3, view=[-2, 0, 17, 17.1, 61, 52],
             replace=[[list(p) for p in q(FOOT)]],
             lot=dict(ground=[list(p) for p in q(LOT)], surface="plaza"))

BRICK = brick("8f9496")
STONE = ashlar("c9c8c0")
BLACK = metal("262b30")
SPANDREL = metal("30363b")
SCREEN = standing_seam("23272b")
WOOD = "b06f3c"
GLASS = glass("4d7f8e")
LOWER = glass("3c5f6b")
MULLION = metal("2b3a41")
ROOF = "e4e4de"
PAVER = "b9b6ac"
UNIT = metal("c3c7c7")
FAN = metal("6b7274")

# Heights over the Market Street deck. The slabs come from the terrace returns.
OLD, L6, L7, L8, L9, TOP = 17.4, 21.9, 26.5, 31.0, 35.55, 40.45
PARAPET, CREST = 41.7, 47.65

F5 = [(-13.4, -34), (38.1, -34), (38.1, 69.5), (46, 69.5), (46, 102.5), (0, 102.5), (0, 0), (-13.4, 0)]
F6 = F5[:6]+[(0, 53.6), (4.9, 53.6), (4.9, 15.3), (0, 15.3), (0, 0), (-13.4, 0)]
F7 = [(4.9, -34), (38.1, -34), (38.1, 69.5), (46, 69.5), (46, 102.5), (0, 102.5), (0, 69), (4.9, 69)]
F8 = [(0, -34)]+F5[1:6]+[(0, 53.6), (4.9, 53.6), (4.9, 15.3), (0, 15.3)]
F9 = [(4.9, -25.6), (38.1, -25.6), (38.1, 69.5), (46, 69.5), (46, 86.7), (24.3, 86.7),
      (24.3, 102.5), (0, 102.5), (0, 86), (4.9, 86)]
# End walls of the stacked boxes are lined in timber.
TIMBER = {(6, 53.6), (6, 15.3), (7, 69), (8, 53.6), (8, 15.3)}


def grow(ring, d):
    """Offset an axis-aligned counterclockwise ring outward."""
    out = []
    n = len(ring)
    for i, (x, y) in enumerate(ring):
        px, py = ring[i-1]
        nx, ny = ring[(i+1) % n]
        sign = lambda t: (t > 1e-6)-(t < -1e-6)
        ax, ay = sign(x-px), sign(y-py)
        bx, by = sign(nx-x), sign(ny-y)
        out.append((x+d*(ay+by), y-d*(ax+bx)))
    return out


def solid(face, s0, s1, z0, z1, back, front, tint, side=None, ends=(True, True), top=None, under=None):
    """A box fixed to a wall, with only the faces that can be seen."""
    m, p = face.model, face.pt
    m.quad(p(s0, z0, front), p(s1, z0, front), p(s1, z1, front), p(s0, z1, front), tint)
    if ends[0]:
        m.quad(p(s0, z0, back), p(s0, z0, front), p(s0, z1, front), p(s0, z1, back), side or tint)
    if ends[1]:
        m.quad(p(s1, z0, front), p(s1, z0, back), p(s1, z1, back), p(s1, z1, front), side or tint)
    if top:
        m.quad(p(s0, z1, front), p(s1, z1, front), p(s1, z1, back), p(s0, z1, back), top)
    if under:
        m.quad(p(s0, z0, back), p(s1, z0, back), p(s1, z0, front), p(s0, z0, front), under)


def occupied(a, b, c):
    """Repeatable room lighting, the same at both levels of detail."""
    n = (a*374761+b*668265+c*974711+91) & 0xffffff
    n = ((n ^ (n >> 11))*48271) & 0xffffff
    return ((n ^ (n >> 9)) % 100) < 15


def rooms(face, key, floor, s0, s1, z, h, out, pitch=4.3, tint="7fa3a6"):
    n = max(1, round((s1-s0)/pitch))
    w = (s1-s0)/n
    for i in range(n):
        if occupied(i, floor, key):
            face.panel(s0+w*(i+.5), z, w-.32, h, warm(tint), out)


def band(m, ring, z0, z1, out=.16, inner=None):
    """Black slab edge around a floor, or a parapet if it has an inner face."""
    outer = grow(ring, out)
    m.sides(outer, z0, outer, z1, BLACK)
    m.cap(outer, z1, BLACK, holes=(grow(ring, inner or -.02),))
    if m.detail:
        for (a, b), (c, d) in zip(zip(ring, ring[1:]+ring[:1]), zip(outer, outer[1:]+outer[:1])):
            m.quad((*b, z0), (*a, z0), (*c, z0), (*d, z0), BLACK)


def ribbon(m, number, plan, z0, z1, cap):
    ring = q(plan)
    m.prism(ring, z0, z1, GLASS, cap=cap)
    high = z1 if number < 9 else TOP
    if number < 9:
        band(m, ring, z1-1.08, z1+.12)
    for j, face in enumerate(m.walls(ring)):
        a, b = plan[j], plan[(j+1) % len(plan)]
        if a[1] == b[1] and (number, a[1]) in TIMBER:
            face.panel(face.length/2, z0+.12, face.length, high-z0-1.2, WOOD, .04)
            continue
        rooms(face, j+3, number, .25, face.length-.25, z0+.3, high-z0-1.5, .04)
        if m.detail:
            n = max(1, round(face.length/1.55))
            for i in range(1, n):
                face.panel(face.length*i/n, z0+.12, .085, high-z0-1.2, MULLION, .07)


def frame(m, a, b, piers, key, start=0, stop=None):
    """Retained concrete frame. Painted brick piers in front of recessed windows."""
    face = m.wall(*q([a, b]))
    stop = face.length if stop is None else stop
    deep = -.95
    face.panel((start+stop)/2, 0, stop-start, OLD, LOWER, deep)
    for i, s in enumerate(piers):
        w = 1.42
        ends = (s-w/2 > .06, s+w/2 < face.length-.06)
        solid(face, s-w/2, s+w/2, 4.75, OLD-1, deep, 0, BRICK, WOOD, ends)
        solid(face, s-w/2-.06*ends[0], s+w/2+.06*ends[1], 0, 4.75, deep, .07, STONE, STONE, ends, STONE)
        if m.detail:
            face.panel(s, 3.72, .74, .74, ashlar("b1b0a8"), .11)
    solid(face, start, stop, OLD-1, OLD, deep, 0, BRICK, ends=(False, False), under=WOOD)
    for i, (s, t) in enumerate(zip(piers, piers[1:])):
        s, t = s+.71, t-.71
        for f, z in enumerate((4.15, 8.4, 12.5)):
            solid(face, s, t, z, z+.95, deep, -.24, SPANDREL, ends=(False, False), top=SPANDREL,
                  under=SPANDREL if m.detail else None)
            rooms(face, key+i, f+2, s, t, z+1.05, 2.95, deep+.05, 3.4, "78959a")
        if occupied(i, 1, key) or i % 3 == 1:
            face.panel((s+t)/2, .45, (t-s)*.62, 3.1, warm("8e9a92"), deep+.05)
        if m.detail:
            for k in range(1, 4):
                face.panel(s+(t-s)*k/4, 0, .1, OLD-1, MULLION, deep+.08)


def corner(m):
    """Glazed corner by the Chestnut Street bridge."""
    ring = q([(-13.4, -34), (-5.4, -34), (-5.4, -26), (-13.4, -26)])
    m.sides(ring, 0, ring, OLD, GLASS)
    for z in (4.15, 8.4, 12.5, 16.35):
        band(m, ring, z, z+1.05)
    for j in (0, 3):
        face = m.wall(ring[j], ring[(j+1) % 4])
        for f, z in enumerate((.3, 5.4, 9.6, 13.7)):
            rooms(face, j+8, f, .2, 7.8, z, 2.55, .04, 2.6)
            if m.detail:
                for k in range(1, 5):
                    face.panel(1.6*k, z-.2, .085, 2.95, MULLION, .07)


def portal(m):
    """Triple-height timber entrance facing the river walk."""
    back, x = m.wall(*q([(4, 50.2), (4, 19.5)])), 8.1
    s = back.length/2
    back.panel(s, 0, back.length, 15.4, LOWER, 0)
    for f, z in enumerate((4.15, 8.4, 12.5)):
        solid(back, 0, back.length, z, z+.95, 0, .3, SPANDREL, ends=(False, False), top=SPANDREL, under=SPANDREL)
        rooms(back, 5, f+1, .3, back.length-.3, z+1.05, 1.8 if f == 2 else 3.1, .05, 3.8)
    rooms(back, 7, 0, .3, back.length-.3, .3, 3.6, .05, 3.8, "95a099")
    solid(back, s-8.5, s+4.5, 4.05, 4.6, 0, 6.4, BLACK, top=BLACK, under=WOOD)
    if m.detail:
        for k in range(1, 20):
            back.panel(back.length*k/20, 0, .1, 15.4, MULLION, .09)
    for a, b in (((-4.1, 50.2), (4, 50.2)), ((4, 19.5), (-4.1, 19.5))):
        m.wall(*q([a, b])).panel(x/2, 0, x, 15.4, WOOD, 0)
    front = m.wall(*q([(-4.1, 50.2), (-4.1, 19.5)]))
    solid(front, 0, front.length, 15.4, OLD, -x, .1, BLACK, ends=(False, False), under=WOOD)
    for s in (6, 15.3, 24.6):
        m.light(*front.xy(s, -2.5), 4, 8.5, "ffc88c")


def base(m):
    step = lambda n, length: [.71+(length-1.42)*i/n for i in range(n+1)]
    frame(m, (-13.4, -34), (38.1, -34), [8.75+i*42.04/5 for i in range(6)], 1, 8)
    frame(m, (38.1, -34), (38.1, 69.5), step(12, 103.5), 3)
    frame(m, (38.1, 69.5), (46, 69.5), step(1, 7.9), 5)
    frame(m, (46, 69.5), (46, 102.5), step(4, 33), 6)
    frame(m, (46, 102.5), (-4.1, 102.5), step(6, 50.1), 8)
    frame(m, (-4.1, 102.5), (-4.1, 50.2), [.71+i*7.75 for i in range(7)]+[51.59], 10)
    frame(m, (-4.1, 19.5), (-4.1, 0), [.71, 6.2, 14.2, 18.79], 12)
    frame(m, (-4.1, 0), (-13.4, 0), step(1, 9.3), 14)
    frame(m, (-13.4, 0), (-13.4, -34), [.71, 8.9, 17.1, 25.25], 16, 0, 26)
    corner(m)
    portal(m)
    m.cap(q([(-4.1, 0), (0, 0), (0, 102.5), (-4.1, 102.5)]), OLD, PAVER)
    # Low service range along 24th Street.
    side = q([(38.1, -17), (41.3, -17), (41.3, 69.5), (38.1, 69.5)])
    m.prism(side, 0, 4.8, metal("4a5055"), cap="8b8d89")
    face = m.wall(side[1], side[2])
    for i in range(10):
        s = 4.33+i*8.65
        face.panel(s, .1, 5.6, 3.5, metal("6d7376") if i % 3 else LOWER, .05)
        if m.detail:
            for z in (.95, 1.8, 2.65):
                face.panel(s, z, 5.6, .07, MULLION, .08)
    # Market Street vestibule and the Chestnut Street canopy.
    x, y = q([(41.1, 104.95)])[0]
    m.box(x, y, 0, 6.2, 4.4, 3.2, LOWER, top=False, bottom=False)
    m.box(x, y, 3.2, 6.8, 4.9, .42, BLACK)
    m.light(x, y+2.6, 2.7, 5, "ffcf98")
    x, y = q([(8, -35.1)])[0]
    m.box(x, y, 4.85, 24, 2.3, .32, BLACK)


def upper(m):
    ribbon(m, 5, F5, OLD, L6, PAVER)
    ribbon(m, 6, F6, L6, L7, PAVER)
    ribbon(m, 7, F7, L7, L8, BLACK)
    ribbon(m, 8, F8, L8, L9, PAVER)
    ribbon(m, 9, F9, L9, TOP, ROOF)
    band(m, q(F9), TOP-.75, PARAPET, .16, -.34)
    inner = grow(q(F9), -.34)
    m.sides(inner[::-1], TOP, inner[::-1], PARAPET, BLACK)
    # Timber soffits and slim columns at the cut-out terraces.
    for v0, v1 in ((-34, 15.3), (53.6, 69)):
        a, b, c, d = q([(0, v0), (4.9, v0), (4.9, v1), (0, v1)])
        z = L8-.03
        m.quad((*a, z), (*d, z), (*c, z), (*b, z), WOOD)
        n = 6 if v0 < 0 else 2
        for i in range(n):
            x, y = q([(.7, v0+(v1-v0)*(i+.5)/n)])[0]
            m.box(x, y, L7, .42, .42, L8-L7, BLACK, top=False, bottom=False)
        m.light(*q([(2.4, (v0+v1)/2)])[0], L8-.7, 6, "ffc88c")


def guard(m, points, z):
    for a, b in zip(points, points[1:]):
        a, b = q([a, b])
        m.quad((*a, z), (*b, z), (*b, z+1.05), (*a, z+1.05), clear_glass("a8ccd2"))
        m.wire((*a, z+1.1), (*b, z+1.1), .035, MULLION)


def terraces(m):
    # Seating deck above the southwest block, with its open pergola.
    posts = [(-12.5, -23.2), (-8.9, -23.2), (-8.9, -10.1), (-12.5, -10.1)]
    for p in q(posts+[(-12.5, -16.6), (-8.9, -16.6)]):
        m.box(*p, L7, .26, .26, 3.55, BLACK, top=False, bottom=False)
    x, y = q([(-10.7, -16.65)])[0]
    n = 17 if m.detail else 5
    for i in range(n):
        m.box(x, y-6.6+13.2*i/(n-1), 30.05, 4.1, .16 if m.detail else .5, .18, WOOD)
    for dx in (-1.9, 1.9):
        m.box(x+dx, y, 29.82, .24, 13.6, .3, BLACK)
    m.light(x, y, 29.4, 6.5, "ffc88c")
    if not m.detail:
        return
    for i in range(6):
        for u in (-6.3, -3):
            a, b = q([(u, -30.5+i*5.4)])[0]
            m.box(a, b, L7, 1.6, .9, .72, WOOD, bottom=False)
    for i in range(4):
        a, b = q([(-4.6, -27.8+i*7)])[0]
        m.box(a, b, L7, .8, 3.2, .65, metal("4f5654"), top="5f7a4b", bottom=False)
    guard(m, [(0, -.2), (-13.2, -.2), (-13.2, -33.8), (0, -33.8)], L7+.1)
    guard(m, [(-3.9, 102.3), (-3.9, .2)], OLD+.02)
    guard(m, [(.2, 53.4), (.2, 15.5)], L6+.1)
    guard(m, [(.2, 85.8), (.2, 53.8)], L9+.1)
    guard(m, [(.2, 15.1), (.2, -33.8), (37.9, -33.8), (37.9, -25.8)], L9+.1)
    guard(m, [(45.8, 87), (45.8, 102.3), (24.6, 102.3)], L9+.1)


def block(m, u0, u1, v0, v1, top, tint, cap=None, z=TOP):
    x, y = q([((u0+u1)/2, (v0+v1)/2)])[0]
    m.box(x, y, z, u1-u0, v1-v0, top-z, tint, top=cap, bottom=False)


def dish(m, u, v, z, r):
    x, y = q([(u, v)])[0]
    m.box(x, y, z, .16, .16, 1.3, UNIT, top=False, bottom=False)
    top = z+1.3
    m.beam((x, y, top+.35), (x-.3*r, y-.75*r, top+.35+.55*r), .12, metal("e2e4e1"), 10 if m.detail else 6, r)


def rooftop(m):
    # An open louvred screen, seen from both sides.
    outer = q([(9.6, -17.4), (33.3, -17.4), (33.3, 78.7), (9.6, 78.7)])
    inner = grow(outer, -.45)
    m.sides(outer, TOP, outer, CREST, SCREEN)
    m.sides(inner[::-1], TOP, inner[::-1], CREST, SCREEN)
    m.cap(outer, CREST, BLACK, holes=(inner,))
    # Four blank sign panels. Nothing is written on them.
    for face, s, w in ((m.wall(outer[3], outer[0]), 45.7, 24.6), (m.wall(outer[1], outer[2]), 50.3, 24.6),
                       (m.wall(outer[0], outer[1]), 11.8, 6.6), (m.wall(outer[2], outer[3]), 12.6, 6.6)):
        solid(face, s-w/2, s+w/2, 42.6, 46.2, .02, .75, metal("343a3f"), top=BLACK, under=BLACK)
        if m.detail:
            for z in (42.6, 46.06):
                face.panel(s, z, w, .14, UNIT, .79)
    # Lift overruns, then air handlers and the cooling tower.
    for u0, u1, v0, v1, top in ((18, 29.8, 47.3, 57, 46.75), (18, 29.8, 57, 62.2, 45.6),
                                (18, 29.8, 2.1, 23.2, 46.35), (27, 32.1, 69.9, 78, 46.3)):
        block(m, u0, u1, v0, v1, top, "b9bbb6", ROOF)
    for u0, u1, v0, v1, top in ((16.3, 27.5, 63.7, 68, 45.1), (16, 26.9, -4.7, -.6, 44.25),
                                (11.6, 15.9, 27.1, 35.6, 44.2)):
        block(m, u0, u1, v0, v1, top, UNIT, metal("d7d9d6"))
        if m.detail:
            for i in range(4):
                a = (i+.5)/4
                u, v = (u0+(u1-u0)*a, (v0+v1)/2) if u1-u0 > v1-v0 else ((u0+u1)/2, v0+(v1-v0)*a)
                m.column(*q([(u, v)])[0], top, .8, .22, FAN, 8)
    block(m, 19.1, 28.4, 30.6, 38.5, 43.9, metal("6f7f78"), metal("81928a"))
    if m.detail:
        for i in range(1, 9):
            block(m, 19.1, 28.4, 30.6+i*.88, 30.7+i*.88, 44.02, FAN, z=43.9)
    # Long ranks of condensers, one mass per rank when seen from afar.
    for u0, u1, v0, v1 in ((10.7, 14, 39.5, 76.8), (10.7, 16, 6, 20), (10.7, 14.4, -15.5, 5),
                           (30.1, 32.4, 46.5, 67.5), (30.3, 32.4, -14, 17.5), (15.4, 29.4, -10.3, -7.4),
                           (24.4, 29.4, -16, -12)):
        if not m.detail:
            block(m, u0, u1, v0, v1, 42.6, FAN)
            continue
        across = u1-u0 > 4 and v1-v0 < 5
        n = round(((u1-u0) if across else (v1-v0))/1.9)
        for i in range(n):
            a, b = i/n, (i+.66)/n
            if across:
                block(m, u0+(u1-u0)*a, u0+(u1-u0)*b, v0, v1, 43.1, UNIT, FAN)
            else:
                block(m, u0, u1, v0+(v1-v0)*a, v0+(v1-v0)*b, 43.1, UNIT, FAN)
    # Dishes stand on the north screen, and one larger dish on the south overrun.
    for u in (11.2, 13.4, 15.6, 18.3):
        dish(m, u, 78.4, CREST, .85)
    dish(m, 21.4, 7, 46.35, 1.35)
    x, y = q([(17, 78.4)])[0]
    m.box(x, y, CREST, .14, .14, 3.3, UNIT, bottom=False)


def promenade(m):
    if not m.detail:
        return
    edge = [(-5.1, 102), (-8.1, 77), (-11.7, 50), (-15.9, 20), (-16.4, 0), (-16.4, -17.6)]
    for a, b in zip(edge, edge[1:]):
        a, b = q([a, b])
        for z in (.55, 1.08):
            m.wire((*a, z), (*b, z), .03, MULLION)
        n = max(1, round(((a[0]-b[0])**2+(a[1]-b[1])**2)**.5/3))
        for i in range(n):
            t = i/n
            p = (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t)
            m.wire((*p, 0), (*p, 1.1), .035, MULLION)
    for u, v in ((-7, 41), (-6.9, 28.3), (-8, 17.4), (-7, 1.8), (-6, 54.5)):
        x, y = q([(u, v)])[0]
        m.box(x, y, 0, 1.9, 2.4, .7, WOOD, top="5f7a4b", bottom=False)
        m.tree(x, y, .65, 2.7)
    for i in range(6):
        x, y = q([(-11.3-.55*(i > 2), 36-i*5.2)])[0]
        m.box(x, y, 0, .8, 3.6, .48, WOOD, angle=.12*(-1)**i, bottom=False)


def build(m):
    base(m)
    upper(m)
    terraces(m)
    rooftop(m)
    promenade(m)
