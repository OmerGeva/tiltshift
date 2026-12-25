"""Former Pension Building: three brick storeys around a towering cross-gabled hall."""
from math import sin, cos, pi, radians
from art import rectangle, circle, glass, warm, brick, washed, ashlar, standing_seam

PLACE = dict(
    name='National Building Museum',
    at=[-77.0175417, 38.89778319],
    angle=0,
    group='museum',
    order=31,
    detail=62,
    replace=[[-1.04, -2.3, 4, 4]],
    view=[-1.1, -2.4, 18, 18.05, 57, -24],
)

# Published sizes and survey heights set the envelope. Bays and equal storeys set the rest.
X, Y = -1.1, -2.35          # centre of the surveyed roof outline
WALL = 121.9, 61.0          # 400 x 200 ft walls
EAVE = 124.06, 63.1         # surveyed roof line
HALL = 98.2, 37.2           # 316 x 116 ft court plus its walls
RIM, SHOULDER = 22.7, 26.4  # low slate ring, outside and inside
WING, NAVE = 29.4, 38.6     # clerestory eaves

terra = brick("b4543d")
rose = "c9694c"
shade = "9c4634"
buff = washed("dcb88c")
sashes = "eee3d0"
slate = standing_seam("5d626b")
copper = standing_seam("84a8a0")
verdigris = "6b9690"
dark = [glass("3d4a50"), glass("465257"), glass("36444c")]
occupied = warm("59554c")
hall = warm("56625f")


def slab(m, w, d, z, h, out, paint, x=X, y=Y):
    """A continuous moulding. Corners belong to a single solid."""
    m.box(x, y, z, w+2*out, d+2*out, h, paint)


def block(w, s, z, width, depth, h, paint, out=0):
    """A projecting piece without its hidden back or underside."""
    a, b = s-width/2, s+width/2
    p, q = w.pt, w.model.quad
    e, t = out+depth, z+h
    q(p(a, z, e), p(b, z, e), p(b, t, e), p(a, t, e), paint)
    q(p(a, t, e), p(b, t, e), p(b, t, out), p(a, t, out), paint)
    q(p(b, z, e), p(b, z, out), p(b, t, out), p(b, t, e), paint)
    q(p(a, z, out), p(a, z, e), p(a, t, e), p(a, t, out), paint)


def hood(w, s, z, width, rise, curved):
    """Triangular or segmental window head, as a shallow solid."""
    m = w.model
    if not m.detail:
        m.tri(w.pt(s-width/2, z, .3), w.pt(s+width/2, z, .3), w.pt(s, z+rise, .3), rose)
        return
    if curved:
        steps = 6
        line = [(width*(i/steps-.5), rise*sin(pi*(.17+.66*i/steps))) for i in range(steps+1)]
        low = line[0][1]
        line = [(u, (v-low)/(rise-low)*rise) for u, v in line]
    else:
        line = [(-width/2, 0), (0, rise), (width/2, 0)]
    e = .46
    for (a, u), (b, v) in zip(line, line[1:]):
        m.tri(w.pt(s, z, e), w.pt(s+b, z+v, e), w.pt(s+a, z+u, e), rose)
        m.quad(w.pt(s+a, z+u, e), w.pt(s+b, z+v, e), w.pt(s+b, z+v), w.pt(s+a, z+u), rose)
    if not curved:
        m.tri(w.pt(s-width*.3, z+.16, e+.05), w.pt(s+width*.3, z+.16, e+.05),
              w.pt(s, z+rise*.72, e+.05), shade)


def opening(w, s, z, floor, k, side):
    m = w.model
    lit = (k*k*3+k*(5+floor*2)+floor*7+side*4) % 11 in (0, 4)
    pane = occupied if lit else dark[(k+floor+side) % 3]
    width, height = 1.5, 2.85
    w.panel(s, z, width+.3, height+.15, sashes, .06)
    w.panel(s, z+.13, width, height-.13, pane, .12)
    if m.detail:
        w.panel(s, z+height*.5, width, .11, sashes, .18)
        w.panel(s, z+.13, .08, height-.13, sashes, .17)
        for q in (-1.08, 1.08):
            block(w, s+q, z-.12, .3, .2, height+.55, rose)
        block(w, s, z-.36, 2.75, .32, .24, rose)
    head = z+height+.43
    if floor:
        if m.detail:
            block(w, s, head, 2.95, .36, .26, rose)
        hood(w, s, head+.26, 3.1, .86, floor == 1 and k % 2 == 1)
    else:
        block(w, s, head, 2.95, .48, .36, rose)


