"""Brick temple chapel with a deep Tuscan portico and tall opalescent windows.

Local +X runs along the ridge towards the portico. Z=0 is the surveyed lawn.
"""
from math import cos, sin, pi
from art import ashlar, brick, glass, lit, metal, pavers, rectangle, warm, washed
from details import archway

PLACE = dict(
    name="Sisters Chapel",
    at=[-84.4100170, 33.7445427],
    angle=27.78,
    group="landmark",
    order=20,
    detail=60,
    replace=[],
    view=[2, 0, 7, 19.15, 62, -80],
)

# Surveyed roof: outer edges, eave and ridge above the lawn.
HALF_LENGTH, HALF_WIDTH, EAVE, RIDGE = 23.6, 12.6, 11.82, 17.19
FLOOR = .62                     # portico paving
BACK, FRONT, SIDE = -22.45, 17.6, 11.5
TOP = 9.35                      # underside of the entablature
SPRING = 6.55

red = brick("9c5546")
arch_red = brick("87463b")
niche = brick("91503f")
white = washed("f3efe4")
shade = washed("dcd8cc")
stone = ashlar("d9d2c0")
pale = washed("e9e4d6")
roofing = "71837f"
iron = metal("30363a")
opal = glass("c9c1a4")
glow = warm("cdbb8c")
door = glass("4b3329")
dark = glass("394b4d")


def slope(y):
    """Roof surface height at a distance from the ridge."""
    return RIDGE-(RIDGE-EAVE)*abs(y)/HALF_WIDTH


def bay(m, w, a, b, z, s, r, sill, back, depth=.32):
    """One brick bay around a real arched recess, with its back pane."""
    n = 12 if m.detail else 4
    pts = [(s+r*cos(pi*i/n), SPRING+r*sin(pi*i/n)) for i in range(n+1)]
    w.panel((a+s-r)/2, z, s-r-a, TOP-z, red, 0)
    w.panel((s+r+b)/2, z, b-s-r, TOP-z, red, 0)
    w.panel(s, z, 2*r, sill-z, red, 0)
    for (u, h), (u2, h2) in zip(pts, pts[1:]):
        m.quad(w.pt(u2, h2), w.pt(u, h), w.pt(u, TOP), w.pt(u2, TOP), red)
        m.quad(w.pt(u, h), w.pt(u2, h2), w.pt(u2, h2, -depth), w.pt(u, h, -depth), arch_red)
    for u, turn in ((s-r, 1), (s+r, -1)):
        q = [w.pt(u, sill), w.pt(u, sill, -depth), w.pt(u, SPRING, -depth), w.pt(u, SPRING)]
        m.quad(*q[::turn], arch_red)
    m.quad(w.pt(s-r, sill), w.pt(s+r, sill), w.pt(s+r, sill, -depth), w.pt(s-r, sill, -depth), stone)
    w.arch(s, sill, 2*r, SPRING+r-sill, back, -depth, n)


def tracery(m, w, s, r, sill, out):
    """White muntins: a spring rail, a lower transom, uprights and a fan."""
    w.panel(s, SPRING-.1, 2*r, .2, white, out)
    w.panel(s, sill+1.95, 2*r, .17, white, out)
    if not m.detail:
        return
    for sign in (-1, 1):
        w.panel(s+sign*(r-.06), sill, .12, SPRING-sill, white, out)
        w.panel(s+sign*r*.34, sill, .06, SPRING-sill, white, out+.01)
    for j in range(1, 8):
        if j != 3:
            w.panel(s, sill+j*(SPRING-sill)/8, 2*r, .045, white, out+.01)
    fan(m, w, s, SPRING, r, out)


def fan(m, w, s, z, r, out):
    def arc(rad, thick, n=12):
        for i in range(n):
            t, q = pi*i/n, pi*(i+1)/n
            m.quad(w.pt(s+rad*cos(t), z+rad*sin(t), out), w.pt(s+(rad+thick)*cos(t), z+(rad+thick)*sin(t), out),
                   w.pt(s+(rad+thick)*cos(q), z+(rad+thick)*sin(q), out), w.pt(s+rad*cos(q), z+rad*sin(q), out), white)
    arc(r*.55, .07)
    arc(r-.1, .1)
    for i in range(1, 6):
        t = pi*i/6
        dx, dz = .03*sin(t), .03*cos(t)
        a, b = r*.12, r*.95
        m.quad(w.pt(s+a*cos(t)+dx, z+a*sin(t)-dz, out+.01), w.pt(s+b*cos(t)+dx, z+b*sin(t)-dz, out+.01),
               w.pt(s+b*cos(t)-dx, z+b*sin(t)+dz, out+.01), w.pt(s+a*cos(t)-dx, z+a*sin(t)+dz, out+.01), white)


