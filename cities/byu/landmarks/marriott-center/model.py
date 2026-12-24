"""Marriott Center, Provo. A brick box floats on 38 round columns above a
recessed ring of glass, under a very shallow white hipped roof.

Local metres. The origin is the roof centre. Z is measured from the map's
smoothed grade there, 1412.69 m, so survey elevation = Z + 1412.69.
"""
from math import cos, sin, pi, hypot
from art import brick, glass, metal, pavers, window

PLACE = dict(name="Marriott Center", at=[-111.64933733, 40.25405747], angle=0,
             group="attraction", view=[0, 0, 8, 17.7, 57, 153], detail=60,
             anchor=[0, 0, 25], replace=[])

HX, HY = 58.8, 52.6            # half the measured roof, east and north
PLAZA = 2.86                   # surveyed concourse terrace
SOFFIT, BEAM, BRICK = 6.96, 8.46, 8.76
FASCIA, EAVE, PEAK = 19.35, 20.16, 22.66
NX, NY = 23.5, 21.5            # half width of the lower courts, mid side
GX, GY = 55.0, 48.8            # recessed glass ring
COURT = .25

BRICKWORK = brick("bd9270")
JOINT = "a67c5b"
CONCRETE = "e6e1d6"
WALL = "cfc8ba"
WHITE = "f3f3ef"
ROOF = "e3e5e2"
PAVING = pavers("d3cab9")
GRASS = "93b96c"
FRAME = metal("4b4a46")
PANE = glass("40555d")
ROOM = window("a98c5c")


def rounded(hx, hy, r, n=6):
    out = []
    for q, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        for i in range(n+1):
            a = pi/2*(q+i/n)
            out.append((sx*(hx-r)+r*cos(a), sy*(hy-r)+r*sin(a)))
    return out


def glazing():
    """First quadrant of the glass ring, in three runs that meet the courts."""
    def x(y): return GX*(1-(y/GY)**3)**(1/3)
    def y(x): return GY*(1-(x/GX)**3)**(1/3)
    east = [(x(NY*i/7), NY*i/7) for i in range(8)]
    north = [(NX*(1-i/8), y(NX*(1-i/8))) for i in range(9)]
    a, b = east[-1], north[0]
    fine = [a]
    for i in range(1, 400):
        t = pi/2*i/400
        c, s = cos(t)**(2/3), sin(t)**(2/3)
        p = (GX*c, GY*s)
        if p[1] > a[1] and p[0] > b[0]:
            fine.append(p)
    fine.append(b)
    run = [0]
    for p, q in zip(fine, fine[1:]):
        run.append(run[-1]+hypot(q[0]-p[0], q[1]-p[1]))
    corner, j = [a], 0
    for i in range(1, 16):
        s = run[-1]*i/16
        while run[j+1] < s:
            j += 1
        t = (s-run[j])/(run[j+1]-run[j])
        corner.append(tuple(u+(v-u)*t for u, v in zip(fine[j], fine[j+1])))
    return east, corner+[b], north


def mirrored(path, sx, sy):
    out = [(x*sx, y*sy) for x, y in path]
    return out if sx*sy > 0 else out[::-1]


