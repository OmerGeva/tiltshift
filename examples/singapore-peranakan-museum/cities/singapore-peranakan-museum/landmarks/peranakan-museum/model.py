"""Peranakan Museum, the former Tao Nan School. Original geometry in metres.

The front faces -Y. Two canted pavilions flank a three-bay recess, all with
open verandahs on three floors.
"""
from math import cos, hypot, pi, sin

from art import clay, glass, lit, metal, warm

W, FRONT, RECESS, REAR = 14.915, -14.0, -10.8, 14.0
PLACE = dict(
    name="Peranakan Museum", at=[103.8491204, 1.2942852], angle=62.49,
    group="attraction", view=[0, -2, 8, 20.0, 57, -16],
    replace=[[(-W, REAR), (-W, RECESS), (-12.2, FRONT), (12.2, FRONT), (W, RECESS), (W, REAR)]],
    lot=dict(ground=[-17.3, -16.4, 15.9, 15.0], surface="plaza"),
)

GREEN, WHITE, BLUE, INNER = "a5d8b5", "f2f1ec", "cfe2ee", "a9c0cf"
TRIM, JADE, CREAM, TEAL = "c9d9e2", "1f4a40", "e6dcc4", "5fa39b"
STONE, PAVE, DARK = "8d9492", "a9aeac", "33413c"
TILE = clay("ad6a50")
PANE = glass("32454c")
ROOM, LAMP = warm("ffcf8c"), lit("ffe3b0")

# Left to right along the street, counterclockwise in plan.
PATH = [(-W, RECESS), (-12.2, FRONT), (-7.9, FRONT), (-5.2, RECESS),
        (5.2, RECESS), (7.9, FRONT), (12.2, FRONT), (W, RECESS)]
# Finished floor, underside of the entablature, top of the entablature.
FLOORS = [(.55, 4.85, 5.6), (5.6, 9.6, 10.3), (10.3, 14.25, 15.0)]
# Occupied rooms: (floor, bay). Identical at both detail levels.
OCCUPIED = {(0, 1), (0, 4), (0, 6), (1, 3), (1, 8), (2, 0), (2, 5)}


def offset(path, d):
    """Move an open path to its right (outward) with mitred corners."""
    normal = []
    for (x, y), (u, v) in zip(path, path[1:]):
        n = hypot(u-x, v-y)
        normal.append(((v-y)/n, -(u-x)/n))
    out = []
    for i, (x, y) in enumerate(path):
        a, b = normal[max(i-1, 0)], normal[min(i, len(normal)-1)]
        k = d/(1+a[0]*b[0]+a[1]*b[1])
        out.append((x+(a[0]+b[0])*k, y+(a[1]+b[1])*k))
    return out


def band(m, path, z, top, out, paint, back=0, lid=True):
    """A horizontal moulding along an open path."""
    a, b = offset(path, back), offset(path, out)
    for i in range(len(path)-1):
        p, q, r, s = a[i], a[i+1], b[i+1], b[i]
        m.quad((*s, z), (*r, z), (*r, top), (*s, top), paint)
        if lid:
            m.quad((*s, top), (*r, top), (*q, top), (*p, top), paint)
            m.quad((*p, z), (*q, z), (*r, z), (*s, z), paint)
    for p, s, flip in ((a[0], b[0], 0), (a[-1], b[-1], 1)):
        face = [(*p, z), (*s, z), (*s, top), (*p, top)]
        m.quad(*(face[::-1] if flip else face), paint)


def curve(s, half, spring, rise, n):
    return [(s-half*cos(pi*i/n), spring+rise*sin(pi*i/n)) for i in range(n+1)]


