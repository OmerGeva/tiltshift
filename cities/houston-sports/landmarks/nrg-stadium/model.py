"""NRG Stadium · Houston, Texas.

Local axes follow the building: +Y runs along the field and the two roof
supertrusses, 1.11 degrees west of true north. Roof planes, truss, column,
ramp and wall positions are measured from USGS lidar. See source.json.
"""
from math import cos, pi, sin, sqrt
from art import (
    along, curtain, display, edges, glass, lit, metal, rectangle, seats,
    standing_seam, turf, washed, window,
)

PLACE = dict(
    name='NRG Stadium', at=[-95.41079554, 29.68485566], angle=1.11,
    group='attraction', view=[0, 4, 26, 17.1, 52, 128], detail=150,
    anchor=[0, 0, 84], replace=[], clear=[[0, 0, 168, 264], [0, 0, 222, 150]],
)

# Each retractable half was surveyed closed, meeting at midfield. The model
# rolls both halves this far along the trusses. Set to 0 for the closed roof.
OPEN = 28

CONCRETE = "d8cfbf"
SHADE = "bdb5a7"
FABRIC = washed("d0d2d1")
STEEL = metal("c9cdcb")
DARK = metal("59636a")
ROOF = standing_seam("a9aeb0")
GREEN = "4f7f7a"


def arch(u, crown, radius):
    return crown-radius+sqrt(radius*radius-u*u)


def sheet(m, us, vs, height, tint):
    """A smooth roof sampled across the span and along the trusses."""
    for v, w in zip(vs, vs[1:]):
        for a, b in zip(us, us[1:]):
            m.quad((a, v, height(a, v)), (b, v, height(b, v)),
                   (b, w, height(b, w)), (a, w, height(a, w)), tint)


def spread(half, n):
    return [half*(2*i/n-1) for i in range(n+1)]


def moving_roof(m, s):
    """Five billowed fabric bays on arched trusses, 15 m between centres."""
    profile = [(0, 0)]
    for k in range(5):
        c = 6+15*k
        if k:
            if m.detail:
                profile.append((c-5.5, .5))
            profile.append((c-3.6, 0))
        profile.append((c+3.6, 0))
        if k < 4:
            if m.detail:
                profile.append((c+5.6, .5))
            profile.append((c+7.5, 1))
    drop = {v: d for v, d in profile}
    end = {71.2: 1.9, 73: 5}
    vs = sorted([*drop, *end])
    edge = 59.2

    def height(u, v):
        d = end.get(v, drop.get(v, 0)*(.28+2.6*(abs(u)/58)**3))
        return arch(u, 82.1, 246)-d
    us = spread(edge, 18 if m.detail else 8)
    path = [s*(v+OPEN) for v in vs]
    back = dict(zip(path, vs))
    sheet(m, us, path, lambda u, v: height(u, back[v]), FABRIC)
    # The fabric turns down to the bogies on the truss rails.
    for x in (-edge, edge):
        for v, w in zip(vs, vs[1:]):
            m.quad((x, s*(v+OPEN), 70.2), (x, s*(w+OPEN), 70.2),
                   (x, s*(w+OPEN), height(x, w)), (x, s*(v+OPEN), height(x, v)), FABRIC)
    # The leading three-chord truss closes the open edge above the field.
    y = s*OPEN
    low = [(u, y+s*2.2, arch(u, 74.1, 460)) for u in us]
    for i, (a, b) in enumerate(zip(us, us[1:])):
        for u, w in ((a, b),):
            m.quad((u, y, height(u, 0)-1.1), (w, y, height(w, 0)-1.1),
                   (w, y, height(w, 0)), (u, y, height(u, 0)), STEEL)
        m.beam(low[i], low[i+1], .3, STEEL, 4 if m.detail else 3)
        p, q = (a, b) if i % 2 else (b, a)
        k = i if i % 2 else i+1
        m.beam((q, y+s*.1, height(q, 0)-.8), low[k], .2, STEEL, 3)
        if m.detail:
            m.beam((p, y+s*.1, height(p, 0)-.8), (p, low[0][1], arch(p, 74.1, 460)), .16, STEEL, 3)
    if m.detail:
        # The four trusses behind it show through the opening.
        for k in range(1, 5):
            v = s*(6+15*k+OPEN)
            pts = [(u, v, arch(u, 74.1, 460)) for u in us[::2]]
            for a, b in zip(pts, pts[1:]):
                m.beam(a, b, .25, STEEL, 3)


