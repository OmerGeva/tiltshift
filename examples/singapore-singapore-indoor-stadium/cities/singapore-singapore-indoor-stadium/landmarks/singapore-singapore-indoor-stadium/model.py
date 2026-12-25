"""Singapore Indoor Stadium, Kallang. A concave diamond roof with four open hips.

The long axis is local Y. The main stair and entrance face negative Y (north-northwest).
"""
from math import hypot
from art import ashlar, glass, leaf, lit, metal, pavers, standing_seam, warm, washed

# Published roof: 200 x 120 m, raised to 45 m, 47 m overall. The rest is estimated by eye.
A, B = 60, 100
APOTHEM = A*B/hypot(A, B)
EAVE, CROWN, TOP = 19, 45, 47
GAP = 4.6           # half width of the notch between two roof prows
DECK = 6.4          # upper concourse above the ground


def diamond(d=0, w=GAP):
    """The roof plan moved in by d metres, with a flat of half width w at each corner.

    Even edges are the short corner flats, odd edges the four long faces.
    """
    k = 1-d/APOTHEM
    a, b = A*k, B*k
    x, y = a*(1-w/b), b*(1-w/a)
    return [(-w, -y), (w, -y), (x, -w), (x, w), (w, y), (-w, y), (-x, w), (-x, -w)]


_FOOT = diamond(2.5, 8)
_OUTER = diamond(1.2, 8)
_FRONT = _FOOT[0][1]
STEPS_END = _FRONT-12.8     # 43 risers of 15 cm on 30 cm treads

PLACE = dict(name="Singapore Indoor Stadium", at=[103.87444444444445, 1.3005555555555555],
             group="attraction", angle=207, view=[0, -4, 13, 18.3, 65, 122], detail=95,
             replace=[_FOOT],
             lot=dict(ground=[(-21, STEPS_END-1), (21, STEPS_END-1), (21, -62)]+_OUTER[2:7] +
                      [_OUTER[7], (-21, -62)], surface="plaza"))

STEEL = standing_seam("a9b3b9")
RIDGE = metal("d3d9da")
EDGE = washed("b4c8cc")
SHADE = metal("4e575d")
FASCIA = metal("c3c8c7")
CONCRETE = ashlar("dcd9cf")
PALE = ashlar("ebe8df")
SOFFIT = ashlar("b9b8b1")
WALL = ashlar("cbc7bb")
PANE = glass("40515c")
DARK = glass("2b363e")
LIT = warm("a89a7c")
SKY = glass("6f8794")
GLOW = washed("b9d2d6")
PAVING = pavers("b9b0a2")
TREAD = ashlar("a89f8d")
GREEN = leaf("54703f")


def facing(m, ring, toward, tint):
    """A polygon wound so that it is seen from the given direction."""
    a, b, c = ring[:3]
    u, v = [q-p for p, q in zip(a, b)], [q-p for p, q in zip(a, c)]
    n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
    if sum(p*q for p, q in zip(n, toward)) < 0:
        ring = ring[::-1]
    for i in range(1, len(ring)-1):
        m.tri(ring[0], ring[i], ring[i+1], tint)


def turn(i, p):
    """Mirror one hip onto another. 0 and 2 are the ends, 1 and 3 the sides."""
    u, r, z = p         # across the hip, out from the centre, height
    return ((u, -r, z), (r, u, z), (-u, r, z), (-r, -u, z))[i]


def profile(t):
    """Inset from the eave and height, along the hanging curve of the roof."""
    return t*.865*APOTHEM, EAVE+(CROWN-EAVE)*t**1.62, GAP-1.7*t


