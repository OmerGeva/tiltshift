"""The Corcoran's Flagg building, its 1928 Platt wing and the glass office behind.

The three share one survey outline, so the object that replaces it has to
stand up all of them. Heights are above the ground beside the map point. 17th
Street falls about 1.5 m toward E Street.
"""
from math import sin, cos, radians
from art import ashlar, warm, glass, metal, curtain, standing_seam
from architecture import steps

PLACE = dict(
    name='Corcoran Gallery of Art',
    at=[-77.04019045, 38.89589541],
    angle=0,
    group='museum',
    order=72,
    detail=62,
    replace=[[5.74, -4.29, 4, 4]],
    view=[17, -1, 9, 18.0, 54, -52],
)

marble = ashlar("f6f1e6")
trim = "f8f3e8"
shade = "cdc5b5"
granite = ashlar("c9aa98")
dark = glass("39434a")
room = warm("55524a")
bronze = metal("37413f")
copper = standing_seam("83b5a4")
pale = standing_seam("a5cabb")
slate = standing_seam("57514e")
platt = standing_seam("93a9a8")
deck = "a39b8e"
unit = "c3c0b5"
yellow = "cdc2a4"

GRANITE, BELT, EAVE, ATTIC = 2.4, 8.5, 15.0, 18.6
C, R = (34.1, 28.8), 11.45          # the Hemicycle, fitted to the survey arc


def polar(deg, r, c=C):
    return (c[0]+r*cos(radians(deg)), c[1]+r*sin(radians(deg)))


def opening(w, s, z, width, h, lit=False, head=.34, out=.1):
    """A square-headed window, with its frame and projecting lintel up close."""
    m = w.model
    if m.detail:
        w.panel(s, z-.12, width+.5, h+.42, trim, out-.04)
        w.box(s, z+h+.3, width+1.0, .5, head, trim, .2)
    w.panel(s, z, width, h, room if lit else dark, out)
    if m.detail:
        for k in (-1, 1):
            w.panel(s+k*width/6, z, .07, h, bronze, out+.03)
        for k in (1, 2, 3):
            w.panel(s, z+h*k/4, width, .07, bronze, out+.035)


def bands(w, top, lower=True):
    """String courses that carry round every street front."""
    c, n = w.length/2, w.length+.24
    if not w.model.detail:
        if lower:
            w.panel(c, GRANITE-.12, w.length, .3, trim, .12)
        w.panel(c, BELT-.15, w.length, .42, trim, .15)
        w.box(c, top-.62, n+.3, 1.1, .62, trim, .25)
        return
    if lower:
        w.box(c, GRANITE-.12, n, .5, .3, trim, .06)
        if w.model.detail:
            w.panel(c, 3.86, w.length, .2, trim, .06)
    w.box(c, BELT-.15, n, .56, .42, trim, .1)
    w.box(c, top-.62, n+.3, 1.1, .62, trim, .25)


def crest(m, w, z):
    """The carved marble cheneau, reduced to a course with upright leaves."""
    w.box(w.length/2, z, w.length+.3, .34, .42 if m.detail else .72, trim, .5)
    if m.detail:
        n = max(1, round(w.length/1.05))
        for i in range(n):
            s = w.length*(i+.5)/n
            a, b, c = w.pt(s-.33, z+.42, .6), w.pt(s+.33, z+.42, .6), w.pt(s, z+1.02, .6)
            d = w.pt(s, z+.42, .36)
            m.tri(a, b, c, trim)
            m.tri(b, d, c, trim)
            m.tri(d, a, c, trim)


def ridge(m, x0, x1, y0, y1, z, rise, tint, a=None, b=None):
    """A roof along the longer side. a and b inset the ridge at its ends."""
    if x1-x0 >= y1-y0:
        half = (y1-y0)/2
        p = (x0+(half if a is None else a), y0+half, z+rise)
        q = (x1-(half if b is None else b), y0+half, z+rise)
        ring = [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]
    else:
        half = (x1-x0)/2
        p = (x0+half, y0+(half if a is None else a), z+rise)
        q = (x0+half, y1-(half if b is None else b), z+rise)
        ring = [(x1, y0, z), (x1, y1, z), (x0, y1, z), (x0, y0, z)]
    m.quad(ring[0], ring[1], q, p, tint)
    m.tri(ring[1], ring[2], q, tint)
    m.quad(ring[2], ring[3], p, q, tint)
    m.tri(ring[3], ring[0], p, tint)
    return p, q


