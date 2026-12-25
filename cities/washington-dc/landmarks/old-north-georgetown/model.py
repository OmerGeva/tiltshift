"""Georgetown's Old North: brick ranges, twin octagonal stair towers, two fronts."""
from math import cos, sin, pi, tau
from art import brick, ashlar, glass, warm, washed, shingle, metal, brass, circle, rectangle

PLACE = dict(
    name='Georgetown University · Old North',
    at=[-77.0731933, 38.9075504],
    angle=1.04,
    group='landmark',
    order=54,
    detail=60,
    replace=[[0, 0, 5, 5]],
    clear=[[0, 11, 9.6, 6], [0, -12.4, 5, 6.4]],   # both entrance stairs
    view=[0, 1, 11, 18.75, 56, 207],
)

HALF, WALL, EAVE = 24.95, 6.0, 6.36          # plan, from the surveyed roof outline
BASE, TOP, RISE = 3.1, 14.2, 4.5             # plinth, eaves and main ridge
SLOPE = RISE/EAVE
PAV, GABLE = 5.55, 2.95                      # central pavilion half width and gable rise
TOWERS = (-16.2, 15.5)
TY = 7.1

red = brick("87594a")
dark = "6f4036"
stucco = ashlar("b9ad98")
trim = washed("e9e2d0")
slate = shingle("4b545e")
copper = metal("7fa596")
iron = "2b2f31"
pane = glass("35424b")
room = warm("4a4640")

# sill height, opening height for the basement and three main floors
FLOORS = [(.75, 1.4), (3.95, 2.25), (7.55, 2.2), (11.05, 1.65)]


def occupied(k, floor, side):
    return floor > 0 and (k*7+floor*5+side*3) % 11 in (0, 4)


def opening(w, s, z, width, h, light=False, barred=False, out=.05, lintel=False):
    """A white sash window. The frame and pane survive at both scales."""
    m = w.model
    if not barred:
        w.panel(s, z-.09, width+.2, h+.18, trim, out)
    w.panel(s, z, width, h, room if light else pane, out+.05)
    if not m.detail:
        return
    if barred:
        for k in range(1, 5):
            w.panel(s+width*(k/5-.5), z, .045, h, iron, out+.1)
        return
    w.box(s, z-.21, width+.36, .2, .14, trim, out+.06)
    w.panel(s, z+h*.5-.035, width, .07, trim, out+.09)
    for k in (-1, 1):
        w.panel(s+k*width/6, z, .035, h, trim, out+.08)
    for k in (.25, .75):
        w.panel(s, z+h*k-.015, width, .03, trim, out+.08)
    if lintel:
        w.panel(s, z+h+.1, width+.36, .24, trim, out+.02)
        w.panel(s, z+h+.1, .2, .36, trim, out+.05)


def arched(w, s, z, width, h, light=False, door=False, out=.07):
    n = 10 if w.model.detail else 5
    w.arch(s, z, width+.5, h+.25, trim, out, n)
    w.arch(s, z+.02, width, h, room if light else pane, out+.05, n)
    if w.model.detail:
        spring = z+h-width/2
        w.panel(s, spring-.05, width, .1, trim, out+.1)
        w.panel(s, z, .07, h-width/2, trim, out+.1)
        c = w.pt(s, spring, out+.1)
        for a in (pi/4, pi/2, 3*pi/4):
            w.model.beam(c, w.pt(s+width/2*cos(a), spring+width/2*sin(a), out+.1), .025, trim, 4)
        if door:
            w.panel(s, z, width*.86, (h-width/2)*.34, "4a4d49", out+.08)


def oval(w, s, z, rx, rz, out, light=False):
    n = 14 if w.model.detail else 8
    for k, (grow, tint) in enumerate([(.14, trim), (0, room if light else pane)]):
        d = out+k*.05
        c = w.pt(s, z, d)
        ring = [w.pt(s+(rx+grow)*cos(tau*i/n), z+(rz+grow)*sin(tau*i/n), d) for i in range(n)]
        for a, b in zip(ring, ring[1:]+ring[:1]):
            w.model.tri(c, a, b, tint)
    if w.model.detail:
        w.panel(s, z-rz, .06, 2*rz, trim, out+.09)


def bands(w, s, length):
    if w.model.detail:
        for z in (6.95, 10.45):
            w.panel(s, z, length, .16, dark, .05)


def cornice(w, s, length):
    w.box(s, TOP-.42, length, .34, .42, trim, .17)
    if w.model.detail:
        w.box(s, TOP-.62, length, .14, .2, trim, .07)


