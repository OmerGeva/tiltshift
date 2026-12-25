"""Hepner Hall, San Diego State University. Metres from the entrance axis.

Plan limits, eaves and ridges are local lidar measurements. Openings and
ornament are original, simplified estimates. See source.json.
"""
from math import cos, pi, sin
from art import clay, glass, lit, metal, window

PLACE = dict(name='Hepner Hall', at=[-117.07190191, 32.77636158], angle=0,
             group='attraction', view=[6, -5, 5, 19.05, 58, 12], detail=60,
             replace=[])

STUCCO = 'f1ece1'
TRIM = 'ded5c4'
SHADE = 'cfc5b3'
TILE = clay('bd573c')
RIDGE = 'a94a33'
PINK = ('d3a08d', 'c68d7b')
DARK = glass('35464d')
LIT = window('4a5a5e')
GREEN = '64847c'
WOOD = '5b4334'
BASE = -1.2          # skirt below grade, since the site rises to the east


def opening(m, w, s, wide, z, top, z1, depth, paint, back=None, arched=True):
    """One bay of real wall: a hole, its reveal, and the wall above it."""
    n = (8 if m.detail else 4) if arched else 1
    r = wide/2
    if arched:
        c = top-r
        curve = [(s-r*cos(pi*i/n), c+r*sin(pi*i/n)) for i in range(n+1)]
    else:
        curve = [(s-r, top), (s+r, top)]
    for (a, za), (b, zb) in zip(curve, curve[1:]):
        m.quad(w.pt(a, za), w.pt(b, zb), w.pt(b, z1), w.pt(a, z1), STUCCO)
    if depth:
        path = [(s-r, z)]+curve+[(s+r, z)]
        path = [p for i, p in enumerate(path) if not i or p != path[i-1]]
        for (a, za), (b, zb) in zip(path, path[1:]):
            m.quad(w.pt(a, za, -depth), w.pt(b, zb, -depth), w.pt(b, zb), w.pt(a, za), paint)
        m.quad(w.pt(s-r, z), w.pt(s+r, z), w.pt(s+r, z, -depth), w.pt(s-r, z, -depth), paint)
    if back:
        w.panel(s, z, wide, top-z, back, -depth)


def pierced(m, w, z0, z1, holes, depth=.35, paint=SHADE, back=None, s0=0, s1=None):
    """A wall band with holes [(centre, width, sill, top)]."""
    at = s0
    end = w.length if s1 is None else s1
    for s, wide, z, top in holes:
        if s-wide/2 > at+.001:
            w.panel((at+s-wide/2)/2, z0, s-wide/2-at, z1-z0, STUCCO, 0)
        if z > z0+.001:
            w.panel(s, z0, wide, z-z0, STUCCO, 0)
        opening(m, w, s, wide, z, top, z1, depth, paint, back)
        at = s+wide/2
    if end > at+.001:
        w.panel((at+end)/2, z0, end-at, z1-z0, STUCCO, 0)


def casement(m, w, s, z, wide, h, key, bars=2):
    on = key % 11 in (3, 7)
    w.panel(s, z, wide, h, LIT if on else DARK, .04)
    if m.detail:
        for i in range(1, bars):
            w.panel(s-wide/2+wide*i/bars, z, .08, h, TRIM, .065)
        w.panel(s, z+h*.62, wide, .08, TRIM, .065)
        w.panel(s, z-.16, wide+.3, .16, TRIM, .07)


