"""A Greek cross in limestone. Ten Ionic columns face south, a notched drum
carries four lunettes, and stepped rings lead up to a shallow stone dome.
Local +Y is campus north. The origin lies under the dome at terrace level.
"""
from math import cos, pi, sin, sqrt, tau
from art import ashlar, circle, edges, glass, lit, metal, rectangle, warm
from details import hip

PLACE = dict(name="Low Memorial Library", at=[-73.9618364, 40.8082313], angle=-29,
             group="landmark", detail=64, view=[0, -6, 15, 18.45, 57, 4],
             anchor=[0, 0, 43], replace=[[0, 0, 8, 8]])

LIME = ashlar("ddd4c3")
SMOOTH = "ded5c5"
TRIM = "e6ddcb"
SHADE = "b5aa97"
GRANITE = ashlar("cbc5ba")
STEP = "d3cec4"
RISER = "aaa59b"
ROOF = "d3d2c9"
COPPER = metal("83a294")
TILE = "c3bcae"
SHELL = ashlar("c0b8a9")
PANE = glass("46535b")
ROOM = warm("8f7a58")
IRON = metal("37403e")
BRONZE = metal("5d8a7c")

A, L, N, S = 17.2, 29.9, 30.2, -29.9    # arm half width, then the four ends
BASE, FRIEZE, CORNICE, TOP = 3.75, 14.4, 17.0, 21.25
CROSS = [(-A, S), (A, S), (A, -21.2), (21.3, -A), (L, -A), (L, A), (21.3, A), (A, 21.2),
         (A, N), (-A, N), (-A, 21.2), (-21.3, A), (-L, A), (-L, -A), (-21.3, -A), (-A, -21.2)]
PORCH = 14.95                           # clear half width behind the columns
BACK = -25.6                            # recessed entrance wall
DRUM = [(-10, -16.9), (10, -16.9), (10, -14.7), (14.7, -10), (16.9, -10), (16.9, 10),
        (14.7, 10), (10, 14.7), (10, 16.9), (-10, 16.9), (-10, 14.7), (-14.7, 10),
        (-16.9, 10), (-16.9, -10), (-14.7, -10), (-10, -14.7)]


