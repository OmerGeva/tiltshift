"""Dahlgren Chapel, a red brick Gothic Revival chapel in Georgetown's inner quad.

+X runs along the nave to the entrance facade. Plan corners follow the District
footprint. The heights between them are estimates, bounded by the roof survey.
"""
from math import atan2, cos, pi, sin, tau
from art import brick, ashlar, glass, warm, shingle, brass, metal

PLACE = dict(
    name="Georgetown University · Dahlgren Chapel",
    at=[-77.0735615, 38.9072955],
    angle=-0.9,
    group="landmark",
    order=54,
    detail=52,
    replace=[[-2, 0, 6, 6]],
    view=[1.5, 0, 6.2, 19.9, 55, -100],
)

wall = brick("a4503c")
stone = ashlar("d9ceb6")
trim = "d9ceb6"
slate = shingle("4b5660")
lead = "6f7b80"
dark = glass("35455a")
blue = glass("4a6684")
glow = warm("4d6077")
oak = "3f2c24"
bronze = brass("8d7548")

BASE = -2.6             # below the falling ground on the west side
EAVE, RIDGE = 6.0, 12.0
HALF = 6.35             # nave half width
WEST, EAST = -14.45, 14.45
TX, TW = -2.9, 5.4      # transept centre and half width
RX, TRIDGE = -3.65, 10.5 # the transept ridge stands west of the arm's centre
TSLOPE = .92            # so the longer east slope reaches a lower eave
PIER = 3.3              # transept piers, either side of the ridge


def teave(side):
    return TRIDGE-TSLOPE*abs(TX+side*TW-RX)


def pointed(width, h, rise, n):
    """Outline of a pointed arch about s=0, z=0, counterclockwise from outside."""
    r = (rise*rise+width*width/4)/width
    c = r-width/2
    top = atan2(rise, c)
    right = [(r*cos(top*i/n)-c, h-rise+r*sin(top*i/n)) for i in range(n+1)]
    left = [(-x, z) for x, z in right[-2::-1]]
    return [(-width/2, 0), (width/2, 0)] + (right if h > rise+.01 else right[1:]) + \
        (left if h > rise+.01 else left[:-1])


def lancet(w, s, z, width, h, paint, out, rise=None):
    m = w.model
    ring = pointed(width, h, width*.8 if rise is None else rise, 6 if m.detail else 3)
    mid = w.pt(s, z+h*.45, out)
    for a, b in zip(ring, ring[1:]+ring[:1]):
        m.tri(mid, w.pt(s+a[0], z+a[1], out), w.pt(s+b[0], z+b[1], out), paint)


def ring(w, s, z, r, out, thick, n=10):
    """A flat tracery circle standing off the glass."""
    def p(j, q):
        return w.pt(s+q*cos(tau*j/n), z+q*sin(tau*j/n), out)
    for j in range(n):
        w.model.quad(p(j, r-thick), p(j, r), p(j+1, r), p(j+1, r-thick), trim)


def bar(m, a, b, across, width, depth, paint):
    """Rectangular coping between two points. 'across' is its horizontal normal."""
    ax, ay = across
    def pts(p):
        x, y, z = p
        l, r = (x-ax*width/2, y-ay*width/2), (x+ax*width/2, y+ay*width/2)
        return (*l, z), (*r, z), (*r, z+depth), (*l, z+depth)
    p, q = pts(a), pts(b)
    for i in range(4):
        j = (i+1) % 4
        m.quad(p[i], p[j], q[j], q[i], paint)
        m.quad(q[i], q[j], p[j], p[i], paint)
    if m.detail:        # close the ends where a coping stops in the open
        for e in (p, q):
            m.quad(*e, paint)
            m.quad(*e[::-1], paint)