def roof(m, x0, x1, y0, y1, ridge, z0, z1, top, along='x', south=True):
    """Two tiled slopes with a closed eave edge."""
    def p(a, b, z):
        return (a, b, z) if along == 'x' else (b, a, z)
    a0, a1, b0, b1 = (x0, x1, y0, y1) if along == 'x' else (y0, y1, x0, x1)

    def face(q, paint):
        m.quad(*(q if along == 'x' else q[::-1]), paint)
    if south:
        face([p(a0, b0, z0), p(a1, b0, z0), p(a1, ridge, top), p(a0, ridge, top)], TILE)
        face([p(a0, b0, z0-.2), p(a1, b0, z0-.2), p(a1, b0, z0), p(a0, b0, z0)], RIDGE)
        face([p(a0, b0+.7, z0-.2), p(a1, b0+.7, z0-.2), p(a1, b0, z0-.2), p(a0, b0, z0-.2)], TRIM)
    face([p(a1, b1, z1), p(a0, b1, z1), p(a0, ridge, top), p(a1, ridge, top)], TILE)
    face([p(a1, b1, z1-.2), p(a0, b1, z1-.2), p(a0, b1, z1), p(a1, b1, z1)], RIDGE)
    face([p(a1, b1-.7, z1-.2), p(a0, b1-.7, z1-.2), p(a0, b1, z1-.2), p(a1, b1, z1-.2)], TRIM)
    if m.detail:
        m.beam(p(a0, ridge, top), p(a1, ridge, top), .15, RIDGE, 5)


def gable(m, w, z0, z1, peak, top):
    """End wall. peak is measured along the wall."""
    w.panel(w.length/2, BASE, w.length, min(z0, z1)-BASE, STUCCO, 0)
    lo = min(z0, z1)
    m.tri(w.pt(0, lo), w.pt(w.length, lo), w.pt(peak, top-.06), STUCCO)
    if z0 > lo:
        m.tri(w.pt(0, lo), w.pt(peak, top-.06), w.pt(0, z0), STUCCO)
    if z1 > lo:
        m.tri(w.pt(w.length, lo), w.pt(w.length, z1), w.pt(peak, top-.06), STUCCO)


def arch_ring(m, w, s, z, r0, r1, out, n, paints=PINK):
    for i in range(n):
        a, b = pi*(1-i/n), pi*(1-(i+1)/n)
        m.quad(w.pt(s+r0*cos(a), z+r0*sin(a), out), w.pt(s+r0*cos(b), z+r0*sin(b), out),
               w.pt(s+r1*cos(b), z+r1*sin(b), out), w.pt(s+r1*cos(a), z+r1*sin(a), out),
               paints[i % 2])


def turret(m, x, side):
    y, n = .8, 28 if m.detail else 16
    m.column(x, y, BASE, 2.98, 5.3-BASE, STUCCO, n, cap=False)
    m.column(x, y, 5.3, 3.06, .18, TRIM, n)
    m.column(x, y, 5.48, 2.84, 6.75, STUCCO, n, cap=False)
    m.column(x, y, 12.12, 2.84, .16, TRIM, n, 3.1, cap=False)
    m.column(x, y, 12.28, 3.12, .82, TILE, n, 0)
    if m.detail:
        for i in range(n):       # scalloped tile ends
            t = 2*pi*(i+.5)/n
            m.ellipsoid(x+3.08*cos(t), y+3.08*sin(t), 12.3, .16, .16, .1, RIDGE, 4, 2)

    def slot(deg, z, wide, h, key):
        t = deg*pi/180
        r = 2.98 if z < 5 else 2.84
        cx, cy = x+(r+.02)*cos(t), y+(r+.02)*sin(t)
        dx, dy = -sin(t)*wide/2, cos(t)*wide/2
        w = m.wall((cx-dx, cy-dy), (cx+dx, cy+dy))
        w.arch(wide/2, z, wide, h, LIT if key else DARK, .03, 6 if m.detail else 3)
    if side < 0:
        slot(-88, 5.62, .62, 1.75, 1)
        slot(-68, 5.62, .62, 1.75, 0)
    else:
        slot(-116, 5.62, .62, 1.75, 0)
        slot(-72, 1.2, .8, 1.7, 0)


