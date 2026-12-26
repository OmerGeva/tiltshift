"""Buckman Tavern, Lexington, Massachusetts. The yellow colonial tavern beside the Battle Green:
a hipped main house with dormers and two big chimneys, a lean-to, a rear wing and an angled ell.

Plan and heights come from 2021 federal lidar, with the state's 2025 aerial for the paths. The
low knoll it stands on is drawn flat. Metres, with +X east and +Y north.
"""
from math import cos, hypot, pi, sin, tau
from art import brick, circle, glass, glow, leaf, shingle, window

SIDING = "f0dc9e"
SHADOW = "d3bd7f"
TRIM = "f4eacb"
ROOF = shingle("8f877d")
STONE = "a8a49b"
CHIMNEY = brick("a9614d")
CAP = "8d4f40"
DARK = glass("4a5866")
LIT = window("66757f")
DOOR = "2f463f"
WALK = "b98a77"
BED = "6b5a48"
IRON = "33363a"
TIMBER = "9a8f80"
LEAVES = [leaf("6d9a52"), leaf("5f8c4a"), leaf("7ea65e")]
RED, WHITE, BLUE = "b83240", "f3f1ec", "30406e"

# Main house: walls, eaves, the kink where the roof flattens, and its short ridge.
WALLS = [(-10.65, -8.25), (2.1, -8.25), (2.1, 1.75), (-10.65, 1.75)]
EAVES = [(-11, -8.6), (2.45, -8.6), (2.45, 2.1), (-11, 2.1)]
KINK = [(-8.4, -6), (-.2, -6), (-.2, -.7), (-8.4, -.7)]
RIDGE = (-5.6, -3.35), (-3, -3.35)
EAVE, BREAK, TOP = 5.3, 8, 8.8

PLACE = dict(name="Buckman Tavern", at=[-71.2297, 42.4493], angle=0,
             group="attraction", view=[0, -4, 3, 20.7, 64, 334], detail=170, anchor=[-4, -3.4, 10.6],
             replace=[[(-10.8, -8.4), (-.6, -8.4), (3.4, -14.2), (8.2, -11.2), (4.7, -5.8), (4.7, 13), (-1.8, 13), (-1.8, 2), (-10.8, 2)]],
             # The tavern's lawn, inside the walk along Bedford Street.
             lot=dict(ground=[(-30.3, 20), (-27.6, 11), (-26, 6), (-24.4, 0), (-22.9, -6), (-20.3, -13), (-18.4, -20), (-16.6, -25),
                              (15, -25), (17, -15), (17.5, 5), (14, 20)]))


def strip(m, points, wide, tint, z=.1):
    """A flat path with mitred bends."""
    left, right = [], []
    for i, (x, y) in enumerate(points):
        a, b = points[max(i-1, 0)], points[min(i+1, len(points)-1)]
        d = hypot(b[0]-a[0], b[1]-a[1])
        nx, ny = -(b[1]-a[1])/d*wide/2, (b[0]-a[0])/d*wide/2
        left.append((x+nx, y+ny))
        right.append((x-nx, y-ny))
    m.prism(right+left[::-1], 0, z, tint)


def boards(m, w, z, top, s=0, t=None):
    """Thin shadow lines under the clapboards."""
    if m.detail:
        t = w.length if t is None else t
        for i in range(1, int((top-z)/.24)+1):
            w.panel((s+t)/2, z+.24*i, t-s, .028, SHADOW, .012)


def pane(m, w, s, z, wide=1., high=1.6, lit=False, cap=True):
    """A sash window with its frame, glazing bars and moulded cap."""
    w.panel(s, z-.1, wide+.26, high+.22, TRIM, .03)
    w.panel(s, z, wide, high, LIT if lit else DARK, .05)
    if not m.detail:
        return
    w.panel(s, z+high/2-.035, wide, .07, TRIM, .07)
    for k in (-1, 0, 1):
        w.panel(s+k*wide/4, z, .035, high, TRIM, .06)
    for k in (1, 2, 4, 5):
        w.panel(s, z+high*k/6-.015, wide, .03, TRIM, .06)
    w.box(s, z-.16, wide+.34, .16, .08, TRIM, .05)
    if cap:
        w.box(s, z+high+.1, wide+.4, .2, .1, TRIM, .06)


