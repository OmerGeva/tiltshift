"""BNY Mellon Center, 1735 Market Street, Philadelphia, completed in 1990.

Metres from the tower axis, with Market Street on the negative Y side. Zero is
12.0 m NAVD88. Plan and heights follow the 2015 federal lidar.
"""
from art import ashlar, floodlit, glass, metal, warm, window

PLACE = dict(
    name="BNY Mellon Center",
    at=[-75.16952143, 39.95363694],
    angle=-9.1,
    group="attraction",
    view=[0, 0, 118, 17.02, 60, 32],
    detail=42,
    replace=[[[-25.1, -36.6], [25.1, -36.6], [25.1, 36.6], [-25.1, 36.6]]],
    lot=dict(ground=[-26.1, -37.6, 26.1, 37.6], surface="plaza"),
)

GRANITE = ashlar("aaa59c")        # podium
LEDGE = "bcb8af"
PALE = "dddcd8"                   # tower stone and metal
SOFFIT = "a3a5a4"
ROOF = "a9aaa7"
BLUE = glass("6482a0")
DEEP = glass("35495b")
GRILLE = metal("6d7880")
LATTICE = floodlit("d8d9d6")
ROOM = window("6b88a4")
SHOP = warm("5e6a6c")

STREET, WEST = 36.6, 25.1         # podium faces
RECESS, FRONT = 8.95, 33.25       # half width and face of the middle of the podium
LOW, HIGH, BLOCK = 20.0, 26.05, 37.5
SHOULDER = 24.7                   # upper podium
FACE = 23.45                      # face of each shaft arm
FLOOR = 4.09
BELTS = (192.6, 200.4)            # two stone courses under the brackets
FLARE, SOFF, TOP = 200.9, 207.7, 209.9
OUT = 25.55                       # edge of the cornice
CROWN, CORE, APEX = 218.7, 12.6, 241.4


def arm(z):
    """Half width of a shaft arm. The corner notches open with height."""
    return 19.5-(min(z, 193.5)-BLOCK)*.0189


def at(i, s, out, z):
    """Side i, counterclockwise from Market Street, s to the right."""
    c, d = ((1, 0), (0, 1), (-1, 0), (0, -1))[i]
    return s*c+out*d, s*d-out*c, z


def plan(outer, half, inner):
    """A square with a broad bay stepping out of each side."""
    return [at(i, s, o, 0)[:2] for i in range(4)
            for s, o in ((-half, inner), (-half, outer), (half, outer), (half, inner))
            + (((inner, inner),) if inner != half else ())]


def strip(m, i, a, b, z, top, out, tint, back=None, a2=None, b2=None, out2=None):
    """A raised course or pier on side i, optionally tapered and leaning."""
    a2, b2 = a if a2 is None else a2, b if b2 is None else b2
    out2 = out if out2 is None else out2
    m.quad(at(i, a, out, z), at(i, b, out, z), at(i, b2, out2, top), at(i, a2, out2, top), tint)
    if back is not None:
        m.quad(at(i, a, back, z), at(i, a, out, z), at(i, a2, out2, top), at(i, a2, back, top), tint)
        m.quad(at(i, b, out, z), at(i, b, back, z), at(i, b2, back, top), at(i, b2, out2, top), tint)


def busy(i, floor, bay):
    """The same scattered rooms are occupied at both detail levels."""
    n = (i*7919+floor*104729+bay*1299709) & 0xffffff
    n = (n ^ (n >> 7))*2654435761 & 0xffffffff
    n = (n ^ (n >> 15))*2246822519 & 0xffffffff
    return (n >> 9) % 100 < (18 if (floor*5+i*3) % 7 < 2 else 7)


def windows(m, i, positions, out, z, w, h, seed):
    for j, s in enumerate(positions):
        light = busy(i+seed, int(z*3), j)
        if m.detail or light:
            strip(m, i, s-w/2, s+w/2, z, z+h, out+.12, ROOM if light else DEEP)
            if m.detail:
                strip(m, i, s-.05, s+.05, z, z+h, out+.19, LEDGE)


