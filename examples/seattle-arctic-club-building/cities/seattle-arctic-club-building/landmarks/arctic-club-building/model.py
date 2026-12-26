"""Arctic Club Building, 700 Third Avenue, Seattle.

Cherry Street is on the negative Y side and Third Avenue on the negative X side.
Heights start at the sidewalk on the street corner.
"""
from math import cos, pi, sin

from art import ashlar, ceramic, glass, lit, metal, standing_seam, warm

PLACE = dict(name="Arctic Club Building", at=[-122.33192417, 47.60384266], angle=31.6,
             group="attraction", view=[-1, -2, 18, 18.7, 57, 4], detail=60,
             replace=[[-16.9, -18.5, 16.9, 18.5]],
             lot=dict(ground=[-18.6, -20.2, 17.9, 18.55], surface="plaza"))

CREAM = ashlar("eee8da")
TRIM = "f3eee2"
SHADE = "d9d0be"
GRANITE = ashlar("aaa59c")
TEAL = "5e98a1"
BLUE = "8fb9c0"
CORAL = "dba182"
PINK = "cf9d93"
PANE = glass("4b5d66")
SHOP = glass("2d3438")
ROOF = standing_seam("c3c9cb")
DECK = "b3b0a8"
TAN = "c2b69b"
DARK = metal("3b4144")
AWNING = "2f7fae"
ROOM = warm("c8a878")

X, Y = 16.9, 18.5          # half the 33.8 by 37.0 m envelope
R = 1.25                   # rounded street corners
RETURN = -13.8             # end of the terra cotta on the alley side
HALF = .875                # half a window opening
SILLS = [9.95, 13.55, 16.85, 20.1, 23.4, 26.65, 29.95]
HEADS = [12.35, 16.1, 19.35, 22.65, 25.9, 29.2, 32.0]
DEEP = -.42


def q(u, v):
    """Survey frame to model frame."""
    return u-10.5, v-14.8


def up(m, points, tint):
    (a, b, _), (c, d, _), (e, f, _) = points[:3]
    if (c-a)*(f-b)-(d-b)*(e-a) < 0:
        points = points[::-1]
    (m.tri if len(points) == 3 else m.quad)(*points, tint)


def bend(cx, start, r):
    return [(cx+r*cos(start+i*pi/10), -Y+R+r*sin(start+i*pi/10)) for i in range(6)]


BENDS = ((-X+R, pi), (X-R, 1.5*pi))


def street(out, end=RETURN):
    """The street frontage from the north party wall round to the alley."""
    return [(-X-out, Y)]+[p for b in BENDS for p in bend(*b, R+out)]+[(X+out, end)]


def sweep(m, profile, tint, end=RETURN):
    """Profile runs upward on the outside, as (projection, height, tint)."""
    for (a, z, *_), (b, h, *t) in zip(profile, profile[1:]):
        lower, upper = street(a, end), street(b, end)
        for i in range(len(lower)-1):
            m.quad((*lower[i], z), (*lower[i+1], z), (*upper[i+1], h), (*upper[i], h), t[0] if t else tint)


def hexagon(m, w, s, z, rx, rz, tint, out):
    p = [w.pt(s+rx*cos(i*pi/3), z+rz*sin(i*pi/3), out) for i in range(6)]
    for i in range(1, 5):
        m.tri(p[0], p[i], p[i+1], tint)


def strip(m, w, a, b, z, h, tint, out, lip=False):
    """A long face with its exposed top and, optionally, its soffit."""
    m.quad(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, h, out), w.pt(a, h, out), tint)
    m.quad(w.pt(a, h, out), w.pt(b, h, out), w.pt(b, h, DEEP), w.pt(a, h, DEEP), tint)
    if lip:
        m.quad(w.pt(a, z, DEEP), w.pt(b, z, DEEP), w.pt(b, z, out), w.pt(a, z, out), tint)


def pier(m, w, a, b, z, h, tint, back=DEEP, out=0):
    for s, t, o, p in ((a, b, out, out), (a, a, back, out), (b, b, out, back)):
        m.quad(w.pt(s, z, o), w.pt(t, z, p), w.pt(t, h, p), w.pt(s, h, o), tint)


