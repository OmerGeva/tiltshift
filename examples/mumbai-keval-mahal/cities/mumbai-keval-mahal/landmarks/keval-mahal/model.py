"""Keval Mahal, a sea-facing Art Deco apartment block on Marine Drive, Mumbai.

Local -Y is the west front. +X runs south along the promenade.
"""
from math import cos, hypot, pi, sin, tau

from art import circle, glass, metal, rectangle, warm

PLACE = dict(name="Keval Mahal", at=[72.8246819, 18.93760036], angle=-92.52,
             group="attraction", view=[0, -3, 10.5, 19.55, 60, 58], detail=52,
             replace=[[-15.5, -17.3, 15.5, 17.3]],
             lot=dict(ground=[-15.7, -21, 15.7, 17.5], surface="plaza"))

CREAM = "efdca6"
PALE = "f6e8bd"
SHADE = "dcc58c"
BAND = "b9603f"
GRILLE = "8d4a35"
WHITE = "ebe7de"
ROOF = "b9ad97"
PAVING = "aaa294"
DARK = glass("2b3437")
SMOKE = glass("4a4a45")
TEAL = glass("86a6a3")
SKY = glass("7196ae")
LIT = warm("ab8a58")
FRAME = metal("6d655b")
STEEL = metal("b9c0c1")
UNIT = "d6d5cd"
LEAF = "56713c"

GROUND = 3.55         # underside of the first balcony band
STOREY = 3.35
BANDS = [GROUND + i*STOREY for i in range(6)]
TOP = BANDS[5]        # main roof band
DECK = TOP + .34
RAIL = 1.2            # balcony parapet above its band

FRONT, SIDE = -17.2, 15.4
BODY = [(-13.9, -15.2), (-9.1, -15.2), (-9.1, -16.3), (-4.8, -16.3), (-4.8, -15.3),
        (4.8, -15.3), (4.8, -16.3), (9.1, -16.3), (9.1, -15.2), (13.9, -15.2),
        (13.9, 17), (-13.9, 17)]


def arc(x, y, r, start, stop, n):
    return [(x+r*cos(start+(stop-start)*i/n), y+r*sin(start+(stop-start)*i/n)) for i in range(n+1)]


def mirror(path):
    return [(-x, y) for x, y in path[::-1]]


def outlines(n):
    """Counterclockwise projecting balconies. Rounded toward the window bays, square at the street corner."""
    r = .9
    corner = arc(9.1+r, FRONT+r, r, pi, 1.5*pi, n) + [(SIDE, FRONT), (SIDE, -11.2), (13.9, -11.2)]
    centre = arc(-4.8+r, FRONT+r, r, pi, 1.5*pi, n) + arc(4.8-r, FRONT+r, r, 1.5*pi, 2*pi, n)
    q = 1.1
    sides = [[(13.9, a)] + arc(SIDE-q, a+q, q, -pi/2, 0, n) + arc(SIDE-q, b-q, q, 0, pi/2, n) + [(13.9, b)]
             for a, b in ((-8.7, -2.5), (1.5, 7.9))]
    return corner, centre, sides


def grow(path, d):
    """Offset an open counterclockwise path outward."""
    out = []
    for i, p in enumerate(path):
        normals = []
        for a, b in ((path[i-1], p) if i else (p, path[1]), (p, path[i+1]) if i+1 < len(path) else (path[-2], p)):
            l = hypot(b[0]-a[0], b[1]-a[1])
            normals.append(((b[1]-a[1])/l, (a[0]-b[0])/l))
        (a, b), (c, e) = normals
        k = d/(1+a*c+b*e)
        out.append((p[0]+(a+c)*k, p[1]+(b+e)*k))
    return out


def plate(m, corner, centre, sides, z, h, d=.1):
    """The terracotta edge runs round the whole front as one continuous slab."""
    ring = (grow(mirror(corner), d) + grow(centre, d) + grow(corner, d))
    for s in sides:
        ring += grow(s, d)
    ring += [(13.9+d, 17+d), (-13.9-d, 17+d)]
    for s in sides[::-1]:
        ring += grow(mirror(s), d)
    m.sides(ring, z, ring, z+h, BAND)
    m.cap(ring, z+h, CREAM)
    m.cap(ring[::-1], z, SHADE)


