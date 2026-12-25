"""Upjohn's long brownstone nave, seven-bay apse and stepped buttresses."""
from math import cos, pi, sin, tau
from art import ashlar, glass, metal, rectangle, shingle, standing_seam, window

PLACE = dict(name="Cathedral of St. Sava", at=[-73.9898955, 40.743761],
             angle=-28.62, group="landmark", detail=70,
             view=[1, -4, 9, 18.75, 47, 84], anchor=[2.5, -8, 28.6],
             replace=[[0, 0, 5, 5]])

STONE = ashlar("8b7063")
TRIM = "a38b7b"
SHADE = "5d4a43"
ROOF = shingle("555a61")
SLATE = shingle("87919a")
LEAD = standing_seam("8a969c")
IRON = metal("2f3233")
PANE = glass("33424e")
LAMP = window("75695c")
CX = 2.5          # centre line of nave and apse
S, N = -27.4, 14.3
HALF, EAVE, RIDGE = 7.75, 14.2, 26.35
APSE = [(8.12, 14.3), (8.12, 21.9), (7.25, 25.15), (4.35, 27.18), (.63, 27.18),
        (-2.08, 25.05), (-3.15, 21.8), (-3.15, 14.3)]


def ogive(width, spring, apex, n):
    """Half outline from right spring to left spring, over a point."""
    pts = []
    for i in range(n+1):
        t = i/n
        pts.append((width/2*(1-t**1.7), spring+(apex-spring)*t**.8))
    return pts + [(-x, z) for x, z in pts[-2::-1]]


def lancet(w, s, z, width, h, tint, out=.06, n=3, frame=0):
    """A pointed panel with an optional projecting stone surround."""
    n = n if w.model.detail else 1
    spring = z+h-width*.95
    arc = ogive(width, spring, z+h, n)
    w.panel(s, z, width, spring-z, tint, out)
    mid = w.pt(s, spring, out)
    for (a, b), (c, d) in zip(arc, arc[1:]):
        w.model.tri(mid, w.pt(s+a, b, out), w.pt(s+c, d, out), tint)
    if frame and w.model.detail:
        border(w, s, z, arc, frame, out+.1)


def border(w, s, z, arc, wide, out, tint=TRIM):
    path = [(arc[0][0], z)] + arc + [(arc[-1][0], z)]
    apex, spring = max(b for _, b in arc), arc[0][1]
    k = 1+wide/arc[0][0]

    def grow(p):
        x, y = p
        return x*k, y if y <= spring else spring+(y-spring)*(1+wide*1.5/(apex-spring))
    for p, q in zip(path, path[1:]):
        a, b = grow(p), grow(q)
        w.model.quad(w.pt(s+p[0], p[1], out), w.pt(s+a[0], a[1], out),
                     w.pt(s+b[0], b[1], out), w.pt(s+q[0], q[1], out), tint)


def buttress(w, s, width, steps, z=-1.5):
    """Stepped pier. Each step is (depth, top) with a sloping weathering."""
    chain = [(steps[0][0], z)]
    for i, (d, top) in enumerate(steps):
        chain += [(d, top), (steps[i+1][0] if i+1 < len(steps) else 0, top+.85)]
    l, r = s-width/2, s+width/2
    m = w.model
    for i, ((a, z1), (b, z2)) in enumerate(zip(chain, chain[1:])):
        m.quad(w.pt(l, z1, a), w.pt(r, z1, a), w.pt(r, z2, b), w.pt(l, z2, b),
               TRIM if i % 2 else STONE)
        m.quad(w.pt(r, z1, a), w.pt(r, z1), w.pt(r, z2), w.pt(r, z2, b), STONE)
        m.quad(w.pt(l, z1), w.pt(l, z1, a), w.pt(l, z2, b), w.pt(l, z2), STONE)


def cross(m, x, y, z, h):
    m.box(x, y, z, .2, .2, h, TRIM)
    m.box(x, y, z+h*.55, h*.62, .2, .2, TRIM)


