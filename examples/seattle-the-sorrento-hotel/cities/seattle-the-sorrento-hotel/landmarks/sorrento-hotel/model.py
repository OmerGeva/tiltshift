"""The Sorrento Hotel, First Hill. Madison Street is on the negative Y side, Terry Avenue on +X."""
from math import atan2, cos, pi, sin
from art import (ashlar, brick, glass, leaf, metal, pavers, rectangle,
                 shingle, warm, washed)

PLACE = dict(
    name="Sorrento Hotel", at=[-122.32676599, 47.60894947], angle=28.9, group="attraction",
    view=[0, 0, 13, 18.45, 60, -68], detail=70,
    replace=[[(-17.5, -18.2), (-3.8, -18.2), (-1.85, -15.9), (-1.85, -1.15), (2.8, 3.5),
              (16.1, 3.5), (18, 6.5), (18, 17.6), (-15.5, 18.4), (-18.2, 15.2)]],
    lot=dict(ground=[-18.3, -18.3, 18.7, 18.6], surface="plaza"),
)

RED = brick("a4675a")
PLAIN = brick("9b665a")
CREAM = ashlar("dccfb6")
SHADE = ashlar("b9aa90")
BASE = washed("cdc6b9")
SLATE = shingle("5d6166")
DECK = "85847f"
EAVE = "b3a78f"
PANE = glass("3d4a55")
ROOM = warm("b9a27c")
LOUVRE = metal("4b423d")
IRON = metal("2c302f")
HEDGE = leaf("40603a")

# Metres above the courtyard. Six rows of rooms sit over a painted base.
BELT, TERRACE, CROWN = 4.2, 19.3, 20.0
SILLS = [4.95+2.95*i for i in range(5)]

A, B = (-1.85, -1.15), (2.8, 3.5)      # mouth of the concave entrance bay
FRONT = [(-17.5, -18.2), (-3.8, -18.2), (-3.8, -15.9), (-1.85, -15.9), (-1.85, -11.1),
         (-2.92, -11.1), (-2.92, -4.6), (-1.85, -4.6), A]
BACK = [B, (5.9, 3.5), (5.9, 4.57), (11.7, 4.57), (11.7, 3.5), (16.1, 3.5), (16.1, 6.5),
        (18, 6.5), (18, 17.6), (-7.5, 17.6), (-7.5, 18.4), (-15.5, 18.4), (-18.2, 15.2),
        (-18.2, -.4), (-17.5, -.4)]


def bay(s, d):
    """Along the mouth of the entrance bay, then into the building."""
    k = .5**.5
    return (A[0]+(s-d)*k, A[1]+(s+d)*k)


BOWL = [bay(*p) for p in ((.35, .02), (.85, 1.9), (2.1, 3.0), (4.48, 3.0), (5.73, 1.9), (6.23, .02))]
SHAFT = FRONT + BOWL + BACK


def occupied(*key):
    n = 7
    for k in key:
        n = (n*31+k*17+5) % 101
    return n % 9 < 2


def opening(m, w, s, z, wide, high, key, sill=True, blind=False, trim=None):
    lit = not blind and occupied(*key)
    if trim and m.detail:
        w.panel(s, z-.1, wide+.36, high+.28, trim, .04)
    w.panel(s, z, wide, high, LOUVRE if blind else ROOM if lit else PANE, .08)
    if m.detail:
        if not blind:
            w.panel(s, z+high*.49, wide, .09, SHADE, .12)
        if sill:
            w.box(s, z-.17, wide+.3, .26, .17, CREAM, .1)


