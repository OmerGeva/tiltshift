"""One Grant Avenue, the 1910 Savings Union Bank. Local metres. See source.json.

+X faces Grant Avenue and -Y faces O'Farrell Street after the 9 degree turn.
Wall planes, ledges, roof steps and the dome profile follow USGS laser returns.
Openings, mouldings and ornament are drawn by eye and simplified.
"""
from math import cos, pi, sin

from art import ashlar, circle, edges, glass, metal, warm, window

PLACE = dict(name="One Grant Avenue", at=[-122.4051777, 37.7870013], angle=9,
             group="building", order=90, view=[0, -1, 14, 19.85, 54, -53], detail=60,
             replace=[[(-13.6, -11.4), (12, -11.4), (12, -10.4), (14, -10.4),
                       (14, 10.4), (12, 10.4), (12, 10.9), (-13.6, 10.9)]])

STONE = ashlar("c9c8c3")
TRIM = "d2d1cc"
SHADE = "aeaeaa"
DECK = "a3a5a3"
DOME = "dcdfdd"
DARK = glass("2e3539")
IRON = metal("2b2d2f")
BRONZE = metal("6a6558")

W, S, E, N = -14.35, -12.15, 11.7, 12.0       # main wall faces, N inside the party wall
FRONT, P0, P1 = 13.15, -10.3, 8.9             # portico
AXIS = -.7                                    # centre line of the Grant Avenue front
PORCH = 11.0                                  # wall behind the columns
RECESS = -11.8                                # O'Farrell wall between pilasters
CENTRE = (-1.25, -.65)                        # dome
COLUMNS = [AXIS+d for d in (-9.0, -5.55, -2.05, 2.05, 5.55, 9.0)]
SOUTH_BAYS = [-8.3, -4.8, -1.3, 2.2, 5.7]
EAST_BAYS = [AXIS+d for d in (-7.28, -3.8, 3.8, 7.28)]


def plan(o=0.):
    """Entablature outline, moved out by o. The north side meets a party wall."""
    return [(W-o, S-o), (E+o, S-o), (E+o, P0-o), (FRONT+o, P0-o),
            (FRONT+o, P1+o), (E+o, P1+o), (E+o, N), (W-o, N)]


def crown(o=0.):
    """Upper block: four short wings with cut corners between them."""
    return [(-7.4-o, -11.75-o), (5.2+o, -11.75-o), (5.2+o, -10.6-o), (8.65+o, -7-o),
            (9.8+o, -7-o), (9.8+o, 5.9+o), (8.65+o, 5.9+o), (5.2+o, 9.3+o),
            (5.2+o, N), (-7.4-o, N), (-7.4-o, 9.3+o), (-11.1-o, 5.9+o),
            (-12.4-o, 5.9+o), (-12.4-o, -7-o), (-11.1-o, -7-o), (-7.4-o, -10.6-o)]


def shelf(m, inner, outer, z, tint, up=True):
    """A flat ring between two outlines, seen from above or from below."""
    for (a, b), (c, d) in zip(edges(inner), edges(outer)):
        ring = [(*c, z), (*d, z), (*b, z), (*a, z)]
        m.quad(*(ring if up else ring[::-1]), tint)


def block(m, x0, x1, y0, y1, z0, z1, tint, top=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, tint, top=top, bottom=bottom)


def tall_window(m, w, s, bay, width=1.65, low=1.7, high=9.6, awning=True):
    """Dark banking hall window. A few keep a lamp behind one middle pane."""
    w.panel(s, low, width, high-low, DARK, .04)
    if bay in (1, 6, 8):
        w.panel(s, 6.45, width-.2, 1.5, window("4a5052"), .1)
    if awning:
        w.box(s, 4.15, width+.35, 1.15, .2, IRON, .6)
    if not m.detail:
        return
    for z in (4.4, 6.3, 8.0):
        w.panel(s, z, width, .1, IRON, .08)
    for k in (-1, 1):
        w.panel(s+k*(width/2-.04), low, .08, high-low, IRON, .08)
        if awning:
            m.beam(w.pt(s+k*(width/2+.1), 4.15, 1.1), w.pt(s+k*(width/2+.1), 2.2, .1), .035, IRON, 3)
    # Raised stone panel and ledge above every opening.
    w.box(s, 10.15, width+.7, .14, .13, TRIM, .07)
    w.panel(s, 10.6, width+.5, 1.25, SHADE, .03)
    w.panel(s, 10.7, width+.3, 1.05, STONE, .06)