def arch_bay(m, wall, a, b, z, top, half, paint):
    """A verandah bay between a and b along the wall, with real depth."""
    mid, n = (a+b)/2, 10 if m.detail else 4
    spring = z+(top-z)*.66
    rise = min(half*.72, top-.32-spring)
    arc = curve(mid, half, spring, rise, n)
    P = wall.pt
    for u, v in ((a, mid-half), (mid+half, b)):
        m.quad(P(u, z), P(v, z), P(v, top), P(u, top), paint)
    for (s, h), (t, k) in zip(arc, arc[1:]):
        m.quad(P(s, h), P(t, k), P(t, top), P(s, top), paint)
        m.quad(P(s, h, -.45), P(t, k, -.45), P(t, k), P(s, h), WHITE)
    for s, d in ((mid-half, 1), (mid+half, -1)):
        q = [P(s, z), P(s, z, -.45), P(s, spring, -.45), P(s, spring)]
        m.quad(*(q if d > 0 else q[::-1]), WHITE)
        # impost pier and its small capital
        if m.detail:
            wall.box(s-d*.13, z, .26, .16, spring-z, WHITE, out=.04)
            wall.box(s-d*.13, spring-.36, .4, .3, .36, WHITE, out=.05)
        else:
            wall.panel(s-d*.13, z, .28, spring-z, WHITE, .1)
    outer = curve(mid, half+.26, spring, rise+.24, n)
    for i in range(n):
        m.quad(P(*arc[i], .1), P(*arc[i+1], .1), P(*outer[i+1], .1), P(*outer[i], .1), WHITE)
    if m.detail:
        wall.box(mid, spring+rise-.1, .3, .3, .55, CREAM, out=.1)


def balusters(m, wall, a, b, z, h, step=.42):
    """Glazed jade balusters under a white handrail."""
    c, w = (a+b)/2, b-a
    if not m.detail:
        wall.panel(c, z, w, .14, WHITE, -.05)
        wall.panel(c, z+.14, w, h-.3, JADE, -.16)
        wall.panel(c, z+h-.16, w, .16, WHITE, -.02)
        P = wall.pt
        m.quad(P(a, z+h, -.02), P(b, z+h, -.02), P(b, z+h, -.34), P(a, z+h, -.34), WHITE)
        if z == 15:         # the back is only visible at the roof
            m.quad(P(b, z, -.34), P(a, z, -.34), P(a, z+h, -.34), P(b, z+h, -.34), WHITE)
        return
    wall.box(c, z, w, .26, .14, WHITE, out=-.18)
    wall.box(c, z+h-.16, w, .32, .16, WHITE, out=-.18)
    n = max(2, round(w/step))
    for i in range(n):
        x, y = wall.xy(a+w*(i+.5)/n, -.18)
        m.column(x, y, z+.14, .12, h*.38, JADE, 4, upper=.06, cap=False, phase=wall.angle+pi/4)
        m.column(x, y, z+.14+h*.38, .06, h*.62-.3, JADE, 4, upper=.1, cap=False, phase=wall.angle+pi/4)


def pickets(m, wall, a, b, z, h):
    """A cast-iron fence, painted cream."""
    c, w = (a+b)/2, b-a
    for q in (.12, h-.25):
        wall.panel(c, z+q, w, .06, WHITE, .05)
    n = round(w/(.24 if m.detail else .8))
    for i in range(n):
        wall.panel(a+w*(i+.5)/n, z, .055 if m.detail else .14, h, WHITE, .03)


def shuttered(m, wall, s, z, w, h, room):
    """An arched side window with one pair of open louvred shutters."""
    P, n = wall.pt, 5 if m.detail else 2
    arc = [(s+w/2, z), *[(s+w/2*cos(pi*i/n), z+h-.32+.32*sin(pi*i/n)) for i in range(n+1)], (s-w/2, z)]
    def fan(k, paint, out):
        pts = [P(s+(u-s)*k, z+h/2+(v-z-h/2)*(1+(k-1)*w/h), out) for u, v in arc]
        for p, q in zip(pts[1:], pts[2:]):
            m.tri(pts[0], p, q, paint)
    if m.detail:
        fan(1.3, WHITE, .04)
        fan(1, TEAL, .07)
    else:
        wall.panel(s, z, w, h-.15, TEAL, .07)
    wall.panel(s, z+.12, w*.72, h-.62, ROOM if room else PANE, .1)
    if m.detail:
        wall.box(s, z+.1, .07, .05, h-.55, TEAL, out=.11)
        wall.box(s, z+h*.45, w*.8, .05, .07, TEAL, out=.11)
        wall.box(s, z-.14, w*1.45, .22, .14, WHITE, out=.1)
    for d in (-1, 1):
        wall.panel(s+d*w*.86, z+.05, w*.42, h-.4, CREAM, .09)


