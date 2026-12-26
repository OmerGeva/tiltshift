"""Club Quarters Hotel, 424 Clay Street. Metres: +x along Clay, +y toward Merchant. See source.json."""
from math import cos, pi, sin
from art import brick, glass, lit, metal, window

S, N, E, TW, NW = -17.05, 20.4, 20.95, -8.45, -20.7   # street walls, tower west, north wing west
EDGE = 20.3                                           # upper floor sits back from Battery
MASK = [(-8.46, -16.95), (-2.84, -17.51), (8.58, -17.07), (19.44, -17.34), (20.8, -17.48), (21.48, -16.77),
        (20.95, -15.1), (20.95, -3.2), (21.62, -2.75), (21.45, .11), (21.0, .47), (21.0, 2.72), (21.58, 3.2),
        (21.58, 5.96), (21.08, 6.4), (21.13, 18.3), (21.73, 19.81), (20.74, 20.7), (18.56, 20.37),
        (-20.73, 20.43), (-20.77, 9.18), (-16.88, 9.09), (-16.89, 4.81), (-7.9, 4.6), (-7.05, 3.55),
        (-6.94, -1.3), (-8.29, -1.3)]
PLACE = dict(name="Club Quarters Hotel San Francisco", at=[-122.4007353, 37.7952], angle=9.4,
             group="building", view=[4, 0, 12, 19.3, 50, -54], detail=60,
             replace=[[list(p) for p in MASK]])

BELT, STOREY = 7.25, 2.59       # laser survey
R1, R2, R3, R4 = 22.0, 24.6, 27.2, 29.85
STONE, TRIM, BASE, PLINTH = "e2dac6", "eee7d6", "dccfb7", "3c3e42"
TAN, SHADE = brick("b28c66"), "c9bfa9"
GRILLE, FRAME, ROOF, KERB = "96958e", "c8c6ba", "a8a7a0", "d8d4c8"
RED, BLUE, UNIT, DUCT = "7f2230", "2c3650", metal("b4b8b7"), "bfc0ba"
DARK = [glass(c) for c in ("56615f", "495453", "65706c", "3f4a4b")]
ROOM = [window(c) for c in ("6f7468", "787a6c")]
SHOP = glass("28313a")
WELL = [(-3.65, -.9), (5.3, -.9), (5.3, 3.3), (-3.65, 3.3)]


def pane(side, floor, k):
    """Occupied rooms are the same at both detail levels."""
    n = (side*31+floor*floor*7+floor*11+k*k*5+k*17) % 29
    return ROOM[n % 2] if n in (2, 7, 12, 19, 24) else DARK[(side*3+floor*5+k*7) % 4]


def sash(m, w, s, z, width, h, tint, out, grille=True):
    w.panel(s, z, width, h, tint, out+.04)
    if m.detail:
        for q in (-1, 0, 1):
            w.panel(s+q*(width/2-.03), z, .07, h, FRAME, out+.08)
        w.panel(s, z+h-.07, width, .07, FRAME, out+.09)
        if grille:
            w.panel(s, z-.66, width*.94, .42, GRILLE, out+.05)


def ring_band(m, w, pts, z, h, grow, tint):
    """A course that follows a projecting bay."""
    a, b = pts[0], pts[-1]
    mid = [(s+(grow if s > (a[0]+b[0])/2 else -grow)*.6, o+grow) for s, o in pts[1:-1]]
    ring = [w.xy(*p) for p in [(a[0]-grow, 0)]+mid+[(b[0]+grow, 0)]]
    m.sides(ring, z, ring, z+h, tint)
    m.cap(ring, z+h, tint)
    if m.detail:
        m.cap(ring[::-1], z, tint)


