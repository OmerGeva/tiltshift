"""151 Front Street West, Toronto. A 1954 telegraph building, now a carrier hotel.

Local -Y faces Front Street and +X faces Simcoe Street. Zero is Front Street grade.
"""
from math import cos, sin, tau
from art import ashlar, brick, glass, metal, rectangle, standing_seam, warm

W, D = 93.98, 36.64
X, Y = W/2, D/2

PLACE = dict(name="151 Front Street West", at=[-79.384190325, 43.644644],
             group="attraction", angle=197.04, view=[0, 0, 17, 18.15, 52, 214],
             detail=60, replace=[[-X, -Y, X, Y]],
             lot=dict(ground=[-X-.3, -Y-.9, X+.9, Y+.2], surface="plaza"))

BRICK = brick("865647")
INFILL = brick("a56f60")
STONE = ashlar("b9b1a2")
COPING = metal("6b5248")
ROOF = "aaa395"
GLASS = glass("34424b")
TEAL = glass("37575e")
DARK = glass("20282e")
BLOCK = glass("8d9c9d")
FRAME = metal("2f3538")
SILVER = standing_seam("b4bab9")
SCREEN = standing_seam("8b8877")
STEEL = metal("9ba2a1")
WHITE = metal("c4c6bf")
FAN = metal("2b3033")
RAIL = metal("a3ad4d")
LIT = warm("6a6a64")

DECK, PARAPET, TOP = 34.1, 35.2, 38.2   # TOP is the surveyed mass
FLOORS = (16.6, 21.3, 26., 30.7)
BAYS = 30
PITCH = (W-2.4)/BAYS


def pane(face, s, z, w, h, lit=False, tint=GLASS, sill=True):
    if face.model.detail:
        face.panel(s, z-.1, w+.2, h+.2, FRAME, .05)
        if sill:
            face.panel(s, z-.3, w+.3, .2, STONE, .12)
    face.panel(s, z, w, h, LIT if lit else tint, .1)


def curtain_wall(face, a, b, z, h, cols, rows, seed, tint=TEAL):
    """Dark framed glazing. A few individual panes are occupied at night."""
    m, w = face.model, b-a
    face.panel((a+b)/2, z, w, h, FRAME, .08)
    face.panel((a+b)/2, z+.12, w-.24, h-.24, tint, .13)
    cw, rh = w/cols, h/rows
    for i in range(cols):
        for j in range(rows):
            if (i*7+j*5+seed) % 13 == 0:
                face.panel(a+(i+.5)*cw, z+j*rh+.1, cw-.2, rh-.2, LIT, .17)
    if m.detail:
        for i in range(1, cols):
            face.panel(a+i*cw, z, .13, h, FRAME, .21)
        for j in range(1, rows):
            face.panel((a+b)/2, z+j*rh-.06, w, .12, FRAME, .22)