def parapet(m, path, z, h=RAIL):
    """Thin balcony wall with a real inner face."""
    inner = grow(path, -.16)
    for i in range(len(path)-1):
        a, b, c, d = path[i], path[i+1], inner[i+1], inner[i]
        m.quad((*a, z), (*b, z), (*b, z+h), (*a, z+h), CREAM)
        m.quad((*c, z), (*d, z), (*d, z+h), (*c, z+h), SHADE)
        m.quad((*a, z+h), (*b, z+h), (*c, z+h), (*d, z+h), PALE)


def disc(m, wall, s, z, r, tint, out, n):
    p = [wall.pt(s+r*cos(tau*i/n), z+r*sin(tau*i/n), out) for i in range(n)]
    for i in range(1, n-1):
        m.tri(p[0], p[i], p[i+1], tint)


def porthole(m, wall, s, z):
    disc(m, wall, s, z, .27, GRILLE, .035, 10 if m.detail else 4)
    if m.detail:
        disc(m, wall, s, z, .1, PALE, .075, 6)
        for w, h in ((.5, .045), (.045, .5)):
            wall.panel(s, z-h/2, w, h, PALE, .06)


def lattice(m, wall, s, z, w=.86):
    wall.panel(s, z-.2, w, .4, GRILLE, .035)
    if m.detail:
        n = round(w/.29)
        for i in range(n):
            disc(m, wall, s+(i+.5-n/2)*w/n, z, .115, PALE, .06, 6)
            disc(m, wall, s+(i+.5-n/2)*w/n, z, .065, GRILLE, .08, 6)


def ornament(m, z):
    """Alternating portholes and pierced panels. Same order on every balcony."""
    y = z+.72
    w = m.wall((-SIDE, FRONT), (SIDE, FRONT))
    for sign in (-1, 1):
        for x, kind in ((10.5, 0), (11.9, 1), (13.3, 0), (14.75, 1), (1.45, 0), (2.7, 1), (3.75, 0)):
            (lattice if kind else porthole)(m, w, SIDE+sign*x, y)
    south = m.wall((SIDE, FRONT), (SIDE, -11.2))
    north = m.wall((-SIDE, -11.2), (-SIDE, FRONT))
    lattice(m, south, .65, y)
    lattice(m, north, north.length-.65, y)


def glaze(m, path, z, h, tint, lit=(), panes=5):
    """Enclosed balcony. Lit panes are the same at both scales."""
    path = grow(path, -.07)
    k = 0
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        w.panel(w.length/2, z, w.length, h, tint, 0)
        if w.length < 1.2:
            continue
        n = max(2, round(w.length/1.18)) if panes else 1
        for i in range(n):
            if k in lit:
                w.panel((i+.5)*w.length/n, z+.1, w.length/n-.12, h-.2, LIT, .03)
            k += 1
        if m.detail:
            for i in range(n+1):
                w.panel(min(max(i*w.length/n, .04), w.length-.04), z, .08, h, FRAME, .055)
            for q in (z, z+h-.09):
                w.panel(w.length/2, q, w.length, .09, FRAME, .07)


def casement(m, wall, s, z, w, h, tint=DARK, n=3, out=.05):
    if m.detail:
        wall.panel(s, z-.09, w+.2, h+.18, WHITE, out)
    wall.panel(s, z, w, h, tint, out+.035)
    if m.detail:
        for i in range(1, n):
            wall.panel(s-w/2+i*w/n, z, .08, h, WHITE, out+.07)
        wall.panel(s, z+h*.72, w, .08, WHITE, out+.085)


def cooler(m, wall, s, z):
    wall.box(s, z, .9, .36, .66, UNIT, .24)
    disc(m, wall, s-.12, z+.33, .24, "4e5454", .45, 8)


