"""T-Mobile Arena. An oval bowl with a glazed northeast front, a ribbed silver
north flank and layered bronze shingles around the west and south.

Local +X runs along the long axis toward the northeast. Plan, roof heights and
low wings come from the USGS survey. Wall curvature below the rim, seams,
openings and colors are interpreted. Signs and screen are deliberately blank.
"""
from bisect import bisect_right
from math import atan2, cos, exp, hypot, pi, radians, sin
from art import clear_glass, curtain, display, glass, glow, metal, warm

PLACE = dict(
    name="T-Mobile Arena",
    at=[-115.17813288, 36.10287814],
    angle=37.73,
    group="stadium",
    order=20,
    detail=70,
    replace=[],
    view=[4, 0, 13, 17.6, 61, 224],
)

A, B = 93.2, 72.4        # measured semi-axes
RING = 34.6              # flat roof around the dome
SILVER = metal("b4bbc0")
WHITE = "e4e3df"
TPO = "e6e3db"
DARK = "2c3034"
BRONZE = ["6e432f", "80503a", "925d41", "a56c49", "b67d55", "c39068"]
TAN = "b08a58"
WING = "d9d3c6"


def lerp(x, table):
    """Piecewise linear lookup in rows of (x, value)."""
    xs = [p[0] for p in table]
    i = min(max(bisect_right(xs, x), 1), len(xs)-1)
    (a, p), (b, q) = table[i-1], table[i]
    return p+(q-p)*min(1, max(0, (x-a)/(b-a)))


def oval(d, out=0.):
    """A point at ellipse parameter d degrees, moved out along the normal."""
    c, s = cos(radians(d)), sin(radians(d))
    nx, ny = c/A, s/B
    k = out/hypot(nx, ny)
    return A*c+nx*k, B*s+ny*k


def swell(z):
    return lerp(z, [(-3, -9.5), (5, -7), (11, -2.8), (17, -.3), (23, .6),
                    (29, .4), (33, -.6), (36.2, -1.6)])


def skin(d, z, out=0.):
    return (*oval(d, swell(z)+out), z)


def rim(d):
    d %= 360
    return 35.7-.9*exp(-((d-163)/24)**2)+.4*exp(-((d-290)/30)**2)


def front(z, out=0.):
    """Offset of the inset glass wall."""
    return lerp(z, [(8, -7.), (36, -2.9)])+out


def left(z): return lerp(z, [(5, -30), (36, -24.5)])
def right(z): return lerp(z, [(10, -5), (36, 19.5)])
def seamline(z): return lerp(z, [(5, 97), (36, 84)])  # silver meets bronze


def sheet(m, rows, paint):
    """Join rows of points. Each row runs left to right, bottom row first."""
    for j, (low, high) in enumerate(zip(rows, rows[1:])):
        for i in range(len(low)-1):
            m.quad(low[i], low[i+1], high[i+1], high[i],
                   paint(i, j) if callable(paint) else paint)


def ribbon(m, path, paint, inside=None, depth=.6):
    """A thin upstand. Path rows are x, y, bottom, top with outside on the right."""
    n = len(path)
    inner = []
    for i, (x, y, _, top) in enumerate(path):
        a, b = path[max(0, i-1)], path[min(n-1, i+1)]
        q = hypot(b[0]-a[0], b[1]-a[1])
        inner.append((x-(b[1]-a[1])/q*depth, y+(b[0]-a[0])/q*depth))
    for i in range(n-1):
        (x, y, z, t), (u, v, w, s) = path[i:i+2]
        p, q = inner[i:i+2]
        m.quad((x, y, z), (u, v, w), (u, v, s), (x, y, t), paint)
        m.quad((x, y, t), (u, v, s), (*q, s), (*p, t), paint)
        lo, hi = (z, w) if inside is None else (inside, inside)
        m.quad((*q, lo-.1), (*p, lo-.1), (*p, t), (*q, s), paint)