def front(m):
    face = m.wall((-X, -Y), (X, -Y))
    at = lambda i: 1.2+(i+.5)*PITCH
    edge = lambda i: 1.2+i*PITCH
    # Pale third-floor band, broken by the three tall glazed bays.
    for a, b in ((4, 13), (17, 26)):
        face.panel((edge(a)+edge(b))/2, 10.75, edge(b)-edge(a), 3.7, STONE, .06)
        if m.detail:
            face.box((edge(a)+edge(b))/2, 10.6, edge(b)-edge(a), .4, .2, STONE)
    curtain_wall(face, edge(0)-.9, edge(4)-.2, 7.8, 8., 5, 4, 2)
    curtain_wall(face, edge(13)+.2, edge(15)-.15, 6.7, 8.6, 3, 4, 7)
    curtain_wall(face, edge(15)+.15, edge(17)-.2, 6.7, 8.6, 3, 4, 4)
    curtain_wall(face, edge(26)+.2, edge(30)+.9, 7.8, 8., 5, 4, 9)
    top = {0, 1, 2, 3, 13, 14, 15, 16, 26, 27, 28, 29}
    for a, b in ((0, 4), (13, 17), (26, 30)):
        curtain_wall(face, edge(a)-(.9 if a == 0 else 0), edge(b)+(.9 if b == 30 else 0),
                     30.5, 3.6, 5, 2, a+3)
    for i in range(BAYS):
        s = at(i)
        if i not in top:
            pane(face, s, 11.05, 2.08, 3.1, (i*5) % 17 == 3, sill=False)
            pane(face, s, 7.35, 1.95, 1.75, (i*7) % 23 == 4)
        for f, z in enumerate(FLOORS):
            if f == 3 and i in top:
                continue
            pane(face, s, z, 1.95, 1.75, (i*11+f*7+i*f) % 19 < 2)
    # Eight wide shopfront bays on stone piers. The two nearest Simcoe are bricked in.
    bay = W/8
    for i in range(8):
        s = (i+.5)*bay
        if i == 0:
            face.panel(s, 0, bay-1.4, 5.3, STONE, .08)
            face.panel(s, .12, bay-2., 3.25, DARK, .14)
            face.box(s, 3.4, bay-1.4, .7, 1.8, STONE, .1)
            for t in (-.9, .9):
                face.panel(s+t, .15, 1.5, 2.5, LIT, .19)
            if m.detail:
                face.box(s, 4.02, 5.2, .16, .62, STEEL, .53)  # blank sign panel
            m.light(*face.xy(s, 1.6), 2.7, 6, "ffd7a0")
        elif i > 5:
            face.panel(s, .5, bay-1.3, 4.7, INFILL, .06)
        else:
            curtain_wall(face, s-bay/2+.7, s+bay/2-.7, .45, 4.75, 5, 2, i*3+1, GLASS)
    for i in range(9):
        s = min(max(i*bay, .65), W-.65)
        face.box(s, 0, 1.3, .5, 5.35, STONE, .02)
        if m.detail and 0 < i < 8:
            face.box(s, 3.3, .42, .5, .75, FRAME, .45)
            m.light(*face.xy(s, .8), 3.2, 3.2, "ffd49a")


def rear(m):
    face = m.wall((X, Y), (-X, Y))
    face.box(W/2, 5.9, W, .4, .4, STONE, .02)
    n = 28
    pitch = (W-3)/n
    for i in range(n):
        s = 1.5+(i+.5)*pitch
        if i == 14:
            continue
        for f, z in enumerate((7.35, 11.3)+FLOORS):
            lit = (i*13+f*5+i*f) % 29 == 1
            if (i*5+f*11) % 31 == 0:
                pane(face, s, z, 1.9, 1.7, tint=SCREEN, sill=False)   # louvre
            elif f == 1:
                pane(face, s, z, 1.9, 2.5, lit, BLOCK)
                if m.detail:
                    face.panel(s, z+.35, .95, 1.1, GLASS, .16)
            else:
                pane(face, s, z, 1.95, 1.55, lit)
    # The riser that divides the two rear wings.
    s = 1.5+14.5*pitch
    face.box(s, 0, 1.1, .7, PARAPET+.6, BRICK, .1)
    if m.detail:
        for t in (-.85, .85):
            m.beam(face.pt(s+t, .3, .35), face.pt(s+t, 36.1, .35), .16, STEEL, 5)
    curtain_wall(face, 1.5, 11.5, .9, 3.5, 5, 1, 2, DARK)
    curtain_wall(face, 13.3, 21.3, .7, 3.8, 5, 2, 6, DARK)
    for s, w, h in ((29, 2.6, 3.6), (34, 1.6, 2.8), (41, 3.2, 3.6), (52, 4.6, 4.2),
                    (59, 4.6, 4.2), (66, 4.6, 4.2), (76, 1.6, 2.8), (84, 4, 3.4)):
        face.panel(s, .1, w, h, FAN, .08)
    m.light(*face.xy(56, 1.5), 4.6, 5, "ffd49a")


def ends(m):
    # Simcoe Street. Bay count and glazing positions are visual estimates.
    face = m.wall((X, -Y), (X, Y))
    pitch = (D-2.4)/11
    at = lambda i: 1.2+(i+.5)*pitch
    curtain_wall(face, 2.1, at(2)+1.3, 7.8, 8., 3, 4, 5)
    curtain_wall(face, at(7)-1.3, at(9)+1.3, 7.8, 8., 3, 4, 8)
    for i in range(11):
        for f, z in enumerate((7.35, 11.4)+FLOORS):
            if f < 2 and i in (0, 1, 2, 7, 8, 9):
                continue
            pane(face, at(i), z, 1.95, 1.75, (i*7+f*9+i*f) % 23 == 2)
    for i in range(5):
        s = (i+.5)*D/5
        if i in (0, 1):
            face.panel(s, .5, D/5-1.2, 4.7, INFILL, .06)
        else:
            curtain_wall(face, s-D/10+.6, s+D/10-.6, .5, 4.4, 3, 2, i+3, GLASS)
    for i in range(6):
        face.box(min(max(i*D/5, .6), D-.6), 0, 1.2, .5, 5.35, STONE, .02)
    # East end: a nearly blank brick wall behind the trees.
    face = m.wall((-X, Y), (-X, -Y))
    curtain_wall(face, D-6.6, D-.3, 30.5, 3.6, 3, 2, 6)
    face.panel(D/2, 0, D, 5.35, STONE, .05)
    face.box(D/2, 5.35, D, .3, .3, STONE, .02)


