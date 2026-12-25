"""Gampel Pavilion · Storrs, Connecticut. Heights are metres above grade at the dome centre."""
from math import asin, cos, degrees, hypot, pi, radians, sin, sqrt
from art import brick, glass, metal, pavers, standing_seam, warm, window

PLACE = dict(name='Gampel Pavilion', at=[-72.254407, 41.8052891], angle=0,
             group='attraction', view=[0, 0, 13, 18.2, 67, -46], detail=60,
             anchor=[0, 0, 41], replace=[])

# Sphere and ring fitted to the lidar roof returns.
R, CENTRE = 63.795, -27.015
SPRING, RING, WALL = 49.3, 51.35, 49.05
SPOKES, ROWS = 7, 16
SOFFIT, DECK, LIP, EAVE = 3.72, 4.45, 4.95, 60.85
# Canopy sweep in degrees counterclockwise from east, and paving height below it.
ENTRIES = [(-26.8, 13.3, .27), (65, 127.5, -.86), (180.4, 202.8, -.72), (237.5, 285.3, .3)]

COAT, SHADE = 'f2f4f4', 'edf0f1'
SEAM = 'cdd4d8'
CONCRETE, PALE, JOINT = 'cfc3ae', 'dbd0bd', '978b79'
BRONZE, ROOFING = '66594f', '8b8782'


def polar(r, a, z=None):
    a = radians(a)
    p = (r*cos(a), r*sin(a))
    return p if z is None else (*p, z)


def cap_height(r):
    return CENTRE+sqrt(R*R-r*r)


def turns(a, b, step):
    n = max(1, round((b-a)/step))
    return [a+(b-a)*i/n for i in range(n+1)]


def lattice(m):
    """Seven sectors of triangles, continuous across every spoke."""
    pitch = asin(SPRING/R)/ROWS

    def node(k, i):
        r = R*sin(k*pitch)
        return polar(r, 90+360*i/(SPOKES*k), cap_height(r))
    for k in range(2, ROWS+1):
        for s in range(SPOKES):
            for j in range(k):
                a, b = node(k, s*k+j), node(k, s*k+j+1)
                c = node(k-1, s*(k-1)+j)
                m.tri(a, b, c, COAT)
                if j:
                    m.tri(a, c, node(k-1, s*(k-1)+j-1), SHADE)
                if m.detail:
                    m.wire(a, b, .035, SEAM)
                    m.wire(a, c, .035, SEAM)
                    if j < k-1:  # The next sector owns its shared spoke.
                        m.wire(b, c, .035, SEAM)
    # Heptagonal vent housing at the crown.
    base = [node(1, i)[:2] for i in range(SPOKES)]
    low = cap_height(3.52)-.05
    m.prism(base, low, 37.92, 'dfe3e4', cap=False)
    for i in range(SPOKES):
        m.tri((*base[i], 37.92), (*base[(i+1) % SPOKES], 37.92), (0, 0, 38.65), COAT)
    if m.detail:
        for i in range(SPOKES):
            a, b = base[i], base[(i+1) % SPOKES]
            m.wall(a, b).panel(hypot(a[0]-b[0], a[1]-b[1])/2, low+.3, 2.5, .55, '7d878c')


def hoods(m):
    """Fourteen small vents near the springing, at the surveyed bearings."""
    for i in range(14):
        a = 11.5+i*360/14
        half = degrees(.95/47.4)
        p, q = polar(47.4, a-half), polar(47.4, a+half)
        z = cap_height(47.4)
        top = polar(47.35, a, z+1.3)
        back = polar(44.9, a, cap_height(44.9)+.04)
        p, q = (*p, z-.1), (*q, z-.1)
        m.tri(p, q, top, 'b9a98c')
        m.tri(q, back, top, COAT)
        m.tri(back, p, top, COAT)


