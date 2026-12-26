"""The 1902 Chartered Bank at 23-25 M. G. Road, Fort. The front faces -Y."""
from math import cos, sin, pi
from art import ashlar, clay, glass, metal, pavers, rectangle, warm, circle

W, F, B = 29.3, -17.4, 17.3          # half frontage, front line, rear line
PLACE = dict(
    name="Standard Chartered Building", at=[72.8315317, 18.93401074], angle=-81.566,
    group="attraction", view=[0, -4, 12, 18.55, 58, 128], detail=60,
    replace=[[(-W, F), (W, F), (W, B), (-7, B), (-7, 13.6), (-17.6, 13.6), (-17.6, B), (-W, B)]],
    lot=dict(ground=[[-29.9, -18.0], [29.9, -18.0], [29.9, 17.8],
                     [-29.9, 17.8]], surface="plaza"))

BUFF = ashlar("c99d60")
BASE = ashlar("a98960")
JOINT = "86694a"
TRIM = "eee8da"
SHADE = "d3cab8"
PANE = glass("46545d")
ROOM = warm("8f8069")
VOID = "4a3f35"
ROOF = "a59c8d"
SIGN = "28497f"
IRON = metal("5b5a57")

# Fifteen bays: tower, loggia x3, tower, link, portico x3, link, tower, loggia x3, tower.
FRONT = [(5.3, 0, "tower"), (10.8, .5, "order"), (4.7, 0, "tower"), (2.8, .5, "link"),
         (11.4, .15, "order"), (2.8, .5, "link"), (4.7, 0, "tower"), (10.8, .5, "order"),
         (5.3, 0, "tower")]
# Nine bays on each return.
SIDE = [(5.2, 0, "tower"), (9.9, .4, "bays"), (4.5, 0, "door"), (9.9, .4, "bays"), (5.2, 0, "tower")]
CORNICE = 19.8


def outline():
    ring = []

    def add(p):
        if not ring or abs(ring[-1][0]-p[0])+abs(ring[-1][1]-p[1]) > 1e-6:
            ring.append(p)
    s = -W
    for w, inset, _ in FRONT:
        add((s, F+inset)); s += w; add((s, F+inset))
    s = F
    for w, inset, _ in SIDE:
        add((W-inset, s)); s += w; add((W-inset, s))
    for p in [(-7, B), (-7, 13.6), (-17.6, 13.6), (-17.6, B)]:
        add(p)
    s = B
    for w, inset, _ in SIDE[::-1]:
        add((-W+inset, s)); s -= w; add((-W+inset, s))
    return ring[:-1] if ring[-1] == ring[0] else ring


def grow(ring, d):
    """Offset a right-angled footprint outward."""
    out = []
    for i, (x, y) in enumerate(ring):
        dx = dy = 0
        for (a, b), (c, e) in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % len(ring)])):
            n = abs(c-a)+abs(e-b)
            nx, ny = (e-b)/n, (a-c)/n
            dx, dy = (nx or dx), (ny or dy)
        out.append((x+dx*d, y+dy*d))
    return out


def occupied(face, floor, i):
    return (face*7+floor*5+i*11+floor*i*3) % 19 < 4


def pane(face, floor, i):
    return ROOM if occupied(face, floor, i) else PANE


def archivolt(m, f, s, z, w, h, t, tint, out):
    """Moulded ring above an arched opening, open in the middle."""
    n = 8 if m.detail else 4
    c, r = z+h-w/2, w/2

    def at(j, q):
        return f.pt(s+q*cos(pi*j/n), c+q*sin(pi*j/n), out)
    for j in range(n):
        m.quad(at(j, r), at(j, r+t), at(j+1, r+t), at(j+1, r), tint)


def balusters(m, f, s, z, w, h=.72, out=.1):
    f.panel(s, z, w, h, TRIM, out)
    n = max(2, int(w/.42))
    for i in range(n):
        f.panel(s-w/2+w*(i+.5)/n, z+.12, .15, h-.26, "998b77", out+.03)


