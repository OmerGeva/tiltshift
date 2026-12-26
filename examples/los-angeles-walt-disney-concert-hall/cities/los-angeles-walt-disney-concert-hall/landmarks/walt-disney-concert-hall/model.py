"""Walt Disney Concert Hall, 111 South Grand Avenue.

Grand Avenue runs along the negative Y side and First Street along positive X.
Zero is the Grand Avenue sidewalk. Every sail is a ruled sheet between a rim
measured in the 2023 federal lidar and a lower edge set back beneath it.
"""
from math import cos, hypot, pi, sin, tau

from art import ashlar, ceramic, edges, glass, metal, warm

PLACE = dict(
    name="Walt Disney Concert Hall",
    at=[-118.24985, 34.0553],
    angle=50.8,
    group="attraction",
    view=[8, 0, 14, 18.1, 60, -84],
    detail=60,
    replace=[
        [[-63.3, 53.4], [-61.5, -23.3], [-50.3, -23], [-41, -33], [-10, -35.5], [5, -39.7], [34.5, -38],
         [45, -34], [50, -27], [61, -21], [79, -18], [79.5, 45], [69, 58.5], [44, 58.5], [-51, 54]],
    ],
    lot=dict(ground=[[-64.3, -24.4], [-51, -24.4], [-51, -34], [-34, -36], [-10, -37], [2, -40.6], [36, -40.6],
                     [47, -36], [52, -31], [66, -29], [75, -22], [80.3, -20], [80.3, 46], [70, 59.4],
                     [44, 59.4], [-64.3, 54.6]], surface="plaza"),
)

STEEL = [metal(c) for c in ("b6b5b1", "bfbdb8", "c7c5bf", "bab9b6")]
# The lower sheets curve more, so they use a smoothed finish without floodlight.
LOW = [ceramic(c) for c in ("b3b3b0", "bcbbb7", "c4c3be", "b7b7b3")]
BRIGHT = [ceramic(c) for c in ("c9c8c4", "d3d2cd", "c1c1be", "dad8d2")]
LINING = metal("8d8f90")
RIM = metal("d6d9db")
STONE = ashlar("d9cdb6")
STONE_TOP = "d8cfbd"
ROOF = "d9dbdb"
TERRACE = "c9cac8"
PAVING = "d3cbbd"
STEP = "cfc7b9"
GARDEN = "8fa070"
TRACK = metal("9a9fa3")
PANE = glass("6f929b")
DARK = glass("3d4c55")
MULLION = metal("a9b3b7")
ROOM = warm("6b7467")
GARDEN_Z, LOBBY_Z = 10.0, 20.5


# ---- curves and sheets ------------------------------------------------------

def curve(points, n):
    """n+1 points at even distance along a smooth curve through `points`."""
    p = [tuple(map(float, q)) for q in points]
    if len(p) == 2:
        return [tuple(a+(b-a)*i/n for a, b in zip(*p)) for i in range(n+1)]
    ext = [tuple(2*a-b for a, b in zip(p[0], p[1]))] + p + [tuple(2*a-b for a, b in zip(p[-1], p[-2]))]
    fine = []
    for i in range(1, len(p)):
        a, b, c, d = ext[i-1:i+3]
        for k in range(12):
            t = k/12
            fine.append(tuple(.5*(2*q+(r-o)*t+(2*o-5*q+4*r-s)*t*t+(3*q-o-3*r+s)*t**3)
                              for o, q, r, s in zip(a, b, c, d)))
    fine.append(p[-1])
    run = [0]
    for a, b in zip(fine, fine[1:]):
        run.append(run[-1]+hypot(*(y-x for x, y in zip(a, b))))
    out, j = [], 0
    for i in range(n+1):
        s = run[-1]*i/n
        while j < len(run)-2 and run[j+1] < s:
            j += 1
        t = (s-run[j])/((run[j+1]-run[j]) or 1)
        out.append(tuple(a+(b-a)*t for a, b in zip(fine[j], fine[j+1])))
    return out


def length(points):
    return sum(hypot(*(y-x for x, y in zip(a, b))) for a, b in zip(points, points[1:]))


def level(points, z):
    return [(x, y, z) for x, y in points]