def door(m, w, s, wide=1., high=2.1, z=.35):
    w.panel(s, z, wide+.36, high+.2, TRIM, .03)
    w.panel(s, z, wide, high, DOOR, .05)
    if m.detail:
        for a in (-.24, .24):
            for b in (.15, .8, 1.45):
                w.panel(s+a*wide, z+b, wide*.34, .5, "3d574f", .06)
        w.box(s, 0, wide+.7, 1., z-.12, STONE, .4)
        w.box(s, z-.15, wide+.4, .5, .14, STONE, .2)


def wing(m, a, b, left, ridge, right, ends=(False, True), base=STONE):
    """A gabled range from a to b. `left`, `ridge` and `right` are (offset to the left, height).
    Returns its right and left walls, each running anticlockwise."""
    d = hypot(b[0]-a[0], b[1]-a[1])
    ux, uy = (b[0]-a[0])/d, (b[1]-a[1])/d

    def at(s, t):
        return a[0]+s*ux-t*uy, a[1]+s*uy+t*ux
    lift = .1
    (tl, zl), (t0, z0), (tr, zr) = left, ridge, right
    for (t, z), (q, h) in (((tr, zr), (t0, z0)), ((t0, z0), (tl, zl))):
        p = (*at(0, t), z), (*at(d, t), z), (*at(d, q), h), (*at(0, q), h)
        m.quad(*p, ROOF)
        m.quad(*[(x, y, k-lift) for x, y, k in p[::-1]], TRIM)
        for i, j in ((0, 1), (1, 2), (3, 0)):
            m.quad((*p[i][:2], p[i][2]-lift), (*p[j][:2], p[j][2]-lift), p[j], p[i], TRIM)
    tl, tr, s1 = tl-.3, tr+.3, d-.25
    zl += .3*(z0-zl)/(tl+.3-t0)-lift
    zr += .3*(z0-zr)/(t0-tr+.3)-lift
    r = m.wall(at(0, tr), at(s1, tr))
    e = m.wall(at(s1, tr), at(s1, tl))
    f = m.wall(at(s1, tl), at(0, tl))
    k = m.wall(at(0, tl), at(0, tr))
    for w, z in ((r, zr), (f, zl)):
        w.panel(w.length/2, .3, w.length, z-.3, SIDING, 0)
        w.panel(w.length/2, 0, w.length, .32, base, .03)
        boards(m, w, .3, z-.1)
    for w, show, h0, h1, q in ((e, ends[1], zr, zl, t0-tr), (k, ends[0], zl, zr, tl-t0)):
        if show:
            low = min(h0, h1)
            w.panel(w.length/2, 0, w.length, .32, base, .03)
            m.quad(w.pt(0, .3), w.pt(w.length, .3), w.pt(w.length, h1), w.pt(0, h0), SIDING)
            m.tri(w.pt(0, h0), w.pt(w.length, h1), w.pt(q, z0-lift), SIDING)
            boards(m, w, .3, low-.1)
            for s in (.07, w.length-.07):
                w.panel(s, .3, .14, low-.35, TRIM, .02)
    return r, f, e


def dormer(m, x, y, side):
    """A small dormer with an almost flat roof. (x, y) is the middle of its face."""
    ox, oy = ((0, -1), (1, 0), (0, 1), (-1, 0))[side]
    a = side*pi/2
    m.box(x-ox, y-oy, 5.9, 1.55, 2, 1.65, SIDING, a, bottom=False)
    c, s = cos(a), sin(a)

    def at(u, v, z):
        return x+u*c-v*s, y+u*s+v*c, z
    slab = at(-.95, -.22, 7.55), at(.95, -.22, 7.55), at(.95, 2.3, 7.95), at(-.95, 2.3, 7.95)
    m.quad(*slab, ROOF)
    for i, j in ((0, 1), (1, 2), (3, 0)):
        p, q = slab[i], slab[j]
        m.quad((*p[:2], p[2]-.14), (*q[:2], q[2]-.14), q, p, TRIM)
    w = m.wall(at(-.775, 0, 0)[:2], at(.775, 0, 0)[:2])
    pane(m, w, .775, 6.3, .8, 1.08, side == 0 and x > -5, cap=False)


