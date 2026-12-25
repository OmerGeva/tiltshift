"""Memorial Union · University of Wisconsin–Madison.

Plan positions are written in the city pack's local metres and heights as
metres above 260 m, exactly as measured from the lidar. S() and H() move them
to the object's own origin.
"""
from math import cos, sin, pi
from art import ashlar, glass, lit, pavers, shingle, warm
from details import flag, hip

PLACE = dict(name='Memorial Union', at=[-89.39984908, 43.07635021], angle=0,
             group='attraction', view=[0, -6, 6, 18.45, 57, 24], detail=60,
             anchor=[1, -11, 26], replace=[])

X0, Y0, GRADE = 419.5, 150., 3.6
BASE = -1.2                          # foundation level, below the lowest lawn

SAND = ashlar('cba876')              # Madison sandstone
LIME = ashlar('e0d0ae')              # Bedford limestone
PALE = ashlar('d9ceb6')              # smooth stone of the 1939 wing
TRIM = 'eadfc6'
SOFFIT = 'a98f69'
TILE = shingle('67856d')
DECK = 'cfcbbd'
MEMBRANE = 'e6e5de'
CANOPY = 'cfd1c9'
IRON = '46504b'
FRAME = 'ece6d6'
DARK = glass('3f5257')
ROOM = warm('5b5a4b')
BLOCK = glass('a9bdb8')


def S(x, y): return (x-X0, y-Y0)
def H(e): return e-GRADE


def rect(x0, y0, x1, y1):
    return [S(x0, y0), S(x1, y0), S(x1, y1), S(x0, y1)]


def block(m, x0, y0, x1, y1, low, top, paint, cap=DECK):
    m.prism(rect(x0, y0, x1, y1), H(low), H(top), paint, cap=cap)


def face(m, x0, y0, x1, y1):
    """A facade with its outside to the right of the direction of travel."""
    return m.wall(S(x0, y0), S(x1, y1))


def occupied(seed, i, j):
    return (seed*31+i*17+j*23+i*j*7) % 11 < 3


def opening(w, s, e, width, h, seed=0, i=0, j=0, out=.05, frame=FRAME):
    """A sash window: the same pane at both levels, joinery only up close."""
    pane = ROOM if occupied(seed, i, j) else DARK
    z = H(e)
    if not w.model.detail:
        w.panel(s, z, width, h, pane, out)
        return
    w.panel(s, z-.12, width+.3, h+.24, frame, out)
    w.panel(s, z, width, h, pane, out+.03)
    w.panel(s, z+h*.5-.05, width, .1, frame, out+.05)
    w.panel(s, z, .08, h, frame, out+.05)


def windows(w, bays, rows, seed, sill=True):
    """bays: centres along the wall. rows: (sill elevation, width, height)."""
    for j, (e, width, h) in enumerate(rows):
        for i, s in enumerate(bays):
            opening(w, s, e, width, h, seed, i, j)
            if sill and w.model.detail:
                w.box(s, H(e)-.24, width+.5, .22, .16, TRIM, .08)


def spaced(length, n, margin=0.):
    step = (length-2*margin)/n
    return [margin+(i+.5)*step for i in range(n)]


def band(w, e, h, out, paint=TRIM, extra=0.):
    w.box(w.length/2, H(e), w.length+extra, out, h, paint, out/2)


def balustrade(m, a, b, e, pitch=.62):
    """Stone rail with vase balusters between two plan points."""
    w = m.wall(S(*a), S(*b))
    w.box(w.length/2, H(e)+.78, w.length+.2, .36, .16, TRIM)
    w.box(w.length/2, H(e), w.length+.2, .34, .14, TRIM)
    if m.detail:
        n = max(2, round(w.length/pitch))
        for i in range(n):
            w.panel((i+.5)*w.length/n, H(e)+.14, .27, .64, TRIM, .02)
    else:
        w.panel(w.length/2, H(e)+.14, w.length, .64, 'c9bb9b', 0)


def railing(m, path, e, h=1.05, spacing=2.6):
    if not m.detail:
        return
    for a, b in zip(path, path[1:]):
        w = m.wall(S(*a), S(*b))
        n = max(1, round(w.length/spacing))
        for i in range(n+1):
            w.box(i*w.length/n, H(e), .07, .07, h, IRON)
        for z in (.5, h):
            w.box(w.length/2, H(e)+z-.05, w.length, .05, .06, IRON)


