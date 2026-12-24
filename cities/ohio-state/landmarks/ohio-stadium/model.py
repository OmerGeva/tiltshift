"""Ohio Stadium, Columbus. Local metres, z = 0 on the sunken playing field.

Plan knots come from lidar profiles across the bowl. Openings, bays and
mullions are an original simplification of the visible facade.
"""
from math import atan2, cos, hypot, pi, radians, sin
import numpy as np
from art import along, ashlar, glass, lit, metal, rectangle, seats, turf, window

PLACE = dict(name="Ohio Stadium", at=[-83.01973326, 40.00164563], angle=-7,
             group="attraction", view=[0, 0, 14, 17.05, 53, 207], detail=115,
             anchor=[0, 0, 46], replace=[])

GRADE = 4.25                 # surrounding ground above the field
SHELL = "dad8d0"             # 2001 precast shell
OLD = ashlar("b9ae9c")      # exposed 1922 concrete
UNDER = "85827b"
DARK = glass("39434a")
SILVER, FADED, RED = seats("bcbdb9"), seats("c08d8b"), seats("ad2434")

# Half-plan. Straight sides are u(v), the curved end is r(angle) about (0, 40).
SIDE = [-77, -62, -46, -30, -14, 2, 18, 40]
SIDE_F = [30.2, 30.6, 32.4, 34.4, 35.8, 36.2, 35.8, 33.4]
SIDE_D = [62.6, 64.6, 66.7, 68.6, 70.0, 70.0, 69.6, 67.6]
SIDE_O = [97.0, 100.4, 102.5, 103.4, 104.4, 104.6, 104.2, 102.5]
BEND = [0, 12, 24, 36, 48, 60, 68, 90]
BEND_F = [33.4, 32.3, 32.8, 33.4, 34.4, 34.4, 34.8, 35.0]
BEND_D = [67.6, 66.2, 66.7, 67.9, 69.2, 70.4, 71.0, 72.8]
BEND_O = [102.5, 101.3, 101.3, 102.0, 103.2, 104.8, 105.0, 105.0]
END = 67.4                   # where the outer shell stops beside the old wall
BAYS = 38


def station(q):
    """Field edge, balcony edge and rim. q is metres along the outside."""
    if q <= 117:
        v = q-77
        f, d, o = (float(np.interp(v, SIDE, t)) for t in (SIDE_F, SIDE_D, SIDE_O))
        k = max(0., (-62-v)/15)        # the lowest rows return toward the tunnel
        return (f, v+9*k), (d, v-2*k), (o, v)
    return bend((q-117)/1.785)


def bend(t):
    c, s = cos(radians(t)), sin(radians(t))
    return tuple((r*c, 40+r*s) for r in
                 (float(np.interp(t, BEND, k)) for k in (BEND_F, BEND_D, BEND_O)))


LENGTH = 117+END*1.785


def flip(p, s):
    return (p[0]*s, *p[1:])


def strip(m, s, a, b, za, zb, tint):
    """Sloping surface between corresponding points of two plan edges."""
    for i in range(len(a)-1):
        p = [(*a[i], za[i]), (*a[i+1], za[i+1]), (*b[i+1], zb[i+1]), (*b[i], zb[i])]
        p = [flip(x, s) for x in p]
        m.quad(*(p if s < 0 else (p[1], p[0], p[3], p[2])), tint)


def face(m, s, a, b, z, h, tint):
    """Upright quad. s mirrors it across the long axis."""
    if s < 0:
        a, b = flip(b, s), flip(a, s)
    m.quad((*a, z), (*b, z), (*b, h), (*a, h), tint)


def push(a, b, d):
    n = hypot(b[0]-a[0], b[1]-a[1])
    dx, dy = (b[1]-a[1])/n*d, -(b[0]-a[0])/n*d
    return (a[0]+dx, a[1]+dy), (b[0]+dx, b[1]+dy)


