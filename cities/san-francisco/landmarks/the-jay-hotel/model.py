"""The Jay hotel, 433 Clay Street. Local survey measurements in metres. See source.json.

Local +X runs toward Battery Street, +Y toward Clay Street. The street is at Z 0.
"""
from art import edges, glass, lit, metal, pavers, warm, window

PLACE = dict(
    name="The Jay Hotel", at=[-122.4006756, 37.794726], angle=9.2,
    group="building", order=265, view=[0, -2, 36, 18.15, 57, 204], detail=54,
    replace=[[[24.7, -14.8], [24.2, 14.0], [13.7, 15.7], [-12.5, 15.7],
              [-18.2, 13.8], [-24.9, 13.7], [-24.8, -14.5], [15.6, -16.5]]])

CONCRETE = "cdc6ba"
SHADE = "b5aea2"
SEAM = "a19b90"
SOFFIT = "8d877e"
SLOT = "55534f"
PANE = glass("35434b")
DECK = "b0a79c"
WHITE = "d9d6cf"

# Eight sawtooth bays. The southern line steps back toward Battery Street.
X = [-20.31, -16.06, -11.81, -7.56, -3.31, .94, 5.19, 9.5, 13.8]
SOUTH = [-14.3, -14.3, -14.3, -12.94, -11.44, -10.0, -8.56, -7.06]
UPPER = [-13.0, -13.0, -11.8, -10.45, -9.0, -7.5, -6.05, -4.3]
TOOTH = 1.25
NORTH_IN, NORTH_OUT = 11.05, 12.65
FLOOR, FIRST = 3.04, 16.6       # parapet pitch, top of the lowest balcony
ROOF, TOP = 76.5, 77.45
PODIUM = 8.1
INSET = 1.2


def rail_top(i):
    return FIRST + FLOOR * i


def inward(ring, d):
    """Mitred inset of a counterclockwise ring."""
    out = []
    n = len(ring)
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = ring[i-1], ring[i], ring[(i+1) % n]
        ux, uy, vx, vy = bx-ax, by-ay, cx-bx, cy-by
        p, q = (ux*ux+uy*uy)**.5, (vx*vx+vy*vy)**.5
        nx, ny, kx, ky = -uy/p, ux/p, -vy/q, vx/q
        s = d / max(.35, 1 + nx*kx + ny*ky)
        out.append((bx+(nx+kx)*s, by+(ny+ky)*s))
    return out


def face(m, a, b, z, top, tint, out=0., s=0., e=1.):
    """Vertical face whose outside lies to the right of A to B."""
    dx, dy = b[0]-a[0], b[1]-a[1]
    n = (dx*dx+dy*dy)**.5
    ox, oy = dy/n*out, -dx/n*out
    p = (a[0]+dx*s+ox, a[1]+dy*s+oy)
    q = (a[0]+dx*e+ox, a[1]+dy*e+oy)
    m.quad((*p, z), (*q, z), (*q, top), (*p, top), tint)


def parapet(m, ring, z, top, tint, d=.3):
    inner = inward(ring, d)
    for (a, b), (c, e) in zip(edges(ring), edges(inner)):
        m.quad((*a, top), (*b, top), (*e, top), (*c, top), tint)
        m.quad((*e, z), (*c, z), (*c, top), (*e, top), tint)


def balcony(m, a, b, c, i, inner):
    """Two exposed sides A-B-C. INNER closes the slab at the room wall."""
    top = rail_top(i)
    low, slab = top-1.35, top-1.05
    face(m, a, b, low, top, CONCRETE)
    face(m, b, c, low, top, SHADE)
    if not m.detail:
        return
    ring = [a, b, c] + inner
    m.cap(ring[::-1], low, SOFFIT)
    m.cap(ring, slab, DECK)
    # Back of the thin parapet and its cap.
    dx, dy = b[0]-a[0], b[1]-a[1]
    n = (dx*dx+dy*dy)**.5
    ox, oy = -dy/n*.18, dx/n*.18
    p, q = (a[0]+ox, a[1]+oy), (b[0]+ox, b[1]+oy)
    m.quad((*a, top), (*b, top), (*q, top), (*p, top), CONCRETE)
    m.quad((*q, slab), (*p, slab), (*p, top), (*q, top), SHADE)
    for k in range(8):
        s = .13 + k*.103
        face(m, a, b, slab+.17, top-.17, SLOT, .045, s, s+.042)


def occupied(i, j, side):
    return (i*37 + j*53 + side*29 + i*j*11) % 23 in (0, 5, 9, 14)


