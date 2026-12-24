"""Hardy Memorial Tower · San Diego State University.

Local metres from the middle of the shaft. Z is NAVD elevation less 132.2 m.
The renderer settles vertices within 0.1 m of zero, so sills stay above that.
"""
from math import cos, pi, sin
from art import brass, clay, glass, lit_stone, metal, rectangle, warm

PLACE = dict(name='Hardy Memorial Tower', at=[-117.07215253, 32.77714066],
             angle=0, group="attraction", view=[5, 11, 15, 18.95, 60, -32],
             anchor=[0, 0, 41.4], detail=60, replace=[])

STUCCO = "fcf3e0"
SHADE = "eee3cd"
TRIM = lit_stone("fbf4e4")
TILE = clay("c2643f")
RIDGE = "a94f33"
GREEN = "3f6f66"
COPPER = metal("7fa69a")
DARK = glass("2f4a4d")
ROOM = warm("4a5548")

# Lidar levels
DECK, RAIL = 32.42, 33.8
EAVE, PEAK, TIP = 37.1, 38.85, 40.3


def opening(w, s, z, width, h, lamp=False, arched=False, bars=2, out=.03):
    """A steel sash in a green frame, with the same pane at both scales."""
    shape = w.arch if arched else w.panel
    steps = dict(n=8 if w.model.detail else 5) if arched else {}
    if w.model.detail:
        shape(s, z-.09, width+.2, h+.18, GREEN, out, **steps)
        w.box(s, z-.2, width+.34, .22, .12, TRIM, out+.05)
    shape(s, z, width, h, ROOM if lamp else DARK, out+.04, **steps)
    if w.model.detail:
        w.panel(s, z, .07, h, GREEN, out+.075)
        for i in range(1, bars+1):
            w.panel(s, z+(h-(width/2 if arched else 0))*i/(bars+1), width, .06, GREEN, out+.08)


def gable(m, x0, x1, y0, y1, z, eave, ridge, over=.42):
    """A hall below a shallow tiled gable. The bounds are the tile edges."""
    a, b, mid = x0+over, x1-over, (x0+x1)/2
    slope = (ridge-eave)/(mid-x0)
    top = eave+over*slope-.14
    plan = [(a, y0+.18), (b, y0+.18), (b, y1-.18), (a, y1-.18)]
    m.prism(plan, z, top, STUCCO, cap=False)
    for y, flip in ((y0+.18, 1), (y1-.18, -1)):
        p = [(a, y, top), (b, y, top), (mid, y, ridge-.14)]
        m.tri(*(p if flip == 1 else [p[1], p[0], p[2]]), STUCCO)
    m.quad((x0, y1, eave), (x0, y0, eave), (mid, y0, ridge), (mid, y1, ridge), TILE)
    m.quad((x1, y0, eave), (x1, y1, eave), (mid, y1, ridge), (mid, y0, ridge), TILE)
    # Tile thickness at the verge and eaves, and the shaded soffits.
    t = .2
    for y, s in ((y0, 1), (y1, -1)):
        for u, v in ((x0, mid), (mid, x1)):
            zu, zv = (eave, ridge) if u == x0 else (ridge, eave)
            q = [(u, y, zu-t), (v, y, zv-t), (v, y, zv), (u, y, zu)]
            m.quad(*(q if s == 1 else q[::-1]), RIDGE)
    m.quad((x0, y1, eave-t), (x0, y0, eave-t), (x0, y0, eave), (x0, y1, eave), RIDGE)
    m.quad((x1, y0, eave-t), (x1, y1, eave-t), (x1, y1, eave), (x1, y0, eave), RIDGE)
    m.quad((x0, y0, eave-t), (x0, y1, eave-t), (a, y1, eave-t), (a, y0, eave-t), SHADE)
    m.quad((b, y0, eave-t), (b, y1, eave-t), (x1, y1, eave-t), (x1, y0, eave-t), SHADE)
    m.wire((mid, y0, ridge+.03), (mid, y1, ridge+.03), .13, "d4805a")
    return m.walls(plan)


