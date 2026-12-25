"""Los Angeles Theatre, 615 South Broadway, 1931.

Broadway is on the negative Y side. The origin is at grade on the middle of
the terracotta front. Extents and heights follow the federal lidar. Ornament,
bays and openings are original simplifications. All sign faces are blank.
"""
from math import cos, pi, sin, sqrt, tau

from art import (ashlar, brass, glass, lit, metal,
                 rectangle, warm, washed)

PLACE = dict(
    name="Los Angeles Theatre",
    at=[-118.25249956, 34.04634695],
    angle=52.4,
    group="attraction",
    view=[0, 5, 10, 19.4, 43, -30],
    detail=58,
    replace=[[[-18.95, -.2], [18.85, -.2], [18.85, 34.8], [16.05, 34.8], [16.05, 82.3],
              [-17.3, 82.3], [-17.3, 34.8], [-18.95, 34.8]]],
    lot=dict(ground=[[-19.3, -.9], [19.2, -.9], [19.2, 35.4], [17.4, 35.4], [17.4, 82.7],
                     [-18.2, 82.7], [-18.2, 35.4], [-19.3, 35.4]], surface="plaza"),
)

TERRA = ashlar("ded2bd")
CREAM = "eee4d1"
SHADE = "bdae97"
DEEP = "93866f"
NICHE = "d2cdc7"
STUCCO = "d5cbbb"
CONCRETE = "aaa08f"
ROOF = "b4b8b8"
ROOF2 = "a3a7a8"
UNIT = "bcc1c1"
MARBLE = "8b5846"
RED = "a92f2c"
GOLD = brass("c79a4c")
GILT = "aa8447"
BLUE = metal("49699d")
DARK = "2c2a2b"
PANE = glass("35424c")
NEON = lit("ff9a4e")
BOARD = lit("f4eee0")

ARCH = 2.36        # niche half width
SPRING = 15.5
CROWN = 25.7


def slab(m, x0, x1, y0, y1, z0, z1, tint, top=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, tint, top=top, bottom=bottom)


# ---------------------------------------------------------------- auditorium

def auditorium(m):
    w, e, s, n = -15.55, 16.05, 34.8, 73
    m.prism([(w, s), (e, s), (e, 78.3), (w, 78.3)], 0, 21.1, CONCRETE, cap=False)
    # Low edge, a short steep rise, then a shallow double slope.
    outer = [(w, s), (e, s), (e, n), (w, n)]
    inner = [(-12.6, 36.9), (12.9, 36.9), (12.9, 69.2), (-12.6, 69.2)]
    m.sides(outer, 21.1, inner, 22.5, ROOF)
    a, b, c, d = [(*p, 22.5) for p in inner]
    r0, r1 = (.15, 37.6, 24), (.15, 68.2, 24)
    m.quad(a, r0, r1, d, ROOF)
    m.quad(b, c, r1, r0, ROOF)
    m.tri(a, b, r0, ROOF)
    m.tri(c, d, r1, ROOF)
    # Stage end, with the proscenium wall just above the roofs.
    slab(m, w, e, n, 78.3, 21.1, 21.35, CONCRETE, ROOF2)
    slab(m, w, e, 72.7, 73.2, 21.1, 22.1, CONCRETE)
    slab(m, 11.7, 15.7, 69.4, 73, 21.1, 24.1, STUCCO, ROOF)
    # The upstage bustle behind the lower floors of the neighbor.
    slab(m, w, e, 78.3, 82.3, 0, 8.5, CONCRETE, ROOF2)
    # Balcony exit enclosure steps down the southwest wall.
    steps = [(36, 45, 11.7), (45, 52, 7.1), (52, 58, 4.9), (58, 67, 2.6)]
    for y0, y1, z in steps:
        slab(m, -17.25, w, y0, y1, 0, z, STUCCO, ROOF2)
    if m.detail:
        for y in (46.5, 58.2, 69.9):
            slab(m, w-.09, w, y, y+.45, 11.8, 21.1, SHADE)
            slab(m, e, e+.09, y, y+.45, 0, 21.1, SHADE)
        for x0, x1, y0, y1 in ((w, w+.3, s, 78.3), (e-.3, e, s, 78.3), (w, e, 78, 78.3)):
            slab(m, x0, x1, y0, y1, 21.1, 21.6, CONCRETE)
        for x, y in ((-6, 48), (7, 59)):
            m.column(x, y, 23, .5, .95, UNIT, 8)


