"""St. Thomas of Villanova Church · Villanova, Pennsylvania.

+Y runs up the nave from the twin-towered front towards the apse. Zero height
is the pack's ground at the anchor, 140.9 m in the USGS survey.
"""
from math import cos, pi, sin, tau
from art import ashlar, brass, edges, glass, lit, metal, rectangle, shingle, standing_seam, warm

PLACE = dict(name="St. Thomas of Villanova Church", at=[-75.34330606, 40.03593756],
             angle=-14.7, group="attraction", view=[0, -5, 14, 18.95, 60, -24],
             anchor=[0, -14.85, 42], detail=62, replace=[],
             area=[(-10.7, -29.4), (10.7, -29.4), (15.6, 6), (15.6, 18), (8, 24), (0, 26), (-8, 24), (-12.5, 12), (-10.7, -10)])

BASE = -3.2                      # walls continue below the sloping lawn
RIDGE, PITCH = 19.65, 1.333      # nave roof
LANDING, PLAZA = 1.1, -.65
TOWER_X, TOWER_Y, TOWER_R, TOWER_TOP = 7.75, -14.85, 3.05, 17.3

STONE = ashlar("c1bdb0")
TRIM = "ddd6c7"
SLATE = shingle("6d7376")
SPIRE = shingle("76817f")
COPPER = standing_seam("82958b")
SEAM = "a9b5b0"
GOLD = brass("e8b64a")
DARK = glass("34414f")
DOOR = "7a3a2a"
LOUVRE = "e2dccf"


def pointed(w, s, z, width, h, fill, out=.06, trim=None, band=.16, n=4):
    """Pointed opening. An optional dressed surround sits just behind the pane."""
    m = w.model
    n = n if m.detail else 2
    if trim:
        pointed(w, s, z-band*.6, width+2*band, h+band*1.9, trim, out-.03, n=n)
    r, rise = width/2, min(width*.9, h*.5)
    w.panel(s, z, width, h-rise, fill, out)
    for side in (-1, 1):
        def p(t):
            return w.pt(s+side*r*(1-t*t), z+h-rise*(1-t), out)
        for j in range(n):
            a, b = p(j/n), p((j+1)/n)
            tri = (w.pt(s, z+h-rise, out), a, b)
            m.tri(*(tri if side > 0 else (tri[0], b, a)), fill)


def louvres(w, s, z, width, h, count, out=.06):
    """Belfry opening with pale sloping blades over a dark recess."""
    pointed(w, s, z, width, h, "454b4f", out, TRIM if w.model.detail else None, .15)
    if w.model.detail:
        for j in range(count):
            w.box(s, z+.12+j*(h-width*.95)/count, width-.08, .16, .2, LOUVRE, out+.07)
        pointed(w, s, z+h-width*.95, width-.12, width*.86, LOUVRE, out+.04)
    else:
        for j in range(2):
            w.panel(s, z+.2+j*(h-width)/2, width-.08, (h-width)/2*.55, LOUVRE, out+.04)


def tracery(w, s, z, width, h, fill, out=.06, bars=1, trim=TRIM):
    """Leaded church window with mullions and a single transom."""
    pointed(w, s, z, width, h, fill, out, trim if w.model.detail else None)
    if w.model.detail:
        for j in range(bars):
            w.box(s+width*((j+1)/(bars+1)-.5), z, .07, .08, h-width*.75, "9a9b95", out+.04)
        w.box(s, z+h*.46, width, .08, .07, "9a9b95", out+.04)
        w.box(s, z-.2, width+.6, .3, .16, TRIM, .1)


def trefoil(w, s, z, r):
    pointed(w, s, z-r*1.25, r*2.3, r*2.9, TRIM, .05)
    m = w.model
    n = 8 if m.detail else 3
    for a in (pi/2, pi*7/6, pi*11/6):
        cx, cz = s+r*.42*cos(a), z+r*.42*sin(a)
        for i in range(n):
            p, q = tau*i/n, tau*(i+1)/n
            m.tri(w.pt(cx, cz, .1), w.pt(cx+r*.45*cos(p), cz+r*.45*sin(p), .1),
                  w.pt(cx+r*.45*cos(q), cz+r*.45*sin(q), .1), DARK)