def arched(m, f, s, z, w, h, tint, rail=True):
    if not m.detail:
        f.arch(s, z, w+.44, h+.22, TRIM, .06, 3)
        f.arch(s, z, w, h, tint, .12, 3)
        return
    f.arch(s, z, w, h, tint, .05, 8)
    archivolt(m, f, s, z, w, h, .27, TRIM, .13)
    f.box(s, z+h-.02, .3, .3, .42, TRIM, .12)
    f.panel(s, z, .1, h-.05, TRIM, .09)
    f.panel(s, z+h-w/2-.1, w, .11, TRIM, .095)
    for q in (-1, 1):
        f.panel(s+q*(w/2-.05), z, .1, h-w/2, TRIM, .09)
        f.panel(s+q*(w/2+.22), z+h-w/2-.24, .5, .24, TRIM, .13)
    if rail:
        balusters(m, f, s, z-.76, w+.24)


def gable(m, f, s, z, w, rise, out, tint=TRIM, curved=False):
    """A small solid pediment on a pair of brackets."""
    n = 6 if curved and m.detail else 2
    pts = [(-w/2+w*i/n, rise*(sin(pi*i/n) if curved else 1-abs(2*i/n-1))) for i in range(n+1)]
    a = [f.pt(s+x, z+q, out) for x, q in pts]
    b = [f.pt(s+x, z+q, 0) for x, q in pts]
    for i in range(1, n):
        m.tri(a[0], a[i], a[i+1], tint)
    for i in range(n):
        m.quad(a[i+1], a[i], b[i], b[i+1], tint)
    m.quad(b[0], b[-1], a[-1], a[0], SHADE)


def aedicule(m, f, s, z, w, h, tint, curved):
    f.panel(s, z, w+.56, h+.36, TRIM, .07)
    f.panel(s, z, w, h, tint, .12)
    gable(m, f, s, z+h+.5, w+1.35, .8, .5, curved=curved)
    if m.detail:
        f.box(s, z+h+.26, w+1.1, .5, .26, TRIM, .12)
        f.panel(s, z, .1, h, TRIM, .15)
        f.panel(s, z+h*.62, w, .1, TRIM, .155)
        for q in (-1, 1):
            f.box(s+q*(w/2+.42), z-.1, .26, .3, h+.36, BUFF if curved else TRIM, .1)
        if curved:
            balusters(m, f, s, z-.8, w+.2)


def ground_bay(m, f, s, w, k, i, kind, front):
    if kind == "tower":
        aedicule(m, f, s, 1.05, 1.4, 3.1, pane(k, 0, i), False)
        f.panel(s, 6.3, 1.1, .95, PANE, .06)
        return
    if front:                         # arch with a round light above
        ow = min(1.8, w-1.1)
        arched(m, f, s, .95, ow, 3.35, pane(k, 0, i), False)
        n = 12 if m.detail else 6
        c = [f.pt(s+.62*cos(2*pi*j/n), 5.95+.62*sin(2*pi*j/n), .1) for j in range(n)]
        for j in range(1, n-1):
            m.tri(c[0], c[j], c[j+1], PANE)
        if m.detail:
            for j in range(n):
                p = [f.pt(s+q*cos(2*pi*a/n), 5.95+q*sin(2*pi*a/n), .14)
                     for a, q in ((j, .6), (j, .92), (j+1, .92), (j+1, .6))]
                m.quad(*p, TRIM)
            f.box(s, 4.72, w-.75, .22, .2, TRIM, .06)
    else:
        f.panel(s, 1.1, 1.4, 2.5, TRIM, .05)
        f.panel(s, 1.2, 1.05, 2.3, pane(k, 0, i), .09)
        if m.detail:
            f.arch(s, 5.0, 1.25, 1.9, PANE, .06, 6)
            f.box(s, 4.72, 1.5, .25, .18, TRIM, .06)
        else:
            f.panel(s, 5.0, 1.2, 1.8, PANE, .06)


def capital(m, f, s, z, w):
    if m.detail:
        f.box(s, z, w, .62, .42, TRIM, .1)
    f.box(s, z+(.42 if m.detail else 0), w+.28, .84, .36 if m.detail else .78, TRIM, .1)


