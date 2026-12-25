"""Miners Landing, the 1902 pier shed on Seattle's Pier 57.

Site coordinates (u, v) run along the shed, toward the city, and across it,
toward the north. `at` lies on the ridge. The recipe turns them so that
Alaskan Way is on the negative Y side of the model. Heights are above the deck.
"""
from math import hypot
from art import glass, metal, shingle, standing_seam, warm


def P(u, v):
    return (v, -u)


def front(v):    # Alaskan Way cuts the end of the shed at a slant
    return 54.55-.606*v


def back(v):     # inner side of the two storey block, under the false front
    return 42-.6*v


OUTLINE = [(-59.4, -15.6), (13.5, -15.6), (13.5, -18.9), (43, -18.9), (43, -22.6),
           (front(-22.6), -22.6), (front(15.2), 15.2), (32.6, 15.2), (32.6, 15.6), (-59.4, 15.6)]
# Canvas runs on the north walk, west to east, with their depth.
CANVAS = [(-47.6, -35.1, 2.4), (-34.3, -21.5, 1.95), (-16.6, 8.3, 1.75)]
LOT = [(-60.4, -16.6), (12.5, -16.6), (12.5, -19.9), (42, -19.9), (42, -23.6),
       (front(-23.6)+1.2, -23.6), (front(16.6)+1.2, 16.6), (9.3, 16.6), (9.3, 18.6), (-60.4, 18.6)]

PLACE = dict(name="Miners Landing", at=[-122.341507169, 47.606076357], angle=89.6,
             group="attraction", view=[0, -14, 4, 18.5, 55, -122], detail=46,
             replace=[[P(*p) for p in OUTLINE]]+[
                 [P(lo, 15.6), P(hi, 15.6), P(hi, 15.2+d), P(lo, 15.2+d)] for lo, hi, d in CANVAS],
             lot=dict(ground=[P(*p) for p in LOT], surface="plaza"))

RED = "a2402f"
RED_SHADE = "8c3629"
TRIM = "4b2d28"
DECK = "8b7565"
ROOF = shingle("7a6457")
TAR = "57534f"
SEAM = standing_seam("84958f")
PANE = glass("3d4b55")
STEEL = metal("8b8d8a")
YELLOW = "e8b534"
BLUE = "3d74ad"
EAVE, SHOULDER, UPPER, RIDGE = 5.75, 9.85, 11.0, 13.25


def face(m, a, b):
    return m.wall(P(*a), P(*b))


def poly(m, points, tint):
    """A planar roof face from (u, v, z) corners, counterclockwise from above."""
    p = [(*P(u, v), z) for u, v, z in points]
    for i in range(1, len(p)-1):
        m.tri(p[0], p[i], p[i+1], tint)


def slab(m, ring, z, top, tint, cap=None, bottom=False):
    m.prism([P(*p) for p in ring], z, top, tint, cap, bottom=bottom)


def panes(m, wall, spans, z, h, lamps, tone="97836a", out=.07):
    """Dark glazing, with the same few occupied bays at both scales."""
    if not m.detail:
        a, b = spans[0], spans[-1]
        s, e = a[0]-a[1]/2, b[0]+b[1]/2
        wall.panel((s+e)/2, z, e-s, h, PANE, out)
    for i, (s, w) in enumerate(spans):
        on = lamps(i)
        if m.detail:
            wall.panel(s, z-.1, w+.2, h+.2, TRIM, out-.03)
        if on or m.detail:
            wall.panel(s, z, w, h, warm(tone) if on else PANE, out+(0 if m.detail else .05))


def awning(m, wall, s, w, z, drop, out, tint=YELLOW, valance=.28):
    a, b = s-w/2, s+w/2
    top = [wall.pt(a, z, .05), wall.pt(b, z, .05)]
    low = [wall.pt(a, z-drop, out), wall.pt(b, z-drop, out)]
    m.quad(low[0], low[1], top[1], top[0], tint)
    wall.panel(s, z-drop-valance, w, valance, tint, out)
    if m.detail:
        for x, y in zip(top, low):
            foot = (x[0], x[1], y[2])
            m.tri(x, foot, y, tint)


