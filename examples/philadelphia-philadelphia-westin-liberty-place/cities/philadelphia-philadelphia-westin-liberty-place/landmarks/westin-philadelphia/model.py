"""The Westin Philadelphia, the hotel on the 17th Street side of Liberty Place."""
from art import ashlar, brass, glass, metal, rectangle, standing_seam, warm, washed

W, E, N, S = -10., 10., 36.5, -39.6      # tower walls, west faces 17th Street
STEP1, STEP2 = -31.3, -35.3              # stepped south end
STREET, SHELF = -13.4, -12.3             # two planes of the street base
GATE = (11.2, 19.4)                      # porte-cochere

PLACE = dict(name="The Westin Philadelphia", at=[-75.168420933, 39.951944663],
             group="building", angle=-9.1, view=[-2, -2, 25, 18.35, 58, 58],
             detail=100, replace=[[[STREET, S], [E, S], [E, N], [STREET, N]]],
             lot=dict(ground=[STREET-1, S-1, E+1, N+1], surface="plaza"))

STONE = ashlar("dcc9b3")
JOINT = ashlar("b7a18c")
GRANITE = ashlar("8e8987")
DARKSTONE = ashlar("6f6b6b")
TEAL = metal("558f95")
TRIM = metal("3f747c")
SEAM = standing_seam("b9cfd2")
PENT = standing_seam("4f8d94")
GRAVEL = "b9b6ae"
PANE = glass("35566f")
SHOP = glass("2f4654")
LOUVRE = metal("4c575c")
UNIT = metal("a9b0b1")
PIT = metal("343a3d")
GOLD = brass("b08d4f")
AWNING = "2b2b2f"

ROOF, TOP, BAND = 47.5, 57.2, 43.6
MODULES = (23.5, 7.1, -9.3, -25.7)
FLOOR0, STOREY = 16.75, 2.74
# Each dormer sits between two bays with granite spandrels. Plain bays flank them.
BAYS = [(c+d, abs(d) < 3) for c in MODULES for d in (6.15, 2.05, -2.05, -6.15)]
BAYS = [(33.75, False)] + BAYS + [(-35.95, False)]


def occupied(face, bay, floor):
    return (face*11+bay*bay*5+floor*floor*3+bay*floor*7) % 31 < 4


def polygon(m, points, tint):
    for b, c in zip(points[1:], points[2:]):
        m.tri(points[0], b, c, tint)


def gable(m, w, s, z, half, eave, apex, back, front=.05):
    """A dormer with a steep pitched roof that runs back into the mansard."""
    def p(ds, h, out):
        return w.pt(s+ds, h, out)
    polygon(m, [p(-half, z, front), p(half, z, front), p(half, eave, front),
                p(0, apex, front), p(-half, eave, front)], TEAL)
    for k in (-1, 1):
        a, b = (front, -back) if k > 0 else (-back, front)
        m.quad(p(k*half, z, a), p(k*half, z, b), p(k*half, eave, b), p(k*half, eave, a), TEAL)
        m.quad(p(k*half, eave, a), p(k*half, eave, b), p(0, apex, b), p(0, apex, a), SEAM)
    t = front+.06
    polygon(m, [p(-half*.7, eave-.65, t), p(half*.7, eave-.65, t), p(0, apex-.75, t)], LOUVRE)
    if m.detail:
        for k in (-1, 1):
            m.beam(p(k*half, eave, front), p(0, apex, front), .15, SEAM, 4)
        m.beam(p(0, eave-.65, t), p(0, apex-.75, t), .1, TEAL, 4)
        for h in (.3, .6):
            r = half*.7*(1-h)
            z1 = eave-.65+h*(apex-eave-.1)
            m.beam(p(-r, z1, t), p(r, z1, t), .07, TEAL, 4)


def prow(m, w, s):
    """Small pointed bracket under each dormer."""
    a, b, c = w.pt(s-.85, ROOF+.2, .05), w.pt(s+.85, ROOF+.2, .05), w.pt(s, ROOF+.2, .95)
    tip = w.pt(s, ROOF-2.3, .05)
    m.tri(a, c, b, TEAL)
    m.tri(a, tip, c, TRIM)
    m.tri(c, tip, b, TRIM)