def dormer(m, x, side):
    """side is -1 for the court and +1 for the north front."""
    front, half, low, high, peak = 5.5, .78, 14.75, 16.45, 17.08

    def p(u, v, z):
        return (x-side*u, side*v, z)

    def back(z):
        return EAVE-(z-TOP)/SLOPE

    a, b = p(-half, front, low), p(half, front, low)
    c, d = p(half, front, high), p(-half, front, high)
    m.quad(a, b, c, d, trim)
    m.tri(d, c, p(0, front, peak), trim)
    e, f = p(half, back(high), high), p(-half, back(high), high)
    m.tri(b, e, c, slate)
    m.tri(a, d, f, slate)
    o, drop = half+.16, .13
    v = front+.2
    top, far = p(0, v, peak+.05), p(0, back(peak+.05), peak+.05)
    m.quad(p(o, v, high-drop), p(o, back(high-drop), high-drop), far, top, slate)
    m.quad(p(-o, back(high-drop), high-drop), p(-o, v, high-drop), top, far, slate)
    w = m.wall(p(-half, front, 0)[:2], p(half, front, 0)[:2])
    light = round(x*3+side) % 7 == 0
    w.panel(half, 15.02, .95, 1.3, room if light else pane, .04)
    if m.detail:
        w.panel(half, 15.64, .95, .06, trim, .07)
        w.panel(half, 15.02, .05, 1.3, trim, .07)
        m.rail([p(-o, v, high-drop), p(0, v, peak), p(o, v, high-drop)], .06, trim, 4)


def pavilion(m, side):
    """Projecting centre with the crossing gable. Returns its front wall."""
    front = WALL+.42
    y = side*front
    plan = rectangle(0, side*(front+WALL-.3)/2, 2*PAV, front-WALL+.3)
    m.prism(plan, -3, BASE, stucco, cap=False)
    m.prism(plan, BASE, TOP, red, cap=False)
    w = m.wall((side*PAV, y), (-side*PAV, y))
    m.tri(w.pt(0, TOP), w.pt(2*PAV, TOP), w.pt(PAV, TOP+GABLE), red)
    # The slopes run back to meet the main roof in two valleys.
    edge = PAV+.3
    peak = TOP+GABLE+.16
    inner = EAVE-(peak-TOP)/SLOPE
    v = side*(front+.45)
    for sign in (-1, 1):
        q = [(sign*edge, v, TOP), (0, v, peak), (0, side*inner, peak), (sign*edge, side*EAVE, TOP)]
        m.quad(*(q if sign*side > 0 else q[::-1]), slate)
        m.beam((sign*edge, v, TOP-.16), (0, v, peak-.16), .2, trim, 4)
    return w


def ranges(m):
    plan = rectangle(0, 0, 2*HALF, 2*WALL)
    m.sides(plan, -3, plan, BASE, stucco)
    m.sides(plan, BASE, plan, TOP, red)
    for side in (-1, 1):
        x = side*HALF
        m.quad((x, side*EAVE, TOP), (-x, side*EAVE, TOP),
               (-x, 0, TOP+RISE), (x, 0, TOP+RISE), slate)
        m.tri((x, -side*WALL, TOP), (x, side*WALL, TOP), (x, 0, TOP+RISE-.04), red)
    if m.detail:
        m.beam((-HALF, 0, TOP+RISE), (HALF, 0, TOP+RISE), .09, "69747b", 4)
        for x in (-9.3, 8.2):
            m.column(x, .8, 17.9, .24, 1.0, "765b50", 8)
            m.column(x, .8, 18.9, .44, .22, "765b50", 8, .2)


def balustrade(m, path, z, h, tint, step=.32):
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        m.beam((*a, z+h), (*b, z+h), .055, tint, 4)
        if m.detail:
            m.beam((*a, z+.12), (*b, z+.12), .035, tint, 4)
            n = max(1, round(w.length/step))
            for i in range(n+1):
                q = w.xy(w.length*i/n)
                m.beam((*q, z+.1), (*q, z+h), .025, tint, 3)


def flight(m, y, side, xs, run, tint, count, flare=0):
    """Sloping handrails on either side of an entrance stair."""
    if not m.detail:
        return
    for x in xs:
        spread = flare if x > 0 else -flare
        m.beam((x, y, BASE+.95), (x+spread, y+side*run, .95), .055, tint, 4)
        for k in range(1, count):
            t = k/count
            z = BASE*(1-t)
            m.beam((x+spread*t, y+side*run*t, z), (x+spread*t, y+side*run*t, z+.95), .024, tint, 3)