def roof(m):
    n = 12 if m.detail else 7
    stations = [profile(i/n) for i in range(n+1)]
    rings = [([(*p, z) for p in diamond(d, w)]) for d, z, w in stations]
    for low, high in zip(rings, rings[1:]):
        for j in (1, 3, 5, 7):
            k = (j+1) % 8
            m.quad(low[j], low[k], high[k], high[j], STEEL)
    # Each hip is a sunken strip of stepped lights held between two raised edges.
    for i in range(4):
        long = i % 2 == 0
        def hip(t, side=0, drop=0):
            d, z, w = profile(t)
            r = (B if long else A)*(1-d/APOTHEM)
            r -= w*(B/A if long else A/B)
            return turn(i, (side*w, r, z-drop))
        out = turn(i, (0, 1, 0))
        ts = [.035]+[j/n for j in range(1, n+1)]
        for a, b in zip(ts, ts[1:]):
            facing(m, [hip(a, -1, 1.3), hip(a, 1, 1.3), hip(b, 1, 1.3), hip(b, -1, 1.3)], (0, 0, 1), SKY)
            for s in (-1, 1):
                side = turn(i, (-s, 0, 0))
                facing(m, [hip(a, s, 1.3), hip(a, s), hip(b, s), hip(b, s, 1.3)], side, RIDGE)
        count = 21 if m.detail else 9
        for j in range(count):
            t = .06+.9*j/(count-1)
            c, e = hip(t, -1, .75), hip(t, 1, .75)
            m.beam(c, e, .34 if m.detail else .55, RIDGE if j % 3 else GLOW, 4)
        if m.detail:
            for s in (-1, 1):
                for a, b in zip(ts, ts[1:]):
                    m.beam(hip(a, s, -.08), hip(b, s, -.08), .2, EDGE, 4)
    # Floodlight on the steel, strongest near the crown.
    for t, radius in ((.32, 34), (.72, 26)):
        d, z, w = profile(t)
        for j in (1, 3, 5, 7):
            ring = diamond(d, w)
            a, b = ring[j], ring[(j+1) % 8]
            m.light((a[0]+b[0])/2, (a[1]+b[1])/2, z+5, radius, "9fc4cc")
    crown = diamond(profile(1)[0], profile(1)[2])
    m.cap(crown, CROWN-.35, SHADE)
    # Upturned blades beside the four hips, and the plant box between them.
    for j in (1, 3, 5, 7):
        a, b = crown[j], crown[(j+1) % 8]
        w = m.wall(a, b)
        for s in (.75, w.length-.75):
            w.box(s, CROWN-1.2, 1.5, .5, 2.55, RIDGE, -.25)
    m.box(0, 0, CROWN-.35, 3.4, 6.6, 2, PALE, top=FASCIA)
    m.column(0, 0, 46.65, .32, TOP-46.65, lit("e2523d"), 6)
    m.light(0, 0, TOP, 5, "ff5544")


# Section through the eave: inset, height and the paint of the face below that point.
SECTION = [(0, EAVE, FASCIA), (.35, 16.7, SHADE), (1.7, 16.5, SHADE), (1.7, 15.2, PALE),
           (.9, 15.1, PALE), (1.25, 12.9, SOFFIT), (8.5, 11.3, SOFFIT)]


def eaves(m):
    rings = [[(*p, z) for p in diamond(d)] for d, z, _ in SECTION]
    back = diamond(9)
    for (low, high, (_, _, tint)) in zip(rings[1:], rings, SECTION):
        for j in (1, 3, 5, 7):
            k = (j+1) % 8
            m.quad(low[j], low[k], high[k], high[j], tint)
    # The four beams stop at the corner notches. Close their ends.
    for j in range(8):
        hip = j//2
        side = (1 if j % 2 else -1)
        toward = turn(hip, (-side, 0, 0))
        for a, b in zip(rings, rings[1:]):
            p, q = a[j], b[j]
            facing(m, [p, q, (*back[j], q[2]), (*back[j], p[2])], toward, CONCRETE)
    if not m.detail:
        return
    for j in (1, 3, 5, 7):
        a, b = rings[0][j][:2], rings[0][(j+1) % 8][:2]
        w = m.wall(a, b)
        for i in range(15):
            w.panel(w.length*(i+.5)/15, 17.55, 1.0, .5, SHADE, -.1)
        m.beam((*a, EAVE+.02), (*b, EAVE+.02), .17, RIDGE, 4)


def concourse(m):
    """Glazed upper gallery behind raking concrete fins."""
    inner = diamond(8.5)
    m.prism(diamond(2.5, 8), 0, DECK, WALL, TREAD)
    m.sides(inner, DECK, inner, 11.4, CONCRETE)
    walls = m.walls(inner)
    for f, j in enumerate((1, 3, 5, 7)):
        w = walls[j]
        bays = 13
        pitch = w.length/bays
        for i in range(bays):
            s = pitch*(i+.5)
            on = (i*7+f*5+i*i*3) % 11 < 4
            w.panel(s, DECK+.55, pitch-1.5, 3.95, LIT if on else PANE, .06)
            if m.detail:
                for u in (-.17, .17):
                    w.panel(s+u*pitch, DECK+.55, .13, 3.95, FASCIA, .1)
                w.panel(s, DECK+3.1, pitch-1.5, .12, FASCIA, .1)
        for i in range(bays+1):
            s = min(max(pitch*i, .5), w.length-.5)
            # Fin: slim at the deck, reaching out under the edge beam.
            shape = [(.0, DECK), (1.3, DECK), (6.6, 12.75), (0, 11.3)]
            for t in (-.42, .42):
                facing(m, [w.pt(s+t, z, o) for o, z in shape],
                       (w.cs*t, w.sn*t, 0), CONCRETE)
            facing(m, [w.pt(s-.42, DECK, 1.3), w.pt(s+.42, DECK, 1.3),
                       w.pt(s+.42, 12.75, 6.6), w.pt(s-.42, 12.75, 6.6)], (w.sn, -w.cs, 0), PALE)
        for q in (.2, .5, .8):
            m.light(*w.xy(w.length*q, 3), DECK+1, 11, "ffd9a0")
    # Ground floor doors, vents and service bays set in the plain base.
    for f, w in enumerate(m.walls(diamond(2.5, 8))):
        if f % 2 == 0:
            continue
        for i in range(10):
            s = w.length*(i+.5)/10
            on = (i*5+f*3) % 9 < 3
            w.panel(s, .35, 5.6, 3.5, LIT if on else DARK, .06)
            if m.detail:
                w.panel(s, .35, .16, 3.5, FASCIA, .1)
                w.box(s, 4.0, 6.4, .7, .3, PALE, .3)
        if m.detail:
            w.box(w.length/2, DECK, w.length, .3, 1, PALE, -.2)


