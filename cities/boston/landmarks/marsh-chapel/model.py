"""Marsh Chapel, 735 Commonwealth Avenue, with the two arcades beside it.

Local Y runs from the plaza (south) to the lawn behind. Outlines, buttress
spacing, eaves, ridge and pinnacle heights come from Boston's 3D survey.
Openings, mouldings and tracery are original estimates.
The plaza sculpture and all carved emblems and lettering are left out.
"""
from math import cos, sin, tau
from art import ashlar, shingle, glass, warm, metal, rectangle
from details import lamp, shrub

PLACE = dict(name="Marsh Chapel", group="civic", order=60,
             at=[-71.10646649, 42.35051448], angle=-9.44,
             view=[0, 7, 8.5, 18.75, 60, 31], detail=80,
             # One mask for each surveyed volume, by its representative point.
             # The last one is a 2011 flat block that repeats the chapel, the
             # arcades and both neighbours at a single height. The neighbours
             # keep their own detailed survey volumes.
             replace=[[0, 16, 18.6, 35.4], [-21.6, 3.2, 25.2, 4.4],
                      [21.4, 3.4, 25.2, 4.4], [-28.9, -7.6, 2.4, 2.4]],
             clear=[[0, 16, 18, 35], [-21.6, 3.2, 25.2, 4.2], [21.4, 3.4, 25.2, 4.2],
                    [0, -3.5, 9, 5]])

STONE = ashlar("f3e4c6")
PALE = "f4e8cf"
TRIM = "dccba9"
SHADE = "a4977f"
SLATE = shingle("5f6a72")
DARK = glass("39465a")
LIT = warm("4c5670")
LEAD = "8f8a80"
OAK = "80502f"
IRON = "33383b"
PITCH = (19-14.5)/8.3
FLOOR = 1.8


def ridge(x):
    return 19-PITCH*abs(x)


def ogive(width, rise, n):
    """Two arcs meeting at a point, left to right, from the springing."""
    h = width/2
    r = (h*h+rise*rise)/(2*h)
    left = []
    for i in range(n+1):
        z = rise*sin(tau/4*i/n)
        left.append((-h+r-(r*r-z*z)**.5, z))
    left[-1] = (0, rise)
    return left+[(-x, z) for x, z in left[-2::-1]]


def pane(w, s, z, width, h, rise, tint, out, n=4):
    """A filled pointed opening. The height includes its arch."""
    n = n if w.model.detail else 2
    w.panel(s, z, width, h-rise, tint, out)
    base = w.pt(s, z+h-rise, out)
    pts = ogive(width, rise, n)
    for (a, b), (c, d) in zip(pts[1:], pts):
        w.model.tri(base, w.pt(s+a, z+h-rise+b, out), w.pt(s+c, z+h-rise+d, out), tint)


def mould(w, s, z, width, h, rise, t, tint, out, n=4):
    """Flat stone band around a pointed opening."""
    def path(k):
        arc = [(x, z+h-rise+y) for x, y in ogive(width+2*k, rise+k*1.2, n)]
        return [(-width/2-k, z), *arc, (width/2+k, z)]
    inner, outer = path(0), path(t)
    for i in range(len(inner)-1):
        w.model.quad(*[w.pt(s+x, y, out) for x, y in (inner[i], inner[i+1], outer[i+1], outer[i])], tint)


def bay(w, s0, s1, s, width, z0, spring, rise, top, tint, depth, out=0, n=5, soffit=TRIM):
    """Wall with an open pointed arch and its reveal. Top may slope each way from s."""
    n = n if w.model.detail else 2
    h = width/2
    arc = [(s+x, spring+y) for x, y in ogive(width, rise, n)]
    for a, b in ((s0, s-h), (s+h, s1)):
        w.model.quad(w.pt(a, z0, out), w.pt(b, z0, out), w.pt(b, top(b), out), w.pt(a, top(a), out), tint)
    for (a, b), (c, d) in zip(arc, arc[1:]):
        w.model.quad(w.pt(a, b, out), w.pt(c, d, out), w.pt(c, top(c), out), w.pt(a, top(a), out), tint)
    path = [(s-h, z0), *arc, (s+h, z0)]
    for (a, b), (c, d) in zip(path, path[1:]):
        w.model.quad(w.pt(a, b, out), w.pt(a, b, out-depth), w.pt(c, d, out-depth), w.pt(c, d, out), soffit)


