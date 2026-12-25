"""St. Michael's Cathedral Basilica, 65 Bond Street, Toronto.

+X runs along the nave to Church Street and -Y faces Shuter Street. Plan
positions follow the City massing record. Storey heights are estimates.
"""
from math import cos, pi, sin, tau
from art import (ashlar, brick, glass, metal,
                 rectangle, shingle, standing_seam, warm)

W, E, S = -26.87, 26.8, 13.15     # nave ends and half width
EAVE, RIDGE = 14.0, 26.0
TX, HT = -25.1, 3.7               # tower centre and half width
CX, CW, CY = .52, 3.68, 16.7      # side chapels
CR = 19.6                         # chapel ridge

PLACE = dict(
    name="St. Michael’s Cathedral Basilica", at=[-79.377107354, 43.654989914], angle=16.56,
    group="attraction", view=[-3, 0, 25, 18.2, 57, 34], detail=78, anchor=[TX, 0, 79.2],
    replace=[[(-29.1, -4.2), (-26.9, -4.2), (-26.9, -13.2), (-3.2, -13.2), (-3.2, -16.7), (4.2, -16.7),
              (4.2, -13.2), (26.8, -13.2), (26.8, -6.8), (36.2, -6.8), (36.2, 6.8), (34.7, 6.8),
              (34.7, 11), (32.7, 11), (32.7, 14), (26.8, 14), (26.8, 13.2), (4.2, 13.2), (4.2, 16.7),
              (-3.2, 16.7), (-3.2, 13.2), (-26.9, 13.2), (-26.9, 4.2), (-29.1, 4.2)]],
    lot=dict(ground=[(-30.7, -18.8), (37.2, -18.8), (37.2, 14.8), (18, 14.8), (18, 17.7), (-30.7, 17.7)],
             surface="plaza"))

WALL = brick("d6bc8b")
OLD = brick("a08a68")
STONE = ashlar("e6d8b8")
TRIM = "dccba6"
SLATE = shingle("69717a")
PALE = "a5b4ad"
COPPER = standing_seam("86ab99")
IRON = metal("484a51")
SPIRE = standing_seam("4d5159")
DARK = glass("3a4650")
LIT = warm("6d6a5c")
LOUVRE = "4c4a46"
RED = "a3262b"


def roof(y):
    return RIDGE-(RIDGE-EAVE)/S*abs(y)


def pointed(r, rise, n):
    """Two-centred arch as (offset, height), left springing to right."""
    big = (r*r+rise*rise)/(2*r)
    left = []
    for i in range(n+1):
        h = rise*sin(pi*i/(2*n))
        left.append((big-r-(big*big-h*h)**.5, h))
    left[-1] = (0, rise)
    return left+[(-x, h) for x, h in left[-2::-1]]


def lancet(w, s, z, width, h, fill, out=.06, band=.2, lights=1, n=3, trim=TRIM):
    m, r = w.model, width/2
    rise = min(1.5*r, h*.5)
    base = z+h-rise
    w.panel(s, z, width, h-rise, fill, out)
    if not m.detail:
        m.tri(w.pt(s-r, base, out), w.pt(s+r, base, out), w.pt(s, z+h, out), fill)
        return
    arc = pointed(r, rise, n)
    for a, b in zip(arc, arc[1:]):
        if a[1]+b[1] > 0:
            m.tri(w.pt(s, base, out), w.pt(s+b[0], base+b[1], out), w.pt(s+a[0], base+a[1], out), fill)
    k = 1+band/r
    inner = [(-r, z-base)]+arc+[(r, z-base)]
    outer = [(-r-band, z-base)]+[(x*k, y*k) for x, y in arc]+[(r+band, z-base)]
    f = out+.14
    for a, b, c, d in zip(inner, inner[1:], outer, outer[1:]):
        m.quad(w.pt(s+c[0], base+c[1], f), w.pt(s+a[0], base+a[1], f),
               w.pt(s+b[0], base+b[1], f), w.pt(s+d[0], base+d[1], f), trim)
        m.quad(w.pt(s+c[0], base+c[1], 0), w.pt(s+c[0], base+c[1], f),
               w.pt(s+d[0], base+d[1], f), w.pt(s+d[0], base+d[1], 0), trim)
    if lights > 1:
        for i in range(1, lights):
            w.panel(s-r+width*i/lights, z, .12, h-rise*.95, trim, out+.07)
        wheel(w, s, base+rise*.42, r*.42, 0, out+.08)
        for q in (-1, 1):
            m.wire(w.pt(s+q*r*.92, base, out+.08), w.pt(s+q*r*.2, base+rise*.1, out+.08), .05, trim)