def smooth(points, step):
    """Catmull-Rom interpolation through measured points."""
    out = []
    for i in range(len(points)-1):
        p = [points[max(0, min(len(points)-1, i+k))] for k in (-1, 0, 1, 2)]
        for j in range(step):
            t = j/step
            out.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)
                             for a, b, c, d in zip(*p)))
    return out+[tuple(points[-1])]


def roof(m):
    step = 5 if m.detail else 10
    ds = list(range(0, 360, step))
    # Parapet with a real inner face.
    for a, b in zip(ds, ds[1:]+[360]):
        za, zb = rim(a), rim(b)
        oa, ob = swell(za), swell(zb)
        p, q = oval(a, oa-.9), oval(b, ob-.9)
        cap = WHITE if a >= 335 or a < 90 else "a9805f"
        m.quad((*oval(a, oa), za), (*oval(b, ob), zb), (*q, zb), (*p, za), cap)
        m.quad((*q, RING-1.6), (*p, RING-1.6), (*p, za), (*q, zb), "c9c4b9")
    outer = [oval(d, swell(rim(d))-.9) for d in ds]

    # Open crescent well at the southwest rim, floor surveyed near 24.5 m.
    arc = list(range(160, 231, 5 if m.detail else 10))
    def width(d): return 2.2+6.8*sin(pi*(d-160)/70)
    far = [oval(d, -4.2) for d in arc]
    near = [oval(d, -4.2-width(d)) for d in arc]
    well = far+near[::-1]
    base = dome_ring(71, 56.5, m)
    m.cap(outer, RING, "d9d4c9", holes=(base, well))
    m.cap(well, 24.5, "77736b")
    for path, flip in ((far, False), (near, True)):
        for a, b in zip(path, path[1:]):
            if flip:
                a, b = b, a
            m.quad((*b, 24.5), (*a, 24.5), (*a, RING), (*b, RING), "5e5145")
    for i in range(1, len(arc)-1, 1 if not m.detail else 2):
        m.beam((*far[i], 34.1), (*near[i], 34.1), .38, WHITE, 4)

    # Nested contours measured from the double-curved membrane roof.
    levels = [(71, 56.5, RING), (67, 53, 35.6), (62, 49, 37.1), (55, 43, 39.1),
              (49, 35.5, 41), (42, 28, 42.6), (27, 18, 43.9), (12, 8, 44.8)]
    rings = [(dome_ring(a, b, m), z) for a, b, z in levels]
    for (a, z), (b, w) in zip(rings, rings[1:]):
        m.sides(a, z, b, w, TPO)
    m.cap(rings[-1][0], 44.8, TPO)
    if m.detail:
        for k in range(0, len(base), 4):
            for (a, z), (b, w) in zip(rings[1:-1], rings[2:]):
                m.wire((*a[k], z+.05), (*b[k], w+.05), .07, "c5c2ba")

    # Small dome units and the two mirrored plant groups on the flat ring.
    for x, y in [(-4, 30), (-36, 30), (-47, 18), (-47, 7), (-46, -12), (-45, -22),
                 (-30, -33), (-2, -33), (28, -13), (27, 12), (11, 30), (13, -32)]:
        r = hypot(x+8, y*1.25)
        z = lerp(r, [(0, 44.6), (27, 43.6), (42, 42.1), (52, 39.6), (62, 37)])
        m.box(x, y, z-.4, 1.8, 1.8, 1.35, "8d9294")
    for s in (1, -1):
        m.box(15.5, s*54.5, RING, 6.4, 19, 2.5, "cfcbc1", top="efede7")
        m.box(35.5, s*52, RING, 5.2, 10.5, 2.4, "b9bab6", top="dedbd3")
        m.box(8.5, s*64.7, RING-.1, 6, 5.5, .2, DARK)
        walk = [oval(d*s, -6.2) for d in (74, 66, 58, 50, 44)]
        if s < 0:
            walk = walk[::-1]
        for a, b in zip(walk[::-1], walk[-2::-1]):
            mid = ((a[0]+b[0])/2, (a[1]+b[1])/2)
            m.box(*mid, RING, hypot(b[0]-a[0], b[1]-a[1])*1.02, 2.4, 2.1,
                  "bfbdb5", atan2(b[1]-a[1], b[0]-a[0]), top="d8d5cd")
        if m.detail:
            for y in (48.5, 53, 57.5, 62):
                m.box(15.5, s*y, RING+2.5, 3.4, 2.8, .35, "8d9294")


