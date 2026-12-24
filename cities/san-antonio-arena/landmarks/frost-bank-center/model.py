"""South Texas arena: a long shallow barrel, two faceted porches and four
sun-screened corner stairs. Site x is 48 m less than survey x, y is 2 m more.
"""
from math import sin, cos, sqrt, tau
from art import (glass, metal, warm, standing_seam, brick, circle)

PLACE = dict(name="Frost Bank Center", group="arena",
             at=[-98.43750534, 29.42698196], angle=0,
             view=[8, 0, 13, 17.95, 57, -48], frame=330, detail=120,
             replace=[], anchor=[0, 0, 40])

PALE = standing_seam("e2e0d8")
ROOF = standing_seam("bfc4c3")
PORCH = standing_seam("b3babb")
GABLE = metal("d2d6d4")
SIDING = metal("a9b1b2")
SHADOW = "5b6365"
DARK = metal("444c50")
TRIM = metal("e4e6e2")
BRICK = brick("a94f3b")
FRAME = "cfc6b4"
PANE = glass("4f7282")
R = 231.0            # circle through the surveyed ridge and long edges
CREST = 35.6
HALF = 59.5          # high roof
EAVE = [(59.5, 22.35), (63, 21.85), (65.6, 20.45), (68, 18.35)]


def arc(y):
    return CREST - R + sqrt(R*R - y*y)


def east(x):         # rake of the entry porch roof
    return 22.7 - (x-51)*.1667


def west(x):
    return 22.8 - (-50-x)*.179


def roof(m):
    n = 28 if m.detail else 14
    ys = [-HALF + 2*HALF*i/n for i in range(n+1)]
    # Put a joint at each edge of the broad pale panel.
    ys = sorted(set(y for y in ys if abs(abs(y)-21) > 2) | {-21., 21.})
    for a, b in zip(ys, ys[1:]):
        paint = PALE if abs(a+b) < 42 else ROOF
        za, zb = arc(a), arc(b)
        m.quad((-50, a, za), (51, a, za), (51, b, zb), (-50, b, zb), paint)
        for x, s in ((-50, -1), (51, 1)):
            q = [(x, a, 22), (x, b, 22), (x, b, zb), (x, a, za)]
            m.quad(*(q if s > 0 else [q[1], q[0], q[3], q[2]]), GABLE)
    for x in (-50, 51):
        path = [(x, y, arc(y)-.1) for y in ys]
        m.rail(path, .33, TRIM, 5 if m.detail else 4)
    for s in (-1, 1):
        a, b = (-50, s*HALF), (51, s*HALF)
        if s > 0:
            a, b = b, a
        m.quad((*a, 22), (*b, 22), (*b, arc(HALF)), (*a, arc(HALF)), GABLE)
        # The turned-down sheet along each long side
        for (d, z), (e, w) in zip(EAVE, EAVE[1:]):
            m.quad((a[0], s*d, z), (a[0], s*e, w), (b[0], s*e, w), (b[0], s*d, z), ROOF)
            m.quad((a[0], s*d, z-.3), (b[0], s*d, z-.3), (b[0], s*e, w-.3), (a[0], s*e, w-.3), SHADOW)
        for x in (-50, 51):
            m.rail([(x, s*d, z-.13) for d, z in EAVE], .24, DARK, 4)
        m.beam((-50, s*68, 18.25), (51, s*68, 18.25), .22, TRIM, 4)
    if m.detail:
        for y in ys[1:-1]:
            for x, s in ((-50, -1), (51, 1)):
                m.box(x+s*.1, y, 22.9, .2, .2, arc(y)-23.1, DARK, top=False, bottom=False)
        for s in (-1, 1):
            run = [y for y in ys if 21 <= s*y <= HALF]
            for i in range(1, 12):   # raised joints on the gray outer bays
                x = -50+i*101/12
                m.rail([(x, y, arc(y)+.05) for y in run], .1, "a9b0b1", 3)