def arch_top(m, w, left, right, spring, rise, top, depth, tint, out=0, n=8):
    """Brick over a shallow segmental arch, with its soffit."""
    n = n if m.detail else 4
    pts = [(left+(right-left)*i/n, spring+rise*sin(pi*i/n)**.8) for i in range(n+1)]
    for (s, z), (t, y) in zip(pts, pts[1:]):
        m.quad(w.pt(s, z, out), w.pt(t, y, out), w.pt(t, top, out), w.pt(s, top, out), tint)
        m.quad(w.pt(s, z, out-depth), w.pt(t, y, out-depth), w.pt(t, y, out), w.pt(s, z, out), SHADE)
        if m.detail:
            m.quad(w.pt(s, z, out+.07), w.pt(t, y, out+.07), w.pt(t, y+.3, out+.07),
                   w.pt(s, z+.3, out+.07), CREAM)
    m.quad(w.pt(left, top, out), w.pt(right, top, out), w.pt(right, top, out-depth),
           w.pt(left, top, out-depth), DECK)


def parapet(m, a, b):
    w = m.wall(a, b)
    s = w.length/2
    w.box(s, TERRACE, w.length, .36, CROWN-TERRACE-.2, RED, -.18, top=False)
    w.box(s, CROWN-.2, w.length+.1, .56, .2, CREAM, -.14)


def sweep(m, w, path, height, inner, outer, tint):
    """A cornice that follows a line of (distance, height) points."""
    for (s, z), (t, y) in zip(path, path[1:]):
        a, b, c, d = (w.pt(s, z, outer), w.pt(t, y, outer), w.pt(t, y+height, outer), w.pt(s, z+height, outer))
        e, f, g, h = (w.pt(s, z, inner), w.pt(t, y, inner), w.pt(t, y+height, inner), w.pt(s, z+height, inner))
        m.quad(a, b, c, d, tint)
        m.quad(d, c, g, h, tint)
        m.quad(e, f, b, a, SHADE)
    for (s, z), flip in ((path[0], True), (path[-1], False)):
        q = [w.pt(s, z, outer), w.pt(s, z, inner), w.pt(s, z+height, inner), w.pt(s, z+height, outer)]
        m.quad(*(q[::-1] if flip else q), tint)


def street_front(m, w, offsets, face):
    """The matching Madison and Terry fronts: five bays under a broken pediment."""
    c = w.length/2
    half = offsets[-1]+1.35
    for f, z in enumerate(SILLS):
        for i, t in enumerate(offsets):
            opening(m, w, c+t, z, 1.12, 1.72, (face, f, i), sill=f < 4, blind=face == 0 and i == 2,
                    trim=CREAM if f == 4 else None)
    z = SILLS[4]
    w.box(c, z-.42, 2*half, .5, .3, CREAM, .2)
    w.box(c, z+1.9, 2*half, .34, .3, CREAM, .12)
    edge = [(-half-.25, 18.75), (-half*.55, 18.95), (-half*.27, 19.55), (0, 19.85)]
    edge = [(c+s, y) for s, y in edge + [(-s, y) for s, y in edge[-2::-1]]]
    for (s, y), (t, x) in zip(edge, edge[1:]):
        m.quad(w.pt(s, z+2.15, .1), w.pt(t, z+2.15, .1), w.pt(t, x, .1), w.pt(s, y, .1), CREAM)
    sweep(m, w, edge, .34, -.02, .72, SHADE)
    sweep(m, w, [(s, y+.34) for s, y in edge], .28, -.02, 1.15, CREAM)
    if m.detail:
        mids = [(a+b)/2 for a, b in zip(offsets, offsets[1:])]
        for t in [-half+.22, *mids, half-.22]:
            w.box(c+t, z-.2, .36, .5, 1.1, CREAM, .22)
            w.box(c+t, z+.9, .46, .72, .75, CREAM, .32)
        for i in range(24):
            t = -half+2*half*(i+.5)/24
            y = next(a+(b-a)*(c+t-s)/(q-s) for (s, a), (q, b) in zip(edge, edge[1:]) if s <= c+t <= q)
            w.box(c+t, y-.2, .2, .4, .26, CREAM, .4)
    for i, t in enumerate(offsets):
        if m.detail:
            w.arch(c+t, .5, 1.62, 2.95, RED if face else SHADE, .04, 8)
        w.arch(c+t, .55, 1.2, 2.68, ROOM if face and i in (1, 3) else PANE, .08, 8 if m.detail else 4)