# --------------------------------------------------------- lobby and its roof

def lobby(m):
    w, e = -5.75, 5.8
    m.prism([(w, 3), (e, 3), (e, 34.8), (w, 34.8)], 3.9, 18.5, STUCCO, cap=ROOF)
    # The entrance is a real recess below the facade.
    for x in (w, e):
        slab(m, min(x, x*1.06), max(x, x*1.06), .9, 34.8, 0, 3.9, STUCCO)
    m.quad((w, 5.6, 0), (e, 5.6, 0), (e, 5.6, 3.9), (w, 5.6, 3.9), DARK)
    m.quad((w, 5.6, 3.9), (e, 5.6, 3.9), (e, .9, 3.9), (w, .9, 3.9), "d8b98a")
    for i, x in enumerate((-4.2, -2.1, 2.1, 4.2)):
        slab(m, x-.8, x+.8, 5.42, 5.56, .1, 2.7, warm("9c7449") if i in (0, 2) else PANE)
    # A ticket booth sits on the center line.
    m.column(0, 3.2, 0, .85, 2.5, GOLD, 8, cap=MARBLE)
    slab(m, w, w+.25, 3.2, 25.5, 18.5, 19.4, STUCCO)
    slab(m, e-.25, e, 3.2, 25.5, 18.5, 19.4, STUCCO)
    slab(m, -1.65, 1.7, 4.9, 8.4, 18.5, 21, STUCCO, ROOF2)
    # Fan and projection rooms rise between lobby and auditorium.
    slab(m, w, 6.1, 25.4, 36, 18.5, 23.2, STUCCO, ROOF)
    slab(m, w, 6.1, 25.4, 25.7, 23.2, 23.8, STUCCO)
    if m.detail:
        slab(m, w, w+.25, 25.7, 36, 23.2, 23.6, STUCCO)
        slab(m, 5.85, 6.1, 25.7, 36, 23.2, 23.6, STUCCO)
        slab(m, 3, 4.6, 28, 30, 23.2, 24.05, UNIT)
        slab(m, -3.4, -2.2, 25.3, 25.4, 18.6, 20.7, DARK)
        slab(m, 1.6, 3.4, 25.3, 25.4, 20.2, 21.6, DEEP)
        for i in range(6):
            y = 4.4+i*4.05
            for x0, x1 in ((w-.28, w), (e, e+.28)):
                slab(m, x0, x1, y, y+.5, 11.2, 18.9, SHADE)
            if i < 5:
                slab(m, w-.06, w, y+1, y+3.5, 11.7, 14.1, DEEP)
                slab(m, e, e+.06, y+1, y+3.5, 11.7, 14.1, DEEP)


# ----------------------------------------------------------- terracotta front

def crest(x):
    """Swan-neck cornice above the arch."""
    t = min(1, abs(x)/2.85)
    return 20.05+1.75*(.5+.5*cos(pi*t))


def urn(m, x, y, z):
    n = 10 if m.detail else 6
    slab(m, x-.5, x+.5, y-.5, y+.5, z, z+1.25, TERRA, CREAM)
    profile = [(.28, 1.25), (.2, 1.5), (.62, 2.05), (.66, 2.45), (.4, 2.85), (.5, 3.1)]
    m.lathe(x, y, [(r, z+h) for r, h in profile], CREAM, n)
    m.column(x, y, z+3.1, .5, .15, SHADE, n)
    if m.detail:
        for s in (-1, 1):
            m.rail([(x+s*.55, y, z+2.05), (x+s*.95, y, z+2.4),
                    (x+s*.88, y, z+2.9), (x+s*.45, y, z+2.85)], .07, CREAM, 4)