def podium(m):
    # Two stone pavilions face each street, with a lower screen between them.
    a, b, c, d = WEST, STREET, RECESS, 25.3
    m.prism([(-a, -b), (-c, -b), (-c, -d), (c, -d), (c, -b), (a, -b),
             (a, b), (c, b), (c, d), (-c, d), (-c, b), (-a, b)], 0, HIGH, GRANITE, ROOF)
    for i in (0, 2):
        m.quad(at(i, -c, FRONT, 0), at(i, c, FRONT, 0), at(i, c, FRONT, 21.2), at(i, -c, FRONT, 21.2), GRANITE)
        m.quad(at(i, -c, FRONT, 21.2), at(i, c, FRONT, 21.2), at(i, c, FRONT-.5, 21.2), at(i, -c, FRONT-.5, 21.2), LEDGE)
        m.quad(at(i, c, FRONT-.5, LOW), at(i, -c, FRONT-.5, LOW), at(i, -c, FRONT-.5, 21.2), at(i, c, FRONT-.5, 21.2), LEDGE)
        m.quad(at(i, -c, FRONT-.5, LOW), at(i, c, FRONT-.5, LOW), at(i, c, d, LOW), at(i, -c, d, LOW), ROOF)
        # A tall glazed entrance screen, simplified, with a blank lintel.
        for j in range(5):
            s = -7+3.5*j
            strip(m, i, s-1.35, s+1.35, .3, 9.8, FRONT+.12, SHOP if j in (1, 2, 3) else DEEP)
            strip(m, i, s-1.35, s+1.35, 13.3, 19.2, FRONT+.12, DEEP)
            if m.detail:
                strip(m, i, s-1.35, s+1.35, 4.6, 5, FRONT+.2, LEDGE)
                strip(m, i, s-.06, s+.06, .3, 9.8, FRONT+.2, LEDGE)
                strip(m, i, s-1.35, s+1.35, 16, 16.5, FRONT+.2, LEDGE)
        strip(m, i, -c, c, 10.2, 10.75, FRONT+.3, LEDGE, FRONT)
        strip(m, i, -c, c, 20.3, 21.2, FRONT+.3, LEDGE, FRONT)

    # Cornices: a deep one on the roof edge and a thin course below the grilles.
    runs = [(0, -a, -c, b), (0, c, a, b), (2, -a, -c, b), (2, c, a, b), (1, -b, b, a), (3, -b, b, a)]
    for i, p, q, out in runs:
        for z, h, k in ((25.1, 1.25, .55), (19.1, .5, .28)):
            strip(m, i, p-k, q+k, z, z+h, out+k, LEDGE, out)
            if z > 20:
                m.quad(at(i, p-k, out+k, z+h), at(i, q+k, out+k, z+h),
                       at(i, q+k, out-.4, z+h), at(i, p-k, out-.4, z+h), LEDGE)
                m.quad(at(i, p-k, out, z), at(i, q+k, out, z), at(i, q+k, out+k, z), at(i, p-k, out+k, z), SOFFIT)
        n = 4 if q-p < 20 else 18
        step = (q-p-1.2)/n
        spots = [p+.6+step*(j+.5) for j in range(n)]
        for j, s in enumerate(spots):
            strip(m, i, s-1.3, s+1.3, .5, 4.4, out+.12, SHOP if (j*5+i) % 4 == 0 else DEEP)
        for k, z in enumerate((6.6, 10.7, 14.8)):
            windows(m, i, spots, out, z, 2.3, 2.4, 11+k)
            if not m.detail:
                strip(m, i, p+1, q-1, z, z+2.4, out+.07, glass("6f7a80"))
        if m.detail:
            strip(m, i, p, q, 5.2, 5.6, out+.2, LEDGE, out)
            for s in spots:
                strip(m, i, s-1.2, s+1.2, 20.7, 23.5, out+.12, GRILLE)
                strip(m, i, s-.2, s+.2, 20.7, 23.5, out+.2, LEDGE)
                strip(m, i, s-step/2-.1, s-step/2+.1, 19.6, 25.1, out+.24, LEDGE)

    # Four corner blocks carry the shaft down to the podium roof.
    e, g = SHOULDER, 23.6
    m.prism([at(i, s, o, 0)[:2] for i in range(4)
             for s, o in ((-e, e), (-c, e), (-c, g), (c, g), (c, e))], HIGH, BLOCK+.4, ashlar("b9b6ae"), ROOF)
    for i in range(4):
        for p, q in ((-e, -c), (c, e)):
            spots = [p+(q-p)*(j+.5)/4 for j in range(4)]
            for k in range(3):
                z = HIGH+1+k*3.65
                windows(m, i, spots, e, z, 2.1, 2, 21+k)
                if not m.detail:
                    strip(m, i, p+.8, q-.8, z, z+2, e+.07, glass("6f7a80"))
                strip(m, i, p-.2, q+.2, z+2.35, z+2.75, e+.25, LEDGE, e if m.detail else None)
        for j in range(6):
            s = -7.5+3*j
            strip(m, i, s-.95, s+.95, HIGH+.3, BLOCK-.6, g+.1, DEEP)
            if m.detail:
                for k in (1, 2):
                    strip(m, i, s-.95, s+.95, HIGH+k*3.65, HIGH+k*3.65+.7, g+.18, PALE)
    # Shallow dishes stand on the four corner terraces.
    for x in (-22.7, 22.7):
        for y in (-22.7, 22.7):
            m.column(x, y, BLOCK+.4, .5, 1.5, PALE, 12 if m.detail else 6, 1.95)


