"""Bandra Jama Masjid. The qibla front and S.V. Road are on the negative Y side."""
from math import cos, sin, pi, tau
from art import circle, edges, glass, lit, rectangle, scale, warm

W, D = 20.3, 23.0          # main prayer block
FRONT, BACK = -D/2, D/2
REAR = 20.6                # end of the plain rear hall
KX, KY = 13.1, -10.5       # domed gate kiosks
MX, MY = 17.75, -10.3      # minarets
EDGE = -14.6               # boundary wall

PLACE = dict(
    name="Bandra Jama Masjid", at=[72.8386227, 19.0517793], angle=-92.6,
    group="attraction", view=[0, -5, 11, 19.5, 60, 62], detail=52,
    replace=[[[-W/2, FRONT], [W/2, FRONT], [W/2, REAR], [-W/2, REAR]]],
    lot=dict(ground=[[-21, -15.1], [21, -15.1], [21, -7], [11, -7],
                     [11, REAR+.7], [-11, REAR+.7], [-11, BACK+.5],
                     [-17.4, BACK+.5], [-17.4, -7], [-21, -7]], surface="plaza"),
)

WALL = "eeeae1"
TRIM = "faf6ed"
CARVED = "d5cfc3"
SHADE = "c3beb4"
STONE = "ddd0b5"
STONE_DARK = "bfb196"
ROOF = "c9c4b9"
DARK = glass("34393d")
MINT = "9ecfbd"
PAVE = "bdb6aa"


def urn(m, x, y, z, h, tint=TRIM, n=6):
    """Turned pinnacle. A plain spindle carries the distant view."""
    if m.detail:
        m.lathe(x, y, [(h*.15, z), (h*.19, z+h*.3), (h*.07, z+h*.48),
                       (h*.11, z+h*.6), (0, z+h)], tint, n)
    else:
        m.column(x, y, z, h*.16, h, tint, 4, 0)


def bulb(m, x, y, z, r, h, tint):
    """Ribbed bulbous dome with a finial."""
    n = 16 if m.detail else 8
    profile = ([(.86, 0), (1, .17), (1, .34), (.84, .58), (.5, .8), (.13, .95), (.06, 1)]
               if m.detail else [(.88, 0), (1, .27), (.76, .64), (.06, 1)])
    m.lathe(x, y, [(r*a, z+h*b) for a, b in profile], tint, n)
    urn(m, x, y, z+h*.97, h*.45, tint)


def scallop(m, w, s, z, width, h, tint, out):
    """Filled multifoil arch. The lobes are drawn only up close."""
    r = width/2
    w.panel(s, z, width, h-r, tint, out)
    n = 14 if m.detail else 6
    mid = w.pt(s, z+h-r, out)
    def at(i):
        q = r*(1 if not m.detail or i % 2 == 0 else .89)
        return w.pt(s+q*cos(pi*i/n), z+h-r+q*sin(pi*i/n), out)
    for i in range(n):
        m.tri(mid, at(i), at(i+1), tint)


def bay(m, w, s, z, light, hood=True):
    scallop(m, w, s, z+.15, 2.65, 3.55, CARVED, .05)
    if m.detail:
        scallop(m, w, s, z+.15, 2.1, 3.2, WALL, .08)
        w.arch(s, z+2.0, 1.25, .95, DARK, .11, 6)
        w.panel(s, z+.45, 1.5, 1.75, TRIM, .11)
    w.panel(s, z+.55, 1.25, 1.5, warm("8f8371") if light else DARK, .14)
    if m.detail:
        w.panel(s, z+.55, .07, 1.5, TRIM, .17)
        w.panel(s, z+1.25, 1.25, .06, TRIM, .17)
    if hood:
        a, b = s-.88, s+.88
        m.quad(w.pt(a, z+1.98, .85), w.pt(b, z+1.98, .85),
               w.pt(b, z+2.3, .1), w.pt(a, z+2.3, .1), SHADE)
        if m.detail:
            m.quad(w.pt(a, z+1.96, .85), w.pt(a, z+2.28, .1),
                   w.pt(b, z+2.28, .1), w.pt(b, z+1.96, .85), "77736c")


