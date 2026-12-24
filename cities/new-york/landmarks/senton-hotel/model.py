"""Senton Hotel, 39 West 27th Street. Local -Y faces the street, +X runs east.

The outline and three roof levels follow the city survey. Facade bays, storey
divisions, the east light court and the roof equipment are estimates by eye.
"""
from art import ashlar, brick, glass, metal, warm

FRONT = -13.55
WEST, EAST = -7.52, 7.95
MAIN, REAR, NOTCH, COURT = 26.2, 31.5, 27.8, 4.4   # roof levels above the street

PLACE = dict(name="Senton Hotel", at=[-73.9897342, 40.7451444], angle=-29,
             group="building", view=[0, -10, 17, 19.35, 49, 95], detail=60,
             replace=[[0, 0, 8, 8]])

TAN = brick("bd9468")
SIDE = brick("a47f62")
BASE = ashlar("84a097")
BAND = "9db3a9"
CROWN = "5c8580"
TRIM = "4f4741"
TEAL = "5f827b"
PALE = "c9b591"
IRON = metal("3d4242")
CORNICE = "8d9488"
SOFFIT = metal("4b4842")
ROOF = "b3afa2"
COPING = "9a9486"
NAVY = "2b3f72"
DARK = [glass(c) for c in ("33434c", "2c3b45", "3b4a51")]
LAMP = [warm(c) for c in ("ffc98a", "ffd9a6")]

BAYS = (2.92, 7.735, 12.55)
# Occupied rooms on the front, as (storey, sash from the west).
OCCUPIED = {(2, 3), (3, 0), (3, 4), (4, 5), (5, 1), (5, 2), (6, 4), (7, 0), (7, 3)}


def sash(floor, i):
    if (floor, i) in OCCUPIED:
        return LAMP[(floor+i) % 2]
    return DARK[(floor*5+i*3) % 3]


def shell(m):
    """Every exposed wall has one face, starting at the roof it rises from."""
    main = [(WEST, FRONT), (EAST, FRONT), (EAST, -4.2), (5.5, -1.6), (5.5, 3.2),
            (4.1, 5), (4.1, 5.8), (-.3, 5.8), (-.3, -4.3), (-6.3, -4.3), (WEST, -4.3)]
    upper = [(-6.3, -4.3), (-.3, -4.3), (-.3, 5.8), (4.1, 5.8), (5.7, 5.8), (5.7, 13.49),
             (-1.9, 13.49), (-1.9, 11.35), (WEST, 11.35), (WEST, 4.6), (-6.3, 3.1)]
    notch = [(WEST, 11.35), (-1.9, 11.35), (-1.9, 13.49), (WEST, 13.49)]

    def walls(ring, top, starts):
        for wall, z in zip(m.walls(ring), starts):
            if z is not None:
                wall.panel(wall.length/2, z, wall.length, top-z,
                           TAN if wall.a == (WEST, FRONT) else SIDE, 0)
        m.cap(ring, top, ROOF)

    walls(main, MAIN, [0, 0, COURT, COURT, COURT, COURT, None, None, None, COURT, 0])
    walls(upper, REAR, [MAIN, MAIN, MAIN, COURT, COURT, 0, NOTCH, NOTCH, 0, COURT, COURT])
    walls(notch, NOTCH, [None, None, 0, 0])

    # Low roofs at the bottom of the two light courts.
    east = [(EAST, -4.2), (EAST, 13.49), (5.7, 13.49), (5.7, 5.8), (4.1, 5.8),
            (4.1, 5), (5.5, 3.2), (5.5, -1.6)]
    west = [(WEST, -4.3), (-6.3, -4.3), (-6.3, 3.1), (WEST, 4.6), (WEST, 6.08),
            (-9.07, 6.08), (-9.07, -.89), (WEST, -.89)]
    m.cap(east, COURT, COPING)
    m.cap(west, COURT, COPING)
    m.wall((EAST, 13.49), (5.7, 13.49)).panel(1.125, 0, 2.25, COURT, SIDE, 0)

    for wall in m.walls(upper):
        wall.box(wall.length/2, REAR, wall.length, .28, .3, COPING, -.14)
    return main, upper


