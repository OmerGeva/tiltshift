"""Alfred Waterhouse's Natural History Museum. Cromwell Road is on negative Y."""
from math import cos, sin, pi, tau

from art import ashlar, brass, brick, circle, glass, metal, rectangle, shingle, warm

PLACE = dict(
    name="Natural History Museum",
    at=[-0.17634463, 51.49584652],
    angle=7.0,
    group="attraction",
    view=[0, 12, 14, 17.45, 60, 18],
    detail=70,
    replace=[[(-103, 13.6), (-16.4, 13.6), (-16.4, 6.8), (16.4, 6.8), (16.4, 13.6), (103, 13.6),
              (103, 35), (78, 35), (78, 93), (-77.5, 93), (-77.5, 35), (-103, 35)]],
    lot=dict(
        ground=[(-104, 12.85), (-26, 12.85), (-26, -5.5), (26, -5.5), (26, 12.85), (104, 12.85),
                (104, 36), (79, 36), (79, 94), (-78.5, 94), (-78.5, 36), (-104, 36)],
        surface="plaza",
    ),
)

BUFF = ashlar("d3b48b")
PALE = ashlar("e2c8a0")
DEEP = ashlar("b18f69")
BLUE = ashlar("8f9ca5")
SHADE = "8a6d50"
SLATE = shingle("4b515b")
DARK_SLATE = shingle("42464e")
LEAD = metal("8f989e")
FLAT = "7b7d7c"
IRON = metal("39434c")
GILT = brass("c99b43")
PANE = glass("35424d")
SKY = glass("6f828c")
STOCK = brick("a58d6c")
SOOT = brick("7c7063")
STEP = "c3b7a2"

FLOOR = 3.0        # entrance floor over the sunken grounds
CORNICE = 15.6
WINGS = 11         # bays in each front range
TOWER_X, TOWER_Y, TOWER_W = 11.35, 12.15, 9.9


def occupied(*key):
    """A few rooms stay lit. The choice is identical at both levels."""
    v = 17
    for k in key:
        v = (v*31+int(k)*13+7) % 101
    return v % 7 == 0


def pane(*key):
    return warm("59564f") if occupied(*key) else PANE