def arch(m, s, a, b, t0, t1, z, h, tint, out=.12, n=5):
    """Round-headed opening on the wall from a to b, between fractions t0, t1."""
    a, b = push(a, b, out)
    p, q = along(a, b, t0), along(a, b, t1)
    r = hypot(q[0]-p[0], q[1]-p[1])/2
    spring = h-r
    face(m, s, p, q, z, spring, tint)
    n = n if m.detail else 3
    pts = [(*along(p, q, .5-.5*cos(pi*i/n)), spring+r*sin(pi*i/n)) for i in range(n+1)]
    for i in range(1, n):
        tri = [flip(pts[0], s), flip(pts[i+1], s), flip(pts[i], s)]
        m.tri(*(tri if s > 0 else tri[::-1]), tint)


def field(m):
    """Pitch set 0.9-1.1 m up, just clear of the map's coarse 32 m ground mesh."""
    white = "f4f2e6"
    ring = [station(q)[0] for q in np.linspace(0, 117, 5)]
    ring += [bend(t)[0] for t in range(15, 91, 15)]
    level = [float(np.interp(v, [-68, -55, 58, 66, 75], [1.2, .95, .93, 1.1, 1.5])) for _, v in ring]
    inner = [(x*.88, y*.88) for x, y in ring]
    m.cap(inner+[(-x, y) for x, y in inner[-2::-1]], .9, "b4b4ae")
    for s in (-1, 1):
        strip(m, s, inner, ring, [.9]*len(ring), level, "b4b4ae")
    x, y = inner[0]
    m.quad((-30.2, -68, 1.2), (30.2, -68, 1.2), (x, y, .9), (-x, y, .9), "b4b4ae")
    half = [(29, -60), (29, 46), (26.8, 57.8), (18, 62)]
    m.cap(half+[(-x, y) for x, y in half[::-1]], 1.02, turf("4c7f3d"))
    for j in range(10):
        m.cap(rectangle(0, (j-4.5)*9.144, 48.77, 9.144), 1.1, turf("558a43" if j % 2 else "4c7f3d"))
    for e in (-1, 1):
        m.cap(rectangle(0, e*50.29, 48.77, 9.144), 1.1, turf("b32a35"))
        m.cap(rectangle(e*25.3, 0, 1.83, 113.4), 1.17, white)
        m.cap(rectangle(0, e*55.8, 48.77, 1.83), 1.17, white)
        y = e*54.86
        m.wire((0, y+e*2, 1.1), (0, y+e*2, 3.7), .16, "efcf4a")
        m.wire((0, y+e*2, 3.7), (0, y, 4.1), .16, "efcf4a")
        m.wire((-2.82, y, 4.1), (2.82, y, 4.1), .13, "efcf4a")
        for x in (-2.82, 2.82):
            m.wire((x, y, 4.1), (x, y, 14.1), .11, "efcf4a")
    for j in range(-10, 11):
        m.cap(rectangle(0, j*4.572, 48.77, .22), 1.17, white)


def seating(m, s, line, old=False):
    """Two raked decks along a run of stations, coloured in broad row bands."""
    F, D, O, rim = line
    n = len(F)

    def deck(inner, outer, z0, z1, rows, colour):
        steps = rows if m.detail else 3
        for i in range(steps):
            t, u = i/steps, (i+1)/steps
            a = [along(p, q, t) for p, q in zip(inner, outer)]
            b = [along(p, q, u) for p, q in zip(inner, outer)]
            low = [z0+t*(k-z0) for k in z1]
            top = [z0+u*(k-z0) for k in z1]
            if m.detail:                       # riser, then a nearly level tread
                strip(m, s, a, a, low, [x+.45*(y-x) for x, y in zip(low, top)], "aeaea9")
                low = [x+.45*(y-x) for x, y in zip(low, top)]
            strip(m, s, a, b, low, top, colour((t+u)/2))

    back = [along(p, q, .16) for p, q in zip(D, O)]
    strip(m, s, F, F, [.6]*n, [1.7]*n, SHELL)
    deck(F, D, 1.7, [13.9]*n, 7, lambda t: SILVER if t < .3 or .52 < t < .74 else FADED)
    strip(m, s, D, back, [13.9]*n, [16.2]*n, UNDER)
    strip(m, s, back, back, [16.2]*n, [24.6]*n, "5b5a56")
    deck(D, O, 22.8, rim, 5 if old else 8, lambda t: FADED if .12 < t < .5 else SILVER)
    strip(m, s, D, D, [20.7]*n, [22.8]*n, SHELL)
    strip(m, s, O, D, [z-2.2 for z in rim], [20.7]*n, UNDER)
    if m.detail and not old:
        for i in range(1, n-1):                # radial aisles
            for a, b, z, h, up in ((F, D, 1.7, 13.9, .88), (D, O, 22.8, rim[i], 1.4)):
                p, q = a[i], b[i]
                w = hypot(q[0]-p[0], q[1]-p[1])
                x, y = -(q[1]-p[1])/w*.5, (q[0]-p[0])/w*.5
                pts = [(p[0]-x, p[1]-y, z+up), (p[0]+x, p[1]+y, z+up),
                       (q[0]+x, q[1]+y, h+.5), (q[0]-x, q[1]-y, h+.5)]
                m.quad(*[flip(k, s) for k in pts], "d6d3c8")


