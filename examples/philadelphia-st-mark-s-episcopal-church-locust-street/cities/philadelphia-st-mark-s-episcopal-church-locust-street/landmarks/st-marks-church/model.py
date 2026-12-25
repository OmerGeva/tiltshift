"""St. Mark's Church, 1625 Locust Street. John Notman's brownstone church of 1848.

The frame is turned 9 degrees so that +X runs east along Locust Street and the
street is on the negative Y side. The origin is under the south aisle wall.
Wall lines, roof planes and tower stages follow 2015 federal lidar.
"""
from math import cos, pi, sin, tau

from art import ashlar, glass, metal, rectangle, shingle, standing_seam, warm

PLACE = dict(
    name="St. Mark's Episcopal Church",
    at=[-75.16852, 39.94885],
    angle=-9,
    group="attraction",
    view=[8, 3, 16, 18.6, 60, -24],
    detail=70,
    replace=[[[-6.5, .3], [-2.3, .3], [-2.3, -6.4], [5.4, -6.4], [5.4, .3], [25.6, .3], [25.6, -6.1],
              [33, -6.1], [33, 5.2], [38.2, 5.2], [38.2, 14.6], [34.8, 14.6], [34.8, 16.6],
              [41, 16.6], [41, 22.35], [-25.9, 22.35], [-25.9, .25], [-19.6, .25],
              [-19.6, 9.4], [-14.8, 9.4], [-14.8, 14.2], [-9, 14.2], [-9, 19.2], [-6.5, 19.2]]],
    lot=dict(ground=[-25.95, -8.55, 42.8, 22.4]),
)

STONE = ashlar("a08071")
DRESS = ashlar("b39585")            # smoother moldings and copings
SHADE = ashlar("7b6054")
CHAPEL = ashlar("a47768")           # redder stone of 1900
CHAPEL_TRIM = ashlar("b88d7d")
SLATE = shingle("7b8477")
AISLE = shingle("8b9490")
LEAD = standing_seam("6c7073")
FLAT = "4a4c4e"
IRON = metal("292b2d")
GRANITE = "aaa59d"
RED = "a3262b"
PANE = glass("3c434d")
LAMP = warm("4a4650")
LOUVER = "3a332f"
VOID = "2a2624"

W, E = -6.3, 25.6                   # nave gables
S0, S1, N0, N1 = .4, 5.1, 14.8, 19.5  # aisle and clerestory walls
MID = 9.9                           # shared ridge of nave and chancel
BAYS = [-6.1 + 4.5 * (i + .5) for i in range(7)]
TX, TY = 1.55, -2.6                 # tower axis


def facing(m, points, tint, way):
    """A flat polygon, wound to face the direction `way`."""
    a, b, c = points[:3]
    p = [q - r for q, r in zip(b, a)]
    q = [r - s for r, s in zip(c, a)]
    n = (p[1]*q[2]-p[2]*q[1], p[2]*q[0]-p[0]*q[2], p[0]*q[1]-p[1]*q[0])
    if sum(i * j for i, j in zip(n, way)) < 0:
        points = points[::-1]
    for i in range(1, len(points) - 1):
        m.tri(points[0], points[i], points[i + 1], tint)


def up(m, *points, tint):
    facing(m, list(points), tint, (0, 0, 1))


def pointed(width, h, n):
    """Outline of a two-centered arch about its sill center, counterclockwise."""
    r, spring = width, h - .866 * width
    arc = [(-width/2 + r*cos(pi/3*i/n), spring + r*sin(pi/3*i/n)) for i in range(n + 1)]
    return [(-width/2, 0), (width/2, 0)] + arc + [(-x, z) for x, z in arc[-2::-1]]


def lancet(m, w, s, z, width, h, tint, out, n=None):
    ring = pointed(width, h, n or (6 if m.detail else 2))
    p = [w.pt(s + x, z + y, out) for x, y in ring]
    for i in range(1, len(p) - 1):
        m.tri(p[0], p[i], p[i + 1], tint)


def bar(m, w, a, b, t, out, tint):
    """A thin flat strip on a wall between two (s, z) points."""
    x, y = b[0] - a[0], b[1] - a[1]
    d = (x*x + y*y) ** .5
    u, v = -y/d*t/2, x/d*t/2
    m.quad(w.pt(a[0]-u, a[1]-v, out), w.pt(b[0]-u, b[1]-v, out),
           w.pt(b[0]+u, b[1]+v, out), w.pt(a[0]+u, a[1]+v, out), tint)


