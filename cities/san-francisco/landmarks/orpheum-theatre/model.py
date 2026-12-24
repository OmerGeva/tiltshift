"""Orpheum Theatre. Metres east, north and up. See source.json for the survey
measurements. All sign faces are deliberately blank."""
from math import cos, hypot, pi, sin, tau
from art import along, ashlar, brass, edges, glass, glow, lit, shingle, window

PLACE = {'name': 'Orpheum Theatre',
 'at': [-122.41457858, 37.77932619],
 'angle': 0,
 'group': 'building',
 'order': 99,
 'view': [-2, -6, 9, 19.15, 52, 8],
 'detail': 54,
 'replace': [[[14.95, 32.06], [10.49, 36.72], [-23.79, 31.29], [-27.44, 25.76], [-33.59, 22.83],
              [-23.53, -38.79], [-11.95, -37.0], [-4.95, -30.31], [-3.97, -30.57], [-2.08, -28.5],
              [-0.82, -29.55], [-0.26, -29.0], [-1.34, -27.8], [1.49, -23.73], [29.46, 3.94],
              [8.32, 24.47]]]}

STONE = ashlar('e6d9bd')       # cream terracotta and cast concrete
TRIM = 'f0e6cd'
FRIEZE = 'd2c09a'              # shaded, densely ornamented bands
PLAIN = 'd8ccb2'               # painted auditorium and stage walls
TILE = shingle('a9563d')
RIDGE = '94472f'
GRAVEL = 'b9b8b0'
COPING = 'd9d4c6'
FRAME = '3b4f48'
GREEN = '2d4a40'
PANEL = '3a5a4e'
GOLD = brass('b99a58')
DARK = '2b3033'
PANES = (glass('61798a'), glass('71899a'), glass('8b9ca2'))
SHOP = glass('3f535b')
LIT = window('d9c49a')
BULB = lit('ffc77a')


def offset(path, d, closed=True):
    """Mitred line to the right of a path, outside a counterclockwise ring."""
    n, out = len(path), []
    for i, p in enumerate(path):
        sides = []
        if closed or i:
            sides.append((path[i-1], p))
        if closed or i < n-1:
            sides.append((p, path[(i+1) % n]))
        normals = []
        for (a, b), (c, e) in sides:
            k = hypot(c-a, e-b)
            normals.append(((e-b)/k, (a-c)/k))
        u, v = normals[0]
        x, y = normals[-1]
        k = 1+u*x+v*y
        out.append((p[0]+d*(u+x)/k, p[1]+d*(v+y)/k))
    return out


# Hyde Street, the short corner face and Market Street, north to east.
FRONT = [(-28.21, -11.0), (-23.13, -39.34), (-11.84, -37.6), (29.71, 3.69)]
AUDITORIUM = [(5.4, 6.2), (-8.2, 33.76), (-23.79, 31.29), (-27.44, 25.76), (-33.59, 22.83),
              (-28.21, -11.0), (-18.6, -9.6), (-11.4, -10.2), (0.6, -0.6)]
STAGE = [(5.4, 6.2), (11.4, 9.8), (14.3, 12.6), (17.3, 15.75), (8.32, 24.47), (14.95, 32.06),
         (10.49, 36.72), (-8.2, 33.76)]
OFFICE = FRONT + [(17.3, 15.75), (14.3, 12.6), (11.4, 9.8), (5.4, 6.2), (1.9, -1.9),
                  (-9.6, -12.0), (-11.4, -10.2), (-18.6, -9.6)]
WELL = [(5.4, 6.2), (0.6, -0.6), (-11.4, -10.2), (-9.6, -12.0), (1.9, -1.9)]
COURT = [(-14.6, -10.4), (-21.0, -15.4), (-17.0, -20.0), (-11.0, -14.2)]
ENTRY = 13.45                  # centre of the entrance along Market Street


def strip(m, a, za, b, zb, tint):
    """Faces joining two offset lines at two heights."""
    for (p, q), (r, s) in zip(zip(a, a[1:]), zip(b, b[1:])):
        m.quad((*p, za), (*q, za), (*s, zb), (*r, zb), tint)


