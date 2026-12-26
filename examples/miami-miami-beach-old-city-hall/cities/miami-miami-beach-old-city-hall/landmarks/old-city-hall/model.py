"""Miami Beach Old City Hall, 1130 Washington Avenue.

Local -Y faces Washington Avenue, +X runs toward 12th Street.
"""
from art import edges, glass, metal, rectangle, standing_seam, warm

PLACE = dict(name="Miami Beach Old City Hall", at=[-80.13263534, 25.78260948],
             group="attraction", angle=78.9, view=[0, 0, 17, 19.3, 58, -62],
             detail=54, replace=[[-24.75, -7.75, 26.1, 7.6]],
             lot=dict(ground=[-26.2, -9.0, 27.5, 8.8], surface="plaza"))

STUCCO = "d2bd8d"
RECESS = "c4ae7f"
TRIM = "f4eee0"
SHADE = "ddd3bd"
TILE = standing_seam("c8683f")
RIDGE = "d98356"
DECK = "d9d6cc"
PANE = glass("3f4d58")
ROOM = warm("8d8676")
DOOR = metal("e9e4d6")

# Survey faces of the tower, wings and penthouse, in metres.
W, E, F, B = -7.42, 7.63, -7.55, 7.65
MID = (W+E)/2
ATTIC, CORNICE, ROOF, RAIL = 26.75, 31.0, 32.05, 33.15


def occupied(*key):
    """Same rooms at both levels. About one room in eight stays on."""
    n = 17
    for k in key:
        n = (n*n+k*193+71) % 10007
    return n % 8 == 0


def grow(ring, d):
    """Offset a counterclockwise right-angled outline."""
    out = []
    for i, (x, y) in enumerate(ring):
        (px, py), (nx, ny) = ring[i-1], ring[(i+1) % len(ring)]
        ox = oy = 0
        for (ax, ay), (bx, by) in (((px, py), (x, y)), ((x, y), (nx, ny))):
            if abs(bx-ax) > abs(by-ay):
                oy = -d if bx > ax else d
            else:
                ox = d if by > ay else -d
        out.append((x+ox, y+oy))
    return out


def ledge(m, ring, z, h, d, tint=TRIM):
    """A projecting moulding, open on the inside."""
    a = grow(ring, d)
    m.prism(a, z, z+h, tint, cap=False)
    for (p, q), (r, s) in zip(edges(ring), edges(a)):
        m.quad((*r, z+h), (*s, z+h), (*q, z+h), (*p, z+h), tint)
        if m.detail:
            m.quad((*p, z), (*q, z), (*s, z), (*r, z), tint)


def sash(m, f, s, z, w, h, lit, pair=False, sill=True, out=0):
    """White frame, dark glass and thin glazing bars."""
    f.panel(s, z, w, h, TRIM, out+.04)
    n = 2 if pair else 1
    leaf = (w-.12-(.2 if pair else 0))/n
    tint = ROOM if lit else PANE
    if m.detail or lit:
        for i in range(n):
            f.panel(s+(i-(n-1)/2)*(leaf+.2), z+.09, leaf, h-.18, tint, out+.08)
    else:
        f.panel(s, z+.09, w-.12, h-.18, PANE, out+.08)
        if pair:
            f.panel(s, z+.09, .2, h-.18, TRIM, out+.11)
    if m.detail:
        for i in range(n):
            t = s+(i-(n-1)/2)*(leaf+.2)
            f.panel(t, z+h/2-.04, leaf, .08, TRIM, out+.11)
            f.panel(t, z+.09, .045, h-.18, TRIM, out+.11)
        if sill:
            f.box(s, z-.17, w+.26, .24, .17, TRIM, out+.06)


