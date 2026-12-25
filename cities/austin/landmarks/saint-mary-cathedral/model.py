"""Saint Mary Cathedral · Austin, Texas."""
from math import cos, pi, sin, tau
from art import ashlar, circle, curtain, edges, glass, lit_stone, rectangle, shingle, warm
from details import hip, roundel

PLACE = {'name': 'Saint Mary Cathedral',
 'at': [-97.73965804, 30.27100749],
 'angle': -18.04,
 'group': 'attraction',
 'order': 60,
 'view': [-31.5, 6.18, 13.2, 19.58, 47, -147],
 'detail': 67,
 'replace': [[-2.61, 2.61, 3, 3]],
 'anchor': [-25.63, 14.04, 39.1],
 'clear': [[-31, 0, 21, 41.2]]}


def fenestration(m, plan, z, top, floors, pitch, pane, trim, *, arch=False, sides=None,
                 width=.55, height=.61, lintel=False, cornice=True):
    """Regular punched openings, keeping sills and recessed lights at street scale."""
    rise=(top-z)/floors
    for index,wall in enumerate(m.walls(plan)):
        if sides is not None and index not in sides:
            continue
        n=max(1,round(wall.length/pitch))
        step=wall.length/n
        w=min(width*step,1.73*height*rise if arch else step-.1)
        for i in range(floors):
            level=z+(i+.45*(1-height))*rise
            for j in range(n):
                u=(j+.5)*step
                if m.detail and (arch is True or (arch and i in arch)):
                    wall.arch(u,level,w,rise*height,pane,.078,6)
                else:
                    wall.panel(u,level,w,rise*height,pane,.078)
                if m.detail and lintel:
                    wall.panel(u,level-.12,w+.36,.16,trim,.14)
                    wall.panel(u,level+.044,.092,height*rise-.16,trim,.17)
        if cornice:
            wall.box(wall.length/2,top-.45,wall.length+.62,.53,.45,trim,.16)


X, HALF = -33.75, 8.0          # nave axis and half width, from lidar
EAVE, RIDGE = 9.75, 20.0
BAYS = (12, 7.2, 2.4, -2.4, -7.2)


def pointed(r, rise, n):
    """Two-centred arch as (offset, height) from the left springing to the right."""
    big = (r*r+rise*rise)/(2*r)
    left = []
    for i in range(n+1):
        h = rise*sin(pi*i/(2*n))
        left.append(((big-r)-(big*big-h*h)**.5, h))
    left[-1] = (0, rise)
    return left+[(-x, h) for x, h in left[-2::-1]]


def lancet(w, s, z, width, h, fill, trim, out=.08, band=.17, depth=.16, lights=1):
    """Pointed window set back inside a projecting dressed-stone surround."""
    m = w.model
    r = width/2
    rise = min(1.55*r, h*.45)
    base = z+h-rise
    w.panel(s, z, width, h-rise, fill, out)
    if not m.detail:
        m.tri(w.pt(s-r, base, out), w.pt(s+r, base, out), w.pt(s, z+h, out), fill)
        return
    n = 3 if width < 2 else 5
    inner = pointed(r, rise, n)
    k = (r+band)/r
    outer = [(x*k, y*k) for x, y in inner]
    inner = [(-r, z-base)]+inner+[(r, z-base)]
    outer = [(-r-band, z-base)]+outer+[(r+band, z-base)]
    front = out+depth
    for i, ((a, b), (c, d)) in enumerate(zip(zip(inner, inner[1:]), zip(outer, outer[1:]))):
        if 0 < i < len(inner)-2:
            m.tri(w.pt(s, base, out), w.pt(s+b[0], base+b[1], out), w.pt(s+a[0], base+a[1], out), fill)
        m.quad(w.pt(s+c[0], base+c[1], front), w.pt(s+a[0], base+a[1], front),
               w.pt(s+b[0], base+b[1], front), w.pt(s+d[0], base+d[1], front), trim)
        m.quad(w.pt(s+a[0], base+a[1], front), w.pt(s+a[0], base+a[1], out),
               w.pt(s+b[0], base+b[1], out), w.pt(s+b[0], base+b[1], front), trim)
        m.quad(w.pt(s+c[0], base+c[1], 0), w.pt(s+c[0], base+c[1], front),
               w.pt(s+d[0], base+d[1], front), w.pt(s+d[0], base+d[1], 0), trim)
    w.box(s, z-.16, width+2*band+.12, .5, .17, trim, .1)
    if lights == 2:
        # Two lights below a small round eye.
        w.panel(s, z, .12, h-rise*.95, trim, out+.05)
        for q in (-1, 1):
            m.wire(w.pt(s+q*r, base-.1, out+.05), w.pt(s+q*r*.5, base+rise*.36, out+.05), .05, trim)
            m.wire(w.pt(s, base-.1, out+.05), w.pt(s+q*r*.5, base+rise*.36, out+.05), .05, trim)
        roundel(w, s, base+rise*.55, r*.34, fill, trim, out+.03, .08, 10)