def front(m, corner, centre):
    south, north = corner, mirror(corner)
    cut = len(centre)//2
    left = centre[:cut] + [(-.62, FRONT)]
    right = [(.62, FRONT)] + centre[cut:]
    # Level: north corner, north centre, south centre, south corner. None is an open balcony.
    plan = [
        (SMOKE, SKY, SMOKE, TEAL),
        (SMOKE, DARK, TEAL, TEAL),
        (None, SKY, None, None),
        (None, None, None, None),
        (TEAL, TEAL, SMOKE, SMOKE),
    ]
    lights = {(0, 2): (1,), (0, 3): (4, 6), (1, 0): (8,), (1, 3): (1,), (2, 1): (0,), (4, 0): (6,), (4, 2): (2,)}
    face = m.wall((-SIDE, 0), (SIDE, 0))
    for f, z in enumerate(BANDS[:5]):
        base = z+.34
        rail = RAIL-.1
        for p in (north, centre, south):
            parapet(m, p, base, rail)
        glass_z, height = base+rail, STOREY-.34-rail
        for j, (p, tint) in enumerate(zip((north, left, right, south), plan[f])):
            if tint:
                glaze(m, p, glass_z, height, tint, lights.get((f, j), ()))
        if f < 4:
            ornament(m, z)
        # The shared pier binds the two centre balconies into one bay.
        m.box(0, -16.2, base+.01, 1.24, 1.94, STOREY-.35, CREAM, top=False, bottom=False)
        for j, x in enumerate((-6.95, 6.95)):
            wall = m.wall((-9.1, -16.3), (-4.8, -16.3)) if x < 0 else m.wall((4.8, -16.3), (9.1, -16.3))
            tint = LIT if (f, j) in ((1, 1), (3, 0)) else (TEAL if f == 4 and not j else DARK)
            casement(m, wall, wall.length/2, base+.95, 2.3, 1.72, tint)
            if m.detail and (f, j) in ((0, 0), (0, 1), (1, 0), (1, 1), (2, 0)):
                cooler(m, wall, wall.length-.75 if j == 0 else .75, base+.12)
        for j, (a, b, s) in enumerate((((-13.9, -15.2), (-9.1, -15.2), 2.5), ((-4.8, -15.3), (4.8, -15.3), 2.5),
                                      ((-4.8, -15.3), (4.8, -15.3), 7.1), ((9.1, -15.2), (13.9, -15.2), 2.3))):
            if plan[f][j] is None:
                wall = m.wall(a, b)
                casement(m, wall, s, base+.75, 2.1, 1.75, LIT if (f, j) in ((2, 3), (3, 1)) else DARK)
    # Garden flat: broad timber window and door groups below the first balcony.
    for x, w, n in ((-11.6, 2.4, 3), (-6.95, 2.4, 3), (-2.55, 3.8, 5), (2.55, 3.8, 5), (6.95, 2.4, 3), (11.6, 2.4, 3)):
        y = -15.2 if abs(x) > 9 else -16.3 if abs(x) > 4.8 else -15.3
        wall = m.wall((-SIDE, y), (SIDE, y))
        casement(m, wall, SIDE+x, .95, w, 2.05, LIT if x == 6.95 else DARK, n)
        if m.detail and abs(x) < 3:
            wall.panel(SIDE+x, .2, 1.3, 2.25, GRILLE, .15)
            for r in (.3, .5):
                disc(m, wall, SIDE+x, 1.55, r, WHITE if r > .4 else GRILLE, .18 if r > .4 else .21, 10)
    if m.detail:
        # A blank plaster panel marks the entrance bay. No lettering.
        face = m.wall((-SIDE, FRONT), (SIDE, FRONT))
        face.panel(SIDE, GROUND+.43, 4.2, .4, PALE, .025)


