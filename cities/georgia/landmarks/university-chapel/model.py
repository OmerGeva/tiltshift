"""University Chapel, North Campus, Athens. Original geometry.

Local +X runs out through the portico, +Y along the front to the north.
Plan, roof planes, rear annex, step levels and trees follow the USGS survey.
Column, opening and moulding sizes are visual estimates.
"""
from math import cos, sin, tau
from art import clay, glass, pavement, standing_seam, warm
from details import lamp, shrub

PLACE = dict(name="University Chapel", at=[-83.37519558, 33.9566634], angle=17.26,
             group="attraction", view=[1.5, 0, 5, 19.95, 60, -66], detail=52,
             anchor=[0, 0, 13.6], replace=[])

RIDGE, SLOPE = 13.44, .3136          # fitted gable, metres above local grade
END, EAVE = 14.2, 10.35              # half length and half width of the roof
LIP = RIDGE-SLOPE*EAVE               # 10.19
BASE, SPRING, FRIEZE = .97, 7.95, 9.72
CELLA, BACK, SIDE = 8.9, -13.8, 9.6  # wall planes
COLUMN = 12.3

STUCCO = "efe9dc"
TRIM = "fbf7ec"
SHADE = "ddd5c6"
STONE = "b9ada0"
ROOF = standing_seam("b4b5b1")
DARK = glass("33434a")
LAMPLIT = warm("594b38")
DOOR = "49291f"


def gable(m):
    """Roof planes with a deep raking cornice in front of each tympanum."""
    m.quad((-END, -EAVE, LIP), (END, -EAVE, LIP), (END, 0, RIDGE), (-END, 0, RIDGE), ROOF)
    m.quad((END, EAVE, LIP), (-END, EAVE, LIP), (-END, 0, RIDGE), (END, 0, RIDGE), ROOF)
    t = .42
    inner = EAVE-t/SLOPE
    for s, wall in ((1, 12.95), (-1, 13.85)):
        x, w = s*END, s*wall
        # Outer edge, soffit and recessed field. s*y keeps both ends facing out.
        L, R = -s, s
        m.quad((x, L*EAVE, LIP), (x, L*inner, LIP), (x, 0, RIDGE-t), (x, 0, RIDGE), TRIM)
        m.quad((x, R*inner, LIP), (x, R*EAVE, LIP), (x, 0, RIDGE), (x, 0, RIDGE-t), TRIM)
        m.quad((w, L*inner, LIP), (x, L*inner, LIP), (x, 0, RIDGE-t), (w, 0, RIDGE-t), SHADE)
        m.quad((x, R*inner, LIP), (w, R*inner, LIP), (w, 0, RIDGE-t), (x, 0, RIDGE-t), SHADE)
        m.tri((w, L*inner, LIP), (w, R*inner, LIP), (w, 0, RIDGE-t), STUCCO)


def fluted(m, y):
    """A baseless Greek shaft, swelling echinus and square abacus."""
    top = SPRING-.62
    rows = [(.64, BASE), (.605, BASE+3), (.50, top)]
    if m.detail:
        n = 32
        def ring(r):
            return [(COLUMN+r*(1 if i % 2 else .915)*cos(tau*i/n),
                     y+r*(1 if i % 2 else .915)*sin(tau*i/n)) for i in range(n)]
        for (r, z), (q, h) in zip(rows, rows[1:]):
            m.sides(ring(r), z, ring(q), h, TRIM)
    else:
        m.lathe(COLUMN, y, [rows[0], rows[-1]], TRIM, 10)
    m.lathe(COLUMN, y, [(.5, top), (.55, top+.08), (.74, top+.32)], TRIM, 16 if m.detail else 10)
    m.box(COLUMN, y, top+.32, 1.54, 1.54, .3, TRIM)


def tall_window(m, wall, s, lit_rows):
    """Two-storey sash. Each occupied part is the same at both scales."""
    z, w, h = 1.75, 1.42, 5.65
    if m.detail:
        for e in (-1, 1):
            wall.box(s+e*(w/2+.09), z, .18, .2, h, TRIM, .06)
        wall.box(s, z+h, w+.36, .24, .2, TRIM, .08)
        wall.box(s, z-.17, w+.46, .34, .17, TRIM, .12)
    for half in range(2):
        wall.panel(s, z+half*h/2, w, h/2, LAMPLIT if half in lit_rows else DARK, .04)
    wall.panel(s, z+h/2-.07, w, .14, TRIM, .075)
    if m.detail:
        for e in (-1, 1):
            wall.panel(s+e*w/6, z, .05, h, TRIM, .065)
        for i in range(1, 10):
            if i != 5:
                wall.panel(s, z+i*h/10-.022, w, .045, TRIM, .065)


