"""491 Post Street, the former First Congregational Church (1913-1915).

Metres, see source.json. +X runs east along Post Street and +Y toward the
street. The origin is on the Post Street sidewalk at the middle of the portico.
"""
from math import cos, pi, sin

from art import ashlar, edges, glass, metal, standing_seam, window

PLACE = dict(
    name="491 Post Street", at=[-122.4097479, 37.7880313], angle=9.2,
    group="building", order=125, anchor=[0, -10, 18], detail=52,
    view=[-3, -11, 7, 20.2, 59, 136],
    # Held inside the survey outline, including the notch around 430 Mason.
    replace=[[(-12.2, -40.8), (16.4, -40.8), (16.4, -2.4), (13.0, -2.4), (13.0, -.3),
              (-13.0, -.3), (-13.0, -2.4), (-16.8, -2.4), (-16.8, -38.4), (-12.2, -38.4)]])

W, E, S = -16.1, 16.05, -41.5
NOTCH_X, NOTCH_Y = -12.6, -39.3      # the hotel next door fills this corner
FRONT, CENTRE, BACK = -.95, -1.3, -3.4
PAV, PORCH = 12.7, 7.2
RECESS, BASE = -15.1, -15.5          # Mason Street arcade wall and plinth
R0, R1 = -33.8, -10.2                # arcade ends
FOOT, FLOOR, ORDER = -2.7, 1.07, 10.7

STONE = ashlar("dedad0")
PLAIN = "dedad0"
TRIM = "ebe7dd"
SHADE = "bdb8ad"
PARTY = "c6c2b8"
STEP = "85868a"
FRAME = "8f8c84"
DARK = metal("2a2c30")
PANE = glass("39444d")
ROOM = window("6d6a60")
WOOD = "6d3a2c"

# Wall line at the entablature, counterclockwise, and which edges stand free.
RING = [(NOTCH_X, S), (E, S), (E, BACK), (PAV, BACK), (PAV, FRONT), (PORCH, FRONT),
        (PORCH, CENTRE), (-PORCH, CENTRE), (-PORCH, FRONT), (-PAV, FRONT),
        (-PAV, BACK), (W, BACK), (W, NOTCH_Y), (NOTCH_X, NOTCH_Y)]
FREE = [0, .75] + [1]*10 + [0, 0]


def offset(d):
    """Push the rectilinear wall line out by d. Party edges only move inward."""
    n, out = len(RING), []
    for i, (x, y) in enumerate(RING):
        for j in (i-1, i):
            (ax, ay), (bx, by) = RING[j], RING[(j+1) % n]
            k = d*FREE[j] if d > 0 else d
            if abs(ay-by) < 1e-6:
                y = ay-k if bx > ax else ay+k
            else:
                x = ax+k if by > ay else ax-k
        out.append((x, y))
    return out


def pierced(w, z0, z1, holes, tint):
    """A wall with rectangular openings. Each hole is (centre, sill, width, height)."""
    m = w.model
    cuts = sorted({0, w.length} | {s+k*b/2 for s, _, b, _ in holes for k in (-1, 1)})
    for a, b in zip(cuts, cuts[1:]):
        mid, z = (a+b)/2, z0
        for s, sill, width, high in sorted(holes, key=lambda h: h[1]):
            if abs(mid-s) < width/2:
                m.quad(w.pt(a, z), w.pt(b, z), w.pt(b, sill), w.pt(a, sill), tint)
                z = sill+high
        m.quad(w.pt(a, z), w.pt(b, z), w.pt(b, z1), w.pt(a, z1), tint)


def reveal(w, s, z, width, high, depth, tint, back):
    """The sides and back of an opening."""
    m, a, b, t, d = w.model, s-width/2, s+width/2, z+high, -depth
    m.quad(w.pt(a, z), w.pt(a, z, d), w.pt(a, t, d), w.pt(a, t), tint)
    m.quad(w.pt(b, z, d), w.pt(b, z), w.pt(b, t), w.pt(b, t, d), tint)
    m.quad(w.pt(a, t, d), w.pt(b, t, d), w.pt(b, t), w.pt(a, t), tint)
    m.quad(w.pt(a, z), w.pt(b, z), w.pt(b, z, d), w.pt(a, z, d), tint)
    w.panel(s, z, width, high, back, d)


