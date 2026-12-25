"""South Caroliniana Library, original metric model from USGS lidar returns.

Local axes follow the building: +x runs along the Horseshoe front toward the
east wing, -y faces the lawn. The plan, roof levels and skylights are measured.
Openings, mouldings and columns are simplified by eye.
"""
from math import cos, sin, pi, hypot
from art import brick, glass, warm, washed, metal

PLACE = dict(name="South Caroliniana Library", at=[-81.0299598, 33.9983715], angle=19.75,
             group="civic", view=[0, -2, 6, 19.4, 54, -48], detail=52, replace=[])

BRICK = brick("96543f")
TRIM = "eeeae0"
STONE = washed("eeeae0")
ROOF = "e3e4e1"
PANE = glass("4b5d66")
LAMP = warm("d9a868")

# Wall faces. The front wall is y=S, the wings reach y=N, the old rear wall is y=R.
E, S, N, R = 20.85, -7.15, 11.45, 4.35
WEST, EAST = -9.4, 8.85          # inner faces of the two rear stair bays
STAIR = 3.8                      # radius of the rounded reading room stair
P, FRONT = 7.6, -11.25           # half width and face of the portico
EAVE, TOP = 12.85, 13.5          # flat roofs and parapet


def bow(r, n):
    return [(r*cos(pi*i/n), R+r*sin(pi*i/n)) for i in range(n+1)]


def shifted(path, d, closed):
    """Offset a counterclockwise path outward with mitred corners."""
    n, out = len(path), []
    for i, (x, y) in enumerate(path):
        near = []
        if closed or i:
            near.append((path[i-1], path[i]))
        if closed or i < n-1:
            near.append((path[i], path[(i+1) % n]))
        ns = []
        for (a, b), (c, e) in near:
            k = hypot(c-a, e-b)
            ns.append(((e-b)/k, (a-c)/k))
        (a, b), (c, e) = ns[0], ns[-1]
        k = 1+a*c+b*e
        out.append((x+d*(a+c)/k, y+d*(b+e)/k))
    return out


def band(m, path, z, top, out, tint, back=0, closed=True, under=False, inner=None):
    """A continuous course around the walls, open to the brick behind it."""
    a, b = shifted(path, out, closed), shifted(path, back, closed)
    n = len(path)
    for i in range(n if closed else n-1):
        j = (i+1) % n
        m.quad((*a[i], z), (*a[j], z), (*a[j], top), (*a[i], top), tint)
        m.quad((*a[i], top), (*a[j], top), (*b[j], top), (*b[i], top), tint)
        if under:
            m.quad((*b[i], z), (*b[j], z), (*a[j], z), (*a[i], z), tint)
        if inner is not None:
            m.quad((*b[j], inner), (*b[i], inner), (*b[i], top), (*b[j], top), tint)


def opening(m, wall, s, z, w, h, arched=False, on=False):
    pane = LAMP if on else PANE
    if arched:
        n = 10 if m.detail else 6
        wall.arch(s, z-.12, w+.34, h+.29, TRIM, .05, n)
        wall.arch(s, z, w, h, pane, .1, n)
    else:
        wall.panel(s, z-.12, w+.34, h+.29, TRIM, .05)
        wall.panel(s, z, w, h, pane, .1)
    if m.detail:
        straight = h-w/2 if arched else h
        for k in (-1, 1):
            wall.panel(s+k*w/6, z, .055, straight, TRIM, .13)
        rows = 5 if arched else 3
        for k in range(1, rows+arched):
            wall.panel(s, z+straight*k/rows-.03, w, .06, TRIM, .13)
        if arched:
            for a in (pi/3, 2*pi/3):
                c = wall.pt(s, z+straight, .13)
                d = wall.pt(s+.7*cos(a), z+straight+.7*sin(a), .13)
                m.beam(c, d, .03, TRIM, 3)
        wall.box(s, z-.26, w+.6, .3, .16, STONE, out=.1)


