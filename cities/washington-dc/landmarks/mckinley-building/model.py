"""Marble L with a copper-domed corner rotunda and a green glass-and-panel infill."""
from math import cos, sin, pi, radians, hypot
from art import ashlar, shingle, metal, glass, warm, circle

# Local +x follows the southwest front toward the rotunda, +y the southeast front.
PLACE = dict(
    name='McKinley Building',
    at=[-77.08947415620247, 38.936282708100556],
    angle=-33.8,
    group='landmark',
    order=140,
    detail=58,
    # Tight L-shaped roofline from the survey, a little inside the outer walls.
    replace=[[(-23, -18.6), (10, -18.6), (19, -9), (19.3, 23.8), (1, 23.8),
              (0, 19.2), (-6.5, 22), (-10, 22), (-11, 19.2), (-18.4, 19.2),
              (-18.4, 3.4), (-15.7, -.8), (-23, -.8)]],
    view=[0, -1, 7.5, 19.1, 57, -40],
)

marble = ashlar("dcdcd9")
gray = ashlar("bfc2c4")
pale = ashlar("d3d2cc")
trim = "ebe9e3"
shade = "aaa9a5"
slate = shingle("777b78")
copper = metal("6f9c8d")
rib = metal("88b5a4")
bronze = metal("486e65")
green = "57b093"
greenfin = "78c9ac"
etched = "8fd0ba"
mull = metal("a9afb0")
roofing = "77756a"
panes = [glass("40515a"), glass("4a5c64"), glass("384850")]
glow_pane = warm("7e7360")

EAVE, WALL = 12.3, 11.1
RIDGE = 16.8
RX, RY = 12.41, -11.53   # centre fitted to the surveyed rotunda arc


def pane(i, floor, salt):
    """The same rooms are occupied at both levels of detail."""
    k = (i*7+floor*5+salt*11) % 13
    return glow_pane if k in (2, 9) else panes[k % 3]


def bay(m, w, s, i, salt):
    """One tall rectangular window under an arch, on a raised basement."""
    w.panel(s, 2.5, 1.32, 2.95, pane(i, 0, salt), .05)
    w.arch(s, 6.75, 1.36, 2.85, pane(i, 1, salt), .05, 8 if m.detail else 3)
    if not m.detail:
        return
    w.panel(s, .35, 1.2, .62, panes[2], .23)
    w.box(s, 2.3, 1.65, .24, .2, trim, .1)
    w.panel(s, 3.93, 1.32, .09, "4d5558", .075)
    w.panel(s, 7.98, 1.36, .09, "4d5558", .075)
    # Archivolt: a raised half ring with a lit underside.
    z, n = 8.92, 8
    for j in range(n):
        a, b = pi*j/n, pi*(j+1)/n
        def at(r, t, out):
            return w.pt(s+r*cos(t), z+r*sin(t), out)
        m.quad(at(.72, a, .24), at(1.08, a, .24), at(1.08, b, .24), at(.72, b, .24), trim)
        m.quad(at(1.08, a, .02), at(1.08, b, .02), at(1.08, b, .24), at(1.08, a, .24), trim)
        m.quad(at(.72, b, .02), at(.72, a, .02), at(.72, a, .24), at(.72, b, .24), shade)
    w.box(s, 9.6, .34, .42, .72, trim, .2)


def pier(m, w, s, width, out=.0, top=8.72):
    """A shallow pilaster with its impost block."""
    if not m.detail:
        w.panel(s, 1.75, width, top-1.45, trim, .2)
        return
    w.box(s, 1.75, width, .5, top-1.75, marble, out)
    if m.detail:
        w.box(s, top, width+.24, .72, .3, trim, out)
        w.box(s, 1.75, width+.16, .66, .3, trim, out)


def bays(m, w, a, b, n, salt, ends=True):
    pitch = (b-a)/n
    for i in range(n):
        bay(m, w, a+(i+.5)*pitch, i, salt)
    for i in range(0 if ends else 1, n+1 if ends else n):
        pier(m, w, a+i*pitch, .55)


def corner(m, w, s, width=1.7):
    m.box(*w.xy(s, .06), 1.5, width, .9, WALL-2.2, marble, w.angle, top=False, bottom=False)
    if m.detail:
        for z, k in ((1.5, .3), (8.95, .16), (9.55, .3)):
            w.box(s, z, width+k, 1.0+k, .34, trim, .06)


