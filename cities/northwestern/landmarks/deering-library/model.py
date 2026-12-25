"""Deering Library, Evanston. Collegiate Gothic reading hall and stack wing.

Heights are metres above the sunken court beside the hall (181.7 m, NAVD88).
Local +X points east across the hall, +Y north along its ridge.
"""
from math import cos, pi, sin, tau
import mapbox_earcut as earcut
import numpy as np
from art import ashlar, circle, glass, lit, metal, pavers, rectangle, shingle, warm, window
from details import shrub

PLACE = dict(name="Deering Library", at=[-87.6754426, 42.0532181], angle=-.9,
             group="attraction", view=[4, 0, 8, 18.75, 57, 52], detail=70,
             anchor=[0, 0, 23], replace=[], offset=-.4)

STONE = ashlar("cfc3a6")
SHADE = ashlar("bfb396")
TRIM = "e5dbc3"
JAMB = "d6cbb0"
SLATE = shingle("938d84")
DARK = glass("3d4a55")
LIT = warm("6f6552")
BAR = "39403f"
MEMBRANE = "dedbd1"
OAK = "8a4d2e"

HALF_W, HALF_L = 7.2, 31.6      # hall walls
PITCH = 4.85                    # west buttress spacing
EAVE, RIDGE = 19.15, 21.95
TX, TY = 4.9, 30.6              # turret centres
WING_E, WING_N = 38.1, 21.3


def gothic(s, width, sill, spring, apex, n):
    """Counterclockwise pointed opening in wall coordinates."""
    h, w = apex-spring, width/2
    if h > w:
        r = (h*h+w*w)/width
        reach = np.arctan2(h, r-w)
        right = [(w-r+r*cos(reach*i/n), spring+r*sin(reach*i/n)) for i in range(n+1)]
    else:   # low Tudor head
        right = [(w*cos(pi*i/n/2), spring+h*sin(pi*i/n/2)) for i in range(n+1)]
    left = [(-x, z) for x, z in right[-2::-1]]
    return [(s+x, z) for x, z in [(-w, sill), (w, sill)]+right+left]


def face(w, ring, paint, out=0., holes=()):
    points = list(ring)+[p for h in holes for p in h]
    ends = np.cumsum([len(ring)]+[len(h) for h in holes], dtype=np.uint32)
    p = [w.pt(s, z, out) for s, z in points]
    for i, j, k in earcut.triangulate_float64(np.array(points, dtype=float), ends).reshape(-1, 3):
        w.model.tri(p[i], p[j], p[k], paint)


def profile(w, s, width, shape, paint):
    """Extrude a pier section of (projection, height) pairs along the wall."""
    a, b = ([w.pt(s+side*width/2, z, out) for out, z in shape] for side in (-1, 1))
    for i in range(1, len(shape)):
        w.model.quad(a[i-1], b[i-1], b[i], a[i], paint if shape[i][0] == shape[i-1][0] else TRIM)
    for i in range(1, len(shape)-1):
        w.model.tri(a[0], a[i], a[i+1], paint)
        w.model.tri(b[0], b[i+1], b[i], paint)


def pierced(w, z, top, openings, paint, base=None):
    """One masonry face. Each opening is (outer, inner, depth, glazing, lights, rails)."""
    m, l = w.model, w.length
    rect = [(0, z), (l, z), (l, top), (0, top)]
    if not m.detail:
        face(w, rect, paint)
        for outer, inner, depth, fill, *_ in openings:
            face(w, inner, fill, .06)
        return
    face(w, rect, paint, 0, [outer for outer, *_ in openings])
    for outer, inner, depth, fill, lights, rails in openings:
        for (p, q), (u, v) in zip(zip(outer, outer[1:]+outer[:1]), zip(inner, inner[1:]+inner[:1])):
            m.quad(w.pt(*p), w.pt(*q), w.pt(*v, -depth), w.pt(*u, -depth), JAMB)
        face(w, inner, fill, -depth)
        x0, x1 = inner[0][0], inner[1][0]
        spring, apex = inner[2][1], max(z for _, z in inner)
        sill = inner[0][1]
        for i in range(1, lights):
            f = i/lights
            rise = spring+(apex-spring)*(1-abs(2*f-1)**1.8)*.96
            w.panel(x0+(x1-x0)*f, sill, .11, rise-sill, BAR, -depth+.05)
        for i in range(1, rails+1):
            w.panel((x0+x1)/2, sill+(spring-sill)*i/rails-.05, x1-x0, .1, BAR, -depth+.06)