def band(m, path, lo, hi, out, tint):
    edge = offset(path, out, False)
    strip(m, edge, lo, edge, hi, tint)
    strip(m, edge, hi, path, hi, tint)
    strip(m, path, lo, edge, lo, tint)
    for i, flip in ((0, False), (-1, True)):
        q = [(*path[i], lo), (*edge[i], lo), (*edge[i], hi), (*path[i], hi)]
        m.quad(*(q[::-1] if flip else q), tint)


def parapet(m, ring, deck, top, tint, thick=.38, shared=()):
    """A real upstand, omitted along edges shared with a taller wall."""
    inner = offset(ring, -thick)
    m.sides(ring, -3, ring, top, tint)
    for i, ((a, b), (c, d)) in enumerate(zip(edges(ring), edges(inner))):
        if i not in shared:
            m.quad((*a, top), (*b, top), (*d, top), (*c, top), COPING)
            m.quad((*d, deck-.6), (*c, deck-.6), (*c, top), (*d, top), tint)


def archivolt(w, s, spring, r, width, out, tint, n):
    """The projecting face and the soffit of a round arch."""
    def at(j, rad, d):
        return w.pt(s+rad*cos(pi*j/n), spring+rad*sin(pi*j/n), d)
    for j in range(n):
        w.model.quad(at(j, r, out), at(j, r+width, out), at(j+1, r+width, out), at(j+1, r, out), tint)
        w.model.quad(at(j, r+width, 0), at(j+1, r+width, 0), at(j+1, r+width, out), at(j, r+width, out), tint)


def occupied(face, bay, floor, part):
    return (face*37+bay*23+floor*41+part*17+bay*part*7) % 11 == 0


def pier(m, w, s):
    w.box(s, -3, .5, .5, 6.35, TRIM)
    w.box(s, 5.45, .62, .84, 10.75, TRIM)
    w.box(s, 4.85, 1.0, 1.06, .62, TRIM)
    if m.detail:
        w.box(s, 3.2, .74, .7, .24, TRIM)
        w.panel(s, 6.0, .28, 9.6, FRIEZE, .435)
        w.box(s, 15.55, .84, 1.06, .5, TRIM)


def ground(m, w, s, r, kind):
    n = 10 if m.detail else 5
    if kind == 'blind':
        w.arch(s, .1, 2*r, 3.2+r-.1, 'd9ccaf', .03, n)
    else:
        w.arch(s, -.6, 2*r, 3.8+r, SHOP, .03, n)
        w.panel(s, -.8, 2*r, 1.35, DARK, .05)
    if not m.detail:
        return
    archivolt(w, s, 3.2, r, .3, .17, TRIM, n)
    if kind == 'glass':
        w.panel(s, .62, 2*r-.3, 1.95, 'b9c3bd', .06)
    elif kind == 'door':
        w.panel(s, -.4, 1.7, 2.9, DARK, .07)
    if kind != 'blind':
        w.panel(s, 2.62, 2*r, .16, FRAME, .09)
        for q in (-r/3, r/3):
            w.panel(s+q, .55, .1, 3.75, FRAME, .09)


def arcade(m, w, s, width, count, face, bay):
    pitch = width/count
    r = min(.62, pitch*.36)
    for i in range(count):
        c = s-width/2+(i+.5)*pitch
        tint = LIT if occupied(face, bay, 0, i) else PANES[(bay+i) % 2]
        if m.detail:
            w.arch(c, 5.92, 2*r, 2.42, tint, .04, 6)
            archivolt(w, c, 8.34-r, r, .16, .13, TRIM, 6)
            w.panel(c, 7.1, 2*r, .07, FRAME, .06)
            if i:
                w.box(c-pitch/2, 5.85, .2, .3, 1.95, TRIM)
        else:
            w.arch(c, 5.92, 2*r, 2.42, tint, .04, 3)


def loft(m, w, s, width, lights, face, bay):
    """Two storeys of metal-framed studio windows in one tall opening."""
    w.panel(s, 9.55, width, 6.4, FRAME, .04)
    pitch = width/lights
    for floor, z, h in ((1, 9.75, 2.75), (2, 13.05, 2.7)):
        if not m.detail:
            w.panel(s, z, width-.3, h, PANES[0], .06)
        for i in range(lights):
            on = occupied(face, bay, floor, i)
            c = s-width/2+(i+.5)*pitch
            if m.detail:
                w.panel(c, z, pitch-.16, h-.62, LIT if on else PANES[(i*i+bay+floor) % 3], .07)
                w.panel(c, z+h-.52, pitch-.16, .52, LIT if on else PANES[0], .07)
            elif on:
                w.panel(c, z, pitch-.16, h, LIT, .09)
    if m.detail:
        w.box(s, 12.55, width, .3, .4, FRAME)