def unit(m, u, v, z, w, d, h, tint, top=None):
    """Roof boxes in survey directions: u toward York Street, v toward Front Street."""
    m.box(-u, -v, z, w, d, h, tint, top=top, bottom=False)


def disc(m, u, v, z, r, n=8):
    m.cap([(-u+r*cos(tau*i/n), -v+r*sin(tau*i/n)) for i in range(n)], z, FAN)


def tower_fan(m, u, v, z, size, h):
    unit(m, u, v, z, size, size, h, WHITE)
    m.column(-u, -v, z+h, size*.42, .45, STEEL, 14 if m.detail else 8, cap=FAN)
    if m.detail:
        for i in range(5):
            a = tau*i/5+.3
            r = size*.37
            m.tri((-u, -v, z+h+.5), (-u+r*cos(a), -v+r*sin(a), z+h+.5),
                  (-u+r*cos(a+.5), -v+r*sin(a+.5), z+h+.5), STEEL)


def cooler(m, u, v, z, w, d, nx, ny):
    unit(m, u, v, z, w, d, 1.5, WHITE)
    if m.detail:
        for i in range(nx):
            for j in range(ny):
                disc(m, u+((i+.5)/nx-.5)*w, v+((j+.5)/ny-.5)*d, z+1.54,
                     min(w/nx, d/ny)*.38, 6)


def rail(m, ring, z):
    if not m.detail:
        return
    pts = [(-u, -v) for u, v in ring]
    for a, b in zip(pts, pts[1:]+pts[:1]):
        for h in (.55, 1.1):
            m.wire((*a, z+h), (*b, z+h), .035, RAIL)
        n = max(1, round(((a[0]-b[0])**2+(a[1]-b[1])**2)**.5/4))
        for i in range(n):
            p = [a[k]+(b[k]-a[k])*i/n for k in (0, 1)]
            m.wire((*p, z), (*p, z+1.1), .035, RAIL)


def pipe(m, pts, r=.32):
    n = 6 if m.detail else 4
    for a, b in zip(pts, pts[1:]):
        m.beam((-a[0], -a[1], a[2]), (-b[0], -b[1], b[2]), r, WHITE, n)


