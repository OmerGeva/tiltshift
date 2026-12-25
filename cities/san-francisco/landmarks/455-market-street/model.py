"""455 Market Street (Central Plaza). Metres. See source.json.

Local +X runs northeast along Market Street. Local +Y runs northwest along
First Street towards Market. The tower is two offset blocks at the south end
and the lower wing fronts Market Street.
"""
from art import Wall, glass, metal, rectangle, warm, window

PLACE = dict(
    name="455 Market Street", at=[-122.39841984, 37.79079554], angle=44.9,
    group="building", view=[2, -8, 50, 18.15, 50, 4], detail=62, anchor=[4, -17, 103],
    # Two municipal footprints: the tower, then the Market Street wing.
    replace=[
        [[-14.1, 4.1], [-14.0, -34.8], [23.7, -34.3], [23.3, -12.6], [19.4, -12.2], [19.8, 3.8], [12.0, 4.0]],
        [[-13.7, 44.4], [-14.0, 4.2], [12.0, 4.15], [12.5, 44.3]]])

LEDGE, WING, UPPER, TOP = 26.2, 36.7, 73.8, 97.2
FLOOR, SILL, PANE = 3.975, 14.2, 2.1        # window row k has its sill at SILL + k*FLOOR
W, N, S = -15.5, 46.2, -36.9                # outer faces of the base
JOINT, NOTCH, NICHE = 2.5, -17.4, -16.5     # wing to tower, then the block offsets
BASE = [(W, S), (24.7, S), (24.7, NICHE), (20.3, NICHE), (20.3, JOINT), (12.05, JOINT), (12.05, N), (W, N)]
SHAFT = [(W, NOTCH), (-11.1, NOTCH), (-11.1, S), (20.5, S), (20.5, NICHE), (16.1, NICHE), (16.1, JOINT), (W, JOINT)]
CROWN = [(-11.35, NOTCH), (-6.95, NOTCH), (-6.95, S), (16.35, S), (16.35, NICHE), (12.05, NICHE), (12.05, JOINT), (-11.35, JOINT)]

GRANITE, PALE, SHADE = "d0bba9", "dfcfbf", "b39f90"
RIB, FRAME, ROOF = "ead9c8", "59636a", "8f8d89"
PANES = [glass(c) for c in ("3c4a55", "44535e", "36434d")]
SLOPE = glass("465862")
LAMPS = [window(c) for c in ("e9c284", "f0cf9a", "dcb273")]

# Glass profile behind the stepped piers: distance from the outer face, height.
LOW = [(-1.0, 26.2), (-1.0, 28.1), (-2.2, 29.5), (-2.2, 32.1), (-3.3, 33.5)]
LOW_TOWER = LOW + [(-3.3, 36.1), (-4.25, 37.4)]
HIGH = [(-1.0, 73.8), (-1.0, 79.6), (-2.2, 81.0), (-2.2, 87.6), (-4.2, 90.5)]
LOW_PIERS = [(-.3, 26.2, 29.5), (-1.65, 29.5, 33.5)]
LOW_TOWER_PIERS = LOW_PIERS + [(-3.0, 33.5, 37.5)]
HIGH_PIERS = [(-.4, 73.8, 81.1), (-1.75, 81.1, 89.4)]

WEST_N = [2.5, -2.45, -6.2, -9.9, -13.6, NOTCH]
WEST_S = [NOTCH, -21.3, -25.0, -28.7, -32.35, S]
EAST_S = [S, -32.35, -28.7, -25.0, -21.3, NICHE]
EAST_N = [NICHE, -13.6, -9.9, -6.2, -2.45, JOINT]
WING_Y = [46.2, 41.1, 37.45, 33.8, 30.1, 26.45, 22.8, 19.1, 15.45, 11.8, 8.15, 4.5]


def occupied(side, bay, k):
    """The same scattered rooms are lit at both detail levels."""
    n = (side*37 + bay*23 + (k+2)*41 + bay*(k+3)*7 + side*k*5) % 53
    return n % 3 if n in (3, 11, 19, 28, 36, 45, 50) else None


def post(w, s, z, width, front, height, tint, back=0, top=True):
    """A projecting pier without hidden faces."""
    a, b, q = s-width/2, s+width/2, w.model.quad
    q(w.pt(a, z, front), w.pt(b, z, front), w.pt(b, z+height, front), w.pt(a, z+height, front), tint)
    q(w.pt(a, z, back), w.pt(a, z, front), w.pt(a, z+height, front), w.pt(a, z+height, back), tint)
    q(w.pt(b, z, front), w.pt(b, z, back), w.pt(b, z+height, back), w.pt(b, z+height, front), tint)
    if top:
        q(w.pt(a, z+height, front), w.pt(b, z+height, front), w.pt(b, z+height, back), w.pt(a, z+height, back), tint)