def walrus(m, w, s, half):
    """One glazed panel with ribs, an oval, a head and a pair of tusks."""
    if not m.detail:
        hexagon(m, w, s, 11.45, .3, .52, CORAL, .06)
        return
    for t in (-.42, -.21, 0, .21, .42):
        w.panel(s+t*half/.6, 10.15, .11, 2.05, BLUE, .035)
    hexagon(m, w, s, 11.4, .5, .74, TRIM, .11)
    hexagon(m, w, s, 11.42, .3, .5, CORAL, .15)
    m.ellipsoid(*w.xy(s, .24), 12.12, .27, .31, .27, TRIM, 6, 4, w.angle)
    for t in (-.09, .09):
        m.tri(w.pt(s+t-.05, 11.98, .5), w.pt(s+t, 11.36, .42), w.pt(s+t+.05, 11.98, .5), "fffaf0")


def upper(m, w, start, stop, centers, face):
    """Seven office floors behind continuous piers."""
    w.panel((start+stop)/2, 9.8, stop-start, 22.3, TEAL, DEEP)
    marks = [start]+[e for c in sorted(centers) for e in (c-HALF, c+HALF)]+[stop]
    for a, b in zip(marks[::2], marks[1::2]):
        if b-a < .02:
            continue
        pier(m, w, a, b, 9.8, 32.1, CREAM)
        if b-a > .9:
            s = (a+b)/2
            w.panel(s, 30.0, min(b-a-.16, 1.02), 2.0, CORAL, .025)
            if m.detail:
                for i in range(4):
                    hexagon(m, w, s, 30.28+i*.49, .2, .2, BLUE, .05)
            walrus(m, w, s, min((b-a)/2, .6))
    for f, head in enumerate(HEADS[:-1]):
        strip(m, w, start, stop, head, SILLS[f+1], CREAM, -.07, m.detail)
    for i, c in enumerate(centers):
        for f, (sill, head) in enumerate(zip(SILLS, HEADS)):
            tall = head-sill
            tint = ROOM if (i*7+f*11+face*5+i*f*3) % 19 < 3 else PANE
            if m.detail:
                w.panel(c, sill+.1, 1.53, tall*.47, tint, DEEP+.05)
                w.panel(c, sill+tall*.47+.19, 1.53, tall*.53-.3, tint, DEEP+.09)
            else:
                w.panel(c, sill+.1, 1.53, tall-.2, tint, DEEP+.05)
            if not f:
                continue
            first = f == 1
            w.panel(c, sill-(.88 if first else .55), 1.22, .36 if first else .23, CORAL, -.04)
            if m.detail:
                h = .34 if first else .2
                w.box(c, sill-h, 2.36 if first else 2.02, .5, h, TRIM, .13 if first else .03)
                if first:
                    hexagon(m, w, c, sill-.7, .2, .2, BLUE, 0)
                    for t in (-.9, .9):
                        w.box(c+t, 12.5, .24, .3, .71, TRIM, .02)
                else:
                    for t in (-.8, .8):
                        w.panel(c+t, sill-.6, .17, .4, SHADE, 0)
    if m.detail:
        for c in centers:
            for t in (-.62, 0, .62):
                hexagon(m, w, c+t, 32.31, .14, .12, BLUE, .23)


def mezzanine(m, w, a, b, n, side, group):
    """A bank of tall windows between slender colonnettes."""
    wide = (b-a)/n
    for i in range(n):
        s = a+(i+.5)*wide
        on = (i*3+group*5+side) % 11 < 2
        w.panel(s, 5.62, wide-.22, 2.95, ROOM if on else PANE, DEEP+.04)
        if m.detail:
            w.panel(s, 7.68, wide-.22, .1, TEAL, DEEP+.07)
        if i:
            pier(m, w, a+i*wide-.13, a+i*wide+.13, 5.55, 8.65, TRIM, DEEP, -.12)


def awning(m, w, a, b):
    e = 1.35
    m.quad(w.pt(a, 3.05, e), w.pt(b, 3.05, e), w.pt(b, 4.3, .04), w.pt(a, 4.3, .04), AWNING)
    m.quad(w.pt(a, 2.75, e), w.pt(b, 2.75, e), w.pt(b, 3.05, e), w.pt(a, 3.05, e), AWNING)
    m.tri(w.pt(a, 3.05, .04), w.pt(a, 3.05, e), w.pt(a, 4.3, .04), AWNING)
    m.tri(w.pt(b, 3.05, e), w.pt(b, 3.05, .04), w.pt(b, 4.3, .04), AWNING)