def tall_window(m, w, s, sill, width, high, on=False):
    """Rectangular leaded window with a sill, keystone and carved tablets."""
    reveal(w, s, sill, width, high, .4, PLAIN, ROOM if on else PANE)
    w.box(s, sill-.24, width+.6, .3, .24, TRIM, .1)
    if m.detail:
        bars = (0,) if width < 1.2 else (-width/6, width/6)
        for x in bars:
            w.panel(s+x, sill, .07, high, FRAME, -.35)
        w.panel(s, sill+high*.68, width, .13, FRAME, -.34)
        for x in (-1, 1):
            w.panel(s+x*(width/2+.13), sill, .2, high+.2, TRIM, .05)
        w.panel(s, sill+high, width+.46, .2, TRIM, .05)
        w.box(s, sill+high+.08, .34, .24, .8, TRIM, .1)
        if width > 1.2:
            for x in (-1, 1):
                w.panel(s+x*width*.33, sill+high+.36, width*.38, .4, SHADE, .05)


def arched_window(m, w, s, sill, width, high, on=False):
    n = 12 if m.detail else 6
    w.arch(s, sill, width+.66, high+.33, TRIM, .05, n)
    w.arch(s, sill, width, high, ROOM if on else PANE, .1, n)
    w.box(s, sill-.26, width+.9, .34, .26, TRIM, .14)
    if m.detail:
        spring = sill+high-width/2
        for x in (-width*.24, width*.24):
            w.panel(s+x, sill, .08, high-width*.13, FRAME, .14)
        w.panel(s, spring, width, .13, FRAME, .15)
        w.panel(s, sill+1.35, width*.48, .08, FRAME, .15)
        r = width*.27
        for i in range(6):
            a, b = pi*i/6, pi*(i+1)/6
            m.beam(w.pt(s+r*cos(a), spring+.1+r*sin(a), .15),
                   w.pt(s+r*cos(b), spring+.1+r*sin(b), .15), .045, FRAME, 3)
        w.box(s, sill+high-.08, .4, .32, .75, TRIM, .16)
        # Plain swags stand in for the carved garlands.
        for side in (-1, 1):
            pts = [(.35, .4), (.85, .08), (1.35, .4)]
            for p, q in zip(pts, pts[1:]):
                m.beam(w.pt(s+side*p[0], sill+high+p[1], .08),
                       w.pt(s+side*q[0], sill+high+q[1], .08), .1, SHADE, 4)


def column(m, x, y, r, half=False):
    """Giant fluted column. `half` keeps the side that faces west."""
    m.box(x, y, FLOOR, 2.5*r, 2.5*r, .16, TRIM, bottom=False)
    n = 20 if m.detail else 10

    def turn(z0, r0, z1, r1, tint, count=n, flute=0):
        """Drop the faces buried in the wall behind an attached column."""
        pts = [(cos(2*pi*i/count), sin(2*pi*i/count), 1-flute*(i % 2)) for i in range(count)]
        for (a, b, f), (c, d, g) in edges(pts):
            if half and a+c > .5:
                continue
            m.quad((x+r0*f*a, y+r0*f*b, z0), (x+r0*g*c, y+r0*g*d, z0),
                   (x+r1*g*c, y+r1*g*d, z1), (x+r1*f*a, y+r1*f*b, z1), tint)

    turn(FLOOR+.16, r*1.22, FLOOR+.46, r*1.04, TRIM)
    turn(FLOOR+.46, r, 9.48, r*.87, PLAIN, 36 if m.detail else 10, .09 if m.detail else 0)
    turn(9.48, r*.95, 10.5, r*1.2, TRIM)
    m.box(x, y, 10.5, 2.55*r, 2.55*r, .2, TRIM)
    if m.detail:
        for tier, (z, high, lean) in enumerate(((9.5, .42, .24), (9.84, .5, .34))):
            for i in range(8):
                a = 2*pi*(i+.5*tier)/8
                if half and cos(a) > .3:
                    continue
                k, q = r*.93, r*1.02+lean
                m.beam((x+k*cos(a), y+k*sin(a), z), (x+q*cos(a), y+q*sin(a), z+high),
                       .13, SHADE if tier == 0 else TRIM, 3, .07)
        for i in range(4):
            a = pi/4+i*pi/2
            if half and cos(a) > 0:
                continue
            m.ellipsoid(x+r*1.4*cos(a), y+r*1.4*sin(a), 10.36, .17, .17, .17, TRIM, 6, 4)


