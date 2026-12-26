"""133 Second Street (Morton L. Cook Building), San Francisco. See source.json.

Local -Y is the Second Street front. Local -X is the long Minna Street side.
Both share tan brick, quoined piers and a deep modillion cornice.
"""
from art import brick, glass, lit, metal, warm, window

X, Y = 4.56, 12.25
PLAN = [(-X, -Y), (X, -Y), (X, Y), (-X, Y)]

PLACE = dict(name='133 Second Street', at=[-122.3989853, 37.7876795], angle=-45.5,
             group='building', view=[-1, -1, 8.5, 19.8, 50, 72], detail=52,
             replace=[[[-5.3, -11.9], [4.3, -11.9], [4.3, 11.7], [-5.3, 11.7]]])

BRICK = brick('cdb896')
QUOIN = 'd8c5a4'
REVEAL = 'aa9877'
BLIND = 'bdac8b'
SILL = 'c3b292'
REAR = brick('a98a6c')
CREAM = 'e6dcc6'
SOFFIT = 'bda988'
SHOP = '3a3d40'
SHOP_TRIM = '4b4f52'
PANEL = '45484a'
SASH = '3f4446'
DARK = glass('394650')
STREET = glass('2b353c')
IRON = metal('b7a88c')
DUCT = 'cbbd9f'
UNIT = metal('a9aeac')
ROOF = 'd6d6d0'

BASE = -1.0
BAND = 5.4                       # top of the shopfront cornice
BRICK_TOP = 16.0
FLOORS = [(5.95, 8.05), (9.4, 11.6), (13.05, 15.25)]
RISE = .2                        # rise of the segmental heads
RECESS = .24

# Center and width of each opening, measured from the west corner.
FRONT = [(1.67, 1.1), (3.6, 1.1), (5.52, 1.1), (7.45, 1.1)]
MINNA = [(1.72, .72), (3.4, 1.35), (5.08, .72), (8.35, 1.0), (10.5, 1.0),
         (12.9, 1.0), (15.4, 1.0), (20.75, 1.35), (22.6, .72)]
FRONT_LIT = {(0, 1), (1, 3), (2, 0)}
MINNA_LIT = {(0, 3), (1, 1), (2, 4), (2, 8)}


def bar(w, s0, s1, z0, z1, front, tint, back=0, ends=True, under=False, top=None):
    """A strip projecting from the wall, without its hidden back."""
    m, p = w.model, w.pt
    m.quad(p(s0, z0, front), p(s1, z0, front), p(s1, z1, front), p(s0, z1, front), tint)
    m.quad(p(s0, z1, front), p(s1, z1, front), p(s1, z1, back), p(s0, z1, back), top or tint)
    if under:
        m.quad(p(s0, z0, back), p(s1, z0, back), p(s1, z0, front), p(s0, z0, front), tint)
    if ends:
        m.quad(p(s0, z0, back), p(s0, z0, front), p(s0, z1, front), p(s0, z1, back), tint)
        m.quad(p(s1, z0, front), p(s1, z0, back), p(s1, z1, back), p(s1, z1, front), tint)


def opening(m, w, s, width, lo, hi, tint, blind, seed):
    """One window with a shallow arched head, set back in the brick."""
    a, b, i, p = s-width/2, s+width/2, -RECESS, w.pt
    spring = hi-RISE
    n = 4 if m.detail else 2
    arc = [(a+width*k/n, hi-RISE*(2*k/n-1)**2) for k in range(n+1)]
    for (c, y), (d, q) in zip(arc, arc[1:]):
        m.quad(p(c, y), p(d, q), p(d, hi), p(c, hi), BRICK)
        if m.detail and not blind:
            m.quad(p(c, y, i), p(d, q, i), p(d, q), p(c, y), REVEAL)
    if blind:
        i = -.1
    m.quad(p(a, lo), p(a, lo, i), p(a, spring, i), p(a, spring), REVEAL)
    m.quad(p(b, lo, i), p(b, lo), p(b, spring), p(b, spring, i), REVEAL)
    m.quad(p(a, lo), p(b, lo), p(b, lo, i), p(a, lo, i), SILL)
    w.panel(s, lo, width, hi-lo, BLIND if blind else DARK, i)
    if blind:
        return
    if tint:
        w.panel(s, lo+.12, width-.24, spring-lo-.12, tint, i+.03)
    mid = lo+(hi-lo)*.48
    w.panel(s, mid, width, .1, SASH, i+.09)
    if m.detail:
        for x in (a+.05, b-.05):
            w.panel(x, lo, .1, hi-lo, SASH, i+.07)
        w.panel(s, lo, width, .1, SASH, i+.075)
        w.panel(s, lo, .045, hi-lo, SASH, i+.06)
        if not tint and seed % 3 == 0:
            w.panel(s, mid+.1, width-.2, spring-mid-.1, 'a5a59d', i+.03)
        # Keystone over the arch.
        bar(w, s-.09, s+.09, hi-.12, hi+.24, .06, QUOIN)


