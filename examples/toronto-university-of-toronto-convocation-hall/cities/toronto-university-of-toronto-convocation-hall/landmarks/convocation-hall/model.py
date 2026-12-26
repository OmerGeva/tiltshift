"""Convocation Hall, University of Toronto. A domed rotunda with two loggias.

The three apses face the front (-Y) and both flanks. Simcoe Hall adjoins +Y.
Plan rings follow the City of Toronto massing survey. Heights are estimates.
"""
from math import asin, cos, degrees, hypot, pi, radians, sin, tau
from art import ashlar, brick, glass, metal, standing_seam, window

BRICK = brick("ceb27c")
RUSTIC = brick("bf9f6c")
STONE = ashlar("ddd0b6")
TRIM = ashlar("e9dfc8")
SHAFT = "d6c19b"
SHADE = ashlar("b9a888")
FLOOR = ashlar("a9a59c")
ROOF = "b1b2ad"
COPPER = standing_seam("8ab09c")
SEAM = metal("a0c0af")
DRUM = metal("4d5c55")
PANE = glass("3c4852")
LAMP = window("ffd18c")
OAK = "a8642f"
IRON = metal("4b5054")
WHITE = "e4e6e3"

# Heights in metres above the forecourt, judged from storeys and door sizes.
FLOOR_Z, SPRING, FRIEZE, CORNICE, TERRACE = .5, 9.6, 11.15, 11.85, 12.1
ATTIC, ATTIC_TOP, BLOCK_TOP = 15.55, 16.05, 16.75
DOME_Z, DOME_TOP, PEAK = 17., 21.1, 22.7

DOME_R, EYE_R = 16.54, 5.5      # survey ring, and an estimate
HALL_R = 20.                    # attic wall behind the loggias
SIDE_Y = -.7                    # the flank apses sit just forward of centre
LOGGIAS = (-45.85, -134.15)     # middle of each colonnade, degrees
HALF = 30.9


def polar(r, a):
    return r*cos(radians(a)), r*sin(radians(a))


def arc(r, a, b, n):
    return [polar(r, a+(b-a)*i/n) for i in range(n+1)]


def sector(r, inner, a, b, n):
    return arc(r, a, b, n) + arc(inner, b, a, n)


def grow(ring, d):
    """Move every side of a counterclockwise outline outward by d metres."""
    out = []
    for p, q, r in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        u, v = ((b[0]-a[0], b[1]-a[1]) for a, b in ((p, q), (q, r)))
        k, j = hypot(*u), hypot(*v)
        m, n = (u[1]/k, -u[0]/k), (v[1]/j, -v[0]/j)
        s = d/(1+m[0]*n[0]+m[1]*n[1])
        out.append((q[0]+(m[0]+n[0])*s, q[1]+(m[1]+n[1])*s))
    return out


def turned(ring, side):
    """Put a front (-Y) outline on the front, right or left of the hall."""
    if side == 0:
        return ring
    return [(-y, x+SIDE_Y) if side > 0 else (y, -x+SIDE_Y) for x, y in ring]


def pavilion(n):
    """Paired piers with a half-round apse between them. Walls only."""
    t = degrees(asin(.8/3.6))
    bow = [(3.6*cos(radians(a)), -24.9+3.6*sin(radians(a)))
           for a in (-180+t+(180-2*t)*i/n for i in range(n+1))]
    return [(-5.9, -18.5), (-5.9, -25.7), *bow, (5.9, -25.7), (5.9, -18.5)]


def hall(r, side, back, n):
    """The circular attic, squared off where it meets Simcoe Hall."""
    a = degrees(asin(12.1/r))
    return arc(r, 180-a, 360+a, n) + [(side, back), (-side, back)]


def footprint():
    """Outline of the masonry and steps, for the live map."""
    front, right, left = (turned(grow(pavilion(6), .3)[1:-1], s) for s in (0, 1, -1))
    ring = front + arc(25.9, -73, -19, 6) + right
    ring += [(19.2, 6.1), (16.4, 11.6), (16.4, 15.3), (8.7, 15.3), (8.7, 19.6),
             (-8.7, 19.6), (-8.7, 15.3), (-16.4, 15.3), (-16.4, 11.6), (-19.2, 6.1)]
    return ring + left + arc(25.9, -161, -107, 6)


OUTLINE = [[round(x, 2), round(y, 2)] for x, y in footprint()]
# The road passes close to the south apse, so paving ends at the base.
APRON = grow(footprint(), .7)

PLACE = dict(name="Convocation Hall", at=[-79.39544948, 43.66076573], angle=106,
             group="attraction", view=[0, -3, 8, 18.75, 57, -132], detail=60,
             replace=[OUTLINE],
             lot=dict(ground=[[round(x, 2), round(y, 2)] for x, y in APRON], surface="plaza"))