def wheel(w, s, z, r, spokes, out, fill=None):
    m, n = w.model, 20 if r > 1 else 8
    if not m.detail:
        n = 8
    at = lambda a, k: w.pt(s+r*k*cos(a), z+r*k*sin(a), out)
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        if fill:
            m.tri(w.pt(s, z, out), at(a, 1), at(b, 1), fill)
        if m.detail:
            m.quad(at(a, 1), at(a, 1.2), at(b, 1.2), at(b, 1), TRIM)
    if m.detail and spokes:
        o = out+.05
        for i in range(spokes):
            a = tau*i/spokes
            m.wire(w.pt(s+.25*r*cos(a), z+.25*r*sin(a), o), w.pt(s+r*cos(a), z+r*sin(a), o), .05, TRIM)
            b = a+pi/spokes
            for q in (a, a+tau/spokes):
                m.wire(w.pt(s+.7*r*cos(q), z+.7*r*sin(q), o), w.pt(s+.93*r*cos(b), z+.93*r*sin(b), o), .045, TRIM)


def ledge(w, s, z, width, depth, h, tint, out=0, top=None):
    w.model.box(*w.xy(s, out), z, width, depth, h, tint, w.angle, top, bottom=w.model.detail and z > 2)


def finial(m, x, y, z, s, tint):
    """A plain foliate cross."""
    m.box(x, y, z, .16*s, .16*s, s, tint, bottom=False)
    if m.detail:
        m.box(x, y, z+.5*s, .66*s, .2*s, .24*s, tint)
        m.box(x, y, z+.5*s, .2*s, .66*s, .24*s, tint)


def pinnacle(m, x, y, z, r, shaft, cone, tint=WALL, cap=STONE, top=STONE):
    n = 8 if m.detail and r > .5 else 4
    p = pi/n
    if shaft:
        m.column(x, y, z, r, shaft, tint, n, cap=False, phase=p)
    if m.detail:
        m.column(x, y, z+shaft-.12, r*1.22, .24, TRIM, n, phase=p)
    m.column(x, y, z+shaft, r*1.02, cone, cap, n, .05, cap=False, phase=p)
    if m.detail:
        finial(m, x, y, z+shaft+cone-.25, r*1.35, top)


def gablet(w, s, z, width, h, tint, depth, out=0, trim=TRIM):
    m, f = w.model, out+depth
    a, b, c = (s-width/2, z), (s+width/2, z), (s, z+h)
    m.tri(w.pt(*a, f), w.pt(*b, f), w.pt(*c, f), tint)
    m.quad(w.pt(*a, out), w.pt(*a, f), w.pt(*c, f), w.pt(*c, out), trim)
    m.quad(w.pt(*b, f), w.pt(*b, out), w.pt(*c, out), w.pt(*c, f), trim)


def coped(w, pts, z0, thick, tint, lift=.32):
    """Convex parapet wall. `pts` is its top line from left to right."""
    m = w.model
    s0, s1 = pts[0][0], pts[-1][0]
    ring = [(s0, z0), (s1, z0)]+pts[::-1]
    for o, turn in ((0, 1), (-thick, -1)):
        for i in range(1, len(ring)-1):
            t = [w.pt(*ring[0], o), w.pt(*ring[i], o), w.pt(*ring[i+1], o)]
            m.tri(*t[::turn], tint)
    m.quad(w.pt(s0, z0, -thick), w.pt(s0, z0), w.pt(*pts[0]), w.pt(*pts[0], -thick), tint)
    m.quad(w.pt(s1, z0), w.pt(s1, z0, -thick), w.pt(*pts[-1], -thick), w.pt(*pts[-1]), tint)
    f, b = .14, -thick-.1
    for p, q in zip(pts, pts[1:]):
        u, v = (p[0], p[1]+lift), (q[0], q[1]+lift)
        m.quad(w.pt(*u, f), w.pt(*v, f), w.pt(*v, b), w.pt(*u, b), TRIM)
        m.quad(w.pt(*p, f), w.pt(*q, f), w.pt(*v, f), w.pt(*u, f), TRIM)
        m.quad(w.pt(*q, b), w.pt(*p, b), w.pt(*u, b), w.pt(*v, b), TRIM)