def lower_walls(m):
    core = [(W, RECESS), (PORCH, RECESS), (PORCH, N), (W, N)]
    m.sides(core, -2.5, core, 12.3, STONE)
    # Broad corner piers, then flat pilasters between the O'Farrell windows.
    block(m, W-.02, -9.75, S, RECESS+.1, -2.5, 12.3, STONE)
    block(m, 7.15, E, S, P0+.1, -2.5, 12.3, STONE)
    block(m, PORCH-.4, E, P1-.1, N, -2.5, 12.3, STONE)
    for a, b in zip(SOUTH_BAYS, SOUTH_BAYS[1:]):
        block(m, (a+b)/2-.68, (a+b)/2+.68, S, RECESS+.1, -2.5, 12.3, STONE)
    south = m.wall((W, RECESS), (PORCH, RECESS))
    for i, x in enumerate(SOUTH_BAYS):
        s = x-W
        if i == 2:
            # Side door below a shorter window.
            tall_window(m, south, s, i, low=5.3, awning=False)
            south.panel(s, -.6, 1.5, 4.2, DARK, .05)
            south.box(s, 3.75, 2.0, .4, .35, TRIM, .2)
        else:
            tall_window(m, south, s, i)
    # Granite plinth. It steps back at the side door.
    door = SOUTH_BAYS[2]
    for a, b in ((W-.15, door-.75), (door+.75, E+.15)):
        block(m, a, b, S-.18, RECESS+.2, -2.5, 1.5, TRIM)
    block(m, W-.15, W+.2, S-.18, N, -2.5, 1.5, TRIM)
    block(m, 11, E+.15, S-.18, P0+.1, -2.5, 1.5, TRIM)
    if m.detail:
        for a, b in ((W-.08, -9.7), (7.1, E+.08)):
            block(m, a, b, S-.09, S+.1, 1.5, 1.85, TRIM)
            block(m, a, b, S-.09, S+.1, 11.75, 11.95, TRIM)
        for a, b in zip(SOUTH_BAYS, SOUTH_BAYS[1:]):
            block(m, (a+b)/2-.75, (a+b)/2+.75, S-.09, S+.1, 11.75, 11.95, TRIM)
        west = m.wall((W, N), (W, S))
        for i in range(6):
            west.panel(2+i*3.8, 1.5, 1.3, 10.8, TRIM, .05)


