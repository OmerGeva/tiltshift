"""120-124 Second Street, San Francisco. Local metres. See source.json.

Local +X is the Second Street front and -Y is the Minna Street side.
"""
from math import sqrt
from art import glass, lit, metal, warm, window

# DataSF outline, counterclockwise from the south corner. Used as the mask.
PLAN = [(-12.04, -9.74), (11.91, -9.18), (11.98, 9.19), (-11.85, 9.74)]

PLACE = dict(name='120 Second Street', at=[-122.39957686, 37.78752753], angle=45.014,
             group='building', view=[3, -1, 8, 19.6, 48, -94], detail=52,
             replace=[PLAN])

X, Y = 11.9, 9.2          # half length on Minna, half width on Second
BASE, BELT, TOP = -.6, 5.1, 18.35
RECESS = .34

STUCCO = 'e0d8c8'
LOWER = 'd5cdbd'
SHADE = 'c2baab'
TRIM = 'ece6da'
JOINT = 'b4ac9e'
COPING = metal('93a19f')
ROOF = '66717a'
CURB = '7b858b'
HOUSE = 'b7b1a5'
UNIT = metal('b9bfbf')
SASH = '3f615f'
DARK = glass('3b4c55')
SHADED = glass('8e9794')
SHOP = glass('2d3a41')
STEEL = metal('9d9a90')
BRONZE = metal('4d5355')
SURROUND = '80695d'

# Sill and head of floors two and three. Floor four has a segmental head.
SQUARE = [(6.55, 8.8), (10.3, 12.55)]
SILL, SPRING, CROWN = 14.17, 16.15, 16.75
FRONT = [2.9, 7.15, 11.4, 15.65]
MINNA = [3.4, 7.73, 12.02, 16.52, 20.87]
# Occupied rooms: floor, bay, sash. The same rooms glow at both scales.
FRONT_LIT = {(0, 1, 0), (0, 1, 1), (1, 3, 0), (2, 0, 1), (2, 2, 0), (2, 2, 1)}
MINNA_LIT = {(0, 3, 1), (1, 1, 0), (1, 1, 1), (1, 4, 0), (2, 3, 0)}


def arc(s, c, half, extra=0):
    """Height of the segmental head at s. All arcs share the same circle."""
    rise = CROWN-SPRING
    r = (half*half+rise*rise)/(2*rise)
    return CROWN-r+sqrt(max(0, (r+extra)**2-(s-c)**2))


def sheet(m, w, a, b, z, head, paint, out, n):
    """A pane or wall strip whose top (or bottom) follows a curve."""
    for i in range(n):
        p, q = a+(b-a)*i/n, a+(b-a)*(i+1)/n
        m.quad(w.pt(p, z, out), w.pt(q, z, out), w.pt(q, head(q), out), w.pt(p, head(p), out), paint)


def reveal(m, w, a, b, lo, hi, depth=RECESS, head=True):
    i = -depth
    m.quad(w.pt(a, lo), w.pt(b, lo), w.pt(b, lo, i), w.pt(a, lo, i), TRIM)
    m.quad(w.pt(a, lo), w.pt(a, lo, i), w.pt(a, hi, i), w.pt(a, hi), SHADE)
    m.quad(w.pt(b, lo, i), w.pt(b, lo), w.pt(b, hi), w.pt(b, hi, i), SHADE)
    if head:
        m.quad(w.pt(a, hi, i), w.pt(b, hi, i), w.pt(b, hi), w.pt(a, hi), SHADE)


