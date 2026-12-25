"""Sever Hall, 1878-80. Local +Y runs along the ridge, 13.3 degrees east of north.

The plan sits on the MassGIS roofprint. Roof planes, dormers, turret cones and
chimneys are rounded from USGS lidar. Wall openings are estimated by eye.
"""
from math import cos, sin, pi, radians
from art import (brick, shingle, glass, window, metal, rectangle)
from details import archway, pediment

PLACE = dict(name="Sever Hall", group="civic", at=[-71.11553269, 42.37435920], angle=-13.3,
             view=[0, 0, 9, 18.75, 57, 72], anchor=[0, 0, 27], replace=[[0, 0, 12, 14]],
             detail=60)

BRICK = brick("a0604f")
DARK = brick("875044")
CARVED = "a65e49"
REVEAL = "68443b"
STONE = "b98d70"
SILL = "98604c"
TILE = shingle("ab6a55")
RIDGE = "b5735b"
COPPER = metal("8ba697")
PANE = glass("3f4c55")
ROOM = window("5a5548")
SASH = "6b4238"
DOOR = "4d4b38"
STEP = "b5a294"

X, Y = 11.33, 26.87                 # brick wall, half width and half length
EAVE = 15.2
PEAK, PITCH, RIDGE_X = 23.95, .775, .65
RIDGE_N, RIDGE_S = 15.85, -15.55
TURRETS = [(sx*10.6, y) for sx in (-1, 1) for y in (13.95, -13.3)]
R = 2.95
AXIS = .35                          # shared centre of the porch and pediment
# Sill height, opening height and window width on the three main floors.
FLOORS = [(2.85, 2.65, 1.2), (7.3, 2.35, 1.12), (11.35, 1.95, .98)]


def occupied(*key):
    """The same deterministic third of the rooms stays on at both scales."""
    n = 17
    for k in key:
        n = (n*31 + int(round(k*10)) + 7) % 9973
    return n % 100 < 27


def bank(w, s, z, h, width, n, pitch, key, out=0.):
    """Windows between moulded brick mullions, with stone wedges at the head."""
    m = w.model
    span = (n-1)*pitch + width
    if not m.detail:
        w.panel(s, z, span, h, PANE, out+.05)
        for i in range(n):
            if occupied(*key, i):
                w.panel(s+(i-(n-1)/2)*pitch, z, width, h, ROOM, out+.1)
        return
    w.panel(s, z-.05, span+.5, h+.42, REVEAL, out+.03)
    w.panel(s, z+h+.05, span+.24, .3, DARK, out+.055)
    w.box(s, z-.2, span+.7, .22, .16, SILL, out+.02)
    for i in range(n):
        c = s+(i-(n-1)/2)*pitch
        w.panel(c, z, width, h, ROOM if occupied(*key, i) else PANE, out+.06)
        w.panel(c, z+h*.6, width, .1, SASH, out+.09)
        w.panel(c, z+h*.6, .07, h*.4, SASH, out+.09)
        w.panel(c, z+h*.29, width, .05, SASH, out+.09)
    for i in range(n+1):
        c = s+(i-n/2)*pitch
        m.quad(w.pt(c-.16, z+h-.12, out+.085), w.pt(c+.16, z+h-.12, out+.085),
               w.pt(c+.07, z+h+.44, out+.085), w.pt(c-.07, z+h+.44, out+.085), STONE)


def cellar(w, s, n, pitch, out=.14):
    if w.model.detail:
        for i in range(n):
            w.panel(s+(i-(n-1)/2)*pitch, .3, .95, .72, PANE, out)


def course(m, z, h, k, paint, bottom=False):
    """One continuous band around the block and its four round bays."""
    m.box(0, 0, z, 2*(X+k), 2*(Y+k), h, paint, bottom=bottom)
    for x, y in TURRETS:
        m.column(x, y, z, R+k, h, paint, 24 if m.detail else 12)


def shell(m):
    # The porch is a real recess in the lower west wall.
    r, deep = 2.5, 1.7
    lower = [(-X, -Y), (X, -Y), (X, Y), (-X, Y), (-X, AXIS+r), (-X+deep, AXIS+r),
             (-X+deep, AXIS-r), (-X, AXIS-r)]
    m.prism(lower, -1.2, 6.2, BRICK, cap=False)
    m.prism(rectangle(0, 0, 2*X, 2*Y), 6.2, EAVE, BRICK, cap=False)
    for x, y in TURRETS:
        m.column(x, y, -1.2, R, EAVE+1.2, BRICK, 24 if m.detail else 12, cap=False)
    course(m, 6.15, .34, .1, DARK)
    course(m, 10.35, .34, .1, DARK)
    course(m, 14.45, .3, .14, DARK, True)
    course(m, 14.75, .3, .27, CARVED, True)
    course(m, 15.05, .15, .38, COPPER, True)