def bay(m, w, side, pts, rows, key, cap=True, base=6.25):
    """Stacked windows on a projecting shaft. pts are (along, out), left to right."""
    top = BELT+rows*STOREY
    ring = [w.xy(*p) for p in pts]
    m.prism(ring, base, top, STONE, bottom=True)
    faces = [m.wall(a, b) for a, b in zip(ring, ring[1:])]
    for f in range(rows):
        z = BELT+f*STOREY
        ring_band(m, w, pts, z-.05, .2, .13, TRIM)
        k = key
        for wall in faces:
            if wall.length < .7:
                continue
            n = 2 if wall.length > 2.4 else 1
            for j in range(n):
                k += 1
                width = min(1.32, wall.length/n-.34)
                sash(m, wall, wall.length*(j+.5)/n, z+.19, width, 1.52, pane(side, f, k), 0,
                     wall.length > 1.2)
            if n == 2 and m.detail:
                wall.box(wall.length/2, z+.15, .26, .16, STOREY-.2, STONE, .03)
    ring_band(m, w, pts, base, .3, .13, TRIM)
    if cap:
        ring_band(m, w, pts, top-.12, .34, .2, TRIM)
    return top


def shaft(a, b, out, cant=.55):
    return [(a, 0), (a+cant, out), (b-cant, out), (b, 0)]


def flat(m, w, side, a, b, z0, rows, key, cols=2):
    """A nearly flush stone panel holding one or two window stacks."""
    c = (a+b)/2
    w.panel(c, z0, b-a, rows*STOREY, STONE, .07)
    for f in range(rows):
        z = z0+f*STOREY
        floor = round((z-BELT)/STOREY)
        if m.detail:
            w.box(c, z-.05, b-a+.1, .2, .18, TRIM, .14)
        else:
            w.panel(c, z-.05, b-a, .18, TRIM, .12)
        for j in range(cols):
            sash(m, w, a+(b-a)*(j+.5)/cols, z+.19, min(1.32, (b-a)/cols-.3), 1.52, pane(side, floor, key+j), .07)


def awning(m, w, c, width, z, proj, tint, rise=1.0):
    """Quarter-round fabric hood, left blank."""
    n = 5 if m.detail else 3
    prof = [(.1+proj*sin(pi*i/2/n), z+rise*cos(pi*i/2/n)) for i in range(n+1)]+[(proj+.1, z-.28)]
    for (o, a), (q, b) in zip(prof, prof[1:]):
        m.quad(w.pt(c-width/2, b, q), w.pt(c+width/2, b, q), w.pt(c+width/2, a, o), w.pt(c-width/2, a, o), tint)
    for s in (-1, 1):
        x = c+s*width/2
        for (o, a), (q, b) in zip(prof, prof[1:]):
            t = [w.pt(x, z-.28, .1), w.pt(x, b, q), w.pt(x, a, o)]
            m.tri(*(t if s > 0 else t[::-1]), tint)
    m.quad(w.pt(c+width/2, z-.28, .1), w.pt(c+width/2, z-.28, proj+.1), w.pt(c-width/2, z-.28, proj+.1),
           w.pt(c-width/2, z-.28, .1), tint)


def canopy(m, w, c, width, z, proj, tint, rise=.75):
    """Barrel canopy running out over the pavement."""
    n = 8 if m.detail else 4
    arc = [(c-width/2*cos(pi*i/n), z+rise*sin(pi*i/n)) for i in range(n+1)]
    for (a, p), (b, q) in zip(arc, arc[1:]):
        m.quad(w.pt(a, p, proj), w.pt(b, q, proj), w.pt(b, q, .05), w.pt(a, p, .05), tint)
        m.tri(w.pt(c, z, proj), w.pt(b, q, proj), w.pt(a, p, proj), tint)
    w.box(c, z-.35, width, proj, .36, tint, proj/2)
    for s in (-1, 1):
        for o in ((proj-.15,) if not m.detail else (proj-.15, proj*.5)):
            w.box(c+s*(width/2-.12), -.4, .09, .09, z+.1, metal("8c8d88"), o)


def shop(m, w, c, width, h, warm=False):
    w.panel(c, .35, width, h-.35, SHOP, .08)
    if warm:
        w.panel(c, 1.2, width*.42, 1.35, window("7a5b38"), .11)
    if m.detail:
        n = max(2, round(width/1.1))
        for k in range(n+1):
            w.panel(c-width/2+width*k/n, .35, .08, h-.35, "4a463f", .13)
        w.panel(c, h-.85, width, .08, "4a463f", .14)