def shaft(m):
    west, east = m.wall((W, N), (W, S)), m.wall((E, S), (E, N))
    for j, w in enumerate((west, east)):
        def at(y):
            return N-y if j == 0 else y-S
        for y0, y1, top in ((STEP1, N, ROOF), (STEP2, STEP1, 41.), (S, STEP2, 33.)):
            mid, length = at((y0+y1)/2), y1-y0
            stone = min(top, BAND)
            w.panel(mid, 0, length, stone, STONE, 0)
            if top > BAND:
                w.panel(mid, BAND, length, top-BAND, TEAL, 0)
                w.box(mid, BAND-.12, length, .3, .26, TRIM, .05)
            if m.detail:
                for f in range(11):
                    z = FLOOR0-.62+f*STOREY
                    if z < stone-.4:
                        w.panel(mid, z, length, .09, JOINT, .025)
        for i, (y, strip) in enumerate(BAYS):
            limit = ROOF if y > STEP1 else 41. if y > STEP2 else 33.
            rows = 10 if limit == ROOF else 9 if limit == 41 else 6
            s = at(y)
            if strip:
                w.panel(s, FLOOR0-.55, 2.2, BAND-FLOOR0+.3, GRANITE, .05)
            for f in range(rows):
                z = FLOOR0+f*STOREY
                lit = occupied(j, i, f)
                w.panel(s, z, 1.95, 1.5, warm("85796a") if lit else PANE, .1)
                if m.detail:
                    w.panel(s, z-.12, 2.1, .12, TRIM, .12)
                    w.panel(s+.35, z, .08, 1.5, TRIM, .13)
            if rows == 10:
                w.panel(s, BAND+.75, 2.35, 1.75, warm("85796a") if occupied(j, i, 11) else PANE, .1)
                if m.detail:
                    for d in (-.4, .4):
                        w.panel(s+d, BAND+.75, .08, 1.75, TRIM, .13)
        for i, y in enumerate(MODULES):
            hidden = j == 0 and i == 2       # this one stands against the penthouse
            gable(m, w, at(y), ROOF, 3.6, 49.8, 52.75, .3 if hidden else 2.8,
                  .3 if hidden else .05)
            prow(m, w, at(y))

    # South end. Two steps cut the top floors back under pointed gables.
    for y, z0, z1 in ((S, 0, 33.), (STEP2, 33., 41.), (STEP1, 41., ROOF)):
        w = m.wall((W, y), (E, y))
        w.panel(10, z0, 20, z1-z0, STONE, 0)
        for x in (.2, 19.8):
            w.box(x, z1, .4, .4, .6, TRIM, -.2)
        w.box(10, z1, 20, .4, .6, TRIM, -.2)
    for y, z, back in ((STEP2, 33., 1.9), (STEP1, 41., 1.7)):
        w = m.wall((W, y), (E, y))
        a, b = [w.pt(x, z, back) for x in (2, 18)]
        c, d = [w.pt(x, z+2.2, back) for x in (18, 2)]
        e, f = [w.pt(x, z+(8 if z == 33 else 6.3), .05) for x in (18, 2)]
        m.quad(a, b, c, d, TEAL)
        m.quad(d, c, e, f, SEAM)
        g, h = w.pt(2, z, .05), w.pt(18, z, .05)
        polygon(m, [g, a, d, f], TEAL)
        polygon(m, [b, h, e, c], TEAL)
        m.quad(*[(x, yy, z+.01) for x, yy in ((W, y-4), (E, y-4), (E, y), (W, y))], GRAVEL)
    for y, z, half, eave, apex, back in ((S, 33., 2.6, 35.1, 38.1, 4.3),
                                         (STEP2, 41., 3.5, 43.3, 46.2, 4.),
                                         (STEP1, ROOF, 3.5, 49.8, 52.75, 2.8)):
        gable(m, m.wall((W, y), (E, y)), 10, z, half, eave, apex, back)
    w = m.wall((W, S), (E, S))
    for f in range(5):
        w.panel(10, FLOOR0+1+f*STOREY, 1.9, 1.3, LOUVRE, .09)
    w.panel(10, 0, 20, 12.6, GRANITE, .04)
    for z, width in ((12.6, 13), (14.4, 9.4), (16.2, 5.8)):
        w.panel(10, z, width, 1.8, GRANITE, .04)
    if m.detail:
        for f in range(7):
            w.panel(10, 16.1+f*STOREY, 20, .09, JOINT, .025)

    w = m.wall((E, N), (W, N))
    w.panel(10, 0, 20, BAND, STONE, 0)
    w.panel(10, BAND, 20, ROOF-BAND, TEAL, 0)
    w.box(10, BAND-.12, 20, .3, .26, TRIM, .05)
    if m.detail:
        for f in range(11):
            w.panel(10, FLOOR0-.62+f*STOREY, 20, .09, JOINT, .025)