def roof(m):
    low = [(-X-.32, -Y-.58), (X+.32, -Y-.58), (X+.32, Y+.58), (-X-.32, Y+.58)]
    run = (PEAK-17)/PITCH
    mid = [(RIDGE_X-run, RIDGE_S-run), (RIDGE_X+run, RIDGE_S-run),
           (RIDGE_X+run, RIDGE_N+run), (RIDGE_X-run, RIDGE_N+run)]
    m.sides(low, EAVE, mid, 17, TILE)
    a, b, c, d = [(*p, 17) for p in mid]
    s, n = (RIDGE_X, RIDGE_S, PEAK), (RIDGE_X, RIDGE_N, PEAK)
    m.tri(a, b, s, TILE)
    m.quad(b, c, n, s, TILE)
    m.tri(c, d, n, TILE)
    m.quad(d, a, s, n, TILE)
    if m.detail:
        m.beam(s, n, .15, RIDGE, 5)
        for p, q in ((a, s), (b, s), (c, n), (d, n)):
            m.beam(p, q, .1, RIDGE, 4)
    for x, y in TURRETS:
        sign = 1 if x > 0 else -1
        m.lathe(x, y, [(3.33, 15.2), (2.15, 16.25), (1.05, 17.85), (0, 19.15)], TILE,
                24 if m.detail else 12)
        # A level saddle ties each cone to the main slope.
        end = RIDGE_X+sign*(PEAK-18.65)/PITCH
        foot = RIDGE_X+sign*(PEAK-15.9)/PITCH
        for side in (-1, 1):
            p = [(x, y+side*2.55, 15.9), (x, y, 18.65), (end, y, 18.65), (foot, y+side*2.55, 15.9)]
            m.quad(*(p if side*sign < 0 else p[::-1]), TILE)
        if m.detail:
            m.column(x, y, 19.0, .16, .4, RIDGE, 6, .05)


def dormer(m, out, start, lateral, half, front, n, key):
    """Low hipped dormer. Front distance is measured from the building centre."""
    ox, oy = out
    eave, slope = 19.2, .5

    def p(d, l, z):
        return (ox*d-oy*(lateral+l), oy*d+ox*(lateral+l), z)

    def main_at(d):
        return PEAK-PITCH*(d-start)

    def meets(z):
        return start+(PEAK-z)/PITCH
    base = main_at(front)-.15
    a, b = p(front, -half, 0)[:2], p(front, half, 0)[:2]
    w = m.wall(a, b)
    w.panel(half, base, 2*half, eave-base, DARK, 0)
    back = meets(eave)
    m.tri(p(front, half, base), p(back, half, eave), p(front, half, eave), DARK)
    m.tri(p(back, -half, eave), p(front, -half, base), p(front, -half, eave), DARK)
    # Overhanging tile hip, cut where its planes meet the main roof.
    f, k = front+.3, half+.3
    cut = (eave+slope*f-PEAK-PITCH*start)/(slope-PITCH)
    run = min(k, f-cut)
    top, inner = eave+slope*run, k-run
    c, d = p(f, -k, eave), p(f, k, eave)
    e, g = p(f-run, inner, top), p(f-run, -inner, top)
    if inner > .01:
        m.quad(c, d, e, g, TILE)
    else:
        m.tri(c, d, e, TILE)
    q = p(meets(top), inner, top)
    r = p(meets(top), -inner, top)
    m.quad(d, p(back, k, eave), q, e, TILE)
    m.quad(p(back, -k, eave), c, g, r, TILE)
    m.quad(d, c, p(back, -k, eave), p(back, k, eave), DARK)
    step = (2*half-.4)/n
    z = eave-1.32
    if m.detail:
        w.box(half, z-.16, 2*half, .22, .13, SILL)
        w.box(half, eave-.13, 2*k, .2, .12, COPPER, .24)
        for i in range(n):
            s = .2+(i+.5)*step
            w.panel(s, z, step*.8, 1.12, ROOM if occupied(*key, i) else PANE, .05)
            w.panel(s, z+.62, step*.8, .07, SASH, .08)
            w.panel(s, z, .06, 1.12, SASH, .08)
    else:
        w.panel(half, z, 2*half-.4, 1.12, PANE, .05)
        for i in range(n):
            if occupied(*key, i):
                w.panel(.2+(i+.5)*step, z, step*.8, 1.12, ROOM, .1)