def room(m, a, b, i, j, side):
    """Glass wall details for one guest room, one storey above parapet I-1."""
    z = rail_top(i)-1.0
    if occupied(i, j, side):
        s = .12 if (i+j) % 2 else .53
        face(m, a, b, z+.1, z+2.45, window("6e675b"), .06, s, s+.33)
    if m.detail:
        face(m, a, b, z, z+2.6, metal("6f7373"), .09, .485, .505)


def roof_outline():
    ring = [(-25.2, -15.6), (X[0], -15.6)]
    for j in range(8):
        ring += [(X[j], UPPER[j]), (X[j+1], UPPER[j]-TOOTH)]
    ring += [(13.8, -2.5), (17.8, -2.5), (18.9, 1.1), (17.8, 1.1), (17.8, 2.4),
             (18.9, 2.4), (17.8, 6.1), (18.9, 9.25), (16.75, 9.25), (16.1, 11.3),
             (13.8, 11.3)]
    for j in reversed(range(8)):
        ring += [(X[j+1], NORTH_OUT), (X[j], NORTH_IN)]
    return ring + [(X[0], 12.75), (-25.2, 12.75)]


def seams(m, a, b, z=PODIUM, top=ROOF, last=20):
    if m.detail:
        for i in range(last+1):
            h = rail_top(i)-1.3
            if z < h < top:
                face(m, a, b, h, h+.09, SEAM, .035)


def concrete(m, a, b, z, top, tint=CONCRETE, joints=True):
    face(m, a, b, z, top, tint)
    if joints:
        seams(m, a, b, z, top)


def north(m):
    for j in range(8):
        # Counterclockwise around the block, so this side runs west.
        a, b = (X[j+1], NORTH_OUT), (X[j], NORTH_IN)
        c = (X[j+1], NORTH_OUT-INSET)
        d = (X[j], NORTH_IN-INSET)
        face(m, c, d, PODIUM, ROOF, PANE)
        for i in range(20):
            top = rail_top(i)
            low, slab = top-1.35, top-1.05
            face(m, a, b, low, top, CONCRETE)
            face(m, (X[j+1], NORTH_IN), a, low, top, SHADE)
            if m.detail:
                m.cap([b, d, c, a], low, SOFFIT)     # seen from below
                m.cap([a, b, d, c], slab, DECK)
                p, q = (a[0], a[1]-.19), (b[0], b[1]-.19)
                m.quad((*a, top), (*b, top), (*q, top), (*p, top), CONCRETE)
                m.quad((*q, slab), (*p, slab), (*p, top), (*q, top), SHADE)
                for k in range(8):
                    s = .13+k*.103
                    face(m, a, b, slab+.17, top-.17, SLOT, .045, s, s+.042)
            room(m, c, d, i, j, 0)
        face(m, a, b, ROOF-1.0, TOP, CONCRETE)
        m.cap([b, d, c, a], ROOF-1.0, SOFFIT)
        face(m, (X[j+1], NORTH_IN), a, ROOF-1.0, TOP, SHADE)
        # Party walls stay behind the balcony tips.
        y0, y1 = NORTH_IN-INSET, NORTH_OUT-INSET+.35
        m.box(X[j+1]-.16, (y0+y1)/2, PODIUM, .3, y1-y0, ROOF-1-PODIUM, SHADE,
              top=False, bottom=False)


