"""80 Madison Avenue, a corner loft block with garden terraces and a roof tank."""
from math import cos, pi, sin, tau
from art import brick, glass, metal, rectangle, window

PLACE = dict(name="80 Madison Avenue", at=[-73.9858421, 40.7442743], angle=-29.25,
             group="building", view=[0, 0, 19, 18.95, 36, -35], detail=60,
             anchor=[0, 0, 41], replace=[[0, 0, 6, 6]])

STONE = "aaa58f"
PIER = "b7b29b"
TRIM = "cbc4aa"
CLAY = "c4b391"
BRICK = brick("a5785f")
STUCCO = "c3bba8"
DECK = "a9a398"
ROOF = "8b8780"
IRON = metal("353b3e")
STEEL = metal("55504b")
PANE = glass("3d494d")
SHOP = glass("333f43")
LIT = window("6c7470")
AWNING = metal("6b2d35")
WOOD = "95765a"

W, S, E, N = -15.5, -10.35, 12.9, 12.1
BELT, TOP, TERRACE = 11.25, 27.45, 31.4
FLOOR = (TOP-BELT)/4
END, SINGLE, GAP = 1.9, 1.5, 1.3


def bays(length, quads):
    """Center, width and window count: narrow ends around groups of four."""
    wide = (length-2*(END+SINGLE+GAP)-(quads-1)*GAP)/quads
    out = [(END+SINGLE/2, SINGLE, 1)]
    out += [(END+SINGLE+GAP+wide/2+i*(wide+GAP), wide, 4) for i in range(quads)]
    return out + [(length-END-SINGLE/2, SINGLE, 1)]


def medallion(wall, s, z, w, h):
    m = wall.model
    def oval(k, d, tint):
        p = [wall.pt(s+w*k*cos(tau*i/8+pi/8), z+h*k*sin(tau*i/8+pi/8), d) for i in range(8)]
        for i in range(1, 7):
            m.tri(p[0], p[i], p[i+1], tint)
    oval(.5, .07, TRIM)
    oval(.35, .1, STONE)


def sash(wall, s, z, w, h, key):
    lit = (key*key+key*13) % 101 < 17
    wall.panel(s, z, w, h, LIT if lit else PANE, .05)
    if wall.model.detail:
        wall.panel(s, z+h*.52, w, .1, IRON, .09)
        if w > 1.3:
            wall.panel(s, z, .1, h, IRON, .09)
        # Some rooms still have a window air conditioner.
        if key % 7 == 2:
            wall.box(s, z, .66, .5, .42, metal("aaa99f"), .3)


def portal(wall, s):
    """Stone doorway under a sloping hood and a blank oval cartouche."""
    m = wall.model
    for t in (-1.13, 1.13):
        wall.box(s+t, 0, .62, .62, 5.75, CLAY, .27)
    wall.panel(s, .1, 1.64, 5.5, SHOP, .1)
    wall.panel(s, .1, 1.3, 2.7, LIT, .13)
    wall.box(s, 5.75, 3.05, .82, .62, CLAY, .36)
    out = .62
    a, b, c, d = [wall.pt(s+t, z, out) for t, z in
                  ((-1.45, 6.37), (1.45, 6.37), (1.0, 8), (-1.0, 8))]
    e, f, g, h = [wall.pt(s+t, z, 0) for t, z in
                  ((-1.45, 6.37), (1.45, 6.37), (1.0, 8), (-1.0, 8))]
    m.quad(a, b, c, d, CLAY)
    m.quad(b, f, g, c, CLAY)
    m.quad(e, a, d, h, CLAY)
    m.quad(d, c, g, h, CLAY)
    if m.detail:
        for k, tint, lift in ((1, TRIM, .04), (.72, STONE, .08)):
            p = [wall.pt(s+.72*k*cos(pi*i/6), 6.5+1.15*k*sin(pi*i/6), out+lift)
                 for i in range(7)]
            for i in range(1, 6):
                m.tri(p[0], p[i], p[i+1], tint)
        for t in (-1.2, 1.2):
            wall.box(s+t, 8, .4, .4, .3, CLAY, .3)
            m.column(*wall.xy(s+t, .3), 8.3, .2, .75, CLAY, 6, upper=.06)


def shop(wall, s, w, awning):
    wall.panel(s, .55, w, 3.1, SHOP, .05)
    wall.panel(s, 4.45, w, 1.6, PANE, .05)
    wall.box(s, 3.65, w, .3, .7, IRON, .1)
    for i in (0, 2) if awning else (1,):
        wall.panel(s+(i-1.5)*w/4, .75, w/4-.2, 2.5, LIT, .08)
    if awning:
        m = wall.model
        a, b = s-w/2-.1, s+w/2+.1
        m.quad(wall.pt(a, 3.25, 1.35), wall.pt(b, 3.25, 1.35),
               wall.pt(b, 4.3, .27), wall.pt(a, 4.3, .27), AWNING)
        m.quad(wall.pt(a, 2.95, 1.35), wall.pt(b, 2.95, 1.35),
               wall.pt(b, 3.25, 1.35), wall.pt(a, 3.25, 1.35), AWNING)
    if wall.model.detail:
        for i in range(1, 4):
            wall.panel(s+(i-2)*w/4, .55, .1, 3.1, IRON, .1)
        for i in range(1, 6):
            wall.panel(s+(i-3)*w/6, 4.45, .09, 1.6, IRON, .09)


