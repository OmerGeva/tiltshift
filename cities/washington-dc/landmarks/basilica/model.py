"""The Basilica’s tiled great dome, gabled limestone arms and Knights Tower.

Z = 0 is the upper terrace. The axis of the church runs along +Y from the
south portal to the north apse. The plan follows the District roof outline.
"""
from math import pi, cos, sin, tau, sqrt
from art import rectangle, circle, washed, ashlar, ceramic, glass, warm, brass, standing_seam
from architecture import steps
from details import roundel

PLACE = dict(
    name='Basilica of the National Shrine of the Immaculate Conception',
    at=[-77.00070417, 38.93335854],
    angle=7,
    group='landmark',
    order=44,
    detail=62,
    replace=[[5.63, -1.91, 4, 4]],
    view=[3.0, -2.0, 30.0, 17.4, 56, -38],
)

stone = ashlar("e4d7bb")
# Floodlighting is limited to the drum, portal recess and tower bands.
smooth = washed("e0d4ba")
bright = washed("ebe2d0")
trim = "ebe2d0"
shade = "b9ad98"
flat = "c6bba6"
lead = standing_seam("a39c8f")
terra = ceramic("b4613f")
blue = ceramic("3f68ab")
gold = brass("e0ae48")
yellow = ceramic("e6bd55")
red = ceramic("a8483a")
pearl = ceramic("e8e6dc")
crown = ceramic("aeb4b8")
dark = glass("38424c")
lamp = warm("4b4a48")
oak = "9a6236"

CX, CY = 5.75, 1.8           # crossing
BASE = -8
SOUTH = -61.8
NAVE, AISLE = 15, 24.05      # half widths of clerestory and aisles
BAYS = (-43, -23.5)
CHAPEL = 27.4


def pane(i):
    return lamp if i % 5 == 1 else dark


def slot(w, s, z, width, h, tint, out, n=5):
    """A round-headed opening up close and one pane at a distance."""
    if w.model.detail:
        w.arch(s, z, width, h, tint, out, n)
    else:
        w.panel(s, z, width, h-width*.2, tint, out)


def side(m, sign, half, y0, y1):
    """East or west wall, with its outer face pointing away from the axis."""
    x = CX+sign*half
    return m.wall((x, y0), (x, y1)) if sign > 0 else m.wall((x, y1), (x, y0))


def block(m, x0, x1, y0, y1, top, cap=flat, base=BASE):
    m.box((x0+x1)/2, (y0+y1)/2, base, x1-x0, y1-y0, top-base, stone, top=cap, bottom=False)


def mirror(sign, a, b):
    return sorted((CX+sign*a, CX+sign*b))


def gable(m, a, b, z0, eave, ridge, half, roof=terra, wall=stone, lip=0):
    """Extrude a pointed section between two axis points at ground level."""
    (ax, ay), (bx, by) = a, b
    size = sqrt((bx-ax)**2+(by-ay)**2)
    u, v = (bx-ax)/size, (by-ay)/size
    def ring(x, y):
        l, r = (x-v*half, y+u*half), (x+v*half, y-u*half)
        return (*l, z0), (*r, z0), (*r, eave), (x, y, ridge), (*l, eave)
    p, q = ring(ax, ay), ring(bx, by)
    m.quad(p[1], q[1], q[2], p[2], wall)
    m.quad(q[0], p[0], p[4], q[4], wall)
    m.quad(p[2], q[2], q[3], p[3], roof)
    m.quad(q[4], p[4], p[3], q[3], roof)
    for (l, r, r1, t, l1) in (p, (q[1], q[0], q[4], q[3], q[2])):
        m.quad(l, r, r1, l1, wall)
        m.tri(l1, r1, t, wall)


def apse(m, x, y, r, z, top, rise, start, tint=terra, n=12, dome=True):
    """Half a drum with a half dome or a low conical roof."""
    k = n if m.detail else max(5, n//2)
    def arc(q):
        return [(x+q*cos(start+pi*i/k), y+q*sin(start+pi*i/k)) for i in range(k+1)]
    lo = arc(r)
    for a, b in zip(lo, lo[1:]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), stone)
    rows = (4 if m.detail else 2) if dome else 1
    for j in range(rows):
        t0, t1 = pi*j/rows/2, pi*(j+1)/rows/2
        r0, r1 = (r*1.03*cos(t0), r*1.03*cos(t1)) if dome else (r*1.03, 0)
        z0, z1 = (top+rise*sin(t0), top+rise*sin(t1)) if dome else (top, top+rise)
        p, q = arc(r0), arc(r1)
        for i in range(k):
            if j == rows-1:
                m.tri((*p[i], z0), (*p[i+1], z0), (x, y, z1), tint)
            else:
                m.quad((*p[i], z0), (*p[i+1], z0), (*q[i+1], z1), (*q[i], z1), tint)
    return [m.wall(a, b) for a, b in zip(lo, lo[1:])]