def verandah(m):
    deep = offset(PATH, -2.35)
    deep[0], deep[-1] = (-W+.2, deep[0][1]), (W-.2, deep[-1][1])
    outline = PATH + [(W, -7.5), (-W, -7.5)]
    for f, (z, top, crown) in enumerate(FLOORS):
        m.cap(outline, z+.01, PAVE)
        for tri in _ceiling(m, outline):
            m.tri(*[(x, y, top) for x, y in tri], WHITE)
        bay = 0
        for i, (p, q) in enumerate(zip(PATH, PATH[1:])):
            wall, back = m.wall(p, q), m.wall(deep[i], deep[i+1])
            n = 3 if i == 3 else 1
            back.panel(back.length/2, z, back.length, top-z, INNER, 0)
            for k in range(n):
                a, b = wall.length*k/n, wall.length*(k+1)/n
                half = 1.3 if n == 3 else 1.28
                arch_bay(m, wall, a, b, z, top, half, GREEN)
                mid = (a+b)/2
                s = back.length*(k+.5)/n
                # French doors, fanlight and shutters on the inner wall
                back.panel(s, z, 1.75, 3.15, WHITE, .03)
                if m.detail:
                    back.panel(s, z+.05, 1.4, 2.35, CREAM, .06)
                back.panel(s, z+.55, 1.05, 1.8, ROOM if (f, bay) in OCCUPIED else PANE, .09)
                back.panel(s, z+2.5, 1.35, .5, PANE, .06)
                if m.detail:
                    back.box(s, z+.05, .09, .06, 2.35, CREAM, out=.1)
                    for h in (1.1, 1.7):
                        back.box(s, z+h, 1.2, .05, .06, CREAM, out=.1)
                    for d in (-1, 1):
                        back.box(s+d*1.12, z+.05, .1, .6, 2.35, CREAM, out=.3)
                    x, y = wall.xy(mid, -1.15)
                    m.column(x, y, top-1.02, .2, .36, LAMP, 6)
                    m.beam((x, y, top-.66), (x, y, top), .02, DARK, 3)
                if f:
                    balusters(m, wall, mid-half, mid+half, z, .98)
                elif i in (0, 6):
                    wall.box(mid, 0, 2*half, .2, 1.05, GREEN, out=-.12)
                    pickets(m, m.wall(wall.xy(0, -.1), wall.xy(wall.length, -.1)), mid-half, mid+half, 1.05, .85)
                elif i in (1, 5):
                    pickets(m, m.wall(wall.xy(0, -.1), wall.xy(wall.length, -.1)), mid-half, mid+half, z, 1.75)
                bay += 1
            # pilasters between the three centre bays
            for k in range(1, n):
                pilaster(m, *wall.xy(wall.length*k/n), wall.angle, z, top, .62)
        for i, (x, y) in enumerate(PATH):
            a = m.wall(PATH[max(i-1, 0)], PATH[max(i, 1)]).angle
            b = m.wall(PATH[min(i, 6)], PATH[min(i+1, 7)]).angle
            pilaster(m, x, y, (a+b)/2, z, top, .55 if i in (3, 4) else 1.05)
        # entablature: architrave, dentil course, projecting cornice
        band(m, PATH, top, top+.22, .2, WHITE)
        band(m, PATH, top+.22, crown-.24, .12, TRIM, lid=False)
        band(m, PATH, crown-.24, crown, .52, WHITE)
        if m.detail:
            for p, q in zip(PATH, PATH[1:]):
                wall = m.wall(p, q)
                n = round(wall.length/.58)
                for i in range(n):
                    s = wall.length*(i+.5)/n
                    u, v, lo, hi = s-.13, s+.13, top+.26, crown-.24
                    m.quad(wall.pt(u, lo, .28), wall.pt(v, lo, .28), wall.pt(v, hi, .4), wall.pt(u, hi, .4), WHITE)
                    m.quad(wall.pt(u, lo, .12), wall.pt(v, lo, .12), wall.pt(v, lo, .28), wall.pt(u, lo, .28), WHITE)


def _ceiling(m, ring):
    """Downward-facing triangles for the verandah soffits."""
    import numpy as np
    import mapbox_earcut as earcut
    cells = earcut.triangulate_float64(np.array(ring), np.array([len(ring)], dtype=np.uint32))
    for i, j, k in cells.reshape(-1, 3):
        yield ring[k], ring[j], ring[i]