def cornice(m, w, a, b):
    """Entablature in three offsets, each with one owner per face."""
    mid, long = (a+b)/2, b-a
    if m.detail:
        w.box(mid, WALL-.35, long, .3, .3, trim, .1)
        w.box(mid, 11.45, long+.1, .7, .35, trim, .2)
    w.box(mid, 11.8, long+.5, 1.1, .5, trim, .28, top="a9aaa6")
    w.box(mid, -3.5, long+.15, .4, 5.0, gray, .0)
    if m.detail:
        w.box(mid, 1.5, long+.2, .62, .22, trim, .05)
        n = round(long/.62)
        for i in range(n):
            w.box(a+(i+.5)*long/n, 11.22, .3, .4, .22, trim, .24)


def fronts(m):
    m.prism([(-23.3, -18.8), (11, -18.8), (11, -9.5), (.95, -9.5), (.95, -.65), (-23.3, -.65)],
            -3.5, WALL+.8, marble, cap=False)
    m.prism([(.95, -9.5), (19.35, -9.5), (19.35, 23.95), (.95, 23.95)],
            -3.5, WALL+.8, marble, cap=False)
    # Southwest: a two-bay end, seven bays, then one bay by the rotunda.
    w = m.wall((-23.3, -18.8), (10.3, -18.8))
    corner(m, w, .95); corner(m, w, 9.0, 1.5); corner(m, w, 29.3, 1.3); corner(m, w, 33.0, 1.1)
    bays(m, w, 2.35, 7.75, 2, 1); bays(m, w, 10.2, 28.2, 7, 2); bays(m, w, 30.1, 32.3, 1, 3, False)
    cornice(m, w, 0, 33.6)
    # Southeast mirrors it about the rotunda.
    w = m.wall((19.35, -9.1), (19.35, 23.95))
    corner(m, w, .55, 1.1); corner(m, w, 4.2, 1.3); corner(m, w, 24.05, 1.5); corner(m, w, 32.1)
    bays(m, w, 1.2, 3.4, 1, 4, False); bays(m, w, 5.3, 22.9, 7, 5); bays(m, w, 25.3, 30.7, 2, 6)
    cornice(m, w, 0, 33.05)
    # The two five-bay wing ends.
    for a, b, salt in (((19.35, 23.95), (.95, 23.95), 7), ((-23.3, -.65), (-23.3, -18.8), 8)):
        w = m.wall(a, b)
        corner(m, w, .95); corner(m, w, w.length-.95)
        bays(m, w, 2.25, w.length-2.25, 5, salt)
        cornice(m, w, 0, w.length)
    # Return walls stop where the new building begins.
    w = m.wall((-15.4, -.65), (-23.3, -.65))
    corner(m, w, 6.95); bays(m, w, .7, 5.7, 2, 9)
    cornice(m, w, 0, 7.9)
    w = m.wall((.95, 23.95), (.95, 16.3))
    corner(m, w, .95); bays(m, w, 2.2, 7.2, 2, 10)
    cornice(m, w, 0, 7.65)


def roofs(m):
    z = EAVE
    a, c, d, f = (-23.6, -19.1), (19.65, 24.25), (.65, 24.25), (-23.6, -.35)
    p, q, r = (-14.2, -9.72, RIDGE), (10.15, -9.6, RIDGE), (10.15, 14.8, RIDGE)
    up = lambda v: (*v, z)
    m.tri(up(f), up(a), p, slate)
    # Stop the outer corner beneath the dome so it stays inside the round cornice.
    b1, b2, hip = (11.8, -19.1), (19.65, -11.25), (15.73, -15.16, 14.2)
    m.quad(up(a), up(b1), q, p, slate)
    m.tri(up(b1), hip, q, slate)
    m.quad(up(b2), up(c), r, q, slate)
    m.tri(hip, up(b2), q, slate)
    m.tri(up(c), up(d), r, slate)
    # The inner slopes give way to the top floor and its open terrace.
    m.tri(up(d), (.65, 14.8, z), r, slate)
    m.tri((-14.2, -.35, z), up(f), p, slate)
    valley = (5.94, -5.5, 14.81)
    m.quad((5.94, 14.8, 14.81), valley, q, r, slate)
    m.quad(valley, (-14.2, -5.5, 14.81), p, q, slate)
    for u, v in ((p, q), (q, r), (p, up(a)), (p, up(f)), (r, up(c)), (r, up(d))):
        lift = lambda t: (t[0], t[1], t[2]+.06)
        m.beam(lift(u), lift(v), .2, rib, 4)