def roof(m):
    # Tall metal screen above the Front and Simcoe corner.
    m.box(X-10.2, -Y+.45, PARAPET, 20.4, .5, TOP-PARAPET, SCREEN, bottom=False)
    m.box(X-.45, -Y+6.2, PARAPET, .5, 11, TOP-PARAPET, SCREEN, bottom=False)
    # Brick block with its paved deck at the southeast corner.
    unit(m, 40.55, -9.3, DECK, 12.5, 17.7, TOP-DECK, BRICK, ROOF)
    rail(m, [(34.6, -17.8), (46.5, -17.8), (46.5, -.8), (34.6, -.8)], TOP)
    unit(m, 41.5, -4.6, TOP, 5.6, 2.8, 1.9, WHITE)
    unit(m, 39.3, -12.5, TOP, 2.5, 6., 1.5, STEEL)
    unit(m, 45.3, -11.5, TOP, 1.5, 7, 1.8, SILVER)
    # Raised central plant deck, between the parapets.
    unit(m, -8.5, 3.6, DECK, 42., 13.6, 4.7, SCREEN, ROOF)
    P = DECK+4.7
    rail(m, [(-29.3, -3), (12.3, -3), (12.3, 10.2), (-29.3, 10.2)], P)
    for u in (-12.4, -9.5, -6.6):
        cooler(m, u, .8, P, 2.5, 5.2, 2, 4)
    for u in (-3, -.1, 2.8, 5.7):
        cooler(m, u, 3.2, P, 2.5, 4.6, 2, 3)
    for v in (1.2, 4.2, 7.2):
        cooler(m, 9.9, v, P, 4.4, 2.3, 4, 2)
    for u in (-23.5, -11):
        unit(m, u, 8.2, P, 10.5, 2.8, 1.5, FRAME)
    unit(m, -26, 2.2, P, 3.4, 6, 1.9, STEEL)
    # Long ribbed shed across the west half.
    unit(m, -18.6, -4.6, DECK, 4.7, 16.8, 8.2, SILVER)
    # Fans, sheds and tanks on the main roof.
    for u, v in ((16.4, 12.2), (23.3, 12.3)):
        tower_fan(m, u, v, DECK+1, 5.4, 4.2)
    tower_fan(m, 10.5, -8.2, DECK+.8, 4.8, 3.5)
    tower_fan(m, 30.2, -7.4, DECK+1, 5.6, 5.)
    unit(m, 36.2, 12.6, DECK, 15.5, 4.4, 4.4, SILVER)
    unit(m, 38, 4.6, DECK, 5, 4.2, 4.6, WHITE)
    unit(m, 25, 3.6, DECK, 7.5, 5.2, 3.6, STEEL)
    unit(m, 18.6, 3.2, DECK, 3, 6.6, 4.4, SILVER)
    for v in (-11.4, -15.3):
        unit(m, 16.6, v, DECK, 14.6, 3.1, 3.4, FRAME)
        m.beam((-12.8, -v, DECK+4.1), (-19.6, -v, DECK+4.1), .72, STEEL, 8 if m.detail else 5)
    unit(m, 28.8, -14.9, DECK, 8, 3, 2.7, "9c5747")
    unit(m, -3.4, -8.6, DECK, 8.6, 8, 3.4, SCREEN, ROOF)
    unit(m, -7, -15, DECK, 9.5, 3.6, 2.8, WHITE)
    # Simcoe Street end: skylights, cooling drums and white tanks.
    unit(m, -38.7, 11.6, DECK, 13, 8.6, 1.9, SCREEN, ROOF)
    if m.detail:
        for u in (-42, -36.5):
            unit(m, u, 11.6, DECK+1.9, 1.3, 7, .35, DARK)
    unit(m, -34, .6, DECK, 4.2, 7.5, 5., SILVER)
    for u, v in ((-42.7, .8), (-42.7, -3.6), (-28.5, .2), (-28.5, -4.2)):
        m.column(-u, -v, DECK, 1.35, 5.6, STEEL, 12 if m.detail else 6, cap=FAN)
    unit(m, -41, -9.4, DECK, 6.4, 3.4, 4.6, WHITE)
    unit(m, -39.5, -14.7, DECK, 7, 3.4, 5., WHITE)
    cooler(m, -29.2, -9.6, DECK+2.6, 5.2, 3, 4, 2)
    unit(m, -29.2, -9.6, DECK, 4.8, 2.6, 2.6, FRAME)
    rail(m, [(-45.6, -17), (-22.6, -17), (-22.6, 5.4), (-45.6, 5.4)], DECK+2.3)
    # Large exposed pipe runs, kept in the distant roof too.
    pipe(m, [(-27, 12.2, DECK+3), (-13.5, 12.2, DECK+3), (-9.5, 13.2, DECK+3), (-9.5, 13.2, DECK)], .4)
    pipe(m, [(-37, -12, DECK+5.9), (-24, -12, DECK+5.9), (-22.6, -13.2, DECK+5.9), (-22.6, -13.2, DECK)], .4)
    pipe(m, [(21, 9, DECK+5), (23, -5, DECK+5), (23, -11, DECK+1)], .3)
    pipe(m, [(-44, 4.6, DECK+2.6), (-22, 4.6, DECK+2.6)], .24)
    pipe(m, [(14, 9.4, DECK+3.6), (43, 9.4, DECK+3.6)], .24)
    if m.detail:
        roof_detail(m, P)
    # Flue and corner aerials.
    m.column(-13.6, -9.8, DECK, .38, 8.2, STEEL, 8 if m.detail else 5)
    for u, v in ((45.8, 17.4), (46.4, 13.2), (-45.8, 17)):
        m.beam((-u, -v, PARAPET), (-u, -v, PARAPET+2.9), .13, WHITE, 4)


