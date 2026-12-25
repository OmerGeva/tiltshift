"""MOCA Grand Avenue: red stone galleries around an open court on Bunker Hill.

X runs southwest along Grand Avenue, Y runs southeast into the block.
Z is measured from the Grand Avenue sidewalk.
"""
from math import asin, cos, pi, sin
from art import (ashlar, clear_glass, edges, glass, metal, rectangle,
                 standing_seam, warm, washed)

N = (-51, -17.9, -30.3, 18.4)       # north galleries, eight skylights
CUBE = (-30.3, .8, -14.8, 18.35)    # shop and offices facing the court
MID = (-30.4, -18.35, -19.3, .8)    # green link that grows out of the vault
GATE = (-19.3, -18.35, -4.4, -8.55) # library vault above the street entrance
S = (15.2, -18.2, 31.1, 18.15)      # south gallery with the large skylight
SAW = (31.1, -18.5, 51.7, 17.8)     # low south gallery with linear skylights
CANOPY = (-4, -13, 14.9, -.6)

PLACE = dict(name="MOCA Grand Avenue", at=[-118.25051866, 34.05328352], angle=232.7,
             group="attraction", view=[-6, -1, 5, 18.8, 50, 166], detail=60,
             replace=[[(-51, -18.35), (-4.4, -18.35), (-4.4, -8.55), (-14.8, -8.55),
                       (-14.8, 18.4), (-51, 18.4)],
                      [(15.2, -18.5), (51.7, -18.5), (51.7, 18.15), (15.2, 18.15)],
                      [(-4, -13), (14.9, -13), (14.9, -.6), (-4, -.6)]],
             lot=dict(ground=[-52.1, -19.5, 52.8, 19.5], surface="plaza"))

STONE = ashlar("ab604a")
BAND = "c98468"
GRANITE = ashlar("6d625c")
COPING = "a77a66"
ROOF = "ab927a"
GREEN = metal("4f7a70")
SEAM = metal("9dbbb0")
COPPER = standing_seam("708579")
DARK = glass("2c373d")
PANE = glass("4a5c64")
FRAME = metal("343a3b")
STEEL = metal("d5dad8")
SKYLIGHT = "e6e8e2"
RIB = metal("a9b3b1")
LEAD = metal("7d8780")
PAVING = "b9aa9a"        # solid paint, so the raised court never fades into the map
JOINT = "9c8d7e"
DECK = 1.6

# Vault section: a round roof between low stone shoulders.
AXIS, RADIUS, SPRING, SHOULDER = -13.4, 4.3, 12., 13.


def block(m, b, z, top, tint, cap=None):
    x0, y0, x1, y1 = b
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap or tint, bottom=False)


def faces(m, b):
    """Street, southwest, plaza and northeast walls."""
    x0, y0, x1, y1 = b
    return m.walls([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])


def bands(m, wall, levels, s0=0, s1=None):
    if m.detail:
        s1 = wall.length if s1 is None else s1
        for z in levels:
            wall.panel((s0+s1)/2, z, s1-s0, .13, BAND, .03)


def parapet(m, b, z, h):
    """A thin coping around a roof. Same height at both levels."""
    x0, y0, x1, y1 = b
    t = .42
    for r in ((x0, y0, x1, y0+t), (x0, y1-t, x1, y1), (x0, y0+t, x0+t, y1-t), (x1-t, y0+t, x1, y1-t)):
        block(m, r, z, z+h, COPING)


def pyramid(m, x, y, z, half, apex, ribs):
    base = rectangle(x, y, half*2, half*2)
    if half > 4:
        # Opaque skirt below, glazing above.
        k = .4
        mid = rectangle(x, y, half*2*(1-k), half*2*(1-k))
        zm = z+(apex-z)*k
        m.sides(base, z, mid, zm, LEAD)
    else:
        k, mid, zm = 0, base, z
    for a, b in edges(mid):
        m.tri((*a, zm), (*b, zm), (x, y, apex), SKYLIGHT)
    if m.detail:
        for a, b in edges(mid):
            m.wire((*a, zm), (x, y, apex), .05, RIB)
            for i in range(1, ribs):
                t = i/ribs
                p = (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t)
                r = 1-2*abs(t-.5)       # rib meets the sloping corner
                # Keep the rib parallel to the fall line of its face.
                c = ((a[0]+b[0])/2, (a[1]+b[1])/2)
                q = (p[0]+(x-c[0])*r, p[1]+(y-c[1])*r)
                m.wire((*p, zm+.03), (*q, zm+(apex-zm)*r+.03), .03, RIB)