def porch(m):
    w = m.wall((PORCH, P0), (PORCH, P1))
    for i, y in enumerate(EAST_BAYS):
        tall_window(m, w, y-P0, 5+i, width=1.6)
    # Tall doorway with a bracketed stone hood.
    s = AXIS-P0
    w.box(s, -.3, 3.3, .3, 7.1, TRIM, .12)
    w.panel(s, -.3, 2.15, 6.0, DARK, .3)
    w.panel(s, 4.0, 1.75, 1.35, warm("6d6251"), .34)
    w.box(s, 7.15, 4.3, .85, .4, TRIM, .4)
    if m.detail:
        w.panel(s, 6.1, 2.7, .75, STONE, .3)
        w.panel(s, 3.55, 2.15, .16, BRONZE, .36)
        w.panel(s, -.3, .1, 3.9, BRONZE, .36)
        for k in (-1, 1):
            w.box(s+k*1.75, 6.1, .32, .55, 1.05, TRIM, .3)
            w.panel(s+k*.98, -.3, .14, 5.9, BRONZE, .36)
    # Raised floor on either side of the entrance, and the column pedestals.
    block(m, PORCH, 12.95, P0, COLUMNS[2]+.6, -2.5, 1.2, SHADE, top=DECK)
    block(m, PORCH, 12.95, COLUMNS[3]-.6, P1, -2.5, 1.2, SHADE, top=DECK)
    x = 12.42
    flutes = 18
    for y in COLUMNS:
        m.box(x, y, -2.5, 1.86, 1.8, 4.0, TRIM, bottom=False)
        n = 16 if m.detail else 10
        m.column(x, y, 1.5, .88, .28, TRIM, n)
        m.column(x, y, 1.78, .8, .24, TRIM, n)
        if m.detail:
            def ring(r):
                return [(x+(r if i % 2 else r*.92)*cos(pi*i/flutes),
                         y+(r if i % 2 else r*.92)*sin(pi*i/flutes)) for i in range(2*flutes)]
            m.sides(ring(.71), 2.02, ring(.61), 11.6, TRIM)
        else:
            m.column(x, y, 2.02, .69, 9.58, TRIM, 8, upper=.6, cap=False)
        # Ionic capital: two scrolls run through below a square slab.
        for k in (-1, 1):
            c = y+k*.62
            m.beam((x-.68, c, 11.72), (x+.72, c, 11.72), .33, TRIM, 10 if m.detail else 6)
            face = [(x+.72, c+.33*cos(2*pi*i/10), 11.72+.33*sin(2*pi*i/10)) for i in range(10)]
            for i in range(1, 9):
                m.tri(face[0], face[i], face[i+1], TRIM)
            if m.detail:
                eye = [(x+.75, c+.13*cos(2*pi*i/6), 11.72+.13*sin(2*pi*i/6)) for i in range(6)]
                for i in range(1, 5):
                    m.tri(eye[0], eye[i], eye[i+1], SHADE)
        m.box(x, y, 11.72, 1.3, 1.24, .4, TRIM, bottom=False)
        m.box(x, y, 12.1, 1.5, 1.66, .2, TRIM)
    # Ceiling between the columns and the wall.
    m.quad((PORCH, P0, 12.3), (PORCH, P1, 12.3), (FRONT, P1, 12.3), (FRONT, P0, 12.3), SHADE)


def entablature(m):
    m.sides(plan(), 12.3, plan(), 14.9, STONE)
    if m.detail:
        for z, h, o in ((13.2, .16, .1), (14.62, .2, .14)):
            m.sides(plan(o), z, plan(o), z+h, TRIM)
            shelf(m, plan(), plan(o), z+h, TRIM)
            shelf(m, plan(), plan(o), z, TRIM, False)
        # Dentil courses follow the south, west and Grant Avenue edges.
        for k, w in enumerate(m.walls(plan(.28))):
            if k in (1, 2, 4, 5, 6):
                continue
            n = round(w.length/.62)
            for i in range(n):
                w.box((i+.5)*w.length/n, 14.93, .31, .26, .25, TRIM, .13)
    m.sides(plan(.28), 14.85, plan(.28), 15.2, SHADE)
    shelf(m, plan(), plan(.28), 14.85, SHADE, False)
    shelf(m, plan(.28), plan(1.05), 15.2, SHADE, False)
    m.sides(plan(.95), 15.2, plan(1.05), 15.65, TRIM)
    inner = [(-14.3, -12.1), (11.6, -12.1), (11.6, P0), (11.6, P0),
             (11.6, P1), (11.6, P1), (11.6, N), (-14.3, N)]
    shelf(m, inner, plan(1.05), 15.65, SHADE)