def pilaster(m, w, s, z=FLOOR):
    """Brick strip with a moulded stone base and white capital."""
    w.box(s, z, 1.02, .5, 8.55-z, red, .05)
    w.box(s, z, 1.4, .8, .36, stone, .05)
    if m.detail:
        w.box(s, z+.36, 1.22, .66, .3, pale, .05)
    w.box(s, 8.55, 1.12, .6, .42, white, .05)
    w.box(s, 8.97, 1.36, .84, .38, white, .05)


def surround(m, w, s, r):
    """Projecting arch bricks and the pale blocks at the springing."""
    if m.detail:
        archway(w, s, SPRING, r, .42, .05, arch_red, arch_red, .05, 12)
    for sign in (-1, 1):
        w.box(s+sign*(r+.27), SPRING-.17, .54, .12, .34, stone, .03)


def side(m, w, order):
    """Eight solid bays. The ninth, at the front, is the open portico."""
    step = w.length/8
    for i in range(8):
        k = i if order > 0 else 7-i      # k counts from the stage end
        a, b = i*step, (i+1)*step
        s, r = (a+b)/2, 1.28
        if 1 <= k <= 5:
            # The same two rooms stay lit in the simplified mesh.
            tint = glow if (order > 0 and k in (2, 5)) or (order < 0 and k == 3) else opal
            bay(m, w, a, b, FLOOR, s, r, 1.95, tint)
            tracery(m, w, s, r, 1.95, -.26)
            w.box(s, 1.75, 2*r+.5, .34, .2, stone, .06)
        else:
            bay(m, w, a, b, FLOOR, s, r, 1.95, niche, .2)
            w.box(s, 1.75, 2*r+.5, .34, .2, stone, .06)
            if k == 7:
                w.panel(s, 2.2, .98, 2.05, white, -.16)
                w.panel(s, 2.29, .8, 1.87, opal, -.13)
        surround(m, w, s, r)
    for i in range(9):
        pilaster(m, w, min(max(i*step, .55), w.length-.55))


def rear(m, w):
    """Blind brick arches above the white basement and its glazed doors."""
    n = 5
    step = w.length/n
    for i in range(n):
        s, r = (i+.5)*step, 1.28
        bay(m, w, i*step, (i+1)*step, FLOOR, s, r, 1.95, niche, .2)
        w.box(s, 1.75, 2*r+.5, .34, .2, stone, .06)
        surround(m, w, s, r)
        if i == 0:                      # door from the upper landing
            w.panel(s, .72, 1.42, 2.76, white, .08)
            w.panel(s, .74, 1.12, 2.46, dark, .11)
        elif i != 2:
            w.panel(s, 2.05, .98, 1.85, white, -.16)
            w.panel(s, 2.14, .8, 1.67, opal, -.13)
    for i in range(n+1):
        pilaster(m, w, min(max(i*step, .55), w.length-.55))