def galleries(m):
    block(m, N, 0, 4.85, STONE, ROOF)
    parapet(m, N, 4.85, .2)
    street, _, plaza, end = faces(m, N)
    for w in (street, plaza, end):
        bands(m, w, (1.25, 2.55, 3.85))
        w.panel(w.length/2, 0, w.length, .5, GRANITE, .05)
    for x in (-45.5, -35.7):
        for y in (13.1, 6.7, -3., -12.2):
            pyramid(m, x, y, 4.85, 2.4, 8., 5)

    block(m, S, 0, 6.63, STONE, ROOF)
    parapet(m, S, 6.63, .27)
    street, south, plaza, court = faces(m, S)
    for w in (street, plaza, court):
        bands(m, w, (1.6, 2.9, 4.2, 5.5))
        w.panel(w.length/2, 0, w.length, .5, GRANITE, .05)
    bands(m, south, (5.5,))
    pyramid(m, 23.1, 2.15, 6.63, 5.5, 14.2, 7)
    pyramid(m, 20.07, -9.4, 6.63, 2.4, 9.8, 5)
    pyramid(m, 25.9, -9.4, 6.63, 2.4, 9.8, 5)
    m.quad(*[(*p, 6.67) for p in rectangle(23.1, -15.7, 7, .9)], DARK)

    # Glazed doors from the court at the far end of the south gallery.
    s = 7.2
    court.panel(s, DECK, 6.4, 1.95, DARK, .06)
    for i in range(5):
        if i in (1, 3):
            court.panel(s-2.56+i*1.28, DECK+.1, 1.1, 1.6, warm("a4835e"), .09)
        if m.detail:
            court.box(s-3.2+i*1.6, DECK, .11, .14, 1.95, FRAME, .09)
    m.light(*court.xy(s, 1.2), 3, 5, "ffd09a")

    block(m, SAW, 0, 4.32, STONE, ROOF)
    parapet(m, SAW, 4.32, .74)
    street, south, plaza, _ = faces(m, SAW)
    for w in (street, south, plaza):
        bands(m, w, (1.6, 2.9, 4.2))
        w.panel(w.length/2, 0, w.length, .5, GRANITE, .05)
    for i in range(11):
        y = -14.8+2.86*i
        a, b = 33.7, 48.2
        for d in (-1, 1):
            e = [(a, y+d*1.05, 4.38), (b, y+d*1.05, 4.38), (b, y, 5.1), (a, y, 5.1)]
            m.quad(*(e if d < 0 else e[::-1]), SKYLIGHT)
        for x, flip in ((a, 1), (b, 0)):
            t = [(x, y-1.05, 4.38), (x, y+1.05, 4.38), (x, y, 5.1)]
            m.tri(*(t[::-1] if flip else t), LEAD)


def arc(m):
    n = 18 if m.detail else 12
    a = asin((SHOULDER-SPRING)/RADIUS)
    return [(AXIS+RADIUS*cos(t), SPRING+RADIUS*sin(t))
            for t in (a+(pi-2*a)*i/n for i in range(n+1))]     # plaza side to street side


def upright(m, x, outline, tint, out):
    """Convex polygon of (y, z) points in a plane of constant X."""
    pts = [(x, y, z) for y, z in outline]
    for b, c in zip(pts[1:], pts[2:]):
        m.tri(*((pts[0], b, c) if out > 0 else (pts[0], c, b)), tint)