def dome_ring(a, b, m):
    n = 40 if m.detail else 20
    out = []
    for i in range(n):
        c, s = cos(2*pi*i/n), sin(2*pi*i/n)
        k = (abs(c)**2.25+abs(s)**2.25)**(-1/2.25)
        out.append((-8+a*c*k, b*s*k))
    return out


def silver(m):
    """Horizontal ribs with two long lifted openings."""
    cols, rows = (18, 12) if m.detail else (9, 5)
    end = 90
    def hem(t): return 12.6-7.4*sin(min(1, t*1.7)*pi/2)
    def at(t, k, out=0.):
        top = rim(right(35.7)*(1-t)+end*t)
        z = hem(t)+(top-hem(t))*k
        d = right(z)*(1-t)+seamline(z)*t
        return skin(d, z, out)
    grid = [[at(i/cols, j/rows) for i in range(cols+1)] for j in range(rows+1)]
    tones = [metal("aeb5ba"), metal("bcc3c7")]
    sheet(m, grid, (lambda i, j: tones[j % 2]) if m.detail else metal("b5bcc1"))
    # Underside of the lower hem and the return beside the glass.
    for i in range(cols):
        a, b = at(i/cols, 0), at((i+1)/cols, 0)
        da, db = [right(hem(t))*(1-t)+seamline(hem(t))*t for t in (i/cols, (i+1)/cols)]
        m.quad((*oval(da, -9.5), a[2]), (*oval(db, -9.5), b[2]), b, a, "777d80")
    zs = [12.6+(rim(19)-12.6)*j/6 for j in range(7)]
    for z, w in zip(zs, zs[1:]):
        m.quad((*oval(right(z), front(z)), z), skin(right(z), z),
               skin(right(w), w), (*oval(right(w), front(w)), w), "7f868a")
    # Eyelid openings: a dark lens below a projecting ribbed brow.
    for d0, d1, z0, z1, tall in ((14, 76, 17.6, 18.6, 2.6), (32, 78, 27.6, 27.2, 2.5),
                                 (47, 78, 31.8, 31, 1.5)):
        n = 12 if m.detail else 6
        low, high, lip, top = [], [], [], []
        for i in range(n+1):
            t = i/n
            d, z = d0+(d1-d0)*t, z0+(z1-z0)*t
            h = tall*min(1, 3.4*t, 2.2*(1-t)+.25)
            low.append(skin(d, z, .3))
            high.append(skin(d, z+h, .3))
            lip.append(skin(d, z+h, .32+1.2*min(1, 3*t, 3*(1-t))))
            top.append(skin(d, z+h+1.9*min(1, 3*t, 3*(1-t)), .06))
        sheet(m, [low, high], glass("29343b"))
        sheet(m, [high, lip], "62696d")
        sheet(m, [lip, top], tones[1])
        for i in (3, 6, 7, 10) if m.detail else ():
            a, b, c, d = low[i], low[i+1], high[i+1], high[i]
            m.wire(a, d, .1, WHITE)
        for i in ((1, 4) if n == 6 else (2, 8)):
            # The same two occupied stretches at either distance.
            t0, t1 = i/n, i/n+.075
            e0, e1 = d0+(d1-d0)*t0, d0+(d1-d0)*t1
            za, zb = z0+(z1-z0)*t0, z0+(z1-z0)*t1
            g = tall*.55
            m.quad(skin(e0, za+.3, .42), skin(e1, zb+.3, .42),
                   skin(e1, zb+g, .42), skin(e0, za+g, .42), warm("a98a62"))


