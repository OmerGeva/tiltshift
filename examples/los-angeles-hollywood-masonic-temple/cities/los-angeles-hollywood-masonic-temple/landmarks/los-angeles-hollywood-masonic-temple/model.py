"""Hollywood Masonic Temple, 6840 Hollywood Boulevard, Los Angeles.

The street front faces north, so the model is turned 180 degrees and local -Y
points at the boulevard. All sign faces are blank.
"""
from math import cos, pi, sin, tau
from art import ashlar, brick, glass, lit, metal, rectangle, warm


PLACE = dict(name="Hollywood Masonic Temple", at=[-118.34015419, 34.10116039], angle=180,
             group="attraction", view=[0, -14, 7, 19.6, 47, 153], detail=54,
             replace=[[[-12.1, -27.3], [13, -27.3], [13, 27.2], [-13, 27.2], [-13, -8.3], [-12.1, -8.3]]],
             lot=dict(ground=[-13.8, -28.6, 13.8, 27.45], surface="plaza"))

STONE = ashlar("cfc7b7")
TRIM = "dcd5c6"
SHADE = "b3aa99"
PLINTH = "aaa294"
BRICK = brick("8f5a46")
BAND = "c9bda6"
ROOF = "b4b3ad"
ROOF_LIGHT = "d3d2cc"
DECK = "9b9790"
UNIT = metal("a9adab")
DUCT = metal("c3c6c3")
IRON = metal("2d2c2c")
DARK = glass("23282d")
BANNER = "a5262e"

MID = .45                      # centre of the street front
WEST, EAST = 13.2, -13.2       # side walls. The front is notched on the east
NOTCH, NOTCH_Y = -12.3, -8.5
FRONT, BACK = -27.45, -25.2    # colonnade plane and the wall behind it
STEP_Y, REAR = 6.8, 27.4       # end of the tall block, end of the rear hall
COLONNADE = 8.95               # half width between the two end bays
FLOOR = 1.4
COLUMNS = (-8.42, -5.1, -1.7, 1.7, 5.1, 8.42)
BAYS = (-6.8, -3.4, 0, 3.4, 6.8)


def span(m, x0, x1, y0, y1, z0, z1, tint, top=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, tint, top=top, bottom=bottom)


def disc(m, x, y, z, r, tint, n=12):
    """A round face that looks at the street."""
    p = [(x+r*cos(tau*i/n), y, z+r*sin(tau*i/n)) for i in range(n)]
    for i in range(1, n-1):
        m.tri(p[0], p[i], p[i+1], tint)


def column(m, u):
    x, y = MID+u, FRONT+.72
    r = .57
    if m.detail:
        m.box(x, y, FLOOR, 1.42, 1.42, .16, TRIM, bottom=False)
        m.column(x, y, FLOOR+.16, .69, .2, TRIM, 16, .6)
        flutes = 18
        def ring(k):
            return [(x+r*k*(1 if i % 2 else .9)*cos(pi*i/flutes),
                     y+r*k*(1 if i % 2 else .9)*sin(pi*i/flutes)) for i in range(2*flutes)]
        m.prism(ring(1), FLOOR+.36, 10.2, STONE, cap=False, roof=ring(.87))
        m.column(x, y, 10.2, .54, .14, TRIM, 16)
    else:
        m.column(x, y, FLOOR, .62, 8.94, STONE, 10, .52, cap=False)
    # Ionic scrolls run front to back beneath a thin abacus.
    n = 12 if m.detail else 6
    for side in (-1, 1):
        cx = x+side*.52
        m.beam((cx, y-.62, 10.42), (cx, y+.6, 10.42), .33, TRIM, n)
        disc(m, cx, y-.62, 10.42, .33, TRIM, n)
        if m.detail:
            disc(m, cx, y-.64, 10.42, .2, SHADE, 10)
            disc(m, cx, y-.66, 10.42, .11, TRIM, 8)
    span(m, x-.5, x+.5, y-.58, y+.56, 10.34, 10.72, TRIM)
    span(m, x-.76, x+.76, y-.66, y+.64, 10.74, 11, TRIM)