def elevation(m, f, parts, k):
    s0, i, front = 0, 0, k == 0
    for width, _, kind in parts:
        n = 3 if kind in ("order", "bays") else 1
        # Reveal the actual projection of this section.
        g = Section(f, -_)
        w = width/n
        for j in range(n):
            s = s0+w*(j+.5)
            if kind == "door":
                f_door(m, g, s)
            else:
                ground_bay(m, g, s, w, k, i, kind, front)
            if kind in ("tower",):
                aedicule(m, g, s, 9.55, 1.35, 2.65, pane(k, 1, i), True)
            elif kind == "door":
                for q in (-.62, .62):
                    arched(m, g, s+q, 9.45, .82, 3.0, pane(k, 1, i))
            else:
                arched(m, g, s, 9.45, min(1.75, w-1.25), 3.2, pane(k, 1, i))
            if kind in ("tower", "link", "door"):
                for q in (-.62, .62):
                    arched(m, g, s+q, 14.75, .8, 2.45, pane(k, 2, i))
            else:
                arched(m, g, s, 14.75, min(1.7, w-1.25), 2.95, pane(k, 2, i))
            if kind == "order" and m.detail:     # carved band kept as a plain relief
                g.panel(s, 13.15, w-.95, .7, SHADE, .06)
            i += 1
        if kind == "order":
            for j in range(n+1):
                q = min(max(s0+w*j, s0+.32), s0+width-.32)
                out = .16
                if m.detail:
                    g.box(q, 8.5, .82, .55, .75, TRIM, out)
                    x, y = g.xy(q, .1)
                    m.column(x, y, 9.25, .34, 8.05, ashlar("bd9464"), 10, .3, cap=False)
                else:
                    g.box(q, 8.5, .62, .5, 8.8, ashlar("bd9464"), .1)
                capital(m, g, q, 17.3, .68)
        s0 += width


class Section:
    """A wall section set forward or back from the main building line."""
    def __new__(cls, f, out):
        a, b = f.xy(0, out), f.xy(f.length, out)
        return f.model.wall(a, b)


def f_door(m, f, s):
    f.arch(s, .3, 2.1, 4.1, TRIM, .06, 8 if m.detail else 4)
    f.arch(s, .3, 1.65, 3.8, "5b3e2c", .11, 8 if m.detail else 4)
    f.box(s, 5.1, 3, .9, .25, TRIM, .3)
    f.panel(s, 5.35, 1.7, 1.7, PANE, .06)
    if m.detail:
        balusters(m, f, s, 5.35, 2.8, .8, .72)
    m.light(*f.xy(s, 1.2), 3.2, 5, "ffcf94")


def screen(m, f, s, z, w, top, opening, spring, tint):
    """A wall panel with a real arched opening. The near version has depth."""
    n = 6 if m.detail else 3
    r = opening/2
    for out, face in ((0, 1), (-.5, -1)) if m.detail else ((0, 1),):
        def q(*p):
            m.quad(*[f.pt(a, b, out) for a, b in (p if face > 0 else p[::-1])], tint)
        q((s-w/2, z), (s-r, z), (s-r, top), (s-w/2, top))
        q((s+r, z), (s+w/2, z), (s+w/2, top), (s+r, top))
        for j in range(n):
            a, b = pi-pi*j/n, pi-pi*(j+1)/n
            q((s+r*cos(a), spring+r*sin(a)), (s+r*cos(b), spring+r*sin(b)),
              (s+r*cos(b), top), (s+r*cos(a), top))
    if m.detail:
        path = [(s-r, z)]+[(s-r*cos(pi*j/n), spring+r*sin(pi*j/n)) for j in range(n+1)]+[(s+r, z)]
        for (a, b), (c, d) in zip(path, path[1:]):
            m.quad(f.pt(a, b, 0), f.pt(a, b, -.5), f.pt(c, d, -.5), f.pt(c, d, 0), SHADE)
    archivolt(m, f, s, z, opening, spring+r-z, .26, TRIM, .07)