def grow(ring, d):
    """Offset a counterclockwise outline whose corners may turn either way."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (p, q) = ring[i-1], ring[(i+1) % len(ring)]
        u, v = x-a, y-b
        s, t = p-x, q-y
        k, l = sqrt(u*u+v*v), sqrt(s*s+t*t)
        n1, n2 = (v/k, -u/k), (t/l, -s/l)
        f = d/(1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((x+f*(n1[0]+n2[0]), y+f*(n1[1]+n2[1])))
    return out


def ledge(m, ring, z, top, out, paint, inner=0):
    """A projecting course, open where it meets the wall."""
    outer = grow(ring, out)
    core = grow(ring, inner)
    m.sides(outer, z, outer, top, paint)
    for (a, b), (c, d) in zip(edges(core), edges(outer)):
        m.quad((*a, top), (*c, top), (*d, top), (*b, top), paint)
        if m.detail:
            m.quad((*b, z), (*d, z), (*c, z), (*a, z), SHADE)


def cresting(m, ring, z, step=1.3, size=.42, ends=False):
    """Blank palmette tiles along the eaves. The middle of each front stays plain."""
    if not m.detail:
        return
    for w in m.walls(ring):
        n = max(1, round(w.length/step))
        for i in range(n):
            s = w.length*(i+.5)/n
            if ends and w.length > 30 and abs(s-w.length/2) < (15.9 if w.a[1] < -25 else 10.9):
                continue
            a, b, c, d = (w.pt(s+u, z, v) for u, v in ((-size/2, 0), (size/2, 0), (size/2, -.3), (-size/2, -.3)))
            t, k = w.pt(s, z+.5, -.05), w.pt(s, z+.5, -.25)
            m.tri(a, b, t, TRIM)
            m.tri(c, d, k, TRIM)
            m.quad(b, c, k, t, TRIM)
            m.quad(d, a, t, k, TRIM)


def opening(w, s, z, width, h, seed, hood=False):
    """A deep-looking sash with a stone surround. Rooms stay lit at a distance."""
    pane = ROOM if seed % 7 == 0 else PANE
    if w.model.detail:
        w.panel(s, z-.28, width+.72, h+.62, TRIM, .06)
        w.panel(s, z, width, h, pane, .1)
        w.panel(s, z+h*.5, width, .13, IRON, .13)
        w.panel(s, z, .09, h, IRON, .13)
        w.box(s, z-.42, width+.95, .34, .22, TRIM, .12)
        if hood:
            w.box(s, z+h+.55, width+1.5, .62, .34, TRIM, .28)
            for t in (-1, 1):
                w.box(s+t*(width/2+.5), z+h-.25, .3, .42, .8, SMOOTH, .18)
    else:
        w.panel(s, z, width, h, pane, .08)


def stack(w, s, seed, width=1.75):
    """One bay of a side elevation, basement to attic."""
    if w.model.detail:
        w.panel(s, .85, 1.5, 1.45, IRON, .32)
    opening(w, s, 5.0, width, 3.5, seed, True)
    opening(w, s, 10.4, width, 2.7, seed+2)
    opening(w, s, 18.0, width-.25, 2.0, seed+4)


def pilaster(w, s, z=BASE, top=FRIEZE, width=1.45):
    if not w.model.detail:
        w.panel(s, z, width, top-z, TRIM, .3)
        return
    w.box(s, z, width, .42, top-z, SMOOTH, .19)
    if w.model.detail:
        w.box(s, z, width+.32, .62, .45, TRIM, .27)
        w.box(s, top-.62, width+.3, .6, .62, TRIM, .27)


def end(m, w, seed):
    """North, east and west fronts with five tall lights between pilasters."""
    c = w.length/2
    for i in range(6):
        pilaster(w, c+(i-2.5)*3.85)
    for i in range(5):
        s = c+(i-2)*3.85
        w.panel(s, 7.9, 2.15, 5.8, PANE, .08)
        if m.detail:
            for t in (-1, 1):
                w.panel(s+t*.38, 7.9, .08, 5.8, SHADE, .12)
            for j in range(1, 6):
                w.panel(s, 7.9+j*.97, 2.15, .08, SHADE, .12)
            w.panel(s, 7.62, 2.5, .26, TRIM, .16)
            w.panel(s, 5.2, .6, 1.45, PANE, .1)
            w.panel(s, .85, 1.5, 1.45, IRON, .32)
    for t in (-1, 1):
        stack(w, c+t*13.0, seed+t)
        pilaster(w, c+t*(c-.78))
    # The middle breaks forward above the order, then closes with a plain attic.
    w.box(c, 16.1, 22.4, 1.0, .95, TRIM, .85, top=SHADE)
    w.box(c, CORNICE, 21.2, .5, 4.95, SMOOTH, .2, top=ROOF)


def lunette(m, w, light):
    c, z, r, n = w.length/2, 22.0, 6.3, 20 if m.detail else 8
    pt = lambda t, k, out: w.pt(c+k*cos(t), z+k*sin(t), out)
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        m.tri(pt(0, 0, .08), pt(a, r, .08), pt(b, r, .08), light)
        m.quad(pt(a, r, .28), pt(a, r+.75, .28), pt(b, r+.75, .28), pt(b, r, .28), TRIM)
        if m.detail:
            m.quad(pt(a, r+.75, .28), pt(a, r+.75, 0), pt(b, r+.75, 0), pt(b, r+.75, .28), SHADE)
    if m.detail:
        for i in range(1, 8):
            x = -r+i*r/4
            w.panel(c+x, z, .16 if i % 2 else .3, sqrt(r*r-x*x), SMOOTH, .15)
        for h in (1.9, 3.8):
            w.panel(c, z+h, 2*sqrt(r*r-h*h), .16, SMOOTH, .15)
        w.box(c, z+r, .95, .6, 1.0, TRIM, .3)


def ionic(m, x, y):
    """Fluted shaft with entasis, an attic base and paired scrolls."""
    z, top, n = BASE, FRIEZE, 32 if m.detail else 7
    if not m.detail:
        m.column(x, y, z, .74, top-z, SMOOTH, n, .64, cap=False)
        m.box(x, y, top-.7, 1.9, 1.5, .7, TRIM, top=False, bottom=False)
        return
    m.box(x, y, z, 1.92, 1.92, .22, TRIM, bottom=False)
    m.lathe(x, y, [(.94, z+.22), (.96, z+.4), (.8, z+.52), (.86, z+.66), (.74, z+.74)], TRIM, 16)
    def shaft(r):
        return [(x+q*cos(tau*i/n), y+q*sin(tau*i/n))
                for i in range(n) for q in (r*(.93 if i % 2 else 1),)]
    rings = [(.73, z+.74), (.725, z+4), (.63, top-.78)]
    for (r, a), (q, b) in zip(rings, rings[1:]):
        m.sides(shaft(r), a, shaft(q), b, SMOOTH)
    m.column(x, y, top-.78, .66, .3, TRIM, 16, .8, cap=False)
    m.box(x, y, top-.48, 1.8, 1.42, .3, TRIM)
    m.box(x, y, top-.18, 1.66, 1.66, .18, TRIM)
    for s in (-1, 1):
        cx, cz = x+s*.83, top-.62
        m.beam((cx, y-.76, cz), (cx, y+.76, cz), .35, TRIM, 10)
        for side in (-1, 1):
            rim = [(cx+.35*cos(tau*i/10), y+side*.76, cz+.35*sin(tau*i/10)) for i in range(10)]
            for p, q in edges(rim):
                m.tri((cx, y+side*.82, cz), *((p, q) if side < 0 else (q, p)), TRIM)


def standard(m, x, y, z):
    """Bronze lamp cluster on each cheek wall."""
    m.box(x, y, z, 1.0, 1.0, .4, BRONZE)
    if m.detail:
        m.lathe(x, y, [(.42, z+.4), (.26, z+.75), (.36, z+1.5), (.24, z+2.2), (.55, z+2.65),
                       (.6, z+2.8)], BRONZE, 10)
        for px, py in circle(x, y, .48, 5):
            m.ellipsoid(px, py, z+2.8, .19, .19, .42, lit("ffdc9d"), 6, 4)
    else:
        m.column(x, y, z+.4, .32, 2.3, BRONZE, 5)
    m.ellipsoid(x, y, z+2.95, .24, .24, .5, lit("ffdc9d"), 6, 4)
    m.light(x, y, z+3.2, 4.2, "e8a860", True)


def porch(m):
    # Entrance wall, reveals, floor and soffit of the recessed colonnade.
    w = m.wall((-PORCH, BACK), (PORCH, BACK))
    w.panel(PORCH, BASE, 2*PORCH, FRIEZE-BASE, LIME, 0)
    for x, a, b in ((-PORCH, S, BACK), (PORCH, BACK, S)):
        m.quad((x, a, BASE), (x, b, BASE), (x, b, FRIEZE), (x, a, FRIEZE), LIME)
    deck = [(-A, -32.6), (A, -32.6), (A, S), (PORCH, S), (PORCH, BACK),
            (-PORCH, BACK), (-PORCH, S), (-A, S)]
    m.cap(deck, BASE, STEP)
    m.quad((-PORCH, BACK, FRIEZE), (PORCH, BACK, FRIEZE), (PORCH, S, FRIEZE),
           (-PORCH, S, FRIEZE), SHADE)
    for k, x in enumerate((-11.6, -8.3, -5.0, 5.0, 8.3, 11.6)):
        opening(w, PORCH+x, 4.9, 1.6, 3.3, 3*k+1)
        opening(w, PORCH+x, 10.3, 1.6, 2.6, 3*k+4)
    w.box(PORCH, BASE, 4.6, .5, 7.4, TRIM, .22)
    w.box(PORCH, BASE+7.4, 5.4, .95, .45, TRIM, .42)
    w.panel(PORCH, BASE, 2.7, 6.3, glass("30332f"), .5)
    w.panel(PORCH, BASE+4.5, 2.7, 1.7, ROOM, .53)
    w.panel(PORCH, 12.1, 3.0, 1.35, ROOM, .06)
    if m.detail:
        for x in (-1.35, 0, 1.35):
            w.panel(PORCH+x, BASE, .13, 6.3, metal("6c6142"), .56)
        for z in (1.6, 3.1, 4.5):
            w.panel(PORCH, BASE+z, 2.7, .12, metal("6c6142"), .56)
        for x in (-3.4, 3.4):
            w.box(PORCH+x, 7.5, .32, .5, .6, lit("ffd691"), .35)
    for x in (-3.4, 3.4):
        m.light(x, BACK-.8, 7.8, 7, "ffc983")
    for i in range(10):
        ionic(m, (i-4.5)*3.27, -31.0)

    # Entablature over the columns and the blank attic that hides the drum.
    m.box(0, -30.5, FRIEZE, 32.2, 2.5, 1.75, SMOOTH, top=False)
    m.box(0, -30.75, 16.15, 33.4, 3.5, .35, SHADE, top=False)
    m.box(0, -30.9, 16.5, 34.0, 3.8, .5, TRIM)
    m.box(0, -30.4, CORNICE, 31.6, 2.6, 4.3, LIME, top=False, bottom=False)
    m.box(0, -30.4, 21.3, 32.1, 3.0, .45, TRIM, top=ROOF)
    front = m.wall((-15.8, -31.7), (15.8, -31.7))
    if m.detail:
        m.box(0, -30.5, FRIEZE+.55, 32.4, 2.66, .12, TRIM)
        m.box(0, -30.5, CORNICE+.05, 32, 3.0, .4, TRIM)
        for s in (4.9, 26.7):
            front.panel(s, 17.6, .16, 3.5, SHADE, .06)
        for i in range(49):
            m.box((i-24)*.68, -32.0, 15.87, .34, .55, .28, TRIM)

    # The broad granite flight and the two level cheek blocks.
    y0, run, n = -32.6, 10.9, 22 if m.detail else 5
    for j in range(n):
        a, b = y0-run*j/n, y0-run*(j+1)/n
        z, q = BASE*(1-j/n), BASE*(1-(j+1)/n)
        m.quad((-13.4, a, q), (-13.4, b, q), (13.4, b, q), (13.4, a, q), STEP)
        m.quad((-13.4, a, q), (13.4, a, q), (13.4, a, z), (-13.4, a, z), RISER)
    for s in (-1, 1):
        m.box(s*14.9, -38.1, -1.2, 3.0, 11.0, 4.6, GRANITE)
        m.box(s*14.9, -38.1, 3.4, 3.25, 11.25, .28, TRIM)
        m.box(s*16.8, -31.25, -1.2, .8, 2.7, 4.95, GRANITE)
        standard(m, s*14.9, -42.2, 3.68)
    if m.detail:
        for x in (-4.4, 4.4):
            m.wire((x, y0, BASE+.95), (x, y0-run, .95), .045, BRONZE)
            for j in range(7):
                t = j/6
                m.wire((x, y0-run*t, BASE*(1-t)), (x, y0-run*t, BASE*(1-t)+.95), .04, BRONZE)


def dome(m):
    m.sides(DRUM, 21, DRUM, 29.2, LIME)
    for z, top, out, paint in ((21.0, 21.75, .22, TRIM), (28.95, 29.3, .25, TRIM),
                               (29.95, 30.75, .85, TRIM)):
        ledge(m, DRUM, z, top, out, paint)
    m.sides(DRUM, 29.2, DRUM, 30.75, SMOOTH)
    m.cap(DRUM, 30.55, "aeb0a4")
    cresting(m, grow(DRUM, .72), 30.75, 1.15)
    for i, w in enumerate(m.walls(DRUM)):
        if w.length > 15:
            lunette(m, w, PANE)
        if m.detail:
            n = max(2, round(w.length/.95))
            for j in range(n):
                w.box(w.length*(j+.5)/n, 29.5, .42, .5, .45, TRIM, .25)
    # Measured rings, then a shallow spherical cap.
    n = 64 if m.detail else 26
    m.column(0, 0, 30.55, 15.75, 2.5, SHELL, n, cap=False)
    z, r = 33.05, 15.75
    rings = ((15.0, 33.5), (14.3, 34.0), (13.6, 34.6), (12.9, 35.15), (12.3, 35.7), (11.9, 36.1))
    for nr, nz in rings if m.detail else rings[1::2]:
        for a, b in zip(circle(0, 0, r, n), circle(0, 0, r, n)[1:]+circle(0, 0, r, n)[:1]):
            k = nr/r
            m.quad((*a, z), (*b, z), (b[0]*k, b[1]*k, z+.03), (a[0]*k, a[1]*k, z+.03), "cdc6b8")
        m.column(0, 0, z+.03, nr, nz-z-.03, "aba495", n, cap=False)
        z, r = nz, nr
    R, rows = 15.7, 9 if m.detail else 5
    centre = 41.55-R
    prof = [(r*(1-i/rows), centre+sqrt(R*R-(r*(1-i/rows))**2)) for i in range(rows)]
    prof[0] = (r, z)
    m.lathe(0, 0, prof+[(.55, 41.53)], TILE, n)
    m.column(0, 0, 41.45, .6, .3, SHADE, 12)


def roofs(m):
    # Low ridges on the arms. The north arm carries a flat plant terrace.
    m.cap(CROSS, TOP, ROOF)
    for x, y, w, d in ((23.2, 0, 11.4, 32.6), (-23.2, 0, 11.4, 32.6), (0, -23.0, 31.8, 11)):
        hip(m, x, y, TOP+.02, w, d, .8, ROOF)
    m.box(-1, 23.3, TOP, 21, 11.5, 1.25, ROOF, bottom=False)
    # Hipped roof lights and raised housings where the survey reports them.
    for x, y, w, d in ((16, 17.4, 3.4, 3.2), (-14.4, 17.7, 3.0, 3.0), (16, -18.4, 3.2, 3.2),
                       (-14.4, -18.4, 3.0, 3.0), (20.2, -12.6, 2.6, 2.6), (14.2, 23.6, 2.4, 2.6),
                       (-24.2, .8, 2.3, 3.4), (-20.2, 11.6, 2.4, 2.4)):
        m.box(x, y, TOP, w, d, .85, SMOOTH, bottom=False)
        hip(m, x, y, TOP+.85, w+.15, d+.15, .75, glass("626968"))
    if m.detail:
        for x, y, w, d in ((-6, 24, 4.2, 2.4), (-4.2, 21, 3.4, 1.8), (1.2, 25.5, 4.4, 2.3), (1, 22.7, 3.0, 1.8)):
            m.box(x, y, 22.5, w, d, .85, metal("8c8b80"), bottom=False)
            for k in range(3):
                m.box(x+(k-1)*w*.31, y, 23.35, w*.2, d*.7, .14, metal("5f6864"), bottom=False)
    # Verdigris gutter inside the parapet and around the drum.
    inner = grow(CROSS, -.5)
    for (a, b), (c, d) in zip(edges(inner), edges(CROSS)):
        m.quad((*c, 21.6), (*d, 21.6), (*b, 21.6), (*a, 21.6), COPPER)
        m.quad((*b, TOP), (*a, TOP), (*a, 21.6), (*b, 21.6), COPPER)


def build(m):
    # A plinth, three upper walls and an open south front.
    plinth = grow(CROSS, .3)
    m.sides(plinth, -1.2, plinth, BASE, GRANITE)
    ledge(m, plinth, BASE-.3, BASE, .12, TRIM, -.3)
    walls = m.walls(CROSS)
    for i, w in enumerate(walls):
        if i:
            w.panel(w.length/2, BASE, w.length, 21.6-BASE, LIME, 0)
        else:
            for s in (1, -1):
                c = w.length/2+s*(A+PORCH)/2
                w.panel(c, BASE, A-PORCH, FRIEZE-BASE, LIME, 0)
                pilaster(w, c+s*.2, width=1.35)
            w.panel(w.length/2, FRIEZE, w.length, 21.6-FRIEZE, LIME, 0)
    ledge(m, CROSS, 16.15, CORNICE, .62, TRIM)
    if m.detail:
        ledge(m, CROSS, FRIEZE, FRIEZE+.35, .18, TRIM)
        ledge(m, CROSS, 9.45, 9.7, .1, TRIM)
    ledge(m, CROSS, 21.05, 21.6, .32, TRIM)
    cresting(m, [*grow(CROSS, .2)[1:], grow(CROSS, .2)[0]], 21.6, ends=True)

    for i, seed in ((4, 6), (8, 2), (12, 5)):
        end(m, walls[i], seed)
    # Returns and the canted walls between the arms.
    for i in (1, 2, 3, 5, 6, 7, 9, 10, 11, 13, 14, 15):
        w = walls[i]
        stack(w, w.length/2, 3*i+1, 1.6)
        if i % 4 == 1:
            pilaster(w, .78)
        if i % 4 == 3:
            pilaster(w, w.length-.78)
    porch(m)
    roofs(m)
    dome(m)
