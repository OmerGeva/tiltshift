"""Zaver Mahal, 66 Marine Drive, Mumbai. Art Deco flats by P. C. Dastur.

The sea and Marine Drive are on the negative Y side, so +X runs south.
The ground envelope is approximate. Every height is an estimate.
"""
from math import cos, hypot, pi, sin, tau

from shapely.geometry import Polygon
from shapely.ops import unary_union

from art import ashlar, clear_glass, glass, metal, warm

PLACE = dict(
    name="Zaver Mahal",
    at=[72.82465903, 18.93836931],
    angle=-90.74,
    group="attraction",
    view=[0, -4, 10.5, 19.4, 62, 119],
    detail=60,
    replace=[[-16.43, -17.26, 16.43, 17.26]],
    lot=dict(ground=[-18.1, -21.2, 18.1, 18.3], surface="plaza"),
)

WHITE = "efe9da"
LIP = "f8f4e8"
LINE = "c5bca8"
SHADE = "d8d0bd"
BASE = ashlar("e4dcc8")
DECK = "bdb8ac"
FRAME = "f1efe6"
TIMBER = "8f8271"
IRON = metal("4b4a46")
PANES = [glass("587b74"), glass("6c918a"), glass("4a6662"), glass("7d9d97")]
DARK = glass("34423f")
LAMP = warm("7c9088")
RAIL = clear_glass("a9d3df")

GROUND, STOREY, FLOORS = 3.6, 3.4, 5
ROOF = GROUND + STOREY * FLOORS             # 20.6
SILL, HEAD = 1.18, 3.02
CX, CY = 15.23, 16.0                        # core walls behind the balconies
CORE = [(-CX, -CY), (CX, -CY), (CX, 17.26), (-CX, 17.26)]
MIDDLE = -1.8                               # axis of the turret and middle bay


def rounded(points, n):
    """A path with (x, y, radius) corners."""
    out = []
    for i, (x, y, r) in enumerate(points):
        if not r:
            out.append((x, y))
            continue
        def toward(q):
            d = hypot(q[0]-x, q[1]-y)
            return (q[0]-x)/d, (q[1]-y)/d
        a, b = toward(points[i-1]), toward(points[i+1])
        cx, cy = x+(a[0]+b[0])*r, y+(a[1]+b[1])*r
        steps = max(1, round(n*max(1, r/1.3)))
        for k in range(steps+1):
            t = pi/2*k/steps
            out.append((cx-b[0]*r*cos(t)-a[0]*r*sin(t), cy-b[1]*r*cos(t)-a[1]*r*sin(t)))
    return out


# The wall curves behind the bow. Three facets each hold a ground floor window.
BODY = CORE[1:]+rounded([(-CX, 17.26, 0), (-CX, -CY, 4.3), (CX, -CY, 0)], 1)[1:-1]


def inset(path, d):
    """Move an open path toward the building."""
    normals = []
    for (a, b), (c, e) in zip(path, path[1:]):
        length = hypot(c-a, e-b)
        normals.append((-(e-b)/length, (c-a)/length))
    out = []
    for i, (x, y) in enumerate(path):
        u, v = normals[max(0, i-1)], normals[min(i, len(normals)-1)]
        k = d/(1+u[0]*v[0]+u[1]*v[1])
        out.append((x+(u[0]+v[0])*k, y+(u[1]+v[1])*k))
    return out


