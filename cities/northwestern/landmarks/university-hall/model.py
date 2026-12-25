"""University Hall, Northwestern University. Two gabled limestone wings, a
mansard between them, the slate clock tower and the octagonal stone turret.

X runs along the wings and Y along the middle block, in the building's own
axes. Heights start at 184.0 m in the survey, the ground beside the walls.
"""
from math import cos, pi, sin, tau
from art import ashlar, circle, edges, glass, metal, rectangle, shingle, warm, washed
from architecture import steps

PLACE = dict(name="University Hall", at=[-87.67595432898845, 42.05187979819308],
             angle=-10.5, group="civic", order=1, view=[0, -3, 20, 19.5, 60, 20],
             detail=70, replace=[], anchor=[-8.05, -9.4, 46])

STONE = ashlar("dccfae")
TRIM = "e9dfc4"
SHADOW = "c3b594"
SLATE = shingle("757b80")
DECK = "8b929a"
COPPER = metal("6f9f8e")
TIMBER = "a3a9a8"
SASH = "8f9c93"
LOUVRE = "4d6a62"
DARK = glass("40505c")
ROOM = warm("5d5349")
OAK = "9c6233"

EAVE = 15.75
FLOORS = ((3.3, 3.3), (7.75, 2.95), (11.85, 2.45))
TOWER = (-8.05, -9.4)
TURRET = (12.45, -13.95)


def occupied(*key):
    """The same few rooms are lit at every distance."""
    n = 17
    for k in key:
        n = (n*31+int(k*10)+7) % 1009
    return n % 6 == 0


def lancet(width, height, n=4):
    """Outline of a pointed opening from its sill, as (offset, height)."""
    r, rise = width/2, min(width*.85, height*.5)
    arc = [(r*(1-(i/n)**1.7), height-rise*(1-i/n)) for i in range(n+1)]
    return [(-r, 0), (r, 0)]+arc+[(-a, b) for a, b in arc[-2::-1]]


def sheet(w, s, z, outline, tint, out):
    points = [w.pt(s+a, z+b, out) for a, b in outline]
    for a, b in zip(points[1:], points[2:]):
        w.model.tri(points[0], a, b, tint)


def slab(w, outline, tint, back, front, edge=None):
    """A convex outline in the wall plane, given depth."""
    sheet(w, 0, 0, outline, tint, front)
    for (a, b), (c, d) in edges(outline):
        w.model.quad(w.pt(a, b, front), w.pt(a, b, back), w.pt(c, d, back), w.pt(c, d, front), edge or tint)
    if w.model.detail:
        points = [w.pt(a, b, back) for a, b in outline]
        for a, b in zip(points[1:], points[2:]):
            w.model.tri(points[0], b, a, tint)


def rake(w, s, half, z, peak, tint, back, front, thick=.34):
    """The sloping coping stones on both sides of a gable."""
    for k in (-1, 1):
        ring = [(s+k*half, z), (s, peak), (s, peak+thick), (s+k*(half+.12), z+thick*.6)]
        slab(w, ring if k < 0 else ring[::-1], tint, back, front)


def pane(w, s, z, width, h, lit=False, pointed=False, lights=2, trim=TRIM, out=.03):
    """A framed window. From afar only the opening is kept."""
    fill = ROOM if lit else DARK
    if not w.model.detail:
        w.panel(s, z, width, h, fill, out+.04)
        return
    if pointed:
        sheet(w, s, z-.14, lancet(width+.44, h+.42), trim, out)
        sheet(w, s, z, lancet(width, h), fill, out+.05)
    else:
        w.panel(s, z-.05, width+.42, h+.3, trim, out)
        # Lintel stones reach past the opening, a repeated detail of the front.
        w.panel(s, z+h-.28, width+.92, .55, trim, out+.012)
        w.panel(s, z, width, h, fill, out+.05)
        w.panel(s, z+h*.52, width, .09, SASH, out+.075)
    w.box(s, z-.24, width+.62, .3, .2, trim, out+.02)
    for i in range(1, lights):
        w.panel(s+width*(i/lights-.5), z, .09, h*(.93 if pointed else 1), SASH, out+.08)


