"""O. Henry Museum · Austin, Texas.

An 1886 frame cottage. +Y faces East Fifth Street. The roof is one height
field with a constant pitch. A cross ridge joins a long gabled east wing to
a rear wing with a hipped bay, and a valley drains between the two wings.
"""
from math import cos, sin, pi
from art import glass, leaf, pavement, rectangle, shingle, warm
from bridges import girder
from details import shrub

PLACE = {'name': 'O. Henry Museum',
 'at': [-97.73911536, 30.26568098],
 'angle': -17.53,
 'group': 'attraction',
 'order': 57,
 'view': [1, .6, 2.5, 20.72, 50, -169],
 'detail': 67,
 'replace': [[0.43, -0.45, 3, 3]],
 'anchor': [1, 1, 7.2],
 'clear': [[1.2, -.8, 15.4, 15.6],
           [-7.6, 4.3, 5.6, 2.4],
           [1.6, 8, 2.4, 5],
           [-1.5, 13.2, 1.4, 1.4],
           [5.1, 13, 1.4, 1.4],
           [9.3, -3.9, 1.4, 1.4]]}

SIDING = "ead0a2"
COURSE = "cbae7e"
TRIM = "f4e0b8"
SLATE = "5c5a62"
SHUTTER = "f1d9ab"
LOUVRE = "d0ad75"
FLOOR = "9c968e"
SHADE = "5b5145"
STONE = "c9c0ae"
SHINGLES = shingle("77706a")
RIDGECAP = "9a968f"
DARK = glass("38424b")
ROOM = warm("4a4b48")

# Roof planes. The numbers fit the 2017 returns, with one pitch throughout.
TOP, PITCH, HALF = 5.25, .6, 3.05
EAVE = TOP-PITCH*HALF
W, E, S = -1.02, 5.08, -4.45     # rear ridge, east ridge, bay ridge
FRONT = 6.1                      # gable overhang
WALL = 5.55                      # gable wall
MAIN = 2.63                      # wall behind the porch


def roof(m):
    r, e = TOP, EAVE
    a, b = (W, 0, r), (E, 0, r)
    c, d, f = (E, -4.7, r), (W, S, r), (-2.7, S, r)
    nw, valley = (W-HALF, HALF, e), (E-HALF, HALF, e)
    low, end = (E-HALF, -HALF, e), (E-HALF, S-HALF, e)
    se, sw, sv = (E+HALF, -7.75, e), (-5.75, S-HALF, e), (E-HALF, -7.75, e)
    bay, inner = (-5.75, S+HALF, e), (W-HALF, S+HALF, e)
    g, gw, ge = (E, FRONT, r), (E-HALF, FRONT, e), (E+HALF, FRONT, e)
    for face in ((b, a, nw, valley), (b, valley, gw, g), (g, ge, se, c), (c, se, sv),
                 (b, c, sv, low), (a, b, low), (d, a, low, end), (d, end, sw, f),
                 (f, sw, bay), (d, f, bay, inner), (a, d, inner, nw)):
        # Each plane is convex. Fan it out and turn every triangle upward.
        for p, q in zip(face[1:], face[2:]):
            o = face[0]
            up = (p[0]-o[0])*(q[1]-o[1])-(p[1]-o[1])*(q[0]-o[0])
            m.tri(o, *((p, q) if up > 0 else (q, p)), SHINGLES)
    if m.detail:
        for p, q in ((a, b), (g, c), (a, d), (d, f), (a, nw), (c, se), (c, sv), (d, end), (f, sw), (f, bay)):
            girder(m, (*p[:2], p[2]+.015), (*q[:2], q[2]+.015), .13, .05, RIDGECAP)
    # The soffit stops at the gable wall. The overhang in front stays open.
    m.cap([p[:2] for p in (bay, inner, nw, valley)]
          +[(E-HALF, WALL), (E+HALF, WALL)]+[p[:2] for p in (se, sv, end, sw)], e-.13, TRIM)
    run = [gw, valley, nw, inner, bay, sw, end, sv, se, ge]
    for p, q in zip(run, run[1:]):
        # Fascia, counterclockwise so the outside is to the right.
        w = m.wall(p[:2], q[:2])
        w.panel(w.length/2, e-.15, w.length, .16, TRIM, 0)


def siding(m, w, z, top, gaps=()):
    """Thin shadow lines under the clapboards, left out behind the openings."""
    if not m.detail:
        return
    n = round((top-z)/.19)
    for j in range(1, n):
        h = z+j*(top-z)/n
        spans = [(0, w.length)]
        for lo, hi, base, head in gaps:
            if base < h < head:
                spans = [s for a, b in spans for s in ((a, min(b, lo)), (max(a, hi), b)) if s[1]-s[0] > .02]
        for a, b in spans:
            w.panel((a+b)/2, h, b-a, .03, COURSE, .012)