def south(m):
    for j in range(8):
        x0, x1 = X[j], X[j+1]
        y, u, last = SOUTH[j], UPPER[j], 19-j
        a, b = (x0, y), (x1, y-TOOTH)
        d, c = (x0, y+INSET), (x1, y-TOOTH+INSET)
        terrace = rail_top(last)-1.05
        next_low = SOUTH[j+1] if j < 7 else -5.5
        next_up = UPPER[j+1] if j < 7 else -2.5
        face(m, d, c, PODIUM, terrace, PANE)
        for i in range(last+1):
            balcony(m, a, b, (x1, y), i, [c, d])
            if i < last:
                room(m, d, c, i, j, 1)
        # Private terrace on the last balcony slab.
        p, q = (x0, u), (x1, u-TOOTH)
        m.cap([a, b, q, p], terrace, DECK)
        # Glass bays set back above it, one storey longer at every step.
        face(m, p, q, terrace, ROOF-1, PANE, -.28)
        for i in range(last, 20):
            z = rail_top(i)
            if i > last:
                face(m, p, q, z-1.35, z-.55, CONCRETE)
                if m.detail:
                    pi = (p[0], p[1]+.29)
                    qi = (q[0], q[1]+.29)
                    m.quad((*p, z-.55), (*q, z-.55), (*qi, z-.55), (*pi, z-.55), CONCRETE)
                    m.quad((*pi, z-1.35), (*qi, z-1.35), (*q, z-1.35), (*p, z-1.35), SOFFIT)
            if occupied(i, j, 2):
                s = .1 if i % 2 else .52
                face(m, p, q, z-.5, z+1.6, window("6e675b"), -.2, s, s+.36)
            if m.detail:
                face(m, p, q, z-.55, z+1.69, metal("6f7373"), -.18, .485, .505)
        face(m, p, q, ROOF-1, TOP, CONCRETE)
        m.quad((p[0], p[1]+.28, ROOF-1), (q[0], q[1]+.28, ROOF-1),
               (*q, ROOF-1), (*p, ROOF-1), SOFFIT)
        # East-facing returns between steps.
        tip = .35 if j == 7 else INSET-.35
        concrete(m, (x1, y-TOOTH+tip), (x1, next_low+INSET), PODIUM, terrace, SHADE, j == 7)
        if tip > .5:
            face(m, (x1-.3, y-TOOTH+tip), (x1, y-TOOTH+tip), PODIUM, terrace, SHADE)
            face(m, (x1-.3, y-TOOTH+INSET+.1), (x1-.3, y-TOOTH+tip), PODIUM, terrace, SHADE)
        concrete(m, q, (x1, max(next_up+.3, q[1]+.4)), terrace-FLOOR, TOP, SHADE, j > 5)
        # The inner faces close the shallow glass recess from the west.
        face(m, (x1, q[1]+.32), q, terrace, ROOF-1, SHADE, .02)
        if not j:
            face(m, (x0, -15.6), (x0, u+.3), terrace, TOP, SHADE)
        if next_low+INSET < u-TOOTH:
            face(m, (x1, next_low+INSET), q, PODIUM, terrace, SHADE)


def ends(m):
    # Plain west shoulder against the adjoining tower.
    for a, b in (((-25.2, 12.75), (-25.2, -15.6)), ((-25.2, -15.6), (X[0], -15.6)),
                 ((X[0], -15.6), (X[0], SOUTH[0]+INSET)),
                 ((X[0], NORTH_IN-INSET), (X[0], 12.75)), ((X[0], 12.75), (-25.2, 12.75))):
        concrete(m, a, b, -2, TOP, joints=abs(a[1]-b[1]) < 1)
    # Folded blank walls toward Battery Street, split by a dark slot.
    low = rail_top(11)-1.05
    concrete(m, (13.8, -5.5), (16.9, -5.5), PODIUM, low+1.05)
    concrete(m, (16.9, -5.5), (17.1, -4.4), PODIUM, low+1.05, SHADE)
    face(m, (17.1, -4.4), (17.8, -2.5), PODIUM, low, PANE)
    m.cap([(13.8, -5.5), (16.9, -5.5), (17.1, -4.4), (18.3, -4.4), (17.8, -2.5), (13.8, -2.5)],
          low, DECK)
    concrete(m, (13.8, -2.5), (17.8, -2.5), low, TOP, SHADE)
    concrete(m, (17.8, -2.5), (18.9, 1.1), PODIUM, TOP)
    concrete(m, (18.9, 1.1), (17.8, 1.1), PODIUM, TOP, SHADE, False)
    face(m, (17.8, 1.1), (17.8, 2.4), PODIUM, TOP, "46484a")
    concrete(m, (17.8, 2.4), (18.9, 2.4), PODIUM, TOP, SHADE, False)
    concrete(m, (18.9, 2.4), (17.8, 6.1), PODIUM, TOP)
    face(m, (17.8, 6.1), (16.75, 9.25), PODIUM, ROOF-1, PANE)
    concrete(m, (16.75, 9.25), (16.1, 11.3), PODIUM, TOP)
    concrete(m, (16.1, 11.3), (13.8, 11.3), PODIUM, TOP)
    for i in range(21):
        top = rail_top(i) if i < 20 else TOP
        z = top-1.35
        if i < 12:
            tri = [(17.1, -4.4), (18.3, -4.4), (17.8, -2.5)]
            face(m, tri[0], tri[1], z, top, SHADE)
            face(m, tri[1], tri[2], z, top, CONCRETE)
            if m.detail:
                m.cap(tri[::-1], z, SOFFIT)
                m.cap(tri, z+.3, DECK)
        tri = [(17.8, 6.1), (18.9, 9.25), (16.75, 9.25)]
        face(m, tri[0], tri[1], z, top, CONCRETE)
        face(m, tri[1], tri[2], z, top, SHADE)
        if m.detail:
            m.cap(tri[::-1], z, SOFFIT)
            if i < 20:
                m.cap(tri, z+.3, DECK)
        if i < 20 and occupied(i, 3, 3):
            face(m, tri[0], tri[2], z+.4, z+2.7, window("6e675b"), .06, .2, .75)


