"""Gasson Hall, Boston College. An H of gabled ranges around a belfry tower.

Local axes follow the building. +Y faces the drive and +X faces the plaza.
Heights are above the lawn on the south side.
"""
from math import sqrt, tau, pi, sin, cos
from art import ashlar, shingle, metal, glass, warm, washed, rectangle, circle

PLACE = dict(
    name="Gasson Hall",
    group="landmark",
    order=60,
    at=[-71.17048914, 42.33561863],
    angle=15.4,
    view=[0, -2, 19, 18.55, 58, 3],
    detail=70,
    replace=[[0, 0, 24, 24]],
)

ROCK = ashlar("b0a693")
TRIM = "e3dccb"
BASE = ashlar("d5cdbb")
SLATE = shingle("7f9079")
DECK = "6c6f70"
PATINA = "6f9486"
DARK = glass("38434b")
VOID = "272a2d"
LAMP = warm("8f7656")
DOOR = "70402d"
IRON = metal("343a3c")

RIDGE = 21.1
WING = 18.3          # ridge of each range, east and west of the tower
END = 23.4


def arc(w, s, z, width, rise, out, n):
    """Two-centred arch, left springing to right, rising above z."""
    r = width/2
    k = (rise*rise-r*r)/(2*r)
    pts = []
    for i in range(n+1):
        x = -r+width*i/n
        y = sqrt(max(0, (r+k)**2-(abs(x)+k)**2))
        pts.append(w.pt(s+x, z+y, out))
    return pts


def lancet(w, s, z, width, h, tint, out=.1, rise=None):
    """Pointed opening, h to its apex."""
    rise = rise or width*.62
    pts = arc(w, s, z+h-rise, width, rise, out, 8 if w.model.detail else 4)
    low = [w.pt(s-width/2, z, out), w.pt(s+width/2, z, out)]
    w.model.quad(low[0], low[1], pts[-1], pts[0], tint)
    mid = w.pt(s, z+h-rise, out)
    for a, b in zip(pts, pts[1:]):
        w.model.tri(mid, b, a, tint)


def lights(w, s, z, width, h, n, lit=()):
    """A row of sashes in one cast-stone frame. Only named rooms are lit."""
    m = w.model
    w.panel(s, z-.22, width+.5, h+.44, TRIM, .07)
    step = width/n
    if m.detail:
        for i in range(n):
            x = s-width/2+(i+.5)*step
            w.panel(x, z, step-.2, h, LAMP if i in lit else DARK, .11)
            w.panel(x, z+h*.5, step-.2, .08, TRIM, .14)
    else:
        w.panel(s, z, width-.2, h, DARK, .11)
        for i in lit:
            w.panel(s-width/2+(i+.5)*step, z, step-.2, h, LAMP, .15)


def belt(w, z, h=.3, out=.12, a=0, b=None):
    b = w.length if b is None else b
    if w.model.detail:
        w.box((a+b)/2, z, b-a, .3, h, TRIM, out-.15)
    else:
        w.panel((a+b)/2, z, b-a, h, TRIM, out)


def crenels(w, z, count, a=0, b=None, h=.75):
    b = w.length if b is None else b
    step = (b-a)/count
    for i in range(count):
        w.box(a+(i+.5)*step, z, step*.55, .42, h, TRIM, -.21)


def gable(w, s, z, half, peak, depth, coping=True):
    """Triangular stone wall with a raised coping, plus the wall's return."""
    m = w.model
    m.tri(w.pt(s-half, z), w.pt(s+half, z), w.pt(s, peak), ROCK)
    m.tri(w.pt(s+half, z, -depth), w.pt(s-half, z, -depth), w.pt(s, peak, -depth), ROCK)
    for d in (-1, 1):
        lo, hi = (s+d*half, z), (s, peak)
        a, b = w.pt(*lo, .12), w.pt(*hi, .12)
        c, e = w.pt(*hi, -depth), w.pt(*lo, -depth)
        up = lambda p: (p[0], p[1], p[2]+.38)
        q = [a, b, c, e]
        if d > 0:
            m.quad(up(a), up(b), up(c), up(e), TRIM)
            m.quad(b, a, up(a), up(b), TRIM)
            m.quad(e, c, up(c), up(e), TRIM)
        else:
            m.quad(up(b), up(a), up(e), up(c), TRIM)
            m.quad(a, b, up(b), up(a), TRIM)
            m.quad(c, e, up(e), up(c), TRIM)
        if m.detail:
            w.box(s+d*(half-.15), z-.25, .7, .62, .8, TRIM, -.15)