def louvre(w, s, z, width, h, trim, out=.03, tint=LOUVRE):
    if not w.model.detail:
        w.panel(s, z, width, h, tint, out+.03)
        return
    sheet(w, s, z-.08, lancet(width+.3, h+.28), trim, out)
    sheet(w, s, z, lancet(width, h), tint, out+.04)
    for i in range(1, 5):
        w.panel(s, z+h*.155*i, width*.9, .06, "7d968c", out+.065)


def gabled(m, x0, x1, y, half, z, ridge, wall, roof, across=True):
    """Roof prism with both end walls. Its ridge follows X, or Y if not across."""
    def p(a, b, h):
        return (a, y+b, h) if across else (y-b, a, h)
    m.quad(p(x0, -half, z), p(x1, -half, z), p(x1, 0, ridge), p(x0, 0, ridge), roof)
    m.quad(p(x1, half, z), p(x0, half, z), p(x0, 0, ridge), p(x1, 0, ridge), roof)
    if wall:
        m.tri(p(x1, -half, z), p(x1, half, z), p(x1, 0, ridge), wall)
        m.tri(p(x0, half, z), p(x0, -half, z), p(x0, 0, ridge), wall)


def body(m, x0, x1, y0, y1, top=EAVE, z=2.4):
    """Walls on their projecting plinth."""
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    m.box(x, y, -.5, w+.3, d+.3, z+.5, STONE, top=TRIM, bottom=False)
    m.box(x, y, z, w, d, top-z, STONE, top=False, bottom=False)


def column_of_windows(w, s, width=1.25, floors=(0, 1, 2), basement=True, lights=2, key=0):
    for i in floors:
        z, h = FLOORS[i]
        pane(w, s, z, width, h, occupied(key, i, s), lights=lights)
    if basement and w.model.detail:
        w.panel(s, .55, width+.25, 1.15, TRIM, .18)
        w.panel(s, .65, width, .95, DARK, .21)


def gable_front(w, s, half, base, peak, key, thick=.55, attic=True, main=2.3):
    """A stone gable with its stack of wide windows and paired attic lancets."""
    slab(w, [(s-half, base), (s+half, base), (s, peak)], STONE, -thick, .02)
    rake(w, s, half, base, peak, TRIM, -thick-.06, .12)
    column_of_windows(w, s, main, key=key, lights=3)
    w.box(s, peak-.1, .85, .85, .55, TRIM, -.22)
    if not attic:
        return
    for k in (-1, 1):
        pane(w, s+k*.95, EAVE+.45, .95, 2.4, occupied(key, 9, k), True)
    if w.model.detail:
        for k in (-1, 1):
            path = [w.pt(s+k*x, z, .1) for x, z in ((2.15, EAVE+1.35), (2.15, EAVE+2.5), (1.3, EAVE+3.35), (0, EAVE+3.95))]
            m = w.model
            m.rail(path, .09, TRIM, 4)
        sheet(w, s, peak-4.05, lancet(.72, 1.0), TRIM, .05)
        sheet(w, s, peak-3.93, lancet(.44, .7), DARK, .09)


def dormer(m, wall, s, depth, peak=21.35, key=0):
    """Steep stone gablet with a slate roof running back into the slope."""
    half, z, shoulder = .86, EAVE+.1, 18.45
    slab(wall, [(s-half, z), (s+half, z), (s+half, shoulder), (s, peak), (s-half, shoulder)],
         TRIM, -.38, .04)
    a, b = -.3, -depth
    for k in (-1, 1):
        low, high = [(s+k*(half+.17), shoulder-.38, d) for d in (a, b)], [(s, peak-.08, d) for d in (a, b)]
        q = [wall.pt(*low[0]), wall.pt(*low[1]), wall.pt(*high[1]), wall.pt(*high[0])]
        m.quad(*(q if k > 0 else q[::-1]), SLATE)
        # Slate cheek below the eave.
        q = [wall.pt(s+k*half*.93, z, a), wall.pt(s+k*half*.93, z, b),
             wall.pt(s+k*half*.93, shoulder, b), wall.pt(s+k*half*.93, shoulder, a)]
        m.quad(*(q if k > 0 else q[::-1]), "59626c")
    pane(wall, s, z+.55, .85, 2.25, occupied(key, 5, s), True, trim="d2c7ab", out=.05)
    if m.detail:
        m.beam(wall.pt(s, peak-.06, a), wall.pt(s, peak-.06, b), .07, COPPER, 4)


