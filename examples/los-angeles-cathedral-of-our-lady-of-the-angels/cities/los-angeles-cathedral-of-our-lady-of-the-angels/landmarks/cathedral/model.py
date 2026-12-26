"""The adobe-colored cathedral and bell tower at Temple Street and Grand Avenue.

Local axes follow the survey grid, with zero at the upper plaza. Roofs are
planes fitted to federal laser returns: z = ax + by + c.
"""
from math import hypot

import mapbox_earcut as earcut
import numpy as np

from art import brass, edges, glass, metal, standing_seam, warm


CHURCH = [(-55.4, 17), (-48.9, 10.6), (5.2, -45.6), (11.2, -38), (17.6, -33.6), (21, -31.3),
          (28.4, -36.7), (30.4, -23), (35.2, -10.2), (39, -11.2), (45.1, -13.5), (50.6, 4), (67, -4.6),
          (64.5, 8), (41.8, 17.5), (20, 27.4), (-8.5, 40), (-8.5, 44.7), (-20, 53.5), (-25.5, 49),
          (-35.8, 42), (-46, 29)]
SHAFT = [(-5.1, 72.6), (-12.4, 63.7), (3.3, 57.6), (6.6, 65.2)]

PLACE = dict(
    name="Cathedral of Our Lady of the Angels", at=[-118.24556115, 34.05802944],
    angle=.697, group="attraction", view=[2, 10, 14, 18.35, 58, -47], detail=110,
    replace=[CHURCH, [(-4.2, 74.8), *SHAFT[1:], (5.8, 67)]],
    lot=dict(surface="plaza", ground=[
        (-57, 17.2), (-49, 9), (5.3, -47.4), (12.4, -38.6), (28.8, -38.6), (46, -15.4), (69, -6.4),
        (66, 9.6), (43, 19), (26, 30), (22, 50), (8.6, 67), (-4.2, 76.6), (-14.2, 63.6),
        (-27, 50.4), (-36, 43.6), (-47.6, 29.4)]))

WALL, JOINT, SMOOTH, SOFFIT = "dfbc92", "b48e66", "e4c39b", "cfa97e"
COPING = metal("5c544b")
SEAM, FLAT = standing_seam("77746e"), "a59883"
PANE, DEEP, FRAME = glass("4a4f51"), glass("272d31"), metal("5b5750")
ALABASTER, ROOM = warm("65717a"), warm("5c6060")
BELL = brass("5f7468")


def height(plane, p):
    return plane[0]*p[0] + plane[1]*p[1] + plane[2]


def toward(m, pts, hint, tint):
    """A flat or gently folded face, wound so that its normal follows the hint."""
    a, b, c = map(np.array, pts[:3])
    if np.cross(b-a, c-a) @ np.array(hint) < 0:
        pts = pts[::-1]
    for i in range(1, len(pts)-1):
        m.tri(pts[0], pts[i], pts[i+1], tint)


def sheet(m, pts, tint, down=False):
    """Triangulate a roof outline whose corners each have their own height."""
    xy = np.array([p[:2] for p in pts], dtype=np.float64)
    for t in earcut.triangulate_float64(xy, np.array([len(pts)], dtype=np.uint32)).reshape(-1, 3):
        toward(m, [pts[i] for i in t], (0, 0, -1 if down else 1), tint)


def wall(m, a, b, base, za, zb, tint=WALL, pitch=1.5):
    """One cast wall. Fine shadow joints stop at a sloping roofline."""
    m.quad((*a, base), (*b, base), (*b, zb), (*a, za), tint)
    side = m.wall(a, b)
    n = side.length
    if n < 1.2 or not pitch:
        return
    if not m.detail:
        pitch *= 3
    z = (int(base/pitch)+1)*pitch
    while z < max(za, zb)-.5:
        s, e = 0, n
        if za != zb:
            cut = n*(z+.35-za)/(zb-za)
            if zb > za:
                s = max(0, cut)
            else:
                e = min(n, cut)
        if e-s > .8:
            side.panel((s+e)/2, z, e-s, .11 if m.detail else .2, JOINT, .06)
        z += pitch


def mass(m, ring, plane, base=0, roof=FLAT, tint=WALL, pitch=1.5, skip=()):
    tops = [height(plane, p) for p in ring]
    for i, (a, b) in enumerate(edges(ring)):
        if i not in skip:
            wall(m, a, b, base, tops[i], tops[(i+1) % len(ring)], tint, pitch)
    sheet(m, [(*p, z) for p, z in zip(ring, tops)], roof)