def facing(m, x, y, a, width=4):
    """A short wall centred on x, y that looks along compass angle a."""
    c, s = cos(radians(a)), sin(radians(a))
    return m.wall((x+s*width/2, y-c*width/2), (x-s*width/2, y+c*width/2))


def on_round(m, r, a):
    return facing(m, *polar(r, a), a)


def sash(m, w, z, width, h, on, bars=1, rows=2, frame=.22):
    """Stone frame, pane and glazing bars. The pane stays at a distance."""
    s = w.length/2
    if m.detail:
        w.panel(s, z-frame, width+2*frame, h+2*frame, TRIM, .07)
        w.box(s, z-frame-.12, width+2*frame+.24, .3, .14, STONE, .12)
    w.panel(s, z, width, h, LAMP if on else PANE, .12)
    if m.detail:
        for i in range(1, bars+1):
            w.panel(s-width/2+width*i/(bars+1), z, .09, h, WHITE, .16)
        for i in range(1, rows):
            w.panel(s, z+h*i/rows-.04, width, .08, WHITE, .16)


def disc(m, w, z, rx, rz, tint, out, n):
    s = w.length/2
    pts = [w.pt(s+rx*cos(tau*i/n), z+rz*sin(tau*i/n), out) for i in range(n)]
    for i in range(1, n-1):
        m.tri(pts[0], pts[i], pts[i+1], tint)


def band(m, ring, d, z, top, tint, cap=None):
    m.prism(grow(ring, d), z, top, tint, cap=cap if cap else False)


def moulding(m, ring, base, z, top, tint, cap):
    """A projecting course with a flat underside."""
    out = grow(ring, base)
    m.prism(out, z, top, tint, cap=cap, bottom=True)


def apses(m):
    for side in (0, 1, -1):
        ring = turned(pavilion(14 if m.detail else 8), side)
        m.prism(ring, 0, SPRING, BRICK, cap=False)
        if m.detail:
            band(m, ring, .2, 0, .55, STONE, STONE)
            for i in range(5):
                band(m, ring, .09, .68+i*.52, 1.12+i*.52, RUSTIC)
        else:
            band(m, ring, .09, 0, 3.2, RUSTIC, RUSTIC)
        moulding(m, ring, .2, 3.24, 3.52, STONE, STONE)
        moulding(m, ring, .08, SPRING, FRIEZE, STONE, False)
        moulding(m, ring, .52, FRIEZE, CORNICE, TRIM, TRIM)
        band(m, ring, .12, CORNICE, TERRACE+.18, STONE, ROOF)
        if m.detail:
            band(m, ring, .16, SPRING+.5, SPRING+.6, TRIM, TRIM)
            band(m, ring, .3, FRIEZE-.2, FRIEZE, SHADE)

        # The attic block rises over the piers, set back from the apse.
        block = turned([(-5.4, -18.6), (-5.4, -24.85), (5.4, -24.85), (5.4, -18.6)], side)
        m.prism(block, TERRACE, BLOCK_TOP-.5, BRICK, cap=False)
        moulding(m, block, .45, BLOCK_TOP-.5, BLOCK_TOP-.06, TRIM, TRIM)
        band(m, block, .16, BLOCK_TOP-.06, BLOCK_TOP, STONE, ROOF)
        cx, cy = turned([(0, -21.7)], side)[0]
        m.box(cx, cy, BLOCK_TOP, 4.4, 2., .42, WHITE, angle=side*pi/2, bottom=False)
        a = {0: -90, 1: 0, -1: 180}[side]
        if m.detail:
            band(m, block, .1, TERRACE, TERRACE+.62, STONE, STONE)
            for u in (-3.9, 3.9):
                x, y = turned([(u, -24.85)], side)[0]
                w = facing(m, x, y, a)
                w.box(2, 13.2, 1.45, .16, 2.35, STONE, .06)
                w.box(2, 13.55, .85, .16, 1.6, SHADE, .16)
        # Two windows look out from each apse. A blank wall lies between.
        x, y = turned([(0, -28.5)], side)[0]
        w = facing(m, x, y, a)
        if m.detail:
            w.panel(2, 3.52, 2.75, 6.08, STONE, .05)
            w.box(2, 7.3, 3.1, .5, .24, TRIM, .2)
        sash(m, w, 4.15, 1.75, 2.75, side == 0, 1, 3)
        sash(m, w, 7.95, 1.6, 1.15, side == 1, 2, 1)