def chimney(m, x, y, w, d, top, z=7.5):
    m.box(x, y, z, w, d, top-z, CHIMNEY, bottom=False)
    m.box(x, y, top-.32, w+.14, d+.14, .14, CAP)
    m.box(x, y, top, w-.3, d-.3, .03, "4b3b36", bottom=False)


def house(m):
    ring = [(x+(.05 if x > 0 else -.05), y+(.05 if y > 0 else -.05)) for x, y in WALLS]
    m.prism(ring, 0, .4, STONE)
    m.prism(WALLS, .35, EAVE-.1, SIDING, cap=False)
    m.prism(EAVES, EAVE-.2, EAVE, TRIM, bottom=True)
    m.sides(EAVES, EAVE, KINK, BREAK, ROOF)
    a, b, c, d = [(*p, BREAK) for p in KINK]
    r, s = [(*p, TOP) for p in RIDGE]
    m.quad(a, b, s, r, ROOF)
    m.tri(b, c, s, ROOF)
    m.quad(c, d, r, s, ROOF)
    m.tri(d, a, r, ROOF)
    if m.detail:
        m.edge(KINK, BREAK, .06, TRIM, 4)
    south, east, north, west = m.walls(WALLS)
    for w, z in ((south, .4), (east, 3.6), (north, .4), (west, .4)):
        boards(m, w, z, EAVE-.3)
        for s in (.09, w.length-.09):
            w.panel(s, z, .18, EAVE-.2-z, TRIM, .025)
        w.panel(w.length/2, EAVE-.42, w.length, .24, TRIM, .03)
    # South front: five bays with the door in the third.
    for i, k in enumerate((.11, .28, .58, .755, .88)):
        s = south.length*k
        pane(m, south, s, 3.35, 1.05, 1.6, i in (0, 3))
        if i != 2:
            pane(m, south, s, .98, 1.05, 1.6, i in (1, 4))
    for k in (.27, .69):
        for z in (3.35, .98):
            pane(m, west, west.length*k, z, 1.02, 1.6, (k < .5) == (z < 2))
    for s, z, lit in ((.8, 3.35, 0), (2.2, 3.35, 1), (5.6, 3.35, 0), (.8, .98, 1), (1.95, .98, 1), (5.6, .98, 0)):
        pane(m, north, s+1.4, z, .95, 1.6, lit)
    for s in (2.7, 6.6):
        pane(m, east, s, 3.75, .95, 1.25, s > 3)
    # A plain white tablet by the south-west corner.
    west.panel(8.9, 3.05, .95, .62, "ddd8cb", .03)
    west.panel(8.9, 3.09, .87, .54, "fbfaf5", .04)
    # Rainwater pipes.
    for s in (4.9, 8.6) if m.detail else ():
        m.beam(south.pt(s, .3, .08), south.pt(s, EAVE-.2, .08), .05, TRIM, 5)
    porch(m, south, south.length*.58)
    for x in (-7.25, -4.4, -1.5):
        dormer(m, x, -7.8, 0)
    for y in (-4.8, -1.5):
        dormer(m, -10.2, y, 3)
        dormer(m, 1.65, y, 1)
    chimney(m, -4.4, -5.15, 2.2, 1.15, 10.5)
    chimney(m, -4.15, -2.2, 1.6, 1.05, 10.3)