def gable(m, a, b, z, eave, apex, thick, end=None, c=None, shaft=0, lap=.12):
    """A parapet gable from A to B, facing right of travel, capped in limestone.

    The far eave and the apex position may differ from a symmetric front. The
    copings stop against a central shaft of the given half width. A negative lap
    starts them inside the corner piers.
    """
    w = m.wall(a, b)
    n = w.length
    c = n/2 if c is None else c
    end = eave if end is None else end
    for out, flip in ((0, False), (-thick, True)):
        p = [w.pt(0, z, out), w.pt(n, z, out), w.pt(n, end, out), w.pt(c, apex, out), w.pt(0, eave, out)]
        if flip:
            p = p[::-1]
        for i in (1, 2, 3):
            m.tri(p[0], p[i], p[i+1], wall)
    for s, top in ((0, eave), (n, end)):
        e = [w.pt(s, z, 0), w.pt(s, z, -thick), w.pt(s, top, -thick), w.pt(s, top, 0)]
        m.quad(*(e if s else e[::-1]), wall)
    for s, top, side in ((-lap, eave, -1), (n+lap, end, 1)):
        t = c+side*shaft
        high = apex-(apex-top)*shaft/abs(c-s)
        bar(m, w.pt(s, top-.1, -thick/2), w.pt(t, high, -thick/2), (w.sn, -w.cs), thick+.22, .24, stone)
    return w


def buttress(w, s, top, width=.8, deep=.95, cap=None):
    """Two weathered stages. A tall corner pier ends in its own small gable."""
    m = w.model
    levels = [(BASE, 1.9, deep), (1.9, top*.72, deep*.72), (top*.72, top, deep*.42)]
    for i, (lo, hi, d) in enumerate(levels):
        if not m.detail and i == 0:
            continue
        lo = BASE if not m.detail and i == 1 else lo
        w.box(s, lo, width, d, hi-lo, wall, d/2)
        after = levels[i+1][2] if i < 2 else .02
        a, b = s-width/2-.05, s+width/2+.05
        lift = .55
        m.quad(w.pt(a, hi, d+.06), w.pt(b, hi, d+.06), w.pt(b, hi+lift, after), w.pt(a, hi+lift, after), stone)
        for x, turn in ((a, 1), (b, 0)):
            t = [w.pt(x, hi, after), w.pt(x, hi, d+.06), w.pt(x, hi+lift, after)]
            m.tri(*(t if turn else t[::-1]), stone)
    if cap:
        pier(m, *w.xy(s, -.28), top-.3, cap, w.angle)


def pier(m, x, y, z, top, angle):
    """Corner pinnacle with a saddleback stone cap."""
    m.box(x, y, z, 1.06, 1.06, top-z, wall, angle)
    m.box(x, y, top, 1.2, 1.2, .16, stone, angle)
    c, s = cos(angle), sin(angle)
    def p(u, v, h):
        return x+u*c-v*s, y+u*s+v*c, top+h
    q = [p(-.6, -.6, .16), p(.6, -.6, .16), p(.6, .6, .16), p(-.6, .6, .16)]
    e, f = p(0, -.6, 1.05), p(0, .6, 1.05)
    m.tri(q[0], q[1], e, stone)
    m.tri(q[2], q[3], f, stone)
    m.quad(q[1], q[2], f, e, stone)
    m.quad(q[3], q[0], e, f, stone)


def cross(m, x, y, z, h):
    m.box(x, y, z, .15, .15, h, trim)
    m.box(x, y, z+h*.58, .15, h*.6, .15, trim)


def small_window(w, s, z, width, h, paint):
    if w.model.detail:
        lancet(w, s, z-.16, width+.44, h+.36, stone, .05)
        w.box(s, z-.26, width+.6, .24, .18, trim, .1)
    lancet(w, s, z, width, h, paint, .1)
    if w.model.detail:
        w.panel(s, z, .055, h*.9, lead, .13)
        w.panel(s, z+h*.42, width, .05, lead, .13)