def arch(m, f, s, z, w, h, lit, blind=False, band=.24, out=0):
    """Round-headed opening with a white surround."""
    n = 10 if m.detail else 6
    f.arch(s, z, w+2*band, h+band, TRIM, out+.05, n)
    f.arch(s, z, w, h, RECESS if blind else (ROOM if lit else PANE), out+.09, n)
    if blind:
        return
    spring = z+h-w/2
    for t in (-w/6, w/6):
        f.panel(s+t, z, .1, h-w/2+(w*.44 if m.detail else 0), TRIM, out+.12)
    f.panel(s, spring-.08, w, .16, TRIM, out+.13)
    if m.detail:
        for k in (.27, .54):
            f.panel(s, z+(spring-z)*k-.03, w, .06, TRIM, out+.12)
        for t in (-w/3, 0, w/3):
            f.panel(s+t, z, .045, spring-z, TRIM, out+.115)
        f.box(s, z+h-.02, .34, .2, .5, TRIM, out+.1)


def balustrade(m, a, b, z, h):
    """Coping and plinth with turned posts. A plain band stands in far away."""
    f = m.wall(a, b)
    if not m.detail:
        f.box(f.length/2, z, f.length, .22, h, SHADE, 0, TRIM)
        return
    f.box(f.length/2, z, f.length, .26, .2, TRIM)
    f.box(f.length/2, z+h-.17, f.length, .3, .17, TRIM)
    n = max(2, round(f.length/.42))
    for i in range(n):
        x, y = f.xy(f.length*(i+.5)/n)
        m.box(x, y, z+.2, .15, .15, h-.37, TRIM, f.angle, top=False, bottom=False)


def urn(m, x, y):
    m.box(x, y, ROOF, .78, .78, 1.22, TRIM, bottom=False)
    prof = [(.16, 33.27), (.2, 33.45), (.44, 33.95), (.46, 34.25), (.28, 34.38), (.34, 34.5), (0, 34.72)]
    if not m.detail:
        prof = [(.2, 33.27), (.46, 34.05), (.3, 34.45), (0, 34.72)]
    m.lathe(x, y, prof, TRIM, 8 if m.detail else 5)


def hip(m, w, s, e, n, z, top, cut_w=True, cut_e=True):
    """Small tiled hip with a central ridge along X."""
    mid, half = (s+n)/2, (n-s)/2
    a = (w+(half if cut_w else 0), mid, top)
    b = (e-(half if cut_e else 0), mid, top)
    if a[0] > b[0]:
        a = b = ((w+e)/2, mid, top)
    sw, se, ne, nw = (w, s, z), (e, s, z), (e, n, z), (w, n, z)
    m.quad(sw, se, b, a, TILE)
    m.quad(ne, nw, a, b, TILE)
    m.tri(se, ne, b, TILE)
    m.tri(nw, sw, a, TILE)
    if m.detail:
        for p, q in ((sw, a), (nw, a), (se, b), (ne, b)):
            m.beam(p, q, .1, RIDGE, 4)
        if a != b:
            m.beam(a, b, .1, RIDGE, 4)


def tile_skirt(m, outer, inner, z, top, flat, open_edge):
    """Tiled slope around three sides of a flat wing roof."""
    for i, ((p, q), (r, s)) in enumerate(zip(edges(outer), edges(inner))):
        if i == open_edge:
            continue
        m.quad((*p, z), (*q, z), (*s, top), (*r, top), TILE)
        m.quad((*s, flat), (*r, flat), (*r, top), (*s, top), TRIM)
        if m.detail:
            m.beam((*r, top), (*s, top), .1, RIDGE, 4)
    if m.detail:
        # The two outer hips.
        for i in ((1, 2) if open_edge == 3 else (0, 3)):
            m.beam((*outer[i], z), (*inner[i], top), .1, RIDGE, 4)
    # Close the cut ends of the slope beside the central block.
    a, b = open_edge, (open_edge+1) % 4
    for i, back in ((a, False), (b, True)):
        t = [(*outer[i], z), (*inner[i], flat), (*inner[i], top)]
        m.tri(*(t[::-1] if back else t), TRIM)
    m.cap(inner, flat, DECK)