def gablet(m, x0, x1, y0, y1, z, rise, tint, along_x=True):
    """Little saddleback stone cap on a buttress."""
    if along_x:
        y = (y0+y1)/2
        a, b = (x0, y, z+rise), (x1, y, z+rise)
        m.quad((x0, y0, z), (x1, y0, z), b, a, tint)
        m.quad((x1, y1, z), (x0, y1, z), a, b, tint)
        m.tri((x1, y0, z), (x1, y1, z), b, tint)
        m.tri((x0, y1, z), (x0, y0, z), a, tint)
    else:
        x = (x0+x1)/2
        a, b = (x, y0, z+rise), (x, y1, z+rise)
        m.quad((x1, y0, z), (x1, y1, z), b, a, tint)
        m.quad((x0, y1, z), (x0, y0, z), a, b, tint)
        m.tri((x0, y0, z), (x1, y0, z), a, tint)
        m.tri((x1, y1, z), (x0, y1, z), b, tint)


def block(m, x0, x1, y0, y1, z0, z1, tint, top=None):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, tint, top=top, bottom=False)


def spire(m, x, y, z, r, h, crockets=4):
    m.column(x, y, z, r, h, PALE, 8 if m.detail else 5, .035, phase=tau/16)
    if m.detail:
        for i in range(crockets):
            t = (i+.6)/(crockets+.4)
            k = r*(1-t)
            m.box(x, y, z+h*t, 2.7*k+.09, .1, .12, TRIM)
            m.box(x, y, z+h*t, .1, 2.7*k+.09, .12, TRIM)


def stained(w, s, z, width, h, rise, tint):
    """Three lights below a small foil, with a sloping sill."""
    pane(w, s, z, width, h, rise, tint, .05, 4)
    if not w.model.detail:
        return
    mould(w, s, z, width, h, rise, .2, PALE, .13)
    spring = z+h-rise
    third = width/3
    for k in (-.5, .5):
        w.box(s+k*third, z, .1, .1, h-rise*.62, PALE, .09)
    for k in (-1, 0, 1):
        mould(w, s+k*third, spring-.75, third-.1, .72, .42, .07, PALE, .1, 2)
    for x, y, r in ((0, rise*.5, width*.145), (-width*.24, rise*.24, width*.09), (width*.24, rise*.24, width*.09)):
        foil(w, s+x, spring+y, r, .11)
    w.box(s, z-.2, width+.5, .3, .2, TRIM, .12)


def foil(w, s, z, r, out, t=.07, n=8, tint=PALE):
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        w.model.quad(*[w.pt(s+q*cos(e), z+q*sin(e), out) for q, e in ((r, a), (r+t, a), (r+t, b), (r, b))], tint)


def disc(w, s, z, r, tint, out, n=8):
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        w.model.tri(w.pt(s, z, out), w.pt(s+r*cos(a), z+r*sin(a), out), w.pt(s+r*cos(b), z+r*sin(b), out), tint)