def cornice(m, x, y, z, w, d, tint=TRIM, step=.72, reach=.65):
    """Projecting chajja over a row of small brackets."""
    m.box(x, y, z, w+2*reach, d+2*reach, .16, tint)
    if m.detail and step:
        for wall in m.walls(rectangle(x, y, w, d)):
            n = max(2, round(wall.length/step))
            for i in range(n):
                wall.box((i+.5)*wall.length/n, z-.27, .13, .42, .27, SHADE, .21, top=False)


def spire(m, x, y, z):
    """Tall roof pinnacle with its own miniature gallery."""
    n = 8 if m.detail else 5
    m.column(x, y, z, .37, 2.0, WALL, n, .33, cap=False)
    m.column(x, y, z+1.9, .36, .3, TRIM, n, .66)
    if m.detail:
        m.column(x, y, z+2.2, .62, .28, TRIM, n)
    m.column(x, y, z+2.2, .27, 1.15, SHADE, n, cap=False)
    m.column(x, y, z+3.2, .56, .22, TRIM, n, .32)
    urn(m, x, y, z+3.4, 1.65)


def main_block(m):
    y = (FRONT+BACK)/2
    m.box(0, y, 0, W+.5, D+.5, .9, SHADE, bottom=False)
    m.box(0, y, .9, W, D, 11.1, WALL, top=ROOF, bottom=False)
    cornice(m, 0, y, 6.15, W, D)
    cornice(m, 0, y, 10.75, W, D)
    # Lit rooms use the same bays at both detail levels.
    occupied = {(0, 0, 1), (0, 0, 3), (0, 1, 0), (0, 1, 3), (0, 1, 4),
                (1, 0, 2), (1, 1, 1), (1, 1, 4), (3, 1, 2), (3, 1, 3)}
    for side, wall in enumerate(m.walls(rectangle(0, y, W, D))):
        n = 5 if side in (0, 2) else 6
        pitch = (wall.length-1.6)/n
        for floor, z in enumerate((1.35, 6.65)):
            if floor == 0 and side in (2, 3):
                continue
            for i in range(n):
                if side == 0 and floor == 0 and i == 2:
                    continue
                bay(m, wall, .8+pitch*(i+.5), z, (side, floor, i) in occupied, side < 2)
            if m.detail:
                for i in range(n+1):
                    wall.box(.8+pitch*i, z-.35, .42, .16, 4.35, TRIM, .08, top=False)
                    wall.panel(.8+pitch*i, z+1.9, .24, 1.1, CARVED, .18)
        if m.detail and side < 2:
            wall.row(n*2, 5.35, .3, 1.25, CARVED, .8, .05)
        # Parapet piers stand on the bay lines.
        for i in range(n):
            if i:
                s = .8+pitch*i
                px, py = wall.xy(s, -.2)
                m.box(px, py, 12, .62, .5, 1.25, TRIM, wall.angle, bottom=False)
                urn(m, px, py, 13.25, 1.6)
            s = .8+pitch*(i+.5)
            if m.detail:
                wall.box(s, 12, pitch, .32, .18, TRIM, -.2)
                wall.box(s, 12.98, pitch, .36, .2, TRIM, -.2)
                for j in range(7):
                    wall.box(s+(j-3)*pitch/8, 12.18, .19, .19, .8, TRIM, -.2, top=False)
            else:
                wall.box(s, 12, pitch, .3, 1.18, "ddd8ce", -.2)
    for px in (-W/2+.5, W/2-.5):
        for py in (FRONT+.5, BACK-4.4, BACK-.5):
            m.box(px, py, 12, 1, 1, 1.35, TRIM, bottom=False)
            spire(m, px, py, 13.3)
    # Unlettered panel above the mihrab.
    m.box(0, FRONT-.24, 6.72, 2.6, .12, .62, "59676b")