def cornice(m, wall, a, b):
    s = (a+b)/2
    wall.box(s, EAVE-.33, b-a, .5, .33, TRIM, .12)
    wall.box(s, EAVE, b-a, .26, .2, "4e5b5b", .36)


def pinnacle(m, x, y):
    """Corbelled corner turret with a stone spirelet and ball."""
    m.prism(rectangle(x, y, 1.0, 1.0), 14.6, 15.7, TRIM, cap=False, roof=rectangle(x, y, 1.5, 1.5))
    m.box(x, y, 15.7, 1.5, 1.5, 2.55, STONE, top=False, bottom=False)
    m.box(x, y, 18.2, 1.9, 1.9, .42, TRIM)
    m.prism(rectangle(x, y, 1.15, 1.15), 18.62, 21.55, TRIM, roof=rectangle(x, y, .36, .36))
    if m.detail:
        m.lathe(x, y, [(.2, 21.5), (.22, 21.75), (.46, 22.0), (.5, 22.2), (.3, 22.45), (0, 22.68)], SHADOW, 8)
    else:
        m.box(x, y, 21.55, .8, .8, 1.0, SHADOW, bottom=False)


def stack(m, x, y, w, d, z, top):
    """Broad ridge chimney with an oversailing cap."""
    m.box(x, y, z, w, d, top-.62-z, STONE, top=False, bottom=False)
    if m.detail:
        m.box(x, y, 25.15, w+.24, d+.24, .24, TRIM)
        for i in (-1, 0, 1):
            m.box(x+i*w*.29, y, top, .72, .72, .02, "4a4743", bottom=False)
    m.box(x, y, top-.62, w+.5, d+.44, .62, TRIM)