def grille(m, x, y, z, w, h, nx, nz, r=.035):
    """Crossed ironwork in square cells."""
    dx, dz = w/nx, h/nz
    for i in range(nx+1):
        m.wire((x-w/2+i*dx, y, z), (x-w/2+i*dx, y, z+h), r, IRON)
    for j in range(nz+1):
        m.wire((x-w/2, y, z+j*dz), (x+w/2, y, z+j*dz), r, IRON)
    for k in range(-nz+1, nx):
        a, b = max(k, 0), min(nx, k+nz)
        m.wire((x-w/2+a*dx, y, z+(a-k)*dz), (x-w/2+b*dx, y, z+(b-k)*dz), r*.8, IRON)
        m.wire((x+w/2-a*dx, y, z+(a-k)*dz), (x+w/2-b*dx, y, z+(b-k)*dz), r*.8, IRON)


def portico(m):
    span(m, MID-COLONNADE, MID+COLONNADE, BACK-.18, BACK, 0, 11, STONE, top=False)
    wall = m.wall((MID-COLONNADE, BACK-.18), (MID+COLONNADE, BACK-.18))
    # Eight risers climb between the pedestals to the recessed doors.
    risers = 8 if m.detail else 3
    for i in range(risers):
        y = FRONT+.04+i*1.75/risers
        span(m, MID-5.9, MID+5.9, y, BACK-.18, i*FLOOR/risers, (i+1)*FLOOR/risers,
             PLINTH if m.detail or i % 2 else SHADE)
    for side in (-1, 1):
        a, b = sorted((MID+side*4.35, MID+side*COLONNADE))
        span(m, a, b, FRONT-.04, BACK-.18, 0, FLOOR+.004, PLINTH)
        span(m, *sorted((MID+side*.9, MID+side*2.5)), FRONT-.04, FRONT+1.5, 0, FLOOR+.004, PLINTH)
    for u in COLUMNS:
        column(m, u)
    for i, u in enumerate(BAYS):
        s = u+COLONNADE
        middle = i in (1, 2, 3)
        # The second-floor ironwork reads as one long transom behind the columns.
        occupied = i in (0, 3)
        wall.panel(s, 8, 2.3, 2.62, warm("b98d55") if occupied else DARK, .03)
        if m.detail:
            grille(m, MID+u, BACK-.29, 8, 2.3, 2.62, 5, 6)
        wall.box(s, 7.74, 2.6, .26, .24, TRIM, .1)
        if middle:
            wall.panel(s, FLOOR, 2.1, 4.35, DARK, .05)
            wall.panel(s, FLOOR+3.35, 1.84, .72, warm("c48e52"), .08)
            for t in (-1.16, 1.16):
                wall.box(s+t, FLOOR, .24, .24, 4.4, TRIM, .1)
            wall.box(s, FLOOR+4.4, 2.86, .42, .34, TRIM, .19)
            if m.detail:
                grille(m, MID+u, BACK-.31, FLOOR+.25, 1.9, 2.95, 4, 6, .025)
                wall.box(s, FLOOR+3.2, 2.08, .1, .12, IRON, .1)
            # Blank hangings between the central columns.
            span(m, MID+u-.78, MID+u+.78, FRONT+.5, FRONT+.56, 5.85, 10.55, BANNER, bottom=True)
            if m.detail:
                for z in (5.87, 10.5):
                    m.wire((MID+u-1.1, FRONT+.53, z), (MID+u+1.1, FRONT+.53, z), .04, IRON)
            m.light(MID+u, BACK-1.1, 3.2, 4.2, "ffc078")
        else:
            wall.panel(s, FLOOR+.75, 1.62, 2.85, SHADE, .02)
            wall.panel(s, FLOOR+.88, 1.36, 2.59, BANNER, .06)
    for u in (-1.7, 1.7):
        x = MID+u
        m.box(x, BACK-.5, 4.75, .24, .24, .46, lit("ffb45f"))
        if m.detail:
            m.wire((x, BACK-.5, 5.2), (x, BACK-.2, 5.5), .025, IRON)
        m.light(x, FRONT-.5, 6.2, 6, "ffd9a6")
    for u in (-8, 8):
        m.light(MID+u, FRONT-.7, 5.2, 6, "ffd9a6")


