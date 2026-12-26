"""The memorial tower between Hart House and University College, Toronto."""
from math import acos, cos, hypot, pi, sin, tau
import numpy as np
from art import (ashlar, brass, earcut, edges, glass, lit_stone, metal, pavers,
                 rectangle, warm, washed)

PLACE = dict(name="Soldiers' Tower", at=[-79.395223, 43.663534], angle=15.6,
             group="attraction", view=[0, 0, 22.5, 18.65, 60, -40], detail=46,
             replace=[[-5.72, -5.94, 5.72, 5.94]],
             lot=dict(ground=[-5.95, -6.2, 5.95, 6.2], surface="plaza"))

RUBBLE = ashlar("a0937c")
DARKER = ashlar("90846f")
STONE = ashlar("d3c5a6")
TRIM = washed("dccfb2")
SHADE = washed("a99c81")
LEAD = metal("4a4d50")
DEEP = "2b2d31"
PANE = glass("394a5c")
GILT = brass("d8ae52")
ROOF = washed("aaa491")
VAULT = lit_stone("cdbd9e")

# Core between the angle buttresses. The surveyed outline includes the buttresses.
W, D = 8.5, 8.94
ROOF_Z, FRIEZE, BASE, PARAPET, TOP = 33.0, 32.3, 34.1, 36.2, 43.5
BUTTRESS = 1.28
# Bottom, top, projection, stone.
STAGES = [(0, 2.05, 1.47, RUBBLE), (2.05, 14.4, 1.26, RUBBLE), (14.4, 19.5, 1.08, RUBBLE),
          (19.5, 25.8, .84, STONE), (25.8, 30, .72, STONE), (30, 34.1, .56, STONE)]


def pointed(s, z, width, height, spring, n):
    """Counterclockwise two-centred opening in wall coordinates."""
    a, rise = width/2, height-spring
    r = (a*a+rise*rise)/(2*a)
    end = acos((r-a)/r)
    right = [(s+a-r+r*cos(end*i/n), z+spring+r*sin(end*i/n)) for i in range(n+1)]
    left = [(2*s-x, y) for x, y in right[-2::-1]]
    return [(s-a, z), (s+a, z)]+right+left


def pierced(m, face, z0, z1, holes, tint):
    """One wall sheet with real openings. No coplanar layers."""
    outer = [(0, z0), (face.length, z0), (face.length, z1), (0, z1)]
    points = outer+[p for ring in holes for p in ring]
    ends = np.cumsum([4]+[len(ring) for ring in holes], dtype=np.uint32)
    for tri in earcut.triangulate_float64(np.array(points, float), ends).reshape(-1, 3):
        m.tri(*[face.pt(*points[k]) for k in tri], tint)


def sheet(m, face, ring, out, tint):
    index = earcut.triangulate_float64(np.array(ring, float), np.array([len(ring)], np.uint32))
    for tri in index.reshape(-1, 3):
        m.tri(*[face.pt(*ring[k], out) for k in tri], tint)


def reveal(m, face, outer, inner, back, tint, front=0, open_base=False):
    for i, ((a, b), (c, d)) in enumerate(zip(edges(outer), edges(inner))):
        if hypot(a[0]-b[0], a[1]-b[1]) < 1e-6 or (open_base and i == 0):
            continue
        m.quad(face.pt(*a, front), face.pt(*b, front), face.pt(*d, back), face.pt(*c, back), tint)


def hood(m, face, ring, r=.13, out=.07):
    path = [face.pt(*p, out) for p in ring[2:]]
    m.rail(path, r, TRIM, 4)


def gablet(m, face, s, z, width, rise, front, back):
    """Stone gable over a buttress offset, with two sloping returns."""
    a, b = face.pt(s-width/2, z, front), face.pt(s+width/2, z, front)
    top, rear = face.pt(s, z+rise, front), face.pt(s, z+rise, back)
    c, d = face.pt(s-width/2, z, back), face.pt(s+width/2, z, back)
    m.tri(a, b, top, STONE)
    m.quad(b, d, rear, top, TRIM)
    m.quad(c, a, top, rear, TRIM)