def porch(m, side):
    """A faceted flank: siding, a tall glazed end and a thin raking roof."""
    e = side > 0
    x0, tip, reach, low = (51, 84, 100, -3.7) if e else (-50, -82, 98, -.9)
    z = east if e else west
    lip = [(x0, -(reach-abs(x0))), (tip, -(reach-abs(tip))),
           (tip, reach-abs(tip)), (x0, reach-abs(x0))]
    if not e:
        lip = lip[::-1]
    top = [(x, y, z(x)) for x, y in lip]
    under = [(x, y, h-.45) for x, y, h in top]
    m.quad(*top, PORCH)
    m.quad(*under[::-1], SHADOW)
    for i in range(3):
        m.quad(under[i], under[i+1], top[i+1], top[i], TRIM)
    # Walls stand well behind the drip line.
    t = tip-side*4.6
    r = reach-5.6
    ring = [(x0, -(r-abs(x0))), (t, -(r-abs(t))), (t, r-abs(t)), (x0, r-abs(x0))]
    if not e:
        ring = ring[::-1]
    walls = [m.wall(a, b) for a, b in zip(ring, ring[1:])]
    for k, w in enumerate(walls):
        ha, hb = z(w.a[0])-.45, z(w.b[0])-.45

        def face(s0, s1, a, b, paint, out=0):
            """b may follow the raking underside."""
            f = lambda s: ha+(hb-ha)*s/w.length
            m.quad(w.pt(s0, a, out), w.pt(s1, a, out),
                   w.pt(s1, b if b is not None else f(s1), out),
                   w.pt(s0, b if b is not None else f(s0), out), paint)
        L = w.length
        if k != 1:
            g = 8.5                         # glazed return beside the end
            s0, s1 = (0, L-g) if k == 0 else (g, L)
            face(s0, s1, low, 2.7, BRICK)
            face(s0, s1, 2.7, None, SIDING)
            g0, g1 = (L-g, L) if k == 0 else (0, g)
            if m.detail:
                for i in range(1, 11):
                    zz = 2.7+i*1.42
                    if zz < min(ha, hb)-.4:
                        m.quad(w.pt(s0, zz, .05), w.pt(s1, zz, .05),
                               w.pt(s1, zz+.16, .05), w.pt(s0, zz+.16, .05), SHADOW)
                w.box((s0+s1)/2, 2.55, s1-s0, .3, .3, FRAME, .1)
        else:
            g0, g1 = 0, L
        face(g0, g1, low, None, PANE)
        # Occupied panels sit in the same places at both distances.
        bays = 12 if k == 1 else 3
        step = (g1-g0)/bays
        tints = {1: "a84a3c", 4: "c79a3e", 6: "3f7f74", 9: "a84a3c"}
        for i in range(bays):
            s = g0+(i+.5)*step
            if k == 1 and i in tints:
                w.panel(s, 6.2, step*.8, 3.3, glass(tints[i]), .08)
            if (i*5+k*3) % 7 in (1, 4):
                w.panel(s, 10.2, step*.78, 2.1, warm("d9b37c"), .08)
            if k == 1 and 1 <= i <= 10 and i % 3 != 0:
                w.panel(s, low+.6, step*.78, 2.6, warm("dcb98a"), .08)
        f = lambda s: ha+(hb-ha)*s/L
        w.box((g0+g1)/2, 4.0, g1-g0, 1.9, .55, FRAME, .6)    # balcony edge
        if m.detail:
            for i in range(bays+1):
                s = g0+i*step
                w.box(min(max(s, .1), L-.1), low, .16, .22, f(s)-low, DARK, .08, top=False)
            for zz in (low+3.6, 6.0, 9.8, 12.7):
                w.panel((g0+g1)/2, zz, g1-g0, .15, DARK, .19)
            m.beam(w.pt(g0, 5.6, 1.45), w.pt(g1, 5.6, 1.45), .06, DARK, 4)
            m.beam(w.pt(g0, 5.1, 1.45), w.pt(g1, 5.1, 1.45), .04, DARK, 3)
    # Pale piers with splayed steel arms below the drip edge
    px = t+side*1.6
    for y in (-14.6, -5.2, 5.2, 14.6):
        m.box(px, y, low, 1.05, 1.05, 11.2-low, FRAME)
        for dy in (-3.4, 3.4):
            if abs(y+dy) < 16:
                end = tip-side*.9
                m.beam((px, y, 11), (end, y+dy, z(end)-.6), .2, DARK, 5 if m.detail else 3)
    for y in (-10, 0, 10):
        m.light(px, y, 4.0 if e else 3.8, 9, "ffcf94")