def shaft(m):
    z0, z1 = BLOCK, 193.5
    a0, a1 = arm(z0), arm(z1)
    for i in range(4):
        def notch(e, p, q, z, top, raise_, tint):
            """A strip on the side of an arm, between p and q out from the axis."""
            u, v = [arm(k)+raise_ for k in (z, top)]
            pts = [at(i, e*u, p(z), z), at(i, e*u, q(z), z), at(i, e*v, q(top), top), at(i, e*v, p(top), top)]
            m.quad(*(pts[::-1] if e > 0 else pts), tint)

        # The glass of one arm: a front and two leaning returns in the notches.
        for lo, hi in ((z0, z1), (z1, SOFF)):
            strip(m, i, -arm(lo), arm(lo), lo, hi, FACE, BLUE, a2=-arm(hi), b2=arm(hi))
            for e in (-1, 1):
                notch(e, arm, lambda z: FACE, lo, hi, 0, BLUE)
                strip(m, i, e*arm(lo)-(1.55 if e > 0 else 0), e*arm(lo)+(1.55 if e < 0 else 0), lo, hi,
                      FACE+.22, PALE, a2=e*arm(hi)-(1.55 if e > 0 else 0), b2=e*arm(hi)+(1.55 if e < 0 else 0))
                notch(e, lambda z: FACE-1.1, lambda z: FACE+.22, lo, hi, .2, PALE)
                notch(e, arm, lambda z: arm(z)+.55, lo, hi, .2, PALE)

        # Ribbon windows on the wings. Paired stone slats mark every storey.
        floors = 38
        for k in range(floors):
            z = z0+FLOOR*k
            w = arm(z+.5)
            for e in (-1, 1):
                p, q = sorted((e*9.3, e*(w-1.5)))
                for y, h in (((0, .5), (.95, .5)) if m.detail else ((.2, .95),)):
                    strip(m, i, p, q, z+y, z+y+h, FACE+.16, PALE)
                    if m.detail:
                        notch(e, lambda z: arm(z)+.5, lambda z: FACE-1.05, z+y, z+y+h, .14, PALE)
                    elif k % 2 == 0:
                        notch(e, lambda z: arm(z)+.5, lambda z: FACE-1.05, z+y, z+y+h, .14, PALE)
                for j in range(3):
                    if busy(i, k, j+(4 if e > 0 else 0)):
                        s = e*(10.7+2.65*j)
                        if abs(s)+1.2 < w-1.5:
                            strip(m, i, s-1.2, s+1.2, z+1.6, z+3.9, FACE+.11, ROOM)
                if busy(i+4, k, 9+e):
                    notch(e, lambda z: arm(z)+.7, lambda z: FACE-1.2, z+1.6, z+3.9, .09, ROOM)
            for j in range(6):
                if busy(i+8, k, j):
                    s = -7.5+3*j
                    strip(m, i, s-1.15, s+1.15, z+1.1, z+3.9, FACE+.11, ROOM)
            if m.detail and k:
                strip(m, i, -8.7, 8.7, z+.4, z+.62, FACE+.08, metal("8fa3b0"))
            # Small square medallions in the outer bays, every third storey.
            if m.detail and k % 3 == 0:
                for s in (-7.5, 7.5):
                    strip(m, i, s-1.2, s+1.2, z+.1, z+1.35, FACE+.28, PALE)
                    strip(m, i, s-.3, s+.3, z+.4, z+1, FACE+.34, DEEP)

        # Projecting ribs run from the podium roof to the first course.
        for j in range(7):
            s = -9+3*j
            r = .34 if 0 < j < 6 else .5
            strip(m, i, s-r, s+r, HIGH, BELTS[0], FACE+.62, PALE, FACE)

        # Two stone courses, with tall windows between them.
        w = arm(200)
        for z, h in ((BELTS[0], 1.5), (BELTS[1], 1.4)):
            strip(m, i, -w-.2, w+.2, z, z+h, FACE+.4, PALE, 16.5)
        for j in range(5):
            s = -6+3*j
            strip(m, i, s-.3, s+.3, BELTS[0]+1.5, BELTS[1], FACE+.35, PALE)
        for e in (-1, 1):
            p, q = sorted((e*9, e*(w-1.5)))
            strip(m, i, p, q, 196.8, 197.7, FACE+.2, PALE)
            strip(m, i, e*9-.4, e*9+.4, BELTS[0]+1.5, BELTS[1], FACE+.35, PALE)

        # Curved brackets lean out to the cornice.
        w = arm(205)
        steps = 4 if m.detail else 2
        curve = [(FLARE+.9+(SOFF-FLARE-.9)*t/steps, FACE+.3+(OUT-FACE-.5)*(t/steps)**2.2) for t in range(steps+1)]
        for s, r in [(3*j, .42) for j in range(-4, 5)]+[(-w+.75, .75), (w-.75, .75)]:
            for (z, out), (top, lean) in zip(curve, curve[1:]):
                strip(m, i, s-r, s+r, z, top, out, PALE, FACE-.05, out2=lean)
        m.quad(at(i, -w, FACE, SOFF), at(i, w, FACE, SOFF), at(i, w, OUT, SOFF), at(i, -w, OUT, SOFF), SOFFIT)
    half = arm(205)+.05
    ring = plan(OUT, half, half)
    m.prism(ring, SOFF, TOP, PALE, ROOF)
    if m.detail:
        for i in range(4):
            strip(m, i, -half-.15, half+.15, SOFF+1.4, TOP, OUT+.15, "dededa", OUT)