def mihrab(m):
    n = 12 if m.detail else 8
    x, y = 0, FRONT-.35
    m.column(x, y, 0, 1.42, 3.45, WALL, n, cap=False)
    m.column(x, y, 3.45, 1.7, .22, TRIM, n)
    m.column(x, y, 3.67, 1.3, .5, CARVED, n)
    bulb(m, x, y, 4.17, 1.12, 1.4, WALL)
    if m.detail:
        for i in range(n):
            a = tau*i/n
            if sin(a) < .2:
                m.column(x+1.45*cos(a), y+1.45*sin(a), .8, .09, 2.65, TRIM, 5, cap=False)


def arch_wall(m, w, half, spring, top, depth, tint):
    """An open round arch in a thin pier wall."""
    L = w.length
    n = 10 if m.detail else 6
    c = L/2
    pts = [(c+half*cos(pi*i/n), spring+half*sin(pi*i/n)) for i in range(n+1)]
    for (a, za), (b, zb) in zip(pts, pts[1:]):
        m.quad(w.pt(b, zb), w.pt(a, za), w.pt(a, top), w.pt(b, top), tint)
        m.quad(w.pt(b, zb), w.pt(b, zb, -depth), w.pt(a, za, -depth), w.pt(a, za), STONE_DARK)
    if m.detail:
        # Scalloped inner edge and carved surround.
        for i in range(9):
            a = pi*(i+.5)/9
            s, z = c+half*cos(a), spring+half*sin(a)
            m.beam(w.pt(s, z, .04), w.pt(s, z, -.3), .16, TRIM, 6)
        for side in (-1, 1):
            w.box(c+side*(half+.17), 1.1, .16, .16, spring-1.1, TRIM, .08)
        w.panel(c, top-.33, L-1, .22, CARVED, .04)


def kiosk(m, side):
    x, y, size = side*KX, KY, 4.1
    m.box(x, y, 0, size+.3, size+.3, 1.1, STONE_DARK, top=PAVE, bottom=False)
    ring = rectangle(x, y, size, size)
    for px in (-1, 1):
        for py in (-1, 1):
            m.box(x+px*1.65, y+py*1.65, 1.1, .8, .8, 4.95, STONE, top=False, bottom=False)
    for wall in m.walls(ring):
        arch_wall(m, wall, 1.25, 3.55, 6.05, .75, STONE)
    m.quad(*[(*p, 5.15) for p in rectangle(x, y, 3.3, 3.3)[::-1]], lit("e8c48e"))
    cornice(m, x, y, 6.05, size, size, STONE, .55, .5)
    m.box(x, y, 6.2, 3.95, 3.95, .85, STONE, bottom=False)
    if m.detail:
        for wall in m.walls(rectangle(x, y, 3.95, 3.95)):
            wall.row(9, 7.05, .24, .27, STONE, .1, 0)
            wall.row(9, 6.55, .28, .24, STONE_DARK, .1, .04)
    bulb(m, x, y, 7.05, 1.5, 2.3, STONE)
    for px in (-1.7, 1.7):
        for py in (-1.7, 1.7):
            urn(m, x+px, y+py, 7.05, 1.45, STONE)
    for i in range(6):
        m.box(x, y-2.3-.29*i-.145, 0, 2.6, .29, 1.1-.17*(i+1), STONE_DARK, bottom=False)
    m.light(x, y-1.2, 4.6, 5, "ffc887")


def gallery(m, x, y, z, r, reach):
    """Corbelled octagonal balcony with a pierced parapet."""
    ph = pi/8
    m.column(x, y, z-1.0, r, .72, CARVED, 8, reach-.2, cap=False, phase=ph)
    m.column(x, y, z-.28, reach, .28, TRIM, 8, phase=ph)
    m.quad(*[(*p, z-.28) for p in circle(x, y, reach, 8, ph)[:4][::-1]], SHADE)
    ring = circle(x, y, reach-.08, 8, ph)
    for wall in m.walls(ring):
        wall.box(wall.length/2, z, wall.length, .13, .88, TRIM, -.06)
        wall.panel(wall.length/2, z+.2, wall.length-.62, .5, SHADE, .025)
        if m.detail:
            n = 5
            step = (wall.length-.62)/n
            for i in range(n):
                a = .31+i*step
                for p, q in ((0, 1), (1, 0)):
                    u, v = z+.2+.5*p, z+.2+.5*q
                    m.quad(wall.pt(a, u-.035, .05), wall.pt(a+step, v-.035, .05),
                           wall.pt(a+step, v+.035, .05), wall.pt(a, u+.035, .05), TRIM)
    for px, py in circle(x, y, reach-.14, 8, ph):
        urn(m, px, py, z+.88, .95, TRIM, 5)