def colonnade(m, middle):
    a, b = middle-HALF, middle+HALF
    n = 16 if m.detail else 8
    # Two shallow steps and the loggia floor.
    m.prism(sector(25.95, 19.6, a, b, n), 0, .25, FLOOR)
    m.prism(sector(25.5, 19.6, a, b, n), .25, FLOOR_Z, FLOOR)
    # Entablature and terrace.
    m.prism(sector(25.15, 23.7, a, b, n), SPRING, FRIEZE, STONE, cap=False, bottom=True)
    m.prism(sector(25.68, 23.5, a, b, n), FRIEZE, CORNICE-.02, TRIM, bottom=True)
    m.prism(sector(25.2, 19.7, a, b, n), CORNICE-.02, TERRACE, STONE, cap=ROOF)
    # The soffit also closes the recess from below.
    pts = arc(24, a, b, n), arc(19.7, a, b, n)
    for (p, q), (s, t) in zip(zip(pts[0], pts[0][1:]), zip(pts[1], pts[1][1:])):
        m.quad((*p, SPRING+.7), (*s, SPRING+.7), (*t, SPRING+.7), (*q, SPRING+.7), SHADE)
    if m.detail:
        m.prism(sector(25.23, 24, a, b, n), SPRING+.5, SPRING+.6, TRIM, cap=TRIM)
        m.prism(sector(25.38, 24, a, b, n), FRIEZE-.2, FRIEZE, SHADE, cap=False)
        # Stone base course under a rusticated ground storey.
        for i in range(5):
            course = arc(HALL_R+.08, a, b, n)
            for p, q in zip(course, course[1:]):
                m.quad((*p, .62+i*.52), (*q, .62+i*.52), (*q, 1.06+i*.52), (*p, 1.06+i*.52), RUSTIC)
    else:
        m.prism(sector(HALL_R+.08, 19.5, a, b, n), FLOOR_Z, 3.2, RUSTIC)
    m.prism(sector(HALL_R+.18, 19.5, a, b, n), 3.24, 3.48, STONE)

    for i in range(6):
        t = middle+(i-2.5)*10.4
        x, y = polar(24.45, t)
        turn = radians(t)
        k = 12 if m.detail else 7
        m.box(x, y, FLOOR_Z, 1.6, 1.6, .42, STONE, turn, bottom=False)
        if m.detail:
            m.column(x, y, .92, .74, .22, TRIM, k, .66)
        m.column(x, y, 1.14 if m.detail else .92, .6, SPRING-.6-(1.14 if m.detail else .92), SHAFT, k, .51, False)
        m.box(x, y, SPRING-.24, 1.42, 1.42, .24, TRIM, turn)
        if m.detail:
            # Ionic scrolls, faced on the forecourt side.
            c, s = cos(turn), sin(turn)
            m.column(x, y, SPRING-.62, .52, .38, TRIM, k, .6, False)
            for u in (-.56, .56):
                px, py = x-s*u, y+c*u
                m.beam((px-c*.62, py-s*.62, SPRING-.42), (px+c*.62, py+s*.62, SPRING-.42), .24, TRIM, 7)
                w = facing(m, px+c*.62, py+s*.62, t, 1)
                w.model.quad(*[w.pt(.5+i*.17, SPRING-.42+j*.17, .01) for i, j in ((0, -1), (1, 0), (0, 1), (-1, 0))], SHADE)

    # Five double doors. Arched hoods mark the middle three.
    for i, t in enumerate((-21.5, -8.6, 0, 8.6, 21.5)):
        w = on_round(m, HALL_R+.1, middle+t)
        if m.detail:
            w.panel(2, FLOOR_Z, 2.15, 2.95, STONE, .1)
        w.panel(2, FLOOR_Z, 1.65, 2.6, OAK, .16)
        if m.detail:
            w.panel(2, FLOOR_Z, .07, 2.6, "6f3f1e", .2)
            for u in (-.42, .42):
                w.panel(2+u, 2.25, .46, .5, LAMP if i in (1, 2) else PANE, .2)
            w.box(2, 3.4, 2.5, .55, .22, TRIM, .3)
            if 0 < i < 4:
                pts = [w.pt(2+1.25*cos(pi*j/8), 3.62+.72*sin(pi*j/8), .3) for j in range(9)]
                for p, q in zip(pts, pts[1:]):
                    m.tri(w.pt(2, 3.62, .3), p, q, STONE)
                    m.beam(p, q, .12, TRIM, 4)
    for i, t in enumerate((-21.5, -14.8, -8.6, 0, 8.6, 14.8, 21.5)):
        wide = i in (0, 6)
        w = on_round(m, HALL_R, middle+t)
        sash(m, w, 5.75, 1.5 if wide else .85, 1.45, (i*3+int(middle)) % 5 == 1, 3 if wide else 1, 2, .16)
    # Four oval lights in the attic, each in a scrolled stone surround.
    for i, t in enumerate((-18, -6, 6, 18)):
        w = on_round(m, HALL_R, middle+t)
        k = 14 if m.detail else 6
        if m.detail:
            disc(m, w, 13.95, 1.08, .78, STONE, .07, k)
            w.box(2, 14.55, .42, .3, .5, TRIM, .12)
            for u in (-1.1, 1.1):
                w.box(2+u, 13.35, .34, .24, .85, TRIM, .1)
        disc(m, w, 13.95, .68, .5, LAMP if i == 1 else PANE, .12, k)
    # Pools of light from the ceiling lanterns.
    for t in (-17, 0, 17):
        m.light(*polar(22.3, middle+t), 6.2, 5.4, "ffc98a")