def pair(m, w, floor, k, c, half, occupied, seed):
    """Two double-hung sashes in one opening."""
    arched = floor == 2
    lo, hi = (SILL, SPRING) if arched else SQUARE[floor]
    head = (lambda s: arc(s, c, half)) if arched else (lambda s: hi)
    n = (6 if m.detail else 3) if arched else 1
    for i, (a, b) in enumerate(((c-half, c), (c, c+half))):
        if (floor, k, i) in occupied:
            tint = warm('d2b996') if (floor+k+i) % 2 else window('cdbd9f')
        else:
            tint = SHADED if (floor*5+k*3+i*2+seed) % 7 == 0 else DARK
        sheet(m, w, a, b, lo, head, tint, -RECESS, n)
    f = -RECESS+.07
    top = CROWN if arched else hi
    w.panel(c, lo, .2, top-lo-.02, SASH, f)
    mid = lo+(hi-lo)*.55
    w.panel(c, mid, 2*half, .1, SASH, f-.01)
    if m.detail:
        w.panel(c, lo, 2*half, .13, SASH, f-.005)
        for s in (c-half+.06, c+half-.06):
            w.panel(s, lo, .12, hi-lo, SASH, f-.005)
        if arched:
            for i in range(8):
                p, q = c-half+half*i/4, c-half+half*(i+1)/4
                m.quad(w.pt(p, head(p)-.13, f), w.pt(q, head(q)-.13, f),
                       w.pt(q, head(q), f), w.pt(p, head(p), f), SASH)
        else:
            w.panel(c, hi-.12, 2*half, .12, SASH, f-.005)


def upper(m, w, bays, half, occupied, seed):
    """Floors two to four, with real recesses and shared vertical piers."""
    stops = [0]+[s for c in bays for s in (c-half, c+half)]+[w.length]
    for a, b in zip(stops[::2], stops[1::2]):
        m.quad(w.pt(a, BELT), w.pt(b, BELT), w.pt(b, TOP), w.pt(a, TOP), STUCCO)
    n = 8 if m.detail else 4
    for k, c in enumerate(bays):
        a, b = c-half, c+half
        z = BELT
        for lo, hi in SQUARE+[(SILL, None)]:
            m.quad(w.pt(a, z), w.pt(b, z), w.pt(b, lo), w.pt(a, lo), STUCCO)
            if hi:
                reveal(m, w, a, b, lo, hi)
                z = hi
        reveal(m, w, a, b, SILL, SPRING, head=False)
        for i in range(n):
            p, q = a+(b-a)*i/n, a+(b-a)*(i+1)/n
            u, v = arc(p, c, half), arc(q, c, half)
            m.quad(w.pt(p, u), w.pt(q, v), w.pt(q, TOP), w.pt(p, TOP), STUCCO)
            m.quad(w.pt(p, u, -RECESS), w.pt(q, v, -RECESS), w.pt(q, v), w.pt(p, u), SHADE)
            if m.detail:
                # The raised hood over each fourth-floor window.
                e, g = c+(p-c)*1.09, c+(q-c)*1.09
                m.quad(w.pt(p, u, .07), w.pt(q, v, .07), w.pt(g, v+.2, .07), w.pt(e, u+.2, .07), TRIM)
                m.quad(w.pt(e, u+.2, .07), w.pt(g, v+.2, .07), w.pt(g, v+.2), w.pt(e, u+.2), TRIM)
        for floor in range(3):
            pair(m, w, floor, k, c, half, occupied, seed)
    if m.detail:
        # Thin joints in the stucco at each window head and sill.
        for z in (8.84, 12.59):
            for a, b in zip(stops[::2], stops[1::2]):
                w.panel((a+b)/2, z, b-a, .07, JOINT, .02)
        for z in (6.42, 10.17, 14.04):
            w.panel(w.length/2, z, w.length, .07, JOINT, .02)
    # Plain moulding that ends the wall below the metal coping.
    w.box(w.length/2, 18.0, w.length, .16, .35, TRIM, .06)
    w.panel(w.length/2, BELT-.06, w.length, .12, JOINT, .03)


def ground(m, w, openings):
    """Street wall with recessed openings given as start, end, sill and head."""
    x = 0
    for a, b, lo, hi in openings:
        m.quad(w.pt(x, BASE), w.pt(a, BASE), w.pt(a, BELT), w.pt(x, BELT), LOWER)
        m.quad(w.pt(a, BASE), w.pt(b, BASE), w.pt(b, lo), w.pt(a, lo), LOWER)
        m.quad(w.pt(a, hi), w.pt(b, hi), w.pt(b, BELT), w.pt(a, BELT), LOWER)
        reveal(m, w, a, b, lo, hi, .5)
        w.panel((a+b)/2, lo, b-a, hi-lo, SHOP, -.5)
        x = b
    m.quad(w.pt(x, BASE), w.pt(w.length, BASE), w.pt(w.length, BELT), w.pt(x, BELT), LOWER)