def fixed_roof(m, s):
    """The lower fabric vault beyond each goal line."""
    drop = {73: 0, 84: 0, 90: 1, 96: 0, 101.6: 0}
    us = spread(53.4, 14 if m.detail else 6)

    def height(u, v):
        return arch(u, 71.7, 270)-drop[abs(v)]*(.2+.9*(abs(u)/50)**2)
    sheet(m, us, [s*v for v in drop], height, FABRIC)
    for v in (73, 101.6):
        for a, b in zip(us, us[1:]):
            foot = 54.3 if v > 80 else None
            m.quad((a, s*v, foot or height(a, v)-2), (b, s*v, foot or height(b, v)-2),
                   (b, s*v, height(b, v)), (a, s*v, height(a, v)),
                   FABRIC if foot else STEEL)


def supertruss(m, s):
    """A tapered box truss, 300 m long and 14 m deep, cantilevered at both ends."""
    def keel(v):
        return 55+max(0, abs(v)-128)*.24
    x = s*58.5
    m.box(x, 0, 68.55, 12, 300, .65, STEEL)
    for o in (-5.2, 5.2):
        m.box(x+o, 0, 69.2, .7, 299, .75, DARK, bottom=False)
    # Translucent wall inside the truss, above the side roof.
    n = 30 if m.detail else 14
    vs = [-147+294*i/n for i in range(n+1)]
    r = .36 if m.detail else .5
    k = 4 if m.detail else 3
    for t in (-1, 1):
        for a, b in ((-147, -128), (-128, 128), (128, 147)):
            m.beam((x+t*2.9, a, keel(a)), (x+t*2.9, b, keel(b)), .55, STEEL, k)
        for i, v in enumerate(vs):
            foot = (x+t*2.9, v, keel(v))
            if m.detail:
                m.beam(foot, (x+t*5.6, v, 68.6), r*.8, STEEL, 3)
            if i < n:
                w = vs[i+1]
                if i % 2:
                    m.beam(foot, (x+t*5.6, w, 68.6), r, STEEL, k)
                else:
                    m.beam((x+t*5.6, v, 68.6), (x+t*2.9, w, keel(w)), r, STEEL, k)
    if m.detail:
        for v in vs:
            m.beam((x-2.9, v, keel(v)), (x+2.9, v, keel(v)), .22, STEEL, 3)
    for e in (-1, 1):
        m.box(x, e*121, 50.3, 7.4, 13, 4.7, SHADE, bottom=False)


def lens_edge(v, inset=0):
    r = 164.2-inset
    return -51+sqrt(r*r-v*v)


def side_roof(m, s):
    n = 20 if m.detail else 10
    vs = spread(100, n)
    rim = [(s*lens_edge(v), v, 56.1-6*(v/98)**2) for v in vs]
    # The roof tucks beneath the truss and meets its translucent inner wall.
    top = [(s*58.5, v, 57.15-6.5*(v/98)**2) for v in vs]
    for i in range(n):
        a, b, c, d = rim[i], rim[i+1], top[i+1], top[i]
        m.quad(d, a, b, c, ROOF)
        m.quad(d, c, (*c[:2], 68.5), (*d[:2], 68.5), "d9dcd8")
        lo = lambda p, h: (p[0], p[1], p[2]-h)
        m.quad(lo(a, 2.8), lo(b, 2.8), b, a, STEEL)
        # Continuous glazing under the eave, set back behind the fascia.
        g, h = ((s*lens_edge(v, 2.4), v, 0) for v in (vs[i], vs[i+1]))
        m.quad(lo(a, 2.8), lo(b, 2.8), (*h[:2], b[2]-2.8), (*g[:2], a[2]-2.8), SHADE)
        m.quad((*g[:2], 43.2), (*h[:2], 43.2), (*h[:2], b[2]-2.8), (*g[:2], a[2]-2.8), glass(GREEN))
        m.quad((*g[:2], 40.4), (*h[:2], 40.4), (*h[:2], 43.2), (*g[:2], 43.2), CONCRETE)
        if m.detail:
            for j in range(3):
                p, q = along(g, h, j/3), along(g, h, (j+.12)/3)
                e = s*.12
                z = a[2]+(b[2]-a[2])*j/3-2.8
                m.quad((p[0]+e, p[1], 43.2), (q[0]+e, q[1], 43.2),
                       (q[0]+e, q[1], z), (p[0]+e, p[1], z), STEEL)
    for v in (-100, 100):
        z = 56.1-6*(v/98)**2
        m.quad((s*58.5, v, 40.4), (s*lens_edge(v), v, 40.4),
               (s*lens_edge(v), v, z), (s*58.5, v, 57.15-6.5*(v/98)**2), CONCRETE)
    if m.detail:
        for j in range(-9, 10):
            v = j*10
            m.beam((s*64.8, v, 57.1-6.5*(v/98)**2), (s*lens_edge(v), v, 56.2-6*(v/98)**2),
                   .24, metal("8d9498"), 3)