def roof(m, a, b, half, z, top):
    """Two slopes along the ridge a-b, open below and at the gables."""
    (x1, y1), (x2, y2) = a, b
    if x1 == x2:
        m.quad((x1+half, y1, z), (x2+half, y2, z), (x2, y2, top), (x1, y1, top), SLATE)
        m.quad((x2-half, y2, z), (x1-half, y1, z), (x1, y1, top), (x2, y2, top), SLATE)
    else:
        m.quad((x1, y1-half, z), (x2, y2-half, z), (x2, y2, top), (x1, y1, top), SLATE)
        m.quad((x2, y2+half, z), (x1, y1+half, z), (x1, y1, top), (x2, y2, top), SLATE)


def end_wall(m, side, north):
    """The gabled end of one range, four storeys of grouped sashes."""
    y = END if north else -END
    x1, x2 = sorted((side*13.8, side*23.3))
    w = m.wall((x2, y), (x1, y)) if north else m.wall((x1, y), (x2, y))
    s = w.length/2
    lift = .7 if north else 0
    # Stone frame shared by the upper two storeys, with a panel between.
    w.panel(s, 8.55, 5.5, 6.45, TRIM, .05)
    seed = (side+3+2*north)
    lights(w, s, 8.85, 5, 2.3, 4, (1,) if seed == 4 else ())
    lights(w, s, 12.35, 5, 2.35, 4, {2: (0, 1), 6: (3,)}.get(seed, ()))
    lights(w, s, 4.35+lift*.4, 5, 2.6, 4, (2,) if seed == 6 else ())
    lights(w, s, .75+lift, 4.6, 1.25 if north else 1.9, 4)
    for z in (7.55, 15.4):
        belt(w, z)
    w.panel(s, -2, w.length, 5.2, BASE, .04)
    belt(w, 3.2, .26)
    gable(w, s, 15.75, 4.85, 21.55, .55)
    if m.detail:
        w.panel(s, 17.45, 5.9, .24, TRIM, .06)
        w.panel(s, 16, .9, 1.55, TRIM, .07)
        w.panel(s, 16.15, .4, 1.2, DARK, .1)
        quoins(w)


def quoins(w, top=15.4):
    for z in range(4, int(top), 2):
        for s, d in ((0, 1), (w.length, -1)):
            w.panel(s+d*.42, z, .84, .9, TRIM, .045)
            w.panel(s+d*.27, z+.98, .54, .9, TRIM, .045)


def corner(m, side, north):
    """Castellated stair bay in the angle, holding one of four doorways."""
    y = 20.7 if north else -20.8
    x1, x2 = sorted((side*10.2, side*13.8))
    w = m.wall((x2, y), (x1, y)) if north else m.wall((x1, y), (x2, y))
    s = w.length/2
    lights(w, s, 12.35, 1.7, 2.3, 2, (1,) if side < 0 and not north else ())
    lights(w, s, 8.6, .85, 2, 1)
    belt(w, 15.4)
    belt(w, 7.55)
    w.panel(s, -2, w.length, 5.2, BASE, .04)
    crenels(w, 16.7, 2)
    foot = 2.3 if north else 0
    if not north:
        lights(w, s, 4.35, 1.7, 2.3, 2, (0,) if side > 0 else ())
    lancet(w, s, foot, 2.5, 3.65, TRIM, .12)
    lancet(w, s, foot, 1.75, 3.1, DOOR if north else VOID, .17)
    if north:
        for j in range(6 if m.detail else 3):
            n = 6 if m.detail else 3
            w.box(s, -1, 2.6, 4.2/n, 1+2.3-(2.3-.75)*j/n, BASE, 4.2/n*(j+.5))
        for d in (-1, 1):
            a, b = w.xy(s+d*1.45-.16, 4.4), w.xy(s+d*1.45+.16, 4.4)
            c, e = w.xy(s+d*1.45+.16, 0), w.xy(s+d*1.45-.16, 0)
            top = [(*a, 1.35), (*b, 1.35), (*c, 3.1), (*e, 3.1)]
            m.quad(*top, TRIM)
            ring = [a, b, c, e]
            for j in range(4):
                m.quad((*ring[j-1], -1), (*ring[j], -1), top[j], top[j-1], BASE)
    if m.detail:
        m.light(*w.xy(s, .8), foot+3.4, 6, "ffc27a")