def front(m):
    wall = m.wall((CELLA, -SIDE), (CELLA, SIDE))
    c = SIDE
    # Central pair of leaves below a crossed transom, with lower side doors.
    wall.panel(c, BASE, 2.3, 2.55, DOOR, .05)
    wall.panel(c, BASE+2.65, 2.3, .95, LAMPLIT, .05)
    for e in (-1, 1):
        wall.panel(c+e*3.95, BASE, 1.25, 2.4, DOOR, .05)
    if not m.detail:
        return
    for e in (-1, 1):
        wall.box(c+e*1.25, BASE, .2, .22, 3.72, TRIM, .08)
        for q in (-1, 1):
            wall.box(c+e*3.95+q*.7, BASE, .15, .16, 2.4, TRIM, .06)
        wall.box(c+e*3.95, BASE+2.4, 1.55, .16, .15, TRIM, .06)
    wall.box(c, BASE+3.6, 2.7, .24, .2, TRIM, .09)
    wall.box(c, BASE+2.55, 2.3, .16, .1, TRIM, .08)
    wall.panel(c, BASE, .05, 2.55, "24140f", .07)
    for i in range(4):
        u = c-1.15+i*.575
        a, b = BASE+2.65, BASE+3.6
        for p, q in ((a, b), (b, a)):
            m.beam(wall.pt(u, p, .1), wall.pt(u+.575, q, .1), .028, TRIM, 4)
    for i in range(1, 4):
        wall.panel(c-1.15+i*.575, BASE+2.65, .05, .95, TRIM, .09)
    # Blank raised tablet above the entrance, left uninscribed.
    wall.box(c, 5.75, 1.75, .1, .8, TRIM, .04)


def build(m):
    # Main hall and corner piers.
    m.box((CELLA+BACK)/2, 0, -.9, CELLA-BACK, 2*SIDE, SPRING+.9, STUCCO, top=False, bottom=False)
    m.box((CELLA+BACK)/2-.03, 0, -.9, CELLA-BACK+.02, 2*SIDE+.24, 1.72, STONE, bottom=False)
    for y in (-1, 1):
        m.box(CELLA-.42, y*(SIDE-.42), BASE, 1.08, 1.08, SPRING-BASE, TRIM, top=False, bottom=False)
        m.box(CELLA-.42, y*(SIDE-.42), SPRING-.32, 1.28, 1.28, .32, TRIM, top=False)

    # Porch floor and four risers between low end blocks.
    m.box(11, 0, -.5, 4.2, 2*SIDE+.3, BASE+.5, STONE, top="d1c7b8", bottom=False)
    for x, z in ((13.5, .75), (13.95, .5), (14.4, .22)):
        m.box((13+x)/2, 0, -.5, x-13, 18.5, z+.5, clay("a98f7f"), top="cabfb0", bottom=False)
    for y in (-1, 1):
        m.box(13.8, y*9.68, -.5, 1.45, .86, 1.36, STONE, top="d8cfc1", bottom=False)
    for i in range(6):
        fluted(m, (i-2.5)*3.58)
    front(m)

    # Entablature and continuous cornice, then the pedimented roof.
    x0, x1 = BACK-.12, 13.02
    m.box((x0+x1)/2, 0, SPRING, x1-x0, 19.5, FRIEZE-SPRING, STUCCO, top=False, bottom=SHADE)
    m.box((x0+x1)/2, 0, 8.72, x1-x0+.2, 19.7, .13, TRIM)
    m.box((x0+x1)/2, 0, 9.5, x1-x0+.5, 20, .22, TRIM, top=False)
    m.box(0, 0, FRIEZE, 2*END, 2*EAVE, LIP-FRIEZE, TRIM)
    if m.detail:
        for i in range(48):
            m.box(13.08, -9.6+(i+.5)*.4, 8.59, .13, .17, .13, TRIM, top=False)
    gable(m)

    # Five tall bays down each flank, with a few occupied rooms.
    for wall, rooms in ((m.wall((BACK, -SIDE), (CELLA, -SIDE)), {1: (0,), 3: (0, 1)}),
                        (m.wall((CELLA, SIDE), (BACK, SIDE)), {0: (0,), 3: (0,)})):
        for i in range(5):
            tall_window(m, wall, 2.5+i*(wall.length-5)/4, rooms.get(i, ()))

    # Lower rear annex: a surveyed lean-to with hipped ends.
    a, b = -17.2, BACK-.05
    ring = [(a+.3, -5.7), (b, -5.7), (b, 5.7), (a+.3, 5.7)]
    m.prism(ring, -1, 10.12, STUCCO, cap=False)
    p, q, r, s = (a, -6.1, 10.32), (b, -6.1, 10.32), (b, 6.1, 10.32), (a, 6.1, 10.32)
    m.box((a+b)/2, 0, 10.1, b-a, 12.2, .22, TRIM, top=False)
    t, u = (b, -3.9, 11.33), (b, 3.9, 11.33)
    m.quad(s, p, t, u, ROOF)
    m.tri(p, q, t, ROOF)
    m.tri(r, s, u, ROOF)

    # Portico wash and the two front lamp standards.
    for y in (-3.6, 3.6):
        m.light(10.7, y, 6.8, 6.5, "ffd29a")
    for y in (-11.6, 11.6):
        lamp(m, 16.1, y, 0, 3.9)
    with m.drape():
        # Illustrative walk along the foot of the steps, forking to the south.
        m.cap([(14.5, -23), (17.2, -23), (17.2, -15.6), (27.4, -20.2), (28.3, -18.2),
               (17.2, -12.9), (17.2, 12.5), (14.5, 12.5)], .07, pavement("cfc4b2"))
        # Survey canopy peaks beside the hall. Species is a generic oak.
        # The peak at (33.5, -12.5) is left out so the portico stays visible.
        for x, y, h in ((-28.5, 6.5, 15), (-27.5, -23.5, 12.5), (-17.5, -25.5, 15.5),
                        (-21.5, -11.5, 7.9), (21.5, 16.5, 15.1), (22.5, -24.5, 10.4), (32.5, 18.5, 15.4)):
            m.tree(x, y, 0, h, "oak")
        if m.detail:
            for y in (-1, 1):
                for i in range(5):
                    shrub(m, 11.6-i*1.15, y*11.1, .05, .58, "4f7a45", 7)