def diamonds(m, x, y0, y1, z0, z1, out, step=2.45):
    """Diagonal joints of the green panels, clipped to one rectangle."""
    if not m.detail:
        return
    for sign in (-1, 1):
        c0, c1 = min(y0-sign*z for z in (z0, z1)), max(y1-sign*z for z in (z0, z1))
        c = c0+step/2
        while c < c1:
            za, zb = sorted(((y0-c)*sign, (y1-c)*sign))
            za, zb = max(za, z0), min(zb, z1)
            if zb-za > .2:
                m.wire((x+out*.04, c+sign*za, za), (x+out*.04, c+sign*zb, zb), .035, SEAM)
            c += step


def library(m):
    curve = arc(m)
    x0, y0, x1, y1 = MID
    gx, gy0, end, gy1 = GATE
    # Stone below the shoulders, solid as far as the entrance passage.
    block(m, (x0, y0, x1, y1), 0, 12.65, STONE, ROOF)
    upper = m.wall((x0, y0), (x1, y0))
    upper.panel((x1-x0)/2, 12.65, x1-x0, SHOULDER-12.65, STONE, 0)
    block(m, (x1, y0, -16.2, gy1), 0, SHOULDER, STONE)
    m.box((end-16.2)/2, AXIS, 6.9, end+16.2, gy1-gy0, SHOULDER-6.9, STONE, top=COPING)
    for y in (y0+1.15, gy1-1.15):
        m.box(end-1.15, y, 0, 2.3, 2.3, 6.9, STONE, top=False, bottom=False)
        if m.detail:
            m.box(end-1.15, y, 0, 2.38, 2.38, .5, GRANITE, bottom=False)
            for z in (1.6, 2.9, 4.2, 5.5):
                m.box(end-1.15, y, z, 2.34, 2.34, .13, BAND, top=False, bottom=False)

    # Continuous stone shoulders on both sides of the vault.
    for a, ya, yb in ((x0, y0, curve[-1][0]), (x1, curve[0][0], gy1)):
        m.quad((a, ya, 13.02), (end, ya, 13.02), (end, yb, 13.02), (a, yb, 13.02), COPING)

    # Copper vault along the street. The plaza half stops at the green link.
    for (ya, za), (yb, zb) in zip(curve, curve[1:]):
        a = x0 if yb < AXIS+.01 and ya < AXIS+.02 else x1
        m.quad((a, ya, za), (end, ya, za), (end, yb, zb), (a, yb, zb), COPPER)
    crown = SPRING+RADIUS
    street_side = [p for p in curve if p[0] < AXIS+.01]
    # Green end walls, following half of the vault and then the level roof.
    outline = [(y1, SHOULDER), (y1, 16.2), (AXIS, crown)]+street_side[1:]
    upright(m, x0-.02, outline, GREEN, -1)
    for x, out in ((x0-.02, -1), (x1, 1)):
        upright(m, x, [(y0, 12.65), (y1, 12.65), (y1, SHOULDER), (y0, SHOULDER)], GREEN, out)
    upright(m, x1, [(y1, SHOULDER), (y1, 16.2), (AXIS, crown), (AXIS, SHOULDER)], GREEN, 1)
    north = m.wall((x0, y1), (x0, y0))
    north.panel(north.length/2, 4.95, north.length, SHOULDER-4.95, GREEN, .02)
    diamonds(m, x0-.04, y0, y1, 5.05, SHOULDER, -1)
    diamonds(m, x0-.04, AXIS, y1, SHOULDER, 16.1, -1)
    # A terrace notch opens this roof toward the shop block.
    na, nb, ny, floor = -25.8, -22.6, -6., 12.65
    m.cap([(x0, AXIS), (x1, AXIS), (x1, y1), (nb, y1), (nb, ny), (na, ny), (na, y1), (x0, y1)], 16.22, ROOF)
    for a, b in ((x0, na), (nb, x1)):
        m.quad((b, y1, floor), (a, y1, floor), (a, y1, 16.22), (b, y1, 16.22), GREEN)
    m.quad((na, y1, 12.65), (na, ny, 12.65), (na, ny, 16.22), (na, y1, 16.22), GREEN)
    m.quad((nb, ny, 12.65), (nb, y1, 12.65), (nb, y1, 16.22), (nb, ny, 16.22), GREEN)
    m.quad((na, ny, 12.65), (nb, ny, 12.65), (nb, ny, 16.22), (na, ny, 16.22), PANE)
    block(m, (-29, -10, -25.85, -5.6), 16.2, 19.8, GREEN, ROOF)
    if m.detail:
        m.box(-22.2, -8.4, 16.22, 2.2, 1.6, .95, LEAD, bottom=False)

    # Half-round library window over a rectangular bay, toward the southwest.
    wy, wz, r = AXIS, 12.7, 3.35
    k = 14 if m.detail else 10
    rim = [(wy+(r+.3)*cos(pi*i/k), wz+(r+.3)*sin(pi*i/k)) for i in range(k+1)]
    upright(m, end-.02, [(y, z) for y, z in curve]+[(curve[-1][0], SHOULDER-.05), (curve[0][0], SHOULDER-.05)], STONE, 1)
    upright(m, end+.05, rim, FRAME, 1)
    m.quad((end+.05, wy-2.75, 10.), (end+.05, wy+2.75, 10.), (end+.05, wy+2.75, wz), (end+.05, wy-2.75, wz), FRAME)
    upright(m, end+.09, [(wy+r*cos(pi*i/k), wz+.06+r*sin(pi*i/k)) for i in range(k+1)], PANE, 1)
    for i in range(4):
        for j in range(2):
            y, z = wy-2.55+i*1.3, 10.16+j*1.24
            on = (i, j) in ((1, 0), (2, 1))
            m.quad((end+.09, y, z), (end+.09, y+1.2, z), (end+.09, y+1.2, z+1.13), (end+.09, y, z+1.13),
                   warm("b08a5b") if on else PANE)
    if m.detail:
        for u in (-2.23, -1.12, 0, 1.12, 2.23):
            m.wire((end+.14, wy+u, wz), (end+.14, wy+u, wz+(r*r-u*u)**.5), .05, FRAME)
        for h in (.95, 1.9, 2.75):
            u = (r*r-h*h)**.5
            m.wire((end+.14, wy-u, wz+h), (end+.14, wy+u, wz+h), .05, FRAME)
        for (ya, za), (yb, zb) in zip(curve, curve[1:]):
            m.wire((end+.05, ya, za), (end+.05, yb, zb), .11, LEAD)
        for w, a, b in ((m.wall((x0, y0), (end, y0)), 0, end-x0), (m.wall((end, gy1), (x1, gy1)), 0, end-x1)):
            for z in (8.1, 9.7, 11.3, 12.8):
                bands(m, w, (z,), a, b)
            low = (a, b-11.8) if w.b[0] > w.a[0] else (11.8, b)
            bands(m, w, (1.6, 3.2, 4.8, 6.4), *low)

    # Recessed doors at the back of the passage.
    back = m.wall((-16.2, y0), (-16.2, gy1))
    back.panel(4.9, 0, 8.6, 6.8, STONE, .02)
    back.panel(4.9, .15, 5.4, 2.7, DARK, .05)
    back.panel(3.9, .3, 1.4, 2.2, warm("b28b5c"), .08)
    m.light(-10.5, AXIS, 4.4, 8, "ffc98c")

    # Court face of the link: stone, glass block, then green panels.
    side = m.wall((x1, gy1), (x1, y1))
    c = side.length/2
    side.panel(c, 10., side.length, 3.03, GREEN, .03)
    side.panel(c, 5., side.length, 5., washed("a9bab3"), .05)
    diamonds(m, x1+.03, gy1, y1, 10., 16.1, 1)
    for i, s in enumerate((c-2.2, c+2.2)):
        side.panel(s, 2.6, 1.15, 1.15, warm("a07f58") if i else DARK, .05)
        side.panel(s, 12.1, 1.45, 1.45, PANE, .08)
        if m.detail:
            side.panel(s, 11.98, 1.7, 1.69, FRAME, .06)
    if m.detail:
        for i in range(1, 15):
            s = side.length*i/15
            m.wire(side.pt(s, 5, .07), side.pt(s, 10, .07), .03, LEAD)
        for i in range(9):
            m.wire(side.pt(0, 5+i*.625, .07), side.pt(side.length, 5+i*.625, .07), .03, LEAD)