def dormer(m, side, yc, wid, out, peak):
    """Projecting gabled bay on the long outer front."""
    x = side*out
    m.box(side*(out+22)/2, yc, -2, out-22, wid, 18, ROCK, top=False, bottom=False)
    a, b = yc-wid/2, yc+wid/2
    w = m.wall((x, a), (x, b)) if side > 0 else m.wall((x, b), (x, a))
    s = wid/2
    roof(m, tuple(sorted(((side*19.2, yc), (x, yc))))[0],
         tuple(sorted(((side*19.2, yc), (x, yc))))[1], wid/2, 16, peak-.25)
    gable(w, s, 16, wid/2, peak, .5)
    w.panel(s, 8.55, 3.9, 6.45, TRIM, .05)
    lights(w, s, 12.35, 3.4, 2.35, 3, (1,) if yc*side > 0 else ())
    lights(w, s, 8.85, 3.4, 2.3, 3)
    lights(w, s, 4.5, 3.4, 2.5, 3, (0, 1) if yc*side < 0 else ())
    lights(w, s, .9, 3.4, 1.5, 3)
    w.panel(s, -2, wid, 5.2, BASE, .04)
    for z in (3.2, 7.55, 15.4):
        belt(w, z)
    if m.detail:
        quoins(w)


def outer(m, side):
    """Long front between the bays, and the entrance at its centre."""
    x = side*23.3
    w = m.wall((x, -END), (x, END)) if side > 0 else m.wall((x, END), (x, -END))
    at = lambda y: (y+END) if side > 0 else (END-y)
    w.panel(w.length/2, -2, w.length, 5.2, BASE, .04)
    for z in (3.2, 7.55, 15.2):
        belt(w, z, .3)
    bays = [-20, -9.5, 8.7, 19.9] if side > 0 else [-20, -15.6, -4.3, 4.3, 15.2, 20]
    for i, y in enumerate(bays):
        for f, (z, h) in enumerate(((.9, 1.5), (4.5, 2.5), (8.85, 2.3), (12.35, 2.35))):
            on = (1,) if (i*3+f*5+side) % 9 == 0 else ()
            lights(w, at(y), z, 2.7, h, 3, on)
    if side > 0:
        # Broad central frontispiece behind the porch.
        c = m.wall((24.4, -6.6), (24.4, 6))
        m.box(23.2, -.3, -2, 2.4, 12.6, 18.7, ROCK, top=DECK, bottom=False)
        s = 6.6
        roof(m, (19, 0), (24.4, 0), 4, 16.7, RIDGE)
        gable(c, s, 16.7, 3.9, 21.7, .55)
        lancet(c, s, 9.4, 4.3, 6.6, TRIM, .09)
        lancet(c, s, 9.7, 3.6, 6, DARK, .13)
        if m.detail:
            for i in (-1, 0, 1):
                c.panel(s+i*.9, 9.7, .14, 5.1, TRIM, .17)
            c.panel(s, 12.3, 3.6, .15, TRIM, .17)
        for d in (-1, 1):
            lights(c, s+d*4.3, 12.35, 1.8, 2.3, 2, (0,) if d > 0 else ())
            lights(c, s+d*4.3, 8.6, 1.8, 2.2, 2)
            lights(c, s+d*4.3, 4.35, 1.8, 2.4, 2)
        for z in (3.2, 7.75, 15.4):
            belt(c, z)
        c.panel(c.length/2, -2, c.length, 5.2, BASE, .04)
        porch(m, 1, 24.4, 28.4, 0, 6.2)
    else:
        for z, h in ((8.85, 2.3), (12.35, 2.35)):
            lights(w, at(0), z, 2.7, h, 3, (2,) if z > 9 else ())
        porch(m, -1, 23.3, 27.6, -.3, 6.4)