def bay(m, wall, s, lights="", upper=True, ground=True):
    if ground:
        opening(m, wall, s, .95, 1.5, 1.65, on="g" in lights)
    opening(m, wall, s, 3.95, 1.5, 3.65, True, "r" in lights)
    if upper:
        opening(m, wall, s, 9.35, 1.5, 1.65, on="u" in lights)


def walls(m, ring):
    m.prism(ring, 0, 12.6, BRICK, cap=False)
    band(m, ring, 3.08, 3.38, .07, STONE)

    front = m.wall((-E, S), (E, S))
    for x, lights in ((-17.75, "g"), (-11.1, ""), (-4.6, "r"), (4.6, "g"), (11.1, "r"), (17.75, "u")):
        bay(m, front, x+E, lights, upper=abs(x) > P)
    opening(m, front, E, 3.95, 1.5, 3.65, True, True)
    front.panel(E, .3, 2.35, 2.72, TRIM, .05)
    front.panel(E, .3, 1.85, 2.5, "f8f5ed", .1)
    if m.detail:
        front.panel(E, .3, .05, 2.5, "a7a196", .13)
        for k in (-.48, .48):
            for z in (.5, 1.65):
                front.panel(E+k, z, .6, .95, "d9d4c8", .13)

    side = m.wall((E, S), (E, N))
    for i, lights in enumerate(("", "g", "u", "")):
        bay(m, side, 2.35+i*4.63, lights)
    side = m.wall((-E, N), (-E, S))
    for i, lights in enumerate(("", "r", "", "g")):
        bay(m, side, 2.35+i*4.63, lights)
    back = m.wall((E, N), (EAST, N))
    bay(m, back, 3.0, "g")
    bay(m, back, 8.8)
    back = m.wall((WEST, N), (-E, N))
    bay(m, back, 2.8)
    bay(m, back, 8.5, "u")
    for a, b, lights in (((EAST, R), (STAIR, R), "u"), ((-STAIR, R), (WEST, R), "")):
        w = m.wall(a, b)
        bay(m, w, w.length/2, lights)


def roof(m, ring):
    # The entablature stops at the portico, then a low parapet follows each wing.
    open_path = [(P, S)] + ring[1:] + [ring[0], (-P, S)]
    band(m, open_path, 11.9, 12.5, .08, STONE, closed=False, under=True)
    band(m, open_path, 12.5, 12.85, .32, STONE, back=-.05, closed=False, under=True)
    band(m, open_path, 12.85, TOP, .04, STONE, back=-.36, closed=False, inner=12.15)

    def flat(x0, y0, x1, y1, z):
        m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), ROOF)
    front, rear, back = S+.3, R-.3, N-.3
    flat(14.6, front, E-.3, back, EAVE)
    flat(EAST+.3, rear, 14.5, back, 12.22)
    flat(.3-E, front, -14.6, back, EAVE)
    flat(-14.5, rear, -12.2, back, 13.15)
    flat(-12.2, rear, WEST-.3, back, 12.4)

    # Broad white gable of the 1840 block, with its raised end and rear walls.
    ridge, high, x = -1.35, 13.83, 14.6
    m.quad((-x, front, EAVE), (x, front, EAVE), (x, ridge, high), (-x, ridge, high), ROOF)
    m.quad((x, rear, EAVE), (-x, rear, EAVE), (-x, ridge, high), (x, ridge, high), ROOF)
    for c in (-14.6, 14.6):
        # Coped end wall, following the slope to the ridge.
        crest = [(front, TOP+.04), (ridge, 14.17), (rear, TOP+.04)]
        for side in (-.16, .16):
            face = [(c+side, front, EAVE-.05), *[(c+side, y, z) for y, z in crest], (c+side, rear, EAVE-.05)]
            if side > 0:
                face.reverse()
            for i in range(1, 4):
                m.tri(face[0], face[i], face[i+1], STONE)
        for (y0, z0), (y1, z1) in zip(crest, crest[1:]):
            m.quad((c-.16, y0, z0), (c+.16, y0, z0), (c+.16, y1, z1), (c-.16, y1, z1), STONE)
    for c in (-14.6, -12.2, 14.4):
        m.box(c, (R+N)/2, 12.15, .3, N-R-.6, 1.4, STONE, bottom=False)
    for x0, x1 in ((-14.76, WEST+.05), (EAST-.05, 14.55)):
        m.box((x0+x1)/2, R-.17, 12.15, x1-x0, .32, 1.33, STONE, bottom=False)
    for c in (.18-P, P-.18):
        # Close the parapet where it turns onto the portico.
        m.box(c, S+.15, 12.4, .44, .5, 1.12, STONE, bottom=False)
    bend = bow(STAIR-.3, 12 if m.detail else 8)
    m.cap(bend, 13.24, ROOF)
    a, b = bend[-1][0], bend[0][0]
    m.quad((a, rear, 13.24), (b, rear, 13.24), (b, R, 13.24), (a, R, 13.24), ROOF)
    m.quad((a, rear, EAVE), (b, rear, EAVE), (b, rear, 13.24), (a, rear, 13.24), STONE)

    # Three round skylights over the reading room.
    n = 20 if m.detail else 12
    for x in (-7.85, -.1, 7.45):
        m.column(x, ridge, 13.4, 1.42, 1.1, STONE, n, cap=False)
        m.column(x, ridge, 14.5, 1.42, .5, glass("63747a"), n, upper=.75, cap=False)
        m.column(x, ridge, 15.0, .75, .2, glass("63747a"), n, upper=0)
        if m.detail:
            m.edge([(x+1.42*cos(pi*i/10), ridge+1.42*sin(pi*i/10)) for i in range(20)],
                   14.5, .07, TRIM, 4)
            for i in range(8):
                a = pi*i/4
                m.beam((x+1.42*cos(a), ridge+1.42*sin(a), 14.53),
                       (x+.75*cos(a), ridge+.75*sin(a), 15.03), .035, TRIM, 3)
    for x in (-11.4, -4, 3.7, 11.2):
        m.box(x, ridge, 13.6, .6, .6, .6, metal("9da2a1"), bottom=False)