def occupied(i, j):
    """The same scattered rooms stay lit at every distance."""
    return (i*7+j*11+i*j*3) % 13 in (1, 6)


def glazing(m, a, b, z, floors, n, tint, out=.0, rooms=True):
    """A dark glass wall with slab edges, mullions and a few occupied bays."""
    w = m.wall(a, b)
    top = floors[-1]
    m.quad(w.pt(0, z, out), w.pt(w.length, z, out), w.pt(w.length, top, out), w.pt(0, top, out),
           glass(tint) if rooms else curtain(tint))
    step = w.length/n
    for j, (lo, hi) in enumerate(zip([z, *floors], floors)):
        for i in range(n):
            if rooms and occupied(i, j):
                w.panel(step*(i+.5), lo+1.1, step*.72, min(3.1, hi-lo-1.8),
                        window("d9b77e"), out+.09)
        w.panel(w.length/2, hi-.45, w.length, .9, STEEL, out+.16)
    if m.detail:
        for i in range(n+1):
            w.panel(step*i, z, .24, top-z, STEEL, out+.13)
        for lo, hi in zip([z, *floors], floors):
            if hi-lo > 7:
                w.panel(w.length/2, (lo+hi)/2, w.length, .18, STEEL, out+.12)


def side_wall(m, s):
    """Curved concourse frontage below the eave."""
    half = [(117.4, 76), (100, 84), (82, 92), (64, 98.8), (50, 101.6), (37, 104)]
    line = [(-v, u) for v, u in half]+[(v, u) for v, u in half[::-1]]
    for (v, u), (w, t) in zip(line, line[1:]):
        if v == -37:
            continue
        m.quad((s*u, v, -1.5), (s*t, w, -1.5), (s*t, w, 40.4), (s*u, v, 40.4), CONCRETE)
        if m.detail:
            for z in (9.2, 20.8, 31.5):
                a, b = (s*(u+.07), v), (s*(t+.07), w)
                m.quad((*a, z), (*b, z), (*b, z+.35), (*a, z+.35), SHADE)
    # Terrace at 40.4 m outside the oval roof.
    for e in (-1, 1):
        ring = [(63.6*s, e*100), (lens_edge(100, 2.4)*s, e*100), (lens_edge(82, 2.4)*s, e*82),
                (lens_edge(64, 2.4)*s, e*64), (98.8*s, e*64), (92*s, e*82), (84*s, e*100),
                (76*s, e*117.4), (63.6*s, e*117.4)]
        m.cap(ring if e*s < 0 else ring[::-1], 40.4, "c3c1ba")
        m.quad((s*98.8, e*64, 40.4), (s*104, e*37, 40.4), (s*lens_edge(37, 2.4), e*37, 40.4),
               (s*lens_edge(64, 2.4), e*64, 40.4), "c3c1ba")
    # Set-back glass halls flank a taller transparent centre bay.
    floors = [9.2, 20.8, 31.5, 41.6]
    points = [(-37, 104), (-23, 105.6), (-9, 106.4)]
    for e in (-1, 1):
        for (v, u), (w, t) in zip(points, points[1:]):
            a, b = (s*u, -e*v), (s*t, -e*w)
            if (e > 0) == (s > 0):
                a, b = b, a
            glazing(m, a, b, -1, floors, 4, GREEN)
        for v, u in ((36.4, 105), (27.5, 106.1), (18.5, 106.9)):
            m.column(s*(u+.7), e*v, -1, .75, 42.4, "ddd8cc", 10 if m.detail else 5, cap=False)
        m.quad((s*106.4, e*9, -1), (s*108.3, e*9, -1), (s*108.3, e*9, 44), (s*106.4, e*9, 44), glass(GREEN))
    a, b = (s*108.3, -9*s), (s*108.3, 9*s)
    glazing(m, a, b, -1, [9.2, 20.8, 31.5, 44], 6, "447a73", rooms=False)
    m.quad((s*108.4, -9, 44), (s*108.4, 9, 44), (s*103, 9, 44), (s*103, -9, 44), STEEL)
    for e in (-1, 1):
        m.quad((s*104, e*37, 41.6), (s*108.2, e*9, 41.6), (s*105, e*9, 41.6), (s*102, e*37, 41.6), SHADE)
    # Street doors beneath a thin projecting canopy.
    m.box(s*110.3, 0, 4.4, 4.6, 24, .45, STEEL)
    doors(m, m.wall(a, b), 6, .24)
    m.light(s*112.8, 0, 3.6, 8, "ffd9a0")