def cross(m, x, y, foot, arm, top, half):
    """Gilded cross. Its arms face the front as the survey returns do."""
    t = half*.115
    m.box(x, y, foot, 2*t, 2*t, top-foot, GOLD)
    for s in (-1, 1):
        m.box(x+s*(half+t)/2, y, arm-t, half-t, 2*t, 2*t, GOLD)
    if m.detail:
        for u, z in ((-half, arm), (half, arm), (0, top-1.5*t)):
            m.ellipsoid(x+u, y, z, 1.9*t, 1.5*t, 1.9*t, GOLD, 6, 4)


def wing(m, side, inner, outer, y, half, eave, ridge, roof, over=.28):
    """Cross-gabled projection. The ridge runs back into the nave roof."""
    x = side*(inner+outer)/2
    m.box(x, y, BASE, outer-inner, 2*half, eave-BASE, STONE, top=False, bottom=False)
    f = side*outer
    end = [(f, y-side*half, eave), (f, y+side*half, eave), (f, y, ridge-.12)]
    m.tri(*end, STONE)
    k = (ridge-eave)/half
    e = side*(outer+.2)
    for s in (-1, 1):
        low = eave-over*k
        q = [(side*inner, y+s*(half+over), low), (e, y+s*(half+over), low), (e, y, ridge), (side*inner, y, ridge)]
        m.quad(*(q if s*side < 0 else q[::-1]), roof)
        if m.detail:
            m.beam((e, y+s*(half+over), low), (e, y, ridge), .13, TRIM, 4)
    return m.wall((f, y-side*half), (f, y+side*half))


def spire(m, x):
    y, z = TOWER_Y, TOWER_TOP
    def ring(a):
        t = a*.41421
        return [(x+u, y+v) for u, v in ((-t, -a), (t, -a), (a, -t), (a, t), (t, a), (-t, a), (-a, t), (-a, -t))]
    c = 3.38
    square = [(x+u*c, y+v*c) for u, v in ((-1, -1), (1, -1), (1, -1), (1, 1), (1, 1), (-1, 1), (-1, 1), (-1, -1))]
    foot, head, z1, z2 = ring(2.55), ring(.3), 19.6, 36.9
    for i, ((a, b), (c1, d)) in enumerate(zip(edges(square), edges(foot))):
        if i % 2:
            m.tri((*a, z), (*d, z1), (*c1, z1), SPIRE)      # broach at a tower corner
        else:
            m.quad((*a, z), (*b, z), (*d, z1), (*c1, z1), SPIRE)
    m.sides(foot, z1, head, z2, SPIRE)
    def apothem(h):
        return 2.55-2.25*(h-z1)/(z2-z1)
    for a, b in zip(foot, head):
        if m.detail:
            m.beam((*a, z1), (*b, z2), .075, SEAM, 4, .05)
    # Eight tall lucarnes, then a ring of small gablets above them.
    for i in range(8):
        a = tau*i/8
        n, t = (sin(a), -cos(a)), (cos(a), sin(a))
        def p(u, out, h):
            return (x+n[0]*out+t[0]*u, y+n[1]*out+t[1]*u, h)
        r, o, lo, mid, hi = .68, 2.62, 18.95, 21.35, 23.25
        back = apothem(hi)-.03
        m.quad(p(-r, o, lo), p(r, o, lo), p(r, o, mid), p(-r, o, mid), TRIM)
        m.tri(p(-r, o, mid), p(r, o, mid), p(0, o, hi), TRIM)
        for s in (-1, 1) if m.detail else ():
            side = [p(s*r, o, lo), p(s*r, apothem(lo+.6)-.1, lo), p(s*r, apothem(mid)-.1, mid), p(s*r, o, mid)]
            m.quad(*(side if s > 0 else side[::-1]), TRIM)
        for s in (-1, 1):
            e = r+.13
            top = [p(s*e, o+.12, mid-.3), p(s*e, apothem(mid)-.1, mid-.3), p(0, back, hi), p(0, o+.12, hi)]
            m.quad(*(top if s > 0 else top[::-1]), SPIRE)
            if m.detail:
                m.beam(p(s*e, o+.12, mid-.3), p(0, o+.12, hi), .075, TRIM, 4)
        w = m.wall(p(-r, o, 0)[:2], p(r, o, 0)[:2])
        if m.detail:
            pointed(w, r, 19.5, .62, 2.2, "454b4f", .04)
            for j in range(5):
                w.box(r, 19.6+.31*j, .56, .1, .13, LOUVRE, .08)
            m.column(*p(0, o, hi-.1), .07, .85, TRIM, 5, .035)
        else:
            w.panel(r, 19.6, .56, 1.6, "8d8f8b", .05)
            m.column(*p(0, o, hi-.1), .07, .85, TRIM, 3, .035, cap=False)
        q, zl, zh = .52, 27.4, 29.1
        g = apothem(zl)+.1
        m.tri(p(-q, g, zl), p(q, g, zl), p(0, g-.05, zh), TRIM)
        for s in (-1, 1) if m.detail else ():
            f = [p(s*q, g, zl), p(s*q*.7, apothem(zl)-.1, zl), p(0, apothem(zh)-.05, zh), p(0, g-.05, zh)]
            m.quad(*(f if s > 0 else f[::-1]), SPIRE)
    k = 10 if m.detail else 5
    m.lathe(x, y, [(.34, 36.7), (.44, 36.95), (.36, 37.2), (.4, 37.4), (.22, 37.5)], SEAM, k)
    m.lathe(x, y, [(.2, 37.45), (.42, 37.75), (.4, 38), (.16, 38.35), (.1, 38.5)], GOLD, k)
    cross(m, x, y, 38.4, 40.3, 41.1, 1)