def lantern(m):
    """Open belfry with a real arch through every side."""
    r, t, half, spring, sill = 1.36, .3, .62, DECK+2.55, DECK+.02
    top = EAVE-.1
    ring = rectangle(0, 0, 2*r, 2*r)
    n = 8 if m.detail else 5
    for w in m.walls(ring):
        c = w.length/2
        # The curve runs from the right springing to the left.
        curve = [(c+half*cos(pi*i/n), spring+half*sin(pi*i/n)) for i in range(n+1)]
        for depth, flip in ((0, False), (-t, True)):
            faces = [[(0, sill), (c-half, sill), (c-half, top), (0, top)],
                     [(c+half, sill), (2*r, sill), (2*r, top), (c+half, top)]]
            faces += [[q, p, (p[0], top), (q[0], top)] for p, q in zip(curve, curve[1:])]
            for f in faces:
                if flip:
                    f = f[::-1]
                m.quad(*[w.pt(*p, depth) for p in f], SHADE if flip else STUCCO)
        jamb = [(c+half, sill)]+curve+[(c-half, sill)]
        for p, q in zip(jamb, jamb[1:]):
            m.quad(w.pt(*p, 0), w.pt(*p, -t), w.pt(*q, -t), w.pt(*q, 0), TRIM)
        if m.detail:
            # A slim raised band around the arch.
            for i in range(n):
                a, b = pi*i/n, pi*(i+1)/n
                m.quad(*[w.pt(c+k*cos(g), spring+k*sin(g), .05)
                         for k, g in ((half+.04, a), (half+.2, a), (half+.2, b), (half+.04, b))], TRIM)
    m.box(0, 0, top-.02, 2*r+.2, 2*r+.2, .14, TRIM)
    # Slightly bell-cast tile cap, with a pointed metal finial.
    levels = [(1.72, EAVE), (1.08, EAVE+.62), (.27, PEAK)]
    m.box(0, 0, EAVE-.14, 3.44, 3.44, .14, RIDGE, top=False)
    for (a, z), (b, h) in zip(levels, levels[1:]):
        m.prism(rectangle(0, 0, 2*a, 2*a), z, h, TILE, roof=rectangle(0, 0, 2*b, 2*b))
        if m.detail:
            for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
                m.wire((a*sx, a*sy, z+.02), (b*sx, b*sy, h+.02), .07, "d4805a")
    m.column(0, 0, PEAK-.05, .3, .14, COPPER, 8)
    m.lathe(0, 0, [(.2, PEAK), (.23, PEAK+.6), (0, TIP)], COPPER, 8 if m.detail else 5)
    # The bell hangs from a cross beam.
    m.box(0, 0, DECK+3.0, 2.2, .16, .16, "665746")
    m.lathe(0, 0, [(.47, DECK+1.95), (.36, DECK+2.2), (.29, DECK+2.72), (.1, DECK+3.0)],
            brass("8c7448"), 12 if m.detail else 6)


def balcony(m, w):
    """Small corbelled ledge high on a side of the shaft."""
    s, z = w.length/2, 25.6
    w.box(s, z, 2.5, .95, .26, TRIM, .47)
    if m.detail:
        for i in (-1, 0, 1):
            w.box(s+i*.92, z-.42, .3, .7, .42, STUCCO, .35)
            w.box(s+i*.92, z-.86, .3, .4, .44, STUCCO, .2)
    else:
        w.box(s, z-.8, 2.1, .5, .8, STUCCO, .25)
    opening(w, s, z+.26, 1.05, 2.5, bars=3)