def shutters(m, w, s, z, h, sashes=1, lit=()):
    """Louvred shutters in a slate surround with a low pediment."""
    width = .92*sashes+.12
    w.box(s, z-.12, width+.16, .1, h+.24, SLATE, .02)
    a, b, c = (w.pt(s+u, z+h+v, .1) for u, v in ((-width/2-.14, .12), (width/2+.14, .12), (0, .27)))
    m.tri(a, b, c, SLATE)
    if m.detail:
        w.box(s, z-.16, width+.26, .16, .07, SLATE, .04)
        w.box(s, z+h+.08, width+.3, .16, .06, SLATE, .04)
    for i in range(sashes):
        mid = s+(i-(sashes-1)/2)*.92
        w.panel(mid, z, .8, h, SHUTTER, .085)
        # One raised louvre gives a glimpse of the room, in both levels.
        w.panel(mid+.2, z+h*.37, .27, h*.25, ROOM if i in lit else DARK, .1)
        if m.detail:
            w.panel(mid, z, .025, h, SLATE, .105)
            for u in (-.2, .2):
                for v in (.04, .37, .7):
                    if u < 0 or v != .37:
                        w.panel(mid+u, z+h*v, .27, h*.25, LOUVRE, .1)


def lattice(m, w, z, h):
    """Crossed laths over the dark crawl space."""
    w.panel(w.length/2, z, w.length, h, SHADE, .02)
    w.panel(w.length/2, z+h-.05, w.length, .05, TRIM, .04)
    if m.detail:
        n = max(1, round(w.length/.24))
        step = w.length/n
        for i in range(n):
            for u, v in ((i*step, (i+1)*step), ((i+1)*step, i*step)):
                lo, hi = (w.pt(u, z, .035), w.pt(v, z+h, .035))
                p, q = (w.pt(u+.05, z, .035), w.pt(v+.05, z+h, .035))
                m.quad(lo, p, q, hi, TRIM)


def balustrade(m, w, z):
    """Flat boards with scroll-saw cutouts between two rails."""
    n = max(1, round(w.length/.27))
    w.box(w.length/2, z+.13, w.length, .05, .56, TRIM)
    w.box(w.length/2, z+.69, w.length, .12, .07, TRIM)
    for i in range(n if m.detail else 0):
        s = w.length*(i+.5)/n
        for side in (1, -1):
            # A pair of lobes joined at a narrow waist.
            def p(u, v):
                return w.pt(s+side*u, z+v, side*.035)
            m.quad(p(-.03, .41), p(.03, .41), p(.065, .53), p(-.065, .53), SHADE)
            m.tri(p(-.065, .53), p(.065, .53), p(0, .6), SHADE)
            m.quad(p(-.065, .29), p(.065, .29), p(.03, .41), p(-.03, .41), SHADE)
            m.tri(p(0, .22), p(.065, .29), p(-.065, .29), SHADE)


def spandrel(m, w, z):
    """A scalloped valance swelling into a bracket at each post."""
    n = 10 if m.detail else 4
    def drop(t):
        return .1+.36*abs(2*t-1)**2.4+(.035*abs(sin(5*pi*t)) if m.detail else 0)
    for i in range(n):
        a, b = i/n, (i+1)/n
        for out, (u, v) in ((.03, (a, b)), (-.03, (b, a))):
            m.quad(w.pt(u*w.length, z-drop(u), out), w.pt(v*w.length, z-drop(v), out),
                   w.pt(v*w.length, z, out), w.pt(u*w.length, z, out), TRIM)


def post(m, x, y, z, top):
    m.box(x, y, z, .17, .17, .2, TRIM)
    m.lathe(x, y, [(.085, z+.2), (.05, z+.27), (.085, z+.36), (.085, z+.68), (.05, z+.76),
                   (.075, z+.86), (.06, z+1.62), (.09, z+1.7), (.06, z+1.76)], TRIM, 8 if m.detail else 5)
    m.box(x, y, z+1.76, .18, .18, top-z-1.76, TRIM)