def upper(m, w, windows, occupied, blind=()):
    """Three brick floors above the shopfront band."""
    L, p = w.length, w.pt
    z = BAND-.3
    for floor, (lo, hi) in enumerate(FLOORS):
        m.quad(p(0, z), p(L, z), p(L, lo), p(0, lo), BRICK)
        s = 0
        for k, (c, width) in sorted(enumerate(windows), key=lambda v: v[1][0]):
            m.quad(p(s, lo), p(c-width/2, lo), p(c-width/2, hi), p(s, hi), BRICK)
            tint = None
            if (floor, k) in occupied:
                tint = warm('c9ab80') if (floor+k) % 2 else window('c2b08f')
            opening(m, w, c, width, lo, hi, tint, k in blind, floor*5+k*2)
            s = c+width/2
        m.quad(p(s, lo), p(L, lo), p(L, hi), p(s, hi), BRICK)
        z = hi
    m.quad(p(0, z), p(L, z), p(L, 16.75), p(0, 16.75), BRICK)


def quoins(m, w, s0, s1):
    if not m.detail:
        bar(w, s0, s1, BAND, BRICK_TOP, .06, QUOIN)
        return
    count, z0 = 20, BAND+.05
    step = (BRICK_TOP-z0)/count
    for k in range(count):
        bar(w, s0, s1, z0+k*step, z0+(k+1)*step-.09, .075, QUOIN)


def crown(m):
    """Frieze, cornice and pale parapet around the street corner."""
    def path(out):
        # Rear end of Minna, the street corner, then the Rincon party wall.
        return [(-X-out, Y), (-X-out, -Y-out), (X, -Y-out)]

    def ring(o0, z0, o1, z1, tint):
        a, b = path(o0), path(o1)
        for i in range(2):
            m.quad((*a[i], z0), (*a[i+1], z0), (*b[i+1], z1), (*b[i], z1), tint)

    ring(.07, 15.96, .07, 16.12, QUOIN)
    ring(.07, 16.12, 0, 16.12, QUOIN)
    ring(.12, 16.36, .12, 16.66, SOFFIT)
    ring(.12, 16.66, .62, 16.66, SOFFIT)
    ring(.62, 16.66, .75, 16.98, CREAM)
    ring(.75, 16.98, .3, 17.06, CREAM)
    ring(.3, 17.06, .34, 18.02, CREAM)
    ring(.34, 18.02, .34, 18.14, CREAM)
    ring(.34, 18.14, -.45, 18.14, CREAM)
    ring(-.45, 18.14, -.45, 16.2, 'c8c0b0')
    # Closed ends at the rear corner and the party wall.
    line = [(.12, 16.36), (.12, 16.66), (.62, 16.66), (.75, 16.98), (.3, 17.06), (.34, 18.14),
            (-.45, 18.14), (-.45, 16.36)]
    for at, flip in ((lambda o, z: (-X-o, Y, z), False), (lambda o, z: (X, -Y-o, z), True)):
        for part in ([line[0], line[1], line[6], line[7]], [line[2], line[3], line[4], line[1]],
                     [line[1], line[4], line[5], line[6]]):
            q = [at(*v) for v in part]
            m.quad(*(q if flip else q[::-1]), CREAM)
    for w, n in ((m.wall(PLAN[0], PLAN[1]), 15), (m.wall(PLAN[3], PLAN[0]), 40)):
        if not m.detail:
            n = n//2
        for k in range(n):
            s = w.length*(k+.5)/n
            bar(w, s-.12, s+.12, 16.38, 16.63, .5, CREAM, .12, under=True)