def facade(m, a, b, cuts, side, lo, hi, z0, z1, wrap=(None, None), base=False, piers=(True, True)):
    """Piers, chamfered window bays and wrapped corner windows on one face.

    cuts are pier lines in metres along the wall. wrap gives the first row
    whose end window runs to the corner, separately for each end.
    """
    w = Wall(m, a, b)
    last = len(cuts)-2
    for i, s in enumerate(cuts):
        end = i == 0 or i == len(cuts)-1
        if end and not (piers[0] if i == 0 else piers[1]):
            continue
        if end:
            continue
        post(w, s, z0, .95, .5, z1-z0, PALE)
        if m.detail:
            w.panel(s, z0, .3, z1-z0, RIB, .57)
    if not m.detail:
        # Piers divide one dark strip per row in the overview.
        for k in range(lo, hi+1):
            u = 0 if wrap[0] is not None and k >= wrap[0] else cuts[0]+.6
            v = w.length if wrap[1] is not None and k >= wrap[1] else cuts[-1]-.6
            w.panel((u+v)/2, SILL+k*FLOOR, v-u, PANE, PANES[(k+side) % 3], .06)
    for i, (p, q) in enumerate(zip(cuts, cuts[1:])):
        left, right = p+(.475 if i else 0), q-(.475 if i < last else 0)
        mid, wide = (left+right)/2, right-left
        body = min(wide-.35, wide*.93)
        flat = body-.8
        corner = (wrap[0] if i == 0 else None, wrap[1] if i == last else None)
        first = min([k for k in corner if k is not None], default=99)
        # Continuous chamfered bay, stone between the rows of glass.
        rows = [k for k in range(lo, hi+1) if k < first]
        if rows and m.detail:
            u = max(z0, SILL+rows[0]*FLOOR-1.6)
            v = min(z1, SILL+rows[-1]*FLOOR+PANE+1.3)
            for x0, o0, x1, o1 in ((-body/2, 0, -flat/2, .32), (-flat/2, .32, flat/2, .32), (flat/2, .32, body/2, 0)):
                m.quad(w.pt(mid+x0, u, o0), w.pt(mid+x1, u, o1), w.pt(mid+x1, v, o1), w.pt(mid+x0, v, o0), GRANITE)
            m.quad(w.pt(mid-flat/2, v, .32), w.pt(mid+flat/2, v, .32), w.pt(mid+body/2, v, 0), w.pt(mid-body/2, v, 0), PALE)
        for k in range(lo, hi+1):
            z = SILL+k*FLOOR
            lamp = occupied(side, i, k)
            tint = PANES[(i*2+k+side) % 3]
            if k >= first:
                # Ribbon glass runs on to the corner and meets the next face.
                u = 0 if corner[0] is not None and k >= corner[0] else left
                v = w.length if corner[1] is not None and k >= corner[1] else right
                if m.detail:
                    w.panel((u+v)/2, z, v-u, PANE, tint, .06)
                if lamp is not None:
                    w.panel(u+(v-u)*(.3 if lamp else .7), z+.05, (v-u)*.42, PANE-.1, LAMPS[lamp], .12)
                if m.detail:
                    for t in (1/3, 2/3):
                        w.panel(u+(v-u)*t, z, .08, PANE, FRAME, .16)
                    w.panel((u+v)/2, z-.16, v-u, .16, RIB, .13)
                continue
            if m.detail:
                for x0, o0, x1, o1 in ((-body/2, .05, -flat/2, .37), (flat/2, .37, body/2, .05)):
                    m.quad(w.pt(mid+x0, z, o0), w.pt(mid+x1, z, o1), w.pt(mid+x1, z+PANE, o1), w.pt(mid+x0, z+PANE, o0), tint)
                w.panel(mid, z, flat, PANE, LAMPS[lamp] if lamp is not None else tint, .37)
                w.panel(mid, z-1.15, .16, .95, RIB, .4)
                if flat > 2:
                    w.panel(mid, z, .08, PANE, FRAME, .43)
            elif lamp is not None:
                w.panel(mid, z, flat, PANE, LAMPS[lamp], .37)
        if base:
            shopfront(m, w, mid, wide, side, i)
    if base:
        for z, h, out in ((9.35, .5, .68), (4.75, .4, .62)):
            band(w, z, h, out)