def minaret(m, side):
    x, y, ph = side*MX, MY, pi/8
    m.box(x, y, 0, 4.9, 4.9, .8, SHADE, bottom=False)
    m.box(x, y, .8, 4.6, 4.6, 5.45, WALL, bottom=False)
    for wall in m.walls(rectangle(x, y, 4.6, 4.6)):
        scallop(m, wall, 2.3, 1.2, 2.5, 3.7, CARVED, .05)
        if m.detail:
            scallop(m, wall, 2.3, 1.2, 2.05, 3.4, WALL, .08)
            for s in (.3, 4.3):
                wall.box(s, .8, .4, .16, 5.1, TRIM, .08, top=False)
            wall.row(4, 5.45, .3, .65, CARVED, .55, .05)
    cornice(m, x, y, 6.25, 4.6, 4.6, TRIM, .55, .35)
    # Lower and upper shafts taper between the two galleries.
    m.column(x, y, 6.4, 2.3, 6.1, WALL, 8, 2.1, cap=False, phase=ph)
    gallery(m, x, y, 13.4, 2.1, 3.15)
    m.column(x, y, 13.4, 1.9, 7.9, WALL, 8, 1.72, cap=False, phase=ph)
    gallery(m, x, y, 22.2, 1.72, 2.75)
    for low, high, r1, r2, base in ((6.4, 12.5, 2.3, 2.1, 9.1), (13.4, 21.3, 1.9, 1.72, 15.3),
                                    (13.4, 21.3, 1.9, 1.72, 19.0)):
        r = r1+(r2-r1)*(base-low)/(high-low)
        for i, wall in enumerate(m.walls(circle(x, y, r, 8, ph))):
            if i % 2:
                wall.panel(wall.length/2, base, .5, .85, "77736c", .05)
                if m.detail:
                    wall.panel(wall.length/2, base+.4, .5, .06, TRIM, .07)
    if m.detail:
        for z, r in ((11.5, 2.14), (20.3, 1.75)):
            for wall in m.walls(circle(x, y, r, 8, ph)):
                scallop(m, wall, wall.length/2, z-.1, wall.length*.7, .8, CARVED, .05)
        # Small engaged balconets on the diagonal faces.
        for i in range(4):
            a = pi/4+i*pi/2
            px, py = x+2.18*cos(a), y+2.18*sin(a)
            m.column(px, py, 7.35, .1, .4, CARVED, 6, .42, cap=False)
            m.column(px, py, 7.75, .42, .4, TRIM, 6)
            m.column(px, py, 8.15, .26, .85, SHADE, 6, cap=False)
            m.column(px, py, 9.0, .42, .12, TRIM, 6)
            urn(m, px, py, 9.12, .85)
    # Open chhatri with a wide sloping eave.
    for px, py in circle(x, y, 1.42, 8, ph):
        m.column(px, py, 22.2, .15, 3.35, TRIM, 6 if m.detail else 4, cap=False)
    if m.detail:
        for wall in m.walls(circle(x, y, 1.5, 8, ph)):
            wall.box(wall.length/2, 24.95, wall.length, .2, .6, TRIM, -.1, top=False)
            wall.box(wall.length/2, 24.7, .3, .16, .3, CARVED, -.1, top=False)
    under = circle(x, y, 2.45, 8, ph)
    m.cap(circle(x, y, 1.35, 8, ph)[::-1], 25.35, lit("2fcf74"))
    m.sides(circle(x, y, 1.35, 8, ph)[::-1], 25.35, under[::-1], 25.3, SHADE)
    m.sides(under, 25.3, under, 25.42, TRIM)
    m.sides(under, 25.42, circle(x, y, 1.45, 8, ph), 26.0, ROOF)
    m.column(x, y, 26.0, 1.42, .3, TRIM, 8, phase=ph)
    m.dome(x, y, 26.3, 1.25, 1.35, WALL, 14 if m.detail else 8, 5 if m.detail else 3)
    if m.detail:
        for px, py in circle(x, y, 1.75, 8, ph):
            urn(m, px, py, 25.85, .75, TRIM, 5)
    m.lathe(x, y, [(.3, 27.6), (.12, 28.1), (.33, 28.5), (.1, 29.0), (.17, 29.5), (.04, 30.3)],
            TRIM, 7 if m.detail else 4)
    m.beam((x, y, 30.2), (x, y, 31), .045, "555b5e", 4)
    for dx, dy in ((.24, 0), (-.24, 0), (0, .24), (0, -.24)):
        m.box(x+dx, y+dy, 30.68, .2, .2, .24, "62686a")
    m.light(x, y, 24.4, 4.5, "2fe07c")