def shopfronts(m, front, side):
    """Dark painted street floor with blank sign bands and a striped awning."""
    p = front.pt
    L = front.length
    # Second Street: corner pier, recessed entrance, two glazed bays, end pier.
    stops = [.95, 3.25, 5.55, L-.45]
    hi, back = 4.2, -.3
    front.panel(.475, BASE, .95, hi-BASE, SHOP, 0)
    front.panel(L-.225, BASE, .45, hi-BASE, SHOP, 0)
    front.panel((stops[0]+stops[-1])/2, BASE, stops[-1]-stops[0], hi-BASE, STREET, back)
    m.quad(p(.95, BASE), p(.95, BASE, back), p(.95, hi, back), p(.95, hi), SHOP)
    m.quad(p(stops[-1], BASE, back), p(stops[-1], BASE), p(stops[-1], hi), p(stops[-1], hi, back), SHOP)
    front.panel((stops[1]+stops[-1])/2, BASE, stops[-1]-stops[1], .5-BASE, PANEL, -.06)
    for s in stops[1:3]:
        bar(front, s-.09, s+.09, BASE, hi, .02, SHOP_TRIM, back)
    front.panel(2.1, .15, 1.5, 2.25, 'b39a70', back+.05)      # paired timber doors
    front.panel(4.4, .75, 1.7, 1.9, warm('b98c5c'), back+.04)
    if m.detail:
        front.panel(2.1, .15, .06, 2.25, SHOP, back+.08)
        for s in (1.72, 2.48):
            front.panel(s, 1.0, .42, 1.2, glass('46545a'), back+.075)
        for a, b in zip(stops[1:], stops[2:]):
            for f in (1/3, 2/3):
                front.panel(a+(b-a)*f, .5, .06, hi-.5, SHOP_TRIM, back+.07)
        front.panel((stops[0]+stops[-1])/2, 2.72, stops[-1]-stops[0], .1, SHOP_TRIM, back+.09)

    # Minna Street. The same dark piers, then plainer service openings.
    T = side.length
    holes = [(1.5, 5.5, STREET), (6.9, 9.2, STREET), (10.4, 12.3, 'a77d4e'),
             (17.2, 18.4, '41716d'), (20.2, 21.5, '41716d')]
    s = 0
    for a, b, tint in holes:
        lo = .85 if tint is STREET else -.35
        top = hi if a < 14 else 2.7
        q = side.pt
        a, b = T-a, T-b
        m.quad(q(a, BASE), q(T-s, BASE), q(T-s, hi), q(a, hi), SHOP)
        m.quad(q(b, BASE), q(a, BASE), q(a, lo), q(b, lo), PANEL)
        if top < hi:
            m.quad(q(b, top), q(a, top), q(a, hi), q(b, hi), SHOP)
        c = -.22
        m.quad(q(b, lo), q(b, lo, c), q(b, top, c), q(b, top), SHOP)
        m.quad(q(a, lo, c), q(a, lo), q(a, top), q(a, top, c), SHOP)
        m.quad(q(b, lo), q(a, lo), q(a, lo, c), q(b, lo, c), SHOP_TRIM)
        side.panel((a+b)/2, lo, a-b, top-lo, tint, c)
        if tint is STREET:
            parts = 4 if a-b > 3 else 2
            side.panel(a-(a-b)*(.5/parts), lo+.1, (a-b)/parts-.16, 1.9, warm('ad8052'), c+.03)
            for k in range(1, parts):
                if m.detail or k*2 == parts:
                    side.panel(b+(a-b)*k/parts, lo, .16 if k*2 == parts else .08, top-lo, '6b4a3a', c+.08)
            if m.detail:
                side.panel((a+b)/2, 3.05, a-b, .12, '6b4a3a', c+.09)
        s = T-b
    m.quad(side.pt(0, BASE), side.pt(T-s, BASE), side.pt(T-s, hi), side.pt(0, hi), SHOP)

    # A blank fascia and small cornice wrap both street fronts.
    def wrap(o0, z0, o1, z1, tint):
        a, b = ([(-X-o, Y), (-X-o, -Y-o), (X, -Y-o)] for o in (o0, o1))
        for i in range(2):
            m.quad((*a[i], z0), (*a[i+1], z0), (*b[i+1], z1), (*b[i], z1), tint)
    wrap(-.3, hi, .1, hi, SHOP)
    wrap(.1, hi, .1, 5.12, PANEL)
    wrap(.1, 5.12, .38, 5.2, SHOP_TRIM)
    wrap(.38, 5.2, .38, BAND, SHOP_TRIM)
    wrap(.38, BAND, 0, BAND+.04, SHOP_TRIM)
    for w, s in ((side, 0), (front, L)):
        q = [w.pt(s, hi), w.pt(s, hi, .1), w.pt(s, BAND, .1), w.pt(s, BAND)]
        m.quad(*(q if s == 0 else q[::-1]), SHOP)

    # Awning, in alternating bands. A coarser stripe holds up at a distance.
    a, b = .95, L-.2
    n = 25 if m.detail else 9
    for k in range(n):
        c, d = a+(b-a)*k/n, a+(b-a)*(k+1)/n
        tint = '34373a' if k % 2 == 0 else 'e2ded4'
        m.quad(p(c, 3.2, 1.15), p(d, 3.2, 1.15), p(d, 4.12, .12), p(c, 4.12, .12), tint)
        m.quad(p(c, 2.95, 1.15), p(d, 2.95, 1.15), p(d, 3.2, 1.15), p(c, 3.2, 1.15), tint)
    m.quad(p(a, 4.1, .12), p(b, 4.1, .12), p(b, 3.18, 1.14), p(a, 3.18, 1.14), '2c2f31')
    m.tri(p(a, 3.2, .12), p(a, 3.2, 1.15), p(a, 4.12, .12), '34373a')
    m.tri(p(b, 3.2, 1.15), p(b, 3.2, .12), p(b, 4.12, .12), '34373a')
    if m.detail:
        # Small shaded lamps over the fascia.
        for w, places in ((front, (1.6, 3.6, 5.6, 7.6)), (side, (T-1.7, T-4.2, T-6.6, T-9))):
            for s in places:
                w.box(s, 5.5, .2, .24, .16, lit('ffd9a0'), .5)
        m.light(*p(2.1, 2.8, .7), 2.6, 'ffc27c')