def rotunda(m):
    n = 48 if m.detail else 30
    ring = hall(HALL_R, 15.9, 14.9, n)
    m.prism(ring, 0, ATTIC, BRICK, cap=False)
    # Cap the ring only. The dome covers its centre.
    out = grow(ring, .45)
    m.prism(out, ATTIC, ATTIC_TOP, TRIM, cap=ROOF, bottom=True)
    if m.detail:
        band(m, ring, .08, TERRACE, TERRACE+.62, STONE, STONE)
        band(m, ring, .2, ATTIC-.24, ATTIC, STONE)
        # Low skylights around the terrace.
        for t in (-116, -64, -28, -152, 28, 152):
            x, y = polar(18.35, t)
            m.box(x, y, ATTIC_TOP, 1.1, 2., .34, WHITE, radians(t), bottom=False)
        for t in (24, 156):
            sash(m, on_round(m, HALL_R, t), 5.7, 1.1, 1.8, t == 24, 1, 2)

    # Copper dome above a dark ventilated drum.
    k = 60 if m.detail else 36
    m.column(0, 0, ATTIC_TOP, DOME_R-.45, DOME_Z-ATTIC_TOP-.2, DRUM, k, cap=False)
    steps = 4
    full = (DOME_TOP-DOME_Z)/(1-(EYE_R/DOME_R)**2)
    def rise(r):
        return DOME_Z+full*(1-(r/DOME_R)**2)
    radii = [DOME_R-(DOME_R-EYE_R)*i/steps for i in range(steps+1)]
    m.lathe(0, 0, [(DOME_R-.45, DOME_Z-.2), (DOME_R, DOME_Z-.2), (DOME_R, DOME_Z)], SEAM, k)
    m.lathe(0, 0, [(r, rise(r)) for r in radii], COPPER, k)
    if m.detail:
        for i in range(0, k, 2):
            pts = [(*polar(r, 360*i/k), rise(r)+.05) for r in radii]
            for p, q in zip(pts, pts[1:]):
                m.wire(p, q, .05, SEAM)

    # Ten-sided glazed oculus, renewed in 2020.
    m.column(0, 0, DOME_TOP-.25, EYE_R+.12, .65, IRON, 10, cap=IRON)
    m.column(0, 0, DOME_TOP+.4, EYE_R-.15, PEAK-DOME_TOP-.55, PANE, 10, .5, IRON)
    for i in range(10):
        p, q = polar(EYE_R-.15, 36*i), polar(.5, 36*i)
        m.beam((*p, DOME_TOP+.42), (*q, PEAK-.13), .09, IRON, 4)
        if m.detail:
            m.box(*polar(EYE_R+.15, 36*i), DOME_TOP-.15, .35, .35, .85, IRON, radians(36*i))
            for f in (.45,):
                r = EYE_R-.15-(EYE_R-.65)*f
                z = DOME_TOP+.42+(PEAK-DOME_TOP-.55)*f
                m.beam((*polar(r, 36*i), z), (*polar(r, 36*i+36), z), .05, IRON, 4)


def back(m):
    """Lower service range against Simcoe Hall, with its duct and flues."""
    ring = [(-8.4, 14.8), (8.4, 14.8), (8.4, 19.4), (-8.4, 19.4)]
    m.prism(ring, 0, 12.3, BRICK, cap=False)
    moulding(m, ring, .15, 12.3, 12.7, STONE, ROOF)
    m.box(-2.4, 17.2, 12.7, 8.6, 1.7, 1.7, metal("8b8d8b"), bottom=False)
    m.box(4.6, 17.4, 12.7, 2.6, 2.2, 1.3, metal("a3a6a4"), bottom=False)
    for x, y in ((6.9, 18.2), (-15., 14.)):
        z = 12.7 if y > 15 else ATTIC_TOP
        m.box(x, y, z, 1.3, 1., 17.4-z, BRICK, bottom=False)
        m.box(x, y, 17.4, 1.55, 1.25, .25, STONE)


def build(m):
    rotunda(m)
    apses(m)
    for middle in LOGGIAS:
        colonnade(m, middle)
    back(m)