def tower(m, side):
    x, y, r = side*TOWER_X, TOWER_Y, TOWER_R
    m.box(x, y, BASE, 2*r, 2*r, TOWER_TOP-BASE-.4, STONE, top=False, bottom=False)
    m.box(x, y, TOWER_TOP-.42, 2*r+.66, 2*r+.66, .42, TRIM)
    for i, w in enumerate(m.walls(rectangle(x, y, 2*r, 2*r))):
        inner = i == (3 if side > 0 else 1)
        for s in (r-1.12, r+1.12):
            if not (inner or i == 2) or m.detail:
                louvres(w, s, 9.9 if not inner else 13.8, .92, 5.7 if not inner else 2, 9 if not inner else 3)
        if m.detail:
            for j in range(9):
                w.box((j+.5)*2*r/9, TOWER_TOP-.68, .27, .3, .26, TRIM, .1)
            if not inner:
                w.box(r, 9.35, 2*r+.1, .22, .18, TRIM, .06)
        if i == (1 if side > 0 else 3):
            tracery(w, r, 2.6, .8, 2.5, DARK)
    front = m.wall((x-r, y-r), (x+r, y-r))
    portal(m, front, r, 2.15, 4.4)
    spire(m, x)


def portal(m, w, s, width, h):
    """Pointed entrance: stepped stone surround, pale tympanum and timber doors."""
    pointed(w, s, LANDING, width+1.1, h+.75, TRIM, .05)
    if m.detail:
        pointed(w, s, LANDING, width+.55, h+.4, "aca493", .08)
    pointed(w, s, LANDING, width, h, "cbc3b3", .11)
    w.panel(s, LANDING, width*.86, h*.55, DOOR, .14)
    if m.detail:
        for u in (-1, 0, 1):
            w.box(s+u*width*.43, LANDING, .08, .09, h*.55, "54271f", .17)
        w.box(s, LANDING+h*.55, width*.92, .14, .12, TRIM, .17)
        w.box(s, LANDING+h*.72, .24, .24, .42, lit("ffd08a"), .32)
    m.light(*w.pt(s, LANDING+2.6, 1.2), 5, "ffc27a")