def terraces(m, corner):
    """Four corner plazas around the lower mid-side courts."""
    for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
        ox = 62.3 if sx > 0 else 66
        oy = 63.5 if sy > 0 else 60
        if sx < 0:
            turn = [(ox, oy-9.6), (ox-9.6, oy)]
        else:
            turn = [(ox-9+9*cos(pi/2*i/5), oy-9+9*sin(pi/2*i/5)) for i in range(6)]
        # The north court opens out in two curved balustrades.
        mouth = [(30, oy), (26.6, 60.8), (24.4, 57), (NX, 53)] if sy > 0 else [(NX, oy)]
        side = [(ox, NY)]
        path = side+turn+mouth+corner[::-1]
        ring = mirrored(path, sx, sy)
        m.cap(ring, PLAZA, PAVING)

        def walls(points, low, tint):
            points = mirrored(points, sx, sy)
            for a, b in zip(points, points[1:]):
                m.quad((*a, low), (*b, low), (*b, PLAZA), (*a, PLAZA), tint)

        court = mouth+[corner[-1]]
        dock = [corner[0], side[0]]
        walls(court, .15 if sy > 0 else .4, WALL)
        walls(dock, -3.3 if sx < 0 else .4, WALL)
        # Planted banks meet the smoothed map terrain.
        edge = side+turn+mouth[:1]
        drop = [(8, -2.5) if sx < 0 else (3.4, .35),
                (5, -1.1 if sx < 0 else .35) if sy > 0 else (4, .35)]
        low = []
        for i, (x, y) in enumerate(edge):
            if i == 0:
                low.append((x+drop[0][0], y, drop[0][1]))
            elif i == len(edge)-1:
                low.append((x, y+drop[1][0], drop[1][1]))
            else:
                t = (i-1)/(len(edge)-3)
                a = pi/2*t
                low.append((x+drop[0][0]*cos(a), y+drop[1][0]*sin(a),
                            drop[0][1]*(1-t)+drop[1][1]*t))
        for i in range(len(edge)-1):
            if sx < 0 and i == 1:
                continue        # the diagonal approach stair
            a, b = (*edge[i], PLAZA), (*edge[i+1], PLAZA)
            c, d = low[i+1], low[i]
            face = [(x*sx, y*sy, z) for x, y, z in (d, c, b, a)]
            m.quad(*(face if sx*sy > 0 else face[::-1]), GRASS)
        for i in (0, len(edge)-1):
            x, y, z = low[i]
            face = [(edge[i][0], edge[i][1], z), (x, y, z), (*edge[i], PLAZA)]
            if (i == 0) != (sx*sy > 0):
                face.reverse()
            m.tri(*[(p*sx, q*sy, r) for p, q, r in face], WALL)
        # A solid curb is visible from afar. Thin rails come in up close.
        for line in (court, dock):
            pts = mirrored(line, sx, sy)
            for a, b in zip(pts, pts[1:]):
                w = m.wall(a, b)
                w.box(w.length/2, PLAZA, w.length, .32, .42, WHITE)
                if m.detail:
                    for h in (.72, 1.08):
                        m.beam(w.pt(0, PLAZA+h), w.pt(w.length, PLAZA+h), .035, FRAME, 3)
                    n = max(1, round(w.length/1.9))
                    for i in range(n):
                        m.beam(w.pt(w.length*i/n, PLAZA+.4),
                               w.pt(w.length*i/n, PLAZA+1.08), .04, FRAME, 3)


def approach(m, sy, top, base, near, run):
    """Broad diagonal stair and landing at each western street corner."""
    k = .5**.5
    cx, cy = -61.2, sy*(58.7 if sy > 0 else 55.2)
    out, across = (-k, sy*k), (k, sy*k)
    half = 6.79

    def p(t, s, z):
        return (cx+out[0]*t+across[0]*s, cy+out[1]*t+across[1]*s, z)

    def face(a, b, c, d, tint):
        m.quad(*((a, b, c, d) if sy > 0 else (d, c, b, a)), tint)

    def slab(t0, t1, z0, z1, tint):
        face(p(t1, -half, z1), p(t1, half, z1), p(t0, half, z0), p(t0, -half, z0), tint)
        for s, flip in ((half, 0), (-half, 1)):
            q = [p(t1, s, -2.7), p(t0, s, -2.7), p(t0, s, z0), p(t1, s, z1)]
            face(*(q[::-1] if flip else q), WALL)

    slab(0, near, PLAZA, top, PAVING)
    n = 14 if m.detail else 1
    if n == 1:
        slab(near, near+run, top, base, CONCRETE)
    for i in range(n if m.detail else 0):
        a, b = near+run*i/n, near+run*(i+1)/n
        z, low = top+(base-top)*i/n, top+(base-top)*(i+1)/n
        slab(a, b, z, z, CONCRETE)
        face(p(b, -half, low), p(b, half, low), p(b, half, z), p(b, -half, z), WALL)
    for s in (-half, half):
        m.beam(p(0, s, PLAZA+.3), p(near, s, top+.3), .24, WHITE, 4)
        m.beam(p(near, s, top+.3), p(near+run, s, base+.3), .24, WHITE, 4)