def ring_band(m, z, h, r, tint, n, r0=0):
    m.column(RX, RY, z, r, h, tint, n, cap=tint, phase=pi/n)


def rotunda(m):
    n = 40 if m.detail else 16
    deg = lambda t, r: (RX+r*cos(radians(t)), RY+r*sin(radians(t)))
    # Stone podium and the round steps in front of it.
    ring_band(m, -3.5, 4.7, 7.5, gray, n)
    for k in range(4 if m.detail else 2):
        q = k if m.detail else 2*k
        fan = [deg(-105+i*12, 8.0+.42*(4-q)) for i in range(11)]
        m.prism(fan+[(RX, RY)], -3.4, .25+.26*q, "d7d1c5")
    # The concave entrance wall behind the columns.
    back = [deg(20-13*i, 4.7) for i in range(11)]
    for i, (a, b) in enumerate(zip(back, back[1:])):
        w = m.wall(b, a)
        m.quad(w.pt(0, 1.2), w.pt(w.length, 1.2), w.pt(w.length, 9.3), w.pt(0, 9.3), marble)
    for t, i in ((-73, 0), (-45, 1), (-17, 2)):
        x, y = deg(t, 4.72)
        u, v = -sin(radians(t)), cos(radians(t))
        w = m.wall((x-u*1.1, y-v*1.1), (x+u*1.1, y+v*1.1))
        w.arch(1.1, 6.2, 1.5, 2.75, pane(i, 1, 12), .1, 8 if m.detail else 4)
        if t == -45:
            w.box(1.1, 1.2, 2.5, .3, 4.1, trim, .1)
            w.panel(1.1, 1.25, 1.65, 2.75, glow_pane, .3)
            w.panel(1.1, 4.15, 1.75, .8, "c9c9c4", .3)
            w.box(1.1, 5.3, 2.9, .7, .3, trim, .2)
            if m.detail:
                w.panel(1.1, 1.25, .1, 2.75, mull, .33)
        else:
            w.panel(1.1, 2.4, 1.3, 2.7, pane(i, 0, 12), .1)
    # Freestanding Tuscan columns.
    for t in (-90, -60, -30, 0):
        x, y = deg(t, 6.75)
        a = radians(t)
        m.box(x, y, 1.0, 1.6, 1.6, .95, pale, a)
        m.column(x, y, 1.95, .6, 6.55, marble, 14 if m.detail else 7, .5, cap=False)
        if m.detail:
            m.column(x, y, 1.95, .76, .24, trim, 14)
            m.lathe(x, y, [(.5, 8.35), (.76, 8.6), (.76, 8.72)], trim, 14)
        m.box(x, y, 8.72, 1.55, 1.55, .4, trim, a)
    # Deep circular entablature.
    m.cap([p for p in circle(RX, RY, 7.4, n, pi/n)][::-1], 9.1, "c9c8c2")
    m.column(RX, RY, 9.1, 7.4, 2.2, marble, n, cap=False, phase=pi/n)
    m.column(RX, RY, 10.05, 7.5, .22, trim, n, phase=pi/n)
    ring_band(m, 11.3, .5, 7.7, trim, n)
    ring_band(m, 11.8, .5, 8.05, trim, n)
    if m.detail:
        for i in range(44):
            t = -110+i*130/43
            m.box(*deg(t, 7.6), 11.08, .34, .28, .22, trim, radians(t))
    # Attic blocks where the rotunda meets each wing.
    for x, y, w, d in ((4.9, -17.55, 3.2, 2.5), (18.05, -4.1, 2.5, 3.2)):
        m.box(x, y, EAVE, w, d, 1.75, marble, top="c3c3be")
        m.box(x, y, EAVE+1.75, w+.4, d+.4, .3, trim, top="b9b9b4")
    # Copper drum, ribs and wreathed crown.
    ring_band(m, EAVE, .85, 6.95, bronze, n)
    r0, z0, rise = 6.6, EAVE+.85, 5.75
    stop = 1.24
    steps = 7 if m.detail else 4
    prof = [(r0*cos(stop*i/steps), z0+rise*sin(stop*i/steps)) for i in range(steps+1)]
    m.lathe(RX, RY, prof, copper, 36 if m.detail else 16)
    for i in range(12):
        t = radians(i*30+15)
        pts = [(RX+(r+.05)*cos(t), RY+(r+.05)*sin(t), z) for r, z in
               (prof if m.detail else prof[::2])]
        for u, v in zip(pts, pts[1:]):
            m.beam(u, v, .24, rib, 4)
    if m.detail:
        for i in range(12):
            t = radians(i*30)
            # Little pedimented vents, then blank round panels above.
            x, y = RX+6.5*cos(t), RY+6.5*sin(t)
            m.box(x, y, z0-.1, .7, 1.15, 1.15, bronze, t)
            m.box(x, y, z0+1.05, .85, 1.45, .22, rib, t)
            s = .66
            r, z = r0*cos(s)+.12, z0+rise*sin(s)+.06
            nx, nz = cos(s)*rise, sin(s)*r0
            k = hypot(nx, nz); nx, nz = nx/k, nz/k
            c = (RX+r*cos(t), RY+r*sin(t), z)
            disk = []
            for j in range(10):
                u, v = .78*cos(j*pi/5), .78*sin(j*pi/5)
                disk.append((c[0]-u*sin(t)-v*nz*cos(t), c[1]+u*cos(t)-v*nz*sin(t), c[2]+v*nx))
            for j in range(10):
                m.tri(c, disk[j], disk[(j+1) % 10], rib)
    zt, rt = prof[-1][1], prof[-1][0]
    k = 20 if m.detail else 12
    m.lathe(RX, RY, [(rt+.35, zt-.15), (rt+.35, zt+.2), (rt-.1, zt+.4), (rt-.1, zt+.85),
                     (rt+.3, zt+1.05), (rt+.3, zt+1.2)], bronze, k)
    m.column(RX, RY, zt+1.1, rt+.3, .1, bronze, k, cap="a4ada5")
    if m.detail:
        for x, y in circle(RX, RY, rt+.12, 16):
            m.column(x, y, zt+1.2, .2, .34, bronze, 5, .08)