def window(m, w, s, z, width, h, lights=2, lit=False, trim=DRESS, louver=False):
    """Pointed window with a dressed surround, mullions and simple tracery."""
    lancet(m, w, s, z - .12, width + .44, h + .42, trim, .05)
    lancet(m, w, s, z, width, h, LOUVER if louver else LAMP if lit else PANE, .09)
    if not m.detail:
        return
    spring = z + h - .866 * width
    step = width / lights
    for i in range(1, lights):
        bar(m, w, (s - width/2 + i*step, z), (s - width/2 + i*step, spring), .085, .13, trim)
    for i in range(lights):
        a = s - width/2 + i*step
        tip = (a + step/2, spring + step*.8)
        bar(m, w, (a, spring), tip, .075, .13, trim)
        bar(m, w, tip, (a + step, spring), .075, .13, trim)
    r = width * .15
    c = z + h - width * .37
    for i in range(6):
        bar(m, w, (s + r*cos(tau*i/6), c + r*sin(tau*i/6)),
            (s + r*cos(tau*(i+1)/6), c + r*sin(tau*(i+1)/6)), .06, .13, trim)
    if louver:
        for i in range(1, int((spring - z)/.36) + 1):
            w.panel(s, z + i*.36 - .1, width - .06, .08, "6a5b52", .11)
    w.box(s, z - .3, width + .62, .3, .16, trim)


def buttress(m, w, s, width, stages, tint=STONE, cap=DRESS):
    """Stepped buttress. Stages are (top, projection), with sloped weatherings."""
    z = 0
    for i, (top, out) in enumerate(stages):
        after = stages[i + 1][1] if i + 1 < len(stages) else 0
        slope = min(1.0, (out - after) * 1.5)
        l, r = s - width/2, s + width/2
        m.quad(w.pt(l, z, out), w.pt(r, z, out), w.pt(r, top - slope, out), w.pt(l, top - slope, out), tint)
        for e, flip in ((r, False), (l, True)):
            p = [w.pt(e, z, out), w.pt(e, z, 0), w.pt(e, top, 0), w.pt(e, top, after), w.pt(e, top - slope, out)]
            p = p[::-1] if flip else p
            for j in range(1, 4):
                m.tri(p[0], p[j], p[j + 1], tint)
        m.quad(w.pt(l, top - slope, out), w.pt(r, top - slope, out), w.pt(r, top, after), w.pt(l, top, after), cap)
        z = top


def gablet(m, w, s, z, width, out, h):
    """Small gabled head on a buttress."""
    l, r = s - width/2, s + width/2
    m.tri(w.pt(l, z, out), w.pt(r, z, out), w.pt(s, z + h, out), DRESS)
    m.quad(w.pt(r, z, out), w.pt(r, z, 0), w.pt(s, z + h, 0), w.pt(s, z + h, out), DRESS)
    m.quad(w.pt(l, z, 0), w.pt(l, z, out), w.pt(s, z + h, out), w.pt(s, z + h, 0), DRESS)


def cross(m, x, y, z, h, along="x"):
    m.box(x, y, z, .2, .2, h, DRESS)
    size = (h*.62, .18) if along == "x" else (.18, h*.62)
    m.box(x, y, z + h*.58, *size, .2, DRESS)


def coping(m, points, t=.17):
    for a, b in zip(points, points[1:]):
        m.beam(a, b, t, DRESS, 4)


def nave(m):
    eave, ridge = 12.3, 17.2
    for y, a, b in ((S1, W, E), (N0, E, W)):
        side = -1 if y == S1 else 1
        w = m.wall((a, y), (b, y))
        m.quad((a, y, 6.4), (b, y, 6.4), (b, y, eave), (a, y, eave), STONE)
        m.box((W + E)/2, y + side*.12, eave - .32, E - W, .34, .32, DRESS)
        for i, x in enumerate(BAYS):
            window(m, w, x - W if side < 0 else E - x, 9.25, 1.45, 2.45, lit=(i, side) in ((1, -1), (5, -1), (2, 1)))
        e = y + side*.3
        up(m, (W + .1, e, eave - .1), (E - .1, e, eave - .1), (E - .1, MID, ridge), (W + .1, MID, ridge), tint=SLATE)
        # Roofs of the aisles, with the lower cloister beyond the north one.
        o, low = (S0 - .15, 6.6) if side < 0 else (N1, 6.5)
        up(m, (W, o, low), (E, o, low), (E, y, 8.35), (W, y, 8.35), tint=AISLE if side < 0 else SLATE)
    # West and east gables stand a little above the roof.
    peak = 17.45
    rim = [(S1, 12.35), (MID, peak), (N0, 12.35)]
    for x, way in ((W, -1), (E, 1)):
        ring = [(x, S1, 0), (x, N0, 0), (x, N0, 12.35), (x, MID, peak), (x, S1, 12.35)]
        facing(m, ring, STONE, (way, 0, 0))
        coping(m, [(x - way*.1, y, z + .02) for y, z in rim])
        cross(m, x - way*.1, MID, peak, 1.15, "y")
    m.beam((W, MID, ridge), (E, MID, ridge), .1, LEAD, 4)
    w = m.wall((W, N0), (W, S1))
    c = N0 - MID
    window(m, w, c, 5.9, 3.0, 6.4, 4)
    lancet(m, w, c, .15, 2.5, 4.2, DRESS, .07)
    lancet(m, w, c, .15, 1.8, 3.6, VOID, .12)
    if m.detail:
        w.panel(c, .15, 1.5, 2.3, "5b2f28", .15)
    lancet(m, w, c, 13.9, .6, 1.1, VOID, .06, 2)
    for s in (.6, w.length - .6):
        buttress(m, w, s, .85, [(5.6, 1.0), (9.6, .6)])