def buttresses(m, face):
    for s, side in ((BUTTRESS/2, 1), (face.length-BUTTRESS/2, -1)):
        for i, (z0, z1, out, tint) in enumerate(STAGES):
            width = BUTTRESS+.08 if not i else BUTTRESS-.035*i
            t = s-side*(BUTTRESS-width)/2
            face.box(t, z0, width, out, z1-z0, tint, out/2, STONE)
            after = STAGES[i+1][2] if i+1 < len(STAGES) else .1
            if not i:
                if m.detail:
                    face.box(t, z1-.02, width+.06, out+.05, .17, STONE, out/2)
                continue
            if m.detail or i in (2, 5):
                gablet(m, face, t, z1-.12, width+.16, 1.28, out+.07, after-.02)
            if m.detail and i > 2:
                # Two sunk panels on the pale upper stages.
                for u in (-.24, .24):
                    face.panel(t+u, z1-1.55, .27, 1.12, SHADE, out+.025)
                face.panel(t, z0+.65, .56, z1-z0-2.75, TRIM, out+.025)
        # Little outer pinnacle at the end of each buttress.
        x, y = face.xy(s, .33)
        m.box(x, y, 34.1, .46, .46, 2.15, STONE, face.angle, bottom=False)
        spire(m, x, y, 36.25, .29, 1.75, face.angle, False)


def spire(m, x, y, z, r, h, angle, large):
    n = 8 if large and m.detail else 4
    m.column(x, y, z, r, h, STONE, n, r*.13, phase=angle+pi/n)
    if not m.detail:
        return
    steps = 7 if large else 3
    for i in range(steps):
        f = (i+.45)/steps
        q = r*(1-.87*f)+.035
        for k in range(4):
            a = angle+pi/4+k*pi/2
            size = .19 if large else .13
            m.column(x+q*cos(a), y+q*sin(a), z+h*f-.08, size*.38, .17, TRIM, 4, size*.7, phase=a)
    m.column(x, y, z+h-.18, .05, .13, TRIM, 4, r*.36, cap=False)
    m.column(x, y, z+h-.05, r*.36, .12, TRIM, 4, .03)


def corner_pinnacle(m, x, y):
    m.box(x, y, BASE-1.1, 1.36, 1.36, 4.3, STONE, bottom=False)
    if m.detail:
        for face in m.walls(rectangle(x, y, 1.36, 1.36)):
            for u in (.39, .97):
                face.panel(u, 34.65, .31, 2.1, SHADE, .025)
            gablet(m, face, .68, 37.12, 1.28, .95, .1, -.35)
    m.box(x, y, 37.3, 1.02, 1.02, 1.2, STONE, bottom=False)
    for a in (-1, 1):
        for b in (-1, 1):
            u, v = x+a*.54, y+b*.54
            m.box(u, v, 37.3, .3, .3, 1.35, STONE, bottom=False)
            spire(m, u, v, 38.65, .2, 1.45, 0, False)
    spire(m, x, y, 38.5, .62, TOP-.07-38.5, 0, True)


def battlement(m, face):
    a, b = 1.12, face.length-1.12
    s, width = (a+b)/2, b-a
    # Blind tracery and the projecting string beneath the open parapet.
    face.box(s, FRIEZE, width+.2, .32, .22, TRIM, .03)
    face.box(s, 33.56, width+.2, .5, BASE-33.56, STONE, .02)
    if m.detail:
        n = 17
        for i in range(n):
            u = a+.18+(width-.36)*(i+.5)/n
            c, d = (u, 33.04), .15
            pts = [(c[0], c[1]-d), (c[0]+d, c[1]), (c[0], c[1]+d), (c[0]-d, c[1])]
            m.quad(*[face.pt(*p, .03) for p in pts], SHADE)
    if m.detail:
        face.box(s, BASE, width, .34, .24, STONE)
        face.box(s, 35.18, width, .34, .32, STONE)
        for i in range(17):
            u = a+width*i/16
            heavy = not i % 4
            face.box(u, BASE+.24, .24 if heavy else .1, .4 if heavy else .2, .84, STONE, 0, False)
        for i in range(16):
            u = a+width*(i+.5)/16
            for k in (-1, 1):
                m.beam(face.pt(u+k*width/32, 34.98), face.pt(u, 34.5), .045, TRIM, 3)
    else:
        face.box(s, BASE, width, .34, 1.4, STONE)
    # Four broad merlons, half pieces against the corners.
    for i in range(6):
        u, w = a+width*i/5, .72
        if i in (0, 5):
            u, w = u+(.19 if not i else -.19), .4
        face.box(u, 35.5, w, .34, PARAPET-35.5-.11, STONE)
        face.box(u, PARAPET-.11, w+.1, .46, .11, TRIM)