def obelisk(m, x, y, z):
    slab(m, x-.5, x+.5, y-.5, y+.5, z, z+1.3, TERRA, CREAM)
    if m.detail:
        slab(m, x-.6, x+.6, y-.6, y+.6, z+1.3, z+1.48, CREAM)
    m.prism(rectangle(x, y, .8, .8), z+1.3, z+2.5, CREAM, roof=rectangle(x, y, .4, .4))


def column(m, x, y):
    """Fluted giant order with a patterned lower drum and a leafy capital."""
    n = 24 if m.detail else 8
    r = .57
    slab(m, x-.72, x+.72, y-.72, y+.9, 6.7, 7.6, TERRA, CREAM)
    if m.detail:
        m.column(x, y, 7.6, .7, .28, CREAM, 12)
        m.column(x, y, 7.88, .62, .72, SHADE, 12, cap=False)
        m.column(x, y, 8.6, .66, .14, CREAM, 12)
        flute = [(x+(r if i % 2 else r-.09)*cos(tau*i/n), y+(r if i % 2 else r-.09)*sin(tau*i/n))
                 for i in range(n)]
        m.prism(flute, 8.74, 16.45, "ded2bd", cap=False)
        # Diapered lower third.
        for j in range(5):
            m.column(x, y, 8.95+j*.46, r+.035, .2, SHADE, 12, cap=False)
        m.column(x, y, 11.3, .63, .13, CREAM, 12)
    else:
        m.column(x, y, 7.6, r, 8.85, "ded2bd", n, cap=False)
    m.column(x, y, 16.45, .54, 1.05, CREAM, 8, upper=.8, cap=False)
    if m.detail:
        for z, q, h in ((16.55, .62, .42), (16.95, .74, .42)):
            for i in range(8):
                a = tau*(i+.5*(z > 16.8))/8
                m.box(x+q*cos(a), y+q*sin(a), z, .13, .25, h, SHADE, a, bottom=False)
    slab(m, x-.8, x+.8, y-.8, y+.8, 17.5, 17.75, CREAM, bottom=True)
    # Its own projecting block of entablature.
    slab(m, x-.7, x+.7, y-.7, .95, 17.75, 19.65, TERRA, bottom=m.detail)
    slab(m, x-.95, x+.95, y-1, .95, 19.65, 20.05, CREAM, bottom=True)
    if m.detail:
        slab(m, x-.78, x+.78, y-.78, .95, 18.25, 18.42, CREAM)
        m.beam((x, y-.68, 18.98), (x, y-.8, 18.98), .3, CREAM, 10)
        disk = [(x+.3*cos(tau*i/10), y-.81, 18.98+.3*sin(tau*i/10)) for i in range(10)]
        for p, q in zip(disk, disk[1:]+disk[:1]):
            m.tri((x, y-.81, 18.98), p, q, SHADE)
        for i in range(5):
            u = x-.64+i*.32
            slab(m, u-.08, u+.08, y-.92, y-.7, 19.45, 19.65, SHADE)