def facade(m):
    w = m.wall((-5, -.9), (5, -.9))

    def top(s):
        return 20-2.3*abs(s-5)/5
    bay(w, 0, 10, 5, 5.7, 0, 12.7, 3.45, top, STONE, 1.45, n=7)
    # Back of the parapet and its coping, clear of the roof behind it.
    m.quad((0, -.5, 15), (-5, -.5, 15), (-5, -.5, 17.7), (0, -.5, 20), STONE)
    m.quad((5, -.5, 15), (0, -.5, 15), (0, -.5, 20), (5, -.5, 17.7), STONE)
    for k in (-1, 1):
        a, b = (0, 20), (5*k, 17.7)
        if k < 0:
            a, b = b, a
        lo = [(a[0], y, a[1]) for y in (-1.06, -.38)]
        hi = [(b[0], y, b[1]) for y in (-1.06, -.38)]

        def up(p):
            return p[0], p[1], p[2]+.2
        m.quad(up(lo[0]), up(hi[0]), up(hi[1]), up(lo[1]), PALE)
        m.quad(lo[0], hi[0], up(hi[0]), up(lo[0]), PALE)
        m.quad(hi[1], lo[1], up(lo[1]), up(hi[1]), PALE)
        # Pierced parapet: a shadow band with plain medallions between ribs.
        def slope(x, drop, out):
            return w.pt(5+x*k, 20-.46*x-drop, out)
        ends = (.32, 4.55)
        q = [slope(ends[0], 1.12, .02), slope(ends[1], 1.12, .02), slope(ends[1], .12, .02), slope(ends[0], .12, .02)]
        m.quad(*(q if k > 0 else [q[1], q[0], q[3], q[2]]), SHADE)
        q = [slope(0, 1.3, .1), slope(4.6, 1.3, .1), slope(4.6, 1.1, .1), slope(0, 1.1, .1)]
        m.quad(*(q if k > 0 else [q[1], q[0], q[3], q[2]]), PALE)
        if m.detail:
            for i in range(7):
                x = ends[0]+(i+.5)*(ends[1]-ends[0])/7
                disc(w, 5+k*x, 20-.46*x-.62, .235, PALE, .08)
                x += (ends[1]-ends[0])/14
                w.panel(5+k*x, 20-.46*x-1.12, .085, 1, PALE, .07)
    if m.detail:
        mould(w, 5, 7.4, 5.7, 8.75, 3.45, .3, PALE, .1, 7)
        for k in (-1, 1):
            w.box(5+k*3.05, 0, .42, .3, 7.4, PALE, .14)
            w.box(5+k*3.05, 7.4, .3, .22, 1.3, TRIM, .12)
        w.box(1.05, 6.5, 2.1, .16, .2, TRIM, .05)
        w.box(8.95, 6.5, 2.1, .16, .2, TRIM, .05)
    # Recessed portal wall, great window, small lights and twin doors.
    r = m.wall((-5, .55), (5, .55))
    pane(r, 5, FLOOR, 5.7, 16.15-FLOOR, 3.45, STONE, 0, 7)
    pane(r, 5, 8.9, 3.0, 5.75, 1.75, LIT, .05, 5)
    if m.detail:
        mould(r, 5, 8.9, 3.0, 5.75, 1.75, .2, PALE, .16, 5)
        for k in (-1, 1):
            r.box(5+k*.5, 8.9, .13, .12, 4.45, PALE, .1)
        for k in (-1, 0, 1):
            mould(r, 5+k, 11.9, .86, .95, .55, .08, PALE, .13, 3)
        foil(r, 5, 13.72, .4, .13, .09, 10)
        for k in (-1, 1):
            foil(r, 5+k*.78, 13.12, .22, .13, .07)
        for z in (10.1, 11.2):
            r.panel(5, z, 2.9, .05, LEAD, .09)
        r.box(5, 8.55, 3.5, .3, .22, TRIM, .12)
        r.box(5, 7.05, 5.6, .24, .18, TRIM, .1)
    for k in (-1, 0, 1):
        r.panel(5+k, 7.5, .72, .85, DARK, .05)
    for k in (-1, 1):
        s = 5+k*1.36
        pane(r, s, FLOOR, 2.1, 4.7, 1.45, PALE, .06)
        r.panel(s, FLOOR, 1.86, 2.95, OAK, .12)
        if m.detail:
            mould(r, s, FLOOR, 2.1, 4.7, 1.45, .17, TRIM, .2)
            foil(r, s, 5.35, .32, .11, .08, 10, TRIM)
            r.box(s, 4.75, 2.05, .2, .16, TRIM, .12)
            r.panel(s, FLOOR, .05, 2.95, "3d281a", .17)
            for i in (-1, 1):
                for j in range(3):
                    r.panel(s+i*.46, FLOOR+.25+j*.9, .6, .7, "a5703f", .16)
                    r.panel(s+i*.46, FLOOR+.35+j*.9, .38, .5, "5b3820", .19)
    if m.detail:
        # Blank corbel and canopy between the doors.
        r.box(5, 5.0, .36, .34, .3, TRIM, .18)
        r.box(5, 6.55, .42, .36, .22, TRIM, .18)
        m.light(0, -.4, 5.4, 6.5, "ffc27e")
        m.light(0, -1.2, 9.5, 8, "ffc58a")