def oval(m, w, s):
    def ring(rx, rz, d):
        return [w.pt(s+rx*cos(tau*i/12), 17.28+rz*sin(tau*i/12), d) for i in range(12)]
    for ring_, tint in ((ring(.88, .39, -.12), TRIM), (ring(.68, .24, -.1), '6f6a5c')):
        for i in range(1, 11):
            m.tri(ring_[0], ring_[i], ring_[i+1], tint)


def bay(m, w, a, b, face, i, kinds, arches, lights):
    s, width = (a+b)/2, b-a
    share = width/len(kinds)
    for j, kind in enumerate(kinds):
        ground(m, w, a+(j+.5)*share, min(1.5, share*.5-.4), kind)
        if j:
            w.box(a+j*share, -3, .42, .46, 6.35, TRIM)
    arcade(m, w, s, width-.75, arches, face, i)
    loft(m, w, s, width-.8, lights, face, i)
    if m.detail:
        oval(m, w, s)


def entrance(m, w):
    """Four slender piers, the stepped gable, blade sign and marquee."""
    c = ENTRY
    for s in (-5.35, -3.15, 3.15, 5.35):
        pier(m, w, c+s)
    w.panel(c, -.6, 9.6, 3.85, DARK, .04)
    for i in range(6):
        w.panel(c-3.75+1.5*i, -.4, 1.2, 2.75, LIT if i in (1, 2, 4) else SHOP, .07)
    columns = [(-4.25, 1.35), (-2.0, 1.5), (0, 1.5), (2.0, 1.5), (4.25, 1.35)]
    for i, (s, width) in enumerate(columns):
        for floor, z, h in ((0, 5.92, 2.42), (1, 9.65, 2.6), (2, 13.35, 2.5)):
            on = (i, floor) in ((0, 2), (3, 1))
            tint = LIT if on else PANES[(i+floor) % 2]
            if floor:
                w.panel(c+s, z, width, h, tint, .06)
                if m.detail:
                    w.panel(c+s, z+h*.72, width, .08, FRAME, .08)
                    w.panel(c+s, z-.1, .08, h+.1, FRAME, .08)
            else:
                w.arch(c+s, z, width-.2, h, tint, .06, 6 if m.detail else 3)
                if m.detail:
                    archivolt(w, c+s, z+h-width/2+.1, width/2-.1, .16, .13, TRIM, 6)
        if m.detail:
            w.box(c+s, 12.4, width+.35, .5, .78, FRIEZE)
            w.box(c+s, 12.5, .42, .66, .62, TRIM)
    if m.detail:
        for s in (-1, 1):
            w.box(c+s, 9.5, .3, .5, 6.6, TRIM)
            w.box(c+s, 12.2, .52, .74, .9, TRIM)

    # Stepped terracotta gable. Heights come from the airborne survey.
    w.box(c, 16.6, 7.1, 1.2, 3.2, STONE, .02, TRIM)
    w.box(c, 19.68, 7.4, 1.4, .3, TRIM, .02)
    for s in (-1, 1):
        w.box(c+s*3.3, 16.6, .85, 1.5, 3.55, TRIM, .02)
        w.box(c+s*4.55, 16.5, 1.7, 2.9, 2.5, STONE, -1.05, TRIM)
        w.box(c+s*4.55, 19.0, 1.9, 3.1, .22, TRIM, -1.05)
        eave = [w.xy(c+s*4.55+u, v) for u, v in ((-.95, .5), (.95, .5), (.95, -2.6), (-.95, -2.6))]
        peak = [w.xy(c+s*4.55+u, v) for u, v in ((-.08, .1), (.08, .1), (.08, -2.6), (-.08, -2.6))]
        m.prism(eave, 19.22, 19.8, TILE, roof=peak)
        if m.detail:
            w.arch(c+s*4.55, 17.25, .62, 1.25, DARK, .42, 6)
            for d in (-.72, .72):
                w.box(c+s*4.55+d, 16.75, .26, .3, 2.25, TRIM, .5)
            w.arch(c+s*1.75, 17.05, 1.15, 2.1, FRIEZE, .64, 8)
            archivolt(w, c+s*1.75, 18.575, .575, .16, .76, TRIM, 8)
            w.box(c+s*.75, 16.75, .3, .3, 2.8, TRIM, .7)
            w.box(c+s*2.75, 16.75, .3, .3, 2.8, TRIM, .7)

    # Blank blade sign: green cabinet, gold edge, a quiet line of bulbs.
    w.box(c, 8.75, .8, 2.0, 11.5, GREEN, 1.6)
    w.box(c, 20.2, 1.0, 2.2, .22, GOLD, 1.6)
    w.box(c, 20.42, .72, 1.5, .45, GREEN, 1.6)
    w.box(c, 8.5, 1.0, 2.2, .27, GOLD, 1.6)
    for z in (10.2, 14.5, 18.6):
        w.box(c, z, .18, .75, .18, DARK, .4)
    for side in (-1, 1):
        def face(o, z, d=.42):
            return w.pt(c+side*d, z, o)
        def plate(o0, o1, z0, z1, tint, d):
            q = [face(o0, z0, d), face(o1, z0, d), face(o1, z1, d), face(o0, z1, d)]
            m.quad(*(q if side > 0 else q[::-1]), tint)
        plate(.82, 2.38, 9.1, 19.95, PANEL, .425)
        for o in (.68, 2.45):
            plate(o, o+.1, 8.85, 20.1, BULB, .435)
        if m.detail:
            for o in (.82, 2.32):
                plate(o, o+.07, 9.1, 19.95, GOLD, .45)
            for z in (9.1, 19.88):
                plate(.82, 2.38, z, z+.07, GOLD, .45)
    if m.detail:
        x, y = w.xy(c, 1.6)
        m.dome(x, y, 20.87, .16, .2, GOLD, 7, 3)
        m.ellipsoid(x, y, 8.38, .3, .3, .28, GOLD, 8, 5)

    # Marquee and the two splayed poster cabinets, all with empty faces.
    w.box(c, 3.2, 10.0, 2.0, 1.05, GREEN, 1.0)
    w.box(c, 4.22, 10.2, 2.12, .16, GOLD, 1.02, '565f5b')
    w.panel(c, 3.42, 6.4, .62, PANEL, 2.03)
    w.panel(c, 3.17, 9.9, .09, BULB, 2.05)
    if m.detail:
        for s in (-4.1, 4.1):
            w.panel(c+s, 3.42, 1.3, .62, PANEL, 2.03)
        for i in range(9):
            w.arch(c-3.6+.9*i, 4.36, .62, .5 if i % 2 else .7, GREEN, 1.98, 6)
        for i in range(7):
            for o in (.7, 1.5):
                x, y = w.xy(c-4.2+1.4*i, o)
                m.box(x, y, 3.13, .24, .24, .07, BULB, w.angle, bottom=True)
    for s in (-1, 1):
        x, y = w.xy(c+s*4.15, 1.55)
        a = w.angle+s*.72
        m.box(x, y, 4.5, 2.35, .42, 3.55, GREEN, a)
        m.box(x, y, 8.05, 2.5, .55, .16, GOLD, a, GREEN)
        nx, ny = sin(a), -cos(a)
        def poster(u, z, d):
            return (x+u*cos(a)+d*nx, y+u*sin(a)+d*ny, z)
        for d, u, lo, hi, tint in ((.225, 1.03, 4.8, 7.75, GOLD), (.24, .95, 4.88, 7.67, glow('cdbb8e'))):
            m.quad(poster(-u, lo, d), poster(u, lo, d), poster(u, hi, d), poster(-u, hi, d), tint)
    x, y = w.xy(c, 1.6)
    m.light(x, y, 2.9, 8.5, 'ffbf78')