def porch(m):
    floor, head, front, west = .56, 2.94, 5.06, -3.6
    m.box((west+2.45)/2, (MAIN+front+.1)/2, floor-.14, 2.45-west, front+.1-MAIN, .14, FLOOR)
    skirt = m.wall((.72, front), (west, front))
    lattice(m, skirt, -.05, .47)
    lattice(m, m.wall((west, front), (west, MAIN)), -.05, .47)
    # Three gray steps in line with the entrance and the front walk.
    for i in range(3):
        m.box(1.6, front+.24+i*.3, -.1, 1.66, .32, .52-i*.15, FLOOR, top="b0aba3")
    line = [(2.38, front), (.68, front), (-1.45, front), (west, front)]
    for x, y in line[1:]+[(west, MAIN+.1)]:
        post(m, x, y, floor, head)
    for a, b in zip(line, line[1:]):
        spandrel(m, m.wall(a, b), head)
    side = m.wall((west, front), (west, MAIN+.1))
    spandrel(m, side, head)
    for a, b in zip(line[1:], line[2:]):
        balustrade(m, m.wall(a, b), floor)
    # The accessible entrance is a gap in the west rail.
    balustrade(m, m.wall((west, MAIN+.86), (west, MAIN+.1)), floor)
    # A shallow metal roof tucks below the shingle eave.
    x0, x1, y1 = west-.3, 2.44, front+.36
    m.box((west+x1)/2, front, head, x1-west+.2, .2, .16, TRIM)
    m.box(west, (MAIN+front)/2, head, .2, front-MAIN, .16, TRIM)
    ring = [(x0, MAIN), (x1, MAIN), (x1, y1), (x0, y1)]
    m.sides(ring, 3.02, ring, 3.12, TRIM)
    pan = "aba9a2"  # plain paint, since metal() glows after dark
    m.quad((x0, MAIN, 3.27), (x1, MAIN, 3.27), (x1, y1, 3.12), (x0, y1, 3.12), pan)
    m.tri((x0, y1, 3.12), (x0, MAIN, 3.12), (x0, MAIN, 3.27), TRIM)


def gable(m):
    """The open truss stands clear of the wall below the overhang."""
    z = TOP-.02
    m.tri((E+HALF, WALL, EAVE-.02), (E-HALF, WALL, EAVE-.02), (E, WALL, z), SIDING)
    if m.detail:
        for j in range(1, 9):
            h = EAVE+j*.19
            u = (TOP-h)/PITCH-.08
            if u > .1:
                m.quad((E+u, WALL+.012, h), (E-u, WALL+.012, h), (E-u, WALL+.012, h+.03), (E+u, WALL+.012, h+.03), COURSE)
    y = FRONT-.04
    for side in (-1, 1):
        girder(m, (E+side*(HALF+.04), y, EAVE-.1), (E, y, TOP-.08), .09, .24, TRIM)
        girder(m, (E+side*1.42, y, TOP-.25-1.42*PITCH), (E+side*.42, y, EAVE+.36), .07, .1, TRIM)
        m.quad(*[(E+u, v, h) for u, v, h in (((HALF, WALL, EAVE-.03), (HALF, FRONT, EAVE-.03), (0, FRONT, TOP-.03), (0, WALL, TOP-.03))
                 if side > 0 else ((0, WALL, TOP-.03), (0, FRONT, TOP-.03), (-HALF, FRONT, EAVE-.03), (-HALF, WALL, EAVE-.03)))], TRIM)
    m.box(E, y, EAVE-.12, 2*HALF, .09, .17, TRIM)
    m.box(E, y+.03, EAVE-.3, .13, .12, TOP-EAVE+.72, TRIM)
    if m.detail:
        m.dome(E, y+.03, TOP+.42, .1, .2, TRIM, 7, 3)
        # Half wheel around the foot of the king post.
        def p(a, r):
            return (E-r*cos(a), y+.05, EAVE+.05+r*sin(a))
        for i in range(12):
            a, b = pi*i/12, pi*(i+1)/12
            m.quad(p(b, .35), p(a, .35), p(a, .52+.02*(i % 2)), p(b, .52+.02*(i % 2)), TRIM)


def chimney(m, x, y):
    brick_, cap = "cbb79c", "b39c80"
    m.box(x, y, 4.3, .52, .52, 1.42, brick_, bottom=False)
    m.box(x, y, 5.72, .64, .64, .14, cap)
    m.box(x, y, 5.86, .5, .5, .24, brick_)
    m.prism(rectangle(x, y, .58, .58), 6.1, 6.3, cap, roof=rectangle(x, y, .22, .22))


