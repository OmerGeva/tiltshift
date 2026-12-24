"""Laguna Gloria – Driscoll Villa · Austin, Texas.

Plan steps follow the city footprint, which traces the eaves. Wall lines sit
inside it. Heights follow laser returns; openings are counted, then spaced by eye.
"""
from math import cos, sin, pi
from art import ashlar, glass, lit, pavers, rectangle, shingle, warm
from details import archway, hip, roundel

PLACE = {'name': 'Laguna Gloria – Driscoll Villa',
 'at': [-97.77437153, 30.31216266],
 'angle': 1,
 'group': 'attraction',
 'order': 43,
 'view': [-1, -0.6, 4.6, 19.9, 52, 48],
 'detail': 67,
 'replace': [[1.09, 0.78, 3, 3]],
 'anchor': [-5.3, 0.7, 13.2],
 'clear': [[0, 0.1, 32, 34]]}

STUCCO = "f8ead9"
TRIM = "fff8ea"
SILL = "e3d3c0"
LEAD = "e9e4d6"
IRON = "3f4744"
GREEN = "3f7663"
WOOD = "cfc8c0"
DARK = glass("35484d")
LAMP = warm("5e5c4d")
ROOF = shingle("b35a48")
STONE = ashlar("cdb48d")


def strip(w, a, b, t, out, paint):
    """A flat bar between two (s,z) points on a wall."""
    dx, dz = b[0]-a[0], b[1]-a[1]
    k = t/(dx*dx+dz*dz)**.5
    u, v = -dz*k, dx*k
    w.model.quad(w.pt(a[0]-u, a[1]-v, out), w.pt(b[0]-u, b[1]-v, out),
                 w.pt(b[0]+u, b[1]+v, out), w.pt(a[0]+u, a[1]+v, out), paint)


def casement(w, s, z, width, h, leaves=1, on=False, grid=False, sill=True):
    """Leaded diamond or square panes in separate leaves. The lit rooms and
    the glazed area stay the same at a distance."""
    m = w.model
    fill = LAMP if on else DARK
    if not m.detail:
        w.panel(s, z, width, h, fill, .05)
        return
    w.panel(s, z-.09, width+.2, h+.18, TRIM, .04)
    leaf = width/leaves
    for i in range(leaves):
        c = s-width/2+leaf*(i+.5)
        lw = leaf-(.1 if leaves > 1 else 0)
        w.panel(c, z, lw, h, fill, .065)
        x0, x1 = c-lw/2, c+lw/2
        if grid:
            strip(w, (c, z), (c, z+h), .016, .08, LEAD)
            for j in (1, 2, 3):
                strip(w, (x0, z+h*j/4), (x1, z+h*j/4), .016, .08, LEAD)
            continue
        cols = max(1, round(lw/.44))
        rows = max(1, round(h*cols/lw/1.5))
        for i2 in range(cols):
            u, v = x0+lw*i2/cols, x0+lw*(i2+1)/cols
            for j in range(rows):
                a, b = z+h*j/rows, z+h*(j+1)/rows
                strip(w, (u, a), (v, b), .013, .08, LEAD)
                strip(w, (v, a), (u, b), .013, .08, LEAD)
    if sill:
        w.box(s, z-.2, width+.36, .2, .12, SILL, .07)


def french(w, s, z, width, h, on=False, arched=True):
    """Pair of glazed doors, with a round head when arched."""
    fill = LAMP if on else DARK
    if not w.model.detail:
        (w.arch if arched else w.panel)(s, z, width, h, fill, .05)
        return
    shape = w.arch if arched else w.panel
    shape(s, z, width+.3, h+.15, TRIM, .04)
    shape(s, z+.12, width, h-.12, fill, .065)
    top = z+h-(width/2 if arched else 0)
    w.panel(s, z+.1, .13, h-.12, TRIM, .085)
    for k in (-1, 1):
        strip(w, (s+k*width*.27, z+.12), (s+k*width*.27, top), .018, .08, LEAD)
    for j in range(1, 5):
        y = z+.12+(top-z-.12)*j/4
        if j < 4 or arched:
            strip(w, (s-width/2, y), (s+width/2, y), .018, .08, LEAD)