def second_street(m):
    w = m.wall((X, -Y), (X, Y))
    upper(m, w, FRONT, 1.475, FRONT_LIT, 1)
    ground(m, w, [(5.45, 9.15, .1, 4.65), (9.4, 13.0, .75, 4.85), (14.75, 16.5, .08, 4.7)])
    # Two occupied patches of shop, then the framing. No sign lettering.
    w.panel(8.4, .9, 1.1, 2.1, warm('c39c70'), -.46)
    w.panel(10.4, 1.0, 1.5, 2.1, warm('b8946d'), -.46)
    w.box(11.2, 3.2, 3.6, .3, .14, BRONZE, -.2)
    w.panel(11.2, .75, .1, 2.45, BRONZE, -.42)
    w.panel(7.5, .1, .1, 3.2, BRONZE, -.42)
    # Plain fabric awning. Projection and slope follow the laser returns.
    a, b, back, lip, out = 5.45, 9.15, 4.75, 3.35, 1.1
    cloth = '32383d'
    m.quad(w.pt(a, lip, out), w.pt(b, lip, out), w.pt(b, back, .03), w.pt(a, back, .03), cloth)
    m.quad(w.pt(a, lip-.22, out), w.pt(b, lip-.22, out), w.pt(b, lip, out), w.pt(a, lip, out), cloth)
    m.quad(w.pt(b, lip, out), w.pt(a, lip, out), w.pt(a, back, .03), w.pt(b, back, .03), '262b2f')
    for s, flip in ((a, 1), (b, -1)):
        side = [w.pt(s, lip, .03), w.pt(s, lip, out), w.pt(s, back, .03)]
        m.tri(*side[::flip], cloth)
    # Office entrance in a darker stone surround.
    for s in (14.55, 16.7):
        w.box(s, BASE, .4, .16, 4.85-BASE, SURROUND, .06)
    w.box(15.625, 4.7, 2.55, .16, .3, SURROUND, .07)
    w.panel(15.625, 2.75, 1.6, 1.3, window('b99b74'), -.46)
    # Blank projecting sign panel at the north corner.
    w.box(17.8, 5.85, .14, 1.15, 1.9, 'c2cacb', .78)
    if m.detail:
        for z in (6.2, 7.4):
            w.box(17.8, z, .06, .3, .06, BRONZE, .12)
        for s in (5.52, 6.6, 9.08):
            w.panel(s, .1, .1, 4.5, BRONZE, -.42)
        w.panel(6.05, 2.45, 1.1, .1, BRONZE, -.42)
        for s in (9.46, 12.94):
            w.panel(s, .75, .1, 4.1, BRONZE, -.42)
        w.panel(15.625, .1, .1, 2.6, BRONZE, -.42)
        w.panel(15.625, 2.62, 1.75, .13, BRONZE, -.42)
        for s in (14.8, 16.45):
            w.panel(s, .1, .1, 4.6, BRONZE, -.42)
        for s in (15.45, 15.8):
            w.panel(s, .95, .04, .6, UNIT, -.36)
        m.light(X+.9, 6.4, 2.6, 2.4, 'ffc587')


def minna_street(m):
    w = m.wall((-X, -Y), (X, -Y))
    upper(m, w, MINNA, 1.5, MINNA_LIT, 4)
    ground(m, w, [(2.0, 4.0, .05, 2.95)])
    w.box(3.0, 3.05, 2.3, .4, .14, TRIM, .2)
    w.panel(3.0, .05, 2.0, 2.9, '6d7371', -.42)
    if m.detail:
        w.panel(3.0, .05, .06, 2.9, BRONZE, -.39)
        for s in (2.75, 3.25):
            w.panel(s, 1.0, .05, .4, UNIT, -.38)
        for z in (1.35, 2.6, 3.85):
            w.panel(14.5, z, 18.5, .04, JOINT, .02)
        # Downpipe and its funnel beside the last bay.
        x, y = w.xy(18.72, .12)
        m.box(x, y, 3.4, .13, .13, 13.4, SHADE)
        m.box(x, y, 16.7, .34, .24, .36, SHADE)
        for s, z in ((1.35, 4.5), (5.55, 4.5)):
            w.box(s, z, .22, .22, .3, BRONZE, .12)
    fire_escape(m, w)