def aisles(m):
    # South aisle: one traceried window to a bay, except behind the tower.
    w = m.wall((W, S0), (E, S0))
    m.quad((W, S0, 0), (E, S0, 0), (E, S0, 6.5), (W, S0, 6.5), STONE)
    m.box((W + E)/2, S0 - .1, 6.22, E - W, .3, .3, DRESS)
    for i, x in enumerate(BAYS):
        if x > 6 or x < -3:
            window(m, w, x - W, 2.0, 1.55, 3.25, lit=i == 4)
    for x in [W + .45] + [BAYS[i] + 2.25 for i in range(2, 6)]:
        buttress(m, w, x - W, .72, [(3.4, 1.35), (5.6, .8)])
    # West ends follow the lean-to roofs.
    for a, b, za, zb in ((S0, S1, 6.6, 8.4), (N0, N1, 8.4, 6.5)):
        facing(m, [(W, a, 0), (W, b, 0), (W, b, zb), (W, a, za)], STONE, (-1, 0, 0))
        coping(m, [(W, a, za + .05), (W, b, zb + .05)], .14)
        v = m.wall((W, b), (W, a))
        window(m, v, v.length/2, 2.0, 1.5, 3.2)
    facing(m, [(E, S0, 0), (E, S1, 0), (E, S1, 8.4), (E, S0, 6.6)], STONE, (1, 0, 0))
    # Gabled roof between the tower and the nave.
    for side in (-1, 1):
        up(m, (TX, .8, 8.5), (TX, 4.9, 8.45), (TX + side*3.4, .8, 6.85), tint=SLATE)
    # North aisle upper wall, then the cloister on St. James Street.
    west, east, north = -9.0, 34.8, 22.35
    m.quad((E, N1, 5.6), (W, N1, 5.6), (W, N1, 6.5), (E, N1, 6.5), STONE)
    up(m, (west, north + .1, 4.6), (east, north + .1, 4.6), (east, N1, 5.75), (west, N1, 5.75), tint=SLATE)
    # Low service roofs at the northeast corner.
    far = 41.0
    m.prism(rectangle((east + far)/2, 19.48, far - east, 5.74), 0, 5.05, STONE, FLAT)
    m.box((east + far)/2, north - .12, 5.05, far - east, .24, .2, DRESS)
    m.box((east + far)/2, 16.73, 5.05, far - east, .24, .2, DRESS)
    m.box(38.9, 19.7, 5.05, 1.3, 1.0, .32, glass("a9b8bd"))
    facing(m, [(west, 19, 0), (west, north, 0), (west, north, 4.6), (west, 19, 5.75)], STONE, (-1, 0, 0))
    m.quad((west, 19, 0), (W, 19, 0), (W, 19, 5.75), (west, 19, 5.75), STONE)
    up(m, (west, 19, 5.75), (W, 19, 5.75), (W, N1, 5.75), (west, N1, 5.75), tint=SLATE)
    w = m.wall((far, north), (west, north))
    m.quad((east, north, 0), (west, north, 0), (west, north, 4.6), (east, north, 4.6), STONE)
    door = far - 23.1
    for i in range(16):
        s = 1.7 + i*3.05
        if abs(s - door) < 1.9:
            continue
        for d in (-.48, .48):
            lancet(m, w, s + d, 1.7, .72, 1.9, LAMP if i in (3, 11) else PANE, .06, 3 if m.detail else 1)
        if m.detail:
            w.box(s, 1.5, 1.95, .24, .14, DRESS)
            buttress(m, w, s + 1.52, .5, [(3.3, .15)])
    # Gabled doorway, and the skylights seen from above.
    x = 23.1
    m.prism([(x - 1.5, 21.6), (x + 1.5, 21.6), (x + 1.5, north + .15), (x - 1.5, north + .15)], 0, 5.0, STONE, cap=False)
    facing(m, [(x - 1.5, north + .15, 5), (x + 1.5, north + .15, 5), (x, north + .15, 7.35)], STONE, (0, 1, 0))
    for side in (-1, 1):
        up(m, (x, north + .25, 7.4), (x, N1, 7.4), (x + side*1.6, N1, 4.95), (x + side*1.6, north + .25, 4.95), tint=SLATE)
    v = m.wall((x + 1.5, north + .15), (x - 1.5, north + .15))
    lancet(m, v, 1.5, .1, 1.9, 3.5, DRESS, .05)
    lancet(m, v, 1.5, .1, 1.4, 3.0, RED, .09)
    for x in (-3.4, 4.4, 8.0, 12.6, 17.6):
        a, b = 20.2, 21.6
        z = lambda y: 5.75 - (y - N1)*.39 + .09
        up(m, (x - .75, a, z(a)), (x + .75, a, z(a)), (x + .75, b, z(b)), (x - .75, b, z(b)), tint=glass("8f9fa5"))