def flanks(m):
    """Lower envelope beneath the overhanging metal sheets."""
    for s in (-1, 1):
        w = m.wall((-50, -HALF), (51, -HALF)) if s < 0 else m.wall((51, HALF), (-50, HALF))
        w.panel(w.length/2, -1.2, w.length, 8.2, BRICK, 0)
        w.panel(w.length/2, 7, w.length, 15.3, SIDING, 0)
        n = 10
        step = w.length/n
        for i in range(n+1):
            c = min(max(i*step, .7), w.length-.7)
            w.box(c, -1.2, 1.3, 1.1, 22.9, FRAME, .3)
            if m.detail:
                q = w.xy(c, .8)
                m.beam((*q, 14.8), (q[0], s*66.6, 19.1), .2, DARK, 4)
        for i in range(n):
            c = (i+.5)*step
            if s < 0 or i in (0, 9):
                w.panel(c, .3, step*.62, 3.7, PANE, .06)
                if i in (1, 4, 5, 8):
                    w.panel(c-step*.15, .4, step*.27, 2.9, warm("d9b383"), .1)
            w.panel(c, 8.6, step*.78, 2.7, PANE, .06)
            if (i*3+(s > 0)) % 5 == 1:
                w.panel(c+step*.2, 8.75, step*.3, 2.4, warm("cfae7d"), .1)
            if m.detail:
                for j in range(5):
                    w.panel(c, 12.4+j*1.8, step-1.4, .16, SHADOW, .06)
                w.panel(c, 6.9, step-1.3, .4, FRAME, .09)
                for j in (-1, 0, 1):
                    w.panel(c+j*step*.195, 8.6, .13, 2.7, DARK, .13)
    # Short end walls and square brick corners facing the plazas
    for x, side in ((51, 1), (-50, -1)):
        for s in (-1, 1):
            a, b = 42.2, HALF
            y0, y1 = sorted((s*a, s*b))
            w = m.wall((x, y0), (x, y1)) if side > 0 else m.wall((x, y1), (x, y0))
            w.panel(w.length/2, -1.4, w.length, 23.5, BRICK, 0)
            for c in (.65, w.length-.65):
                w.box(c, -1.4, 1.3, .9, 22.9, FRAME, .25)
            w.box(w.length/2, 19.7, w.length, .9, 1.8, FRAME, .25)
            w.box(w.length/2, 21.9, w.length, 2.6, .4, TRIM, 1.0)
            if m.detail:
                w.panel(w.length/2, 9.8, w.length-2.6, .35, FRAME, .07)


def silo(m, x, y):
    """Round corner stair with a floating disk roof and perforated screen."""
    n = 32 if m.detail else 16
    m.column(x, y, -1.4, 5.5, 13.4, glass("536a70"), n, cap=False)
    m.column(x, y, 3.4, 6.5, 6.6, metal("b7bebd"), n, cap=False)
    m.cap(circle(x, y, 6.5, n), 10.0, SHADOW)
    m.cap(circle(x, y, 6.5, n)[::-1], 3.4, SHADOW)
    m.column(x, y, 12.5, 8.9, .5, DARK, n, cap=PORCH)
    m.cap(circle(x, y, 8.9, n)[::-1], 12.5, SHADOW)
    for i in range(8):
        a = tau*(i+.5)/8
        px, py = x+6.0*cos(a), y+6.0*sin(a)
        m.box(px, py, -1.4, .55, .55, 4.8, FRAME, a)
        if i % 3 != 1:
            b = a+tau/16
            m.box(x+5.42*cos(b), y+5.42*sin(b), .5, .3, 1.7, 2.1, warm("e0b67d"), b)
        if m.detail:
            m.beam((x+5.6*cos(a), y+5.6*sin(a), 10), (x+8.3*cos(a), y+8.3*sin(a), 12.45), .12, DARK, 4)
    if m.detail:
        for i in range(6):
            m.column(x, y, 3.9+i*1.05, 6.57, .2, SHADOW, n, cap=False)
    m.light(x, y, 2.2, 8, "9fdcb8")