def niche(m):
    """Ribbed apse behind an arched opening."""
    n = 12 if m.detail else 6
    plane, depth = .9, 1.95
    def at(i, k, inset=0):
        a, t = pi*i/n, pi/2*k
        r = (ARCH-inset)*cos(t)
        return (-r*cos(a), plane+(depth-inset)*sin(a)*cos(t), SPRING+(ARCH-inset)*sin(t))
    for i in range(n):
        a, b = at(i, 0), at(i+1, 0)
        m.quad((*a[:2], 9.2), (*b[:2], 9.2), b, a, NICHE)
        rows = 4 if m.detail else 2
        for j in range(rows):
            p, q = at(i, j/rows), at(i+1, j/rows)
            r, s = at(i+1, (j+1)/rows), at(i, (j+1)/rows)
            m.tri(p, q, r, NICHE)
            if j < rows-1:
                m.tri(p, r, s, NICHE)
    if m.detail:
        for i in range(1, n, 2):
            foot = at(i, 0, .05)
            path = [(*foot[:2], 9.2)]+[at(i, k/4, .05) for k in range(4)]
            m.rail(path, .055, CREAM, 4)
    # Flat field cut by the same arch, up to the curved cornice.
    k = 16 if m.detail else 8
    pts = [(-ARCH*cos(pi*i/k), SPRING+ARCH*sin(pi*i/k)) for i in range(k+1)]
    for (x0, z0), (x1, z1) in zip(pts, pts[1:]):
        m.quad((x0, plane, z0), (x1, plane, z1), (x1, plane, crest(x1)), (x0, plane, crest(x0)), SHADE)
    for s in (-1, 1):
        x0, x1 = sorted((s*ARCH, s*2.85))
        m.quad((x0, plane, 9.2), (x1, plane, 9.2), (x1, plane, crest(x1)), (x0, plane, crest(x0)), TERRA)
    # Raised archivolt, a jewelled band between two pale mouldings.
    for r0, r1, out, tint in ((ARCH, ARCH+.16, .16, CREAM), (ARCH+.16, ARCH+.4, .1, DEEP),
                              (ARCH+.4, ARCH+.56, .16, CREAM)):
        if not m.detail and tint is DEEP:
            continue
        y = plane-out
        for s in (-1, 1):
            x0, x1 = sorted((s*r0, s*r1))
            m.quad((x0, y, 9.2), (x1, y, 9.2), (x1, y, SPRING), (x0, y, SPRING), tint)
        for i in range(k):
            a, b = pi*i/k, pi*(i+1)/k
            m.quad((-r0*cos(a), y, SPRING+r0*sin(a)), (-r0*cos(b), y, SPRING+r0*sin(b)),
                   (-r1*cos(b), y, SPRING+r1*sin(b)), (-r1*cos(a), y, SPRING+r1*sin(a)), tint)
    if m.detail:
        for i in range(1, 24):
            a = pi*i/24
            r = ARCH+.28
            m.box(-r*cos(a), plane-.12, SPRING+r*sin(a)-.07, .14, .1, .14, CREAM, bottom=False)
        for s in (-1, 1):
            for j in range(15):
                m.box(s*(ARCH+.28), plane-.12, 9.4+j*.41, .14, .1, .16, CREAM, bottom=False)
        # Abstract foliate relief fills the spandrels.
        for s in (-1, 1):
            for x, z, r in ((.75, 18.75, .34), (1.5, 18.4, .42), (2.25, 18.05, .4),
                            (1.05, 19.75, .4), (1.85, 19.2, .33), (2.5, 18.9, .26), (.4, 20.3, .34)):
                m.ellipsoid(s*x, plane-.05, z, r, .16, r*.8, CREAM, 6, 4)
    m.ellipsoid(0, .62, 18.75, .5, .3, .85, CREAM, 8 if m.detail else 5, 5 if m.detail else 3)


def bow(m, z0, z1, half, out, tint, cap=None):
    n = 10 if m.detail else 5
    ring = [(-half*cos(pi*i/n), .95-out*sin(pi*i/n)) for i in range(n+1)]
    m.prism(ring, z0, z1, tint, cap=cap, bottom=True)