def canopy(m, w, s):
    """The rounded entrance awning on Third Avenue, left blank."""
    n, e, r = 8 if m.detail else 4, 1.6, 1.95
    arc = [(s-r*cos(i*pi/n), 2.75+1.55*sin(i*pi/n)) for i in range(n+1)]
    for (a, z), (b, h) in zip(arc, arc[1:]):
        m.quad(w.pt(a, z, e), w.pt(b, h, e), w.pt(b, h, .04), w.pt(a, z, .04), AWNING)
        m.tri(w.pt(s, 2.75, e), w.pt(b, h, e), w.pt(a, z, e), AWNING)


def portal(m, w, a, b):
    """Cherry Street steps. The hill is levelled, so they reach the corner grade."""
    back, c = -4.6, (a+b)/2
    w.panel(c, 4.45, b-a, 3.95, CREAM, back)
    for s, o, p in ((a, 0, back), (b, back, 0)):
        m.quad(w.pt(s, 0, o), w.pt(s, 0, p), w.pt(s, 8.4, p), w.pt(s, 8.4, o), CREAM)
    m.quad(w.pt(a, 8.4, back), w.pt(b, 8.4, back), w.pt(b, 8.4, 0), w.pt(a, 8.4, 0), TRIM)
    w.panel(c, 4.45, 2.3, 3.05, "7a4b33", back+.05)
    for t in (-.52, .52):
        w.panel(c+t, 4.7, .8, 2.4, warm("a87f52"), back+.1)
    n = 14 if m.detail else 5
    run, rise = 3.5/n, 4.45/n
    for i in range(n):
        o, z = .1-i*run, i*rise
        e = o-run if i < n-1 else back
        m.quad(w.pt(a, z, o), w.pt(b, z, o), w.pt(b, z+rise, o), w.pt(a, z+rise, o), "d2cdc2")
        m.quad(w.pt(a, z+rise, o), w.pt(b, z+rise, o), w.pt(b, z+rise, e), w.pt(a, z+rise, e), "e8e4da")
    for s in (a+.5, b-.5):
        w.box(s, 0, .95, .95, 4.45, CREAM, -.35)
        m.column(*w.xy(s, -.35), 4.45, .32, 3.55, TRIM, 10 if m.detail else 6, .27, cap=False)
        w.box(s, 8.0, .82, .82, .4, TRIM, -.35)
    for s in (a-.35, b+.35):
        x, y = w.xy(s, .62)
        m.box(x, y, 0, .44, .44, .5, GRANITE)
        m.column(x, y, .5, .08, 2.6, DARK, 6)
        m.ellipsoid(x, y, 3.3, .26, .26, .26, lit("ffe6b4"), 6, 4)
        m.light(x, y, 3.3, 4.5, "ffd08a")
    m.light(*w.xy(c, -1.6), 7.6, 5.5, "ffc878")


def pennant(m, w, s, z, tint):
    m.beam(w.pt(s, z, .05), w.pt(s, z+1.75, 1.5), .05, DARK, 3)
    p = [w.pt(s, z+1.62, 1.4), w.pt(s, z+.75, .67), w.pt(s, z-1.0, .75), w.pt(s, z-.7, 1.3)]
    m.quad(*p, tint)
    m.quad(*p[::-1], tint)


def lower(m, w, start, stop, bays, groups, side):
    """Storefront and mezzanine. Groups hold a kind and the bays they span."""
    pitch = abs(bays[1]-bays[0])
    edge = []
    for n, (kind, g) in enumerate(groups):
        a = max(min(bays[i] for i in g)-pitch/2+.48, start)
        b = min(max(bays[i] for i in g)+pitch/2-.48, stop)
        mid, wide = (a+b)/2, b-a
        edge.append((a, b))
        if kind == "portal":
            portal(m, w, a, b)
            strip(m, w, a, b, 8.4, 9.05, TRIM, -.02)
            continue
        w.panel(mid, 5.5, wide, 3.2, TEAL, DEEP)
        strip(m, w, a, b, 4.3, 5.58, CREAM, -.04)
        strip(m, w, a, b, 8.62, 9.05, CREAM, -.04, True)
        if m.detail:
            w.panel(mid, 4.72, wide-.2, .46, SHADE, -.01)
        mezzanine(m, w, a, b, 4 if wide > 3 else 2, side, n)
        if kind == "wall":
            w.panel(mid, 0, wide, 4.3, GRANITE, -.04)
            continue
        w.panel(mid, 0, wide, 4.3, "4a3f3a", DEEP)
        for i in range(3):
            on = kind != "shop" and (i+n+side) % 2 == 0
            w.panel(a+(i+.5)*wide/3, .5, wide/3-.14, 3.0, warm("b98a58") if on else SHOP, DEEP+.05)
        if kind == "awning":
            awning(m, w, a-.2, b+.2)
            m.light(*w.xy(mid, .9), 2.5, 4.2, "ffc27a")
        elif kind == "entry":
            canopy(m, w, mid)
            m.light(*w.xy(mid, 1.1), 2.5, 5, "ffc27a")
        else:
            strip(m, w, a, b, 3.5, 4.3, "4b4540", .02)
    marks = [start]+[e for pair in sorted(edge) for e in pair]+[stop]
    for a, b in zip(marks[::2], marks[1::2]):
        if b-a > .02:
            pier(m, w, a, b, 0, 9.05, CREAM)