def porch(m, side, near, far, y, top):
    m.box(side*(near+far)/2, y, -2, far-near, 5.1, top+2, BASE, top=DECK, bottom=False)
    x = side*far
    w = m.wall((x, y-2.55), (x, y+2.55)) if side > 0 else m.wall((x, y+2.55), (x, y-2.55))
    lancet(w, 2.55, .1, 3.5, 4.8, TRIM, .09)
    lancet(w, 2.55, .1, 2.6, 4.1, DOOR, .15)
    belt(w, top-.45)
    crenels(w, top, 3, h=.65)
    w.box(2.55, top, .9, .42, 1.5, TRIM, -.21)
    if m.detail:
        for s in (.3, 4.8):
            w.box(s, -1, .6, .7, top+1.5, TRIM, .1)
        w.panel(2.55, .1, .08, 3.4, TRIM, .19)
        for u in (m.wall((x, y+2.55), (side*near, y+2.55)) if side > 0 else m.wall((side*near, y+2.55), (x, y+2.55)),
                  m.wall((side*near, y-2.55), (x, y-2.55)) if side > 0 else m.wall((x, y-2.55), (side*near, y-2.55))):
            crenels(u, top, 2, h=.65)
            lancet(u, u.length/2, 1.5, 1.4, 3.1, DARK, .08)
        m.light(*w.xy(2.55, 1), 3.9, 8, "ffc27a")


def hall(m):
    """Low north hall with five broad traceried windows between buttresses."""
    m.box(0, 12.4, -2, 20.4, 13.6, 13.6, ROCK, top=DECK, bottom=False)
    w = m.wall((10.2, 19.2), (-10.2, 19.2))
    bay = w.length/5
    w.panel(w.length/2, -2, w.length, 5, BASE, .04)
    w.panel(w.length/2, 3.9, w.length, 5.9, BASE, .04)
    for z in (3, 10.1):
        belt(w, z)
    w.box(w.length/2, 11.6, w.length, .45, .55, ROCK, -.22, TRIM)
    crenels(w, 12.15, 10, h=.5)
    for i in range(5):
        s = (i+.5)*bay
        lancet(w, s, 3.75, 3.4, 6, TRIM, .09, 1.35)
        lancet(w, s, 4, 2.9, 5.5, DARK, .13, 1.2)
        if i in (1, 4):
            for j in ((0, 1) if i == 1 else (2,)):
                w.panel(s-1.08+.72*j, 4.1, .6, 2.6, LAMP, .16)
        lights(w, s, 1, 2.5, 1.2, 3)
        if m.detail:
            for j in (-1, 0, 1):
                w.panel(s+j*.72, 4, .12, 4.9, TRIM, .18)
            for z in (6.75, 8.2):
                w.panel(s, z, 2.9, .12, TRIM, .18)
    for i in range(6):
        s = min(max(i*bay, .35), w.length-.35)
        w.box(s, -1, .62, .8, 11.4, TRIM, .2)
        w.box(s, 10.4, .42, .46, 2.75, TRIM, .02)