def cross(m, x, y, z, h):
    m.box(x, y, z, .065*h, .065*h, h, gold)
    m.box(x, y, z+h*.62, .4*h, .065*h, .065*h, gold)


def lunette(m, sign, y, i):
    """A transverse vault ends in an arched clerestory wall with three lights."""
    n = 12 if m.detail else 6
    outer, inner = CX+sign*(NAVE+.12), CX+sign*9.6
    def at(j, x):
        a = pi*j/n
        return x, y+sign*6.35*cos(a), 24.3+5.7*sin(a)
    for j in range(n):
        m.tri((outer, y, 24.3), at(j, outer), at(j+1, outer), stone)
        m.quad(at(j, outer), at(j, inner), at(j+1, inner), at(j+1, outer), lead)
    w = side(m, sign, NAVE, y-6.35, y+6.35)
    for k, (off, width, h) in enumerate(((-2.75, 1.5, 7.2), (0, 2.1, 9.3), (2.75, 1.5, 7.2))):
        if m.detail:
            w.arch(6.35+off, 16.6, width+.55, h+.35, trim, .17, 7)
        w.arch(6.35+off, 16.8, width, h, pane(i+k), .25, 7 if m.detail else 3)


def arm(m, y0, y1, bays, seed):
    """Nave or chancel. Tiled roof, sloping shoulders and scalloped walls."""
    block(m, CX-NAVE, CX+NAVE, y0, y1, 24.8)
    gable(m, (CX, y0), (CX, y1), 24.8, 30.3, 36, 10.7)
    for sign in (-1, 1):
        a, b = CX+sign*10.7, CX+sign*(NAVE+.25)
        q = [(b, y0, 25), (b, y1, 25), (a, y1, 29.5), (a, y0, 29.5)]
        m.quad(*(q if sign > 0 else q[::-1]), terra)
        for x0, y in ((a, y0), (a, y1)):
            t = [(a, y, 24.8), (b, y, 24.8), (a, y, 29.5)]
            m.tri(*(t if (sign > 0) == (y == y0) else t[::-1]), stone)
        for i, y in enumerate(bays):
            lunette(m, sign, y, seed+3*i+(sign > 0))


def aisles(m):
    for sign in (-1, 1):
        x0, x1 = mirror(sign, NAVE-.5, AISLE)
        block(m, x0, x1, -53.8, -13.4, 13.2)
        block(m, *mirror(sign, NAVE-.5, 26.6), -13.45, -9, 15.4)
        block(m, *mirror(sign, NAVE-.5, 26.6), 12.6, 17.3, 15.4)
        block(m, x0, x1, 17.2, 36.7, 13.2)
        w = side(m, sign, AISLE, -53.8, -13.4)
        w.box(w.length/2, 12.8, w.length, .35, .5, trim, .1)
        for i, y in enumerate(BAYS):
            x = CX+sign*(AISLE-4.6)
            if m.detail:
                m.column(x, y, 13.2, 4.3, .5, trim, 16)
            m.dome(x, y, 13.7 if m.detail else 13.2, 4.1, 1.7, lead, 16 if m.detail else 8, 3 if m.detail else 2)
            if m.detail:
                m.column(x, y, 15.3, .55, .5, trim, 8, .2)
            faces = apse(m, CX+sign*AISLE, y, 3.35, BASE, 8.6, 1.9,
                         -pi/2 if sign > 0 else pi/2, n=8, dome=False)
            if m.detail:
                for j, f in enumerate(faces):
                    f.box(f.length/2, 7.95, f.length, .2, .5, trim, .06)
                    f.arch(f.length/2, 4.6, .72, 2.9, pane(i*3+j+(sign > 0)), .06, 5)
        if m.detail:
            for i, t in enumerate((4.6, 15.4, 25.6, 36.2)):
                w.arch(t, 4.9, 1.45, 4.1, trim, .06, 6)
                w.arch(t, 5.1, .95, 3.7, pane(i+(sign > 0)), .13, 6)
            for t in (.9, 20.5, 39.3):
                w.box(t, BASE, 1.3, .7, 20.6, stone, .3)
        x = CX+sign*(AISLE-4.6)
        if m.detail:
            m.column(x, CHAPEL, 13.2, 4.0, .4, trim, 16)
        m.dome(x, CHAPEL, 13.6 if m.detail else 13.2, 3.9, 1.6, lead, 16 if m.detail else 8, 3 if m.detail else 2)


