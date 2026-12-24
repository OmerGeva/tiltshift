"""Westcott Building and its attached auditorium, Florida State University.

Written in the survey frame. E and N are metres east and north of the pack
origin and heights are survey elevations. Site below moves them to the
object origin on the forecourt, where the ground is 53.9 m.
"""
from math import cos, pi, sin
from art import along, ashlar, brick, glass, lit, lit_stone, metal, shingle, warm

PLACE = dict(name="Westcott Building", at=[-84.29137828, 30.44072993], angle=0,
             group="attraction", view=[-22, 0, 9, 18.55, 54, -62], detail=62,
             anchor=[-12, 0, 23.5], replace=[])

E, N, G = 540., -140.8, 53.9
RED = brick("9a5647")
NEW = brick("a6614e")
STONE = ashlar("e9dfc8")
TRIM = "eee5d0"
TILE = shingle("b8654e")
RIDGE = "c47a61"
DARK = glass("34424e")
LIT = [warm("8d7a5e"), warm("9b8561")]
GREY = "77797b"
PALE = "c9c6bd"
FELT = "a9aba9"
LEAD = "60676a"
IRON = metal("333a3d")
COPPER = metal("4f6a6b")


class Site:
    """Survey coordinates in, object coordinates out."""

    def __init__(self, m):
        self.m, self.fine = m, m.detail

    def p(self, x, y, z):
        return (x-E, y-N, z-G)

    def ring(self, points):
        return [(x-E, y-N) for x, y in points]

    def solid(self, points, z, top, paint, cap=None):
        self.m.prism(self.ring(points), z-G, top-G, paint, cap)

    def block(self, x0, x1, y0, y1, z, top, paint, cap=None):
        self.solid([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z, top, paint, cap)

    def quad(self, a, b, c, d, paint):
        self.m.quad(*[self.p(*q) for q in (a, b, c, d)], paint)

    def wall(self, a, b):
        return self.m.wall(*self.ring([a, b]))

    def ridge(self, axis, c, a, b, z, left, right, paint=TILE):
        """Gabled tile roof at 45 degrees. Left and right are eave drops."""
        def at(u, v, h):
            return (u, v, h) if axis == "x" else (v, u, h)
        for side, drop in ((-1, left), (1, right)):
            q = [at(a, c, z), at(b, c, z), at(b, c+side*drop, z-drop), at(a, c+side*drop, z-drop)]
            # Upward winding depends on both the axis and the side.
            self.quad(*(q if (side < 0) == (axis == "x") else q[::-1]), paint)
        if self.fine:
            self.m.beam(self.p(*at(a, c, z)), self.p(*at(b, c, z)), .13, RIDGE, 4)


def bar(w, s, z, width, depth, h, paint, out=0, top=None):
    """A wall-aligned box without its unseen underside."""
    w.model.box(*w.xy(s, out), z, width, depth, h, paint, w.angle, top, bottom=w.model.detail)


def course(g, w, z, h, depth=.3, out=.06):
    """A projecting stone course, flattened to one face at a distance."""
    if g.fine:
        bar(w, w.length/2, z-G, w.length, depth, h, TRIM, out)
    else:
        w.panel(w.length/2, z-G, w.length, h, TRIM, depth/2+out)


def windows(g, w, s, z, n, h, pane=1.14, seed=0, frame=TRIM):
    """A stone-framed bank of n sashes. The same rooms are lit at both scales."""
    z -= G
    step = pane+.2
    full = n*step+.2
    out = .05
    w.panel(s, z-.2, full+.24, h+.5, frame, out)
    if g.fine:
        bar(w, s, z-.27, full+.5, .3, .2, frame, .1)
        bar(w, s, z+h+.18, full+.5, .3, .24, frame, .1)
    else:
        w.panel(s, z, full-.4, h, DARK, out+.05)
    for i in range(n):
        c = s+(i-(n-1)/2)*step
        room = seed*7+i*3+int(z)
        on = room % 11 in (2, 5)
        if g.fine or on:
            w.panel(c, z, pane, h, LIT[room % 2] if on else DARK, out+(.05 if g.fine else .09))
        if g.fine:
            w.panel(c, z+h*.5, pane, .09, frame, out+.09)


def bands(g, w, levels, a=0, b=None):
    b = w.length if b is None else b
    for z, h, d in levels:
        if g.fine:
            bar(w, (a+b)/2, z-G, b-a, d, h, TRIM, d*.25)
        elif d > .3:
            w.panel((a+b)/2, z-G, b-a, h, TRIM, .2)


def battlement(g, a, b, z, top, count, paint=RED, quoins=True):
    """Low parapet, raised merlons and their stone caps. A to B faces out."""
    w = g.wall(a, b)
    low = z+(top-z)*.45
    bar(w, w.length/2, z-G, w.length, .5, low-z, paint, -.25, top=TRIM)
    step = w.length/count
    for i in range(count):
        s = (i+.5)*step
        bar(w, s, low-G, step*.56, .52, top-low, STONE, -.25, top=TRIM)
        if g.fine and quoins:
            w.panel(s, z-.45-G, .42, low-z+.45, TRIM, .055)
            w.panel(s, z+.02-G, .8, .22, TRIM, .065)
    return w


def gable(g, a, b, peak, half, paint=RED, base=66.4, depth=.55):
    """Stepped and sloping parapet gable. Profile runs from A to B."""
    w = g.wall(a, b)
    c = w.length/2
    run = min(half, peak-68.25+.6)
    prof = [(c-half, 69.9), (c-half+1.5, 69.9), (c-half+1.5, 68.25), (c-run, 68.25),
            (c-.6, peak-.45), (c-.6, peak), (c+.6, peak), (c+.6, peak-.45),
            (c+run, 68.25), (c+half-1.5, 68.25), (c+half-1.5, 69.9), (c+half, 69.9)]
    if half < 6:
        prof = [(c-run, 68.25), *prof[4:8], (c+run, 68.25)]
    for (s, z), (t, y) in zip(prof, prof[1:]):
        z, y = z-G, y-G
        if t-s > .01:
            f, k = 0, -depth
            low = base-G
            g.m.quad(w.pt(s, low, f), w.pt(t, low, f), w.pt(t, y, f), w.pt(s, z, f), paint)
            g.m.quad(w.pt(t, low, k), w.pt(s, low, k), w.pt(s, z, k), w.pt(t, y, k), paint)
        g.m.quad(w.pt(s, z, 0), w.pt(t, y, 0), w.pt(t, y, -depth), w.pt(s, z, -depth), TRIM)
        # The pale edge drawn on the front follows each step and slope.
        if g.fine and t-s > .01:
            g.m.quad(w.pt(s, z-.3, .04), w.pt(t, y-.3, .04), w.pt(t, y, .04), w.pt(s, z, .04), TRIM)
    return w


def pier(g, x, y, w=1.7, d=1.7, z=66.3):
    """Square corner turret with a notched stone cap at 69.9 m."""
    g.block(x-w/2, x+w/2, y-d/2, y+d/2, z, 69.25, RED, TRIM)
    for i in (-1, 1):
        for j in (-1, 1):
            q = .29
            g.block(x+i*w*(.5-q/2)-w*q/2, x+i*w*(.5-q/2)+w*q/2,
                    y+j*d*(.5-q/2)-d*q/2, y+j*d*(.5-q/2)+d*q/2, 69.25, 69.9, STONE, TRIM)


def cupola(g, x, y):
    """Small domed ventilator over a roof crossing, topped at 75 m."""
    m, n = g.m, 8 if g.fine else 6
    x, y = x-E, y-N
    z = 70.6-G
    m.column(x, y, z, 1.32, 1.2, STONE, n, phase=pi/8)
    m.column(x, y, z+1.2, 1.02, .95, DARK, n, phase=pi/8, cap=False)
    if g.fine:
        for i in range(n):
            a = pi/8+i*pi/4
            m.beam((x+1.06*cos(a), y+1.06*sin(a), z+1.2), (x+1.06*cos(a), y+1.06*sin(a), z+2.15), .11, TRIM, 4)
    m.column(x, y, z+2.12, 1.32, .16, TRIM, n, phase=pi/8)
    m.lathe(x, y, [(1.15, z+2.28), *([(1.12, z+2.7), (.82, z+3.15)] if g.fine else [(.95, z+3)]),
                   (.36, z+3.45), (.1, z+3.62), (0, z+4.4)], COPPER, n)


def tower(g, y):
    """One octagonal entrance tower. Every tier is present at both scales."""
    m, x = g.m, 528.28-E
    y -= N
    k = 1/cos(pi/8)
    f = pi/8

    def drum(r, z, top, paint, cap=False):
        m.column(x, y, z-G, r*k, top-z, paint, 8, cap=cap, phase=f)
    drum(1.85, 49.5, 71.55, RED)
    drum(1.97, 71.55, 71.85, TRIM, TRIM)
    drum(1.85, 71.85, 73.95, RED)
    m.column(x, y, 73.95-G, 1.88*k, .5, TRIM, 8, 2.2*k, cap=False, phase=f)
    drum(2.2, 74.45, 74.7, TRIM, TRIM)
    # A shallow bowl keeps the battlements open against the sky.
    drum(1.93, 74.7, 75.2, STONE, "918c80")
    for i in range(8):
        def at(j, r):
            return (x+r*k*cos(f+j*pi/4), y+r*k*sin(f+j*pi/4))
        o = [along(at(i, 1.95), at(i-1, 1.95), .3), at(i, 1.95), along(at(i, 1.95), at(i+1, 1.95), .3)]
        q = [along(at(i, 1.5), at(i+1, 1.5), .3), at(i, 1.5), along(at(i, 1.5), at(i-1, 1.5), .3)]
        m.prism(o+q, 75.2-G, 75.85-G, STONE, TRIM)
        w = m.wall(at(i, 1.85), at(i+1, 1.85))
        s = w.length/2
        # Stone quoins leave one brick panel on each upper face.
        for e in (.17, w.length-.17) if g.fine or i not in (2, 3, 4) else ():
            w.panel(e, 71.85-G, .34, 2.1, TRIM, .02)
        if g.fine:
            for e in (.4, w.length-.4):
                w.panel(e, 72.05-G, .26, .5, TRIM, .025)
                w.panel(e, 73.2-G, .26, .5, TRIM, .025)
        # Louvres occur on the outward faces.
        if i in (5, 6, 7, 0, 1):
            w.panel(s, 69.0-G, .5, 1.85, "6d695c", .03)
            if not g.fine:
                w.panel(s, 70.8-G, .86, .34, TRIM, .04)
            else:
                bar(w, s, 70.8-G, .86, .18, .34, TRIM, .03)
                w.panel(s, 68.75-G, .62, .24, TRIM, .04)
                for j in range(4):
                    w.panel(s, 69.2+j*.38-G, .5, .13, "cfc39f", .05)


def entrance(g):
    """Stone portal between and around the tower bases, bay window and stairs."""
    m, c = g.m, -140.8
    white = lit_stone("eee4cd")
    x = 530.2
    for k in (-1, 1):
        inner, outer = c+k*2.55, c+k*6.45
        flank = [(526.2, inner), (x, inner), (x, outer-k*1.25), (x-1.25, outer), (526.2, outer)]
        flank = flank if k > 0 else flank[::-1]
        g.solid(flank, 49.5, 57.1, RED, TRIM)
        g.solid(flank, 57.1, 62.35, white, TRIM)
        w = g.wall((x, min(inner, outer)), (x, max(inner, outer)))
        s = w.length/2-k*.62
        # Blind niche, brick inserts and a miniature castellated top.
        cuts = 6 if g.fine else 3
        w.arch(s, 58.3-G, .78, 2.9, TRIM, .05, cuts)
        w.arch(s, 58.65-G, .36, 2.1, DARK, .09, cuts)
        if g.fine:
            for j in range(3):
                w.panel(s-k*1.05, 57.5+j*1.25-G, .5, .65, RED, .04)
            bar(w, s, 57.0-G, 2.6, .24, .2, TRIM, .05)
            bar(w, s, 62.1-G, 2.65, .34, .28, TRIM, .08)
        for j in (-1, 0, 1):
            bar(w, s+j*.95, 62.35-G, .62, .38, .55, white, -.22, top=TRIM)
        # The small returns on the chamfered corner carry the same colour.
        lip = [(x, outer-k*1.25), (x-1.25, outer)]
        v = g.wall(*(lip if k > 0 else lip[::-1]))
        bar(v, v.length/2, 62.35-G, .85, .34, .55, white, -.2, top=TRIM)
    # Arch: a real recess under a segmental stone head.
    w = g.wall((x, c-2.55), (x, c+2.55))
    n = 10 if g.fine else 6
    pts = [(5.1*i/n, 59.75+1.15*sin(pi*i/n)) for i in range(n+1)]
    top = 62.45
    for (a, za), (b, zb) in zip(pts, pts[1:]):
        za, zb = za-G, zb-G
        m.quad(w.pt(a, za), w.pt(b, zb), w.pt(b, top-G), w.pt(a, top-G), white)
        m.quad(w.pt(a, za, -1.25), w.pt(b, zb, -1.25), w.pt(b, zb), w.pt(a, za), TRIM)
        if g.fine:
            m.beam(w.pt(a, za+.13, .07), w.pt(b, zb+.13, .07), .14, TRIM, 4)
    m.quad(w.pt(0, top-G), w.pt(5.1, top-G), w.pt(5.1, top-G, -1.3), w.pt(0, top-G, -1.3), TRIM)
    d = g.wall((x-1.25, c-2.55), (x-1.25, c+2.55))
    d.panel(2.55, 55.9-G, 5.1, 5.1, "d8ccb0", 0)
    for j, wide in ((-1, 1.05), (0, 2.1), (1, 1.05)):
        s = 2.55+j*1.78
        d.panel(s, 56.0-G, wide, 2.45, "4b3930", .05)
        d.panel(s, 58.75-G, wide, 1.35 if j else 1.75, warm("d5b77d"), .05)
        if g.fine:
            for i in range(2 if j == 0 else 1):
                e = s+(i-.5)*1.02 if j == 0 else s
                d.panel(e, 56.35-G, .72, 1.85, DARK, .08)
            for i in range(1, 4 if j == 0 else 2):
                d.panel(s-wide/2+wide*i/(4 if j == 0 else 2), 58.75-G, .06, 1.3, "59605c", .08)
            d.panel(s, 59.35-G, wide, .06, "59605c", .08)
    # A blank stepped tablet above the arch.
    bar(w, 2.55, top-G, 5.1, .5, .5, white, -.25, top=TRIM)
    bar(w, 2.55, top+.5-G, 3.7, .5, .4, white, -.25, top=TRIM)
    bar(w, 2.55, top+.9-G, 2.1, .5, .35, white, -.25, top=TRIM)
    # Two tall window banks are set back between the towers.
    g.block(524, 528.7, c-2.35, c+2.35, 61.3, 69.2, RED, GREY)
    g.block(528.7, 529.25, c-2.35, c+2.35, 61.3, 71.3, RED, TRIM)
    w = g.wall((529.25, c-2.35), (529.25, c+2.35))
    windows(g, w, 2.35, 63.95, 3, 2.3, .9, 1)
    windows(g, w, 2.35, 68.05, 3, 2.35, .9, 4)
    w.panel(2.35, 66.55-G, 3.55, 1.3, white, .055)
    if g.fine:
        for j in (-1, 0, 1):
            bar(w, 2.35+j*1.06, 66.8-G, .7, .12, .75, TRIM, .09)
    bar(w, 2.35, 71.05-G, 4.3, .42, .3, TRIM, .08)
    for wide, z0, z1 in ((4.7, 71.3, 72.1), (3.0, 72.1, 72.75), (1.5, 72.75, 73.25)):
        bar(w, 2.35, z0-G, wide, .5, z1-z0, white, -.25, top=TRIM)
    for j in (-1, 1):
        bar(w, 2.35+j*2.02, 72.1-G, .5, .5, .5, white, -.25, top=TRIM)
    # Two risers at the threshold, a landing, then the broad front flight.
    g.block(528.8, 532, c-3.75, c+3.75, 51, 55.9, "c5bfb1")
    g.block(532, 532.7, c-3.75, c+3.75, 51, 55.65, "bab5a9")
    g.block(532.7, 536.5, c-3.75, c+3.75, 51, 55.4, "c5bfb1")
    n = 8 if g.fine else 3
    for i in range(n):
        g.block(536.5+2.6*i/n, 536.5+2.6*(i+1)/n, c-3.75, c+3.75, 51,
                55.4-1.5*(i+1)/(n+1), "bcb8ae" if i % 2 else "cbc6ba")
    for k in (-1, 1):
        y = c+k*4.15
        g.block(530.2, 536.7, y-.4, y+.4, 51, 56.55, RED, TRIM)
        g.block(536.7, 538.0, y-.65, y+.65, 51, 56.1, RED, TRIM)
        px, py, pz = g.p(537.35, y, 56.1)
        m.column(px, py, pz, .1, 2.2, IRON, 6)
        m.column(px, py, pz+2.2, .16, .16, IRON, 6)
        m.dome(px, py, pz+2.62, .3, .3, lit("ffe9bd"), 8, 3)
        m.column(px, py, pz+2.34, .12, .28, lit("ffe9bd"), 8, .3)
        m.light(px, py, pz+2.6, 8, "ffc67e", True)
    if g.fine:
        for y in (c-3.5, c-1.2, c+1.2, c+3.5):
            a, b = g.p(536.4, y, 56.3), g.p(539.1, y, 54.85)
            m.beam(a, b, .045, IRON, 4)
            for t in (0, .5, 1):
                q = along(a, b, t)
                m.beam((*q[:2], q[2]-.95), q, .04, IRON, 4)


def dormers(g, axis, at, centres, wide, rise=68.8, back=1.7, face=1):
    """Low flat lights behind the parapet. Face is the sign of the outlook."""
    for i, c in enumerate(centres):
        lo, hi = sorted((at, at-face*back))
        if axis == "x":
            g.block(c-wide/2, c+wide/2, lo, hi, 66.9, rise, STONE, LEAD)
            a, b = ((c-wide/2, at), (c+wide/2, at))
            w = g.wall(*((a, b) if face < 0 else (b, a)))
        else:
            g.block(lo, hi, c-wide/2, c+wide/2, 66.9, rise, STONE, LEAD)
            w = g.wall((at, c-wide/2), (at, c+wide/2))
        w.panel(wide/2, 67.45-G, wide-.4, 1.0, DARK, .04)
        if g.fine:
            w.panel(wide/2, 67.45-G, .14, 1.0, TRIM, .07)


LEVELS = [(57.35, .22, .22), (66.55, .4, .5)]


def historic(g):
    """The 1910 front range, two cross wings and the clay tile roofs."""
    m = g.m
    base = 49.2
    # North and south wings have longer western arms, offset in plan.
    north = [(505.2, -120.3), (510, -120.3), (510, -118.4), (531.75, -118.4),
             (531.75, -104.9), (505.2, -104.9)]
    south = [(494.3, -176.75), (531.75, -176.75), (531.75, -163.4), (507, -163.4),
             (507, -162.1), (494.3, -162.1)]
    for plan in (north, south):
        g.solid(plan, base, 66.95, RED, GREY)
    g.block(518, 526.1, -163.4, -118.4, base, 66.95, RED, GREY)
    # Flat roof levels meet the west slope well below its ridge.
    g.block(507, 519.2, -168.4, -125.8, base, 70.33, RED, FELT)
    g.block(509.9, 519.2, -125.8, -114.6, base, 69.15, RED, FELT)
    g.block(511.2, 514.7, -152.4, -149.2, 70.33, 71.25, "bab8b1", "d4d1c8")
    # Tile planes. The survey fits a 45 degree slope on every one.
    g.ridge("y", 520, -170, -112.4, 71.7, 2.7, 3.7)
    g.ridge("x", -169.95, 494.7, 531.3, 71.0, 4.0, 4.0)
    g.ridge("x", -112.6, 505.6, 531.3, 71.0, 4.0, 4.0)
    g.ridge("y", 518.3, -176.4, -170, 71.0, 4.0, 4.0)
    g.ridge("y", 518.0, -112.6, -105.3, 70.9, 3.9, 3.9)
    g.ridge("x", -140.75, 520, 528.75, 71.7, 3.5, 3.5)
    cupola(g, 519.9, -170.35)
    cupola(g, 519.7, -112.0)

    # Long east front: window groups lie between the towers and the wings.
    for k, (a, b) in enumerate((((526.1, -163.4), (526.1, -147.1)), ((526.1, -134.5), (526.1, -118.4)))):
        w = g.wall(a, b)
        near = w.length-3.25 if k == 0 else 3.25
        far = 4.7 if k == 0 else w.length-4.7
        for s, n in ((near, 3), (far, 4)):
            for z, h, q in ((58.65, 2.55, 2), (62.75, 2.6, 5)):
                windows(g, w, s, z, n, h, seed=q+k+n)
            for i in (-1, 1):
                windows(g, w, s+i*1.4, 55.35, 1, 1.35, .95, 3+k+i)
        bands(g, w, LEVELS)
        battlement(g, a, b, 66.95, 68.35, 7)
        if g.fine:
            for s in ((near+far)/2,):
                bar(w, s, 55-G, .13, .16, 11.6, IRON, .1)
    dormers(g, "y", 524.75, (-160.7, -156.3, -151.9, -147.8), 2.7)
    dormers(g, "y", 524.75, (-133.9, -130.2, -125.7, -121.3), 2.7)

    # Wing ends face the forecourt with a stepped gable and wide sashes.
    for k, y in ((0, -170.1), (1, -111.7)):
        half = 6.65 if k == 0 else 6.75
        a, b = (531.75, y-half), (531.75, y+half)
        w = gable(g, a, b, 72.1, half)
        s = w.length/2
        for z, h in ((58.65, 2.55), (62.75, 2.6)):
            windows(g, w, s, z, 4, h, seed=k*3+int(z))
        for i in (-1, 1):
            windows(g, w, s+i*1.7, 55.35, 1, 1.35, .95, k+i+4)
        w.panel(s, 68.0-G, .55, 1.6, TRIM, .05)
        w.panel(s, 68.2-G, .27, 1.2, DARK, .08)
        bands(g, w, LEVELS)
    # West gable ends.
    for k, (x, y, half) in enumerate(((494.3, -169.45, 7.3), (505.2, -112.6, 7.7))):
        w = gable(g, (x, y+half), (x, y-half), 72.2, half)
        for z, h in ((58.65, 2.4), (62.75, 2.5)):
            for i in (-1, 1):
                windows(g, w, w.length/2+i*3.1, z, 2, h, seed=k+i+int(z))
        bands(g, w, LEVELS)

    # South front. The transverse gable marks the end of the main range.
    y = -176.75
    w = g.wall((494.3, y), (531.75, y))
    for i, x in enumerate((498.8, 505.2, 511.4, 518.3, 527.1)):
        for z, h in ((58.65, 2.5), (62.75, 2.55)):
            windows(g, w, x-494.3, z, 3 if x != 505.2 else 2, h, seed=i+int(z))
        if x > 504:
            windows(g, w, x-494.3, 55.35, 1, 1.3, 1.1, i)
    bands(g, w, LEVELS)
    battlement(g, (495.8, y), (513.7, y), 66.95, 68.35, 8)
    battlement(g, (522.9, y), (530.2, y), 66.95, 68.35, 3)
    gable(g, (513.7, y), (522.9, y), 72.0, 4.6)
    dormers(g, "x", -174.35, (498.4, 502.4, 506.4, 510.4), 2.7, face=-1)
    dormers(g, "x", -174.35, (525.1, 528.7), 2.6, face=-1)
    # North front.
    y = -104.9
    w = g.wall((531.75, y), (505.2, y))
    for i, x in enumerate((527.1, 518.0, 509.6)):
        for z, h in ((54.6, 2.2), (58.65, 2.5), (62.75, 2.55)):
            windows(g, w, 531.75-x, z, 3, h, seed=i+int(z))
    bands(g, w, LEVELS)
    battlement(g, (530.2, y), (522.6, y), 66.95, 68.4, 3)
    gable(g, (522.6, y), (513.4, y), 72.3, 4.6)
    battlement(g, (513.4, y), (506.7, y), 66.95, 68.4, 3)
    dormers(g, "x", -108.2, (508.8, 512.4), 2.6, rise=68.9)
    dormers(g, "x", -108.2, (524.4, 528.4), 2.6, rise=68.9)
    # Inner sides of the wings, above the front lawns.
    for a, b in (((531.75, -163.4), (526.1, -163.4)), ((526.1, -118.4), (531.75, -118.4))):
        w = g.wall(a, b)
        for z, h in ((58.65, 2.5), (62.75, 2.55)):
            windows(g, w, 2.8, z, 2, h, seed=int(z))
        bands(g, w, LEVELS)
        battlement(g, a, b, 66.95, 68.35, 2)
    dormers(g, "x", -165.6, (527.3,), 2.7)
    dormers(g, "x", -116.4, (527.3,), 2.7, face=-1)
    dormers(g, "x", -165.6, (498.8, 503.4), 2.6)
    battlement(g, (507, -162.1), (495.8, -162.1), 66.95, 68.4, 5)
    w = g.wall((507, -162.1), (494.3, -162.1))
    for i, s in enumerate((3.2, 9.1)):
        windows(g, w, s, 63.2, 3, 2.3, seed=i+3)
    dormers(g, "x", -117.2, (507.6,), 2.6, rise=68.95, face=-1)
    for x, y in ((530.85, -175.9), (530.85, -164.3), (530.85, -105.8), (530.85, -117.5),
                 (495.2, -175.9), (495.2, -163), (506.1, -105.8), (506.1, -119.4)):
        pier(g, x, y)


def auditorium(g):
    """Rebuilt hall, stage house, service blocks and curved north lobby."""
    m = g.m
    base = 48.6
    # Low crowned hall roof, traced from lidar heights at nine stations.
    y = [-156.7, -153.5, -150, -146, -142, -139, -135, -131, -127.1]
    z = [67.15, 67.65, 68.4, 68.95, 69.16, 69.0, 68.45, 67.75, 67.15]
    g.block(472.5, 507, -157.2, -125.8, base, 67.1, NEW, GREY)
    for i in range(8):
        g.quad((472.5, y[i], z[i]), (507, y[i], z[i]), (507, y[i+1], z[i+1]), (472.5, y[i+1], z[i+1]),
               "7b7d7f" if i % 2 else "808284")
    g.block(476, 507, -126.8, -125.7, 66.9, 68.7, NEW, TRIM)
    g.block(479, 507, -157.25, -156.75, 66.9, 67.85, NEW, TRIM)
    # Stage house with a narrow raised roof monitor along the axis.
    g.block(459, 472.6, -156.3, -125.7, base, 71.7, NEW, "85888a")
    g.block(460, 472.4, -142.9, -140.8, 71.7, 72.45, "9b9d9c", "b3b5b3")
    for a, b in (((459, -125.7), (459, -156.3)), ((472.6, -156.3), (472.6, -125.7)),
                 ((472.6, -125.7), (459, -125.7)), ((459, -156.3), (472.6, -156.3))):
        w = g.wall(a, b)
        course(g, w, 71.25, .4, .28, .04)
        if a[0] == b[0] == 459 and g.fine:
            for i in range(1, 6):
                bar(w, i*w.length/6, 60-G, .55, .3, 10.8, NEW, .05)
    # Three-storey music and backstage block at the northwest.
    plan = [(454, -126.5), (479.2, -126.5), (479.2, -103), (472, -103), (472, -101.9),
            (461, -101.9), (461, -103), (454, -103)]
    g.solid(plan, base, 67.0, NEW, PALE)
    for i, (a, b) in enumerate(zip(plan, plan[1:]+plan[:1])):
        w = g.wall(a, b)
        bar(w, w.length/2, 66.95-G, w.length, .4, .9, NEW, -.2, top=TRIM)
        if i == 0:
            continue
        course(g, w, 66.1, .34, .36, .08)
        if w.length < 3:
            continue
        if g.fine:
            bar(w, w.length/2, 58.3-G, w.length, .22, .3, TRIM, .05)
        count = max(2, round(w.length/4.6)) if w.length > 8 else 1
        for j in range(count):
            s = (j+.5)*w.length/count
            for q, (zz, h) in enumerate(((59.3, 2.0), (63.0, 2.0))):
                windows(g, w, s, zz, 2, h, 1.1, i+j+q*2)
            # Tall ground floor openings meet the entrance court.
            if i in (1, 5, 3):
                windows(g, w, s, 52.2, 2, 3.3, 1.1, i*2+j)
    g.block(460.4, 472.6, -126.2, -119.6, 66.9, 68.42, NEW, PALE)
    g.block(472.1, 476, -124, -117.4, 66.9, 69.85, NEW, PALE)
    # South stage annex.
    g.block(453.9, 460.5, -162.1, -156.2, base, 66.75, NEW, PALE)
    g.block(472.4, 479, -162.1, -156.2, base, 65.75, NEW, GREY)
    g.block(460.5, 472.4, -162.9, -156.2, base, 68.5, NEW, PALE)
    for x0, x1, yy, top in ((453.9, 460.5, -162.1, 66.75), (460.5, 472.4, -162.9, 68.5), (472.4, 479, -162.1, 65.75)):
        w = g.wall((x0, yy), (x1, yy))
        course(g, w, top-.4, .35)
        for q, zz in enumerate((55.3, 59.2)):
            windows(g, w, w.length/2, zz, 2, 1.7, 1.0, q+int(x0))
    # West loading range and its raised centre panel.
    g.block(449.2, 459, -156.2, -127.8, base, 59.5, NEW, PALE)
    w = g.wall((449.2, -127.8), (449.2, -156.2))
    bar(w, w.length/2, 59.5-G, w.length, .4, .4, NEW, -.2, top=TRIM)
    w = g.wall((448.7, -135.9), (448.7, -147.6))
    bar(w, 5.85, base-G, 11.7, 1.0, 60.75-base, NEW, -.5, top=TRIM)
    bar(w, 6.1, 60.75-G, 7.4, .9, .8, NEW, -.45, top=TRIM)
    bar(w, 5.85, 58.0-G, 11.7, .25, .3, TRIM, .06)
    for i in range(3):
        windows(g, w, 2.6+i*3.3, 52.0, 2, 2.4, .95, i+5)
    # Small south infill connects the hall to the old wing.
    g.block(495, 507, -162.1, -157.2, base, 62.45, NEW, GREY)
    # Curved lobby with five arched entrances and a stepped brick parapet.
    front = [(502, -121.9), (502, -118.5), (497.2, -117), (494, -116.45), (490.2, -116.45),
             (487, -117), (482.2, -118.5), (482.2, -121.9)]
    g.solid([(482.2, -125.7), (502, -125.7), *front], base, 58.3, NEW, GREY)
    g.block(479.2, 482.2, -125.7, -121.8, base, 58.3, NEW, GREY)
    g.block(502, 509.9, -125.7, -121.8, base, 58.3, NEW, GREY)
    g.block(495.5, 499.9, -124, -121, 58.3, 59.4, "b9b8b3", "d0cec6")
    tops = (60.2, 60.2, 61.0, 61.0, 61.0, 60.2, 60.2)
    for i, (a, b) in enumerate(zip(front, front[1:])):
        w = g.wall(a, b)
        s = w.length/2
        bar(w, s, 58.2-G, w.length+.1, .45, tops[i]-58.2, NEW, -.225, top=TRIM)
        if 0 < i < 6:
            course(g, w, 57.3, .24, .22)
            wide = 1.7 if i == 3 else 1.45
            w.arch(s, 52.6-G, wide+.75, 3.95 if i == 3 else 3.5, TRIM, .05, 8 if g.fine else 4)
            w.arch(s, 52.6-G, wide, 3.5 if i == 3 else 3.1, warm("9b7750") if i in (2, 4) else DARK, .1, 8 if g.fine else 5)
            if g.fine:
                w.panel(s, 52.6-G, .1, 3, "4c4038", .14)
                w.panel(s, tops[i]-1.4-G, .4, 1.4, TRIM, .05)
    # The five doors open onto a low curved stair above the north court.
    n = 5 if g.fine else 2
    c = 492.1
    for j in range(n):
        d = .5+1.7*(j+1)/n
        pts = [(481.6, -121.8), (502.6, -121.8), (502.6, -118.5+d), (497.4, -117+d), (494, -116.45+d),
               (490.2, -116.45+d), (486.8, -117+d), (481.6, -118.5+d)]
        g.solid(pts, 49.5, 52.6-1.4*j/n, "c3beb2" if j % 2 else "d0cbbf")
    for x in (485, 499.2):
        p = g.p(x, -116.9, 55.7)
        m.light(*p, 5, "ffc67e", True)


def build(m):
    g = Site(m)
    historic(g)
    auditorium(g)
    tower(g, -144.85)
    tower(g, -136.75)
    entrance(g)
