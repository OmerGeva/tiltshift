"""The Forrest Theatre on Walnut Street, Philadelphia. Street on -Y, west on +X."""
from math import cos, pi, radians, sin, tau
from art import ashlar, brass, brick, glass, metal, rectangle, standing_seam, warm, washed, window


PLACE = dict(name="Forrest Theatre", at=[-75.15960661, 39.94849532], angle=170.7,
             group="attraction", view=[0, 2, 15, 18.75, 57, 146], detail=54,
             replace=[[-15, -21.7, 15, 21.8]],
             lot=dict(ground=[-15.3, -22.5, 15.3, 21.9], surface="plaza"))

TERRA = ashlar("e3dccb")
TRIM = "eee8d9"
SHADE = "c4bba8"
FIELD = "d6cebc"
GRANITE = "9d978c"
BRICK = brick("87493a")
COPING = "b9ab95"
CREAM = "d6c8a9"
TAR = "6d6a64"
BLACK = metal("25282b")
STEEL = metal("33363a")
SHUTTER = "6a4c43"
MUNTIN = "3f302c"
BRONZE = brass("b18a48")
PANE = glass("3b444b")
ZINC = standing_seam("c3cacd")
BLANK = "30353a"

W, FRONT, BACK = 15.2, -21.7, 21.8      # pavilion half width, street wall, rear wall
SIDE, TURN, STAGE = 15.0, -15.3, 8.5    # brick half width, end of terracotta, stage wall
EAVE, KNEE, RIDGE = 17.05, 22.8, 24.05
BAYS = (-4.9, 0, 4.9)


def pitch(x):
    x = abs(x)
    return RIDGE-(RIDGE-KNEE)*x/5.2 if x < 5.2 else KNEE-(x-5.2)*(KNEE-EAVE)/8.8


def fan(m, points, tint):
    for a, b in zip(points[1:], points[2:]):
        m.tri(points[0], a, b, tint)


def shell(m):
    pavilion = [(-W, FRONT), (W, FRONT), (W, TURN), (-W, TURN)]
    m.prism(pavilion, 0, 16.1, TERRA, cap=False)
    m.prism([(-SIDE, TURN), (SIDE, TURN), (SIDE, 9.1), (-SIDE, 9.1)], 0, EAVE, BRICK, cap=CREAM)
    # Hipped auditorium roof with a small gable where the ridge stops.
    for s in (-1, 1):
        def turn(points):
            return points if s > 0 else points[::-1]
        at = lambda x, y: (s*x, y, pitch(x))
        fan(m, turn([at(5.2, 9.1), at(5.2, -14.5), at(5.8, -14.5), at(9.3, -20.3),
                     at(14, -20.3), at(14, 9.1)]), CREAM)
        fan(m, turn([at(0, -14.5), at(5.2, -14.5), at(5.2, 9.1), at(0, 9.1)]), CREAM)
        fan(m, turn([(s*9.3, -20.3, EAVE), at(14, -20.3), at(9.3, -20.3)]), SHADE)
        # Flat shoulders between the slope and the stage house.
        m.box(s*11.8, 6.9, EAVE, 6.4, 3.2, 3.4, BRICK, top=CREAM, bottom=False)
        m.box(s*14.8, -5, EAVE, .4, 20.6, .78, BRICK, top=COPING, bottom=False)
    fan(m, [(-5.8, -14.5, pitch(5.8)), (5.8, -14.5, pitch(5.8)), (5.2, -14.5, KNEE),
            (0, -14.5, RIDGE), (-5.2, -14.5, KNEE)], SHADE)
    low, high = pitch(9.3), pitch(5.8)
    m.quad((-9.3, -20.3, low), (9.3, -20.3, low), (5.8, -14.5, high), (-5.8, -14.5, high), CREAM)
    # Stage house, with its rim open around the lower deck.
    ring = [(-SIDE, STAGE), (-8.5, STAGE), (-8.5, 9.1), (8.5, 9.1), (8.5, STAGE),
            (SIDE, STAGE), (SIDE, BACK), (-SIDE, BACK)]
    inner = [(-14.6, 8.9), (-8.1, 8.9), (-8.1, 9.5), (8.1, 9.5), (8.1, 8.9),
             (14.6, 8.9), (14.6, 21.4), (-14.6, 21.4)]
    m.sides(ring, 0, ring, 25.15, BRICK)
    m.cap(ring, 25.15, COPING, holes=[inner])
    m.sides(inner[::-1], 24.3, inner[::-1], 25.15, BRICK)
    m.cap(inner, 24.3, TAR)