def fire_escape(m, w):
    """Three balconies in the middle bay, with steep stairs and a roof ladder."""
    a, b, d = 10.1, 14.05, .92
    for z in (5.72, 9.55, 13.38):
        w.box((a+b)/2, z, b-a, d, .1, STEEL, d/2)
        # Top rail. The overview keeps it as a flat bar.
        ends = [w.pt(a, z+.95, .05), w.pt(a, z+.95, d), w.pt(b, z+.95, d), w.pt(b, z+.95, .05)]
        if not m.detail:
            w.box((a+b)/2, z+.88, b-a, .06, .1, STEEL, d)
            continue
        m.rail(ends, .035, STEEL, 4)
        m.rail([(x, y, z+.52) for x, y, _ in ends], .022, STEEL, 3)
        for i in range(12):
            s = a+(b-a)*i/11
            m.beam(w.pt(s, z+.08, d), w.pt(s, z+.95, d), .026 if i % 11 else .04, STEEL, 3)
        for s in (a+.25, b-.25):
            m.beam(w.pt(s, z, d-.1), w.pt(s, z-.65, .02), .035, STEEL, 3)
    for s0, z0, s1, z1 in ((11.45, 5.8, 12.6, 9.55), (11.45, 9.65, 12.7, 13.38)):
        r = .05 if m.detail else .08
        for out in (.3, .78):
            m.beam(w.pt(s0, z0, out), w.pt(s1, z1, out), r, STEEL, 4 if m.detail else 3)
        if m.detail:
            for i in range(1, 12):
                t = i/12
                w.box(s0+(s1-s0)*t, z0+(z1-z0)*t, .18, .48, .03, STEEL, .54)
    # Ladder from the top balcony over the parapet.
    for s in (13.5, 13.9):
        m.beam(w.pt(s, 13.45, .3), w.pt(s, 19.2, .3), .04, STEEL, 3)
        m.beam(w.pt(s, 19.2, .3), w.pt(s, 19.1, -.5), .04, STEEL, 3)
        if m.detail:
            m.beam(w.pt(s, 19.1, -.5), w.pt(s, 17.2, -.6), .035, STEEL, 3)
    if m.detail:
        for i in range(14):
            z = 13.9+.38*i
            m.beam(w.pt(13.5, z, .3), w.pt(13.9, z, .3), .022, STEEL, 3)


def deck(y):
    """Laser-measured roof surface, falling toward Minna Street."""
    return 17.12+(y+8.7)*.044