def flag(m, u, v, z, h=2.35):
    x, y = P(u, v)
    m.wire((x, y, z), (x, y, z+h), .045, metal("d5d3ca"))
    # Streaming inland, small enough to keep the roofline.
    tip = (x+.35, y-1.15, z+h-.62)
    a, b = (x, y, z+h-.05), (x, y, z+h-1.0)
    m.tri(a, b, tip, YELLOW)


def long_roof(m):
    for s in (-1, 1):
        e = 15.65*s
        top, low = 7.45*s, 7.3*s
        corners = [(-47, e, EAVE), (back(e), e, EAVE), (back(top), top, SHOULDER), (-47, top, SHOULDER)]
        poly(m, corners if s < 0 else corners[::-1], ROOF)
        # The dark fascia gives the eaves a thin, continuous shadow.
        ends = ((-47, e), (back(e), e))
        face(m, *(ends if s < 0 else ends[::-1])).panel((back(e)+47)/2, EAVE-.3, back(e)+47, .3, TRIM, 0)
        # Clerestory wall between the lower roofs and the raised centre.
        ends = ((-47, low), (back(low), low))
        wall = face(m, *(ends if s < 0 else ends[::-1]))
        wall.panel(wall.length/2, SHOULDER-.1, wall.length, UPPER-SHOULDER+.1, RED_SHADE, 0)
        n = 18
        spans = [(wall.length*(i+.5)/n, 3.3) for i in range(n) if i % 3 != 1 or not m.detail]
        panes(m, wall, spans, 10.08, .62, lambda i: i in (3, 8), out=.05)
    # Gable walls beside the restaurant terrace.
    for s in (-1, 1):
        q = [(-47, 7.3*s, 3.2), (-47, 15.45*s, 3.2), (-47, 15.45*s, EAVE), (-47, 7.3*s, SHOULDER)]
        poly(m, q if s < 0 else q[::-1], RED)
    # The raised roof finishes in a faceted hip above the bay.
    e = 7.75
    outline = [(-53.8, -3), (-47.3, -e), (back(-e), -e), (back(0), 0), (back(e), e), (-47.3, e), (-53.8, 3)]
    slab(m, outline, UPPER-.24, UPPER, TRIM, cap=False, bottom=True)
    r = (-46, 0, RIDGE)
    poly(m, [(-47.3, -e, UPPER), (back(-e), -e, UPPER), (back(0), 0, RIDGE), r], ROOF)
    poly(m, [(back(e), e, UPPER), (-47.3, e, UPPER), r, (back(0), 0, RIDGE)], ROOF)
    poly(m, [(-53.8, -3, UPPER), (-47.3, -e, UPPER), r], ROOF)
    poly(m, [(-47.3, e, UPPER), (-53.8, 3, UPPER), r], ROOF)
    poly(m, [(-53.8, 3, UPPER), (-53.8, -3, UPPER), r], ROOF)