def transept(m, sign):
    end = CX+sign*29.4
    tip = CX+sign*28.8
    a, b = (CX, CY), (tip, CY)
    gable(m, a, b, BASE, 29, 34.8, 10.6)
    # Stone parapet stands just above the tiles.
    gable(m, (tip, CY), (end, CY), BASE, 29.8, 36, 11, stone)
    for k in (-1, 1):
        p, q = (CX+sign*16.8, CY+k*10.6), (tip, CY+k*10.6)
        if (q[0]-p[0])*k > 0:
            p, q = q, p
        w = m.wall(p, q)
        for i in range(5):
            slot(w, 1.7+i*2.15, 26, 1.1, 2.3, dark, .08)
        w.arch(w.length/2, 14.2, 2.9, 6.8, trim, .08, 7 if m.detail else 3)
        w.arch(w.length/2, 14.5, 2.2, 6.2, pane(k+3+sign), .17, 7 if m.detail else 3)
    w = side(m, sign, 29.4, CY-11, CY+11)
    rose(w, 11, 20.6, 4.35)
    if m.detail:
        for i in range(7):
            w.arch(11+(i-3)*.95, 28.7, .52, 2.6-.22*abs(i-3), shade, .07, 4)
        for t in (2.1, 19.9):
            w.arch(t, 20, 1.5, 4.6, trim, .08, 6)
    # Entrance porch, with a deep triple arcade.
    x0, x1 = mirror(sign, 29.3, 36.1)
    block(m, x0, x1, CY-8, CY+8, 11.6)
    w = side(m, sign, 36.1, CY-8, CY+8)
    w.box(8, 11.1, 16.5, .4, .6, trim, .1)
    for i in (-1, 0, 1):
        w.arch(8+i*4.1, .7, 3.75, 8.9, trim, .08, 8 if m.detail else 4)
        w.arch(8+i*4.1, .7, 3.1, 8.3, dark, .17, 8 if m.detail else 4)
        if m.detail:
            w.panel(8+i*4.1, .7, 1.7, 3.9, oak, .25)
    if m.detail:
        for i in range(4):
            m.column(*w.xy(8+(i-1.5)*4.1, .32), .7, .27, 5.7, trim, 7)
    steps(w, 8, .7, 15.4, 3, 1.7, trim, count=5, base=BASE)


def rose(w, s, z, r):
    """An open stone wheel over dark glass, without its figures."""
    n = 24 if w.model.detail else 12
    roundel(w, s, z, r, dark, trim, .16, .62, n)
    if not w.model.detail:
        return
    def pt(a, q, out=.27):
        return w.pt(s+q*cos(a), z+q*sin(a), out)
    for i in range(12):
        a, d = tau*i/12, .075
        m = w.model
        m.quad(pt(a-d*.55, r*.84), pt(a+d*.55, r*.84), pt(a+d*1.6, r*.3), pt(a-d*1.6, r*.3), trim)
        for lo, hi in ((.55, .63), (.22, .32)):
            b = a+tau/12
            m.quad(pt(a, r*lo, .29), pt(a, r*hi, .29), pt(b, r*hi, .29), pt(b, r*lo, .29), trim)