def entablature(m):
    """Frieze, projecting cornice and the raised attic, returned along both sides."""
    y1 = TURN
    def course(out, z, h, tint):
        m.box(0, (FRONT-out+y1)/2, z, 2*(W+out), y1-FRONT+out, h, tint)
    course(.12, 14.75, .28, TRIM)
    course(.16, 16.0, .3, TRIM)
    course(.42, 16.3, .32, TRIM)
    course(.7, 16.62, .38, TRIM)
    m.box(0, -20.75, 17, 30, .8, 2.25, TERRA, top=COPING, bottom=False)
    m.box(0, -20.8, 17, 17.8, 1.0, 3.6, TERRA, top=COPING, bottom=False)
    for s in (-1, 1):
        m.box(s*14.65, -17.85, 17, .7, 5.1, 2.25, TERRA, top=COPING, bottom=False)
    face = m.wall((-W, FRONT), (W, FRONT))
    if not m.detail:
        return
    for i in range(46):
        face.box(W+(i-22.5)*.668, 16.06, .26, .36, .24, SHADE, .3)
    for x in (-12, -5.9, 0, 5.9, 12):
        w = 4.6 if abs(x) < 9 else 4
        face.panel(W+x, 15.2, w, .64, FIELD, .06)
        # Plain relief blocks stand for the carved scrolls and lettering.
        for i in range(7):
            if x:
                face.panel(W+x+(i-3)*w/7.4, 15.32, w/12, .4, TRIM, .1)
    attic = m.wall((-15, -21.3), (15, -21.3))
    for x in (-5.9, 0, 5.9):
        attic.panel(15+x, 17.75, 4.4, 1.9, SHADE, .04)
        attic.panel(15+x, 17.9, 4.1, 1.6, FIELD, .07)
        for i in range(5):
            attic.panel(15+x+(i-2)*.78, 18.3, .42, .8, TRIM, .1)
    for x in (-8.6, -2.95, 2.95, 8.6):
        attic.box(15+x, 17, .55, .16, 3.68, TRIM, .02)
    attic.box(15, 20.4, 18, .26, .24, TRIM, .02)
    for s in (-1, 1):
        side = (m.wall((15.2, -21.7), (15.2, TURN)) if s > 0 else m.wall((-15.2, TURN), (-15.2, FRONT)))
        for i in range(9):
            side.box(.4+i*.7, 16.06, .26, .36, .24, SHADE, .3)


def frame(face, s, z, w, h, t, tint, depth=.14):
    for u in (-1, 1):
        face.box(s+u*(w-t)/2, z, t, depth, h, tint, .02)
    face.box(s, z, w-2*t, depth, t, tint, .02)
    face.box(s, z+h-t, w-2*t, depth, t, tint, .02)


def medallion(m, face, s, z):
    """A plain round boss in place of the carved cartouche."""
    n = 16 if m.detail else 8
    for r, out, tint in ((.86, .1, TRIM), (.58, .16, FIELD)):
        for i in range(n):
            a, b = tau*i/n, tau*(i+1)/n
            m.tri(face.pt(s, z, out), face.pt(s+r*cos(a), z+r*sin(a), out),
                  face.pt(s+r*cos(b), z+r*sin(b), out), tint)