def order(m):
    """White entablature. Solid over the nave and hollow over the portico."""
    outer = (22.72, 11.82)
    inside = (21.45, 10.55)

    def band(z, h, grow, tint, top=False):
        m.box(0, 0, z, 2*(outer[0]+grow), 2*(outer[1]+grow), h, tint, top=None if top else False, bottom=False)
    band(TOP, .5, 0, white)
    band(TOP+.5, .12, .07, white, True)
    band(TOP+.62, .92, -.03, shade)
    band(10.89, .3, .22, white)
    band(11.19, .24, .46, white)
    band(11.43, .38, .72, white, True)
    # Shadowed undersides of the two strongest projections.
    for z, a, b in ((11.43, .46, .72), (11.19, .22, .46), (10.89, -.03, .22)):
        ring = rectangle(0, 0, 2*(outer[0]+a), 2*(outer[1]+a))
        wide = rectangle(0, 0, 2*(outer[0]+b), 2*(outer[1]+b))
        for i in range(4):
            j = (i+1) % 4
            m.quad((*wide[i], z), (*ring[i], z), (*ring[j], z), (*wide[j], z), shade)
    # Portico beam soffit, inner faces and coffered ceiling.
    x0, x1, y0, y1 = FRONT, inside[0], -inside[1], inside[1]
    X, Y = outer
    for ring in ([(x1, -Y), (X, -Y), (X, Y), (x1, Y)],
                 [(x0, y1), (x1, y1), (x1, Y), (x0, Y)],
                 [(x0, -Y), (x1, -Y), (x1, y0), (x0, y0)]):
        m.quad(*[(*p, TOP) for p in ring[::-1]], shade)
    ceiling = 10.3
    m.quad((x0, y0, TOP), (x1, y0, TOP), (x1, y0, ceiling), (x0, y0, ceiling), shade)
    m.quad((x1, y0, TOP), (x1, y1, TOP), (x1, y1, ceiling), (x1, y0, ceiling), shade)
    m.quad((x1, y1, TOP), (x0, y1, TOP), (x0, y1, ceiling), (x1, y1, ceiling), shade)
    m.quad((x0, y0, ceiling), (x0, y1, ceiling), (x1, y1, ceiling), (x1, y0, ceiling), pale)
    if not m.detail:
        return
    # Paired grooves read as Tuscan-Doric triglyphs without individual carving.
    for w in m.walls(rectangle(0, 0, 2*(outer[0]-.03), 2*(outer[1]-.03))):
        count = 27 if w.length > 30 else 15
        for i in range(count+1):
            s = .42+(w.length-.84)*i/count
            for off in (-.2, 0, .2):
                w.panel(s+off, TOP+.66, .13, .82, white, .06)


def roof(m):
    L, W = HALF_LENGTH, HALF_WIDTH
    m.quad((-L, -W, EAVE), (L, -W, EAVE), (L, 0, RIDGE), (-L, 0, RIDGE), roofing)
    m.quad((L, W, EAVE), (-L, W, EAVE), (-L, 0, RIDGE), (L, 0, RIDGE), roofing)
    for sign in (-1, 1):
        face, wall = sign*(L-.01), sign*22.78

        def tri(x, y, z, tint):
            pts = [(x, -y, z), (x, y, z), (x, 0, slope(0)-.25)]
            m.tri(*pts[::sign], tint)
        tri(wall, 11.95, 11.75, pale)
        for y in (-1, 1):
            def strip(x, high, low, tint, x2=None):
                # Follows the pitch down to the eave.
                p = [(x, y*W, EAVE-high), (x, 0, RIDGE-high), (x2 or x, 0, RIDGE-low), (x2 or x, y*W, EAVE-low)]
                m.quad(*p[::sign*y], tint)
            strip(face, .02, .42, white)
            strip(face, .42, .42, shade, wall+sign*.42)
            strip(wall+sign*.42, .42, .78, white)
            strip(wall+sign*.42, .78, .78, shade, wall)
    # One low vent on the southeast slope appears in both lidar and imagery.
    m.box(-4.15, -1.95, slope(1.95)-.25, .75, .75, .6, metal("c3c5bd"))


def column(m, y):
    x, r = 21.95, .63
    n = 20 if m.detail else 7
    m.box(x, y, FLOOR, 1.62, 1.62, .26, pale)
    if m.detail:
        m.lathe(x, y, [(.79, .88), (.81, 1.0), (.75, 1.14), (r, 1.22)], white, n)
    # A slight entasis before the narrower neck.
    m.lathe(x, y, [(r, 1.2), (r*.985, 3.9), (r*.84, 8.5)], white, n)
    if m.detail:
        m.lathe(x, y, [(r*.84, 8.36), (r*.93, 8.4), (r*.93, 8.5), (r*.84, 8.54),
                       (r*.84, 8.82), (r*1.2, 9.07)], white, n)
    else:
        m.lathe(x, y, [(r*.84, 8.5), (r*1.2, 9.07)], white, n)
    m.box(x, y, 9.07, 1.56, 1.56, .28, white)