def skirt(m, path, z, top, tint):
    for a, b in zip(path, path[1:]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def shelf(m, outer, inner, z, tint, up=True):
    for a, b, c, d in zip(outer, outer[1:], inner[1:], inner):
        q = [(*a, z), (*b, z), (*c, z), (*d, z)]
        m.quad(*(q if up else q[::-1]), tint)


def bays(n):
    """Name, plan path from wall to wall, and floors left as open balconies."""
    x, y = 16.43, -17.26
    yield "bow", rounded([(-CX, -7.6, 0), (-x, -7.6, 0), (-x, y, 5.2), (-10.9, y, 0), (-10.9, -CY, 0)], n), {0}
    yield "middle", rounded([(-6.9, -CY, 0), (-6.9, y, .55), (3.3, y, .55), (3.3, -CY, 0)], n), set()
    yield "corner", [(7.9, -CY), (7.9, y), (x, y), (x, -8.3), (CX, -8.3)], set()
    spans = [(-6.1, 1.2, {0}), (3.9, 10.0, {0, 2}), (11.3, 17.0, {0, 2, 3})]
    for i, (a, b, opened) in enumerate(spans):
        yield "north%d" % i, rounded([(-CX, b, 0), (-x, b, .55), (-x, a, .55), (-CX, a, 0)], n), opened
        yield "south%d" % i, rounded([(CX, a, 0), (x, a, .55), (x, b, .55), (CX, b, 0)], n), {1, 3} if i else set()


def occupied(seed, floor, pane):
    n = (seed*7919 + floor*104729 + pane*1299709 + 37) & 0xffffffff
    n = ((n ^ n >> 13)*1274126177) & 0xffffffff
    return (n ^ n >> 16) % 100 < 19


def glazing(m, path, seed, floor, z):
    """Dark glass wraps the bay, with individual lit rooms on both levels."""
    line = inset(path, .16)
    skirt(m, line, z+SILL, z+HEAD, PANES[(seed+floor*3) % 4])
    pane, curve = 0, []
    for a, b in zip(line, line[1:]):
        wall = m.wall(a, b)
        if wall.length < 1.0:
            # Three facets of a close curve match one facet of the overview.
            curve.append(wall)
            if len(curve) == 3:
                if sum(w.length for w in curve) > 1.2:
                    if occupied(seed, floor, pane):
                        for w in curve:
                            w.panel(w.length/2, z+SILL+.08, w.length, HEAD-SILL-.16, LAMP, .05)
                    if m.detail:
                        for w in curve[::2]:
                            w.panel(.06, z+SILL, .12, HEAD-SILL, FRAME, .08)
                    pane += 1
                curve = []
            continue
        n = max(1, round(wall.length/2.05))
        w = wall.length/n
        for i in range(n):
            s = w*(i+.5)
            if occupied(seed, floor, pane):
                wall.panel(s, z+SILL+.08, w-.2, HEAD-SILL-.16, LAMP, .05)
            if m.detail:
                wall.panel(s-w/2+.05, z+SILL, .1, HEAD-SILL, FRAME, .075)
                if pane % 2 == 0:
                    wall.panel(s-w/2+w*.3, z+SILL, .07, HEAD-SILL, FRAME, .075)
                    wall.panel(s-w/2+w*.15, z+SILL+.62, w*.3, .07, FRAME, .075)
            pane += 1
        if m.detail:
            wall.panel(wall.length-.05, z+SILL, .1, HEAD-SILL, FRAME, .075)
    if m.detail:
        for low in (z+SILL, z+HEAD-.08):
            skirt(m, inset(path, .09), low, low+.08, FRAME)


def bay(m, name, path, opened, seed):
    m.cap(path[::-1], GROUND, SHADE)        # underside, seen from the street
    deep = inset(path, .16)
    for f in range(FLOORS):
        z = GROUND + f*STOREY
        if f in opened:
            skirt(m, path, z, z+SILL-.05, WHITE)
            m.cap(path, z+SILL-.05, SHADE)
            m.cap(path[::-1], z+HEAD, SHADE)
        else:
            skirt(m, path, z, z+SILL, WHITE)
            glazing(m, path, seed, f, z)
            if m.detail:
                shelf(m, path, deep, z+SILL, LIP)
                shelf(m, path, deep, z+HEAD, SHADE, False)
        skirt(m, path, z+HEAD, z+STOREY, WHITE)
        if m.detail:
            proud = inset(path, -.06)
            for low, high, tint in ((.16, .28, SHADE),):
                skirt(m, proud, z+low, z+high, tint)
    if name == "middle":
        # The plain pier between the paired windows.
        for f in range(FLOORS):
            m.box(MIDDLE, -17.16, GROUND+f*STOREY+SILL, .95, .2, HEAD-SILL, WHITE, top=False, bottom=False)


def casement(m, wall, s, z, w, h, light, old=False):
    frame = TIMBER if old else FRAME
    if m.detail:
        wall.panel(s, z-.09, w+.18, h+.18, frame, .03)
    wall.panel(s, z, w, h, LAMP if light else DARK, .06)
    if m.detail:
        for t in (-.25, .25):
            wall.panel(s+t*w, z, .07, h, frame, .09)
        wall.panel(s, z+h*.72, w, .07, frame, .09)


def disc(m, wall, s, z, r, tint, out):
    n = 14 if m.detail else 8
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        m.tri(wall.pt(s, z, out), wall.pt(s+r*cos(a), z+r*sin(a), out),
              wall.pt(s+r*cos(b), z+r*sin(b), out), tint)


def walls(m):
    m.prism(BODY, 0, GROUND, BASE, cap=False)
    m.prism(BODY, GROUND, ROOF, WHITE, cap=False)
    front, south, rear, north = m.walls(CORE)
    at = lambda x: x+CX
    curve = m.walls(BODY)[3:6]
    for i, wall in enumerate(curve):
        casement(m, wall, wall.length/2, .55, 1.4, 2.35, i == 2)
        casement(m, wall, wall.length/2, GROUND+.75, 1.4, 2.1, i == 0, True)

    # Recessed strips on Marine Drive, one window on each floor.
    for j, x in enumerate((-8.9, 5.6)):
        for f in range(FLOORS):
            z = GROUND+f*STOREY
            casement(m, front, at(x), z+1.0, 2.35, 1.95, occupied(41+j, f, j), j == 0 and f < 2)
            if m.detail or f:
                front.box(at(x), z-.14, 4.0 if j == 0 else 4.6, .5, .2, LIP, .25)

    # Ground floor openings, below the balconies.
    for i, x in enumerate((-9.3, -5.6, 1.9, 5.6, 9.8, 13.1)):
        casement(m, front, at(x), .55, 1.65, 2.35, i in (0, 4), i > 3)
    front.box(at(MIDDLE), 0, 3.1, .24, 3.0, FRAME, .08)
    front.panel(at(MIDDLE), .12, 2.6, 2.72, DARK, .23)
    if m.detail:
        for t in (-.65, 0, .65):
            front.panel(at(MIDDLE)+t, .12, .08, 2.72, IRON, .27)
        front.box(at(MIDDLE), 0, 3.7, 1.0, .14, SHADE, .5)
    m.light(*front.xy(at(MIDDLE), 1.2), 2.5, 5.5, "ffd195")

    for j, (wall, place) in enumerate(((south, lambda y: y+CY), (north, lambda y: 17.26-y))):
        for i, y in enumerate((-13.0, -9.6, -4.4, -.8, 5.4, 8.6, 12.6, 15.4)):
            if j and i == 0:
                continue                    # this one sits on the curve
            casement(m, wall, place(y), .75, 1.35, 1.95, (i*7+j*3) % 11 == 2, True)
        # Windows behind the balconies that remain open.
        for i, (y, floors) in enumerate((
                (-10.6, (0,) if j else ()), (-8.6, (0,) if j else ()),
                (-4.6, (0,) if j else ()), (-1.0, (0,) if j else ()),
                (5.4, (0, 2) if j else (1, 3)), (8.5, (0, 2) if j else (1, 3)),
                (12.7, (0, 2, 3) if j else (1, 3)), (15.4, (0, 2, 3) if j else (1, 3)))):
            for f in floors:
                casement(m, wall, place(y), GROUND+f*STOREY+.75, 1.4, 2.1, occupied(51+j, f, i), True)
        # Portholes beside the front bay, one for each floor.
        for f in range(FLOORS):
            z = GROUND+f*STOREY+1.95
            if m.detail:
                disc(m, wall, place(-6.86), z, .56, SHADE, .04)
            disc(m, wall, place(-6.86), z, .45, DARK, .07)
            if m.detail:
                wall.panel(place(-6.86), z-.04, .86, .08, FRAME, .1)
        # Tall stair window with its concrete lattice.
        s, low, high = place(2.55), 1.0, ROOF+1.7
        wall.panel(s, low, 1.5, ROOF-low, DARK, .05)
        for f in range(FLOORS):
            if (f+j) % 2:
                wall.panel(s, GROUND+f*STOREY+.5, .64, 1.1, LAMP, .07)
        if m.detail:
            for t in (-.75, -.36, .36, .75):
                wall.box(s+t, low, .11, .13, ROOF-low, LIP, .07)
            for k in range(23):
                wall.panel(s, low+.42+k*.84, 1.5, .1, LIP, .14)
            for y in (-7.35, 1.62, 3.48, 10.65):
                wall.box(place(y), .3, .1, .1, ROOF-.5, SHADE, .1, top=False)

    for i in range(7):
        s = 2.6+(rear.length-5.2)*i/6
        casement(m, rear, s, .8, 1.3, 1.9, i == 2, True)
        for f in range(FLOORS):
            casement(m, rear, s, GROUND+f*STOREY+.95, 1.7, 1.85, occupied(61, f, i))
    if m.detail:
        for f in range(FLOORS):
            rear.panel(rear.length/2, GROUND+f*STOREY-.08, rear.length, .16, LIP, .04)
        for wall in m.walls(BODY):
            for k in range(4):
                wall.panel(wall.length/2, .5+k*.8, wall.length, .09, LINE, .025)


def coordinates(ring, reverse=False):
    pts = [tuple(p) for p in ring.coords[:-1]]
    if ring.is_ccw == reverse:
        pts.reverse()
    return pts


def roof(m, paths):
    plan = unary_union([Polygon(BODY).buffer(.22, join_style=2)]+[Polygon(p).buffer(.02, join_style=2) for p in paths])
    # The top slab runs straight over the narrow gap between the rear bays.
    gap = [(-16.45, 9.4), (16.45, 9.4), (16.45, 11.9), (-16.45, 11.9)]
    plan = plan.union(Polygon(gap)).simplify(.03)
    outer = coordinates(plan.exterior)
    m.prism(outer, ROOF-.3, ROOF+.42, LIP, cap=False)
    m.cap(outer[::-1], ROOF-.3, SHADE)
    inner = coordinates(plan.buffer(-.28, join_style=2).exterior)
    m.cap(outer, ROOF+.42, LIP, [inner[::-1]])
    m.sides(inner[::-1], ROOF+.08, inner[::-1], ROOF+.42, WHITE)
    m.cap(inner, ROOF+.08, DECK)

    # Low piers with clear guards on the sea front and the two returns.
    x, y, z = 16.15, -16.98, ROOF+.42
    front = [(-10.8, y), (-8.7, y+.95), (5.0, y+.95), (8.3, y), (12.1, y), (x, y)]
    south = [(x, y), (x, -12.6), (x, -8.6)]
    north = [(-10.8, y), (-14.55, -15.35), (-16.12, -11.6), (-16.12, -8.0)]
    for px, py in front+south[1:]+north[1:]:
        m.box(px, py, z, .4, .4, .62, LIP, bottom=False)
    if m.detail:
        for line in ([front[0], front[1]], front[2:], south, north):
            for a, b in zip(line, line[1:]):
                m.quad((*a, z), (*b, z), (*b, z+.52), (*a, z+.52), RAIL)
                m.quad((*b, z), (*a, z), (*a, z+.52), (*b, z+.52), RAIL)

    # Two stair heads near the middle of the side elevations.
    for side in (-1, 1):
        cx = side*13.2
        m.box(cx, 2.55, ROOF, 4.0, 4.3, 2.55, WHITE, top=False, bottom=False)
        m.box(cx+side*.25, 2.55, ROOF+2.55, 5.7, 5.4, .28, LIP)
        wall = m.wall((cx+2, .4), (cx+2, 4.7)) if side > 0 else m.wall((cx-2, 4.7), (cx-2, .4))
        wall.panel(2.15, ROOF+1.45, 2.7, .7, DARK, .05)
        if m.detail:
            for t in (-.9, -.3, .3, .9):
                wall.panel(2.15+t, ROOF+1.45, .1, .7, LIP, .09)
        door = m.wall((cx-2, .4), (cx+2, .4))
        door.panel(2, ROOF+.12, .95, 2.05, TIMBER, .05)


def turret(m):
    """The split turret: paired viewing galleries around a porthole wall."""
    c, y0, y1 = MIDDLE, -17.0, -11.8
    depth, mid = y1-y0, (y0+y1)/2
    base, floor, head = ROOF+.1, ROOF+1.62, ROOF+3.2
    m.box(c, mid, base, 9.7, depth, floor-base, WHITE, top=SHADE, bottom=False)
    m.box(c, mid, floor, 2.7, depth, 2.12, WHITE, top=False, bottom=False)
    m.box(c, mid-.12, floor+2.12, 4.15, depth+.5, .3, LIP)
    face = m.wall((c-1.35, y0), (c+1.35, y0))
    if m.detail:
        disc(m, face, 1.35, floor+.88, .66, SHADE, .04)
    disc(m, face, 1.35, floor+.88, .55, DARK, .07)
    n = 14 if m.detail else 8
    for side in (-1, 1):
        # Wide canopy with one round end and a straight inner edge.
        r, end, cy = 2.95, c+side*3.85, mid-.3
        curve = [(end+side*r*cos(t), cy+r*sin(t)*side) for t in (-pi/2+pi*i/n for i in range(n+1))]
        ring = curve+[(c+side*1.36, cy+r), (c+side*1.36, cy-r)][::side]
        m.prism(ring, head, head+.34, LIP, bottom=True)
        for u in (1.8, 2.35, 4.0, 4.5):
            for y in (y0+.3, y1-.3):
                if m.detail or u in (1.8, 4.5):
                    m.column(c+side*u, y, floor, .17 if m.detail else .24, head-floor, LIP, 10 if m.detail else 5, cap=False)
        m.light(c+side*3.1, mid, head-.35, 3.6, "ffcf92")


def grounds(m):
    """Private forecourt wall. Its nameplate is left blank."""
    y, h = -20.75, 1.45
    for a, b in ((-17.75, -13.2), (-9.6, -5.2), (2.6, 6.8), (10.2, 17.75)):
        m.box((a+b)/2, y, 0, b-a, .26, h, WHITE)
        m.box((a+b)/2, y, h, b-a+.1, .4, .13, LIP)
    for a, b in ((-5.2, 2.6), (6.8, 10.2)):
        m.box((a+b)/2, y, 0, b-a, .26, .5, WHITE)
        m.box((a+b)/2, y, h-.2, b-a, .3, .33, LIP)
        if m.detail:
            n = round((b-a)/.34)
            for i in range(n):
                m.box(a+(b-a)*(i+.5)/n, y, .5, .14, .16, h-.7, LIP, top=False, bottom=False)
        else:
            m.box((a+b)/2, y+.04, .5, b-a, .06, h-.7, SHADE, top=False, bottom=False)
    for x in (-13.2, -9.6):
        m.box(x, y, 0, .5, .5, 1.95, LIP)
    if m.detail:
        for i in range(12):
            m.box(-12.8+i*.265, y, .1, .05, .05, 1.4, IRON)
        m.box(-11.4, y, 1.42, 3.1, .07, .07, IRON)
        m.wall((-17.75, y), (-13.2, y)).panel(2.2, .62, 3.5, .62, SHADE, .15)
    for x, y, h in ((-15.6, -19.1, 13.2), (-9.4, -19.3, 14.4), (10.6, -19.2, 15.6)):
        m.tree(x, y, 0, h, "coconut palm")
    for x, h in ((-6.6, 4.4), (-3.7, 3.1), (1.2, 2.9), (3.9, 3.4), (7.0, 3.2)):
        m.tree(x, -19.3, 0, h)


def build(m):
    walls(m)
    paths = []
    for seed, (name, path, opened) in enumerate(bays(3 if m.detail else 1)):
        paths.append(path)
        bay(m, name, path, opened, seed+2)
    roof(m, paths)
    turret(m)
    grounds(m)