def corner(m, i):
    """Recessed panel wall and braced glass lobby between two prows."""
    r = -diamond(8.5)[0][1] if i % 2 == 0 else diamond(8.5)[2][0]
    front = r+.35

    def at(u, z, out=0):
        return turn(i, (u, front+out, z))
    toward = turn(i, (0, 1, 0))

    def face(u0, u1, z0, z1, tint, out=0):
        facing(m, [at(u0, z0, out), at(u1, z0, out), at(u1, z1, out), at(u0, z1, out)], toward, tint)
    face(-GAP, GAP, 12.4, 19.3, PALE)
    face(-GAP, GAP, DECK, 12.4, PANE)
    for u in (-3.1, 0, 3.1):
        face(u-.75, u+.75, DECK+.1, DECK+2.7, LIT if u else DARK, .05)
    zig = [(-4.3, 12.3), (-2.15, DECK+.1), (0, 12.3), (2.15, DECK+.1), (4.3, 12.3)]
    for (u, z), (v, q) in zip(zig, zig[1:]):
        m.beam(at(u, z, .35), at(v, q, .35), .2, RIDGE, 4)
    if m.detail:
        for u in (-1.6, 1.6):
            face(u-.3, u+.3, 14.6, 15.4, SHADE, .05)
        for z in (14.2, 16.4):
            face(-GAP, GAP, z, z+.09, SOFFIT, .05)
        face(-GAP, GAP, DECK+3, DECK+3.14, FASCIA, .08)
    m.light(*at(0, DECK+2, 3), 12, "ffe0ae")


def stair(m):
    """Broad steps to the main lobby, between terraced planters."""
    y0, y1 = STEPS_END, _FRONT+.3
    count = 20 if m.detail else 7
    for i in range(count):
        a = y0+(y1-y0)*i/count
        z0, z1 = DECK*i/count, DECK*(i+1)/count
        w = 8
        m.quad((-w, a, z0), (w, a, z0), (w, a, z1), (-w, a, z1), PALE if m.detail else TREAD)
        b = y0+(y1-y0)*(i+1)/count
        m.quad((-w, a, z1), (w, a, z1), (w, b, z1), (-w, b, z1), TREAD)
    for s in (-1, 1):
        for t in range(3):
            y = y0+1+t*3.9
            depth = _FRONT+11-y
            m.box(s*14, y+depth/2, 0, 12, depth, DECK*(t+1)/3, PALE, top=WALL, bottom=False)
            m.box(s*14.2, y+1.9, DECK*(t+1)/3, 10, 2.6, .75, GREEN, bottom=False)
        if m.detail:
            for u in (s*7.4, s*2.7):
                a, b = (u, y0+.4, 1.15), (u, y1, DECK+1.05)
                m.beam(a, b, .07, RIDGE, 4)
                for q in range(6):
                    x, y, z = [p+(v-p)*q/5 for p, v in zip(a, b)]
                    m.beam((x, y, z-1.05), (x, y, z), .05, RIDGE, 4)
        for q in range(3):
            y, z = y0+2+q*3.9, DECK*(q+1)/3
            m.column(s*8.8, y, z, .1, 2.6, SHADE, 5)
            m.column(s*8.8, y, z+2.6, .55, .45, lit("ffd9a0"), 4, upper=.1)
            m.light(s*8.8, y, z+2.5, 5, "ffd9a0")


def build(m):
    roof(m)
    eaves(m)
    concourse(m)
    for i in range(4):
        corner(m, i)
    stair(m)
    m.cap(PLACE["lot"]["ground"], .04, PAVING)