def entrance(m):
    n = 9 if m.detail else 3
    block(m, -2.95, 2.95, -2.1, .55, 0, FLOOR, TRIM, PALE)
    for i in range(n):
        block(m, -2.95, 2.95, -2.1-(i+1)*3/n, -2.1-i*3/n, 0, FLOOR*(n-i-.5)/n, TRIM, PALE)
    for k in (-1, 1):
        x0, x1 = sorted((k*2.95, k*3.6))
        block(m, x0, x1, -2.2, -.9, 0, 2.6, STONE, PALE)
        ring = [(x0, -4.9), (x1, -4.9), (x1, -2.2), (x0, -2.2)]
        low, high = 1.15, 2.6
        m.quad((*ring[0], low), (*ring[1], low), (*ring[2], high), (*ring[3], high), PALE)
        m.quad((x1, -4.9, 0), (x1, -2.2, 0), (x1, -2.2, high), (x1, -4.9, low), STONE)
        m.quad((x0, -2.2, 0), (x0, -4.9, 0), (x0, -4.9, low), (x0, -2.2, high), STONE)
        block(m, x0-.17, x1+.17, -5.75, -4.8, 0, 1.4, STONE, PALE)
        if m.detail:
            lamp(m, k*3.27, -5.27, 1.4, 3.3, IRON)
        else:
            m.light(k*3.27, -5.27, 4.5, 6.8, "ffba63", True)
        block(m, *sorted((k*4.1, k*8.6)), -2.75, -2.45, 0, .5, TRIM)
        if m.detail:
            for i in range(4):
                shrub(m, k*(4.7+i*1.15), -1.85-.12*(i % 2), 0, .5+.07*(i % 3), "5a8050", 7)
    if m.detail:
        m.rail([(0, -5.0, 1.0), (0, -2.1, 2.75), (0, -1.2, 2.75)], .04, IRON, 4)
        for y, z in ((-5, 0), (-3.55, .9), (-2.1, 1.8), (-1.2, 1.8)):
            m.beam((0, y, z), (0, y, z+.98), .035, IRON, 4)


def turrets(m):
    for k in (-1, 1):
        x = k*5.4
        block(m, *sorted((k*4.8, k*6)), -1.5, .6, 0, 8.6, STONE)
        gablet(m, *sorted((k*4.8, k*6)), -1.5, -.9, 8.6, 1.3, PALE, False)
        block(m, *sorted((k*4.85, k*6)), -.9, .6, 8.6, 15.8, STONE)
        m.column(x, -1.02, 8.6, .56, 8.4, STONE, 8 if m.detail else 5, .5, phase=tau/16)
        m.column(x, -1.02, 16.9, .62, .8, PALE, 8 if m.detail else 5, .4, phase=tau/16)
        m.column(x, -1.02, 17.6, .34, 1.6, PALE, 8 if m.detail else 5, phase=tau/16)
        spire(m, x, -1.02, 19.15, .4, 2.55)
        if m.detail:
            m.column(x, -1.02, 11.3, .65, .28, TRIM, 8, .58, phase=tau/16)
            for i in range(8):
                a = tau*(i+.5)/8
                m.column(x+.5*cos(a), -1.02+.5*sin(a), 16.2, .1, 1.5, PALE, 4, 0)
            for i in (5, 6, 7):
                a = tau*i/8
                m.beam((x+.54*cos(a), -1.02+.54*sin(a), 11.6), (x+.49*cos(a), -1.02+.49*sin(a), 16.2), .055, TRIM, 4)
        # Broad flat shoulders hide the low end of the nave roof.
        x0, x1 = sorted((k*6, k*8.3))
        block(m, x0, x1, .3, 1.15, 0, 11.9, STONE)
        block(m, x0, x1, .5, 1.15, 11.9, 15.35, STONE, PALE)
        if m.detail:
            block(m, x0, x1, .18, .55, 11.8, 12.05, TRIM)
            block(m, *sorted((k*6, k*8.42)), .38, 1.27, 15.15, 15.42, PALE)
            f = m.wall((x0, .3), (x1, .3))
            f.panel(1.15, 1.9, .7, 1.25, DARK, .05)
            f.box(1.15, 1.72, 1, .16, .16, PALE, .06)
    # Plain stone finial and cross.
    m.box(0, -.72, 19.5, .5, .56, 1.25, PALE)
    m.column(0, -.72, 20.7, .2, .75, PALE, 6, .1)
    m.box(0, -.72, 21.4, .15, .15, 1.05, PALE)
    m.box(0, -.72, 21.85, .72, .15, .15, PALE)