def facades(m):
    hyde, corner, market = [m.wall(a, b) for a, b in zip(FRONT, FRONT[1:])]
    # Hyde Street: three narrow bays by the auditorium, then two broad ones.
    stops = [0, 3.75, 7.5, 11.25]
    stops += [(11.25+hyde.length)/2, hyde.length]
    for i, (a, b) in enumerate(zip(stops, stops[1:])):
        kinds = (('blind',), ('blind',), ('blind',), ('blind', 'door'), ('glass', 'glass'))[i]
        bay(m, hyde, a+(.35 if not i else 0), b-(.3 if i == 4 else 0), 0, i, kinds,
            2 if i < 3 else 4, 3 if i < 3 else 6)
    for s in [.35]+stops[1:-1]:
        pier(m, hyde, s)
    third = (corner.length-.6)/3
    for i in range(3):
        bay(m, corner, .3+i*third, .3+(i+1)*third, 1, i, ('door' if i == 1 else 'glass',), 2, 3)
        if i:
            pier(m, corner, .3+i*third)
    left, right = ENTRY-5.35, ENTRY+5.35
    bay(m, market, .3, left, 2, 0, ('glass', 'glass'), 4, 6)
    step = (market.length-.35-right)/5
    for i in range(5):
        a = right+i*step
        bay(m, market, a, a+step, 2, i+1, ('blind', 'blind'), 4, 6)
        pier(m, market, a+step)
    entrance(m, market)
    # Clustered shafts turn the two street corners.
    for x, y in offset(FRONT, .12, False)[1:3]:
        n = 10 if m.detail else 6
        m.column(x, y, -3, .46, 7.9, TRIM, n)
        m.column(x, y, 4.85, .5, .65, TRIM, n, .78)
        m.column(x, y, 5.5, .56, 10.75, TRIM, n)