def gable(m, x, y0, y1, half, z, top, face=STONE, cope=.0):
    """A solid triangular wall across x, from y0 to y1."""
    a, b, c = (x-half, z), (x+half, z), (x, top)
    m.tri((a[0], y0, z), (b[0], y0, z), (x, y0, top), face)
    m.tri((b[0], y1, z), (a[0], y1, z), (x, y1, top), face)
    m.quad((b[0], y0, z), (b[0], y1, z), (x, y1, top), (x, y0, top), TRIM)
    m.quad((a[0], y1, z), (a[0], y0, z), (x, y0, top), (x, y1, top), TRIM)


def turret(m, x, y, base, r, z, tip, crockets=False):
    """Octagonal shaft, open-looking arcade and tapering stone cap."""
    m.column(x, y, base, r, z-base, STONE, 8, cap=False, phase=pi/8)
    h = (tip-z)*.36
    m.column(x, y, z, r*1.12, .22, TRIM, 8, phase=pi/8)
    m.column(x, y, z+.22, r*.72, h, SHADE, 8, cap=False, phase=pi/8)
    if m.detail:
        for i in range(8):
            t = pi/8+tau*i/8
            m.column(x+r*.88*cos(t), y+r*.88*sin(t), z+.22, r*.15, h, TRIM, 4, cap=False)
    m.column(x, y, z+.22+h, r*1.2, .3, TRIM, 8, phase=pi/8)
    top = z+.52+h
    m.column(x, y, top, r*1.12, tip-top, STONE, 8, .06, phase=pi/8)
    if m.detail:
        m.box(x, y, tip-.15, .32, .32, .32, TRIM)
        if crockets:
            for j in range(1, 5):
                k = j/5
                for i in range(8):
                    t = pi/8+tau*i/8
                    q = r*1.12*(1-k)+.09
                    m.box(x+q*cos(t), y+q*sin(t), top+(tip-top)*k, .17, .17, .2, TRIM, t)


def rose(w, s, z):
    m = w.model
    n = 24 if m.detail else 12

    def at(t, r, out):
        return w.pt(s+r*cos(t), z+r*sin(t), out)
    for i in range(n):
        t, u = tau*i/n, tau*(i+1)/n
        m.tri(at(0, 0, .08), at(t, 2.75, .08), at(u, 2.75, .08), PANE)
        m.quad(at(t, 2.6, .3), at(t, 3.2, .3), at(u, 3.2, .3), at(u, 2.6, .3), TRIM)
        if m.detail:
            m.quad(at(t, 2.6, .08), at(t, 2.6, .3), at(u, 2.6, .3), at(u, 2.6, .08), SHADE)
            m.quad(at(t, 3.2, .3), at(t, 3.2, 0), at(u, 3.2, 0), at(u, 3.2, .3), TRIM)
    for i in range(12):
        t = tau*(i+.5)/12
        m.beam(at(t, .5, .16), at(t, 2.62, .16), .085 if m.detail else .11, TRIM, 4)
        if m.detail:
            # Cusped heads of the twelve lights.
            u = tau*(i+1)/12
            v = t+tau/12
            m.beam(at(t, 2.1, .16), at(u, 2.42, .16), .075, TRIM, 4)
            m.beam(at(u, 2.42, .16), at(v, 2.1, .16), .075, TRIM, 4)
            m.beam(at(t, .55, .17), at(v, .55, .17), .11, TRIM, 4)


def pyramid(m, x0, x1, y0, y1, z, top, tint, rx=0, ry=0):
    x, y = (x0+x1)/2, (y0+y1)/2
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z, top, tint,
            roof=[(x-rx, y-ry), (x+rx, y-ry), (x+rx, y+ry), (x-rx, y+ry)])


def block(m, x0, x1, y0, y1, top):
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, -1.5, top, STONE)
    return m.walls(ring)


