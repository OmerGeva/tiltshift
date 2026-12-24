"""Old Main, Arizona State University, Tempe. Metres east and north of the survey centre."""
from art import ashlar, brick, glass, lit, metal, shingle, warm
from details import hip

PLACE = dict(name="Old Main", at=[-111.93396548, 33.42058445], angle=0, group="attraction",
             view=[-1, 1, 8.5, 19.4, 60, 203], detail=60, replace=[], anchor=[-1.9, 9, 21])

RED = brick("ad6750")
DEEP = brick("8f4e3e")
GRANITE = ashlar("93695a")
SAND = "a9695a"
TRIM = "7c332d"
ROOF = shingle("a3504a")
RIDGE = "d9c5bb"
COPPER = metal("8fb9a4")
FRAME = "35524c"
LATTICE = "80402f"
DECK = "dcd6ca"
STEP = "c9bca9"
DARK = glass("405a64")
ROOM = warm("5d5a49")

# Wall line, 45 cm inside the surveyed eaves. Counterclockwise from the southwest.
WALLS = [(-17.75, -12.15), (17.45, -12.15), (17.45, -9.45), (20.7, -9.45), (20.7, 9.75),
         (17.45, 9.75), (17.45, 12.5), (4.75, 12.5), (4.75, 9.75), (-8.45, 9.75),
         (-8.45, 12.5), (-17.75, 12.5), (-17.75, 9.75), (-20.75, 9.75), (-20.75, -9.45),
         (-17.75, -9.45)]
# Eaves stop behind the two front gables, whose brick runs straight up into the attic.
EAVES = [(-18.2, -12.6), (17.9, -12.6), (17.9, -9.9), (21.15, -9.9), (21.15, 10.2),
         (17.9, 10.2), (17.9, 12.44), (4.3, 12.44), (4.3, 10.2), (-8, 10.2),
         (-8, 12.44), (-18.2, 12.44), (-18.2, 10.2), (-21.2, 10.2), (-21.2, -9.9),
         (-18.2, -9.9)]
PORCH = [(-8.45, 9.75), (4.75, 9.75), (4.75, 12.4), (3.2, 13.05), (1.5, 13.85), (-.2, 14.2),
         (-3.5, 14.2), (-5.2, 13.85), (-6.9, 13.05), (-8.45, 12.4)]


def occupied(*key):
    """Same few lit rooms at both detail levels."""
    return sum(k*p for k, p in zip(key, (37, 17, 53))) % 7 in (1, 4)


def frame(x, y, n):
    """Local point on a facade: u to the viewer's right, v outward."""
    d = (-n[1], n[0])
    return lambda u, z, v=0.: (x+d[0]*u+n[0]*v, y+d[1]*u+n[1]*v, z)


def finial(m, x, y, z, h):
    n = 8 if m.detail else 4
    m.box(x, y, z-.35, .5, .5, .35+h*.26, COPPER, bottom=False)
    if m.detail:
        m.lathe(x, y, [(r, z+h*t) for r, t in ((.3, .26), (.3, .33), (.12, .4), (.24, .54),
                       (.1, .64), (.15, .72), (.05, .8), (0, 1))], COPPER, n)
    else:
        m.column(x, y, z+h*.26, .21, h*.74, COPPER, n, 0)