def slot(m, a, b, s, z, w, h, tint=DEEP):
    side = m.wall(a, b)
    if m.detail:
        side.panel(s, z-.15, w+.3, h+.3, COPING, .09)
    side.panel(s, z, w, h, tint, .14)


def low_ranges(m):
    # Temple Street ambulatory, its corner lobby and the Grand Avenue blocks.
    temple = [(-49.4, 10.4), (5.2, -45.6), (11.2, -38), (14.6, -31.8), (9, -28), (-9, -19), (-44, 13)]
    mass(m, temple, (-.013, -.011, 10.08), skip=(3, 4, 5, 6))
    lobby = [(-55.4, 17), (-48.9, 11.2), (-45, 11.4), (-38, 22.5), (-41.5, 25), (-45, 20.5), (-49.5, 24.6)]
    mass(m, lobby, (0, 0, 13.55), skip=(2, 3))
    mass(m, [(-49.5, 24.6), (-45, 20.5), (-39, 22.7), (-46, 29)], (0, 0, 8.4), skip=(0, 1, 2))
    mass(m, [(-46, 29), (-39, 22.7), (-28.3, 38.4), (-35.8, 42)], (.03, -.032, 22.16), skip=(1,))
    mass(m, [(-34.4, 41.6), (-28, 39), (-19, 38), (-10.9, 40.2), (-25.5, 49)], (-.015, .006, 8.95), skip=(0, 1, 2))
    mass(m, [(-25.5, 49), (-10.9, 40.2), (-8.5, 44.7), (-20, 53.5)], (-.071, -.062, 8.21), skip=(0,))
    mass(m, [(-19, 37.6), (17.5, 24.4), (19.4, 28), (-8.5, 40.2), (-11.4, 40.3)], (0, 0, 9.65), skip=(0, 4))
    mass(m, [(16.6, 24.9), (19.4, 23.4), (22.8, 26.2), (20, 27.4)], (0, 0, 14.2), skip=(0,))
    # A covered passage continues beyond the lower sacristy on the plaza.
    mass(m, [(33.4, 5.7), (38.5, 2.9), (43.5, 8), (51, 3.9), (67, -4.6), (64.5, 8), (41.8, 17.5)], (0, 0, 8.65), skip=(0, 6))
    mass(m, [(39, -11.2), (45.1, -13.5), (50.6, 4), (43.5, 8), (36, 4), (35, -9.8)], (0, 0, 6.25), skip=(3, 4))

    slot(m, lobby[0], lobby[1], 4.6, 0, 3.7, 6.4)
    slot(m, lobby[6], lobby[0], 5.3, 6.2, 5.2, 5.4, PANE)
    slot(m, temple[1], temple[2], 5, 0, 7.5, 7.4)       # blank portal, no sculpture
    m.light(8.8, -42.8, 4, 7.5, "ffc98d")
    walk = m.wall(temple[0], temple[1])
    for i in range(8):
        slot(m, *temple[:2], 7+i*4.1, 5.1, 2.6, 3.3, ROOM if i in (2, 5) else PANE)
    if m.detail:
        for i in range(9):
            walk.panel(4.95+i*4.1, .3, .22, 9.6, JOINT, .08)
    passage = m.wall((51, 3.9), (67, -4.6))
    passage.panel(10.6, 0, 12, 6.3, DEEP, .12)
    m.light(*passage.xy(9, 2), 3, 7, "ffc98d")
    east = m.wall((45.1, -13.5), (50.6, 4))
    for s, w in ((3.2, 1.5), (9.8, 2.4), (15.1, 1.2)):
        east.panel(s, .1, w, 3.1, DEEP, .1)