def lamp(m, w, s):
    w.box(s, 2.55, .24, .2, .95, lit("ffe0ab"), .2)
    if m.detail:
        for z in (2.45, 3.46):
            w.box(s, z, .32, .28, .11, metal("a98a55"), .2)
        m.light(*w.xy(s, .7), 2.7, 4, "ffd7a0")


def flag(m, w, s, stripes):
    a, b = w.pt(s, 4.1, .1), w.pt(s, 6.0, 2.35)
    m.beam(a, b, .05, "dedcd4", 6 if m.detail else 3)
    p = lambda t, d: tuple(q+(r-q)*t for q, r in zip(a, b))[:2]+(a[2]+(b[2]-a[2])*t-d,)
    n = (7 if m.detail else 3) if stripes else 1
    def cloth(t0, t1, k0, k1, tint, o=0):
        q = [p(t0, k0*2.1), p(t1, k0*2.1), p(t1, k1*2.1), p(t0, k1*2.1)]
        for sign in (1, -1):
            r = [(x+sign*(.01+o), y, z) for x, y, z in q]
            m.quad(*(r if sign < 0 else r[::-1]), tint)
    for i in range(n):
        cloth(.42+.54*i/n, .42+.54*(i+1)/n, 0, 1, ("b8434a" if i % 2 == 0 else "efece4") if stripes else BLUE)
    if stripes:
        cloth(.68, .96, 0, .42, "33466f", .015)


def frame(m, x0, x1, y0, y1, z, h=.9):
    """Low walled enclosure on a terrace."""
    t = .16
    for x, y, w, d in ((x0+t/2, (y0+y1)/2, t, y1-y0), (x1-t/2, (y0+y1)/2, t, y1-y0),
                       ((x0+x1)/2, y0+t/2, x1-x0-2*t, t), ((x0+x1)/2, y1-t/2, x1-x0-2*t, t)):
        m.box(x, y, z, w, d, h, KERB, bottom=False)
    if m.detail:
        m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0-.9, y1-y0-1.2, .5, "8d908d", bottom=False)


def massing(m):
    lower = [(TW, S), (19.75, S), (E, -15.85), (E, N), (NW, N), (NW, 9.1), (-17, 9.1), (-17, 4.7),
             (-7.2, 4.7), (-7.2, -1.3), (TW, -1.3)]
    west = [(NW, N), (NW, 9.1), (-17, 9.1), (-17, 4.7), (-7.2, 4.7), (-7.2, -1.3), (TW, -1.3)]
    # Street walls to the eighth-floor ledge, then the recessed Battery edge.
    m.sides(lower, -3, lower, BELT, BASE)
    m.sides(lower, BELT, lower, 19.4, TAN)
    m.cap(lower, 19.4, ROOF, [WELL])
    ledge = [(TW, S), (EDGE, S), (EDGE, N)]+west
    m.sides(ledge, 19.4, ledge, R1, TAN)
    m.cap(ledge, R1, ROOF, [WELL])
    b = [(TW, S), (10, S), (10, -7.9), (12.45, -7.9), (12.45, 10.95), (6.7, 10.95), (6.7, 16.8), (.8, 16.8), (.8, N)]
    m.prism(b+west, R1, R2, STONE, cap=False)
    m.cap(b+west, R2, ROOF, [WELL])
    # Above here the light well opens on its east side between two wings.
    c = [(TW, S), (-1.9, S), (-1.9, -13.6), (4.45, -13.6), (4.45, -7.9), (5.3, -7.9), (5.3, -.9), (-3.65, -.9),
         (-3.65, 3.3), (5.65, 3.3), (5.65, 12.3), (1.9, 12.3), (1.9, 15.3), (-3.65, 15.3), (-3.65, N)]
    m.prism(c+west, R2, R3, STONE, cap=ROOF)
    d = [(TW, -13.4), (-1, -13.4), (-1, .5), (-3.65, .5), (-3.65, 3.3), (-3.35, 3.3), (-3.35, 12.8), (-8.65, 12.8),
         (-8.65, 17.15), (-10.95, 17.15), (-10.95, N)]
    m.prism(d+west, R3, R4, STONE, cap=ROOF)
    m.wall((TW, -1.3), (TW, S)).panel(7.9, R1, 15.7, R3-R1, TAN, .03)
    m.sides(WELL[::-1], 5, WELL[::-1], R2, STONE)
    m.cap(WELL, 5, ROOF)
    return b, c, d