def end_bay(m, side):
    """Plain stone end with its own street door."""
    inner, outer = MID+side*COLONNADE, MID+side*12.75
    a, b = sorted((inner, outer))
    y = FRONT-.1
    span(m, a, b, y, BACK, 0, 13.1, STONE, top=False)
    face = m.wall((a, y), (b, y))
    s = face.length/2+side*.12
    face.panel(s, .05, 1.42, 2.75, DARK, .05)
    for t in (-.84, .84):
        face.box(s+t, 0, .24, .2, 2.86, TRIM, .08)
    face.box(s, 2.86, 2.16, .34, .24, TRIM, .15)
    face.panel(s, 3.3, 1.7, .9, DARK, .04)
    if m.detail:
        span(m, a, b, y-.1, y, 0, .42, TRIM)
        # Stone lattice with a light rim over the door.
        w, h, z = 1.7, .9, 3.3
        x = face.xy(s)[0]
        for i in range(3):
            u = x-w/3+i*w/3
            for p, q in (((u-w/6, z), (u+w/6, z+h)), ((u+w/6, z), (u-w/6, z+h)),
                         ((u, z), (u, z+h)), ((u-w/6, z+h/2), (u+w/6, z+h/2))):
                m.wire((p[0], y-.08, p[1]), (q[0], y-.08, q[1]), .045, TRIM)
        for t in (-1, 1):
            face.box(s+t*w/2, z-.06, .1, .1, h+.12, TRIM, .06)
        face.box(s, z+h, w+.1, .1, .1, TRIM, .06)
        face.panel(s, 10, .78, .13, DARK, .03)
        # Shallow corner pilasters and their caps.
        for t in (.36, face.length-.36):
            face.box(t, .42, .62, .12, 10.05, STONE, .02)
            face.box(t, 10.47, .72, .2, .26, TRIM, .04)
    for z, h, out in ((11, .16, .14), (11.92, .14, .12)):
        face.box((b-a)/2, z, b-a, .24, h, TRIM, out-.12)


def crown(m):
    """Entablature, projecting cornice and the tall blank attic."""
    span(m, MID-COLONNADE, MID+COLONNADE, FRONT, BACK, 11, 13.1, STONE, top=False, bottom=True)
    for z, h in ((11.34, .07), (11.92, .14)):
        span(m, MID-COLONNADE, MID+COLONNADE, FRONT-.09, FRONT, z, z+h, TRIM, bottom=True)
    span(m, NOTCH, WEST, FRONT-.34, -26.6, 13.1, 13.38, TRIM, bottom=True)
    span(m, NOTCH, WEST, FRONT-.63, -26.6, 13.38, 13.75, TRIM, bottom=True)
    if m.detail:
        n = 58
        for i in range(n):
            x = NOTCH+(WEST-NOTCH)*(i+.5)/n
            m.box(x, FRONT-.25, 12.86, .22, .3, .24, TRIM, top=False)
    a, b = MID-COLONNADE, MID+COLONNADE
    span(m, a, b, FRONT-.07, -26.95, 13.75, 16.38, STONE)
    span(m, NOTCH, a, FRONT-.22, -26.95, 13.75, 16.38, STONE)
    span(m, b, WEST, FRONT-.22, -26.95, 13.75, 16.38, STONE)
    span(m, NOTCH, WEST, FRONT-.26, FRONT-.07, 16.28, 16.46, TRIM, bottom=True)
    span(m, NOTCH, WEST, FRONT-.07, -26.95, 16.381, 16.46, TRIM)
    front = m.wall((a, FRONT-.07), (b, FRONT-.07))
    # A quiet raised panel stands in for the inscription. The roundels are plain.
    if m.detail:
        for z in (14.35, 15.85):
            front.box(COLONNADE, z, 16.6, .06, .06, SHADE, .03)
        for s in (.65, 2*COLONNADE-.65):
            front.box(s, 14.41, .06, .06, 1.44, SHADE, .03)
    for u in (-6.75, 6.75):
        disc(m, MID+u, FRONT-.11, 15.13, .53, SHADE, 18 if m.detail else 8)
        if m.detail:
            disc(m, MID+u, FRONT-.15, 15.13, .42, TRIM, 18)
    y = FRONT-.06
    if m.detail:
        n = 40
        w = (WEST-NOTCH)/n
        for i in range(n):
            x = NOTCH+w*(i+.5)
            tall = .4 if i % 2 else .3
            shape = [(-.46, 0), (.46, 0), (.34, tall*.62), (0, tall), (-.34, tall*.62)]
            f = [(x+w*p, y-.06, 16.46+q) for p, q in shape]
            r = [(x+w*p, y+.06, 16.46+q) for p, q in shape]
            for j in (1, 2, 3):
                m.tri(f[0], f[j], f[j+1], TRIM)
                m.tri(r[0], r[j+1], r[j], TRIM)
            for j in (1, 2, 3, 4):
                k = (j+1) % 5
                m.quad(f[j], r[j], r[k], f[k], TRIM)
    else:
        span(m, NOTCH, WEST, y-.05, y+.05, 16.46, 16.8, TRIM)