def offices(m):
    x0, y0, x1, y1 = CUBE
    top = 12.62
    block(m, CUBE, 0, top, STONE, ROOF)
    parapet(m, CUBE, top, .3)
    street, court, plaza, north = faces(m, CUBE)
    north.panel(north.length/2, 4.95, north.length, top-4.95, GREEN, .03)
    diamonds(m, x0-.03, y0, y1, 5.05, top, -1)
    for w, n, seed in ((court, 5, 2), (plaza, 4, 5)):
        bands(m, w, (4.6, 5.45, 7.35, 8.8, 10.85, 12.1))
        ground = DECK if w is court else 0
        w.panel(w.length/2, ground, w.length, .4, GRANITE, .04)
        for i in range(n):
            s = w.length*(i+.5)/n
            on = (i*3+seed) % 5 < 2
            w.panel(s, DECK+.02, 2.35, 2.35, DARK, .06)
            if on:
                w.panel(s, DECK+.3, 1.85, 1.75, warm("b58c5a"), .1)
            if m.detail:
                w.box(s, DECK, .1, .12, 2.35, FRAME, .09)
                w.box(s, DECK+1.9, 2.35, .12, .09, FRAME, .09)
            for f, z in enumerate((5.65, 9.05)):
                lit = (i*2+f*3+seed) % 7 == 0
                if m.detail:
                    w.panel(s, z-.12, 1.86, 1.72, FRAME, .05)
                w.panel(s, z, 1.62, 1.48, warm("a98659") if lit else PANE, .08)
    for i, s in enumerate((3., 7.2, 11.4, 15.)):
        for f, z in enumerate((6.1, 9.3)):
            if m.detail:
                north.panel(s, z-.1, 1.5, 1.5, SEAM, .06)
            north.panel(s, z, 1.3, 1.3, warm("a98659") if (i, f) == (2, 1) else PANE, .09)
    link = m.wall((-30.4, .8), (-30.4, -18.35))
    for i, s in enumerate((3.4, 8.2)):
        if m.detail:
            link.panel(s, 9.2, 1.5, 1.5, SEAM, .06)
        link.panel(s, 9.3, 1.3, 1.3, PANE, .09)
    m.light(*court.xy(8.8, 1.6), 3.3, 8, "ffcf98")

    # Staff terrace: glass balustrade, light well, plant and a canopy table.
    ring = [(x0+.3, y0+.3), (x1-.3, y0+.3), (x1-.3, y1-.3), (x0+.3, y1-.3)]
    if m.detail:
        for a, b in list(edges(ring))[1:]:
            w = m.wall(a, b)
            w.panel(w.length/2, top+.3, w.length, .85, clear_glass("bcd9d4"), 0)
            m.wire((*a, top+1.17), (*b, top+1.17), .035, STEEL)
            for i in range(8):
                p = w.xy(w.length*i/7)
                m.wire((*p, top+.3), (*p, top+1.17), .03, STEEL)
        for x, y in ((-21, 12.4), (-18.4, 14.6), (-18.7, 9.4)):
            m.column(x, y, top, .55, .74, STEEL, 8)
    m.quad(*[(*p, top+.04) for p in rectangle(-26.8, 15.4, 3, 1.9)], DARK)
    m.box(-24, 7.1, top, 2.2, 1.7, .8, LEAD, bottom=False)
    m.box(-20.4, 6.5, top, 1.7, 1.4, .72, LEAD, bottom=False)