def oculus(m, w, s):
    """Round window in a carved surround. Ornament reduced to plain blocks."""
    z = 17.55
    def disk(r, out, tint, n):
        c = w.pt(s, z, out)
        ring = [w.pt(s+r*sin(2*pi*i/n), z-r*sin(2*pi*i/n+pi/2), out) for i in range(n)]
        for i in range(n):
            m.tri(c, ring[i], ring[(i+1) % n], tint)
    n = 12 if m.detail else 8
    disk(.86, .1, CREAM, n)
    disk(.43, .16, PANE, n)
    w.panel(s, z+.75, 1.05, .42, CREAM, .1)
    m.tri(w.pt(s-.75, z+1.12, .13), w.pt(s+.75, z+1.12, .13), w.pt(s, z+1.6, .13), CREAM)
    if m.detail:
        for t in (-1, 1):
            w.panel(s+t*.93, z-.22, .3, .44, CREAM, .12)
        m.tri(w.pt(s-.4, z-.75, .12), w.pt(s, z-1.6, .12), w.pt(s+.4, z-.75, .12), CREAM)


def court_wing(m, wall, recess, piers, face):
    """Four bays recessed under one arch, between two brick towers."""
    s0, s1 = piers
    w = wall
    for k, s in enumerate((s0/2, (s1+w.length)/2)):
        for f, z in enumerate(SILLS[:4]):
            opening(m, w, s, z, .98, 1.6, (face, f, 8+k))
        oculus(m, w, s)
    r = recess
    c, step = r.length/2, r.length/4.15
    for f, z in enumerate(SILLS):
        for i in range(4):
            opening(m, r, c+(i-1.5)*step, z, 1.02, 1.66 if f < 4 else 1.55, (face, f, i), False,
                    trim=CREAM if f == 4 else None)
        r.box(c, z-.2, r.length-.25, .36, .2, CREAM, .14)
        if m.detail:
            for i in range(5):
                r.box(c+(i-2)*step*.98, z-.44, .2, .3, .24, CREAM, .12)
    if m.detail:
        for i in range(5):
            r.box(c+(i-2)*step*.98, SILLS[4], .26, .4, 1.45, CREAM, .12)
            r.box(c+(i-2)*step*.98, SILLS[4]+.95, .34, .62, .6, CREAM, .2)
    arch_top(m, w, s0, s1, 17.75, .95, TERRACE, 1.07, RED)
    if m.detail:
        for s in (s0+.18, s1-.18):
            w.box(s, 16.3, .42, .72, 1.5, CREAM, -.12)
    # Blind arches along the painted base.
    for i in range(4):
        if m.detail:
            r.arch(c+(i-1.5)*step, .5, 1.12, 2.75, SHADE, .05, 7)
        r.arch(c+(i-1.5)*step, .6, .86, 2.5, ROOM if i in (1, 2) else PANE, .09, 7 if m.detail else 3)


def tower(m, x, y, w, d, faces):
    """Terra cotta belvedere with a wide hipped roof."""
    m.box(x, y, TERRACE-.35, w+.3, d+.3, .5, CREAM)
    m.box(x, y, TERRACE+.15, w, d, 3.35, CREAM, top=False, bottom=False)
    m.box(x, y, 23.3, w+2.05, d+2.05, .24, EAVE, top=False)
    m.prism(rectangle(x, y, w+2.05, d+2.05), 23.54, 24.85, SLATE, roof=rectangle(x, y, .3, .3))
    for i, s in enumerate(m.walls(rectangle(x, y, w, d))):
        c = s.length/2
        if i in faces:
            if m.detail:
                s.arch(c, 19.75, 1.5, 2.65, SHADE, .05, 8)
            s.arch(c, 19.95, 1.08, 2.25, PLAIN if faces[i] else PANE, .1, 8 if m.detail else 4)
        if m.detail:
            for t in (-c+.25, -c+.8, c-.8, c-.25):
                s.box(c+t, 22.55, .2, .85, .75, SHADE, .42)
            for t in (-c+.3, c-.3):
                s.box(c+t, 19.45, .5, .16, 3.1, CREAM, .07)