def west_bay(m):
    # Glazed ground floor beneath the terrace.
    slab(m, [(-59, -15.2), (-47, -15.2), (-47, 15.2), (-59, 15.2)], -.35, 3.0, RED, cap=False)
    slab(m, [(-59.4, -15.6), (-47, -15.6), (-47, 15.6), (-59.4, 15.6)], 2.95, 3.25, TRIM, cap=DECK, bottom=True)
    wall = face(m, (-59, 15.2), (-59, -15.2))
    n = 9
    panes(m, wall, [(wall.length*(i+.5)/n, 2.75) for i in range(n)], .6, 2.0, lambda i: i in (1, 4, 5, 7), "97836a")
    # Yellow guard rail on the terrace. It reads from the water as one line.
    rail = [(-47, 15.45), (-59.25, 15.45), (-59.25, -15.45), (-47, -15.45)]
    for a, b in zip(rail, rail[1:]):
        for z in (3.55, 3.9, 4.25) if m.detail else (3.75, 4.2):
            m.wire((*P(*a), z), (*P(*b), z), .055, YELLOW)
        if m.detail:
            n = round(hypot(a[0]-b[0], a[1]-b[1])/2.5)
            for i in range(n+1):
                x, y = P(*[p+(q-p)*i/n for p, q in zip(a, b)])
                m.wire((x, y, 3.25), (x, y, 4.3), .05, YELLOW)
    # Dining room with a skirt roof, then the tall windows under the hip.
    room = [(-47, 10.3), (-56.1, 5.7), (-56.1, -5.7), (-47, -10.3)]
    eave = [(-47, 11.2), (-56.9, 6.15), (-56.9, -6.15), (-47, -11.2)]
    crest = [(-47, 9.8), (-55.9, 5.45), (-55.9, -5.45), (-47, -9.8)]
    loft = [(-47, 7.3), (-53.2, 2.85), (-53.2, -2.85), (-47, -7.3)]
    for j in range(3):
        a, b = room[j:j+2]
        w = face(m, a, b)
        w.panel(w.length/2, 3.25, w.length, 2.4, RED, 0)
        n = 5
        panes(m, w, [(w.length*(i+.5)/n, w.length/n-.4) for i in range(n)], 3.75, 1.65,
              lambda i: (i*3+j) % 5 < 2, "97836a")
        (a, b), (c, d) = eave[j:j+2], crest[j:j+2]
        poly(m, [(*a, 5.6), (*b, 5.6), (*d, 6.75), (*c, 6.75)], ROOF)
        w = face(m, a, b)
        w.panel(w.length/2, 5.35, w.length, .25, YELLOW, 0)
        # Gutter side of the skirt roof.
        poly(m, [(*d, 6.0), (*c, 6.0), (*c, 6.75), (*d, 6.75)], TRIM)
        a, b = loft[j:j+2]
        w = face(m, a, b)
        w.panel(w.length/2, 5.95, w.length, UPPER-5.95, RED, 0)
        n = 4
        spans = [(w.length*(i+.5)/n, w.length/n-.32) for i in range(n)]
        panes(m, w, spans, 6.7, 1.75, lambda i: (i+j) % 4 == 1, "97836a")
        panes(m, w, spans, 8.95, 1.3, lambda i: (i*2+j) % 7 == 3, "97836a")
    m.cap([P(*p) for p in crest], 6.0, TAR)
    # Closed terrace parasols, plain blue.
    for i, (u, v) in enumerate([(-57.7, 12.8), (-54.2, 13.4), (-51, 12.9), (-57.7, 8.8), (-57.7, -8.8),
                                (-57.6, -12.6), (-54.3, -13.1), (-51, -12.7), (-53.9, -10.2)]):
        x, y = P(u, v)
        if m.detail:
            m.wire((x, y, 3.25), (x, y, 5.1), .04, STEEL)
        m.column(x, y, 4.75, 1.15, .5, BLUE, 6, .08, cap=False)
    m.light(*P(-58, 0), 3.9, 7, "ffc27c")


def north_side(m):
    a, b = (back(15.2), 15.2), (-47, 15.2)
    w = face(m, a, b)
    w.panel(w.length/2, -.35, w.length, EAVE+.25, RED, 0)
    n = 16
    pitch = w.length/n
    lit_shops = (1, 4, 5, 8, 11, 14)
    shops = [(pitch*(i+.5), 3.6) for i in range(n)]
    panes(m, w, shops, .55, 2.05, lambda i: i in lit_shops, "97836a")
    triple = [(pitch*(i+.5)+t*1.28, 1.08) for i in range(n) for t in (-1, 0, 1)]
    panes(m, w, triple, 3.85, 1.2, lambda i: i in (4, 5, 17, 28, 29, 30, 41), "97836a")
    if m.detail:
        for i in range(n+1):
            w.box(min(max(pitch*i, .16), w.length-.16), -.35, .32, .3, EAVE+.1, TRIM, .1, top=False)
        w.panel(w.length/2, 3.38, w.length, .16, TRIM, .12)
        w.panel(w.length/2, 0, w.length, .22, TRIM, .12)
        for i in range(0, n, 3):
            w.panel(pitch*(i+.5), 0, 1.6, 2.6, TRIM, .11)
            for t in (-.4, .4):
                w.panel(pitch*(i+.5)+t, .75, .55, 1.55, PANE, .14)
    # Three runs of canvas, positioned from the lidar.
    for lo, hi, deep in CANVAS:
        awning(m, w, back(15.2)-(lo+hi)/2, hi-lo-.6, 3.5, .62, deep)
    for i in (2, 6, 10, 14):
        m.light(*w.xy(pitch*(i+.5), 1.6), 2.6, 5.5, "ffc27c")
    for i in range(1, n, 2):
        flag(m, back(15.2)-pitch*i, 15.55, EAVE)