def gate(m, w):
    """A shallow brick gate carrying the terracotta band forward."""
    mid = w.length/2
    width, depth, r, spring = 6.5, 1.05, 1.6, 3.1
    out = depth
    # Brick face with a true opening, in one plane.
    n = 10 if m.detail else 5
    for s in (-1, 1):
        w.panel(mid+s*(r+width/2)/2, -3, width/2-r, 3+spring, terra, out)
        arc = [(r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
    top = 5.6
    outer = [(width/2, spring), (width/2, top), (-width/2, top), (-width/2, spring)]
    half = n//2
    for i in range(n):
        corner = outer[1] if i < half else outer[2]
        m.tri(w.pt(mid+arc[i][0], arc[i][1], out), w.pt(mid+corner[0], corner[1], out),
              w.pt(mid+arc[i+1][0], arc[i+1][1], out), terra)
    m.tri(w.pt(mid+r, spring, out), w.pt(mid+width/2, spring, out), w.pt(mid+width/2, top, out), terra)
    m.tri(w.pt(mid+arc[half][0], arc[half][1], out), w.pt(mid+width/2, top, out), w.pt(mid-width/2, top, out), terra)
    m.tri(w.pt(mid-r, spring, out), w.pt(mid-width/2, top, out), w.pt(mid-width/2, spring, out), terra)
    for s in (-1, 1):
        a, b = w.pt(mid+s*width/2, -3, out), w.pt(mid+s*width/2, -3)
        c, d = (*b[:2], top), (*a[:2], top)
        m.quad(*((a, b, c, d) if s > 0 else (b, a, d, c)), terra)
    w.arch(mid, .3, 2*r, spring+r-.3, warm("4b4640"), .2, n)
    w.panel(mid, -3, 2*r, 3.3, "a58d78", .2)
    # Reveals join the opening to the doors.
    m.quad(w.pt(mid-r, 0, out), w.pt(mid-r, 0, .2), w.pt(mid-r, spring, .2), w.pt(mid-r, spring, out), shade)
    m.quad(w.pt(mid+r, 0, .2), w.pt(mid+r, 0, out), w.pt(mid+r, spring, out), w.pt(mid+r, spring, .2), shade)
    for (a, u), (b, v) in zip(arc, arc[1:]):
        m.quad(w.pt(mid+a, u, out), w.pt(mid+b, v, out), w.pt(mid+b, v, .2), w.pt(mid+a, u, .2), shade)
    block(w, mid, top, width+.3, out+.12, .5, rose)
    block(w, mid, 6.1, width, out+.02, .92, buff)
    block(w, mid, 7.02, width+.6, out+.42, .42, rose)
    block(w, mid, -.6, 4.4, .75, .75, "c3b39d", out)
    block(w, mid, -.6, 5.2, 1.5, .52, "cdbda6", out)
    if m.detail:
        for s in (-2.5, 2.5):
            block(w, mid+s, .2, .62, .26, 5.4, rose, out)
        w.panel(mid, .35, .14, 4.2, sashes, .27)
        w.panel(mid, 3.05, 2*r, .16, sashes, .28)
    m.light(*w.xy(mid, 2.2), 3.4, 7, "ffca78")


def roof(m, x, y, half, span, z, rise, turn, paint, over=.7, thick=.42):
    """Gabled slab. half follows the ridge and span crosses it."""
    def p(u, v, h):
        return (x-v, y+u, h) if turn else (x+u, y+v, h)
    drop = rise*over/span
    e, s = half+over, span+over
    lo, hi = z-drop, z+rise
    for k in (-1, 1):
        def q(a, b, c, d, tint):
            m.quad(*((a, b, c, d) if k < 0 else (d, c, b, a)), tint)
        q(p(-e, k*s, lo+thick), p(e, k*s, lo+thick), p(e, 0, hi+thick), p(-e, 0, hi+thick), paint)
        q(p(-e, k*s, lo), p(e, k*s, lo), p(e, k*s, lo+thick), p(-e, k*s, lo+thick), verdigris)
        q(p(e, k*s, lo), p(e, 0, hi), p(e, 0, hi+thick), p(e, k*s, lo+thick), shade)
        q(p(-e, 0, hi), p(-e, k*s, lo), p(-e, k*s, lo+thick), p(-e, 0, hi+thick), shade)
        if m.detail:
            q(p(-e, 0, hi), p(e, 0, hi), p(e, k*s, lo), p(-e, k*s, lo), shade)


def pane(w, s, z, width, h, paint, bars=0):
    """Arched clerestory light with a brick surround."""
    m = w.model
    n = 8 if m.detail else 4
    if m.detail:
        w.arch(s, z-.1, width+.5, h+.35, rose, .06, n)
    w.arch(s, z, width, h, paint, .12, n)
    if m.detail and bars:
        for i in range(1, bars+1):
            w.panel(s+width*(i/(bars+1)-.5), z, .1, h-width*.3, sashes, .18)
        for i in range(1, 4):
            w.panel(s, z+(h-width/2)*i/3, width, .1, sashes, .19)


def gable(m, w, z, rise, step):
    """End wall with eleven arches climbing beneath the rake."""
    mid = w.length/2
    m.tri(w.pt(0, z), w.pt(w.length, z), w.pt(mid, z+rise), terra)
    for i in range(-5, 6):
        pane(w, mid+i*step, z+.55, 1.32, (rise-2.9)*(1-abs(i)*.158), dark[abs(i) % 3], int(abs(i) < 4))


def crown(m):
    """The low roof ring, its vents, and three sections of clerestory."""
    outer, inner = rectangle(X, Y, *EAVE), rectangle(X, Y, *HALL)
    m.sides(outer, RIM, inner, SHOULDER, slate)
    core = HALL[0]*.4
    wing = (HALL[0]-core)/2
    deep = HALL[1]/2

    # Wings, with a glazed monitor along each ridge.
    slope = 6.4
    for k in (-1, 1):
        x = X+k*(core+wing)/2
        box = rectangle(x, Y, wing, HALL[1])
        m.prism(box, SHOULDER-.7, WING, terra, False)
        walls = m.walls(box)
        for w in (walls[0], walls[2]):
            for i in range(11):
                pane(w, w.length*(i+.5)/11, SHOULDER+.6, 1.15, 1.65, dark[i % 3])
        end = walls[1 if k > 0 else 3]
        gable(m, end, WING, slope, 2.55)
        slab(m, wing, HALL[1], WING-.55, .3, .28, rose, x)
        roof(m, x, Y, wing/2, deep, WING, slope, False, copper)
        length = wing*5/6
        u = X+k*(core/2+length/2)
        half = deep/4
        foot = WING+slope*(1-half/deep)
        m.box(u, Y, foot-.2, length, half*2, 2.25, verdigris, top=False, bottom=False)
        for w in [a for i, a in enumerate(m.walls(rectangle(u, Y, length, half*2))) if i % 2 == 0]:
            for i in range(5):
                w.panel(length*(i+.5)/5, foot+.65, length/5-.6, 1.15, glass("9fb6b4"), .09)
        for w in [m.walls(rectangle(u, Y, length, half*2))[1 if k > 0 else 3]]:
            m.tri(w.pt(0, foot+2.05), w.pt(w.length, foot+2.05), w.pt(half, foot+3.65), verdigris)
        roof(m, u, Y, length/2, half, foot+2.05, 1.6, False, copper, .35, .22)

    # The tall central section turns its gables to the two streets.
    depth = HALL[1]+1.8
    box = rectangle(X, Y, core, depth)
    m.prism(box, SHOULDER-1, NAVE, terra, False)
    rise = 8.45
    for i, w in enumerate(m.walls(box)):
        if i % 2:
            continue
        for j in range(7):
            for q in (-.95, .95):
                pane(w, w.length/2+(j-3)*4.7+q, SHOULDER+.6, 1.05, 1.6, dark[j % 3])
            pane(w, w.length/2+(j-3)*4.7, 30.15, 3.3, 6.1, hall, 3)
        gable(m, w, NAVE, rise, 2.72)
    slab(m, core, depth, 29.25, .32, .24, rose)
    slab(m, core, depth, 37.15, .28, .2, rose)
    slab(m, core, depth, NAVE-.62, .5, .38, rose)
    roof(m, X, Y, depth/2, core/2, NAVE, rise, True, copper)

    # Red ventilator caps follow the office bays around the ring.
    def vent(x, y, z):
        m.box(x, y, z-.8, 1.9, 1.9, 1.75, "c65a47", top=False, bottom=False)
        m.prism(rectangle(x, y, 2.5, 2.5), z+.95, z+1.75, "d4624e", "d4624e", rectangle(x, y, .3, .3))
    mean = (RIM+SHOULDER)/2
    lane = (EAVE[1]+HALL[1])/4
    side = (EAVE[0]+HALL[0])/4
    for k in (-1, 1):
        # One for each pair of office bays, centred on the pier between them.
        for i in range(-6, 7):
            x = (i > 0)*(7.4+(i-1)*8.8)-(i < 0)*(7.4+(-i-1)*8.8)
            if i == k:
                continue
            vent(X+x, Y+k*lane, mean)
            if m.detail and i % 2 == 0 and abs(i) < 6:
                m.box(X+x, Y+k*(lane-3.4), mean+.6, .95, 1.1, 1, "dfe0da", bottom=False)
        for y in (-20.85, -11.85, -4.2, 4.2, 11.85, 20.85):
            vent(X+k*side, Y+y, mean)
        m.column(X+k*side, Y, mean-.9, 1.7, 1.9, "c65a47", 8, cap=False)
        m.column(X+k*side, Y, mean+1, 2.15, 1.25, "d4624e", 8, .15)

    # One tall flue at the southwest. Its southeast twin is a short stump.
    a, b = X-HALL[0]/2+1.1, Y-HALL[1]/2-.4
    m.box(a, b, SHOULDER-1.4, 2.7, 2.7, 5.1, terra)
    m.box(a, b, SHOULDER+3.7, 2.15, 2.15, 7.1, terra)
    m.box(a, b, 37.2, 2.75, 2.75, .5, rose)
    m.box(a, b, 37.7, 2.4, 2.4, .55, terra, top="54443e")
    m.box(2*X-a, b, SHOULDER-1.4, 2.5, 2.5, 5.1, terra)
    m.box(2*X-a, b, SHOULDER+3.7, 3, 3, .42, shade)


def build(m):
    ring = rectangle(X, Y, *WALL)
    m.prism(ring, -3, 1.05, ashlar("a96753"), False)
    m.prism(ring, 1.05, 7.4, terra, False)
    if m.detail:
        # Corner recesses hold the slender columns of the upper floors.
        c, d = WALL[0]/2, WALL[1]/2
        r = .95
        upper = [(X+u, Y+v) for u, v in (
            (-c+r, -d), (c-r, -d), (c-r, -d+r), (c, -d+r), (c, d-r), (c-r, d-r),
            (c-r, d), (-c+r, d), (-c+r, d-r), (-c, d-r), (-c, -d+r), (-c+r, -d+r))]
        for u in (-1, 1):
            for v in (-1, 1):
                x, y = X+u*(c-.46), Y+v*(d-.46)
                for z, h in ((7.75, 6.1), (14.4, 6)):
                    m.column(x, y, z, .4, h, rose, 8, .35, cap=False)
                    m.column(x, y, z+h-.45, .36, .45, buff, 8, .47, cap=False)
    else:
        upper = ring
    m.prism(upper, 7.4, 21.3, terra, False)

    if m.detail:
        slab(m, *WALL, 1.05, .22, .14, rose)
        slab(m, *WALL, 7.32, .43, .17, terra)
        slab(m, *WALL, 20.9, .5, .3, rose)
    slab(m, *WALL, 5.88, .22, .16, rose)
    slab(m, *WALL, 6.1, .92, .09, buff)
    slab(m, *WALL, 7.02, .3, .34, rose)
    slab(m, *WALL, 13.45, .55, .13, shade)
    slab(m, *WALL, 14, .4, .3, rose)
    slab(m, *WALL, 20.4, .5, .08, buff)
    slab(m, *WALL, 21.4, .65, .55, shade)
    slab(m, *EAVE, 22.05, RIM-22.05, 0, rose)

    for side, w in enumerate(m.walls(ring)):
        long = side % 2 == 0
        count, first, step = (13, 5.2, 4.4) if long else (6, 5.1, 4.5)
        mid = w.length/2
        for k in range(-count, count+1):
            s = mid+(0 if not k else (1 if k > 0 else -1)*(first+(abs(k)-1)*step))
            for floor, z in enumerate((1.95, 8.1, 15.1)):
                if k or floor:
                    opening(w, s, z, floor, k+count, side)
        gate(m, w)
        if m.detail:
            # An abstract cadence in the terracotta, with no figures copied.
            n = round(w.length/.92)
            for i in range(n):
                s = w.length*(i+.5)/n
                if abs(s-mid) > 3.4:
                    w.panel(s, 6.2, .4, .58+.13*((i*5+side) % 3), "b98f68", .14)
            n = round(w.length/1.4)
            for i in range(n):
                block(w, w.length*(i+.5)/n, 21.62, .4, .4, .43, rose, .55)
                w.panel(w.length*(i+.5)/n, 20.48, .5, .32, shade, .13)
    crown(m)