def entrance(m):
    w = m.wall(A, B)
    c = w.length/2
    for i, (a, b) in enumerate(zip(BOWL, BOWL[1:])):
        f = m.wall(a, b)
        at = [f.length/2] if i != 2 else [f.length*.26, f.length*.74]
        for level, z in enumerate(SILLS):
            if i in (0, 4):
                continue
            for j, s in enumerate(at):
                opening(m, f, s, z, .98, 1.62, (5, level, i, j), False)
            f.box(f.length/2, z-.19, f.length-.1, .3, .19, CREAM, .1)
    # Ceiling of the bay, its arch and the open balcony above it.
    m.cap([A]+BOWL+[B], TERRACE, DECK)
    m.cap(([A]+BOWL+[B])[::-1], 18.85, SHADE)
    arch_top(m, w, 0, w.length, 17.75, 1.0, TERRACE, .35, RED)
    parapet(m, A, B)
    # Painted vestibule front with a low arch and an unlettered tile band.
    w.arch(c, 0, 3.5, 2.95, SHADE, .05, 10 if m.detail else 5)
    w.arch(c, 0, 3.0, 2.68, warm("dba765"), .1, 10 if m.detail else 5)
    if m.detail:
        for s in (-1, 0, 1):
            w.panel(c+s*.95, 0, .11, 2.35, LOUVRE, .14)
        w.panel(c, 2.0, 2.95, .1, LOUVRE, .15)
        for s in (-1, 1):
            w.box(c+s*2.1, 1.3, .42, .5, 1.7, CREAM, .22)
            w.box(c+s*2.95, 4.2, .5, .8, 1.35, CREAM, -.35)
    w.panel(c, 3.3, 4.9, .6, CREAM, .05)
    w.box(c, 3.05, .9, .3, 1.3, CREAM, .18)
    m.light(*w.xy(c, 1.6), 1.8, 7, "ffcd8a")
    # Lunette over the balcony. Its sign field is blank.
    f = m.wall((-3.7, 1.5), (0, 5.2))
    c = f.length/2
    n = 10 if m.detail else 6
    arc = [(c+1.95*sin(pi*(i/n-.5)), 22.2+1.9*sin(pi*i/n)) for i in range(n+1)]
    for r, out, tint in ((1, .55, CREAM), (.74, .6, metal("4a5358"))):
        mid = f.pt(c, 22.2, out)
        for (s, z), (t, y) in zip(arc, arc[1:]):
            p, q = ((c+(v-c)*r, 22.2+(u-22.2)*r) for v, u in ((s, z), (t, y)))
            m.tri(mid, f.pt(*q, out), f.pt(*p, out), tint)
    for (s, z), (t, y) in zip(arc, arc[1:]):
        m.quad(f.pt(s, z, .55), f.pt(t, y, .55), f.pt(t, y, -3.4), f.pt(s, z, -3.4), SLATE)


def eave_brackets(m, w, a, b, step=1.3):
    n = max(1, round((b-a)/step))
    for i in range(n+1):
        w.box(a+(b-a)*i/n, 21.55, .18, .62, .36, CREAM, .3)