def flanks(m, sides):
    south = m.wall((13.9, -15.2), (13.9, 17))
    north = m.wall((-13.9, 17), (-13.9, -15.2))
    back = m.wall((13.9, 17), (-13.9, 17))
    for f, z in enumerate(BANDS[:5]):
        base = z+.34
        for j, p in enumerate(sides):
            for k, path in enumerate((p, mirror(p))):
                parapet(m, path, base, RAIL-.1)
                if (f, j) in ((0, 0), (1, 0), (1, 1)):
                    glaze(m, path, base+1.1, STOREY-1.44, SMOKE, (2,) if (f, j, k) == (1, 0, 0) else ())
                else:
                    wall = south if k == 0 else north
                    for u, y in enumerate((p[0][1]+1.6, p[-1][1]-1.6)):
                        s = y+15.2 if k == 0 else 17-y
                        casement(m, wall, s, base+.75, 1.25, 1.75, LIT if (f*5+j*3+k*7+u*4) % 13 == 2 else DARK, 2)
    for f in range(6):
        z = .95 if f == 0 else BANDS[f-1]+1.25
        for k, wall in enumerate((south, north)):
            for i, y in enumerate((-13.2, -10.1, -.5, 10.6, 14.4)):
                if i == 0 and f in (1, 2, 5):
                    continue              # behind the glazed corner
                s = y+15.2 if k == 0 else 17-y
                tint = LIT if (f*7+i*3+k*5) % 19 == 4 else DARK
                if i == 1:
                    # Small arched stair and bathroom lights beside the corner balcony.
                    if m.detail:
                        wall.arch(s, z+.1, .95, 1.5, WHITE, .05, 6)
                    wall.arch(s, z+.18, .73, 1.28, tint, .09, 6 if m.detail else 3)
                elif i == 2:
                    casement(m, wall, s, z-.35, 1.3, 2.3, tint, 2)
                else:
                    casement(m, wall, s, z, 1.6, 1.65, tint, 2)
            if f == 0:
                for y in (-5.6, 4.7):
                    casement(m, wall, y+15.2 if k == 0 else 17-y, z, 1.8, 1.65, DARK, 2)
        for i in range(6):
            tint = LIT if (f*5+i*4) % 17 == 3 else DARK
            casement(m, back, 2.4+i*4.6, z, 1.55, 1.65, tint, 2)
    if m.detail:
        for wall, side in ((south, 1), (north, -1)):
            for y in (-10.95, -9.1, 8.3):
                m.beam((side*14.1, y, .2), (side*14.1, y, TOP+1.6), .075, CREAM, 5)


def globe(m, x, y, z):
    m.column(x, y, z, .07, .16, WHITE, 5)
    m.ellipsoid(x, y, z+.3, .19, .19, .19, WHITE, 6, 4)


def pavilion(m, side):
    """One half of the split turret: a rounded canopy on paired columns."""
    y, r = -15.05, 2.35
    ring = [(1.75, y-r)] + arc(4.8, y, r, -pi/2, pi/2, 12 if m.detail else 6) + [(1.75, y+r)]
    if side < 0:
        ring = mirror(ring)
    z = DECK+3.12
    m.sides(ring, z, ring, z+.3, BAND)
    m.cap(ring, z+.3, PALE)
    m.cap(ring[::-1], z, CREAM)
    for q in (-16.55, -13.55):
        for x in (2.35, 2.78, 4.32, 4.75):
            m.column(side*x, q, DECK+1.2, .16, 1.92, PALE, 8 if m.detail else 4, cap=False)
            if m.detail:
                for h in (1.2, 2.78):
                    m.column(side*x, q, DECK+h, .21, .13, CREAM, 8)
    # Solid cream base of the viewing gallery.
    m.box(side*3.4, -16.55, DECK, 3, .5, 1.2, CREAM, bottom=False)
    m.box(side*3.4, -13.55, DECK, 3, .4, 1.0, CREAM, bottom=False)
    if m.detail:
        m.box(side*3.4, -16.55, DECK+1.2, 3.1, .58, .07, BAND)