def build(m):
    base = .32
    ring = [(-5.33, -7.08), (2.45, -7.08), (2.45, -7.33), (7.71, -7.33), (7.71, WALL), (2.45, WALL),
            (2.45, MAIN), (-3.73, MAIN), (-3.73, -1.82), (-5.33, -1.82)]
    m.sides(ring, base, ring, EAVE-.1, SIDING)
    m.sides(ring, -1, ring, base, "b99d73")
    rear, _, back, east, front, side, entry, west, north, bay = m.walls(ring)
    roof(m)
    gable(m)
    porch(m)
    # Paired and single openings. Each carries its own shutters.
    openings = [(front, front.length/2, 1.05, 1.85, 2, (0,)),
                (entry, 4.25, 1.02, 1.75, 2, (1,)), (side, 1.45, 1.02, 1.75, 1, ()),
                (west, 1.75, 1.0, 1.85, 1, ()), (north, .8, 1.0, 1.85, 1, ()),
                (east, 10.6, 1.0, 1.85, 1, ()), (east, 5.9, 1.0, 1.85, 2, (0,)), (east, 2.2, 1.0, 1.85, 1, ()),
                (back, 2.63, 1.0, 1.75, 1, ()), (rear, 1.5, 1.0, 1.75, 1, ()), (rear, 6.2, 1.0, 1.75, 1, (0,))]
    gaps = {}
    for w, s, z, h, n, lit in openings:
        shutters(m, w, s, z, h, n, lit)
        half = (.92*n+.28)/2
        gaps.setdefault(id(w), []).append((s-half, s+half, z-.12, z+h+.12))
    # Screened entrance below a transom, centered on the steps.
    entry.box(.95, .56, 1.12, .1, 2.42, SLATE, .02)
    entry.panel(.95, .6, .84, 1.86, "3f3b3e", .085)
    entry.panel(.95, 2.56, .84, .3, ROOM, .085)
    gaps.setdefault(id(entry), []).append((.39, 1.51, .5, 2.98))
    if m.detail:
        entry.panel(.95, 1.32, .84, .06, SLATE, .1)
        entry.panel(.95, 1.45, .5, .85, DARK, .1)
        for i in range(5):
            entry.panel(.68+i*.135, .72, .025, .55, "77737a", .1)
    # Rear service door above two plain steps.
    rear.box(3.9, base, 1.04, .1, 2.35, SLATE, .02)
    rear.panel(3.9, base+.05, .82, 2.05, LOUVRE, .085)
    gaps[id(rear)].append((3.38, 4.42, base, base+2.35))
    for i in range(2):
        m.box(-5.33+3.9, -7.3-i*.3, -.8, 1.3, .34, 1.08-i*.24, STONE)
    for w in (rear, back, east, front, side, entry, west, north, bay):
        siding(m, w, base, EAVE-.1, gaps.get(id(w), ()))
    for x, y in ring[:1]+ring[3:]:
        # Plain corner boards. The two reentrant corners stay hidden.
        if (x, y) not in ((2.45, MAIN), (-3.73, -1.82)):
            m.box(x, y, base, .15, .15, EAVE-.1-base, TRIM, top=False, bottom=False)
    chimney(m, 2.35, -.75)
    chimney(m, -2.35, -1.25)
    # Concrete ramp from the public walk on the west side.
    x0, x1, y0, y1 = -7.1, -3.62, 3.53, 5.13
    lo, hi = .37, .56
    m.quad((x0, y0, lo), (x1, y0, hi), (x1, y1, hi), (x0, y1, lo), STONE)
    m.quad((x1, y1, -.4), (x0, y1, -.4), (x0, y1, lo), (x1, y1, hi), "b3aa99")
    m.quad((x0, y0, -.4), (x1, y0, -.4), (x1, y0, hi), (x0, y0, lo), "b3aa99")
    m.light(-1.45, 4.3, 1.6, 3.2, "ffdb99")
    m.light(1.5, 4.5, 1.6, 3.2, "ffd694")
    with m.drape():
        # Planting beds hug the walls. The survey lawn stays visible.
        soil = "8f7a5c"
        for bed in (rectangle(5.1, 6.3, 5.3, 1.4), rectangle(-1.5, 5.75, 4.3, 1.2), rectangle(-5.3, 2.2, 2.9, 1.7)):
            m.cap(bed, .1, soil)
        m.cap(rectangle(1.6, 7.75, 1.8, 3.1), .16, pavement("d9bfa0"))
        m.tree(9.3, -3.9, .1, 9.6, "oak")
        m.tree(5.1, 13, .1, 4.4, "crape myrtle")
        m.tree(-1.5, 13.2, .1, 4.1, "crape myrtle")
        plants = [(2.95, 6.45, .33), (3.7, 6.6, .46), (4.6, 6.45, .3), (6.1, 6.55, .42), (7.1, 6.4, .36),
                  (.1, 5.7, .3), (-.8, 5.85, .24), (-1.9, 5.75, .34), (-2.9, 5.9, .42),
                  (-4.4, 2.4, .5), (-5.4, 2.1, .58), (-6.2, 2.5, .38)]
        greens = (leaf("6e8f4b"), leaf("8a9f63"), leaf("567f45"))
        for i, (x, y, r) in enumerate(plants):
            if m.detail or i % 2:
                shrub(m, x, y, .08, r, greens[i % 3], 9 if m.detail else 6)