def shell(m, s, rim):
    """Tall arcade, plain band, open gallery and rim of the outer ring."""
    for i in range(BAYS):
        a, b = rim[i], rim[i+1]
        face(m, s, a, b, 2.5, 34, SHELL)
        face(m, s, a, b, 41.6, 45.9, SHELL)
        blank = i % 5 > 2
        if blank:
            arch(m, s, a, b, .27, .73, 4.6, 19.6, "c5c2b8")
            if m.detail:
                for z in (8, 11.7, 15.4):
                    face(m, s, *(along(*push(a, b, .2), t) for t in (.43, .57)), z, z+1.5, DARK)
        else:
            arch(m, s, a, b, .24, .76, 4.6, 19.6, DARK)
            if (i*7+(3 if s > 0 else 0)) % 11 < 4:
                z = (8.9, 12.6)[i % 2]
                face(m, s, *(along(*push(a, b, .22), t) for t in (.3, .7)), z, z+1.9, window("7d6a4c"))
            if m.detail:
                for z in (7.7, 11.4, 15.1):
                    face(m, s, *(along(*push(a, b, .26), t) for t in (.24, .76)), z, z+.75, SHELL)
        if m.detail:
            face(m, s, *push(a, b, .1), 22.6, 23.1, "8f8d86")
        if i % 2 == 0:                          # gallery columns under the rim
            c = push(a, b, -.7)[0]
            m.box(c[0]*s, c[1], 34, 1.1, 1.1, 7.7, SHELL, atan2(b[1]-a[1], (b[0]-a[0])*s), False, False)
    ring = [station(LENGTH*i/BAYS) for i in range(0, BAYS+1, 2)]
    inside = [along(o, d, .5) for _, d, o in ring]
    strip(m, s, inside, [o for _, _, o in ring], [34]*len(ring), [34]*len(ring), "a19e95")


def windowed(m, s, a, b, base, belt=21.2):
    """One face of an original tower: niche, belt and columned opening."""
    n = hypot(b[0]-a[0], b[1]-a[1])
    def span(w, out):
        return [along(*push(a, b, out), .5+k*w/2/n) for k in (-1, 1)]
    arch(m, s, a, b, .5-2/n, .5+2/n, base, 18.4, "a89d8b")
    face(m, s, *span(n-.6, .13), belt, belt+.55, "96574b")
    face(m, s, *span(5, .14), 23.6, 31, "40403f")
    if m.detail:
        for z in (8.6, 11.8, 15):
            face(m, s, *span(1.9, .2), z, z+1.5, DARK)
        for x in (-1.05, 1.05):
            p = along(*push(a, b, .3), .5+x/n)
            m.column(p[0]*s, p[1], 23.6, .3, 7.4, OLD, 6, cap=False)
        face(m, s, *span(6, .3), 31, 31.8, "cabfad")


def tower(m, s, x, y, w, d, faces):
    m.box(x*s, y, 2.5, w, d, 34, OLD, bottom=False)
    for k, (z, h) in enumerate(((36.5, .6), (37.1, .6), (37.7, .6))):
        m.box(x*s, y, z, w*(.72-.17*k), d*(.72-.17*k), h, "cfc7b8", bottom=False)
    r = rectangle(x, y, w, d)
    for f in faces:
        windowed(m, s, r[f], r[(f+1) % 4], 6.8)
    m.wire((x*s, y, 38.3), (x*s, y, 50), .1, "d8dad8")