def front(m):
    w = m.wall((CX-HALF, S), (CX+HALF, S))
    mid = w.length/2
    for d in (-8.25, -3.95, 3.95, 8.25):
        buttress(w, mid+d, 1.35, [(1.7, 5), (1.2, 9), (.75, 12.8)])
        if m.detail:
            for z, out, h in ((5.95, 1.2, 2.5), (9.95, .75, 2.4)):
                lancet(w, mid+d, z, .55, h, SHADE, out+.03, 2)
    rose(w, mid, 15.7)
    lancet(w, mid, 20.7, 1.15, 1.9, SHADE, .06, 3, .22)
    for z in (5.1, 9.6):
        for d in (-6.1, 6.1):
            w.box(mid+d, z, 2.95, .26, .24, TRIM, .12)
        if z > 9:
            w.box(mid, z, 6.5, .26, .24, TRIM, .12)
    for d in (-6.1, 6.1):
        lancet(w, mid+d, 1, 1.05, 3.1, PANE, .06, 3, .24)
    # Gabled portal. Nested pointed orders suggest the deep reveal.
    y = S-1.35
    p = m.wall((CX-3.05, y), (CX+3.05, y))
    for d in (-2.75, 2.75):
        m.box(CX+d, S-.68, -1.5, .6, 1.36, 6, STONE)
    gable(m, CX, y, S, 3.05, 4.5, 10.2)
    lancet(p, 3.05, 0, 4.9, 7.3, SHADE, .05, 6, .22)
    if m.detail:
        for k in range(3):
            ww = 4.5-k*.5
            border(p, 3.05, 0, ogive(ww, 7-k*.3-ww*.95, 7-k*.3, 6), -.16, .1+k*.02,
                   TRIM if k % 2 == 0 else STONE)
        cross(m, CX, S-.7, 10.1, .6)
    lancet(p, 3.05, .35, 3.1, 5.7, "9a7c62", .13, 4)
    for d in (-.72, .72):
        p.panel(3.05+d, .35, 1.36, 2.9, "7d3432", .17)
    if m.detail:
        p.panel(3.05, .35, .1, 3.6, SHADE, .21)
        p.panel(3.05, 3.25, 2.9, .16, TRIM, .21)
        for i in range(3):
            m.box(CX, y-.45*(3-i)/2, -.4, 5.2, .45*(3-i), .5+i*.13, TRIM)


def flanks(m):
    length = N-S
    first, last = 1.1, length-1.2
    pitch = (last-first)/9
    for east in (0, 1):
        x = CX+HALF if east else CX-HALF
        w = m.wall((x, S), (x, N)) if east else m.wall((x, N), (x, S))
        for i in range(9):
            u = first+pitch*(i+.5)
            s = u if east else length-u
            tint = LAMP if (i, east) in ((2, 0), (5, 0), (3, 1), (7, 1)) else PANE
            lancet(w, s, 6.4, 1.5, 6.3, tint, .07, 3, .27)
            if m.detail:
                w.panel(s, 6.4, .1, 5.7, TRIM, .11)
                w.box(s, 6.1, 2.1, .36, .3, TRIM, .12)
        for i in range(1, 9):
            u = first+pitch*i
            # The sacristy already covers the last western bay.
            if not east and u > 34:
                continue
            buttress(w, u if east else length-u, .95,
                     [(1.45, 4.9), (.95, 8.7), (.55, 12.2)] if m.detail else [(1.45, 5), (.7, 12)])
        w.box(length/2, 4.95, length, .22, .22, TRIM, .1)
        w.box(length/2, EAVE-.38, length, .6, .38, TRIM, .2)
        if m.detail:
            for i in range(54):
                w.box((i+.5)*length/54, EAVE-.68, .28, .3, .3, TRIM, .15)
        # Round stone flues above the eaves.
        u = 8.7 if east else 20.9
        fx, fy = w.xy(u if east else length-u, .1)
        m.column(fx, fy, 13, .5, 4.2, STONE, 10)
        m.column(fx, fy, 17.2, .62, .35, TRIM, 10)