def fanlight(w, s, z, r, on=False):
    m = w.model
    n = 10 if m.detail else 5
    def half(rad, out, paint):
        for i in range(n):
            m.tri(w.pt(s, z, out), w.pt(s+rad*cos(pi*i/n), z+rad*sin(pi*i/n), out),
                  w.pt(s+rad*cos(pi*(i+1)/n), z+rad*sin(pi*(i+1)/n), out), paint)
    if m.detail:
        half(r+.13, .04, TRIM)
        for a in (.25, .5, .75):
            strip(w, (s, z), (s+r*cos(pi*a), z+r*sin(pi*a)), .02, .08, LEAD)
        w.box(s, z-.14, 2*r+.4, .2, .13, SILL, .07)
    half(r, .065, LAMP if on else DARK)


def awning(w, s, z, width, depth, fall, stripes=7):
    """Striped sheet with a valance and closed cheeks. z is the wall edge."""
    m = w.model
    n = stripes if m.detail else 1
    for j in range(n):
        a, b = s+width*(j/n-.5), s+width*((j+1)/n-.5)
        paint = (GREEN if j % 2 == 0 else TRIM) if m.detail else "86a798"
        u, v = w.pt(a, z-fall, depth), w.pt(b, z-fall, depth)
        m.quad(u, v, w.pt(b, z, .06), w.pt(a, z, .06), paint)
        m.quad(w.pt(a, z-fall-.17, depth), w.pt(b, z-fall-.17, depth), v, u, paint)


def hood(w, s, z, r):
    """Quarter-dome canopy over a fanlight, striped along its ribs."""
    m = w.model
    n, rows = (10, 3) if m.detail else (5, 1)
    def p(i, j):
        a, t = pi*i/n, pi/2*j/rows
        return w.pt(s+r*cos(a), z+r*sin(a)*cos(t), .07+.8*r*sin(a)*sin(t))
    for i in range(n):
        paint = (GREEN if i % 2 == 0 else TRIM) if m.detail else "86a798"
        for j in range(rows):
            m.quad(p(i, j), p(i, j+1), p(i+1, j+1), p(i+1, j), paint)


def ironwork(w, s, z, width, h=.8, depth=.5):
    m = w.model
    w.box(s, z-.06, width, depth, .06, IRON, depth/2+.03)
    if not m.detail:
        return
    w.box(s, z+h-.05, width, .05, .05, IRON, depth)
    for k in (-1, 1):
        w.box(s+k*width/2, z+h-.05, .05, depth, .05, IRON, depth/2)
    n = max(4, round(width/.2))
    for i in range(n+1):
        w.box(s-width/2+width*i/n, z, .03, .03, h-.05, IRON, depth)


def balcony(w, s, z, width):
    """The tower's painted wooden balcony on three carved brackets."""
    m = w.model
    d = .72
    w.box(s, z-.16, width+.1, d, .16, WOOD, d/2)
    if not m.detail:
        w.box(s, z+.05, width, .1, .72, WOOD, d-.06)
        return
    w.box(s, z+.7, width+.08, .13, .11, WOOD, d-.06)
    for k in (-1, 1):
        w.box(s+k*width/2, z+.7, .12, d, .11, WOOD, d/2)
        w.box(s+k*width/2, z, .13, .13, .74, WOOD, d-.06)
        w.box(s+k*width/2, z, .07, .07, .7, WOOD, d*.42)
    n = round(width/.2)
    for i in range(1, n):
        w.box(s-width/2+width*i/n, z, .075, .075, .7, WOOD, d-.06)
    for k in (-1, 0, 1):
        w.box(s+k*width*.43, z-.38, .15, .46, .23, WOOD, .23)
        w.box(s+k*width*.43, z-.58, .13, .24, .2, WOOD, .12)


def tails(m, ring, z, reach, step):
    """Exposed rafter ends below the eaves."""
    if m.detail:
        for w in m.walls(ring):
            n = max(2, round(w.length/step))
            for i in range(n):
                w.box(w.length*(i+.5)/n, z, .11, reach, .17, TRIM, reach/2)