def corners(m):
    for b in BENDS:
        ring = bend(*b, R)
        for a, c in zip(ring, ring[1:]):
            for z, h, tint in ((0, 1.1, GRANITE), (1.1, 9.05, CREAM), (9.8, 32.1, CREAM)):
                m.quad((*a, z), (*c, z), (*c, h), (*a, h), tint)
        # Two walrus panels share each rounded corner.
        ring = bend(*b, R+.07)
        for i in (0, 3):
            w = m.wall(ring[i], ring[i+2])
            walrus(m, w, w.length/2, .5)
            if m.detail:
                for k in range(4):
                    hexagon(m, w, w.length/2, 30.28+k*.49, .2, .2, BLUE, .03)


def cornice(m):
    sweep(m, [(0, 8.98), (.15, 9.08), (.15, 9.4, SHADE), (.42, 9.62), (.42, 9.8), (0, 9.86)], TRIM)
    end = -13.4
    profile = [(0, 32.05), (.2, 32.12), (.2, 32.5), (.4, 32.75, SHADE), (.4, 33.2), (1.15, 33.68, SHADE),
               (1.3, 34.0), (1.3, 34.5), (1.24, 34.9), (1.08, 34.9), (.95, 34.4), (-.2, 34.3), (-.35, 33.7)]
    sweep(m, profile, TRIM, end)
    # Close the end over the alley.
    p, hub = [(X+o, end, z) for o, z, *_ in profile], (X, end, 33.6)
    for a, b in zip(p, p[1:]+p[:1]):
        m.tri(hub, b, a, TRIM)
    if not m.detail:
        return
    runs = [((-X, Y), (-X, -Y+R), 36), ((-X+R, -Y), (X-R, -Y), 32), ((X, -Y+R), (X, end), 4)]
    for a, b, n in runs:
        w = m.wall(a, b)
        step = w.length/n
        for i in range(n):
            m.box(*w.xy((i+.5)*step, .73), 33.12, .42, .68, .44, TRIM, w.angle, top=False)
            if i:
                w.panel(i*step, 33.38, .13, .13, lit("ffdc96"), .84)
        for i in range(n//2):
            tint, z = ((CORAL, 34.74), (BLUE, 34.66))[i % 2]
            hexagon(m, w, (2*i+1)*step, z, .27, .3, tint, 1.36)
    for cx, first in BENDS:
        for i in range(3):
            a = first+(i+.5)*pi/6
            m.box(cx+1.98*cos(a), -Y+R+1.98*sin(a), 33.12, .42, .68, .44, TRIM, a+pi/2, top=False)


def plain(m, w, centers, wide, pair=True, seed=0):
    """Six floors of cream-framed windows in a painted wall."""
    for i, c in enumerate(centers):
        for f in range(6):
            z = 14.75+f*3.28
            tint = ROOM if (i*5+f*7+seed+i*f) % 17 < 2 else PANE
            w.panel(c, z-.12, wide+.26, 1.92, "e6dccb", .04)
            if m.detail and pair:
                for t in (-.25, .25):
                    w.panel(c+t*wide, z, wide/2-.07, 1.68, tint, .08)
                w.panel(c, z+.8, wide-.07, .07, "e6dccb", .11)
            else:
                w.panel(c, z, wide, 1.68, tint, .08)


def rear(m):
    """Painted walls on the alley and around the low court."""
    def wall(a, b, z, h, tint=PINK):
        w = m.wall(q(*a), q(*b))
        w.panel(w.length/2, z, w.length, h-z, tint, 0)
        return w
    east = wall((27.4, 1), (27.4, 9.4), 0, 34.7)
    plain(m, east, [1.5, 4.0], .85, False, 3)
    plain(m, east, [6.7], 1.25, True, 8)
    plain(m, wall((27.4, 9.4), (7.8, 9.4), 13.65, 33.7), [2.4, 5.9, 9.4, 12.9, 16.6], 1.7, True, 1)
    plain(m, wall((7.8, 9.4), (7.8, 33.3), 13.65, 33.7), [2.2, 6.0, 9.8, 13.6, 17.4], 1.7, True, 6)
    wall((7.8, 33.3), (-6.4, 33.3), 0, 34.7)
    # Low ballroom block behind the two wings.
    m.cap([q(7.8, 9.4), q(27.1, 9.4), q(27.1, 33), q(7.8, 33)], 13.65, "77766f")
    for a, b in (((27.4, 9.4), (27.4, 33.3)), ((27.4, 33.3), (7.8, 33.3))):
        w = wall(a, b, 0, 14.1, "a69f93")
        n = w.length
        m.quad(w.pt(0, 14.1), w.pt(n, 14.1), w.pt(n, 14.1, -.3), w.pt(0, 14.1, -.3), "b8b2a6")
        m.quad(w.pt(n, 13.65, -.3), w.pt(0, 13.65, -.3), w.pt(0, 14.1, -.3), w.pt(n, 14.1, -.3), "a69f93")


def skylight(m):
    """The shallow ribbed roof over the domed ballroom."""
    x, y = q(17.9, 18.03)
    m.column(x, y, 13.65, 7.8, .75, "8b9184", 24, cap=False)
    m.lathe(x, y, [(7.8, 14.4), (5.9, 15.05), (3.4, 15.9), (0, 16.3)], metal("87917f"), 24)
    pane = ceramic("cdd6c8")
    for i in range(24):
        c, s = cos((i+.5)*pi/12), sin((i+.5)*pi/12)
        for r0, z0, r1, z1, half in ((7.3, 14.57, 6.05, 15.0, .062), (5.6, 15.15, 3.8, 15.76, .058)):
            m.quad(*[(x+r*c-t*r*s, y+r*s+t*r*c, z+.07) for r, z, t in
                     ((r0, z0, -half), (r0, z0, half), (r1, z1, half), (r1, z1, -half))], pane)


def roof(m):
    # Gutter deck behind the cornice.
    m.cap([q(*p) for p in ((-6.1, -3.4), (27.1, -3.4), (27.1, 9.4), (7.8, 9.4), (7.8, 33.3), (-6.1, 33.3))],
          33.7, DECK)
    # First penthouse, a low metal roof that climbs away from both streets.
    a, b, c = (-5.1, -2.35), (26.3, -2.35), (26.3, 9.4)
    ring = [a, b, c, (7.8, 9.4), (7.8, 21), (5.9, 21), (5.9, 33.3), (-5.1, 33.3)]
    for i, (p, r) in enumerate(zip(ring, ring[1:]+ring[:1])):
        w = m.wall(q(*p), q(*r))
        w.panel(w.length/2, 33.7, w.length, 3.05, "bdb7ad" if i in (0, 7) else PINK, 0)
        if i in (0, 7):
            for k in range(10):
                w.panel((k+.5)*w.length/10, 34.6, w.length/10-.7, 1.55,
                        ROOM if (k*3+i) % 10 < 2 else PANE, .05)

    def slope(*points, tint=ROOF):
        up(m, [(*q(u, v), z) for u, v, z in points], tint)
    slope((*a, 36.75), (2, 4.2, 37.9), (2, 21, 37.9), (-5.1, 21, 36.75))
    slope((-5.1, 21, 36.75), (2, 21, 37.4), (2, 33.3, 37.4), (-5.1, 33.3, 36.75))
    slope((2, 21, 37.4), (5.9, 21, 36.75), (5.9, 33.3, 36.75), (2, 33.3, 37.4))
    slope((*a, 36.75), (*b, 36.75), (20, 4.2, 37.6), (2, 4.2, 37.9))
    slope((*b, 36.75), (*c, 36.75), (20, 4.2, 37.6))
    slope((*c, 36.75), (12.5, 9.4, 36.75), (12.5, 4.2, 37.8), (20, 4.2, 37.6))
    # Close the step in the ridge and the gable at the party wall.
    m.tri((*q(2, 21), 37.4), (*q(-5.1, 21), 36.75), (*q(2, 21), 37.9), PINK)
    m.tri((*q(5.9, 33.3), 36.75), (*q(-5.1, 33.3), 36.75), (*q(2, 33.3), 37.4), PINK)
    # Upper penthouse, wrapped round the inner corner of the court.
    outer = [q(*p) for p in ((2, 4.2), (12.5, 4.2), (12.5, 9.4), (7.8, 9.4), (7.8, 21), (2, 21))]
    inner = [q(*p) for p in ((4.2, 6.2), (10.4, 6.2), (10.4, 7.4), (5.7, 7.4), (5.7, 18.8), (4.2, 18.8))]
    m.prism(outer, 36.6, 41.55, PINK, cap=False)
    m.prism(outer, 41.55, 42.4, TAN, roof=inner)
    for i, n in ((5, 5), (0, 3), (3, 4)):
        w = m.wall(outer[i], outer[(i+1) % 6])
        for k in range(n):
            w.panel((k+.5)*w.length/n, 38.9, 1.5, 1.5, ROOM if k == 1 else PANE, .05)
    if m.detail:
        m.edge(outer, 41.55, .09, DARK, 4)
    # Parapets over the alley and beside the court.
    for u, v, w, d in ((27.25, 4.7, .3, 9.4), (7.65, 26, .3, 10)):
        m.box(*q(u, v), 33.7, w, d, 1, PINK, bottom=False)
    # Boiler flue at the party wall.
    x, y = q(8.35, 31.9)
    m.box(x, y, 13.65, 2.5, 2.4, 25.1, PINK, bottom=False, top=False)
    m.box(x, y, 38.75, 2.8, 2.7, .6, DARK)
    # Cooling plant and a condenser.
    x, y = q(20.8, 27.8)
    m.box(x+.9, y, 13.65, 9.6, 3.6, 2.05, "8a8982", bottom=False)
    for t in (-1.9, 1.9):
        m.box(x+t, y, 15.7, 3.6, 3.2, 3.0, "3e4547", bottom=False)
        m.column(x+t, y, 18.7, 1.25, .8, DARK, 10 if m.detail else 6)
    m.box(*q(14.1, 6.9), 37, 2.4, 2.2, 2.2, "c8cbc8", bottom=False)


def flag(m):
    x, y = q(-5.0, -2.9)
    m.column(x, y, 33.7, .11, 11.8, metal("cfd3d3"), 6, .06)
    m.ellipsoid(x, y, 45.65, .17, .17, .17, "8e8a5c", 6, 4)

    # Hangs out over the street corner. Broad stripes are enough at this scale.
    def cloth(s, t, z, h, tint):
        p = [(x-.77*s, y-.64*s, z-.35*s), (x-.77*t, y-.64*t, z-.35*t),
             (x-.77*t, y-.64*t, z+h-.35*t), (x-.77*s, y-.64*s, z+h-.35*s)]
        m.quad(*p, tint)
        m.quad(*p[::-1], tint)
    for i in range(7):
        cloth(1.15 if i > 3 else .08, 2.75, 43.4+i*.24, .24, "f1ece4" if i % 2 else "b93b42")
    cloth(.08, 1.15, 43.4+4*.24, .72, "34476f")


def build(m):
    south = m.wall((-X, -Y), (X, -Y))
    west = m.wall((-X, Y), (-X, -Y))
    alley = m.wall((X, -Y), (X, Y))
    s_bays = [2.125+i*(2*X-4.25)/10 for i in range(11)]
    w_bays = [2*Y-2.125-i*(2*Y-4)/11 for i in range(12)]
    upper(m, south, R, 2*X-R, s_bays, 0)
    upper(m, west, 0, 2*Y-R, w_bays, 1)
    upper(m, alley, R, Y+RETURN, [2.4], 2)
    lower(m, south, R, 2*X-R, s_bays, [("awning", (0, 1)), ("awning", (2, 3)), ("awning", (4, 5)),
          ("portal", (6, 7)), ("wall", (8, 9)), ("wall", (10,))], 0)
    lower(m, west, 0, 2*Y-R, w_bays, [("awning", (0, 1)), ("awning", (2, 3)), ("entry", (4, 5)),
          ("shop", (6, 7)), ("shop", (8, 9)), ("shop", (10, 11))], 1)
    pier(m, alley, R, Y+RETURN, 0, 9.05, CREAM)
    corners(m)
    cornice(m)
    rear(m)
    skylight(m)
    roof(m)
    for s in (w_bays[3]-1.5, w_bays[5]-1.5):
        pennant(m, west, s, 5.3, "8b3f49")
    pennant(m, south, s_bays[6]-1.48, 8.4, "8b3f49")
    pennant(m, south, s_bays[6]-1.48, 13.9, "5d6a9a")
    flag(m)