def nave(m):
    m.box(0, 0, -.6, 2*E, 2*S, EAVE+.6, WALL, top=False, bottom=False)
    slope = (RIDGE-EAVE)/S
    for q in (-1, 1):
        def on(x, y, lift=0):
            return (x, q*y, roof(y)+lift)

        def patch(ps, tint, lift=.06):
            ps = [on(*p, lift) for p in ps]
            m.quad(*(ps if q < 0 else ps[::-1]), tint)
        patch([(W+.5, S+.35), (E-.5, S+.35), (E-.5, 0), (W+.5, 0)], SLATE, 0)
        # Patterned courses: copper eaves, two pale bands, crosses between them.
        patch([(W+.6, S+.33), (E-.6, S+.33), (E-.6, S-.45), (W+.6, S-.45)], COPPER)
        for y in (5.15, 8.2):
            patch([(W+.6, y+.17), (E-.6, y+.17), (E-.6, y-.17), (W+.6, y-.17)], PALE)
        if m.detail:
            for i in range(15):
                x = -21+i*3.35
                k = .72 if i % 2 else .42
                if x < -20.5:
                    continue
                patch([(x-k, 2.85+k/4), (x+k, 2.85+k/4), (x+k, 2.85-k/4), (x-k, 2.85-k/4)], PALE)
                patch([(x-k/4, 2.85+k), (x+k/4, 2.85+k), (x+k/4, 2.85-k), (x-k/4, 2.85-k)], PALE, .08)
        f = m.wall((q*-E, q*S), (q*E, q*S)) if q < 0 else m.wall((E, S), (-E, S))
        if q < 0:
            f = m.wall((-E, -S), (E, -S))
        at = lambda x: E-q*x
        for i, x in enumerate((-24.67, -18.58, -12.49, -6.6, 6.38, 12.47, 18.56, 24.45)):
            x += .35 if i == 0 else -.35 if i == 7 else 0
            lancet(f, at(x), 2.5, 2.4, 9, LIT if (i*3+(q > 0)*2) % 8 in (1, 4) else DARK, band=.26, lights=3, n=4)
        # Bracketed brick course under the gutter.
        for a, b in ((-E, CX-CW), (CX+CW, E)):
            ledge(f, at((a+b)/2), EAVE-.5, b-a, .5, .42, TRIM, .1)
            ledge(f, at((a+b)/2), -.6, b-a, .5, 2.1, WALL, .1, top=TRIM)
            if m.detail:
                n = round((b-a)/1.02)
                for j in range(n):
                    f.panel(at(a+(j+.5)*(b-a)/n), EAVE-1.45, .5, .8, "9b8562", .05)
        for x in (-21.6, -15.5, -9.5, 9.42, 15.5, 21.5):
            ledge(f, at(x), -.6, .95, 1.5, 8.9, WALL, .55, top=COPPER)
            ledge(f, at(x), 8.3, .85, .8, 6.6, WALL, .25, top=TRIM)
            pinnacle(m, x, q*(S+.2), 14.9, .5, 1.5, 3.4)
            if q < 0:
                m.light(x, -S-1.5, 3.2, 6.4, "ff9d3e")
        dormers(m, q, slope)
    m.box(0, 0, RIDGE-.05, 2*E-1, .3, .2, COPPER, bottom=False)