def tracery(m, face, s, z, width, height, spring, back, lights, bars, lit=()):
    """Stone mullions and branching heads in front of recessed glazing."""
    a = width/2
    step = width/lights
    rise = height-spring
    r = (a*a+rise*rise)/(2*a)
    def ceiling(u):
        u = abs(u)
        return z+spring+(max(0, r*r-(u+r-a)**2))**.5
    for i in range(1, lights):
        u = -a+step*i
        face.box(s+u, z, .15, .2, ceiling(u)-z-.05, TRIM, back+.13, False)
    for bar in bars:
        face.box(s, bar, width, .16, .14, TRIM, back+.13)
    for k, (i, z0, z1) in enumerate(lit):
        face.panel(s-a+step*(i+.5), z0, step-.26, z1-z0, warm(("a8794f", "8f6470", "718199")[k % 3]), back+.035)
    if not m.detail:
        return
    for i in range(lights):
        c = -a+step*(i+.5)
        h = step/2
        base = z+spring-.12
        path = [(c-h, base), (c-h*.62, base+h*.95), (c, base+h*1.5),
                (c+h*.62, base+h*.95), (c+h, base)]
        m.rail([face.pt(s+u, min(v, ceiling(u)), back+.17) for u, v in path], .05, TRIM, 4)
    for i in range(1, lights):
        u = -a+step*i
        base = z+spring+step*.55
        for k in (-1, 1):
            end = u+k*step*.5
            m.beam(face.pt(s+u, min(base, ceiling(u)), back+.17),
                   face.pt(s+end, min(base+step*1.02, ceiling(end)-.03), back+.17), .05, TRIM, 4)


def dial(m, face, s, z):
    """Open gilt clock on bare masonry. Plain batons in place of numerals."""
    def at(a, r, out=.17):
        return face.pt(s+r*sin(a), z+r*cos(a), out)
    n = 32 if m.detail else 12
    for r in (1.83, 1.4) if m.detail else (1.83,):
        for i in range(n):
            m.wire(at(tau*i/n, r), at(tau*(i+1)/n, r), .038, GILT)
    for i in range(12):
        m.wire(at(tau*i/12, 1.42), at(tau*i/12, 1.81), .085 if i % 3 else .12, GILT)
    if m.detail:
        face.box(s, z-.29, .58, .1, .58, STONE, .05)
    for a, r in ((tau*(10+9/60)/12, 1.02), (tau*9/60, 1.5)):
        m.wire(at(a, -.32, .24), at(a, r, .24), .07, GILT)


def slit(m, face, s, z):
    face.panel(s, z-.12, .58, 1.6, TRIM, .03)
    face.panel(s, z, .2, 1.33, LEAD, .055)


def front(m, face):
    """The matching north and south faces around the passage."""
    n = 7 if m.detail else 3
    s = face.length/2
    gate = pointed(s, 0, 4.9, 6.95, 3.25, n)
    window = pointed(s, 9.5, 3.5, 7.15, 4.7, n)
    bells = pointed(s, 27.05, 3.05, 4.7, 2.85, n)
    # The gate meets the ground, so its ring joins the outer wall outline.
    lower = [(0, 0), gate[0]]+gate[:1:-1]+[gate[1], (face.length, 0), (face.length, 8.35), (0, 8.35)]
    sheet(m, face, lower, 0, RUBBLE)
    pierced(m, face, 8.35, 25.9, [window], RUBBLE)
    pierced(m, face, 25.9, 33.6, [bells], RUBBLE)

    inner = pointed(s, 0, 3.86, 6.2, 3.2, n)
    if m.detail:
        # Three receding orders of the arch.
        old = gate
        for i in range(1, 4):
            f = i/3
            ring = [(a[0]+(b[0]-a[0])*f, a[1]+(b[1]-a[1])*f) for a, b in zip(gate, inner)]
            d0, d1 = -.27*(i-1), -.27*i
            reveal(m, face, old, old, d1, STONE, d0, True)
            for (p, q), (u, v) in zip(list(edges(old))[1:], list(edges(ring))[1:]):
                if hypot(p[0]-q[0], p[1]-q[1]) > 1e-6:
                    m.quad(face.pt(*p, d1), face.pt(*q, d1), face.pt(*v, d1), face.pt(*u, d1), TRIM)
            old = ring
    else:
        reveal(m, face, gate, inner, -.81, STONE, 0, True)
    hood(m, face, pointed(s, 0, 5.08, 7.1, 3.25, n), .14)

    for ring, small, back in ((window, pointed(s, 9.72, 2.8, 6.45, 4.5, n), -.58),
                              (bells, pointed(s, 27.3, 2.35, 4.05, 2.6, n), -.62)):
        reveal(m, face, ring, small, back, STONE)
        sheet(m, face, small, back, PANE if back == -.58 else DEEP)
    hood(m, face, pointed(s, 9.5, 3.68, 7.3, 4.7, n))
    hood(m, face, pointed(s, 27.05, 3.22, 4.84, 2.85, n))
    south = face.xy(s)[1] < 0
    lit = [(0, 9.92, 11.5), (2, 11.82, 13.35), (1, 13.68, 14.2)] if south else [(1, 11.82, 13.35)]
    tracery(m, face, s, 9.72, 2.8, 6.45, 4.5, -.58, 3, (11.6, 13.46), lit)
    tracery(m, face, s, 27.3, 2.35, 4.05, 2.6, -.62, 4, ())
    if m.detail:
        # Alternating jamb blocks beside the memorial window.
        for i in range(7):
            for k in (-1, 1):
                w = .42 if i % 2 else .22
                face.panel(s+k*(1.75+w/2), 9.75+i*.65, w, .36, STONE, .025)
        face.box(s, 9.12, 3.9, .46, .36, TRIM, .1)
        face.panel(s, 7.45, .26, .78, LEAD, .03)
    face.box(s, 8.25, face.length-2.6, .32, .24, TRIM, .06)
    dial(m, face, s, 22.6)