def wing(m, x0, x1, south):
    """Two-storey range. x0 is the south end, x1 the north."""
    ring = [(x0, -7.3), (x1, -7.3), (x1, 7.3), (x0, 7.3)]
    skip = 1 if south else 3
    side = 0 if south else 1
    for i, f in enumerate(m.walls(ring)):
        if i == skip:
            continue
        L = f.length
        m.quad(f.pt(0, -.4), f.pt(L, -.4), f.pt(L, 9.0), f.pt(0, 9.0), STUCCO)
        f.panel(L/2, 5.42, L, .2, TRIM, .08)
        f.panel(L/2, 8.36, L, .14, TRIM, .08)
        n = 4 if i in (0, 2) else 3
        for b in range(n):
            s = L*(b+.5)/n
            lit = occupied(side, i, b, 1)
            if i == 1 and not south:
                arch(m, f, s, .25, 2.75, 4.65, False, blind=True)
            else:
                arch(m, f, s, .75, 2.6, 4.15, lit)
            sash(m, f, s, 5.92, 2.15, 2.25, occupied(side, i, b, 5), pair=True)
            if m.detail and b < n-1:
                f.panel(s+L/n/2, 8.55, L/n-2.5, .32, SHADE, .05)
        if i == 3 and south:
            # Garden door and its three steps, set in the bay nearest the avenue.
            s = L*(2.5)/n
            f.panel(s, .75, .95, 2.3, DOOR, .15)
            for k in range(3 if m.detail else 1):
                f.box(s, 0, 2.6, 1.5-.42*k, .25*(k+1) if m.detail else .5, SHADE, .3)
    # Cornice under the measured eaves. The inner end meets the central block.
    a, b = (x0-.65, x1) if south else (x0, x1+.65)
    s, n = -7.95, 7.98
    under = [(x0-.3, -7.6), (x1, -7.6), (x1, 7.6), (x0-.3, 7.6)] if south else \
            [(x0, -7.6), (x1+.3, -7.6), (x1+.3, 7.6), (x0, 7.6)]
    eave = [(a, s), (b, s), (b, n), (a, n)]
    for ring, z, h in ((under, 9.0, .32), (eave, 9.32, .38)):
        for i, (p, q) in enumerate(edges(ring)):
            if i != skip:
                m.quad((*p, z), (*q, z), (*q, z+h), (*p, z+h), TRIM)
    inner = [(a+2.55 if south else a, -5.4), (b if south else b-2.5, -5.4),
             (b if south else b-2.5, 5.45), (a+2.55 if south else a, 5.45)]
    tile_skirt(m, eave, inner, 9.7, 10.66, 10.3, skip)


def lantern(m, w, s, e, n, eave, top, cut_w=True):
    m.box((w+e)/2, (s+n)/2, 10.3, e-w-.5, n-s-.5, eave-10.3, STUCCO, top=False, bottom=False)
    hip(m, w, s, e, n, eave, top, cut_w=cut_w)