def gable_front(m):
    """Centre bay stands forward of two raked shoulders between the towers."""
    def slab(x0, x1, y0, y1, top, tint):
        """Vertical slab with its upper edge following the nave pitch."""
        xs = [x0]+([0] if x0 < 0 < x1 else [])+[x1]
        for a, b in zip(xs, xs[1:]):
            za, zb = top-PITCH*abs(a), top-PITCH*abs(b)
            m.quad((a, y0, BASE), (b, y0, BASE), (b, y0, zb), (a, y0, za), tint)
            m.quad((b, y1, 6), (a, y1, 6), (a, y1, za), (b, y1, zb), tint)
            m.quad((a, y0-.12, za), (b, y0-.12, zb), (b, y1, zb), (a, y1, za), TRIM)
            m.quad((a, y0-.12, za-.32), (b, y0-.12, zb-.32), (b, y0-.12, zb), (a, y0-.12, za), TRIM)
        for x, s in ((x0, -1), (x1, 1)):
            z = top-PITCH*abs(x)
            q = [(x, y0, BASE), (x, y1, BASE), (x, y1, z), (x, y0, z)]
            m.quad(*(q if s > 0 else q[::-1]), tint)
    slab(-4.8, -2.95, -17.55, -16.8, 19.9, STONE)
    slab(2.95, 4.8, -17.55, -16.8, 19.9, STONE)
    slab(-2.95, 2.95, -18.25, -16.8, 20.4, STONE)
    # Lower portal block and the weathered string course at its head.
    m.box(0, -18.2, BASE, 6.3, 1.6, 7.75-BASE, STONE, top=TRIM, bottom=False)
    m.box(0, -18.2, 7.75, 6.6, 1.85, .28, TRIM)
    for s in (-1, 1):
        m.box(s*3.98, -17.6, 7.75, 1.64, .36, .26, TRIM)
        w = m.wall((s*3.98-.83, -17.55), (s*3.98+.83, -17.55))
        trefoil(w, .83, 10, .52)
        tracery(w, .83, 2.6, .55, 2.1, DARK, bars=0)
        if m.detail:
            for j in range(4):       # corbels stepping below the raking coping
                u = .1+.42*j if s > 0 else 1.56-.42*j
                d = abs(w.xy(u)[0])
                w.box(u, 19.9-PITCH*d-.95, .3, .22, .5, TRIM, .09)
    portal(m, m.wall((-3.15, -19), (3.15, -19)), 3.15, 2.6, 5)
    w = m.wall((-2.95, -18.25), (2.95, -18.25))
    pointed(w, 2.95, 8.35, 3.4, 7, TRIM, .06)
    pointed(w, 2.95, 8.55, 2.5, 6.2, glass("6d7d88"), .1)
    for u in (-1, 1):                # a few warm lights, identical at both scales
        w.panel(2.95+u*.63, 8.7, .5, 1.5, warm("66727a"), .13)
    if m.detail:
        for u in (-.84, -.42, 0, .42, .84):
            w.box(2.95+u, 8.55, .055, .08, 4.9-abs(u)*.8, "b9b7ad", .16)
        for j in range(7):
            w.box(2.95, 9.4+.68*j, 2.45 if j < 6 else 1.7, .08, .05, "b9b7ad", .16)
    trefoil(w, 2.95, 17.45, .42)
    # Open stone bellcote on the peak.
    y = -17.55
    m.box(0, y, 17.6, 2.5, 1.35, 1.7, STONE, top=TRIM)
    m.box(0, y, 19.3, 2.2, 1.3, .22, TRIM)
    for s in (-1, 1):
        m.box(s*.82, y, 19.5, .44, 1, 2.15, STONE)
        face = [(s*1.22, y-.68, 21.42), (s*1.22, y+.68, 21.42), (0, y+.68, 23.4), (0, y-.68, 23.4)]
        m.quad(*(face if s > 0 else face[::-1]), SLATE)
        under = [(s*1.22, y-.68, 21.3), (s*1.22, y+.68, 21.3), (0, y+.68, 22.3), (0, y-.68, 22.3)]
        m.quad(*(under[::-1] if s > 0 else under), STONE)
        for f in (-1, 1):
            q = [(s*1.22, y+f*.66, 21.3), (s*1.22, y+f*.66, 21.42), (0, y+f*.66, 23.38), (0, y+f*.66, 22.3)]
            m.quad(*(q if s*f < 0 else q[::-1]), TRIM)
    cross(m, 0, y, 23.3, 24.3, 24.8, .5)