def south(m):
    w = m.wall((-HALF, -WALL), (HALF, -WALL))
    for sign in (-1, 1):
        mid = HALF+sign*(PAV+HALF)/2
        cornice(w, mid, HALF-PAV)
        bands(w, mid, HALF-PAV)
        for k in range(6):
            x = sign*(PAV+(HALF-PAV)*(k+.5)/6)
            for f, (z, h) in enumerate(FLOORS):
                if f == 0 and sign > 0 and k == 4:
                    w.box(HALF+x, -.1, 1.9, .16, 2.75, trim, .06)
                    w.panel(HALF+x, -.1, 1.15, 2.2, "39352f", .16)
                    continue
                opening(w, HALF+x, z, 1.05, h, occupied(k+3*sign, f, 0), f == 0, lintel=f > 0)
        for x in (7.1, 10.9, 15.7, 19.5):    # two pairs on each side
            dormer(m, sign*x, -1)
        if m.detail:
            m.beam((sign*(PAV+.2), -WALL-.16, 0), (sign*(PAV+.2), -WALL-.16, TOP-.5), .07, iron, 5)
    w = pavilion(m, -1)
    w.panel(PAV, 10.42, 2*PAV, .24, trim, .07)
    for f in (1, 2, 3):
        z, h = FLOORS[f]
        for k, (x, width) in enumerate([(-4.05, 1.1), (-2.2, .62), (2.2, .62), (4.05, 1.1)]):
            opening(w, PAV+x, z, width, h, occupied(k, f, 1), lintel=True)
    arched(w, PAV, 3.2, 1.55, 3.0, True, True)
    arched(w, PAV, 7.2, 1.45, 2.75, False, True)
    arched(w, PAV, 11.0, 1.4, 2.2)
    oval(w, PAV, 15.35, 1.0, .5, .06)
    if m.detail:                             # rusticated surround to the upper arch
        for z in (11.0, 11.65, 12.3):
            for sign in (-1, 1):
                w.box(PAV+sign*1.05, z, .34, .12, .36, trim, .08)
    # Four slender posts carry the balcony, over a raised stucco terrace.
    y0, y1 = -WALL-.42, -10.72
    depth, mid = y0-y1, (y0+y1)/2
    m.box(0, mid, -3, 2*PAV, depth, 6.1, stucco, top="a39d90", bottom=False)
    m.box(0, mid, 6.5, 2*PAV+.3, depth+.15, .5, trim, top="8d918f")
    for x in (-5.2, -1.85, 1.85, 5.2):
        m.column(x, y1+.35, BASE, .17, 3.4, trim, 8 if m.detail else 4, .14, cap=False)
    front = m.wall((-PAV, y1), (PAV, y1))
    n = 9 if m.detail else 3
    for j in range(n):
        front.box(PAV, -1.5, 3.2, 4.2/n, 4.6-3.1*(j+1)/(n+1), "aaa293", 4.2*(j+.5)/n)
    path = [(-PAV+.1, y0), (-PAV+.1, y1+.1), (PAV-.1, y1+.1), (PAV-.1, y0)]
    balustrade(m, path, 7.0, .85, trim)
    balustrade(m, [path[0], path[1], (-1.75, y1+.1)], BASE, .9, trim)
    balustrade(m, [(1.75, y1+.1), path[2], path[3]], BASE, .9, trim)
    flight(m, y1, -1, (-1.65, 1.65), 4.2, trim, 12)
    m.light(0, y1+1.6, 6.1, 5.5, "ffc987")