def doors(m, w, n, out):
    for i in range(n):
        s = w.length*(i+.5)/n
        w.panel(s, 0, w.length/n*.76, 3.2, window("e6c48d") if i % 2 else glass("37504f"), out)


def end_front(m, s):
    """The tall glass hall between the two pairs of concrete columns."""
    base = -1.6 if s > 0 else -.6
    # Solid concourse block, with the lower roof strip along the frontage.
    m.quad((-66, s*100, 54.4), (66, s*100, 54.4), (66, s*119, 54.4), (-66, s*119, 54.4), "b9bbb7")
    for x in (-1, 1):
        m.quad((x*66, s*100, 40.4), (x*66, s*119, 40.4), (x*66, s*119, 54.4), (x*66, s*100, 54.4), CONCRETE)
        m.quad((x*53.4, s*100, 49.8), (x*66, s*100, 49.8), (x*66, s*100, 54.4), (x*53.4, s*100, 54.4), CONCRETE)
        m.quad((x*53.4, s*101.6, 54.4), (x*58.5, s*100, 54.4), (x*58.5, s*100, 68.5), (x*53.4, s*101.6, 67), "d9dcd8")
    m.quad((-66, s*119, 45.8), (66, s*119, 45.8), (66, s*119, 54.4), (-66, s*119, 54.4), CONCRETE)
    m.box(0, s*125.2, 43.6, 103.2, 12.6, 2.2, CONCRETE, top="aeb2b0")
    for e in (-1, 1):
        m.box(e*49.6, s*122, base, 4, 18.4, 55.2-base-.8, CONCRETE, bottom=False, top="b9bbb7")
    m.box(0, s*120.7, 45.8, 68, 3.4, 8.55, CONCRETE, bottom=False, top="b9bbb7")
    # Blank fascia panel, no lettering or marks.
    m.box(0, s*131.2, 46, 52, 1.1, 5.2, DARK)
    a, b = (s*47.6, s*130.5), (-s*47.6, s*130.5)
    glazing(m, a, b, base, [9.2, 20.8, 29, 43.6], 12, GREEN)
    w = m.wall(a, b)
    for i in range(1, 6):
        m.column(*w.xy(w.length*i/6, 1), base, .7, 43.6-base, "ddd8cc", 10 if m.detail else 5, cap=False)
    m.box(0, s*133, 8.9, 95, 4.4, .55, "c8c4ba")
    for x in (-32, 0, 32):
        m.box(x, s*133.7, 4.2, 15, 5.6, .4, STEEL)
        if m.detail:
            for i in range(5):
                w.panel(w.length/2-s*x+(i-2)*2.8, 0, 2.2, 3.1,
                        window("e6c48d") if i % 2 else glass("37504f"), .28)
        m.light(x, s*136.8, 3.6, 7, "ffd9a0")
    if m.detail:
        # Air handlers on the end deck, inset from the parapet.
        for x in (-44, -38, 38, 44):
            m.box(x, s*113.5, 54.4, 4.2, 3, 1.7, "a3a8a8", bottom=False)