def south_side(m):
    a, b = (-47, -15.3), (back(-15.3), -15.3)
    w = face(m, a, b)
    w.panel(w.length/2, -.35, w.length, EAVE+.25, RED, 0)
    n = 20
    pitch = w.length/n
    # Folding fronts face the dining deck west of the added wing.
    k = 12
    panes(m, w, [(pitch*(i+.5), 3.85) for i in range(k)], .55, 2.15, lambda i: i in (2, 5, 6, 9), "97836a")
    spans = [(pitch*(i+.5)+t*1.02, .9) for i in range(k) for t in (-1.5, -.5, .5, 1.5)]
    panes(m, w, spans, 3.75, 1.25, lambda i: i in (5, 6, 18, 19, 33, 42), "97836a")
    high = [(pitch*(i+.5)+t*1.7, 1.45) for i in range(k, n) for t in (-.5, .5)]
    panes(m, w, high, 4.5, .72, lambda i: i in (3, 10), "97836a")
    if m.detail:
        for i in range(n+1):
            z = -.35 if i <= k else 4.1
            w.box(min(max(pitch*i, .16), w.length-.16), z, .32, .3, EAVE-.25-z, TRIM, .1, top=False)
        w.panel(pitch*k/2, 3.3, pitch*k, .2, TRIM, .12)
    # Two low additions have ribbed roofs sloping down to the water.
    for x0, x1, v, hi, lo, lamps in ((13.5, 43, -18.9, 3.75, 3.15, (1, 4, 7)), (43, 64.1, -22.6, 4.25, 3.5, (0, 3, 4))):
        poly(m, [(x0, v, lo), (x1, v, lo), (x1, -15.3, hi), (x0, -15.3, hi)], SEAM)
        q = v+.35
        ends = [((x0+.1, q), (x1-.1, q), lo-.2)]
        s = face(m, *ends[0][:2])
        s.panel(s.length/2, -.35, s.length, lo+.15, RED, 0)
        s.panel(s.length/2, lo-.27, s.length+.2, .27, TRIM, .35)
        c = round(s.length/3)
        panes(m, s, [(s.length*(i+.5)/c, 2.45) for i in range(c)], .75, 1.8, lambda i: i in lamps, "97836a")
        if m.detail:
            for i in range(c+1):
                s.box(min(max(s.length*i/c, .12), s.length-.12), -.35, .22, .22, lo+.1, TRIM, .08, top=False)
        for x, sign in ((x0, -1), (x1, 1)):
            q4 = [(x, v+.35, -.35), (x, -15.3, -.35), (x, -15.3, hi), (x, v+.35, lo)]
            poly(m, q4 if sign > 0 else q4[::-1], RED)
        m.light(*s.xy(s.length*.4, 1.4), 2.4, 5.5, "ffc27c")
    for i in range(1, 12, 2):
        flag(m, -47+pitch*i, -15.6, EAVE)