def terrace_windows(m, b, c, d):
    """Set-back rooms facing the terraces. Their exact openings are estimated."""
    for side, (ring, z, f) in enumerate(((b, R1, 6), (c, R2, 7), (d, R3, 8)), 4):
        for i, w in enumerate(m.walls(ring)[:-1]):
            if w.length < 2.2 or (w.a[1] == w.b[1] and abs(w.a[1]) > 17):
                continue
            n = max(1, int(w.length/3.1))
            for j in range(n):
                s = w.length*(j+.5)/n
                sash(m, w, s, z+.45, 1.35, 1.6, pane(side, f, i*3+j), 0, False)
            if m.detail:
                w.box(w.length/2, z+STOREY-.12, w.length+.1, .22, .16, TRIM, .06)
    # Rooms on the light court and the quiet west walls of the wings.
    for side, w in ((7, m.wall((-8.3, 4.7), (-17, 4.7))), (8, m.wall((-20.7, 9.1), (-17, 9.1)))):
        w = m.wall(w.b, w.a)
        for f in range(1, 8 if side == 7 else 6):
            for j in range(3 if side == 7 else 1):
                s = w.length*(j+.5)/(3 if side == 7 else 1)
                sash(m, w, s, BELT+f*STOREY+.2, 1.3, 1.5, pane(side, f, j), 0, False)


def coping(m, w, a, b, z, h, out=.12, depth=.5, tint=TRIM):
    w.box((a+b)/2, z, b-a, depth, h, tint, out)


def roofs(m):
    # Tower parapet, pergola and the taller service roof behind it.
    for x, y, w, d in ((-5.2, S+.1, 6.7, .4), (TW+.15, -15.3, .3, 3.5), (-2.05, -15.3, .3, 3.5)):
        m.box(x, y, R3, w, d, 1.1, TRIM, bottom=False)
    for y in (-14.0, -16.4):
        m.box(-5.1, y, 29.75, 4.8, .2, .28, TRIM)
        for x in (-6.9, -3.3):
            m.box(x, y, R3, .26, .26, 2.55, TRIM, top=False, bottom=False)
    for k in range(7 if m.detail else 4):
        m.box(-6.9+3.6*k/(6 if m.detail else 3), -15.2, 30.03, .14, 3.5, .18, TRIM)
    for x, y, w, d in ((-8.3, -6.6, .3, 13.2), (-1.15, -6.6, .3, 13.2), (-4.7, -13.25, 6.6, .3)):
        m.box(x, y, R4, w, d, .85, KERB, bottom=False)
    m.box(-6.4, -1.7, R4, 3.6, 4.4, 2.6, STONE, top=DUCT, bottom=False)
    m.box(-3.1, -4.1, R4, 1.7, 2.2, 2.1, UNIT, bottom=False)
    m.box(-6.9, -7.4, R4, 1.9, 3, 1.9, UNIT, bottom=False)
    m.box(-4.9, -10.6, R4, 2.6, 2.2, 1.7, UNIT, bottom=False)
    m.box(-4.4, -1.4, R4+2.6, 4, .5, .4, DUCT)
    # North wing: stair and lift roofs, screened plant.
    m.box(-18.95, 12.1, R4, 3.4, 6.4, 3.0, STONE, top=DUCT, bottom=False)
    m.box(-13.45, 13.6, R4, 4.7, 4.3, 2.75, STONE, top=DUCT, bottom=False)
    m.box(-9, 7.1, R4, 4.6, 2.3, 2.75, UNIT, bottom=False)
    m.box(-15.6, 6.5, R4, 1.6, 2.9, 2.5, UNIT, bottom=False)
    for x, y, w, d in ((-10.9, 9.55, 11.7, .3), (-5.3, 7.1, .3, 4.6), (-10.9, 4.85, 11.7, .3)):
        m.box(x, y, R4, w, d, 1.5, KERB, bottom=False)
    for x, y, w, d in ((-15.8, N-.15, 9.7, .3), (-11.1, 18.9, .3, 2.9)):
        m.box(x, y, R4, w, d, .7, TRIM, bottom=False)
    for x, w, h in ((-14.2, 2.6, 2.2), (-17.9, 1.5, 1.5)):
        m.box(x, 17.9, R4, w, 1.7, h, UNIT, bottom=False)
    # Terrace enclosures and the exposed duct run.
    frame(m, .8, 3.1, 16.9, 19.8, R1)
    frame(m, 5.65, 8, 6.5, 10.7, R2)
    frame(m, 12.45, 14.9, 4.75, 8.75, R1)
    frame(m, 12.45, 14.8, -7.5, -3.4, R1)
    frame(m, 4.45, 6.5, -13.45, -9.25, R2)
    frame(m, 10, 12.2, -16.75, -13.05, R1)
    m.box(11, 11.7, R1+.4, 6, .7, .7, DUCT)
    m.box(14.1, 12.8, R1+.4, .7, 1.9, .7, DUCT)
    m.box(9.5, 12.7, R1, 1.1, 1.4, 1.5, UNIT, bottom=False)
    if m.detail:
        for x, y, z in (
                (13.6, 16, R1), (16.8, -12.8, R1), (17.5, 2, R1), (10.2, 4.9, R2), (9.3, -3.7, R2), (2.4, 7.4, R3),
                (-2.3, 7.1, R3), (-1.2, 16.1, R2), (2, -4.5, R3), (1, -10.4, R3)):
            m.column(x, y, z, .3, .55, UNIT, 8)
        for x, y in ((-6.9, -7.4), (-4.9, -10.6), (-9, 7.1)):
            m.column(x, y, 32.62 if y > 0 else R4+(1.92 if y > -9 else 1.72), .65, .14, "545d5f", 10)
        for a, c in (((-8.3, -13.2), (-1.1, -13.2)), ((-1.1, -13.2), (-1.1, -5.4))):
            for z in (R4+1.2, R4+1.55):
                m.wire((*a, z), (*c, z), .025, TRIM)