def gable(m, x, y, n, half, eave, ridge, depth, *, face=None, foot=None, over=.4, trim=TRIM, roof=ROOF):
    """A roof that dies into the hip behind it, with a brick face on the wall plane."""
    p = frame(x, y, n)
    b = -depth
    m.quad(p(-half, eave, b), p(-half, eave, over), p(0, ridge, over), p(0, ridge, b), roof)
    m.quad(p(half, eave, over), p(half, eave, b), p(0, ridge, b), p(0, ridge, over), roof)
    t = .38
    for s in (-1, 1):
        q = [p(s*half, eave-t, over), p(0, ridge-t, over), p(0, ridge, over), p(s*half, eave, over)]
        m.quad(*(q if s < 0 else [q[1], q[0], q[3], q[2]]), trim)
        q = [p(s*half, eave-t, 0), p(0, ridge-t, 0), p(0, ridge-t, over), p(s*half, eave-t, over)]
        m.quad(*(q if s < 0 else q[::-1]), trim)
    w = face or half-.3
    foot = eave-.3 if foot is None else foot
    slope = (ridge-eave)/half
    m.quad(p(-w, foot), p(w, foot), p(w, eave-t+slope*(half-w)), p(-w, eave-t+slope*(half-w)), RED)
    m.tri(p(-w, eave-t+slope*(half-w)), p(w, eave-t+slope*(half-w)), p(0, ridge-t), RED)
    # Low cheeks for the wall dormers.
    if foot < eave-1:
        for s in (-1, 1):
            q = [p(s*w, foot, b), p(s*w, foot), p(s*w, eave), p(s*w, eave, b)]
            m.quad(*(q if s < 0 else q[::-1]), RED)
            q = [p(s*half, eave-t, b), p(s*half, eave-t, over), p(s*half, eave, over), p(s*half, eave, b)]
            m.quad(*(q if s < 0 else q[::-1]), trim)
            # The soffit hides the gap between cheek and eave.
            q = [p(s*w, eave-t, b), p(s*w, eave-t, over), p(s*half, eave-t, over), p(s*half, eave-t, b)]
            m.quad(*(q if s < 0 else q[::-1]), trim)
    # Panelled apex and pale ridge cap.
    k = .27
    m.tri(p(-half*k, ridge-t-(ridge-eave)*k, .05), p(half*k, ridge-t-(ridge-eave)*k, .05),
          p(0, ridge-t, .05), TRIM)
    m.beam(p(0, ridge+.02, b), p(0, ridge+.02, over), .11, RIDGE, 4)


def sash(m, wall, s, z, w, h, on, *, arch=False, lattice=0., sill=True, out=.02):
    """Two-light timber sash. Pierced brick panels fill the head above many of them."""
    pane = ROOM if on else DARK
    if not m.detail:
        wall.panel(s, z, w, h+lattice, pane if not lattice else FRAME, out+.04)
        if lattice:
            wall.panel(s, z+.08, w-.16, h-.1, pane, out+.09)
        return
    if arch:
        wall.arch(s, z-.05, w+.62, h+.36, DEEP, out+.02, 8)
        wall.arch(s, z, w, h, FRAME, out+.05, 8)
        wall.arch(s, z+.1, w-.2, h-.2, pane, out+.09, 8)
    else:
        wall.panel(s, z, w, h+lattice, FRAME, out+.05)
        wall.panel(s, z+.1, w-.2, h-.2, pane, out+.09)
    if lattice:
        wall.panel(s, z+h, w, lattice, LATTICE, out+.08)
        for i in range(3):
            wall.panel(s, z+h+lattice*(.17+.3*i), w-.14, .06, SAND, out+.11)
    wall.panel(s, z+h*.5-.04, w-.1, .09, FRAME, out+.12)
    if sill:
        wall.box(s, z-.16, w+.24, .2, .16, SAND, out+.06)


def bays(m, wall, places, seed, *, upper_arch=False, w=1.12, basement=True):
    """One facade column per place: basement light, first floor, second floor."""
    for i, s in enumerate(places):
        if basement:
            sash(m, wall, s, .95, w*.95, 1.25, occupied(seed, i, 0), sill=False, out=.14)
        sash(m, wall, s, 4.25, w, 2.5, occupied(seed, i, 1), lattice=.62)
        a = upper_arch is True or (upper_arch and i in upper_arch)
        sash(m, wall, s, 8.95, w, 3.05 if a else 2.8, occupied(seed, i, 2), arch=a)
        if m.detail:
            for z in (3.42, 7.95):
                wall.panel(s, z, w, .5, LATTICE, .04)
                for j in (.13, .33):
                    wall.panel(s, z+j, w-.12, .05, SAND, .07)


def railing(m, a, b, z, h=1.0, step=.32):
    m.beam((*a, z+h), (*b, z+h), .045, TRIM, 4)
    if m.detail:
        m.beam((*a, z+.14), (*b, z+.14), .03, TRIM, 4)
        length = ((a[0]-b[0])**2+(a[1]-b[1])**2)**.5
        k = max(1, round(length/step))
        for i in range(k+1):
            t = i/k
            x, y = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
            m.wire((x, y, z+.1), (x, y, z+h), .018, TRIM)