def steps(m, x0, x1, y0, y1, low, high, n):
    """A flight rising from y0 to y1, in whichever direction Y points."""
    n = n if m.detail else 3
    for i in range(n):
        a, b = y0+(y1-y0)*i/n, y1
        z = low+(high-low)*(i+1)/(n+1)
        z0 = low+(high-low)*i/(n+1)
        m.box((x0+x1)/2, (a+b)/2, z0, x1-x0, abs(b-a), z-z0, PAVING, bottom=False)


def court(m):
    # The real gallery court drops a storey below the street. On the flat map
    # it reads as a shaded floor behind the parapets, under the glass canopy.
    m.quad(*[(*p, .12) for p in rectangle(5.4, -9.3, 19.6, 18.2)], "776d65")
    m.quad(*[(*p, .1) for p in rectangle(-11.85, AXIS, 14.9, 9.8)], PAVING)
    # Upper court level with the shop, then down to the garden walk behind.
    block(m, (-14.8, -.2, 15.2, 15.7), 0, DECK, GRANITE, PAVING)
    for a, b in ((-14.8, 2.4), (12.2, 15.2)):
        block(m, (a, 15.7, b, 18.1), 0, DECK, GRANITE, PAVING)
        block(m, (a+.5, 16.2, b-.5, 17.7), DECK, DECK+.95, "567046", "64814f")
    steps(m, 2.4, 12.2, 18.1, 15.7, 0, DECK, 7)
    block(m, (-19.3, -3.8, -4.4, -.2), 0, DECK, GRANITE, PAVING)
    block(m, (-19.3, -.2, -14.8, .8), 0, DECK, GRANITE, PAVING)
    steps(m, -16.2, -4.4, -6.2, -3.8, .1, DECK, 7)
    # Stone guards around the well and along the sidewalk.
    block(m, (-4.4, -.4, 15.2, .15), 0, DECK+.9, GRANITE, COPING)
    block(m, (-4.6, -8.5, -4.1, -.4), 0, DECK+.9, GRANITE, COPING)
    block(m, (-4.4, -18.3, 15.2, -17.75), 0, 1.05, GRANITE, COPING)
    # Blank polished panel in the position of the museum sign.
    m.box(5.4, -18.05, 1.05, 17.6, .16, .8, metal("b9c0bf"), bottom=False)
    for x, y, w, d in ((9., 11., 1.3, 5.4), (-6., 11.2, 3., .8), (-6., 6., 3., .8)):
        m.box(x, y, DECK, w, d, .6, GRANITE, bottom=False)
    if m.detail:
        for x in range(-12, 15, 3):
            m.quad(*[(*p, DECK+.015) for p in rectangle(x, 7.9, .07, 15.4)], JOINT)
        for y in range(3, 15, 3):
            m.quad(*[(*p, DECK+.015) for p in rectangle(.2, y, 29.8, .07)], JOINT)
        for x in range(-4, 16, 3):
            m.wire((x, .02, DECK+.9), (x, .02, DECK+1.2), .03, FRAME)
        m.wire((-4.4, .02, DECK+1.2), (15.2, .02, DECK+1.2), .035, FRAME)
        for x in (4.8, 9.8):
            m.wire((x, 15.8, DECK+.95), (x, 18.1, .95), .035, STEEL)


