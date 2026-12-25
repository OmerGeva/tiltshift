"""Mudd Hall of Philosophy, USC. Four brick ranges and a campanile around a court.

The origin is the centre of the tower. +X runs along the lecture hall toward
Trousdale Parkway. -Y faces Exposition Boulevard.
"""
from math import cos, pi, sin, tau
from art import (ashlar, brick, circle, clay, glass, leaf, metal, pavers,
                 rectangle, setts, warm, washed, water)

PLACE = dict(
    name="USC Mudd Hall of Philosophy", at=[-118.286787481, 34.01875375],
    angle=-28, group="attraction", view=[5, -9, 15, 19.05, 58, -38], detail=60,
    replace=[[(-13.05, -3.2), (-11.2, -3.2), (-11.2, -42.25), (-1.6, -42.25),
              (-1.6, -32.25), (20.85, -32.25), (20.85, 1.5), (22.85, 1.5),
              (22.85, 4.4), (26.5, 6.2), (26.5, 9.7), (22.85, 11.4),
              (22.85, 14.2), (-13.05, 14.2)]],
)

BRICK = brick("bd7d64")
STONE = ashlar("dccfb6")
TRIM = "e6dac3"
CORBEL = "cdbd9f"
TILE = clay("8d7463")
SPIRE = clay("7a5b4b")
FLAT = "aaa59b"
DARK = glass("2b3540")
PANE = glass("46586a")
VOID = "33261f"
DOOR = "8a6640"
COPPER = metal("7fa596")
PAVE = pavers("c3bcae")

RISE = .53   # slope shared by the two tall ranges


def rect(u0, v0, u1, v1):
    return [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]