def tall_block(m):
    outline = [(NOTCH, BACK), (WEST, BACK), (WEST, STEP_Y), (EAST, STEP_Y), (EAST, NOTCH_Y), (NOTCH, NOTCH_Y)]
    inner = [(NOTCH+.3, -26.95), (WEST-.3, -26.95), (WEST-.3, STEP_Y-.3), (EAST+.3, STEP_Y-.3),
             (EAST+.3, NOTCH_Y+.3), (NOTCH+.3, NOTCH_Y+.3)]
    for a, b in zip(outline[1:], outline[2:]+outline[:1]):
        m.quad((*a, 0), (*b, 0), (*b, 14.5), (*a, 14.5), BRICK)
    # The coping is open at the front, where the attic closes the roof.
    rim = [(WEST, -26.95)]+outline[2:]+[(NOTCH, -26.95)]
    lip = inner[1:]+inner[:1]
    for (a, b), (c, d) in zip(zip(rim, rim[1:]), zip(lip, lip[1:])):
        m.quad((*a, 14.5), (*b, 14.5), (*d, 14.5), (*c, 14.5), BAND)
    # Side returns of the parapet above the stone front.
    for x, turn in ((NOTCH, 1), (WEST, 0)):
        a, b = ((x, BACK), (x, -26.95)) if turn else ((x, -26.95), (x, BACK))
        m.quad((*a, 13.1), (*b, 13.1), (*b, 14.5), (*a, 14.5), STONE)
    for a, b in zip(lip, lip[1:]):
        m.quad((*b, 12.8), (*a, 12.8), (*a, 14.5), (*b, 14.5), ROOF)
    # The main roof falls toward the west wall. The rear third sits lower.
    west, valley, fold, rear = WEST-.3, 12.4, 9.9, -4.6
    m.cap([(NOTCH+.3, -26.95), (fold, -26.95), (fold, rear), (EAST+.3, rear), (EAST+.3, NOTCH_Y+.3),
           (NOTCH+.3, NOTCH_Y+.3)], 14.42, ROOF)
    m.quad((fold, -26.95, 14.42), (west, -26.95, 12.95), (west, rear, 12.95), (fold, rear, 14.42), ROOF)
    # The slope crosses the lower roof level here, so the step changes sides.
    cross = fold+(west-fold)*.79/1.47
    m.tri((fold, rear, 13.63), (fold, rear, 14.42), (cross, rear, 13.63), ROOF)
    m.tri((cross, rear, 13.63), (west, rear, 12.95), (west, rear, 13.63), ROOF)
    m.quad((fold, rear, 13.62), (EAST+.3, rear, 13.62), (EAST+.3, rear, 14.42), (fold, rear, 14.42), ROOF)
    m.cap([(EAST+.3, rear), (west, rear), (west, STEP_Y-.3), (EAST+.3, STEP_Y-.3)], 13.63, ROOF)

    # Rear upper wall above the hall: light course and irregular old openings.
    face = m.wall((WEST, STEP_Y), (EAST, STEP_Y))
    L = face.length
    face.panel(L/2, 10.35, L, .42, BAND, .03)
    for i, (t, w) in enumerate(((.075, 2.3), (.175, 2.3), (.305, .7), (.47, 1.8), (.665, 1.9), (.88, 1.7))):
        face.panel(t*L, 8.55, w, 1.35, warm("9c7a4d") if i == 3 else BAND if i == 5 else DARK, .04)
        if m.detail:
            face.box(t*L, 8.41, w+.2, .16, .14, BAND, .06)
            if w > 2:
                face.box(t*L, 8.55, .12, .08, 1.35, BAND, .06)
    side = m.wall((EAST, STEP_Y), (EAST, NOTCH_Y))
    side.panel(side.length/2, 10.35, side.length, .42, BAND, .03)
    if m.detail:
        for t in (3, 7.6, 12.2):
            side.panel(t, 8.4, 1.5, 1.7, BAND, .03)
    # The broad pier over the hall roof.
    span(m, -8, -5.75, STEP_Y+.05, STEP_Y+.95, 5.2, 14.82, BRICK, top=BAND)