def portal(m):
    w = m.wall((-2.55, 0), (2.4, 0))
    c = 2.5
    # The passage is open right through the building to the north court.
    pierced(m, w, BASE, 5.3, [(c, 2.1, .75, 4.25)], 12.4, 'd9c5a5')
    n = 13 if m.detail else 7
    arch_ring(m, w, c, 3.2, 1.05, 2.0, .06, n)
    for side in (-1, 1):
        for i in range(4 if m.detail else 1):
            h = 2.45/(4 if m.detail else 1)
            w.panel(c+side*1.525, .75+i*h, .95, h-.03, PINK[i % 2], .06)
        if m.detail:          # turquoise tile dado inside the passage
            x = side*1.02
            q = [(x, 0, .8), (x, 12.3, .8), (x, 12.3, 2.0), (x, 0, 2.0)]
            m.quad(*(q if side < 0 else q[::-1]), '4e9b9c')
    w.box(c, 5.12, 4.9, .16, .2, TRIM, .05)
    # Upper blind arch, with two small arched windows in its back wall.
    pierced(m, w, 5.3, 9.45, [(c, 3.5, 5.42, 8.35)], .75, STUCCO, STUCCO)
    arch_ring(m, w, c, 6.6, 1.75, 2.06, .06, 15 if m.detail else 7)
    for k, side in enumerate((-1, 1)):
        s = c+side*.78
        arch_ring(m, w, s, 6.62, .46, .76, -.7, 7 if m.detail else 4)
        w.arch(s, 5.45, .92, 1.63, LIT if k else DARK, -.71, 6 if m.detail else 3)
        if m.detail:
            w.box(c+side*1.93, 6.32, .4, .22, .28, PINK[1], .1)
    # Terrace, balustrade.
    m.quad((-2.55, 0, 9.45), (2.4, 0, 9.45), (2.4, 1.95, 9.45), (-2.55, 1.95, 9.45), SHADE)
    w.box(c, 9.3, 4.7, .3, .3, TRIM, .08)
    m.beam((-2.3, .1, 10.45), (2.25, .1, 10.45), .05, GREEN, 4)
    if m.detail:
        for x in (-.85, .85):
            m.box(x, .1, 9.6, .34, .28, .98, STUCCO)
        for i in range(19):
            x = -2.2+i*.245
            if abs(abs(x)-.85) > .2:
                m.box(x, .1, 9.6, .045, .045, .84, GREEN, top=False, bottom=False)
    # Red tile steps, wider at the bottom.
    for i in range(5):
        h = .75-i*.15
        d = .5+i*.36
        m.box(0, .1-d/2, -.3, 4.0+i*.24, d, h+.3, 'a65443', bottom=False)
    for side in (-1, 1):        # iron wall lanterns
        x = side*2.1
        m.box(x, -.45, 2.55, .26, .26, .48, lit('ffc27a'))
        if m.detail:
            m.box(x, -.45, 3.03, .36, .36, .08, '33302c')
            m.beam((x, -.45, 2.55), (x, 0, 2.2), .035, '33302c', 4)
        m.light(x, -.8, 2.7, 4.5, 'ffbf84')
    m.box(0, 5.2, 3.05, .42, .42, .6, lit('ffc27a'))
    m.light(0, 5.2, 2.9, 5, 'ffbf84')