def concourse(m, east, corner, north):
    """The curved glass wall, with the same occupied bays at both scales."""
    ring = []
    for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
        q = mirrored(east[:-1]+corner[:-1]+north, sx, sy)
        ring += q[:-1]
    count = len(ring)
    for i, a in enumerate(ring):
        b = ring[(i+1) % count]
        x, y = (a[0]+b[0])/2, (a[1]+b[1])/2
        w = m.wall(a, b)
        lit = (i*37) % 101 < 27
        w.panel(w.length/2, PLAZA, w.length, SOFFIT-PLAZA, ROOM if lit else PANE, 0)
        if abs(x) < NX and y > 0:
            low = COURT
            w.panel(w.length/2, COURT, w.length, PLAZA-.55-COURT,
                    ROOM if (i*29) % 83 < 24 else PANE, 0)
            w.panel(w.length/2, PLAZA-.55, w.length, .6, WHITE, .12)
        elif abs(x) < NX or abs(y) < NY:
            low = PLAZA
            w.panel(w.length/2, -3.3 if x < 0 and abs(y) < NY else .4, w.length,
                    PLAZA+(3.3 if x < 0 and abs(y) < NY else -.4), WALL, 0)
        else:
            low = PLAZA
        if m.detail:
            m.beam((*a, low), (*a, SOFFIT), .085, FRAME, 4)
            w.box(w.length/2, PLAZA+2.45, w.length, .13, .13, FRAME, .03)
            if i % 4 == 1 and low == PLAZA and abs(x) > NX and abs(y) > NY:
                # Pairs of public doors in the four corner lobbies.
                for s in (.28, .5, .72):
                    w.box(w.length*s, PLAZA+.02, .1, .12, 2.42, WHITE, .07)
    # West service court doors, partly below the simplified terrain.
    for y in (-15, -5, 5, 15):
        x = -GX*(1-(abs(y)/GY)**3)**(1/3)-.3
        m.box(x, y, -3.2, .3, 4.4, 4.7, metal("8a9293"))
    # North lower forecourt.
    # Folded slightly to stay above both the map grade and the road stroke.
    def grade(x):
        return .3+(max(0, -5-x)*.014 if x < -5 else (x+5)*.026)
    rows = [(46, NX), (53, NX), (57, 24.4), (60.8, 26.6), (63.5, 30), (67, 30)]
    for (y0, w0), (y1, w1) in zip(rows, rows[1:]):
        for a, b, c, d in ((-w0, -5, -5, -w1), (-5, w0, w1, -5)):
            m.quad((a, y0, grade(a)), (b, y0, grade(b)),
                   (c, y1, grade(c)), (d, y1, grade(d)), PAVING)


def frame(m):
    """Ten north/south bays and nine east/west bays give the 38 supports."""
    for s in (-1, 1):
        for i in range(10):
            x = 11.76*(i-4.5)
            low = PLAZA if abs(x) > NX else (.15 if s > 0 else .4)
            m.column(x, s*(HY-1.5), low, .78, SOFFIT-low, CONCRETE,
                     12 if m.detail else 6, cap=False)
        for i in range(9):
            y = 11.69*(i-4)
            low = PLAZA if abs(y) > NY else (-3.3 if s < 0 else .4)
            m.column(s*(HX-1.5), y, low, .78, SOFFIT-low, CONCRETE,
                     12 if m.detail else 6, cap=False)
    for s in (-1, 1):
        for x in (-41, -29, 29, 41):
            m.light(x, s*47.6, PLAZA+3.6, 7.5, "ffc57f")
        for y in (-29, 29):
            m.light(s*53.6, y, PLAZA+3.6, 7.5, "ffc57f")
    for x in (-12, 0, 12):
        m.light(x, 53, PLAZA+2.8, 9, "ffc57f")