def portal(m):
    """One towering recessed arch under the south gable."""
    w = m.wall((CX-15, SOUTH), (CX+15, SOUTH))
    c, spring, sill, half = 15, 20.4, 1.7, 10.9
    n = 20 if m.detail else 8
    radii = (7.7, 7.15, 6.6, 6.05)
    step = 1.05
    def top(s):
        return 36.6-7.0*abs(s-c)/half
    def arc(r, j):
        a = pi*j/n
        return c+r*cos(a), spring+r*sin(a)
    # Front skin around the opening.
    for k in (-1, 1):
        a, b = sorted((c+k*radii[0], c+k*half))
        m.quad(w.pt(a, BASE), w.pt(b, BASE), w.pt(b, top(b)), w.pt(a, top(a)), stone)
    for j in range(n):
        (r, z0), (l, z1) = arc(radii[0], j), arc(radii[0], j+1)
        m.quad(w.pt(l, z1), w.pt(r, z0), w.pt(r, top(r)), w.pt(l, top(l)), stone)
    # Receding stone orders. Each step has a lit edge and a shaded soffit.
    for i, r in enumerate(radii):
        out, deep = -step*i, -step*(i+1)
        if i:
            for j in range(n):
                p, q = arc(r, j), arc(radii[i-1], j)
                u, v = arc(radii[i-1], j+1), arc(r, j+1)
                m.quad(w.pt(*p, out), w.pt(*q, out), w.pt(*u, out), w.pt(*v, out), trim)
            for k in (-1, 1):
                a, b = sorted((c+k*r, c+k*radii[i-1]))
                m.quad(w.pt(a, sill, out), w.pt(b, sill, out), w.pt(b, spring, out),
                       w.pt(a, spring, out), trim)
        for j in range(n):
            p, q = arc(r, j), arc(r, j+1)
            m.quad(w.pt(*p, out), w.pt(*q, out), w.pt(*q, deep), w.pt(*p, deep), shade)
        l, r1 = c-r, c+r
        m.quad(w.pt(l, sill, out), w.pt(l, sill, deep), w.pt(l, spring, deep), w.pt(l, spring, out), shade)
        m.quad(w.pt(r1, sill, deep), w.pt(r1, sill, out), w.pt(r1, spring, out), w.pt(r1, spring, deep), shade)
    back = -step*len(radii)
    r = radii[-1]
    w.arch(c, sill, 2*r, spring+r-sill, smooth, back, n)
    m.quad(w.pt(c-7.7, sill, back), w.pt(c+7.7, sill, back), w.pt(c+7.7, sill, 0),
           w.pt(c-7.7, sill, 0), trim)
    b = m.wall(w.xy(0, back), w.xy(30, back))
    rose(b, c, 20.5, 4.3)
    # Door screen and small gallery.
    b.box(c, sill, 11.9, .7, 9.4, trim, .35)
    b.box(c, sill, 4.1, 1.1, 10.2, trim, .55)
    for i, (off, width, h, d) in enumerate(((-4.1, 1.8, 4.7, .74), (0, 2.5, 5.3, 1.14), (4.1, 1.8, 4.7, .74))):
        b.panel(c+off, sill, width+.5, h+.3, shade, d)
        b.panel(c+off, sill, width, h, oak, d+.08)
    if m.detail:
        b.arch(c, 7.3, 3, 1.6, shade, 1.18, 8)
    for i in range(8):
        slot(b, c+(i-3.5)*1.3, 11.8, .8, 3.2, lamp if i in (1, 3, 6) else dark, .08)
    # Gable thickness, its coping and stepped shoulders.
    for k in (-1, 1):
        x = CX+k*half
        a, z = (x, SOUTH), top(c+half)
        q = [(x, SOUTH, BASE), (x, SOUTH-back, BASE), (x, SOUTH-back, z), (x, SOUTH, z)]
        m.quad(*(q if k > 0 else q[::-1]), stone)
        q = [(x, SOUTH, z), (x, SOUTH-back, z), (CX, SOUTH-back, 36.6), (CX, SOUTH, 36.6)]
        m.quad(*(q if k > 0 else q[::-1]), trim)
        x0, x1 = mirror(k, half-.2, 15.2)
        block(m, x0, x1, SOUTH+.7, SOUTH-back+.2, 26.3, trim)
        if m.detail:
            m.beam((CX+k*half, SOUTH-.08, z), (CX, SOUTH-.08, 36.6), .24, trim, 4)
            w.panel(c+k*9.25, 3, 1.75, 21.8, trim, .07)
            for j in range(9):
                w.arch(c+k*9.25, 3.4+j*2.32, 1.15, 1.9, shade, .15, 5)
            w.box(c+k*9.25, 24.9, 2.3, .7, .5, terra, .2)
    m.quad((CX-half, SOUTH-back, 24), (CX-half, SOUTH-back, 29.6), (CX, SOUTH-back, 36.6),
           (CX, SOUTH-back, 24), stone)
    m.quad((CX, SOUTH-back, 24), (CX, SOUTH-back, 36.6), (CX+half, SOUTH-back, 29.6),
           (CX+half, SOUTH-back, 24), stone)
    m.box(CX, SOUTH+.6, 36.2, .55, .55, 3, trim)
    m.box(CX, SOUTH+.6, 37.7, 1.7, .5, .5, trim)
    steps(w, c, sill, 30.6, 7.8, 2.1, trim, count=10, base=BASE)
    m.light(*w.xy(c, 1.2), 5.2, 8.5, "ffc171")