def low_block(m):
    """South projection, two storeys under a flat roof."""
    m.box(0, -13.2, -2, 20.4, 8.2, 11, ROCK, top=DECK, bottom=False)
    w = m.wall((-10.2, -17.3), (10.2, -17.3))
    s = w.length/2
    w.panel(s, -2, w.length, 5.2, BASE, .04)
    for z in (3.2, 8.35):
        belt(w, z)
    w.box(s, 9, w.length, .42, .75, ROCK, -.21, TRIM)
    for d in (-1, 0, 1):
        n, width = (5, 5) if not d else (3, 3)
        lights(w, s+d*7.1, 5.65, width, 2.1, n, {-1: (0,), 0: (1, 3), 1: (2,)}[d])
        lights(w, s+d*7.1, .7, width, 1.9, n, (4,) if not d else ())
    for d in (-1, 1):
        for x in (3.7, 4.7) if m.detail else (4.2,):
            w.box(s+d*x, 7.4, .42, .5, 2.95, TRIM, .1)
        lancet(w, s+d*4.2, 5.7, .75, 1.9, TRIM, .08)
        lancet(w, s+d*4.2, 5.8, .4, 1.6, DARK, .12)


def crossing(m):
    """Middle range, the chapel-like gable and its great pointed window."""
    m.box(0, -1.75, -2, 20.4, 14.9, 18.3, ROCK, top=DECK, bottom=False)
    roof(m, (-WING, -.1), (WING, -.1), 4.35, 16.3, RIDGE)
    w = m.wall((-10.2, -9.2), (10.2, -9.2))
    s = w.length/2
    m.box(0, -8, 16, 6.6, 2.9, 1, ROCK, top=False, bottom=False)
    roof_y = -9.45
    front = m.wall((-3.3, roof_y), (3.3, roof_y))
    roof(m, (0, roof_y), (0, -5.5), 3.3, 17, 20.5)
    m.box(0, -9.3, 9, 6.6, .3, 8, ROCK, top=False, bottom=False)
    gable(front, 3.3, 17, 3.3, 20.8, .5)
    lancet(front, 3.3, 11.9, 3.4, 5.6, TRIM, .09, 2.2)
    lancet(front, 3.3, 12.1, 2.9, 5.1, DARK, .13, 1.95)
    lights(front, 3.3, 9.9, 3.3, 1.1, 4)
    if m.detail:
        for i in (-1, 0, 1):
            front.panel(3.3+i*.72, 12.1, .12, 3.9 if i else 4.7, TRIM, .17)
        front.panel(3.3, 14.9, 2.9, .12, TRIM, .17)
    for d in (-1, 1):
        lights(w, s+d*7.7, 12.2, 3, 1.9, 4, (1, 2) if d < 0 else (0, 3))
        lights(w, s+d*7.7, 9.9, 3, 1.1, 4)
        w.box(s+d*4.28, 9, 2, .5, 7.7, ROCK, .1, TRIM)
        w.panel(s+d*4.3, 12, .8, 2.3, TRIM, .39)
        w.panel(s+d*4.3, 12.15, .4, 2, DARK, .43)
    for z in (11.35, 15.4):
        belt(w, z)
    w.box(s, 16.3, w.length, .42, .45, TRIM, -.21)
    crenels(w, 16.7, 2, s-5.2, s-3.4, .7)
    crenels(w, 16.7, 2, s+3.4, s+5.2, .7)
    n = m.wall((10.2, 5.7), (-10.2, 5.7))
    for d in (-1, 1):
        lights(n, s+d*7.9, 12.75, 3, 1.7, 4, (2,) if d > 0 else ())
    n.box(s, 16.3, n.length, .42, .45, TRIM, -.21)


def court(m, side):
    """Inner faces of the ranges above the two low blocks."""
    x = side*10.2
    for a, b, low in ((-20.8, -9.2, 9.8), (5.7, 20.7, 12.4)):
        w = m.wall((x, b), (x, a)) if side > 0 else m.wall((x, a), (x, b))
        w.box(w.length/2, 16.3, w.length, .42, .45, TRIM, -.21)
        belt(w, 15.4)
        s = w.length/2
        for d in (-1, 1):
            lights(w, s+d*w.length*.2, 12.7, 2.6, 1.9, 3, (1,) if d*side > 0 and a > 0 else ())
            if low < 10 and d*side > 0:
                lights(w, s+d*w.length*.2, 9.95, 2.6, 1, 3)