def escape(m, w):
    """Three balconies and folded stairs, with a hooked ladder to the roof."""
    T = w.length
    a, b = T-14.4, T-10.0
    r = .035 if m.detail else .05
    levels = [5.75, 9.2, 12.85]
    for z in levels:
        w.box((a+b)/2, z, b-a, .95, .08, IRON, .52)
        path = [w.pt(a, z+1, .05), w.pt(a, z+1, .97), w.pt(b, z+1, .97), w.pt(b, z+1, .05)]
        m.rail(path, r, IRON, 3)
        if m.detail:
            m.rail([w.pt(a, z+.52, .97), w.pt(b, z+.52, .97)], .025, IRON, 3)
            for k in range(8):
                s = a+(b-a)*k/7
                m.beam(w.pt(s, z, .97), w.pt(s, z+1, .97), .022, IRON, 3)
    for z, q in zip(levels, levels[1:]):
        for o in (.35, .8):
            m.beam(w.pt(a+.6, z+.08, o), w.pt(b-.7, q, o), r, IRON, 3)
        if m.detail:
            for k in range(1, 11):
                f = k/11
                s, h = a+.6+(b-a-1.3)*f, z+.08+(q-z-.08)*f
                m.beam(w.pt(s, h, .35), w.pt(s, h, .8), .025, IRON, 3)
    for s in (a+.25, a+.7):
        m.rail([w.pt(s, levels[-1], .92), w.pt(s, 19.1, .92), w.pt(s, 19.1, -.2),
                w.pt(s, 18.14, -.2)], r, IRON, 3)
    if m.detail:
        for k in range(14):
            z = 13.4+k*.4
            m.beam(w.pt(a+.25, z, .92), w.pt(a+.7, z, .92), .02, IRON, 3)