def sail(m, top, low, bulge=0, back=0, skin=STEEL, seed=0, mid=None, far=None, rows=None):
    """A steel sheet. Its outside is to the right when walking along the rim.

    `bulge` pushes the middle outward, `back` gives a freestanding sheet a
    second face and a rim. `mid` adds a measured curve halfway down.
    """
    span = length(curve(top, 12))
    height = max(1, max(q[2] for q in top)-min(q[2] for q in low))
    if m.detail:
        nx, nz = max(2, round(span/3)), max(2, round(height/2.6))
    else:
        nx, nz = far or (max(2, round(span/8)), 2 if bulge or mid or height > 14 else 1)
    if rows and m.detail:
        nz = rows
    a, b = curve(low, nx), curve(top, nx)
    c = curve(mid, nx) if mid else None
    grid = []
    for i in range(nx+1):
        j, k = max(0, i-1), min(nx, i+1)
        dx, dy = b[k][0]-b[j][0], b[k][1]-b[j][1]
        d = hypot(dx, dy) or 1
        out = (dy/d, -dx/d)
        column = []
        for r in range(nz+1):
            t = r/nz
            if c:
                w = ((1-t)*(1-2*t), 4*t*(1-t), t*(2*t-1))
                q = [w[0]*u+w[1]*v+w[2]*s for u, v, s in zip(a[i], c[i], b[i])]
            else:
                q = [u+(v-u)*t for u, v in zip(a[i], b[i])]
            swell = bulge*sin(pi*t)*min(1, 5*(i/nx)*(1-i/nx))      # ends meet their neighbors
            column.append(tuple(round(v*20)/20 for v in (q[0]+out[0]*swell, q[1]+out[1]*swell, q[2])))
        grid.append((column, out))
    for i in range(nx):
        for r in range(nz):
            p, q = grid[i][0], grid[i+1][0]
            # Long panels in a running bond, brushed in four close tones.
            tone = skin[(((i+(r % 2)) // 2)*7+r*5+seed) % 4] if m.detail else skin[1]
            m.quad(p[r], q[r], q[r+1], p[r+1], tone)
    if back:
        def inner(i, r):
            column, out = grid[i]
            x, y, z = column[r]
            return (round(20*(x-out[0]*back))/20, round(20*(y-out[1]*back))/20, z)
        for i in range(nx):
            steps = [0, nz] if not (bulge or mid) else range(0, nz+1)
            for r, s in zip(steps, steps[1:]):
                m.quad(inner(i+1, r), inner(i, r), inner(i, s), inner(i+1, s), LINING)
            m.quad(grid[i][0][nz], grid[i+1][0][nz], inner(i+1, nz), inner(i, nz), RIM)
        for r in range(nz):
            m.quad(inner(0, r), grid[0][0][r], grid[0][0][r+1], inner(0, r+1), RIM)
            m.quad(grid[nx][0][r], inner(nx, r), inner(nx, r+1), grid[nx][0][r+1], RIM)
    return grid


def glazed(m, a, b, z, top, bays, rows, lit=(), pane=PANE):
    """A glass wall from a to b with thin mullions and a few occupied bays."""
    w = m.wall(a, b)
    if not lit:
        m.quad(w.pt(0, z), w.pt(w.length, z), w.pt(w.length, top), w.pt(0, top), pane)
    else:
        step, rise = w.length/bays, (top-z)/rows
        for r in range(rows):
            i = 0
            while i < bays:
                j, on = i+1, (i, r) in lit
                while j < bays and ((j, r) in lit) == on:
                    j += 1
                m.quad(w.pt(i*step, z+r*rise), w.pt(j*step, z+r*rise), w.pt(j*step, z+r*rise+rise),
                       w.pt(i*step, z+r*rise+rise), ROOM if on else pane)
                i = j
    if m.detail:
        for i in range(1, bays):
            w.panel(w.length*i/bays, z, .13, top-z, MULLION, .06)
        for r in range(1, rows):
            w.panel(w.length/2, z+(top-z)*r/rows-.06, w.length, .12, MULLION, .07)


# ---- the hall ---------------------------------------------------------------

HALL = [(-36.2, 5.3), (-14.2, 43), (46.5, 11.5), (22.5, -28)]     # W, N, E, S corners of the roof
SAG = [37.4, 34.8, 32.3, 30.6, 30.5, 32.4, 34.5, 36.4, 38.4]      # measured from west to east


def on_roof(s, t):
    (ax, ay), (bx, by), (cx, cy), (dx, dy) = HALL
    f = s*8
    i = min(7, int(f))
    z = SAG[i]+(SAG[i+1]-SAG[i])*(f-i)
    return ((1-s)*((1-t)*ax+t*bx)+s*((1-t)*dx+t*cx), (1-s)*((1-t)*ay+t*by)+s*((1-t)*dy+t*cy), z)


def roof(m):
    for i in range(8):
        a, b = i/8, (i+1)/8
        m.quad(on_roof(a, 0), on_roof(b, 0), on_roof(b, 1), on_roof(a, 1), ROOF)
        for t in (0, 1) if i in (3, 4) else (0,) if i == 5 else ():
            p, q = on_roof(a, t), on_roof(b, t)
            if t:
                p, q = q, p
            m.quad((*p[:2], 30), (*q[:2], 30), q, p, LINING)
    # Below the roof the box draws in behind the freestanding screens.
    foot = [(*on_roof(s, t)[:2], LOBBY_Z) for s, t in ((.55, .2), (.8, .16), (.8, .84), (.55, .8))]
    head = [on_roof(s, t) for s, t in ((.55, 0), (1, 0), (1, 1), (.55, 1))]
    knee = [(*on_roof(s, t)[:2], 31) for s, t in ((.55, .03), (.93, .06), (.93, .9), (.55, .94))]
    for i in range(3):
        m.quad(foot[i], foot[i+1], knee[i+1], knee[i], LINING)
    m.quad(knee[1], knee[2], head[2], head[1], LINING)
    # Eight square skylights, in pairs near the corners.
    for x, y in [(-13.5, 32.5), (-4.7, 31.7), (-26.5, 9.7), (-21, 3), (27.5, 13.2), (38.5, 7), (22, -21.5), (11.2, -15.2)]:
        z = height(x, y)
        m.box(x, y, z-.5, 2.7, 2.7, 1.25, "f1f2f1", .528, bottom=False, top=glass("6f8f90"))
    # The window-washing track runs just inside the parapet.
    w, e = .075, .925
    ring = [(w+(e-w)*i/8, .075) for i in range(9)]+[(e-(e-w)*i/8, .925) for i in range(9)]
    pts = [on_roof(s, t) for s, t in ring]
    for a, b in zip(pts, pts[1:]+pts[:1]):
        d = hypot(b[0]-a[0], b[1]-a[1]) or 1
        nx, ny = (b[1]-a[1])/d*.27, -(b[0]-a[0])/d*.27
        m.quad((a[0]+nx, a[1]+ny, a[2]+.32), (b[0]+nx, b[1]+ny, b[2]+.32),
               (b[0]-nx, b[1]-ny, b[2]+.32), (a[0]-nx, a[1]-ny, a[2]+.32), TRACK)
    # Two maintenance booms.
    m.beam((8.5, 27.5, 32.2), (19.5, 36.5, 36.6), .26, TRACK, 4)
    m.beam((-1, -8, 31.4), (-8, -22, 32.6), .22, TRACK, 4)


def height(x, y):
    """Roof height at a point, by a coarse search along the sag."""
    best = min(((on_roof(s/24, t/12)) for s in range(25) for t in range(13)),
               key=lambda q: (q[0]-x)**2+(q[1]-y)**2)
    return best[2]


def hall(m):
    roof(m)
    # West wall and its two flaring corners.
    sail(m, [(-14, 44, 38.4), (-37, 5, 38.4)], [(-9, 32.5, 10), (-23, 4.5, 10)], -.8, seed=1)
    sail(m, [(-37, 5, 38.4), (-33, 3, 37.4), (-29, 0, 36.6), (-24, -3.4, 35.1)],
         [(-23, 4.5, 10), (-21, 3, 10), (-18.5, 1, 10), (-15.5, -2, 10)], seed=2)
    sail(m, [(1, 38, 34.7), (-3, 39, 35.7), (-8, 41, 36.9), (-14, 44, 38.4)],
         [(3, 29.5, 10), (0, 30, 10), (-4, 31, 10), (-9, 32.5, 10)], seed=3)
    # The lobe toward Hope Street.
    sail(m, [(31, 23.4, 32), (36, 28, 32.6), (37, 34, 33.7), (35, 40, 35.2), (31, 43, 36.3)],
         [(28, 24.5, 10), (31, 27.5, 10), (32, 31, 10), (31, 35, 10), (28.5, 37.5, 10)], .3, seed=4)
    sail(m, [(31, 43, 36.3), (26, 43, 35.6), (20, 43, 34.6), (14, 43.3, 33.6), (7, 43.5, 32.4)],
         [(28.5, 37.5, 10), (24, 37.3, 10), (19, 37.3, 10), (14, 37.4, 10), (8.5, 37.5, 10)], seed=5)
    sail(m, [(7, 43.5, 32.4), (7.2, 32, 30.9)], [(8.5, 37.5, 10), (8.5, 30, 10)], seed=6)
    m.cap([(7.7, 31.6), (30, 19.6), (30.2, 23.8), (34.4, 28.3), (35.3, 33.8), (33.5, 38.7), (30, 41.2), (7.7, 41.8)], 30.9, ROOF)
    # The lobe toward Grand Avenue.
    sail(m, [(-17, -7, 31), (-21, -11, 31.6), (-22.4, -18, 32.8), (-21, -25, 34.3), (-19, -30, 35.6), (-16, -36, 37.2)],
         [(-12, -8, 10), (-14.5, -12, 10), (-15.2, -17, 10), (-14.5, -21.5, 10), (-13.5, -25, 10), (-12, -28.5, 10)],
         .5, seed=7)
    sail(m, [(-16, -36, 37.2), (-11, -34, 36.2), (-6, -32.5, 35.3), (0, -31.6, 33.9), (3, -32, 33.2), (7.5, -33, 31.9)],
         [(-12, -28.5, 10), (-9.5, -28, 10), (-6.5, -27.2, 10), (-3, -26.7, 10), (0, -26.5, 10), (2.7, -26.5, 10)],
         seed=8)
    sail(m, [(7.5, -33, 31.9), (1.5, -20, 30.8)], [(2.7, -26.5, 10), (0, -19, 10)], seed=9)
    m.cap([(-14, -32.4), (-10, -31.5), (-5.5, -30.3), (0, -30), (5.9, -30.7), (1.4, -18.5), (-15.8, -7.4), (-19.6, -11.5),
           (-20.8, -17.8), (-19.4, -24), (-17.2, -28.6)], 30.9, ROOF)
    # Four great screens stand clear of the roof toward First and Grand.
    sail(m, [(5.5, -26, 37.2), (10, -29.5, 38.7), (15, -32, 40.3), (20, -33.5, 42), (25, -34, 43.7)],
         [(6.5, -19, 10), (9.5, -22.2, 10), (13, -24.7, 10), (17, -26.2, 10), (21.3, -26.6, 10)], .4, .6, seed=10)
    sail(m, [(25, -34, 43.7), (27, -30, 43.2), (29, -26, 42.6), (31, -21, 41.8), (34, -17.5, 41.1), (39, -13, 39.9)],
         [(21.5, -26.6, LOBBY_Z), (23.5, -23.7, LOBBY_Z), (26, -20.2, LOBBY_Z), (28.5, -16.8, LOBBY_Z),
          (31, -13.3, LOBBY_Z), (34, -9.7, LOBBY_Z)], 0, .6, seed=11)
    sail(m, [(41.8, -9.5, 41.9), (42.5, -5, 42.2), (43.7, 0, 42.3), (46, 3, 42.5), (48.5, 7, 42.6), (51, 12, 42.5)],
         [(35.5, -8, LOBBY_Z), (36.3, -4.5, LOBBY_Z), (37.4, -.5, LOBBY_Z), (38.6, 3.5, LOBBY_Z), (40, 7.6, LOBBY_Z),
          (41.5, 12, LOBBY_Z)], 0, .6, seed=12)
    sail(m, [(51, 12, 42.5), (46, 15, 40.9), (41, 18, 39.3), (36, 21, 37.6), (31, 24, 35.8)],
         [(41.5, 12, LOBBY_Z), (38.5, 14, 17), (35.5, 16.5, 12), (32, 19, 10), (28.5, 21, 10)], 0, .6, seed=13)
    # Glass fills the slots between the sheets.
    glazed(m, (34.2, -10.4), (36.6, -7.6), LOBBY_Z, 37.4, 3, 9, {(0, 1), (1, 1), (2, 2), (1, 4), (0, 5), (2, 6)})
    glazed(m, (36.9, -11.4), (39.6, -8.4), 25, 36.6, 3, 6, {(1, 1), (0, 3), (2, 4)})
    m.quad((34.2, -10.4, 36.6), (36.9, -11.4, 36.6), (39.6, -8.4, 36.6), (36.6, -7.6, 36.6), PANE)
    for low, ring, z in (
            ([(8.6, 29), (8.6, 34), (3, 30), (3, 27)], [(8, 31), (7.6, 38.5), (1.8, 35), (1.5, 29)], 25.4),
            ([(.2, -19.5), (1.8, -24), (6.4, -19.4), (8, -14), (0, -13)],
             [(1.2, -20), (3.6, -25.5), (6.2, -23), (8, -15), (1, -14)], 25.6),
            ([(-16, -2.6), (-12.6, -7.6), (-10, -5), (-11, 0)],
             [(-20.5, -3.6), (-17, -7.6), (-13, -6), (-14, 0)], 25.6)):
        m.prism(low, GARDEN_Z, z, PANE, roof=ring)
        if m.detail:
            for (a, b), (c, d) in zip(edges(low), edges(ring)):
                for k in range(1, 4):
                    t = k/4
                    m.beam((*(p+(q-p)*t for p, q in zip(a, c)), 10+(z-10)*t),
                           (*(p+(q-p)*t for p, q in zip(b, d)), 10+(z-10)*t), .09, MULLION, 3)


# ---- Grand Avenue and the entrance -------------------------------------------

def avenue(m):
    # Terrace over the lobbies, seen between the hall and the lower sails.
    m.cap([(15.4, -37), (20, -38), (29, -37.6), (33.4, -35), (31.8, -26), (30.8, -18), (34, -14.3), (39, -13.2),
           (44.6, -13.6), (41.8, -9), (41, -3), (42.6, 4), (47, 9), (51, 11.8), (46.5, 16.5), (43.6, 22), (41.6, 28),
           (36.6, 27), (28, 20), (16, -8), (15, -24)], LOBBY_Z, TERRACE)
    m.quad((6.4, -36.6, 11.6), (12, -36.5, 15), (12, -23, 14.5), (7, -22, 10), LOW[0])
    m.quad((12, -36.5, 15), (15.4, -37, LOBBY_Z), (15, -24, LOBBY_Z), (12, -23, 14.5), LOW[0])
    # The sail over the shop, folded on the ridge at its west end.
    sail(m, [(-32.3, -33, 16.1), (-28, -34, 15.8), (-23, -34.5, 15.6), (-15, -35, 15), (-8, -34.4, 14.3), (0, -32.6, 13),
             (6, -30.5, 11.6)],
         [(-30.5, -31.5, 4.4), (-27, -32.3, 4.4), (-22, -32.8, 4.4), (-15, -33.1, 4.4), (-8, -32.7, 4.4), (0, -31, 4.4),
          (6, -29, 4.4)], .35, .45, seed=2, skin=LOW)
    ridge = [(-22.3, -12.7, 14.4), (-25, -18, 14.6), (-29, -26, 15.3), (-32.3, -33, 16.1)]
    fold = [(-37.2, -7.4, 13), (-36.2, -14, 12.4), (-34.6, -22, 10.8), (-32.6, -31.5, 8.4)]
    lip = [(-41.4, -8, 5.2), (-41, -16, 4.8), (-40.6, -24, 4.5), (-39.6, -33, 4.2)]
    sail(m, ridge, fold, .5, seed=5, skin=LOW, far=(3, 1), rows=3)
    sail(m, fold, lip, 1, seed=6, skin=LOW, far=(3, 2), rows=4)
    sail(m, ridge[::-1], [(-12, -33.6, 14.6), (-12.6, -27, 11), (-14, -20, 10), (-14.4, -15, 10)], .6, seed=1, skin=LOW,
         far=(3, 1), rows=4)
    m.quad((-39.6, -33, 4.2), (-30.5, -31.5, 4.4), (-32.3, -33, 16.1), (-32.6, -31.5, 8.4), LOW[2])
    # Polished screen that touches the sidewalk.
    sail(m, [(-8.5, -34, 7), (-4, -37.8, 6.8), (0, -38.4, 6.9), (4.5, -37.6, 8.4), (8.5, -35.6, 8.6)],
         [(-6, -33, 0), (-3, -35.8, 0), (.5, -36.6, 0), (5, -36, 0), (9, -34, 0)], .2, seed=3, skin=BRIGHT)
    m.cap([(-8.3, -33.8), (-4, -37.5), (0, -38.1), (4.5, -37.3), (8.4, -35.4), (8, -31), (-7, -31)], 6.75, TERRACE)
    # Two long sails over the cafe, the upper one with a sharp prow.
    sail(m, [(5, -37.6, 12.6), (8.5, -38.4, 15.4), (15, -39.3, 19.5), (20, -39.5, 21.1), (25, -39.5, 22.1), (30, -38.7, 23),
             (34.5, -37.3, 23.6)],
         [(6, -35.5, 11), (9, -36, 11), (14, -36.8, 11), (19, -37.2, 11), (24, -37, 11), (28.5, -36.2, 11), (32.6, -34.8, 11)],
         .7, .5, seed=8, skin=LOW)
    sail(m, [(34.5, -37.3, 23.6), (33, -32, 23.1), (31.6, -26, 22.6), (31, -20, 21.8), (32, -16, 21.6)],
         [(32.6, -34.8, 11), (32, -31, 11), (31.4, -26, 11), (31, -21, 11), (32, -17, 11)], -.3, .5, seed=9, skin=LOW)
    sail(m, [(5, -39.6, 12.2), (10, -39.9, 12.8), (18, -40.1, 13.5), (26, -39.6, 14), (35, -37.6, 14.6), (45, -34, 15.2)],
         [(7, -37, 3.6), (12, -37.6, 3.8), (19, -37.9, 4.1), (27, -37.2, 4.4), (35, -35.2, 4.7), (43.4, -31.6, 5)],
         .5, .5, seed=1, skin=LOW)
    m.cap([(6, -37.4), (18, -38), (35, -36.4), (43.6, -33), (40, -30.5), (38.8, -25.6), (36, -19), (31.5, -17), (17, -30), (15.8, -36.4), (6.4, -36.7)], 12.6, TERRACE)
    sail(m, [(45, -34, 15.2), (40.3, -31, 13.7), (39, -25.5, 13.2)], [(43.4, -31.6, 5), (40, -30, 5), (39, -26, 5)], seed=4, skin=LOW)
    # A sheet spins down from a second prow beside the doors.
    peak = (46, -13.6, 23.6)
    sail(m, [(31.4, -17.6, 21.6), (35, -13.6, 21.9), (40, -12.7, 22.6), peak],
         [(37, -27, 5.4), (43, -27.4, 5), (49, -27.2, 4.7), (56, -25.6, 4.5)], 0, .4, seed=6, skin=BRIGHT,
         mid=[(34, -19.8, 11.4), (39, -19.4, 11.2), (44, -18.8, 11.4), (49.4, -18, 11.6)])
    # The hanging sheet that curves above the entrance glass.
    sail(m, [peak, (42.8, -9, 22.6), (41.6, -3, 21.7), (43, 3.5, 21.6), (47, 8.6, 22), (51, 11, 23.3)],
         [(45.6, -11.5, 13), (43.6, -8, 11.2), (42.9, -3, 9.6), (44.4, 1.5, 8.6), (48, 3.4, 8), (52.4, 3.8, 8)], -.3, .5, seed=7, skin=LOW)
    # Low curved wall next to the stairs.
    sail(m, [(37, -29.5, 6.6), (46, -30, 6.3), (55, -28.6, 7), (63, -26.6, 8.3)],
         [(37, -28.3, 0), (46, -28.7, 0), (55, -27.3, 0), (61.6, -25.4, 0)], .3, .4, seed=3, skin=LOW)
    sail(m, [(6, -30.5, 11.6), (8.4, -34.6, 11.6)], [(6, -29, 0), (9, -34, 0)], seed=2, skin=LOW)
    # Street level glass, set back under the sails.
    glazed(m, (-31, -29.5), (-9, -30.8), 0, 4.8, 9, 2, {(1, 0), (2, 0), (4, 0), (4, 1), (6, 0), (7, 1)}, DARK)
    glazed(m, (9, -33.5), (30, -34), 0, 5, 10, 2, {(0, 0), (2, 0), (3, 0), (3, 1), (5, 0), (7, 0), (8, 1)}, DARK)
    glazed(m, (30, -34), (38.5, -28.2), 0, 5.2, 4, 2, {(1, 0), (2, 0)}, DARK)
    glazed(m, (-37.5, -29), (-31, -29.5), 0, 4.6, 3, 1, {(1, 0)}, DARK)
    glazed(m, (-37.5, -10), (-37.5, -29), 0, 5, 6, 1, {(2, 0), (4, 0)}, DARK)
    # Entrance glass, on the landing.
    door = [(43.4, -17), (42.3, -10), (41.8, -3), (43.4, 2.4), (47.4, 4.9), (52, 4.9)]
    lit = [{(0, 0), (1, 1)}, {(0, 0), (1, 0), (2, 1)}, {(0, 1), (1, 0), (2, 0)}, {(0, 0)}, {(1, 0)}]
    for a, b, top, on in zip(door, door[1:], (12.2, 12.2, 10.4, 9.4, 8.8), lit):
        glazed(m, a, b, 4, top, 3, 3, on)


def founders(m):
    # The big leaning sail between the entrance and First Street.
    rim = [(50, 10.4, 23.3), (53, 9.2, 24), (57, 8.4, 25.6), (61, 8.6, 27.2), (64, 10.6, 28), (66.5, 14, 28.3), (68.5, 18.5, 28.3)]
    sail(m, rim, [(53, 2.6, 4), (56.5, -1.2, 4), (61.5, -4.6, 4), (67, -6, 4), (71.6, -4.4, 4), (75, 3, 4), (74.6, 19, 4)],
         .5, seed=5, skin=LOW, far=(8, 2))
    crest = [(68.5, 18.5, 28.3), (65, 16.5, 27.6), (61, 14.8, 26.6), (56, 13.4, 24.6), (51, 14.4, 23.8), (47, 17.3, 24), (44, 22, 23.9),
             (42, 28.5, 25.2)]
    sail(m, crest, [(74.6, 19, 4), (68, 18.6, 4), (62, 17, 4), (56, 16.4, 4), (51.5, 18, 5), (48, 21, 7), (45, 25, 9), (43, 30, 10)],
         -.4, seed=2, skin=LOW, far=(8, 2))
    sail(m, [(42, 28.5, 25.2), (36.4, 27.4, 24.4)], [(43, 30, 10), (36, 28.4, 10)], seed=1, skin=LOW)
    m.cap([p[:2] for p in rim]+[p[:2] for p in crest[1:6]]+[(48.6, 13)], 22.6, LINING)
    # The Founders Room, a small cluster of bright folded petals.
    c = (54.4, 29)
    top = [(48, 30.6, 26), (49, 25.8, 25.2), (51.4, 22.6, 24.6), (55, 20.8, 25.4), (59.6, 22.8, 25), (60.2, 28, 26.2), (57.6, 31.6, 25),
           (54.4, 33.4, 26.8), (51.6, 31.4, 25.4)]
    waist = [(c[0]+(x-c[0])*.76, c[1]+(y-c[1])*.76, 12.5) for x, y, _ in top]
    foot = [(c[0]+(x-c[0])*.95, c[1]+(y-c[1])*.95, 3.4) for x, y, _ in top]
    for i in range(len(top)):
        j = (i+1) % len(top)
        m.quad(waist[i], waist[j], top[j], top[i], BRIGHT[i % 4])
        m.quad(foot[i], foot[j], waist[j], waist[i], BRIGHT[(i+2) % 4])
        m.tri(top[i], top[j], (*c, 25.2), BRIGHT[(i+1) % 4])
    for (x, y), (u, v), h, k in (((50, 37.6), (45.6, 34), 20.8, 0), ((57, 36.6), (50.4, 38.4), 20.4, 1), ((64.4, 30.6), (58, 36), 19.4, 2)):
        m.quad((52+k*3, 31.5-k, 4), (51+k*3, 32-k, 4), (u, v, h), (x, y, h-1.2), BRIGHT[k])
        m.quad((x, y, h-1.2), (u, v, h), (52+k*2, 31-k, h-1), (55+k*2, 30.5-k, h-2), BRIGHT[k+1])
    # Low wall on First Street. The real one has lettering, left out here.
    sail(m, [(59, -5.4, 8.8), (64, -6.8, 9.2), (68, -8.2, 8.8), (71.5, -11.6, 8.3), (75, -15.8, 8.2), (78, -17.8, 8.5), (80, -18.2, 8.4)],
         [(60, -5, 3), (64, -6.2, 3), (67.6, -7.4, 2.6), (70.8, -10.8, 2.2), (74.4, -15, 2), (77.5, -17, 1.6), (79.4, -17.4, 1.6)],
         .2, .4, seed=7, skin=BRIGHT)


# ---- stone base, garden and offices -------------------------------------------

def grounds(m):
    # Garden terrace, ten metres above Grand Avenue.
    terrace = [(-50.3, -3.6), (-41.4, -3.6), (-41.4, -5), (-37.6, -9), (-31, -29.3), (8, -30.6), (12, -30), (28, -20), (40, 0),
               (44, 14), (44, 30), (47.5, 43), (47.5, 58.4), (-51.4, 54.2)]
    m.prism(terrace, 0, GARDEN_Z, STONE, PAVING)
    if m.detail:
        # Garage doors and vents along Hope Street.
        w = m.wall((44, 58.26), (-51.4, 54.2))
        for s, width in ((12, 6.5), (21, 6.5), (44, 3), (58, 3), (72, 6.5), (84, 3)):
            w.panel(s, .1, width, 4.4, DARK, .06)
    for ring in ([(-49.5, 0), (-40, 0), (-39, 9), (-48, 13), (-47, 38), (-50, 39)],
                 [(-48, 40), (-38, 41), (-20, 41), (-13, 48), (2, 45.5), (4, 53), (-48, 52)],
                 [(12, 46), (38, 45), (46, 47), (46, 57), (14, 56)], [(-37.5, 12), (-31, 9), (-26, 18), (-32, 18.4), (-38, 19)]):
        m.cap(ring, GARDEN_Z+.12, GARDEN)
    # Stairs from Hope and First up to the garden, beside the pavilion.
    steps = 11 if m.detail else 4
    for i in range(steps):
        z = GARDEN_Z*(1-(i+1)/(steps+1))+.4
        x = 47.5+i*20/steps
        m.box(x+10/steps, 47, 0, 20/steps, 7.4, z, STEP, bottom=False)
    m.prism([(51, 51), (69, 51), (69, 58.4), (51, 58.4)], 0, 12.2, STONE, "4d5357")
    # First Street planter with its stone wall.
    m.prism([(47.5, 43), (44, 30), (44, 14), (52, 4), (70, -7), (78, -17), (79.4, -17), (79.4, 43.2)], 0, 3.4, STONE, PAVING)
    m.cap([(66.5, 20.5), (78.6, 20.5), (78.6, 42.4), (64, 42.4)], 3.52, GARDEN)
    m.cap([(76.4, -14), (78.6, -15), (78.6, 19.5), (76.4, 19.5)], 3.52, GARDEN)
    # Landing and the fan of steps to the corner.
    inner = [(38, -26.5), (56, -25), (61, -21.4), (64.6, -16.4), (69.4, -9.6)]
    outer = [(38, -27.5), (60, -28.4), (67, -25.4), (72.4, -19.4), (75.4, -14.4)]
    count = 8 if m.detail else 3
    for i in range(count):
        t = i/count
        ring = [tuple(a+(b-a)*t for a, b in zip(p, q)) for p, q in zip(inner, outer)]
        z = 4*(1-i/count)
        if i == 0:
            m.prism(ring+[(66, -4), (52, 5), (40, 4)], 0, z, STEP, PAVING)
        else:
            m.prism(ring+[(68, -8), (52, 0), (38, -20)], 0, z, STEP)
    if m.detail:
        for k in (1, 2, 3):
            a, b = inner[k], outer[k]
            m.beam((*a, 5), (*b, 1.4), .07, TRACK, 3)
            for t in (0, .5, 1):
                x, y = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
                m.beam((x, y, 4-3.6*t), (x, y, 5-3.6*t), .06, TRACK, 3)
    # The children's amphitheatre in the garden.
    seats = [(-35+9.6*cos(a), 30+9.6*sin(a)) for a in [pi*(.5+i*.93/6) for i in range(7)]]
    inside = [(-35+7.2*cos(a), 30+7.2*sin(a)) for a in [pi*(.5+i*.93/6) for i in range(7)]]
    m.prism(seats+inside[::-1], GARDEN_Z, 13.4, STONE, STONE_TOP)
    sail(m, [(-32, 33.6, 20.6), (-36, 29, 21), (-34, 20.4, 19.6), (-30.4, 19.6, 20.4)],
         [(-29, 31, 10), (-31, 28.4, 10), (-30, 25, 10), (-28, 24, 10)], .4, seed=3, skin=BRIGHT)
    sail(m, [(-30.4, 19.6, 20.4), (-26, 26, 21.2), (-24.4, 33.6, 19.8), (-32, 33.6, 20.6)],
         [(-28, 24, 10), (-26.8, 27, 10), (-26.6, 30.4, 10), (-29, 31, 10)], seed=4, skin=BRIGHT)
    m.cap([(-32, 33.4), (-35.7, 29), (-33.8, 20.8), (-30.5, 20), (-26.3, 26), (-24.8, 33.2)], 19.7, BRIGHT[1])


def offices(m):
    # Long stone wing on Second Street, with its blank banner panel on Grand.
    ring = [(-61.5, -23.3), (-50.3, -23), (-52.2, 53.8), (-63.3, 53.4)]
    m.prism(ring, 0, 18.4, STONE, STONE_TOP)
    inset = [(-60.6, -22.4), (-51.2, -22.1), (-53.1, 53), (-62.4, 52.6)]
    m.cap(inset, 18.46, "b9bab7")
    for v, d, h in ((6, 5, 1.6), (22, 7, 1.5), (34, 3.4, 1.8), (41, 3.4, 1.8), (48, 3.4, 1.8)):
        m.box(-56.8-v*.0245, v, 18.4, 5.6, d, h, metal("c3c6c5"), .0245, bottom=False)
    front, _, _, side = m.walls(ring)
    front.panel(5.6, 5.2, 7.4, 10.4, metal("3a4046"), .1)
    front.panel(5.6, 0, 5.2, 3.6, DARK, .08)
    front.panel(4.2, .15, 1.3, 3, ROOM, .12)
    # Three office floors toward Second Street. Few rooms stay occupied.
    lit = {(3, 0), (11, 1), (12, 1), (16, 2), (7, 2), (19, 0)}
    for f, z in enumerate((5.4, 9.4, 13.4)):
        for i in range(22):
            s = 4+i*3.25
            if (i, f) in lit:
                side.panel(s, z, 1.9, 1.9, ROOM, .1)
            elif m.detail:
                side.panel(s, z, 1.9, 1.9, DARK, .07)
        if not m.detail:
            side.panel(side.length/2, z+.35, side.length-8, 1.2, DARK, .06)
    side.panel(56, 0, 14, 3.8, DARK, .08)
    side.panel(53, .2, 2.4, 3.2, ROOM, .12)
    # Stairs from Grand between the wing and a stone wall.
    n = 20 if m.detail else 5
    for i in range(n):
        y = -32.6+i*29/n
        m.box(-47.9, y+14.5/n, 0, 5, 29/n, GARDEN_Z*(i+1)/n, STEP, bottom=False)
    m.box(-43.3, -13.8, 0, 4.1, 18, 12.4, STONE, 0, STONE_TOP)
    if m.detail:
        for x in (-49.6, -47.9, -46.2):
            m.beam((x, -32.2, 1.2), (x, -4, 11), .06, TRACK, 3)


def planting(m):
    trees = [(-41, 18, 14), (-45, 8, 9), (-33, 45, 15), (-25, 45, 14), (-38, 41, 13), (-41, 43, 9), (-9, 48, 11), (-3, 50, 9), (-15, 48, 9),
             (16, 50, 8), (22, 52, 14), (28, 48, 15), (33, 52, 12), (40, 53, 10), (-36, 1, 7), (-34, 14, 7)]
    for x, y, h in trees if m.detail else trees[::2]:
        m.tree(x, y, GARDEN_Z, h)
    for x, y, h in [(69, 38, 17), (76, 36, 16), (72, 29, 16), (77, 25, 15), (71, 23, 14)][::1 if m.detail else 2]:
        m.tree(x, y, 3.4, h)


def build(m):
    grounds(m)
    offices(m)
    hall(m)
    avenue(m)
    founders(m)
    planting(m)