def pane(k, every=5):
    """A repeatable scatter of occupied rooms, the same at both distances."""
    return warm("6f6a62") if (k*7+k*k//3) % every == 0 else PANE


def stripes(w, s0, s1, top=7., out=.03):
    """Cast stone courses alternating with brick on the lower storey."""
    w.panel((s0+s1)/2, 0, s1-s0, .85, STONE, out)
    z = 1.35
    while z < top-.6:
        w.panel((s0+s1)/2, z, s1-s0, .42, STONE, out)
        z += .92


def ledge(w, z, h=.3, depth=.32):
    if w.model.detail:
        w.box(w.length/2, z, w.length, depth, h, TRIM, .04)
    else:
        w.panel(w.length/2, z, w.length, h, TRIM, .1)


def corbels(w, z, step=1.05):
    """Round-headed corbel table below the eaves, without the carved work."""
    w.panel(w.length/2, z+.52, w.length, .2, TRIM, .13)
    if w.model.detail:
        n = max(2, round(w.length/step))
        for i in range(n):
            w.arch(w.length*(i+.5)/n, z, w.length/n*.62, .5, "95594a", .03, 4)
        for i in range(n+1):
            s = min(max(w.length*i/n, .12), w.length-.12)
            w.panel(s, z-.12, .22, .64, CORBEL, .1)


def arched(w, s, z, width, h, k, every=5, frame=.17, out=.07):
    m = w.model
    if m.detail:
        w.arch(s, z-frame*.7, width+2*frame, h+frame*1.7, TRIM, out, 8)
    w.arch(s, z, width, h, pane(k, every), out+.03, 8 if m.detail else 4)
    if m.detail and width > .9:
        w.panel(s, z, .06, h-.05, VOID, out+.05)
        for j in range(1, int(h/.85)+1):
            w.panel(s, z+j*.8, width*.94, .05, VOID, out+.05)


def slope(m, a, b, c, d, soffit=None):
    m.quad(a, b, c, d, TILE)
    if soffit:
        m.quad(*[(x, y, z-.13) for x, y, z in (d, c, b, a)], soffit)


def gable_x(m, u0, u1, v0, v1, eave, ridge, inset=.35, ends="we"):
    """Range with its ridge along X. Eaves lie on the measured roof edges."""
    mid = (v0+v1)/2
    slope(m, (u0, v0, eave), (u1, v0, eave), (u1, mid, ridge), (u0, mid, ridge))
    slope(m, (u1, v1, eave), (u0, v1, eave), (u0, mid, ridge), (u1, mid, ridge))
    ring = rect(u0+.15, v0+inset, u1-.15, v1-inset)
    top = eave+inset*(ridge-eave)/(mid-v0)-.04
    m.prism(ring, 0, top, BRICK, cap=False)
    m.tri((u1-.15, v0+inset, top), (u1-.15, v1-inset, top), (u1-.15, mid, ridge-.04), BRICK)
    m.tri((u0+.15, v1-inset, top), (u0+.15, v0+inset, top), (u0+.15, mid, ridge-.04), BRICK)
    for v, s in ((v0, 1), (v1, -1)):
        a, b = (u0, v), (u1, v)
        w = m.wall(a, b) if s > 0 else m.wall(b, a)
        w.panel(w.length/2, eave-.2, w.length, .2, "6d4b3c", 0)
    for u, e in ((u0, "w"), (u1, "e")):
        if e in ends:
            rake(m, [(u, v0, eave), (u, mid, ridge), (u, v1, eave)], 1 if e == "e" else -1, 0)
    return m.walls(ring)


def gable_y(m, u0, u1, v0, v1, eave, ridge, inset=.35):
    mid = (u0+u1)/2
    slope(m, (u1, v0, eave), (u1, v1, eave), (mid, v1, ridge), (mid, v0, ridge))
    slope(m, (u0, v1, eave), (u0, v0, eave), (mid, v0, ridge), (mid, v1, ridge))
    ring = rect(u0+inset, v0+.15, u1-inset, v1-.15)
    top = eave+inset*(ridge-eave)/(mid-u0)-.04
    m.prism(ring, 0, top, BRICK, cap=False)
    m.tri((u0+inset, v0+.15, top), (u1-inset, v0+.15, top), (mid, v0+.15, ridge-.04), BRICK)
    m.tri((u1-inset, v1-.15, top), (u0+inset, v1-.15, top), (mid, v1-.15, ridge-.04), BRICK)
    for a, b in (((u1, v0), (u1, v1)), ((u0, v1), (u0, v0))):
        w = m.wall(a, b)
        w.panel(w.length/2, eave-.2, w.length, .2, "6d4b3c", 0)
    rake(m, [(u0, v0, eave), (mid, v0, ridge), (u1, v0, eave)], -1, 1)
    return m.walls(ring)


def rake(m, path, sign, axis):
    """Stepped corbels below a gable, with a stone edge under the tiles."""
    a, b, c = path
    for p, q in ((a, b), (b, c)):
        lo = [(*r[:2], r[2]-.36) for r in (p, q)]
        face = [lo[0], lo[1], q, p]
        # Keep the outward side visible for either gable direction.
        flip = (sign > 0) if axis == 0 else (sign < 0)
        m.quad(*(face if flip else face[::-1]), TRIM)
        if m.detail:
            n = 7
            for i in range(n):
                t = (i+.55)/n
                x, y, z = [p[j]+(q[j]-p[j])*t for j in range(3)]
                if axis == 0:
                    m.box(x-sign*.05, y, z-.88, .2, .24, .55, CORBEL)
                else:
                    m.box(x, y-sign*.05, z-.88, .24, .2, .55, CORBEL)


def hall(m):
    """Lecture hall on the north side of the court, with the Trousdale apse."""
    walls = gable_x(m, -13.05, 22.85, 1.5, 14.2, 13.6, 17.)
    south, east, north, west = walls
    at = lambda u: u+12.9
    # Court side: three tall windows above a glazed portal.
    stripes(south, at(3.15), south.length)
    south.panel(at(12.95), 7., 19.5, .3, TRIM, .09)
    for i, u in enumerate((5.75, 9.4, 13.05, 17.6)):
        arched(south, at(u), 7.75, 1.55, 3.15, i+1, 4)
    south.panel(at(9.4), 0, 3.6, 2.95, STONE, .08)
    south.arch(at(9.4), 2.7, 3.05, 1.95, TRIM, .09, 8)
    south.arch(at(9.4), 2.95, 2.5, 1.5, "ad6358", .12, 8)
    for d in (-.75, .75):
        south.panel(at(9.4+d), .2, 1.2, 2.5, warm("9b8261"), .13)
        if m.detail:
            south.panel(at(9.4+d), .2, .09, 2.5, DOOR, .16)
            south.panel(at(9.4+d), 1.45, 1.2, .08, DOOR, .16)
    for i, d in enumerate((-2.75, 2.75)):
        south.panel(at(9.4+d), .75, 1.35, 2.1, TRIM, .07)
        south.panel(at(9.4+d), .9, 1.05, 1.8, PANE, .1)
    # Stone doorway closing the north end of the cloister walk.
    south.panel(at(18.5), 0, 4.2, 5., STONE, .06)
    south.panel(at(18.5), .4, 1.3, 2.35, DOOR, .1)
    south.arch(at(18.5), 2.9, 1.75, 1.25, TRIM, .1, 8)
    if m.detail:
        south.arch(at(18.5), 2.98, 1.4, 1.02, CORBEL, .13, 8)
        for i in range(3):
            south.box(at(18.5), 0, 3-.45*i, 1.5-.42*i, .13*(i+1), STONE, .4)
    corbels(south, 12.95)
    # East gable, returning around the apse.
    stripes(east, 0, east.length)
    ledge(east, 7.05)
    for s in (.62, east.length-.62):
        east.panel(s, 7.3, 1.24, 5.7, BRICK, .16)
        east.box(s, 12.95, 1.36, .4, .32, TRIM, .02)
    # Campus side and rear gable. The window count here is an estimate.
    stripes(north, 0, north.length)
    ledge(north, 7.05)
    for i in range(8):
        s = 2.7+i*4.3
        arched(north, s, 7.75, 1.55, 3.15, i*3+2, 5)
        north.panel(s, 1.45, 1.5, 2.1, TRIM, .06)
        north.panel(s, 1.6, 1.2, 1.8, pane(i*5+1, 6), .09)
    corbels(north, 12.95)
    stripes(west, 0, west.length)
    for i, s in enumerate((2.6, 9.4)):
        arched(west, s, 7.75, 1.2, 2.6, i+4, 5)
    # Broad stack over the west gable.
    m.box(-12.1, 7.88, 13.4, 1.6, 3.2, 4.45, BRICK, bottom=False)
    m.box(-12.1, 7.88, 17.85, 1.74, 3.34, .3, TRIM, bottom=False)


def apse(m):
    cu, cv, r = 22.7, 7.93, 3.5
    n = 18 if m.detail else 7
    pt = lambda q, i: (cu+q*sin(pi*i/n), cv-q*cos(pi*i/n))
    for i in range(n):
        w = m.wall(pt(r, i), pt(r, i+1))
        w.panel(w.length/2, 0, w.length, 12.1, BRICK, 0)
        stripes(w, 0, w.length)
        w.panel(w.length/2, 6.55, w.length, .7, STONE, .04)
        w.panel(w.length/2, 7.25, w.length, .25, TRIM, .12)
        w.panel(w.length/2, 11.65, w.length, .4, TRIM, .12)
        if m.detail:
            w.panel(w.length/2, 11.25, .2, .45, CORBEL, .1)
        a, b = pt(r+.32, i), pt(r+.32, i+1)
        m.tri((*a, 12.15), (*b, 12.15), (cu, cv, 14.), TILE)
        m.quad((*a, 12.0), (*b, 12.0), (*b, 12.15), (*a, 12.15), "6d4b3c")
    # Five leaded windows recessed between short stone columns.
    def tangent(t, half, out=0):
        q = r+out
        c = (cu+q*sin(t), cv-q*cos(t))
        d = (cos(t)*half, sin(t)*half)
        return m.wall((c[0]-d[0], c[1]-d[1]), (c[0]+d[0], c[1]+d[1]))
    for j in range(5):
        t = pi/2+(j-2)*pi/6.7
        w = tangent(t, .72, .02)
        w.arch(.72, 7.75, 1.42, 3.05, "8b4d3e", .08, 6)
        w.panel(.72, 7.8, 1.05, 2.05, warm("6c7a8e") if j in (1, 2) else glass("3c4e66"), .12)
        if m.detail:
            w.panel(.72, 7.8, .07, 2.05, TRIM, .15)
            w.arch(.72, 9.95, 1.0, .68, "a99a84", .12, 6)
    for j in range(6):
        t = pi/2+(j-2.5)*pi/6.7
        x, y = cu+(r+.12)*sin(t), cv-(r+.12)*cos(t)
        m.column(x, y, 7.5, .13, 2.15, TRIM, 6 if m.detail else 4, cap=False)
        if m.detail:
            m.column(x, y, 9.6, .14, .38, CORBEL, 6, .27)
    w = tangent(pi*.3, .6, .03)
    w.arch(.6, 1.15, 1.05, 3.05, TRIM, .06, 6)
    w.arch(.6, 1.35, .7, 2.65, VOID, .1, 6)


def library(m):
    """Two-storey west range. Reading room above large court windows."""
    south, east, north, west = gable_y(m, -11.2, 2.5, -27.95, -1.4, 10.45, 14.08)
    at = lambda v: v+27.8          # east wall runs north
    stripes(east, at(-20.8), at(-3.1), 6.4)
    c = (at(-20.8)+at(-3.1))/2
    east.panel(c, 6.25, 17.7, .75, STONE, .06)
    east.panel(c, 7.0, 17.7, .2, TRIM, .14)
    for i in range(4):
        v = -18.65+i*4.1
        s = at(v)
        if m.detail:
            east.arch(s, .75, 3.5, 4.75, TRIM, .05, 12)
        east.arch(s, .75, 2.75, 4.3, warm("6f6a62") if i == 1 else PANE, .08, 12 if m.detail else 6)
        if m.detail:
            for d in (-.92, -.46, 0, .46, .92):
                east.panel(s+d, .75, .045, 3.75, VOID, .11)
            for z in range(1, 7):
                east.panel(s, .75+z*.5, 2.72, .04, VOID, .11)
    # Upper gallery reads as one continuous colonnade.
    east.panel(c, 7.2, 17.2, 2.55, CORBEL, .05)
    n = 16
    for i in range(n):
        s = c+(i-(n-1)/2)*1.06
        east.arch(s, 7.3, .82, 2.25, warm("6f6a62") if i in (2, 3, 7, 11, 12) else PANE,
                  .1, 6 if m.detail else 2)
        if m.detail:
            x, y = east.xy(s-.53, .16)
            m.column(x, y, 7.2, .085, 1.6, TRIM, 5, cap=False)
            m.box(x, y, 8.8, .24, .24, .2, TRIM, east.angle)
    corbels(east, 9.72, 1.0)
    # Side toward the neighbouring court. Rhythm estimated, no clear view.
    stripes(west, 0, west.length-1.8)
    ledge(west, 7.05)
    for i in range(6):
        s = 2.2+i*4.
        arched(west, s, 7.55, 1.3, 2.2, i*2+1, 5)
        west.panel(s, 1.6, 1.4, 1.9, pane(i*4+3, 6), .08)
    corbels(west, 9.72, 1.0)

    # Plain gabled pavilion toward Exposition Boulevard.
    front, side, _, rear = gable_y(m, -11.15, -1.6, -42.25, -27.8, 9.9, 12.45)
    front.panel(front.length/2, 0, front.length, .7, STONE, .04)
    front.panel(front.length/2, 6.65, 1.25, 1.35, TRIM, .06)
    front.panel(front.length/2, 6.8, .95, 1.05, CORBEL, .09)
    for w in (side, rear):
        w.panel(w.length/2, 0, w.length, .7, STONE, .04)
        corbels(w, 9.17, 1.0)
    for i in range(3):
        rear.panel(2.6+i*4.4, 1.6, 1.4, 1.9, pane(i+8, 5), .08)
        arched(rear, 2.6+i*4.4, 6.3, 1.1, 1.9, i*3+1, 5)


def link(m):
    """Flat block and stair head in the angle behind the tower."""
    ring = rect(-13., -3.2, -2.9, 1.95)
    m.prism(ring, 0, 13.8, BRICK, cap=False)
    inner = rect(-12.7, -2.9, -2.9, 1.65)
    m.cap(ring, 13.8, TRIM, [inner[::-1]])
    m.prism(inner[::-1], 13.12, 13.8, BRICK, cap=False)
    m.cap(inner, 13.12, FLAT)
    w = m.walls(ring)[3]
    stripes(w, 0, w.length)
    arched(w, w.length/2, 7.75, 1.2, 2.4, 3, 5)
    m.box(-7.75, -3.3, 10., 3.9, 4.2, 5.35, BRICK, bottom=False, top=FLAT)
    if m.detail:
        for w in m.walls(rectangle(-7.75, -3.3, 3.9, 4.2)):
            w.panel(w.length/2, 15.1, w.length, .25, TRIM, .06)
        m.box(-7.75, -3.3, 15.35, 1.5, 1.2, .22, "8c9195", bottom=False)


def campanile(m):
    h = 3.04
    ring = rectangle(0, 0, 2*h, 2*h)
    m.prism(ring, 0, 29.35, BRICK, cap=False)
    for j, w in enumerate(m.walls(ring)):
        c = w.length/2
        # Shallow corner strips frame the plain brick shaft.
        for s in (.42, w.length-.42):
            w.panel(s, 0, .84, 29.3, brick("b4745c"), .07)
        w.panel(c, 28.55, w.length, .22, TRIM, .11)
        if m.detail:
            for i in range(7):
                w.arch(1.1+(w.length-2.2)*(i+.5)/7, 27.75, .42, .62, "95594a", .04, 4)
            for i in range(15):
                for s in (-1.35, -.48, .48, 1.35):
                    if not 22.6 < 9.4+i*1.22 < 26.8 or abs(s) > 1.3:
                        w.panel(c+s, 9.4+i*1.22, .15, .15, VOID, .03)
        # Clock on each face. No numerals or lettering.
        dial = [w.pt(c+1.12*cos(tau*i/20), 24.65+1.12*sin(tau*i/20), .13) for i in range(20)]
        rim = [w.pt(c+1.27*cos(tau*i/20), 24.65+1.27*sin(tau*i/20), .09) for i in range(20)]
        step = 1 if m.detail else 2
        for ps, paint in ((rim[::step], CORBEL), (dial[::step], washed("f3ecda"))):
            for i in range(1, len(ps)-1):
                m.tri(ps[0], ps[i], ps[i+1], paint)
        for a, length, r in ((tau*(10+9/60)/12, .55, .07), (tau*9/60, .88, .05)):
            m.beam(w.pt(c, 24.65, .2), w.pt(c+length*sin(a), 24.65+length*cos(a), .2),
                   r, "34343a", 4)
        if m.detail:
            for i in range(12):
                a = tau*i/12
                w.panel(c+.95*sin(a), 24.65+.95*cos(a)-.05, .1, .1, "34343a", .16)
    m.box(0, 0, 29.3, 6.55, 6.55, .42, TRIM)
    # Belfry. Deep corner piers and three open arches on every side.
    m.prism(rectangle(0, 0, 4.9, 4.9), 29.7, 34.1, VOID, cap=False)
    e = 2.98
    for su in (-1, 1):
        for sv in (-1, 1):
            m.box(su*(e-.56), sv*(e-.56), 29.7, 1.12, 1.12, 4.7, BRICK, bottom=False, top=False)
    for w in m.walls(rectangle(0, 0, 2*e, 2*e)):
        c = w.length/2
        lattice(w, c-1.86, c+1.86, 3, 29.7, 32.15, .46, 33.4, .55, STONE)
        w.box(c, 33.4, 3.72, .55, 1., BRICK, -.275)
        for i in range(3 if m.detail else 0):
            for s in (c-2.13, c+2.13):
                w.panel(s, 30.2+i*.85, .52, .36, STONE, .04)
        for i in (-.5, .5):
            x, y = w.xy(c+i*1.24, -.27)
            m.column(x, y, 29.7, .14, 2.3, TRIM, 6 if m.detail else 4, cap=False)
            m.box(x, y, 31.95, .42, .5, .22, TRIM, w.angle)
        w.panel(c, 33.35, 3.9, .16, TRIM, .06)
        if m.detail:
            for i in range(8):
                w.arch(.75+i*(w.length-1.5)/7, 33.72, .4, .5, "95594a", .04, 4)
    m.box(0, 0, 34.35, 6.6, 6.6, .55, TRIM, top=FLAT)
    if m.detail:
        for w in m.walls(rectangle(0, 0, 6.2, 6.2)):
            for i in range(13):
                w.box(.25+i*(w.length-.5)/12, 34.1, .2, .3, .26, CORBEL, .08)
    for su in (-1, 1):
        for sv in (-1, 1):
            m.box(su*2.86, sv*2.86, 34.9, .72, .72, .72, TRIM, bottom=False)
            m.column(su*2.86, sv*2.86, 35.62, .48, .66, TRIM, 4, 0, phase=pi/4)
    base = circle(0, 0, 2.94, 8, pi/8)
    m.prism(base, 34.9, 35.2, TRIM, cap=False)
    m.column(0, 0, 35.2, 2.98, 7.45, SPIRE, 8, .06, phase=pi/8)
    m.column(0, 0, 42.4, .19, .5, COPPER, 6, .1)
    m.ellipsoid(0, 0, 43.12, .27, .27, .27, COPPER, 8 if m.detail else 5, 4 if m.detail else 3)
    m.column(0, 0, 43.35, .075, .85, COPPER, 4, .02)


def lattice(w, s0, s1, n, base, spring, r, top, thick, paint):
    """Wall with real round-headed openings above free columns."""
    m = w.model
    seg = 8 if m.detail else 3
    bay = (s1-s0)/n
    for i in range(n):
        c = s0+bay*(i+.5)
        a, b = c-bay/2, c+bay/2
        curve = [(c-r*cos(pi*k/seg), spring+r*sin(pi*k/seg)) for k in range(seg+1)]
        for out, back in ((0, False), (-thick, True)):
            def face(p, q):
                v = [w.pt(p[0], p[1], out), w.pt(q[0], q[1], out),
                     w.pt(q[0], top, out), w.pt(p[0], top, out)]
                m.quad(*(v[::-1] if back else v), paint)
            face((a, spring), curve[0])
            face(curve[-1], (b, spring))
            for p, q in zip(curve, curve[1:]):
                face(p, q)
        for p, q in zip(curve, curve[1:]):
            m.quad(w.pt(*p, -thick), w.pt(*q, -thick), w.pt(*q, 0), w.pt(*p, 0), STONE)
        if m.detail and paint is BRICK:
            # Pale voussoirs around each opening.
            for k in range(seg):
                if k % 2 == 0:
                    ps = []
                    for q, j in ((r, k), (r+.36, k), (r+.36, k+1), (r, k+1)):
                        ps.append((c-q*cos(pi*j/seg), spring+q*sin(pi*j/seg)))
                    m.quad(*[w.pt(*p, .03) for p in ps[::-1]], STONE)


def arcade(m, a, b, n, open_bays=(), pairs=True):
    w = m.wall(a, b)
    bay = w.length/n
    t = .5
    lattice(w, 0, w.length, n, .9, 3.45, bay*.42, 5.02, t, BRICK)
    w.panel(w.length/2, 4.72, w.length, .3, STONE, .035)
    for i in range(n):
        if i not in open_bays:
            w.box((i+.5)*bay, 0, bay, .62, .92, STONE, -t/2)
    for i in range(n+1):
        s = min(max(i*bay, .16), w.length-.16)
        low = i in open_bays and i-1 in open_bays
        for d in (.12, .38) if pairs and m.detail else (t/2,):
            x, y = w.xy(s, -d)
            m.column(x, y, .5 if low else .92, .105 if m.detail else .15,
                     2.63 if low else 2.21, TRIM, 6 if m.detail else 3, cap=False)
        x, y = w.xy(s, -t/2)
        if m.detail:
            m.box(x, y, 3.05, .3, .56, .4, TRIM, w.angle)
            m.box(x, y, .92, .34, .58, .12, TRIM, w.angle)
        else:
            m.box(x, y, 3.13, .32, .52, .32, TRIM, w.angle, bottom=False)
        if low:
            m.box(x, y, 0, .5, .62, .75, STONE, w.angle)


def cloister(m):
    # Main south wing with its smaller gable toward Trousdale.
    south, east, north, west = gable_x(m, -1.9, 20.85, -32.25, -23.9, 6.95, 9.13, .3, "e")
    south.panel(south.length/2, 0, south.length, .7, STONE, .04)
    at = lambda u: u+1.75
    for i, u in enumerate((5.3, 8.4, 11.5)):
        south.panel(at(u), 1.05, 1.75, 2.15, TRIM, .06)
        for d in (-.4, .4):
            south.panel(at(u)+d, 1.2, .68, 1.85, pane(i*2+(d > 0)+3, 4), .1)
        ring = circle(0, 0, .52, 12 if m.detail else 8)
        for q, paint, out in ((1.3, TRIM, .06), (1, DARK, .1)):
            ps = [south.pt(at(u)+x*q, 5.05+y*q, out) for x, y in ring]
            for k in range(1, len(ps)-1):
                m.tri(ps[0], ps[k], ps[k+1], paint)
    south.arch(at(17.1), .6, 2.7, 3.6, TRIM, .06, 8)
    for d in (-.68, 0, .68):
        south.panel(at(17.1)+d, 1.1, .54, 1.75, pane(9+int(d*3), 4), .1)
    corbels(south, 6.25, 1.0)
    stripes(east, 0, east.length, 5.2)
    east.arch(east.length/2, 1.3, 1.5, 2.6, TRIM, .06, 8)
    east.arch(east.length/2, 1.45, 1.1, 2.3, pane(7), .1, 8)
    if m.detail:
        stripes(north, 0, north.length-4.5, 5.0)

    # Lean-to walk against that wing, and the open walk on the east.
    slope(m, (2.2, -20.8, 5.12), (16.1, -20.8, 5.12), (16.1, -23.95, 6.2), (2.2, -23.95, 6.2), clay("866c5b"))
    arcade(m, (2.2, -21.05), (16.35, -21.05), 8, (7,))
    lo, hi, mid = 16.02, 20.85, 18.435
    for a, b, c, d in (((hi, -23.95, 5.15), (hi, 1.85, 5.15), (mid, 1.85, 6.25), (mid, -23.95, 6.25)),
                       ((lo, 1.85, 5.15), (lo, -23.95, 5.15), (mid, -23.95, 6.25), (mid, 1.85, 6.25))):
        slope(m, a, b, c, d, clay("866c5b"))
    arcade(m, (20.6, -20.4), (20.6, 1.8), 13, (11, 12))
    arcade(m, (16.27, 1.8), (16.27, -21.05), 13, (0, 1))
    if m.detail:
        for x, s in ((hi, 1), (lo, -1)):
            w = m.wall((x, -23.95), (x, 1.85)) if s > 0 else m.wall((x, 1.85), (x, -23.95))
            w.panel(w.length/2, 5.0, w.length, .15, "6d4b3c", 0)

    # Trousdale portal at the south end. Its carved lunette stays blank.
    m.box(20.45, -22.17, 0, .6, 3.5, 5.1, BRICK, bottom=False)
    w = m.wall((20.75, -23.92), (20.75, -20.42))
    stripes(w, 0, w.length, 4.2)
    w.panel(1.75, 0, 2.95, 2.8, STONE, .07)
    w.panel(1.75, 0, 1.75, 2.5, VOID, .11)
    w.arch(1.75, 2.75, 3.1, 1.95, TRIM, .12, 10)
    w.arch(1.75, 2.95, 2.5, 1.5, CORBEL, .16, 10)


def court(m):
    floor = [(2.25, -20.9), (20.7, -20.9), (20.7, 1.7), (2.25, 1.7)]
    m.cap(floor, .07, PAVE)
    m.cap(rect(16.5, -23.9, 20.3, 1.6), .13, setts("a77d69"))
    m.cap(rect(2.3, -23.6, 16.5, -21.3), .13, PAVE)
    # Path from the cloister to the Trousdale plaza.
    m.cap(rect(20.7, -1.75, 28.2, 1.4), .06, PAVE)
    fx, fy = 9.24, -12.1
    m.cap(circle(fx, fy, 2.35, 8, pi/8), .13, STONE)
    n = 16 if m.detail else 8
    outer, inner = circle(fx, fy, 1.42, n), circle(fx, fy, 1.16, n)
    m.prism(outer, .07, 1.05, STONE, cap=False)
    m.cap(outer, 1.05, TRIM, [inner[::-1]])
    m.cap(inner, .94, water("5cb7c8"))
    m.column(fx, fy, .9, .16, .32, "77624a", 6, .3)
    green = leaf("55714b")
    for u, v, w, d, h in ((3.05, -11.5, .8, 15., .7), (15.35, -11.5, .8, 12., .85),
                          (21.55, -11.6, .9, 16., .8), (24.6, 3.0, 3.4, .8, 1.)):
        m.box(u, v, .02, w, d, h, green, bottom=False)
    for u, v in ((5.9, -2.6), (13.1, -2.6)):
        m.tree(u, v, .05, 5.6, "crape myrtle")
    m.tree(14.6, -19.4, .05, 15.5, "eucalyptus")
    for u, v, r in ((18.4, -.6, 5), (18.4, -9, 5), (18.4, -17, 5), (9.4, .6, 6), (9.4, -22.4, 5)):
        m.light(u, v, 3.7, r, "ffc583", m.detail)


def build(m):
    hall(m)
    apse(m)
    library(m)
    link(m)
    campanile(m)
    cloister(m)
    court(m)