def roof(m):
    i = .45
    m.quad((-X+i, -Y+i, 16.75), (X, -Y+i, 16.65), (X, Y, 16.2), (-X+i, Y, 16.55), ROOF)
    # Party and rear walls. The Rincon Building covers most of the former.
    for a, b, tint in ((PLAN[1], PLAN[2], REAR), (PLAN[2], PLAN[3], REAR)):
        w = m.wall(a, b)
        top = 17.35 if a == PLAN[2] else 16.85
        w.panel(w.length/2, BASE, w.length, top-BASE, tint, 0)
        m.quad(w.pt(0, top), w.pt(w.length, top), w.pt(w.length, top, -.25), w.pt(0, top, -.25), CREAM)
        m.quad(w.pt(w.length, 16.1, -.25), w.pt(0, 16.1, -.25), w.pt(0, top, -.25),
               w.pt(w.length, top, -.25), 'b9b2a6')

    def block(x0, x1, y0, y1, top, tint, cap=None, z=16.15):
        m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=z > 17)
    # Laser-measured volumes. Their uses are inferred from shape alone.
    block(-4.1, -1.4, 7.4, 10.3, 19.1, 'c9c6bd', 'dcdbd5')      # stair housing
    block(1.0, 4.3, 10.35, 11.98, 17.22, 'c1beb5', ROOF)        # raised rear deck
    block(3.4, 4.45, 8.3, 9.9, 19.0, REAR, '6f6a63')            # chimney
    block(-2.0, -.5, 4.75, 6.85, 17.88, UNIT)
    block(-.1, 1.3, 5.3, 6.8, 17.14, UNIT)
    block(-.1, .85, 3.3, 4.35, 18.0, UNIT)
    block(-3.15, -1.8, .15, 1.6, 17.9, UNIT)
    block(-3.8, -1.0, 2.4, 3.8, 17.47, metal('b9bdbb'))
    # The tall kitchen duct climbs the Minna wall and folds over the parapet.
    block(-X-1.2, -X-.12, 5.95, 7.25, 18.55, DUCT, z=5.5)
    block(-X-1.2, -2.2, 5.95, 7.25, 19.47, DUCT, z=18.55)
    block(-3.3, -2.2, 4.7, 5.95, 19.47, DUCT)
    block(-X-.35, -X+.75, 3.4, 5.95, 18.95, DUCT, z=18.14)
    if m.detail:
        for x, y, z, r in ((-1.25, 5.3, 17.88, .42), (-1.25, 6.3, 17.88, .42),
                           (.6, 6.05, 17.14, .5), (-2.48, .88, 17.9, .5)):
            m.column(x, y, z, r, .07, metal('667073'), 10)
        for z in (8.1, 10.7, 13.3, 15.6):
            block(-X-1.25, -X-.07, 5.9, 7.3, z+.1, 'b9a27d', z=z)
        for x, y in ((-3.4, -7.6), (-3.4, -9.6), (2.2, -3.5)):
            m.column(x, y, 16.4, .1, 1.2, UNIT, 6)
        w = m.wall((-1.4, 7.4), (-1.4, 10.3))
        w.panel(1.4, 16.65, .9, 2.0, '6d7473', .04)


def build(m):
    front, side = m.wall(PLAN[0], PLAN[1]), m.wall(PLAN[3], PLAN[0])
    T = side.length
    upper(m, front, FRONT, FRONT_LIT)
    # Distances on Minna run back from the street corner. One wide bay is infilled.
    upper(m, side, [(T-s, w) for s, w in MINNA], MINNA_LIT, blind={7})
    for s0, s1 in ((0, .85), (front.length-.85, front.length)):
        quoins(m, front, s0, s1)
    for s0, s1 in ((0, .85), (6.4, 7.3), (16.7, 17.6), (T-.85, T)):
        quoins(m, side, T-s1, T-s0)
    # Sill courses tie the windows of each bay together.
    for lo, _ in FLOORS[1:]:
        bar(front, .98, front.length-.98, lo-.24, lo-.04, .16, SILL, under=m.detail)
        for a, b in ((1.1, 5.7), (7.6, 9.9), (14.6, 16.3), (19.8, 23.2)):
            bar(side, T-b, T-a, lo-.24, lo-.04, .14, SILL, under=m.detail)
    shopfronts(m, front, side)
    crown(m)
    escape(m, side)
    roof(m)