def chimney(m, x, y):
    m.box(x, y, 21, 3.3, 2.5, 4.75, BRICK, bottom=False)
    m.box(x, y, 25.75, 3.5, 2.7, .28, DARK, top="ddd9d0")
    if m.detail:
        m.box(x, y, 22.2, 3.42, 2.62, 1.0, metal("c9cbc6"), top=False, bottom=False)
        for w in m.walls(rectangle(x, y, 3.3, 2.5)):
            n = 5 if w.length > 3 else 4
            for i in range(n+1):
                w.box(.12+(w.length-.24)*i/n, 23.2, .22, .16, 2.55, DARK)
            w.panel(w.length/2, 24.35, 1.1, .62, CARVED, .1)


def porch(m, w, s):
    r = 2.5
    spring = 3.05
    n = 16 if m.detail else 8
    for i in range(n):
        a, b = pi-pi*i/n, pi-pi*(i+1)/n
        p, q = s+r*cos(a), s+r*cos(b)
        m.quad(w.pt(p, spring+r*sin(a)), w.pt(q, spring+r*sin(b)),
               w.pt(q, 6.2), w.pt(p, 6.2), BRICK)
    archway(w, s, spring, r, .55, 1.7, DARK, DARK, .07, n)
    if m.detail:
        archway(w, s, spring, r+.6, .16, .1, CARVED, CARVED, .1, n)
        archway(w, s, spring, 1.75, .7, .8, BRICK, DARK, -.85, n)
        for side in (-1, 1):
            w.box(s+side*2.12, 1.1, .74, .8, 1.95, BRICK, -1.25)
            w.box(s+side*2.82, 2.55, .72, .5, .55, STONE, .15)
            w.box(s+side*2.12, 2.8, .78, .84, .25, STONE, -1.25)
    w.arch(s, 1.1, 3.5, 3.7, DOOR, -1.62, n)
    if m.detail:
        w.panel(s, 1.1, .07, 3.6, "2b2d28", -1.58)
        for side in (-1, 1):
            for z in (1.95, 3.05):
                w.panel(s+side*.85, z, 1.35, .1, "2b2d28", -1.58)
    # Stone landing inside the arch and a broad flight below it.
    w.box(s, -.6, 2*r, 1.75, 1.7, STEP, -.85)
    count = 6 if m.detail else 3
    for i in range(count):
        t = (i+1)/count
        w.box(s, -.6, 5.0+2.4*t, 2.25*t, .6+1.1*(1-t)+.12, STEP, 1.125*t)
    m.light(*w.xy(s, 1.0), 4.3, 7, "ffb765")


def west(m):
    w = m.wall((-X, Y), (-X, -Y))
    s = Y-AXIS
    porch(m, w, s)
    # Two-storey carved bay over the arch, then its broad gable.
    w.box(s, 6.45, 8.8, .9, EAVE-6.45, BRICK)
    w.box(s, 6.2, 9.1, 1.1, .3, CARVED)
    w.box(s, 7.05, 8.95, 1.04, .13, SILL)
    w.box(s, 10.35, 8.95, 1.05, .34, DARK)
    w.box(s, 14.45, 9.1, 1.2, .3, DARK)
    w.box(s, 14.75, 9.3, 1.46, .3, CARVED)
    w.box(s, 15.05, 9.5, 1.64, .15, COPPER)
    for c, width in ((-3.2, 1.6), (0, 4.4), (3.2, 1.6)):
        w.panel(s+c, 6.56, width, .46, CARVED, .53)
    for k, (z, h, wide) in enumerate(((7.3, 2.35, .86), (11.55, 1.75, .86))):
        bank(w, s, z, h, wide, 5, 1.03, (1, k), .45)
    if m.detail:
        for i in range(5):
            w.panel(s+(i-2)*1.03, 10.85, .72, .42, CARVED, .49)
    gable(m)
    for k, (z, h, wide) in enumerate(FLOORS):
        n = 4 if k == 2 else 3
        pitch = 1.38 if k == 2 else 1.72
        for j, y in enumerate((7.85, -7.2)):
            bank(w, Y-y, z, h, wide, n, pitch, (2, k, j))
            if k == 0:
                cellar(w, Y-y, 3, 1.72)
        ends(w, k, z, h, wide, lambda y: Y-y, 3)