def nave(m):
    # The survey gives one continuous pitch over nave and side walls.
    for k in (-1, 1):
        for x0, x1, y0, y1 in ((0, 6, -.5, .8), (0, 8.42, .8, 28.3), (0, 5.9, 28.3, 33.1)):
            q = [(k*x0, y0, ridge(x0)), (k*x1, y0, ridge(x1)), (k*x1, y1, ridge(x1)), (k*x0, y1, ridge(x0))]
            m.quad(*(q if k > 0 else q[::-1]), SLATE)
        e = m.wall((8.3, .8), (8.3, 28.3)) if k > 0 else m.wall((-8.3, 28.3), (-8.3, .8))

        def at(y):
            return y-.8 if k > 0 else 28.3-y
        e.panel(13.75, 0, 27.5, 14.45, STONE, 0)
        e.box(13.75, 13.95, 27.5, .28, .42, PALE, .06)
        if m.detail:
            e.box(13.75, 3.95, 27.5, .16, .2, TRIM, .04)
            e.box(13.75, 0, 27.5, .3, .75, TRIM, .02)
        for y in (1.15, 5.6, 9.8, 14.1, 18.4):
            x0, x1 = sorted((k*8.3, k*8.9))
            block(m, x0, x1, y-.54, y+.54, 0, 10.6, STONE)
            gablet(m, x0, x1, y-.54, y+.54, 10.6, 1.9, PALE)
            if m.detail:
                block(m, *sorted((k*8.3, k*9.15)), y-.62, y+.62, 0, 4.1, STONE, PALE)
        for i, y in enumerate((3.4, 7.7, 11.95, 16.25, 20.4)):
            lit = i in ((1, 4) if k > 0 else (0, 3))
            stained(e, at(y), 5.7, 2.3, 7.2, 1.75, LIT if lit else DARK)
            if m.detail and not (i == 0):
                e.panel(at(y), 1.5, 1.35, 1.35, DARK, .05)
                e.panel(at(y), 1.5, .1, 1.35, PALE, .08)
        # Wider gabled bay toward the chancel.
        x0, x1 = sorted((k*8.3, k*9.1))
        block(m, x0, x1, 22.6, 27, 0, 11.9, STONE)
        gablet(m, x0, x1, 22.6, 27, 11.9, 1.45, PALE)
        for y in (22.6, 27):
            a, b = sorted((k*8.6, k*9.5))
            block(m, a, b, y-.34, y+.34, 0, 12.1, STONE)
            gablet(m, a, b, y-.34, y+.34, 12.1, .6, PALE)
        t = m.wall((9.1, 22.6), (9.1, 27)) if k > 0 else m.wall((-9.1, 27), (-9.1, 22.6))
        stained(t, 2.2, 5.4, 2.5, 6.2, 1.8, DARK)
        # Low rooms at the rear corners.
        x0, x1 = sorted((k*5.9, k*8))
        block(m, x0, x1, 28.3, 33.3, 0, 8.5, STONE, SLATE)
        side = m.wall((8, 28.3), (8, 33.3)) if k > 0 else m.wall((-8, 33.3), (-8, 28.3))
        side.box(2.5, 8.3, 5.1, .3, .35, PALE, 0)
        for s in (1.4, 3.6):
            side.panel(s, 4.7, .8, 2.2, DARK, .05)
            side.panel(s, 1.2, .8, 1.5, DARK, .05)
        n = m.wall((x1, 33.3), (x0, 33.3))
        n.box(1.05, 8.3, 2.2, .3, .35, PALE, 0)
        n.panel(1.05, 4.7, .8, 2.2, DARK, .05)
        # Exposed upper wall and closing face behind the aisle.
        c = m.wall((5.9, 28.3), (5.9, 33.3)) if k > 0 else m.wall((-5.9, 33.3), (-5.9, 28.3))
        c.panel(2.5, 8.5, 5, ridge(5.9)-8.5, STONE, 0)
        c.box(2.5, 15.35, 5, .28, .42, PALE, .04)
        q = [(k*8.3, 28.3, 0), (k*5.9, 28.3, 0), (k*5.9, 28.3, ridge(5.9)), (k*8.3, 28.3, ridge(8.3))]
        m.quad(*(q if k > 0 else q[::-1]), STONE)
        # Rear corner buttresses and their smaller pinnacles.
        x0, x1 = sorted((k*4.4, k*5.55))
        block(m, x0, x1, 33.3, 34.3, 0, 11.6, STONE)
        block(m, x0, x1, 33.3, 34, 11.6, 13.6, STONE, PALE)
        spire(m, k*4.95, 33.72, 13.6, .34, 3.1, 3)
    # Rear gable and Connick's round window above the altar.
    m.prism([(-5.9, 33.3), (-5.9, 33.0), (5.9, 33.0), (5.9, 33.3)][::-1], 0, 15.8, STONE)
    g = m.wall((5.9, 33.3), (-5.9, 33.3))
    m.tri(g.pt(0, 15.8, 0), g.pt(11.8, 15.8, 0), g.pt(5.9, 19.15, 0), STONE)
    m.rail([(-5.95, 33.2, 15.95), (0, 33.2, 19.2), (5.95, 33.2, 15.95)], .2, PALE, 4)
    disc(g, 5.9, 12.5, 1.9, DARK, .05, 16 if m.detail else 8)
    if m.detail:
        foil(g, 5.9, 12.5, 1.9, .12, .24, 16)
        foil(g, 5.9, 12.5, .55, .11, .1, 8)
        for i in range(8):
            a = tau*(i+.5)/8
            foil(g, 5.9+1.22*cos(a), 12.5+1.22*sin(a), .4, .1, .07, 6)
        g.box(5.9, 4, 8.6, .16, .2, TRIM, .04)
        g.box(5.9, 8.7, 8.6, .16, .2, TRIM, .04)