def pilaster(m, x, y, a, z, top, w):
    """Fluted shaft on a plinth, with a flared leafy capital."""
    ux, uy, nx, ny = cos(a), sin(a), sin(a), -cos(a)
    def box(z0, h, wide, deep, paint):
        m.box(x, y, z0, wide, deep, h, paint, a, top=None if m.detail else False, bottom=False)
    cap = .62 if w > .6 else .48
    if m.detail:
        box(z, .42, w+.16, .74, BLUE)
    box(z, top-z-cap, w, .56, BLUE)
    ring = [(x+u*ux+v*nx, y+u*uy+v*ny) for u, v in ((-w/2, .28), (w/2, .28), (w/2, -.28), (-w/2, -.28))]
    big = [(x+u*ux+v*nx, y+u*uy+v*ny) for u, v in ((-w/2-.12, .44), (w/2+.12, .44), (w/2+.12, -.3), (-w/2-.12, -.3))]
    m.prism(ring, top-cap, top, WHITE, cap=False, roof=big)
    if not m.detail:
        return
    face = m.wall((x-ux*w/2, y-uy*w/2), (x+ux*w/2, y+uy*w/2))
    n = 5 if w > .9 else 3
    for i in range(n):
        s = w*(i+.5)/n
        face.panel(s, z+.6, w/n*.5, top-z-cap-.75, WHITE, .3)
        for k, h in ((.5, .3), (0, .55)):      # two tiers of leaves
            t = s+(k-.25)*w/n
            m.tri(face.pt(t-w/n*.45, top-cap+h*.25, .34), face.pt(t+w/n*.45, top-cap+h*.25, .34),
                  face.pt(t, top-cap+h, .52), TRIM)


def parapet(m):
    z = 15.0
    for i, (p, q) in enumerate(zip(PATH, PATH[1:])):
        wall = m.wall(p, q)
        if i == 3:
            balusters(m, wall, .4, 2.35, z, 1.0)
            balusters(m, wall, wall.length-2.35, wall.length-.4, z, 1.0)
        else:
            balusters(m, wall, .4, wall.length-.4, z, 1.15)
    for i, (x, y) in enumerate(PATH):
        post(m, x, y+.16, z, 1.45 if i in (1, 2, 5, 6) else 1.25)
    for x in (-2.7, 2.7):
        post(m, x, RECESS+.16, z, 1.1)
    # centre pediment. The date in its field is left as a blank panel.
    a, b, y = (-2.6, z+.1), (2.6, z+.1), RECESS
    peak = (0, z+1.95)
    m.box(0, y+.15, z, 5.4, .7, .26, WHITE)
    m.tri((a[0], y-.02, z+.2), (b[0], y-.02, z+.2), (0, y-.02, peak[1]-.1), WHITE)
    m.tri((b[0], y+.4, z+.2), (a[0], y+.4, z+.2), (0, y+.4, peak[1]-.1), WHITE)
    for s in (-1, 1):
        lo, hi = (s*2.75, z+.2), (0, peak[1])
        v = [(lo[0], y-.25, lo[1]), (0, y-.25, hi[1]), (0, y+.45, hi[1]), (lo[0], y+.45, lo[1])]
        u = [(p, q, r-.24) for p, q, r in v]
        for f in (v, u[::-1], (u[0], u[1], v[1], v[0]), (u[2], u[3], v[3], v[2])):
            m.quad(*(f if s < 0 else f[::-1]), WHITE)
        # outer faces above are wound for the left rake, mirrored for the right
    m.tri((-1.3, y-.05, z+.5), (1.3, y-.05, z+.5), (0, y-.05, z+1.35), CREAM)
    for s in (-1, 1):       # low returns that close the pavilion terraces
        m.box(s*(W-.16), RECESS+.55, z-.3, .32, 1.1, 1.45, WHITE)


def post(m, x, y, z, h):
    m.box(x, y, z, .62, .62, h, WHITE, top=False, bottom=False)
    m.box(x, y, z+h, .82, .82, .16, WHITE, bottom=m.detail)
    m.lathe(x, y, [(.1, z+h+.16), (.27, z+h+.38), (.2, z+h+.58), (0, z+h+.68)], CREAM, 8 if m.detail else 4)