def drum(m):
    n = 84
    m.lathe(0, 0, [(WALL, -1.8), (WALL, 10.05)], CONCRETE, n)
    # Deep ring beam. Its sloping underside throws a shadow onto the wall.
    m.lathe(0, 0, [(WALL, 10.05), (50.35, 10.5), (RING, 11.55)], 'b6aa96', n)
    m.lathe(0, 0, [(RING, 11.55), (RING-.12, 13.3)], PALE, n)
    m.lathe(0, 0, [(RING-.12, 13.3), (SPRING-.25, 13.33)], 'c8c1b4', n)
    for a, b in zip(turns(0, 360, 360/n), turns(0, 360, 360/n)[1:]):
        m.wire(polar(RING-.08, a, 13.36), polar(RING-.08, b, 13.36), .09, 'f1f1ed')
        if m.detail:
            for z in (5.5, 7.85, 9.0):
                m.wire(polar(WALL+.03, a, z), polar(WALL+.03, b, z), .035, JOINT)
            m.wire(polar(RING+.02, a, 11.57), polar(RING+.02, b, 11.57), .045, '8f8475')
    if m.detail:
        for i in range(n//2):
            a = i*720/n
            m.wire(polar(WALL+.03, a, -.8), polar(WALL+.03, a, 10), .03, JOINT)
            m.wire(polar(RING+.02, a, 11.6), polar(RING-.09, a, 13.25), .03, JOINT)


def sector(a, b, inner, outer, fillet=2.8, step=360/84):
    """An annular slab with radiused outer corners, counterclockwise."""
    d = degrees(fillet/outer)
    ring = [polar(outer, t) for t in turns(a+d, b-d, step)]

    def corner(t, sign):
        out = []
        for i in range(1, 4):
            u = pi/2*i/4
            out.append(polar(outer-fillet*(1-cos(u)), t+sign*degrees(fillet*(1-sin(u))/outer)))
        return out+[polar(outer-fillet, t)]
    ring += corner(b, -1)
    ring += [polar(inner, t) for t in reversed(turns(a, b, step))]
    return ring+corner(a, 1)[::-1]


def facade(m, a, b, z, h, off, paint):
    """A flat pane between two bearings, just proud of the drum."""
    r = WALL+off
    m.quad(polar(r, a, z), polar(r, b, z), polar(r, b, z+h), polar(r, a, z+h), paint)


def entry(m, index, a, b, floor):
    dark = metal(BRONZE)
    slab = sector(a, b, WALL-.2, EAVE)
    m.prism(slab, SOFFIT, LIP, dark, cap=False)
    inside = sector(a+.35, b-.35, WALL-.2, EAVE-.35)
    m.cap(inside, DECK, ROOFING)
    if m.detail:
        m.cap(slab[::-1], SOFFIT, 'a89a84')
    # Raised metal curb around the drained deck.
    for p, q, u, v in zip(slab, slab[1:]+slab[:1], inside, inside[1:]+inside[:1]):
        if min(hypot(*p), hypot(*q)) < WALL:
            continue
        m.quad((*p, LIP), (*q, LIP), (*v, LIP), (*u, LIP), dark)
        if m.detail:
            m.quad((*v, DECK), (*u, DECK), (*u, LIP), (*v, LIP), dark)
    middle, half = (a+b)/2, (b-a)/2
    # Glazed doors sit back in shade between broad concrete piers.
    bays = max(3, round((b-a)*.76/5.1))
    width = (b-a)*.76/bays
    for i in range(bays):
        s = middle+(i-(bays-1)/2)*width
        c = s+width/2
        if i < bays-1:
            m.box(*polar(57.9, c), floor-.7, .95, .95, SOFFIT-floor+.72, PALE,
                  radians(c), top=False, bottom=False)
        leaves = 4
        for j in range(leaves):
            e = s+(j-leaves/2)*width*.21
            on = (i*5+j*3+index) % 7 in (0, 2, 5)
            facade(m, e+.05, e+width*.2, floor+.05, 2.45, .08,
                   warm('e9b96f') if on else glass('4e5650'))
        facade(m, s-width*.42, s+width*.42, floor+2.62, .72, .08, glass('58594f'))
        # Clerestory above the canopy, broken by concrete mullions.
        if abs(s-middle) < half*.62:
            for j in range(2):
                e = s+(j-1)*width*.44
                on = (i*3+j*5+index*2) % 11 == 0
                facade(m, e+.06, e+width*.42, 5.6, 2.1, .06,
                       window('b99a63') if on else glass('3f474a'))
        if i % 2 == 0:
            m.light(*polar(60.2, s), floor+.15, 3.3, 'ffc27a')
    # Horizontal louvres finish both ends of the high window band.
    for sign in (-1, 1):
        s = middle+sign*half*.83
        steps = turns(s-half*.13, s+half*.13, 2.2)
        for p, q in zip(steps, steps[1:]):
            facade(m, p, q, 5.6, 2.1, .06, '9b8c70')
        if m.detail:
            for j in range(5):
                z = 5.84+j*.42
                for p, q in zip(steps, steps[1:]):
                    m.wire(polar(WALL+.12, p, z), polar(WALL+.12, q, z), .05, 'c8b896')
    # Blank blue fascia at the main east door. Its graphics are omitted.
    if index == 0:
        for p, q in zip(turns(middle-13, middle+13, 360/84), turns(middle-13, middle+13, 360/84)[1:]):
            m.quad(polar(EAVE+.16, p, 3.82), polar(EAVE+.16, q, 3.82),
                   polar(EAVE+.16, q, 4.86), polar(EAVE+.16, p, 4.86), '263c62')
    with m.drape():
        m.cap(sector(a, b, WALL, 62.3, 2.8), .06, pavers('c9beb0'))


def additions(m):
    # Small raised roof beside the southwest service yard, from its own returns.
    ring = [(-45.2, -35.3), (-39.2, -31.1), (-47.6, -19), (-53.6, -23.2)]
    m.prism(ring, -1.6, 8.05, CONCRETE, cap=False)
    m.prism(ring, 8.05, 8.5, metal('66757e'), standing_seam('7f8f98'))
    # Low screen enclosing the yard.
    yard = [(-43.6, -34.2), (-46.2, -37.8), (-37.8, -48.2), (-30.8, -39.4)]
    for a, b in zip(yard, yard[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, -1.5, w.length+.3, .35, 5.0, brick('9c7866'), top='b9ab98')
    with m.drape():
        m.cap(yard, .06, 'b5aea3')
    # Short roof over the side door between the south and east canopies.
    small = sector(302.3, 316, WALL-.2, 54.7, 1.8)
    m.prism(small, 3.95, 4.85, metal(BRONZE), ROOFING)
    m.cap(small[::-1], 3.95, 'a89a84')
    for a in (304.6, 313.7):
        m.box(*polar(53.2, a), -.6, .7, .7, 4.56, PALE, radians(a), top=False, bottom=False)
    for i in range(4):
        facade(m, 306+i*1.65, 307.5+i*1.65, .62, 2.35, .08,
               warm('d9ad69') if i == 1 else glass('4e5650'))
    m.light(*polar(54.3, 309), .75, 2.9, 'ffc27a')


def build(m):
    drum(m)
    lattice(m)
    hoods(m)
    for i, values in enumerate(ENTRIES):
        entry(m, i, *values)
    additions(m)