def chancel(m):
    x0, x1, y0, y1, eave, ridge = E, 38.0, 5.3, 14.5, 9.3, 14.0
    for y, a, b, way in ((y0, x0, x1, -1), (y1, x1, x0, 1)):
        m.quad((a, y, 0), (b, y, 0), (b, y, eave), (a, y, eave), STONE)
        m.box((x0 + x1)/2, y + way*.1, eave - .5, x1 - x0, .28, .5, DRESS)
        up(m, (x0, y + way*.25, eave), (x1 - .1, y + way*.25, eave), (x1 - .1, MID, ridge), (x0, MID, ridge), tint=SLATE)
    facing(m, [(x1, y0, 0), (x1, y1, 0), (x1, y1, 9.4), (x1, MID, 14.2), (x1, y0, 9.4)], STONE, (1, 0, 0))
    coping(m, [(x1 - .1, y0, 9.42), (x1 - .1, MID, 14.22), (x1 - .1, y1, 9.42)])
    cross(m, x1 - .1, MID, 14.2, 1.0, "y")
    w = m.wall((x1, y0), (x1, y1))
    window(m, w, w.length/2, 3.6, 3.3, 6.4, 5, lit=True)
    for s in (.5, w.length - .5):
        buttress(m, w, s, .8, [(4.2, 1.1), (7.6, .7)])
    w = m.wall((x0, y0), (x1, y0))
    window(m, w, 9.75, 3.0, 1.6, 4.0)
    buttress(m, w, 11.9, .75, [(4.2, 1.1), (7.6, .7)])
    # Organ chamber, a short transept on the north side.
    a, b, c, n = 25.45, 34.6, 30.02, 19.4
    for x, way in ((a, -1), (b, 1)):
        facing(m, [(x, y1, 0), (x, n, 0), (x, n, 9.2), (x, y1, 9.2)], STONE, (way, 0, 0))
        up(m, (x + way*.2, n - .1, 9.1), (x + way*.2, y1 + .2, 9.1), (c, MID, 13.95), (c, n - .1, 13.95), tint=SLATE)
    facing(m, [(a, n, 0), (b, n, 0), (b, n, 9.3), (c, n, 14.15), (a, n, 9.3)], STONE, (0, 1, 0))
    coping(m, [(a, n - .1, 9.32), (c, n - .1, 14.17), (b, n - .1, 9.32)])
    cross(m, c, n - .1, 14.15, 1.45)
    w = m.wall((b, n), (a, n))
    window(m, w, w.length/2, 6.9, 2.3, 4.6, 3)
    m.beam((x0, MID, ridge), (x1, MID, ridge), .1, LEAD, 4)
    m.beam((c, MID, 13.97), (c, n, 13.97), .1, LEAD, 4)


def pinnacle(m, x, y, z, r, shaft, tip):
    n = 8 if m.detail else 4
    m.column(x, y, z, r, shaft - z, CHAPEL_TRIM, n, cap=False, phase=pi/n)
    m.column(x, y, shaft, r*1.3, tip - shaft, CHAPEL_TRIM, n, .035, phase=pi/n)
    if m.detail:
        for i in range(1, 4):
            t = i/4
            k = r*1.3*(1 - t) + .1
            m.box(x, y, shaft + (tip - shaft)*t, k*2, k*2, .1, CHAPEL_TRIM, pi/4)