def urn(m, x, y, z, k=1., plant=False):
    m.lathe(x, y, [(.2*k, z), (.09*k, z+.17*k), (.33*k, z+.4*k), (.31*k, z+.55*k),
                   (.43*k, z+.68*k), (0, z+.64*k)], "d8c9b3", 8 if m.detail else 5)
    if plant and m.detail:
        for i in range(7):
            a = i*.9
            m.beam((x, y, z+.6*k), (x+.45*cos(a), y+.45*sin(a), z+1.05*k), .06, "6f9554", 3, .01)


def stack(m, x, y, z, top, w, d):
    m.box(x, y, z, w, d, top-z, STUCCO)
    m.box(x, y, top-.42, w+.2, d+.2, .14, TRIM)
    m.box(x, y, top-.02, w*.7, d*.7, .03, "6d655e", bottom=False)


def grounds(m):
    # Concrete terrace beside the sunroom and the stone patio outside the hall.
    m.box(-5.55, -5.85, -2.6, 7.7, 8.7, 3.0, STONE, top="e9dfcf")
    m.box(-8.1, 6.2, -2.6, 4.9, 9.3, 2.86, STONE, top=pavers("d9c6a5"))
    # Broad steps to the garden path and the flight at the south corner.
    for k in range(5):
        m.box(-10.55-.42*k-.2, 3.9, -2.4, .44, 3.2, 2.57-.11*k, "e2d6c3")
    for k in range(7):
        m.box(-3.6, -10.2-.4*(k+.5), -2.6, 1.9, .42, 2.85-.2*k, "e2d6c3")
    for x, y in [(-9.2, -9.95), (-5.0, -9.95), (-9.2, -1.75), (-10.2, 1.8), (-10.2, 6.0)]:
        m.box(x, y, -1.6, .85, .85, 2.62, STONE, top="dccaa9")
        urn(m, x, y, 1.02, 1.1, True)
    # Globe lamps beside the terrace.
    for x, y in [(-9.6, -7.9), (-9.6, -5.8), (-9.6, -3.7)]:
        m.column(x, y, -1.4, .09, 4.6, "2f6350", 6, .06)
        m.ellipsoid(x, y, 3.4, .24, .24, .24, lit("fff3cf"), 8 if m.detail else 5, 5 if m.detail else 3)
        m.light(x, y, 3.2, 4.6, "ffcf82")
    # Low podium in front of the south arcade.
    m.box(4.1, -10.15, -2.6, 6.2, 1.35, 3.5, STUCCO, top="e9dfcf")
    # Service court on the drive with a round-headed gate and tiled porch.
    m.box(9.1, -6.0, -2.4, 3.9, .24, 4.3, STUCCO, top=TRIM)
    m.box(10.95, -5.35, -2.4, .24, 1.54, 4.3, STUCCO, top=TRIM)
    m.box(10.95, -1.75, -2.4, .24, 2.9, 4.3, STUCCO, top=TRIM)
    portal(m, m.wall((10.95, -4.6), (10.95, -3.18)), .71, "6b625a")
    m.box(8.55, -1.15, -.5, 2.5, 2.5, 3.02, STUCCO)
    hip(m, 8.6, -1.15, 2.52, 3.3, 3.1, .95, ROOF, .3)
    # Garden wall and arch continuing the entrance front to the north.
    m.box(6.95, 11.75, -1.5, .26, 2.2, 3.3, STUCCO, top=TRIM)
    m.box(6.95, 15.25, -1.5, .26, 1.9, 2.8, STUCCO, top=TRIM)
    portal(m, m.wall((6.95, 12.85), (6.95, 14.3)), .725, None, .55)


def portal(m, w, s, door, lift=0):
    """Free-standing round gateway about a person and a half high."""
    for k in (-1, 1):
        w.box(s+k*.79, -1.5, .34, .4, 3.0+lift, STUCCO)
    archway(w, s, 1.5+lift, .62, .34, .4, STUCCO, STUCCO, .2, 10 if m.detail else 6)
    if door:
        w.arch(s, -.5, 1.24, 2.62, door, 0)