def plant(m):
    ring = roof_outline()
    m.cap(ring, ROOF, DECK)
    parapet(m, ring, ROOF, TOP, CONCRETE)
    # The three-level mechanical penthouse echoes the southern sawtooth.
    core = [(-25.2, -5.8), (-3.2, -5.8), (-3.2, 2.5), (-25.2, 2.5)]
    wing = [(-25.2, -12.1), (-20.3, -12.1), (-16.06, -13.0), (-16.06, -10.5), (-11.81, -11.7),
            (-11.81, -9.1), (-7.56, -10.3), (-7.56, -7.6), (-3.2, -8.8), (-3.2, -5.8), (-25.2, -5.8)]
    m.prism(wing, ROOF, 81.2, CONCRETE, WHITE)
    m.prism(core, ROOF, 82.6, CONCRETE, WHITE)
    m.box(-22.6, 6.35, ROOF, 5.2, 7.7, 4.7, CONCRETE, top=WHITE, bottom=False)
    m.box(-22, 0, 82.6, 1.6, 4, 1, metal("8c8f8e"), bottom=False)
    # Open cooling court with a tan screen and twin-fan unit.
    tan = "b6a587"
    for x, y, w, d in ((-16.2, 6.6, .8, 8), (-7.6, 6.4, .8, 7.8), (-12, 10.2, 7.8, .6)):
        m.box(x, y, ROOF, w, d, 4.7, tan, bottom=False)
    m.box(-12.15, 6.3, ROOF, 4.6, 5.7, 4.8, metal("c5c8c7"), bottom=False)
    for x in (-14.95, -9.0):
        m.box(x, 6.35, 80.5, 2.0, .7, .6, tan)
    # Angled wall just east of the court.
    m.prism([(-7.2, 3.6), (-3, 4.8), (-3, 5.7), (-7.2, 4.5)], ROOF, 81.2, CONCRETE)
    # Pale cabinet beside the penthouse, then the enclosure facing Battery.
    m.box(-.95, -1.65, ROOF, 4.4, 8.3, 3.1, WHITE, bottom=False)
    east = [(10.1, 2.1), (16.5, 2.1), (14.4, 9.6), (12.1, 9.6), (12.1, 8.8), (9.6, 8.8)]
    m.prism(east, ROOF, 78.2, WHITE)
    if m.detail:
        for x, y, z, r in ((-12.15, 7.7, 81.3, 1.12), (-12.15, 4.9, 81.3, 1.12),
                           (-.6, .55, 79.6, .8), (-.6, -2.0, 79.6, .8)):
            m.column(x, y, z, r, .35, metal("666c6e"), 14, cap=metal("3e4548"))
        for x, y, w, d in ((12, 6.8, 1.2, 1.2), (13.7, 5.2, 1, 1.4), (11.8, 4, 1.7, 1),
                           (14.3, 3.4, 1.2, .9)):
            m.box(x, y, 78.2, w, d, .65, metal("6d7375"), bottom=False)
        for x, y in ((3.8, 4.3), (4.8, -1.7), (7.8, 7.5)):
            m.column(x, y, ROOF, .28, .6, WHITE, 8)
        for x, y in ((-18, -6.6), (-14.6, -6.6), (-21.7, -9)):
            m.box(x, y, 81.2, 1, .7, .6, metal("8f9492"), bottom=False)


