"""Scarbrough Building · Austin, Texas."""
from art import ashlar, brass, brick, glass, metal, pavers, rectangle, warm, window
from architecture import mechanical

PLACE = {'name': 'Scarbrough Building',
 'at': [-97.74338905, 30.26772132],
 'angle': -17.44,
 'group': 'building',
 'order': 70,
 'view': [1, 24, 13, 19.12, 47, -128],
 'detail': 67,
 'replace': [[-0.8, -0.03, 3, 3]],
 'anchor': [-1, 33.5, 41.8]}

TAN = brick("c4a383")
LIME = ashlar("e2d6c0")
TRIM = "ece2cf"
GRANITE = metal("2b2b2f")
FRAME = "2f343a"
BRONZE = brass("c08d4c")
DARK = (glass("3f5362"), glass("4a6070"), glass("384a59"))
LIT = (warm("66727a"), window("5f7282"))

BELT = 10.3      # top of the two-storey limestone base
STOREY = 3.3     # five brick storeys to the cornice
CORNICE = 26.95


def box(x0, x1, y0, y1):
    return rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0)


def room(face, floor, i):
    """The same scattered rooms are occupied near and far."""
    k = (face*37+floor*23+i*41+(i//3)*floor*7) % 29
    if k in (3, 11, 17, 24):
        return LIT[0]
    return LIT[1] if k == 8 else DARK[k % 3]


def block(m, f, s, z, w, d, h, paint, out):
    """Projecting stone up close, its front face at a distance."""
    if m.detail:
        f.box(s, z, w, d, h, paint, out)
    else:
        f.panel(s, z, w, h, paint, out+d/2)


def sash(m, f, s, z, w, h, pane):
    f.panel(s, z, w, h, pane, .07)
    if m.detail:
        f.panel(s, z+h*.49, w, .1, FRAME, .1)
        f.panel(s, z+h, w+.22, .24, TRIM, .1)
        f.box(s, z-.16, w+.2, .2, .15, TRIM, .08)


def shop(m, f, s, w, base, k, arched=True):
    """Black metal bay with display glass, pleated valance and an upper light."""
    top = 9.0
    f.panel(s, base, w, top-base, GRANITE, .05)
    if arched:
        m.tri(f.pt(s-w/2, top, .05), f.pt(s+w/2, top, .05), f.pt(s, top+.36, .05), GRANITE)
    parts = [(-.375, .21), (0, .46), (.375, .21)]
    for j, (u, q) in enumerate(parts):
        a, b = s+u*w, q*w
        lower = LIT[0] if (k*2+j) % 5 == 1 else DARK[(k+j) % 3]
        f.panel(a, base+.35, b, 3.95-base-.35, lower, .1)
        f.panel(a, 6.65, b, 2.15, LIT[1] if (k*3+j) % 11 == 4 else DARK[(k+j+1) % 3], .1)
        if m.detail:
            f.panel(a, 5.25, b, 1.22, "45484c", .1)
    block(m, f, s, 4.05, w-.1, .5, .95, "3b3d42", .2)
    if m.detail:
        n = round(w/.62)
        for j in range(n):
            f.panel(s+(j+.5-n/2)*(w-.3)/n, 4.08, .13, .86, "565960", .47)
        for v in (-1, 1):
            f.panel(s+v*(w/2-.05), base, .1, top-base, BRONZE, .12)


def portal(m, f, s, w, base, leaded):
    """Granite surround breaking the belt, with stepped jambs and bronze panels."""
    top = BELT+.5
    block(m, f, s, base-2.5, w, .5, top-base+2.5-.65, GRANITE, .2)
    block(m, f, s, top-.65, w-1.1, .5, .65, GRANITE, .2)
    a = w*.56
    f.panel(s, base, a+.9, 8.75-base, "3c3c41", .47)
    f.panel(s, base, a+.44, 8.5-base, "1f2024", .49)
    f.panel(s, 4.2, a, 4.1, DARK[1], .52)
    f.panel(s, base+.05, a, 2.55, BRONZE, .52)
    for v in (-1, 1):
        f.box(s+v*(w/2-.95), top-1.45, .86, .3, 1.5, BRONZE, .5)
    if not m.detail:
        return
    for v in (-1, 1):
        for j in (0, 1):
            f.panel(s+v*a*(.13+.24*j), base+.3, a*.18, 2.05, DARK[2], .56)
    f.panel(s, 3.65, a, .5, "4a4c52", .55)
    n = 9 if leaded else 7
    for j in range(n+1):
        f.panel(s-a/2+a*j/n, 4.2, .055, 4.1, BRONZE, .55)
    for j in range(n):
        for q in range(4 if leaded else 2):
            z = 4.75+q*(.95 if leaded else 1.6)+(j % 2)*.42
            f.panel(s-a/2+a*(j+.5)/n, z, a/n, .055, BRONZE, .56)
    m.light(*f.pt(s, 3.3, 1.5), 4, "ffce8e")


def tower(m):
    plan = box(-25, 23.3, 25.6, 41.4)
    m.prism(plan, -2.5, BELT, LIME, cap=False)
    m.prism(plan, BELT, 34.05, TAN, cap=False)
    m.cap(plan, 32.6, "d6d4cd")
    # Inner parapet faces, so the roof reads as a tray behind the brick.
    m.sides(box(-24.6, 22.9, 26, 41)[::-1], 32.6, box(-24.6, 22.9, 26, 41)[::-1], 34.05, "b79a7c")
    for face, f in enumerate(m.walls(plan)):
        long = face in (0, 2)
        street = face in (1, 2)
        widths = [5.4]+[(f.length-10.8)/5]*5+[5.4] if long else [f.length/3]*3
        counts = [2, 3, 3, 3, 3, 3, 2] if long else [2]*3
        f.box(f.length/2, 34.05, f.length+.16, .56, .24, TRIM, -.12)
        s = 0
        stops = [0]
        number = 0
        for b, (width, count) in enumerate(zip(widths, counts)):
            c = s+width/2
            gap = 1.98 if long else 2.35
            for i in range(count):
                u = c+(i-(count-1)/2)*gap
                for floor in range(6):
                    if face == 0 and floor == 0:
                        continue
                    z = CORNICE+.85 if floor == 5 else BELT+.72+floor*STOREY
                    sash(m, f, u, z, 1.38, 1.85 if floor == 5 else 2.0,
                         room(face, floor, number))
                number += 1
            if street:
                base = 1.25 if face == 2 and b > 4 else .8
                if face == 2 and b == 3:
                    portal(m, f, c, 6.9, base, True)
                else:
                    shop(m, f, c, width-1.25, base, b+face*3)
            if m.detail and street:
                # Ornament field in the blank brick crown.
                f.panel(c, 32.25, width*.62, .8, "a98868", .04)
                f.panel(c, 32.5, width*.42, .3, "d3b08a", .06)
                f.panel(c, 30.42, width-1.6, .5, "ad8b6b", .05)
            s += width
            stops.append(s)
        for j, p in enumerate(stops):
            edge = j in (0, len(stops)-1)
            u = .5 if j == 0 else f.length-.5 if edge else p
            if street:
                block(m, f, u, BELT, 1.0 if edge else 1.2, .3, 1.25, TRIM, .1)
                f.panel(u, .1, 1.0 if edge else 1.2, 2.7, GRANITE, .06)
                f.panel(u, CORNICE+.55, 1.0, 3.2, TRIM, .12)
                if m.detail:
                    f.box(u, BELT+.5, .22, .34, .4, BRONZE, .38)
                    f.box(u, CORNICE+3.55, 1.15, .3, .5, TRIM, .12)
                    f.panel(u, CORNICE+1.5, .5, .85, "cbbda3", .16)
            elif not edge and m.detail:
                f.panel(u, BELT+.2, .5, CORNICE-BELT-.2, "b69474", .04)
        if street:
            block(m, f, f.length/2, BELT-.32, f.length+.3, .34, .32, TRIM, .08)
        depth = .9 if street else .4
        f.box(f.length/2, CORNICE, f.length+depth*.8, depth, .3, TRIM, depth*.22)
        block(m, f, f.length/2, CORNICE-.4, f.length+.3, .36, .4, "d8ccb6", .1)
        if m.detail and street:
            n = round(f.length/.72)
            for j in range(n):
                f.panel((j+.5)*f.length/n, CORNICE-.33, .3, .27, "a89a83", .3)
    # Lidar tiers: west plant and flue, stair and lift houses, raised unit.
    m.prism(box(-24.55, -19.4, 26.05, 36), 32.6, 37.87, TAN, cap="c7c3b9")
    m.box(-24, 26.65, 37.87, 1.05, 1.05, 3.95, TAN, top="55504a")
    m.prism(box(-5.2, 2.7, 31.2, 35.9), 32.6, 36.45, "d2c6b4", cap="dcdad3")
    m.prism(box(-.4, 2.9, 26.05, 31.2), 32.6, 36.6, "cdbfab", cap="dcdad3")
    m.box(7.2, 34.55, 34.1, 2.9, 2.7, 1.05, metal("b3b7b7"))
    m.beam((22.3, 40.4, 32.6), (22.3, 40.4, 43), .09, metal("c5c8c8"), 5)
    if m.detail:
        for x in (6, 8.4):
            for y in (33.5, 35.6):
                m.box(x, y, 32.6, .16, .16, 1.5, "777b7c")
        m.box(-19.36, 33.5, 32.7, .1, 1.05, 2.1, "5b5f61")
        for x, y in ((-14.5, 36), (-10, 30.5), (14, 35.5), (18.5, 30)):
            m.box(x, y, 32.6, .6, .6, .55, "b2b3af")


def store(m):
    """The 1931 store wing, its rooftop skylight and the light well."""
    m.prism(box(-25, 23.2, -5.9, 18.7), -2.5, 15.57, TAN, cap="a99e8c")
    m.prism(box(-25, 23.2, 18.7, 25.6), -2.5, 14.16, TAN, cap="988d7d")
    m.prism(box(18.2, 23.2, 18.7, 21.1), 14.16, 15.57, TAN, cap="a99e8c")
    # The limestone front stays level across the lower light well.
    m.box(23.02, 9.85, -2.5, .56, 31.5, 18.6, LIME, top=TRIM)
    m.box(-24.8, 6.4, 15.57, .4, 24.6, .5, TAN, top=TRIM)
    m.box(-.9, -5.7, 15.57, 47.4, .4, .5, TAN, top=TRIM)
    f = m.wall((23.3, -5.9), (23.3, 25.6))
    n = 6
    step = f.length/n
    for j in range(n):
        s = (j+.5)*step
        if j == 4:
            portal(m, f, s, 5.1, -.1, False)
        else:
            shop(m, f, s, step-1.1, -.1, j+13, j != 5)
        f.panel(s, 11.0, step-1.05, 2.95, FRAME, .05)
        for q in range(3):
            u = s+(q-1)*(step-1.2)/3
            f.panel(u, 11.12, (step-1.45)/3, 1.85, LIT[1] if (j*5+q) % 9 == 2 else DARK[(j+q) % 3], .09)
            f.panel(u, 13.1, (step-1.45)/3, .72, DARK[(j+q+1) % 3], .09)
        if m.detail:
            f.panel(j*step+.5 if j == 0 else j*step, -.2, .95, 2.2, GRANITE, .06)
            if j:
                f.box(j*step, BELT, .95, .28, 1.2, TRIM, .08)
                f.box(j*step, BELT+.5, .22, .34, .4, BRONZE, .32)
            for q in range(5):
                a, h = s+(q-2)*step/5, .5 if q % 2 else .85
                f.panel(a, 14.95-h, step*.12, h, "c6b89d", .06)
    block(m, f, f.length/2, BELT-.32, f.length, .34, .32, TRIM, .08)
    # Alley windows, set between plain piers.
    if m.detail:
        g = m.wall((-25, 18.7), (-25, -5.9))
        for j in range(5):
            for z in (5.4, 10.8):
                sash(m, g, 2.6+j*4.85, z, 1.7, 2.2, DARK[(j+int(z)) % 3])
    # Hipped glass roof over the store's central hall.
    x0, x1, y0, y1 = -5.2, 2.6, 3.4, 16.4
    x = (x0+x1)/2
    m.prism(box(x0-.2, x1+.2, y0-.2, y1+.2), 15.57, 16.4, "70777a", cap="4a565c")
    a, b, c, d = [(*p, 16.42) for p in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
    r0, r1 = (x, y0+3.9, 19), (x, y1-3.9, 19)
    pane = glass("607a80")
    m.tri(a, b, r0, pane)
    m.quad(b, c, r1, r0, pane)
    m.tri(c, d, r1, pane)
    m.quad(d, a, r0, r1, pane)
    bars = "bdc6c6"
    for p, q in ((a, r0), (b, r0), (c, r1), (d, r1), (r0, r1)):
        m.beam(p, q, .09, bars, 4)
    if m.detail:
        for j in range(1, 8):
            y = y0+(y1-y0)*j/8
            t = min(1, (y-y0)/3.9, (y1-y)/3.9)
            for e in (x0, x1):
                m.beam((e, y, 16.46), (e+(x-e)*t, y, 16.46+2.58*t), .045, bars, 3)
        for t in (.34, .68):
            q = [(x0+(x-x0)*t, y0+3.9*t), (x1+(x-x1)*t, y0+3.9*t),
                 (x1+(x-x1)*t, y1-3.9*t), (x0+(x-x0)*t, y1-3.9*t)]
            m.edge(q, 16.46+2.58*t, .045, bars, 3)
    m.prism(box(-10.8, 2.7, -5.45, 3), 15.57, 19, TAN, cap="8f8778")
    # Twin-fan cooling plant above the alley.
    m.box(-22.3, 7, 16.7, 4, 7.6, 3.45, metal("a4abad"), top="858d90")
    for y in (5.1, 8.9):
        m.column(-22.3, y, 20.15, 1.45, .35, "c2c8c9", 14 if m.detail else 8, cap="3d464b")
    if m.detail:
        for x in (-24, -20.6):
            for y in (3.6, 10.4):
                m.box(x, y, 15.57, .22, .22, 1.2, "6f7577")
        for x, y, w, d, h in ((5.3, -2.4, 4.2, .9, .9), (5.9, -4, 5.4, .9, .9),
                              (-17.2, 8, 1.5, 2, 1.1), (-16.8, 3.2, 2.2, 1.6, 1.2)):
            m.box(x, y, 15.57, w, d, h, metal("b8bebe"))
        for x, y in ((-8.7, 10.4), (6.3, 10.4)):
            m.column(x, y, 15.57, .55, .9, metal("c0c5c5"), 10)
    m.box(-22.6, 23, 14.16, 4.3, 2.1, 3.7, metal("9ca3a4"))


def front(m, f, base, top, bays, wall, trim, seed):
    """A quiet two-storey shopfront. Its openings are estimated."""
    step = f.length/bays
    for j in range(bays):
        s = (j+.5)*step
        for q in (-1, 1):
            f.panel(s+q*step*.2, base+.45, step*.36, 2.15,
                    LIT[0] if (seed+j*2+q) % 7 == 3 else DARK[(seed+j) % 3], .06)
            sash(m, f, s+q*step*.21, 5.5, min(1.25, step*.3), 2.2,
                 LIT[0] if (seed*3+j*5+q) % 9 == 2 else DARK[(seed+j+q) % 3])
        if m.detail:
            f.panel(s, base+.1, step*.86, .32, FRAME, .06)
    block(m, f, f.length/2, top-.4, f.length, .36, .4, trim, .08)
    if m.detail:
        f.panel(f.length/2, top-1.25, f.length-.5, .16, trim, .06)


def shops(m):
    """Four lower roofs from Fifth Street to the store, at measured heights."""
    rear, mid, link, corner = "b98f70", "cdbfa8", "a8765a", "d3c6b1"
    parts = [(-25, 4.8, -21.6, -5.9, 13.3, 14.1, rear, "d9d7d0"),
             (4.8, 23, -21.6, -5.9, 9.5, 10.3, mid, "d5d4ce"),
             (-25, 8, -32, -21.6, 8.75, 9.2, link, "b8a684"),
             (8, 22.7, -32, -21.6, 9.5, 10.05, link, "a3a5a3"),
             (-25, 22.4, -43, -32, 9.95, 10.5, corner, "dddbd5")]
    for x0, x1, y0, y1, roof, top, wall, cap in parts:
        plan = box(x0, x1, y0, y1)
        m.prism(plan, -2.5, top, brick(wall), cap=False)
        m.cap(plan, roof, cap)
        inner = box(x0+.3, x1-.3, y0+.3, y1-.3)[::-1]
        m.sides(inner, roof, inner, top, "c4bcae")
        for w in m.walls(plan) if m.detail else ():
            w.box(w.length/2, top, w.length, .34, .12, TRIM, -.17)
    front(m, m.wall((23, -21.6), (23, -5.9)), -.3, 10.3, 3, mid, TRIM, 1)
    front(m, m.wall((22.7, -32), (22.7, -21.6)), -.6, 10.05, 2, link, TRIM, 4)
    front(m, m.wall((22.4, -43), (22.4, -32)), -.75, 10.5, 2, corner, TRIM, 2)
    front(m, m.wall((-25, -43), (22.4, -43)), -.6, 10.5, 9, corner, TRIM, 6)
    # Sidewalk canopies appear as separate low returns in the survey.
    m.box(24, -13.8, 2.85, 2.2, 15.2, .2, "54585a")
    m.box(23.55, -37, 2.35, 2.3, 10.6, .2, "656a68")
    m.box(-1.4, -43.75, 2.95, 46.6, 1.5, .2, "656a68")
    if m.detail:
        for y in (-20.8, -13.8, -6.8):
            m.box(24.85, y, -.8, .12, .12, 3.65, "3d4143")
        for j in range(8):
            m.beam((-23+j*6.1, -44.4, 3.12), (-23+j*6.1, -43.05, 4.5), .04, FRAME, 3)
    # Roof rooms, terrace and equipment.
    m.prism(box(-6.3, 4.65, -8.7, -5.95), 13.3, 16.25, "d3cdc0", cap="d9d7d0")
    m.prism(box(-13.3, -9.3, -31.6, -28.8), 8.75, 12, "c3b8a5", cap="d5d2ca")
    mechanical(m, 1.2, -25.8, 8.75, 3, 2.6, 3, "9ea4a3", "b9bebd", vents=1)
    m.cap(box(8.2, 16.6, -9.6, -6.3), 9.62, "9a8168")
    m.cap(box(16.6, 22.5, -9.6, -6.3), 9.62, "6f9650")
    m.box(10.2, -9.2, 11.45, 5.2, 3, .12, "d8c8a8")
    if m.detail:
        for x in (7.8, 12.6):
            for y in (-10.5, -7.9):
                m.box(x, y, 9.5, .12, .12, 1.95, "77716a")
        for j in range(6):
            m.box(-20.3+j*1.75, -10.2-(j % 2)*1.4, 13.3, 1.05, 1.05, .95, "979d9d")
        for x, y, z in ((11.4, -15, 9.5), (-15.6, -36.6, 9.95), (-7.2, -37, 9.95),
                        (-1.6, -39.8, 9.95), (7.5, -37.6, 9.95)):
            m.box(x, y, z, 1.4, 1.4, .75, "a9aeae")


def build(m):
    # Carry the Sixth Street sidewalk to the measured wall line.
    with m.drape():
        m.quad((-25, 41.4, .16), (23.3, 41.4, .16), (23.3, 43.1, .16), (-25, 43.1, .16), pavers("ddd5c9"))
    tower(m)
    store(m)
    shops(m)