def flank(m, face):
    s = face.length/2
    n = 7 if m.detail else 3
    bells = pointed(s, 27.05, 3.05, 4.7, 2.85, n)
    face.panel(s, 0, face.length, 25.9, RUBBLE, 0)
    pierced(m, face, 25.9, 33.6, [bells], RUBBLE)
    small = pointed(s, 27.3, 2.35, 4.05, 2.6, n)
    reveal(m, face, bells, small, -.62, STONE)
    sheet(m, face, small, -.62, DEEP)
    hood(m, face, pointed(s, 27.05, 3.22, 4.84, 2.85, n))
    tracery(m, face, s, 27.3, 2.35, 4.05, 2.6, -.62, 4, ())
    if face.xy(s)[0] < 0:
        # Engaged stair on the west side, next to the southwest buttress.
        x, y = face.xy(face.length-2.08, .22)
        m.column(x, y, 0, .92, 17.7, DARKER, 8, cap=False, phase=pi/8)
        m.column(x, y, 17.7, 1.02, .3, TRIM, 8, phase=pi/8)
        m.column(x, y, 18, .9, .85, STONE, 8, .12, phase=pi/8)


def passage(m, faces):
    """A single pointed vault connecting the two arched fronts."""
    n = 7 if m.detail else 3
    south, north = faces[0], faces[2]
    ring = pointed(W/2, 0, 3.86, 6.2, 3.2, n)
    for (a, b) in list(edges(ring))[1:]:
        if hypot(a[0]-b[0], a[1]-b[1]) < 1e-6:
            continue
        m.quad(south.pt(*a, -.81), south.pt(*b, -.81),
               north.pt(W-b[0], b[1], -.81), north.pt(W-a[0], a[1], -.81), VAULT)
    if m.detail:
        for t in (-2.15, 0, 2.15):
            path = [(x-W/2, t, z) for x, z in ring[2:]]
            m.rail(path, .1, TRIM, 4)
        m.column(0, 0, 5.45, .17, .38, warm("ffe2b2"), 6)
        m.wire((0, 0, 5.8), (0, 0, 6.16), .035, LEAD)
    m.light(0, 0, 4.8, 5.2, "ffdcb4")


def build(m):
    m.box(0, 0, .015, 11.9, 12.4, .055, pavers("85817c"), bottom=False)
    faces = m.walls(rectangle(0, 0, W, D))
    for i, face in enumerate(faces):
        front(m, face) if i % 2 == 0 else flank(m, face)
        s = face.length/2
        for z in (17.35, 23.25):
            for u in (-2.12, 2.12):
                slit(m, face, s+u, z)
        face.box(s, 25.72, face.length-2.6, .42, .26, TRIM, .08)
        buttresses(m, face)
        battlement(m, face)
    passage(m, faces)
    # Flat deck, low central platform and a pale equipment cabinet near the northwest corner.
    m.cap(rectangle(0, 0, W-.3, D-.3), ROOF_Z, ROOF)
    m.box(0, 0, ROOF_Z, 2.45, 2.6, .38, metal("77756d"), bottom=False)
    m.box(-2.75, 2.65, ROOF_Z, .95, .95, .8, washed("dedbd0"), bottom=False)
    if m.detail:
        for face in m.walls(rectangle(0, 0, W-.34, D-.34)[::-1]):
            face.panel(face.length/2, ROOF_Z, face.length, BASE-ROOF_Z, STONE, 0)
    for x in (-1, 1):
        for y in (-1, 1):
            corner_pinnacle(m, x*(W/2-.56), y*(D/2-.56))
    # Soft architectural floodlights observed on the south front.
    m.light(0, -D/2-2.1, 12.5, 9, "e9e5d8")
    m.light(0, -D/2-1.6, 24, 8, "e9e5d8")
    m.light(0, -D/2-1.2, 33.8, 6, "e9e5d8")