def tower(m):
    shaft = rectangle(0, 0, 7.36, 7.36)
    m.prism(shaft, -2, DECK-.48, STUCCO, cap=False)
    # Deck and two-step cornice at the measured platform edge.
    m.box(0, 0, DECK-.48, 7.5, 7.5, .2, TRIM, top=False)
    m.box(0, 0, DECK-.28, 7.74, 7.74, .28, TRIM, top="cfc3ad")
    south, east, north, west = m.walls(shaft)
    # Few openings interrupt the pale shaft.
    opening(south, 3.68, 15.4, .72, 2.2)
    opening(north, 3.68, 28.1, .72, 2.2)
    opening(north, 3.68, 15.4, .72, 2.2)
    balcony(m, east)
    balcony(m, west)
    for s in (2.5, 5.15):
        opening(south, s, 1.95, 1.15, 2.2, lamp=s > 3)
    # Doorway beside the hall, facing the lawn walk.
    east.arch(2.1, .55, 1.85, 3.15, TRIM, .03, 8 if m.detail else 5)
    east.arch(2.1, .55, 1.45, 2.92, GREEN, .07, 8 if m.detail else 5)
    if m.detail:
        east.panel(2.1, .6, .05, 2.2, "28473f", .1)
        for i in (-1, 1):
            east.panel(2.1+i*.33, 1.85, .4, .85, DARK, .1)
        east.box(2.1, .3, 2.5, 1.1, .5, SHADE, .55)
        m.light(*east.pt(2.1, 3.9, .7), 5, "ffce8d")
    # Verdigris guard rail around the open terrace.
    r = 3.48
    corners = rectangle(0, 0, 2*r, 2*r)
    for (a, b), (c, d) in zip(corners, corners[1:]+corners[:1]):
        m.wire((a, b, RAIL), (c, d, RAIL), .045, "6f9a90")
        m.wire((a, b, DECK+.16), (c, d, DECK+.16), .03, "6f9a90")
        n = 24 if m.detail else 4
        for i in range(n):
            x, y = a+(c-a)*i/n, b+(d-b)*i/n
            m.wire((x, y, DECK), (x, y, RAIL), .042 if i % (n//4) == 0 else .017, "6f9a90")
    lantern(m)
    # Uplight on the lawn front and a soft lamp in the belfry.
    m.light(0, -6.2, 1.3, 11, "ffd9a0")
    m.light(0, 0, DECK+3.5, 4.5, "ffcf90")


def build(m):
    tower(m)

    # Old library hall. Its gable carries the building name, left blank here.
    south, east, _, west = gable(m, .78, 17.08, 1.9, 30.8, -4.2, 9.42, 11.9)
    mid = 8.93-1.2
    for i in (-1, 1):
        opening(south, mid+i*.72, 5.7, 1.12, 2.35, arched=True)
    for s, on in ((mid-.5, False), (mid+5.2, True)):
        opening(south, s, 1.85, 1.35, 1.85, lamp=on)
    if m.detail:
        # Clustered round vents under the peak.
        for j in range(3):
            for i in range(3):
                south.panel(mid+(i-1)*.27, 9.35+j*.27, .15, .15, "52483c", .03)
        for i in range(5):
            south.panel(mid-1.2+i*.27, .95, .15, .15, "52483c", .03)
    for i in range(7):
        s = 2.4+i*3.96
        opening(east, s, 5.35, 1.5, 2.75, lamp=i in (1, 4), arched=True)
        if i > 2:
            opening(east, s, .5, 1.35, 1.9, lamp=i == 5)
    # West clerestory above the flat annex.
    for i in range(5):
        opening(west, 2.3+i*3.7, 7.05, 1.3, 1.45, lamp=i == 2, bars=1)

    # Lower north hall.
    _, east, north, west = gable(m, .78, 17.08, 30.8, 49.0, -6, 7.5, 10.03)
    for i in range(5):
        s = 1.8+i*3.55
        opening(east, s, 3.45, 1.4, 2.4, lamp=i in (0, 3))
        opening(east, s, .55, 1.4, 1.8, lamp=i == 2)
    for i in range(3):
        opening(north, 3.7+i*4.05, 3.45, 1.4, 2.4, lamp=i == 1)
    if m.detail:
        for i in range(3):
            for j in range(3):
                north.panel(7.73+(i-1)*.27, 7.9+j*.27, .15, .15, "52483c", .03)

    # Flat-roofed strip along the west side.
    plan = [(-7.0, 10.1), (1.3, 10.1), (1.3, 52.4), (-7.0, 52.4)]
    m.prism(plan, -6, 6.35, SHADE, cap=False)
    m.box(-2.85, 31.25, 6.35, 8.5, 42.5, .25, TRIM, top="b9b5aa")
    if m.detail:
        m.box(-3.4, 14.4, 6.6, 1.1, 1.1, .45, metal("c3c5c0"))
        m.box(-2.2, 38.5, 6.6, .8, .8, .35, metal("c3c5c0"))
    _, _, north, west = m.walls(plan)
    for i in range(10):
        s = 2.3+i*4.19
        opening(west, s, 3.35, 1.9, 1.9, lamp=i in (2, 7))
        opening(west, s, .55, 1.9, 1.65, lamp=i == 5)
    for s in (2.3, 6.0):
        opening(north, s, 3.35, 1.5, 1.9)

    # Flue at the east eave, visible from the lawn.
    m.column(16.2, 27.6, 9.3, .13, 1.55, metal("8d9490"), 6)