def pediment(m):
    y0, y1, foot, ridge = P0-1.05, P1+1.05, 15.66, 19.42
    back, face, field = 11.6, 14.2, 13.3
    thick = .72
    # Recessed field, then two raking cornices with a visible underside.
    m.tri((field, y0, foot), (field, y1, foot), (field, AXIS, ridge-.1), STONE)
    slope = (ridge-foot)/(AXIS-y0)
    low = y0+thick/slope
    high = y1-thick/slope
    a, b = (y0, foot), (AXIS, ridge)
    c, d = (AXIS, ridge-thick), (low, foot)
    m.quad((face, *d), (face, *c), (face, *b), (face, *a), TRIM)
    m.quad((face, *c), (face, high, foot), (face, y1, foot), (face, *b), TRIM)
    m.quad((field, *d), (field, *c), (face, *c), (face, *d), SHADE)
    m.quad((field, *c), (field, high, foot), (face, high, foot), (face, *c), SHADE)
    m.quad((back, *a), (face, *a), (face, *b), (back, *b), SHADE)
    m.quad((back, *b), (face, *b), (face, y1, foot), (back, y1, foot), SHADE)
    # A plain roundel and two plain wing shapes stand for the relief.
    def disc(r, x, tint, n):
        p = [(x, AXIS+r*cos(2*pi*i/n), 17.08+r*sin(2*pi*i/n)) for i in range(n)]
        for i in range(1, n-1):
            m.tri(p[0], p[i], p[i+1], tint)
    n = 20 if m.detail else 10
    m.beam((field, AXIS, 17.08), (field+.2, AXIS, 17.08), 1.02, SHADE, n)
    disc(1.02, field+.2, SHADE, n)
    disc(.74, field+.24, TRIM, n)
    if m.detail:
        for k in (-1, 1):
            p = [(field+.08, AXIS+k*u, z) for u, z in
                 ((1.25, 16.45), (2.4, 16.2), (4.0, 16.55), (3.3, 17.15), (1.35, 17.3))]
            for i in range(1, 4):
                t = (p[0], p[i], p[i+1])
                m.tri(*(t if k > 0 else t[::-1]), TRIM)
        # Small blocks below both raking edges.
        for side in (-1, 1):
            for i in range(1, 15):
                y = AXIS+side*i*.6
                z = ridge-thick-abs(y-AXIS)*slope
                if z-.24 > foot:
                    m.box(field+.2, y, z-.24, .4, .28, .26, TRIM)
    # White flagpole behind the peak.
    m.column(12.4, AXIS, 18.8, .13, 12.35, "e6e7e4", 8 if m.detail else 5, upper=.07)
    m.column(12.4, AXIS, 31.15, .17, .28, metal("8f8a78"), 8 if m.detail else 5)


def attic(m):
    ring = [(-14.3, -12.1), (11.6, -12.1), (11.6, N), (-14.3, N)]
    def move(o):
        return [(-14.3-o, -12.1-o), (11.6+o, -12.1-o), (11.6+o, N), (-14.3-o, N)]
    m.sides(ring, 15.65, ring, 19.4, STONE)
    m.cap(ring, 19.4, DECK)
    # Crest. Leaf shapes are plain cut-outs along the three exposed sides.
    top = 19.72 if m.detail else 19.98
    m.sides(move(.24), 19.2, move(.24), top, TRIM)
    shelf(m, ring, move(.24), 19.2, SHADE, False)
    shelf(m, move(-.2), move(.24), top, "8f918e")
    m.sides(move(-.2)[::-1], 19.4, move(-.2)[::-1], top, TRIM)
    walls = m.walls(ring)
    for k in (0, 1, 3):
        w = walls[k]
        if m.detail:
            n = round(w.length/.8)
            for i in range(n+1):
                s = min(w.length-.05, max(.05, i*w.length/n))
                big = i % 2 == 0
                a, h = (.4, .56) if big else (.36, .34)
                p = [(-a*.8, 0), (a*.8, 0), (a, h*.5), (0, h), (-a, h*.5)]
                q = [w.pt(s+u, top-.01+v, .12) for u, v in p]
                for j in range(1, 4):
                    m.tri(q[0], q[j], q[j+1], TRIM)
                    m.tri(q[0], q[j+1], q[j], SHADE)
            for i in range(8):
                s = 1.1+(w.length-2.2)*i/7
                if k != 1 or not 2.5 < s < 20.2:
                    w.panel(s, 15.7, .85, 3.45, TRIM, .06)