def podium(m):
    # Glazed street floors under the broad terrace slab.
    base = [(X[0], -14.8), (23.6, -14.8), (23.6, 11.4), (X[0], 11.4)]
    for a, b in list(edges(base))[:3]:
        face(m, a, b, -2, 6.4, PANE)
        face(m, a, b, -2, .55, SHADE, .06)
        face(m, a, b, 3.55, 4.05, CONCRETE, .07)
    slab = [(X[0], -15.8), (-8.7, -15.8), (-8.7, -18), (26.9, -18), (26.9, 15),
            (13.8, 15), (13.8, 12.9), (X[0], 12.9)]
    m.sides(slab, 6.4, slab, 7.8, CONCRETE)
    m.cap(slab, 7.8, "aaa397")
    m.cap(slab[::-1], 6.4, SOFFIT)
    deck = [(X[0], -15.6), (24.1, -15.6), (24.1, 12.7), (X[0], 12.7)]
    m.sides(deck, 7.8, deck, PODIUM, SHADE)
    m.cap(deck, PODIUM, pavers("a99f93"))
    for y in (-16.2, -9.8, -3.4, 3, 9.2, 13.9):
        m.box(25.8, y, -2, 1.1, 1.3, 8.4, CONCRETE, top=False, bottom=False)
    for x in (-7.5, -1, 5.5, 12, 18.8):
        m.box(x, -16.8, -2, 1.3, 1.1, 8.4, CONCRETE, top=False, bottom=False)
    for x in (-19.2, -12.4, 14.6, 20.2):
        m.box(x, 12.05, -2, 1.3, 1.1, 8.4, CONCRETE, top=False, bottom=False)
    # Clay Street entrance frame. The six openings are visible to the survey.
    wood = "987657"
    m.box(.7, 14.6, 6, 26.6, .8, .7, CONCRETE)
    for x in (-12.2, -7.8, -3.5, .8, 5.1, 9.4, 13.4):
        m.box(x, 13.55, 6, .55, 1.3, .7, CONCRETE)
        m.box(x, 14.6, -2, .55, .6, 8, CONCRETE, top=False, bottom=False)
    for s, e in ((.42, .5), (.53, .61)):
        face(m, base[2], base[3], .6, 3.4, warm("d3a777"), .1, s, e)
    for a, b, s, e in ((base[1], base[2], .2, .3), (base[1], base[2], .58, .7),
                       (base[0], base[1], .55, .62), (base[2], base[3], .12, .18)):
        face(m, a, b, .7, 3.4, window("81715d"), .1, s, e)
    # Third-floor rooms facing the terrace.
    for j in (2, 5, 6):
        c, d = (X[j+1], NORTH_OUT-INSET), (X[j], NORTH_IN-INSET)
        face(m, c, d, 8.7, 11.5, window("81715d"), .06, .15, .5)
        d, c = (X[j], SOUTH[j]+INSET), (X[j+1], SOUTH[j]-TOOTH+INSET)
        face(m, d, c, 8.7, 11.5, window("81715d"), .06, .5, .85)
    pavilion = [(5.3, -11.4), (9.9, -12.9), (9.9, -8), (5.3, -8)]
    m.prism(pavilion, PODIUM, 12.4, CONCRETE, DECK)
    face(m, pavilion[0], pavilion[1], 8.5, 11.4, PANE, .06, .08, .92)
    face(m, pavilion[1], pavilion[2], 8.5, 11.4, PANE, .06, .08, .92)
    if not m.detail:
        return
    for a, b in list(edges(base))[:3]:
        n = round(((b[0]-a[0])**2+(b[1]-a[1])**2)**.5/2.15)
        for i in range(1, n):
            face(m, a, b, .55, 6.4, metal("77736b"), .12, i/n-.0025, i/n+.0025)
    for i in range(31):
        x = -3.1+i*.27
        m.box(x, 11.62, 4.1, .09, .3, 2.2, wood, bottom=False)
    # Low clear edge around the outdoor room, planting and seats.
    rim = [(-8, -15.5), (24, -15.5), (24, 12.6), (14.2, 12.6)]
    for a, b in zip(rim, rim[1:]):
        m.beam((*a, 9.15), (*b, 9.15), .045, metal("646967"), 4)
        n = round(((b[0]-a[0])**2+(b[1]-a[1])**2)**.5/2)
        for i in range(n+1):
            t = i/n
            m.box(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, PODIUM, .07, .07, 1.05,
                  metal("646967"), bottom=False)
    for x, y, w, d in ((19.8, 5.3, 1, 3.2), (21.1, -7.4, .9, 5.4), (15.9, -7.7, 2.6, 1.4),
                       (23.1, 2.2, 1, 1), (23.1, -6.8, 1, 1.2)):
        m.box(x, y, PODIUM, w, d, .5, SHADE, bottom=False)
        m.box(x, y, 8.6, w-.2, d-.2, .4, "71805c", bottom=False)
    for x, y in ((21.6, 1.3), (21.6, 8.7)):
        m.box(x, y, PODIUM, 1.3, 1.3, .45, "5b5753", bottom=False)
        m.box(x, y, 8.56, .55, .55, .12, lit("ffb066"), bottom=False)


def build(m):
    podium(m)
    ends(m)
    north(m)
    south(m)
    plant(m)