def portico(m):
    # Paving and full-width steps. The stair count is an estimate.
    m.box(20.4, 0, -.5, 5.6, 24.1, FLOOR+.5, stone)
    n = 3
    for i in range(n):
        m.box(23.2+.38*(i+.5), 0, -.5, .38, 24.1, .5+FLOOR*(n-i)/(n+1), stone)
    for i in range(6):
        column(m, -11.0+4.4*i)

    # Entrance wall behind the columns.
    w = m.wall((FRONT, -SIDE), (FRONT, SIDE))
    w.panel(SIDE, FLOOR, 2*SIDE, 10.3-FLOOR, red, 0)
    w.box(SIDE, 5.36, 2*SIDE-.1, .16, .36, stone, .02)
    for i in range(-2, 3):
        s = SIDE+4.4*i
        if abs(i) < 2:
            w.arch(s, 5.72, 3.1, 1.6, glow if i == 0 else opal, .1, 12 if m.detail else 6)
            if m.detail:
                fan(m, w, s, 5.77, 1.52, .13)
                archway(w, s, 5.77, 1.55, .42, .1, arch_red, arch_red, .1, 12)
            w.box(s, FLOOR, 2.5, .24, 3.72, white, .06)
            w.box(s, FLOOR+3.72, 2.9, .5, .3, white, .1)
            w.panel(s, FLOOR+.03, 1.86, 3.2, door, .21)
            if m.detail:
                w.panel(s, FLOOR+.03, .07, 3.2, white, .23)
                for sign in (-1, 1):
                    for z, h in ((.45, 1.0), (1.72, 1.2)):
                        w.panel(s+sign*.47, FLOOR+z, .58, h, "694a3a", .24)
        else:
            w.panel(s, 1.95, 1.3, 2.4, white, .05)
            w.panel(s, 2.05, 1.1, 2.2, opal, .08)
    for y in (-1, 1):
        pilaster(m, w, SIDE+y*(SIDE-.55))

    # Great hanging lantern on the entrance axis, plus small wall lamps.
    x = 19.7
    m.beam((x, 0, 7.35), (x, 0, 10.3), .035, iron, 4)
    m.column(x, 0, 5.75, .28, 1.05, lit("ffd08a"), 6, .46, cap=False)
    m.column(x, 0, 6.8, .52, .5, iron, 6, .12)
    m.column(x, 0, 5.6, .16, .15, iron, 6, .3)
    if m.detail:
        for i in range(6):
            t = i*pi/3
            m.beam((x+.29*cos(t), .29*sin(t), 5.75), (x+.48*cos(t), .48*sin(t), 6.8), .028, iron, 4)
        for sign in (-1, 1):            # slim handrails on the steps
            y = sign*2.2
            m.rail([(24.45, y, .95), (23.1, y, 1.52), (22.75, y, 1.52)], .035, iron, 5)
            m.beam((24.45, y, .1), (24.45, y, .95), .035, iron, 5)
            m.beam((23.1, y, FLOOR), (23.1, y, 1.52), .035, iron, 5)
    m.light(x, 0, 5.7, 7.5, "ffbf78")


def court(m):
    """Outline of the sunken service court at the stage end.

    The survey floor is 2.6 m down, but the map terrain here is level and
    hides anything below the lawn. Show its paving, low wall and stair at grade.
    """
    x0, x1, y0, y1 = -27.7, BACK-.3, -8.1, 5.3
    m.box((x0+x1)/2, (y0+y1)/2, -.4, x1-x0, y1-y0, .62, pavers("c9c4b6"))
    for x, y, wd, dp in ((x0-.15, (y0+y1)/2, .3, y1-y0+.6),
                         ((x0+x1)/2, y0-.15, x1-x0, .3),
                         ((x0+x1+1.9)/2, y1+.15, x1-x0-1.9, .3)):
        m.box(x, y, -.4, wd, dp, 1.15, pale)
    if not m.detail:
        return
    for i in range(12):                 # treads of the descending stair
        m.box(x0+.95, y1-.25-.48*i, .22, 1.8, .3, .05, "aaa69b")
    x = x0+1.98
    m.beam((x, y1, 1.15), (x, y1-5.8, 1.15), .035, iron, 5)
    for i in range(9):
        y = y1-5.8*i/8
        m.beam((x, y, .22), (x, y, 1.15), .022, iron, 4)
    m.light(-24.6, -1.4, 1.6, 4, "ffbf78")


def build(m):
    # Hidden foundations meet uneven ground. A pale stone water table faces them.
    m.box((BACK+FRONT)/2, 0, -.9, FRONT-BACK+.7, 2*SIDE+.7, FLOOR+.9, stone, top=None, bottom=False)
    side(m, m.wall((BACK, -SIDE), (FRONT, -SIDE)), 1)
    side(m, m.wall((FRONT, SIDE), (BACK, SIDE)), -1)
    rear(m, m.wall((BACK, SIDE), (BACK, -SIDE)))
    order(m)
    roof(m)
    portico(m)
    court(m)