def flight(m, x0, x1, y0, y1, z0, z1, n):
    """North-south steps, from z0 at y0 to z1 at y1."""
    n = n if m.detail else max(2, n//3)
    for i in range(n):
        a, b = y0+(y1-y0)*i/n, y0+(y1-y0)*(i+1)/n
        m.box((x0+x1)/2, (a+b)/2, -.6, x1-x0, abs(b-a), z0+(z1-z0)*(i+1)/n+.6, STEP, bottom=False)


def cheek(m, a, b, za, zb, w=.42, low=-.6):
    """A sloped sandstone parapet beside steps."""
    dx, dy = b[0]-a[0], b[1]-a[1]
    k = w/2/(dx*dx+dy*dy)**.5
    ox, oy = -dy*k, dx*k
    r = [(a[0]-ox, a[1]-oy, za), (b[0]-ox, b[1]-oy, zb), (b[0]+ox, b[1]+oy, zb), (a[0]+ox, a[1]+oy, za)]
    m.quad(*r, SAND)
    for p, q in zip(r, r[1:]+r[:1]):
        m.quad((p[0], p[1], low), (q[0], q[1], low), q, p, GRANITE)


def main_roof(m):
    # Two intersecting hips rise behind a flat gutter to an upright curb around the deck.
    def ring(x0, x1, y0, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring(-20.4, 20.35, -9.1, 9.4), 13.5, 18.85, ROOF, cap=False, roof=ring(-14, 13.9, -2.2, 3))
    m.prism(ring(-17.4, 17.1, -11.8, -2.2), 13.5, 18.85, ROOF, cap=False, roof=ring(-10.5, 10.8, -5.4, -2.2))
    edge = [(-14, 3), (-14, -2.2), (-10.5, -2.2), (-10.5, -5.4), (10.8, -5.4), (10.8, -2.2),
            (13.9, -2.2), (13.9, 3)]
    m.prism(edge, 18.8, 19.7, TRIM, cap=DECK)
    m.rail([(*p, 19.72) for p in edge], .11, RIDGE, 4, True)
    m.prism(EAVES, 13.02, 13.5, TRIM, bottom=True)
    # Broad front gables have different spans. The west ridge is 23.5 m from the east one.
    gable(m, -12.8, 12.5, (0, 1), 4.95, 13.4, 18.8, 9.55, face=4.6, foot=12.9)
    gable(m, 10.7, 12.5, (0, 1), 6.55, 13.4, 18.8, 9.55, face=6.3, foot=12.9)
    # Central dormer over the porch and three smaller gables on the garden side.
    gable(m, -1.9, 11.0, (0, 1), 3.1, 17.15, 18.8, 8.05, foot=13.3, trim=COPPER)
    for x, h, r in ((-10.9, 2.2, 18.45), (-.7, 3., 18.8), (10.8, 2.2, 18.45)):
        gable(m, x, -12.64, (0, -1), h, 17.1, r, 7.3, foot=12.9, over=.25)
    gable(m, -21.24, .1, (-1, 0), 3., 17.1, 18.75, 7.3, foot=12.9, over=.25)
    gable(m, 21.19, .1, (1, 0), 3., 17.1, 18.75, 7.3, foot=12.9, over=.25)
    for x, y, z, h in ((-12.8, 12.55, 18.8, 1.9), (10.7, 12.55, 18.8, 1.9), (-1.9, 11.1, 18.8, 1.45),
                       (-21, .1, 18.75, 1.4), (20.95, .1, 18.75, 1.4)):
        finial(m, x, y, z, h)
    # Brick stack, hatch and exhaust hoods from the raised lidar clusters.
    m.box(-16.9, -1.6, 16.6, 1.3, 1.35, 3.7, DEEP)
    m.box(-16.9, -1.6, 20.3, 1.55, 1.6, .3, SAND)
    m.box(.9, -2.35, 19.7, 3.3, 1.75, .32, TRIM)
    for x, y, r, h in ((-6.6, 1, .5, .9), (-8.2, -1.35, .33, .7), (4.5, -1.3, .33, .68)):
        m.column(x, y, 19.7, r*.7, h*.7, TRIM, 8 if m.detail else 5)
        m.column(x, y, 19.7+h*.7, r, h*.3, TRIM, 8 if m.detail else 5)
    m.wire((-3.7, -1, 19.7), (-3.7, -1, 23.5), .045, "e6e7e2")
    m.box(-3.7, -1, 19.7, .3, .3, .25, "b8b6ae")


def porch(m):
    x = -1.85
    n = len(PORCH)
    m.prism(PORCH, -1, 3.4, GRANITE, cap="a88a78")
    m.prism(PORCH, 8.05, 8.35, TRIM, cap="9a7b69", bottom=True)
    m.prism(PORCH, 11.95, 12.35, TRIM, bottom=True)
    # The shallow lean-to that ties the porch top to the main eave.
    m.quad((4.3, 12.4, 12.36), (-8, 12.4, 12.36), (-8, 10.2, 13.45), (4.3, 10.2, 13.45), ROOF)
    for a, b in zip(PORCH[2:], PORCH[3:]):
        shift = lambda p: (p[0]+(x-p[0])*.025, p[1]-.2)
        a, b = shift(a), shift(b)
        railing(m, a, b, 8.35)
        if not (a[0] < 1.4 and b[0] > -5.1):
            railing(m, a, b, 3.4)
    for px, py in ((4.45, 12.15), (1.42, 13.6), (-5.12, 13.6), (-8.15, 12.15)):
        for z, top in ((3.4, 8.05), (8.35, 11.95)):
            m.column(px, py, z, .1, top-z, TRIM, 7 if m.detail else 4, cap=False)
            if m.detail:
                m.column(px, py, z, .19, .5, TRIM, 7)
                m.column(px, py, top-.35, .11, .35, TRIM, 7, .27, cap=False)
    back = m.wall((4.75, 9.75), (-8.45, 9.75))
    c = back.length/2
    for s, on in ((c-4.1, True), (c+4.1, False)):
        if m.detail:
            back.arch(s, 3.4, 2.7, 3.75, DEEP, .03, 10)
            back.arch(s, 3.4, 2.1, 3.4, FRAME, .07, 10)
            back.arch(s, 5.9, 1.8, .9, ROOM, .1, 10)
            for d in (-.46, .46):
                back.panel(s+d, 4.3, .68, 1.45, DARK, .1)
            m.box(*back.xy(s, .5), 7.05, .22, .22, .36, lit("ffd596"))
        else:
            back.panel(s, 3.4, 2.1, 3.1, FRAME, .07)
            back.panel(s, 5.9, 1.6, .75, ROOM, .1)
        sash(m, back, s, 8.6, .95, 2.9, not on)
    if m.detail:
        back.arch(c, 3.5, 1.65, 3.3, SAND, .05, 10)
        back.arch(c, 3.75, 1.3, 2.9, DEEP, .09, 10)
    back.panel(c, 8.4, 2.6, 3.1, FRAME, .05)
    for d in (-.62, .62):
        back.panel(c+d, 8.75, 1., 2.6, DARK, .09)
    for s in (c-4.1, c+4.1):
        m.light(*back.xy(s, .8), 7.1, 4.2, "ffc27a", True)
    # Two flights and a broad landing. The lower side walls open outward.
    flight(m, -4.2, -.2, 22.25, 18.9, .15, 1.8, 9)
    m.box(-2.2, 17.75, -.6, 4., 2.3, 2.4, STEP, bottom=False)
    flight(m, -4.2, -.2, 16.6, 14.1, 1.8, 3.4, 9)
    for s in (-1, 1):
        cheek(m, (-2.2+s*2.2, 14.1), (-2.2+s*2.2, 16.6), 4.3, 2.75)
        cheek(m, (-2.2+s*2.2, 16.6), (-2.2+s*2.2, 18.9), 2.75, 2.65)
        cheek(m, (-2.2+s*2.2, 18.9), (-2.2+s*2.75, 22.4), 2.65, 1.05)
        m.box(-2.2+s*2.8, 22.65, -.6, .72, .72, 2.1, SAND)
        m.dome(-2.2+s*2.8, 22.65, 1.5, .34, .5, SAND, 8 if m.detail else 5, 3 if m.detail else 1)


def facades(m):
    walls = m.walls(WALLS)
    m.prism(WALLS, -1, 13.05, RED, cap=False)
    # Rough local granite below a red sandstone water table.
    for i, w in enumerate(walls):
        if i == 8:
            continue
        w.box(w.length/2, -1, w.length+.2, .2, 4.1, GRANITE, .02, top=SAND)
        for z, h in ((3.1, .22), (7.42, .24), (8.62, .22)):
            w.panel(w.length/2, z, w.length+.08, h, SAND, .06 if z > 4 else .13)
    # Front gables: a grouped trio with single windows east, four arches west.
    east, west = walls[6], walls[10]
    c = 17.45-10.7
    trio = [c-1.75, c-.1, c+1.55]
    bays(m, east, [c-5, *trio, c+4.55], 2, upper_arch=(1, 2, 3))
    if m.detail:
        east.box(trio[1], 8.25, 5.4, .34, .34, SAND, .12)
        for i in range(11):
            east.box(trio[1]-2.4+.48*i, 7.97, .2, .26, .28, SAND, .1)
    bays(m, west, [west.length/2+k*1.98 for k in (-1.5, -.5, .5, 1.5)], 5, upper_arch=True)
    for w, s, k in ((east, c, 1), (west, -8.45+12.8, 2)):
        for d, ww, hh in ((-1.5, .82, 1.85), (0, 1.25, 2.25), (1.5, .82, 1.85)):
            sash(m, w, s+d, 14.15, ww, hh, k == 2 and d == 0, arch=True)
    dormer = m.wall((.9, 11), (-4.7, 11))
    dormer.panel(2.8, 14.05, 5.4, .2, SAND, .05)
    for i in range(3):
        sash(m, dormer, 1.45+i*1.35, 14.3, .92, 2.25, i == 1, arch=True)
    for w, s in ((walls[4], 1.62), (walls[12], 1.5)):
        bays(m, w, [s], 3, w=1.05)
    # The other elevations keep the front's floor heights. Their bay count is estimated.
    south = walls[0]
    where = [17.75+x for x in (-15.9, -12.2, -9.6, -5.9, -3.2, 7.1, 9.5, 12.1, 15.8)]
    bays(m, south, where, 1)
    sash(m, south, 17.75-.7, 8.95, 1.12, 2.8, False)
    for x in (-10.9, -.7, 10.8):
        w = m.wall((x-3, -12.64), (x+3, -12.64))
        for d in ((-.75, .75) if x != -.7 else (-1.35, 0, 1.35)):
            sash(m, w, 3+d, 14.3, .9, 2.1, x == -.7 and d == 0, arch=True)
    for w, seed in ((walls[3], 4), (walls[13], 6)):
        q = w.length
        mid = q/2 if False else (9.55 if seed == 4 else q-9.55)
        far = [mid+k for k in (-7.3, -4.6, 4.6, 7.3)]
        bays(m, w, far, seed, basement=seed == 4)
        for d in (-1.15, 1.15):
            sash(m, w, mid+d, 8.95, 1.1, 2.8, occupied(seed, d > 0, 2))
        if seed == 4:
            for d in (-1.15, 1.15):
                sash(m, w, mid+d, 4.25, 1.1, 2.5, False, lattice=.62)
        x = 21.19 if seed == 4 else -21.24
        a, b = (-3, 3) if seed == 4 else (3, -3)
        g = m.wall((x, .1+a), (x, .1+b))
        for d in (-.8, .8):
            sash(m, g, 3+d, 14.3, 1., 2.1, False, arch=True)
    return walls


def west_stair(m, wall):
    """Paired flights rise along the west wall to a raised door."""
    door = wall.length-9.55
    if m.detail:
        wall.arch(door, 3.4, 2.7, 3.7, SAND, .09, 10)
        wall.arch(door, 3.4, 2.1, 3.35, FRAME, .12, 10)
        for d in (-.46, .46):
            wall.panel(door+d, 4.2, .68, 1.6, DARK, .16)
    else:
        wall.panel(door, 3.4, 2.1, 3.1, FRAME, .12)
    m.box(-21.9, 0, -.8, 2.1, 2.8, 4.15, GRANITE, top=STEP, bottom=False)
    for s in (-1, 1):
        flight(m, -22.95, -20.95, s*4.3, s*1.4, 1.75, 3.35, 9)
        m.box(-21.9, s*5.2, -.8, 2.1, 1.8, 2.6, GRANITE, top=STEP, bottom=False)
        k = 8 if m.detail else 3
        for i in range(k):
            m.box(-22.95-(i+.5)*2.5/k, s*5.2, -.6, 2.5/k, 1.8, .6+1.75*(1-i/k), STEP, bottom=False)
        cheek(m, (-23.1, s*1.4), (-23.1, s*4.3), 4.15, 2.6, .32)
        cheek(m, (-20.95, s*6.2), (-23, s*6.2), 2.45, 2.45, .3)
        cheek(m, (-23, s*6.2), (-25.45, s*6.2), 2.45, .8, .3)
    cheek(m, (-23.1, -1.4), (-23.1, 1.4), 4.15, 4.15, .32)


def rear(m):
    """Separate lift and stair blocks, tied to the old wall by an open covered bridge."""
    m.box(-.6, -18.95, -.4, 5.2, 3.9, 14.95, RED, top=DECK)
    for y in (-17.1, -20.8):
        m.box(-.6, y, 14.55, 5.2, .2, .55, SAND)
    for x in (-3.1, 1.9):
        m.box(x, -18.95, 14.55, .2, 3.5, .55, SAND)
    m.box(8.2, -21.25, -.4, 8.2, 8.5, 13, RED, top=DECK)
    for y in (-17.1, -25.4):
        m.box(8.2, y, 12.6, 8.2, .2, 1., SAND)
    for x in (4.2, 12.2):
        m.box(x, -21.25, 12.6, .2, 8.1, 1., SAND)
    m.box(8.65, -22.55, 12.6, 4.7, 1.7, .9, TRIM)
    if m.detail:
        for x in (6.2, 9.4):
            m.box(x, -19, 12.6, 1.3, 1.1, .6, metal("a9aba6"))
    for z, h in ((3.1, .3), (8, .3), (12.05, .4)):
        m.box(2.8, -18.2, z, 3.2, 12.1, h, TRIM if z > 10 else SAND, top="a88a78")
    hip(m, 2.8, -18.2, 12.45, 3.4, 12.2, .45, ROOF, 12.2)
    for x in (1.3, 4.3):
        for y in (-12.5, -16.8, -24.1):
            m.box(x, y, -.4, .24, .24, 12.45, TRIM, top=False, bottom=False)
        for z in (3.4, 8.3):
            railing(m, (x, -12.5), (x, -16.8), z)
    for z in (3.4, 8.3):
        railing(m, (1.3, -24.15), (4.3, -24.15), z)
    m.box(-.5, -15.25, -.4, 3., 2.9, 2.3, GRANITE, top=STEP, bottom=False)
    # Sparse vertical windows on the later masonry. Their arrangement is estimated.
    for a, b, places in (((4.1, -25.5), (12.3, -25.5), (2, 4.1, 6.2)), ((12.3, -25.5), (12.3, -17), (2.4, 6)),
                         ((-3.2, -20.9), (2, -20.9), (2.2,)), ((-3.2, -17), (-3.2, -20.9), (1.95,))):
        w = m.wall(a, b)
        for z in (3.1, 8.05):
            w.panel(w.length/2, z, w.length, .24, SAND, .04)
        for i, s in enumerate(places):
            for j, z in enumerate((4.25, 9)):
                sash(m, w, s, z, .95, 2.2, occupied(8, i, j))


def service_yard(m):
    for x, y, w, d in ((25.85, -7.2, .32, 10), (23.6, -2.35, 4.2, .32), (22.6, -12.05, 6.5, .32)):
        m.box(x, y, -.4, w, d, 3.1, DEEP, top=SAND, bottom=False)
    m.box(23.35, -8.35, -.2, 1.1, 4.3, 2.95, metal("aeb4ae"))


def build(m):
    walls = facades(m)
    main_roof(m)
    porch(m)
    west_stair(m, walls[13])
    rear(m)
    service_yard(m)