def outlined(wall, s, z, w, h, depth, border=.2):
    """A projecting architrave on three sides of an opening."""
    for e in (-1, 1):
        wall.box(s+e*(w+border)/2, z, border, depth, h, TRIM, depth/2)
    wall.box(s, z+h, w+border*2, depth, border, TRIM, depth/2)


def awning(m, wall, s, z, w, h, out):
    a, b = s-w/2, s+w/2
    m.quad(wall.pt(a, z+.28, out), wall.pt(b, z+.28, out),
           wall.pt(b, z+h, .16), wall.pt(a, z+h, .16), NAVY)
    m.quad(wall.pt(a, z, out), wall.pt(b, z, out),
           wall.pt(b, z+.28, out), wall.pt(a, z+.28, out), "24345f")
    for t, flip in ((a, False), (b, True)):
        p = [wall.pt(t, z, .16), wall.pt(t, z, out),
             wall.pt(t, z+.28, out), wall.pt(t, z+h, .16)]
        m.quad(*(p[::-1] if flip else p), NAVY)
        # The canvas is seen from below as well.
    m.quad(wall.pt(a, z+h-.02, .16), wall.pt(b, z+h-.02, .16),
           wall.pt(b, z+.26, out), wall.pt(a, z+.26, out), "1c2747")


def base(m, w):
    """Two rock-faced storeys, painted pale green, with an entry in the west bay."""
    w.panel(w.length/2, 0, w.length, 7.95, BASE, .06)
    holes = [(BAYS[0], 0, 3.1, 4.75)]
    for i, s in enumerate(BAYS):
        if i:
            holes.append((s, 1.55, 2.95, 1.95))
            for j, e in enumerate((-.76, .76)):
                w.panel(s+e, 1.55, 1.3, 1.95, DARK[(i+j) % 3], .1)
            awning(m, w, s, 3.05, 3.35, 1.05, 1.15)
        holes.append((s, 5.2, 2.85, 1.85))
        for j, e in enumerate((-.75, .75)):
            w.panel(s+e, 5.2, 1.18, 1.85, sash(2, i*2+j), .1)
        awning(m, w, s, 6.65, 3.1, .95, 1.05)
    # Arched portal behind its deeper awning.
    s = BAYS[0]
    w.arch(s, .1, 2.1, 3.2, glass("2b3032"), .12, 8)
    w.panel(s, .15, .95, 2.3, warm("d9a066"), .15)
    awning(m, w, s, 2.95, 3.6, 1.35, 1.75)
    w.box(s, 4.42, 3.6, .5, .28, CROWN, .25)
    for e in (-1.5, 1.5):
        w.box(s+e, 0, .42, .3, 3.0, BAND, .15)
    if m.detail:
        for k in range(10):
            z = .95+k*.7
            h = .36
            cuts = sorted((a-b/2-.08, a+b/2+.08) for a, lo, b, up in holes
                          if z < lo+up and z+h > lo)
            t = .02
            for a, b in cuts+[(w.length-.02, 0)]:
                if a-t > .1:
                    w.box((a+t)/2, z, a-t, .2, h, BAND, .1)
                t = b
        w.box((4.7+w.length)/2, 0, w.length-4.7, .28, .8, BAND, .14)
        for s in BAYS[1:]:
            w.box(s, 1.4, 3.2, .4, .15, BAND, .2)
    w.box(w.length/2, 7.95, w.length, .5, .5, CROWN, .25)
    if m.detail:
        for i in range(32):
            w.box((i+.5)*w.length/32, 8.1, .3, .08, .2, BAND, .54)