def lodges(m):
    """Low tiled links join the portal to the tower and southeast entrance."""
    for sign, outer in ((-1, 25), (1, 24.9)):
        x0, x1 = mirror(sign, 14.8, outer)
        gable(m, (x0, -57.6), (x1, -57.6), BASE, 11.2, 14.1, 3.9)
        w = m.wall((x0, -61.5), (x1, -61.5))
        for i in range(6):
            slot(w, 1.8+i*1.25, 9, .75, 1.6, dark, .08)
        for i in (0, 1):
            w.arch(w.length*.5-1.4+2.8*i, .9, 2.1, 5.7, trim, .07, 7 if m.detail else 3)
            w.arch(w.length*.5-1.4+2.8*i, .9, 1.6, 5.3, dark, .15, 7 if m.detail else 3)
    x = CX+24.9
    gable(m, (x-.05, -57.6), (x+.8, -57.6), BASE, 11.9, 15, 4.2, trim)
    block(m, x+.7, x+2.8, -61, -54.2, 8.4)
    w = m.wall((x+2.8, -61), (x+2.8, -54.2))
    w.arch(3.4, .5, 3, 5.7, trim, .07, 7 if m.detail else 3)
    w.panel(3.4, .5, 2.1, 3.8, oak, .15)


def chancel(m):
    y0, y1 = 17, 54.3
    arm(m, y0, y1, (CHAPEL,), 2)
    # North gable and the smaller projecting sanctuary bay.
    gable(m, (CX, y1-.3), (CX, y1+.5), 24, 31, 36.7, 11, trim)
    block(m, CX-15, CX+15, y1-.1, 59.6, 11.5)
    gable(m, (CX, y1), (CX, 60.8), BASE, 23.8, 28, 8.4)
    gable(m, (CX, 60.8), (CX, 61.5), BASE, 24.5, 28.8, 8.6, trim)
    apses = ((CX, 61.4, 0), (CX-NAVE, 46.2, pi/2), (CX+NAVE, 46.2, -pi/2))
    for i, (x, y, a) in enumerate(apses):
        for w in apse(m, x, y, 8.6, BASE, 7.6, .6, a, flat, 16, False):
            if m.detail:
                w.box(w.length/2, 7.15, w.length, .3, .5, trim, .08)
        faces = apse(m, x, y, 6.8, 7, 16.6, 5.4, a, terra, 16)
        for j, w in enumerate(faces):
            if m.detail:
                w.box(w.length/2, 16.1, w.length+.05, .3, .5, trim, .05)
            if j % 2 or not m.detail:
                slot(w, w.length/2, 10.2, .95, 4.6, pane(i+(j if m.detail else 2*j+1)), .07)
    for sign in (-1, 1):
        # Octagonal chapels stand clear of the main walls.
        x = CX+sign*34.3
        block(m, *mirror(sign, AISLE-.3, 27.2), 23, 31.8, 9.8)
        ring = circle(x, CHAPEL, 8.8, 8, pi/8)
        m.prism(ring, BASE, 10.9, stone, flat)
        m.column(x, CHAPEL, 10.9, 7.1, .55, trim, 24 if m.detail else 10)
        m.column(x, CHAPEL, 11.45, 6.7, 1.9, lead, 24 if m.detail else 10, 4.4, cap=False)
        m.column(x, CHAPEL, 13.35, 4.4, 1.1, lead, 24 if m.detail else 10, 1.2)
        if m.detail:
            for w in m.walls(ring):
                w.box(w.length/2, 10.5, w.length+.15, .3, .45, trim, .08)
            for i in (1, 2, 5, 6):
                w = m.walls(ring)[i]
                roundel(w, w.length/2, 6.4, 1.5, pane(i+2), trim, .08, .3, 12)
            if sign < 0:
                for i in range(12):
                    a = tau*i/12
                    m.beam((x+1.4*cos(a), CHAPEL+1.4*sin(a), 14.1),
                           (x+1.1*cos(a), CHAPEL+1.1*sin(a), 16), .08, shade, 3)
        apse(m, x+sign*8.1, CHAPEL, 3.5, BASE, 7.6, 2, pi/2 if sign < 0 else -pi/2, n=8, dome=False)