def band(w, z, h, out, tint=PALE):
    q, n = w.model.quad, w.length
    q(w.pt(0, z, out), w.pt(n, z, out), w.pt(n, z+h, out), w.pt(0, z+h, out), tint)
    q(w.pt(0, z+h, out), w.pt(n, z+h, out), w.pt(n, z+h, 0), w.pt(0, z+h, 0), tint)
    if w.model.detail:
        q(w.pt(0, z, 0), w.pt(n, z, 0), w.pt(n, z, out), w.pt(0, z, out), SHADE)


def shopfront(m, w, s, wide, side, i):
    """Street glazing and the taller second storey below the cornice."""
    size = wide-.7
    w.panel(s, .35, size, 4.2, PANES[2], .06)
    w.panel(s, 5.75, size, 3.1, PANES[(i+side) % 3], .06)
    n = (side*5+i*3) % 7
    if n in (1, 5):
        w.panel(s-size*.2, .5, size*.5, 2.6, warm("dbb07a"), .12)
    if n == 3:
        w.panel(s+size*.22, 5.8, size*.45, 3.0, LAMPS[i % 3], .12)
    if m.detail:
        for t in (-1/6, 1/6):
            w.panel(s+size*t, .35, .09, 4.2, FRAME, .17)
            w.panel(s+size*t, 5.75, .09, 3.1, FRAME, .17)
        w.panel(s, 3.3, size, .16, FRAME, .2)


def terrace(m, a, b, cuts, profile, tiers, side, miter=(0, 0), caps=(False, False), core=-4.2):
    """Sloped glass tiers between stepped granite piers above a ledge."""
    w = Wall(m, a, b)
    def at(end, o, z):
        return w.pt(-o*miter[0] if end == 0 else w.length+o*miter[1], z, o)
    for (o, z), (p, t) in zip(profile, profile[1:]):
        m.quad(at(0, o, z), at(1, o, z), at(1, p, t), at(0, p, t), SLOPE)
    back = profile[-1][0]
    for end, shown in enumerate(caps):
        if not shown:
            continue
        for (o, z), (p, t) in zip(profile, profile[1:]):
            if t > z:
                near, far = (at(end, back, z), at(end, back, t)), (at(end, o, z), at(end, p, t))
                if end == 0:
                    m.quad(near[0], far[0], far[1], near[1], SLOPE)
                else:
                    m.quad(far[0], near[0], near[1], far[1], SLOPE)
    for s in cuts:
        for front, z, top in tiers:
            post(w, s, z, .95, front, top-z, PALE, core)
            if m.detail:
                w.panel(s, z, .3, top-z, RIB, front+.07)
    # Occupied rooms behind single vertical lights.
    spans = [0]+list(cuts)+[w.length]
    for i, (p, q) in enumerate(zip(spans, spans[1:])):
        for j in range(0, len(profile)-1, 2):
            (o, z), (_, t) = profile[j], profile[j+1]
            u = max(p+.5, -o*miter[0]+.1)
            v = min(q-.5, w.length+o*miter[1]-.1)
            if v-u < 1:
                continue
            rows = 2 if t-z > 4 else 1
            step = (t-z)/rows
            for r in range(rows):
                lamp = occupied(side+4, i, j*3+r)
                if lamp is not None:
                    w.panel(u+(v-u)*(.3 if lamp else .68), z+r*step+.2, (v-u)*.42, min(step-.35, 2.1), LAMPS[lamp], o+.05)
            if m.detail:
                for x in (u+(v-u)/3, u+(v-u)*2/3):
                    w.panel(x, z, .08, t-z, FRAME, o+.1)
                    if j+2 < len(profile):
                        (c, d), (e, f) = profile[j+1], profile[j+2]
                        m.quad(w.pt(x-.04, d+.06, c+.06), w.pt(x+.04, d+.06, c+.06), w.pt(x+.04, f+.06, e+.06), w.pt(x-.04, f+.06, e+.06), FRAME)
                w.panel((u+v)/2, t-.1, v-u, .12, FRAME, o+.1)
                if rows > 1:
                    w.panel((u+v)/2, z+step-.5, v-u, .12, FRAME, o+.1)