def belfry(m):
    """Stepped wall with five open bell arches."""
    y0, y1 = 1.9, 3.5
    f, b = m.wall((-3.6, y0), (3.6, y0)), m.wall((3.6, y1), (-3.6, y1))
    n = 5 if m.detail else 2
    # lower z, upper z, half width at foot, at shoulder, arches
    tiers = [(9.3, 13.45, 3.6, 3.6, [(-1.15, 1.15, 10.4, 12.75), (1.15, 1.15, 10.4, 12.75)]),
             (13.7, 15.62, 3.02, 2.4, [(-.95, 1.0, 13.8, 15.35), (.95, 1.0, 13.8, 15.35)]),
             (15.84, 17.62, 2.12, 1.45, [(0, .98, 15.98, 17.35)])]
    for k, (z0, z1, wide, neck, holes) in enumerate(tiers):
        pierced(m, f, z0, z1, [(3.6+x, w, a, t) for x, w, a, t in holes], y1-y0, SHADE,
                s0=3.6-neck, s1=3.6+neck)
        pierced(m, b, z0, z1, [(3.6-x, w, a, t) for x, w, a, t in holes[::-1]], 0,
                s0=3.6-neck, s1=3.6+neck)
        # concave shoulders
        path = [(wide-(wide-neck)*sin(pi/2*i/n), z0+(z1-z0)*(i/n)) for i in range(n+1)] \
            if wide > neck else [(wide, z0), (wide, z1)]
        for (u, za), (v, zb) in zip(path, path[1:]):
            m.quad((u, y0, za), (u, y1, za), (v, y1, zb), (v, y0, zb), STUCCO)
            m.quad((-u, y1, za), (-u, y0, za), (-v, y0, zb), (-v, y1, zb), STUCCO)
            if wide > neck:
                m.quad((neck, y0, za), (u, y0, za), (v, y0, zb), (neck, y0, zb), STUCCO)
                m.quad((-u, y0, za), (-neck, y0, za), (-neck, y0, zb), (-v, y0, zb), STUCCO)
                m.quad((u, y1, za), (neck, y1, za), (neck, y1, zb), (v, y1, zb), STUCCO)
                m.quad((-neck, y1, za), (-u, y1, za), (-v, y1, zb), (-neck, y1, zb), STUCCO)
        if k < 2:
            m.box(0, (y0+y1)/2, z1, 2*neck+.3, y1-y0+.3, .24, TRIM)
            for side in (-1, 1):
                x = side*(neck-.2)
                m.box(x, 2.5, z1+.24, .46, .46, .42, STUCCO)
                if m.detail:
                    m.ellipsoid(x, 2.5, z1+.86, .25, .25, .25, STUCCO, 7, 4)
        for x, w, a, t in holes:
            m.box(x, 2.7, t-w*.62, w, .16, .16, WOOD)
            m.column(x, 2.7, t-w*.62-.55, .3, .5, metal('5f5a49'), 8 if m.detail else 5, .13)
    # Low pitched cap, with its lidar peak at the center.
    for s0, z0, s1, z1 in ((-1.6, 17.62, 0, 18.12), (0, 18.12, 1.6, 17.62)):
        m.quad((s0, y0-.12, z0+.12), (s1, y0-.12, z1+.12), (s1, y1+.12, z1+.12), (s0, y1+.12, z0+.12), TRIM)
        m.quad((s0, y0-.12, z0-.08), (s1, y0-.12, z1-.08), (s1, y0-.12, z1+.12), (s0, y0-.12, z0+.12), TRIM)
        m.quad((s1, y1+.12, z1-.08), (s0, y1+.12, z0-.08), (s0, y1+.12, z0+.12), (s1, y1+.12, z1+.12), TRIM)
    m.tri((-1.45, y0, 17.62), (1.45, y0, 17.62), (0, y0, 18.07), STUCCO)
    m.tri((1.45, y1, 17.62), (-1.45, y1, 17.62), (0, y1, 18.07), STUCCO)
    for side in (-1, 1):
        q = [(side*1.6, y0-.12, 17.54), (side*1.6, y1+.12, 17.54),
             (side*1.6, y1+.12, 17.74), (side*1.6, y0-.12, 17.74)]
        m.quad(*(q if side > 0 else q[::-1]), TRIM)