def arches(m, f, s, z, width, h, count, gap, out, *key):
    """A row of round-headed lights centred at s."""
    pitch = width+gap
    for i in range(count):
        f.arch(s+(i-(count-1)/2)*pitch, z, width, h, pane(*key, i//2), out, 8 if m.detail else 2)


def hood(m, f, s, z, width, h, out=.12):
    """Banded archivolt with a shaded reveal."""
    n = 12 if m.detail else 4
    if not m.detail:
        f.arch(s, z, width-.5, h-.25, SHADE, out, n)
        return
    r, r2, c = width/2, width/2-.55, z+h-width/2
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        f.model.quad(f.pt(s+r2*cos(a), c+r2*sin(a), out+.12), f.pt(s+r*cos(a), c+r*sin(a), out+.12),
                     f.pt(s+r*cos(b), c+r*sin(b), out+.12), f.pt(s+r2*cos(b), c+r2*sin(b), out+.12),
                     BLUE if i % 2 else PALE)
    f.arch(s, z, r2*2+.02, h-.55, SHADE, out, n)
    for side in (-1, 1):
        f.box(s+side*(r-.28), z, .5, .3, h-r, PALE, out+.02)


def great_window(m, f, s, z, h, *key, width=4.3):
    """Two lancets below a round light, under one large arch."""
    hood(m, f, s, z, width, h)
    arches(m, f, s, z+.35, 1.16, h*.64, 2, .36, .22, *key)
    if m.detail:
        x, zz, r = s, z+h*.79, .5
        ring = [f.pt(x+r*cos(tau*i/10), zz+r*sin(tau*i/10), .23) for i in range(10)]
        for i in range(1, 9):
            m.tri(ring[0], ring[i], ring[i+1], PANE)
        f.box(s, z-.25, width-.5, .5, .25, PALE, .1)


def stripes(f, levels, out=.05, margin=0):
    for z in levels:
        f.panel(f.length/2, z, f.length-2*margin, .34, BLUE, out)


def course(f, z, h=.35, depth=.7, tint=PALE):
    f.box(f.length/2, z, f.length+.3, depth, h, tint)


def belts(m, x, y, w, d, levels):
    """The distant version wraps each course around the block in one piece."""
    for z, h, out in levels:
        m.box(x, y, z, w+out, d+out, h, PALE)


def corbels(m, f, z, pitch=.95):
    if m.detail:
        n = max(2, round(f.length/pitch))
        for i in range(n):
            f.panel((i+.5)*f.length/n, z, .42, .62, DEEP, .07)


def gablet(m, f, s, z, width, wall, peak, back, *key, lights=2):
    """Gabled dormer flush with the wall, with a small roof behind."""
    h = width/2
    a, b, c = f.pt(s-h, z+wall, .08), f.pt(s+h, z+wall, .08), f.pt(s, z+peak, .08)
    f.panel(s, z, width, wall, BUFF, .08)
    m.tri(a, b, c, PALE)
    ra, rb, rc = f.pt(s-h, z+wall, -back), f.pt(s+h, z+wall, -back), f.pt(s, z+peak, -back)
    m.quad(b, rb, rc, c, SLATE)
    m.quad(a, c, rc, ra, SLATE)
    if m.detail or width > 4:
        m.quad(f.pt(s+h, z, .08), f.pt(s+h, z, -back), rb, b, BUFF)
        m.quad(f.pt(s-h, z, -back), f.pt(s-h, z, .08), a, ra, BUFF)
    arches(m, f, s, z+.35, .72, wall-.35, lights, .3, .2, *key)
    if m.detail:
        m.beam(f.pt(s-h-.12, z+wall-.1, .15), f.pt(s, z+peak+.05, .15), .13, PALE, 4)
        m.beam(f.pt(s+h+.12, z+wall-.1, .15), f.pt(s, z+peak+.05, .15), .13, PALE, 4)


def balustrade(m, f, z, h=1.05, inset=0):
    f.box(f.length/2, z+h-.22, f.length-2*inset, .35, .22, PALE)
    if m.detail:
        n = round((f.length-2*inset)/.62)
        for i in range(n):
            f.box(inset+(i+.5)*(f.length-2*inset)/n, z, .22, .2, h-.22, BUFF)
    else:
        f.panel(f.length/2, z, f.length-2*inset, h-.22, DEEP, 0)


def spirelet(m, x, y, z, w, wall, peak):
    m.box(x, y, z, w, w, wall, BUFF, top=False, bottom=False)
    if m.detail:
        m.box(x, y, z+wall-.05, w+.35, w+.35, .25, PALE, bottom=False)
        for f in m.walls(rectangle(x, y, w, w)):
            arches(m, f, w/2, z+wall*.3, .34, wall*.5, 2, .22, .05, 1)
    base = rectangle(x, y, w+.1, w+.1)
    for a, b in zip(base, base[1:]+base[:1]):
        m.tri((*a, z+wall+.15), (*b, z+wall+.15), (x, y, z+peak), PALE)


def cresting(m, a, b, z):
    """Iron ridge rail."""
    m.wire((*a, z+.75), (*b, z+.75), .06, IRON)
    if m.detail:
        n = max(2, round(((a[0]-b[0])**2+(a[1]-b[1])**2)**.5/1.6))
        for i in range(n+1):
            t = i/n
            x, y = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
            m.wire((x, y, z), (x, y, z+1.05), .045, IRON)


def front_range(m, side):
    x0, x1 = (16.3, 87.4) if side > 0 else (-87.4, -16.3)
    y0, ridge, y1 = 15.6, 24.1, 32.6
    f = m.wall((x0, y0), (x1, y0))
    back = m.wall((x1, y1), (x0, y1))
    f.panel(f.length/2, 0, f.length, CORNICE+.6, BUFF, 0)
    back.panel(f.length/2, 0, f.length, CORNICE+.6, STOCK, 0)
    course(f, FLOOR-.2, .4, .9)
    course(f, 9, .32, .55)
    course(f, CORNICE, .55, 1.0)
    corbels(m, f, CORNICE-.72)
    stripes(f, (4.6, 6.5, 10.4, 12.2, 13.9) if m.detail else (5.4, 11.3, 13.9))
    pitch = f.length/WINGS
    for i in range(WINGS):
        s = (i+.5)*pitch
        k = i+(20 if side > 0 else 0)
        if m.detail:
            for d in (-.85, .85):
                f.panel(s+d, .8, 1.05, 1.35, PANE, .08)
            f.panel(s, 3.55, 3.7, 5.0, PALE, .09)
        if m.detail:
            arches(m, f, s, 3.95, 1.25, 4.0, 2, .4, .18, 1, k)
        else:
            for d in (-.825, .825):
                f.panel(s+d, 3.95, 1.25, 3.75, pane(1, k, 0), .18)
        great_window(m, f, s, 9.55, 5.1, 2, k)
        gablet(m, f, s, CORNICE+.5, 3.1, 2.55, 4.35, 3.2, 3, k)
        # Piers divide the bays. Beasts perch on them as plain blocks.
        edge = i*pitch
        if i and not m.detail:
            f.panel(edge, 0, .78, CORNICE, PALE, .12)
        elif i:
            f.box(edge, 0, .78, .55, CORNICE, BUFF, .05)
            if m.detail:
                f.panel(edge, 3.2, .16, CORNICE-3.5, IRON, .4)
                for z in (4.6, 6.5, 10.4, 12.2, 13.9):
                    f.panel(edge, z, .78, .34, BLUE, .36)
                f.box(edge, CORNICE+.55, .5, .8, 1.35, DEEP, .15)
        if m.detail:
            for z in (4.4, 10.4):
                back.panel(s, z, 1.7, 3.2, pane(4, k, z), .08)
    top = 23
    eave = CORNICE+.5
    m.quad((x0, y0, eave), (x1, y0, eave), (x1, ridge, top), (x0, ridge, top), SLATE)
    m.quad((x1, y1, eave), (x0, y1, eave), (x0, ridge, top), (x1, ridge, top), SLATE)
    m.box((x0+x1)/2, ridge, top-.12, x1-x0, .7, .22, LEAD, bottom=False)
    cresting(m, (x0, ridge), (x1, ridge), top)
    # Roof lights along the north slope, seen in the aerial view.
    slope = (top-eave)/(y1-ridge)
    n = 14
    for i in range(n):
        a = x0+(i+.2)*(x1-x0)/n
        b = x0+(i+.8)*(x1-x0)/n
        u, v = ridge+1.1, ridge+3.0
        m.quad((b, v, top-slope*(v-ridge)+.16), (a, v, top-slope*(v-ridge)+.16),
               (a, u, top-slope*(u-ridge)+.16), (b, u, top-slope*(u-ridge)+.16), SKY)


def pavilion(m, side):
    x, y, w, d = side*95.15, 24.35, 15.5, 21.1
    ring = rectangle(x, y, w, d)
    m.prism(ring, 0, 22, BUFF, cap=SLATE)
    if not m.detail:
        belts(m, x, y, w, d, ((CORNICE, .4, .7), (21.7, .6, 1.0)))
    for j, f in enumerate(m.walls(ring)):
        if m.detail:
            for z, h, out in ((FLOOR-.2, .4, .9), (9, .32, .55), (CORNICE, .4, .7), (21.7, .6, 1.0)):
                course(f, z, h, out)
        corbels(m, f, 20.98)
        stripes(f, (4.6, 6.5, 10.4, 12.2, 13.9, 17.5) if m.detail else (5.4, 11.3, 13.9))
        if m.detail:
            for s in (1.1, f.length-1.1):
                f.box(s, 0, 2.2, .7, 22, BUFF, .1, top=False)
        inner = (j == 1 and side < 0) or (j == 3 and side > 0)
        if inner:
            continue
        # The rear faces were left plainer when the return fronts were omitted.
        bays = 2 if j in (0, 2) else 3
        for i in range(bays):
            s = 2.2+(i+.5)*(f.length-4.4)/bays
            if j != 2:
                great_window(m, f, s, 9.55, 5.1, 5, side+1, j, i)
                arches(m, f, s, 3.95, 1.25, 4.0, 2, .4, .18, 6, side+1, j, i)
        n = 5 if j in (0, 2) else 7
        arches(m, f, f.length/2, 17.1, 1.15, 3.5, n, .75, .16, 7, side+1, j)
        if m.detail:
            for i in range(n+1):
                f.box(f.length/2+(i-n/2)*1.9, 16.6, .32, .35, 3.0, PALE, .1)
    for a in (-1, 1):
        for b in (-1, 1):
            spirelet(m, x+a*(w/2-1.15), y+b*(d/2-1.15), 22.2, 2.2, 3.4, 7.0)
    # A chamfered attic turns the square block into the banded slate roof.
    def lozenge(hx, hy, cut):
        return [(x+u, y+v) for u, v in ((-hx+cut, -hy), (hx-cut, -hy), (hx, -hy+cut), (hx, hy-cut),
                                       (hx-cut, hy), (-hx+cut, hy), (-hx, hy-cut), (-hx, -hy+cut))]
    base = lozenge(6.3, 8.1, 3.1)
    m.prism(base, 22, 26.8, BUFF, cap=False)
    for j, f in enumerate(m.walls(base)):
        if m.detail:
            course(f, 26.4, .4, .5)
        if j % 2 == 0:
            gablet(m, f, f.length/2, 22, 5.0, 4.7, 8.0, 2.2, 8, side+1, j)
        elif m.detail:
            arches(m, f, f.length/2, 23.3, .7, 2.3, 2, .4, .07, 9, side+1, j)
    def ringat(t):
        return lozenge(6.3-5.1*t, 8.1-5.1*t, 3.1-2.6*t)
    # Stone and lead bands step around the hipped slopes.
    marks = [0, .24, .3, .48, .54, .72, .78, 1] if m.detail else [0, .24, .32, .7, .8, 1]
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        m.prism(ringat(a), 26.8+9.4*a, 26.8+9.4*b, LEAD if i % 2 else SLATE, cap=False, roof=ringat(b))
    top = ringat(1)
    m.cap(top, 36.2, SLATE)
    cresting(m, (x, y-2.9), (x, y+2.9), 36.2)
    for v in (-2.9, 2.9):
        m.beam((x, y+v, 36.2), (x, y+v, 39.2), .1, IRON, 4, .04)
    # Clustered four-shaft stacks.
    for a in (-1, 1):
        for b in (-1, 1):
            cx, cy = x+a*6.0, y+b*4.2
            if m.detail:
                m.box(cx, cy, 22, 1.5, 1.5, 5, BUFF, bottom=False)
                for u in (-.36, .36):
                    for v in (-.36, .36):
                        m.column(cx+u, cy+v, 27, .31, 3.7, PALE, 6)
            else:
                m.box(cx, cy, 22, 1.35, 1.35, 8.7, BUFF, bottom=False)


def entrance_tower(m, side):
    x, y, w = side*TOWER_X, TOWER_Y, TOWER_W
    ring = rectangle(x, y, w, w+.4)
    m.prism(ring, 0, 35.9, BUFF, cap=SLATE)
    if not m.detail:
        belts(m, x, y, w, w+.4, ((17.5, .42, .7), (26.7, .42, .7), (35.4, .55, 1.1)))
    for j, f in enumerate(m.walls(ring)):
        c = f.length/2
        if m.detail:
            for z, h, d in ((FLOOR-.2, .45, 1.0), (9, .35, .6), (17.5, .42, .7), (26.7, .42, .7), (35.4, .55, 1.1)):
                course(f, z, h, d)
            for s in (1.05, f.length-1.05):
                f.box(s, 0, 2.1, .6, 35.4, BUFF, .1, top=False)
        stripes(f, (4.6, 6.5, 10.6, 12.4, 14.2, 19.4, 21.3, 28.4, 30.3, 32.2) if m.detail else (5.4, 12.4, 20.4, 30.3))
        corbels(m, f, 34.65)
        inward = (j == 1 and side < 0) or (j == 3 and side > 0)
        if j == 0:
            arches(m, f, c, 3.95, 1.25, 4.2, 2, .45, .18, 10, side+1)
            great_window(m, f, c, 10.3, 6.2, 11, side+1, width=5.0)
        if not inward or m.detail:
            if j != 2:
                f.box(c, 18.1, 4.8, .9, .9, PALE, .2)
            arches(m, f, c, 19.1, 1.05, 3.0, 2, .65, .16, 12, side+1, j)
            if m.detail:
                arches(m, f, c, 23.7, .56, 1.9, 6, .42, .16, 13, side+1, j)
            else:
                f.panel(c, 23.8, 5.4, 1.6, SHADE, .16)
        if m.detail:
            for i in (-1, 0, 1):
                f.arch(c+i*1.95, 27.9, 1.8, 6.1, SHADE, .1, 8)
        arches(m, f, c, 28.2, 1.12, 5.3, 3, .83, .2, 14, side+1, j)
        balustrade(m, f, 35.95, 1.1, 2)
    for a in (-1, 1):
        for b in (-1, 1):
            spirelet(m, x+a*(w/2-.95), y+b*(w/2-.75), 35.95, 1.95, 3.1, 6.0)
    phase = pi/8
    m.prism(circle(x, y, 4.35, 8, phase), 35.9, 45.4, BUFF, cap=False)
    m.prism(circle(x, y, 4.75, 8, phase), 44.7, 45.6, PALE, cap=SLATE)
    for j, f in enumerate(m.walls(circle(x, y, 4.35, 8, phase))):
        if m.detail:
            arches(m, f, f.length/2, 38.7, .85, 4.7, 2, .35, .1, 15, side+1, j)
        else:
            arches(m, f, f.length/2, 38.7, 1.75, 4.7, 1, 0, .1, 15, side+1, j)
        if m.detail:
            stripes(f, (37.6,), .06)
    for px, py in circle(x, y, 4.4, 8, phase):
        if m.detail:
            m.column(px, py, 37.2, .34, 8.4, PALE, 6, cap=False)
        m.column(px, py, 45.6, .4, 2.5, PALE, 6 if m.detail else 3, 0)
    profile = [(4.15, 45.6), (3.45, 47.2), (3.2, 47.75), (2.5, 49.4), (2.25, 49.95), (1.55, 51.7), (1.35, 52.2), (.5, 54.6)]
    if not m.detail:
        profile = profile[:3]+profile[5:]
    for i, ((r, z), (q, zz)) in enumerate(zip(profile, profile[1:])):
        m.column(x, y, z, r, zz-z, LEAD if i % 2 else SLATE, 8, q, False, phase)
    m.column(x, y, 54.6, .62, .4, LEAD, 8, .3)
    m.beam((x, y, 54.9), (x, y, 58.5), .14, IRON, 5, .05)
    m.ellipsoid(x, y, 57.1, .42, .42, .55, GILT, *((6, 3) if m.detail else (4, 2)))
    m.light(x, y-w/2-1.4, 5, 7, "ffd19a")


def portal(m):
    """The deeply recessed main doorway, drawn as receding arches."""
    x, front = 6.45, 8.0
    f = m.wall((-x, front), (x, front))
    c, spring, r0 = x, 9.7, 5.75
    orders = 6 if m.detail else 2
    n = 16 if m.detail else 6
    step, depth = 2.7/orders, 4.2/orders
    # Wall around the opening.
    top = 17.5
    for lo, hi in ((0, c-r0), (c+r0, 2*x)):
        m.quad(f.pt(lo, 0), f.pt(hi, 0), f.pt(hi, spring), f.pt(lo, spring), BUFF)
    def arc(r, i, out):
        a = pi-pi*i/n
        return f.pt(c+r*cos(a), spring+r*sin(a), out)
    for i in range(n):
        p, q = arc(r0, i, 0), arc(r0, i+1, 0)
        m.quad(p, q, (q[0], q[1], top), (p[0], p[1], top), BUFF)
    for lo, hi in ((0, c-r0), (c+r0, 2*x)):
        m.quad(f.pt(lo, spring), f.pt(hi, spring), f.pt(hi, top), f.pt(lo, top), BUFF)
    for k in range(orders):
        r, q = r0-k*step, r0-(k+1)*step
        a, b = -k*depth, -(k+1)*depth
        tint, face = (PALE, BLUE) if k % 2 else (DEEP, PALE)
        for i in range(n):
            m.quad(arc(r, i, b), arc(r, i+1, b), arc(r, i+1, a), arc(r, i, a), tint)
            m.quad(arc(q, i, b), arc(q, i+1, b), arc(r, i+1, b), arc(r, i, b), face)
        for d in (-1, 1):
            u, v = c+d*r, c+d*q
            if d < 0:
                m.quad(f.pt(u, FLOOR, a), f.pt(u, FLOOR, b), f.pt(u, spring, b), f.pt(u, spring, a), DEEP)
            else:
                m.quad(f.pt(u, FLOOR, b), f.pt(u, FLOOR, a), f.pt(u, spring, a), f.pt(u, spring, b), DEEP)
            f.panel((u+v)/2, FLOOR, abs(u-v), spring-FLOOR, BUFF, b)
            if m.detail:
                px, py = f.xy(c+d*(r-.12), b+.24)
                m.column(px, py, FLOOR, .19, spring-FLOOR, PALE, 6, cap=False)
                f.box(c+d*(r-.12), spring-.35, .5, .5, .35, PALE, b+.24)
    inner = r0-orders*step
    f.arch(c, FLOOR, 2*inner, spring-FLOOR+inner, BUFF, -4.2, n)
    for d in (-1, 1):
        f.arch(c+d*1.35, FLOOR, 2.0, 4.5, PALE, -4.1, 10 if m.detail else 5)
        f.arch(c+d*1.35, FLOOR, 1.5, 4.1, warm("9a7550"), -4.0, 8 if m.detail else 5)
    arches(m, f, c, 8.55, .55, 2.0, 5, .28, -4.05, 1)
    m.box(0, front+2, FLOOR-.35, 2*r0, 4.6, .35, STEP, bottom=False)
    # Two storeys and a gable over the arch.
    f.panel(c, top, 2*x, 23.6-top, BUFF, 0)
    m.tri(f.pt(0, 23.6), f.pt(2*x, 23.6), f.pt(c, 31), BUFF)
    course(f, 17.1, .5, .9)
    if m.detail:
        course(f, 22.9, .3, .45)
    balustrade(m, f, 17.7, .95)
    stripes(f, (19.6, 21.2), .05)
    if m.detail:
        for i in range(12):
            t = (i+.5)/12
            for d in (-1, 1):
                f.box(c+d*x*t, 31-7.4*t-1.15, .35, .3, .55, PALE, .08)
    for i, s in enumerate((-4.2, 0, 4.2)):
        arches(m, f, c+s, 18.9, 1.0, 3.0, 2, .6, .14, 16, i)
    if m.detail:
        f.arch(c, 23.3, 4.5, 5.0, PALE, .1, 12)
        f.arch(c, 23.3, 3.8, 4.6, SHADE, .17, 12)
    f.arch(c, 24.0, .95, 3.4, PANE, .24, 8 if m.detail else 4)
    for d in (-1, 1):
        f.arch(c+d*1.3, 24.0, .8, 1.9, PANE, .24, 6 if m.detail else 3)
        if m.detail:
            arches(m, f, c+d*3.8, 23.5, .6, 2.1, 2, .3, .12, 17, d+1)
    f.box(c, 23.0, 4.9, 1.0, .9, PALE, .3)
    for d in (-1, 1):
        m.beam(f.pt(c+d*x, 23.55, .15), f.pt(c, 31.1, .15), .26, PALE, 4)
    # Cross roof behind the gable, then the flagstaff.
    y0, y1 = front, 21
    m.quad((x, y0, 23.6), (x, y1, 23.6), (0, y1, 31), (0, y0, 31), SLATE)
    m.quad((0, y0, 31), (0, y1, 31), (-x, y1, 23.6), (-x, y0, 23.6), SLATE)
    rear = m.wall((x, y1), (-x, y1))
    rear.panel(x, 16, 2*x, 7.6, STOCK, 0)
    m.tri((x, y1, 23.6), (-x, y1, 23.6), (0, y1, 31), STOCK)
    m.beam((0, 10, 30.5), (0, 10, 43.6), .14, "e9e8e2", 5, .08)
    # A plain cloth, drawn without any emblem.
    for flip in (False, True):
        q = [(0.1, 10, 41.4), (2.6, 10.5, 41.1), (2.6, 10.5, 42.8), (0.1, 10, 43.2)]
        m.quad(*(q[::-1] if flip else q), "a33f43")
    m.light(0, 6.4, 7, 9, "ffc983")


def central_hall(m):
    """Hintze Hall and the room behind it, roofed lower than the entrance towers."""
    x, y0, y1 = 16.3, 17, 92
    m.box(0, (y0+y1)/2, 0, 2*x, y1-y0, 13, STOCK, top=FLAT, bottom=False)
    nave, step = 8.9, 71
    for a, b, wall, peak in ((17, step, 18.5, 25.2), (step, y1-1, 15.5, 20.3)):
        cy, d = (a+b)/2, b-a
        m.box(0, cy, 13, 2*nave, d, wall-13, STOCK, top=False, bottom=False)
        for s in (-1, 1):
            # Slate, then a glazed band near the crown, on each slope.
            for t0, t1, tint in ((0, .5, DARK_SLATE), (.5, .85, SKY), (.85, 1, LEAD)):
                p = [(s*nave*(1-t), wall+(peak-wall)*t) for t in (t0, t1)]
                q = [(p[0][0], a, p[0][1]), (p[0][0], b, p[0][1]), (p[1][0], b, p[1][1]), (p[1][0], a, p[1][1])]
                m.quad(*(q if s > 0 else q[::-1]), tint)
        m.tri((nave, b, wall), (-nave, b, wall), (0, b, peak), STOCK)
        m.tri((-nave, a, wall), (nave, a, wall), (0, a, peak), STOCK)
        for s in (-1, 1):
            # Side recess skylights.
            m.box(s*12.6, cy, 13, 3.4, d-9, .55, SKY, bottom=False)
            if m.detail:
                f = m.wall((nave, a), (nave, b)) if s > 0 else m.wall((-nave, b), (-nave, a))
                n = round(d/7.7)
                for i in range(n):
                    arches(m, f, (i+.5)*d/n, 13.8, 1.0, wall-14.5, 3, .5, .08, 18, i, s+1)


def rear_galleries(m, side):
    """Alternating wide halls and narrow top-lit rooms behind each range."""
    y0, y1 = 40, 92
    a, b = 16.3, 77.2
    cx, cy, d = side*(a+b)/2, (y0+y1)/2, y1-y0
    m.box(cx, (32.6+93)/2, 0, b-a, 93-32.6, 7.6, STOCK, top=FLAT, bottom=False)
    if m.detail:
        # Shallow brick piers on the plain, enclosed rear walls.
        lo, hi = sorted((side*a, side*b))
        rear = m.wall((hi, 93), (lo, 93))
        end = m.wall((hi, 32.6), (hi, 93)) if side > 0 else m.wall((lo, 93), (lo, 32.6))
        for f in (rear, end):
            f.panel(f.length/2, 7.05, f.length, .55, PALE, .06)
            for i in range(1, 10):
                f.panel(i*f.length/10, 0, .9, 7.05, SOOT, .08)
    for i in range(6):
        m.cap(rectangle(side*(a+(i+.5)*(b-a)/6), 36.2, 6.9, 3.2), 7.85, SKY)
    for g in (25.5, 45.0, 64.8):
        w, wall, rise = 12.8, 8.7, 3.8
        x = side*g
        m.box(x, cy, 7.6, w, d-2, wall-7.6, STOCK, top=False, bottom=False)
        n = 6
        pts = [(x-w/2*cos(pi*i/n), wall+rise*sin(pi*i/n)**.8) for i in range(n+1)]
        for i in range(n):
            (u, z), (v, zz) = pts[i], pts[i+1]
            # One bright strip runs beside each dark crown.
            tint = SKY if i == 3 else DARK_SLATE
            m.quad((u, y0+1, z), (v, y0+1, zz), (v, y1-1, zz), (u, y1-1, z), tint)
        for y, flip in ((y0+1, False), (y1-1, True)):
            for i in range(1, n):
                t = [(pts[0][0], y, wall), (pts[i+1][0], y, pts[i+1][1]), (pts[i][0], y, pts[i][1])]
                m.tri(*(t[::-1] if flip else t), STOCK)
        if m.detail:
            m.box(x, cy, wall+rise-.1, .6, d-4, .4, LEAD, bottom=False)
    for g in (35.2, 54.9, 74.1):
        x, w = side*g, 5.4
        for s in (-1, 1):
            q = [(x+s*w/2, y0+1, 7.9), (x+s*w/2, y1-1, 7.9), (x, y1-1, 9.3), (x, y0+1, 9.3)]
            m.quad(*(q if s > 0 else q[::-1]), SKY)
        for y, s in ((y0+1, 1), (y1-1, -1)):
            m.tri((x-s*w/2, y, 7.9), (x+s*w/2, y, 7.9), (x, y, 9.3), LEAD)
        if m.detail:
            for i in range(1, 9):
                y = y0+1+i*(d-2)/9
                m.wire((x-w/2, y, 8.0), (x, y, 9.4), .06, LEAD)
                m.wire((x+w/2, y, 8.0), (x, y, 9.4), .06, LEAD)


def flue_tower(m, side):
    """Ventilation towers with sooty shafts and paler terracotta tops."""
    x, y, w = side*12.8, 87.5, 6.6
    m.box(x, y, 7, w, w, 26, SOOT, top=False, bottom=False)
    m.box(x, y, 33, w, w, 7.6, BUFF, top=False, bottom=False)
    for z, d in ((32.8, .7), (39.9, 1.0)):
        m.box(x, y, z, w+d, w+d, .7, PALE)
    for j, f in enumerate(m.walls(rectangle(x, y, w, w))):
        for s in (.55, w-.55) if m.detail else ():
            f.box(s, 13, 1.1, .35, 19.8, SOOT, .1, top=False)
        arches(m, f, w/2, 34.6, .95, 4.4, 3, .6, .12, 1)
    m.prism(rectangle(x, y, w+.3, w+.3), 40.6, 46.4, SLATE, cap=LEAD, roof=rectangle(x, y, 1.9, 1.9))
    m.box(x, y, 46.4, 2.1, 2.1, .9, PALE)
    m.beam((x, y, 47.3), (x, y, 48.6), .1, IRON, 4, .04)


def forecourt(m):
    """Entrance stair between two rounded terrace walls."""
    count = 12 if m.detail else 4
    y0, y1 = -3.6, 7.0
    for i in range(count):
        z = FLOOR*(i+1)/count
        a = y0+(y1-2.6-y0)*i/count
        half = 11.0-3.6*i/count
        m.box(0, (a+y1+1)/2, z-FLOOR/count, 2*half, y1+1-a, FLOOR/count, STEP, bottom=False)
    for s in (-1, 1):
        # Broad terraces with a curved outer end.
        n = 8 if m.detail else 4
        arc = [(16.5+6.8*sin(pi*i/n), 1.8-5.0*cos(pi*i/n)) for i in range(n+1)]
        ring = [(9.4, 6.9), (10.4, -3.0)]+arc
        ring = [(s*u, v) for u, v in ring]
        if s < 0:
            ring = ring[::-1]
        m.prism(ring, 0, 3.1, DEEP, cap="b9ab93")
        if m.detail:
            m.edge(ring, 3.25, .22, PALE, 4)
            for u, v, h in ((13.4, .2, 3.1), (17.2, -.2, 2.4), (20.2, 2.5, 2.0)):
                m.tree(s*u, v, 3.1, h)
        for u in (10.6,):
            m.light(s*u, -3.0, 4.2, 4, "ffcf92", True)


def build(m):
    for side in (-1, 1):
        front_range(m, side)
        pavilion(m, side)
        entrance_tower(m, side)
        rear_galleries(m, side)
        flue_tower(m, side)
    central_hall(m)
    portal(m)
    forecourt(m)