def front(m):
    # Solid sides and back leave the arched recess open.
    for s in (-1, 1):
        x0, x1 = sorted((s*2.85, s*6.35))
        slab(m, x0, x1, .9, 3.2, 3.9, 20.05, TERRA, ROOF2, bottom=True)
        x0, x1 = sorted((s*5.7, s*6.35))
        slab(m, x0, x1, .3, 3.2, 0, 3.9, MARBLE)
    m.quad((2.85, 3.2, 3.9), (-2.85, 3.2, 3.9), (-2.85, 3.2, 20.05), (2.85, 3.2, 20.05), TERRA)
    slab(m, -2.85, 2.85, .9, 3.2, 3.9, 9.2, TERRA, CREAM, bottom=True)
    slab(m, -6.35, 6.35, -.35, .9, 3.9, 6.55, TERRA, CREAM)
    slab(m, -6.5, 6.5, -.5, .9, 6.55, 6.75, CREAM)
    niche(m)
    bow(m, 6.75, 8.05, 2.55, 1.05, TERRA)
    bow(m, 8.05, 8.3, 2.75, 1.3, CREAM)
    bow(m, 8.3, 9.2, 2.1, .75, TERRA)
    bow(m, 9.2, 9.42, 2.25, .9, CREAM)
    if m.detail:
        for x in (-1.6, 1.6):
            for u in (-.2, .2):
                m.ellipsoid(x+u, .1, 7.45, .17, .3, .5, CREAM, 6, 4)
                m.ellipsoid(x+u, .35, 8.75, .16, .25, .36, CREAM, 6, 4)
    for x in (-5.4, -3.6, 3.6, 5.4):
        column(m, x, .15)
    # Curved cornice over the arch.
    n = 14 if m.detail else 6
    for i in range(n):
        x0, x1 = -2.85+5.7*i/n, -2.85+5.7*(i+1)/n
        z0, z1 = crest(x0), crest(x1)
        y0, y1 = -.55, 3.1
        m.quad((x0, y0, z0-.4), (x1, y0, z1-.4), (x1, y0, z1), (x0, y0, z0), CREAM)
        m.quad((x0, y0, z0), (x1, y0, z1), (x1, y1, z1), (x0, y1, z0), CREAM)
        m.quad((x0, .9, z0-.4), (x1, .9, z1-.4), (x1, y0, z1-.4), (x0, y0, z0-.4), SHADE)
        m.quad((x1, y1, 20.05), (x0, y1, 20.05), (x0, y1, z0), (x1, y1, z1), TERRA)
        if m.detail:
            xm, zm = (x0+x1)/2, (z0+z1)/2
            slab(m, xm-.09, xm+.09, -.35, .9, zm-.62, zm-.4, SHADE)
    # Returns repeat the order on both exposed sides.
    for s in (-1, 1):
        for y in (1.25, 2.6):
            x0, x1 = sorted((s*6.35, s*6.62))
            slab(m, x0, x1, y-.4, y+.4, 11.9, 17.6, CREAM)
        x0, x1 = sorted((s*5.95, s*6.7))
        slab(m, x0, x1, .9, 3.3, 19.6, 20.05, CREAM, bottom=True)
        if m.detail:
            slab(m, x0, x1, .9, 3.3, 17.5, 17.75, CREAM, bottom=True)
        x0, x1 = sorted((s*2.85, s*6.35))
        slab(m, x0, x1, .7, 3.1, 20.05, 20.75, TERRA, CREAM)
        obelisk(m, s*5.4, .1, 20.4)
        obelisk(m, s*5.75, 2.45, 20.4)
        urn(m, s*3.55, .1, 20.38)
        slab(m, s*3.55-.85, s*3.55+.85, -.6, .7, 20.05, 20.4, TERRA, CREAM)
        slab(m, s*5.4-.8, s*5.4+.8, -.6, .7, 20.05, 20.4, TERRA, CREAM)
    pediment(m)