def facade(m):
    face = m.wall((-W, FRONT), (W, FRONT))
    n = 12 if m.detail else 6
    for x in BAYS:
        s = W+x
        face.arch(s, 6.5, 3.86, 5.45, TRIM, .06, n)
        face.arch(s, 6.7, 3.2, 4.95, SHUTTER, .12, n)
        face.panel(s, 12.5, 1.35, 1.35, SHUTTER, .1)
        if m.detail:
            for i in range(-2, 3):
                h = 4.95-1.6+(1.6**2-(i*.53)**2)**.5
                face.panel(s+i*.53, 6.7, .055, h-.04, MUNTIN, .15)
            for z in (7.36, 8.02, 8.68, 9.34, 10.0):
                face.panel(s, z, 3.2, .055, MUNTIN, .16)
            face.panel(s, 10.72, 2.84, .055, MUNTIN, .16)
            face.box(s, 11.5, .42, .34, .72, TRIM, .1)
            frame(face, s, 12.34, 1.67, 1.67, .16, TRIM)
            face.panel(s, 12.5, .05, 1.35, MUNTIN, .13)
            face.panel(s, 13.15, 1.35, .05, MUNTIN, .13)
            for t in (-1.35, 1.35):
                face.panel(s+t, 12.5, .7, 1.35, FIELD, .05)
            # Balustrade below the great window.
            face.box(s, 6.62, 3.5, .34, .13, TRIM, .12)
            for i in range(9):
                face.box(s+(i-4)*.36, 6.02, .15, .2, .6, TRIM, .12)
    for x in (-8.55, -7.4, -2.45, 2.45, 7.4, 8.55):
        s = W+x
        face.box(s, 5.9, .84, .34, 7.95, TRIM, .06)
        face.box(s, 13.85, 1.02, .5, .9, TRIM, .1)
        if m.detail:
            face.box(s, 5.9, 1.0, .5, .55, TRIM, .08)
            for t in (-.2, 0, .2):
                face.panel(s+t, 6.6, .07, 7.05, SHADE, .25)
            for t in (-.32, 0, .32):
                face.box(s+t, 14.02, .17, .16, .42, SHADE, .38)
    for x in (-12, 12):
        frame(face, W+x, 6.7, 4.2, 6.1, .34 if m.detail else .3, TRIM)
        face.panel(W+x, 7.04, 3.52, 5.42, FIELD, .03)
        medallion(m, face, W+x, 13.75)
        if m.detail:
            for i in range(12):
                for t in (-1.93, 1.93):
                    face.panel(W+x+t, 7.1+i*.45, .16, .24, SHADE, .115)
            for t in (-1.55, 1.55):
                face.panel(W+x+t, 13.6, 1.0, .3, TRIM, .08)
    for wall, s in ((m.wall((W, FRONT), (W, TURN)), 3.1), (m.wall((-W, TURN), (-W, FRONT)), 3.3)):
        frame(wall, s, 6.7, 4.7, 5.6, .3, TRIM)
        wall.panel(s, 7.0, 4.1, 5.0, FIELD, .03)