def rotunda(m):
    """Half-dome set into the closed end, facing the north plaza."""
    y, z0, r, top = 137., 22.6, 10.4, 37.1
    n = 16 if m.detail else 8
    tan = "b0a694"
    for s in (-1, 1):
        face(m, 1, (14.2*s if s > 0 else -r, y), (r if s > 0 else -14.2, y), 2.5, z0, OLD)
    pts = [(r*cos(pi*i/n), z0+r*sin(pi*i/n)) for i in range(n+1)]
    crest = [(14.2*cos(pi*i/n), top+1.1*max(0, sin(pi*i/n)-.7)/.3) for i in range(n+1)]
    for (a, za), (b, zb), (c, zc), (d, zd) in zip(pts, pts[1:], crest, crest[1:]):
        m.quad((a, y, za), (c, y, zc if abs(c) < 14.19 else z0),
               (d, y, zd if abs(d) < 14.19 else z0), (b, y, zb), OLD)
        m.quad((c, y, zc), (c, y-1.4, zc), (d, y-1.4, zd), (d, y, zd), "cabfad")
    for e in (-1, 1):                          # corners outside the radial fan
        c, z = crest[1 if e > 0 else -2]
        m.tri((e*14.2, y, z0), (e*14.2, y, top), (c, y, z), OLD)

    def niche(a, z):
        return r*cos(a), y-r*sin(a), z

    def dome(a, e, k=1.):
        return r*k*cos(a)*cos(e), y-r*k*sin(a)*cos(e), z0+r*k*sin(e)
    rows = 5 if m.detail else 3
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        m.quad(niche(b, 2.5), niche(a, 2.5), niche(a, z0), niche(b, z0), tan)
        for j in range(rows):
            c, d = pi/2*j/rows, pi/2*(j+1)/rows
            m.quad(dome(b, c), dome(a, c), dome(a, d), dome(b, d), "c4b9a5")
            if m.detail and j < 4:
                u, v, p, q = a+.035, b-.035, c+.05, d-.05
                m.quad(dome(v, p, .985), dome(u, p, .985), dome(u, q, .985), dome(v, q, .985), "a29a8d")
    for c in (pi*.22, pi/2, pi*.78):           # three public doors
        w = .17
        lo = [(r-.35)*k for k in (cos(c-w), sin(c-w), cos(c+w), sin(c+w))]
        a, b = (lo[2], y-lo[3]), (lo[0], y-lo[1])
        arch(m, 1, b, a, 0, 1, 6.7, 17.2, "3a3b3b", out=0)
    m.light(0, 134, 12, 13, "ffd9a0")


def north(m, s):
    """Exposed old wall and tower between the modern shell and rotunda."""
    a, b = (38.9, 127), (26, 127)
    face(m, s, a, b, 2.5, 36.6, OLD)
    for t in (.28, .72):
        arch(m, s, a, b, t-.13, t+.13, 5.4, 19.8, "464643")
    tower(m, s, 20.1, 130.6, 11.8, 14, (1, 2))
    # glazed stair at the cut end of the shell
    o = bend(END)[2]
    face(m, s, o, a, 2.5, 34, SHELL)
    p, q = push(o, a, .3)
    p, q = along(p, q, .16), along(p, q, .86)
    face(m, s, p, q, 5, 33, glass("73878a"))
    if m.detail:
        for z in range(8, 33, 4):
            face(m, s, *push(p, q, .15), z, z+.35, "c8ccca")
        for t in (0, .5):
            face(m, s, *(along(*push(p, q, .16), k) for k in (t, t+.05)), 5, 33, "c8ccca")
    # sloped cheek of the upper deck above that stair
    pts = [(*a, 34.4), (*o, 43.4), (*o, 45.9), (*a, 36.9)]
    m.quad(*[flip(k, s) for k in pts], SHELL)


