"""San Ildefonso, Mérida. Calle 60 faces -Y, the working belfry is at -X."""
from math import cos, pi, sin, tau

from art import ashlar, brass, glass, lit_stone, metal, rectangle, washed, window

FRONT, BACK = -33.375, 33.375
TOWER = 17.4
CROSSING = 9.45
PLACE = dict(
    name="Catedral de San Ildefonso", at=[-89.62258889, 20.96712222],
    angle=-105, group="attraction", view=[0, -6, 15.6, 19.04, 62, 132],
    anchor=[0, CROSSING, 34], detail=85,
    replace=[[-15.65, FRONT, 15.65, BACK],
             [-21, FRONT-1.05, -13.8, FRONT+6.15],
             [13.8, FRONT-1.05, 21, FRONT+6.15],
             [-21.45, -23, -15.65, .4], [-21.45, 5.6, -15.65, 14.7]],
    lot=dict(ground=[[-21.9, -36], [21.9, -36], [21.9, -26.35],
                     [16.6, -26.35], [16.6, 34.3], [-16.6, 34.3],
                     [-16.6, 15.6], [-22.2, 15.6], [-22.2, -24], [-21.9, -24]],
             surface="plaza"),
)

# Reserve the brighter stone material for details catching the uplights.
LIME = ashlar("ceb290")
STONE = lit_stone("dfbe94")
TRIM = lit_stone("edcfa2")
HONEY = washed("edce99")
SHADE = ashlar("a48970")
CAP = "f4ddba"
ROOF = "d1c5ae"
IRON = metal("403631")
WELL = glass("312922")


def cross(m, x, y, z, h):
    m.box(x, y, z, .09*h, .09*h, h, IRON)
    m.box(x, y, z+.64*h, .58*h, .09*h, .09*h, IRON)


def cornice(m, x, y, z, w, d):
    m.box(x, y, z, w+.46, d+.46, .34, TRIM, top=CAP)
    if m.detail:
        m.box(x, y, z-.18, w+.22, d+.22, .2, SHADE)
        m.box(x, y, z+.31, w+.66, d+.66, .105, CAP)


def balusters(m, wall, z, count):
    if m.detail:
        step = wall.length/count
        for i in range(count):
            wall.box((i+.5)*step, z, .155, .18, .66, STONE)
        wall.box(wall.length/2, z+.63, wall.length, .27, .165, TRIM)
    else:
        wall.panel(wall.length/2, z, wall.length, .67, SHADE)


def pin(m, x, y, z, h=1.35):
    m.box(x, y, z, .43, .43, .65*h, TRIM)
    m.column(x, y, z+.65*h, .3, .35*h, CAP, 4, upper=.055, phase=pi/4)
    if m.detail:
        m.box(x, y, z+.47*h, .51, .51, .11, SHADE)


def arch_ring(m, w, x, bottom, r, spring, thick, tint, out, count=12):
    for sign in (-1, 1):
        w.panel(x+sign*(r+thick/2), bottom, thick, spring-bottom, tint, out)
    for i in range(count):
        def p(j, width):
            a = pi*j/count
            return w.pt(x+width*cos(a), spring+width*sin(a), out)
        m.quad(p(i, r), p(i, r+thick), p(i+1, r+thick), p(i+1, r), tint)


def portal(m, x, big):
    """Three planked doors. Broken pediment and paired pilasters at the centre."""
    front = FRONT+(.11 if big else -.16)
    w = m.wall((x, front), (x+1, front))
    radius = 1.98 if big else 1.29
    z = 6.04 if big else 4.32
    w.arch(0, .21, 2*radius+.28, z+radius-.05, WELL, .08)
    w.arch(0, .28, 2*radius, z+radius-.28, "674030", .14)
    arch_ring(m, w, 0, .19, radius+.14, z, .315, TRIM, .17)
    if m.detail:
        arch_ring(m, w, 0, .19, radius+.47, z, .095, SHADE, .2)
        w.panel(0, .28, .077, z+radius-.32, IRON, .22)
        for side in (-1, 1):
            for j in range(5):
                w.panel(side*radius/2, .86+j*z*.182, radius*.93, .116, IRON, .197)
            w.box(side*(radius+.335), z-.15, .565, .36, .185, CAP, .16)
    a = 4 if big else 1.93
    top = 9.49 if big else 6.23
    w.box(0, top-.31, 2*a, .73, .37, TRIM, .24)
    for sign in (-1, 1):
        end = 2.25 if big else a
        if m.detail:
            w.box(sign*(end+a)/2, top+.07, a-end+.14, .93, .47, STONE, .31)
            w.box(sign*(end+a)/2, top+.53, a-end+.34, 1, .16, CAP, .31)
        m.tri(w.pt(min(0, sign*end), top, .28), w.pt(max(0, sign*end), top, .28),
              w.pt(0, top+end*.39, .28), SHADE)
        m.beam(w.pt(0, top+end*.39, .38), w.pt(sign*end, top, .38), .17, TRIM, 4)
        if big:
            for dx in (2.74, 3.63):
                cx = dx*sign
                w.box(cx, .22, .77, .8, 1.63, LIME, .22)
                w.box(cx, 1.85, .61, .7, 7.4, STONE, .24)
                if m.detail:
                    for k in (-1, 0, 1):
                        w.panel(cx+.179*k, 2.06, .056, 6.41, SHADE, .61)
                    for h in (1.79, 8.6, 8.93):
                        w.box(cx, h, .86, .88, .23, HONEY, .28)
                if m.detail or dx < 3:
                    pin(m, cx, front-.21, top+.54, 2.16 if dx < 3 else 1.77)