def tall(s, on, n):
    return (gothic(s, 3.24, 8.5, 14.6, 17.15, n), gothic(s, 2.5, 9.7, 14.6, 16.55, n),
            .72, LIT if on else DARK, 3, 3)


def low(s, on, n, width=2.5, z=5.1, top=7.6):
    return (gothic(s, width+.5, z-.25, top-.75, top, n), gothic(s, width, z, top-.8, top-.25, n),
            .5, LIT if on else DARK, 3, 1)


def turret(m, x, y):
    """Octagonal stair turret with an open-panelled crown."""
    p = pi/8
    m.column(x, y, -.5, 1.5, 20.9, STONE, 8, phase=p, cap=False)
    m.column(x, y, 20.4, 1.62, .3, TRIM, 8, phase=p)
    m.column(x, y, 20.7, 1.36, 4.1, SHADE, 8, phase=p, cap=False)
    m.column(x, y, 24.65, 1.5, .35, TRIM, 8, phase=p, cap="aaa28d")
    m.column(x, y, 25.0, 1.0, .5, metal("6f7a74"), 8, .12, phase=p)
    m.column(x, y, 25.5, .09, .85, metal("6f7a74"), 4, .03)
    for i in range(8):
        a = p+tau*i/8
        px, py = x+1.4*cos(a), y+1.4*sin(a)
        # Corner ribs rise into little pinnacles above the parapet.
        m.box(px, py, 20.7, .24, .24, 4.6, TRIM, a, bottom=False)
        if m.detail:
            m.column(px, py, 25.3, .16, .27, TRIM, 4, 0, phase=a)
            m.box(x+1.6*cos(a), y+1.6*sin(a), 19.7, .3, .3, 2.0, TRIM, a, top=False)
            m.column(x+1.6*cos(a), y+1.6*sin(a), 21.7, .21, .65, TRIM, 4, 0, phase=a+pi/4)
    ring = circle(x, y, 1.36, 8, p)
    for w in m.walls(ring):
        for k in ((-.24, .24) if m.detail else (0,)):
            wide = .27 if m.detail else .6
            w.panel(w.length/2+k, 21.3, wide, 1.35, "6d6656", .03)
            w.panel(w.length/2+k, 22.95, wide, 1.4, "6d6656", .03)


