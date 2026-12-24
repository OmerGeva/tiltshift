"""A through-block store: framed stucco on Fulton, old stone piers on Willoughby."""
from art import ashlar, brick, edges, glass, metal, window

PLACE = dict(name="427 Fulton Street", at=[-73.9878067, 40.6919837], angle=0,
             group="building", view=[-1, -1, 6, 19.75, 55, 8], detail=60,
             anchor=[0, 0, 11.4], replace=[[0, 0, 5, 5]])

# Fulton front first, then the east party walls and light well, Willoughby, west.
SITE = [(-15.07, -15.35), (4.70, -25.78), (9.24, -17.04), (11.62, -12.46), (11.88, -6.49),
        (9.50, -6.38), (9.98, 4.34), (12.37, 4.23), (13.13, 21.15), (-9.95, 22.18),
        (-10.96, -.53), (-11.49, -2.46)]
FULTON, WILLOUGHBY = 0, 8
DECK, TOP = 9.08, 9.88

STUCCO, NAVY = "b4b7bc", "3c4c74"
STONE, TRIM, SHADE = ashlar("a3a6a8"), "bcbfbf", "858a8e"
PARTY, COPING = brick("8f6f63"), "80594f"
DARK, FRAME = glass("33424d"), metal("2b3137")
ROOF, PATCH = "b3afaa", "c0bdb8"
UNIT, STEEL = metal("a9aeac"), metal("6f777b")


def inset(ring, d):
    """Move every edge inward by the same distance."""
    lines = []
    for (x, y), (u, v) in edges(ring):
        n = ((u-x)**2+(v-y)**2)**.5
        nx, ny = (y-v)/n, (u-x)/n
        lines.append((nx, ny, nx*x+ny*y+d))
    out = []
    for (a, b, c), (p, q, r) in zip(lines[-1:]+lines[:-1], lines):
        k = a*q-b*p
        out.append(((c*q-b*r)/k, (a*r-c*p)/k))
    return out


def shell(m):
    inner = inset(SITE, .32)
    for i, w in enumerate(m.walls(SITE)):
        paint = {FULTON: STUCCO, WILLOUGHBY: STONE}.get(i, PARTY)
        w.panel(w.length/2, -3, w.length, TOP+3, paint, 0)
        a, b = SITE[i], SITE[(i+1) % len(SITE)]
        c, d = inner[(i+1) % len(SITE)], inner[i]
        rim = {FULTON: NAVY, WILLOUGHBY: TRIM}.get(i, COPING)
        m.quad((*a, TOP), (*b, TOP), (*c, TOP), (*d, TOP), rim)
        m.quad((*c, DECK), (*d, DECK), (*d, TOP), (*c, TOP), "a5a29d")
    m.cap(inner, DECK, ROOF)


def opening(w, s, z, width, h, pane, lights=2, trim=FRAME):
    """A shallow metal frame around one pane, so the glass reads as set back."""
    w.panel(s, z, width, h, pane, .06)
    if not w.model.detail:
        return
    for x in (s-width/2, s+width/2):
        w.box(x, z, .13, .2, h, trim, .1)
    for y in (z-.07, z+h-.06):
        w.box(s, y, width+.13, .24, .13, trim, .12)
    for j in range(1, lights):
        w.panel(s+width*(j/lights-.5), z, .08, h, trim, .1)


def awning(w, s, z, width):
    """Plain fabric hood with a rounded shoulder and no lettering."""
    side = [(.03, z), (.48, z-.12), (.8, z-.45), (.93, z-1.02)]
    for sign in (-1, 1):
        x = s+sign*width/2
        pts = [w.pt(x, h, o) for o, h in side] + [w.pt(x, z-1.02, .03)]
        for p, q in zip(pts[1:], pts[2:]):
            w.model.tri(pts[0], *((p, q) if sign > 0 else (q, p)), NAVY)
    for (o, h), (p, k) in zip(side, side[1:]):
        w.model.quad(w.pt(s-width/2, k, p), w.pt(s+width/2, k, p),
                     w.pt(s+width/2, h, o), w.pt(s-width/2, h, o), "4766a0")


def fulton(m):
    w = m.walls(SITE)[FULTON]
    n = w.length
    # The dark outline breaks where the main sign used to hang.
    w.box(n/2, TOP-.5, n, .16, .5, NAVY, .08)
    for x in (.24, n-.24):
        w.box(x, 4.25, .48, .16, TOP-4.75, NAVY, .08)
    w.box(1.9, 3.95, 3.8, .16, .32, NAVY, .08)
    w.box(n-3.6, 3.95, 7.2, .16, .32, NAVY, .08)
    for j, s in enumerate((3.3, 8.2, 13.3, 18.5)):
        opening(w, s, 5.75, 3.1, 1.75, window("c9b78f") if j == 1 else DARK, 3)
        awning(w, s, 8.45, 3.5)
    for s, width, pane in ((2.5, 3.1, DARK), (7.1, 4.3, window("b7a580")),
                           (11.7, 3.1, DARK), (16.4, 4.9, DARK)):
        opening(w, s, .35, width, 3.05, pane, round(width/1.5))
    w.panel(20.75, 0, 1.55, 2.45, metal("596069"), .06)
    if m.detail:
        w.box(7.1, .1, .12, .18, 3.3, FRAME, .12)
        w.box(n/2, -.4, n, .16, .55, "8d9096", .08)