def apse(m):
    m.prism(APSE, -1.5, 13.8, STONE, cap=False)
    # A wide eave, short ridge and a faceted hip over the seven bays.
    grown = [(CX+(x-CX)*1.055, y+(.3 if y > 24 else 0)) for x, y in APSE]
    m.prism(grown, 13.45, 13.85, TRIM, bottom=True)
    top = (CX, 21.2, 22.6)
    back = (CX, N, 22.6)
    rim = [(*p, 13.85) for p in grown]
    m.tri(rim[0], rim[1], top, ROOF)
    m.tri(rim[0], top, back, ROOF)
    m.tri(rim[6], rim[7], back, ROOF)
    m.tri(rim[6], back, top, ROOF)
    for a, b in zip(rim[1:6], rim[2:7]):
        m.tri(a, b, top, ROOF)
    if m.detail:
        for a in rim[1:7]:
            m.beam((a[0], a[1], a[2]+.03), top, .075, LEAD, 4)
        cross(m, CX, 21.2, 22.5, 1)
    bays = list(zip(APSE, APSE[1:]))
    for i, (a, b) in enumerate(bays):
        w = m.wall(a, b)
        spots = [w.length*.68] if i in (0, 6) else [w.length/2]
        if i == 6:
            spots = [w.length*.32]
        for s in spots:
            lancet(w, s, 5.9, 1.12, 6.3, LAMP if i == 4 else PANE, .07, 3, .24)
            if m.detail:
                for j in range(1, 5):
                    w.panel(s, 5.9+j*1.05, 1.12, .07, TRIM, .1)
        w.box(w.length/2, 4.7, w.length, .24, .24, TRIM, .1)
    # Diagonal piers at every angle, facing out from the apse centre.
    from math import hypot
    for x, y in APSE[1:7]:
        dx, dy = x-CX, y-20.6
        q = hypot(dx, dy)
        dx, dy = dx/q, dy/q
        px, py = x-dx*.3, y-dy*.3
        w = m.wall((px+dy*.5, py-dx*.5), (px-dy*.5, py+dx*.5))
        buttress(w, .5, .95, [(1.55, 4.6), (1.1, 8.4), (.65, 11.6)] if m.detail
                 else [(1.55, 4.6), (.8, 11.6)])