def street_block(m):
    s, n = -15.4, 15.2
    ring = [(back(s), s), (front(s), s), (front(n), n), (back(n), n)]
    slab(m, ring, -.35, 9.78, RED, cap=False)
    # The roof climbs toward the street behind a low parapet.
    g = .38
    poly(m, [(back(s), s, 8.15), (front(s)-g, s, 9.5), (front(n)-g, n, 9.5), (back(n), n, 8.15)], TAR)
    for (a, b), top in (((ring[0], ring[1]), 9.88), ((ring[1], ring[2]), 9.88), ((ring[2], ring[3]), 9.88), ((ring[3], ring[0]), 9.82)):
        w = face(m, a, b)
        w.box(w.length/2, 8.1 if a == ring[3] else 9.3, w.length, .36, top-(8.1 if a == ring[3] else 9.3), TRIM, -.18)
    e = face(m, ring[1], ring[2])
    # Bracketed cornice.
    e.box(e.length/2, 9.35, e.length+.7, .55, .53, TRIM, .27)
    if m.detail:
        e.box(e.length/2, 8.92, e.length+.2, .2, .16, TRIM, .1)
        for i in range(24):
            e.box(e.length*(i+.5)/24, 8.95, .2, .42, .42, TRIM, .2, top=False)
    # A blank painted sign band above eighteen sash windows.
    e.panel(e.length/2, 7.15, e.length-1.6, 1.45, RED_SHADE, .06)
    sash = [e.length*(i+.5)/18+(.17 if i % 3 == 0 else -.17 if i % 3 == 2 else 0) for i in range(18)]
    panes(m, e, [(x, .98) for x in sash], 4.75, 1.85, lambda i: i in (1, 5, 6, 11, 14), "97836a")
    if m.detail:
        for x in sash:
            e.panel(x, 5.64, .98, .09, TRIM, .11)
            e.panel(x, 4.52, 1.3, .13, TRIM, .13)
    mid = e.length*.52
    for lo, hi, c, lamps in ((.4, mid-2.3, 6, (0, 2, 3, 5)), (mid+2.3, e.length-.4, 5, (1, 2, 4))):
        w = (hi-lo)/c
        panes(m, e, [(lo+w*(i+.5), w-.4) for i in range(c)], .75, 1.95, lambda i: i in lamps, "97836a")
        if m.detail:
            for i in range(c+1):
                e.box(lo+w*i, -.35, .24, .24, 3.4, TRIM, .08, top=False)
        awning(m, e, (lo+hi)/2, hi-lo, 3.75, .85, 1.75)
        for i in (1, c-1):
            m.light(*e.xy(lo+w*(i+.5), 1.3), 2.6, 5.5, "ffc67f")
    # Shadowed central entrance beneath a small curved canopy.
    e.panel(mid, -.1, 4.0, 3.85, TRIM, .1)
    e.panel(mid, 0, 3.1, 3.05, PANE, .15)
    m.light(*e.xy(mid, 1.2), 2.8, 5, "ffc67f")
    k = 8 if m.detail else 4
    arc = [(mid-2.2+4.4*i/k, 3.35+1.0*(1-(2*i/k-1)**2)) for i in range(k+1)]
    for (x, z), (x2, z2) in zip(arc, arc[1:]):
        m.quad(e.pt(x, z, 1.1), e.pt(x2, z2, 1.1), e.pt(x2, z2, .12), e.pt(x, z, .12), TRIM)
        m.quad(e.pt(x, 3.05, 1.1), e.pt(x2, 3.05, 1.1), e.pt(x2, z2, 1.1), e.pt(x, z, 1.1), RED_SHADE)
    # Returns on the north walk and above the south additions.
    w = face(m, ring[2], ring[3])
    panes(m, w, [(x, .98) for x in (2.0, 3.55, 5.1)], 4.75, 1.85, lambda i: i == 1, "97836a")
    w.panel(10.9, 4.75, .95, 1.85, PANE, .1)
    if m.detail:
        w.panel(4.9, 7.15, 7.5, 1.35, RED_SHADE, .06)
        for x, d in ((6.5, 1.8), (9.2, 1.8)):
            w.panel(x, 0, d+.25, 2.55, TRIM, .06)
            w.panel(x, 0, d, 2.4, "8d8a80", .09)
    w = face(m, ring[0], ring[1])
    panes(m, w, [(x, 1.0) for x in (1.7, 4.3, 7.2, 9.7, 11.3)], 4.95, 1.7, lambda i: i == 3, "97836a")
    if m.detail:
        w.panel(w.length/2, 7.2, w.length-1.3, 1.35, RED_SHADE, .06)
    # Open stand on the south corner, with its own canvas edge.
    v0, v1 = -22.5, -15.45
    corner = [(64.1, v0), (front(v0)-.3, v0), (front(v1)+.05, v1), (64.05, v1)]
    slab(m, corner, 2.72, 3.25, YELLOW, cap=SEAM, bottom=True)
    inner = [(64.1, v0+.4), (front(v0)-1.4, v0+.4), (front(-16.4)-.7, -16.4), (64.1, -16.4)]
    slab(m, inner, -.35, 2.72, RED, cap=False)
    w = face(m, inner[1], inner[2])
    panes(m, w, [(w.length*(i+.5)/3, w.length/3-.4) for i in range(3)], .95, 1.55, lambda i: i != 1, "97836a")
    for v in (-14.9, -7.5, 0, 7.5, 14.7):
        flag(m, front(v)-.25, v, 9.88)