def entablature(m):
    if m.detail:
        line = [(0, 10.7), (0, 11.28), (.14, 11.34), (.14, 11.52), (0, 11.52), (0, 12.36),
                (.28, 12.4), (.28, 12.72), (.92, 12.78), (.98, 13.3), (1.25, 13.62),
                (1.25, 13.9), (.12, 14.05), (.12, 14.4), (.04, 14.48), (.04, 16.15),
                (.32, 16.32), (.32, 16.62), (.2, 16.75), (-.8, 16.75), (-.8, 15.2)]
    else:
        line = [(0, 10.7), (0, 12.4), (.28, 12.72), (.95, 12.78), (1.25, 13.62), (1.25, 13.9),
                (.06, 14.05), (.06, 16.2), (.32, 16.32), (.32, 16.75), (-.8, 16.75), (-.8, 15.2)]
    rings = [offset(d) for d, _ in line]
    for (a, (_, z)), (b, (_, t)) in zip(zip(rings, line), zip(rings[1:], line[1:])):
        m.sides(a, z, b, t, PARTY if t < z else TRIM if z >= 12.4 and t < 14.1 else PLAIN)
    # Stepped blocks over the giant order and the pavilion corners.
    front = m.wall((PORCH, CENTRE), (-PORCH, CENTRE))
    for x in (6.15, 2.05, -2.05, -6.15):
        front.box(PORCH-x, 14.05, 1.05, .3, 2.2, PLAIN, .08)
    for side in (-1, 1):
        for x in (7.75, 12.1):
            m.box(side*x, FRONT+.06, 14.05, .75, .3, 2.2, PLAIN)
    mason = m.wall((W, BACK), (W, NOTCH_Y))
    for y in (-3.95, -10.2, -33.8, -38.7):
        mason.box(BACK-y, 14.05, .8, .3, 2.2, PLAIN, .07)
    if m.detail:
        for x in (4.1, 0, -4.1):
            front.panel(PORCH-x, 14.75, 2.5, 1.1, SHADE, .07)
            front.panel(PORCH-x, 14.83, 2.34, .94, PLAIN, .1)
        for side in (-1, 1):
            m.wall((side*9.93+1.55, FRONT), (side*9.93-1.55, FRONT)).panel(
                1.55, 14.7, 2.9, 1.15, TRIM, .09)
        # Dentils on the two street sides.
        for a, b in list(edges(offset(.28)))[2:12]:
            w = m.wall(a, b)
            n = int(w.length/.52)
            for i in range(n):
                s = (i+.5)*w.length/n
                l, r = s-.13, s+.13
                m.quad(w.pt(l, 12.42, .2), w.pt(r, 12.42, .2), w.pt(r, 12.74, .2),
                       w.pt(l, 12.74, .2), TRIM)
                m.quad(w.pt(l, 12.42), w.pt(l, 12.42, .2), w.pt(l, 12.74, .2), w.pt(l, 12.74), SHADE)
                m.quad(w.pt(r, 12.42, .2), w.pt(r, 12.42), w.pt(r, 12.74), w.pt(r, 12.74, .2), SHADE)
    # The long frieze tablet and its two roundels stay blank.
    front.panel(PORCH, 11.62, 10.6, .66, SHADE, .05)
    front.panel(PORCH, 11.69, 10.44, .52, TRIM, .08)
    if m.detail:
        for x in (-6.2, 6.2):
            c = front.pt(PORCH+x, 11.95, .08)
            pts = [front.pt(PORCH+x+.3*cos(pi*i/6), 11.95+.3*sin(pi*i/6), .08) for i in range(12)]
            for p, q in edges(pts):
                m.tri(c, p, q, SHADE)