def office(m):
    """1700 New York Avenue: eight floors, the top ones reaching over the gallery."""
    street = [(5.1, 30.5), (-3, 27.4), (-14.27, 23.77), (-46.4, 12), (-46.5, 2.2), (-42, -8.6)]
    skin, rim = curtain("7899a8"), metal("b9c6c9")
    lower = street+[(-33.5, -8.6), (-33.5, -4.5), (5.1, 9.7)]
    sixth = [(4.6, 29.9), (-3, 27), (-14.1, 23.3), (-45.8, 11.7), (-45.9, 2.3), (-41.7, -8.1),
             (-32, -8.1), (4.6, 5.8)]
    upper = street+[(-18.5, -9.5), (10.3, 1.3), (10.8, 12.3)]
    m.prism(lower, -3.2, 20.2, skin, cap=deck)
    m.prism(sixth, 20.2, 23.7, curtain("4f6873"), cap=False)
    m.prism(upper, 23.7, 30.5, skin, cap="8c8a77", bottom=True)
    for w in m.walls(upper):
        w.box(w.length/2, 30.3, w.length+.1, .36, .95, rim, 0)
    m.prism([(-36.2, -.9), (-19.2, -1.2), (-1.8, 2.3), (4.7, 7.6), (0, 20.4), (-27.4, 14.6),
             (-36.7, 9.9)], 30.5, 33, "bfc1ba", cap="858a72")
    if m.detail:
        for ring, levels in ((lower, (5.3, 9, 12.7, 16.4, 20)), (upper, (23.7, 27.1))):
            for w in m.walls(ring):
                for z in levels:
                    w.panel(w.length/2, z, w.length, .24, rim, .06)
        for x, y in ((-32, 6.8), (-32, 2.4), (-28.2, 2.4)):
            m.column(x, y, 33, 1.7, .9, unit, 12, cap="4c5355")