def pediment(m):
    """The small temple at the summit."""
    slab(m, -1.35, 1.35, .7, 2.85, 20.05, 24.05, TERRA)
    for s in (-1, 1):
        x0, x1 = sorted((s*1.0, s*1.6))
        slab(m, x0, x1, .4, 2.9, 21.2, 23.75, CREAM)
        # Scrolled buttress.
        a, b = s*1.6, s*2.75
        ring = [(a, 21), (b, 20.4), (s*2.65, 21.4), (s*2.1, 21.9), (s*1.85, 23), (a, 23.3)]
        for i in range(1, len(ring)-1):
            for y, flip in ((.75, s < 0), (2.3, s > 0)):
                p = [(ring[j][0], y, ring[j][1]) for j in (0, i, i+1)]
                m.tri(*(p[::-1] if flip else p), TERRA)
        for p, q in zip(ring[1:], ring[2:]):
            v = [(p[0], .75, p[1]), (p[0], 2.3, p[1]), (q[0], 2.3, q[1]), (q[0], .75, q[1])]
            m.quad(*(v if s < 0 else v[::-1]), CREAM)
        if m.detail:
            m.beam((s*2.4, .55, 21.05), (s*2.4, 2.35, 21.05), .4, CREAM, 10)
    front_wall = m.wall((-1.35, .7), (1.35, .7))
    front_wall.arch(1.35, 21.75, 1.25, 1.75, DEEP, .05, 8 if m.detail else 4)
    slab(m, -1.95, 1.95, .1, 3, 23.75, 24.1, CREAM, bottom=True)
    n = 8 if m.detail else 4
    arc = [(-1.95+3.9*i/n, 24.1+1.0*sin(pi*i/n)) for i in range(n+1)]
    for (x0, z0), (x1, z1) in zip(arc, arc[1:]):
        m.quad((x0, .1, 24.1), (x1, .1, 24.1), (x1, .1, z1), (x0, .1, z0), TERRA)
        m.quad((x1, 3, 24.1), (x0, 3, 24.1), (x0, 3, z0), (x1, 3, z1), TERRA)
        m.quad((x0, .1, z0), (x1, .1, z1), (x1, 3, z1), (x0, 3, z0), CREAM)
    m.ellipsoid(0, .5, 24.95, .5, .4, CROWN-24.95, CREAM, 8, 5)
    if m.detail:
        for s in (-1, 1):
            m.ellipsoid(s*.62, .35, 24.75, .32, .3, .5, CREAM, 6, 4)
            m.ellipsoid(s*1.05, .35, 24.6, .27, .27, .33, CREAM, 6, 4)


# ------------------------------------------------------------ marquee, blade

def marquee(m):
    ring = [(-6.25, -.36), (-1.95, -3.4), (1.95, -3.4), (6.25, -.36)]
    m.prism(ring, 3.45, 5.75, RED, cap=DEEP)
    m.cap(ring[::-1], 3.45, "d9c39a")
    for a, b in zip(ring, ring[1:]):
        face = m.wall(a, b)
        s = face.length/2
        face.panel(s, 3.88, face.length-.4, 1.42, BOARD, .05)
        face.panel(s, 3.53, face.length, .1, NEON, .07)
        face.panel(s, 5.5, face.length, .1, NEON, .07)
        if m.detail:
            face.panel(s, 3.7, face.length, .07, GOLD, .08)
            for j in range(1, 5):
                face.panel(s, 3.88+j*.284, face.length-.4, .025, "8b877d", .07)
            for t in (.12, face.length-.12):
                face.box(t, 3.45, .16, .14, 2.3, GOLD, .06)
        if face.length > 4.5:
            # Blank carrier for the omitted name.
            face.box(s, 5.75, face.length-1.3, .24, .62, RED, -.25)
            face.box(s-face.length*.42, 5.75, .6, .4, .5, GOLD, -.25)
            face.box(s+face.length*.42, 5.75, .6, .4, .5, GOLD, -.25)
    # Clock with streamlined wings.
    n = 20 if m.detail else 10
    y, z = -3.35, 6.0
    m.beam((0, y+.3, z), (0, y-.05, z), .92, BLUE, n)
    ring = [(.76*cos(tau*i/n), y-.12, z+.76*sin(tau*i/n)) for i in range(n)]
    rim = [(.92*cos(tau*i/n), y-.05, z+.92*sin(tau*i/n)) for i in range(n)]
    for i in range(n):
        j = (i+1) % n
        m.tri((0, y-.12, z), ring[i], ring[j], washed("ddd3b0"))
        m.quad(rim[i], rim[j], ring[j], ring[i], BLUE)
    for s in (-1, 1):
        for j in range(3 if m.detail else 1):
            slab(m, *sorted((s*.85, s*(1.95-.12*j))), y-.02, y+.2, 5.8+j*.24, 5.93+j*.24+(0 if m.detail else .4), BLUE)
    if m.detail:
        for i in range(12):
            a = tau*i/12
            m.beam((.6*sin(a), y-.14, z+.6*cos(a)), (.7*sin(a), y-.14, z+.7*cos(a)), .025, DARK, 4)
        for a, d in ((5.2, .38), (1.05, .56)):
            m.beam((0, y-.16, z), (d*sin(a), y-.16, z+d*cos(a)), .03, DARK, 4)
    m.light(0, -1.6, 3.3, 7, "ffd19a")
    m.light(0, -3.7, 4.6, 5, "ffe7c4")