def portico(m):
    mid, deep = (FRONT+S)/2, S-FRONT
    m.box(0, mid-.25, -.3, 2*P+.9, deep+.9, .6, brick("9b6552"), bottom=False)
    n = 24 if m.detail else 14
    for x in (-6.8, -2.27, 2.27, 6.8):
        y = FRONT+.78
        m.box(x, y, .2, 1.62, 1.55, .3, STONE, bottom=False)
        m.column(x, y, .5, .73, 8.7, STONE, n, upper=.6, cap=False)
        m.column(x, y, 9.2, .6, .22, STONE, n, upper=.76, cap=False)
        m.box(x, y, 9.42, 1.6, 1.55, .28, STONE, top=False)
        if m.detail:
            m.column(x, y, 9.0, .66, .07, STONE, n)

    # Deep plain entablature and stepped attic. The soffit covers the porch.
    m.box(0, mid, 9.7, 2*P, deep, 2.8, STONE, top=False)
    ring = [(-P, S), (-P, FRONT), (P, FRONT), (P, S)]
    band(m, ring, 10.75, 10.9, .1, STONE, closed=False, under=True)
    band(m, ring, 12.5, 12.85, .32, STONE, back=-.3, closed=False, under=True)
    band(m, ring, 12.85, 13.5, 0, STONE, back=-.32, closed=False, inner=12.8)
    m.box(0, FRONT+.35, 12.85, 2*P-1.1, .66, 1.1, STONE, bottom=False)
    m.quad((-P+.3, FRONT+.3, 13.42), (P-.3, FRONT+.3, 13.42),
           (P-.3, S+.3, EAVE), (-P+.3, S+.3, EAVE), ROOF)


def build(m):
    arc = bow(STAIR, 12 if m.detail else 8)
    ring = [(-E, S), (E, S), (E, N), (EAST, N), (EAST, R), *arc, (WEST, R), (WEST, N), (-E, N)]
    walls(m, ring)
    roof(m, ring)
    portico(m)
    for x in (-14.85, 14.85):
        m.box(x, S-.12, 0, .16, .16, 11.9, STONE, bottom=False, top=False)
    m.light(0, -9.2, 6.5, 7, "ffc98f")