def screen(m):
    """Blank louvered roof screen, posts included, above the east porch."""
    x = 52.7
    n = 16 if m.detail else 5
    pitch = 9.6/n
    for i in range(n):
        m.box(x, 0, 26.3+i*pitch, .28, 48, pitch*.68, "7c878b")
    for y in (-22.5, -13.5, -4.5, 4.5, 13.5, 22.5):
        m.box(x-.45, y, 22.2, .32, .32, 14.5, DARK)
        if m.detail:
            m.beam((x-.5, y, 27), (51, y, 30), .1, DARK, 4)


def shade(m):
    """Cable-hung metal strips that sag across the plaza to the west."""
    pts = [(-82.4, 16.6), (-85, 14.0), (-87, 12.8), (-91, 11.1), (-95, 9.8), (-99, 9.0),
           (-103, 8.45), (-106, 8.3), (-109, 8.6), (-112, 9.0), (-114, 9.7)]

    def h(x):
        for (a, p), (b, q) in zip(pts, pts[1:]):
            if b <= x <= a:
                return p+(q-p)*(a-x)/(a-b)
        return pts[-1][1]
    n = 16 if m.detail else 8
    span = 28.6/n
    for i in range(n):
        a = -85-i*span
        b = a-span*.68
        p, q = h(a), h(b)
        m.quad((b, -21, q), (a, -21, p), (a, 17, p), (b, 17, q), standing_seam("c0c6c3"))
        m.quad((a, -21, p-.06), (b, -21, q-.06), (b, 17, q-.06), (a, 17, p-.06), SHADOW)
    for y in (-21, -11.5, -2, 7.5, 17):
        m.rail([(x, y, z-.12) for x, z in pts], .09, DARK, 4 if m.detail else 3)
        m.beam((-113.4, y, -.9), (-114.2, y, 10.0), .22, DARK, 6 if m.detail else 4)
        m.beam((-83.4, y, -.9), (-83.4, y, 15.4), .2, DARK, 6 if m.detail else 4)
    m.beam((-114.2, -21, 9.7), (-114.2, 17, 9.7), .16, DARK, 4)


def arrival(m):
    """Flat trellis reaching out from the east doors."""
    for y in (-10.4, 10.4):
        m.box(93.5, y, 5.75, 17, .4, .35, DARK)
    n = 12 if m.detail else 6
    for i in range(n):
        x = 85.4+16.2*(i+.5)/n
        m.box(x, 0, 5.85, 16.2/n*.66, 21.2, .22, standing_seam("9fa8a8"))
    for x in (89, 100.6):
        for y in (-9.6, -3.2, 3.2, 9.6):
            m.box(x, y, -3.7, .35, .35, 9.6, DARK)
    for y in (-6.4, 6.4):
        m.light(95, y, 5.4, 8, "ffd49e")


def service(m):
    m.box(-23, 71.3, -1.2, 20, 0.35, 3.7, FRAME)     # north dock screen
    m.box(-10, 72.2, -1.2, 19.5, 10.4, 9.0, SIDING, top=PORCH)
    m.box(-29.2, 73.7, -1.2, 6.2, 7, 9.0, SIDING, top=PORCH)
    m.box(24.5, 75.6, -1.2, 49, .35, 3.6, FRAME)
    if m.detail:
        for i in range(3):
            m.box(-16+i*6, 77.45, -.7, 3.8, .12, 4.2, DARK)
    # Northwest mechanical corner is taller than the adjoining eave.
    m.box(-43, 62.8, -1.2, 14, 8.8, 31.6, BRICK, top=ROOF)
    m.box(-43, 62.8, 30.4, 14.1, 8.9, .35, FRAME, top=ROOF)
    m.box(-45, 62, 30.7, 3.6, 3.4, 4.0, SIDING, top=ROOF)
    # Mast found as one high return by the west edge of the roof
    m.beam((-47, -1, arc(1)-.1), (-47, -1, 41.5), .16, TRIM, 6 if m.detail else 4)
    m.light(-47, -1, 41.3, 3, "ff5a40", True)


def build(m):
    roof(m)
    flanks(m)
    porch(m, 1)
    porch(m, -1)
    for x in (-63, 64.5):
        for y in (-47.3, 47.6):
            silo(m, x, y)
    screen(m)
    shade(m)
    arrival(m)
    service(m)