def blade(m):
    """Vertical name sign, kept as an empty red field in its gilded frame."""
    x, y0, y1, z0, z1 = .25, -1.75, -.55, 9.6, 21.75
    slab(m, x-.24, x+.24, y0, y1, z0, z1, GILT, bottom=True)
    m.prism(rectangle(x, (y0+y1)/2, .3, .5), z0-.5, z0, GILT, roof=rectangle(x, (y0+y1)/2, .48, 1.2), bottom=True)
    m.prism(rectangle(x, (y0+y1)/2, .48, 1.2), z1, z1+.45, GILT, roof=rectangle(x, (y0+y1)/2, .2, .3))
    for a, b in (((x-.24, y1), (x-.24, y0)), ((x+.24, y0), (x+.24, y1))):
        face = m.wall(a, b)
        face.panel(.6, z0+.3, .84, z1-z0-.6, RED, .04)
        for t in (.14, 1.06):
            face.panel(t, z0+.25, .055, z1-z0-.5, NEON, .06)
        if m.detail:
            for z in (z0+.2, z1-.27):
                face.panel(.6, z, .92, .055, NEON, .06)
    for z in (11.2, 15.6, 20.6):
        m.beam((x, y1, z), (x, .95, z+.1), .07, DARK, 4)


# --------------------------------------------------------- storefront wings

def shops(m, x0, x1, bays, lamps, head):
    """Individual glazed openings under a solid sign band. No wording."""
    face = m.wall((x0, 0), (x1, 0))
    pitch = face.length/bays
    for i in range(bays):
        s = pitch*(i+.5)
        face.panel(s, .12, pitch-.4, head, DARK, .04)
        for j in (-1, 1):
            on = (i, j) in lamps
            face.panel(s+j*(pitch-.5)/4, .5, (pitch-.8)/2, head-.65, warm("b49a78") if on else PANE, .08)
        if m.detail:
            face.box(s, head+.2, pitch-.3, .22, .5, SHADE, .1)


def finial(m, x, y, z):
    slab(m, x-.42, x+.42, y-.35, y+.35, z, z+.55, TERRA, CREAM)
    m.prism(rectangle(x, y, .6, .6), z+.55, z+1.5, CREAM, roof=rectangle(x, y, .22, .22))


