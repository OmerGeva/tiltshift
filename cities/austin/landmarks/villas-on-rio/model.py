"""Villas on Rio · 2111 Rio Grande Street, Austin, Texas."""
from art import glass, metal, pavers, warm, water

PLACE = {'name': 'Villas on Rio',
 'at': [-97.7446666, 30.2847492],
 'angle': -4.5,
 'group': 'building',
 'view': [-2, 6, 27, 18.35, 57, 142],
 'detail': 67,
 'replace': [[0, 0, 5, 5]],
 'anchor': [0, 0, 58.5]}

# Surveyed plan, in metres along the building's own axes.
WEST, EAST, SOUTH, NORTH = -20.7, 17.27, -29.2, 18.8
WING, INNER, TIP = 2.3, 15.98, 41.7
# Estimated tiers.
TOWER = -17.1          # tower face behind the podium terrace
STEP = -4.0            # east wall steps back north of here
SOFFIT, RISE = 7.4, 2.75
KINK = SOFFIT + 5*RISE
DECK = SOFFIT + 16*RISE
ROOF, PARAPET = SOFFIT + 17*RISE, 55.3
LEAN = 1.88            # 62 degree setback plane
RIDGE = TIP - (PARAPET - KINK)/LEAN
CLUB, CLUB_N, CLUB_S = -6.0, 13.0, 1.5
BAY = 3.05

WHITE, SEAM, FACET = "f1f2f0", "c3cace", "dde1e2"
GREY, GREYTRIM = "8d8986", "777371"
LOUVER = "85888a"
PANE, PANE2 = glass("3d5866"), glass("587783")
ROOM = warm("6f6a5c")
FRAME = "e3e8e9"
MEMBRANE = "c9c6bd"
DARK = "3d3b3c"


def occupied(face, floor, bay):
    k = (face*7919 + floor*104729 + bay*1299709 + floor*bay*611953) & 0xffffffff
    k = ((k ^ (k >> 13))*1274126177) & 0xffffffff
    return ((k ^ (k >> 16)) % 100) < 17


def surface(m, w, points, paint, out=0):
    """A convex polygon on a wall, counterclockwise from outside."""
    p = [w.pt(s, z, out) for s, z in points]
    for i in range(1, len(p)-1):
        m.tri(p[0], p[i], p[i+1], paint)


def opening(m, w, s, z, face, floor, bay, width=1.62, height=1.5, vent=True, trim=SEAM):
    """One room: glazing beside a grey panel, in alternating order."""
    lit = occupied(face, floor, bay)
    pane = ROOM if lit else (PANE2 if (bay*3+floor*5) % 7 < 2 else PANE)
    side = -1 if (bay+floor*2) % 3 else 1
    if vent:
        w.panel(s-side*width*.2, z, width*.6, height, pane, .05)
        if m.detail or trim is SEAM:
            w.panel(s+side*width*.3, z, width*.4, height, LOUVER, .05)
    else:
        w.panel(s, z, width, height, pane, .05)
    if m.detail:
        # Shaded head and sill give the punched opening some depth.
        w.panel(s, z+height, width+.1, .12, trim, .06)