def clay_street(m):
    w = m.wall((TW, S), (E, S))
    at = lambda x: x-TW
    # Tower, three canted bays, and the corner turret.
    bay(m, w, 0, [(at(-8.2), 0), (at(-8.2), .6), (at(-2.7), .6), (at(-2.7), 0)], 8, 0, cap=False)
    coping(m, w, at(-8.45), at(-2.4), 27.95, .38, .4, .9)
    for i, (a, b) in enumerate(((-1.7, 2.6), (3.9, 8.1), (9.4, 13.6))):
        top = bay(m, w, 0, shaft(at(a), at(b), .7), 5, 10+i*8)
        flat(m, w, 0, at(a+.3), at(b-.3), top, 1, 11+i*8)
    # Cornice, upper stone storey and its windows.
    coping(m, w, at(-2.2), at(19.1), R1+.55, .42, .2, .75)
    for i, x in enumerate((-.65, 1.55, 4.9, 7.1)):
        sash(m, w, at(x), R1+1.03, 1.4, 1.25, pane(0, 6, 40+i), 0, False)
    coping(m, w, at(-1.9), at(10), R2, .18, .1, .4)
    # The framed recess keeps its architecture only. Its artwork is omitted.
    for x in (14.6, 17.4):
        w.box(at(x), BELT, .3, .5, R1+.55-BELT, STONE, .2)
    w.panel(at(16), BELT+.3, 2.5, 14.6, SHADE, .05)
    w.panel(at(16), BELT+.05, 2.5, .25, TRIM, .12)
    # Second-floor windows and storefronts.
    for i, x in enumerate((-6.9, -4.1, -.65, 1.55, 4.9, 7.1, 10.4, 12.6)):
        sash(m, w, at(x), 4.45, 1.15, 1.45, pane(1, 1, i), 0)
    if m.detail:
        for x in (15, 17.3):
            w.box(at(x), 5.0, 1.3, .22, 1.0, TRIM, .1)
    shop(m, w, at(-5.2), 4.2, 3.1, True)
    canopy(m, w, at(-5.2), 4.4, 3.05, 2.65, BLUE)
    for x, wide, warm in ((.45, 3.3, False), (6, 3.5, True), (11.5, 3.6, False)):
        shop(m, w, at(x), wide, 3.05, warm)
    awning(m, w, at(.45), 3.5, 2.8, 1.0, RED, .8)
    w.box(at(6), 2.95, 3.7, .7, .62, "2a2927", .35)
    awning(m, w, at(11.5), 3.8, 2.8, 1.0, RED, .8)
    shop(m, w, at(15.4), 1.2, 3.05)
    awning(m, w, at(15.4), 1.4, 2.8, .7, RED, .7)
    for x in (-2, 3.3, 8.8, 14.0, 17.2):
        lamp(m, w, at(x))
    flag(m, w, at(-7.7), True)
    flag(m, w, at(-2.6), False)
    # Plinth pieces between the openings.
    for a, b in ((-8.4, -7.35), (-3.05, -1.25), (2.15, 4.2), (7.8, 9.65), (13.35, 14.75), (16.05, 18.6)):
        w.box(at((a+b)/2), -3, b-a, .12, 3.75, PLINTH, .02)