def louvers(m, a, b, inner, outer, top, base, rows, cols, seed):
    """Stacked canted glass over alabaster. Rows step outward as they descend."""
    side = m.wall(a, b)
    n = side.length
    step = (top-base)/rows

    def out(z):
        return inner+(outer-inner)*(top-z)/(top-base)

    for r in range(rows):
        z1 = top-r*step
        z0 = z1-step
        o1, o0 = out(z1)-.25, out(z0)+.25
        m.quad(side.pt(0, z0+.12, o0), side.pt(n, z0+.12, o0), side.pt(n, z1, o1), side.pt(0, z1, o1), PANE)
        m.quad(side.pt(0, z0, o0-.5), side.pt(n, z0, o0-.5), side.pt(n, z0+.12, o0), side.pt(0, z0+.12, o0), FRAME)
        for c in range(cols):
            if (c*7+r*11+c*r+seed) % 19 < 2:
                s, w = n*(c+.5)/cols, n/cols*.8
                f, g = .2, .82
                m.quad(*[side.pt(s+u, z0+step*t, o0+(o1-o0)*t+.07)
                         for u, t in ((-w/2, f), (w/2, f), (w/2, g), (-w/2, g))], ROOM)
        if m.detail:
            for c in range(cols+1):
                s = min(n-.07, max(.07, n*c/cols))
                m.quad(side.pt(s-.07, z0+.12, o0+.05), side.pt(s+.07, z0+.12, o0+.05),
                       side.pt(s+.07, z1, o1+.05), side.pt(s-.07, z1, o1+.05), FRAME)
    # Solid returns close the two ends of the hanging window.
    for s, d in ((0, -1), (n, 1)):
        hint = (d*side.cs, d*side.sn, 0)
        toward(m, [side.pt(s, top, -.1), side.pt(s, top, inner), side.pt(s, base, outer), side.pt(s, base, -.1)],
               hint, FRAME)
    toward(m, [side.pt(0, base, 0), side.pt(n, base, 0), side.pt(n, base, outer), side.pt(0, base, outer)],
           (0, 0, -1), FRAME)


def crossing(p, q, a, b):
    d, e = np.subtract(q, p), np.subtract(b, a)
    t = np.cross([*np.subtract(a, p), 0], [*e, 0])[2] / np.cross([*d, 0], [*e, 0])[2]
    return tuple(float(v) for v in np.array(p)+t*d)


def nave(m):
    w, sw, inner = (-45, 11.1, 33.2), (-9.15, -20.45, 32.5), (-6.5, -10.5, 28.3)
    nw, tip, notch = (-36, 26, 25.6), (-28, 40.5, 26), (-22.3, 36.9, 25.6)
    north, north_e = (-20.9, 38.9, 32.6), (18.6, 23.2, 32.8)
    fold, east = (-28.3, 28, 25.7), (10.5, 16.4, 27.8)
    mid, k, c2, c3 = (10.5, 1, 29.1), (20.4, 3.5, 30.4), (20.9, -4.5, 31.2), (15.8, -9.5, 30.6)
    valley, s1, s2 = (15.9, -14.5, 31.2), (12.2, -30.2, 33.7), (17.6, -33.6, 33.9)
    q, a, e1 = (21, -31.3, 34.8), (28.4, -36.7, 34.7), (36.4, -17.1, 34.6)
    xa, xb = (39.3, -6.9, 36.5), (36.4, -16.8, 36.9)
    n1, n2, ne = (40.9, -7.5, 34.5), (44.6, .4, 34.7), (33.5, 6, 33.7)
    low_a = (*xa[:2], 34.2)
    for facet in ([w, sw, inner, nw], [north, fold, east, north_e], [nw, fold, notch, tip],
                  [nw, inner, mid, fold], [fold, mid, east], [east, mid, c2, k], [mid, inner, c3, c2],
                  [east, k, ne], [ne, k, low_a, n1, n2], [k, c2, c3, xb, xa],
                  [c3, valley, a, e1, (*xb[:2], 34.4)], [valley, q, a], [valley, s2, q], [inner, (12.5, -25.5, 33), s1, s2, valley, c3]):
        sheet(m, facet, SEAM)

    # Outer shell, going around from the Temple and Grand corner.
    for p, r, base in ((w, sw, 0), (tip, nw, 0), (nw, w, 0), (notch, tip, 0), (north, fold, 25.5),
                       (north_e, north, 0), (north, notch, 0), (s1, s2, 0), (s2, q, 0)):
        wall(m, p[:2], r[:2], base, p[2], r[2])
    m.quad((*fold[:2], 25.5), (*notch[:2], 25.5), (*notch[:2], 32), (*fold[:2], fold[2]), WALL)
    slot(m, tip[:2], nw[:2], 9.5, 21.3, 6, 2.5)
    if m.detail:
        side = m.wall(tip[:2], nw[:2])
        for i in range(5):
            side.panel(9.5, 21.55+i*.46, 5.8, .15, SMOOTH, .19)
    louvers(m, w[:2], (-22.4, -8.9), .1, 2, 32.1, 12.6, 11, 11, 3)
    louvers(m, (16, 24.2), (-19.5, 38.4), .55, 2.6, 31.9, 11.8, 11, 12, 8)
    slot(m, s1[:2], s2[:2], 1.1, 12.3, 1.7, 18.5)

    # The plaza front falls away behind the roof edge, with an open upper corner.
    b, b2, n0 = (30.4, -23), (29.5, -22.5), (40.4, 2.45)
    sill = 21.5
    A, Q = a[:2], q[:2]
    wall(m, Q, A, 0, sill, sill, SMOOTH, 3)
    wall(m, A, b, 0, sill, sill, SMOOTH, 3)
    front, south = m.wall(A, b), m.wall(Q, A)
    f, g, back = front.xy(6), south.xy(4.2), (25.5, -30.2)
    wall(m, Q, g, sill, 34.7, 34.4, SMOOTH, 3)
    wall(m, f, b, sill, 31.7, 28.9, SMOOTH, 3)
    m.cap([g, A, f, back], sill, SMOOTH)
    m.quad((*g, sill), (*back, sill), (*back, 33.3), (*g, 33.3), SOFFIT)
    m.quad((*back, sill), (*f, sill), (*f, 33.3), (*back, 33.3), PANE)
    front.box(1.15, sill, 2.3, .7, 34-sill, SMOOTH, -.36)
    sheet(m, [(*g, 33.3), (*A, 33.8), (*f, 33.3), (*back, 33.3)], SOFFIT, True)
    m.quad((*g, 33.3), (*A, 33.8), (*A, 34.7), (*g, 34.6), SMOOTH)
    m.quad((*A, 33.8), (*f, 33.3), (*f, 34.05), (*A, 34.05), SMOOTH)
    if m.detail:
        glazing = m.wall(back, f)
        for i in range(1, 6):
            glazing.panel(glazing.length/2, sill+i*1.8, glazing.length, .13, FRAME, .06)
        for i in range(1, 3):
            glazing.panel(glazing.length*i/3, sill, .13, 11.8, FRAME, .06)
    m.quad((*b, 0), (*b2, 0), (*b2, 28.7), (*b, 28.9), SMOOTH)
    ra, rb = crossing(xa[:2], k[:2], b2, n0), crossing(xb[:2], c3[:2], b2, n0)
    wall(m, b2, rb, 0, 28.7, 27.2, SMOOTH, 3)
    wall(m, rb, ra, 0, 27.2, 27.4, SMOOTH, 3)
    wall(m, ra, n0, 0, 27.4, 19.5, SMOOTH, 3)
    wall(m, n0, ne[:2], 0, 34.5, 33.7)
    # Thin roof edges, then the deep triangular soffits.
    edge = .65
    for p, r in ((a, e1), (n1, n2), (low_a, n1)):
        m.quad((p[0], p[1], p[2]-edge), (r[0], r[1], r[2]-edge), r, p, SMOOTH)
    toward(m, [(*A, 34), (*e1[:2], 33.95), (*rb, 27.2), (*b2, 28.7), (*b, 28.9), (*f, 31.7)], (.5, -.2, -1), SOFFIT)
    toward(m, [(*n1[:2], 33.85), (*n2[:2], 34.05), (*n0, 19.5), (*ra, 27.4), (*xa[:2], 33.6)], (.5, -.2, -1), SOFFIT)
    toward(m, [n2, (*n0, 34.5), (*n0, 19.5), (*n2[:2], 34.05)], (.4, 1, 0), WALL)

    lantern(m, xa, xb, ra, rb, k, c3)