def loggia(m, x0, x1, key):
    """Four open upper arches between a turret and a side wing."""
    w = m.wall((x0, 1.8), (x1, 1.8))
    step = w.length/4
    w.panel(w.length/2, BASE, w.length, 5.35-BASE, STUCCO, 0)
    pierced(m, w, 5.35, 9.75, [(step*(i+.5), step-.38, 5.95, 8.45) for i in range(4)], .38)
    w.box(w.length/2, 5.2, w.length, .18, .2, TRIM, .06)
    w.box(w.length/2, 9.2, w.length, .16, .18, TRIM, .06)
    w.panel(w.length/2, 5.35, w.length, 4.4, 'd8d0c1', -2.3)
    m.quad((x0, 1.8, 5.6), (x1, 1.8, 5.6), (x1, 4.1, 5.6), (x0, 4.1, 5.6), 'b58b72')
    m.quad((x0, 4.1, 9.0), (x1, 4.1, 9.0), (x1, 1.8, 9.0), (x0, 1.8, 9.0), WOOD)
    for i in range(4):
        s = step*(i+.5)
        if i % 2:
            w.panel(s, 5.6, 1.0, 2.2, WOOD, -2.26)
        else:
            w.panel(s, 6.2, 1.2, 1.5, LIT if (i+key) % 4 == 0 else DARK, -2.26)
        if i in (0, 2):
            casement(m, w, s+.4, 1.8, 1.4, 1.4, key+i, 3)