def tiles(m):
    """Street parapet: vertical attic, one tiled slope and a rear upstand."""
    attic, eave = offset(FRONT, -.16, False), offset(FRONT, .02, False)
    ridge, back = offset(FRONT, -1.85, False), offset(FRONT, -2.05, False)
    strip(m, attic, 16.6, attic, 17.9, STONE)
    strip(m, eave, 17.82, ridge, 18.86, TILE)
    strip(m, attic, 17.82, eave, 17.82, RIDGE)
    strip(m, ridge, 18.86, back, 18.8, RIDGE)
    strip(m, back, 18.8, back, 16.3, 'c9bda4')
    for i in (0, -1):
        q = [(*attic[i], 16.3), (*attic[i], 17.85), (*ridge[i], 18.86), (*back[i], 18.8), (*back[i], 16.3)]
        for j in range(1, 4):
            m.tri(q[0], q[j], q[j+1], STONE)
    if not m.detail:
        return
    # Rounded barrel ends and rows make the eave read from the street.
    for a, b in zip(range(3), range(1, 4)):
        length = hypot(eave[b][0]-eave[a][0], eave[b][1]-eave[a][1])
        n = round(length/.72)
        for i in range(n):
            t = (i+.5)/n
            p, q = along(eave[a], eave[b], t), along(ridge[a], ridge[b], t)
            m.beam((*p, 17.86), (*q, 18.9), .115, RIDGE if i % 3 else 'b8654a', 3)
    m.rail([(*p, 18.9) for p in ridge], .13, RIDGE, 5)


def crown(m):
    """The auditorium's shallow vault, ruled between its surveyed edges."""
    north = [AUDITORIUM[i] for i in (4, 3, 2, 1)]
    south = [AUDITORIUM[i] for i in (5, 6, 7, 8, 0)]

    def measured(path):
        t = [0]
        for a, b in zip(path, path[1:]):
            t.append(t[-1]+hypot(b[0]-a[0], b[1]-a[1]))
        return [v/t[-1] for v in t]
    tn, ts = measured(north), measured(south)

    def at(path, times, t):
        for i in range(len(path)-1):
            if t <= times[i+1]+1e-9:
                return along(path[i], path[i+1], (t-times[i])/(times[i+1]-times[i]))
    rows = []
    for t in sorted({round(v, 6) for v in tn+ts+[.09]}):
        a, b = at(north, tn, t), at(south, ts, t)
        rise = .25 if t == 0 else 1       # the vault dips to meet the Hyde parapet
        rows.append([(*along(a, b, v), 21+(z-21)*rise)
                     for v, z in ((0, 21.3), (.18, 21.85), (.42, 22.35), (.7, 21.8), (1, 20.98))])
    for a, b in zip(rows, rows[1:]):
        for j in range(4):
            m.quad(a[j], a[j+1], b[j+1], b[j], 'b4b5ae')