def pavilion(m, side):
    """End pavilion on Post Street with a pedimented side door."""
    x0, x1 = (PORCH, PAV) if side > 0 else (-PAV, -PORCH)
    w = m.wall((x1, FRONT), (x0, FRONT))
    mid = w.length/2
    pierced(w, FOOT, ORDER, [(mid, .45, 2.0, 3.7), (mid, 5.5, 2.0, 4.15)], STONE)
    reveal(w, mid, .45, 2.0, 3.7, 1.7, PLAIN, WOOD)
    tall_window(m, w, mid, 5.5, 2.0, 4.15, side < 0)
    if m.detail:
        for i in range(3):
            w.box(mid, .45, 1.98, 1.7-.42*(i+1), .2*(i+1), STEP, -.85-.21*(i+1))
        w.panel(mid, 1.07, .06, 3.0, DARK, -1.66)
        for x in (-1.16, 1.16):
            w.box(mid+x, .45, .3, .2, 3.8, TRIM, .06)
    # Door entablature and shallow triangular pediment.
    w.box(mid, 4.2, 2.9, .36, .42, TRIM, .12)
    a, b, h = mid-1.62, mid+1.62, .5
    m.tri(w.pt(a, 4.62, h), w.pt(b, 4.62, h), w.pt(mid, 5.28, h), TRIM)
    m.quad(w.pt(b, 4.62, h), w.pt(b, 4.62), w.pt(mid, 5.28), w.pt(mid, 5.28, h), TRIM)
    m.quad(w.pt(a, 4.62), w.pt(a, 4.62, h), w.pt(mid, 5.28, h), w.pt(mid, 5.28), TRIM)
    m.quad(w.pt(a, 4.62), w.pt(b, 4.62), w.pt(b, 4.62, h), w.pt(a, 4.62, h), SHADE)
    # Return walls to the porch and to the lower wing.
    inner = m.wall((x0, FRONT), (x0, BACK)) if side > 0 else m.wall((x1, BACK), (x1, FRONT))
    outer = m.wall((x1, BACK), (x1, FRONT)) if side > 0 else m.wall((x0, FRONT), (x0, BACK))
    inner.panel(inner.length/2, FOOT, inner.length, ORDER-FOOT, STONE, 0)
    slot = outer.length/2
    pierced(outer, FOOT, ORDER, [(slot, 5.3, .8, 4.1)], STONE)
    tall_window(m, outer, slot, 5.3, .8, 4.1)
    # Outer corner wing, set back behind the pavilion.
    wing = m.wall((E, BACK), (PAV, BACK)) if side > 0 else m.wall((-PAV, BACK), (W, BACK))
    c = wing.length/2
    pierced(wing, FOOT, ORDER, [(c, 5.3, 1.5, 4.1)], STONE)
    tall_window(m, wing, c, 5.3, 1.5, 4.1)
    for wall in (w, outer, wing):
        if wall is w:
            for s, width in ((.87, 1.74), (w.length-.87, 1.74)):
                wall.box(s, FOOT, width, .2, FLOOR-FOOT, TRIM, .06)
        else:
            wall.box(wall.length/2, FOOT, wall.length, .2, FLOOR-FOOT, TRIM, .06)
    # Blank notice cabinet beside the porch.
    s = w.length-.85 if side > 0 else .85
    w.box(s, 1.95, .85, .14, 1.45, DARK, .08)
    if m.detail:
        w.panel(s, 2.07, .66, 1.18, "596168", .17)