def hall(m):
    n = 4 if m.detail else 2
    # West front, eleven identical bays centred on the middle door.
    west = m.wall((-HALF_W, HALF_L), (-HALF_W, -HALF_L))
    at = lambda k: HALF_L+k*PITCH
    openings = []
    for k in range(-5, 6):
        openings.append(tall(at(k), k in (-4, -1, 0, 3), n))
        if abs(k) > 1:
            openings.append(low(at(k), k in (-3, 4), n))
        if abs(k) > 2:
            openings.append(low(at(k), k == 5, n, 2.1, .9, 3.2))
    pierced(west, -.5, EAVE, openings, STONE)
    pier = [(0, -.5), (.95, -.5), (.95, 8.1), (.75, 8.6), (.75, 15.4), (0, 16.7)]
    for k in range(-6, 6):
        s = at(k+.5)
        profile(west, s, 1.32, pier, STONE)
        if m.detail:
            west.box(s, 17.55, .5, .3, 1.75, TRIM)
            west.box(s, 17.2, .3, .24, .36, TRIM)

    # The east side clears the stack roof. Its end windows are estimated.
    east = m.wall((HALF_W, -HALF_L), (HALF_W, HALF_L))
    pierced(east, -.5, EAVE, [tall(at(k), k == -5, n) for k in (-5, 5)], STONE)
    for k in (-6, 5):
        profile(east, at(k+.5), 1.32, pier, STONE)
    if m.detail:
        for k in range(-5, 5):
            east.box(at(k+.5), 14, .8, .5, 4.2, STONE, top=TRIM)

    for side, w in ((-1, west), (1, east)):
        m.box(side*(HALF_W-.2), 0, EAVE, .56, 2*HALF_L, .16, TRIM)
        m.quad(*[(side*(HALF_W-.45), y, z) for y, z in
                 ((-side*HALF_L, 18.4), (-side*HALF_L, EAVE), (side*HALF_L, EAVE), (side*HALF_L, 18.4))], SHADE)
        for end in (-1, 1):   # corner blocks stand a little prouder
            w.box(HALF_L+end*(HALF_L-1.75), EAVE, 3.5, .7, .4, TRIM, -.3)
            if m.detail:
                for j in range(6):
                    w.panel(HALF_L+end*(HALF_L-1.75)+(j-2.5)*.52, 18.2, .3, .6, "9d927a", .03)

    # Slate roof with hipped ends stopping behind the turrets.
    slope = lambda x: RIDGE-.5*abs(x)
    e, flat, r, v = HALF_W-.45, 4.9, 22.9, 27.8
    for q in (-1, 1):
        out = [(q*e, -q*HALF_L), (q*e, q*HALF_L), (q*flat, q*HALF_L), (q*flat, q*v),
               (0, q*r), (0, -q*r), (q*flat, -q*v), (q*flat, -q*HALF_L)]
        pts = np.array(out)*q
        for i, j, k in earcut.triangulate_float64(pts, np.array([8], dtype=np.uint32)).reshape(-1, 3):
            m.tri(*[(*out[t], slope(out[t][0])) for t in (i, j, k)], SLATE)
        m.tri((q*flat, q*v, slope(flat)), (-q*flat, q*v, slope(flat)), (0, q*r, RIDGE), SLATE)
        m.box(0, q*(v+HALF_L+.5)/2, 19.3, 2*flat, HALF_L+.5-v, .2, "aaa496", bottom=False)
    m.box(0, 0, RIDGE-.06, .3, 2*r, .14, "77736c", bottom=False)

    for q in (-1, 1):
        # Side shoulders, then the projecting centre with its great window.
        w = m.wall((q*HALF_W, q*HALF_L), (-q*HALF_W, q*HALF_L))
        face(w, [(0, -.5), (w.length, -.5), (w.length, EAVE), (0, EAVE)], STONE)
        for s in (.9, w.length-.9):
            profile(w, s, 1.5, [(0, -.5), (.9, -.5), (.9, 8.3), (0, 9.4)], STONE)
        end = HALF_L+.9
        c = m.wall((q*4.6, q*end), (-q*4.6, q*end))
        big = (gothic(4.6, 5.3, 5.4, 12.2, 17.7, n+2), gothic(4.6, 4.1, 6.7, 12.2, 16.8, n+2),
               .78, LIT if q > 0 else DARK, 4, 3)
        pierced(c, -.5, 20.2, [big, low(4.6, False, n, 2.6, .8, 3.4)], STONE)
        lo, hi = sorted((q*HALF_L, q*end))
        for a, b in (((4.6, lo), (4.6, hi)), ((-4.6, hi), (-4.6, lo))):
            face(m.wall(a, b), [(0, -.5), (.9, -.5), (.9, 20.2), (0, 20.2)], STONE)
        m.box(0, q*(end-.3), 19.4, 9.2, .6, .8, STONE, top=TRIM)
        c.box(4.6, 18.75, 5.7, .3, .2, TRIM)
        for s in (.86, 8.34):
            profile(c, s, 1.75, [(0, -.5), (2.5, -.5), (2.5, 9), (1.25, 9.7), (1.05, 16.2),
                                 (.72, 17.4), (.72, 19), (0, 20.15)], STONE)
        if m.detail:
            for j in range(11):   # openwork parapet between the turrets
                c.panel(4.6+(j-5)*.5, 19.15, .3, .7, "8d836d", .03)
            # Gothic tracery reduced to two branching bars.
            for t in (-1, 1):
                a = c.pt(4.6+t*1.02, 12.2, -.68)
                m.beam(a, c.pt(4.6, 14.9, -.68), .07, BAR, 4)
                m.beam(a, c.pt(4.6+t*1.45, 14.6, -.68), .07, BAR, 4)
    for x in (-TX, TX):
        for y in (-TY, TY):
            turret(m, x, y)