def tower(m):
    """Slate clock stage, timber lantern, slender spire and copper finial."""
    x, y = TOWER
    low, high, base, top = 4.05, 1.62, 17.4, 32.35
    ring = lambda h: rectangle(x, y, 2*h, 2*h)
    m.prism(ring(low), base, top, SLATE, cap=False, roof=ring(high))
    lean = (low-high)/(top-base)
    at = lambda z: low-(z-base)*lean

    def gablet(k, s, z, width, h, peak):
        """A louvred dormer standing upright on one sloping face."""
        front = at(z)+.12
        r = rectangle(x, y, 2*front, 2*front)
        w = m.wall(r[k], r[(k+1) % 4])
        s += w.length/2
        back = -(front-at(peak))-.15
        half, sh = width/2, z+h*.72
        slab(w, [(s-half, z), (s+half, z), (s+half, sh), (s, peak), (s-half, sh)], TIMBER, -.15, 0)
        for t in (-1, 1):
            q = [w.pt(s+t*(half+.14), sh-.25, .1), w.pt(s+t*(half+.14), sh-.25, back),
                 w.pt(s, peak+.08, back), w.pt(s, peak+.08, .1)]
            m.quad(*(q if t > 0 else q[::-1]), SLATE)
            q = [w.pt(s+t*half*.96, z, -.1), w.pt(s+t*half*.96, z, back),
                 w.pt(s+t*half*.96, sh, back), w.pt(s+t*half*.96, sh, -.1)]
            m.quad(*(q if t > 0 else q[::-1]), "59626c")
        louvre(w, s, z+.2, width*.55, h*.78, "bcc0ba", .02, "3c474a")

    for k in range(4):
        for t in (-1, 1):
            gablet(k, t*1.22, 25.1, 1.05, 2.0, 27.85)
        if k in (0, 3):
            # The two clock faces stand upright under curved copper hoods.
            z, r = 29.75, 1.1
            front = at(z-r)+.05
            w = m.wall(*[rectangle(x, y, 2*front, 2*front)[j % 4] for j in (k, k+1)])
            s = w.length/2
            n = 16 if m.detail else 8
            disc = [(s+(r+.2)*cos(tau*j/n), z+(r+.2)*sin(tau*j/n)) for j in range(n)]
            slab(w, disc, COPPER, -.95, .04)
            if m.detail:
                w.clock(s, z, r, .09, washed("f4efdc"), "2f3a40", 10, 9)
            else:
                sheet(w, 0, 0, [(s+r*cos(tau*j/8), z+r*sin(tau*j/8)) for j in range(8)], washed("f4efdc"), .09)
        else:
            gablet(k, 0, 28.75, 1.1, 2.1, 31.65)
    for (a, b), (c, d) in zip(ring(low), ring(high)):
        m.beam((a, b, base), (c, d, top), .13, COPPER, 4)
    m.box(x, y, 32.3, 3.75, 3.75, .32, COPPER)
    m.prism(ring(1.6), 32.62, 33.45, TIMBER, roof=ring(1.08))
    m.box(x, y, 33.45, 1.9, 1.9, 3.1, TIMBER, top=False, bottom=False)
    lantern = ring(.98)
    for w in m.walls(lantern):
        s = w.length/2
        for t in (-1, 1):
            louvre(w, s+t*.36, 33.85, .46, 2.25, "c5c8c0", .02, "39454a")
        slab(w, [(s-1.15, 36.15), (s+1.15, 36.15), (s, 38.6)], TIMBER, -.55, .12)
        for t in (-1, 1):
            q = [w.pt(s+t*1.24, 36.02, .22), w.pt(s+t*1.24, 36.02, -.9), w.pt(s, 38.7, -.9), w.pt(s, 38.7, .22)]
            m.quad(*(q if t > 0 else q[::-1]), SLATE)
    if m.detail:
        for a, b in lantern:
            m.box(a, b, 33.3, .3, .3, 2.9, "b7bbb4")
    m.prism(ring(1.12), 36.2, 43.0, SLATE, cap=COPPER, roof=ring(.13))
    for (a, b), (c, d) in zip(ring(1.12), ring(.13)):
        m.beam((a, b, 36.2), (c, d, 43.0), .06, COPPER, 3 if m.detail else 2+1)
    finial(m, x, y, 42.9, 45.15, .5)


def finial(m, x, y, z, top, r):
    h = top-z
    m.lathe(x, y, [(r*.36, z), (r*.72, z+.14*h), (r*.28, z+.27*h), (r*.3, z+.5*h), (r, z+.66*h),
                   (r*.92, z+.8*h), (r*.4, z+.9*h), (0, top)], COPPER, 8 if m.detail else 5)


def turret(m):
    """Octagonal stone turret with a louvred belfry and slate needle."""
    x, y = TURRET
    phase = pi/8
    oct_ = lambda r: circle(x, y, r, 8, phase)
    m.prism(oct_(2.1), -.5, 3.2, STONE, cap=False)
    m.prism(oct_(2.1), 3.2, 3.9, TRIM, cap=False, roof=oct_(1.75))
    m.prism(oct_(1.75), 3.9, 19.2, STONE, cap=False)
    m.prism(oct_(1.75), 19.2, 19.85, TRIM, cap=False, roof=oct_(2.05))
    m.prism(oct_(2.05), 19.85, 21.3, STONE, cap=False)
    m.prism(oct_(2.12), 21.3, 21.6, TRIM, bottom=True)
    m.prism(oct_(2.0), 21.6, 23.1, TRIM, cap=False, roof=oct_(1.5))
    m.prism(oct_(1.48), 23.1, 27.0, STONE, cap=TRIM)
    if m.detail:
        for z, r in ((22.1, 1.92), (22.6, 1.75)):
            m.prism(oct_(r), z, z+.12, SHADOW)
        for i, w in enumerate(m.walls(oct_(1.75))):
            sheet(w, w.length/2, 17.1, lancet(.62, 1.9), SHADOW, .04)
            sheet(w, w.length/2, 17.25, lancet(.34, 1.55), DARK if i % 2 else STONE, .07)
    for i, w in enumerate(m.walls(oct_(1.48))):
        s = w.length/2
        if i % 2:
            # Openings and gablets on the four cardinal faces.
            louvre(w, s, 23.55, .74, 3.0, TRIM)
            slab(w, [(s-.72, 26.7), (s+.72, 26.7), (s, 28.95)], STONE, -.75, .16, TRIM)
            if m.detail:
                rake(w, s, .74, 26.7, 28.95, TRIM, -.3, .24, .16)
        else:
            w.box(s, 23.1, .52, .5, 3.7, STONE, .06)
            c = w.xy(s, .06)
            m.prism(rectangle(*c, .6, .6, w.angle), 26.8, 27.75, TRIM, roof=rectangle(*c, .16, .16, w.angle))
    m.prism(oct_(1.22), 26.9, 33.5, SLATE, cap=COPPER, roof=oct_(.13))
    if m.detail:
        for (a, b), (c, d) in zip(oct_(1.22), oct_(.13)):
            m.beam((a, b, 26.9), (c, d, 33.5), .045, COPPER, 3)
    finial(m, x, y, 33.35, 34.6, .42)