def annexes(m):
    # Southeast vestibule, a lean-to against the first bays.
    ring = [(10.25, -26.3), (12.92, -26.3), (12.92, -17.5), (10.25, -17.5)]
    m.prism(ring, -1.5, 6.5, STONE, cap=False)
    m.quad((13.1, -26.5, 6.45), (13.1, -17.3, 6.45), (10.2, -17.3, 9.2), (10.2, -26.5, 9.2), SLATE)
    for y, flip in ((-26.3, 0), (-17.5, 1)):
        a, b, c = (10.25, y, 6.5), (12.92, y, 6.5), (10.25, y, 9.1)
        m.tri(*((b, a, c) if flip else (a, b, c)), STONE)
    e = m.wall(ring[1], ring[2])
    lancet(e, 6.6, 0, 1.5, 3.4, SHADE, .06, 3, .25)
    for s in (2.3, 3.6):
        lancet(e, s, 2.4, .7, 2.9, PANE, .06, 3, .16)
    # Gabled southwest doorway.
    block(m, -7.7, -5.2, -27, -22, 5)
    for a, b in (((-7.9, -27.2), (-7.9, -21.8)),):
        c = -24.5
        m.quad((-7.9, a[1], 4.9), (-5.2, a[1], 4.9), (-5.2, c, 8.6), (-7.9, c, 8.6), SLATE)
        m.quad((-5.2, b[1], 4.9), (-7.9, b[1], 4.9), (-7.9, c, 8.6), (-5.2, c, 8.6), SLATE)
        m.tri((-7.7, b[1], 4.9), (-7.7, a[1], 4.9), (-7.7, c, 8.55), STONE)
    lancet(m.wall((-7.7, -22), (-7.7, -27)), 2.5, 0, 2.5, 5.2, SHADE, .06, 4, .3)
    # Small northeast porch, with its door toward West 26th Street.
    ws = block(m, 10.25, 14, 9.3, 12.8, 3.9)
    m.quad((10.25, 9.1, 3.85), (14.1, 9.1, 3.85), (14.1, 11.05, 6.9), (10.25, 11.05, 6.9), SLATE)
    m.quad((14.1, 13, 3.85), (10.25, 13, 3.85), (10.25, 11.05, 6.9), (14.1, 11.05, 6.9), SLATE)
    m.tri((14, 9.2, 3.9), (14, 12.9, 3.9), (14, 11.05, 6.8), STONE)
    lancet(ws[2], 1.7, 0, 1.5, 3.1, "727675", .06, 3, .22)

    # Sacristy, low clergy range and pyramid-roofed clergy house.
    ws = block(m, -11.6, -5.2, 7.85, 14.4, 8)
    m.box(-8.4, 11.1, 7.8, 6.9, 7, .3, TRIM)
    pyramid(m, -11.8, -5.0, 7.7, 14.5, 8.1, 9.9, LEAD, 1.8, .1)
    for s in (2.45, 3.95):
        lancet(ws[0], s, 1.2, .95, 2.8, PANE, .06, 3, .2)
    if m.detail:
        c = ws[0].pt(3.2, 6, .08)
        for i in range(10):
            t, u = tau*i/10, tau*(i+1)/10
            p, q = (ws[0].pt(3.2+.6*cos(v), 6+.6*sin(v), .08) for v in (t, u))
            m.tri(c, p, q, PANE)
            a, b = (ws[0].pt(3.2+.82*cos(v), 6+.82*sin(v), .14) for v in (t, u))
            p, q = (ws[0].pt(3.2+.6*cos(v), 6+.6*sin(v), .14) for v in (t, u))
            m.quad(p, a, b, q, TRIM)
    block(m, -8.8, -3, 14.3, 19.8, 5)
    pyramid(m, -8.9, -2.9, 14.3, 19.9, 5, 6.6, LEAD, 1.5, 1)
    ws = block(m, -16.5, -11.5, 7.85, 20.2, 4.4)
    pyramid(m, -16.65, -11.4, 7.7, 20.3, 4.35, 7.5, SLATE, 1, 5)
    for s in (1.6, 2.9):
        lancet(ws[0], s, 1, .95, 2.4, PANE, .06, 3, .18)
    ws = block(m, -15, -8.4, 19.7, 27.75, 6.5)
    # The entrance passage joins the west side of the house.
    block(m, -16.55, -14.9, 19.7, 25.8, 4.6)
    m.box(-11.7, 23.72, 6.3, 7, 8.45, .3, TRIM)
    pyramid(m, -15.2, -8.2, 19.5, 27.95, 6.6, 13, SLATE, .35, .8)
    for d in (-.62, .62):
        lancet(ws[2], 3.3+d, 2.1, 1.02, 3.3, LAMP if d < 0 else PANE, .06, 3, .18)
    lancet(ws[1], 4.7, 2.1, .9, 3.2, PANE, .06, 3, .18)
    for s in (.45, 6.15):
        buttress(ws[2], s, .7, [(.8, 2.1), (.45, 4.2)])
    # Triangular dormer facing north, repeated on the range to the south.
    for x, y, z, side, size in ((-11.7, 27.35, 7.1, 1, 1.35), (-14, 8.2, 4.8, -1, 1)):
        back = y-side*2.1*size
        a, b, c = (x+side*size, y, z), (x-side*size, y, z), (x, y, z+2.55*size)
        d = (x, back, z+2.55*size)
        m.tri(a, b, c, "764a40")
        m.tri(a, c, d, SLATE)
        m.tri(b, d, c, SLATE)
        k = y+side*.05
        m.tri((x+side*size*.55, k, z+.25), (x-side*size*.55, k, z+.25), (x, k, z+1.65*size), SHADE)
    if m.detail:
        # Gabled door hood on West 26th and iron cresting.
        w = m.wall((-14.95, 25.8), (-16.55, 25.8))
        lancet(w, .8, 0, 1.15, 2.8, SHADE, .06, 3, .2)
        m.rail([(-11.7, 22.92, 13.25), (-11.7, 24.52, 13.25)], .05, IRON, 4)
        for i in range(5):
            m.box(-11.7, 22.92+i*.4, 12.95, .05, .05, .75, IRON)
        m.box(-9.1, 20.6, 7, .8, .8, 3.1, STONE)
    # Flying buttress over the sacristy, tied to an outer pinnacle.
    y0, y1 = 14.35, 15.05
    lo, hi = (-12.1, 8.2), (CX-HALF+.1, 13)
    under = [(-12.1, 6.9), (-9.6, 8.4), (-7.2, 10.5), (CX-HALF+.1, 11.4)]
    over = [(x, lo[1]+(x-lo[0])*(hi[1]-lo[1])/(hi[0]-lo[0])) for x, _ in under]
    for a, b, c, d in zip(under, under[1:], over, over[1:]):
        m.quad((a[0], y0, a[1]), (b[0], y0, b[1]), (d[0], y0, d[1]), (c[0], y0, c[1]), STONE)
        m.quad((b[0], y1, b[1]), (a[0], y1, a[1]), (c[0], y1, c[1]), (d[0], y1, d[1]), STONE)
        m.quad((c[0], y0, c[1]), (d[0], y0, d[1]), (d[0], y1, d[1]), (c[0], y1, c[1]), TRIM)
        m.quad((b[0], y0, b[1]), (a[0], y0, a[1]), (a[0], y1, a[1]), (b[0], y1, b[1]), SHADE)
    m.box(-12.4, 14.7, -1.5, 1.5, 1.5, 10, STONE)
    m.column(-12.4, 14.7, 8.5, .68, 2.3, STONE, 8, phase=pi/8)
    m.column(-12.4, 14.7, 10.8, .8, 3.2, STONE, 8, .06, phase=pi/8)