def base(m):
    """Central block with the portal between two giant columns."""
    ring = [(-8.7, -7.75), (8.85, -7.75), (8.85, 7.55), (-8.7, 7.55)]
    m.prism(ring, -.4, 10.3, STUCCO, cap=False)
    # Roof strip around the foot of the tower.
    m.cap(ring, 10.3, DECK, holes=[[(W, F), (W, B), (E, B), (E, F)]])
    front, _, back, _ = m.walls(ring)
    mid = front.length/2
    for f in (front, back):
        L = f.length
        f.box(L/2, 7.72, L+.2, .3, .26, TRIM, .1)
        f.box(L/2, 9.0, L+.3, .55, .3, TRIM, .15)
        f.box(L/2, 9.3, L+.5, .95, .32, TRIM, .2)
    # Blank frieze over the entrance.
    front.panel(mid, 8.08, 9.4, .82, SHADE, .06)
    for u in (-7.0, -4.75, 4.75, 7.0):
        for z, h in ((1.0, 2.35), (5.3, 1.9)):
            sash(m, front, mid+u, z, 1.12, h, occupied(9, int(u*4)+40, int(z)))
        for z, h in ((1.0, 2.35), (5.3, 1.9)):
            sash(m, back, mid+u, z, 1.12, h, occupied(10, int(u*4)+40, int(z)))
    for u in (-2.2, 0, 2.2):
        sash(m, back, mid+u, 1.0, 1.7, 2.35, False, pair=True)
        sash(m, back, mid+u, 5.3, 1.7, 1.9, u == 0, pair=True)
    # Glazed portal.
    n = 14 if m.detail else 8
    front.arch(mid, .3, 4.5, 7.25, TRIM, .06, n)
    front.arch(mid, .3, 3.86, 6.9, ROOM, .1, n)
    front.panel(mid, 2.72, 3.86, .42, TRIM, .16)
    front.panel(mid, 5.02, 3.86, .3, TRIM, .16)
    for u in (-1.0, 1.0):
        front.panel(mid+u, .3, .2, 6.2, TRIM, .15)
    front.panel(mid, .3, .12, 2.5, TRIM, .15)
    if m.detail:
        for u in (-1.5, -.5, .5, 1.5):
            front.panel(mid+u, .3, .06, 4.8, TRIM, .14)
        for z in (1.5, 4.05):
            front.panel(mid, z, 3.86, .06, TRIM, .14)
        front.box(mid, 7.1, .55, .4, .62, TRIM, .15)
    front.box(mid, 0, 6.4, .9, .15, SHADE, .5)
    front.box(mid, 0, 5.4, .6, .3, SHADE, .3)
    for u in (-2.72, 2.72):
        x, y = front.xy(mid+u, .42)
        k = 14 if m.detail else 7
        m.box(x, y, .15, 1.0, .84, .42, TRIM, front.angle)
        m.column(x, y, .57, .4, 6.55, TRIM, k, .35, cap=False)
        m.box(x, y, 7.12, .92, .8, .6, TRIM, front.angle)
        if m.detail:
            m.column(x, y, .57, .47, .22, TRIM, k)
            m.column(x, y, 6.72, .36, .4, SHADE, k, .52)
    m.light(*front.xy(mid, 1.6), 3.0, 6.5, "ffd39a")


def notch(depth, sides):
    """Tower outline with a shallow centre on the listed sides."""
    x0, x1, y0, y1 = MID-3.05, MID+3.05, -3.2, 3.3
    ring = [(W, F)]
    if "e" in sides:
        ring += [(x0, F), (x0, F+depth), (x1, F+depth), (x1, F)]
    ring += [(E, F), (E, B)]
    if "w" in sides:
        ring += [(x1, B), (x1, B-depth), (x0, B-depth), (x0, B)]
    ring += [(W, B)]
    if "s" in sides:
        ring += [(W, y1), (W+depth, y1), (W+depth, y0), (W, y0)]
    return ring