def porch(m):
    w = m.wall((PORCH, BACK), (-PORCH, BACK))
    w.panel(PORCH, FOOT, 2*PORCH, ORDER-FOOT, STONE, 0)
    m.quad((-PORCH, BACK, ORDER), (PORCH, BACK, ORDER), (PORCH, CENTRE, ORDER),
           (-PORCH, CENTRE, ORDER), SHADE)
    for i, x in enumerate((4.1, 0, -4.1)):
        s = PORCH-x
        w.box(s, FLOOR, 2.3, .16, 2.95, TRIM, .06)
        w.panel(s, FLOOR, 1.75, 2.65, WOOD, .17)
        arched_window(m, w, s, 5.0, 2.35, 4.45, i == 1)
        if m.detail:
            w.panel(s, FLOOR, .06, 2.65, DARK, .2)
            for a in (-.45, .45):
                for z in (1.3, 2.15, 2.95):
                    w.panel(s+a, z, .56, .62, "7d4636", .2)
    for x in (6.15, 2.05, -2.05, -6.15):
        m.box(x, -1.87, FOOT, 1.5, 1.6, FLOOR-FOOT, TRIM, bottom=False)
        column(m, x, -1.87, .6)
        w.box(PORCH-x, FLOOR, .95, .24, 8.45, PLAIN, .12)
        w.box(PORCH-x, 9.52, 1.15, .4, 1.18, TRIM, .2)
        if m.detail:
            for j in range(4):
                w.panel(PORCH-x-.3+j*.2, 1.8, .07, 7.5, SHADE, .26)
    # Landing, inner flight between the pedestals and the broad lower steps.
    m.box(0, (BACK-2.2)/2, FOOT, 2*PORCH, -2.2-BACK, FLOOR-FOOT, STEP, bottom=False)
    steps = [(-1.0, .6), (-1.4, .76), (-1.8, .92)] if m.detail else [(-1.4, .76)]
    for y, z in steps:
        m.box(0, (y-2.2)/2, 0, 2*PORCH, y+2.2, z, STEP, bottom=False)
    for y, z in ((.5, .15), (.15, .3), (-.2, .45)):
        m.box(0, (y-1.2)/2, FOOT, 22.6, y+1.2, z-FOOT, STEP, bottom=False)
    for x in (-4.1, 4.1):
        m.light(x, -2.3, 3.7, 4.5, "ffc888")