def lattice(m, w, face, top, limit, slot=None, lean=1, facets=True, first=0,
            phase=0., base=SOFFIT, trim=SEAM):
    """Rooms stagger half a bay per floor, between diagonal folds."""
    floors = round((top-base)/RISE)
    for f in range(first, floors):
        z = base+f*RISE
        left, right = limit(z+RISE)
        if slot:
            size = slot[f % len(slot)]
            left = size+.25
            n = max(2, round(size/1.5))
            for j in range(n):
                lit = occupied(face+20, f, j//2)
                w.panel((j+.5)*size/n, z+.32, size/n-.09, RISE-.5,
                        ROOM if lit else (PANE2 if (j//2+f) % 3 == 0 else PANE), .045)
        shift = (phase+lean*f*BAY/2) % BAY
        n = int(w.length/BAY)+2
        for j in range(-1, n):
            s = shift+j*BAY
            if s-.85 < left or s+.85 > right:
                continue
            opening(m, w, s, z+.75, face, f, j, trim=trim)
            if facets and m.detail and s+BAY*.5 < right and s-BAY*.5 > left:
                if lean > 0:
                    surface(m, w, [(s-.93, z+2.25), (s-1.42, z+2.25), (s-.93, z+1.2)], FACET, .025)
                else:
                    surface(m, w, [(s+.93, z+2.25), (s+.93, z+1.2), (s+1.42, z+2.25)], FACET, .025)


def folds(m, w, top, limit, slot=0., lean=1, phase=0., base=SOFFIT):
    """Continuous angled joints of the faceted panels, parallel to the setback."""
    k = lean*BAY/2/RISE
    offset = phase+BAY/2-lean*BAY*.25
    n = int(w.length/BAY)
    for j in range(-n-12, 2*n+12):
        s0 = offset+j*BAY
        # Clip the line against the plain wall and any sloping edge.
        spans = [base+i*(top-base)/68 for i in range(69)]
        ok = [z for z in spans if limit(z)[0]+slot < s0+k*(z-base) < limit(z)[1]-.1]
        if len(ok) < (6 if m.detail else 18):
            continue
        z0, z1 = ok[0], ok[-1]
        a, b = s0+k*(z0-base), s0+k*(z1-base)
        surface(m, w, [(a-.09, z0), (a+.09, z0), (b+.09, z1), (b-.09, z1)], SEAM, .032)


def coping(m, a, b, z, top, inset=.32, paint=WHITE):
    """Inner face and cap of a parapet whose outer face is already drawn."""
    w = m.wall(a, b)
    n = w.length
    m.quad(w.pt(0, top, 0), w.pt(n, top, 0), w.pt(n, top, -inset), w.pt(0, top, -inset), paint)
    m.quad(w.pt(n, z, -inset), w.pt(0, z, -inset), w.pt(0, top, -inset), w.pt(n, top, -inset), paint)


def condensers(m, x0, x1, y0, y1, z, dx, dy, skip=()):
    """Residential cooling units. The overview merges each row."""
    rows = int((y1-y0)/dy)+1
    cols = int((x1-x0)/dx)+1
    for r in range(rows):
        y = y0+r*dy
        if not m.detail:
            m.box((x0+x1)/2, y, z, x1-x0+.8, .8, .85, "8b908e", bottom=False)
            continue
        for c in range(cols):
            if (r*5+c*3) % 11 == 4:
                continue
            m.box(x0+c*dx, y, z+.1, .8, .8, .85, "777d7c", top="50585a", bottom=False)


def shell(m):
    # South wall, close to the neighbouring tower.
    south = m.wall((TOWER, SOUTH), (EAST, SOUTH))
    surface(m, south, [(0, SOFFIT), (south.length, SOFFIT), (south.length, PARAPET), (0, PARAPET)], WHITE)
    # East wall, plain southern part.
    plain = m.wall((EAST, SOUTH), (EAST, STEP))
    surface(m, plain, [(0, 0), (plain.length, 0), (plain.length, PARAPET), (0, PARAPET)], WHITE)
    for f in range(17):
        z = SOFFIT+f*RISE
        for j, (s, width) in enumerate(((2.1, 1.35), (5.1, .75), (7.6, 1.35), (11.2, .75),
                                        (13.6, 1.1), (16.6, 1.65), (21.6, .95))):
            if (j*5+f*3) % 13 == 5:
                continue
            opening(m, plain, s, z+.75, 1, f, j, width, 1.5, False)
        if m.detail:
            plain.panel(plain.length/2, z-.03, plain.length, .06, SEAM, .02)
    back = m.wall((EAST, STEP), (INNER, STEP))
    surface(m, back, [(0, 0), (back.length, 0), (back.length, PARAPET), (0, PARAPET)], WHITE)

    # East and west sides of the wing share the angled northern profile.
    east = m.wall((INNER, STEP), (INNER, TIP))
    n = east.length
    r = RIDGE-STEP
    surface(m, east, [(0, SOFFIT), (n, SOFFIT), (n, KINK), (r, PARAPET), (0, PARAPET)], WHITE)
    def edge(z):
        return 0, n-max(0, z-KINK)/LEAN-.2
    slot = (4.6, 3.1, 7.6, 4.6, 6.1, 3.1, 4.6, 6.1, 4.6, 9.1, 7.6, 9.1, 3.1, 7.6, 9.1, 3.1, 4.6)
    lattice(m, east, 2, ROOF, edge, slot, -1, phase=.4)
    folds(m, east, PARAPET, edge, 9.3, -1, phase=.4)

    west = m.wall((WING, TIP), (WING, NORTH))
    n2, r2 = west.length, TIP-RIDGE
    surface(m, west, [(0, SOFFIT), (n2, SOFFIT), (n2, PARAPET), (r2, PARAPET), (0, KINK)], WHITE)
    def inside(z):
        return max(0, z-KINK)/LEAN+.2, n2
    lattice(m, west, 4, ROOF, inside, None, 1, phase=1.8)
    folds(m, west, PARAPET, inside, 0, 1, phase=1.8)

    # North face of the main block. Lounges fill the inner corner.
    north = m.wall((WING, NORTH), (TOWER, NORTH))
    surface(m, north, [(0, SOFFIT), (north.length, SOFFIT), (north.length, DECK+.3), (0, DECK+.3)], WHITE)
    full = lambda z: (0, north.length)
    slot = (3.1, 4.6, 4.6, 3.1, 6.1, 4.6, 3.1, 6.1, 6.1, 3.1, 4.6, 6.1, 3.1, 4.6, 3.1, 6.1)
    lattice(m, north, 5, DECK, full, slot, 1, phase=.9)
    folds(m, north, DECK+.3, full, 6.3, 1, phase=.9)

    # Rio Grande side. The top row stops at the pool terrace.
    front = m.wall((TOWER, NORTH), (TOWER, SOUTH))
    cut = NORTH-CLUB_S
    surface(m, front, [(0, KINK), (cut, KINK), (cut, DECK+.3), (0, DECK+.3)], WHITE)
    surface(m, front, [(cut, KINK), (front.length, KINK), (front.length, PARAPET), (cut, PARAPET)], WHITE)
    def face(z):
        return (cut if z > DECK+.4 else 0), front.length
    lattice(m, front, 6, ROOF, face, None, 1, first=5, phase=.8)
    folds(m, front, DECK+.3, lambda z: (0, front.length), 0, 1, phase=.8+BAY/2, base=KINK)


def curtainwall(m):
    """Vertical glass at street level, then the leaning northern light."""
    w = m.wall((INNER, TIP), (WING, TIP))
    n = 9
    step = (w.length-.7)/n
    def pt(s, z, out=0.):
        back = max(0, z-KINK)/LEAN
        return w.pt(s, z, out-back)
    levels = [SOFFIT+f*RISE for f in range(17)]+[PARAPET]
    for f, (z, top) in enumerate(zip(levels, levels[1:])):
        for j in range(n):
            a, b = .35+j*step, .35+(j+1)*step
            lit = occupied(30, f, j//2)
            tone = ROOM if lit else glass("496a7b" if (j//2+f*2) % 5 else "647f8c")
            m.quad(pt(a, z), pt(b, z), pt(b, top), pt(a, top), tone)
        if m.detail:
            m.quad(pt(.35, z-.05, .05), pt(w.length-.35, z-.05, .05),
                   pt(w.length-.35, z+.07, .05), pt(.35, z+.07, .05), FRAME)
    for j in range(0, n+1, 1 if m.detail else 3):
        s = .35+j*step
        for z, top in ((SOFFIT, KINK), (KINK, PARAPET)):
            m.quad(pt(s-.045, z, .07), pt(s+.045, z, .07), pt(s+.045, top, .07), pt(s-.045, top, .07), FRAME)
    # White side walls end as slim fins beyond the glass.
    for s in (.0, w.length-.35):
        for z, top in ((SOFFIT, KINK), (KINK, PARAPET)):
            m.quad(pt(s, z, .16), pt(s+.35, z, .16), pt(s+.35, top, .16), pt(s, top, .16), WHITE)
            for e, right in ((s, False), (s+.35, True)):
                p = [pt(e, z, .16), pt(e, z, 0), pt(e, top, 0), pt(e, top, .16)]
                m.quad(*(p if right else p[::-1]), WHITE)


def podium(m):
    x = (WEST+TOWER)/2
    w = m.wall((WEST, NORTH), (WEST, SOUTH))
    top = KINK+1
    m.box(x, (NORTH+SOUTH)/2, SOFFIT-.7, TOWER-WEST, NORTH-SOUTH, KINK-SOFFIT+.8, GREY, top=MEMBRANE)
    surface(m, w, [(0, KINK+.1), (w.length, KINK+.1), (w.length, top), (0, top)], GREY)
    for a, b in (((TOWER, NORTH), (WEST, NORTH)), ((WEST, SOUTH), (TOWER, SOUTH))):
        e = m.wall(a, b)
        surface(m, e, [(0, KINK+.1), (e.length, KINK+.1), (e.length, top), (0, top)], GREY)
        coping(m, a, b, KINK+.1, top, .3, GREYTRIM)
    coping(m, (WEST, NORTH), (WEST, SOUTH), KINK+.1, top, .3, GREYTRIM)
    lattice(m, w, 7, KINK, lambda z: (0, w.length), None, 1, facets=False, phase=1.3, trim=GREYTRIM)
    if m.detail:
        for f in range(1, 5):
            w.panel(w.length/2, SOFFIT+f*RISE-.02, w.length, .05, GREYTRIM, .02)


def storefront(m, a, b, z, h, face, rooms=True):
    """Tall ground-floor glazing. Only some bays show interior light."""
    w = m.wall(a, b)
    n = max(1, round(w.length/2.1))
    d = w.length/n
    for j in range(n):
        lit = rooms and (j*5+face) % 7 in (0, 3, 4)
        for k in range(2):
            tone = ROOM if lit and (k == 0 or j % 2) else glass("46616b")
            w.panel((j+.5)*d, z+k*h/2, d-.1, h/2-.12, tone, .05)
        if m.detail:
            w.box((j+1)*d-.05, z, .1, .16, h, "d5d6d2", .08)


def ground(m):
    concrete = "b9b4aa"
    # Recessed two-storey lobby. Its foot reaches down the sloping site.
    m.box((WEST+1.6+EAST)/2, (SOUTH+NORTH)/2, -2.4, EAST-WEST-1.7, NORTH-SOUTH-.6, SOFFIT+2.4, "dfdfda", top=False, bottom=False)
    m.box((WING+INNER)/2, 25.1, -2.4, INNER-WING-1.4, 14, SOFFIT+2.4, "dfdfda", top=False, bottom=False)
    north = NORTH-.3
    storefront(m, (WEST+1.6, north), (WEST+1.6, SOUTH+9), .35, 6.1, 1)
    storefront(m, (WING, north), (WEST+1.7, north), .35, 6.4, 2)
    storefront(m, (WING+.7, 32.1), (WING+.7, NORTH), .35, 6.5, 3)
    storefront(m, (INNER-.7, 32.1), (WING+.7, 32.1), .35, 6.5, 4)
    storefront(m, (INNER-.7, 23), (INNER-.7, 32.1), .8, 6, 5)
    # Undersides of the wing, tower and corner porch.
    m.quad((WING, TIP, SOFFIT), (INNER, TIP, SOFFIT), (INNER, NORTH-.4, SOFFIT), (WING, NORTH-.4, SOFFIT), "c8bba6")
    m.quad((TOWER, NORTH, SOFFIT), (WING, NORTH, SOFFIT), (WING, NORTH-.5, SOFFIT), (TOWER, NORTH-.5, SOFFIT), "c8bba6")
    # Broad white skirt on the parking-lot side.
    m.box(INNER-.35, 9.5, -2.4, .7, 27, SOFFIT+2.4, WHITE, top=False, bottom=False)
    skirt = m.wall((INNER, STEP), (INNER, 23))
    for j in range(8):
        if j == 1:
            skirt.panel(5.2, .1, 3.8, 3, "555c60", .05)
        elif j > 2:
            opening(m, skirt, 1.6+j*BAY, 4.4, 8, 0, j)
    # Exposed concrete columns at the northern porch and along Rio Grande.
    for x in (WING+.65, 6.9, 11.5, INNER-.65):
        m.box(x, TIP-.75, -2.4, .75, .75, SOFFIT+2.4, concrete, top=False, bottom=False)
    for x in (WING+.65, INNER-.65):
        m.box(x, 36.6, -2.4, .75, .75, SOFFIT+2.4, concrete, top=False, bottom=False)
    for j in range(7):
        m.box(WEST+.5, NORTH-.6-j*7.7, -2.4, .7, .7, SOFFIT+1.7, concrete, top=False, bottom=False)
    # Garage and loading portal, south end.
    drive = m.wall((WEST+1.6, SOUTH+8.4), (WEST+1.6, SOUTH+.9))
    drive.panel(3.75, 0, 6.7, 4.7, "34383b", .06)
    drive.box(3.75, 4.7, 7.2, .5, .35, GREYTRIM, .1)
    for y in (24.5, 38.6):
        m.light(WING+4, y, 4.8, 6, "ffc684")
    for y in (12, -1, -14):
        m.light(WEST+.6, y, 4.8, 6, "ffc684")
    if m.detail:
        # Low planter walls beneath the porch.
        for x in (4.8, 13.2):
            m.box(x, TIP-.7, -.4, 3, .9, 1, "ebe9e2", top="6f8b55", bottom=False)


def roof(m):
    # South roof, wing roof and pool terrace.
    m.cap([(TOWER, SOUTH), (EAST, SOUTH), (EAST, STEP), (CLUB, STEP), (CLUB, CLUB_S), (TOWER, CLUB_S)], ROOF, MEMBRANE)
    m.cap([(WING, CLUB_N), (INNER, CLUB_N), (INNER, RIDGE), (WING, RIDGE)], ROOF, MEMBRANE)
    m.cap([(TOWER, CLUB_S), (CLUB, CLUB_S), (CLUB, CLUB_N), (WING, CLUB_N), (WING, NORTH), (TOWER, NORTH)], DECK, pavers("b59a82"))
    for a, b in (((TOWER, SOUTH), (EAST, SOUTH)), ((EAST, SOUTH), (EAST, STEP)),
                 ((INNER, CLUB_N), (INNER, RIDGE)), ((INNER, RIDGE), (WING, RIDGE)),
                 ((TOWER, CLUB_S), (TOWER, SOUTH)), ((WING, RIDGE), (WING, NORTH))):
        coping(m, a, b, ROOF, PARAPET)
    # Back of the glass ridge and the white wall facing the terrace.
    m.box(WING+.16, (CLUB_N+NORTH)/2, DECK, .32, NORTH-CLUB_N, PARAPET-DECK, WHITE, bottom=False)
    m.box((TOWER+CLUB)/2, CLUB_S-.16, DECK, CLUB-TOWER, .32, PARAPET-DECK, DARK, bottom=False)
    m.box(EAST-.7, STEP-.16, ROOF, 1.2, .32, PARAPET-ROOF, WHITE, bottom=False)

    # Clubroom and lift core. Its fans set the surveyed high point.
    cx, cy = (CLUB+INNER-.05)/2, (STEP+CLUB_N)/2
    w, d = INNER-.05-CLUB, CLUB_N-STEP
    m.box(cx, cy, DECK, w, d, 56.2-DECK, "e9e8e2", top="d3d0c7", bottom=False)
    club = m.wall((CLUB, CLUB_N), (CLUB, CLUB_S))
    club.panel(club.length/2, DECK, club.length, 4.7, DARK, .04)
    for j in range(6):
        club.panel(1.5+j*1.7, DECK+.4, 1.45, 2.1, ROOM if j in (1, 2, 4) else PANE, .08)
    lounge = m.wall((WING, CLUB_N), (CLUB, CLUB_N))
    lounge.panel(lounge.length/2, DECK, lounge.length, 4.7, "796957", .04)
    m.box(CLUB-1.2, 7.1, DECK+2.9, 2.4, 11.2, .18, "e7e7e2")
    for x, y, a, b, h in ((9.4, 5.2, 1.7, 2.2, 1.05), (6.6, 6.1, 1.5, 1.5, .8), (10.8, .2, 2.6, 1.3, .65),
                          (2.6, 3.2, 2.6, 1.3, .65), (-3.1, -1.2, 1.2, 1.2, .55)):
        m.box(x, y, 56.2, a, b, h, metal("aeb5b6"), bottom=False)
        if m.detail:
            m.box(x, y, 56.2+h*.35, a+.06, b+.06, .1, "6c7374", bottom=False, top=False)
    # Air handlers on the lower roof next to the core.
    for x in (-11.6, -3.5):
        m.box(x, -5.9, ROOF, 4.2, 1.7, 1.7, "b9bcb9", bottom=False)

    condensers(m, -14.6, -3.2, -26.6, -9, ROOF, 1.42, 2.2)
    condensers(m, .8, 14.6, -26.6, -9, ROOF, 1.38, 2.2)
    condensers(m, 4, 14.6, 14.6, 21.8, ROOF, 1.32, 1.44)

    # Pool parallel to Rio Grande, with loungers and shaded cabanas.
    m.box(-13.1, 9.2, DECK, 5, 11, .28, "e8e4da", bottom=False)
    m.quad((-15.2, 4.1, DECK+.33), (-11, 4.1, DECK+.33), (-11, 14.3, DECK+.33), (-15.2, 14.3, DECK+.33), water("55c3c2"))
    for x in (-14.6, -10.4):
        m.box(x, 2.7, DECK, 3, 1.9, 2.5, "37383c", top="d9d9d3", bottom=False)
    if m.detail:
        for j in range(6):
            m.box(-9.7, 5.2+j*1.45, DECK+.25, 1.7, .62, .16, "f3f1e9", bottom=False)
            m.box(-9.0, 5.2+j*1.45, DECK+.4, .3, .62, .45, "f3f1e9", bottom=False)
        for x in (-13, -8.8, -4.6, -1.2):
            m.box(x, 16.6, DECK, 1.6, .8, .55, "806a58", bottom=False)
        m.box(-3.2, 13.7, DECK, 4.8, .8, 1.05, "75828a", top="ded9ce", bottom=False)
        for j in range(5):
            m.wire((-5.5+j*1.8, CLUB_N, DECK+4), (-7+j*2.1, NORTH-.2, DECK+3), .025, "675b4c")
    for x, y in ((-9, 15.8), (-2, 15.8), (-13, 9)):
        m.light(x, y, DECK+2.7, 5, "ffcb80", True)

    # Open white frame around the terrace. One raking end on each street side.
    top = 55.95
    t = .16
    def post(a, b):
        m.beam(a, b, .1, WHITE, 4 if m.detail else 3)
    x, y = TOWER+t, NORTH-t
    path = [(x, CLUB_S-6), (x, y), (-3.2, y)]
    post((x, CLUB_S-6, PARAPET), (x, CLUB_S-4.4, top))
    post((x, CLUB_S-4.4, top), (x, y, top))
    post((x, y, top), (-4.6, y, top))
    post((-4.6, y, top), (-3.2, y, DECK+.3))
    for j in range(9):
        v = y-j*(y-CLUB_S)/8
        post((x, v, DECK), (x, v, top))
        if m.detail and j < 8 and j % 2 == 0:
            post((x, v, DECK+1.3), (x, v-(y-CLUB_S)/8, top))
    for j in range(1, 6):
        u = x+j*2.45
        post((u, y, DECK), (u, y, top))
        if m.detail and j % 2:
            post((u, y, DECK+1.3), (u-2.45, y, top))
    # Clear windscreen, represented by its rails and a thin tinted sheet.
    for a, b in (((WING-.1, y), (x, y)), ((x, y), (x, CLUB_S))):
        g = m.wall(a, b)
        g.panel(g.length/2, DECK+.3, g.length, 1.35, glass("9bb8bc"), 0)
        m.quad(g.pt(g.length, DECK+.3, -.05), g.pt(0, DECK+.3, -.05), g.pt(0, DECK+1.65, -.05), g.pt(g.length, DECK+1.65, -.05), glass("9bb8bc"))


def build(m):
    shell(m)
    curtainwall(m)
    podium(m)
    ground(m)
    roof(m)
