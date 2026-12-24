"""50 United Nations Plaza. Local measurements in metres. See source.json.

The block is symmetrical about X = CX. `outline(o)` is the cornice edge moved
inwards by o metres, so every tier shares the same steps and concave corners.
"""
from math import atan2, cos, hypot, pi, sin, sqrt
from art import (ashlar, brick, edges, glass, lit, pavers, standing_seam,
                 turf, warm, window)

PLACE = {'name': '50 United Nations Plaza',
 'at': [-122.41446439, 37.78042236],
 'angle': 9.081,
 'group': 'attraction',
 'order': 25,
 'view': [0, 0, 13, 17.83, 54, 23],
 'detail': 54,
 'replace': [[[56.38, 34.62], [37.2, 34.55], [37.35, 32.79], [-37.31, 32.83], [-37.27, 34.59],
              [-56.47, 34.62], [-56.42, 30.13], [-55.54, 30.1], [-57.12, 30.1], [-57.02, -20.39],
              [-56.34, -25.87], [-51.99, -27.83], [-50.39, -29.62], [-49.41, -32.82], [-43.88, -33.05],
              [-42.9, -34.62], [43.06, -34.42], [43.92, -33.03], [49.3, -32.88], [51.2, -28.13],
              [56.26, -25.86], [56.39, -20.4], [57.1, -20.3], [57.12, 29.94]]]}

CX = -.3
BELT, HEAD, CORNICE, RAIL = 9.6, 19.2, 21.7, 23.4      # storey lines
EAVE, RIDGE = 26, 30.9
FACE = .7                                             # cornice overhang
BAY = 3.88                                            # south colonnade, 21 bays
CURVE = 8                                             # segments in a concave corner

GRANITE = ashlar('d6d1c5')
TRIM = 'e6e2d7'
SHADE = 'b3ada0'
BUFF = brick('ded6c4')
ZINC = standing_seam('8d99a1')
FAN = '8d99a1'                                        # tapered roof sheets at the corners
FLAT = 'a3aaac'
PANE = glass('4a5a66')
ROOM = window('566673')
SASH = 'efece4'


def arc(o):
    """Concave south-east corner, walked from the plaza to the east side."""
    x, y, r = 57, -33.8, 7.6 + o
    a = atan2(.7 + o, -sqrt(r*r - (.7 + o)**2))
    b = atan2(sqrt(r*r - (.9 + o)**2), -.9 - o)
    return [(x + r*cos(a + (b-a)*i/CURVE), y + r*sin(a + (b-a)*i/CURVE)) for i in range(CURVE+1)]


def east(o):
    return [(43-o, -34.8+o), (43-o, -33.1+o), *arc(o), (56.1-o, -23.8+o), (56.9-o, -23.8+o),
            (56.9-o, 30.6-o), (56.1-o, 30.6-o), (56.1-o, 34.4-o)]


def both(half):
    """Mirror an anticlockwise eastern half into a whole path."""
    return [(CX+x, y) for x, y in half] + [(CX-x, y) for x, y in half[::-1]]


def outline(o):
    return both(east(o) + [(37.3+o, 34.4-o), (37.3+o, 32.5-o)])


def upper(o):
    """Third and fourth floors, set back behind the columns."""
    ring = east(o)
    curve, deep = arc(o), arc(o + 1.1)
    return both([(41.6, -32.5), (41.6, -34.1), ring[0], ring[1], *curve[:3], *deep[2:7], *curve[6:],
                 *ring[2+CURVE+1:], (37.3+o, 34.4-o), (37.3+o, 32.5-o)])


def court(o):
    """Clockwise, so its walls face the courtyard. o moves them back."""
    half = [(36.1+o, 12.3+o), (36.1+o, -10.4-o*.4), (33.5+o*.4, -13-o)]
    return [(CX+x, y) for x, y in half] + [(CX-x, y) for x, y in half[::-1]]


def occupied(*key):
    """The same few rooms are lit at every level of detail."""
    n = 17
    for k in key:
        n = (n*31 + k*7 + 11) % 1009
        n = (n*n + 3*n + 5) % 1009
    return n % 100 < 17