def crest(w, e, a=0., b=None):
    """The pierced terracotta cresting along a cornice, as plain anthemia."""
    b = w.length if b is None else b
    w.box((a+b)/2, H(e), b-a, .2, .22, TRIM, -.1)
    if w.model.detail:
        n = round((b-a)/.95)
        for i in range(n):
            s = a+(i+.5)*(b-a)/n
            p, q, r = (w.pt(s-.33, H(e)+.22, 0), w.pt(s+.33, H(e)+.22, 0), w.pt(s, H(e)+.62, 0))
            w.model.tri(p, q, r, TRIM)
            w.model.tri(q, p, r, TRIM)


def arches(w, first, pitch, n, spring, r, top, paint, out=0., thick=0.):
    """A wall field pierced by round arches, from the spring line to its top."""
    m = w.model
    k = 10 if m.detail else 6
    for i in range(n):
        c = first+i*pitch
        left, right = c-pitch/2, c+pitch/2
        def at(j, d=0.): return w.pt(c-r*cos(pi*j/k), H(spring)+r*sin(pi*j/k), out+d)
        def head(j): return w.pt(left+pitch*j/k, H(top), out)
        m.tri(w.pt(left, H(spring), out), at(0), head(0), paint)
        m.tri(at(k), w.pt(right, H(spring), out), head(k), paint)
        for j in range(k):
            m.quad(at(j), at(j+1), head(j+1), head(j), paint)
            if thick:
                m.quad(at(j), at(j, -thick), at(j+1, -thick), at(j+1), TRIM)


def chimney(m, x, y, low, shoulder, top, w=1.7):
    m.box(*S(x, y), H(low), w, 1.15, shoulder-low, LIME, top=TRIM)
    m.box(*S(x, y), H(shoulder)-.3, w+.3, 1.45, .3, TRIM)
    for d in (-.4, .4):
        m.column(*S(x+d, y), H(shoulder), .27, top-shoulder, 'a4573d', 8 if m.detail else 5, .22)