def roof_detail(m, P):
    """Racks, ducts and small cabinets that fill the gaps between large units."""
    # Pipe racks along the plant deck and down to the main roof.
    for k in range(4):
        v = 5.95+k*.42 if k < 2 else -2.2-k*.35
        pipe(m, [(-28.5, v, P+.55), (7, v, P+.55)], .13)
    for u in range(-27, 8, 5):
        unit(m, u, 6.15, P, .2, 1.3, .42, STEEL)
    for k, v in enumerate((-10.4, -9.9, -6.2)):
        pipe(m, [(3, v, DECK+.6+k*.5), (7.4, v, DECK+.6+k*.5)], .15)
    for v in (15.6, 16.2):
        pipe(m, [(-26, v, DECK+.7), (28, v, DECK+.7)], .15)
        for u in range(-24, 28, 8):
            unit(m, u, v, DECK, .25, .5, .56, STEEL)
    for v in (-1.2, -5.8):
        pipe(m, [(-45, v, DECK+1.1), (-22, v, DECK+1.1)], .15)
    # Supports below the raised pipe loops.
    for u, v, h in ((-26, 12.2, 2.6), (-20, 12.2, 2.6), (-14, 12.2, 2.6), (-35, -12, 5.5),
                    (-30, -12, 5.5), (-25, -12, 5.5), (18, 9.4, 3.3), (30, 9.4, 3.3)):
        m.beam((-u, -v, DECK), (-u, -v, DECK+h), .11, FRAME, 4)
    # Cabinets and vents.
    for u, v, w, d, h, tint in (
            (3.2, -4.8, 2, 1.6, 2.1, WHITE), (5.4, -13.5, 3.4, 2, 2.3, STEEL),
            (1.6, -13.6, 2.6, 2.2, 1.6, WHITE), (4.4, -16.4, 5.4, 1.4, 1.2, STEEL),
            (-13.3, -14.8, 2, 4, 1.7, STEEL), (-13.4, -5.2, 2.4, 2.6, 1.9, WHITE),
            (16.6, -4.9, 2.4, 2.6, 2., WHITE), (23.6, -4, 1.6, 2.4, 2.3, STEEL),
            (32, 5.8, 1.8, 2.8, 2.2, WHITE), (30.8, 1.6, 2.6, 1.4, 1.7, STEEL),
            (43.6, 6.6, 2.4, 3.6, 1.9, STEEL), (43.8, 2, 2.2, 2.4, 2.4, WHITE),
            (-45, -10, 1.3, 3.8, 1.9, STEEL), (-35.2, -5.6, 2.8, 2.4, 2., STEEL),
            (-25, -14.8, 4, 2.4, 1.8, WHITE), (-31, -15.2, 3.6, 2, 1.5, STEEL)):
        unit(m, u, v, DECK, w, d, h, tint)
        disc(m, u, v, DECK+h+.04, min(w, d)*.33)
    for u, v in ((-15, -12.5), (8, -5), (13.6, 4.5), (21.5, -1.4), (28, 9), (37, 8.2), (-32, 8)):
        m.column(-u, -v, DECK, .28, 1.7, STEEL, 6, cap=FAN)
    # Vents on the southeast paved deck and louvres on the brick block.
    pipe(m, [(36.2, -8.6, TOP+.7), (39.2, -8.6, TOP+.7)], .3)
    for v in (-5.6, -3.6):
        disc(m, 41.5+(v+4.6)*1.2, -4.6, TOP+1.94, .8)
    # Tank straps and guards beside Simcoe Street and the rear lane.
    rail(m, [(9, -17.2), (24.2, -17.2), (24.2, -9.5), (9, -9.5)], DECK+3.4)
    rail(m, [(13.4, 9.2), (26.4, 9.2), (26.4, 15.3), (13.4, 15.3)], DECK+1)
    rail(m, [(-46, 2), (-30, 2), (-30, 16.5), (-46, 16.5)], DECK+1.9)


def build(m):
    shell = rectangle(0, 0, W, D)
    inner = rectangle(0, 0, W-.9, D-.9)
    m.sides(shell, -.4, shell, PARAPET, BRICK)
    m.cap(shell, PARAPET, COPING, [inner[::-1]])
    for face in m.walls(inner[::-1]):
        face.panel(face.length/2, DECK, face.length, PARAPET-DECK, BRICK, 0)
    m.cap(inner, DECK, ROOF)
    front(m)
    rear(m)
    ends(m)
    roof(m)