def sides(m):
    top = 14.7
    left, right = m.wall((-W, REAR), (-W, RECESS)), m.wall((W, RECESS), (W, REAR))
    rear = m.wall((W, REAR), (-W, REAR))
    for name, wall in (("left", left), ("right", right), ("rear", rear)):
        L = wall.length
        wall.panel(L/2, 0, L, top, GREEN, 0)
        for z in (5.2, 10.0):
            wall.box(L/2, z, L, .24, .3, WHITE, out=.06)
        wall.box(L/2, 0, L, .24, .55, TRIM, out=.04)
        # distance from the street end
        at = (lambda s: L-s) if name == "left" else (lambda s: s)
        if name == "rear":
            bays, first, pitch = 5, 2.9, 6.0
        else:
            bays, first, pitch = 4, 7.0, 4.65
        for i in range(bays+1):
            s = at(first-pitch/2+pitch*i)
            if .3 < s < L-.3:
                if m.detail:
                    wall.box(s, .55, .34, .2, top-.75, WHITE, out=.06)
                else:
                    wall.panel(s, .55, .36, top-.75, WHITE, .16)
        for i in range(bays):
            c = first+pitch*i
            if name != "rear":
                blind(m, wall, at(c))
            for f, z in ((1, 6.3), (2, 11.05)):
                for d in (-.98, .98):
                    room = (i*5+f*3+(d > 0)+len(name)) % 9 == 0
                    shuttered(m, wall, at(c+d), z, .84, 2.45, room)
        if name == "right":
            for z in (6.3, 11.05):
                for s in (1.5, 3.2):
                    shuttered(m, wall, s, z, .84, 2.45, False)


def blind(m, wall, s):
    """Ground-floor blind arch with a plain round medallion."""
    wall.arch(s, .55, 3.0, 3.95, WHITE, .05, 10 if m.detail else 4)
    wall.arch(s, .55, 2.45, 3.65, BLUE, .09, 10 if m.detail else 4)
    n = 12 if m.detail else 6
    c = wall.pt(s, 2.55, .16)
    for i in range(n):
        a, b = 2*pi*i/n, 2*pi*(i+1)/n
        m.tri(c, wall.pt(s+.7*cos(a), 2.55+.7*sin(a), .13), wall.pt(s+.7*cos(b), 2.55+.7*sin(b), .13), WHITE)