def penthouse(m):
    ring = [(-17.5, -12.9), (-3.7, -12.9), (-3.7, 1.5), (0, 5.2), (16.1, 5.2), (16.1, 6.5),
            (18, 6.5), (18, 17.6), (-7.5, 17.6), (-7.5, 18.4), (-15.5, 18.4), (-18.2, 15.2),
            (-18.2, -.4), (-17.5, -.4)]
    eave = [(-18.4, -13.8), (-2.8, -13.8), (-2.8, 1.1), (.4, 4.3), (17, 4.3), (17, 5.6),
            (19.1, 5.6), (19.1, 18.5), (-6.9, 18.5), (-6.9, 19.2), (-15.9, 19.2), (-19, 15.5),
            (-19, -1.2), (-18.4, -1.2)]
    m.prism(ring, TERRACE, 21.9, PLAIN, cap=False)
    m.cap(eave[::-1], 21.9, EAVE)
    m.prism(eave, 21.9, 22.2, CREAM, SLATE)
    walls = m.walls(ring)
    if m.detail:
        for i, a, b in ((0, .4, 13), (1, 3, 8), (3, 6, 11.5), (5, .4, 1.7), (6, .4, 10.8),
                        (7, .4, 25), (11, .4, 15.2), (12, .1, .6), (13, .4, 12)):
            eave_brackets(m, walls[i], a, b)
    # Small attic windows behind the arches and at the two street ends.
    for i, spots in ((1, (3.1, 4.9, 6.7)), (3, (7, 8.8, 10.6)), (0, (2.2, 5, 7.8)),
                     (6, (1.2, 4, 7, 9.8)), (5, (.95,)), (11, (2.5, 5, 8, 11)), (13, (2.5, 5.5, 9))):
        for j, s in enumerate(spots):
            opening(m, walls[i], s, 20.2, 1.15, 1.15, (6, i, j), False)
    # South, north and corner roofs, then the taller diagonal hip between them.
    m.prism([(-18.4, -13.8), (-2.8, -13.8), (-2.8, 5), (-18.4, 5)], 22.2, 24.9, SLATE,
            roof=[(-13.3, -8.4), (-8.2, -8.4), (-8.2, 5), (-13.3, 5)])
    m.prism([(-11, 4.3), (17, 4.3), (19.1, 5.6), (19.1, 18.5), (-11, 18.5)], 22.2, 25.6, SLATE,
            cap=False, roof=[(-11, 11.5), (9.5, 11.5), (9.5, 11.5), (9.5, 11.5), (-11, 11.5)])
    m.prism([(-19, 0), (-7, 0), (-7, 19.2), (-15.9, 19.2), (-19, 15.5)], 22.2, 24, SLATE,
            roof=[(-17.3, 0), (-7, 0), (-7, 17.5), (-15.2, 17.5), (-17.3, 15)])
    a = atan2(-5, 5.5)
    def turn(points):
        return [(-10.25+u*cos(a)-v*sin(a), 10+u*sin(a)+v*cos(a)) for u, v in points]
    m.prism(turn([(-7.9, -2.4), (-5.2, -4.9), (8.2, -4.9), (8.2, 4.9), (-5.2, 4.9), (-7.9, 2.4)]),
            23.95, 27.2, SLATE, cap=False,
            roof=turn([(-3.7, 0), (-3.7, 0), (3.7, 0), (3.7, 0), (-3.7, 0), (-3.7, 0)]))
    # Lift house, stair head, chimneys and smaller roof equipment.
    m.box(-14.2, 3, 22, 7.5, 5, 3.7, PLAIN, top=DECK, bottom=False)
    m.box(-17.5, 5.9, 22, 1.9, 1.4, 5.6, PLAIN, bottom=False)
    m.box(-5.2, 16.2, 22, 3.6, 2.7, 4, PLAIN, top=DECK, bottom=False)
    m.box(-7.9, 17.5, 22, 1.1, 1.7, 5.5, PLAIN, bottom=False)
    for x, y, z, h, w in ((-11, 0, 24.9, 2.4, .5), (-17, -7, 22.7, 3.1, .5), (-8, -6, 24.4, .8, .7),
                          (-13, 3, 25.7, 1.7, .7)):
        m.box(x, y, z, w, w, h, metal("8b8f90"), bottom=False)