def ends(w, k, z, h, wide, at, key):
    """The end bays, with a separate narrow opening beside each corner."""
    for j, y in enumerate((20.95, -20.65)):
        sign = 1 if y > 0 else -1
        n = 5 if k == 2 else 4
        bank(w, at(y-sign*.35), z, h, wide, n, 1.3 if k == 2 else 1.52, (key, k, j))
        if k == 2:
            bank(w, at(sign*25.25), z, h, .62, 2, .86, (key+4, k, j))
        else:
            bank(w, at(sign*25.35), z, h, .85, 1, 1.2, (key+4, k, j))
        if k == 0:
            cellar(w, at(y-sign*.35), 4, 1.52)


def gable(m):
    face, half, top = -X-.78, 4.75, 18.05
    y0, y1 = AXIS-half, AXIS+half
    behind = RIDGE_X-(PEAK-top)/PITCH
    p, q = (face, AXIS, top), (behind, AXIS, top)
    m.quad((face, y1, EAVE), p, q, (-X-.3, y1, EAVE), TILE)
    m.quad(p, (face, y0, EAVE), (-X-.3, y0, EAVE), q, TILE)
    w = m.wall((face+.05, y1), (face+.05, y0))
    m.tri(w.pt(0, EAVE), w.pt(2*half, EAVE), w.pt(half, top), DARK)
    m.tri(w.pt(1.1, EAVE+.22, .06), w.pt(2*half-1.1, EAVE+.22, .06),
          w.pt(half, top-.52, .06), CARVED)
    m.rail([w.pt(0, EAVE+.03, .06), w.pt(half, top+.03, .06), w.pt(2*half, EAVE+.03, .06)],
           .16, SILL, 5)
    if m.detail:
        m.beam(p, q, .12, RIDGE, 4)
        m.dome(face+.1, AXIS, top, .2, .4, RIDGE, 6, 3)


def east(m):
    w = m.wall((X, -Y), (X, Y))
    s = Y+AXIS
    # Shallow swelling above the door.
    w.box(s, 6.5, 8.2, .3, 7.9, BRICK, 0)
    w.box(s, 6.2, 8.6, .5, .32, CARVED)
    w.box(s, 10.35, 8.3, .5, .34, DARK)
    w.panel(s, 9.75+.05, 4.2, .5, CARVED, .2)
    bank(w, s, 7.1, 2.1, .9, 5, 1.16, (8, 0), .15)
    bank(w, s, 11.35, 1.95, .9, 5, 1.16, (8, 1), .15)
    for side in (-1, 1):
        w.box(s+side*1.62, 1.05, .56, .6, 3.5, DARK, .15)
        w.panel(s+side*3.0, 3.75, 1.5, .55, PANE, .05)
        w.panel(s+side*3.0, 2.95, 1.5, .55, CARVED, .05)
    w.box(s, 4.5, 4.2, .75, .35, SILL, .2)
    pediment(w, s, 4.87, 4.4, 1.1, CARVED, SILL, .55)
    # Copper slopes close the little gable back to the wall.
    for side in (-1, 1):
        q = [w.pt(s+side*2.25, 4.87, .6), w.pt(s, 5.99, .6), w.pt(s, 5.99, 0), w.pt(s+side*2.25, 4.87, 0)]
        m.quad(*(q if side > 0 else q[::-1]), COPPER)
    w.panel(s, 1.1, 2.7, 3.4, DOOR, .06)
    if m.detail:
        w.panel(s, 1.1, .07, 3.4, "2b2d28", .09)
    count = 6 if m.detail else 3
    for i in range(count):
        t = (i+1)/count
        w.box(s, -.6, 3.5+1.2*t, .5+1.9*t, .6+1.1*(1-t)+.12, STEP, .25+.95*t)
    m.light(*w.xy(s, 1.5), 4.1, 5, "ffb765")
    for k, (z, h, wide) in enumerate(FLOORS):
        n = 4 if k == 2 else 3
        pitch = 1.38 if k == 2 else 1.72
        for j, y in enumerate((7.85, -7.2)):
            bank(w, Y+y, z, h, wide, n, pitch, (9, k, j))
            if k == 0:
                cellar(w, Y+y, 3, 1.72)
        ends(w, k, z, h, wide, lambda y: Y+y, 10)