def south(m):
    """Freestanding south stand with folded wings and video screen."""
    rows = 9 if m.detail else 4
    def height(c):
        return float(np.interp(-c, [68, 98, 134], [1.7, 12.8, 31.7]))
    def ends(c):
        """Outer end of the wing row that leaves the fold at depth c."""
        front = (-79+.385*34-c+7.5)/(.25+.385)       # row meets the angled front
        side = (60-(89+c-7.5)*.29)/(1+.29*.25)       # row meets the side wall
        return max(30., min(front, side))
    for i in range(rows):
        a, b = -68-66*i/rows, -68-66*(i+1)/rows
        za, zb = height(a), height(b)
        lift = za+.45*(zb-za) if m.detail else za
        tint = SILVER
        if m.detail:
            m.quad((30, a, za), (-30, a, za), (-30, a, lift), (30, a, lift), "aeaea9")
        m.quad((30, a, lift), (-30, a, lift), (-30, b, zb), (30, b, zb), tint)
        ua, ub = ends(a), ends(b)
        if ub > 30.5:
            for s in (-1, 1):
                p, q = (30, a), (ua, a+.25*(ua-30))
                c, d = (ub, b+.25*(ub-30)), (30, b)
                strip(m, s, [p, q], [d, c], [lift]*2, [zb]*2, tint)
                if m.detail and ua > 30.5:
                    strip(m, s, [p, q], [p, q], [za]*2, [lift]*2, "aeaea9")
    # aisles and one cross-aisle
    for u in (-24, -12, 0, 12, 24) if m.detail else ():
        for a, b in ((-70, -98), (-98, -133.6)):
            za, zb = height(a)+1.55, height(b)+1.5
            m.quad((u+.5, a, za), (u-.5, a, za), (u-.5, b, zb), (u+.5, b, zb), "d6d3c8")
    # front wall with the central tunnel, side walls, and open back frame
    face(m, 1, (30, -68), (-30, -68), .1, 1.7, SHELL)
    for s in (-1, 1):
        a, b = (30, -79.8), (60, -89)
        strip(m, s, [a, b], [(30.2, -68), (62.6, -79)], [1.7, 4], [1.4, 4], "aaa89f")
        zb = height(-96.5)
        strip(m, s, [(30, -68), a], [(30, -68), a], [0, 0], [1.7, height(-79.8)], SHELL)
        strip(m, s, [a, b], [a, b], [.5, 2.5], [height(-79.8), zb], SHELL)
        c = (70.6, -124.2)
        mid = along(b, c, .42)
        zm = zb+.42*(31.7-zb)
        strip(m, s, [b, mid, c], [b, mid, c], [2.5]*3, [zb, 14.5, 17], SHELL)
        strip(m, s, [b, mid, c], [b, mid, c], [zb-2, zm-2.4, 29.2], [zb+.6, zm+.6, 32.3], SHELL)
        inset = [push(b, c, 1.5)[0], along(*push(b, c, 1.5), .42), push(b, c, 1.5)[1]]
        strip(m, s, inset, inset, [2.5]*3, [zb, zm, 31], "66655f")
        k = [push(p, q, -.15)[0] for p, q in ((along(b, c, t), c) for t in (.52, .9))]
        face(m, s, k[1], k[0], 6, 15.8, DARK)
    back = [(-70.6, -124.2), (-30, -134.4), (30, -134.4), (70.6, -124.2)]
    for a, b in zip(back, back[1:]):
        n = round(hypot(b[0]-a[0], b[1]-a[1])/7)
        face(m, 1, a, b, 2.5, 17.4, SHELL)
        face(m, 1, a, b, 29.2, 32.3, SHELL)
        face(m, 1, *push(a, b, -7), 17.4, 27.5, "66655f")
        c, d = push(a, b, -7)
        m.quad((*a, 17.4), (*b, 17.4), (*d, 17.4), (*c, 17.4), "a19e95")
        for i in range(n):
            t = (i+.5)/n
            p, q = push(a, b, .14)
            x = [along(p, q, t+k*.42/n) for k in (-1, 1)]
            face(m, 1, *x, 6.2, 15.6, DARK)
            if i % 4 == 1:
                g = [along(*push(a, b, .22), t+k*.17/n) for k in (-1, 1)]
                face(m, 1, *g, 9.6, 11.6, window("7d6a4c"))
            if m.detail:
                for z in (9, 12.2):
                    face(m, 1, *[along(*push(a, b, .28), t+k*.42/n) for k in (-1, 1)], z, z+.4, SHELL)
            c = along(*push(a, b, -.6), i/n)
            m.box(*c, 17.4, .8, .8, 11.8, SHELL, atan2(b[1]-a[1], b[0]-a[0]), False, False)
        if abs(a[1]-b[1]) > 1:                 # low boards on the two wings
            p, q = push(a, b, -.4)
            face(m, 1, p, q, 32.3, 36.7, "34383c")
            face(m, 1, *push(q, p, .5), 32.3, 36.7, "34383c")
    # video board, unlettered
    m.box(0, -138.5, 3, 16, 8, 35, SHELL, bottom=False)
    m.box(0, -135.4, 34.6, 40.4, 2.4, 14.8, "2e3236")
    m.quad((18.9, -134.1, 35.5), (-18.9, -134.1, 35.5), (-18.9, -134.1, 48.4), (18.9, -134.1, 48.4), glass("20272d"))
    for s in (-1, 1):
        m.box(s*23, -135.6, 30, 4.6, 3, 19.8, SHELL)
    m.box(0, -135.4, 49.4, 27, 2, 3.2, SHELL)
    m.box(0, -135.4, 52.6, 7, 1.6, 4.6, SHELL)


