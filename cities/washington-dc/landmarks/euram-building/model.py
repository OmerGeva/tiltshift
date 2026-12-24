"""Euram Building, 21 Dupont Circle. Concrete bridges between brick piers.

The surveyed roof outline is nearly symmetric. Local +Y runs along that axis,
from the alley to the circle, so each side is drawn once and mirrored.
"""
from math import atan2, hypot
from art import brick, circle, edges, glass, metal, warm

PLACE = dict(
    name="Euram Building",
    at=[-77.0437736, 38.9088412],
    angle=-18.27,
    group="building",
    replace=[[0, 0, 5, 5]],
    detail=62,
    view=[0, 1, 13, 18.6, 60, 218],
)

red = brick("a4614e")
dark_red = brick("925546")
concrete = "d9cfbd"
soffit = "b9b0a2"
shadow = "38393a"
stone = "8f908d"
roofing = "96938c"
coping = "bdb8ad"
panes = [glass("4f6d78"), glass("577681")]
rooms = [warm("66777a"), warm("707a76")]

# Survey plan, averaged across its axis.
FRONT, SIDE, APEX = (6.85, 17.79), (16.1, -10.77), (0, -16.03)
ROOF, PENT, MAST = 27.5, 31.0, 35.6
BASE = -.9
# Lower girder of each floor. Window bands sit 1.35 m above it.
TIERS = [3.45+3.2*i for i in range(7)]
PIER = 2.8
JAMB, THROAT = (6.55, 17.79), (1.6, 10.2)


def flip(p): return (-p[0], p[1])


def jamb_x(y):
    t = (JAMB[1]-y)/(JAMB[1]-THROAT[1])
    return JAMB[0]+t*(THROAT[0]-JAMB[0])


def pair(m, a, b):
    """The same wall on both sides of the axis, with its face kept outward."""
    return [(m.wall(a, b), lambda s: s), (m.wall(flip(b), flip(a)), lambda s, n=hypot(a[0]-b[0], a[1]-b[1]): n-s)]


def strip(w, s0, s1, z0, z1, paint, out=0.):
    w.panel((s0+s1)/2, z0, abs(s1-s0), z1-z0, paint, out)


def ledge(w, s0, s1, z, near, far, paint, up=True):
    p = [w.pt(s0, z, near), w.pt(s1, z, near), w.pt(s1, z, far), w.pt(s0, z, far)]
    w.model.quad(*(p if up else p[::-1]), paint)


def girders(w, s0, s1, z, h, beams, deep=.3):
    """Two long girders with the ends of the crossbeams between them."""
    slot = .34
    low = (h-slot)*.5
    strip(w, s0, s1, z, z+low, concrete)
    strip(w, s0, s1, z+low+slot, z+h, concrete)
    strip(w, s0, s1, z+low, z+low+slot, shadow, -deep)
    ledge(w, s0, s1, z, 0, -deep, soffit, False)
    ledge(w, s0, s1, z+low, 0, -deep, concrete)
    ledge(w, s0, s1, z+low+slot, 0, -deep, soffit, False)
    ledge(w, s0, s1, z+h, 0, -deep, concrete)
    step = (s1-s0)/beams
    for i in range(beams+1):
        half = .16
        c = min(max(s0+i*step, s0+half), s1-half)
        strip(w, c-half, c+half, z+low, z+low+slot, concrete, -.03)