def hemicycle(m):
    """Curved corner, New York Avenue school front and their dark metal roof."""
    n = 22 if m.detail else 9
    outer = [(45.55, 22.8)]+[polar(110*i/n, R) for i in range(n+1)]+[(5.39, 30.66)]
    inner = [(45.55-5.1, 22.8)]+[polar(110*i/n, R-5.1) for i in range(n+1)]+[(7.15, 25.87)]
    m.prism(outer+[(5.39, 22.8)], -3.2, GRANITE, granite, cap=False)
    m.prism(outer+[(5.39, 22.8)], GRANITE, EAVE, marble, cap=False)
    walls = [m.wall(a, b) for a, b in zip(outer, outer[1:])]
    for w in walls:
        bands(w, EAVE)
        crest(m, w, EAVE)
    top = 19.0
    for i in range(len(outer)-1):
        tint = copper if i == 0 else slate
        m.quad((*outer[i], EAVE+.25), (*outer[i+1], EAVE+.25),
               (*inner[i+1], top), (*inner[i], top), tint)
    m.cap(inner+[(7.15, 22.8)], top-.02, deck)
    m.quad((45.55, 22.8, EAVE), (40.45, 22.8, top), (7.15, 22.8, top), (5.39, 22.8, EAVE), shade)
    m.quad((7.15, 22.8, top), (7.15, 25.87, top), (5.39, 30.66, EAVE), (5.39, 22.8, EAVE), shade)
    if m.detail:                    # pierced metal cresting along the roof edge
        for a, b in zip(inner, inner[1:]):
            w = m.wall(a, b)
            k = max(1, round(w.length/.8))
            w.panel(w.length/2, top+.42, w.length, .09, bronze, 0)
            for j in range(k):
                w.box(w.length*(j+.5)/k, top, .1, .1, .78, bronze)
    # Half-round skylight above the gallery, straight on its south side.
    c, fan = (34.1, 28.1), 18 if m.detail else 9
    for i in range(fan):
        a, b = 180*i/fan, 180*(i+1)/fan
        m.quad((*polar(a, 5.6, c), top+.3), (*polar(b, 5.6, c), top+.3),
               (*polar(b, 1.1, c), top+1.7), (*polar(a, 1.1, c), top+1.7), copper if i % 2 else pale)
        m.quad((*polar(a, 5.6, c), top), (*polar(b, 5.6, c), top),
               (*polar(b, 5.6, c), top+.3), (*polar(a, 5.6, c), top+.3), trim)
    m.quad((28.5, 28.1, top), (39.7, 28.1, top), (35.2, 28.1, top+1.7), (33, 28.1, top+1.7), copper)
    m.cap([polar(180*i/6, 1.1, c) for i in range(7)], top+1.7, bronze)
    # Windows. The upper three on the curve are blind, under small pediments.
    side = walls[0]
    opening(side, 3, 4.1, 1.7, 2.9)
    opening(side, 3, 9.9, 1.5, 2.6)
    for i, a in enumerate((20, 55, 90)):
        p, t = polar(a, R+.03), radians(a)
        w = m.wall((p[0]+2*sin(t), p[1]-2*cos(t)), (p[0]-2*sin(t), p[1]+2*cos(t)))
        opening(w, 2, 4.1, 1.8, 2.9, i == 1, out=.16)
        w.panel(2, 9.9, 1.3, 2.4, shade, .16)
        if m.detail:
            w.box(2, 12.35, 2.2, .5, .22, trim, .2)
            m.tri(w.pt(.9, 12.57, .45), w.pt(3.1, 12.57, .45), w.pt(2, 13.35, .45), trim)
            for k in (-1.35, 1.35):
                w.panel(2+k, 9.5, .4, 4.4, trim, .12)
    ny = walls[-1]
    for k in range(5):
        s = 5.2+4.2*k
        ny.arch(s, 9.55, 2.5, 4.35, trim, .08, 8 if m.detail else 4)
        ny.arch(s, 9.75, 1.9, 3.85, room if k in (1, 4) else dark, .13, 8 if m.detail else 4)
        if m.detail:
            ny.box(s, 9.3, 2.5, .3, .85, trim, .22)
            ny.panel(s, 10, .09, 3.3, bronze, .17)
            ny.panel(s+2.1, 9.1, .42, 5.1, trim, .1)
        if k != 1:
            opening(ny, s, 4.1, 1.7, 2.9, k == 3)
    ny.panel(9.4, 2.7, 2.6, 5, trim, .12)
    ny.panel(9.4, 2.7, 1.7, 3.9, bronze, .18)
    steps(ny, 9.4, 2.6, 4.4, 2.9, 1.7, granite, count=9, base=-1.4, rails=.4)
    if m.detail:
        ny.box(9.4, 7.1, 3.2, .7, .25, trim, .3)
        m.tri(ny.pt(7.8, 7.35, .65), ny.pt(11, 7.35, .65), ny.pt(9.4, 8.3, .65), trim)
    # Long rooflight in the slope above the school.
    a, b = outer[-2], outer[-1]
    p, q = inner[-2], inner[-1]
    rows = []
    for t in (.38, .86):
        z = EAVE+.25+(top-EAVE-.25)*t+.3
        for u in (.3, .74):
            e = [a[i]+(b[i]-a[i])*u for i in (0, 1)]
            f = [p[i]+(q[i]-p[i])*u for i in (0, 1)]
            rows.append((e[0]+(f[0]-e[0])*t, e[1]+(f[1]-e[1])*t, z))
    m.quad(rows[0], rows[1], rows[3], rows[2], copper)
    if m.detail:
        m.rail([rows[0], rows[1], rows[3], rows[2]], .12, bronze, 4, True)