def roof(m, corner):
    # Low walls and glass rails step away from the turret.
    m.box(0, -15.05, DECK, 3.6, 3.5, 3.55, CREAM, top=False, bottom=False)
    m.box(0, -15.05, DECK+3.55, 4.5, 4.4, .32, BAND, top=PALE)
    for a, b in (((-1.8, -16.8), (1.8, -16.8)), ((1.8, -13.3), (-1.8, -13.3))):
        w = m.wall(a, b)
        disc(m, w, 1.8, DECK+2.35, .66, BAND, .035, 16 if m.detail else 8)
        disc(m, w, 1.8, DECK+2.35, .55, "46382e", .06, 16 if m.detail else 8)
    for side in (-1, 1):
        pavilion(m, side)
        m.box(side*6.95, -16.2, DECK, 4.1, .24, .62, CREAM, bottom=False)
        for x in (9.05, 14.7):
            m.box(side*x, -16.35, DECK, .36, .36, 1.2, CREAM, bottom=False)
            if m.detail:
                globe(m, side*x, -16.35, DECK+1.2)
        # Glazed terrace guard, kept visible in the overview as its top rail.
        rails = [((5.1, -16.2), (8.85, -16.2), .62), ((9.25, -16.35), (14.5, -16.35), 0), ((14.7, -16.15), (14.7, -11.3), 0)]
        for a, b, low in rails:
            m.wire((side*a[0], a[1], DECK+1.05), (side*b[0], b[1], DECK+1.05), .035, STEEL)
            if m.detail:
                n = max(2, round(hypot(b[0]-a[0], b[1]-a[1])/1.5))
                for i in range(n+1):
                    x, y = (side*(a[0]+(b[0]-a[0])*i/n), a[1]+(b[1]-a[1])*i/n)
                    m.wire((x, y, DECK+low), (x, y, DECK+1.05), .028, STEEL)
        # Solid parapet of the plain rear block.
        m.box(side*13.78, 2.85, DECK, .28, 28.3, .9, CREAM, bottom=False)
        if m.detail:
            m.box(side*13.78, 2.85, DECK+.9, .4, 28.42, .09, BAND)
    m.box(0, 16.86, DECK, 27.28, .28, .9, CREAM, bottom=False)
    if m.detail:
        m.box(0, 16.86, DECK+.9, 27.16, .4, .09, BAND)
    m.quad((-13.62, -12.9, DECK+.045), (13.62, -12.9, DECK+.045), (13.62, 16.7, DECK+.045), (-13.62, 16.7, DECK+.045), ROOF)
    # The south stair head seen from the street, with its broad flat hood.
    m.box(11.6, -.5, DECK+.05, 4.4, 4.3, 2.35, CREAM, top=False, bottom=False)
    m.box(11.6, -.5, DECK+2.4, 6.3, 6, .3, BAND, top=PALE)
    w = m.wall((13.8, -2.65), (13.8, 1.65))
    casement(m, w, 2.15, DECK+1.35, 2.4, .7, DARK, 3)
    if m.detail:
        w = m.wall((9.4, 1.65), (9.4, -2.65))
        w.panel(2.15, DECK+.08, 1.1, 2.05, GRILLE, .05)
    # Three condensers on the band north of the turret, and the vent stacks.
    for x in (-4.1, -2.9, -1.7):
        m.box(x, -17.02, DECK+.02, .9, .34, .68, UNIT, bottom=False)
        if m.detail:
            disc(m, m.wall((x-.45, -17.19), (x+.45, -17.19)), .33, DECK+.36, .24, "4e5454", .03, 8)
    for y in (-10.6, -9.9):
        m.beam((13.3, y, DECK), (13.3, y, DECK+2.1), .1, PALE, 5)
    m.wire((-1.2, -14.2, DECK+3.87), (-1.2, -14.2, DECK+5.1), .03, STEEL)
    if m.detail:
        for h in (4.5, 4.8, 5.05):
            m.wire((-1.8, -14.2, DECK+h), (-.6, -14.2, DECK+h), .022, STEEL)


def garden(m):
    """Private forecourt only. The promenade pavement belongs to the live map."""
    y = -20.55
    for a, b in ((-15.5, -9.2), (-7, 7), (9.2, 15.5)):
        x, w = (a+b)/2, b-a
        m.box(x, y, 0, w, .26, .95, WHITE, bottom=False)
        m.box(x, y, .95, w, .36, .1, BAND, bottom=False)
        n = 3 if w > 10 else 2
        for i in range(n):
            q = a+.25+(w-.5)*i/(n-1)
            m.box(q, y, 0, .48, .48, 1.35, WHITE, top=BAND, bottom=False)
            if m.detail:
                globe(m, q, y, 1.35)
        m.box(x, -19.6, 0, w-.8, 1.1, .3, "6d7449", bottom=False)
    for x in (-12.6, 12.4):
        m.tree(x, -19.5, .1, 3.9)
    if m.detail:
        for i, x in enumerate((-5.8, -3.6, -1.1, 1.5, 3.4, 5.9)):
            m.ellipsoid(x, -19.6, .62, .62, .48, .45+.09*(i % 3), LEAF, 6, 4)


def build(m):
    corner, centre, sides = outlines(4 if m.detail else 2)
    m.sides(BODY, 0, BODY, TOP, CREAM)
    for z in BANDS:
        plate(m, corner, centre, sides, z, .34)
    front(m, corner, centre)
    flanks(m, sides)
    roof(m, corner)
    garden(m)
    if m.detail:
        # Terracotta plinth at grade.
        for w in m.walls(BODY):
            w.panel(w.length/2, 0, w.length, .32, BAND, .04)
    m.light(0, -18.2, 2.3, 5.5, "ffd093")
    m.light(0, -17.4, DECK+2.2, 5, "ffd7a0")