def south_wing(m):
    """Surviving terracotta upper floor beside the main front."""
    w, e = -18.95, -6.35
    m.prism([(w, 0), (e, 0), (e, 34.8), (w, 34.8)], 0, 11.1, STUCCO, cap=ROOF)
    slab(m, w, e, 0, .35, 11.1, 11.95, TERRA, CREAM)
    slab(m, w-.0, e, -.3, .35, 11.75, 12.05, CREAM, bottom=True)
    slab(m, w, e, -.22, 0, 5.15, 5.45, GILT, bottom=True)
    face = m.wall((w, 0), (e, 0))
    face.panel(face.length/2, 5.45, face.length, 6.3, TERRA, .04)
    # One very wide band of glass between two carved piers.
    bays, a, b = 6, 2.05, 10.6
    face.panel((a+b)/2, 5.75, b-a, 3.4, DARK, .07)
    for i in range(bays):
        p = (b-a)/bays
        face.panel(a+p*(i+.5), 5.87, p-.14, 3.16, warm("a59273") if i in (1, 4) else PANE, .1)
    for s in (1.02, 11.6):
        face.box(s, 5.45, 1.6, .3, 6.3, TERRA, .15)
        face.box(s, 9.2, 1.75, .42, .3, CREAM, .2)
        finial(m, w+s, .05, 12.05)
        if m.detail:
            face.panel(s, 6.1, 1.05, 2.7, SHADE, .32)
            for j in range(4):
                for k in (-1, 1):
                    m.beam(face.pt(s-k*.42, 6.25+j*.6, .34), face.pt(s+k*.42, 6.85+j*.6, .34), .045, CREAM, 4)
            m.ellipsoid(*face.pt(s, 10.6, .33), .5, .18, .72, CREAM, 8, 4, 0)
            face.box(s, 11.4, 1.8, .5, .35, CREAM, .2)
    if m.detail:
        face.box(6.32, 9.2, 8.5, .22, .2, CREAM, .1)
        face.box(6.32, 11.2, 8.5, .22, .2, CREAM, .1)
        for i in range(13):
            s = 2.5+i*.637
            m.ellipsoid(*face.pt(s, 10.3+(.12 if i % 2 else -.12), .06), .27, .12, .34, SHADE if i % 2 else CREAM, 6, 4)
    shops(m, w, e, 4, {(0, 1), (2, -1)}, 3.3)
    slab(m, w, w+.25, .35, 34.8, 11.1, 11.6, STUCCO)
    slab(m, -9.9, -6.9, 25, 28.3, 11.1, 14.3, STUCCO, UNIT)
    if m.detail:
        for x, y in ((-15.6, 8), (-12, 14), (-15, 21)):
            slab(m, x, x+1.5, y, y+1.2, 11.1, 12.2, UNIT)


def north_wing(m):
    """Its original ornament is gone. The upper wall is plain stucco."""
    w, e = 6.35, 18.85
    m.prism([(w, 0), (e, 0), (e, 34.8), (w, 34.8)], 0, 11.1, STUCCO, cap=ROOF)
    slab(m, w, e, 0, .3, 11.1, 11.6, STUCCO, SHADE)
    shops(m, w, e, 4, {(1, -1), (3, 1)}, 3.1)
    slab(m, w, e, -.18, 0, 4.0, 4.2, SHADE)
    # Canvas awning over the middle shops.
    a, b = 10.1, 15.6
    m.quad((a, -1.25, 3.05), (b, -1.25, 3.05), (b, 0, 3.95), (a, 0, 3.95), "c79a35")
    m.quad((a, 0, 3.94), (b, 0, 3.94), (b, -1.25, 3.04), (a, -1.25, 3.04), "8d6d2d")
    m.quad((a, -1.25, 2.75), (b, -1.25, 2.75), (b, -1.25, 3.05), (a, -1.25, 3.05), "c79a35")
    # Blank projecting blade at the northern shops.
    slab(m, 12.4, 12.72, -1.35, -.12, 6.4, 13.4, RED, bottom=True)
    if m.detail:
        slab(m, 12.36, 12.76, -1.4, -.08, 13.3, 13.45, DARK)
        slab(m, 12.36, 12.76, -1.4, -.08, 6.35, 6.5, DARK)
    for x0, x1, y0, y1, z in ((6.2, 9, 7.7, 11.4, 13.9), (15.4, 18.7, 6, 9.4, 13.9), (8.3, 13.6, 28.2, 34.7, 14.5)):
        slab(m, max(x0, w), x1, y0, y1, 11.1, z, STUCCO, UNIT)
    if m.detail:
        slab(m, 14.5, 16.3, 14, 15.6, 11.1, 12.5, UNIT)
        slab(m, 9.6, 11.2, 18, 19.4, 11.1, 12.3, UNIT)


def build(m):
    auditorium(m)
    lobby(m)
    front(m)
    south_wing(m)
    north_wing(m)
    marquee(m)
    blade(m)
    # Shielded uplights at the feet of the columns and inside the niche.
    for x in (-4.5, 4.5):
        m.light(x, -1.1, 9.4, 8.5, "ffe2b8")
    m.light(0, .75, 10.4, 7, "b9c4ff")
    m.light(0, -1.2, 19.5, 6, "ffe2b8")