def roof_deck(m):
    """Raised platform and its guardrail just behind the street parapet."""
    ring = [(-9, -26.9), (9.2, -26.9), (9.2, -24.4), (4.4, -24), (2.1, -19.3), (-2.1, -19.3), (-4, -23.5), (-9, -24.6)]
    m.prism(ring, 14.42, 16.36, DECK, cap=ROOF_LIGHT)
    path = ring if m.detail else [ring[i] for i in (0, 1, 2, 4, 5, 7)]
    for z in (16.88, 17.4) if m.detail else (17.4,):
        for a, b in zip(path, path[1:]+path[:1]):
            m.wire((*a, z), (*b, z), .035, IRON)
    for a, b in zip(path, path[1:]+path[:1]):
        length = ((b[0]-a[0])**2+(b[1]-a[1])**2)**.5
        n = max(1, round(length/(.75 if m.detail else 4)))
        for i in range(n):
            p = [a[k]+(b[k]-a[k])*i/n for k in (0, 1)]
            m.wire((*p, 16.36), (*p, 17.4), .025, IRON)


# x0, x1, y0, y1, bottom, top. Measured rooftop masses in the local frame.
UPPER = [
    (6.6, 9.3, -23.1, -21.1, 14.42, 16.15), (4.5, 5.9, -19.3, -17.9, 14.42, 15.5),
    (-11.6, -8.3, -19.1, -17.1, 14.42, 15.9), (5.4, 8, -15.3, -13.1, 14.42, 16.3),
    (8, 9, -16.3, -15.3, 14.42, 16.35), (2, 4.6, -16.3, -14.5, 14.42, 16.2),
    (-8, -5.4, -15.6, -13.7, 14.42, 16.1), (-8.2, -5.6, -12.1, -10.1, 14.42, 16.2),
    (-8.8, -5.4, -8.6, -6.9, 14.42, 16.1), (2.6, 4.6, -11.1, -9.5, 14.42, 15.8),
    (6.6, 8.4, -8.9, -7.9, 14.42, 16.0), (7.4, 8.4, -10.6, -9.6, 14.42, 15.3),
    (5.6, 6.6, -10.6, -9.6, 14.42, 15.3),
]
DUCTS = [(-.4, 1, -13.1, -5.1, 14.42, 15.6), (-11.1, -9.4, -16.1, -8.6, 14.42, 15.3)]
HOUSES = [(1.6, 6.1, -4.6, -.6, 13.63, 14.92), (1.6, 6.1, -.6, 1.9, 13.63, 15.85),
          (-8.9, -3.4, -4.9, -2.3, 13.63, 16.45)]
REAR_ROOF = [(-7.6, -5.2, -1.1, .9, 13.63, 15.4), (-4.2, -1.7, 2.9, 5.1, 13.63, 15.55)]
HALL = [
    (9.4, 11.6, 10.4, 14.4, 5.9, 9.0), (6.3, 8.3, 8.6, 13.4, 5.6, 8.1), (5.5, 6.4, 12.4, 14.9, 6.4, 8.3),
    (2.2, 4, 10.4, 14.7, 5.9, 9.0), (-1, .8, 8.6, 13.4, 5.6, 8.1), (-1.6, -.8, 12.2, 14.9, 6.4, 8.2),
    (-4.4, -3, 8.6, 14.7, 5.6, 7.8), (-7.9, -6.9, 9, 13.9, 5.6, 7.7),
    (6.2, 8, 20.4, 24.7, 5, 8.1), (2.6, 4.4, 20.4, 24.7, 5, 8.05), (-1, .8, 20.4, 24.7, 5, 8.05),
    (6.7, 7.7, 18.4, 20.4, 6.4, 8.1), (3.1, 4.1, 18.4, 20.4, 6.4, 8), (-.5, .5, 18.4, 20.4, 6.4, 8),
]