def ribbon(w, s0, s1, z, h, bays, seed, deep=.3):
    """Glass band. Dark runs merge while each occupied room keeps its place."""
    step = (s1-s0)/bays
    def occupied(i):
        def on(k):
            return (k*k*5+k*(3+seed*2)+seed*7) % 11 in (1, 4, 8)
        return on(i//2) and not (i > 1 and on(i//2-1))
    i = 0
    while i < bays:
        j = i+1
        on = occupied(i)
        while j < bays and occupied(j) == on and (not on or j//2 == i//2):
            j += 1
        paint = rooms[(i+seed) % 2] if on else panes[seed % 2]
        strip(w, s0+i*step, s0+j*step, z, z+h, paint, -deep)
        i = j
    if w.model.detail:
        for i in range(1, bays):
            strip(w, s0+i*step-.03, s0+i*step+.03, z, z+h, metal("87908f"), -deep+.04)


def long_side(m):
    for k, (w, at) in enumerate(pair(m, SIDE, FRONT)):
        n = w.length
        for a, b in ((0, PIER), (n-PIER, n)):
            strip(w, a, b, BASE, ROOF, red)
        a, b = PIER, n-PIER
        for i, z in enumerate(TIERS):
            girders(w, a, b, z, 1.35, 16)
            ribbon(w, a, b, z+1.35, 1.85, 16, i+k*4+1)
        girders(w, a, b, 25.85, ROOF-25.85, 16)
        # Pier returns beside the glass, then the deep ground floor arcade.
        for s, face in ((a, 1), (b, -1)):
            for z0, z1, d in ((TIERS[0], ROOF, .3), (BASE, TIERS[0], 2.3)):
                q = [w.pt(s, z0, 0), w.pt(s, z0, -d), w.pt(s, z1, -d), w.pt(s, z1, 0)]
                m.quad(*(q[::-1] if face > 0 else q), dark_red)
        ledge(w, a, b, TIERS[0], -.3, -2.3, soffit, False)
        ribbon(w, a, b, 1.15, 2.3, 16, 9+k, 2.3)
        m.quad(w.pt(a, .2, 0), w.pt(b, .2, 0), w.pt(b, 1.15, -2.3), w.pt(a, 1.15, -2.3), stone)
        strip(w, a, b, BASE, .2, stone)
        if m.detail:
            m.beam(w.pt(a, 1.35, -.9), w.pt(b, 1.35, -.9), .035, metal("b6bcbc"), 4)
            for i in range(9):
                s = a+.1+(b-a-.2)*i/8
                m.beam(w.pt(s, .5, -.9), w.pt(s, 1.35, -.9), .03, metal("b6bcbc"), 3)
            for i in range(1, 16):
                s = a+(b-a)*i/16
                strip_y = [w.pt(s-.12, 3.44, -.32), w.pt(s+.12, 3.44, -.32),
                           w.pt(s+.12, 3.44, -2.28), w.pt(s-.12, 3.44, -2.28)]
                m.quad(*strip_y[::-1], concrete)


def bridge(m, y, back, z, beams, seed, upper):
    """A floor spanning between the inclined faces of the front piers."""
    x, x1 = jamb_x(y), jamb_x(back)
    w = m.wall((x, y), (-x, y))
    girders(w, 0, 2*x, z, 1.35, beams)
    ribbon(w, 0, 2*x, z+1.35, 1.85, beams*2, seed)
    if upper:
        girders(w, 0, 2*x, z+3.2, upper, beams)
    m.quad((-x, y-.3, z), (-x1, back, z), (x1, back, z), (x, y-.3, z), soffit)
    if m.detail:
        for i in range(1, beams):
            t = i/beams*2-1
            a, b = (t*x, y-.32), (t*x1, back)
            m.box((a[0]+b[0])/2, (a[1]+b[1])/2, z-.2, hypot(a[0]-b[0], a[1]-b[1]), .24, .19,
                  concrete, atan2(b[1]-a[1], b[0]-a[0]), top=False)


def entrance(m):
    w = m.wall(FRONT, flip(FRONT))
    for a, b in ((0, .3), (w.length-.3, w.length)):
        strip(w, a, b, BASE, ROOF, red)
    for k, (w, at) in enumerate(pair(m, JAMB, THROAT)):
        strip(w, 0, w.length, BASE, ROOF, dark_red)
        for i in range(1, 5):
            z = TIERS[i]+1.1
            paint = rooms[i % 2] if (i+k) % 3 == 0 else panes[0]
            strip(w, at(6.7)-.65, at(6.7)+.65, z, z+2.25, paint, .05)
    bridge(m, 17.79, 14.6, TIERS[6], 8, 2, ROOF-25.85)
    bridge(m, 14.8, 10.2, TIERS[5], 6, 5, 0)
    bridge(m, 12.9, 10.2, TIERS[0], 4, 3, 1.35)
    x, x1 = jamb_x(12.6), THROAT[0]
    top = TIERS[0]+4.55
    m.quad((-x, 12.6, top), (-x1, 10.2, top), (x1, 10.2, top), (x, 12.6, top), coping)
    # Broad steps rise toward the passage.
    for i in range(8 if m.detail else 4):
        n = 8 if m.detail else 4
        y = 17.6-(i*.42 if i < n/2 else i*.42+.9)*(8/n)
        x, z = jamb_x(y), 1.2*(i+1)/n
        m.quad((x, y, z-1.2/n), (-x, y, z-1.2/n), (-x, y, z), (x, y, z), stone)
        m.quad((-x, y, z), (-THROAT[0], 10.2, z), (THROAT[0], 10.2, z), (x, y, z), "a5a49e")
    m.light(0, 12, 3.1, 5, "ffc58a")


def court(m):
    """An open trapezoid behind the passage, narrowed by the top floors."""
    lower = [THROAT, (3.9, -3)]
    upper = [(.8, 3), (2.6, -3)]
    mid = TIERS[5]
    for k, (w, at) in enumerate(pair(m, *lower)):
        strip(w, 0, w.length, 1.2, mid, panes[0])
        for z in TIERS[:5]:
            strip(w, 0, w.length, z, z+.75, concrete, .06)
        for i in range(5):
            if (i+k) % 2:
                strip(w, at(3+i)-.9, at(3+i)+.9, TIERS[i]+.85, TIERS[i]+2.9, rooms[0], .06)
    for w, at in pair(m, *upper):
        strip(w, 0, w.length, mid, ROOF, panes[1])
        for z in (mid, TIERS[6], ROOF-1.2):
            strip(w, 0, w.length, z, z+1.1, concrete, .06)
    w = m.wall((.8, 3), (-.8, 3))
    m.quad(*[(x, 3, z) for x, z in ((-.8, mid), (.8, mid), (.8, ROOF), (-.8, ROOF))][::-1], concrete)
    # Undersides beside the opening and north of it.
    a, b = 1.6+2.3*(7.2/13.2), 3.9
    m.quad((-1.6, 10.2, mid), (-a, 3, mid), (a, 3, mid), (1.6, 10.2, mid), soffit)
    for s in (-1, 1):
        q = [(s*.8, 3, mid), (s*2.6, -3, mid), (s*b, -3, mid), (s*a, 3, mid)]
        m.quad(*(q if s < 0 else q[::-1])[::-1], soffit)
    m.quad((3.9, -3, 1.2), (-3.9, -3, 1.2), (-3.9, -3, mid), (3.9, -3, mid), dark_red)
    m.quad((2.6, -3, mid), (-2.6, -3, mid), (-2.6, -3, ROOF), (2.6, -3, ROOF), dark_red)
    m.quad((-1.6, 10.2, 1.2), (-3.9, -3, 1.2), (3.9, -3, 1.2), (1.6, 10.2, 1.2), "8d8d89")
    for s in (-1, 1):
        m.column(s*1.15, -1.95, 1.2, .95, 25.5, red, 14 if m.detail else 8)
    m.light(0, 4, 4, 5, "ffc58a")


def rear(m):
    cove, wide, notch = 9.95, 1.5, .95
    end = 8.93  # where the penthouse meets this wall
    for w, at in pair(m, APEX, SIDE):
        n = w.length
        def brickwork(a, b, z0, z1):
            strip(w, at(a), at(b), z0, z1, red)
        bottom, top = TIERS[1], TIERS[6]+3.2
        brickwork(0, notch, BASE, bottom)
        brickwork(0, notch, top+.4, PENT)
        brickwork(notch, end, BASE, PENT)
        brickwork(end, cove-wide/2, BASE, ROOF)
        brickwork(cove+wide/2, n, BASE, ROOF)
        brickwork(cove-wide/2, cove+wide/2, BASE, TIERS[0])
        brickwork(cove-wide/2, cove+wide/2, top+.35, ROOF)
        a, b = sorted((at(cove-wide/2), at(cove+wide/2)))
        z0, z1, d = TIERS[0], top+.35, -.9
        strip(w, a, b, z0, z1, "4b3732", d)
        m.quad(w.pt(a, z0, d), w.pt(a, z0, 0), w.pt(a, z1, 0), w.pt(a, z1, d), dark_red)
        m.quad(w.pt(b, z0, 0), w.pt(b, z0, d), w.pt(b, z1, d), w.pt(b, z1, 0), dark_red)
        ledge(w, a, b, z0, 0, d, concrete)
        ledge(w, a, b, z1, 0, d, dark_red, False)
        for z in TIERS[1:]:
            strip(w, a, b, z, z+.7, concrete, -.2)
            ledge(w, a, b, z+.7, -.2, d, concrete)
            ledge(w, a, b, z, -.2, d, soffit, False)
        # Alley garage and pedestrian doors, kept plain.
        strip(w, at(cove+3)-1.5, at(cove+3)+1.5, 0, 2.7, "5c5d5c", .04)
    # Narrow windows cut across the rear corner.
    t = notch/hypot(SIDE[0], SIDE[1]-APEX[1])
    p = (SIDE[0]*t, APEX[1]+(SIDE[1]-APEX[1])*t)
    w = m.wall(flip(p), p)
    for i, z in enumerate(TIERS[1:]):
        strip(w, 0, w.length, z, z+.75, concrete)
        strip(w, 0, w.length, z+.75, z+3.2, rooms[0] if i in (1, 4) else panes[i % 2])
    strip(w, 0, w.length, TIERS[6]+3.2, TIERS[6]+3.6, concrete)
    m.tri((*flip(p), TIERS[1]), (*APEX, TIERS[1]), (*p, TIERS[1]), concrete)
    z = TIERS[6]+3.6
    m.tri((*p, z), (*APEX, z), (*flip(p), z), soffit)


def roofscape(m):
    # Penthouse side walls follow the long facades.
    p, q = (5.3, -3), (8.49, -13.26)
    ring = [APEX, q, p, flip(p), flip(q)]
    # Halves meet on the axis, around the opening to the court.
    for s in (-1, 1):
        half = [(0, 17.79), (0, 3), (.8, 3), (2.6, -3), p, q, SIDE, FRONT]
        half = [(s*x, y) for x, y in half]
        m.cap(half if s > 0 else half[::-1], ROOF, roofing)
    for w, at in pair(m, q, p):
        strip(w, 0, w.length, ROOF, PENT, red)
    strip(m.wall(p, flip(p)), 0, 2*p[0], ROOF, PENT, red)
    # Low gravel stop around the main roof.
    for a, b in ((SIDE, FRONT), (FRONT, flip(FRONT))):
        for w, at in (pair(m, a, b) if a == SIDE else [(m.wall(a, b), None)]):
            w.box(w.length/2, ROOF-.02, w.length, .24, .14, coping, -.12)
    # Open equipment court in front, roofed machine room behind.
    inner = [(x*.955, -8.2+(y+8.2)*.955) for x, y in ring]
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, PENT), (*b, PENT), (*d, PENT), (*c, PENT), coping)
    left, right, mid = (-6.3, -7.5), (6.3, -7.5), (0, -9.55)
    deck, pit = PENT-.2, ROOF+.15
    m.cap([inner[0], inner[1], right, mid, left, inner[4]], deck, roofing)
    m.cap([mid, right, inner[2], inner[3], left], pit, "77766f")
    for a, b in ((inner[2], right), (inner[3], inner[2]), (left, inner[3])):
        m.quad((*b, pit), (*a, pit), (*a, PENT), (*b, PENT), dark_red)
    for a, b in ((mid, left), (right, mid)):
        m.quad((*a, pit), (*b, pit), (*b, deck), (*a, deck), dark_red)
    # Cooling tower, packaged unit, hatch and aerial.
    m.box(0, -6.2, pit, 2.5, 4, 2.65, metal("c3c7c5"), bottom=False)
    m.column(0, -5.9, pit+2.65, 1.1, .4, metal("a5abaa"), 16 if m.detail else 8, cap="3c4143")
    m.box(-9.1, -5.2, ROOF, 1.5, 3.2, 1.45, metal("6d8f88"), .31, bottom=False)
    m.box(9.2, 5.6, ROOF, .9, 1.7, .5, metal("9fa3a1"), -.31, bottom=False)
    m.beam((0, -14, deck), (0, -14, MAST), .07, metal("b8bebf"), 4)
    for z, r in ((33.4, .9), (34.5, .65)):
        m.beam((-r, -14, z), (r, -14, z), .045, metal("b8bebf"), 3)
    if m.detail:
        for i in range(4):
            c, s = ((1, 0), (.707, .707), (0, 1), (-.707, .707))[i]
            m.beam((-c, -5.9-s, pit+3.09), (c, -5.9+s, pit+3.09), .07, metal("d8dcda"), 3)
        for x, y in ((-5.8, 9.7), (-5.1, 11.2), (4.6, 12.8), (9.8, -1.5), (12.2, -7), (6.1, 1.5)):
            m.column(x, y, ROOF, .16, .55, metal("a9aca8"), 6)
        for w, at in pair(m, (12.1, -11), (9.9, -4.2))[1:]:
            w.box(w.length/2, ROOF, w.length, .08, 1.05, metal("a6aba8"), 1.9)


def build(m):
    long_side(m)
    entrance(m)
    court(m)
    rear(m)
    roofscape(m)