def build(m):
    grounds(m)
    # Three-storey house: a flat white roof held behind a plain parapet.
    x0, x1, y0, y1 = -5.89, 7.19, .28, 10.66
    house = rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0)
    inner = rectangle((x0+x1)/2, (y0+y1)/2, x1-x0-.6, y1-y0-.6)
    m.prism(house, -2.6, 9.62, STUCCO, cap=False)
    m.cap(house, 9.62, TRIM, [inner[::-1]])
    m.sides(inner[::-1], 8.78, inner[::-1], 9.62, STUCCO)
    m.cap(inner, 8.78, "ddd9cf")
    for x, y, w, d, h in [(-1.8, 7.9, 1.2, 1, .75), (.6, 8.2, 1.2, 1, .75),
                          (4.6, 7.4, 1.5, 1.1, .85), (5.3, 4.2, .9, 1.4, .7)]:
        m.box(x, y, 8.78, w, d, h, "b7bab4", top="8d9490", bottom=False)
    for y in (.6, 10.34):
        urn(m, 6.87, y, 9.62, 1.05)
    stack(m, 2.76, 3.15, 8.78, 12.75, .75, 1.3)
    stack(m, 4.7, .75, 8.78, 10.9, .5, .55)

    # Crenellated lookout on the north-west parapet corner.
    m.box(-5.2, 9.96, 8.5, 1.95, 1.95, 1.52, STUCCO, top="ddd9cf")
    m.box(-5.2, 9.96, 9.96, 2.1, 2.1, .13, TRIM)
    m.box(-5.2, 9.96, 10.09, 1.5, 1.5, .02, "aaa69d", bottom=False)
    if m.detail:
        for w in m.walls(rectangle(-5.2, 9.96, 1.95, 1.95)):
            for i in range(5):
                w.box(.2+i*.387, 8.26, .2, .22, .26, STUCCO, -.11)
            for i in range(3):
                w.arch(.5+i*.475, 8.78, .22, .95, "7c7469", .02, 6)

    # Tower, one floor above the parapet, under wide bracketed eaves.
    tx, ty, side = -5.35, .7, 3.5
    tower = rectangle(tx, ty, side, side)
    m.prism(tower, -2.6, 10.86, STUCCO)
    m.box(tx, ty, 10.86, 4.86, 4.86, .13, TRIM)
    hip(m, tx, ty, 10.99, 4.98, 4.98, 1.1, ROOF, 0)
    tails(m, tower, 10.66, .6, .72)
    stack(m, -3.1, -.42, -.5, 12.65, .95, .8)

    # Sunroom: red hipped roof butting the house, with a corner pavilion.
    m.box(2.87, -4.6, -2.6, 8.8, 9.9, 8.42, STUCCO)
    m.box(-.68, -8.82, -2.6, 2.75, 2.75, 8.5, STUCCO)
    m.box(2.89, -4.92, 5.8, 9.74, 10.34, .1, TRIM)
    e, r = 5.9, 6.85
    a, b, c, d = (-2.04, -10.13), (7.82, -10.13), (7.82, .27), (-2.04, .27)
    p, q = (2.89, -5.4, r), (2.89, .27, r)
    m.tri((*a, e), (*b, e), p, ROOF)
    m.quad((*b, e), (*c, e), q, p, ROOF)
    m.quad((*d, e), (*a, e), p, q, ROOF)
    m.box(-.68, -8.82, 5.9, 3.7, 3.7, .11, TRIM)
    hip(m, -.68, -8.82, 6.01, 3.8, 3.8, .85, ROOF, 0)
    ws = m.wall((-1.53, .28), (-1.53, -7.44))
    wp = m.wall((-2.055, -7.445), (-2.055, -10.195))
    ps = m.wall((-2.055, -10.195), (.695, -10.195))
    ss = m.wall((.695, -9.55), (7.27, -9.55))
    es = m.wall((7.27, -9.55), (7.27, .28))
    if m.detail:
        for w, z, skip in [(ws, 5.63, 1.35), (wp, 5.72, 0), (ps, 5.72, 0), (ss, 5.63, 0), (es, 5.63, 0)]:
            n = round((w.length-skip)/.62)
            for i in range(n):
                w.box(skip+(w.length-skip)*(i+.5)/n, z, .1, .42, .17, TRIM, .21)
    for w in (ws, wp, ps, ss, es):
        w.box(w.length/2, 4.0, w.length, .1, .12, SILL, .04)

    # Sunroom openings: arched doors below, broad square-paned casements above.
    for i, s in enumerate((2.55, 4.55, 6.55)):
        french(ws, s, .42, 1.4, 2.75, on=i == 1)
        casement(ws, s, 4.24, 1.45, 1.32, 2, on=i == 2, grid=True, sill=False)
    french(wp, 1.375, .42, 1.5, 2.8)
    casement(wp, 1.375, 4.24, 1.5, 1.34, 2, grid=True, sill=False)
    awning(ws, 4.55, 3.72, 6.1, .34, .1, 31)
    awning(wp, 1.375, 3.72, 2.5, .34, .1, 13)
    casement(ps, 1.375, 4.24, 1.6, 1.34, 2, on=True, grid=True, sill=False)
    casement(ps, 1.375, .95, 1.5, 1.6, 2)
    awning(ps, 1.375, 3.1, 1.9, .85, .85, 9)
    for i in range(4):
        casement(ss, .9+1.6*i, 4.24, 1.2, 1.32, 2, on=i == 2, grid=True, sill=False)
    french(ss, .55, .9, .62, 2.3)
    for i in range(3):
        french(ss, 2.05+1.75*i, .9, 1.15, 2.3, on=i == 1)
    for i in range(4):
        casement(es, 1.5+2.3*i, 4.24, 1.5, 1.32, 2, on=i == 1, grid=True, sill=False)
    french(es, 1.3, .9, .85, 2.3)
    casement(es, 5.7, 1.15, 2.1, 1.7, 3)

    # Garden front: tall hall doors, fanlights under domed canopies.
    west = m.wall((x0, y1), (x0, ty+side/2))
    for i, s in enumerate((2.1, 5.2)):
        french(west, s, .28, 1.45, 2.3, on=i == 1, arched=False)
        fanlight(west, s, 3.4, .8, on=i == 1)
        hood(west, s, 3.4, 1.0)
        awning(west, s, 2.95, 1.9, .34, .1, 11)
    for i, s in enumerate((1.75, 3.65)):
        casement(west, s, 5.95, 1.0, 1.9, 1, on=i == 0)
        ironwork(west, s, 5.88, 1.3)
        awning(west, s, 8.0, 1.3, .8, .75)
    casement(west, 6.0, 6.75, 1.05, 1.1, 1)
    awning(west, 6.0, 8.0, 1.25, .6, .5)

    tw, ts, te, tn = [m.walls(tower)[i] for i in (3, 0, 1, 2)]
    c = side/2
    for w in (tw, ts):
        casement(w, c, .95, 1.9, 1.65, 2, on=w is ts)
        casement(w, c, 3.55, .55, .95)
        casement(w, c, 8.72, 1.95, 1.72, 3, on=w is tw)
        balcony(w, c, 8.52, 2.3)
    awning(tw, c, 4.68, .8, .4, .3, 5)
    casement(tw, c, 5.75, 1.9, 1.95, 2)
    ironwork(tw, c, 5.68, 2.15)
    awning(tw, c, 7.85, 2.1, .95, .85, 11)
    casement(ts, c, 5.75, 1.05, 1.9)
    casement(tn, c, 9.72, .95, .85, 1)
    casement(te, 2.4, 9.72, .85, .85, 1)

    # Entrance front: three uneven bays, no two storeys quite alike.
    east = m.wall((x1, y0), (x1, y1))
    casement(east, 2.0, 1.35, 1.7, 1.3, 2)
    casement(east, 2.0, 3.6, 1.95, 1.45, 2, on=True)
    casement(east, 2.0, 6.0, 1.95, 1.85, 2)
    awning(east, 2.0, 8.0, 2.15, .8, .75, 9)
    casement(east, 5.15, 1.15, 1.55, 1.6, 2)
    casement(east, 5.15, 3.6, 1.55, 1.45, 2)
    casement(east, 5.15, 6.75, .95, 1.1, 1)
    casement(east, 7.95, 3.6, .95, 1.45, 1)
    casement(east, 7.95, 5.95, .95, 1.9, 1, on=True)
    ironwork(east, 7.95, 5.88, 1.25)
    awning(east, 7.95, 8.0, 1.25, .8, .75)
    east.panel(7.95, .28, 1.3, 2.55, TRIM, .04)
    east.panel(7.95, .32, 1.05, 2.35, "9a5138", .07)
    if m.detail:
        east.panel(7.95, 1.55, .74, .85, DARK, .085)
        for k in (-1, 1):
            east.panel(7.95+k*.25, .5, .36, .8, "b4694b", .085)
    east.box(7.95, -1.4, 1.8, .9, 1.68, SILL, .45)
    # Lobed surround of the San José window, reduced to a plain medallion.
    if m.detail:
        for dx, dz in ((-.2, 0), (.2, 0), (0, .3), (0, -.3)):
            roundel(east, 9.3+dx, 1.9+dz, .4, SILL, SILL, .04, .1, 10)
    roundel(east, 9.3, 1.9, .42, DARK, TRIM, .09, .1, 14 if m.detail else 8)

    # North front: four small balconies over an off-centre garden door.
    north = m.wall((x1, y1), (x0, y1))
    for i, s in enumerate((1.4, 4.0, 8.2, 11.0)):
        casement(north, s, 5.95, 1.0, 1.85, 1, on=i == 2)
        ironwork(north, s, 5.88, 1.25)
    casement(north, 1.4, 3.6, .95, 1.45)
    casement(north, 4.0, 3.75, .75, 1.3)
    casement(north, 1.4, 1.35, .95, 1.4)
    casement(north, 6.2, 2.95, 1.0, 1.9, on=True)
    casement(north, 6.2, 1.0, .55, 1.0)
    french(north, 8.4, .28, 1.45, 2.4, arched=False)
    fanlight(north, 8.4, 3.4, .78)
    casement(north, 11.0, 1.15, 1.7, 1.5, 2, on=True)
    north.box(8.4, -1.4, 2.2, .9, 1.68, SILL, .45)

    south = m.wall((x0, y0), (x1, y0))
    for s in (6.7, 11.6):
        casement(south, s, 7.05, .85, .8, 1)

    for x, y in [(8.6, 8.2), (1.2, 12.1), (-7.4, 7.2)]:
        m.light(x, y, 2.3, 4.2, "ffcf82")
    with m.drape():
        # Carry the surveyed garden walk up to the patio steps.
        m0, m1 = (-23.2, 3.15, 6.6), (-12.3, 2.5, 5.3)
        def walk(t, k, z):
            return (m0[0]+(m1[0]-m0[0])*t, *[(m0[1]+(m1[1]-m0[1])*t)*(1-k)+(m0[2]+(m1[2]-m0[2])*t)*k], z)
        m.quad(walk(0, 0, .07), walk(1, 0, .07), walk(1, 1, .07), walk(0, 1, .07), "ded3c9")
        if m.detail:
            for i in range(1, 7):
                m.quad(walk(i/7-.003, 0, .09), walk(i/7+.003, 0, .09),
                       walk(i/7+.003, 1, .09), walk(i/7-.003, 1, .09), "c6bbb1")
        for x, y, h, kind in [(-12.4, 14.6, 9.4, "oak"), (9.1, -3.9, 7.4, "oak"),
                              (12.6, -12.6, 9.4, "oak"), (1.0, -15.6, 9.6, "oak"),
                              (-7.4, -12.2, 8.6, "palm"), (-12.8, -13.6, 7.6, "palm"),
                              (19.5, 4.0, 9.2, "palm")]:
            m.tree(x, y, .1, h, kind)