def turret(m, ring_pts, key):
    """Corner bay on both streets, as absolute points in counterclockwise order."""
    m.prism(ring_pts, 6.25, 19.5, STONE, bottom=True, cap=ROOF)
    faces = [m.wall(a, b) for a, b in zip(ring_pts, ring_pts[1:])]
    big = lambda g: [(x+(g if x > 19.6 else -g*.4), y+(g if y > 0 else -g)) for x, y in ring_pts]
    def course(z, h, g, open_top=False):
        r = big(g)
        m.sides(r, z, r, z+h, TRIM)
        m.cap(r, z+h, TRIM)
        if m.detail:
            m.cap(r[::-1], z, TRIM)
    course(6.25, .3, .15)
    for f in range(5):
        z = BELT+f*STOREY
        course(z-.05, .2, .11)
        for k, w in enumerate(faces):
            if w.length > 1:
                sash(m, w, w.length/2, z+.19, min(1.3, w.length-.35), 1.52, pane(2, f, key+k), 0)
    course(19.95, .42, .18)


def battery_street(m):
    w = m.wall((E, S), (E, N))
    at = lambda y: y-S
    for i, (a, b) in enumerate(((-3.65, .1), (2.4, 6.45))):
        bay(m, w, 3, shaft(at(a), at(b), .6), 5, 5+i*8)
    for i, (a, b, n) in enumerate(((-13.3, -11.5, 1), (-9.3, -5.3, 2), (8.3, 12.3, 2), (13.8, 15.6, 1))):
        flat(m, w, 3, at(a), at(b), BELT, 5, 30+i*4, n)
    coping(m, w, at(-15), at(18.2), 19.95, .4, .06, .55)
    w.box(at(1.6), BELT-.5, 33.4, .3, .36, TRIM, .08)
    # Set-back upper storey with short clerestory windows.
    u = m.wall((EDGE, S), (EDGE, N))
    u.panel(u.length/2, 19.4, u.length, R1-19.4, STONE, .02)
    for i, y in enumerate((-12.4, -8.3, -6.3, -2.8, -.8, 3.4, 5.4, 9.3, 11.3, 14.7)):
        sash(m, u, at(y), 20.45, 1.3, 1.05, pane(3, 5, 50+i), 0, False)
    u.box(at(1.7), R1-.1, 36.8, .5, .22, TRIM, .05)
    for i, y in enumerate((-12.4, -8.3, -6.3, -2.7, -.9, 3.5, 5.4, 9.3, 11.3, 14.7)):
        sash(m, w, at(y), 4.45, 1.15, 1.45, pane(3, 9, i), 0)
    for i, (y, wide) in enumerate(((-12.4, 1.5), (-7.3, 4), (-1.8, 4), (3.7, 2.4), (10.4, 4), (15.0, 1.6))):
        shop(m, w, at(y), wide, 3.05, i in (1, 4))
        if i not in (1, 2):
            awning(m, w, at(y), wide+.2, 2.8, .9, RED, .75)
    for y in (-14.1, -10.4, 6.6, 13.3):
        lamp(m, w, at(y))
    for a, b in ((-15.6, -13.3), (-11.5, -9.4), (-5.2, -3.9), (.3, 2.4), (5, 8.3), (12.5, 14.1), (15.9, 18.6)):
        w.box(at((a+b)/2), -3, b-a, .12, 3.75, PLINTH, .02)
    # Splayed corner shop below the turret.
    c = m.wall((19.75, S), (E, -15.85))
    shop(m, c, c.length/2, 1.55, 3.05, True)
    q = [(18.7, S-.05), (18.9, -17.95), (20.15, -17.95), (21.85, -16.25), (21.85, -15.1), (E+.05, -14.9)]
    top = [(18.7, S-.02), (18.95, S-.12), (19.75, S-.12), (21.02, -15.85), (21.02, -15.1), (E+.02, -14.9)]
    rise = (2.85, 3.3, 3.5, 3.5, 3.3, 2.85)
    for i in range(5):
        m.quad((*q[i], 2.8), (*q[i+1], 2.8), (*top[i+1], rise[i+1]), (*top[i], rise[i]), RED)
        m.quad((*q[i], 2.5), (*q[i+1], 2.5), (*q[i+1], 2.8), (*q[i], 2.8), RED)