def louvres(m, a, b, cuts, z, top):
    """Fluted plant screens between the piers of the crown."""
    w = Wall(m, a, b)
    for s in cuts[1:-1]:
        post(w, s, z, .95, .42, TOP-z, PALE, top=False)
        if m.detail:
            w.panel(s, z, .3, TOP-z, RIB, .5)
    for p, q in zip(cuts, cuts[1:]):
        size = (q-p)-1.7
        w.panel((p+q)/2, z+.5, size, top-z-.5, SHADE, .05)
        n = 7 if m.detail else 3
        for i in range(n):
            w.panel((p+q)/2+size*((i+.5)/n-.5), z+.5, size/n*.52, top-z-.5, RIB, .12)
    w.panel(w.length/2, TOP-.5, w.length, .5, PALE, .1)


def tray(m, ring, inner, deck, top):
    """A parapet and the roof deck sunk behind it."""
    m.cap(ring, top, PALE, [inner])
    m.sides(inner[::-1], deck, inner[::-1], top, SHADE)
    m.cap(inner, deck, ROOF)


def crate(m, x0, x1, y0, y1, z, top, tint, roof=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=roof, bottom=False)


def fans(m, x0, x1, y0, y1, z, count):
    for i in range(count):
        x = x0+(x1-x0)*(i+.5)/count
        r = min((x1-x0)/count, y1-y0)*.38
        m.column(x, (y0+y1)/2, z, r, .14, metal("59636a"), 14 if m.detail else 7)


def tower_roof(m):
    inner = [(-10.45, -16.5), (-6.05, -16.5), (-6.05, -36.0), (15.45, -36.0), (15.45, -17.4), (11.15, -17.4), (11.15, 1.6), (-10.45, 1.6)]
    tray(m, CROWN, inner, 96.1, TOP)
    steel, pale = metal("a7adae"), metal("c9cbc8")
    # Window-washing track just inside the parapet, simplified as low kerbs.
    for x0, x1, y0, y1 in ((-4.6, 14.0, -34.6, -34.2), (13.6, 14.0, -34.2, -17.2), (9.3, 9.7, -14.0, .2),
                           (-7.4, 9.7, -.2, .2), (-4.6, -4.2, -34.2, -20.0)):
        crate(m, x0, x1, y0, y1, 96.1, 96.75, "b9b4ac")
    # Long slatted plant screen behind the First Street parapet.
    crate(m, -10.3, -8.35, -16.1, -.5, 96.1, 99.7, metal("7d8386"), metal("6c7376"))
    if m.detail:
        for i in range(16):
            crate(m, -10.36, -8.29, -15.8+i*.97, -15.6+i*.97, 96.1, 99.85, steel)
    # Open cooling-tower enclosure on the Market Street side.
    well = rectangle(2.3, -5.2, 8.9, 4.6)
    outer = rectangle(2.3, -5.2, 9.6, 5.4)
    m.sides(outer, 96.1, outer, 97.65, pale)
    m.cap(outer, 97.65, pale, [well])
    m.sides(well[::-1], 96.1, well[::-1], 97.65, SHADE)
    for x0, x1 in ((-1.7, 1.9), (2.6, 6.3)):
        crate(m, x0, x1, -7.0, -3.4, 96.1, 97.35, metal("d0c49a"))
        fans(m, x0, x1, -7.0, -3.4, 97.35, 2)
    # Lift machine room, its lower wings, and the southern plant box.
    crate(m, .7, 4.6, -20.4, -9.0, 96.1, 98.85, pale, "a9a7a1")
    crate(m, -2.0, .7, -11.6, -9.0, 96.1, 98.85, pale, "a9a7a1")
    crate(m, -2.0, .7, -20.2, -14.8, 96.1, 97.85, steel)
    crate(m, 3.6, 10.0, -25.4, -22.7, 96.1, 98.85, pale, "a9a7a1")
    crate(m, 4.9, 6.2, -13.4, -10.4, 96.1, 97.6, steel)
    m.beam((6.4, -22.2, 96.1), (6.4, -22.2, 102.1), .13, metal("d5d7d4"), 5)
    if m.detail:
        for x, y in ((.1, -22.2), (-1.7, -27.9), (.2, -30.1)):
            crate(m, x-.7, x+.7, y-.6, y+.6, 96.1, 97.4, pale)
            fans(m, x-.6, x+.6, y-.6, y+.6, 97.4, 1)