def street(m):
    face = m.wall((-W, FRONT), (W, FRONT))
    walls = [face, m.wall((W, FRONT), (W, TURN)), m.wall((-W, TURN), (-W, FRONT))]
    for wall in walls:
        wall.box(wall.length/2, 0, wall.length+.12, .24, .45, GRANITE, 0)
        wall.box(wall.length/2, 4.62, wall.length+.3, .36, .3, TRIM, 0)
        wall.box(wall.length/2, 5.55, wall.length+.5, .56, .35, TRIM, 0)
        if m.detail:
            for z in (1.0, 1.55, 2.1, 2.65, 3.2, 3.75, 4.3):
                wall.panel(wall.length/2, z, wall.length, .045, SHADE, .025)
    # Bronze doors. A few leaves show the lit lobby.
    for j, (x, w, leaves) in enumerate(((-12.2, 2.8, 3), (-4.9, 2.7, 3), (0, 3.7, 4), (4.9, 3.4, 4), (10.8, 4.6, 4))):
        s = W+x
        base = .75 if j == 0 else .08
        face.panel(s, base, w, 3.9-base, BLACK, .06)
        step = w/leaves
        for i in range(leaves):
            on = (j*3+i*5) % 7 in (1, 3, 5) and j
            face.panel(s+(i+.5)*step-w/2, base+.12, step-.22, 2.72-base,
                       warm("d9a765") if on else PANE, .09)
            if m.detail:
                face.panel(s+(i+.5)*step-w/2, 3.05, step-.2, .7, BRONZE, .09)
                for k in range(3):
                    face.panel(s+(i+.5)*step-w/2+(k-1)*(step-.2)/3.2, 3.13, .07, .54, BLACK, .11)
        if m.detail:
            for i in range(leaves+1):
                face.box(s+i*step-w/2, base, .12, .14, 3.9-base, BRONZE, .09)
            for z in (2.9, 3.8):
                face.box(s, z, w, .12, .11, BRONZE, .09)
    # Empty display frames.
    for x in (-8.8, 7.55):
        face.panel(W+x, 1.0, .98, 2.2, BRONZE, .1)
        face.panel(W+x, 1.2, .7, 1.7, "d9d2bf", .14)
        if m.detail:
            face.box(W+x, 3.2, 1.3, .28, .16, TRIM, .06)
            face.box(W+x, 3.36, .6, .22, .32, TRIM, .06)
    door = walls[1]
    door.panel(2.7, .08, 2.3, 3.7, BRONZE, .05)
    for t in (-.53, .53):
        door.panel(2.7+t, .2, .88, 2.6, PANE, .09)
    # Shallow dark canopy joining the marquee.
    m.box(-3.7, -22.1, 4.92, 22.9, .8, .55, BLACK)


def marquee(m):
    """Deep canopy over the west doors and an upright sign. All faces are blank."""
    x, w, y0, y1 = 10.7, 5.9, -25.2, -21.75
    ym, d = (y0+y1)/2, y1-y0
    m.box(x, ym, 3.95, w, d, .82, BLACK)
    if m.detail:
        m.box(x, ym, 3.86, w+.16, d+.1, .1, STEEL)
    n = 12 if m.detail else 6
    def crest(t):                       # t from -1 to 1, a low curved pediment
        return 4.77+.62*(.5+.5*cos(pi*t))
    pts = [-1+2*i/n for i in range(n+1)]
    for a, b in zip(pts, pts[1:]):
        # The curve faces Walnut Street and carries back to the wall.
        p, q = x+a*w/2, x+b*w/2
        m.quad((p, y0, 4.77), (q, y0, 4.77), (q, y0, crest(b)), (p, y0, crest(a)), BLACK)
        m.quad((p, y0, crest(a)), (q, y0, crest(b)), (q, y0+.35, crest(b)), (p, y0+.35, crest(a)), STEEL)
        m.quad((q, y0+.35, 4.77), (p, y0+.35, 4.77), (p, y0+.35, crest(a)), (q, y0+.35, crest(b)), BLACK)
    front = m.wall((x-w/2, y0), (x+w/2, y0))
    front.panel(w/2, 4.06, w-.5, .62, washed("bcb7aa"), .04)
    for side in (m.wall((x+w/2, y0), (x+w/2, y1)), m.wall((x-w/2, y1), (x-w/2, y0))):
        side.panel(d/2, 4.06, d-.5, .62, BLANK, .04)
    # Lamps are set in the soffit in small separate panels.
    for i in range(3):
        for j in range(2):
            u, v = x+(i-1)*1.8, ym+(j-.5)*1.6
            m.quad((u-.42, v+.42, 3.84), (u+.42, v+.42, 3.84), (u+.42, v-.42, 3.84), (u-.42, v-.42, 3.84),
                   warm("f1cf94"))
    if m.detail:
        for t in (-2.6, 2.6):
            m.wire((x+t, y0+.5, 4.8), (x+t, FRONT, 7.1), .035, STEEL)
        for t in (-2.95, 2.95):
            m.column(x+t, y0+.1, 4.77, .09, .3, BRONZE, 6, 0)
    m.light(x, -23.6, 1.3, 5.2, "ffd49a")
    m.light(x, -22.4, 3.2, 3.4, "ffd49a")
    # Wedge plan, narrow edge to the street.
    blade = [(11.8, -23.25), (12.2, -23.25), (12.5, -21.75), (11.5, -21.75)]
    m.prism(blade, 6.9, 13.2, BLACK, bottom=True)
    for a, b in ((blade[1], blade[2]), (blade[3], blade[0])):
        wall = m.wall(a, b)
        wall.panel(wall.length/2, 7.15, wall.length-.3, 5.8, BLANK, .03)
    for x in BAYS:
        m.light(x, -22.6, 8.6, 4.2, "ffdcae")


