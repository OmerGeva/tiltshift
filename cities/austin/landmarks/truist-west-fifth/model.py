"""611 West Fifth, the bank and office building at Rio Grande · Austin, Texas.

Local X follows West Fifth Street, positive toward Nueces. North is +Y.
"""
from art import glass, metal, pavers, rectangle, standing_seam, warm

PLACE = dict(name="611 West Fifth", at=[-97.7496087, 30.2687573], angle=-17.99,
             group="building", view=[-2, 0, 6.5, 18.95, 57, 154], detail=62,
             replace=[[0, 0, 3, 3]], anchor=[0, 0, 20.4])

WHITE = "dedfdb"
JOINT = "b3b6b4"
DARK = metal("50575c")
RIB = "646c71"
FRAME = metal("a9b1b4")
PANE = "46606c"
EAVE = 14.9
L, R, S, N = -20.4, 18.0, -7.5, 7.0  # N is the ribbed wall, behind the pale volume


def pane(lit):
    return warm("586a70") if lit else glass(PANE)


def opening(w, s, z, width, height, lit, out=.1, split=False):
    w.panel(s, z, width, height, pane(lit), out)
    if w.model.detail:
        w.panel(s, z-.09, width+.18, .09, FRAME, out+.04)
        if split:
            w.panel(s+width*.16, z, .07, height, FRAME, out+.04)


def joints(w, a, b, z, top, out, step=1.24):
    """Horizontal joints of the large pale cladding panels."""
    if w.model.detail:
        for i in range(1, int((top-z-.3)/step)+1):
            w.panel((a+b)/2, z+i*step, b-a, .045, JOINT, out)


def ribs(w, a, b, z, top, out=.075):
    if w.model.detail:
        n = round((b-a)/.62)
        for i in range(1, n):
            w.panel(a+(b-a)*i/n, z, .07, top-z, RIB, out)


def storefront(w, a, b, z, top, n, lit):
    """Tall bank glazing. A few separate bays are occupied after hours."""
    for i in range(n):
        s = a+(b-a)*(i+.5)/n
        w.panel(s, z, (b-a)/n, top-z, pane(i in lit), .06)
    if w.model.detail:
        for i in range(n+1):
            w.panel(a+(b-a)*i/n, z, .09, top-z, FRAME, .1)
        w.panel((a+b)/2, z+2.65, b-a, .08, FRAME, .11)


def ground(m):
    # Bank hall, drive-through passage and the smaller service block.
    hall = [(L+.3, S), (1.8, S), (1.8, N-.25), (-17.1, N-.25), (-17.1, 2.5), (L+.3, 2.5)]
    m.prism(hall, -.6, 5, WHITE, cap=False)
    service = [(11.2, S+.2), (15.8, S+.2), (15.8, N-.25), (11.2, N-.25)]
    m.prism(service, -.6, 5, WHITE, cap=False)
    w = m.walls(hall)
    storefront(w[2], 4.5, 17.7, .15, 4.35, 9, (2, 3, 7))
    joints(w[2], .05, 4.4, 0, 5, .03)
    storefront(w[3], .15, 4.6, .15, 3.85, 3, (1,))
    storefront(w[4], .1, 2.9, .15, 3.85, 2, (0,))
    storefront(w[0], 3.2, 18.4, .5, 3.7, 8, (1, 5))
    joints(w[1], 0, w[1].length, 0, 5, .03)
    for q in m.walls(service):
        joints(q, 0, q.length, 0, 5, .03)
    m.walls(service)[2].panel(1.1, 0, 1.05, 2.3, "c3c7c6", .05)
    # Recessed corner entrance below its pale canopy.
    m.box(-17.95, 6.82, -.6, 1.65, 1.2, 4.55, WHITE, top=False)
    m.box(-18.72, 4.95, 3.9, 3.7, 5.3, .95, WHITE)
    if m.detail:
        for x in (-19.3, -18.1):
            m.light(x, 4.6, 3.75, 2.6, "ffd29a", True)
        for y in (-4, 0, 4):
            m.light(6.5, y, 4.75, 3.2, "ffe0b4", True)