def pressbox(m):
    """Long west box. Its curved front follows the balcony, not a straight bar."""
    qs = np.linspace(12, 159, 22 if m.detail else 9)
    front, rear = [], []
    for q in qs:
        _, d, o = station(float(q))
        w = hypot(o[0]-d[0], o[1]-d[1])
        front.append(along(d, o, 12/w))
        rear.append(along(d, o, 1-1.2/w))
    n = len(qs)
    def lvl(z):
        return [z]*n
    white, roof = metal("ccd1d1"), "cfd1ce"
    strip(m, -1, rear, front, lvl(42), lvl(42), UNDER)
    strip(m, -1, rear, rear, lvl(42), lvl(53.7), white)
    lip = [along(p, q, -.07) for p, q in zip(front, rear)]
    ridge = [along(p, q, .22) for p, q in zip(front, rear)]
    strip(m, -1, lip, ridge, lvl(57.2), lvl(55.7), roof)
    strip(m, -1, ridge, rear, lvl(55.7), lvl(53.7), roof)
    strip(m, -1, lip, front, lvl(56.9), lvl(56.2), UNDER)
    # front glazing: a suite row, a broad belt and two press levels
    for z, h, tint in ((42, 43.2, white), (43.2, 46, DARK), (46, 47.4, white),
                       (47.4, 55.6, glass("66808a")), (55.6, 57, white)):
        strip(m, -1, front, front, lvl(z), lvl(h), tint)
    for i in range(n-1):
        a, b = front[i], front[i+1]
        a, b = ((a[0]-.12, a[1]), (b[0]-.12, b[1]))
        if m.detail:
            for k in range(3):
                c, d = along(a, b, k/3), along(a, b, k/3+.04)
                strip(m, -1, [c, d], [c, d], [43.2]*2, [55.6]*2, white)
            strip(m, -1, [a, b], [a, b], [51.3]*2, [51.7]*2, white)
        # rear strip windows in unequal pairs
        c, d = rear[i], rear[i+1]
        e = [along(*push(c, d, .15), t) for t in (.14, .86)]
        face(m, -1, *e, 47.6, 50.2, DARK)
    # the same few occupied rooms in both levels of detail
    for j, t in enumerate((.06, .13, .29, .37, .52, .66, .71, .87, .94)):
        q = 12+147*t
        p = []
        for k in (q, q+2.6):
            _, d, o = station(k)
            p.append(along(d, o, 11.6/hypot(o[0]-d[0], o[1]-d[1])))
        z = (43.5, 48.2, 52.2)[j % 3]
        strip(m, -1, p, p, [z]*2, [z+2.2]*2, window("8a7657"))
    for i in (0, -1):                         # glazed ends
        a, b = front[i], rear[i]
        k = 1 if i else -1
        pts = [(-a[0], a[1], 42), (-b[0], b[1], 42), (-b[0], b[1], 53.7), (-a[0], a[1], 57)]
        m.quad(*pts, white)
        p, q = along(a, b, .08), along(a, b, .8)
        y = .2*k
        m.quad((-p[0], p[1]+y, 47.6), (-q[0], q[1]+y, 47.6), (-q[0], q[1]+y, 53), (-p[0], p[1]+y, 55), glass("66808a"))
    for t in range(1, 16, 2):                 # legs on the deck
        q = 12+147*t/16
        _, d, o = station(q)
        x, y = along(d, o, 14/hypot(o[0]-d[0], o[1]-d[1]))
        m.box(-x, y, 32, .7, .7, 10, white, top=False, bottom=False)
    for t in range(1, 28, 2):                 # luminaires along the front roof edge
        _, d, o = station(12+147*t/28)
        x, y = along(d, o, 11.2/hypot(o[0]-d[0], o[1]-d[1]))
        m.box(-x, y, 57.2, 1, 2.2, .55, lit("fff4d8"), bottom=False)
    for t in (.1, .37, .63, .9):
        f = station(12+147*t)[0]
        m.light(-f[0]+10, f[1], 6, 34, "fff1d2")