def galleries(m):
    """Covered exit galleries in the two narrow side passages."""
    path = [(-17.4, 15.55), (-12.0, 15.55), (-10.6, 13.95), (8.1, 13.95)]
    for s in (-1, 1):
        x0, x1 = s*15.1, s*16.25
        for (a, za), (b, zb) in zip(path, path[1:]):
            for drop, tint in ((0, STEEL), (2.75, BLACK)):
                deck = [(x0, a, za-drop), (x1, a, za-drop), (x1, b, zb-drop), (x0, b, zb-drop)]
                under = [(x, y, z-.16) for x, y, z in deck]
                if s < 0:
                    deck, under = deck[::-1], under[::-1]
                m.quad(*deck, tint)
                m.quad(*under[::-1], BLACK)
                lip = [(x1, a, za-drop-.2), (x1, b, zb-drop-.2), (x1, b, zb-drop), (x1, a, za-drop)]
                m.quad(*(lip if s > 0 else lip[::-1]), BLACK)
            rail = [(x1, a, za-2.75), (x1, b, zb-2.75), (x1, b, zb-1.7), (x1, a, za-1.7)]
            if m.detail:
                for h in (1.7, 2.05, 2.4):
                    m.wire((x1, a, za-h), (x1, b, zb-h), .03, BLACK)
                for i in range(max(1, round((b-a)/1.5))):
                    t = i/max(1, round((b-a)/1.5))
                    y, z = a+(b-a)*t, za+(zb-za)*t
                    m.wire((x1, y, z-2.75), (x1, y, z), .04, BLACK)
        m.box(s*15.68, -17.4, 12.8, 1.15, .08, 1.05, BLACK)
        side = m.wall((SIDE, TURN), (SIDE, BACK)) if s > 0 else m.wall((-SIDE, BACK), (-SIDE, TURN))
        def at(y):
            return y-TURN if s > 0 else BACK-y
        # Exit doors on the decks. Positions are estimates.
        for y in (-8, -2, 4):
            side.panel(at(y), 11.22, 1.3, 2.1, BLACK, .05)
        for y in (-6.8, 3.4):
            side.panel(at(y), .1, 1.9, 2.4, BLACK, .05)
        if m.detail:
            for y in (-14.4, -9.3, -4.2, .9, 6, 11.1, 16.2, 21.2):
                side.box(at(y), .1, .5, .12, 16.8, BRICK, .02)
        if s > 0:
            m.box(15.68, .2, 8.8, 1.15, 13.4, .16, BLACK)
            if m.detail:
                for h in (.5, 1.0):
                    m.wire((16.25, -6.5, 8.96+h), (16.25, 6.9, 8.96+h), .03, BLACK)
                for i in range(8):
                    y = -6.5+i*1.914
                    m.wire((16.25, y, 8.96), (16.25, y, 10), .035, BLACK)


def backstage(m):
    """Sparse openings in the brick stage house. Their layout is estimated."""
    west = m.wall((SIDE, STAGE), (SIDE, BACK))
    rear = m.wall((SIDE, BACK), (-SIDE, BACK))
    for wall, spots in ((west, (4.2, 10.6)), (rear, (3, 8, 22, 27))):
        for i, s in enumerate(spots):
            for f in range(3):
                z = 5.2+f*4.4
                on = (i*3+f*5+len(spots)) % 9 == 0
                wall.panel(s, z, 1.15, 1.9, window("c39a62") if on else PANE, .05)
                if m.detail:
                    wall.box(s, z-.2, 1.4, .2, .18, COPING, .04)
                    wall.panel(s, z+.92, 1.15, .07, MUNTIN, .08)
    rear.panel(15, .1, 4.4, 5.4, "53504b", .05)
    west.panel(5.2, .1, 2.6, 3.2, "53504b", .05)
    if m.detail:
        for z in (1.2, 2.3, 3.4, 4.5):
            rear.panel(15, z, 4.4, .06, BLACK, .07)