def gablet(w, s, z, width, h, tint, trim, depth, out=0):
    """Small solid gable standing off a wall, with a dressed coping."""
    m = w.model
    a, b, c = (s-width/2, z), (s+width/2, z), (s, z+h)
    f = out+depth
    m.tri(w.pt(*a, f), w.pt(*b, f), w.pt(*c, f), tint)
    m.quad(w.pt(*a, out), w.pt(*a, f), w.pt(*c, f), w.pt(*c, out), trim)
    m.quad(w.pt(*b, f), w.pt(*b, out), w.pt(*c, out), w.pt(*c, f), trim)
    m.quad(w.pt(*a, out), w.pt(*b, out), w.pt(*b, f), w.pt(*a, f), trim)
    if m.detail:
        for p in (a, b):
            m.wire(w.pt(*p, f), w.pt(*c, f), .08, trim)


def gable_wall(m, w, half, z, rise, thick, wall, trim):
    """Parapet gable that rises above the roof behind it, centred on wall w."""
    s = w.length/2
    a, b, c = (s-half, z), (s+half, z), (s, z+rise)
    m.tri(w.pt(*a), w.pt(*b), w.pt(*c), wall)
    m.tri(w.pt(*b, -thick), w.pt(*a, -thick), w.pt(*c, -thick), wall)
    # A raised coping covers the full thickness and casts an edge on the face.
    lift = .3
    for p, q in ((a, c), (c, b)):
        up = (p[0], p[1]+lift), (q[0], q[1]+lift)
        for o, sign in ((.16, 1), (-thick-.1, -1)):
            ring = [w.pt(*p, o), w.pt(*q, o), w.pt(*up[1], o), w.pt(*up[0], o)]
            m.quad(*(ring if sign > 0 else ring[::-1]), trim)
        m.quad(w.pt(*up[0], .16), w.pt(*up[1], .16), w.pt(*up[1], -thick-.1), w.pt(*up[0], -thick-.1), trim)
        m.quad(w.pt(*q, .16), w.pt(*p, .16), w.pt(*p, 0), w.pt(*q, 0), trim)


def cross(m, x, y, z, h, tint, across=True):
    m.box(x, y, z, .24, .24, h, tint)
    m.box(x, y, z+h*.58, h*.56 if across else .22, .22 if across else h*.56, .24, tint)


def rosette(w, s, z, r, tint, trim, *, out=.17, petals=12):
    """Wheel window: petals with round heads about a plain hub."""
    m = w.model
    roundel(w, s, z, r, tint, trim, out, .1*r, 32 if m.detail else 12)
    if not m.detail:
        return
    for j in range(petals):
        a = tau*j/petals
        m.wire(w.pt(s+r*.25*cos(a), z+r*.25*sin(a), out+.06),
               w.pt(s+r*.91*cos(a), z+r*.91*sin(a), out+.06), .026*r, trim)
        b = a+pi/petals
        roundel(w, s+r*.76*cos(b), z+r*.76*sin(b), r*.13, tint, trim, out+.04, .035*r, 8)
    roundel(w, s, z, r*.27, tint, trim, out+.08, .05*r, 14)