def tower(m, x, y, w):
    """An open arched belvedere with a drum, eight-sided dome and finial."""
    ring = rectangle(x, y, w, w)
    z, top = CORNICE+.05, 24.05
    m.box(x, y, z, w+.5, w+.5, 1.0, TRIM, bottom=False)
    if not m.detail:
        m.box(x, y, z+1, w-1.1, w-1.1, top-z-1, VOID, top=False, bottom=False)
    for f in m.walls(ring):
        s = f.length/2
        screen(m, f, s, z+1, w, top, 1.7, 22.65, BUFF)
        if m.detail:
            balusters(m, f, s, z+.12, 1.9, .75, .28)
        for q in (.33, w-.33) if m.detail else ():
            f.box(q, z+1, .42, .42, top-z-1, TRIM, .12)
    if not m.detail:
        for u, v in rectangle(x, y, w-.4, w-.4):
            m.box(u, v, z+1, .75, .75, top-z-1, TRIM, top=False, bottom=False)
    m.box(x, y, top, w+.35, w+.35, .35, TRIM, top=False)
    eave = rectangle(x, y, w+.4, w+.4)
    m.prism(eave, top+.35, top+.72, TRIM, roof=rectangle(x, y, w+1.1, w+1.1))
    base = top+.72
    m.column(x, y, base, 2.12, 1.65, TRIM, 8, 2.0, cap=False, phase=pi/8)
    m.column(x, y, base+1.65, 2.08, .24, TRIM, 8, 2.32, phase=pi/8)
    for f in m.walls(circle(x, y, 2.06, 8, pi/8)):
        n = 8 if m.detail else 4
        c = [f.pt(f.length/2+.36*cos(2*pi*j/n), base+.85+.36*sin(2*pi*j/n), .06) for j in range(n)]
        for j in range(1, n-1):
            m.tri(c[0], c[j], c[j+1], "7b7467")
    r = 2.03
    steps = 5 if m.detail else 3
    prof = [(r*cos(pi/2*j/steps)+.16*j/steps, base+1.89+1.75*sin(pi/2*j/steps)) for j in range(steps+1)]
    m.lathe(x, y, prof, "f1ece0", 8)
    peak = prof[-1][1]
    knob = [(.3, peak-.1), (.17, peak+.55), (.46, peak+.8), (.46, peak+.92), (0, peak+1)]
    m.lathe(x, y, knob if m.detail else [knob[1], knob[3], knob[4]], TRIM, 8 if m.detail else 5)
    m.wire((x, y, peak+1), (x, y, peak+2.3), .025, IRON)


def loggia(m, x0, x1):
    """Open upper verandah between a pair of towers."""
    y, z, depth = F+.45, CORNICE+.05, 4.7
    f = m.wall((x0, y), (x1, y))
    L = x1-x0
    back = m.wall((x0, y+depth), (x1, y+depth))
    m.box((x0+x1)/2, y+depth+.25, z, L, .5, 4.2, BUFF, bottom=False)
    for j in range(3):
        back.arch(L*(j+.5)/3, z+.1, 1.7, 3, ROOM if j == 1 else VOID, .06, 6 if m.detail else 3)
    m.box((x0+x1)/2, y+depth/2+.05, 24.05, L, depth+1.1, .7, TRIM)
    f.box(L/2, z, L, .35, 1.0, TRIM, -.1)
    for j in range(4):
        s = min(max(L*j/3, .45), L-.45)
        f.box(s, z, 1.05, .5, 1.06, TRIM, -.05)
        for q in (-.27, .27) if m.detail else (0,):
            if m.detail:
                x, yy = f.xy(s+q, -.08)
                m.column(x, yy, z+1.06, .17, 3.0, TRIM, 8, .15, cap=False)
                f.box(s+q, 23.8, .44, .44, .25, TRIM, -.08)
            else:
                f.box(s, z+1.06, .72, .3, 3.2, TRIM, -.08)
    if m.detail:
        for j in range(3):
            balusters(m, f, L*(j+.5)/3, z+.12, L/3-1.2, .75, .1)