def western_front(m):
    # Screen above the vaults, with the triumphal arch cut into its face.
    m.box(0, FRONT+1.41, 0, 28.6, 2.17, 21.57, STONE, bottom=False, top=ROOF)
    m.box(0, FRONT+1.14, 0, 17, 1.91, 29.38, STONE, bottom=False)
    w = m.wall((0, FRONT), (1, FRONT))
    for sign in (-1, 1):
        w.box(7.59*sign, 0, 1.82, 1.27, 29.37, TRIM, .34)
        w.box(7.59*sign, 20.83, 2.17, 1.79, .54, HONEY, .47)
        w.box(11.14*sign, 22.1, 5.54, 1.1, .31, TRIM, -.27)
        if m.detail:
            x = sign*11.14
            balusters(m, m.wall((x-2.57, FRONT), (x+2.57, FRONT)), 22.39, 13)
        w.box(11.14*sign, 0, 5.32, .76, 22.11, STONE, -.19)
        portal(m, 11.06*sign, False)
    # Narrow soffit, vertical returns and solid spandrels over the crown.
    n = 18 if m.detail else 9
    for i in range(n):
        def inner(j, off):
            return w.pt(6.68*cos(pi*j/n), 21.25+6.68*sin(pi*j/n), off)
        a, b = inner(i, 1), inner(i+1, 1)
        m.quad(b, a, (a[0], a[1], 29.36), (b[0], b[1], 29.36), TRIM)
        m.quad(a, b, inner(i+1, -.21), inner(i, -.21), SHADE)
    arch_ring(m, w, 0, .1, 6.68, 21.25, .365, HONEY, 1.05, n)
    w.box(0, 29.32, 17.44, 3.43, .52, TRIM, -.5)
    for i in (-8.04, -3.12, 3.12, 8.04):
        pin(m, i, FRONT-.61, 29.79, 1.61)
    balusters(m, m.wall((-8.1, FRONT-.58), (8.1, FRONT-.58)), 29.81, 39)
    portal(m, 0, True)
    w.arch(0, 14.33, 2.95, 4.91, WELL, .09)
    arch_ring(m, w, 0, 14.27, 1.5, 17.79, .24, TRIM, .149)
    if m.detail:
        for dx in (-1, -.53, 0, .53, 1):
            w.panel(dx, 14.38, .067, 3.69, IRON, .16)
        w.box(0, 14.3, 3.52, .49, .23, CAP)
    # A plain tablet in place of heraldry, carved figures and inscriptions.
    w.arch(0, 20.58, 5.5, 6.22, SHADE, .16)
    w.arch(0, 20.77, 5.11, 5.76, TRIM, .24)
    if m.detail:
        w.box(0, 20.2, 5.9, .6, .6, STONE, .3)
        # The shallow architectural frame catches light on its bevelled edges.
        for i in range(20):
            def bevel(j, rx, rz, out):
                a = j*pi/10
                return w.pt(rx*cos(a), 23.54+rz*sin(a), out)
            m.quad(bevel(i, 1.82, 2.12, .24), bevel(i+1, 1.82, 2.12, .24),
                   bevel(i+1, 1.56, 1.84, .49), bevel(i, 1.56, 1.84, .49), SHADE)
            m.tri(w.pt(0, 23.54, .49), bevel(i, 1.56, 1.84, .49),
                  bevel(i+1, 1.56, 1.84, .49), STONE)
        for sign in (-1, 1):
            for step in range(3):
                w.box(2.46*sign, 21.14+step*1.07, .47, .32, .76, STONE, .21)
        w.box(0, 25.71, 2.16, .41, .22, SHADE, .32)
        w.box(0, 26, 1.33, .5, .235, TRIM, .35)
    m.light(0, FRONT-1.93, 23.8, 5.7, "ffbb71")
    for x in (-19, -14.4, -8, -3.1, 3.1, 8, 14.4, 19):
        m.light(x, FRONT-1.86, 1.81, 7.12, "ffb852")
    for j in range(2):
        m.box(0, FRONT-.67+.235*j, .124*j, 27.5, 1.88-.47*j, .124, "bcaa96")