def bronze(m):
    """Bowed shingle bands, each a slightly different fired-metal tint."""
    cols = 36 if m.detail else 18
    first, stop = 90, 360
    def hem(d): return 5.4+.8*sin(radians(3*d))
    def seam(d, j):
        lo, hi = hem(d), rim(d)
        k = j/6
        wave = .055*sin(radians(2.1*d+61*j))+.032*sin(radians(4.3*d-85*j))
        return lo+(hi-lo)*(k+(wave if 0 < j < 6 else 0))
    def at(i, j):
        z = seam(first+(stop+left(20)-first)*i/cols, j)
        a = seamline(z)
        return a+(stop+left(z)-a)*i/cols, z
    grid = [[skin(*at(i, j)) for i in range(cols+1)] for j in range(7)]
    sheet(m, grid, lambda i, j: metal(BRONZE[j]))
    for i in range(cols):
        (d, a), (e, b) = at(i, 0), at(i+1, 0)
        m.quad((*oval(d, -9.5), a), (*oval(e, -9.5), b), skin(e, b), skin(d, a), "4b3428")
    if m.detail:
        for j in range(1, 6):
            for i in range(cols):
                m.wire(skin(*at(i, j), .1), skin(*at(i+1, j), .1), .13,
                       "d6a77d" if j in (1, 2, 4) else "5b3a2a")
    # Deep return beside the glazing.
    zs = [6+(35.7-6)*j/5 for j in range(6)]
    for z, w in zip(zs, zs[1:]):
        m.quad(skin(left(z), z), (*oval(left(z), front(z)), z),
               (*oval(left(w), front(w)), w), skin(left(w), w), "583526")

    # Long slanted window over the southeast terrace.
    n = 12 if m.detail else 6
    def pane(t, k, out):
        z = lerp(t, [(0, 22.2), (1, 20.8)])*(1-k)+lerp(t, [(0, 25.4), (1, 28)])*k
        return skin(-72+(34.5+3.2*k)*t, z, out)
    sheet(m, [[pane(i/n, k, .5) for i in range(n+1)] for k in (0, 1)], glass("4b7f95"))
    # The shadowed brow deepens toward the plaza, then dies into the skin.
    def brow(t, k):
        q = min(1, .25+t, 7*(1-t))
        x, y, z = pane(t, 1, .5+1.1*q*(k == 1))
        return (*pane(t, 1, .1)[:2], z+2.6*q) if k == 2 else (x, y, z+.25*(k == 1))
    under, lip, over = [[brow(i/n, k) for i in range(n+1)] for k in range(3)]
    sheet(m, [under, lip], "4a2c20")
    sheet(m, [lip, over], metal(BRONZE[4]))
    for a, b in ((.2, .27), (.5, .56), (.77, .84)):
        m.quad(pane(a, .1, .62), pane(b, .1, .62), pane(b, .47, .62), pane(a, .47, .62),
               warm("b48b5a"))
    if m.detail:
        for i in range(1, 12):
            m.wire(pane(i/12, 0, .6), pane(i/12, 1, .6), .07, WHITE)
        for i in range(12):
            m.wire(pane(i/12, .5, .6), pane((i+1)/12, .5, .6), .07, WHITE)