def flag(m):
    x, y = -11.55, 11.65
    if m.detail:
        m.column(x, y, 26.6, .09, 10.2, metal("d9dad6"), 6)
        for i in range(7):
            z = 33.4+i*.24
            for flip in (0, 1):
                p = [(x+.1, y-.1, z), (x+2, y-2.1, z), (x+2, y-2.1, z+.24), (x+.1, y-.1, z+.24)]
                m.quad(*(p[::-1] if flip else p), "f1ece2" if i % 2 else "b23a3d")
        for d in (-.04, .04):
            p = [(x+.1+d, y-.1+d, 34.12), (x+.9+d, y-.95+d, 34.12), (x+.9+d, y-.95+d, 35.08), (x+.1+d, y-.1+d, 35.08)]
            m.quad(*(p[::-1] if d < 0 else p), "35456f")
    else:
        m.column(x, y, 26.6, .11, 10.2, metal("d9dad6"), 3)
        p = [(x+.1, y-.1, 33.4), (x+2, y-2.1, 33.4), (x+2, y-2.1, 35.08), (x+.1, y-.1, 35.08)]
        m.quad(*p, "c98c8a")
        m.quad(*p[::-1], "c98c8a")


def courtyard(m):
    m.cap([(-1.85, -17.7), (18.7, -17.7), (18.7, 6.4), (-1.85, 6.4)], .05, pavers("b7ab9a"))
    # Hedge and fence on the Madison wall, and the shorter Terry hedge.
    m.box(6.4, -16.5, 0, 14.6, 1.3, 2.6, HEDGE, bottom=False)
    m.box(6.4, -17.35, 0, 15.8, .3, .75, BASE, bottom=False)
    m.box(6.4, -17.3, .75, 15, .12, 1.15, metal("29443b"), bottom=False)
    m.box(17.9, -8.3, 0, 1.2, 9.6, 2.5, HEDGE, bottom=False)
    m.box(18.6, -8.3, 0, .2, 10, .7, BASE, bottom=False)
    for x, y in ((14.6, -17.3), (18.5, -13.5), (18.5, -3.2), (18.5, .4)):
        m.box(x, y, 0, .7, .7, 1.5, BASE, bottom=False)
        if m.detail:
            m.box(x, y, 1.5, .86, .86, .14, CREAM)
    # Terrace planters.
    for i in range(5):
        m.box(2.6+i*2.05, -3.1, 0, 1.6, .7, .6, "dedbd3" if i % 2 else IRON, bottom=False)
        m.box(2.6+i*2.05, -3.1, .6, 1.4, .55, .55, HEDGE, bottom=False)
    for i in range(2):
        m.box(11.7, -4.9-i*1.8, 0, .7, 1.4, .5, "dedbd3", bottom=False)
        m.box(11.7, -4.9-i*1.8, .5, .55, 1.2, .5, HEDGE, bottom=False)
    n = 14 if m.detail else 7
    m.column(12.4, -9.8, 0, 1.35, .5, CREAM, n, cap=glass("6e8b92"))
    m.column(12.4, -9.8, .5, .2, 1.9, CREAM, 6)
    m.column(12.4, -9.8, 1.35, .25, .22, CREAM, n, upper=.75)
    # Planting against the walls.
    m.box(-.9, -7.8, 0, 1.2, 5.6, 1.3, HEDGE, bottom=False)
    m.box(8.8, 2.8, 0, 5, 1.1, 1.3, HEDGE, bottom=False)
    m.tree(18.1, 1.5, 0, 10.4)
    m.tree(13.4, .2, 0, 6.8)
    for x, y in ((3, -11), (9, -13), (14, -4)):
        m.light(x, y, .3, 5, "ffcf94")