def lantern(m, xa, xb, ra, rb, k, c3):
    """The suspended glass box and its slender concrete cross."""
    foot, heel = 20.9, 16.4
    m.quad((*xb[:2], foot), (*xa[:2], foot), xa, xb, FRAME)
    m.quad((*rb, heel), (*xb[:2], foot), xb, (*rb, 34.8), PANE)
    m.quad((*xa[:2], foot), (*ra, heel), (*ra, 34.6), xa, PANE)
    toward(m, [(*xb[:2], foot), (*xa[:2], foot), (*ra, heel), (*rb, heel)], (.4, 0, -1), DEEP)
    # Glazed upstands close the box where it rises between the two roofs.
    toward(m, [k, xa, (*xa[:2], 34.2)], (.4, 1, 0), PANE)
    toward(m, [c3, xb, (*xb[:2], 34.4)], (-.4, -1, 0), PANE)
    face = m.wall(xb[:2], xa[:2])
    n = face.length
    centre, stem = n*.52, .95
    for left, right in ((.12, centre-stem/2), (centre+stem/2, n-.12)):
        columns = 2
        width = (right-left)/columns
        for c in range(columns):
            s = left+width*(c+.5)
            rows = 7
            for r in range(rows):
                h = (32.5-foot-.2)/rows
                face.panel(s, foot+.2+r*h, width-.13, h-.14, ALABASTER, .05)
            face.panel(s, 33.65, width-.13, 2.7, ALABASTER, .05)
    face.box(centre, foot, stem, .55, 36.55-foot, SMOOTH, .02)
    face.box(n/2, 32.5, n+.1, .5, 1, SMOOTH, .02)
    for a, b in (((*rb,), xb[:2]), (xa[:2], (*ra,))):
        side = m.wall(a, b)
        if m.detail:
            for i in range(1, 9):
                side.panel(side.length/2, foot+i*1.62, side.length, .12, FRAME, .05)
            for i in range(1, 4):
                side.panel(side.length*i/4, foot, .11, 13.5, FRAME, .05)
    if m.detail:
        for i in range(1, 6):
            t = i/6
            p, r = [tuple(np.array(u)*(1-t)+np.array(v)*t) for u, v in ((xb[:2], xa[:2]), (rb, ra))]
            m.wire((*p, foot-.05), (*r, heel-.05), .055, FRAME)