def roof(m):
    t = .5
    x1, y0 = X-t, -Y+t
    m.quad((-X+.3, y0, deck(y0)), (x1, y0, deck(y0)), (x1, Y-.3, deck(Y-.3)), (-X+.3, Y-.3, deck(Y-.3)), ROOF)
    # Two hidden party walls. Both neighbors are taller.
    for a, b in (((X, Y), (-X, Y)), ((-X, Y), (-X, -Y))):
        w = m.wall(a, b)
        m.quad(w.pt(0, BASE), w.pt(w.length, BASE), w.pt(w.length, TOP), w.pt(0, TOP), SHADE)
    # Metal coping and the inner faces of the four parapets.
    outer = [(-X, -Y-.14), (X+.14, -Y-.14), (X+.14, Y), (-X, Y)]
    inner = [(-X+.3, y0), (x1, y0), (x1, Y-.3), (-X+.3, Y-.3)]
    for i in range(4):
        j = (i+1) % 4
        (a, b), (c, d) = (outer[i], outer[j]), (inner[i], inner[j])
        m.quad((*a, 18.52), (*b, 18.52), (*d, 18.52), (*c, 18.52), COPING)
        m.quad((*d, 17), (*c, 17), (*c, 18.52), (*d, 18.52), CURB)
        if i < 2:
            m.quad((*a, 18.33), (*b, 18.33), (*b, 18.52), (*a, 18.52), COPING)

    def block(x0, x1, y0, y1, top, paint, cap=None):
        m.box((x0+x1)/2, (y0+y1)/2, 17, x1-x0, y1-y0, top-17, paint, top=cap, bottom=False)

    # Stair bulkheads at opposite corners, each under a pyramidal skylight.
    for x0, x1, y0, y1, top, sx0, sx1, sy0, sy1, peak in (
            (-11.55, -6.75, -9.05, -4.8, 19.55, -10.3, -7.7, -8.1, -5.7, 20.2),
            (4.67, 8.9, 4.37, 8.85, 19.7, 5.5, 8.1, 5.3, 7.9, 20.45)):
        block(x0, x1, y0, y1, top, HOUSE, ROOF)
        cx, cy = (sx0+sx1)/2, (sy0+sy1)/2
        ring = [(sx0, sy0), (sx1, sy0), (sx1, sy1), (sx0, sy1)]
        for p, q in zip(ring, ring[1:]+ring[:1]):
            m.tri((*p, top+.06), (*q, top+.06), (cx, cy, peak), glass('8297a0'))
            if m.detail:
                m.beam((*p, top+.06), (*q, top+.06), .06, UNIT, 4)
                m.beam((*p, top+.06), (cx, cy, peak), .04, UNIT, 3)
    # Doors onto the roof.
    for a, b, z in (((-6.75, -9.05), (-6.75, -4.8), 17.25), ((4.67, 8.85), (4.67, 4.37), 17.7)):
        w = m.wall(a, b)
        w.panel(w.length-1, z, .95, 1.75, '727b7c', .04)

    # Long pale skylight on a low curb.
    block(-6.05, -.6, .72, 3.5, 17.86, CURB)
    x0, x1, y0, y1, r = -5.25, -1.5, 1.5, 2.8, 2.15
    for y, s in ((y0, 1), (y1, -1)):
        q = [(x0, y, 17.9), (x1, y, 17.9), (x1, r, 18.62), (x0, r, 18.62)]
        m.quad(*q[::s], glass('b9c5c6'))
    m.tri((x1, y0, 17.9), (x1, y1, 17.9), (x1, r, 18.62), UNIT)
    m.tri((x0, y1, 17.9), (x0, y0, 17.9), (x0, r, 18.62), UNIT)
    # Exhaust units along the west side, then the air handlers.
    for x0, x1, y0, y1, top in ((-8.3, -6.95, 1.4, 3.1, 18.9), (-8.25, -7.15, 3.35, 4.45, 18.95),
                                (-8.3, -7.15, 0, 1.1, 18.55), (-10.3, -7.75, -2.9, -1.15, 19.0),
                                (-4.1, -2.75, -6.0, -4.4, 18.55), (-2.3, -.85, -6.6, -5.3, 18.2)):
        block(x0, x1, y0, y1, top, UNIT)
        if m.detail:
            x, y = (x0+x1)/2, (y0+y1)/2
            m.column(x, y, top, .4, .07, '6c7678', 10)
            m.box(x, y0-.02, 17.55, (x1-x0)*.7, .04, (top-17.75), '87908f', bottom=False)
    if m.detail:
        block(-10.25, -8.95, -4.25, -3.15, 18.0, UNIT)
        block(-4.05, -2.2, 4.7, 5.85, 18.0, UNIT)
        block(-2.1, .35, 8.35, 8.9, 18.9, HOUSE)
        m.beam((-7.6, -.05, 17.75), (-7.6, -1.2, 17.75), .16, UNIT, 6)
        m.beam((-9, -3.1, 17.7), (-9, -2.9, 17.7), .16, UNIT, 6)
        for x, y in ((7.6, -3.3), (2.9, -3.6), (1.4, -4.8), (10.1, 5.5), (-10.2, 7.7), (-6, 5.2)):
            m.column(x, y, deck(y), .12, .5, UNIT, 7)


def build(m):
    second_street(m)
    minna_street(m)
    roof(m)