def glazing(m):
    """Inset curtain wall, blank media screen and the plaza lobby."""
    n = 14 if m.detail else 7
    def at(t, z, out=0.):
        return (*oval(left(z)+(right(z)-left(z))*t, front(z, out)), z)
    def row(z, out=0.):
        return [at(i/n, z, out) for i in range(n+1)]
    sheet(m, [row(z) for z in (9.5, 16, 22.4)], curtain("4d6d7a"))
    sheet(m, [row(z) for z in (22.4, 28, 33.6)], glass("304a5a"))
    sheet(m, [row(z, o) for z, o in ((33.6, .35), (35.7, 1.3))], WHITE)
    # A simple color field, with no message or picture.
    tones = ["5b3fae", "6a42b4", "7b45b6", "8c48b2", "9d4bab", "ad4fa2", "b75597"]
    zs = (22.9, 26.4, 29.9, 33.3)
    screen = [[at(.012+.965*i/n, z, .55) for i in range(n+1)] for z in zs]
    sheet(m, screen, lambda i, j: display(tones[min(6, max(0, (i*7//n+j-1)))]))
    if m.detail:
        for z in (12.4, 14.9, 17.4, 19.9, 22.4):
            r = row(z, .15)
            for a, b in zip(r, r[1:]):
                m.wire(a, b, .11, "c3ccd0")
        for i in range(1, n):
            m.wire(at(i/n, 9.5, .12), at(i/n, 22.4, .12), .08, "aebabf")
        for z in (25.5, 28.1, 30.7):
            r = [at(.012+.965*i/n, z, .62) for i in range(n+1)]
            for a, b in zip(r, r[1:]):
                m.wire(a, b, .05, "52446f")
        for i in range(0, 2*n+1):
            p, q = at(i/2/n, 33.4, .5), at(i/2/n, 35.9, 1.6)
            m.wire(p, q, .13, "c6cac9")
    # Orange-toned club bays behind the terrace.
    for d in (-25, -19.5, -16.5, -9):
        m.quad(*[(*oval(e, front(z, .1)), z) for e, z in
                 ((d, 13.9), (d+1.9, 13.9), (d+1.9, 18.4), (d, 18.4))], warm("c48e55"))


def terrace(m):
    """Suspended balcony. Its rising edge follows the narrow survey returns."""
    edge = smooth([(79, -53, 16.4), (86, -40, 15.8), (91, -27.5, 14.8), (95, -15, 13.3),
                   (95.5, -2, 12.6), (93.2, 10, 11.9), (89.6, 20.5, 11.4)],
                  2 if m.detail else 1)
    n = len(edge)-1
    ds = [-47+64*i/n for i in range(n+1)]
    deck = [(*oval(d, -8.5), z-1.1) for d, (_, _, z) in zip(ds, edge)]
    outer = [(x, y, z-1.1) for x, y, z in edge]
    lip = [(x, y, z-1.7) for x, y, z in outer]
    soffit = [(*oval(d, -5.4), z-3.9) for d, (_, _, z) in zip(ds, edge)]
    sheet(m, [outer, deck], "c7c3ba")
    sheet(m, [lip, outer], metal("eceae5"))
    sheet(m, [soffit, lip], metal("d5d3d2"))
    # Balustrade, end returns and splayed blade legs.
    if m.detail:
        rail = [(x, y, z) for x, y, z in edge]
        sheet(m, [outer, rail], clear_glass("bcd8df"))
        for a, b in zip(rail, rail[1:]):
            m.wire(a, b, .05, WHITE)
    for i, s in ((0, 1), (n, -1)):
        a, b, c, d = outer[i], lip[i], soffit[i], deck[i]
        if s > 0:
            m.quad(c, b, a, d, WHITE)
        else:
            m.quad(b, c, d, a, WHITE)
        # Leg in the plane between lip and soffit, 1.6 m thick.
        p, q = edge[min(i+1, n)], edge[max(i-1, 0)]
        k = hypot(p[0]-q[0], p[1]-q[1])
        tx, ty = (p[0]-q[0])/k, (p[1]-q[1])/k
        lean = 8.5 if s > 0 else 6
        top = [b, tuple(u+(v-u)*.72 for u, v in zip(b, c))]
        foot = [(u+tx*lean+(v-u)*f, w+ty*lean+(x-w)*f, -2.5)
                for (u, w, _), (v, x, _) in [(b, c)] for f in (.28, .62)]
        w = 1.7*s
        A0, B0 = foot
        A1, B1 = top
        def far(v): return (v[0]+tx*w, v[1]+ty*w, v[2])
        faces = [(A0, B0, B1, A1), (far(B0), far(A0), far(A1), far(B1)),
                 (far(A0), A0, A1, far(A1)), (B0, far(B0), far(B1), B1)]
        for f in faces:
            m.quad(*(f if s < 0 else f[::-1]), metal("e6e4df"))

    # Tall recessed lobby, with separate occupied bays and a line of doors.
    bays = 24 if m.detail else 12
    span = [-43+58*i/bays for i in range(bays+1)]
    def ceiling(d): return lerp(d, [(-47, 12.4), (-20, 10.6), (17, 7.4)])
    low = [(*oval(d, -5.6), -3) for d in span]
    high = [(*oval(d, -5.6), ceiling(d)) for d in span]
    sheet(m, [low, high], curtain("5b7f8c"))
    for i in range(24):
        if i in (3, 4, 8, 11, 12, 17, 20):
            d, e = -43+58*(i+.08)/24, -43+58*(i+.92)/24
            m.quad((*oval(d, -5.45), -.4), (*oval(e, -5.45), -.4),
                   (*oval(e, -5.45), 2.7), (*oval(d, -5.45), 2.7), warm("d3a772"))
    if m.detail:
        for z in (5.4,):
            for d, e in zip(span, span[1:]):
                m.wire((*oval(d, -5.35), z), (*oval(e, -5.35), z), .1, "d2d8d8")
        for d in span[::2]:
            m.wire((*oval(d, -5.35), -1), (*oval(d, -5.35), ceiling(d)-.1), .11, "d2d8d8")
    # Slim entry canopy over the doors.
    path = [(*oval(d, -3.4), 2.95, 3.35) for d in span]
    back = [(*oval(d, -5.5), 3.35) for d in span]
    sheet(m, [[(x, y, t) for x, y, _, t in path], back], WHITE)
    sheet(m, [[(x, y, z) for x, y, z, _ in path], [(x, y, t) for x, y, _, t in path]], WHITE)
    for d in (-38, -25, -12, 1, 12):
        m.light(*oval(d, -1), 2.6, 9, "ffd3a0")
    for d in (-34, -8, 9):
        m.light(*oval(d, 1), 5.4, 12, "c9a0ff")


def wings(m):
    """Three low service wings and the swooping west wall that joins them."""
    fine = 2 if m.detail else 1
    west = smooth([(-22.5, 95.5, 5, 8.3), (-35, 96.2, 4.4, 8.3), (-50, 91, 3.2, 8.7),
                   (-57.5, 80, 1.4, 9.3), (-64, 66, 2.6, 10.2), (-72, 48, 4.4, 11.3),
                   (-83.5, 35.5, 3.4, 12.8), (-93.5, 23.7, 1.4, 13.2), (-99.6, 12.5, 2.4, 12.4),
                   (-105.5, 0, 4.5, 11.6), (-111.6, -15, 3.8, 11.3), (-117.5, -32, 1.3, 10.9),
                   (-120.2, -46, 1.2, 9.8), (-121.3, -67, .4, 7.9)], fine)
    split = [min(range(len(west)), key=lambda i: hypot(west[i][0]-x, west[i][1]-y))
             for x, y in ((-72, 48), (-99.6, 12.5))]
    north = [p[:2] for p in west[:split[0]+1]]+[(-58, 44), (-20, 61), (9, 62), (8, 72.6),
                                                 (-14.5, 89.6)]
    south = [p[:2] for p in west[split[1]:]]+[(-115, -70.5), (-97.5, -69.5), (-80, -65),
                                               (-62, -58), (-58, -44), (-84, 8)]
    east = [(-36, -70), (-28, -79), (-20, -86), (-10, -101.5), (-5, -106.5), (2.5, -108),
            (10, -106), (15.2, -97.5), (20, -85), (26, -76.5), (36, -69), (32, -58), (-32, -58)]
    def shrink(ring, k):
        x, y = [sum(p[i] for p in ring)/len(ring) for i in (0, 1)]
        return [(x+(a-x)*k, y+(b-y)*k) for a, b in ring]
    for ring, z in ((north, 7.5), (south, 7.2), (east, 7.5)):
        m.cap(ring, z, WING)
        m.prism(shrink(ring, .9), -3, z-.4, TAN, cap=False)
        m.cap(ring[::-1], 3.9 if ring is east else 4.6, "49382c")
    # Remaining fascias.
    def fascia(points, bottom, top, roof):
        ribbon(m, [(*p, bottom, top) for p in points], metal("9a6446"), roof)
    ribbon(m, west, metal("a4694a"), 6.4)
    fascia([(9, 62), (8, 72.6), (-14.5, 89.6), (-22.5, 95.5)], 4.4, 8.1, 7.5)
    fascia([(-121.3, -67), (-115, -70.5), (-97.5, -69.5), (-80, -65), (-62, -58), (-58, -44)], -2, 7.8, 7.2)
    fascia([(-72, 48), (-58, 44)], 3, 7.5, 7.4)
    fascia([(-84, 8), (-99.6, 12.5)], 3, 7.2, 7.1)
    fascia([east[-1]]+east[:12], 3.7, 8.5, 7.5)
    # Soffit shadow behind the free middle span and leaning columns below it.
    for i, p in enumerate(west):
        if i % (2*fine) == fine and i > 0:
            q = west[i-1]
            r = hypot(p[0]-q[0], p[1]-q[1])
            nx, ny = -(p[1]-q[1])/r, (p[0]-q[0])/r
            m.beam((p[0]+nx*3.6, p[1]+ny*3.6, -2.5), (p[0]+nx*1.2, p[1]+ny*1.2, 6.2),
                   .42, "75523c", 5)
    if m.detail:
        for i, (a, b) in enumerate(zip(west, west[1:])):
            for k in (.33, .67):
                m.wire((a[0], a[1], a[2]+(a[3]-a[2])*k), (b[0], b[1], b[2]+(b[3]-b[2])*k),
                       .07, "70442f")
        for i in range(3, len(west)-2, 4):
            m.light(west[i][0], west[i][1], 2.4, 7, "ffbd78")
    # Solar array near the southern point. Its position is approximate.
    c, s = cos(radians(-37.73)), sin(radians(-37.73))
    for row in range(5):
        for col in range(3):
            if row == 4 and col == 0:
                continue
            u, v = (col-1)*9.4, (row-2)*3.5
            m.box(-97+u*c-v*s, -47+u*s+v*c, 7.2, 8.6, 2.6, .55, "546472",
                  radians(-37.73))


def signs(m):
    """Blank rooftop sign frames at the two high survey arcs."""
    for d0, d1, z0, z1 in ((-23, -2, 36.5, 38.5), (184, 205, 36.2, 37.9)):
        n = 8
        ds = [d0+(d1-d0)*i/n for i in range(n+1)]
        for face, order in ((-1.5, 1), (-1.85, -1)):
            low = [(*oval(d, face), z0+.45) for d in ds][::order]
            high = [(*oval(d, face), z1) for d in ds][::order]
            sheet(m, [low, high], glow("e9e3dc") if order > 0 else "8c8f92")
        sheet(m, [[(*oval(d, -1.5), z1) for d in ds], [(*oval(d, -1.85), z1) for d in ds]], WHITE)
        for d in ds[::1 if m.detail else 2]:
            m.beam((*oval(d, -2), RING), (*oval(d, -2), z1-.3), .12, "8c9295", 4)


def bridge(m):
    """Covered link toward the adjacent garage, cut at the surveyed garage face."""
    a, b = (57.4, -53.3), (74.3, -70.7)
    t = atan2(b[1]-a[1], b[0]-a[0])
    x, y, w = (a[0]+b[0])/2, (a[1]+b[1])/2, hypot(b[0]-a[0], b[1]-a[1])
    m.box(x, y, 10.6, w, 6, .8, WHITE, t)
    m.box(x, y, 11.4, w, 5.5, 2.8, glass("506b75"), t, top=False, bottom=False)
    m.box(x, y, 14.2, w, 6.2, .6, WHITE, t)


def build(m):
    # Recessed ground story under the overhanging skins.
    n = 48 if m.detail else 24
    ring = [15+(302*i/n) for i in range(n+1)]
    sheet(m, [[(*oval(d, -9.4), z) for d in ring] for z in (-3, 13)],
          lambda i, j: TAN if i*24//n % 3 else "9a7446")
    roof(m)
    silver(m)
    bronze(m)
    glazing(m)
    terrace(m)
    wings(m)
    signs(m)
    bridge(m)