def pediment(m):
    hw, y0, y1, z, rise = 6.35, F-.45, F+3.4, CORNICE+.02, 3.15
    a, b, c = (-hw, z), (hw, z), (0, z+rise)
    m.tri(*[(x, y0+.35, q) for x, q in (a, b, c)], SHADE)
    for (x, q), (u, v) in ((c, a), (b, c)):
        m.quad((x, y0, q), (u, y0, v), (u, y1, v), (x, y1, q), TRIM)
        # Raking cornice: a raised band whose lower edge stays parallel to the slope.
        m.quad((u, y0, v), (x, y0, q), (x, y0, q-.45), (u, y0, v-(.45 if v > z else 0)), TRIM)
        m.quad((x, y0, q-.45), (x, y0+.35, q-.45), (u, y0+.35, v-(.45 if v > z else 0)),
               (u, y0, v-(.45 if v > z else 0)), SHADE)
    m.tri((hw, y1, z), (-hw, y1, z), (0, y1, z+rise), BUFF)
    if m.detail:                      # a blank shield and two plain swags
        f = m.wall((-hw, y0+.35), (hw, y0+.35))
        f.panel(hw, z+.35, 1.35, 1.35, TRIM, .1)
        for q in (-1, 1):
            for j in range(4):
                u, v = 1.2+j*.55, 1.2+(j+1)*.55
                p = lambda t: z+.95-.35*sin(pi*(t-1.2)/2.2)
                m.beam(f.pt(hw+q*u, p(u), .08), f.pt(hw+q*v, p(v), .08), .09, TRIM, 4)
    # Britannia and her three companions, reduced to simple masses.
    y = F+.75
    m.box(0, y, z+rise-.75, 3.1, 1.5, 1.25, TRIM, bottom=False)
    for q in (-1, 1):
        m.box(q*2.1, y, z+rise-1.05, 1.1, 1.1, .85, TRIM, bottom=False)
    t = z+rise+.5
    n, rows = (9, 6) if m.detail else (5, 3)
    m.column(0, y+.15, t, .52, 1.75, TRIM, n, .32)
    m.ellipsoid(0, y+.1, t+1.95, .42, .32, .55, TRIM, n, rows)
    m.ellipsoid(0, y+.08, t+2.68, .2, .22, .27, TRIM, n, rows)
    for x, d in ((-.95, 0), (-.1, -.42), (.98, 0)):
        m.ellipsoid(x, y+d, t+.38, .5, .42, .45, TRIM, n, rows)
        m.ellipsoid(x, y+d, t+.92, .27, .25, .42, TRIM, n, rows)
        if m.detail:
            m.ellipsoid(x, y+d, t+1.42, .16, .17, .2, TRIM, 7, 5)
    hand = (-.72, y-.1, t+2.3)
    m.beam((-.3, y, t+2.1), hand, .11, TRIM, 5)
    m.wire((-.72, y-.1, t+.7), (-.72, y-.1, t+2.95), .04, IRON)
    m.wire((-.92, y-.1, t+2.95), (-.52, y-.1, t+2.95), .04, IRON)
    for x in (-.92, -.72, -.52):
        m.wire((x, y-.1, t+2.95), (x, y-.1, t+3.25), .035, IRON)
    m.wire((.05, y+1.1, z+.5), (.05, y+1.1, t+4.1), .05, "e5e2da")


def roof(m, ring):
    m.cap(ring, CORNICE, ROOF)
    # Low parapet, broken only where the front towers and pediment rise.
    path = grow(ring, -.02)
    for (a, b), (c, d) in zip(path, path[1:]+path[:1]):
        L = abs(c-a)+abs(d-b)
        if L < 1 or (b < F+1 and d < F+1 and abs((a+c)/2) < 28 and not 5.7 < abs((a+c)/2) < 8.6):
            continue
        f = m.wall((a, b), (c, d))
        f.box(L/2, CORNICE, L, .3, .95, TRIM, -.16)
    # Hall skylights and service blocks. Position and size are estimates.
    for x in (-10, 5):
        m.box(x, 1.2, CORNICE, 11.5, 4.6, .5, TRIM, bottom=False)
        e = [(x-5.5, -.9), (x+5.5, -.9), (x+5.5, 3.3), (x-5.5, 3.3)]
        m.prism(e, CORNICE+.5, CORNICE+1.65, glass("718991"),
                roof=[(x-4.4, 1.15), (x+4.4, 1.15), (x+4.4, 1.25), (x-4.4, 1.25)])
        if m.detail:
            for j in range(1, 6):
                u = x-5.5+j*11/6
                w = max(min(u, x+4.4), x-4.4)
                for y0 in (-.93, 3.33):
                    m.wire((u, y0, CORNICE+.53), (w, 1.2, CORNICE+1.69), .035, TRIM)
    m.box(26.4, 14.4, CORNICE, 5.3, 5.3, 3.1, BUFF, top=ROOF, bottom=False)
    m.box(26.4, 14.4, CORNICE+3.1, 5.8, 5.8, .5, TRIM, top=ROOF)
    m.column(21.6, 14.6, CORNICE, .95, 1.9, "4b4c4d", 12 if m.detail else 6)
    m.box(-22, 9, CORNICE, 4.2, 3.4, 2.5, BUFF, top=TRIM, bottom=False)
    if m.detail:
        for f in m.walls(rectangle(26.4, 14.4, 5.3, 5.3)):
            f.panel(2.65, CORNICE+1.1, 1.1, 1.4, PANE)
        for x in (12, 14.4, 16.8):
            m.box(x, 15.8, CORNICE, 1.7, 1.1, 1.2, metal("a9adab"), bottom=False)