def lights(m):
    """Two long lamp trusses on the east rim, north and south of midfield."""
    for lo, hi in ((9, 49), (139, 179)):
        pts = []
        for q in np.linspace(lo, hi, 6):
            _, d, o = station(float(q))
            pts.append(along(d, o, .965))
        for x, y in pts:
            m.box(x, y, 43.5, .55, .55, 11.8, metal("c9ccca"), top=False, bottom=False)
        for a, b in zip(pts, pts[1:]):
            for z in (53.1, 55.2):
                m.beam((*a, z), (*b, z), .24, metal("c9ccca"), 4)
            for k in (.25, .75):
                x, y = along(a, b, k)
                ang = atan2(b[1]-a[1], b[0]-a[0])
                m.box(x, y, 53.5, 2.5, .8, 1.3, lit("fff4d8"), ang)
        f = station((lo+hi)/2)[0]
        m.light(f[0]*.75, f[1]*.85, 6, 36, "fff1d2")


def build(m):
    field(m)
    step = 2 if m.detail else 4
    rim = [station(LENGTH*i/BAYS)[2] for i in range(BAYS+1)]
    cuts = list(range(0, BAYS, step))+[BAYS]
    side = [station(LENGTH*i/BAYS) for i in cuts]
    tail = [((26, 127), 73.4), ((20, 131), 77.6), ((14, 135.6), 81.7), ((0, 135.6), 90)]
    for s in (-1, 1):
        F, D, O = (list(t) for t in zip(*side))
        seating(m, s, (F, D, O, [45.6]*len(F)))
        # The older closed end stops lower than the enlarged side decks.
        a = bend(END)
        F, D, O = [a[0]], [a[1]], [(38.9, 127)]
        for p, t in tail:
            q = bend(t)
            F.append(q[0]); D.append(q[1]); O.append(p)
        rise = [22.8+.665*hypot(o[0]-d[0], o[1]-d[1]) for o, d in zip(O, D)]
        seating(m, s, (F, D, O, rise), True)
        shell(m, s, rim)
        north(m, s)
        # south cut of the bowl: lower cheek, deck cheek and flanking old tower
        f, d, o = station(0)
        strip(m, s, [f, d], [f, d], [0, 2.5], [2.3, 14.2], SHELL)
        strip(m, s, [d, o], [d, o], [20.7, 43.2], [23.4, 46], SHELL)
        g = (84, -78)
        strip(m, s, [g, o], [g, o], [2.5]*2, [35.6, 43.8], SHELL)
        face(m, s, *(along(*push(g, o, .2), t) for t in (.12, .88)), 5, 32, glass("73878a"))
        if m.detail:
            for z in range(8, 32, 4):
                face(m, s, *(along(*push(g, o, .32), t) for t in (.12, .88)), z, z+.35, "c8ccca")
        tower(m, s, 73.4, -85.4, 21.4, 13.2, (0, 1, 3))
    # five premium blocks on the west lower bowl
    for k in range(5):
        q0, q1 = 58+k*7.6, 64.8+k*7.6
        p = [along(*station(q)[:2], .42) for q in (q0, q1)]
        r = [along(*station(q)[:2], .97) for q in (q0, q1)]
        strip(m, -1, p, r, [7.75]*2, [14.5]*2, RED)
    rotunda(m)
    south(m)
    pressbox(m)
    lights(m)