def dormers(m, q, slope):
    """Steep glazed gables. Their points die into the slope at the upper band."""
    for i in range(9):
        x = -23.9+i*6.09
        y0, y1, h = 9.4, 5.0, 1.6
        z0, z2 = roof(y0), roof(y1)
        zc = z0+.75
        yc = y0-.75/slope
        p = lambda u, y, z: (x+u, q*y, z)

        def tri(a, b, c, tint):
            m.tri(*((a, b, c) if q < 0 else (c, b, a)), tint)
        a, b, c = p(-h, y0, zc), p(h, y0, zc), p(0, y0, z2)
        back = p(0, y1, z2)
        a0, b0 = p(-h, y0, z0-.15), p(h, y0, z0-.15)
        tri(a0, b0, b, STONE)
        tri(a0, b, a, STONE)
        tri(a, b, c, STONE)
        tri(p(-h, yc, zc), a, c, SLATE)
        tri(p(-h, yc, zc), c, back, SLATE)
        tri(b, p(h, yc, zc), back, SLATE)
        tri(b, back, c, SLATE)
        tri(a0, a, p(-h, yc, zc), PALE)
        tri(b, b0, p(h, yc, zc), PALE)
        # Glazing follows the gable. A few are occupied at night.
        g = LIT if (i*5+(q > 0)*3) % 9 in (2, 6) else DARK
        o = y0+.05
        lo, mid, hi = z0+.3, z0+1.35, z0+2.95
        tri(p(-1, o, lo), p(1, o, lo), p(1, o, mid), g)
        tri(p(-1, o, lo), p(1, o, mid), p(-1, o, mid), g)
        tri(p(-1, o, mid), p(1, o, mid), p(0, o, hi), g)
        if m.detail:
            o += .05
            for u in (-.34, .34):
                m.wire(p(u, o, lo), p(u, o, mid+.2), .055, STONE)
            m.wire(p(-1, o, mid), p(0, o, mid+.75), .055, STONE)
            m.wire(p(1, o, mid), p(0, o, mid+.75), .055, STONE)
            m.wire(a, c, .1, STONE)
            m.wire(b, c, .1, STONE)
            finial(m, x, q*y0, z2-.1, .8, STONE)
        for u in (-1.62, 1.62):
            m.column(x+u, q*(y0+.05), z0-.1, .17, 2.5, STONE, 4, cap=False, phase=pi/4)
            m.column(x+u, q*(y0+.05), z0+2.4, .2, 1.4, STONE, 4, .02, cap=False, phase=pi/4)


def chapels(m):
    """Matching gabled projections at the middle bay of both long sides."""
    for q in (-1, 1):
        a, b = (CX+q*CW, q*CY), (CX-q*CW, q*CY)
        f = m.wall(a, b)
        s = CW
        ym = q*(CY+S-1)/2
        m.box(CX, ym, -.6, 2*CW, CY-S+1, EAVE+.6, WALL, top=False, bottom=False)
        coped(f, [(0, EAVE+.3), (s, CR+.6), (2*s, EAVE+.3)], EAVE, .6, WALL)
        yb = (RIDGE-CR)*S/(RIDGE-EAVE)
        for u in (-1, 1):
            r = [(CX+u*(CW+.2), q*(CY-.5), EAVE-.1), (CX, q*(CY-.5), CR), (CX, q*yb, CR), (CX+u*(CW+.2), q*S, EAVE-.1)]
            m.quad(*(r if u*q > 0 else r[::-1]), SLATE)
        wheel(f, s, 11.2, 1.7, 12, .1, DARK)
        for z in (7.8, 8.75):
            ledge(f, s, z, 2*s-1.2, .3, .2, TRIM, .08)
        lancet(f, s, .5, 2, 4.6, "4a4038" if q < 0 else DARK, band=.42)
        if m.detail:
            f.panel(s, .5, .07, 3, "2b2521", .1)
            wheel(f, s, 3.95, .42, 0, .12, DARK)
            f.panel(s, 14.9, .7, 2.1, OLD, .06)
            gablet(f, s, 16.9, 1.1, 1.1, STONE, .3)
            for j in range(-5, 6):
                f.panel(s+j*.52, 8.1, .26, .5, "9b8562", .05)
            for i in range(3):
                ledge(f, s, -.6, 3.4-.3*i, 1.9-.5*i, .75+.17*i, STONE, .5)
        for u in (0, 2*s):
            ledge(f, u, -.6, 1.15, 1.2, 9, WALL, .3, top=TRIM)
            ledge(f, u, 8.4, .95, .8, 6.2, WALL, .1, top=TRIM)
            pinnacle(m, *f.xy(u, .05), 14.6, .5, 1.6, 3.6)
        finial(m, CX, q*(CY-.3), CR+.85, 1.5, STONE)
        for side in (m.wall((CX-CW, -S), (CX-CW, -CY)), m.wall((CX+CW, -CY), (CX+CW, -S))) if q < 0 else (
                m.wall((CX-CW, CY), (CX-CW, S)), m.wall((CX+CW, S), (CX+CW, CY))):
            lancet(side, side.length/2, 4, .9, 6.8, DARK)
        if q < 0:
            m.light(CX, -CY-1.6, 1.5, 5, "ffb163")