def wings(m):
    """E Street front, the lower galleries and the roofs around the atria."""
    m.prism([(11, -40.15), (45.4, -40.19), (45.4, 22.8), (5.39, 22.8), (5.39, -13), (11, -13)],
            -3.2, EAVE, marble, cap=deck)
    m.prism([(-39.8, -40.1), (11, -40.15), (11, -25.5), (-27, -25.5), (-27, -8.65), (-33.5, -8.65),
             (-33.5, -26), (-39.8, -26)], -3.2, EAVE, yellow, cap=deck)
    m.prism([(-27, -25.5), (11, -25.5), (11, -13), (5.39, -13), (5.39, 9.7), (-27, -2.5)],
            -3.2, 12, yellow, cap="a9a59b")
    # One continuous twenty-bay front, 280 feet long.
    south = m.wall((-39.8, -40.2), (45.4, -40.25))
    south.panel(south.length/2, -3.2, south.length, 3.2+GRANITE, granite, .02)
    south.panel(south.length/2, GRANITE, south.length, EAVE-GRANITE, marble, .02)
    bands(south, EAVE)
    crest(m, south, EAVE)
    step = south.length/20
    for j in range(20):
        s = step*(j+.5)
        opening(south, s, 4.1, 1.7, 2.9, j in (3, 4, 11, 17))
        if m.detail:
            south.panel(s, .3, 1.6, 1.4, dark, .08)
            south.panel(s-step/2+.35, BELT+.3, .5, 5.5, trim, .08)
    end = m.wall((45.43, -40.19), (45.43, -32.9))
    end.panel(end.length/2, -3.2, end.length, 3.2+GRANITE, granite, .02)
    bands(end, EAVE)
    crest(m, end, EAVE)
    opening(end, 3.6, 4.1, 1.7, 2.9)
    opening(end, 3.6, 9.9, 1.5, 2.6)
    # Roofs. South range, then the two atria and the galleries west of them.
    z = EAVE+.1
    ridge(m, 11, 45.2, -40, -32.6, z, 3.1, pale, a=0)
    ridge(m, -39.6, 11, -40, -25.6, z, 4.3, platt, b=0)
    m.quad((-27, -25.6, z), (-27, -8.7, z), (-33.4, -8.7, z+2.2), (-33.4, -25.6, z+2.2), platt)
    m.quad((-33.4, -25.6, z), (-33.4, -25.6, z+2.2), (-33.4, -8.7, z+2.2), (-33.4, -8.7, z), shade)
    m.tri((-33.4, -8.7, z), (-33.4, -8.7, z+2.2), (-27, -8.7, z), shade)
    m.box(28.1, -4.9, EAVE, 10.8, 48.4, 1.2, trim, top=False, bottom=False)
    ridge(m, 22.7, 33.5, -29.1, 19.3, EAVE+1.2, 2.5, pale, a=.01, b=.01)
    ridge(m, 11.3, 20.6, 2.6, 21.6, z, 2.7, pale, a=.01, b=.01)
    ridge(m, 11.3, 20.6, -35.9, -13, z, 2.7, pale, a=.01, b=.01)
    m.box(12.4, -5.2, EAVE, 15.6, 15.2, .5, slate)          # over the grand stair
    m.box(12.4, -5.2, EAVE+.5, 6.5, 8, 1, trim, top=False)
    ridge(m, 9.1, 15.7, -9.3, -1.1, EAVE+1.5, 2, copper)
    for x, y in ((21.7, 11.7), (21.7, -22), (34.5, -7), (34.5, -24.5)):
        m.box(x, y, EAVE, 1.75, 7.2, 2.3, unit)
    m.box(-7, -19.2, 12, 5, 9, 1.8, unit)
    m.box(4.4, -19, 12, 7, 9.5, 2.3, "8f9290")
    ridge(m, -5.2, 2.2, -9.2, -2.4, 12.05, 2.1, copper)
    if m.detail:
        for y in (-22.1, -19.2, -16.3):
            m.column(-7, y, 13.8, 1.2, .5, "9fa19d", 12, cap="444b4d")


def finial(m, x, y, z, turn):
    """An upright winged ornament in plain facets, on a stepped copper base."""
    m.box(x, y, z-.5, 1.5, 1.5, .8, copper)
    m.box(x, y, z+.3, .8, .8, .4, copper)
    if m.detail:
        m.column(x, y, z+.7, .34, 1.5, copper, 6, .16)
        for k in (-1, 1):
            a, b, c = (x+.32*k, y, z+1), (x+.85*k, y-.5*turn, z+2.3), (x+.1*k, y-.1*turn, z+1.9)
            m.tri(a, b, c, copper)
            m.tri(a, c, b, copper)


def lion(m, w, s):
    """Bronze recumbent lion on its marble pedestal, facing the steps."""
    k = 1 if s < w.length/2 else -1
    w.box(s, -2, 3.3, 1.9, 3.45, marble, 2.6)
    w.box(s, 1.45, 3.6, 2.2, .22, trim, 2.6)
    x, y = w.xy(s-.15*k, 2.6)
    m.ellipsoid(x, y, 2.18, .55, 1.35, .52, bronze, *((8, 5) if m.detail else (5, 3)))
    x, y = w.xy(s+.95*k, 2.6)
    m.ellipsoid(x, y, 2.6, .55, .52, .62, bronze, *((8, 5) if m.detail else (5, 3)))
    if m.detail:
        w.box(s+1.2*k, 1.67, 1.1, .8, .28, bronze, 2.6)