def terry_balcony(m, w):
    c = w.length/2
    w.box(c, 4.02, w.length, 1.0, .14, IRON, .55)
    m.wire(w.pt(.05, 5.15, 1.02), w.pt(w.length-.05, 5.15, 1.02), .035, IRON)
    if m.detail:
        for i in range(27):
            s = .05+(w.length-.1)*i/26
            m.wire(w.pt(s, 4.16, 1.02), w.pt(s, 5.15, 1.02), .016, IRON)
        for i in range(5):
            s = .4+(w.length-.8)*i/4
            m.wire(w.pt(s, 3.3, .05), w.pt(s, 4.02, .9), .045, IRON)
    if m.detail:
        for t in (-1.35, 1.35):
            w.box(c+t, 2.15, .26, .26, .6, warm("ffc36c"), .3)
            m.light(*w.xy(c+t, .5), 2.4, 3.5, "ffc77e")
        for i in range(8):
            t, u = pi*i/8, pi*(i+1)/8
            p, q = ((c-.8*sin(v+pi/2), 2.55+.8*sin(v)) for v in (t, u))
            m.quad(w.pt(*p, .1), w.pt(*p, .85), w.pt(*q, .85), w.pt(*q, .1), IRON)
        # Iron stair from the balcony toward the courtyard corner.
        for d in (-.75, 0):
            m.beam((18+d, 6.4, 4.1), (18+d, 2.8, .1), .07, IRON, 4)
            m.wire((18+d, 6.4, 5.1), (18+d, 2.8, 1.1), .03, IRON)
        for i in range(12):
            t = (i+.5)/12
            m.box(17.62, 6.4-3.6*t, 4.1-4*t, .78, .26, .05, IRON)


def build(m):
    base = FRONT + BACK
    m.prism(base, 0, BELT, BASE, cap=SHADE)
    m.prism(SHAFT, BELT, TERRACE, RED, DECK)
    walls = m.walls(base)
    for i in (0, 1, 2, 3, 5, 7, 9, 11, 13, 14, 15, 16):
        w = walls[i]
        w.box(w.length/2, BELT-.22, w.length+.16, .3, .26, CREAM, .05)
    # Low parapets around the open terraces.
    for a, b in (((-17.5, -18.2), (-3.8, -18.2)), ((-3.8, -18.2), (-3.8, -15.9)),
                 ((-17.5, -13.3), (-17.5, -18.2)), ((-1.85, -11.1), (-1.85, -4.6)),
                 ((5.9, 3.5), (11.7, 3.5))):
        parapet(m, a, b)
    street_front(m, walls[0], [-4.6, -3, 0, 3, 4.6], 0)
    street_front(m, walls[16], [-3.9, -2.45, 0, 2.45, 3.9], 1)
    court_wing(m, m.wall((-1.85, -15.9), A), m.wall((-2.92, -11.1), (-2.92, -4.6)), (4.8, 11.3), 2)
    court_wing(m, m.wall(B, (16.1, 3.5)), m.wall((5.9, 4.57), (11.7, 4.57)), (3.1, 8.9), 3)
    entrance(m)
    tower(m, -3.75, -13.35, 3.8, 4.3, {0: False, 1: True, 3: False})
    tower(m, -3.75, -2.5, 3.6, 3.4, {1: False, 2: False})
    tower(m, 3.45, 5.3, 3.4, 3.5, {0: False, 3: False})
    tower(m, 14, 5.35, 3.8, 3.6, {0: True, 1: False, 3: False})
    penthouse(m)
    # Attic behind the Madison pediment, and the small chimney beside it.
    m.box(-9.6, -16.8, TERRACE, 3.9, 2.3, 2.2, PLAIN, top=DECK, bottom=False)
    m.box(-5.5, -15.9, TERRACE, .9, .9, 2.5, PLAIN, bottom=False)
    flag(m)
    # Plain alley and passage walls, with single windows in room groups.
    long = [(walls[21], (2, 3.6, 6.6, 8.2, 11, 14), 7), (walls[23], (2.2, 3.8, 6.8, 8.4, 11.6, 13.2, 16), 8),
            (walls[17], (2, 4.5, 8, 10.5, 14, 16.5, 20), 9), (walls[20], (2.1,), 10), (walls[19], (2.3, 5.7), 11)]
    for w, spots, face in long:
        for f, z in enumerate(SILLS):
            for i, s in enumerate(spots):
                if s < w.length-.6:
                    opening(m, w, s, z, 1.0, 1.65, (face, f, i), sill=False, trim=SHADE)
    courtyard(m)
    terry_balcony(m, walls[16])