def ends(m):
    """Coped gable walls and the octagonal turrets at their corners."""
    for q in (-1, 1):
        x = E if q > 0 else W
        w = m.wall((x, -q*S), (x, q*S))
        coped(w, [(0, EAVE+.7), (S, RIDGE+.6), (2*S, EAVE+.7)], EAVE-.2, .75, WALL)
        if m.detail:
            # Pierced parapet along each aisle slope.
            for side in (-1, 1):
                for j in range(9):
                    y = 12.2-j*.62
                    w.panel(S+side*y, roof(y)-.62, .3, .85, "8d7857", .05)
        for side in (-1, 1):
            y = side*S
            n = 8 if m.detail else 6
            m.column(x, y, -.6, 1.15, 2.4, STONE, n, 1.0, cap=False, phase=pi/8)
            m.column(x, y, 1.8, .95, 13.4, WALL, n, phase=pi/8)
            pinnacle(m, x, y, 15.2, .8, 1.7, 4.6)
            if m.detail:
                m.column(x, y, 8.2, 1.08, .26, TRIM, n, phase=pi/8)
    # Side doors on Bond Street, each beneath a two-light window.
    w = m.wall((W, S), (W, -S))
    for side in (-1, 1):
        s = S+side*8.9
        lancet(w, s, 1.05, 2.1, 5.4, RED, band=.45)
        lancet(w, s, 8.1, 1.9, 5, DARK, band=.32, lights=2)
        ledge(w, s, 7.35, 5.6, .3, .22, TRIM, .08)
        if m.detail:
            w.panel(s, 1.05, .07, 3.8, "571719", .1)
            wheel(w, s, 5, .55, 0, .11, DARK)
            for i in range(5):
                ledge(w, s, 0, 3.6, .5+1.9*(5-i)/5, .2*(i+1), "d5cdbd", .4)
        m.light(*w.xy(s, 1.6), 5.8, 4.6, "ffbd6e", False)
        # Turrets that close the taller middle part.
        y = -side*6.35
        ledge(w, S+side*6.35, -.6, 1.5, 1.9, 15, WALL, .55, top=TRIM)
        ledge(w, S+side*6.35, 14.4, 1.25, 1.3, 10.4, WALL, .35, top=TRIM)
        gablet(w, S+side*6.35, 14.4, 1.4, 1.9, STONE, .45, 1.0)
        pinnacle(m, W-.35, y, 24.8, .62, 1.6, 3.7)


def east(m):
    """The chancel wall and the low, separately roofed range on Church Street."""
    x1 = 28.6
    m.box((E+x1)/2, 0, -.6, x1-E, 13.6, 20, WALL, top=False, bottom=False)
    w = m.wall((x1, -6.8), (x1, 6.8))
    coped(w, [(0, roof(6.8)+.6), (6.8, RIDGE+.9), (13.6, roof(6.8)+.6)], 19.4, 2.0, WALL)
    lancet(w, 6.8, 9.2, 5.4, 12, LIT, band=.45, lights=5, n=5)
    if m.detail:
        gablet(w, 6.8, 23.1, 1.3, 1.6, OLD, .1)
    for s in (0, 13.6):
        ledge(w, s, -.6, 1.5, 1.6, 17.6, WALL, .2, top=TRIM)
        ledge(w, s, 17, 1.25, 1.2, 6.8, WALL, 0, top=TRIM)
        pinnacle(m, *w.xy(s), 23.8, .62, 1.7, 3.6)
    pinnacle(m, x1-.7, 0, 27, .42, 1.2, 1.6, STONE)
    e = m.wall((E, -S), (E, -6.8)), m.wall((E, 6.8), (E, S))
    for v in e:
        lancet(v, 3.2, 8, 1.7, 4.6, DARK, lights=2)
    # Low vestry: flat behind parapets, with a hipped bay and two small gables.
    low = [(28.6, -6.8), (36.18, -6.8), (36.18, 6.8), (34.7, 6.8), (34.7, 11), (32.68, 11), (32.68, 14), (28.6, 14)]
    m.prism(low, -.6, 5.7, OLD, cap="77756f")
    for i, v in enumerate(m.walls(low)):
        if i in (0, 1, 2, 3, 4, 5, 6):
            ledge(v, v.length/2, 5.45, v.length+.1, .36, .4, TRIM, -.08)
    v = m.wall((36.18, -6.8), (36.18, 6.8))
    for s, h in ((3.2, 3.4), (10.4, 3.4)):
        coped(v, [(s-2.3, 5.8), (s, 5.8+h), (s+2.3, 5.8)], 5.2, .5, OLD, .25)
        for u in (-1, 1):
            r = [(35.8, -6.8+s+u*2.3, 5.8), (35.8, -6.8+s, 5.6+h), (30.6, -6.8+s, 5.6+h), (30.6, -6.8+s+u*2.3, 5.8)]
            m.quad(*(r if u > 0 else r[::-1]), SLATE)
        m.tri((30.6, -6.8+s+2.3, 5.8), (30.6, -6.8+s-2.3, 5.8), (30.6, -6.8+s, 5.6+h), OLD)
        for u in (-1.05, 0, 1.05):
            lancet(v, s+u, 1.5, .62, 3.6, LIT if (u == 0) == (s > 5) and s > 5 else DARK, band=.13, n=2)
        if m.detail:
            wheel(v, s, 6.9, .45, 0, .08, DARK)
    for s in (.1, 6.8, 13.5):
        ledge(v, s, -.6, .8, .9, 5.4, OLD, .25, top=TRIM)
    sv = m.wall((28.6, -6.8), (36.18, -6.8))
    lancet(sv, 2.2, .3, 1.4, 3.4, "4a3a30", band=.22)
    lancet(sv, 5.4, 1.5, .8, 3, DARK)
    if m.detail:
        for x, y in ((29.8, -1), (29.8, 9.6), (31.2, 12.6)):
            m.box(x, y, 5.7, 1.1, 1.5, .8, "a7a9a7", bottom=False)