def crown(m):
    m.cap(rectangle(0, (N+STEP1)/2, 20, N-STEP1), ROOF, GRAVEL)
    # Parapet at the edge of the flat ledge, open where the penthouse meets the wall.
    m.box(9.8, (N+STEP1)/2, ROOF, .4, N-STEP1, .6, TRIM, bottom=False)
    m.box(0, N-.2, ROOF, 19.2, .4, .6, TRIM, bottom=False)
    for a, b in ((0, N), (STEP1, -18.6)):
        m.box(-9.8, (a+b)/2, ROOF, .4, b-a, .6, TRIM, bottom=False)
    low, high = rectangle(0, 2.6, 17.4, 64.4), rectangle(0, 2.4, 11.4, 59)
    m.prism(low, ROOF, 49.7, TEAL, cap=False)
    m.prism(low, 49.7, TOP, SEAM, cap=False, roof=high)
    m.box(-8.85, -9.3, ROOF, 2.4, 18.6, 54.1-ROOF, PENT, top=GRAVEL, bottom=False)
    m.box(-6.675, -9.3, ROOF, 1.95, 18.6, TOP-ROOF, PENT, top=GRAVEL, bottom=False)

    wells = [(0, 16.6, 9.8, 28.6, 50.2), (-2.6, -1.6, 4.6, 6.2, 50.2), (2.7, -18.2, 4.4, 5.6, 54.1)]
    rings = [rectangle(x, y, w, d) for x, y, w, d, _ in wells]
    m.cap(high, TOP, GRAVEL, [r[::-1] for r in rings])
    for ring, (*_, z) in zip(rings, wells):
        m.sides(ring[::-1], z, ring[::-1], TOP, PIT)
        m.cap(ring, z, PIT)
    # Rows of cooling units seen in the open plant well.
    for y in (28.3, 19.3, 14.6, 5.9):
        for x in (-2.45, 2.45):
            m.box(x, y, 52.4, 4.3, 3.3, 4.4, UNIT, bottom=False)
            if m.detail:
                for dx in (-1.05, 1.05):
                    m.column(x+dx, y, 56.8, .85, .18, PIT, 10)
    m.box(-2.7, -1.9, 50.2, 3.4, 4.6, 4.9, UNIT, bottom=False)
    m.box(2.5, -17.9, 54.1, 2.4, 2.8, 1.7, UNIT, bottom=False)
    if m.detail:
        for y in (23.8, 10.2):
            for x in (-2, 0, 2):
                m.box(x, y, 53.2, .3, 5, .3, UNIT)
        for y in (24, 17, 10):
            m.box(0, y, 56.85, 9.8, .22, .25, UNIT)
    for x, y, w, h in ((-4.5, -10.6, .9, 1.1), (4.6, -14.4, .7, 1.4), (2, -21.8, .8, 1.2),
                       (-3.5, -17.6, .6, .8), (3.4, -8.4, 1.1, .6)):
        m.box(x, y, TOP, w, w, h, UNIT, bottom=False)