def porch(m):
    """Three-arched loggia, blank inscription band and the paved forecourt."""
    n = 5 if m.detail else 2
    x, half, floor, top = -HALF_W-1.6, 8.05, 3.55, 8.45
    w = m.wall((x, half), (x, -half))
    face_holes = []
    for k in (-1, 0, 1):
        s = half+k*PITCH
        face_holes.append((gothic(s, 3.75, floor, 5.6, 7.35, n), gothic(s, 3.1, floor, 5.5, 6.95, n),
                           1.45, "4b3a2e", 1, 0))
    pierced(w, 0, top, face_holes, STONE)
    for y in (-half, half):
        a, b = ((x, y), (-HALF_W, y)) if y < 0 else ((-HALF_W, y), (x, y))
        face(m.wall(a, b), [(0, 0), (1.6, 0), (1.6, top), (0, top)], STONE)
    m.quad((x, half, top), (x, -half, top), (-HALF_W, -half, top+.35), (-HALF_W, half, top+.35), TRIM)
    w.box(half, top-.15, 2*half, .3, .3, TRIM)
    for k in range(-2, 2):   # niche piers with pinnacles
        s = half+(k+.5)*PITCH
        s = max(.5, min(2*half-.5, s))
        w.box(s, 0, 1.0, .8, 5.3, STONE, top=TRIM)
        w.box(s, 5.3, .62, .5, 3.5, TRIM)
        m.column(*w.xy(s), 8.8, .36, .95, TRIM, 4, 0, phase=pi/4)
    for k in (-1, 0, 1):
        s = half+k*PITCH
        if m.detail:
            for t in (-.68, .68):
                w.panel(s+t, floor, 1.26, 2.35, OAK, -1.38)
                w.panel(s+t, 4.65, .9, .95, LIT, -1.35)
            w.panel(s, 7.72, 2.9, .42, "c9bea2", .03)
        else:
            w.panel(s, floor, 2.5, 2.35, OAK, .1)
        for t in (-1.72, 1.72):
            q = w.pt(s+t, 5.55, .22)
            m.box(*q, .24, .24, .55, lit("ffd28a"), top=BAR)
        m.light(*w.pt(s, 5.8, .7), 5, "ffb968")

    # Forecourt, granite steps and flanking planted walls.
    m.box(-13.4, 0, -1.5, 9.6, 2*7.9, floor+1.5, pavers("c4bcab"), bottom=False)
    count = 8 if m.detail else 4
    for j in range(count):
        run, drop = 2.9/count, 1.4/count
        m.box(-18.2-(j+.5)*run, 0, -1.5, run, 15.8, floor+1.5-(j+1)*drop, "bdb8ad", bottom=False)
    for q in (-1, 1):
        m.box(-10.85, q*10.2, -1.5, 5.3, 4.7, 5.9, SHADE, top="6e8450", bottom=False)
        for bx, by, bw, bd in ((-13.35, 10.2, .4, 4.9), (-10.85, 7.95, 5.0, .4), (-10.85, 12.45, 5.0, .4)):
            m.box(bx, q*by, 0, bw, bd, 5.35, SHADE, top=TRIM, bottom=False)
        # Retaining wall round the sunken court.
        m.box(-14.3, q*24.15, -1.5, .55, 23.0, 5.5, SHADE, top=TRIM, bottom=False)
        m.box(-4.8, q*35.65, -1.5, 19.5, .6, 5.9, SHADE, top=TRIM, bottom=False)
        if m.detail:
            for bx, by, br in ((-12, 9.1, .7), (-12.1, 10.8, .8), (-10.6, 11.3, .65), (-9.9, 9.2, .6)):
                shrub(m, bx, q*by, 4.4, br, "5f8148", 7)