def build(m):
    def opening(w, s, z, wide, high, key, frame=True):
        if m.detail and frame:
            w.panel(s, z-.22, wide+.5, high+.5, TRIM, .05)
        w.panel(s, z, wide, high, ROOM if occupied(*key) else PANE, .1)
        if m.detail:
            w.panel(s, z, .17, high, SASH, .14)
            w.panel(s, z+high*.55, wide, .12, SASH, .14)

    def bay(w, s, side, i, base=True, wide=1.85, back=0):
        """One vertical line of windows on the street walls."""
        if base:
            opening(w, s, 1.6, wide, 3.5, (side, i, 1))
            opening(w, s, 6.6, wide, 2.1, (side, i, 2))
        if back is not None:
            opening(w, s, 11.3, wide, 3, (side, i, 3))
            opening(w, s, 15.9, wide, 2.3, (side, i, 4))
            if m.detail:
                w.box(s, 10.1, wide+.35, .3, .95, SHADE, .17, TRIM)

    def portal(w, s, wide, high):
        w.arch(s, 0, wide+.9, high+.45, TRIM, .06, 10 if m.detail else 6)
        w.arch(s, 0, wide, high, glass('4d5450'), .12, 10 if m.detail else 6)
        w.panel(s, 3.3, wide*.86, high-3.3-wide*.5, warm('ffcf8c'), .15)
        if m.detail:
            for t in (-.28, 0, .28):
                w.panel(s+t*wide, .1, .11, high-wide*.5, 'b9b5a4', .19)
            for z in (2.9, 4.4, 5.6):
                w.panel(s, z, wide, .12, 'b9b5a4', .2)
            for t in (-1, 1):
                w.box(s+t*(wide*.5+1), 3.4, .5, .5, 1.1, lit('ffd9a0'), .4)
        m.light(*w.pt(s, 2.6, 2.5), 7, 'ffc583')

    wall, up, edge = outline(FACE), upper(FACE), outline(0)
    yard = court(FACE)

    # Street walls. The wide tiers are present at both scales.
    m.sides(wall, -4, wall, BELT, GRANITE)
    m.sides(up, BELT, up, HEAD, GRANITE)
    m.sides(wall, HEAD, wall, CORNICE-.85, GRANITE)
    m.sides(outline(.45), CORNICE-.85, edge, CORNICE-.3, TRIM)
    m.sides(edge, CORNICE-.3, edge, CORNICE, TRIM)
    m.cap(edge, CORNICE, TRIM, [court(0)])

    # Balcony floors and soffits behind the plaza columns and corner columns.
    lo, hi = CX-41.6, CX+41.6
    shelves = [[(lo, -34.1), (hi, -34.1), (hi, -32.5), (lo, -32.5)]]
    front, deep = arc(FACE), arc(FACE+1.1)
    for i in range(2, 6):
        q = [front[i], front[i+1], deep[i+1], deep[i]]
        shelves += [[(CX+x, y) for x, y in q], [(CX-x, y) for x, y in q[::-1]]]
    for q in shelves:
        m.quad(*[(*p, BELT) for p in q], TRIM)
        m.quad(*[(*p, HEAD) for p in q[::-1]], SHADE)

    # Balustrade around the setback fifth floor and the north wing.
    a, b = outline(.55), outline(1)
    m.sides(a, CORNICE, a, RAIL, TRIM)
    m.sides(b[::-1], CORNICE, b[::-1], RAIL, TRIM)
    for (p, q), (r, s) in zip(edges(a), edges(b)):
        m.quad((*p, RAIL), (*q, RAIL), (*s, RAIL), (*r, RAIL), TRIM)

    # South front: seven windows, three arches between blank bays, seven windows.
    south = m.wall((lo, -34.1), (hi, -34.1))
    behind = m.wall((lo, -32.5), (hi, -32.5))
    mid = south.length/2
    for i in range(21):
        s = mid + (i-10)*BAY
        bay(south, s, 1, i, abs(i-10) > 3, back=None)
        bay(behind, s, 1, i, False)
        if i in (8, 10, 12):
            portal(south, s, 2.9, 6.9)
        if m.detail:
            south.box(s, BELT, BAY-1.7, .3, .95, SHADE, -.3, TRIM)
    for i in range(22):
        s = mid + (i-10.5)*BAY
        x, y = south.xy(s, -.78)
        m.column(x, y, BELT, .68, HEAD-BELT-.35, TRIM, 10 if m.detail else 5, .57, False)
        if m.detail:
            south.box(s, HEAD-.42, 1.45, 1.45, .42, TRIM, -.78)
            south.box(s, BELT, 1.5, 1.5, .3, TRIM, -.78)

    # One window line beside the colonnade, then the concave entrance corners.
    for side in (-1, 1):
        x0, x1 = 42.3, front[0][0]
        ends = [(CX+side*x0, -32.4), (CX+side*x1, -32.4)][::side]
        w = m.wall(*ends)
        bay(w, w.length/2, 4+side, 0)
        i = CURVE//2
        for ring, up_here in ((front, False), (deep, True)):
            q = [(CX+side*x, y) for x, y in (ring[i-1], ring[i+1])][::side]
            w = m.wall(*q)
            if up_here:
                bay(w, w.length/2, 7+side, 1, False, 1.6)
            else:
                # The chord stands in front of the curve by its small sagitta.
                portal(w, w.length/2, 2.9, 7.1)
        for t in (3, 5):
            x, y = [(f+d)/2 for f, d in zip(front[t], deep[t])]
            m.column(CX+side*x, y, BELT, .56, HEAD-BELT, TRIM, 10 if m.detail else 5, .48, False)

    # Hyde Street and the east front: fourteen pilastered bays and an end bay.
    for side in (-1, 1):
        x = CX+side*56.2
        w = m.wall(*[(x, -23.1), (x, 29.9)][::side])
        step = w.length/14
        for i in range(14):
            bay(w, (i+.5)*step, 10+side, i)
        if m.detail:
            for i in range(15):
                w.box(min(max(i*step, .5), w.length-.5), BELT+.3, .85, .24, HEAD-BELT-.3, TRIM, .1)
        x = CX+side*55.4
        w = m.wall(*[(x, 29.9), (x, 33.7)][::side])
        bay(w, w.length/2, 13+side, 0)

        # McAllister Street end pavilions, with a wider middle window.
        w = m.wall(*[(CX+side*55.4, 33.7), (CX+side*38, 33.7)][::side])
        for i, wide in enumerate((1.85, 2.5, 1.85)):
            bay(w, w.length*(.21+.29*i), 16+side, i, wide=wide)
        if m.detail:
            for t in (.04, .355, .645, .96):
                w.box(w.length*t, BELT+.3, .95, .24, HEAD-BELT-.3, TRIM, .1)

    north = m.wall((CX+38, 31.8), (CX-38, 31.8))
    for i in range(17):
        s = north.length/2 + (i-8)*4.4
        bay(north, s, 20, i, i != 8)
        if i == 8:
            portal(north, s, 2.8, 6.9)
    if m.detail:
        for i in range(18):
            s = min(max(north.length/2 + (i-8.5)*4.4, .5), north.length-.5)
            north.box(s, BELT+.3, .85, .2, HEAD-BELT-.3, TRIM, .08)

    if m.detail:
        # A continuous belt course and shaded baluster panels between piers.
        belt = outline(FACE-.2)
        m.sides(belt, BELT-.45, belt, BELT, TRIM)
        for p, q in edges(belt):
            if hypot(q[0]-p[0], q[1]-p[1]) > 3:
                w = m.wall(p, q)
                w.model.quad(w.pt(0, BELT), w.pt(w.length, BELT), w.pt(w.length, BELT, -.2),
                             w.pt(0, BELT, -.2), TRIM)
        for p, q in edges(a):
            w = m.wall(p, q)
            if w.length > 3:
                n = max(1, round(w.length/BAY))
                w.row(n, CORNICE+.4, .8, w.length/n*.62, SHADE)

    # Setback fifth floor on three sides, under a hipped zinc roof.
    def crown(o):
        d = o-2.2
        return both(east(o) + [(37.1+d, 34.4-o), (37.1+d, -11.2-d*.4), (34+d*.4, -14.2-d)])

    storey, eave, lip = crown(2.55), crown(2.1), crown(2.25)
    m.sides(storey, CORNICE, storey, EAVE-.5, GRANITE)
    m.sides(lip, EAVE-.5, eave, EAVE, TRIM)
    # Ridge points pair with the eave points, including repeated corner ends.
    ridge = [(36.5, -26.2), (36.5, -24.7)]
    ridge += [(43.3 + 5.1*i/CURVE, -24.7 + 5.2*i/CURVE) for i in range(CURVE+1)]
    ridge += [(48.4, -19.5), (48.4, -19.5), (48.4, 25.3), (48.4, 25.3), (48.4, 25.3),
              (44.9, 25.3), (44.9, -17.2), (41.5, -20.6)]
    top = both(ridge)
    for (p, q), (r, s) in zip(edges(eave), edges(top)):
        if p == q:
            continue
        # Procedural seams clash on the twisted facets above the curved corners.
        fan = .01 < hypot(r[0]-s[0], r[1]-s[1]) < 1
        tint = FAN if fan else ZINC
        m.tri((*p, EAVE), (*q, EAVE), (*s, RIDGE), tint)
        if hypot(r[0]-s[0], r[1]-s[1]) > .01:
            m.tri((*p, EAVE), (*s, RIDGE), (*r, RIDGE), tint)
        if fan and m.detail:
            m.beam((*p, EAVE), (*r, RIDGE), .06, FAN, 3)
    clean = [p for p, q in edges(top) if hypot(p[0]-q[0], p[1]-q[1]) > .01]
    m.cap(clean, RIDGE, FLAT)

    # Fifth-floor windows, set between the balustrade and the eaves.
    def attic(p, q, n, key):
        w = m.wall(p, q)
        for i in range(n):
            opening(w, w.length*(i+.5)/n, 23, 1.6, 1.9, (key, i, 5), False)
    f = [(x-CX, y) for x, y in storey[:len(storey)//2]]
    attic((CX-f[0][0], f[0][1]), (CX+f[0][0], f[0][1]), 21, 30)
    for side in (-1, 1):
        x = CX+side*(56.9-2.55)
        attic(*[(x, -21), (x, 28)][::side], 12, 32+side)
        x = CX+side*(37.1+.35)
        attic(*[(x, 11.6), (x, -11)][::side], 6, 36+side)
        attic(*[(CX+side*7, -14.55), (CX+side*34, -14.55)][::-side], 6, 40+side)

    # Buff-brick courtyard with a plainer rhythm.
    m.sides(yard, -4, yard, CORNICE-.6, BUFF)
    m.sides(court(FACE-.2), CORNICE-.6, court(0), CORNICE, TRIM)
    if m.detail:
        band = court(FACE-.18)
        m.sides(band, BELT-.4, band, BELT, TRIM)

    def inside(p, q, n, key):
        w = m.wall(p, q)
        for i in range(n):
            for k, (z, high) in enumerate(((1.6, 3), (6.4, 2.1), (11.2, 2.8), (15.9, 2.2))):
                opening(w, w.length*(i+.5)/n, z, 1.9, high, (key, i, k), False)
    for side in (-1, 1):
        x = CX+side*(36.1+FACE)
        inside(*[(x, 12), (x, -10)][::side], 5, 50+side)
        inside(*[(CX+side*7, -13.7), (CX+side*33, -13.7)][::-side], 6, 54+side)
        inside(*[(CX+side*7, 13), (CX+side*36, 13)][::side], 7, 58+side)

    # Terra-cotta centre bays and pediments face each other across the court.
    for s, y in ((-1, -13.7), (1, 13)):
        m.box(CX, y, -4, 12.6, 1.6, CORNICE+4, TRIM, top=TRIM, bottom=False)
        w = m.wall(*[(CX-6.3, y-s*.8), (CX+6.3, y-s*.8)][::s])
        for k, (z, high) in enumerate(((.8, 4), (6.4, 2.1), (11.2, 2.8), (15.9, 2.2))):
            opening(w, 6.3, z, 1.8, high, (60+s, k))
        f0, b0 = y-s*1.1, y+s*1.1
        p = [(CX-6.8*s, CORNICE), (CX+6.8*s, CORNICE), (CX, CORNICE+2.4)]
        m.tri(*[(x, f0, z) for x, z in p[::-1]], TRIM)
        m.tri(*[(x, b0, z) for x, z in p], TRIM)
        for (x0, z0), (x1, z1) in ((p[1], p[2]), (p[2], p[0])):
            m.quad((x0, f0, z0), (x0, b0, z0), (x1, b0, z1), (x1, f0, z1), FLAT)
        if m.detail:
            w.box(6.3, 10.2, 3.6, .9, .9, SHADE, .45, TRIM)

    # Lift heads and the north-west chimney break the ridge.
    m.box(CX, -17.6, CORNICE, 12.7, 8, 10.3, TRIM, top=FLAT, bottom=False)
    opening(m.wall((CX+6.35, -13.6), (CX-6.35, -13.6)), 6.35, 28, 1.9, 1.9, (62, 0))
    m.box(41.1, -8.2, EAVE, 7.3, 5.4, 8.8, BUFF, top=FLAT, bottom=False)
    m.box(-37, 19.4, CORNICE, 2.8, 2.8, 10.3, BUFF, top=FLAT, bottom=False)

    # Planted flat roof over the four-storey north wing.
    m.quad(*[(x, y, CORNICE+.2) for x, y in ((-37.2, 13.9), (36.6, 13.9), (36.6, 31.3), (-37.2, 31.3))],
           'a5705f')
    m.quad(*[(x, y, CORNICE+.35) for x, y in ((-35.2, 16.3), (34.6, 16.3), (34.6, 29.6), (-35.2, 29.6))],
           '8f926a')
    solar = glass('48698c')
    for y in (18.2, 25.2):
        z = CORNICE+.6
        m.quad((-12.7, y, z), (12.2, y, z), (12.2, y+4.3, z+1), (-12.7, y+4.3, z+1), solar)
        m.quad((12.2, y+4.3, z-.3), (-12.7, y+4.3, z-.3), (-12.7, y+4.3, z+1), (12.2, y+4.3, z+1), FLAT)
        if m.detail:
            for i in range(1, 12):
                x = -12.7+24.9*i/12
                m.quad((x-.05, y, z+.05), (x+.05, y, z+.05), (x+.05, y+4.3, z+1.05), (x-.05, y+4.3, z+1.05), 'b7c3cb')
    for x, y, wide, d, units in ((-19.1, 24.2, 10.8, 4.6, 2), (18.6, 25.1, 10.8, 3.8, 4)):
        ring = [(x-wide/2, y-d/2), (x+wide/2, y-d/2), (x+wide/2, y+d/2), (x-wide/2, y+d/2)]
        m.sides(ring, CORNICE, ring, 25.6, FLAT)
        if not m.detail:
            m.cap(ring, 25.6, FLAT)
            continue
        m.sides(ring[::-1], CORNICE, ring[::-1], 25.6, FLAT)
        for i in range(units):
            m.box(x+(i-(units-1)/2)*wide*.86/units, y, CORNICE+.3, wide*.62/units, d*.6, 2.9, 'd3d6d5', bottom=False)

    # Courtyard paving, planting beds and four rows of small trees.
    with m.drape():
        m.cap([(CX+x, y) for x, y in ((-35.6, -10.2), (-33, -12.7), (33, -12.7), (35.6, -10.2), (35.6, 12), (-35.6, 12))],
              .08, pavers('d2c5ae'))
        for x0, x1 in ((-30, -8.5), (7.9, 28.6)):
            for y in (6, 2.3, -2.5, -6.2):
                m.quad(*[(x, v, .16) for x, v in ((x0, y-.9), (x1, y-.9), (x1, y+.9), (x0, y+.9))], turf('7f9a62'))
        for x in (-27.3, -22.3, -15.2, -10.2, 9.5, 14.5, 21.8, 26.5):
            for y in (6, 2.3, -2.5, -6.2):
                m.tree(x, y, 0, 5.6)

    if m.detail:
        # Round-headed dormers on the inner slopes and plant along the flat top.
        dormers = [(-40.4, y, 'x', 1) for y in (22.5, 10.8, 2.9, -5.2)]
        dormers += [(39.8, y, 'x', -1) for y in (22.2, 10.7, 2.8)]
        dormers += [(x, -17.2, 'y', 1) for x in (-28, -20, -12, 11.6, 19.5, 27.4)]
        for x, y, axis, s in dormers:
            if axis == 'x':
                face = m.wall(*[(x+s*1.3, y-s*.85), (x+s*1.3, y+s*.85)])
            else:
                face = m.wall((x+.85, y+1.3), (x-.85, y+1.3))
            top = [(.85+.85*cos(pi*i/6), EAVE+2.35+.75*sin(pi*i/6)) for i in range(7)]
            hood = [(1.7, EAVE+1), *top, (0, EAVE+1)]
            for (u, z), (v, h) in zip(hood, hood[1:]):
                m.quad(face.pt(u, z), face.pt(u, z, -2.6), face.pt(v, h, -2.6), face.pt(v, h), FAN)
                m.tri(face.pt(.85, EAVE+1), face.pt(u, z), face.pt(v, h), FAN)
            face.panel(.85, EAVE+1.7, 1.1, 1.15, PANE, .05)
        for x, y, w, d in ((-46.8, 21.4, 2, 2), (-46.8, 3.1, 2, 2.4), (-46.8, -.8, 2, 3), (-46.8, -4.9, 1.8, 1.8),
                           (46.1, 21.6, 2, 2), (46.1, 3, 2, 3.4), (46.1, -1.2, 2, 4),
                           (-28, -23, 4.2, 2.4), (8.5, -23, 3, 2.2)):
            m.box(x, y, RIDGE, w, d, .9, 'c3c8c8', bottom=False)