def nave(m):
    wall, eave = 8.9, 9.45
    zw, ze = RIDGE-PITCH*wall, RIDGE-PITCH*eave
    y0, y1 = -16.95, 16.9
    for s in (-1, 1):
        a, b = ((s*wall, y0), (s*wall, y1)) if s > 0 else ((s*wall, y1), (s*wall, y0))
        w = m.wall(a, b)
        m.quad(w.pt(0, BASE), w.pt(w.length, BASE), w.pt(w.length, zw), w.pt(0, zw), STONE)
        def at(y):
            return y-y0 if s > 0 else y1-y
        q = [(s*eave, y0, ze), (s*eave, y1, ze), (0, y1, RIDGE), (0, y0, RIDGE)]
        m.quad(*(q if s > 0 else q[::-1]), SLATE)
        # Narrow blue-grey band halfway down each slope.
        q = [(s*d, y, RIDGE-PITCH*d+.07) for d, y in ((6.3, -11.5), (6.3, 14), (5.85, 14), (5.85, -11.5))]
        m.quad(*(q if s > 0 else q[::-1]), glass("8199a6"))
        m.box(s*(eave-.06), (y0+y1)/2+2.5, ze-.2, .24, y1-y0-5, .22, TRIM)
        for y in (-3.3, 1.45, 5.0):
            w.box(at(y), BASE, .85, 1.7, 3.1-BASE, STONE, .75, top=TRIM)
            w.box(at(y), 3.1, .8, .95, 2.5, STONE, .4, top=TRIM)
        for j, y in enumerate((-5.4, -.95, 3.25)):
            tracery(w, at(y), 2.2, 1.55, 4.1, warm("4a6179") if j == (1 if s > 0 else 2) else DARK)
        # Gabled bay beside each tower.
        f = wing(m, s, 8, 10.3, -9.5, 2.05, 5.9, 8.0, SLATE)
        n = 14 if m.detail else 6
        for r, tint, out in ((.92, TRIM, .05), (.7, DARK, .09)):
            for i in range(n):
                p, q = tau*i/n, tau*(i+1)/n
                m.tri(f.pt(2.05, 4.6, out), f.pt(2.05+r*cos(p), 4.6+r*sin(p), out),
                      f.pt(2.05+r*cos(q), 4.6+r*sin(q), out), tint)
    m.beam((0, y0+.3, RIDGE), (0, y1, RIDGE), .16, metal("a8b0b1"), 4)
    cross(m, 0, 16.9, RIDGE-.1, 21.85, 22.35, .5)


def apse(m):
    """Five sides of a decagon, each with its own gable into the conical roof."""
    cy, wall = 16.9, 8.9
    zw = RIDGE-PITCH*wall
    for i in range(5):
        a, b = pi*i/5, pi*(i+1)/5
        p, q = [(wall*cos(t), cy+wall*sin(t)) for t in (a, b)]
        m.quad((*p, BASE), (*q, BASE), (*q, zw), (*p, zw), STONE)
        m.tri((*p, zw), (*q, zw), (0, cy, RIDGE), SLATE)
        w = m.wall(p, q)
        s, peak, out = w.length/2, 12.5, .3
        m.tri(w.pt(0, zw-.3, .04), w.pt(2*s, zw-.3, .04), w.pt(s, peak-.12, .04), STONE)
        depth = wall*cos(pi/10)*(1-(RIDGE-peak)/(RIDGE-zw))
        inner = w.pt(s, peak, -depth-.1)
        m.tri(w.pt(-.12, zw-.2, out), w.pt(s, peak, out), inner, COPPER)
        m.tri(w.pt(s, peak, out), w.pt(2*s+.12, zw-.2, out), inner, COPPER)
        if m.detail:
            for u in (-.1, 2*s+.1):
                m.beam(w.pt(u, zw-.17, out), w.pt(s, peak, out), .12, TRIM, 4)
            w.box(0, BASE, .8, .9, 5.6-BASE, STONE, .2, top=TRIM)
        tracery(w, s, 3.6, 1.6, 5.2, warm("4a6179") if i == 3 else DARK)