def storeys(m, w):
    """Paired sashes in dark architraves. The hoods differ on every storey."""
    for f, z, h in ((3, 8.95, 2.35), (4, 12.75, 2.15), (5, 16.25, 2.15)):
        for i, s in enumerate(BAYS):
            w.panel(s, z, 2.9, h, TRIM, .035)
            for j, e in enumerate((-.8, .8)):
                w.panel(s+e, z+.05, 1.18, h-.1, sash(f, i*2+j), .07)
                if m.detail:
                    w.box(s+e, z+h*.5, 1.18, .1, .07, TRIM, .08)
            if m.detail:
                outlined(w, s, z, 2.9, h, .2)
                w.box(s, z, .2, .16, h, TEAL, .09)
                w.box(s, z-.16, 3.4, .32, .16, TRIM, .16)
            if f == 3:
                w.panel(s, z+h+.2, 3.3, .62, TEAL, .1)
                w.box(s, z+h+.82, 3.75, .55, .24, TRIM, .275)
                if m.detail:
                    for k in range(7):
                        w.box(s+(k-3)*.45, z+h+.32, .2, .08, .36, TRIM, .13)
            elif f == 5:
                w.box(s, z+h+.2, 3.5, .4, .18, TRIM, .2)
    # String courses divide the brick into two pairs of storeys and an attic.
    for z in (15.55, 22.35):
        w.box(w.length/2, z, w.length, .36, .3, TRIM, .18)

    for i, s in enumerate(BAYS):
        for j, e in enumerate((-.78, .78)):
            if m.detail:
                w.arch(s+e, 19.7, 1.52, 2.3, TRIM, .04, 10)
            w.arch(s+e, 19.7, 1.14, 2.08, sash(6, i*2+j), .08, 10 if m.detail else 6)
            if m.detail:
                w.box(s+e, 20.7, 1.14, .1, .07, TRIM, .1)
                for a in range(8):
                    def at(q):
                        t = 3.14159*q/8
                        x, y = _unit(t)
                        return w.pt(s+e+x*.76, 21.24+y*.76, .1)
                    m.beam(at(a), at(a+1), .075, TRIM, 4)
        w.box(s, 19.52, 3.3, .3, .18, TRIM, .15)
        if m.detail:
            for e in (-1.5, 0, 1.5):
                w.box(s+e, 19.7, .16, .18, 1.54, TEAL, .1)

    # Attic colonnade in the shadow of the cornice.
    w.panel(w.length/2, 22.65, w.length, 2.35, TRIM, .04)
    for i, s in enumerate(BAYS):
        for j, e in enumerate((-.78, .78)):
            w.panel(s+e, 22.85, 1.2, 1.95, sash(7, i*2+j), .08)
            if m.detail:
                w.box(s+e, 23.8, 1.2, .1, .07, TRIM, .1)
        if m.detail:
            for e in (-1.53, 0, 1.53):
                w.box(s+e, 22.65, .22, .22, 2.35, PALE, .15)
    for s, d in ((.66, .95), (5.33, 1.3), (10.14, 1.3), (14.81, .95)):
        w.panel(s, 22.85, d, 1.95, PALE, .09)


def _unit(t):
    from math import cos, sin
    return cos(t), sin(t)


def cornice(m, w):
    n = w.length
    w.box(n/2, 25, n, .4, .55, SOFFIT, .2)
    w.box(n/2, 25.55, n, 1.45, .4, SOFFIT, .725)
    w.box(n/2, 25.95, n, 1.7, .4, CORNICE, .7)
    if m.detail:
        for i in range(13):
            s = .35+i*(n-.7)/12
            w.box(s, 25.08, .2, .85, .47, IRON, .75)
            w.box(s, 24.75, .2, .4, .4, IRON, .52)


def sign(m, w):
    """The hanging sign keeps its white L-shaped case. Both faces are blank."""
    s = 5.33
    white = "e8e7df"
    w.box(s, 9.2, .34, .95, 4.7, white, 2.05)
    w.box(s, 13.9, .34, 2.4, .85, white, 1.325)
    for z in (9.7, 10.7):
        m.beam(w.pt(s, z, 0), w.pt(s, z, 1.58), .045, IRON, 4)
    if m.detail:
        for a, b in ((9.7, 10.7), (10.7, 9.7)):
            m.beam(w.pt(s, a, 0), w.pt(s, b, 1.58), .03, IRON, 4)
        for e in (-1, 1):
            face = s+e*.18
            for z in (9.28, 14.62):
                near = 1.65 if z < 10 else .2
                m.beam(w.pt(face, z, near), w.pt(face, z, 2.45), .025, "6d8fb8", 4)
            m.beam(w.pt(face, 9.28, 2.45), w.pt(face, 14.62, 2.45), .025, "6d8fb8", 4)