def upper_block(m):
    m.sides(crown(), 19.4, crown(), 22.65, STONE)
    shelf(m, crown(), crown(.55), 22.65, SHADE, False)
    m.sides(crown(.42), 22.65, crown(.55), 23.2, TRIM)
    m.cap(crown(.55), 23.2, SHADE)
    walls = m.walls(crown())
    for k in (0, 4, 12):
        w = walls[k]
        for i in (-1, 0, 1):
            w.panel(w.length/2+i*3.55, 20.75, 1.05, 1.1, DARK, .04)
            if m.detail:
                w.box(w.length/2+i*3.55, 20.6, 1.25, .14, .12, TRIM, .07)
    # Rooftop rooms against the taller neighbour, a tank and the west duct.
    block(m, -6.8, -2.8, 8.9, N, 23.2, 25.75, "bfc0bc", top=DECK)
    block(m, 3.5, 7.0, 8.1, N, 19.4, 26.15, "bfc0bc", top=DECK)
    block(m, -13.1, -11.2, 6.7, N, 19.4, 21.9, "b8b9b5", top=DECK)
    block(m, 8.8, 10.3, 6.85, 9, 19.4, 20.3, metal("9ea3a3"))
    block(m, -16, -13.3, -10.3, -9.3, 19.35, 20.3, metal("9ea3a3"), bottom=True)
    block(m, -16, -14.36, -10.3, -9.3, 14.2, 19.35, metal("9ea3a3"), top=False, bottom=True)
    block(m, -16, -14.36, -9.3, -7.5, 15.7, 17.5, metal("9ea3a3"), bottom=True)
    m.column(-9.95, -10.65, 19.4, .75, 1.8, metal("a9aeac"), 14 if m.detail else 8)
    if m.detail:
        east = m.wall((7.0, 8.1), (7.0, N))
        east.panel(1.4, 23.9, 1.3, 1.5, metal("63686a"), .04)
        for i in range(5):
            east.panel(1.4, 24.05+i*.28, 1.3, .08, metal("a3a7a6"), .07)


def dome(m):
    x, y = CENTRE
    n = 56 if m.detail else 32
    m.lathe(x, y, [(10.95, 23.2), (10.95, 24.6), (10.25, 24.62), (10.25, 25.15), (9.55, 25.2)], TRIM, n)
    shell = [(9.55, 25.2), (9.15, 25.67), (8.75, 26.11), (8.25, 26.65), (7.75, 27.14),
             (7.25, 27.59), (6.75, 28.0), (6.25, 28.38), (5.75, 28.71), (5.25, 29.01),
             (4.75, 29.28), (4.25, 29.52), (3.75, 29.73), (3.1, 29.95)]
    m.lathe(x, y, shell if m.detail else [shell[i] for i in (0, 3, 6, 9, 13)], DOME, n)
    # Dark ringed skylight and small pale cap at the crown.
    m.lathe(x, y, [(3.1, 29.95), (3.1, 30.13), (2.85, 30.17)], metal("a7aaa7"), n)
    m.lathe(x, y, [(2.85, 30.17), (1.8, 30.52), (.6, 30.72)], glass("59605f"), n)
    m.column(x, y, 30.7, .6, .5, "d5d8d5", 12 if m.detail else 8, cap=False)
    m.lathe(x, y, [(.6, 31.2), (0, 31.45)], "d5d8d5", 12 if m.detail else 8)
    if m.detail:
        for i in range(16):
            a = 2*pi*i/16
            m.beam((x+2.8*cos(a), y+2.8*sin(a), 30.2), (x+.65*cos(a), y+.65*sin(a), 30.74),
                   .035, metal("a7aaa7"), 3)


def banners(m):
    """The two blade panels stay blank."""
    m.box(14.15, AXIS+.1, 7.0, 1.4, .09, 4.85, "33363a")
    m.box(SOUTH_BAYS[2]+.05, -13.4, 4.2, .09, 1.4, 7.6, "33363a")
    if m.detail:
        m.beam((13.1, AXIS+.1, 11.92), (15.0, AXIS+.1, 11.92), .05, IRON, 4)
        m.beam((SOUTH_BAYS[2]+.05, -11.8, 11.87), (SOUTH_BAYS[2]+.05, -14.25, 11.87), .05, IRON, 4)


def build(m):
    lower_walls(m)
    porch(m)
    entablature(m)
    pediment(m)
    attic(m)
    upper_block(m)
    dome(m)
    banners(m)