def belfry(m, x, y, bottom, top, width, opening, bell=False):
    """Open the two upper stages on all four sides, with a soffit under each arch."""
    r = opening*.5
    spring = top-.65-r
    sill = bottom+.49
    thick = .42 if m.detail else .33
    m.box(x, y, bottom, width, width, .49, LIME, bottom=False)
    for w in m.walls(rectangle(x, y, width, width)):
        mid = w.length/2
        for s in (-1, 1):
            a, b = mid+s*r, mid+s*mid
            w.panel((a+b)/2, sill, abs(a-b), top-sill, STONE)
            if m.detail:
                w.panel(b-s*.18, sill, .35, top-sill, TRIM, .086)
            edge = (w.pt(a, sill, .035), w.pt(a, spring, .035),
                    w.pt(a, spring, -thick), w.pt(a, sill, -thick))
            m.quad(*(edge if s < 0 else edge[::-1]), SHADE)
        n = 6 if m.detail else 4
        for j in range(n):
            def pt(i, out):
                return w.pt(mid+r*cos(pi*i/n), spring+r*sin(pi*i/n), out)
            a, b = pt(j, .035), pt(j+1, .035)
            m.quad(b, a, (*a[:2], top), (*b[:2], top), STONE)
            if m.detail:
                m.quad(a, b, pt(j+1, -thick), pt(j, -thick), SHADE)
        if m.detail:
            arch_ring(m, w, mid, sill, r, spring, .155, TRIM, .103, n)
            w.box(mid, top-.26, width+.09, .19, .14, SHADE)
    cornice(m, x, y, top-.05, width, width)
    if bell:
        m.column(x, y, sill+.64, .72, 1.12, brass("68523a"), 10, upper=.39)
        if m.detail:
            m.column(x, y, sill+.54, .75, .14, brass("ae8554"))
            m.column(x, y, sill+.22, .108, .51, IRON, 8)
        m.column(x, y, sill+1.71, .161, top-sill-1.66, IRON, 6, cap=False)
        m.box(x, y, top-.63, width-.22, .31, .37, "654431")
    m.light(x, y, bottom+1.69, width*1.2, "ffac56", True)


def campanario(m, side):
    x, y = TOWER*side, FRONT+2.55
    m.box(x, y, 0, 7.2, 7.2, 29.11, LIME, bottom=False, top=ROOF)
    cornice(m, x, y, 28.96, 7.2, 7.2)
    for j, w in enumerate(m.walls(rectangle(x, y, 7.2, 7.2))):
        w.arch(3.6, 23.1, 1.88, 4.61, WELL, .105)
        if j != 2:
            w.panel(3.6, 17.74, 1.53, 2.26, TRIM, .063)
            w.panel(3.6, 17.96, 1.13, 1.87, WELL, .119)
        if m.detail:
            arch_ring(m, w, 3.6, 23.03, .97, 26.82, .21, TRIM, .175)
            w.box(3.6, 22.88, 2.28, .27, .22, CAP)
            w.panel(3.6, 26.4, 1.81, .13, "77523c", .211)
            for t in (.27, 6.93):
                w.panel(t, .15, .535, 28.52, STONE, .07)
            for k in range(4):
                w.panel(3.19+.271*k, 17.99, .042, 1.81, "715c49", .17)
        if side < 0:
            w.arch(3.6, 23.85, 1.07, 1.45, brass("715337"), .212, 6)
            if m.detail:
                w.panel(3.6, 23.72, 1.38, .19, brass("a1773e"), .27)
                w.panel(3.6, 25.29, .11, 1.24, IRON, .27)
                w.panel(3.6, 23.47, .16, .24, IRON, .27)
        m.light(*w.pt(3.6, 24.22, .63), 3.83, "ffb654")
        if j == 0:
            m.light(*w.pt(3.6, 13.48, 1.6), 8.53, "ffb361")
        balusters(m, w, 29.38, 15)
    steps = [(29.29, 35.31, 5.24, 1.72), (35.62, 39.99, 3.69, 1.28)]
    for j, (z, top, size, opening) in enumerate(steps):
        belfry(m, x, y, z, top, size, opening, bell=j == 0 and side < 0)
        if j == 0:
            for w in m.walls(rectangle(x, y, 5.34, 5.34)):
                balusters(m, w, 35.65, 11)
    for size, base in [(6.9, 29.35), (5, 35.62), (3.56, 40.27)]:
        for a, b in rectangle(x, y, size, size):
            if m.detail:
                pin(m, a, b, base, 1.23)
            else:
                m.box(a, b, base, .42, .42, 1, TRIM)
    n = 12 if m.detail else 7
    m.lathe(x, y, [(1.65, 40.2), (1.41, 40.91), (.89, 41.5), (.23, 41.86)], TRIM, n)
    if m.detail:
        m.column(x, y, 40.89, 1.48, .126, CAP, n, 1.34)
    m.column(x, y, 41.78, .32, .48, STONE, n, upper=.184)
    cross(m, x, y, 42.23, 1.27)