def mason(m):
    """Mason Street arcade: five arches between attached columns."""
    for y0, y1 in ((BACK, R1), (R0, NOTCH_Y)):
        w = m.wall((W, y0), (W, y1))
        north = y0 == BACK
        s = w.length/2-(0 if north else .35)
        holes = [(s, 5.5, 1.9, 4.1)]
        if not north:
            holes.append((w.length-1.25, -1.45, 1.6, 2.7))
        pierced(w, FOOT, ORDER, holes, STONE)
        tall_window(m, w, *holes[0])
        if north:
            w.box(s, FOOT, w.length, .2, FLOOR-FOOT, TRIM, .06)
        else:
            reveal(w, *holes[1][:4], .45, PLAIN, WOOD)
            w.box(1.6, FOOT, 3.2, .2, FLOOR-FOOT, TRIM, .06)
        if m.detail:
            w.panel(s if north else 1.6, 1.9, 1.9, 2.3, TRIM, .04)
            w.panel(s if north else 1.6, 2.0, 1.7, 2.1, PLAIN, .07)
            if not north:
                w.panel(holes[1][0], -1.45, .06, 2.7, DARK, -.41)
    # The recess and its lower plinth.
    m.quad((W, R1, FOOT), (BASE, R1, FOOT), (BASE, R1, ORDER), (W, R1, ORDER), PLAIN)
    m.quad((BASE, R1, FLOOR), (RECESS, R1, FLOOR), (RECESS, R1, ORDER), (BASE, R1, ORDER), PLAIN)
    m.quad((BASE, R0, FOOT), (W, R0, FOOT), (W, R0, ORDER), (BASE, R0, ORDER), PLAIN)
    m.quad((RECESS, R0, FLOOR), (BASE, R0, FLOOR), (BASE, R0, ORDER), (RECESS, R0, ORDER), PLAIN)
    low = m.wall((BASE, R1), (BASE, R0))
    low.panel(low.length/2, FOOT, low.length, FLOOR-FOOT, PLAIN, 0)
    m.quad((BASE, R0, FLOOR), (RECESS, R0, FLOOR), (RECESS, R1, FLOOR), (BASE, R1, FLOOR), TRIM)
    m.quad((W, R1, ORDER), (RECESS, R1, ORDER), (RECESS, R0, ORDER), (W, R0, ORDER), SHADE)
    w = m.wall((RECESS, R1), (RECESS, R0))
    w.panel(w.length/2, FLOOR, w.length, ORDER-FLOOR, STONE, 0)
    posts = (-14.9, -19.6, -24.5, -29.4)
    stops = (R1,)+posts+(R0,)
    for i, (a, b) in enumerate(zip(stops, stops[1:])):
        s = R1-(a+b)/2
        arched_window(m, w, s, 4.7, 2.45, 4.75, i in (1, 4))
        w.box(s, 1.45, 2.5, .16, 2.4, TRIM, .04)
        w.panel(s, 1.6, 2.1, 2.1, PANE, .15)
        if m.detail:
            w.panel(s, 1.6, .08, 2.1, FRAME, .18)
            low.panel(R1-(a+b)/2, -.75, 2.4, 1.4, SHADE, .04)
            low.panel(R1-(a+b)/2, -.67, 2.24, 1.24, PLAIN, .07)
    for y in posts:
        m.box((W+BASE)/2+.1, y, FOOT, .8, 1.4, FLOOR-FOOT, TRIM, bottom=False)
        column(m, -15.5, y, .54, True)


def roof(m):
    low, mid, high = 15.2, 18.0, 20.35
    a = [(-14.9, -38.3), (15.0, -38.3), (15.0, -4.3), (-14.9, -4.3)]
    c = [(-1.8, -27.7), (1.8, -27.7), (1.8, -16.1), (-1.8, -16.1)]
    t = (mid-low)/(high-low)
    b = [(p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t) for p, q in zip(a, c)]
    m.cap(offset(-.8), low, "b9b8b2", [a])
    m.sides(a, low, b, mid, "bab9b4")
    m.sides(b, mid, c, high, "85888b")
    m.cap(c, high, "85888b")
    # Long ridge monitor.
    m.box(0, -21.95, high-.35, 3.2, 11.0, 21.95-high+.35, "a69a90", top="b8aaa0", bottom=False)
    if m.detail:
        for x in (-1.6, 1.6):
            w = m.wall((x, -16.7), (x, -27.2)) if x < 0 else m.wall((x, -27.2), (x, -16.7))
            for i in range(6):
                w.panel(.88+i*1.75, 20.75, 1.35, .75, "6e7275", .04)
    m.column(-12.9, -34.4, low, .42, 2.15, metal("a6a9aa"), 10)
    m.column(-12.9, -34.4, 17.3, .62, .35, metal("b9bcbc"), 10)
    m.column(9.4, -34.0, 16.6, .3, 1.2, metal("a6a9aa"), 8)


def build(m):
    # Plain party walls to the east and south.
    for a, b in ((0, 1), (1, 2), (12, 13), (13, 0)):
        m.quad((*RING[a], FOOT), (*RING[b], FOOT), (*RING[b], ORDER), (*RING[a], ORDER), PARTY)
    for side in (-1, 1):
        pavilion(m, side)
    porch(m)
    mason(m)
    entablature(m)
    roof(m)
    # A blank banner hangs from two arms on the west pavilion.
    m.box(-7.75, FRONT+.62, 5.3, .06, .95, 5.5, "24252b")
    for z in (5.25, 10.8):
        m.beam((-7.75, FRONT, z), (-7.75, FRONT+1.15, z), .045, DARK, 4)