def great_dome(m):
    half = 16.8
    block(m, CX-half, CX+half, CY-half, CY+half, 30.6)
    for u in (-1, 1):
        for v in (-1, 1):
            x, y = CX+u*14, CY+v*14
            m.box(x, y, 0, 6.4, 6.4, 33, stone, top=flat, bottom=False)
            m.dome(x, y, 33, 2.75, 2, trim, 12 if m.detail else 6, 3 if m.detail else 2)
            for w in m.walls(rectangle(x, y, 6.4, 6.4)):
                if m.detail:
                    w.box(3.2, 32.55, 6.8, .3, .45, trim, .06)
                    for k in (-.6, .6):
                        w.arch(3.2+k, 29.2, .8, 2.3, dark, .06, 5)
    # Drum diameter: 108 feet. Twelve piers frame groups of four openings.
    n = 48 if m.detail else 24
    m.column(CX, CY, 30.6, 16.46, 12.6, smooth, n, cap=False)
    if m.detail:
        m.column(CX, CY, 35.7, 16.75, .55, trim, n)
    m.column(CX, CY, 42.6, 16.85, .7, trim, n, cap=flat)
    m.column(CX, CY, 43.3, 15.9, 1.5, smooth, n, 15.5, cap=flat)
    m.column(CX, CY, 44.8, 14.95, 1.5, trim, n, 14.5, cap=flat)
    drum = m.walls(circle(CX, CY, 16.46, 12))
    for i in range(12):
        a = tau*(i+.5)/12
        m.box(CX+16.5*cos(a), CY+16.5*sin(a), 36.2, .9, 1.9, 6.5, trim, a, False, False)
        for j in range(4):
            t = a+tau/12*(j+1)/5
            p = [CX+16.53*cos(t+d)*1.004 for d in (-.036, .036)]
            q = [CY+16.53*sin(t+d)*1.004 for d in (-.036, .036)]
            w = m.wall((p[0], q[0]), (p[1], q[1]))
            w.arch(w.length/2, 36.7, 1.15, 5, pane(i*3+j) if (i+j) % 3 == 0 else dark, .03,
                   5 if m.detail else 2)
    # Mosaic of original geometric tiles. Each cell belongs to one surface.
    cols = 48
    # Kinds: 0 blue, 1 border, 2 leaves, 3/4 lozenge halves, 5/6 zigzags, 7 crown.
    if m.detail:
        rows = [0, .035, .105, .20, .31, .42, .53, .64, .74, .84, 1]
        kinds = [0, 1, 2, 3, 4, 2, 2, 5, 6, 7]
    else:
        rows = [0, .105, .20, .31, .42, .64, .84, 1]
        kinds = [1, 2, 3, 4, 2, 5, 7]
    def at(i, k):
        a, t = tau*i/cols, rows[k]*pi/2*.93
        return CX+14.35*cos(t)*cos(a), CY+14.35*cos(t)*sin(a), 46.3+12.6*sin(t)
    for k in range(len(rows)-1):
        kind = kinds[k]
        for i in range(0, cols, 2 if kind == 7 and not m.detail else 1):
            j = i+2 if kind == 7 and not m.detail else i+1
            a, b, c, d = at(i, k), at(j, k), at(j, k+1), at(i, k+1)
            q = i % 4
            slash, low, high = q in (0, 2), blue, blue
            if kind == 1:
                low, high = yellow, red
            elif 2 <= kind <= 4 and q in (0, 3):
                # Tapered leaves climb the twelve ribs in pairs.
                if q == 0:
                    e = tuple((u+v)/2 for u, v in zip(a, d))
                    m.tri(a, b, c, blue)
                    m.tri(a, c, e, yellow)
                    m.tri(e, c, d, blue)
                else:
                    e = tuple((u+v)/2 for u, v in zip(b, c))
                    m.tri(a, b, d, blue)
                    m.tri(b, e, d, yellow)
                    m.tri(e, c, d, blue)
                continue
            elif kind in (3, 4):
                # Plain pale lozenges replace the figurative emblems.
                slash = q == (2 if kind == 3 else 1)
                low, high = (blue, pearl) if kind == 3 else (pearl, blue)
            elif kind == 5:
                low, high = yellow, blue
            elif kind == 6:
                low, high = yellow, crown
            elif kind == 7:
                low = high = crown
            if low == high:
                m.quad(a, b, c, d, low)
                continue
            if slash:   # diagonal a-c
                m.tri(a, b, c, low)
                m.tri(a, c, d, high)
            else:       # diagonal b-d
                m.tri(a, b, d, low)
                m.tri(b, c, d, high)
    m.column(CX, CY, 58.2, 2.7, .8, trim, 16 if m.detail else 8)
    m.column(CX, CY, 59, 2.05, 4.9, trim, 16 if m.detail else 8)
    for w in m.walls(circle(CX, CY, 2.05, 8)) if m.detail else ():
        slot(w, w.length/2, 59.8, .85, 3.3, dark, .1)
    m.column(CX, CY, 63.7, 2.35, .4, trim, 16 if m.detail else 8)
    m.dome(CX, CY, 64.1, 2.05, 1.9, gold, 14 if m.detail else 7, 4 if m.detail else 2)
    m.column(CX, CY, 65.9, .4, 1.6, gold, 7, .2)
    cross(m, CX, CY, 67.2, 5)