def corner(m, sx, sy):
    """Supercolumn, stair tower and open switchback ramp at one corner."""
    base = -1.8
    m.box(sx*58.1, sy*121.2, base, 13, 42.4, 50.4-base, CONCRETE, bottom=False, top="b9b6ac")
    m.box(sx*73, sy*124.3, base, 16.6, 13.8, 54.6-base, "cfc7b8", bottom=False, top="aeb0ac")
    if m.detail:
        # Panel joints and the narrow vertical windows seen on each tower.
        for face, x, y, w in ((0, 73, 131.2, 16.6), (1, 81.3, 124.3, 13.8), (0, 58.1, 142.4, 13)):
            peak = 50.4 if y > 140 else 54.6
            for z in (8, 17, 26, 35, 44):
                size = (.12, w) if face else (w, .12)
                m.box(sx*(x+.06*face), sy*(y+.06*(1-face)), z, *size, .22, SHADE, bottom=False)
            for i in range(9):
                z = 5+i*4.9
                if z+3 > peak:
                    continue
                tint = window("d9b77e") if occupied(i, face+sx+sy) else glass("35474b")
                if face:
                    m.box(sx*81.35, sy*127.8, z, .18, 1.5, 3, tint, bottom=False)
                else:
                    m.box(sx*(x-w*.32), sy*(y+.05), z, 1.5, .18, 3, tint, bottom=False)
    m.box(sx*68.6, sy*105, 40.4, 5, 9.8, 9.9, CONCRETE, bottom=False, top="b9b6ac")
    # Ramp footprint, measured at the 33 m canopy.
    A, B, C, D = (102.5, 110.7), (118, 56.7), (98.3, 51), (82.8, 105)
    flip = lambda p: (sx*p[0], sy*p[1])

    def slab(ring, zs, thick, tint):
        up = [(*flip(p), z) for p, z in zip(ring, zs)]
        dn = [(x, y, z-thick) for x, y, z in up]
        m.quad(*up, tint)
        if m.detail or thick > .8:
            m.quad(*dn[::-1], SHADE)
        for i in range(4):
            j = (i+1) % 4
            m.quad(dn[i], dn[j], up[j], up[i], tint)
    slab([A, B, C, D], [33.2]*4, .9, ROOF)
    P, Q = along(A, D, .5), along(B, C, .5)
    inner, outer = along(P, D, .08), along(Q, C, .08)
    levels = [2.4, 7.2, 11.8, 16.5, 21.2, 26.6]
    for z in levels:
        slab([along(A, D, .04), along(B, C, .04), Q, P], [z, z+2.9, z+2.9, z], .9, "d3cbbb")
        if m.detail:
            slab([inner, outer, C, D], [z+4.9, z+2.9, z+2.9, z+4.9], .5, "c5bdae")
            a, b = flip(along(A, D, .05)), flip(along(B, C, .05))
            m.wire((*a, z+1.1), (*b, z+4), .09, "8c9392")
    n = 6 if m.detail else 3
    for i in range(n+1):
        for ring in ((A, D, B, C, .05), (A, D, B, C, .5)):
            p = along(along(ring[0], ring[1], ring[4]), along(ring[2], ring[3], ring[4]), .02+.96*i/n)
            m.box(*flip(p), base, .7, .7, 32.4-base, STEEL, -sx*sy*.279, top=False, bottom=False)
            if not m.detail:
                break
    for z in (7.2, 21.2):
        for t in (.25, .75):
            m.light(*flip(along(along(A, B, t), along(D, C, t), .25)), z+3.3, 9, "ffdca6")


def rounded(a, b, r, n):
    """A counterclockwise rounded rectangle with a fixed number of vertices."""
    out = []
    for q, (x, y) in enumerate(((a-r, b-r), (r-a, b-r), (r-a, r-b), (a-r, r-b))):
        out += [(x+r*cos(pi/2*(q+i/n)), y+r*sin(pi/2*(q+i/n))) for i in range(n+1)]
    return out