def portal(m, w, s):
    """Projecting gabled entrance, recessed oak doors and the south stair."""
    m = w.model
    sill = 2.35
    w.box(s, -.5, 4.5, 1.2, sill+.5, STONE, .6, TRIM)
    for k in (-1, 1):
        w.box(s+k*1.66, sill, .92, 1.1, 2.7, TRIM, .55)
    arch = [(1.2*cos(pi*i/10), 5.05+1.35*sin(pi*i/10)) for i in range(11)]
    # Stone above the open archway, in vertical slices up to the gable.
    outer = lambda t: 5.05+.35+(1-abs(t)/2.12)*3.4
    points = [(2.12, 5.05)]+arch+[(-2.12, 5.05)]
    for (a, b), (c, d) in zip(points, points[1:]):
        for out, flip in ((1.1, 1),):
            m.quad(w.pt(s+c, d, out), w.pt(s+a, b, out), w.pt(s+a, outer(a), out), w.pt(s+c, outer(c), out), STONE)
        m.quad(w.pt(s+a, b, 1.1), w.pt(s+c, d, 1.1), w.pt(s+c, d, 0), w.pt(s+a, b, 0), TRIM)
    for k in (-1, 1):
        q = [w.pt(s+k*2.26, 5.2, 1.22), w.pt(s+k*2.26, 5.2, 0), w.pt(s, 9.0, 0), w.pt(s, 9.0, 1.22)]
        m.quad(*(q if k > 0 else q[::-1]), TRIM)
        a, b = w.pt(s+k*2.12, 5.05, 1.1), w.pt(s+k*2.12, 5.05, 0)
        c, d = w.pt(s+k*2.12, 5.4, 0), w.pt(s+k*2.12, 5.4, 1.1)
        m.quad(*((a, b, c, d) if k > 0 else (b, a, d, c)), STONE)
    rake(w, s, 2.2, 5.15, 8.75, TRIM, .95, 1.24, .28)
    w.box(s, 8.95, .42, .42, .7, TRIM, 1.02)
    w.panel(s, sill, 2.4, 2.75, OAK, .06)
    sheet(w, s, 5.05, [(0, 0)]+[(a, b-5.05) for a, b in arch], warm("c99a5a"), .06)
    if m.detail:
        w.panel(s, sill, .07, 2.7, "5f3a20", .1)
        w.box(s, 5.02, 2.4, .12, .14, "6f4a2b", .1)
        for k in (-1, 1):
            w.panel(s+k*.6, sill+1.05, .62, 1.4, ROOM, .1)
        sheet(w, s, 6.75, lancet(.8, 1.0), TRIM, 1.13)
        sheet(w, s, 6.85, lancet(.52, .72), SHADOW, 1.16)
        m.light(*w.xy(s, 1.0), 4.9, 6, "ffbf84")
    steps(w, s, sill, 3.1, 3.1, sill-.1, "b89a80", count=10, out=1.2, base=-.5, rails=.42)