def rear_and_annex(m):
    # Plain forms: the ground plan is inferred and few photos show them.
    m.box(0, (BACK+REAR)/2, 0, W, REAR-BACK, 6.2, "ddd7cb", top=ROOF, bottom=False)
    m.box(0, REAR-.12, 6.2, W, .24, .75, TRIM)
    for px in (-W/2+.12, W/2-.12):
        m.box(px, (BACK+REAR)/2, 6.2, .24, REAR-BACK-.24, .75, TRIM)
    for side in (1, 2):
        wall = m.walls(rectangle(0, (BACK+REAR)/2, W, REAR-BACK))[side]
        n = 2 if side == 1 else 5
        wall.row(n, 2, 2.2, 1.3, lambda i: warm("8f8371") if (i+side) % 4 == 2 else DARK, .8)
    x0, x1, y0, y1 = -W/2-6.6, -W/2, -6.8, BACK
    x, y = (x0+x1)/2, (y0+y1)/2
    m.box(x, y, 0, x1-x0, y1-y0, 5.4, "aaa79e", top=False, bottom=False)
    m.box(x-.15, y, 5.4, x1-x0+.3, y1-y0+.3, .5, SHADE, top=ROOF)
    wall = m.wall((x0, y1), (x0, y0))
    wall.row(6, .9, 3.9, 2.6, DARK, .4)
    for i in (1, 4):
        s = .4+(wall.length-.8)*(i+.5)/6
        wall.panel(s-.5, 1.1, 1.0, 1.7, warm("8f8371"), .08)


def forecourt(m):
    m.box(0, (EDGE+FRONT)/2, 0, 41.6, FRONT-EDGE, .06, PAVE, bottom=False)
    # Mint panels between white piers, open at both gates.
    gates = [(-KX-1.75, -KX+1.75), (KX-1.75, KX+1.75)]
    runs = [(-20.6, gates[0][0]), (gates[0][1], gates[1][0]), (gates[1][1], 20.6)]
    for a, b in runs:
        n = max(1, round((b-a)/3.7))
        m.box((a+b)/2, EDGE, 0, b-a, .22, 1.35, MINT, top=TRIM, bottom=False)
        for i in range(n+1):
            x = a+(b-a)*i/n
            m.box(x, EDGE, 0, .48, .48, 1.75, TRIM, bottom=False)
            urn(m, x, EDGE, 1.75, .85)
        if m.detail:
            m.box((a+b)/2, EDGE, 1.35, b-a, .3, .1, TRIM, bottom=False)
            m.box((a+b)/2, EDGE, 0, b-a, .3, .28, TRIM, bottom=False)
    for x, h in ((-3.6, 4.6), (4.4, 5.2), (8.7, 3.6)):
        m.tree(x, -13.35, 0, h, "palm")


def build(m):
    main_block(m)
    mihrab(m)
    rear_and_annex(m)
    for side in (-1, 1):
        kiosk(m, side)
        minaret(m, side)
    forecourt(m)