def main_block(m):
    ridge, top = 7.1, 11.97
    # South slope is interrupted only where the terrace meets the bell wall.
    roof(m, -35.4, 33.1, 1.3, 13.0, ridge, 9.75, 9.8, top, south=False)
    for x0, x1, y, z in ((-35.4, -2.6, 1.3, 9.75), (2.5, 33.1, 1.3, 9.75), (-2.6, 2.5, 3.5, 10.59)):
        m.quad((x0, y, z), (x1, y, z), (x1, ridge, top), (x0, ridge, top), TILE)
        if y < 2:
            m.quad((x0, y, z-.2), (x1, y, z-.2), (x1, y, z), (x0, y, z), RIDGE)
            m.quad((x0, 1.9, z-.2), (x1, 1.9, z-.2), (x1, y, z-.2), (x0, y, z-.2), TRIM)
    gable(m, m.wall((-34.9, 12.4), (-34.9, 1.8)), 9.95, 9.95, 5.3, top)
    gable(m, m.wall((32.6, 1.8), (32.6, 12.4)), 9.95, 9.95, 5.3, top)
    w = m.wall((-34.9, 1.8), (-16.5, 1.8))
    w.panel(w.length/2, BASE, w.length, 9.8-BASE, STUCCO, 0)
    loggia(m, -16.5, -7.6, 1)
    loggia(m, 7.6, 16.6, 4)

    for x0, x1 in ((16.6, 17.4), (31.5, 32.6)):     # returns beside the east wing
        w = m.wall((x0, 1.8), (x1, 1.8))
        w.panel(w.length/2, BASE, w.length, 9.8-BASE, STUCCO, 0)

    # North court front.
    w = m.wall((6.1, 12.4), (-6.1, 12.4))
    for s in (-.25, 12.45):
        w.panel(s, BASE, .5, 9.8-BASE, STUCCO, 0)
    pierced(m, w, BASE, 5.0, [(6.1, 2.1, .75, 4.25)], 0)
    pierced(m, w, 5.0, 9.8, [(6.1+x, 2.15, 5.55, 8.75) for x in (-4.2, -1.4, 1.4, 4.2)],
            .3, SHADE, DARK)
    w.panel(6.1+1.4, 5.55, .95, 2.0, LIT, -.25)
    if m.detail:
        for x in (-4.2, -1.4, 1.4, 4.2):
            for u in (-.36, .36):
                w.panel(6.1+x+u, 5.55, .08, 2.9, GREEN, -.22)
            w.panel(6.1+x, 7.55, 2.1, .09, GREEN, -.22)
        arch_ring(m, w, 6.1, 3.2, 1.05, 1.45, .05, 11, (TRIM, SHADE))
    for i, x in enumerate((-4, 4)):
        casement(m, w, 6.1+x, 1.4, 1.7, 2.0, 5+i, 3)
    w.box(6.1, 5.0, 12.2, .5, .22, TRIM, .2)
    for i in range(2):
        m.box(0, 12.4+.35+.2*(1-i), -.2, 3.2, .7+.4*(1-i), .72+i*.2, 'a65443', bottom=False)

    # Hipped twin pavilions on the court.
    for k, x in enumerate((-14.55, 14.55)):
        a, b = x-8.0, x+8.0
        e, r = 10.05, 11.88
        n = 16.75
        for q in ([(b+.4, 7.2, e), (b+.4, n, e), (x, 12.3, r), (x, 7.2, r)],
                  [(a-.4, n, e), (a-.4, 7.2, e), (x, 7.2, r), (x, 12.3, r)]):
            m.quad(*q, TILE)
        m.tri((b+.4, n, e), (a-.4, n, e), (x, 12.3, r), TILE)
        eave = [(b+.4, 12.0), (b+.4, n), (a-.4, n), (a-.4, 12.0)]
        inner = [(b-.2, 12.0), (b-.2, n-.6), (a+.2, n-.6), (a+.2, 12.0)]
        for (p, q), (i, j) in zip(zip(eave, eave[1:]), zip(inner, inner[1:])):
            m.quad((*p, e-.2), (*q, e-.2), (*q, e), (*p, e), RIDGE)
            m.quad((*i, e-.2), (*j, e-.2), (*q, e-.2), (*p, e-.2), TRIM)
        if m.detail:
            m.beam((x, 7.2, r), (x, 12.3, r), .15, RIDGE)
            for u in (a-.4, b+.4):
                m.beam((x, 12.3, r), (u, n, e), .13, RIDGE)
        ring = [(b, 12.0), (b, 16.3), (a, 16.3), (a, 12.0)]
        for p, q in zip(ring, ring[1:]):
            v = m.wall(p, q)
            v.panel(v.length/2, BASE, v.length, 9.9-BASE, STUCCO, 0)
            v.box(v.length/2, 5.2, v.length, .24, .24, TRIM, .1)
        v = m.wall(ring[1], ring[2])
        # paired, triple, paired windows over a shallow corbel table
        for j, (u, wide) in enumerate(((-6.35, 1.35), (-4.65, 1.35), (-2.0, 1.75), (0, 1.75),
                                      (2.0, 1.75), (4.65, 1.35), (6.35, 1.35))):
            casement(m, v, 8+u, 6.0, wide, 2.95, j*3+k*5, 2)
        for j, u in enumerate((-5.4, -1.8, 1.8, 5.4)):
            casement(m, v, 8+u, 1.15, 2.4, 2.35, j*4+k*2+1, 3)
        if m.detail:
            for j in range(20):
                v.box(.4+j*.8, 4.85, .24, .2, .35, TRIM, .1)

    # Plain north walls outside the pavilions.
    for a, b, key in ((-22.55, -34.9, 2), (32.6, 22.55, 8)):
        w = m.wall((a, 12.4), (b, 12.4))
        w.panel(w.length/2, BASE, w.length, 9.8-BASE, STUCCO, 0)
        for i in range(3):
            casement(m, w, w.length*(i+.5)/3, 6.2, 1.7, 2.3, key+i*3, 3)