def lady_chapel(m):
    x0, x1, y0, y1 = 25.75, 32.9, -5.95, 5.3
    c, top = (x0 + x1)/2, 8.75
    m.quad((x0, y0, 0), (x1, y0, 0), (x1, y0, top), (x0, y0, top), CHAPEL)
    m.quad((x1, y0, 0), (x1, y1, 0), (x1, y1, top), (x1, y0, top), CHAPEL)
    m.quad((x0, y1, 0), (x0, y0, 0), (x0, y0, top), (x0, y1, top), CHAPEL)
    for x in (x0, x1):
        up(m, (x, y0, 8.5), (x, y1, 8.5), (c, y1, 9.4), (c, y0, 9.4), tint=LEAD)
        w = m.wall((x, y0), (x, y1)) if x == x1 else m.wall((x, y1), (x, y0))
        # Parapet and battlements along the sides.
        w.box(w.length/2, 8.35, w.length, .34, .28, CHAPEL_TRIM, .05)
        w.box(w.length/2, 8.63, w.length, .3, .72, CHAPEL, -.1)
        n = 11
        for i in range(n):
            w.box((i + .5)*w.length/n, 9.35, .6, .34, .5, CHAPEL_TRIM, -.1)
        for i in range(3):
            y = y0 + 1.9 + i*3.55
            s = y - y0 if x == x1 else y1 - y
            if x == x1 or y < 0:
                window(m, w, s, 2.6, 1.95, 4.5, 3, trim=CHAPEL_TRIM, lit=(x == x1 and i == 1))
        for i in range(1, 4):
            y = y0 + .15 + i*3.55
            s = y - y0 if x == x1 else y1 - y
            if x == x1 or y < 0:
                buttress(m, w, s, .7, [(4.2, 1.0), (7.9, .7)], CHAPEL, CHAPEL_TRIM)
            pinnacle(m, x, y, 8.6, .22, 10.5, 11.9)
    # South gable, with a raking parapet between the tall corner pinnacles.
    w = m.wall((x0, y0), (x1, y0))
    half = w.length/2
    facing(m, [(x0, y0, top), (x1, y0, top), (x1, y0, 9.35), (c, y0, 10.85), (x0, y0, 9.35)], CHAPEL, (0, -1, 0))
    facing(m, [(x0, y0 + .3, 8.5), (x1, y0 + .3, 8.5), (x1, y0 + .3, 9.35), (c, y0 + .3, 10.85), (x0, y0 + .3, 9.35)],
           CHAPEL, (0, 1, 0))
    for side in (-1, 1):
        for i in range(5):
            t = (i + .5)/5
            z = 10.85 - 1.5*t
            m.box(c + side*half*t, y0 + .15, z - .25, .42, .36, .62, CHAPEL_TRIM)
        up(m, (c, y0 - .06, 10.87), (c, y0 + .36, 10.87), (c + side*half, y0 + .36, 9.37), (c + side*half, y0 - .06, 9.37),
           tint=CHAPEL_TRIM)
        bar(m, w, (half, 9.5), (half + side*half, 8.15), .24, .08, CHAPEL_TRIM) if side > 0 else \
            bar(m, w, (0, 8.15), (half, 9.5), .24, .08, CHAPEL_TRIM)
        x = c + side*(half - .1)
        m.column(x, y0 + .1, 0, .8, 7.3, CHAPEL, 8, cap=False, phase=pi/8)
        m.column(x, y0 + .1, 7.3, .8, 1.0, CHAPEL_TRIM, 8, .42, phase=pi/8)
        pinnacle(m, x, y0 + .1, 8.3, .4, 11.1, 13.1)
    window(m, w, half, 2.6, 3.0, 5.4, 4, trim=CHAPEL_TRIM)
    cross(m, c, y0 + .15, 10.85, 1.2)


def octagon(half):
    r = half / cos(pi/8)
    return [(TX + r*cos(pi/8 + i*pi/4), TY + r*sin(pi/8 + i*pi/4)) for i in range(8)]


BASE, APEX, HALF = 25.4, 48.8, 3.75