def roofs(m):
    parapet(m, AUDITORIUM, 21, 21.72, PLAIN, shared=(0,))
    crown(m)
    parapet(m, STAGE, 25.3, 25.95, PLAIN)
    m.cap(STAGE, 25.3, GRAVEL)
    m.sides(OFFICE, -3, OFFICE, 16.35, STONE)
    m.cap(OFFICE, 16.35, GRAVEL, [COURT])
    m.cap(WELL, 10, '7f827f')
    m.sides(COURT[::-1], 12.7, COURT[::-1], 16.35, PLAIN)
    m.cap(COURT, 12.7, 'a7a9a4')
    a = pi/4
    m.box(6.7, .1, 16.3, 8.0, 7.6, 5.75, PLAIN, -.70, 'b1b1a9')       # stair penthouse
    m.box(16.3, 5.4, 16.3, 7.2, 2.7, 1.95, 'a6aaa8', a, 'c2c4bf')     # long air handler
    m.box(-1.5, -15.0, 16.3, 3.6, 3.0, 1.2, '9fa5a4', a, 'c9cbc6')
    m.box(-4.4, -18.0, 16.3, 3.2, 3.0, 1.6, '9fa5a4', a, 'c9cbc6')
    for x, y in ((-7.8, 22.6), (-1.8, 11.0)):                         # auditorium vents
        m.column(x, y, 21.8, 1.7, 1.45, 'c7c8c1', 10 if m.detail else 6, 1.5)
    m.box(6.9, 29.4, 25.3, 4.6, 1.6, 1.25, 'b7a796', .42)
    m.box(12.0, 18.2, 25.3, 4.4, 1.7, 1.2, 'aeb0ab', -.8)
    for x, y in ((-1.2, 27.8), (1.4, 23.4), (4.6, 19.1), (7.9, 15.6)): # stage smoke hatches
        m.box(x, y, 25.3, 3.7, 2.2, .4, COPING, .42, 'd8cdbb')
    if not m.detail:
        return
    ring = COURT + COURT[:1]
    for p, q in zip(ring, ring[1:]):
        m.beam((*p, 16.5), (*q, 16.5), .22, COPING, 4)
    for x, y, w, h in ((3.4, -10.4, 1.6, .8), (-8.2, -13.9, 1.5, .9), (-22.6, -14.2, 1.7, .7),
                       (-20.4, -23.0, 2.1, .9), (11.4, 5.7, 1.8, 1.1), (-21.8, -31.6, 1.2, .8)):
        m.box(x, y, 16.3, w, w*.8, h, 'aeb3b1', a, 'cdcfca')
    m.beam((-7.4, -20.4, 16.8), (4.8, -8.3, 16.8), .2, 'a9adaa', 6)
    # Seams between the broad roof membranes, and the raised stage divider.
    m.beam((-7.4, 33.0, 26.0), (4.9, 7.0, 26.0), .2, COPING, 4)
    m.beam((-5.0, 29.0, 25.5), (2.7, 34.2, 25.5), .22, 'c1c1b8', 4)
    # Shallow pilasters and service doors break up the blank rear walls.
    for i in (1, 4):
        w = m.wall(AUDITORIUM[i], AUDITORIUM[i+1])
        n = round(w.length/6)
        for j in range(1, n):
            w.box(w.length*j/n, -1, .4, .3, 22.2, 'd2c5a9')
        for s in (.2, .72):
            w.panel(w.length*s, 0, 1.9, 2.5, '7d7768', .05)
    w = m.wall(STAGE[6], STAGE[7])
    for j in range(1, 3):
        w.box(w.length*j/3, -1, .4, .3, 26.3, 'd2c5a9')
    w.panel(w.length*.3, 0, 4.2, 4.3, '7d7768', .05)


def build(m):
    roofs(m)
    facades(m)
    band(m, FRONT, 5.42, 5.72, .24, TRIM)
    band(m, FRONT, 8.75, 9.45, .15, FRIEZE)
    band(m, FRONT, 16.2, 16.68, .62, TRIM)
    if m.detail:
        band(m, FRONT, 9.4, 9.58, .27, TRIM)
        band(m, FRONT, 15.98, 16.2, .36, FRIEZE)
    tiles(m)