def east_wing(m):
    # Long roof, then the wider cross-gabled south end.
    roof(m, 16.8, 32.1, -17.4, 5.6, 25.1, 8.5, 8.95, 11.28, 'y')
    m.tri((22.9, -18.05, 10.62), (27.2, -18.05, 10.62), (25.1, -17.4, 11.28), TILE)
    m.tri((22.9, -17.4, 10.5), (22.9, -18.05, 10.62), (25.1, -17.4, 11.28), TILE)
    m.tri((27.2, -18.05, 10.62), (27.2, -17.4, 10.5), (25.1, -17.4, 11.28), TILE)
    roof(m, 15.9, 32.7, -24.2, -12.2, -18.0, 8.72, 8.72, 10.68)
    a = m.wall((17.3, 1.8), (17.3, -12.9))
    b = m.wall((31.6, -12.9), (31.6, 1.8))
    for k, w in enumerate((a, b)):
        w.panel(w.length/2, BASE, w.length, (8.65 if k == 0 else 9.1)-BASE, STUCCO, 0)
        w.box(w.length/2, 5.0, w.length, .16, .2, TRIM, .05)
        for i in range(5):
            s = w.length*(i+.5)/5
            casement(m, w, s, 5.75, 1.65, 2.1, i*4+k*3+1, 3)
            casement(m, w, s, 1.45, 1.65, 2.1, i*5+k*4+2, 3)
    for k, (p, q) in enumerate((((16.3, -12.7), (16.3, -23.7)), ((32.3, -23.7), (32.3, -12.7)))):
        w = m.wall(p, q)
        gable(m, w, 8.8, 8.8, 5.3 if k == 0 else 5.7, 10.68)
        for i in range(3):
            s = 11*(i+.5)/3
            casement(m, w, s, 5.75, 1.5, 2.1, i*5+k*2+3, 2)
            if k == 0:
                casement(m, w, s, 1.45, 1.5, 2.1, i*4+4, 2)
        if m.detail and k == 0:         # small vent under the gable
            w.arch(5.3, 8.75, .6, .9, WOOD, .04, 6)
    w = m.wall((32.3, -12.7), (31.6, -12.7))
    w.panel(.35, BASE, .7, 8.8-BASE, STUCCO, 0)
    w = m.wall((17.3, -12.7), (16.3, -12.7))
    w.panel(.5, BASE, 1, 8.8-BASE, STUCCO, 0)
    w = m.wall((16.3, -23.7), (32.3, -23.7))
    w.panel(8, BASE, 16, 8.8-BASE, STUCCO, 0)
    w.box(8, 5.0, 16, .16, .2, TRIM, .05)
    for i in range(6):
        casement(m, w, 16*(i+.5)/6, 6.75, 1.5, 1.6, i*4+2, 2)
    for i in range(3):
        casement(m, w, 16*(i+.5)/6, 1.45, 1.5, 2.1, i*3+5, 2)


def low_wing(m):
    """One storey under an off-centre ridge."""
    roof(m, 25.2, 49.1, -29.2, -16.9, -20.0, 4.35, 5.6, 6.4)
    m.quad((25.6, -28.7, BASE), (48.7, -28.7, BASE), (48.7, -28.7, 4.35), (25.6, -28.7, 4.35), STUCCO)
    m.quad((48.7, -17.4, BASE), (32.3, -17.4, BASE), (32.3, -17.4, 5.6), (48.7, -17.4, 5.6), STUCCO)
    # Stack against the taller wing, plan and top from lidar.
    m.box(32.7, -22.7, 4.5, 1.5, 2.3, 7.0, STUCCO)
    m.box(32.7, -22.7, 11.5, 1.7, 2.5, .18, TRIM)
    gable(m, m.wall((48.7, -28.7), (48.7, -17.4)), 4.45, 5.7, 8.7, 6.4)
    gable(m, m.wall((25.6, -17.4), (25.6, -28.7)), 5.7, 4.45, 2.6, 6.4)
    s = m.wall((25.6, -28.7), (48.7, -28.7))
    n = m.wall((48.7, -17.4), (32.3, -17.4))
    for i in range(7):
        casement(m, s, 23.1*(i+.5)/7, 1.5, 1.8, 1.9, i*4+3, 3)
    for i in range(5):
        casement(m, n, 16.4*(i+.5)/5, 1.9, 1.8, 2.0, i*3+2, 3)


def build(m):
    main_block(m)
    east_wing(m)
    low_wing(m)
    portal(m)
    turret(m, -5.25, -1)
    turret(m, 5.2, 1)
    belfry(m)
    # The two date palms framing the entrance, at their surveyed crowns.
    for x, y, h in ((-10.8, -9.0, 13.4), (10.7, -8.9, 14.0)):
        m.tree(x, y, 0, h, 'palm')