def false_front(m):
    """The low arch hides the end of the raised roof from Alaskan Way."""
    w = face(m, (back(-7.8), -7.8), (back(7.8), 7.8))
    c, n = w.length/2, 20 if m.detail else 12
    arc = [(w.length*i/n, 11.75+2.12*(1-(2*i/n-1)**2)) for i in range(n+1)]
    for (x, z), (x2, z2) in zip(arc, arc[1:]):
        for out, flip in ((.12, False), (-.38, True)):
            q = [w.pt(x, 8.1, out), w.pt(x2, 8.1, out), w.pt(x2, z2, out), w.pt(x, z, out)]
            m.quad(*(q[::-1] if flip else q), RED)
        m.quad(w.pt(x, z, .12), w.pt(x2, z2, .12), w.pt(x2, z2, -.38), w.pt(x, z, -.38), TRIM)
        if m.detail:
            m.quad(w.pt(x, z-.34, .17), w.pt(x2, z2-.34, .17), w.pt(x2, z2, .17), w.pt(x, z, .17), TRIM)
    for x, sign in ((0, -1), (w.length, 1)):
        q = [w.pt(x, 8.1, .12), w.pt(x, 8.1, -.38), w.pt(x, 11.75, -.38), w.pt(x, 11.75, .12)]
        m.quad(*(q if sign > 0 else q[::-1]), TRIM)
    if m.detail:
        w.panel(c, 10.05, w.length-3.4, 1.7, RED_SHADE, .16)


def equipment(m):
    """Largest rooftop units, from clusters of returns above the roof planes."""
    def unit(u, v, w, d, base, top, major=True, tint=STEEL):
        if major or m.detail:
            m.box(*P(u, v), base, d, w, top-base, tint, top="77797a", bottom=False)
            if m.detail and w > 1.5 and d > 1.3:
                m.column(*P(u, v), top, min(w, d)*.31, .14, "45474a", 10)
    for a in ((-41.5, -9.2, 2.6, 2.2, 8, 10.3), (-41.4, -5.8, 2.2, 1.8, 11, 12.4), (-20.9, -9.3, 2.5, 1.8, 8, 10.0),
              (-17.3, -8.8, 2.0, 1.6, 8, 10.2), (-7.0, -5.2, 3.1, 1.8, 11.2, 13.0), (-26.1, -1.6, 1.9, 1.9, 12.2, 14.0),
              (-1.2, -1.8, 1.8, 1.8, 12.2, 14.0), (45.7, -11, 2.4, 2.4, 7.5, 9.2),
              (56.4, -10.9, 2.7, 2.8, 8.5, 10.5), (46, -2, 1.9, 3.2, 8, 9.8), (41.4, 5.2, 2.4, 3.1, 8, 9.95),
              (44.6, 7.9, 2.1, 2.5, 8, 10.15), (52.3, -6.1, 1.6, 2.1, 8.5, 9.85)):
        unit(*a)
    for a in ((-39.7, .9, 4.6, .8, 12.8, 14.1), (-13.8, -5.1, 1.2, 1.9, 11.4, 13.5), (14.2, -14.1, 2, 1.6, 6, 7.75),
              (48.7, -5, 1.8, 3, 8, 9.35), (49.9, -2, 1.7, 1.7, 8, 9.9), (46.6, 5.1, 1.2, 1.6, 8, 10.2)):
        unit(*a, major=False)
    if m.detail:
        for u, v, z, top in ((-31.6, -7.7, 9.5, 12.1), (-26.5, -8.6, 9, 10.9), (-28, -8.4, 9, 10.7), (-35.1, -6, 11, 12.4),
                             (-45.7, -1.8, 12.5, 13.8), (-45.7, 1.2, 12.5, 13.9), (-45.3, -9, 8.8, 9.95), (-45.2, 9.2, 8.8, 10),
                             (19.1, 12.8, 7, 8.2), (-3.9, 14.3, 6.2, 7.5), (-19.3, -13.2, 6.7, 7.85), (53.4, -14.2, 9, 10.3)):
            m.column(*P(u, v), z, .33, top-z, STEEL, 8, cap="45474a")


def build(m):
    west_bay(m)
    long_roof(m)
    north_side(m)
    south_side(m)
    street_block(m)
    false_front(m)
    equipment(m)