def canopy(m):
    x0, y0, x1, y1 = CANOPY
    hi, lo = 5.08, 4.15
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.cap(ring, hi+.04, clear_glass("c9ddda"))
    for z in (hi, lo):
        m.edge(ring, z, .085 if m.detail else .1, STEEL, 4)
    nx, ny = 8, 5
    xs = [x0+(x1-x0)*i/nx for i in range(nx+1)]
    ys = [y0+(y1-y0)*i/ny for i in range(ny+1)]
    for x in xs[1:-1]:
        for z in (hi, lo) if m.detail else (hi,):
            m.wire((x, y0, z), (x, y1, z), .055, STEEL)
    for y in ys[1:-1]:
        for z in (hi, lo) if m.detail else (hi,):
            m.wire((x0, y, z), (x1, y, z), .055, STEEL)
    if m.detail:
        for i, x in enumerate(xs):
            for j, y in enumerate(ys):
                if i in (0, nx) or j in (0, ny) or (i+j) % 2 == 0:
                    m.wire((x, y, lo), (x, y, hi), .045, STEEL)
    # Raking props rise in pairs from the floor of the well.
    for x in (x0+4.7, x1-4.7):
        for y in (y0+2.5, y1-2.5):
            for d in (-2.35, 2.35):
                m.beam((x, y, .05), (x+d, y+(1.2 if y > -7 else -1.2), lo), .1, STEEL, 5)
    m.light(5.4, -6.8, 3.4, 9, "ffd7a6")


def build(m):
    galleries(m)
    library(m)
    offices(m)
    court(m)
    canopy(m)