def north(m):
    w = m.wall((HALF, WALL), (-HALF, WALL))
    for sign, xs in ((1, (7.3, 10.6, 20.4, 23.2)), (-1, (-7.0, -9.6, -12.2, -20.8, -23.4))):
        mid = HALF-sign*(PAV+HALF)/2
        cornice(w, mid, HALF-PAV)
        bands(w, mid, HALF-PAV)
        for k, x in enumerate(xs):
            for f, (z, h) in enumerate(FLOORS):
                opening(w, HALF-x, z, 1.1, h, occupied(k+2*sign, f, 2), f == 0)
        if m.detail:
            m.beam((sign*(PAV+.2), WALL+.16, 0), (sign*(PAV+.2), WALL+.16, TOP-.5), .07, iron, 5)
    for x in (-13.0, -10.0, -7.2, 6.9, 9.6, 12.1, 19.6):
        dormer(m, x, 1)
    w = pavilion(m, 1)
    bands(w, PAV, 2*PAV)
    w.box(PAV, TOP-.3, 2*PAV+.7, .36, .34, trim, .18)
    for f in (1, 2, 3):
        z, h = FLOORS[f]
        for k, x in enumerate((-4.2, -1.75, 1.75, 4.2)):
            opening(w, PAV+x, z, 1.1, h, occupied(k+1, f, 3))
    arched(w, PAV, 3.2, 1.25, 2.75, True, True)
    for x in (-.95, .95):
        opening(w, PAV+x, 14.75, .5, 1.0)
    # The brick entrance terrace and broad flared stair of the 1980s.
    y0, y1 = WALL+.42, 8.42
    m.box(0, (y0+y1)/2, -3, 2*PAV, y1-y0, 6.1, red, top="75655b", bottom=False)
    front = m.wall((PAV, y1), (-PAV, y1))
    n = 11 if m.detail else 3
    for j in range(n):
        t = (j+.5)/n                         # the flight widens toward the forecourt
        front.box(PAV, -1.5, 3.1+1.2*t, 4.8/n, 4.6-3.1*(j+1)/(n+1), "b5aa98", 4.8*t)
    balustrade(m, [(PAV-.1, y0), (PAV-.1, y1-.1), (1.6, y1-.1)], BASE, .95, iron, .3)
    balustrade(m, [(-1.6, y1-.1), (-PAV+.1, y1-.1), (-PAV+.1, y0)], BASE, .95, iron, .3)
    flight(m, y1, 1, (-1.55, 1.55), 4.8, iron, 14, .6)
    for x in (-2.55, 2.55):
        m.box(x, y1+4.9, -1.5, .7, .7, 2.6, red, top=trim, bottom=False)
        m.tree(x*1.45, y1+1.5, 0, 5.4, "cypress")
    if m.detail:                             # paired lanterns beside the door
        for x in (-2.95, 2.95):
            m.box(x, y0+.22, 5.35, .24, .24, .5, warm("d9a35c"))
            m.box(x, y0+.2, 5.85, .32, .34, .08, iron)
    m.light(0, y0+1.2, 5.4, 5, "ffc987")


def tower(m, x, index):
    """Eight-sided shaft with a deep white cornice and slate spire."""
    k = 1/cos(pi/8)
    phase = pi/8
    m.column(x, TY, -3, 2.68*k, 3+BASE, stucco, 8, cap=stucco, phase=phase)
    m.column(x, TY, BASE, 2.58*k, 17.4, red, 8, cap=False, phase=phase)
    for r, a, b, r2, tint in [(2.7, 20.1, 21.0, 2.7, trim), (2.7, 21.0, 21.45, 3.12, trim),
                              (3.2, 21.45, 21.85, 3.24, trim), (3.24, 21.85, 22.25, 2.35, copper)]:
        m.column(x, TY, a, r*k, b-a, tint, 8, r2*k, cap=False, phase=phase)
    m.column(x, TY, 22.25, 2.35*k, 4.95, slate, 8, .13, phase=phase)
    m.column(x, TY, 27.1, .13, .3, copper, 6)
    m.ellipsoid(x, TY, 27.68, .34, .34, .34, copper, 8 if m.detail else 5, 5 if m.detail else 3)
    m.beam((x, TY, 27.9), (x, TY, 29.1), .055, brass("b7a06b"), 4)
    m.beam((x-.33, TY, 28.7), (x+.33, TY, 28.7), .055, brass("b7a06b"), 4)
    for i, w in enumerate(m.walls(circle(x, TY, 2.58*k, 8, phase))):
        # Normals advance by 45 degrees from the northeast face. Face 1 is north.
        if i not in (7, 0, 1, 2, 3):
            continue
        c = w.length/2
        if i in (7, 1, 3):
            for f, (z, h) in enumerate(FLOORS):
                if i != 1 and f == 0:
                    continue
                opening(w, c, z+(.15 if f else 0), 1.05 if i == 1 else .85, h,
                        i == 1 and f == 2+index, f == 0, out=.13 if f == 0 else .05)
        oval(w, c, 16.45, .44, .5, .05)
        if i % 2:
            w.panel(c, 18.45, 1.15, .7, trim, .05)
        else:
            opening(w, c, 18.45, 1.05, .6)
    # Small slate saddle between the shaft and the main slope.
    z = 17.0
    y = TY-2.55
    run = EAVE-(z-TOP)/SLOPE
    e = TOP+(EAVE-y)*SLOPE
    m.tri((x+1.35, y, e), (x, y, z), (x, run, z), slate)
    m.tri((x, y, z), (x-1.35, y, e), (x, run, z), slate)


def build(m):
    ranges(m)
    south(m)
    north(m)
    for i, x in enumerate(TOWERS):
        tower(m, x, i)