def arcade(m, k):
    """Covered walk open to the plaza and the lawn, returning to its neighbour."""
    def wall(a, b):
        return m.wall(a, b) if a[0] < b[0] else m.wall(b, a)
    inner, outer = 8.9, 34.1
    leg = 30.55
    south, north = 1.1, 5.5
    count = 5
    step = (leg-inner)/count

    def top(_):
        return 6.75
    x0, x1 = sorted((k*inner, k*leg))
    f = m.wall((x0, south), (x1, south))
    b = m.wall((x1, north), (x0, north))
    for w in (f, b):
        for i in range(count):
            bay(w, i*step, (i+1)*step, (i+.5)*step, 3.1, 0, 3.3, 1.55, top, STONE, .5)
            # Inside face, seen through the opposite arches.
            back = m.wall(w.xy(w.length, -.5), w.xy(0, -.5))
            bay(back, i*step, (i+1)*step, (i+.5)*step, 3.1, 0, 3.3, 1.55, top, STONE, 0)
            if m.detail:
                mould(w, (i+.5)*step, 2.2, 3.1, 2.65, 1.55, .2, PALE, .06)
        if m.detail:
            for i in range(count+1):
                s = min(max(i*step, .35), w.length-.35)
                w.box(s, 0, .62, .5, 2.2, STONE, .22, PALE)
                w.box(s, 2.2, .5, .34, 2.6, STONE, .15, PALE)
                w.box(s, 6.7, .55, .62, .85, PALE, -.15)
            w.box(w.length/2, 5.45, w.length, .16, .18, TRIM, .04)
        w.box(w.length/2, 6.75, w.length+.1, .7, .3, PALE, -.2)
    # Short return, its outer side closed against the neighbour's court.
    x0, x1 = sorted((k*leg, k*outer))
    y0 = -2.8
    inside = m.wall((k*leg, y0), (k*leg, south)) if k < 0 else m.wall((k*leg, south), (k*leg, y0))
    outside = m.wall((k*outer, north), (k*outer, y0)) if k < 0 else m.wall((k*outer, y0), (k*outer, north))
    bay(inside, 0, inside.length, inside.length/2, 2.3, 0, 3.3, 1.35, top, STONE, .5)
    outside.panel(outside.length/2, 0, outside.length, 6.75, STONE, 0)
    n = m.wall((x1, north), (x0, north))
    bay(n, 0, n.length, n.length/2, 2.3, 0, 3.3, 1.35, top, STONE, .5)
    m.quad((x0, y0, 0), (x1, y0, 0), (x1, y0, 6.75), (x0, y0, 6.75), STONE)
    for w in (inside, outside, n):
        w.box(w.length/2, 6.75, w.length+.1, .7, .3, PALE, -.2)
    # Dark roof sits just inside the coping. A pale ceiling closes the walk.
    for a0, a1, b0, b1 in ((*sorted((k*inner, k*leg)), south+.4, north-.4), (*sorted((k*leg, k*(outer-.4))), y0, north-.4)):
        block(m, a0, a1, b0, b1, 6.7, 6.9, SHADE, SLATE)
        m.quad((a0, b1, 5.6), (a1, b1, 5.6), (a1, b0, 5.6), (a0, b0, 5.6), PALE)
    for i in (0, 2, 4):
        m.light(k*(inner+(i+.5)*step), (south+north)/2, 4.7, 6, "ffbd78", m.detail)


def build(m):
    nave(m)
    facade(m)
    turrets(m)
    entrance(m)
    arcade(m, -1)
    arcade(m, 1)