def fence(m, a, b):
    """Low stone curb and iron railing at the edge of the planted yard."""
    w = m.wall(a, b)
    w.box(w.length/2, -.6, w.length, .35, 1.0, TRIM)
    for z in (.62, 1.45):
        m.beam(w.pt(0, z), w.pt(w.length, z), .035, IRON, 4)
    n = round(w.length/.62)
    for i in range(n+1):
        w.box(i*w.length/n, .4, .055, .055, 1.35 if i % 3 else 1.6, IRON)


def build(m):
    nave = rectangle(CX, (S+N)/2, HALF*2, N-S)
    m.prism(nave, -1.5, EAVE, STONE, cap=False)
    lift = RIDGE-EAVE+.05
    for k in (-1, 1):
        a, b = (CX+k*(HALF+.35), S+.7, EAVE-.05), (CX+k*(HALF+.35), N-.7, EAVE-.05)
        c, d = (CX, N-.7, EAVE-.05+lift), (CX, S+.7, EAVE-.05+lift)
        m.quad(*((a, b, c, d) if k > 0 else (b, a, d, c)), ROOF)
    for y0, y1 in ((S, S+.75), (N-.75, N)):
        gable(m, CX, y0, y1, HALF+.2, EAVE, 26.86)
        cross(m, CX, (y0+y1)/2, 26.7, 1.55)
        if m.detail:
            # Dentil blocks below the raking coping.
            out = y0-.09 if y0 == S else y1+.09
            for k in (-1, 1):
                for i in range(15):
                    t = (i+.6)/15.6
                    m.box(CX+k*(HALF-.35)*(1-t), out, EAVE-.35+(26.3-EAVE)*t, .26, .2, .3, TRIM)
    if m.detail:
        m.beam((CX, S+.75, RIDGE), (CX, N-.75, RIDGE), .11, LEAD, 4)
    front(m)
    flanks(m)
    apse(m)
    annexes(m)
    # Square corner piers taper into the three slender turrets.
    for x, y, z, tip in ((CX-HALF-.15, S+.85, 16.6, 23), (CX+HALF+.15, S+.85, 16.6, 23),
                         (CX-HALF-.1, N-.3, 15.7, 21.8)):
        m.box(x, y, -1.5, 1.85, 1.75, 13.3, STONE, bottom=False)
        m.prism(rectangle(x, y, 1.85, 1.75), 11.8, 12.7, TRIM, roof=rectangle(x, y, 1.2, 1.2))
        turret(m, x, y, 12, .82, z, tip)
    # The broad northeast stair tower rises from the ground.
    m.column(CX+HALF+.55, N+.6, -1.5, 1.72, 6.2, STONE, 8, phase=pi/8)
    m.column(CX+HALF+.55, N+.6, 4.7, 1.72, .5, TRIM, 8, 1.45, phase=pi/8)
    turret(m, CX+HALF+.55, N+.6, 5.2, 1.45, 15.6, 24.6, True)
    if m.detail:
        fence(m, (-8, -31.4), (-.4, -31.4))
        fence(m, (5.4, -31.4), (13.5, -31.4))
        fence(m, (13.5, 30), (9.6, 30))
        fence(m, (5.5, 30), (-15, 30))