def willoughby(m):
    w = m.walls(SITE)[WILLOUGHBY]
    step = (w.length-.95)/4
    w.box(w.length/2, 4.05, w.length, .34, .42, TRIM, .17)
    for j in range(5):
        s = .475+step*j
        w.box(s, -3, .95, .42, 13.25, STONE, .21, top=TRIM)
        if m.detail:
            w.panel(s, 9.0, .5, .82, SHADE, .45)
            w.panel(s, 4.15, .95, .1, SHADE, .45)
    for j in range(4):
        s = .475+step*(j+.5)
        opening(w, s, 4.75, 3.75, 2.75, window("c4b48f") if j == 2 else DARK, 3)
        opening(w, s, .25, 4.1, 3.1, metal("6d7478") if j in (0, 3) else DARK, 2)
        w.box(s, TOP-.22, step-.95, .2, .22, TRIM, .1)
        if m.detail:
            # Wide sunk panel between two slim ones in each parapet bay.
            for x, width in ((0, 2.35), (-1.65, .5), (1.65, .5)):
                w.panel(s+x, 8.0, width, 1.34, SHADE, .05)
                w.panel(s+x, 8.1, width-.2, 1.14, "aeb1b2", .08)
            if j in (0, 3):
                for k in range(1, 7):
                    w.panel(s, .25+k*.44, 3.9, .06, "545b60", .09)


def unit(m, x, y, w, d, h, angle=0, lift=.3):
    """Packaged air handler on a curb, with one fan and a dark intake."""
    m.box(x, y, DECK, w*.86, d*.9, lift, STEEL, angle, top=False, bottom=False)
    m.box(x, y, DECK+lift, w, d, h, UNIT, angle, top="bcc0bc")
    if m.detail:
        z = DECK+lift+h
        m.column(x, y+d*.2, z, min(w, d)*.27, .14, STEEL, 10, cap="495156")
        m.box(x, y-d*.27, z, w*.6, d*.22, .05, "727b7f", angle, bottom=False)


def roofscape(m):
    # Air handlers along the west party wall and the large pair right of centre.
    for x, y, a, b, h in ((-9.0, 13.9, 1.5, 2.1, 1.25), (-9.0, 10.9, 1.5, 2.3, 1.1),
                          (-9.3, 2.4, 1.9, 2.3, 1.35), (-9.3, -2.8, 1.8, 2.1, 1.2),
                          (5.2, 3.0, 2.5, 2.2, 1.7), (5.2, -.7, 2.5, 1.9, 1.4)):
        unit(m, x, y, a, b, h)
    m.box(5.2, 1.2, DECK+.35, 2.3, 1.8, .9, STEEL, bottom=False)
    # An open steel frame carries the unit over the middle of the store.
    m.box(-3.0, 7.7, DECK+.6, 2.5, 1.5, .7, "7d807d", top="686d6c")
    if m.detail:
        for y in (6.85, 8.55):
            m.box(-3.6, y, DECK+.42, 4.9, .16, .18, STEEL)
            for x in (-5.8, -1.4):
                m.box(x, y, DECK, .16, .16, .42, STEEL, bottom=False)
    # Three low hoods sit square to the angled Fulton front.
    for x, y in ((-5.9, -8.8), (-3.1, -12.4), (.8, -14.8)):
        m.box(x, y, DECK, 2.4, .95, .62, "d4d5d2", -.485, bottom=False)
    if not m.detail:
        return
    # Covered curbs recall the skylight grid. Pipes and vents stay small.
    for x, y in ((-2.7, 13.2), (5.7, 12.9), (5.6, 7.5), (-3.2, 2.7), (4.9, -3.2),
                 (9.4, 14.4), (10.1, 11.6)):
        size = 1.6 if x > 9 else 2.5
        m.box(x, y, DECK, size, size*.75, .13, PATCH, bottom=False)
    m.box(-3.3, -2.7, DECK, 2.5, 1.6, .16, "8f9290", bottom=False)
    m.box(-6.9, -12.1, DECK, 1.4, 2.8, .16, "9b9d9a", -.485, bottom=False)
    m.box(3.5, 10.5, DECK+.12, .11, 19.5, .11, STEEL)
    m.box(-2.1, 1.3, DECK+.12, 7.8, .1, .1, STEEL)
    for x, y in ((-5.4, 11.2), (-2.6, 11.1), (1.1, 14.9), (-5.2, 5.2), (-4.8, -.4),
                 (-2.0, -.5), (7.6, 9.8)):
        m.column(x, y, DECK, .12, .75, STEEL, 6)
    # Guard rail behind the Fulton parapet.
    rail = m.wall(*inset(SITE, 1.15)[:2])
    for z in (DECK+.75, DECK+1.25):
        m.beam(rail.pt(.3, z), rail.pt(rail.length-.3, z), .035, STEEL, 4)
    for j in range(8):
        s = .3+(rail.length-.6)*j/7
        m.beam(rail.pt(s, DECK), rail.pt(s, DECK+1.25), .035, STEEL, 4)


def build(m):
    shell(m)
    fulton(m)
    willoughby(m)
    roofscape(m)