def panels(m, w, windows, plates, z=5.1, top=11.35):
    """Shadow-line green cladding, ribbon windows and blank glass plates."""
    L = w.length
    for i, (a, b, on) in enumerate(windows):
        w.panel((a+b)/2, 7.45, b-a, 1.65, glow_pane if on else panes[i % 3], .07)
        if m.detail:
            for s in (a, b):
                w.panel(s, 7.45, .1, 1.65, mull, .1)
    if not m.detail:
        return
    for j in range(14):
        h = z+.12+j*.46
        spans = [(0, L)]
        if 7.2 < h < 9.15:
            spans, s = [], 0
            for a, b, _ in windows:
                spans.append((s, a-.08)); s = b+.08
            spans.append((s, L))
        for a, b in spans:
            if b-a > .25:
                w.box((a+b)/2, h, b-a, .16, .07, greenfin, .08)
    for s, h, wd, ht in plates:
        w.panel(s, h, wd, ht, etched, .26)


def addition(m):
    # Curved lobby glazing below the overhang, carried below the sloping grade.
    curve = [(-10.2-6.6*sin(t), 12.2+6.6*cos(t)) for t in [i*pi/16 for i in range(9)]]
    base = curve+[(-16.8, 8), (-15.4, 8), (-15.4, -.6), (.9, -.6), (.9, 17.4), (-10.2, 17.4)]
    for i, (a, b) in enumerate(zip(base[:12], base[1:12])):
        w = m.wall(a, b)
        w.panel(w.length/2, -3.5, w.length, 8.6, glass("6b8788"), 0)
        cells = max(1, round(w.length/1.45))
        for j in range(cells):
            s = (j+.5)*w.length/cells
            if (i+j) % 3 == 1:
                w.panel(s, 1.35, w.length/cells-.12, 2.7, warm("a79a7b"), .03)
            if m.detail:
                w.panel(j*w.length/cells, -3.5, .1, 8.6, mull, .07)
        if m.detail:
            for z in (-1.9, 1.05, 4.2):
                w.panel(w.length/2, z, w.length, .11, mull, .06)
    # Recessed entry between tower and northeast wing.
    w = m.wall((.95, 18.6), (-6, 18.6))
    w.panel(w.length/2, -.5, w.length, 5.6, glass("60787b"), 0)
    w.panel(2.5, .9, 2.3, 2.6, warm("a79a7b"), .05)
    if m.detail:
        for s in (.7, 1.35, 2.5, 3.65, 4.9):
            w.panel(s, .9, .1, 4.2, mull, .08)
        w.panel(w.length/2, 3.5, w.length, .12, mull, .08)
    # Suspended green volume. Its lower face is a shaded soffit.
    m.prism([(-19.05, 2.99), (-10.2, 2.99), (-10.2, 19.85), (-19.05, 19.85)], 5.1, 11.35,
            green, cap=False)
    m.prism([(-6.2, 12), (.95, 12), (.95, 19.95), (-6.2, 19.95)], 5.1, 11.35, green, cap=False)
    m.cap([(-19.05, 19.85), (-10.2, 19.85), (-10.2, 2.99), (-19.05, 2.99)], 5.1, "bfc4bf")
    m.cap([(-6.2, 19.95), (.95, 19.95), (.95, 12), (-6.2, 12)], 5.1, "bfc4bf")
    m.cap([(-18.75, 3.2), (-10.2, 3.2), (-10.2, 19.55), (-18.75, 19.55)], 10.95, roofing)
    m.cap([(-6.2, 12), (.95, 12), (.95, 19.65), (-6.2, 19.65)], 10.95, roofing)
    for a, b in (((-19.05, 19.85), (-19.05, 2.99)), ((-10.4, 19.85), (-19.05, 19.85)),
                 ((.95, 19.95), (-6, 19.95)), ((-19.05, 2.99), (-15.4, 2.99))):
        w = m.wall(a, b)
        w.box(w.length/2, 11.35, w.length, .34, .14, greenfin, -.14)
    panels(m, m.wall((-19.05, 19.85), (-19.05, 2.99)),
           [(.15, 3.6, 0), (5.5, 6.2, 0), (7.4, 8.4, 0), (10.0, 13.1, 1), (14.4, 16.6, 0)],
           [(2.4, 7.0, .55, 4.1), (3.2, 9.7, 4.4, .7), (5.85, 5.5, .55, 4.8), (9, 6.2, 3.2, .8),
            (11.6, 7.2, .6, 3.7), (13.5, 9.6, 3.6, .7), (15.4, 5.7, .6, 3.6)])
    panels(m, m.wall((-10.45, 19.85), (-19.05, 19.85)),
           [(.4, 3.1, 0), (4.3, 5.1, 0), (6.1, 8.45, 1)],
           [(1.1, 6.2, .5, 4.2), (4.0, 9.7, .7, 1.5), (4.7, 9.3, 4.2, .65), (6.7, 6.5, .55, 4.4)])
    panels(m, m.wall((.95, 19.95), (-5.95, 19.95)), [(1.2, 4.6, 0)],
           [(5.4, 6.0, .55, 4.3), (3.7, 9.6, 2.8, .7)])

    # Set-back glazed top floor, with a green roof around a sunken terrace.
    top = 15.15
    outer = [(-14.2, -5.6), (6.6, -5.6), (6.6, 15.9), (-14.2, 15.9)]
    court = [(-7.0, -4.9), (2.0, -4.9), (2.0, 6.4), (-7.0, 6.4)]
    m.prism(outer, 10.95, top, glass("667f84"), cap=False)
    m.cap(outer, top, "77725f", [court[::-1]])
    for a, b in zip(outer, outer[1:]+outer[:1]):
        w = m.wall(a, b)
        w.box(w.length/2, top, w.length+.3, .4, .26, trim, -.05)
    for a, b in zip(court[::-1], court[::-1][1:]+court[::-1][:1]):
        w = m.wall(a, b)
        w.panel(w.length/2, 12, w.length, top-12, glass("5e7276"), 0)
        w.box(w.length/2, top, w.length+.3, .4, .22, trim, -.15)
    m.cap(court, 12, "c9c5b9")
    for a, b, salt in (((-14.2, 15.9), (-14.2, -1), 1), ((-10, 15.9), (-14.2, 15.9), 4)):
        w = m.wall(a, b)
        n = round(w.length/1.7)
        for i in range(n):
            if (i*3+salt) % 7 == 0:
                w.panel((i+.5)*w.length/n, 11.3, w.length/n-.12, 2.4, glow_pane, .04)
            if m.detail:
                w.panel(i*w.length/n+.05, 11, .11, top-11, mull, .07)
        if m.detail:
            w.panel(w.length/2, 13.75, w.length, .12, mull, .06)
    # Small roof openings, vents and the access bulkhead.
    m.box(5.0, 10.4, top, 3.4, 2.7, .95, trim, top="c5c5be")
    if m.detail:
        for x, y, s in ((-10.8, 11.2, 1.1), (-5.2, 12.6, 1.3), (-1.8, 10.8, 1.2),
                        (-11.3, 2.6, 1.2), (4.6, 1.0, 1.2), (4.6, -2.6, 1.2)):
            m.box(x, y, top, s, s, .38, "d5d3ca", top=glass("8ea3a5"))
        m.column(-11.3, 2.6, top+.38, .4, .7, metal("b9bdbb"), 10)
        for x, y in ((-5, -3), (-2, -2), (.2, 1), (-5, 1.5), (-1.6, 4), (-5.3, 4.5)):
            m.column(x, y, 12.7, .55, .09, "eeeae0", 8)
            m.column(x, y, 12, .06, .72, "88908f", 5, cap=False)
    # Pale shallow dormers fill the gap between the slate and the top floor.
    m.box(-2.6, -7.3, 13.2, 18.5, 3.4, 2.75, "bcbfbc", top="aaaca6")
    m.box(8.1, 3.6, 13.2, 3.0, 18.5, 2.75, "bcbfbc", top="aaaca6")
    if m.detail:
        w = m.wall((6.6, -5.6), (-11.85, -5.6))
        for i in range(7):
            w.panel(2.2+2.3*i, 15.45, 1.1, .4, panes[i % 3], .05)

    # Marble stair tower split by a tall projecting glass slot.
    m.prism([(-10.47, 14.2), (-9.73, 14.2), (-9.73, 22.5), (-10.47, 22.5)], -3.5, 17.2, pale, trim)
    m.prism([(-7.82, 14.2), (-5.95, 14.2), (-5.95, 22.5), (-7.82, 22.5)], -3.5, 17.2, pale, trim)
    m.box(-8.775, 14.35, 10.9, 1.91, .3, 6.3, pale)
    m.prism([(-9.73, 14.6), (-7.82, 14.6), (-7.82, 23), (-9.73, 23)], -3.5, 18.0,
            glass("5f7b80"), cap="8d9998")
    m.box(-8.775, 18.8, 18.0, 2.15, 8.65, .18, mull)
    w = m.wall((-7.82, 23), (-9.73, 23))
    # A single softly occupied landing, repeated at both scales.
    w.panel(.96, 6.0, 1.6, 2.7, glow_pane, .04)
    if m.detail:
        for s in (.05, .62, 1.28, 1.86):
            w.panel(s, 0, .1, 18, mull, .07)
        for z in (1.6, 5.3, 9, 12.7, 16.4):
            w.panel(.955, z, 1.91, .12, mull, .08)
        w = m.wall((-10.47, 22.5), (-10.47, 19.85))
        w.panel(1.45, .1, 1.15, 2.3, "9aa19f", .05)


def grounds(m):
    # Curved north steps, landing and restrained rails.
    n = 14 if m.detail else 7
    for k in range(5 if m.detail else 2):
        q = k if m.detail else k*4
        r = 5.9-.42*q
        fan = [(-2.45+r*cos(pi*i/n)*.98, 23.2+r*sin(pi*i/n)) for i in range(n+1)]
        fan = [(min(max(x, -5.9 if y < 23.1 else x), .4 if y < 24.4 else x), y) for x, y in fan]
        m.prism(fan, -2.5, .1+.17*q, "d9c5ad")
    m.box(-2.5, 20.9, -2.5, 6.8, 4.7, 3.28, "bdb9ae")
    if not m.detail:
        return
    for x in (-5.6, .1):
        m.beam((x, 23.3, 1.75), (x*.98-.1, 27.6, 1.05), .045, mull, 5)
        for y, z in ((23.3, .75), (25.4, .4), (27.6, 0)):
            m.beam((x, y, z), (x, y, z+1.0), .035, mull, 4)


def build(m):
    fronts(m)
    roofs(m)
    rotunda(m)
    addition(m)
    grounds(m)
    m.light(*(RX+6*cos(-pi/4), RY+6*sin(-pi/4)), 4, 9, "ffe0b0")