def ring4(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def roof(m):
    m.cap(PATH + [(W, -9.5), (-W, -9.5)], 15.02, PAVE)        # terraces
    eave = ring4(-W-.95, RECESS+1.1, W+.95, REAR+.95)
    wall = ring4(-W, RECESS+1.1, W, REAR)
    ridge = ring4(-W+4.4, RECESS+5.6, W-4.4, REAR-4.4)
    well = ring4(-4.7, -2.5, 4.7, 6.9)
    m.sides(wall, 14.55, eave, 14.56, DARK)       # soffit
    m.sides(eave, 14.56, eave, 14.8, DARK)
    m.sides(eave, 14.8, ridge, 17.15, TILE)
    m.sides(ridge, 17.15, well, 15.7, TILE)
    # raised lantern over the central atrium
    m.sides(well, 15.7, well, 17.35, CREAM)
    for w in m.walls(well):
        n = 4
        w.row(n, 16.25, .8, 1.55, PANE, .5)
    lid, crown = ring4(-5.4, -3.2, 5.4, 7.6), ring4(-2.0, .2, 2.0, 4.2)
    m.cap(lid[::-1], 17.34, DARK)
    m.sides(lid, 17.35, lid, 17.52, DARK)
    m.sides(lid, 17.52, crown, 19.0, TILE)
    m.box(0, 2.2, 18.98, 4.1, 4.1, .16, WHITE)
    m.quad((-1.8, .4, 19.17), (1.8, .4, 19.17), (1.8, 4.0, 19.17), (-1.8, 4.0, 19.17), glass("6f98a6"))
    if m.detail:
        for i in (-.6, .6):
            m.box(i, 2.2, 19.17, .08, 3.7, .05, WHITE)
            m.box(0, 2.2+i, 19.17, 3.7, .08, .05, WHITE)
        for r, z in ((ridge, 17.15), (crown, 19.0)):
            m.edge(r, z, .13, "96563f", 4)
        for a, b in zip(eave, ridge):
            m.beam((*a, 14.85), (*b, 17.2), .13, "96563f", 4)
        for a, b in zip(lid, crown):
            m.beam((*a, 17.55), (*b, 19.02), .13, "96563f", 4)
        for s in (-1, 1):     # eave brackets
            for i in range(9):
                y = -8.6+i*2.75
                m.beam((s*W, y, 13.5), (s*(W+.8), y, 14.5), .06, WHITE, 4)


def forecourt(m):
    front = m.wall((-7.5, FRONT+.1), (7.5, FRONT+.1))
    m.box(0, -12.4, 0, 14.6, 3.2, .1, STONE)
    for s in (-1, 1):
        a, b = (0.6, 5.55) if s < 0 else (9.45, 14.4)
        front.box((a+b)/2, 0, b-a, .3, 1.25, GREEN)
        front.box((a+b)/2, 1.25, b-a, .42, .14, WHITE)
        pickets(m, front, a, b, 1.39, .8)
        x = s*1.6
        m.box(x, FRONT+.1, 0, .85, .85, 2.75, WHITE, bottom=False)
        m.box(x, FRONT+.1, 2.75, 1.12, 1.12, .28, WHITE)
        m.prism(ring4(x-.45, FRONT-.35, x+.45, FRONT+.55), 3.03, 3.3, WHITE,
                roof=ring4(x-.22, FRONT-.12, x+.22, FRONT+.32))
        if m.detail:
            front.panel(7.5+x, .5, .5, 1.9, GREEN, .44)
    pickets(m, front, 6.35, 8.65, .15, 2.0)
    for i in range(3):         # steps to the centre door
        m.box(0, RECESS-.25-.3*i, 0, 3.0, .5+.6*i, .55-.17*i, STONE, bottom=False)
    for i in range(3):         # steps at the right pavilion
        m.box(10.05, FRONT-.3-.17*i, 0, 3.4+.3*i, .6+.35*i, .52-.17*i, STONE, bottom=False)
    # ramp and landing at the left pavilion
    m.box(-9.6, FRONT-.95, 0, 3.6, 1.5, .52, STONE, bottom=False)
    x0, x1, y0, y1 = -7.8, -2.6, FRONT-1.7, FRONT-.4
    m.quad((x0, y0, .52), (x1, y0, .04), (x1, y1, .04), (x0, y1, .52), STONE)
    m.tri((x0, y0, 0), (x1, y0, 0), (x0, y0, .52), STONE)
    m.tri((x1, y1, 0), (x0, y1, 0), (x0, y1, .52), STONE)
    if m.detail:
        steel = metal("b9c1c3")
        m.beam((-11.3, y0, 1.45), (x0, y0, 1.45), .035, steel, 4)
        m.beam((x0, y0, 1.45), (x1, y0, .97), .035, steel, 4)
        for x, z in ((-11.3, .52), (-9.5, .52), (x0, .52), (-5.2, .28), (x1, .04)):
            m.beam((x, y0, z), (x, y0, z+.93), .03, steel, 4)
    # two flagpoles inside the forecourt wall, one national flag
    for x in (-3.9, -3.0):
        m.beam((x, -13.2, .1), (x, -13.2, 7.4), .06, "e8ebec", 5, .04)
    for z, paint in ((6.65, "d8343c"), (6.2, "f6f4ef")):
        a, b = (-3.0, -13.2), (-2.05, -13.45)
        m.quad((*a, z), (*b, z-.1), (*b, z+.35), (*a, z+.45), paint)
        m.quad((*b, z-.1), (*a, z), (*a, z+.45), (*b, z+.35), paint)
    # planting bed and two tall palms beside the left wall
    m.box(-16.15, 1.2, 0, 1.7, 23, .16, "6e5b45", top="47663a")
    k = 12 if m.detail else 4
    for i in range(k):
        y = -9.6+(i+.5)*22/k
        m.ellipsoid(-16.15, y, .55, .75, 22/k*.52, .72, ("4f7a3f", "5d8747", "456f3a")[i % 3],
                    6 if m.detail else 5, 4 if m.detail else 2)
    m.tree(-16.2, -8.4, .1, 12.5, "palm")
    m.tree(-16.2, -5.4, .1, 11.0, "palm")
    for x in (-11.5, 0, 11.5):
        m.light(x, FRONT-.6, 3.6, 5.5, "ffcf94")


def build(m):
    verandah(m)
    parapet(m)
    sides(m)
    roof(m)
    forecourt(m)