def knights(m):
    x, y = -22.7, -57.5
    m.box(x, y, BASE, 9.7, 9.9, 18.6, stone, top=trim, bottom=False)
    plan = rectangle(x, y, 8.7, 8.7)
    m.prism(plan, 10.6, 66.6, stone, trim)
    for i, w in enumerate(m.walls(plan)):
        c = w.length/2
        for z, h, d in ((20.3, .35, .1), (40.4, .5, .14), (50.6, .7, .2), (57.8, 1.5, .12), (65.2, 1.4, .22)):
            if m.detail:
                w.box(c, z, w.length+2*d, .4, h, bright, d-.1)
            else:
                w.panel(c, z, w.length, h, bright, d)
        for z in (12.5, 22.2, 33) if m.detail else ():
            w.panel(c, z, .55, 2.7, dark, .07)
        w.arch(c, 41.5, 2.6, 5.8, trim, .07, 7 if m.detail else 3)
        for k in (-.6, .6):
            slot(w, c+k, 41.8, .9, 4.7, dark, .15)
        # Open bell stages have five narrow arches on every face.
        for z in (51.6, 59.6):
            for j in range(5):
                w.arch(c+(j-2)*1.36, z, .98, 5.5, dark, .07, 6 if m.detail else 2)
                if m.detail and j:
                    m.column(*w.xy(c+(j-2.5)*1.36, .13), z, .16, 4.7, trim, 5)
    for u, v in plan:
        m.column(u+.35*(1 if u < x else -1), v+.35*(1 if v < y else -1), 66.6, .5, 1.6, trim, 4, 0, phase=pi/4)
    plan = rectangle(x, y, 6, 6)
    m.prism(plan, 66.6, 79.8, stone, trim)
    for w in m.walls(plan):
        for j in range(3):
            w.panel(3+(j-1)*1.05, 68, .55, 2.7, dark, .07)
        if m.detail:
            w.box(3, 71.4, 6.2, .3, .35, trim, .03)
        for j in range(5):
            slot(w, 3+(j-2)*.94, 72.1, .66, 5.2, dark, .07)
        w.box(3, 78.4, 6.5, .4, 1.4, bright, .1)
    m.box(x, y, 79.8, 4, 4, 3.3, stone, top=trim)
    for w in m.walls(rectangle(x, y, 4, 4)):
        w.panel(2, 80.5, .55, 1.7, dark, .07)
    # Square pyramid: gold course, blue tiles and gilded tip.
    r = sqrt(2)
    m.column(x, y, 83.1, 1.75*r, .8, yellow, 4, 1.66*r, phase=pi/4)
    m.column(x, y, 83.9, 1.66*r, 7.1, blue, 4, .82*r, phase=pi/4)
    m.column(x, y, 91, .84*r, 3.9, gold, 4, .16*r, phase=pi/4)
    m.dome(x, y, 94.7, .4, .5, gold, 7, 2)
    cross(m, x, y, 94.9, 5.4)


def build(m):
    arm(m, SOUTH+4.4, -14, BAYS, 0)  # clear of the recessed portal wall
    aisles(m)
    for sign in (-1, 1):
        transept(m, sign)
    chancel(m)
    great_dome(m)
    portal(m)
    lodges(m)
    knights(m)