def railing(m, p, z, dx, dy):
    """A small service rail stands on each high chapel corner."""
    q = p[0]+dx, p[1]+dy
    for x, y in (p, q):
        m.beam((x, y, z-.3), (x, y, z+1.15), .055, FRAME, 4)
    for h in (.6, 1.12):
        m.beam((*p, z+h), (*q, z+h), .05, FRAME, 4)


def chapels(m):
    south = [(-6.5, -10.5), (-9.7, -22.5), (9.7, -37.2), (12.5, -25.5)]
    north = [(10.5, 16.5), (33.5, 6), (41.8, 17.5), (21, 25.5)]
    mass(m, south, (.454, .57, 49.36), 0, SEAM)
    mass(m, north, (-.236, -.53, 51.51), 0, SEAM)
    slot(m, south[1], south[2], 20.8, 13.6, 1.9, 16.4)
    slot(m, south[2], south[3], 4.2, 17.6, .45, 10.2, ROOM)
    railing(m, (11.7, -25.3), 40.15, -1.1, .85)
    railing(m, (32.6, 6.7), 40.1, -1.2, .55)


def campanile(m):
    n, w, s, e = SHAFT
    mass(m, [(-4.2, 74.8), n, e, (5.8, 67)], (0, 0, 13.35), pitch=3, skip=(1,))
    mass(m, SHAFT, (0, 0, 27.8), tint=SMOOTH, pitch=3)
    e2, n2, inner = (5.5, 65.6), (-3.6, 71.5), (.5, 63.4)
    mass(m, [n, w, s, e2], (0, 0, 31.7), 27.8, tint=SMOOTH, pitch=3)
    mass(m, [n2, w, s, e2], (0, 0, 34.7), 31.7, tint=SMOOTH, pitch=3)
    top = (.178, -.173, 58.93)
    mass(m, [n2, w, inner, s, e2], top, 34.7, tint=SMOOTH, pitch=3)

    # Bells sit in tall, shaded cuts under three slanting shelves.
    left, right, rear = m.wall(w, inner), m.wall(inner, s), m.wall(e2, n2)
    for face, at, width, z in ((left, 9.4, 4.4, 36), (right, 3.1, 3.1, 36.2), (rear, 7.3, 2.9, 36.6)):
        face.panel(at, z, width, 9, DEEP, .07)
        for i in range(3):
            y = z+3.2+i*2.5
            m.quad(face.pt(at-width/2, y, .09), face.pt(at+width/2, y+.65, .09),
                   face.pt(at+width/2, y+1.05, .32), face.pt(at-width/2, y+.4, .32), SMOOTH)
        for i in range(2 if m.detail else 1):
            x, y = face.xy(at-width*.2+i*width*.42, .12)
            m.column(x, y, z+.7, .56, 1.25, BELL, 8 if m.detail else 5, .28)
    slot(m, w, inner, 1.5, 34.9, .8, 9.4)
    # Freestanding metal cross on the high western corner.
    x, y = -11.35, 64.85
    m.beam((x, y, 44.8), (x, y, 51.9), .13, FRAME, 4)
    m.beam((x-1.35, y-1.2, 50.4), (x+1.35, y+1.2, 50.4), .13, FRAME, 4)
    for p, z in (((-1, 56.5), 4), ((-10, 61.8), 4)):
        m.light(*p, z, 7, "ffcf98")


def garden(m):
    for x, y, h, kind in ((.5, 45.5, 10.8, "oak"), (-7, 53, 7.5, "oak"), (14.6, 45.4, 9, "oak"),
                          (14.8, 36.8, 9, "oak"), (13.2, 53, 8.4, "oak"), (-14.5, 56.8, 8.6, "oak")):
        m.tree(x, y, 0, h, kind)


def build(m):
    low_ranges(m)
    nave(m)
    chapels(m)
    campanile(m)
    garden(m)