def build(m):
    ring = outline()
    if m.detail:
        m.prism(grow(ring, .14), 0, .85, JOINT)
    m.prism(ring, 0, 7.6, BASE, cap=False)
    m.prism(ring, 7.6, CORNICE, BUFF, cap=False)
    # Two string courses and the main entablature.
    if m.detail:
        m.prism(grow(ring, .1), 7.55, 8.15, TRIM, roof=grow(ring, .12), cap=False)
    m.prism(grow(ring, .12), 8.15 if m.detail else 7.7, 8.5, TRIM, roof=grow(ring, .5))
    if m.detail:
        m.prism(grow(ring, .06), 13.86, 14.0, TRIM, roof=grow(ring, .2))
    m.prism(grow(ring, .1), 18.1, 19.15, TRIM, cap=False, bottom=m.detail)
    m.prism(grow(ring, .12), 19.15, 19.78, TRIM, roof=grow(ring, .72))

    faces = [m.wall((-W, F), (W, F)), m.wall((W, F), (W, B)), m.wall((-W, B), (-W, F))]
    for k, f in enumerate(faces):
        elevation(m, f, (FRONT, SIDE, SIDE[::-1])[k], k)
    # Plain service elevations at the rear, with no photographic evidence.
    for k, (a, b) in enumerate((((W, B), (-7, B)), ((-17.6, B), (-W, B)))):
        f = m.wall(a, b)
        n = int(f.length/3.7)
        for floor, (z, h) in enumerate(((1.4, 2.6), (9.4, 2.6), (14.8, 2.3))):
            for i in range(n):
                s = f.length*(i+.5)/n
                if m.detail:
                    f.panel(s, z-.1, 1.45, h+.2, TRIM, .05)
                f.panel(s, z, 1.15, h, pane(k+3, floor, i), .09)
    # Shallow rustication on the street sides. Dentils under the front cornice.
    if m.detail:
        for k, parts in ((0, FRONT), (1, SIDE), (2, SIDE[::-1])):
            s = 0
            for width, inset, kind in parts:
                g = Section(faces[k], -inset)
                if kind in ("tower", "link"):
                    for j in range(9):
                        for q in (.42, width-.42):
                            g.panel(s+q, 1.35+j*.66, .84 if kind == "tower" else .5, .06, JOINT, .03)
                s += width
        f = faces[0]
        for i in range(76):
            q = (i+.5)*f.length/76
            f.panel(q, 18.93, .3, .18, SHADE, .12)
    # Blank fascia on the M. G. Road front.
    faces[0].box(W, 7.0, 2*W+.3, .16, .92, SIGN, .55)

    for q in (-1, 1):
        tower(m, q*(W-2.65), F+2.65, 4.75)
        tower(m, q*10.85, F+2.4, 4.45)
    loggia(m, -W+5.1, -13.1)
    loggia(m, 13.1, W-5.1)
    pediment(m)
    for f, s in ((faces[1], 17.35), (faces[2], 17.35)):
        gable(m, f, s, CORNICE, 5.4, 1.5, .55)
    roof(m, ring)
    for x in (-26.6, -10.8, 0, 10.8, 26.6):
        m.light(x, F-1.1, 11.5, 7.5, "ffd8a2")
    m.light(W+1.1, -12, 11.5, 7, "ffd8a2")