def wing(m):
    """Stack wing. The east front steps back between its two corner blocks."""
    n = 3 if m.detail else 2
    step, far, z, roof, top = 11., WING_E+1.1, -1.8, 14.05, 15.
    plan = [(HALF_W, -WING_N), (far, -WING_N), (far, -step), (WING_E, -step),
            (WING_E, step), (far, step), (far, WING_N), (HALF_W, WING_N)]
    sides = m.walls(plan)
    lit_bays = {0: (1, 4), 6: (0, 3)}
    for i, w in enumerate(sides[:7]):
        holes = []
        if i in lit_bays:
            for j in range(5):
                s = w.length*(j+.5)/5
                holes.append((gothic(s, 3.1, 7.6, 11.4, 13.3, n), gothic(s, 2.5, 8.1, 11.4, 12.9, n),
                              .55, LIT if j in lit_bays[i] else DARK, 3, 2))
                for lo in (3.6, .3):
                    if lo > 1 or m.detail:
                        flat = [(s-1.1, lo), (s+1.1, lo), (s+1.1, lo+2.4), (s-1.1, lo+2.4)]
                        holes.append((flat, flat, .35, LIT if lo > 1 and j == lit_bays[i][1]-2 else DARK, 3, 1))
        elif i in (1, 3, 5):   # plain estimated stack slits
            count = 6 if i == 3 else 2
            for j in range(count):
                s = w.length*(j+.5)/count
                flat = [(s-.45, 3.4), (s+.45, 3.4), (s+.45, 12.4), (s-.45, 12.4)]
                holes.append((flat, flat, .35, DARK, 1, 4))
        pierced(w, z, top, holes, STONE)
        if i in (0, 1, 3, 5, 6):
            w.box(w.length/2, top-.15, w.length, .5, .17, TRIM, -.18)
            if m.detail:
                w.box(w.length/2, 7.05, w.length, .24, .2, TRIM)
    inner = [(HALF_W, -WING_N+.6), (far-.6, -WING_N+.6), (far-.6, -step+.6-1.2), (WING_E-.6, -step-.6),
             (WING_E-.6, step+.6), (far-.6, step+.6), (far-.6, WING_N-.6), (HALF_W, WING_N-.6)]
    m.cap(inner, roof, MEMBRANE)
    for (a, b), (c, d) in list(zip(zip(plan, plan[1:]), zip(inner, inner[1:]))):
        m.quad((*b, top), (*d, top), (*c, top), (*a, top), TRIM)
        m.quad((*d, roof), (*c, roof), (*c, top), (*d, top), "cfcabd")

    # Three roof volumes in order from the hall: low gable, skylight, penthouse.
    m.box(11.6, 0, roof, 8.8, 22.8, 2.15, "c9c0ac", top="998a7e", bottom=False)
    a, b, peak, y = 7.6, 15.6, 17.0, 9.2
    m.quad((a, -y, 16.22), (10.7, -y, peak), (10.7, y, peak), (a, y, 16.22), "7f6f66")
    m.quad((10.7, -y, peak), (b, -y, 16.22), (b, y, 16.22), (10.7, y, peak), "a09186")
    m.tri((a, -y, 16.22), (b, -y, 16.22), (10.7, -y, peak), "998a7e")
    m.tri((b, y, 16.22), (a, y, 16.22), (10.7, y, peak), "998a7e")
    m.box(19.1, 0, roof, 5.6, 18.6, .8, "b9b4a8", bottom=False)
    pane = glass("48667d")
    m.quad((16.5, -9, 14.87), (19.1, -9, 15.95), (19.1, 9, 15.95), (16.5, 9, 14.87), pane)
    m.quad((19.1, -9, 15.95), (21.7, -9, 14.87), (21.7, 9, 14.87), (19.1, 9, 15.95), pane)
    m.tri((16.5, -9, 14.87), (21.7, -9, 14.87), (19.1, -9, 15.95), pane)
    m.tri((21.7, 9, 14.87), (16.5, 9, 14.87), (19.1, 9, 15.95), pane)
    m.box(19.1, 0, 15.9, .22, 18, .1, "d5d8d4", bottom=False)
    if m.detail:
        for j in range(13):
            y = -9+j*1.5
            for u in (16.5, 21.7):
                m.wire((u, y, 14.9), (19.1, y, 15.99), .04, "d5d8d4")
    m.box(26.05, 0, roof, 7.6, 23.1, 4.2, "cbc2ae", top=MEMBRANE, bottom=False)
    for w in m.walls(rectangle(26.05, 0, 7.6, 23.1)):
        w.box(w.length/2, 18.15, w.length+.1, .3, .16, TRIM)
    for q in (-1, 1):
        m.box(23.2, q*15.2, roof, 2.3, 2.6, 1.7, "b5b3aa", bottom=False)


def build(m):
    hall(m)
    porch(m)
    wing(m)