def facade(wall, quads, seed, awnings):
    m = wall.model
    plan = bays(wall.length, quads)
    mid = wall.length/2
    # Broad piers carry through the four middle floors.
    edges = [0] + [v for s, w, _ in plan for v in (s-w/2, s+w/2)] + [wall.length]
    piers = [((a+b)/2, b-a) for a, b in zip(edges[::2], edges[1::2])]
    for s, w in piers:
        wall.box(s, BELT, w-.24, .3, TOP-BELT, PIER, .1, top=False)
        if m.detail:
            wall.panel(s, BELT+.35, .1, TOP-BELT-.35, STONE, .3)
            wall.panel(s, 0, min(w-.3, 1), 6.35, PIER, .1)
            wall.box(s, 6.05, min(w-.1, 1.3), .36, .3, TRIM, .14)
    for b, (s, w, count) in enumerate(plan):
        pitch = w/count
        width = pitch-.28 if count > 1 else w-.1
        if count == 1:
            portal(wall, s)
        else:
            shop(wall, s, w, b in awnings)
        levels = [(8.35 if count == 1 else 7.35, 10.25)]
        levels += [(BELT+.65+FLOOR*i, BELT+3.15+FLOOR*i) for i in range(4)]
        levels += [(28.1, 30.35)]
        for f, (z, top) in enumerate(levels):
            for i in range(count):
                x = s+(i-(count-1)/2)*pitch
                sash(wall, x, z, width, top-z, seed+f*37+b*11+i*5+f*i*3)
                if m.detail and 0 < f < 5:
                    medallion(wall, x, top+.62, width*.86, .86)
            if m.detail:
                wall.box(s, z-.17, w+.12, .34, .16, TRIM, .13)
                if count > 1:
                    for i in range(1, count):
                        wall.panel(s+(i-count/2)*pitch, z, .17, top-z, PIER, .15)
    # Belt courses, main cornice and the ornamented parapet.
    for z, depth, h in ((BELT-.25, .55, .3), (TOP-.12, .6, .32), (30.95, .85, .4)):
        wall.box(mid, z, wall.length, depth, h, TRIM, depth/2-.05)
    wall.box(mid, 31.35, wall.length, .42, .95, STONE, -.18)
    wall.box(mid, 32.3, wall.length, .56, .16, TRIM, -.18)
    for s, w in piers:
        wall.box(s, 31.35, .85, .66, 1.5, CLAY, -.02)
        wall.box(s, 29.75, .62, .5, 1.2, CLAY, .2)
        if m.detail:
            wall.box(s, 28.75, .4, .3, 1, CLAY, .12)
    for s, w, count in plan:
        if count > 1:
            wall.box(s, 31.35, .6, .6, 1.3, CLAY, -.05)
            if m.detail:
                for i in range(12):
                    if i not in (5, 6):
                        wall.panel(s+(i-5.5)*w/12, 31.55, .2, .6, TRIM, .06)