def shell(m):
    n = 7 if m.detail else 5
    body = rounded(HX-.22, HY-.22, 6.3, n)
    ledge = rounded(HX-.1, HY-.1, 6.4, n)
    reveal = rounded(HX-.55, HY-.55, 5.95, n)
    rim = rounded(HX, HY, 6.5, n)
    for a, b in zip(ledge, ledge[1:]+ledge[:1]):
        m.tri((0, 0, SOFFIT), (*b, SOFFIT), (*a, SOFFIT), CONCRETE)
    m.prism(ledge, SOFFIT, BEAM, CONCRETE)
    m.prism(reveal, BEAM, BRICK, "4a3d34", cap=False)
    m.prism(body, BRICK, FASCIA, BRICKWORK, cap=False, bottom=True)
    m.prism(rim, FASCIA, EAVE, WHITE, cap=False, bottom=True)
    # Nearly flat edge, then a 5% rise to a short east-west ridge.
    x, y, r = 56, 50, 6
    m.cap(rim, EAVE, ROOF, holes=[[(-x, -y), (-x, y), (x, y), (x, -y)]])
    a, b, c, d = [(*p, EAVE) for p in ((-x, -y), (x, -y), (x, y), (-x, y))]
    e, f = (-r, 0, PEAK-.2), (r, 0, PEAK-.2)
    m.quad(a, b, f, e, ROOF)
    m.quad(c, d, e, f, ROOF)
    m.tri(b, c, f, ROOF)
    m.tri(d, a, e, ROOF)
    # Raised expansion joints cross at the crown.
    top, lift = PEAK-.12, EAVE+.08
    for s in (-1, 1):
        m.beam((0, s*(HY-.4), lift), (0, s*y, lift), .12, "c6cbca", 4)
        m.beam((0, s*y, lift), (0, 0, top), .12, "c6cbca", 4)
        m.beam((s*x, 0, lift), (s*r, 0, top), .12, "d9dcda", 4)
    m.beam((-r, 0, top), (r, 0, top), .12, "d9dcda", 4)
    if m.detail:
        # Control joints share the column rhythm.
        for s in (-1, 1):
            for i in range(10):
                px = 11.76*(i-4.5)
                if abs(px) < 52:
                    m.box(px, s*(HY-.22), BRICK, .14, .06, FASCIA-BRICK, JOINT)
            for i in range(9):
                py = 11.69*(i-4)
                if abs(py) < 46:
                    m.box(s*(HX-.22), py, BRICK, .06, .14, FASCIA-BRICK, JOINT)


def rooftop(m):
    """Only bumps found in the height survey. Shapes are simplified."""
    for x, y, w, h in ((-39.7, -46.5, 3.2, 1.15), (40.7, -45.5, 3.0, .85),
                       (-40.3, 47.5, 3.0, .85), (40.8, 48.4, 3.0, .85)):
        z = EAVE+max(0, 50-abs(y))*.05-.05
        m.box(x, y, z, w, 2.6, h, metal("aeb4b4"), top="ccd0ce")
        if m.detail:
            for k in (-1, 1):
                m.box(x+k*w*.24, y, z+h, w*.36, 2.1, .06, "8c9495")
    for x, y, h in ((55.7, -16.5, 1.4), (33.7, 47.5, 1.3)):
        m.column(x, y, EAVE, .3, h, metal("868d8e"), 8 if m.detail else 5)


def build(m):
    east, corner, north = glazing()
    terraces(m, corner)
    # No tread may fall within 0.1 m of zero, where the map drapes vertices.
    approach(m, 1, 1.3, -2.0, 15.4, 8.6)
    approach(m, -1, 1.72, -2.0, 14.7, 10)
    concourse(m, east, corner, north)
    frame(m)
    shell(m)
    rooftop(m)