def tower(m):
    ring = lambda h: rectangle(TX, 0, 2*h, 2*h)
    m.box(TX, 0, -.6, 2*HT, 2*HT, 28.8, WALL, top=TRIM, bottom=False)
    for sx in (-1, 1):
        for sy in (-1, 1):
            for z, top, r, o in ((-.6, 13, .85, 3.35), (13, 20.4, .72, 3.38), (20.4, 28.2, .6, 3.4)):
                if sx > 0 and z < 20:
                    continue
                m.box(TX+sx*o, sy*o, z, 2*r, 2*r, top-z, WALL, top=TRIM, bottom=False)
    for i, w in enumerate(m.walls(ring(HT))):
        if i != 1:
            ledge(w, HT, 20.3, 2*HT-1, .3, .26, TRIM, .08)
        lancet(w, HT, 23.3 if i != 1 else 26.4, .95, 3 if i != 1 else 1.5, LOUVRE, band=.22)
    front = m.walls(ring(HT))[3]
    lancet(front, HT, .7, 2.9, 6.3, "4b3d31", band=.75, n=4)
    lancet(front, HT, 9.2, 3.1, 9.4, LIT, band=.42, lights=3, n=4)
    if m.detail:
        front.panel(HT, .7, .08, 4.3, "2b221b", .1)
        for r in (.38, .75):
            lancet(front, HT, .7, 2.9-r*.1, 6.3-r*.1, "4b3d31", band=r, out=.17-r*.12, n=4, trim="cbb892")
        for i in range(4):
            ledge(front, HT, 0, 3.6, .35*(4-i)+.4, .17*(i+1), "d5cdbd", .35)
        for u in (-1, 1):
            m.beam(front.pt(HT+u*2.3, 15.8, .16), front.pt(HT, 20.2, .16), .1, TRIM, 4)
    # Blind arcade, belfry, then a pierced parapet.
    a, b = 3.62, 3.5
    m.prism(ring(a), 28.2, 32.6, WALL, cap=False)
    m.prism(ring(a), 32.6, 33.2, TRIM, roof=ring(b), cap=False)
    m.prism(ring(b), 33.2, 43.2, WALL, cap=False)
    m.prism(ring(3.9), 43.2, 43.75, TRIM, bottom=True)
    m.prism(ring(3.75), 43.75, 45, STONE, cap="8a8478")
    for i, w in enumerate(m.walls(ring(a))):
        if m.detail:
            for j in range(6):
                s = a+(j-2.5)*1.02
                lancet(w, s, 29, .5, 2.1, "9b8562", band=.1, n=2)
                gablet(w, s, 31.1, .98, 1.2, STONE, .1)
        else:
            w.panel(a, 29.2, 6, 1.8, "a48e69", .05)
    for w in m.walls(ring(b)):
        for u in (-1.95, 0, 1.95):
            lancet(w, b+u, 34, 1.12, 7, LOUVRE, band=.24)
            gablet(w, b+u, 41.0, 1.85, 1.9, STONE, .14)
            if m.detail:
                for j in range(9):
                    ledge(w, b+u, 34.4+j*.55, 1.08, .14, .12, "8b8067", .12)
    for w in m.walls(ring(3.75)):
        if m.detail:
            for j in range(7):
                wheel(w, 3.75+(j-3)*1.0, 44.38, .33, 0, .06, "6f6a5e")
        ledge(w, 3.75, 45, 7.6, .4, .2, TRIM, -.1)
        # Niche gable at the foot of the spire, left without its figure.
        c = w.xy(3.75, -.75)
        k = m.wall(w.xy(2.55, -.4), w.xy(4.95, -.4))
        m.box(*c, 45, 2.0, 1.1, 2.7, STONE, w.angle, bottom=False)
        gablet(k, 1.2, 47.7, 2.2, 2.7, STONE, 1.1, -1.0)
        if m.detail:
            lancet(k, 1.2, 45.6, .95, 2.4, "8d826b", band=.15, out=.05)
        finial(m, *k.xy(1.2, -.35), 50.2, 1.2, IRON)
        for u in (2.3, 5.2):
            pinnacle(m, *w.xy(u, -.4), 45, .27, 2.2, 1.5, STONE, top=IRON)
    for x, y in ring(3.45):
        pinnacle(m, x, y, 45, .5, 2.6, 2.7, STONE, top=IRON)
        for z, n in ((33.4, 5.6),):
            u, v = TX+(x-TX)*1.05, y*1.05
            pinnacle(m, u, v, z, .52, n, 2.2)
        m.light(TX+(x-TX)*.9, y*.9, 46, 5.5, "ffbe72")
    spire(m)