def base(m):
    g0, g1 = GATE
    head = 4.55
    ends = ((STEP1, g0), (g1, N))
    for a, b in ends:
        m.box(-11.15, (a+b)/2, 0, 2.3, b-a, 15.8, STONE, top=GRAVEL, bottom=False)
        m.box(-12.85, (a+b)/2, 0, 1.1, b-a, 11, GRANITE, top=GRAVEL, bottom=False)
    mid = (g0+g1)/2
    m.box(-11.15, mid, head, 2.3, g1-g0, 15.8-head, STONE, top=GRAVEL)
    m.box(-12.85, mid, head, 1.1, g1-g0, 11-head, GRANITE, top=GRAVEL)
    corner = [(STREET, STEP1), (STREET, S+1.5), (STREET+1.5, S), (W, S), (W, STEP1)]
    m.prism(corner, 0, 10.4, GRANITE, cap=GRAVEL)

    # Upper wall behind the bays: paired cornices and square stone windows.
    upper = m.wall((SHELF, N), (SHELF, STEP1))
    full = upper.length
    for z, h, tint in ((15.35, .55, TRIM), (14.75, .25, TEAL), (11.05, .3, TRIM)):
        upper.box(full/2, z, full, .4, h, tint, .1)
    for i, (y, strip) in enumerate(BAYS[:-2]):
        lit = i in (3, 4, 9, 14)
        upper.panel(N-y, 12.35, 2.7, 1.8, warm("85796a") if lit else PANE, .06)
        if m.detail:
            upper.panel(N-y, 12.35, .09, 1.8, TRIM, .09)

    # Steel posts and glazed bays line the pavement, in step with the dormers.
    w = m.wall((STREET, N), (STREET, S+1.5))
    posts = [35.8-8.2*i for i in range(10)]
    for i, (a, b) in enumerate(zip(posts, posts[1:])):
        y, s = (a+b)/2, N-(a+b)/2
        gate = i == 2
        tall = i in (0, 2, 4, 6)
        top = 9.7
        if i == 8:
            top = 9.1
        w.panel(s, 5.1, 6.9, top-5.1, SHOP, .07)
        for k in range(4):
            if (i*3+k*5) % 7 < 2 or gate and k in (0, 2):
                w.panel(s-2.55+k*1.7, 5.25, 1.55, 1.95, warm("85796a"), .1)
        if tall:
            # A pointed glass head rises in front of the upper wall.
            polygon(m, [w.pt(s-3.45, top, .07), w.pt(s+3.45, top, .07), w.pt(s+3.45, 11, .07),
                        w.pt(s, 13.1, .07), w.pt(s-3.45, 11, .07)], SHOP)
            for k in (-1, 1):
                p, q = (s-3.45, 11), (s, 13.1)
                if k > 0:
                    p, q = q, (s+3.45, 11)
                m.quad(w.pt(*p, .07), w.pt(*q, .07), w.pt(*q, -1.1), w.pt(*p, -1.1), SHOP)
                m.beam(w.pt(s+k*3.45, 11, .1), w.pt(s, 13.1, .1), .13, TEAL, 4)
        if not gate:
            w.panel(s, .55, 6.9, 3.35, SHOP, .07)
            for k in range(4):
                if (i+k*3) % 5 < 2:
                    w.panel(s-2.55+k*1.7, .75, 1.5, 2.45, warm("b7946a"), .1)
            if i > 2:
                m.quad(w.pt(s-3.3, 3.5, 1.05), w.pt(s+3.3, 3.5, 1.05),
                       w.pt(s+3.3, 4.6, .1), w.pt(s-3.3, 4.6, .1), AWNING)
        if m.detail:
            for z in (5.1, 7.35, top):
                w.box(s, z, 6.9, .16, .16, TEAL, .12)
            for k in range(5):
                w.panel(s-3.4+k*1.7, 5.1, .12, top-5.1, TEAL, .13)
                if not gate:
                    w.panel(s-3.4+k*1.7, .55, .12, 3.35, TEAL, .13)
    for i, y in enumerate(posts[:-1]):
        s = N-y
        w.box(s, 0, .34, .34, 11.9, TRIM, .3)
        w.box(s, 0, .95, .7, 1.05, DARKSTONE, .2)
        if m.detail:
            for k in range(5):           # open steel fan at the top of each post
                m.beam(w.pt(s, 11.7, .3), w.pt(s-.8+k*.4, 12.75-.12*abs(k-2)**2, .3), .045, TRIM, 4)
    for a, b in ends:
        w.box(N-(a+b)/2, 4.62, b-a, .24, .3, TRIM, .05)
    w.box(N-(STEP1+S+1.5)/2, 10.3, STEP1-S-1.5, .3, .5, TRIM, 0)