def rooftop(m):
    # Smoke monitor over the stage.
    x, y, hx, hy = .15, 15.75, 5.75, 3.55
    m.box(x, y, 24.3, 2*hx-.5, 2*hy-.5, 1.8, "a8aba8", top=False, bottom=False)
    a, b, c, d = [(p, q, 26.1) for p, q in rectangle(x, y, 2*hx, 2*hy)]
    e, f = (x-3.05, y, 27.6), (x+3.05, y, 27.6)
    m.quad(a, b, f, e, ZINC)
    m.quad(c, d, e, f, ZINC)
    m.tri(b, c, f, ZINC)
    m.tri(d, a, e, ZINC)
    if m.detail:
        ring = rectangle(x, y, 2*hx-.5, 2*hy-.5)
        for wall in m.walls(ring):
            wall.row(max(3, round(wall.length/1.5)), 24.75, 1.05, .95, PANE, .2)
        m.wire(e, f, .06, "dde2e3")
        for p, q in ((a, e), (d, e), (b, f), (c, f)):
            m.wire(p, q, .05, "dde2e3")
    # Timber water tank on steel legs.
    tx, ty, n = -11.8, 19.1, 20 if m.detail else 10
    m.column(tx, ty, 29.55, 2.35, 4.6, "7a6452", n, cap=False)
    m.column(tx, ty, 34.15, 2.6, 1.15, metal("a5a49d"), n, 0)
    m.box(tx, ty, 29.25, 4.2, 4.2, .3, STEEL)
    feet = rectangle(tx, ty, 3.4, 3.4)
    for p in feet:
        m.box(*p, 24.3, .26, .26, 4.95, STEEL, top=False, bottom=False)
    if m.detail:
        for z in (30.1, 30.9, 31.8, 32.8, 33.7):
            m.column(tx, ty, z, 2.39, .09, STEEL, n, cap=False)
        for p, q in zip(feet, feet[1:]+feet[:1]):
            m.wire((*p, 24.4), (*q, 29.2), .05, STEEL)
            m.wire((*q, 24.4), (*p, 29.2), .05, STEEL)
    # Three diagonal condensers on a raised steel frame.
    cx, cy, a = -11.8, 11.6, radians(-29.7)
    m.box(cx, cy, 25.35, 5.3, 1.9, .2, STEEL, a)
    for i in (-1, 0, 1):
        ux, uy = cx+i*1.75*cos(a), cy+i*1.75*sin(a)
        m.box(ux, uy, 25.55, 1.5, 1.7, 1.85, "c9c7bd", a)
        if m.detail:
            m.column(ux, uy, 27.4, .55, .06, STEEL, 10)
    for i in (-1, 1):
        m.box(cx+i*2.4*cos(a), cy+i*2.4*sin(a), 24.3, .2, 1.7, 1.05, STEEL, a, bottom=False)
    # Hatch on the west slope, front units and a round vent.
    m.box(11.4, -3, 17.4, 2.5, 2, 1.75, CREAM, bottom=False)
    for x, w in ((1.7, 1.2), (3.4, 1.0), (5.0, .75)):
        m.box(x, -19.2, 20.1, w, .9, 1.05, "bfc0ba", bottom=False)
    if m.detail:
        m.column(13.4, 19.9, 24.3, .32, .9, "b8b8b0", 8)
        m.column(-3.7, 4.5, 23.1, .2, .7, "b8b8b0", 6)


def build(m):
    shell(m)
    entablature(m)
    facade(m)
    street(m)
    marquee(m)
    galleries(m)
    backstage(m)
    rooftop(m)