def back(m, upper):
    """Plain sash windows on the rear, the courts and the stepped top floor."""
    rear = m.wall((5.7, 13.49), (-1.9, 13.49))
    wing = m.wall((-1.9, 13.49), (WEST, 13.49))
    for wall, n, floors, salt in ((rear, 3, 8, 0), (wing, 2, 7, 4)):
        for f in range(floors):
            for i in range(n):
                s = wall.length*(i+.5)/n
                on = (f*7+i*5+salt) % 11 == 3
                wall.panel(s, 1.6+f*3.72, 1.15, 1.8, LAMP[i % 2] if on else DARK[(f+i) % 3], .05)
                if m.detail:
                    wall.box(s, 1.45+f*3.72, 1.45, .2, .15, COPING, .1)
    courts = ((m.wall((5.5, -1.6), (5.5, 3.2)), 2, 6), (m.wall((5.7, 5.8), (5.7, 13.49)), 3, 7),
              (m.wall((-6.3, 3.1), (-6.3, -4.3)), 3, 7))
    for k, (wall, n, floors) in enumerate(courts):
        for f in range(floors):
            for i in range(n):
                on = (f*5+i*7+k*3) % 13 == 4
                wall.panel(wall.length*(i+.5)/n, 5.3+f*3.72, 1, 1.7,
                           LAMP[f % 2] if on else DARK[(f+i+k) % 3], .05)
    top = m.wall(upper[0], upper[1])
    side = m.wall(upper[1], upper[2])
    for i, s in enumerate((1.4, 4.6)):
        top.panel(s, 27.6, 1.15, 1.8, DARK[i], .05)
    for i, s in enumerate((1.6, 4.7, 8.2)):
        side.panel(s, 27.6 if i else 26.35, 1.1, 1.8 if i else 2.15,
                   LAMP[0] if i == 1 else DARK[i], .05)


def roof(m):
    # A low hatch, its condenser and a small splayed pipe mast.
    m.box(.9, -5.7, MAIN, 2.3, 2.4, 1.15, SIDE, top=ROOF)
    m.box(.95, -7.45, MAIN+.2, 1.35, .9, .85, metal("7d837f"))
    top = (.5, -9.3, MAIN+2.6)
    m.beam((.5, -9.3, MAIN), top, .06, IRON, 5)
    for x, y in ((-.5, -10.5), (1.6, -10.3), (-.7, -8.7)):
        m.beam((x, y, MAIN), (.5, -9.3, MAIN+1.35), .05, IRON, 4)
    if m.detail:
        m.box(.95, -7.45, MAIN+1.05, 1.0, .6, .06, IRON, bottom=False)
        m.beam((-.2, -9.3, MAIN+2.3), (1.2, -9.3, MAIN+2.3), .035, IRON, 4)
        m.beam((0, -9.3, MAIN+1.9), (1, -9.3, MAIN+1.9), .035, IRON, 4)
        for x, y, z in ((-3.9, 1.2, REAR), (2.6, 8.4, REAR), (-4.6, 8.3, REAR), (3.4, -1.5, MAIN)):
            m.column(x, y, z, .13, .75, IRON, 8)
        # Raised seams of the membrane.
        for y in (-11, -8.6):
            m.box(-4.4, y, MAIN, 6, .07, .035, COPING, bottom=False)


def build(m):
    main, upper = shell(m)
    front = m.wall((WEST, FRONT), (EAST, FRONT))
    base(m, front)
    storeys(m, front)
    cornice(m, front)
    sign(m, front)
    back(m, upper)
    roof(m)
    m.light(*front.pt(BAYS[0], 2.7, 1.1), 4.5, "ffbf84")