def spirelet(m, x, y, z, r, h, stone, cap):
    """Octagonal shaft head, gabled collar, tapering stone spire and finial."""
    n = 8 if m.detail else 6
    m.column(x, y, z, r, h*.27, stone, n, r*.9, cap=False)
    m.column(x, y, z+h*.27, r*1.12, h*.05, cap, n)
    m.column(x, y, z+h*.32, r*.86, h*.6, stone, n, .07)
    if m.detail:
        m.column(x, y, z+h*.62, r*.5, .1, cap, n)
        m.column(x, y, z+h*.9, .1, .22, cap, 6, .27)
        m.column(x, y, z+h*.9+.22, .27, .34, cap, 6, .05)


def portal(m, w, s, z, stone, edge, trim):
    """Gabled porch with four receding pointed orders around paired doors."""
    half, eave, apex, face = 2.95, 6.2, 9.7, 2.0
    r, rise, spring = 2.2, 2.75, 3.75
    arch = [(-r, z)]+[(x, spring+h) for x, h in pointed(r, rise, 5 if m.detail else 2)]
    arch = arch[:len(arch)//2+1]
    rows = []
    for x, h in arch:
        rows.append((abs(x), h))
    # Insert the eave level, where the outline starts to follow the gable.
    for i in range(len(rows)-1):
        (x0, h0), (x1, h1) = rows[i:i+2]
        if h0 < eave < h1:
            t = (eave-h0)/(h1-h0)
            rows.insert(i+1, (x0+(x1-x0)*t, eave))
            break
    edge_at = lambda h: half if h <= eave else half*(apex-h)/(apex-eave)
    for (x0, h0), (x1, h1) in zip(rows, rows[1:]):
        for q in (-1, 1):
            ring = [w.pt(s+q*x0, h0, face), w.pt(s+q*edge_at(h0), h0, face),
                    w.pt(s+q*edge_at(h1), h1, face), w.pt(s+q*x1, h1, face)]
            m.quad(*(ring if q > 0 else ring[::-1]), stone)
    top = rows[-1][1]
    m.tri(w.pt(s-edge_at(top), top, face), w.pt(s+edge_at(top), top, face), w.pt(s, apex, face), stone)
    for q in (-1, 1):
        side = [w.pt(s+q*half, z-2.5, 0), w.pt(s+q*half, z-2.5, face), w.pt(s+q*half, eave, face), w.pt(s+q*half, eave, 0)]
        m.quad(*(side if q < 0 else side[::-1]), stone)
        slope = [w.pt(s+q*(half+.25), eave-.25, face+.2), w.pt(s, apex+.05, face+.2),
                 w.pt(s, apex+.05, -.1), w.pt(s+q*(half+.25), eave-.25, -.1)]
        m.quad(*(slope if q < 0 else slope[::-1]), shingle("6d6a66"))
        m.beam(w.pt(s+q*(half+.2), eave-.12, face+.1), w.pt(s, apex+.12, face+.1), .2, trim, 4)
        w.box(s+q*(half-.1), z-2.5, .75, .8, eave-z+2.2, edge, face-.1)
        if m.detail:
            w.box(s+q*(half-.1), eave-.35, .95, 1, .3, trim, face-.1)
    # Orders step inward like a shallow funnel.
    n = 5 if m.detail else 2
    orders = [(2.2, 2.75, face), (1.85, 2.35, 1.5), (1.5, 1.95, 1.0), (1.15, 1.55, .5)]
    paths = []
    for a, b, o in orders:
        paths.append((o, [(-a, z)]+[(x, spring+h) for x, h in pointed(a, b, n)]+[(a, z)]))
    for k, ((o0, p0), (o1, p1)) in enumerate(zip(paths, paths[1:])):
        for i in range(len(p0)-1):
            a, b, c, d = p0[i], p0[i+1], p1[i], p1[i+1]
            tint = trim if k % 2 else edge
            m.quad(w.pt(s+a[0], a[1], o0), w.pt(s+a[0], a[1], o1), w.pt(s+b[0], b[1], o1), w.pt(s+b[0], b[1], o0), tint)
            m.quad(w.pt(s+a[0], a[1], o1), w.pt(s+c[0], c[1], o1), w.pt(s+d[0], d[1], o1), w.pt(s+b[0], b[1], o1), trim)
    o, door = paths[-1]
    centre = w.pt(s, spring, o)
    ring = [w.pt(s+x, h, o) for x, h in door]
    for a, b in edges(ring):
        m.tri(centre, b, a, "64332a")
    if m.detail:
        w.panel(s, z, .09, spring+1.3-z, "3f211d", o+.03)
        w.panel(s, spring-.1, 2.3, .16, "3f211d", o+.04)
        for q in (-1, 1):
            for h in (z+.3, z+1.55):
                w.panel(s+q*.57, h, .7, 1, "78443a", o+.03)
        rosette(w, s, 8.05, .5, edge, trim, out=face+.03, petals=4)


def flat(m, ring, z, h, wall, roof, trim):
    """Low masonry block with a pale membrane roof inside a parapet."""
    if not m.detail:
        m.prism(ring, z, h, wall, cap=roof)
        return
    m.prism(ring, z, h, wall, cap=roof)
    for w in m.walls(ring):
        w.box(w.length/2, h-.12, w.length+.12, .34, .42, trim, -.1)


def build(m):
    wall = ashlar("e6dabf")
    rough = ashlar("cfc4ae")
    edge = lit_stone("eadfc9")
    trim = "f0e6d3"
    slate = shingle("676a6e")
    dark = glass("3b4d66")
    lit = warm("4b5f7c")
    member = "d5d1c6"

    # Parish buildings, following separate roof levels in the lidar.
    office = curtain("62666b")
    rectory = rectangle(-15.3, 2.15, 11, 25.1)
    north = rectangle(17.35, 12.9, 49.9, 10)
    south = rectangle(26.1, 5.9, 32.2, 4)
    hall = [(2.3, -12.9), (20.1, -12.9), (20.1, 1.5), (13.6, 1.5), (13.6, 3.9), (10, 3.9), (10, 1.5), (2.3, 1.5)]
    link = rectangle(-8.7, 11.25, 2.2, 7.5)
    for ring, h, sides in ((rectory, 8.3, None), (north, 8.9, None), (south, 8.7, (0, 1, 3)),
                           (hall, 8.4, (0, 1, 7)), (link, 8.2, (0, 2))):
        flat(m, ring, -2.5, h, rough, member, "ded2bb")
        if m.detail:
            fenestration(m, ring, .7, h-.2, 2, 3.3, office, "deceb9", width=.42, sides=sides, cornice=False)
    m.box(-15.3, 4.8, 8.3, 8, 11.5, .45, "cfc9bc", top="e0ddd4")
    # A tapered chimney marks the inner corner of the school wing.
    m.box(-6.7, 10.85, 8.8, 1.45, 2.3, 4.9, rough)
    hip(m, -6.7, 10.85, 13.7, 1.8, 2.7, .55, "9a6a55")
    # Hipped hall and lower corridor beyond the flat-roofed classrooms.
    m.box(30.45, -4.65, -2.5, 13.7, 17.1, 9.2, rough)
    if m.detail:
        fenestration(m, rectangle(30.45, -4.65, 13.7, 17.1), .7, 6.6, 2, 3.4, office, "deceb9", width=.42, sides=(0, 1, 3), cornice=False)
    hip(m, 30.45, -4.65, 6.7, 14.5, 17.6, 3, shingle("94796a"))
    m.box(21.85, -8.9, -2.5, 3.5, 8.2, 7.1, rough, top=member)

    # Nave and its two continuous slate slopes.
    y0, y1 = -15.9, 15.6
    mid, run = (y0+y1)/2, y1-y0
    slope = (RIDGE-EAVE)/HALF
    m.box(X, mid, -3, 2*HALF, run, EAVE+3, wall, top=False)
    for q in (-1, 1):
        k = HALF+.28
        ring = [(X+q*k, y0, EAVE-.28*slope), (X, y0, RIDGE), (X, y1, RIDGE), (X+q*k, y1, EAVE-.28*slope)]
        m.quad(*(ring if q > 0 else ring[::-1])[::-1], slate)
    m.tri((X-HALF, y0, EAVE), (X, y0, RIDGE), (X+HALF, y0, EAVE), wall)
    if m.detail:
        m.box(X, mid, RIDGE-.08, .3, run, .22, "777b80")

    for q in (-1, 1):
        x = X+q*HALF
        f = m.wall((x, -q*20), (x, q*20))
        at = lambda y: 20+q*y
        # Lower plinth, eaves course and gutter tie the bays together.
        f.box(at(2.1), -3, 23.4, .5, 4.5, wall, .1, top=trim)
        f.box(at(2.1), EAVE-.95, 23.4, .3, .32, trim, .08)
        for i, y in enumerate(BAYS):
            if not (q > 0 and i == 0):
                for j, u in enumerate((-.86, .86)):
                    lancet(f, at(y)+u, 2.35, 1.0, 5.9, lit if (i*2+j+(q > 0)) % 5 == 1 else dark, trim)
        # Triangular louvred dormers sit high on both slopes. The last one
        # clears the lower ridge of the transept.
        for y in (*BAYS, -12.65):
            face = 2.6 if y < -12 else 3.3
            foot, high = RIDGE-face*slope, 1.75
            half = .95
            back = face-high/slope
            p = lambda u, v, h: (X+q*u, y+q*v, h)
            a, b, c, d = p(face, -half, foot), p(face, half, foot), p(face, 0, foot+high), p(back, 0, foot+high)
            m.tri(a, b, c, trim)
            m.tri(b, d, c, slate)
            m.tri(a, c, d, slate)
            if m.detail:
                m.tri(p(face+.05, -.4, foot+.2), p(face+.05, .4, foot+.2), p(face+.05, 0, foot+1.05), "8b8578")
        for y in (9.6, 4.8, 0, -4.8, -9.4):
            if q > 0 and y > 9:
                continue
            f.box(at(y), -3, 1.0, 1.15, 8.6, wall, .4, top=trim)
            f.box(at(y), 5.6, .86, .8, 2, wall, .3, top=trim)
            gablet(f, at(y), 7.6, 1.02, 1.15, wall, trim, .75)

        # Shallow transept: a tall coped gable, one traceried window and an eye.
        ty, tx = -12.65, X+q*(HALF+.45)
        m.box(X+q*(HALF-1.2), ty, -3, 3.3, 6.5, 15.2, wall, top=False)
        t = m.wall((tx, ty-q*3.25), (tx, ty+q*3.25))
        gable_wall(m, t, 3.25, 12.2, 6.3, .75, wall, trim)
        for v in (-1, 1):
            roof = [(tx-q*.4, ty+v*3.25, 12.2), (tx-q*.4, ty, 16.5), (X+q*2.6, ty, 16.5), (X+q*2.6, ty+v*3.25, 12.2)]
            m.quad(*(roof if q*v < 0 else roof[::-1]), slate)
            t.box(3.25+v*2.95, -3, .8, .75, 13.6, wall, .15, top=trim)
            gablet(t, 3.25+v*2.95, 10.6, .95, 1.5, wall, trim, .6)
        lancet(t, 3.25, 2.4, 2.35, 6.6, lit if q < 0 else dark, trim, band=.26, lights=2)
        rosette(t, 3.25, 12.9, .95, dark, trim, petals=6)
        t.box(3.25, 10.35, 5.2, .3, .24, trim, .06)
        cross(m, tx-q*.35, ty, 18.6, 1.6, trim, False)

    # Canted chancel rising out of a low flat-roofed sacristy.
    low = [(-41.3, -15.9), (-41.3, -20.7), (-39.8, -22.3), (-19.7, -22.3), (-19.7, -14.4), (-25.6, -14.4), (-25.6, -15.9)]
    flat(m, low, -4, 6.5, wall, member, trim)
    if m.detail:
        for i in (2, 3):
            fenestration(m, low, 1.6, 5.6, 1, 3.6, dark, trim, width=.3, sides=(i,), cornice=False)
    a = -33.6
    poly = [(a-5, -15.9), (a-5, -19.3), (a-2.55, -21.8), (a+2.55, -21.8), (a+5, -19.3), (a+5, -15.9)]
    m.prism(poly, -3, 13.2, wall, cap=False)
    knee = [(a+(x-a)*.58, -15.9+(y+15.9)*.58) for x, y in poly]
    rim = [(a+(x-a)*1.05, -15.9+(y+15.9)*1.05) for x, y in poly]
    for i in range(5):
        b = m.wall(poly[i], poly[i+1])
        m.quad((*rim[i], 13.15), (*rim[i+1], 13.15), (*knee[i+1], 15.6), (*knee[i], 15.6), slate)
        m.tri((*knee[i], 15.6), (*knee[i+1], 15.6), (a, -15.9, 19.7), slate)
        b.box(b.length/2, 12.7, b.length+.2, .3, .4, trim, .08)
        if 0 < i < 4:
            lancet(b, b.length/2, 7.4, 1.9 if i == 2 else 1.35, 4.9, lit if i == 2 else dark, trim)

    # North front: a coped gable wall carrying the great wheel window.
    front = m.wall((-28.9, 16.6), (-38.6, 16.6))
    s = front.length/2
    axis = front.xy(s)[0]
    m.box(axis, 16, -3, front.length, 1.2, 18, wall, top=False)
    gable_wall(m, front, 4.85, 15, 8.9, 1.2, wall, trim)
    rosette(front, s, 13.25, 3.2, lit, trim, out=.14, petals=16)
    if m.detail:
        # Moulded hood follows the upper half of the wheel.
        hood = [(3.62*cos(pi*i/12), 3.62*sin(pi*i/12)) for i in range(13)]
        for p, r in zip(hood, hood[1:]):
            m.beam(front.pt(s+p[0], 13.25+p[1], .12), front.pt(s+r[0], 13.25+r[1], .12), .15, trim, 4)
        for q in (-1, 1):
            front.box(s+q*3.62, 12.85, .55, .5, .55, trim, .2)
            for j in range(3):
                lancet(front, s+q*(2.45+j*.82), 7.45, .46, 1.65, "8f836f", trim, band=.1, depth=.1)
    for z in (7.0, 9.45):
        front.box(s, z, front.length, .36, .24, trim, .1)
    cross(m, axis, 16, 24.1, 2.1, trim)
    portal(m, front, s, .8, wall, edge, trim)

    # Stout western stair turret with a broached octagonal spire.
    x, y, h = -40.2, 15.75, 1.75
    chamfer = lambda e, c: [(x+u, y+v) for u, v in ((-e+c, -e), (e-c, -e), (e, -e+c), (e, e-c), (e-c, e), (-e+c, e), (-e, e-c), (-e, -e+c))]
    m.prism(chamfer(2.0, .3), -3, 1.5, wall, cap=trim)
    m.prism(chamfer(h, .3), 1.5, 17.3, wall)
    m.prism(chamfer(h+.16, .3), 9.2, 9.5, trim, bottom=True)
    m.prism(chamfer(h+.22, .3), 16.9, 17.45, trim, bottom=True)
    octagon = circle(x, y, 1.2, 8, -5*pi/8)
    m.prism(chamfer(h+.2, .3), 17.45, 19.2, "a39d92", roof=octagon, cap=False)
    m.prism(octagon, 19.2, 20.3, wall, cap=False)
    m.prism(circle(x, y, 1.38, 8, -5*pi/8), 20.2, 20.45, trim, bottom=True)
    m.column(x, y, 20.45, 1.18, 5.3, ashlar("d6ccb9"), 8, .1, phase=-5*pi/8)
    if m.detail:
        m.column(x, y, 25.6, .12, .3, trim, 6, .36)
        m.column(x, y, 25.9, .36, .42, trim, 6, .06)
    pale = glass("708092")
    for i, f in enumerate(m.walls(rectangle(x, y, 2*h, 2*h))):
        # South and east faces are visible only above the nave.
        if i in (0, 1):
            continue
        lancet(f, h, 10.3, .95, 5.5, pale, trim, band=.24)
        if i == 2:
            lancet(f, h, 3.7, .85, 3.9, dark, trim, band=.24)
        else:
            lancet(f, h, .8, 1.15, 3.6, "64332a", trim, band=.24)
            lancet(f, h, 5.6, .34, 1.75, dark, trim, band=.16)
            gablet(f, h, 7.55, 1.1, 1.1, wall, trim, .3)

    # Bell tower: square lower stage, then an octagon-cornered open belfry.
    x, y, h = -25.6, 14.1, 3.1
    m.box(x, y, -3, 2*h+.7, 2*h+.7, 4.6, wall, top=trim)
    m.box(x, y, 1.6, 2*h, 2*h, 15.7, wall, top=trim)
    for i, f in enumerate(m.walls(rectangle(x, y, 2*h, 2*h))):
        f.box(h, 16.9, 2*h+.5, .5, .42, trim, .1)
        if i == 3:
            continue
        if i:
            f.box(h, 7.1, 2*h+.3, .4, .28, trim, .08)
            for u in (.45, 2*h-.45):
                f.box(u, 1.6, .95, .85, 5.4, wall, .3, top=trim)
                gablet(f, u, 7, 1.0, 1.2, wall, trim, .6)
        lancet(f, h, 8.9 if i else 11.4, 1.9, 6.2 if i else 4.2, lit if i == 2 else dark, trim, band=.3, lights=2)
        if i == 2:
            for u in (-.62, .62):
                lancet(f, h+u, 2.5, .72, 3.2, dark, trim)
    c = 2.72
    m.box(x, y, 17.3, 4.9, 4.9, 12.8, wall, top="a29c90")
    for f in m.walls(rectangle(x, y, 5, 5)):
        v = f.length/2
        f.box(v, 30.1, 3.9, .4, 1.6, wall, -.2)
        f.box(v, 30.2, 3.9, .22, .24, trim, .06)
        for u in (-1.35, 1.35):
            f.box(v+u, 31.7, .75, .42, .62, trim, -.2)
        for u in (-.98, .98):
            lancet(f, v+u, 19.2, 1.22, 8.4, "3d3b39", trim, band=.2, depth=.24)
            gablet(f, v+u, 27.75, 1.75, 1.9, wall, trim, .16)
            if m.detail:
                for j in range(12):
                    f.box(v+u, 19.45+j*.58, 1.2, .16, .15, "857a69", .14)
        gablet(f, v, 17.35, 3.7, 3.1, wall, trim, .62)
        if m.detail:
            roundel(f, v, 18.45, .55, "6f675b", trim, .66, .13, 10)
            f.box(v, 20.4, .32, .4, 11.3, trim, .1)
        px, py = f.xy(v, -.1)
        m.column(px, py, 31.7, .33, 1.9, wall, 6, .28)
        m.column(px, py, 33.6, .42, 1.3, trim, 6, .05)
    for i in (-1, 1):
        for j in (-1, 1):
            px, py = x+c*i, y+c*j
            n = 8 if m.detail else 6
            m.column(px, py, 17.3, 1.02, 1.1, wall, n, .8, cap=False)
            m.column(px, py, 18.4, .8, 13.6, wall, n, cap=False)
            if m.detail:
                for z in (21.6, 26.6, 30.2):
                    m.column(px, py, z, .9, .22, trim, n)
            m.column(px, py, 31.9, .95, .28, trim, n)
            spirelet(m, px, py, 32.1, .74, 5.9, wall, trim)

    # A broad terrace and stairs wrap the corner of Tenth and Brazos.
    steps = 9 if m.detail else 3
    for i in range(steps+1):
        run = 3.2*i/steps
        top = .5-2.9*i/steps
        m.box((-46.0-run-22)/2, (15.5+21.2+run)/2, -5, 24+run, 5.7+run, 5+top, "cbbda4", top="d8ccb6")
    for i in range(3):
        front.box(s, .5, 5.2-.5*i, 5.4-.8*i, .1*(i+1), trim, 0)
    if m.detail:
        for u in (-44, -40.6, -37.2, -30.4, -27, -23.6):
            m.wire((u, 21.2, 1.4), (u, 22.9, -.1), .045, "ddd8cc")
            m.wire((u, 21.2, .5), (u, 21.2, 1.4), .045, "ddd8cc")
            m.wire((u, 22.9, -1.1), (u, 22.9, -.1), .045, "ddd8cc")
    for px, py, z, r in ((axis, 19.6, 3.2, 5.5), (x, 18.6, 3, 4.5), (-43.6, 15.75, 3, 4)):
        m.light(px, py, z, r, "ffc176")