def porch(m, w, s):
    """The front door between pilasters, under a pediment, with a lantern and a flag."""
    door(m, w, s, 1.05, 2.1, .4)
    w.panel(s, 2.15, 1., .28, LIT, .06)
    for k in (-.84, .84):
        w.box(s+k, .3, .3, .2, 2.55, TRIM, .1)
    w.box(s, 2.78, 2.1, .3, .22, TRIM, .12)
    out = .3
    p = [w.pt(s-1.15, 3, out), w.pt(s+1.15, 3, out), w.pt(s, 3.62, out)]
    q = [w.pt(s-1.15, 3, 0), w.pt(s+1.15, 3, 0), w.pt(s, 3.62, 0)]
    m.tri(*p, TRIM)
    m.quad(p[1], q[1], q[2], p[2], ROOF)
    m.quad(p[2], q[2], q[0], p[0], ROOF)
    m.quad(q[0], q[1], p[1], p[0], TRIM)
    if m.detail:
        m.tri(w.pt(s-.75, 3.07, out+.01), w.pt(s+.75, 3.07, out+.01), w.pt(s, 3.46, out+.01), SHADOW)
        w.box(s-1.45, 1.95, .22, .22, .36, glow("ffd998"), .2)
        w.box(s-1.45, 2.31, .3, .3, .07, IRON, .2)
        w.box(s-1.45, 1.88, .28, .28, .07, IRON, .2)
    # The flagpole leans out over the walk, with the thirteen stripes hanging from it.
    x, y = w.xy(s-.75, .1)

    def pole(t):
        return x+.1*t, y-2.75*t, 3.7+1.6*t
    m.beam(pole(0), pole(1), .035, WHITE, 5)
    m.ellipsoid(*pole(1), .07, .07, .07, "d8b04a", 6, 4)
    n = 13 if m.detail else 3
    for i in range(n):
        # Stripes run down from the pole, so the outer end carries the blue canton.
        t, u = .32+.62*i/n, .32+.62*(i+1)/n
        a, b = pole(t), pole(u)
        for z0, z1 in ((0, .62), (.62, 1.5)):
            tint = BLUE if i >= n*6/13 and z0 == 0 else RED if i % 2 == 0 else WHITE
            sway = .16
            c = [(a[0]+sway*z0, a[1], a[2]-z0), (b[0]+sway*z0, b[1], b[2]-z0), (b[0]+sway*z1, b[1], b[2]-z1), (a[0]+sway*z1, a[1], a[2]-z1)]
            m.quad(*c, tint)
            m.quad(*c[::-1], tint)


def wings(m):
    # Rear wing, running north.
    east, west, end = wing(m, (1.5, 1.6), (1.5, 12.8), (3.3, 2.65), (0, 4.6), (-3.2, 2.75))
    door(m, west, 2.4, .95, 1.95)
    for s, lit in ((3.95, 0), (6.4, 0), (7.6, 1)):
        pane(m, west, s, .95, .9, 1.2, lit)
    door(m, west, 9.35, .95, 1.95)
    for s, lit in ((.9, 1), (2.6, 0), (4.9, 1), (8.7, 0)):
        pane(m, east, s, 1, .95, 1.2, lit)
    door(m, east, 7.2, .95, 1.95)
    pane(m, end, end.length*.5, 2.75, .7, .95, True)
    chimney(m, 1.2, 6.5, .75, .65, 5.8, 4)
    # Lean-to along the back of the house.
    top = [(2.1, -6.6, 3.55), (4.7, -6.6, 2.75), (4.7, 1.7, 2.75), (2.1, 1.7, 3.55)]
    m.quad(*top, ROOF)
    m.quad((4.7, -6.6, 2.63), (4.7, 1.7, 2.63), (4.7, 1.7, 2.75), (4.7, -6.6, 2.75), TRIM)
    w = m.wall((4.4, -6.6), (4.4, 1.7))
    w.panel(w.length/2, 0, w.length, 2.8, SIDING, 0)
    w.panel(w.length/2, 0, w.length, .32, STONE, .03)
    boards(m, w, .3, 2.6)
    for s, lit in ((2.2, 0), (3.7, 1), (5.2, 0)):
        pane(m, w, s, 1, .95, 1.2, lit)
    door(m, w, 7, .95, 1.95)
    # The stair head between the house and the rear wing.
    _, west, end = wing(m, (.6, 1.6), (.6, 4.4), (1.9, 5.1), (0, 6.25), (-2.3, 4.9), base=SIDING)
    pane(m, m.wall((2.6, 1.8), (2.6, 4.1)), 1.15, 3.75, .65, .75, True, cap=False)
    # The ell, set at an angle to the front.
    ux, uy = .574, -.819
    end = 3.6, -14
    front, _, gable = wing(m, (end[0]-7*ux, end[1]-7*uy), end, (5.17, 2.8), (1.85, 4.05), (0, 2.85))
    for s, lit in ((2., 1), (5.35, 0)):
        pane(m, front, s, .95, 1., 1.3, lit)
    door(m, front, 3.7, 1., 2.05)