def side_rooms(m):
    # East chapel, its lower neighbour with a square turret, and the west sacristy.
    f = wing(m, 1, 7, 15.2, 13.75, 3.75, 8.5, 13.8, COPPER)
    for s in (2.35, 3.75, 5.15):
        tracery(f, s, 2.8, .85, 4.2 if s != 3.75 else 5.2, warm("4a6179") if s == 5.15 else DARK, bars=0)
    cross(m, 14.6, 13.75, 13.7, 15.1, 15.55, .45)
    f = wing(m, 1, 7, 15, 8.1, 2.6, 7.5, 9.7, COPPER)
    m.box(13.1, 8.4, 5, 2.9, 2.9, 5.2, STONE, top=False)
    ring = rectangle(13.1, 8.4, 3.2, 3.2)
    m.prism(ring, 10.2, 11.3, COPPER, roof=rectangle(13.1, 8.4, 1.1, 1.1))
    pointed(f, 2.6, LANDING, 1.2, 2.7, DOOR, .08, TRIM)
    f = wing(m, -1, 7, 12.1, 8.7, 3.3, 7.6, 11.6, COPPER)
    for s in (2.2, 4.4):
        tracery(f, s, 2.4, .9, 3.4, DARK, bars=0)
    pointed(f, 3.3, 8.2, .7, 1.7, DARK, .06, TRIM)


def forecourt(m):
    paving, edge = "c5bfb3", "a59d90"
    m.box(0, -19.1, BASE, 19.4, 2.4, LANDING-BASE, STONE, top=paving, bottom=False)
    steps = 10 if m.detail else 5
    rise, run = (LANDING-PLAZA)/steps, 3.1/steps
    for i in range(steps-1):
        z = LANDING-rise*(i+1)
        m.box(0, -20.3-run*(i+.5), BASE, 16.6, run, z-BASE, edge, top=paving, bottom=False)
    for s in (-1, 1):
        m.box(s*9.05, -21.8, BASE, 1.4, 3.2, 1.45-BASE, STONE, top=TRIM, bottom=False)
        m.box(s*9.05, -22.9, 1.45, .42, .42, .75, lit("ffd08a"), top="34383a")
        m.light(s*9.05, -22.9, 2, 7, "ffbf78")
    # Paved court over the lawn, a low wall and an opening to the axial path.
    m.box(0, -26.3, -4.2, 21, 5.8, PLAZA+4.2, STONE, top=paving)
    for s in (-1, 1):
        m.box(s*6.35, -29, PLAZA, 8.3, .5, 1.25, STONE, top=TRIM)
        m.box(s*10.25, -27.65, PLAZA, .5, 2.2, 1.25, STONE, top=TRIM)
        if m.detail:
            m.box(s*2.45, -29, PLAZA, .85, .85, 1.5, STONE, top=TRIM)
    n = 9 if m.detail else 2
    for i in range(n):
        d = 4/n
        m.box(0, -29.25-d*(i+.5), -4.6, 4, d, PLAZA-1.75*(i+1)/n+4.6, edge, top=paving)
    if m.detail:
        for x in (-2.7, 0, 2.7):     # hand rails on the main flight
            m.rail([(x, -20.35, LANDING), (x, -20.35, LANDING+.95), (x, -23.3, PLAZA+.95), (x, -23.3, PLAZA)], .04, "4a4e50", 4)


def build(m):
    nave(m)
    apse(m)
    side_rooms(m)
    gable_front(m)
    for side in (-1, 1):
        tower(m, side)
    forecourt(m)