def tank(m, x, y, base):
    """Cedar tank on a braced steel stand."""
    leg, z = 1.65, base+5.2
    feet = [(x+a*leg, y+b*leg) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    for i, p in enumerate(feet):
        q = feet[(i+1) % 4]
        m.box(*p, base, .24, .24, 5.2, STEEL, top=False, bottom=False)
        m.beam((*p, base+.3), (*q, z-.2), .07, STEEL, 3)
        if m.detail:
            m.beam((*q, base+.3), (*p, z-.2), .07, STEEL, 3)
            m.beam((*p, base+2.7), (*q, base+2.7), .08, STEEL, 4)
    m.box(x, y, z, 4.1, 4.1, .3, STEEL)
    m.column(x, y, z+.3, 2, 3.9, WOOD, 16, cap=False)
    m.column(x, y, z+4.2, 2.15, 1.25, "a38a66", 16, upper=0, cap=False)
    if m.detail:
        for i in range(5):
            m.column(x, y, z+.6+i*.75, 2.04, .08, STEEL, 16, cap=False)


def terraces(m):
    # Dividers between the penthouse gardens.
    for x in (-11.2, -6.4, -1.6, 3.2):
        m.box(x, -7.98, TERRACE, .12, 3.7, 1.55, WOOD)
    for y in (-2.4, 2.4, 7.4):
        m.box(10.4, y, TERRACE, 4, .12, 1.55, WOOD)
    m.box(11.2, 10.6, TERRACE, 2, 1.9, 2.3, TRIM)
    if not m.detail:
        return
    green = "65806a"
    m.box(10.5, 4.9, TERRACE, 3.5, 4.5, .06, green)
    m.box(10.5, 0, TERRACE, 3.5, 4.3, .06, green)
    m.box(10.4, -7.7, TERRACE, 3.4, 3, .06, green)
    for x, w, tint in ((-13.4, 2.4, IRON), (-8.8, 2, STUCCO), (-4, 2.5, WOOD),
                       (.8, 2, IRON), (5.6, 2.2, WOOD)):
        m.box(x, -9.35, TERRACE, w, .6, .55, tint)
        m.box(x, -9.35, TERRACE+.55, w-.15, .45, .4, "687f54")
        m.box(x+.6, -7.7, TERRACE, 1, .9, .6, TRIM)
    for y in (-.6, 4.3):
        m.box(11.9, y, TERRACE, .6, 2.2, .5, WOOD)
        m.box(11.9, y, TERRACE+.5, .45, 2, .45, "687f54")


def penthouse(m):
    main = [(W, -6.1), (8.3, -6.1), (8.3, 8.6), (.5, 8.6), (.5, N), (-6.6, N),
            (-6.6, -.4), (-12.6, -.4), (-12.6, -2.1), (W, -2.1)]
    m.prism(main, TERRACE, 37.3, STUCCO, cap=ROOF)
    m.box(5.2, 10.35, TERRACE, 9.4, 3.5, 3.9, STUCCO, top=ROOF, bottom=False)
    m.box(-9.6, 1.65, TERRACE, 6, 4.1, 2.2, STUCCO, top=ROOF, bottom=False)
    m.box(-14.05, .8, TERRACE, 2.9, 5.8, 8.5, BRICK, top=ROOF, bottom=False)
    for wall, n, seed in ((m.wall((W, -6.1), (8.3, -6.1)), 10, 211),
                          (m.wall((8.3, -6.1), (8.3, 8.6)), 6, 307)):
        step = wall.length/n
        for i in range(n):
            for f, (z, h) in enumerate(((31.75, 2.3), (34.75, 1.6))):
                sash(wall, (i+.5)*step, z, step-.75, h, (seed+i*i*23+i*f*41+f*67)*7+1)
        wall.box(wall.length/2, 37.3, wall.length, .38, .28, IRON, -.14)
    if m.detail:
        for x, y, w, d in ((4.3, 8.45, 7.8, .3), (.35, 10.4, .3, 3.4),
                           (-3.05, 11.95, 7.1, .3), (-6.45, 5.8, .3, 12.2)):
            m.box(x, y, 37.3, w, d, .28, STUCCO)
    for x, y, a in ((-6.5, -3.2, 0), (-1.2, -3, 0), (5.3, 4.5, 0), (5, -1.8, 0)):
        m.box(x, y, 37.3, .95, 2.5, .4, TRIM)
        m.quad(*[(*p, 37.73) for p in rectangle(x, y, .55, 2.05)], PANE)
    if m.detail:
        m.box(-3.6, 9.4, 37.3, 2.4, 1.8, 1.2, metal("989c9b"))
        m.box(-11, -3.7, 37.3, 1.5, 1.2, .9, metal("989c9b"))
        for x, y in ((-9, -2), (-3.2, .4), (3, -4.4), (6.6, 1.2)):
            m.column(x, y, 37.3, .16, 1, STEEL, 6)
        m.box(-14.05, .8, 39.9, 2.95, 5.85, .1, "bd8a70", bottom=False)
    tank(m, .6, 3.8, 37.3)


def build(m):
    ring = [(W, S), (E, S), (E, N), (-6.6, N), (-6.6, 3.7), (W, 3.7)]
    walls = m.walls(ring)
    m.cap(ring, TERRACE, DECK)
    for i, wall in enumerate(walls):
        wall.panel(wall.length/2, 0, wall.length, TERRACE, STONE if i < 2 else BRICK, 0)
    facade(walls[0], 3, 3, (1, 3))
    facade(walls[1], 2, 71, (1, 2))
    m.box(E-.2, S+.2, 31.35, .8, .8, 1.6, CLAY)
    # Plain party walls, with estimated sash on the two light-court faces.
    for wall, n, seed in ((walls[3], 2, 17), (walls[4], 3, 53)):
        for f in range(1, 7):
            for i in range(n):
                sash(wall, (i+.5)*wall.length/n, 3.9+f*4.02, 1.25, 2.1, seed+f*29+i*13)
    walls[2].box(walls[2].length/2, TERRACE, walls[2].length, .35, .9, BRICK, -.18)
    penthouse(m)
    terraces(m)