def spandrel(w, s, r, zs, top, rise, depth):
    """Solid stone above an open pointed arch, with its soffit."""
    m = w.model
    n = 8 if m.detail else 4
    outer = arc(w, s, zs, 2*r, rise, 0, n)
    inner = arc(w, s, zs, 2*r, rise, -depth, n)
    up = lambda p: (p[0], p[1], top)
    for i in range(n):
        m.quad(outer[i], outer[i+1], up(outer[i+1]), up(outer[i]), TRIM)
        m.quad(inner[i+1], inner[i], up(inner[i]), up(inner[i+1]), TRIM)
        m.quad(outer[i+1], outer[i], inner[i], inner[i+1], TRIM)


def dial(w, s, z, r):
    """Open iron skeleton clock, without lettering."""
    m = w.model
    n = 24 if m.detail else 12
    out = .32
    for q, t in ((r, .1), (r*.7, .07)):
        for i in range(n):
            a, b = tau*i/n, tau*(i+1)/n
            p = lambda a, q: w.pt(s+q*sin(a), z+q*cos(a), out)
            m.quad(p(b, q-t), p(a, q-t), p(a, q+t), p(b, q+t), IRON)
    p = lambda a, q, e=0: w.pt(s+q*sin(a)+e*cos(a), z+q*cos(a)-e*sin(a), out+.04)
    for i in range(12):
        a = tau*i/12
        m.quad(p(a, r*.7, .1), p(a, r, .1), p(a, r, -.1), p(a, r*.7, -.1), IRON)
    for a, q in ((tau*.18, r*.55), (tau*.93, r*.85)):
        m.quad(p(a, -.3, .09), p(a, q, .05), p(a, q, -.05), p(a, -.3, -.09), IRON)


def pinnacle(m, x, y):
    """Corner turret. Eight-sided lantern, crocketed spire and finial."""
    m.column(x, y, 39, 1.52, 5.5, TRIM, 8, 1.3, phase=pi/8)
    m.column(x, y, 44.5, 1.42, .3, TRIM, 8, phase=pi/8)
    m.column(x, y, 44.8, 1.16, 5.4, TRIM, 8, .14, phase=pi/8)
    m.column(x, y, 50.2, .09, 1, TRIM, 5, .03)
    if not m.detail:
        return
    m.column(x, y, 50.25, .26, .2, TRIM, 6, .1)
    for w in m.walls(circle(x, y, 1.36, 8, pi/8)):
        lancet(w, w.length/2, 40.6, .52, 3.4, "b9b1a0", .09)
        m.tri(w.pt(.04, 44.6, .12), w.pt(w.length-.04, 44.6, .12), w.pt(w.length/2, 46.2, .02), TRIM)
    for a in range(4):
        u, v = x+1.5*cos(pi/4+a*pi/2), y+1.5*sin(pi/4+a*pi/2)
        m.box(u, v, 38.6, .5, .5, 4.2, TRIM, pi/4, bottom=False)
        m.column(u, v, 42.8, .34, 1.5, TRIM, 4, .02)