def west_door(m, w, s):
    """Smaller pointed entrance on the raised west landing."""
    sill = 2.35
    w.box(s, -.5, 4.3, 1.5, sill+.5, STONE, .75, TRIM)
    slab(w, [(s-1.65, sill), (s+1.65, sill), (s+1.65, 5.5), (s, 7.3), (s-1.65, 5.5)], TRIM, 0, .4)
    sheet(w, s, sill, lancet(2.0, 4.0), OAK, .45)
    sheet(w, s, sill+2.6, [(-.9, 0), (.9, 0), (.55, .8), (0, 1.25), (-.55, .8)], warm("c99a5a"), .49)
    if m.detail:
        w.panel(s, sill, .07, 2.55, "5f3a20", .5)
        m.light(*w.xy(s, 1.1), 4.7, 5, "ffbf84")
    steps(w, s, sill, 3.2, 2.5, sill-.2, "b9ae9b", count=9, out=1.5, base=-.5, rails=.42)


def build(m):
    # South wing, its larger west pavilion, the middle block and the north wing.
    body(m, -4.2, 12.4, -13.7, -5.4)
    body(m, -12.3, -3.9, -13.95, -5.0, 17.4)
    body(m, -9.1, 9.75, -5.4, 7.9)
    body(m, -9.9, 11.35, 7.75, 16.45)

    south = m.wall((-3.9, -13.7), (12.4, -13.7))
    north = m.wall((11.35, 16.45), (-9.9, 16.45))
    west = m.wall((-9.1, 7.75), (-9.1, -5.0))
    east = m.wall((9.75, -5.4), (9.75, 7.75))

    # Main roofs: two parallel ridges and the broad low deck that joins them.
    gabled(m, -5.5, 12.0, -9.6, 4.2, EAVE, 24.35, None, SLATE)
    gabled(m, -9.5, 10.95, 12.1, 4.4, EAVE, 24.35, None, SLATE)
    profile = [(9.8, EAVE), (6.95, 22.0), (.4, 24.32), (-6.45, 22.05), (-9.15, EAVE)]
    for i, ((a, b), (c, d)) in enumerate(zip(profile, profile[1:])):
        m.quad((a, -9.6, b), (a, 12.1, b), (c, 12.1, d), (c, -9.6, d), DECK if i in (1, 2) else SLATE)
    if m.detail:
        for a, b in ((6.95, 22.0), (-6.45, 22.05)):
            m.beam((a, -6.2, b), (a, 8.6, b), .08, COPPER, 4)
        for y, a, b in ((-9.6, -4, 11.9), (12.1, -9.4, 10.9)):
            m.beam((a, y, 24.36), (b, y, 24.36), .09, COPPER, 4)

    # West pavilion: three small gables around the foot of the tower.
    x, y = TOWER
    for a, b, half, key in (((-12.3, -13.95), (-3.9, -13.95), 3.75, 1),
                            ((-12.3, -5.0), (-12.3, -13.95), 3.85, 2)):
        w = m.wall(a, b)
        s = x-a[0] if key == 1 else a[1]-y
        gable_front(w, s, half, 17.4, 25.4, key)
        # Stone oriel at the second floor of each street face.
        z, h = FLOORS[1]
        w.box(s, z-.35, 3.1, .85, h+.95, TRIM, .4)
        front = m.wall(w.xy(s-1.55, .825), w.xy(s+1.55, .825))
        pane(front, 1.55, z, 2.3, h, True if key == 2 else False, lights=3)
        w.box(s, z-.75, 2.2, .5, .4, SHADOW, .25)
    w = m.wall((-3.9, -5.0), (-12.3, -5.0))
    slab(w, [(-3.9-x-3.6, 17.4), (-3.9-x+3.6, 17.4), (-3.9-x, 25.3)], STONE, -.55, .02)
    rake(w, -3.9-x, 3.6, 17.4, 25.3, TRIM, -.6, .1)
    m.cap(rectangle(-8.1, -9.475, 8.4, 8.95), 17.4, DECK)
    gabled(m, -13.5, -5.4, x, 3.55, 17.4, 24.9, None, SLATE, False)
    gabled(m, -11.9, -6, y, 3.6, 17.4, 24.9, None, SLATE)
    for a, b in ((-12.35, -4.75), (-12.45, -13.6), (-4.0, -13.85)):
        pinnacle(m, a, b)

    # The three plain gable ends.
    gable_front(m.wall((12.4, -13.7), (12.4, -5.4)), 4.1, 4.2, EAVE, 25.2, 3)
    gable_front(m.wall((11.35, 7.75), (11.35, 16.45)), 4.35, 4.4, EAVE, 25.2, 4)
    gable_front(m.wall((-9.9, 16.45), (-9.9, 7.75)), 4.35, 4.4, EAVE, 25.2, 5)

    # Bay rhythm. Each dormer sits above its own column of windows.
    for wall, at, key, depth in ((south, (-.6, 3.55, 8.35), 6, 2.7), (north, (6.9, 3.0, -1.1, -7.2), 7, 2.8)):
        for u in at:
            s = u-wall.a[0] if key == 6 else wall.a[0]-u
            dormer(m, wall, s, depth, key=key)
            if u == -1.1:
                s -= .5  # Clear of the broad foot of the external chimney.
            column_of_windows(wall, s, 1.3, (2,) if key == 6 and u < 0 else (0, 1, 2),
                              not (key == 6 and u < 0), key=key)
    for wall, at, key in ((west, (5.85, -3.05), 8), (east, (-3.1, 5.4), 9)):
        for v in at:
            s = abs(v-wall.a[1])
            dormer(m, wall, s, 2.75, key=key)
            column_of_windows(wall, s, 1.3, key=key)
    cornice(m, south, .8, 14.5)
    cornice(m, north, 0, 13.3)
    cornice(m, north, 17.2, north.length)
    cornice(m, west, 0, west.length)
    cornice(m, east, 0, east.length)

    # Shallow frontispieces rise through the eaves on both long sides.
    for wall, v, key, out, peak in ((west, 1.75, 10, .65, 22.35), (east, 1.25, 11, .22, 22.1)):
        s = abs(v-wall.a[1])
        wall.box(s, -.5, 5.2, out+.2, EAVE+.5, STONE, (out-.2)/2)
        face = m.wall(wall.xy(s-2.6, out), wall.xy(s+2.6, out))
        slab(face, [(0, EAVE), (5.2, EAVE), (2.6, peak)], STONE, -.5, .02)
        rake(face, 2.6, 2.6, EAVE, peak, TRIM, -.55, .12)
        for k in (-1, 1):
            q = [face.pt(2.6+k*2.55, EAVE, -.4), face.pt(2.6+k*2.55, EAVE, -3.3),
                 face.pt(2.6, peak-.1, -3.3), face.pt(2.6, peak-.1, -.4)]
            m.quad(*(q if k > 0 else q[::-1]), SLATE)
        for i, (z, h) in enumerate(FLOORS):
            if i or key == 11:
                pane(face, 2.6, z, 2.3, h, occupied(key, i), lights=3)
        for k in (-1, 1):
            pane(face, 2.6+k*.62, EAVE+.5, .78, 2.2, False, True)
        face.box(2.6, peak-.05, .6, .6, .5, TRIM, -.2)
        if key == 10:
            west_door(m, face, 2.6)

    # Two ridge chimneys and the external stack on the north wall.
    stack(m, .2, -5.15, 4.0, 1.65, 22.6, 28.55)
    stack(m, .5, 7.8, 4.0, 1.65, 22.6, 28.6)
    x, y = -3.8, 16.95
    foot = [rectangle(x, y, w, 1.5) for w in (4.0, 3.5, 3.1, 2.25)]
    m.prism(foot[0], -.5, 5.6, STONE, cap=False)
    m.prism(foot[0], 5.6, 6.5, TRIM, cap=False, roof=foot[1])
    m.prism(foot[1], 6.5, 17.0, STONE, cap=False, roof=foot[2])
    m.prism(foot[2], 17.0, 19.9, TRIM, cap=False, roof=foot[3])
    m.box(x, y, 19.9, 2.25, 1.6, 7.85, STONE, top=False, bottom=False)
    m.box(x, y, 27.7, 2.65, 2.0, .62, TRIM)

    portal(m, south, 2.95)
    turret(m)
    tower(m)