def entrance(m):
    g0, g1 = GATE
    y = (g0+g1)/2
    # Shallow drive court, open behind the canopy.
    m.box(-12.4, y, .02, 2, g1-g0, .06, "a99c8a", bottom=False)
    w = m.wall((-11.4, g1), (-11.4, g0))      # stands forward of the mall podium
    w.panel(4.1, .1, 8.2, 4.4, washed("d9b783"), .05)
    for s in (1.5, 4.1, 6.7):
        w.panel(s, .1, 1.5, 2.9, warm("c79d63"), .1)
        if m.detail:
            w.panel(s, .1, .09, 2.9, GOLD, .14)
            w.panel(s, 3, 1.7, .13, GOLD, .14)
    for yy in (g0+2.7, g1-2.7):
        m.column(-12.9, yy, 0, .42, 4.55, STONE, 12, cap=False)
        m.column(-12.9, yy, 1.1, .49, .22, GOLD, 12)
    # Blank sign fascia with polished brass edges.
    cx, depth, wide = -15.45, 4.1, 9.1
    m.box(cx, y, 3.55, depth, wide, 1.05, "302d2e", top="57534e", bottom=False)
    m.quad(*[(px, py, 3.54) for px, py in rectangle(cx, y, depth, wide)[::-1]], warm("d8ad70"))
    for z in (3.5, 4.5):
        for dy in (-wide/2, wide/2):
            m.box(cx, y+dy, z, depth+.2, .16, .18, GOLD)
        m.box(cx-depth/2, y, z, .16, wide+.2, .18, GOLD)
    for dy in (-4.1, 4.1):
        m.box(-16.9, y+dy, 0, .3, .3, 3.55, GOLD, bottom=False)
    m.light(cx, y, 3.1, 8.5, "ffc98a")
    m.light(-12.6, y, 3.2, 6, "ffc98a")
    # Two raked poles, one national flag and one plain dark house flag.
    for yy, national in ((g1+.1, True), (g0-.1, False)):
        a, b = (STREET-.3, yy, 5.6), (STREET-3.6, yy, 9.9)
        m.beam(a, b, .07, UNIT, 5)
        def f(u, v):
            t = .95-.42*u
            return (a[0]+(b[0]-a[0])*t, yy+.04, a[2]+(b[2]-a[2])*t-2.1*v)
        def cloth(u0, u1, v0, v1, tint):
            p = [f(u0, v1), f(u1, v1), f(u1, v0), f(u0, v0)]
            m.quad(*p, tint)
            m.quad(*p[::-1], tint)
        if not national:
            cloth(0, 1, 0, 1, "3a3340")
        elif m.detail:
            for k in range(7):
                left = 0 if k > 3 else .42
                cloth(left, 1, k/7, (k+1)/7, "eee8df" if k % 2 else "b03a42")
            cloth(0, .42, 0, 4/7, "34456f")
        else:
            cloth(.42, 1, 0, 4/7, "cf8a89")
            cloth(0, 1, 4/7, 1, "cf8a89")
            cloth(0, .42, 0, 4/7, "34456f")


def build(m):
    shaft(m)
    crown(m)
    base(m)
    entrance(m)