def tower(m):
    cx, cy, half = 0, -.2, 5.6
    ring = rectangle(cx, cy, 2*half, 2*half)
    m.prism(rectangle(cx, cy, 2*half+.5, 2*half+.5), 10, 21.4, ROCK, TRIM)
    m.prism(ring, 21.4, 26.6, ROCK, DECK)
    # Open belfry carried on four corners and four slim middle piers.
    c = half-1.45
    for i in (-1, 1):
        for j in (-1, 1):
            m.box(cx+i*c, cy+j*c, 26.6, 2.9, 2.9, 11, ROCK, top=False, bottom=False)
            m.box(cx+i*4.3, cy+j*4.3, 38.5, 2.75, 2.75, .3, TRIM, bottom=False)
            pinnacle(m, cx+i*4.05, cy+j*4.05)
    for w in m.walls(ring):
        s = half
        w.box(s, 26.6, .95, 1.1, 11, TRIM, -.55)
        w.box(s, 26.35, 6.5, .75, .35, TRIM, -.1)
        for d in (-1, 1):
            a = s+d*1.59
            spandrel(w, a, 1.115, 34.2, 37.6, 1.55, 1.1)
            w.box(s+d*2.85, 26.6, .5, .55, 11, TRIM, -.12)
            w.box(a, 26.6, .16, .3, 9, TRIM, -.65)
            if m.detail:
                for z in (29.4, 32.2, 34.3):
                    w.box(a, z, 2.23, .25, .16, TRIM, -.65)
                # Blind tracery between arches and parapet.
                for k in (-.6, 0, .6):
                    w.panel(a+k, 36.1, .13, 1.7, "b9b1a0", .05)
            # Stepped corner buttresses.
            for k, z in ((5.2, 21.4), (3.75, 32.4)):
                w.box(s+d*k, z, .75, .5, 38.6-z, TRIM, .02)
        w.box(s, 37.6, 2*half+.1, .6, .95, TRIM, -.2)
        w.box(s, 38.5, 2*half-3, .42, 1.9, TRIM, -.25)
        for d in (-1, 1):
            w.box(s+d*1.45, 40.4, 1.25, .42, 1.6, TRIM, -.25)
        w.box(s, 38.2, .7, .75, 4.6, TRIM, -.15)
        w.box(s, 42.8, .16, .16, 1.6, TRIM, -.15)
        w.box(s, 43.6, .75, .16, .2, TRIM, -.15)
        # Slit windows sit beside the dial.
        for d in (-1, 1):
            w.panel(s+d*1.75, 21.8, .95, 3.3, TRIM, .05)
            w.panel(s+d*1.75, 22.1, .5, 2.6, VOID, .09)
        dial(w, s, 23.4, 2)
    m.cap(ring, 38.6, DECK)
    m.cap(ring[::-1], 37.6, ROCK)
    # The north window rises above the low hall.
    w = m.wall((3, 5.72), (-3, 5.72))
    lancet(w, 3, 12.6, 3.5, 5.7, TRIM, .12, 2.2)
    lancet(w, 3, 12.8, 2.9, 5.2, DARK, .16, 1.95)
    if m.detail:
        for i in (-1, 0, 1):
            w.panel(3+i*.72, 12.8, .12, 3.9 if i else 4.8, TRIM, .2)
        w.panel(3, 15.6, 2.9, .12, TRIM, .2)


def build(m):
    for side in (-1, 1):
        x1, x2 = sorted((side*13.8, side*23.3))
        # Gabled range, and the narrow flat roof on its courtyard side.
        m.box((x1+x2)/2, 0, -2, 9.5, 2*END, 17.6, ROCK, top=False, bottom=False)
        m.box(side*12, -.05, -2, 3.6, 41.5, 18.3, ROCK, top=DECK, bottom=False)
        roof(m, (side*WING, -END+.3), (side*WING, END-.3), 5.05, 15.55, RIDGE)
        m.box(side*WING, 0, RIDGE-.12, .3, 2*END-1, .22, metal("66736a"), bottom=False)
        for north in (False, True):
            end_wall(m, side, north)
            corner(m, side, north)
        outer(m, side)
        court(m, side)
        for y in (-9.4, -14):
            m.prism(rectangle(side*14.9, y, 2.6, 1.9), 15.8, 18.6, PATINA)
    for y in (14.2, -14.6):
        dormer(m, 1, y, 5, 24.1, 20)
    for y in (9.6, -9.8):
        dormer(m, -1, y, 6, 24.3, 20.4)
    m.box(-14.9, 13.1, 16, 2.1, 2.5, 6.3, ROCK, top=TRIM, bottom=False)
    hall(m)
    low_block(m)
    crossing(m)
    tower(m)