def equipment(m):
    for x0, x1, y0, y1, z0, z1 in UPPER+REAR_ROOF+HALL:
        span(m, x0, x1, y0, y1, z0, z1, UNIT)
        if m.detail and x1-x0 > 1.3:
            # Fan ring and louvred end on each packaged unit.
            r = min(x1-x0, y1-y0)*.3
            m.column((x0+x1)/2, (y0+y1)/2, z1, r, .12, DUCT, 10, cap=IRON)
            if z1-z0 > 1.3:
                wall = m.wall((x0, y0), (x1, y0))
                wall.panel(wall.length/2, z1-1, wall.length*.72, .62, IRON, .03)
    for d in DUCTS:
        span(m, *d, DUCT)
    for d in HOUSES:
        span(m, *d, BAND, top=ROOF_LIGHT)
    if m.detail:
        # Bent supply ducts along the west slope and small roof vents.
        path = [(11.7, -8.2, 14.6), (11.7, -14, 14.7), (10.6, -15.8, 15.4), (8.9, -15.8, 15.8)]
        for a, b in zip(path, path[1:]):
            m.beam(a, b, .24, DUCT, 6)
        m.beam((12, -7.1, 14.6), (7.9, -5.4, 15.4), .27, DUCT, 6)
        for x, y, z in ((8.4, 1.2, 13.63), (10.8, 1.2, 13.63), (-9.4, 1.2, 13.63), (-3.7, 1.2, 13.63),
                        (9.9, 5.3, 13.63), (-9.7, 4.4, 13.63), (-4, -18, 14.42), (6.2, -18, 14.42)):
            m.column(x, y, z, .32, .5, DUCT, 8)


def rear_hall(m):
    """Lower brick hall with a hipped roof, its ridge parallel to the street."""
    ridge, hip, eave = 16.1, -6.9, 25.4
    south = m.wall((WEST, REAR), (EAST, REAR))
    L = south.length
    m.quad(south.pt(0, 0), south.pt(L, 0), south.pt(L, 4.95), south.pt(0, 4.95), BRICK)
    m.quad((EAST, REAR, 0), (EAST, STEP_Y, 0), (EAST, STEP_Y, 5.38), (EAST, REAR, 4.95), BRICK)
    gable = [(STEP_Y, 0), (REAR, 0), (REAR, 4.95), (eave, 4.85), (ridge, 7.74), (STEP_Y+1.6, 5.38), (STEP_Y, 5.38)]
    p = [(WEST, *q) for q in gable]
    for a, b, c in ((0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 6)):
        m.tri(p[a], p[b], p[c], BRICK)
    # Roof planes, shared at the ridge and hip.
    r0, r1 = (WEST, ridge, 7.74), (hip, ridge, 7.74)
    s0, s1 = (WEST, eave, 4.85), (-11.3, eave, 4.95)
    n0, n1 = (WEST, STEP_Y+1.6, 5.38), (-11.3, STEP_Y+1.6, 5.38)
    m.quad(s0, r0, r1, s1, ROOF_LIGHT)
    m.quad(n0, n1, r1, r0, ROOF_LIGHT)
    m.tri(s1, r1, n1, ROOF_LIGHT)
    m.quad((WEST, REAR, 4.95), (WEST, eave, 4.85), s1, (EAST, REAR, 4.95), BAND)
    m.quad((EAST, REAR, 4.95), s1, n1, (EAST, STEP_Y, 5.38), ROOF)
    m.tri(n1, n0, (EAST, STEP_Y, 5.38), ROOF)
    m.tri(n0, (WEST, STEP_Y, 5.38), (EAST, STEP_Y, 5.38), ROOF)
    # Service platforms beside the tall block.
    span(m, 3.7, 12.7, STEP_Y+.05, STEP_Y+1.6, 5.38, 7, DUCT)
    span(m, -5.7, 3.7, STEP_Y+.05, STEP_Y+1.6, 5.38, 7.68, UNIT)
    span(m, -11.6, -9.9, STEP_Y+.05, STEP_Y+7, 5.38, 6.95, DUCT)
    # Five arched openings and a service door face the back alley.
    south.panel(L/2, 3.86, L, .34, BAND, .03)
    for i, t in enumerate((.09, .23, .375, .52, .675)):
        south.arch(t*L, 2.05, 1.95, 1.45, warm("9c7a4d") if i == 1 else DARK, .05, 8 if m.detail else 4)
        if m.detail:
            south.box(t*L, 1.92, 2.2, .18, .13, BAND, .07)
    south.panel(.91*L, 0, 1.6, 2.3, metal("3d3f3f"), .05)
    if m.detail:
        south.box(.91*L, 2.3, 1.9, .16, .2, BAND, .06)


def build(m):
    tall_block(m)
    rear_hall(m)
    crown(m)
    end_bay(m, -1)
    end_bay(m, 1)
    portico(m)
    roof_deck(m)
    equipment(m)