def gallery(m):
    """The tall 17th Street block with the grille attic and hipped roof."""
    plan = [(35.6, -32.9), (46.5, -32.9), (46.5, 22.8), (35.6, 22.8)]
    m.prism(plan, -3.2, GRANITE, granite, cap=False)
    m.prism(plan, GRANITE, ATTIC, marble, cap=deck)
    walls = m.walls(plan)
    for i in (0, 1, 2):
        w = walls[i]
        bands(w, ATTIC, i == 1)
        w.box(w.length/2, 15.95, w.length+.2, .72, .3, trim, .2)
        w.box(w.length/2, 13.95, w.length+.2, .6, .3, trim, .14)
        crest(m, w, ATTIC)
    crest(m, walls[3], ATTIC)
    w = walls[1]
    u, n = w.length/2, 25
    for s in (1.5, w.length-1.5):                       # end pilasters
        w.box(s, BELT+.27, 2.2, .5, ATTIC-BELT-.9, trim, .1)
        if m.detail:
            w.panel(s, 11.7, 1.1, 2, shade, .38)
    span = w.length-5.6
    w.panel(u, 14.25, span, 1.7, "9c907c", .06)
    for j in range(n+1):
        if m.detail:
            w.box(2.8+span*j/n, 14.25, .62, .46, 1.7, trim, .18)
        else:
            w.panel(2.8+span*j/n, 14.25, .62, 1.7, trim, .16)
        if m.detail and j < n:
            s = 2.8+span*(j+.5)/n
            for row in (0, 1):
                for k in (-.43, 0, .43):
                    w.panel(s+k, 14.5+.66*row, .26, .44, "50493f", .09)
    if m.detail:
        w.panel(u, 13.1, span, .16, trim, .08)
        for j in range(50):                             # carved roundels below
            w.panel(2.8+span*(j+.5)/50, 13.4, .5, .4, shade, .07)
    for sign in (-1, 1):                                # five windows either side
        for j in range(5):
            s = u+sign*(5.6+4.35*j)
            opening(w, s, 4.1, 1.75, 2.9, (sign, j) in ((-1, 1), (1, 3)))
            w.panel(s, .5, 1.7, 1.4, dark, .06)
    # Single tall bronze door, its marble surround and crest.
    w.box(u, .6, 4.7, .6, 8.2, trim, .2)
    w.panel(u, 1.2, 2.7, 6.1, bronze, .53)
    w.box(u, 8.6, 5.4, 1, .5, trim, .35)
    rise = (.75, .5, .62, .95, 1.75, 2.3, 1.75, .95, .62, .5, .75)      # palmette crest
    for i in range(10):
        e, f = u-2.4+.48*i, u-1.92+.48*i
        m.quad(w.pt(e, 9.1, .6), w.pt(f, 9.1, .6), w.pt(f, 9.1+rise[i+1], .6),
               w.pt(e, 9.1+rise[i], .6), "ddd5c5")
        m.quad(w.pt(e, 9.1+rise[i], .6), w.pt(f, 9.1+rise[i+1], .6), w.pt(f, 9.1+rise[i+1], 0),
               w.pt(e, 9.1+rise[i], 0), trim)
    if m.detail:
        w.panel(u, 5.7, 2.7, .16, trim, .57)
        w.panel(u, 1.2, .08, 4.5, shade, .57)
        for k in (-.62, .62):
            for z in (1.7, 3.8):
                w.panel(u+k, z, .8, 1.5, "4b5754", .56)
    steps(w, u, 1.2, 9.2, 3.7, 1.8, granite, count=10, base=-2, out=.3)
    for sign in (-1, 1):
        s = u+sign*3.75
        w.box(s, 1.1, 1.35, 1.35, 2.7, trim, 1)
        w.box(s, 3.8, 1.7, 1.7, .35, trim, 1)
        w.box(s, 4.15, .95, .95, .7, trim, 1)
        lion(m, w, u+sign*6.4)
    m.light(*w.xy(u, 3), 4.4, 8, "ffc987")
    p, q = ridge(m, 35.8, 46.3, -32.7, 22.6, ATTIC+.15, 4.2, copper)
    for (x, y, z), turn in ((p, 1), (q, -1)):
        finial(m, x, y, z, turn)
    if m.detail:
        run = m.wall(p[:2], q[:2])
        k = round(run.length/1.1)
        for j in range(1, k):
            run.box(run.length*j/k, p[2]-.1, .3, .16, .5, copper)


def build(m):
    office(m)
    wings(m)
    hemicycle(m)
    gallery(m)