def lucarne(m, face, z, width, h):
    """Gabled spire light. Faces are numbered counterclockwise from east."""
    a = face*pi/4
    c, s = cos(a), sin(a)
    front = HALF*(APEX - z)/(APEX - BASE) + .12
    back = HALF*(APEX - z - h*1.05)/(APEX - BASE) - .1

    def at(u, d, up_):
        return (TX + d*c - u*s, TY + d*s + u*c, z + up_)
    e, g = h*.58, width/2
    m.quad(at(-g, front, 0), at(g, front, 0), at(g, front, e), at(-g, front, e), DRESS)
    m.tri(at(-g, front, e), at(g, front, e), at(0, front, h), DRESS)
    for k in (-1, 1):
        o = k*(g + .1)
        side = [at(k*g, front, 0), at(k*g, back, 0), at(k*g, back, e), at(k*g, front, e)]
        facing(m, side, STONE, (-k*s, k*c, 0))
        up(m, at(o, front + .1, e - .1), at(0, front + .1, h + .06), at(0, back, h + .06), at(o, back, e - .1), tint=DRESS)
    w = m.wall(at(-g, front, 0)[:2], at(g, front, 0)[:2])
    lancet(m, w, g, z + .15, width*.56, h*.68, VOID, .05, 3 if m.detail else 1)
    if m.detail:
        bar(m, w, (g, z + .15), (g, z + h*.5), .07, .09, DRESS)