def merchant_street(m):
    w = m.wall((E, N), (NW, N))
    at = lambda x: E-x
    # Window groups step up with the terraces.
    groups = ((17.2, 15.3, 1, 6), (14.0, 10.0, 2, 6), (8.2, 4.1, 2, 6), (2.3, -1.8, 2, 6),
              (-4.3, -7.9, 2, 7), (-11.6, -13.6, 1, 8), (-14.7, -16.4, 1, 8), (-17.4, -19.1, 1, 8))
    for i, (a, b, n, rows) in enumerate(groups):
        flat(m, w, 9, at(a), at(b), BELT, 5, i*3, n)
        for f in range(5, rows):
            for j in range(n):
                s = at(a)+(a-b)*(j+.5)/n
                h = 1.3 if f == 5 else 1.5
                sash(m, w, s, BELT+f*STOREY+(.19 if f == 5 else .5), 1.3, h, pane(9, f, i*3+j), 0, False)
        for j in range(n):
            sash(m, w, at(a)+(a-b)*(j+.5)/n, 4.45, 1.15, 1.45, pane(9, 9, i*3+j), 0)
    coping(m, w, at(19.1), at(NW), R1+.45, .42, .15, .65)
    coping(m, w, at(.8), at(-3.65), R2, .16, .08, .4)
    coping(m, w, at(-3.65), at(-10.95), R3, .16, .08, .4)
    w.box(at(-.7), BELT-.5, 39.6, .3, .36, TRIM, .08)
    for x, wide in ((16.2, 1.5), (12, 3.4), (6.1, 3.4), (.2, 3.2), (-5.6, 3.8), (-11.6, 2.6)):
        shop(m, w, at(x), wide, 3.0, x == 6.1)
    w.panel(at(-16), 0, 3.4, 3.4, "777a78", .08)
    w.box(at(-16), 3.65, 3.8, 1.0, .22, GRILLE, .5)
    canopy(m, w, at(-5.6), 4.6, 2.95, 1.5, BLUE, .65)
    for x in (9.1, 3.2, -2.6):
        lamp(m, w, at(x))
    w.box(at(-.5), -3, 39.4, .1, 3.3, PLINTH, .01)


def build(m):
    b, c, d = massing(m)
    terrace_windows(m, b, c, d)
    clay_street(m)
    turret(m, [(18.3, S), (18.75, -17.75), (20.3, -17.75), (21.6, -16.45), (21.6, -15.5), (E, -15.05)], 0)
    battery_street(m)
    turret(m, [(E, 18.2), (21.6, 18.75), (21.6, 19.8), (20.6, 20.8), (19.3, 20.8), (18.6, N)], 6)
    merchant_street(m)
    # Stone parapets where the lowest terrace meets the side streets.
    m.box(14.55, S+.15, R1, 9.1, .3, .97, TRIM, bottom=False)
    m.box(9.95, N-.15, R1, 18.3, .3, .87, TRIM, bottom=False)
    roofs(m)