def short_walls(m):
    # The plainer end elevations follow the 1879 description of the design.
    south = m.wall((-X, -Y), (X, -Y))
    north = m.wall((X, Y), (-X, Y))
    for k, (z, h, wide) in enumerate(FLOORS):
        for j in (-1, 0, 1):
            bank(south, X+j*7.0, z, h, wide, 3, 1.6, (14, k, j+1))
            if k == 0:
                cellar(south, X+j*7.0, 3, 1.6)
        bank(north, X, z, h, wide, 3, 1.6, (15, k))


def bays(m):
    """Six lights turn around every round bay on every floor."""
    for i, (x, y) in enumerate(TURRETS):
        facing = 0 if x > 0 else pi
        for j in range(6):
            a = facing+radians((j-2.5)*22)
            cx, cy = x+R*cos(a), y+R*sin(a)
            w = m.wall((cx+.6*sin(a), cy-.6*cos(a)), (cx-.6*sin(a), cy+.6*cos(a)))
            for k, (z, h, _) in enumerate(FLOORS):
                paint = ROOM if occupied(20, i, j, k) else PANE
                w.panel(.6, z, .76, h, paint, .05)
                if m.detail:
                    w.panel(.6, z+h*.6, .76, .09, SASH, .08)
                    w.panel(.6, z+h, 1.13, .34, DARK, .045)
                    w.panel(.6-.56, z+h-.12, .24, .5, STONE, .075)
                    w.box(.6, z-.2, 1.2, .2, .16, SILL)
            if m.detail and j % 2:
                w.panel(.6, 13.85, .7, .38, CARVED, .04)


def bases(m):
    """Battered brick base below the first floor, open at both entrances."""
    for w, s, gap in ((m.wall((-X, Y), (-X, -Y)), Y-AXIS, 3.75),
                      (m.wall((X, -Y), (X, Y)), Y+AXIS, 2.4)):
        for a, b in ((0, s-gap), (s+gap, 2*Y)):
            w.box((a+b)/2, -1.2, b-a, .22, 2.75, DARK)
            w.box((a+b)/2, 1.55, b-a, .3, .16, SILL)
    for y in (-Y, Y):
        m.box(0, y, -1.2, 2*X+.22, .22, 2.75, DARK, bottom=False)
        m.box(0, y, 1.55, 2*X+.3, .3, .16, SILL)
    for x, y in TURRETS:
        n = 24 if m.detail else 12
        m.column(x, y, -1.2, R+.14, 2.75, DARK, n, cap=False)
        m.column(x, y, 1.55, R+.18, .16, SILL, n)


def ornament(m):
    """Small carved blocks in the frieze and a dentil rhythm below the gutter."""
    for w in m.walls(rectangle(0, 0, 2*X, 2*Y)):
        n = round(w.length/2.1)
        for i in range(n):
            w.panel((i+.5)*w.length/n, 13.88, .78, .36, CARVED, .04)
        n = round(w.length/.56)
        for i in range(n):
            w.panel((i+.5)*w.length/n, 14.48, .26, .24, REVEAL, .17)
    for x, y in TURRETS:
        sign = 1 if x > 0 else -1
        inward = -1 if y > 0 else 1
        px, py = sign*(X+.2), y+inward*3.3
        m.beam((px, py, -.2), (px, py, 14.9), .09, COPPER, 5)
        m.box(px, py, 13.0, .34, .4, .5, COPPER)


def build(m):
    shell(m)
    bases(m)
    roof(m)
    west(m)
    east(m)
    short_walls(m)
    bays(m)
    # Outward direction, ridge start, lateral centre, half width, front, windows.
    dormer(m, (-1, 0), -RIDGE_X, -7.95, 2.75, 8.05, 4, (30, 0))
    dormer(m, (-1, 0), -RIDGE_X, 7.3, 2.75, 8.05, 4, (30, 1))
    dormer(m, (1, 0), RIDGE_X, .35, 10.4, 9.05, 13, (30, 2))
    dormer(m, (0, 1), RIDGE_N, -.6, 2.75, 24.6, 4, (30, 3))
    dormer(m, (0, -1), -RIDGE_S, .7, 2.75, 24.05, 4, (30, 4))
    chimney(m, .5, 12.35)
    chimney(m, .5, -11.6)
    if m.detail:
        ornament(m)