def garden(m):
    strip(m, [(-26.6, 9.3), (-22, 6), (-19.5, 4.5), (-16.5, 3.7), (-3, 3.5)], 1.5, WALK)
    strip(m, [(-19.7, -14.4), (-12, -16.7), (-9, -16.4), (-6, -14.9), (1.6, -11.1)], 1.6, WALK)
    strip(m, [(-6.5, -15), (-4.2, -12.4), (-3.25, -8.8)], 1.3, WALK, .11)
    # Brick walk round the planting at the back.
    m.prism([(4.6, -5), (5.6, -5), (6.4, 0), (6.6, 4.5), (5.8, 6), (4.6, 6.4)], 0, .16, BED)
    strip(m, [(6.2, -5.2), (7, 0), (7.2, 4.6), (6.3, 6.6), (4.8, 7.2)], 1, WALK, .11)
    strip(m, [(4.6, 1.9), (7, 1.9)], .9, WALK, .18)
    m.prism([(-10.4, -9.3), (-4.8, -9.3), (-4.8, -8.4), (-10.4, -8.4)], 0, .14, BED)
    m.prism([(-1.7, -9.3), (-.4, -9.3), (-.4, -8.4), (-1.7, -8.4)], 0, .14, BED)
    shrubs = [(-9.6, -8.95, .5), (-8.2, -8.9, .42), (-6.8, -9, .48), (-5.4, -8.9, .4), (-1.1, -9, .5), (5.4, 3.4, .55), (5.2, .4, .5), (5.2, -2.4, .55), (5.3, 5.3, .45),
              (-11.4, -6, .5), (-11.4, -3.4, .55), (-11.4, -.6, .5), (-6, 5.6, .8), (-4.2, 6.6, .7), (-3.2, 8.6, .6), (-7.8, 5.2, .6)]
    for i, (x, y, r) in enumerate(shrubs):
        m.ellipsoid(x, y, r*.6, r*1.15, r, r*.85, LEAVES[i % 3], 7 if m.detail else 5, 4 if m.detail else 3, i)
    # The great linden by the front walk, with a bench round its foot.
    x, y = -3.4, -19.6
    m.prism(circle(x, y, 2.7, 14 if m.detail else 8), 0, .1, WALK)
    if m.detail:
        for i in range(8):
            a = tau*i/8
            c, s = cos(a), sin(a)
            m.box(x+1.6*c, y+1.6*s, .45, .5, 1.3, .07, TIMBER, a)
            m.box(x+1.32*c, y+1.32*s, .52, .07, 1.06, .5, TIMBER, a)
            m.box(x+1.7*c, y+1.7*s, .1, .1, .1, .36, TIMBER, a)
    # Drawn at about two thirds of its height, so that the front of the house can be seen.
    m.tree(x, y, .05, 13.5, "linden")
    for x, y, h, kind in ((-18.6, -4.4, 12.5, "maple"), (12.8, -5.8, 13, "maple"), (11.6, -12.6, 12.5, "oak"), (12.6, -18.2, 9.5, "maple"), (-8.9, 16, 5.6, "cherry")):
        m.tree(x, y, 0, h, kind)


def lights(m):
    m.light(-4.7, -9.3, 1.9, 4.5, "ffd08a")
    m.light(-2.6, -9.6, 3.4, 5, "ffe0b0")
    m.light(1.2, -11.5, 2.2, 4, "ffd08a")
    m.light(-3.2, 3.9, 2, 3.5, "ffd08a")


def build(m):
    house(m)
    wings(m)
    garden(m)
    lights(m)