def upper(m):
    plan = [(L, S), (20.4, S), (20.4, -1.9), (R, -1.9), (R, N), (L, N)]
    # The northwest corner hangs above a dark reveal at the canopy.
    low = [(L+.55, S), (20.4, S), (20.4, -1.9), (R, -1.9), (R, N), (-19.3, N),
           (-19.3, N-.5), (L+.55, N-.5)]
    m.prism(low, 5, 6.4, DARK, cap=False, bottom=True)
    m.prism(plan, 6.4, EAVE, WHITE, cap="c4c7c4", bottom=True)
    south, _, _, _, north, west = m.walls(plan)

    # Ribbed metal half, facing Fifth, with offset vertical windows.
    frame = 20.6  # west end of the pale volume, x = -2.6
    a, b = frame, north.length-.35
    north.panel((a+b)/2, 4.85, b-a, EAVE-4.85, DARK, .055)
    ribs(north, a, b, 4.85, EAVE)
    for j, (z, xs) in enumerate(((5.9, (1.4, 4.0, 5.9, 8.8, 11.1, 14.6)),
                                 (10.6, (2.3, 4.9, 7.7, 9.9, 12.9, 15.3)))):
        for i, x in enumerate(xs):
            opening(north, a+x, z, 1.25, 3.05, (i*5+j*2) % 7 == 1, .11, True)

    # Pale street volume. A deep opening holds a second ribbed wall.
    x0, x1 = 3.4, 16.9
    north.panel((x0+x1)/2, 6.7, x1-x0, 6.75, DARK, .055)
    ribs(north, x0, x1, 6.7, 13.45)
    for s, z, wide, high in ((x0/2, 5, x0, 10.25), ((x1+frame)/2, 5, frame-x1, 10.25),
                             ((x0+x1)/2, 5, x1-x0, 1.7), ((x0+x1)/2, 13.45, x1-x0, 1.8)):
        north.box(s, z, wide, .57, high, WHITE, .285)
    joints(north, 0, x0, 5, 15.2, .6)
    joints(north, x1, frame, 5, 15.2, .6)
    joints(north, x0, x1, 5, 6.7, .6)
    for j, (z, xs) in enumerate(((7.1, (2.0, 5.4, 8.5, 11.6)), (10.45, (1.4, 4.3, 7.6, 11.2)))):
        for i, x in enumerate(xs):
            opening(north, x0+x, z, 1.2, 2.45, (i*3+j) % 5 == 3, .11)

    # Blank sign wall at Rio Grande, proud of the ribs and rising past the eave.
    m.box(-19.9, 5.27, 6.4, 1.1, 4.62, 13.3, WHITE)
    joints(west, -.5, 4.0, 6.4, 19.7, .085)
    joints(west, 4.05, west.length, 6.4, EAVE, .035)
    for z, on in ((7.1, False), (10.6, True)):
        for i in range(3):
            opening(west, 8.2+i*1.7, z, 1.5, 2.7, on and i == 1, .07)

    # Two banks of offices with projecting shades on the parking side.
    for k, (u, v) in enumerate(((-17.8, -5.8), (3.0, 19.6))):
        p, q = u-L, v-L
        n = round((q-p)/1.95)
        for j, z in enumerate((6.7, 10.75)):
            for i in range(n):
                s = p+(q-p)*(i+.5)/n
                south.panel(s, z, (q-p)/n, 2.9, pane((i*3+j*4+k*2) % 8 == 2), .06)
            if m.detail:
                for i in range(n+1):
                    south.panel(p+(q-p)*i/n, z, .1, 2.9, FRAME, .1)
        for z in (8.1, 13.0):
            south.box((p+q)/2, z-.06, q-p, 1.3, .12, FRAME, .65)
    south.panel(18.9, 6.4, 7.2, EAVE-6.4, DARK, .055)
    ribs(south, 15.3, 22.5, 6.4, EAVE)
    for i, (s, z) in enumerate(((16.7, 7.0), (19.8, 7.6), (17.8, 11), (21.1, 11.2))):
        opening(south, s, z, 1.2, 2.5, i == 2, .11)

    # East stair tower and its narrow window.
    m.prism(rectangle(19.15, 1.35, 4.3, 6.5), -.6, 18.5, WHITE, "bfc3c1")
    for q in m.walls(rectangle(19.15, 1.35, 4.3, 6.5))[1:3]:
        joints(q, 0, q.length, 0, 18.5, .035)
    m.wall((21.3, -1.9), (21.3, 4.6)).panel(4.9, 5.5, 1.1, 8.3, glass(PANE), .07)


def roof(m):
    """Hipped metal roof from the laser returns, open to plant on the east."""
    seam = standing_seam("9ba9ae")
    low, eave, mid = EAVE, 15.55, -.25  # the ridge sits just south of the axis
    edge, well = 6.25, 2.75

    def at(x, y, z):
        return x, mid+y, z

    for g in (-1, 1):
        def face(*points):
            points = points if g > 0 else points[::-1]
            pts = [at(x, g*y, z) for x, y, z in points]
            for i in range(1, len(pts)-1):
                m.tri(pts[0], pts[i], pts[i+1], seam)
        # Outer pitch, then the long inner plane falling to the east.
        face((16, edge, eave), (-19.2, edge, eave), (-17.3, 1.65, 17.5), (-4.5, well, 17.1),
             (16, 5.95, 15.65))
        face((-4.5, well, 17.1), (16, well, 15.65), (16, 5.95, 15.65))
        # Eave fascia, well lining and east end.
        face((16, edge, low), (-19.2, edge, low), (-19.2, edge, eave), (16, edge, eave))
        face((-4.5, well, low), (16, well, low), (16, well, 15.65), (-4.5, well, 17.1))
        face((16, well, low), (16, edge, low), (16, edge, eave), (16, 5.95, 15.65),
             (16, well, 15.65))
    for corners in (
            ((-17.3, -1.65, 17.5), (-4.5, -well, 17.1), (-4.5, well, 17.1), (-17.3, 1.65, 17.5)),
            ((-19.2, edge, eave), (-19.2, -edge, eave), (-17.3, -1.65, 17.5), (-17.3, 1.65, 17.5)),
            ((-19.2, edge, low), (-19.2, -edge, low), (-19.2, -edge, eave), (-19.2, edge, eave)),
            ((-4.5, -well, low), (-4.5, well, low), (-4.5, well, 17.1), (-4.5, -well, 17.1))):
        m.quad(*(at(*p) for p in corners), seam)
    m.box(-13.95, -.38, 16.9, 5.9, 4.1, 2.95, "d3d6d3", bottom=False)
    # Rooftop units stand on the low deck between the two roof wings.
    for x, y, w, d, h in ((-.25, -.78, 1.9, 2.8, 1.75), (5.0, .19, 3.7, 2.8, 2.15),
                          (9.45, .16, 3.7, 2.85, 2.15)):
        m.box(x, y, EAVE, w, d, h, metal("b4bcbd"), bottom=False)
        if m.detail:
            for k in (-.25, .25):
                for q in ((-.27, .1) if w > 3 else (-.2,)):
                    m.column(x+k*w, y+q*d, EAVE+h, min(w*.2, .45), .16, "59646a", 10)


def build(m):
    ground(m)
    upper(m)
    roof(m)
    m.box(6.5, 0, -.12, 9.4, 15, .16, pavers("b9b6ad"), bottom=False)