def drum(m):
    # The shallow dome is visible above the otherwise low, vaulted roof.
    y = CROSSING
    n = 24 if m.detail else 12
    m.column(0, y, 21.95, 6.75, 4.74, LIME, n)
    m.column(0, y, 26.65, 6.94, .48, STONE, n, cap=False)
    m.dome(0, y, 27.13, 6.67, 3.98, "e3d6c1", n, 6 if m.detail else 3)
    for j in range(12):
        a = tau*j/12
        x, v = 6.86*cos(a), y+6.86*sin(a)
        w = m.wall((x, v), (x-sin(a), v+cos(a)))
        w.arch(0, 23.48, .95, 2.36, window("8e785f") if j%3 == 1 else WELL,
               out=.05, n=6 if m.detail else 3)
        if m.detail:
            arch_ring(m, w, 0, 23.46, .49, 25.34, .19, TRIM, .087, 5)
            w.box(0, 23.35, 1.45, .46, .155, CAP, -.02)
            b = a+pi/12
            m.box(6.67*cos(b), y+6.67*sin(b), 22.54, .68, .41, 4.11, STONE, b)
            for k in range(6):
                def rib(i):
                    t = i*pi/12
                    r = 6.71*cos(t)
                    return (r*cos(b), y+r*sin(b), 27.17+4*sin(t))
                m.beam(rib(k), rib(k+1), .093, CAP, 4)
    m.column(0, y, 30.95, 1.24, .31, STONE, n//2)
    m.column(0, y, 31.26, .88, 1.55, SHADE, 8)
    for w in m.walls(rectangle(0, y, 1.84, 1.84)):
        w.panel(.92, 31.52, .42, 1.05, WELL)
    m.dome(0, y, 32.77, 1, .83, CAP, n//2, 3)
    cross(m, 0, y, 33.55, 1.21)


def nave(m):
    depth = BACK-FRONT-1.97
    m.box(0, BACK-depth/2, 0, 31.3, depth, 21.68, LIME, bottom=False, top=ROOF)
    for wall in m.walls(rectangle(0, BACK-depth/2, 31.3, depth)):
        w = wall.length
        wall.box(w/2, 21.49, w, .41, .73, STONE, top=CAP)
        if m.detail:
            wall.box(w/2, 20.95, w, .47, .19, SHADE)
        if w > 32:
            for i in range(1, 7):
                wall.box(i*w/7, 0, .92, .97, 17.3, LIME, .29)
                if m.detail:
                    wall.box(i*w/7, 17.23, 1.14, 1.13, .39, TRIM, .25)
        for i in range(7 if w > 32 else 3):
            x = (i+.5)*w/(7 if w > 32 else 3)
            wall.arch(x, 15.03, 1.43, 3.62, WELL, .06, 6 if m.detail else 3)
            if m.detail:
                arch_ring(m, wall, x, 15, .74, 17.94, .21, STONE, .106, 6)
    for yc, span in [(-11.3, 23.4), (10.15, 9.1)]:
        m.box(-18.27, yc, 0, 6.36, span, 12.45, LIME, bottom=False, top=ROOF)
        w = m.wall((-21.45, yc+span/2), (-21.45, yc-span/2))
        w.box(span/2, 12.32, span+.14, .61, .62, TRIM)
        for k in range(3 if span > 20 else 1):
            w.arch((k+.5)*span/(3 if span > 20 else 1), 6.82, .81, 2.41, WELL, n=5)
    if m.detail:
        for i in range(7):
            for j in (-1, 0, 1):
                if i == 4 and j == 0:
                    continue
                h = .45 if j else .79
                m.dome(10.35*j, -27.24+9.2*i, 21.56, 4.57, h, "d2c5b0", 14, 4)
    drum(m)


def build(m):
    nave(m)
    western_front(m)
    for side in (-1, 1):
        campanario(m, side)