def great_window(w, s, z, width, h, lights, rise, lit, roses=3):
    """Tall lancet lights under three foiled circles."""
    m = w.model
    lancet(w, s, z-.2, width+.72, h+.55, stone, .06, rise+.3)
    lancet(w, s, z, width, h, dark, .11, rise)
    step = width/lights
    spring = h-rise
    for j in range(lights):
        u = s+(j+.5-lights/2)*step
        tall = spring+(.95 if j == lights//2 else .35)
        lancet(w, u, z+.08, step*.72, tall, glow if j in lit else blue, .145)
    if not m.detail:
        return
    for j in range(1, lights):
        w.panel(s+(j-lights/2)*step, z, .13, spring+.35, trim, .19)
    w.box(s, z-.3, width+.95, .34, .26, trim, .13)
    r = width*.17
    places = [(0, spring+rise*.6)] + ([(-r*1.5, spring+rise*.2), (r*1.5, spring+rise*.2)] if roses == 3 else [])
    for k, (u, v) in enumerate(places):
        ring(w, s+u, z+v, r if k else r*1.12, .2, .1)
        for j in range(4):
            a = tau*j/4
            ring(w, s+u+r*.42*cos(a), z+v+r*.42*sin(a), r*.37, .175, .055, 6)


def rose_front(w, s, z, width, h):
    """The broad arched tracery window over the entrance."""
    m = w.model
    lancet(w, s, z-.24, width+.85, h+.62, stone, .06, h+.4)
    lancet(w, s, z, width, h, dark, .11, h-.02)
    # Occupied glow stays within the upright central lights at both scales.
    for u, v, a, b, paint in ((-.98, .28, .74, 1.05, blue), (0, .28, .84, 1.05, glow), (.98, .28, .74, 1.05, blue),
                              (-.98, 1.52, .74, .95, glow), (0, 1.52, .84, .95, blue), (.98, 1.52, .74, .95, glow)):
        w.panel(s+u, z+v, a, b, paint, .145)
    lancet(w, s, z+2.62, .84, .82, blue, .145)
    if not m.detail:
        return
    for u in (-.49, .49):
        w.panel(s+u, z+.1, .13, 3.15, trim, .2)
    for v in (1.38, 2.52):
        w.panel(s, z+v, 2.86, .12, trim, .21)
    for u, v, r in ((-2.02, .72, .56), (2.02, .72, .56), (-1.75, 1.85, .47), (1.75, 1.85, .47),
                    (-1.0, 3.0, .4), (1.0, 3.0, .4)):
        ring(w, s+u, z+v, r, .2, .085)
        for j in range(4):
            a = tau*j/4+pi/4
            ring(w, s+u+r*.43*cos(a), z+v+r*.43*sin(a), r*.36, .175, .055, 6)
    w.box(s, z-.36, width+1.1, .36, .3, trim, .13)


def roofs(m):
    # Leave the slates just inside the parapet gables.
    x0, x1, slope = WEST+.35, EAST-.35, (RIDGE-EAVE)/HALF
    over = .38
    y, z = HALF+over, EAVE-over*slope
    m.quad((x0, -y, z), (x1, -y, z), (x1, 0, RIDGE), (x0, 0, RIDGE), slate)
    m.quad((x1, y, z), (x0, y, z), (x0, 0, RIDGE), (x1, 0, RIDGE), slate)
    m.beam((x0, 0, RIDGE), (x1, 0, RIDGE), .11, lead, 4)
    # Transept slopes end exactly in the nave valleys.
    meet = lambda h: (RIDGE-h)/slope
    for sign in (-1, 1):
        o = sign*9.95
        for side in (-1, 1):
            e = TX+side*(TW+over)
            ez = teave(side)-over*TSLOPE
            # Below the nave eave the slates run on to meet the brick wall.
            p = [(e, o, ez), (e, sign*min(HALF, meet(ez)), ez),
                 (RX, sign*meet(TRIDGE), TRIDGE), (RX, o, TRIDGE)]
            if meet(ez) > HALF:
                p.insert(2, (RX+side*(TRIDGE-EAVE)/TSLOPE, sign*HALF, EAVE))
            if side*sign > 0:
                p = p[::-1]
            for i in range(1, len(p)-1):
                m.tri(p[0], p[i], p[i+1], slate)
        m.beam((RX, o, TRIDGE), (RX, sign*meet(TRIDGE), TRIDGE), .1, lead, 4)
    # Four small slate ventilating dormers, two on each nave slope.
    for sign in (-1, 1):
        for x in (.7, 8.0):
            y0, y1, h = sign*4.55, sign*2.6, RIDGE-4.55*slope
            f = [(x-.48, y0, h), (x+.48, y0, h), (x+.48, y0, h+.75), (x, y0, h+1.4), (x-.48, y0, h+.75)]
            if sign > 0:
                f = f[::-1]
            for i in (1, 2, 3):
                m.tri(f[0], f[i], f[i+1], lead)
            for side in (-1, 1):
                u = x+side*.6
                p = [(u, y0-sign*.0, h+.62), (u, y1, h+.62), (x, y1, h+1.46), (x, y0+sign*.12, h+1.46)]
                m.quad(*(p if side*sign < 0 else p[::-1]), slate)
                q = [(x+side*.48, y0, h), (x+side*.48, y1, h), (x+side*.48, y1, h+.75), (x+side*.48, y0, h+.75)]
                m.quad(*(q if side*sign < 0 else q[::-1]), lead)
            if m.detail:
                ww = m.wall((x-.4, y0), (x+.4, y0)) if sign < 0 else m.wall((x+.4, y0), (x-.4, y0))
                ww.panel(.4, h+.14, .56, .62, "2f3a42", .04)


def bellcote(m):
    """An open arch through the crest of the entrance gable, with its bell."""
    x, half, deep = EAST-.44, 1.18, .98
    low, sill, spring, shoulder, apex = 11.3, 12.72, 13.45, 13.85, 15.3
    m.box(x, 0, low, deep, half*2, sill-low, wall)
    m.box(EAST-.71, 0, 9.9, .44, half*2, low-9.9, wall)     # behind the gable, down to the slates
    n = 8 if m.detail else 4
    hole = .5
    for sign in (-1, 1):
        m.box(x, sign*(half+hole)/2, sill, deep, half-hole, spring-sill, wall)
    rise = .62
    r = (rise*rise+hole*hole)/(2*hole)
    c = r-hole
    top = atan2(rise, c)
    right = [(r*cos(top*i/(n//2))-c, spring+r*sin(top*i/(n//2))) for i in range(n//2+1)]
    arc = right+[(-y, z) for y, z in right[-2::-1]]
    shell = []
    for y, z in arc:       # follow the shoulders and gable above each arch point
        t = len(shell)/(len(arc)-1)
        if t < .25:
            q = (half, spring+(shoulder-spring)*t/.25)
        elif t <= .75:
            v = half*(1-(t-.25)/.25)
            q = (v, apex-(apex-shoulder)*abs(v)/half)
        else:
            q = (-half, shoulder-(shoulder-spring)*(t-.75)/.25)
        shell.append(q)
    f, b = x+deep/2, x-deep/2
    for (p, q), (s, t) in zip(zip(arc, arc[1:]), zip(shell, shell[1:])):
        m.quad((f, *p), (f, *s), (f, *t), (f, *q), wall)
        m.quad((b, *q), (b, *t), (b, *s), (b, *p), wall)
        m.quad((f, *p), (f, *q), (b, *q), (b, *p), stone)
        m.quad((f, *s), (b, *s), (b, *t), (f, *t), wall)
    for sign in (-1, 1):
        bar(m, (x, sign*(half+.14), shoulder-.12), (x, 0, apex-.02), (1, 0), deep+.2, .2, stone)
        m.box(x, sign*(half+.03), 11.55, deep+.16, .3, .3, stone)
        if m.detail:
            m.box(x, sign*(half-.05), 13.1, deep+.1, .3, .2, stone)
    m.box(x, 0, sill, deep+.14, 1.5, .15, stone)
    if m.detail:
        for face, d in ((f, .05), (b, -.05)):
            for p, q in zip(arc, arc[1:]):
                m.beam((face+d, *p), (face+d, *q), .09, trim, 4)
            for sign in (-1, 1):
                m.box(face+d*.6, sign*(hole+.08), sill+.15, .1, .2, spring-sill-.15, trim)
        m.beam((x, -.42, 13.68), (x, .42, 13.68), .05, oak, 4)
    m.lathe(x, 0, [(.33, 13.0), (.24, 13.17), (.19, 13.42), (.09, 13.59), (0, 13.63)], bronze, 9 if m.detail else 5)
    cross(m, x, 0, apex+.1, 1.05)


def porch(m):
    """Projecting gabled porch, with a stepped limestone portal."""
    x0, x1, half, eave, apex = EAST-.1, 18.1, 2.3, 2.95, 5.35
    for sign in (-1, 1):
        a, b = ((x0, -half), (x1, -half)) if sign < 0 else ((x1, half), (x0, half))
        w = m.wall(a, b)
        w.panel(w.length/2, BASE, w.length, eave-BASE, wall, 0)
        if m.detail:
            ring(w, w.length/2, 1.75, .42, .06, .17, 8)
            m.box(*w.xy(w.length/2, .02), 1.6, .3, .06, .3, dark)
        p = [(x0, sign*(half+.22), eave-.2), (x1-.2, sign*(half+.22), eave-.2),
             (x1-.2, 0, apex-.05), (x0, 0, apex-.05)]
        m.quad(*(p if sign < 0 else p[::-1]), slate)
    w = gable(m, (x1, -half), (x1, half), BASE, eave, apex, .42)
    c = w.length/2
    for k, (paint, d) in enumerate(((stone, .06), ("b9ab91", .11), (stone, .16), (oak, .2))):
        lancet(w, c, .32, 2.95-.36*k, 3.95-.26*k, paint, d, 1.75-.14*k)
    if m.detail:
        w.panel(c, .32, .05, 2.7, "211a18", .23)
        for sign in (-1, 1):
            for k in range(2):
                m.column(*w.xy(c+sign*(1.33-.18*k), .22), .32, .07, 1.85, trim, 6)
            w.box(c+sign*1.24, 2.15, .5, .3, .16, trim, .15)
            buttress_low(w, c+sign*(half-.22))
        m.box(x1+.16, 0, 4.5, .2, .2, .32, metal("3d4240"))
    m.box(x1-.21, 0, apex, .64, .36, .3, stone)
    for j in range(3 if m.detail else 1):
        m.box(x1+.2+(2-j)*.17, 0, BASE, 1.1, 3.9+(2-j)*.5, .32-(2-j)*.11-BASE, stone)
    m.light(x1+1.1, 0, 3.1, 5.2, "ffc27a")


def buttress_low(w, s):
    w.box(s, BASE, .42, .34, 1.7-BASE, wall, .17)
    w.model.quad(w.pt(s-.24, 1.7, .38), w.pt(s+.24, 1.7, .38), w.pt(s+.24, 2.1, .02), w.pt(s-.24, 2.1, .02), stone)


def body(m):
    # Entrance front, facing east over the quad.
    front = gable(m, (EAST, -HALF), (EAST, HALF), BASE, EAVE+.45, RIDGE+.45, .5, shaft=1.18, lap=-.2)
    c = front.length/2
    rose_front(front, c, 5.55, 6.0, 4.0)
    for sign in (-1, 1):
        small_window(front, c+sign*3.75, 1.85, .84, 2.35, glow if sign < 0 else blue)
        buttress(front, c+sign*(HALF-.45), 5.9, .92, .62, 7.35)
    # The altar end, with five lights and three circles above.
    back = gable(m, (WEST, HALF), (WEST, -HALF), BASE, EAVE+.45, RIDGE+.45, .5, lap=-.2)
    great_window(back, c, 3.0, 5.0, 6.3, 5, 3.2, (1, 3))
    for sign in (-1, 1):
        buttress(back, c+sign*(HALF-.45), 5.9, .92, .7, 7.35)
    cross(m, WEST+.25, 0, RIDGE+.62, 1.1)

    # Side walls. The three eastern bays are open to view on both sides.
    for sign in (-1, 1):
        a, b = ((WEST, -HALF), (EAST, -HALF)) if sign < 0 else ((EAST, HALF), (WEST, HALF))
        w = m.wall(a, b)
        w.panel(w.length/2, BASE, w.length, EAVE-BASE, wall, 0)
        at = lambda x: x-WEST if sign < 0 else EAST-x
        for k, x in enumerate((4.6, 8.35, 12.05)):
            for j in (-1, 1):
                small_window(w, at(x+j*.56), 2.15, .62, 2.45, glow if (k+j+sign) % 4 == 0 else dark)
        for x in (2.85, 6.45, 10.2):
            buttress(w, at(x), 4.2, .55, .62)
        buttress(w, at(EAST-.5), 5.6, .8, .62)
        w.box(w.length/2, EAVE-.62, w.length-.4, .22, .22, trim, .08)

        # Transept arm and its three-light window.
        o = sign*10.05
        arm = ((TX-TW, o), (TX+TW, o)) if sign < 0 else ((TX+TW, o), (TX-TW, o))
        at = lambda x: x-TX+TW if sign < 0 else TX+TW-x
        # Travel is eastward on the south front and westward on the north.
        first, last = teave(sign)+.4, teave(-sign)+.4
        g = gable(m, *arm, BASE, first, TRIDGE+.4, .45, last, at(RX))
        great_window(g, at(RX), 2.55, 3.1, 5.5, 3, 2.35, (0,) if sign < 0 else (2,), 1)
        for j in (-1, 1):
            # The northwest pier carries the flue instead of a stone cap.
            flue = sign > 0 and j < 0
            buttress(g, at(RX+j*PIER), 5.9, .92, .7, None if flue else 7.75)
            # Return walls run from the gable to the nave.
            x = TX+j*TW
            p, q = (x, sign*HALF), (x, sign*(10.05-.4))
            r = m.wall(p, q) if j*sign > 0 else m.wall(q, p)
            r.panel(r.length/2, BASE, r.length, teave(j)-BASE, wall, 0)
            if j > 0 and sign < 0:      # side door to the quad
                if m.detail:
                    r.panel(1.9, .1, 1.6, 2.75, stone, .05)
                r.panel(1.9, .1, 1.15, 2.45, oak, .1)
        m.box(RX, sign*9.83, TRIDGE+.4, .42, .67, .3, stone)

    # Octagonal brick flue rising from the northwest transept pier.
    x, y = RX-PIER, 9.75
    m.box(x, y, 5, 1.15, 1.1, 2.6, wall)
    m.column(x, y, 7.6, .74, .35, stone, 8, .52, phase=pi/8)
    m.column(x, y, 7.95, .5, 3.45, wall, 8, .46, phase=pi/8)
    m.column(x, y, 11.4, .58, .28, trim, 8, cap="332d2a", phase=pi/8)


def sacristies(m):
    # Northwest room with a single slate slope rising toward the nave.
    x0, x1, y0, y1 = -14.4, TX-TW, HALF, 10.05
    west = m.wall((x0, y1), (x0, y0))
    m.quad((x0, y1, BASE), (x0, y0, BASE), (x0, y0, 5.35), (x0, y1, 3.75), wall)
    north = m.wall((x1, y1), (x0, y1))
    north.panel(north.length/2, BASE, north.length, 3.55-BASE, wall, 0)
    m.quad((x1, y1+.25, 3.5), (x0+.2, y1+.25, 3.5), (x0+.2, y0, 5.25), (x1, y0, 5.25), slate)
    bar(m, (x0+.12, y1+.2, 3.62), (x0+.12, y0+.5, 5.27), (1, 0), .46, .2, stone)
    w = west
    lancet(w, 1.6, 1.0, 2.15, 2.2, stone, .05, .8)
    for j in range(3):
        lancet(w, 1.6+(j-1)*.56, 1.25, .43, 1.45+(j == 1)*.2, glow if j == 1 else dark, .1, .35)
    for s, paint in ((1.75, dark), (4.3, oak)):
        if m.detail:
            north.panel(s, .85, 1.5, 2.3, stone, .05)
        north.panel(s, 1.05, 1.1, 1.85, paint, .1)

    # Southwest vestry with canted corners below a hipped slate roof.
    plan = [(-14.45, -HALF), (-14.45, -10.6), (-12.76, -12.2), (-10.03, -12.2), (-8.3, -10.5), (-8.3, -HALF)]
    m.prism(plan, BASE, 3.6, wall, cap=False)
    for i, w in enumerate(m.walls(plan)[:4]):
        c = w.length/2
        w.box(c, 3.3, w.length+.1, .2, .24, trim, .06)
        if i == 2:
            if m.detail:
                w.panel(c, .3, 1.5, 2.65, stone, .05)
            w.panel(c, .3, 1.1, 2.4, oak, .1)
        else:
            small_window(w, c, 1.1, .7, 1.75, glow if i == 1 else dark)
    eave = [(-14.7, -HALF), (-14.7, -10.72), (-12.87, -12.46), (-9.92, -12.46), (-8.1, -10.6), (-8.1, -HALF)]
    p, q = (-11.4, -9.6, 6.0), (-11.4, -HALF+.6, 6.0)
    low = [(*v, 3.5) for v in eave]
    m.quad(low[0], low[1], p, q, slate)
    for i in (1, 2, 3):
        m.tri(low[i], low[i+1], p, slate)
    m.quad(low[4], low[5], q, p, slate)


def build(m):
    body(m)
    roofs(m)
    bellcote(m)
    porch(m)
    sacristies(m)