def core(m):
    # Main attic mass, its broad eave and the green hipped roof.
    block(m, 403.2, 127.2, 438.2, 150.2, BASE, 22.1, SAND, False)
    m.prism(rect(401.7, 125.7, 439.7, 151.4), H(22.1), H(22.5), TRIM, bottom=True)
    hip(m, *S(420.7, 138.55), H(22.5), 38, 25.7, 4.85, TILE, 14.6)
    for x in (412.5, 426.4):
        chimney(m, x, 139.5, 25.6, 28.3, 29.65, 1.9)
    # North bay, its cross gable and the half-round lounge.
    block(m, 403.6, 150.2, 434.2, 156.2, BASE, 21.4, SAND)
    block(m, 434.2, 150.2, 439, 156.2, BASE, 18.9, SAND)
    a, b, c = S(411.2, 156.2), S(420.7, 156.2), S(430.2, 156.2)
    r, p, q = S(420.7, 142), S(411.2, 142), S(430.2, 142)
    lo, hi = H(21.42), H(24.5)
    m.quad((*c, lo), (*q, lo), (*r, hi), (*b, hi), TILE)
    m.quad((*b, hi), (*r, hi), (*p, lo), (*a, lo), TILE)
    m.tri((*c, lo), (*b, hi), (*a, lo), SAND)
    n = 14 if m.detail else 8
    cx, cy = S(420.9, 156.2)
    def half(r): return [(cx+r*cos(pi*i/n), cy+r*sin(pi*i/n)) for i in range(n+1)]
    drum, eave, porch = half(4.9), half(5.4), half(9.8)
    m.prism(drum, H(BASE), H(21), SAND, cap=False)
    m.prism(eave, H(21), H(21.3), TRIM, bottom=True)
    for i in range(n):
        m.tri((*eave[i], H(21.3)), (*eave[i+1], H(21.3)), (cx, cy, H(23.6)), TILE)
    m.prism(porch, H(BASE), H(8), LIME, cap=pavers('b9aa8c'))
    for i in range(n):
        u, v = porch[i], porch[i+1]
        w = m.wall(u, v)
        w.box(w.length/2, H(8), w.length, .3, .95, TRIM, -.15)
        if i % 2 == (n//2) % 2 or not m.detail:
            w.panel(w.length/2, H(4.1), w.length*.6, 2.6, ROOM if i % 5 == 2 else DARK, .05)
        w = m.wall(drum[i], drum[i+1])
        w.panel(w.length/2, H(9), w.length*.72, 4.3, ROOM if i in (3, 8) else DARK, .05)
        w.panel(w.length/2, H(16), w.length*.66, 3, DARK, .05)
    w = face(m, 434.2, 156.2, 403.6, 156.2)
    for side, start in ((0, 1.2), (1, 20.4)):
        windows(w, [start+1.5+i*3 for i in range(3)], [(9, 1.6, 3.4), (16.2, 1.7, 3.2)], 3+side)

    # Langdon Street: the two projecting pavilions.
    for k, (x0, x1) in enumerate(((403, 412.4), (428.1, 437.5))):
        block(m, x0, 121.4, x1, 127.2, BASE, 17.7, LIME, False)
        m.prism(rect(x0-.55, 120.85, x1+.55, 127.2), H(17.7), H(18.35), TRIM, cap=DECK, bottom=True)
        w = face(m, x0, 121.4, x1, 121.4)
        mid = w.length/2
        band(w, 7.7, .45, .28, extra=.4)
        band(w, 14.1, .3, .4)
        w.panel(mid, H(8.5), 7.2, 5.5, SAND, .03)
        w.panel(mid, H(15), 7.6, 2.2, SAND, .03)
        for i in (-1, 1):
            s = mid+i*1.75
            if m.detail:
                w.arch(s, H(8.7), 2.7, 5.1, TRIM, .06, 10)
                w.arch(s, H(12), 2.1, 1.6, SAND, .08, 8)
            opening(w, s, 9, 1.65, 2.8, 5+k, i+1, 0, .09)
        for i in (-1, 0, 1):
            opening(w, mid+i*1.55, 15.2, 1.2, 1.9, 7+k, i+1, 1)
        if k == 0:
            opening(w, mid-.8, 4.8, 1.4, 2.1, 9, 2, 2)
        crest(m.wall(S(x0-.5, 120.95), S(x1+.5, 120.95)), 18.35)
        # Outer and inner returns share the cornice and upper windows.
        for (ax, ay, bx, by) in ((x0, 127.2, x0, 121.4), (x1, 121.4, x1, 127.2)):
            w = face(m, ax, ay, bx, by)
            band(w, 14.1, .3, .4)
            opening(w, w.length/2, 15.2, 1.2, 1.9, 11+k, 1, 1)

    # Five-bay loggia with a balcony over it.
    left, right, front = 412.4, 428.1, 122.3
    bay = (right-left)/5
    block(m, left, 122.2, right, 127.2, BASE, 8.15, LIME, pavers('bfb193'))
    w = face(m, left, front, right, front)
    arches(w, bay/2, bay, 5, 11.65, 1.36, 13.5, LIME, 0, .5)
    m.quad(w.pt(w.length, H(13.5), -.02), w.pt(0, H(13.5), -.02), w.pt(0, H(13.5), -4.9),
           w.pt(w.length, H(13.5), -4.9), '8c7f5e')
    m.prism(rect(left, 121.95, right, 127.2), H(13.5), H(13.85), TRIM, cap=DECK)
    balustrade(m, (left, 122.15), (right, 122.15), 13.85)
    for i in range(6):
        x = left+i*bay
        m.column(*S(x, front+.25), H(8.15), .25, 3.2, TRIM, 9 if m.detail else 6, .2)
        m.box(*S(x, front+.25), H(11.33), .62, .62, .32, TRIM)
        m.box(*S(x, 122.15), H(13.85), .42, .42, 1.12, TRIM)
        if m.detail:
            m.box(*S(x, front+.25), H(8.15), .62, .62, .2, TRIM)
            if 0 < i < 5:
                m.dome(*S(x, 122.15), H(14.97), .24, .3, TRIM, 7, 2)
    back = face(m, left, 127.15, right, 127.15)
    for i in range(5):
        s = (i+.5)*bay
        if m.detail:
            back.arch(s, H(8.15), 2.4, 4.5, TRIM, .05, 8)
            back.arch(s, H(8.2), 2, 4.1, ROOM if i in (1, 2, 3) else DARK, .09, 8)
            back.panel(s, H(8.2), .12, 3, '4d6655', .13)
            back.panel(s, H(10.7), 2, .14, '4d6655', .13)
            m.beam((*back.xy(s, 2.5), H(13.5)), (*back.xy(s, 2.5), H(12.2)), .025, IRON, 3)
            m.column(*back.xy(s, 2.5), H(11.7), .17, .55, lit('ffca79'), 6)
        else:
            back.panel(s, H(8.2), 2, 3.7, ROOM if i in (1, 2, 3) else DARK, .09)
        m.light(*back.pt(s, H(11.7), 2.5), 4.2, 'ffc67c')
        # Attic windows over the balcony.
        opening(back, s, 14.4, 1.65, 1.6, 13, i, 0)
        opening(back, s, 18.1, 1.75, 2.7, 15, i, 1)
        back.box(s, H(17.2), 2.6, .55, .3, TRIM, .28)
        if m.detail:
            for d in (-1.05, 1.05):
                back.box(s+d, H(16.3), .28, .4, .9, TRIM, .2)
            for d in (-.8, 0, .8):
                back.box(s+d, H(17.5), .6, .3, .32, TRIM, .3)
    band(back, 21.35, .3, .3)
    # Stair, forecourt and the low memorial wall. Its inscription is omitted.
    n = 11 if m.detail else 5
    for i in range(n):
        y0 = 116.9+(122.2-116.9)*i/n
        block(m, left, y0, right, 122.2-.001*i, 5.2, 5.4+(8.15-5.4)*(i+1)/n, LIME, 'ddd2ba')
    block(m, 411.6, 112.1, 429.6, 116.95, BASE, 5.4, LIME, pavers('c9bda3'))
    block(m, 411.6, 111.4, 429.6, 112.1, BASE, 6.1, LIME, TRIM)
    for x in (left+.25, right-.25):
        m.box(*S(x, 117), H(5.4), .5, .5, 1.05, TRIM)
        m.column(*S(x, 117), H(6.45), .08, 2.3, IRON, 6)
        m.column(*S(x, 117), H(8.75), .2, .55, lit('ffe0a0'), 6, .27)
        m.column(*S(x, 117), H(9.3), .3, .25, IRON, 6, .04)
        m.light(*S(x, 117), H(9), 5, 'ffc67c')
    flag(m, *S(419.8, 109.8), H(3.4), 16.1)
    if not m.detail:
        x, y = S(419.8, 109.8)
        for k, tint in enumerate(('d14f48', 'fff9ea', 'd14f48')):
            top = H(19.2)-.67*k
            p, q = (x+.1, y, top), (x+4, y, top-.4)
            r, s = (x+4, y, top-1.07), (x+.1, y, top-.67)
            m.quad(p, s, r, q, tint)
            m.quad(p, q, r, s, tint)
        m.quad((x+.1, y-.04, H(19.2)), (x+.1, y-.04, H(18.1)), (x+1.7, y-.04, H(17.95)), (x+1.7, y-.04, H(19.05)), '395480')


def links(m):
    """Lower sections joining the central block to both wings."""
    # West: four small attic windows, a long iron balcony and paired openings.
    block(m, 393.4, 131, 403.2, 150.6, BASE, 18.2, SAND, DECK)
    w = face(m, 393.4, 131, 403.2, 131)
    band(w, 17.7, .5, .4)
    windows(w, spaced(w.length, 2, 1), [(9, 1.6, 2), (11.9, 1.6, 1.8)], 17)
    for i in range(3):
        opening(w, w.length/2+(i-1)*1.95, 14.8, 1.75, 2.1, 18, i, 0)
    w.box(w.length/2, H(14.25), w.length-.6, .8, .2, TRIM, .4)
    railing(m, [(393.8, 130.25), (402.8, 130.25)], 14.45, 1, 1.1)
    block(m, 379.5, 133.4, 403.2, 148.3, 18, 21.5, PALE, MEMBRANE)
    w = face(m, 393.9, 133.4, 403.2, 133.4)
    windows(w, spaced(w.length, 4, .3), [(18.9, 1.15, 1.6)], 19)
    block(m, 392.5, 125.9, 403.2, 131, BASE, 8.2, LIME, pavers('bfb193'))
    m.box(*S(400.3, 140), H(21.5), 3.6, 3.6, 1.1, 'b9bbb3', top='a4a9a3')
    # East: a recessed arched pair below three windows.
    block(m, 438.2, 133.3, 448.2, 155.6, BASE, 18.4, SAND, DECK)
    block(m, 438.2, 126.6, 448.2, 133.3, BASE, 7.3, LIME, pavers('bfb193'))
    w = face(m, 438.2, 133.3, 447.7, 133.3)
    band(w, 17.9, .5, .3)
    for i in range(3):
        opening(w, w.length/2+(i-1)*1.75, 14.7, 1.5, 2.1, 21, i, 0)
    w.box(w.length/2, H(13.6), w.length, .6, .5, TRIM, .3)
    railing(m, [(438.5, 132.75), (447.5, 132.75)], 14.1, .7, 1.1)
    for i in (-1, 1):
        s = w.length/2+i*1.9
        if m.detail:
            w.arch(s, H(7.4), 3, 5.7, TRIM, .05, 10)
            w.arch(s, H(10.8), 2.4, 1.9, SAND, .08, 8)
        w.panel(s, H(7.4), 2, 3.3, DARK, .1)
    railing(m, [(438.5, 127), (447.6, 127)], 7.3)


def commons(m):
    """East wing: a four-storey block under a long green hip."""
    x0, x1, y0, y1 = 448.8, 466.9, 126.6, 169.5
    plan = [S(x0, y0), S(x1, y0), S(x1, y1), S(444.9, y1), S(444.9, 155.6), S(x0, 155.6)]
    m.prism(plan, H(BASE), H(18.1), SAND, cap=False)
    ring = [S(447.6, 125.3), S(468.1, 125.3), S(468.1, 170.7), S(443.7, 170.7),
            S(443.7, 154.6), S(447.6, 154.6)]
    m.prism(ring, H(18.1), H(18.55), TRIM, bottom=True)
    e, t = H(18.55), H(22.35)
    a, b, c, d, f, g = [(*p, e) for p in ring]
    p, q = (*S(457.8, 134.6), t), (*S(456.6, 160), t)
    m.tri(a, b, p, TILE)
    m.quad(b, c, q, p, TILE)
    m.tri(c, d, q, TILE)
    m.tri(d, f, q, TILE)
    m.tri(f, g, q, TILE)
    m.quad(g, a, p, q, TILE)
    # Roof plant, the raised dormer and lakeside chimneys.
    block(m, 457.8, 140.7, 466, 153.6, 19.3, 22.75, PALE, MEMBRANE)
    block(m, 449, 141.6, 454.8, 149.6, 19, 22, 'b2b7af', 'a2a9a3')
    w = face(m, 466, 140.7, 466, 153.6)
    windows(w, spaced(w.length, 5, .4), [(20.2, 1.5, 1.7)], 23, False)
    for x in (450.1, 462.3):
        chimney(m, x, 162.4, 19.6, 22.3, 23.25, 1.5)

    # State Street Mall end.
    w = face(m, x0, y0, x1, y0)
    mid = w.length/2
    w.panel(mid, H(BASE), w.length, 8.7, LIME, .04)
    band(w, 7.5, .3, .25)
    band(w, 14.6, .25, .15)
    band(w, 17.5, .6, .5)
    sides = [mid-6.7, mid+6.7]
    centre = [mid-2.65, mid, mid+2.65]
    windows(w, sides, [(4.4, 1.7, 1.9), (8.5, 1.5, 2), (12, 1.5, 1.9), (15.5, 1.5, 1.8)], 25)
    w.box(mid, H(BASE), 9.4, 1.1, 7.45-BASE, LIME, .55)
    w.box(mid, H(7.45), 10.2, 2, .4, TRIM, 1)
    w.box(mid, H(13.9), 9.2, 1.7, .4, TRIM, .85)
    for s in centre:
        if m.detail:
            w.arch(s, H(3.9), 2.1, 3.1, TRIM, 1.13, 8)
            w.arch(s, H(3.9), 1.75, 2.85, ROOM, 1.17, 8)
            w.panel(s, H(3.9), .12, 2, '4d6655', 1.21)
        else:
            w.panel(s, H(3.9), 1.75, 2.6, ROOM, 1.17)
    windows(w, centre, [(8.5, 1.4, 2), (11.9, 1.4, 1.9), (15.5, 1.4, 1.8)], 27)
    for e0, half, out in ((7.85, 4.9, 1.8), (14.3, 4.4, 1.5)):
        ya = y0-out
        xm = (x0+x1)/2
        balustrade(m, (xm-half, ya), (xm+half, ya), e0)
        for d in (-half, -half/3, half/3, half):
            m.box(*S(xm+d, ya), H(e0), .4, .4, 1.05, TRIM)
    for d in (-3.98, -1.33, 1.33, 3.98):
        w.panel(mid+d, H(8), .5, 5.9, TRIM, .12)
        w.box(mid+d, H(12.9), .36, .8, 1, TRIM, .5)
    crest(m.wall(S(x0+3.6, 125.5), S(x1-3.6, 125.5)), 18.55)
    n = 5 if m.detail else 3
    for i in range(n):
        w.box(mid, H(BASE), 10.6, 1.9*(n-i)/n, 3.0+.9*(i+1)/n-BASE-.25, LIME, 1.1+.95*(n-i)/n)
    for d in (-4.4, 4.4):
        m.light(*w.pt(mid+d, H(6.4), 1.5), 4, 'ffc67c')

    # Long east side and the lake front.
    w = face(m, x1, y0, x1, y1)
    band(w, 17.5, .6, .5)
    band(w, 14.6, .25, .15)
    windows(w, spaced(w.length, 10, 1.2), [(8.4, 1.6, 2.3), (12, 1.5, 1.9), (15.5, 1.5, 1.8)], 29)
    w = face(m, x1, y1, 444.9, y1)
    band(w, 17.5, .6, .5)
    band(w, 14.6, .25, .15)
    s = spaced(w.length, 10, .7)
    windows(w, s, [(15.4, 1.35, 1.9)], 31)
    windows(w, [s[0]+.8, s[2]+.6, s[4]+.6, s[6]+.3, s[8]+.3], [(8.3, 1.7, 2.6), (12, 1.7, 1.9)], 33)
    w = face(m, 444.9, y1, 444.9, 155.6)
    windows(w, spaced(w.length, 4, .6), [(8.4, 1.6, 2.4), (12, 1.5, 1.9), (15.5, 1.5, 1.8)], 35)

    # Lake-level dining floor: glass set back beneath a wide thin deck.
    for k, (ax, ay, bx, by) in enumerate(((465.5, 126.6, 476.3, 180.5), (435.4, 157, 465.5, 180.5))):
        block(m, ax, ay, bx, by, 6.5, 7.1, CANOPY, pavers('c5bba6'))
        m.quad(*[(*v, H(6.5)) for v in rect(ax, ay, bx, by)[::-1]], 'c6bda8')
    block(m, 437.2, 157.2, 473.8, 177.2, BASE, 6.5, LIME, False)
    block(m, 466, 127.6, 473.8, 157.2, BASE, 6.5, LIME, False)
    for k, (w, n) in enumerate(((face(m, 473.8, 127.6, 473.8, 177.2), 14),
                                (face(m, 473.8, 177.2, 437.2, 177.2), 11),
                                (face(m, 437.2, 177.2, 437.2, 157.2), 6))):
        step = w.length/n
        for i in range(n):
            pane = ROOM if occupied(37+k, i, 1) else DARK
            w.panel((i+.5)*step, H(3.2), step-.28, 3.1, pane, .05)
            if m.detail:
                w.panel((i+.5)*step, H(5.3), step-.28, .1, IRON, .08)
                w.panel((i+.5)*step, H(3.2), .08, 3.1, IRON, .08)
    railing(m, [(476.1, 126.8), (476.1, 180.3), (435.6, 180.3), (435.6, 165)], 7.1, 1.05, 3.4)


def theater(m):
    """The 1939 wing: stone front, stage tower, curved hall and lake canopies."""
    # Langdon Street block with its low stone bay.
    block(m, 373.8, 128.1, 393.4, 148.3, BASE, 18.5, PALE, False)
    m.prism(rect(372.7, 127, 393.9, 148.3), H(18.5), H(19), TRIM, bottom=True)
    e, t = H(19), H(21.55)
    a, b, c, d = (*S(372.7, 127), e), (*S(393.9, 127), e), (*S(393.9, 133.4), t), (*S(379.5, 133.4), t)
    g, h = (*S(379.5, 148.3), t), (*S(372.7, 148.3), e)
    m.quad(a, b, c, d, TILE)
    m.quad(h, a, d, g, TILE)
    m.tri(b, (*S(393.9, 133.4), e), c, PALE)
    block(m, 379.8, 138.8, 386.4, 148.3, 21.4, 24, PALE, 'c4c6be')
    m.box(*S(389.3, 142.3), H(21.5), 2.6, 5, 1.3, 'b2b7af', top='a2a9a3')
    block(m, 375.2, 123.7, 391.8, 128.1, BASE, 14.4, PALE, False)
    m.prism(rect(374.9, 123.4, 392.1, 128.1), H(14.4), H(14.8), TRIM, cap=DECK, bottom=True)
    w = face(m, 375.2, 123.7, 391.8, 123.7)
    w.panel(w.length/2, H(BASE), w.length, 8.7, SAND, .03)
    band(w, 7.6, .25, .15)
    windows(w, spaced(w.length, 3, 2), [(5.3, 1.5, 1.6)], 41)
    for i, s in enumerate(spaced(w.length, 3, 2)):
        opening(w, s, 9.2, 1.7, 3.4, 43, i, 0)
        if m.detail:
            w.box(s, H(12.8), 2.5, .4, .25, TRIM, .2)
    w = face(m, 373.8, 128.1, 393.4, 128.1)
    band(w, 17.9, .6, .5)
    # Park Street side: glass block over a flat metal canopy.
    block(m, 367.4, 131.6, 373.8, 148.3, BASE, 14.5, PALE, DECK)
    for w, n in ((face(m, 367.4, 148.3, 367.4, 131.6), 5), (face(m, 367.4, 131.6, 373.8, 131.6), 2)):
        step = w.length/n
        for i in range(n):
            w.panel((i+.5)*step, H(9.9), step-.5, 3.7, BLOCK, .05)
            w.panel((i+.5)*step, H(6), step-.5, 2.4, ROOM if (i+n) % 3 == 0 else DARK, .05)
            if m.detail:
                for j in range(1, 4):
                    w.panel((i+.5)*step, H(9.9)+j*.92, step-.5, .05, TRIM, .08)
    for ring in (rect(363.6, 128.1, 367.4, 140.3), rect(367.4, 128.1, 373.8, 131.6)):
        m.prism(ring, H(8.7), H(9.15), CANOPY, bottom=True)

    # Stage tower: plain stone, narrow ledge, louvred monitor and low hip.
    block(m, 366.6, 148.3, 392.3, 162, BASE, 29.4, PALE)
    block(m, 368, 149.5, 390.9, 160.9, 29.4, 30.9, 'a9a79c', False)
    m.prism(rect(367.5, 149, 391.4, 161.4), H(30.9), H(31.15), TRIM, bottom=True)
    hip(m, *S(379.45, 155.2), H(31.15), 23.9, 12.4, 2.35, '7f8984', 13)
    if m.detail:
        for w, n in ((face(m, 368, 149.5, 390.9, 149.5), 9), (face(m, 390.9, 160.9, 368, 160.9), 9)):
            w.row(n, H(29.75), .8, 1.9, '5f655f', .4)

    # Auditorium. The convex roof follows the ceiling line inside.
    roof = [(162, 17.65), (166, 19.25), (170, 20.15), (174, 20.85), (178, 21.25),
            (184, 21.5), (194.6, 21.85)]
    if not m.detail:
        roof = [roof[i] for i in (0, 1, 3, 4, 6)]
    x0, x1 = 367.9, 392.3
    for (ya, ea), (yb, eb) in zip(roof, roof[1:]):
        p, q, r, s = S(x0, ya), S(x1, ya), S(x1, yb), S(x0, yb)
        m.quad((*p, H(ea)), (*q, H(ea)), (*r, H(eb)), (*s, H(eb)), MEMBRANE)
        m.quad((*q, H(BASE)), (*r, H(BASE)), (*r, H(eb)), (*q, H(ea)), PALE)
        m.quad((*s, H(BASE)), (*p, H(BASE)), (*p, H(ea)), (*s, H(eb)), PALE)
        if m.detail:
            for u, v in ((p, s), (q, r)):
                m.beam((*u, H(ea)), (*v, H(eb)), .14, TRIM, 4)
    k = 10 if m.detail else 6
    bow = [(x1-(x1-x0)*i/k, 194.6+2.3*(1-(2*i/k-1)**2)) for i in range(k+1)]
    m.cap([S(*p) for p in bow], H(21.85), MEMBRANE)
    for a, b in zip(bow, bow[1:]):
        w = m.wall(S(*a), S(*b))
        w.panel(w.length/2, H(BASE), w.length, 21.85-BASE, PALE, 0)
        w.box(w.length/2, H(21.55), w.length, .2, .32, TRIM, .02)
        # Slim vertical light panels on the curved lake wall.
        w.box(w.length/2, H(13), .42, .28, 6.6, TRIM, .14)
    block(m, 371.6, 188.2, 376.2, 192.1, 21.6, 22.9, 'b9bbb3', 'a4a9a3')

    # Two glazed lobby floors under broad canopies that wrap the hall.
    block(m, 365.3, 171, 396.6, 203.6, BASE, 8.4, PALE, False)
    block(m, 371.4, 203.6, 392.9, 211, BASE, 8.6, PALE, False)
    m.prism(rect(363.5, 170, 398.3, 206.4), H(8.4), H(8.8), CANOPY, cap=pavers('c5bba6'), bottom=True)
    m.prism(rect(370, 206.4, 394.4, 213.5), H(8.7), H(9.15), CANOPY, bottom=True)
    block(m, 367.4, 171, 393.6, 198, 8.8, 11.7, PALE, False)
    m.prism(rect(366.2, 170, 395.3, 199.6), H(11.7), H(12.1), CANOPY, bottom=True)
    block(m, 392.3, 150.6, 398, 170, BASE, 11.75, PALE, DECK)
    def glazed(w, e, h, n, seed):
        step = w.length/n
        for i in range(n):
            w.panel((i+.5)*step, H(e), step-.16, h, ROOM if occupied(seed, i, 2) else DARK, .05)
            if m.detail:
                w.panel((i+.5)*step, H(e)+h*.72, step-.16, .08, CANOPY, .08)
    glazed(face(m, 393.6, 198, 367.4, 198), 8.95, 2.6, 12, 51)
    glazed(face(m, 393.6, 171, 393.6, 198), 8.95, 2.6, 8, 52)
    glazed(face(m, 367.4, 198, 367.4, 184), 8.95, 2.6, 5, 53)
    glazed(face(m, 392.9, 211, 371.4, 211), 4.8, 3.6, 9, 54)
    glazed(face(m, 392.9, 203.6, 392.9, 211), 4.8, 3.6, 3, 55)
    glazed(face(m, 371.4, 211, 371.4, 203.6), 4.8, 3.6, 3, 56)
    glazed(face(m, 396.6, 171, 396.6, 203.6), 4.8, 3.3, 11, 57)
    glazed(face(m, 365.3, 203.6, 365.3, 186), 5, 3.1, 6, 58)
    windows(face(m, 398, 150.6, 398, 170), spaced(19.4, 5, .6), [(8.6, 1.9, 2.1)], 59)
    railing(m, [(363.8, 171), (363.8, 206.1), (369.8, 206.1)], 8.8, 1, 3.2)
    railing(m, [(394.6, 206.1), (398, 206.1), (398, 171)], 8.8, 1, 3.2)


def build(m):
    core(m)
    links(m)
    commons(m)
    theater(m)