def crown(m):
    # A cross-shaped stage with four sunken terraces behind its parapets.
    body, flare = plan(16.5, 10.3, 12.5), plan(17.65, 10.9, 12.7)
    m.prism(body, TOP, 217.1, PALE, cap=False)
    m.sides(body, 217.1, flare, CROWN, PALE)
    wells = [[at(i, s, o, 0)[:2] for s, o in ((-9.2, 15.6), (9.2, 15.6), (9.2, 12.75), (-9.2, 12.75))]
             for i in range(4)]
    m.cap(flare, CROWN, "dcdcd8", [p[::-1] for p in wells])
    for p in wells:
        m.sides(p[::-1], 214.2, p[::-1], CROWN, SOFFIT)
        m.cap(p, 214.2, ROOF)
    for i in range(4):
        for j in range(5):
            s = -6+3*j
            strip(m, i, s-.95, s+.95, 211.4, 216, 16.62, DEEP)
            if m.detail:
                strip(m, i, s-.95, s+.95, 213.5, 213.75, 16.7, PALE)
        if m.detail:
            for j in range(6):
                s = -7.5+3*j
                strip(m, i, s-.3, s+.3, 211, 217.1, 16.85, PALE, 16.5, out2=17.4)
    m.box(0, 0, CROWN-.1, 2*CORE, 2*CORE, 3, PALE, top=False)
    m.box(0, 0, 221.3, 2*CORE+.4, 2*CORE+.4, .5, "dcdcd8", top=ROOF)
    for s in (-1, 1):                    # vent drums on opposite corners
        m.column(s*12.05, s*12.05, 221.8, .62, 2.5, PALE, 10 if m.detail else 6)

    # The open pyramid: a dark inner volume behind a white diagonal lattice.
    z, r = 221.8, 11.85
    rise = APEX-z

    def slope(i, s, t, lift=0):
        """s from -1 to 1 along a level, t from the base to the apex."""
        k = 1-t
        x, y, h = at(i, s*r*k, r*k+lift*.86, z+rise*t+lift*.5)
        return x, y, h

    core = 10.9
    m.prism([(-core, -core), (core, -core), (core, core), (-core, core)], z, z+rise*core/r-.4,
            DEEP, cap=False, roof=[(0, 0)]*4)
    # A solid tip closes the lattice at the measured peak.
    tip = 1.35
    m.prism([(-tip, -tip), (tip, -tip), (tip, tip), (-tip, tip)], APEX-rise*tip/r, APEX,
            LATTICE, cap=False, roof=[(0, 0)]*4)
    n = 8
    for i in range(4):
        def slat(p, q, wide):
            a, b = slope(i, *p), slope(i, *q)
            d = [v-u for u, v in zip(a, b)]
            out = at(i, 0, rise, r)       # normal of this side
            c = [d[1]*out[2]-d[2]*out[1], d[2]*out[0]-d[0]*out[2], d[0]*out[1]-d[1]*out[0]]
            size = sum(v*v for v in c)**.5
            c = [v/size*wide/2 for v in c]
            m.quad([u+v for u, v in zip(a, c)], [u+v for u, v in zip(b, c)],
                   [u-v for u, v in zip(b, c)], [u-v for u, v in zip(a, c)], LATTICE)

        for k in range(1, n):
            t = k/n
            # Lines parallel to the two hips, then level lines.
            slat((1-2*t, 0), (1, t), .5)
            slat((2*t-1, 0), (-1, t), .5)
            if m.detail:
                slat((-1, t), (1, t), .42)
        slat((-1, .014), (1, .014), .6)
        a, b = slope(i, 1, 0), (0, 0, APEX)
        # Wide hip members close the corners and reach the measured peak.
        m.tri(slope(i, 1-1.3/r, 0), a, b, LATTICE)
        a = slope(i, -1, 0)
        m.tri(a, slope(i, -1+1.3/r, 0), b, LATTICE)


def build(m):
    podium(m)
    shaft(m)
    crown(m)