def wing_roof(m):
    ring = [(-12.2, JOINT), (8.75, JOINT), (8.75, 42.9), (-12.2, 42.9)]
    inner = [(-10.7, JOINT+.02), (7.25, JOINT+.02), (7.25, 41.0), (-10.7, 41.0)]
    m.sides(ring, LEDGE, ring, WING, GRANITE)
    tray(m, ring, inner, 34.1, WING)
    # Raised roof with clipped corners and a sunken plant court.
    mass = [(1.5, 2.6), (5.0, 2.6), (5.0, 37.6), (3.4, 39.2), (-6.0, 39.2), (-8.3, 36.8), (-8.3, 20.8), (1.5, 20.8)]
    m.prism(mass, 34.1, 36.6, "a8a39a", ROOF)
    crate(m, -5.8, 1.5, 16.0, 20.8, 34.1, 36.0, metal("a7adae"))
    crate(m, -10.6, -9.4, 5.0, 17.0, 34.1, 36.8, metal("a7adae"))


def build(m):
    m.sides(BASE, -3, BASE, LEDGE, GRANITE)
    m.cap(BASE, LEDGE, PALE)
    m.sides(SHAFT, LEDGE, SHAFT, UPPER, GRANITE)
    m.cap(SHAFT, UPPER, PALE)
    m.sides(CROWN, UPPER, CROWN, TOP, GRANITE)
    wing_roof(m)
    tower_roof(m)

    def ys(values, start):
        return [abs(v-start) for v in values]

    # First Street, wing then both tower blocks.
    wing = ys(WING_Y, N)+[N-JOINT]
    west_n, west_s = ys(WEST_N, JOINT), ys(WEST_S, NOTCH)
    facade(m, (W, N), (W, JOINT), wing, 0, -1, 2, 10.1, LEDGE, (-1, None), True)
    facade(m, (W, JOINT), (W, NOTCH), west_n, 1, -1, 14, 10.1, UPPER, (6, 6), True)
    facade(m, (W, NOTCH), (W, S), west_s, 2, -1, 2, 10.1, LEDGE, (None, 0), True)
    facade(m, (-11.1, NOTCH), (-11.1, S), west_s, 2, 6, 14, 37.4, UPPER, (6, 6))
    facade(m, (W, NOTCH), (-11.1, NOTCH), [0, 4.4], 3, 6, 14, 37.4, UPPER, (6, 6))
    # South face, flat from the podium to the crown.
    south = [i*4.66 for i in range(6)]
    facade(m, (-6.95, S), (16.35, S), south, 4, -1, 18, 9.0, 88.9)
    facade(m, (-11.1, S), (-6.95, S), [0, 4.15], 5, -1, 14, 9.0, UPPER, (6, None))
    facade(m, (16.35, S), (20.5, S), [0, 4.15], 6, -1, 14, 9.0, UPPER, (None, 6))
    facade(m, (W, S), (-11.1, S), [0, 4.4], 7, -1, 2, 9.0, LEDGE, (0, None))
    facade(m, (20.5, S), (24.7, S), [0, 4.2], 8, -1, 2, 9.0, LEDGE, (None, 0))
    flat = Wall(m, (-11.1, S), (20.5, S))
    for x in (-11.1, -6.95, 16.35, 20.5):
        top = LEDGE if x in (-11.1, 20.5) else UPPER
        post(flat, x+11.1, 0, .95, .5, top, PALE)
    # The neighbouring deck hides this wall in life but is absent from the map.
    foot = Wall(m, (W, S), (24.7, S))
    for z, h, out in ((9.35, .5, .68), (4.75, .4, .62)):
        band(foot, z, h, out)
    for s in south[1:-1]:
        post(foot, s+8.55, 0, .95, .5, 9.35, PALE, top=False)
    # Rear court beside 425 Market Street.
    east_s, east_n = ys(EAST_S, S), ys(EAST_N, NICHE)
    facade(m, (24.7, S), (24.7, NICHE), east_s, 9, -1, 2, 10.1, LEDGE, (0, 0), True)
    facade(m, (20.5, S), (20.5, NICHE), east_s, 9, 6, 14, 37.4, UPPER, (6, 6))
    facade(m, (20.5, NICHE), (16.1, NICHE), [0, 4.4], 10, 6, 14, 37.4, UPPER, (6, 6))
    facade(m, (24.7, NICHE), (20.3, NICHE), [0, 4.4], 10, -1, 2, 10.1, LEDGE, (0, None), True)
    facade(m, (20.3, NICHE), (20.3, JOINT), east_n, 11, -1, 2, 10.1, LEDGE, (None, 0), True)
    facade(m, (16.1, NICHE), (16.1, JOINT), east_n, 11, 6, 14, 37.4, UPPER, (6, 6))
    facade(m, (20.3, JOINT), (12.05, JOINT), [0, 4.2, 8.25], 12, -1, 2, 10.1, LEDGE, (0, None), True)
    # Tower above the wing, then the Market Street front.
    north = [0]+[4.05+i*4.68 for i in range(6)]+[31.6]
    facade(m, (12.05, JOINT), (-11.35, JOINT), [i*4.68 for i in range(6)], 13, 6, 18, WING, 88.9)
    facade(m, (16.1, JOINT), (12.05, JOINT), [0, 4.05], 14, 6, 14, LEDGE, UPPER, (6, None))
    facade(m, (-11.35, JOINT), (W, JOINT), [0, 4.15], 15, 6, 14, WING, UPPER, (None, 6))
    flat = Wall(m, (16.1, JOINT), (W, JOINT))
    for s in (north[1], north[-2]):
        post(flat, s, WING, .95, .5, UPPER-WING, PALE)
    facade(m, (12.05, JOINT), (12.05, N), [N-JOINT-v for v in wing[::-1]], 16, -1, 2, 10.1, LEDGE, (None, -1), True)
    market = [12.05-x for x in (12.05, 6.9, 2.45, -1.95, -6.3, -10.7, W)]
    facade(m, (12.05, N), (W, N), market, 17, -1, 2, 10.1, LEDGE, (-1, -1), True)

    # Sloped glazing above the 26 m ledge.
    terrace(m, (W, N), (W, JOINT), wing[1:-1], LOW, LOW_PIERS, 0, (1, 0), core=-3.3)
    terrace(m, (12.05, N), (W, N), market[1:-1], LOW, LOW_PIERS, 1, (1, 1), core=-3.3)
    terrace(m, (12.05, JOINT), (12.05, N), [N-JOINT-v for v in wing[-2:0:-1]], LOW, LOW_PIERS, 2, (0, 1), core=-3.3)
    terrace(m, (W, NOTCH), (W, S), west_s[1:-1], LOW_TOWER, LOW_TOWER_PIERS, 3, caps=(False, True))
    terrace(m, (24.7, S), (24.7, NICHE), east_s[1:-1], LOW_TOWER, LOW_TOWER_PIERS, 4, caps=(True, True))
    terrace(m, (20.3, NICHE), (20.3, JOINT), east_n[1:-1], LOW_TOWER, LOW_TOWER_PIERS, 5, caps=(False, True))
    # Taller pair of glass tiers above the 74 m ledge.
    for a, b, cuts, side in (((W, JOINT), (W, NOTCH), west_n, 6), ((-11.1, NOTCH), (-11.1, S), west_s, 7),
                             ((20.5, S), (20.5, NICHE), east_s, 8), ((16.1, NICHE), (16.1, JOINT), east_n, 9)):
        terrace(m, a, b, cuts[1:-1], HIGH, HIGH_PIERS, side, caps=(True, True))

    # Parapet piers on the wing and the fluted crown.
    for a, b, cuts, z in (((-12.2, 42.9), (-12.2, JOINT), [v-3.3 for v in wing[1:-1]], 33.5),
                          ((8.75, 42.9), (-12.2, 42.9), [v-3.3 for v in market[1:-1]], 33.5),
                          ((8.75, JOINT), (8.75, 42.9), [N-JOINT-v for v in wing[-2:0:-1]], 33.5)):
        w = Wall(m, a, b)
        for s in cuts:
            post(w, s, z, .95, .3, WING-z, PALE)
        for p, q in zip([0]+cuts, cuts+[w.length]):
            if q-p > 2:
                w.panel((p+q)/2, 34.0, q-p-1.5, 1.55, PANES[1], .06)
        if m.detail:
            w.panel(w.length/2, WING-.35, w.length, .35, PALE, .1)
    for a, b, cuts, z in (((-11.35, JOINT), (-11.35, NOTCH), west_n, 89.6), ((-6.95, NOTCH), (-6.95, S), west_s, 89.6),
                          ((16.35, S), (16.35, NICHE), east_s, 89.6), ((12.05, NICHE), (12.05, JOINT), east_n, 89.6),
                          ((-6.95, S), (16.35, S), south, 88.9), ((12.05, JOINT), (-11.35, JOINT), [i*4.68 for i in range(6)], 88.9),
                          ((-11.35, NOTCH), (-6.95, NOTCH), [0, 4.4], 89.6), ((16.35, NICHE), (12.05, NICHE), [0, 4.3], 89.6)):
        louvres(m, a, b, cuts, z, 96.0)