def spire(m):
    """Slate-coloured iron spire. The cross ends at the recorded 79.2 m."""
    z0, z1, r0, r1 = 45, 77.2, 2.55, .13
    rad = lambda z: r0+(r1-r0)*(z-z0)/(z1-z0)
    p = pi/8
    m.column(TX, 0, z0, r0, z1-z0, SPIRE, 8, r1, cap=False, phase=p)
    for z, h in ((56.2, 1.5), (66.4, .7)):
        m.column(TX, 0, z, rad(z)+.1, h, IRON, 8, rad(z+h)+.1, phase=p)
    if m.detail:
        for i in range(8):
            a = p+tau*i/8
            m.wire((TX+rad(z0)*cos(a), rad(z0)*sin(a), z0), (TX+rad(76.6)*cos(a), rad(76.6)*sin(a), 76.6), .07, IRON)
            for j in range(15):
                z = 47+j*1.95
                r = rad(z)+.1
                m.box(TX+r*cos(a), r*sin(a), z, .2, .2, .24, IRON, a, bottom=False)
        for i in range(4):
            w = m.wall((TX+1.5*cos(i*pi/2-pi/4)*1.4, 1.5*sin(i*pi/2-pi/4)*1.4),
                       (TX+1.5*cos(i*pi/2+pi/4)*1.4, 1.5*sin(i*pi/2+pi/4)*1.4))
            s = w.length/2
            ledge(w, s, 57.9, .62, .5, 1.5, SPIRE, -.05)
            w.panel(s, 58.1, .34, 1.2, "25272b", .23)
            gablet(w, s, 59.4, .8, 1.2, SPIRE, .55, -.3, IRON)
    m.column(TX, 0, 77.1, .28, .3, IRON, 6)
    m.box(TX, 0, 77.3, .2, .2, 1.9, IRON, bottom=False)
    m.box(TX, 0, 78.15, .2, 1.25, .24, IRON)


def grounds(m):
    # The live map draws the Shuter Street lawn and the paved forecourt.
    if m.detail:
        for u in (-2.55, 2.55):
            m.column(-30.0, u, 0, .32, .8, "8a5b45", 6, .45, cap="5b4a38")
            m.column(-30.0, u, .75, .5, .6, "688a4c", 6, .15)


def build(m):
    nave(m)
    chapels(m)
    ends(m)
    east(m)
    tower(m)
    grounds(m)