def bowl(m):
    navy, red = "33425e", "983b40"
    n = 5 if m.detail else 2
    tiers = [((33.5, 65.5, 8), 2.4, (55, 87, 24), 13.6, navy),
             ((53, 85, 23), 17.6, (66, 98, 32), 24.6, red)]
    m.prism(rounded(33.4, 65.4, 8, n), .1, .5, "3d6b42", cap=turf("4c8245"))
    for near, lo, far, hi, color in tiers:
        a, b = rounded(*near, n), rounded(*far, n)
        for (e, f), (g, h) in zip(edges(a), edges(b)):
            m.quad((*e, lo), (*f, lo), (*h, hi), (*g, hi), seats(color))
        m.sides(a, lo-(1.9 if lo < 5 else 2.6), a, lo, "2e3742" if lo < 5 else SHADE)
        if m.detail:
            # Stair aisles follow the rake on the straight stands.
            for axis, half, x0, x1 in ((0, 60, near[0], far[0]), (1, 24, near[1], far[1])):
                for i in range(-3, 4):
                    c = half*i/3.4
                    for s in (-1, 1):
                        pts = [(s*x0, c-.6), (s*x0, c+.6), (s*x1, c+.6), (s*x1, c-.6)]
                        zs = (lo, lo, hi, hi)
                        m.quad(*[((x, y) if axis == 0 else (y, x))+(z+.12,)
                                 for (x, y), z in zip(pts, zs)], "c9c2b4")
    # Suite faces between the lower tiers, and straight upper stands.
    ring = rounded(55, 87, 24, n)
    m.sides(ring, 13.6, ring, 17.4, glass("4b5a60"))
    for s in (-1, 1):
        for near, far, half in (((64, 27.5), (88, 45), 76), ):
            m.quad((s*near[0], -half, near[1]), (s*near[0], half, near[1]),
                   (s*far[0], half, far[1]), (s*far[0], -half, far[1]), seats(navy))
            m.quad((s*near[0], -half, 24.4), (s*near[0], half, 24.4),
                   (s*near[0], half, near[1]), (s*near[0], -half, near[1]), CONCRETE)
        m.quad((-50, s*96, 27.5), (50, s*96, 27.5), (50, s*118, 43), (-50, s*118, 43), seats(navy))
        m.quad((-50, s*96, 24.4), (50, s*96, 24.4), (50, s*96, 27.5), (-50, s*96, 27.5), CONCRETE)
        # End displays carry only an abstract light surface.
        m.box(0, s*98.5, 47, 84, 1.4, 13, "303740")
        w = m.wall((s*41, s*97.7), (-s*41, s*97.7))
        w.panel(41, 48, 80, 11, display("4f86a8"), -.0)


def field(m):
    z, white = .62, "eef1e4"
    yard = .9144
    def line(x, y, w, d, up=.05):
        m.quad(*[(*p, z+up) for p in rectangle(x, y, w, d)], white)
    for j in range(12):
        y = (j-5.5)*10*yard
        tint = "39654a" if j in (0, 11) else "5d9850" if j % 2 else "508a47"
        m.quad(*[(*p, z) for p in rectangle(0, y, 48.8, 10*yard)], turf(tint))
    for s in (-1, 1):
        line(s*25.3, 0, 1, 111.7)
        line(0, s*55.4, 49.6, 1)
        line(0, s*50*yard, 48.8, .3)
    step = 5 if m.detail else 10
    for j in range(-50+step, 50, step):
        line(0, j*yard, 48.8, .28 if m.detail else .4)
    if m.detail:
        for j in range(-48, 49, 2):
            if j % 5:
                for x in (-2.82, 2.82):
                    line(x, j*yard, .7, .14)
    for s in (-1, 1):
        y = s*54.9
        gold = "f0cf4c"
        m.beam((0, y+s*1.6, z), (0, y+s*1.6, 3), .14, gold, 4)
        m.beam((0, y+s*1.6, 3), (0, y, 3.65), .12, gold, 4)
        m.beam((-2.82, y, 3.65), (2.82, y, 3.65), .1, gold, 4)
        for x in (-2.82, 2.82):
            m.beam((x, y, 3.65), (x, y, 14.3), .08, gold, 4)


def floodlights(m):
    """Fixture rows under the inner edge of each supertruss."""
    for s in (-1, 1):
        for i in range(8):
            v = (i-3.5)*20
            m.box(s*54.2, v, 54.3, .9, 7, .7, lit("fff4d8"))
    for v in (-34, 0, 34):
        for u in (-14, 14):
            m.light(u, v, 9, 26, "fff0cc")


def build(m):
    bowl(m)
    field(m)
    floodlights(m)
    for s in (-1, 1):
        side_wall(m, s)
        side_roof(m, s)
        end_front(m, s)
        supertruss(m, s)
        fixed_roof(m, s)
        moving_roof(m, s)
        # Two slender masts on the west truss reach the highest lidar returns.
        m.beam((-64.4, s*69, 69.2), (-64.4, s*69, 85.7), .16, DARK, 4)
        for t in (-1, 1):
            corner(m, s, t)