def spire(m):
    m.sides(octagon(HALF), BASE, octagon(.07), APEX, STONE)
    sq = [(TX + i*HALF, TY + j*HALF) for i, j in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
    rise = 30.4
    k = (APEX - rise)/(APEX - BASE)*HALF
    for i, (x, y) in enumerate(sq):
        a = pi/4 + i*pi/2
        tip = (TX + k*cos(a), TY + k*sin(a), rise)
        ring = octagon(HALF)
        p, q = ring[2*i], ring[2*i + 1]
        m.tri((*p, BASE), (x, y, BASE), tip, STONE)
        m.tri((x, y, BASE), (*q, BASE), tip, STONE)
        if m.detail:
            m.beam((x, y, BASE), tip, .09, DRESS, 4)
    for f in (0, 2, 4, 6):
        lucarne(m, f, 26.0, 1.9, 4.4)
        lucarne(m, f, 42.3, .62, 1.9)
        lucarne(m, f + 1, 35.0, .95, 2.7)
    if m.detail:
        for z in (32.5, 40.0):
            h = HALF*(APEX - z)/(APEX - BASE)
            m.sides(octagon(h + .07), z, octagon(h + .04), z + .16, DRESS)
    m.column(TX, TY, 48.2, .16, .35, DRESS, 8, .38)
    m.column(TX, TY, 48.55, .38, .55, DRESS, 8, .08)
    m.box(TX, TY, 48.9, .09, .09, 2.3, IRON)
    m.box(TX, TY, 50.0, 1.0, .08, .09, IRON)
    m.box(TX, TY, 50.0, .08, 1.0, .09, IRON)
    m.box(TX, TY, 50.75, .7, .05, .24, IRON, .6)


def tower(m):
    h = 3.5
    ring = rectangle(TX, TY, 2*h, 2*h)
    m.prism(ring, 0, 24.2, STONE, cap=False)
    m.prism(rectangle(TX, TY, 2*h + .24, 2*h + .24), 24.05, 24.35, DRESS)
    m.prism(rectangle(TX, TY, 2*h + .1, 2*h + .1), 24.35, 25.1, SHADE, cap=False)
    m.prism(rectangle(TX, TY, 2*HALF, 2*HALF), 25.1, BASE, DRESS, bottom=True)
    for j, w in enumerate(m.walls(ring)):
        # South 0, east 1, north 2, west 3. The aisle hides the north side low down.
        low = j == 2
        for s in (.58, 2*h - .58):
            stages = [(13.8, 1.12), (18.4, .62), (23.3, .45)] if low else \
                [(7.6, 1.55), (13.8, 1.12), (18.4, .62), (23.3, .45)]
            buttress(m, w, s, 1.16, stages)
            gablet(m, w, s, 22.75, 1.2, .5, 1.25)
            if not low:
                gablet(m, w, s, 6.5, 1.24, 1.6, 1.2)
        for z in (13.1, 17.35):
            w.box(h, z, 2*h, .3, .26, DRESS)
        for d in (-1.02, 1.02):
            window(m, w, h + d, 18.5, 1.25, 3.9, 2, louver=True)
        lancet(m, w, h, 14.9, .5, .75, VOID, .05, 2)
        if j == 0:
            window(m, w, h, 8.55, 1.75, 4.0, lit=True)
            w.box(h, 8.15, 2.6, .34, .22, DRESS)
        elif not low:
            lancet(m, w, h, 9.4, .55, 1.6, VOID, .05, 2)
            window(m, w, h, 2.4, 1.15, 2.7, 2)
        if not low:
            w.box(h, 0, 2*h, .5, 1.0, STONE, top=DRESS)
        if m.detail:
            # Pierced quatrefoil band, drawn as diamonds.
            for i in range(13):
                s = (i + .5)*2*h/13
                p = [(s - .23, 24.72), (s, 24.45), (s + .23, 24.72), (s, 25.0)]
                m.quad(*[w.pt(a, b, .09) for a, b in p], DRESS)
    portal(m, m.wall(ring[0], ring[1]), h)
    spire(m)


def portal(m, w, s):
    """Moulded doorway in four receding orders. The tympanum is left plain."""
    w.panel(s, 0, 4.3, 1.02, STONE, .27)
    orders = [(4.1, 6.05, DRESS), (3.55, 5.62, STONE), (3.05, 5.2, DRESS), (2.6, 4.8, SHADE)]
    for i, (width, top, tint) in enumerate(orders):
        lancet(m, w, s, .45, width, top - .45, tint, .29 + i*.035)
    lancet(m, w, s, .45, 2.2, 4.0, RED, .44)
    w.panel(s, 2.62, 2.2, .16, "b08a4a", .47)
    if m.detail:
        w.panel(s, .45, .05, 2.17, IRON, .47)
        for z in (.85, 1.55, 2.2):
            for d in (-.55, .55):
                w.panel(s + d, z, .9, .055, IRON, .47)
        for d in (-1.95, -1.65, -1.4, 1.4, 1.65, 1.95):
            x, y = w.xy(s + d, .42)
            m.column(x, y, .45, .075, 2.3, DRESS, 6, cap=False)
            m.box(x, y, 2.75, .24, .24, .17, DRESS)
    for i in range(3):
        depth = 1.75 - i*.42
        w.box(s, i*.15, 3.5, depth, .15, GRANITE, .2 + depth/2)
    for d in (-1, 1):
        x, y = w.xy(s + d*2.15, .95)
        m.box(x, y, 3.0, .26, .26, .62, warm("cfd3cd"))
        m.column(x, y, 3.62, .24, .24, IRON, 4, 0, phase=pi/4)
        m.light(x, y - .4, 3.2, 4.2, "ffc98c")
    # Blank notice board on the west pier.
    w.box(.58, 2.0, .85, .14, 1.35, "8c2a2a", 1.62)
    w.panel(.58, 2.12, .66, 1.0, "ddd8ce", 1.7)


def grounds(m):
    """Low coping and iron railing on Locust Street, with the garden trees."""
    y = -8.2
    m.box(-8, 10.1, 0, 1.8, 17, .12, "a5786a", bottom=False)
    for a, b in ((-25.8, -9.2), (-7.4, -3.9), (6.9, 42.5)):
        m.box((a + b)/2, y, 0, b - a, .34, .42, STONE, top=DRESS)
        for z in (.62, 1.28):
            m.box((a + b)/2, y, z, b - a, .07, .07, IRON)
        n = round((b - a)/.36)
        if m.detail:
            for i in range(n + 1):
                x = a + (b - a)*i/n
                m.wire((x, y, .42), (x, y, 1.42), .026, IRON)
    for x, y, h in ((11.2, -4.2, 7.0), (19.6, -4.4, 7.8), (39.6, 3.6, 7.4), (41, 11.9, 7.0),
                    (-14.2, 3.4, 13.5), (-22.3, -5.2, 6.0)):
        m.tree(x, y, 0, h, "cherry")


def casement(m, w, s, z, width, h, lights=2, lit=False):
    """Square-headed stone window of the parish house."""
    w.panel(s, z - .16, width + .4, h + .32, DRESS, .05)
    w.panel(s, z, width, h, LAMP if lit else PANE, .09)
    if m.detail:
        for i in range(1, lights):
            w.panel(s - width/2 + i*width/lights, z, .1, h, DRESS, .12)
        w.panel(s, z + h*.64, width, .09, DRESS, .12)


def hall(m, a, b, z, eaves, peak, along, ends=(True, True), over=.2, reach=None):
    """Gabled wing. `a` and `b` are opposite corners; `along` is the ridge axis."""
    (x0, y0), (x1, y1) = a, b
    r0, r1 = reach or ((x0, x1) if along == "x" else (y0, y1))
    lo, hi = eaves
    c = (y0 + y1)/2 if along == "x" else (x0 + x1)/2
    c = z or c
    flip = (lambda p, q, h: (p, q, h)) if along == "x" else (lambda p, q, h: (q, p, h))
    p0, p1, q0, q1 = (x0, x1, y0, y1) if along == "x" else (y0, y1, x0, x1)
    way = (lambda p, q: (p, q, 0)) if along == "x" else (lambda p, q: (q, p, 0))
    for q, e, d in ((q0, lo, -1), (q1, hi, 1)):
        facing(m, [flip(p0, q, 0), flip(p1, q, 0), flip(p1, q, e), flip(p0, q, e)], STONE, way(0, d))
        up(m, flip(p0, q + d*over, e), flip(p1, q + d*over, e), flip(r1, c, peak), flip(r0, c, peak), tint=SLATE)
    for p, d, shown in ((p0, -1, ends[0]), (p1, 1, ends[1])):
        if shown:
            facing(m, [flip(p, q0, 0), flip(p, q1, 0), flip(p, q1, hi), flip(p, c, peak), flip(p, q0, lo)], STONE, way(d, 0))
            coping(m, [flip(p, q0, lo + .06), flip(p, c, peak + .06), flip(p, q1, hi + .06)], .15)


def parish_house(m):
    """The 1893 parish house, joined to the church by the cloister."""
    x0, x1, y0, north = -25.9, -19.6, .25, 22.35
    hall(m, (x0, y0), (x1, 18.4), -23.0, (8.2, 7.6), 12.6, "y", (True, False), 0)
    hall(m, (x0, 15.6), (-14.9, north), 18.5, (9.4, 8.3), 12.9, "x", over=0)
    hall(m, (-14.9, 16.2), (-9.0, north), 19.2, (7.4, 7.2), 10.65, "x", (False, True), 0)
    hall(m, (-20.1, 9.4), (-14.8, 17.6), -17.5, (7.4, 6.7), 10.7, "y", (True, False), 0)
    m.prism([(-14.8, 14.3), (-11.6, 14.3), (-11.6, 17.4), (-14.8, 17.4)], 0, 9.9, STONE, FLAT)
    m.prism([(-11.6, 12.6), (-9.1, 12.6), (-9.1, 16.3), (-11.6, 16.3)], 0, 4.5, STONE, FLAT)
    # Street gable, with a broad mullioned bay on the main floor.
    w = m.wall((x0, y0), (x1, y0))
    s = w.length/2
    w.box(s, 0, 4.1, .7, 5.1, STONE, top=DRESS)
    w.box(s, 5.05, 4.3, .85, .22, DRESS)
    v = m.wall((x0, y0 - .35), (x1, y0 - .35))
    casement(m, v, s, 2.2, 3.4, 2.3, 4, lit=True)
    casement(m, w, s, 6.3, 2.2, 1.9, 3)
    lancet(m, w, 3.2, 9.5, .5, 1.1, VOID, .05, 2)
    w.box(s, 5.3, w.length, .22, .2, DRESS)
    # Garden and court fronts.
    w = m.wall((x1, y0), (x1, 9.4))
    for i in range(3):
        casement(m, w, 1.7 + i*2.9, 1.6, 1.4, 2.1, 2, lit=i == 1)
        casement(m, w, 1.7 + i*2.9, 5.0, 1.4, 1.7, 2)
    w = m.wall((-20.1, 9.4), (-14.8, 9.4))
    for z, h in ((1.5, 2.2), (5.0, 1.8)):
        casement(m, w, 2.9, z, 2.0, h, 3)
    w = m.wall((-9.1, 12.6), (-9.1, 16.3))
    casement(m, w, 1.9, 1.3, 1.5, 1.8, 2)
    # St. James Street front with its cross gables.
    w = m.wall((-9.0, north), (x0, north))
    for i in range(7):
        for z, h in ((1.4, 2.1), (4.7, 1.7)):
            casement(m, w, 1.5 + i*2.4, z, 1.25, h, 2, lit=(i, z) in ((2, 4.7), (5, 1.4)))
    for x, top, half, base, back in ((-17.7, 10.8, 1.5, 8.3, 20.05), (-20.2, 9.75, .85, 8.3, 21.05),
                                     (-22.4, 9.75, .85, 8.3, 21.05), (-24.7, 9.75, .85, 8.3, 21.05),
                                     (-11.0, 8.6, .85, 7.2, 21.1), (-13.4, 8.6, .85, 7.2, 21.1)):
        facing(m, [(x - half, north, base), (x + half, north, base), (x, north, top)], STONE, (0, 1, 0))
        for side in (-1, 1):
            up(m, (x, north, top + .04), (x, back, top + .04), (x + side*half, north, base), tint=SLATE)
        if m.detail:
            lancet(m, w, -9.0 - x, base + .15, .4, .8, VOID, .05, 2)


def build(m):
    parish_house(m)
    nave(m)
    aisles(m)
    chancel(m)
    lady_chapel(m)
    tower(m)
    grounds(m)