def tower(m):
    shaft = notch(.15, "ews")
    m.prism(shaft, 10.3, ATTIC, STUCCO, cap=TRIM)
    attic = notch(1.05, "ews")
    m.prism(attic, ATTIC, ROOF, STUCCO, cap=DECK)
    ledge(m, shaft, 10.85, .22, .14)
    ledge(m, shaft, ATTIC-.3, .34, .22)
    # Stepped cornice, following the setbacks as surveyed.
    ledge(m, attic, 30.55, .22, .12)
    ledge(m, attic, CORNICE+.2, .3, .3)
    ledge(m, attic, CORNICE+.5, .5, .55)

    faces = m.walls([(W, F), (E, F), (E, B), (W, B)])
    for i, f in enumerate(faces):
        mid = f.length/2
        for r in range(5):
            z = 11.75+r*3.05
            if i == 1:
                # North side: lift and stair bays, mostly blank.
                sash(m, f, mid-5.55, z, 1.0, 1.72, occupied(1, r, 0))
                sash(m, f, mid+2.45, z+.1, .6, 1.25, False)
                sash(m, f, mid+5.35, z, .95, 1.72, occupied(1, r, 3))
                continue
            for j, u in enumerate((-5.7, 5.7)):
                sash(m, f, mid+u, z, 1.0, 1.72, occupied(i, r, j))
            for j, u in enumerate((-2.03, 0, 2.03)):
                sash(m, f, mid+u, z, 1.66, 1.8, occupied(i, r, j+4), pair=True, out=-.15)
        # Paired attic windows behind small balustrades.
        for j, u in enumerate((-5.4, 5.4)):
            sash(m, f, mid+u, 27.85, 2.0, 1.75, occupied(i, 7, j), pair=True, sill=False)
            f.panel(mid+u, ATTIC+.1, 2.5, .8, TRIM, .07)
            if m.detail:
                for k in range(6):
                    f.panel(mid+u-1.0+k*.4, ATTIC+.25, .17, .5, RECESS, .1)
                f.box(mid+u, 30.12, .55, .16, .5, TRIM, .05)
        if i == 1:
            arch(m, f, mid, 27.4, 1.7, 2.6, False)
            for u in (-2.55, 2.55):
                arch(m, f, mid+u, 27.4, 1.7, 2.6, False, blind=True, band=.1)
            if m.detail:
                for u in (-3.9, -1.28, 1.28, 3.9):
                    f.box(mid+u, 11.1, .16, .1, 15.3, STUCCO, .03)
        else:
            for j, u in enumerate((-2.0, 0, 2.0)):
                arch(m, f, mid+u, ATTIC+.1, 1.55, 3.3, i == 0 and j == 1, out=-1.05, band=.16)
            a, b = f.xy(mid-3.05, -.28), f.xy(mid+3.05, -.28)
            balustrade(m, a, b, ATTIC, 1.02)


def crown(m):
    ring = grow(notch(1.05, "ews"), -.12)
    for a, b in edges(ring):
        if abs(a[0]-b[0])+abs(a[1]-b[1]) > .5:
            balustrade(m, a, b, ROOF, RAIL-ROOF)
    for x, y in ((-7.0, F+.45), (7.25, F+.45), (-7.0, B-.5), (7.25, B-.5),
                 (-3.45, F+.45), (3.7, F+.45), (-3.45, B-.5), (3.7, B-.5), (-7.0, -3.7), (-7.0, 3.75)):
        urn(m, x, y)
    # Lift room against the north parapet.
    m.box(6.15, .1, ROOF, 3.05, 7.6, 2.77, STUCCO, top=DECK, bottom=False)
    # Penthouse with blind arcades, white eaves and a tiled pyramid.
    w, e, s, n = -4.2, 4.5, -4.2, 4.25
    room = rectangle((w+e)/2, (s+n)/2, e-w, n-s)
    m.prism(room, ROOF, 38.4, STUCCO, cap=False)
    ledge(m, room, 36.75, .22, .16)
    ledge(m, room, 38.15, .3, .28)
    for i, f in enumerate(m.walls(room)):
        for u in (-2.65, 0, 2.65):
            if i != 1:
                arch(m, f, f.length/2+u, 33.4, 1.9, 2.9, False, blind=True, band=.14)
        if m.detail:
            f.row(13, 38.0, .16, .3, TRIM, out=.42)
            for k in range(14):
                f.box(f.length*(k+.5)/14, 38.45, .22, .5, .22, TRIM, .3)
    m.box(.09, .02, 38.68, 9.9, 9.95, .34, TRIM, top=False)
    hip(m, -4.86, -4.95, 5.04, 5.0, 39.02, 41.25)


def build(m):
    wing(m, -24.75, -8.7, True)
    wing(m, 8.85, 26.1, False)
    lantern(m, -20.6, -3.25, -14.85, 3.3, 11.85, 12.93)
    lantern(m, 15.9, -2.9, 19.62, 3.3, 11.6, 12.68)
    lantern(m, 7.6, -2.9, 14.58, 2.95, 11.65, 12.7, cut_w=False)
    base(m)
    tower(m)
    crown(m)
    for x in (-16.5, 17.5):
        m.light(x, -8.4, 2.4, 5.5, "ffcf94")
