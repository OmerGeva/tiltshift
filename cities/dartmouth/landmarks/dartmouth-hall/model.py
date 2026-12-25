"""Dartmouth Hall. White brick range, two clock pediments and an octagonal belfry.

Local X runs from the lawn front (west) to the rear porches (east), Y runs north.
Roof planes, chimneys and belfry stages follow USGS lidar returns. Window
sizes, trim, terrace and the 2022 rear porches are visual estimates.
"""
from math import cos, pi, sin, tau
from art import (ashlar, brick, circle, glass, lit, metal, rectangle,
                 standing_seam, warm)
from details import shrub

PLACE = dict(name="Dartmouth Hall", group="civic", at=[-72.28708694, 43.70375519],
             angle=-.8, replace=[], view=[-1, 0, 9.5, 19.3, 63, 62], detail=62)

WALL = "f6f3eb"
WHITE = "faf7ef"
TRIM = "e9e5db"
SHUTTER = "25292b"
DOOR = "1f2325"
GRANITE = ashlar("c3beb4")
PAVING = "cdc8bd"
ROOF = standing_seam("665a53")
COPPER = metal("8b6350")
DOME = metal("74594d")
CHIMNEY = brick("a9654d")
PANE = glass("536270")
ROOM = warm("65655f")
BRONZE = metal("8d734c")

W, E, N = -8.85, 8.9, 23.15           # outside wall faces
FRONT, FY = -11.3, 4.85               # west pavilion, half width
REAR, RY = 10.9, 4.75                 # east pavilion, half width
EAVE, RIDGE, OUT = 13.05, 17.45, .65
BAYS = [20.75-2.45*i for i in range(7)]
FLOORS = ((2.05, 2.0), (6.05, 1.85), (9.85, 1.45))
FLOOR = 1.0


def outline(o):
    """Counterclockwise wall line, pushed outward by o."""
    return [(W-o, -N-o), (E+o, -N-o), (E+o, -RY-o), (REAR+o, -RY-o),
            (REAR+o, RY+o), (E+o, RY+o), (E+o, N+o), (W-o, N+o),
            (W-o, FY+o), (FRONT-o, FY+o), (FRONT-o, -FY-o), (W-o, -FY-o)]


def occupied(face, floor, bay):
    return (face*11+floor*17+bay*bay*5+bay*3) % 9 in (1, 5)


def opening(w, s, z, width, h, on, shutters=True):
    fill = ROOM if on else PANE
    leaf = width*.5
    if w.model.detail:
        w.panel(s, z-.07, width+.2, h+.16, WHITE, .05)
        w.panel(s, z, width, h, fill, .085)
        for i in (-1, 1):
            w.panel(s+i*width/6, z, .035, h, WHITE, .115)
        w.panel(s, z+h*.5-.035, width, .07, WHITE, .12)
        w.panel(s, z+h*.25, width, .03, WHITE, .115)
        w.panel(s, z+h*.75, width, .03, WHITE, .115)
        w.box(s, z-.21, width+.36, .2, .13, TRIM, .07)
    else:
        w.panel(s, z, width, h, fill, .085)
    if shutters:
        for i in (-1, 1):
            w.panel(s+i*(width/2+leaf/2+.07), z-.03, leaf, h+.06, SHUTTER, .1)


def tripartite(w, s, z, h, on):
    """Broad three-part window in the middle of each rear wing."""
    if w.model.detail:
        w.panel(s, z-.07, 2.02, h+.16, WHITE, .05)
        w.box(s, z-.21, 2.2, .2, .13, TRIM, .07)
        for i in (-1, 1):
            w.panel(s+i*.78, z, .24, h, PANE, .085)
        w.panel(s, z+h*.5-.035, .98, .07, WHITE, .12)
        for i in (-1, 1):
            w.panel(s+i*.16, z, .035, h, WHITE, .115)
    w.panel(s, z, .98, h, ROOM if on else PANE, .085)


def doorway(w, s, z, width, h, transom=.5, hood=True, lift=.35):
    """Panelled dark door, pilasters and a small bracketed cornice."""
    w.panel(s, z, width, h, DOOR, .1)
    if transom:
        w.panel(s, z+h+.09, width, transom, PANE, .1)
    if hood:
        top = z+h+transom+lift
        w.box(s, top, width+1.05, .5, .2, WHITE, .25)
    if not w.model.detail:
        return
    for i in (-1, 1):
        w.box(s+i*(width/2+.2), z, .28, .16, h+transom+.12, WHITE, .08)
    if transom:
        for i in range(1, 4):
            w.panel(s-width/2+width*i/4, z+h+.09, .035, transom, WHITE, .13)
    if hood:
        w.box(s, top-.24, width+.7, .22, .24, WHITE, .11)
    for i in range(3):
        for j in (-1, 1):
            w.panel(s+j*width*.23, z+.2+i*h*.31, width*.32, h*.22, "363b3d", .125)


def facades(m):
    f = 0
    for north in (1, -1):
        # Lawn front, with a door in the fourth bay of each wing.
        a, b = ((W, N), (W, FY)) if north > 0 else ((W, -FY), (W, -N))
        w = m.wall(a, b)
        for i, y in enumerate(BAYS):
            s = N-y if north > 0 else y-FY
            for j, (z, h) in enumerate(FLOORS):
                if j == 0 and i == 3:
                    doorway(w, s, FLOOR, 1.05, 2.25)
                else:
                    opening(w, s, z, .95, h, occupied(f, j, i))
        # Rear, where porches shelter the ground storey.
        a, b = ((E, RY), (E, N)) if north > 0 else ((E, -N), (E, -RY))
        w = m.wall(a, b)
        for i, y in enumerate(BAYS):
            s = y-RY if north > 0 else N-y
            for j, (z, h) in enumerate(FLOORS):
                on = occupied(f+1, j, i)
                if j == 0 and i == 3:
                    doorway(w, s, FLOOR, 1.1, 2.15, hood=False)
                elif i == 3:
                    tripartite(w, s, z, h, on)
                else:
                    opening(w, s, z, .95, h, on)
        # The ends are not covered by the photo set. Restrained five-bay estimate.
        a, b = ((E, N), (W, N)) if north > 0 else ((W, -N), (E, -N))
        w = m.wall(a, b)
        for i in range(5):
            s = w.length/2+(i-2)*3.2
            for j, (z, h) in enumerate(FLOORS):
                opening(w, s, z, .95, h, occupied(f+2, j, i))
        f += 3

    w = m.wall((FRONT, FY), (FRONT, -FY))
    mid = w.length/2
    for j, (z, h) in enumerate(FLOORS[1:], 1):
        for i, off in enumerate((-2.6, 0, 2.6)):
            opening(w, mid+off, z, .95 if off else 1.3, h, occupied(7, j, i))
    doorway(w, mid, FLOOR, 1.5, 2.5, .55, lift=.55)
    for i in (-1, 1):
        doorway(w, mid+i*2.75, FLOOR, 1.08, 2.45, 0, lift=.3)
        w.box(mid+i*4.35, 3.0, .24, .28, .62, lit("ffcf86"), .27)
        m.light(*w.pt(mid+i*4.35, 3.1, .9), 6.5, "ffc27a")
        if m.detail:
            w.box(mid+i*4.35, 3.62, .34, .38, .13, DOOR, .27)
            w.box(mid+i*4.35, 2.87, .3, .34, .13, DOOR, .27)

    w = m.wall((REAR, -RY), (REAR, RY))
    mid = w.length/2
    for j, (z, h) in enumerate(FLOORS[1:], 1):
        for i, off in enumerate((-2.55, 0, 2.55)):
            opening(w, mid+off, z, .95 if off else 1.25, h, occupied(5, j, i))
    for i in (-1, 1):
        doorway(w, mid+i*2.7, .75, 1.05, 2.4, .6, hood=False)
        for k in range(2):
            w.box(mid+i*2.7, -1, 2.3, .38, 1.75-k*.25, GRANITE, .19+k*.38, top=PAVING)
    # Semicircular light with radiating bars.
    n = 12 if m.detail else 6
    if m.detail:
        w.arch(mid, 3.1, 2.1, 1.05, WHITE, .06, n)
        w.box(mid, 2.98, 2.35, .2, .12, TRIM, .08)
    w.arch(mid, 3.12, 1.86, .93, PANE, .09, n)
    if m.detail:
        for t in (.25, .5, .75):
            m.beam(w.pt(mid, 3.14, .11),
                   w.pt(mid+.9*cos(pi*t), 3.14+.9*sin(pi*t), .11), .025, WHITE, 3)


def cornice(m):
    ring = outline(.14)
    m.prism(ring, 12.05, 12.5, WHITE, cap=False)
    m.sides(outline(.46), 12.5, outline(.46), 12.76, WHITE)
    m.sides(outline(.46), 12.76, outline(OUT), 12.84, WHITE)
    m.prism(outline(OUT), 12.84, EAVE, WHITE)
    if m.detail:
        for w in m.walls(outline(.14)):
            n = max(1, round(w.length/.82))
            for i in range(n):
                w.box((i+.5)*w.length/n, 12.27, .24, .3, .23, WHITE, .15, top=False)


def gable(m, face, half, peak, back, side, wall):
    """Pediment roof meeting the main slope at (back, 0), side is -1 west or 1 east."""
    e = (W-OUT) if side < 0 else (E+OUT)
    for s in (-1, 1):
        p = ((face, s*half, EAVE), (face, 0, peak), (back, 0, peak), (e, s*half, EAVE))
        m.quad(*(p if s*side > 0 else p[::-1]), ROOF)
        # Raking cornice with a modest return under the roof.
        t = .42
        q = ((face, s*half, EAVE), (face, s*(half-t*half/(peak-EAVE)), EAVE),
             (face, 0, peak-t), (face, 0, peak))
        m.quad(*(q if s*side < 0 else q[::-1]), WHITE)
        u = ((face, s*(half-t*half/(peak-EAVE)), EAVE), (wall, s*(half-t*half/(peak-EAVE)), EAVE),
             (wall, 0, peak-t), (face, 0, peak-t))
        m.quad(*(u if s*side < 0 else u[::-1]), TRIM)
        if m.detail:
            m.beam((face, s*half, EAVE+.03), (face, 0, peak+.03), .055, COPPER, 4)
            for i in range(1, 8):
                k = i/8
                m.box((face+wall)/2, s*k*(half-.9), peak-t-.2-k*(half-.9)*(peak-EAVE)/half,
                      abs(face-wall)*.75, .24, .2, WHITE, top=False)
    m.tri((wall, -side*(half-.9), EAVE), (wall, side*(half-.9), EAVE), (wall, 0, peak-.4), WALL)
    # Clock with no lettering.
    w = m.wall((wall, -side*half), (wall, side*half))
    if m.detail:
        w.clock(half, 13.98, .62, .06, face="e6dfe0", ink="292d32", hour=10, minute=9)
    else:
        for r, tint, o in ((.68, "30343a", .07), (.54, "e6dfe0", .13)):
            pts = [w.pt(half+r*cos(tau*i/10), 13.98+r*sin(tau*i/10), o) for i in range(10)]
            for i in range(1, 9):
                m.tri(pts[0], pts[i], pts[i+1], tint)


def roof(m):
    x0, x1, y = W-OUT, E+OUT, N+OUT
    r, k = .1, 14.0
    sw, se, ne, nw = (x0, -y, EAVE), (x1, -y, EAVE), (x1, y, EAVE), (x0, y, EAVE)
    s, n = (r, -k, RIDGE), (r, k, RIDGE)
    m.quad(sw, s, n, nw, ROOF)
    m.quad(se, ne, n, s, ROOF)
    m.tri(sw, se, s, ROOF)
    m.tri(ne, nw, n, ROOF)
    if m.detail:
        for a, b in ((s, n), (sw, s), (se, s), (ne, n), (nw, n)):
            m.beam(a, b, .075, COPPER, 4)
    rise_w, rise_e = (RIDGE-EAVE)/(r-x0), (RIDGE-EAVE)/(x1-r)
    gable(m, FRONT-OUT, FY+OUT, 15.5, x0+(15.5-EAVE)/rise_w, -1, FRONT)
    gable(m, REAR+OUT, RY+OUT, 15.45, x1-(15.45-EAVE)/rise_e, 1, REAR)

    for side in (-1, 1):
        # Low copper eyebrow above each front wing door.
        c, half, peak = side*13.45, 1.95, 13.93
        x, back = x0+.1, x0+(peak-EAVE)/rise_w
        m.tri((x, c+half, EAVE+.02), (x, c-half, EAVE+.02), (x, c, peak), DOME)
        m.quad((x, c+half, EAVE+.02), (x, c, peak), (back, c, peak), (x+.04, c+half, EAVE+.02), COPPER)
        m.tri((x, c-half, EAVE+.02), (back, c, peak), (x, c, peak), COPPER)
        # Louvred cross gable at the rear, measured above the main slope.
        c, half, peak = side*16.7, 3.4, 14.55
        x, back = x1-.12, x1-(peak-EAVE)/rise_e
        m.tri((x-.1, c-half, EAVE+.05), (x-.1, c+half, EAVE+.05), (x-.1, c, peak), TRIM)
        m.tri((x, c-half, EAVE), (x, c, peak), (back, c, peak), ROOF)
        m.tri((x, c+half, EAVE), (back, c, peak), (x, c, peak), ROOF)
        if m.detail:
            for s in (-1, 1):
                m.beam((x, c+s*half, EAVE+.07), (x, c, peak), .09, WHITE, 4)
            for i in range(7):
                z = EAVE+.24+i*.145
                h = (half-.35)*(1-(z-EAVE+.12)/(peak-EAVE))
                m.quad((x-.05, c-h, z), (x-.05, c+h, z), (x-.05, c+h, z+.06),
                       (x-.05, c-h, z+.06), "8c8b86")
        # Skylights observed in the 2023 overhead image.
        sx, sy, sw_, sd = .3, side*18.0, 1.9, 1.35
        slope = (RIDGE-EAVE)/(y-k)
        z = lambda q: EAVE+(y-abs(q))*slope+.13  # just clear of the metal
        a, b = sy-sd/2, sy+sd/2
        m.quad((sx-sw_/2, a, z(a)), (sx+sw_/2, a, z(a)), (sx+sw_/2, b, z(b)),
               (sx-sw_/2, b, z(b)), glass("76848c"))
        a, b = side*3.9-.75, side*3.9+.75
        z = lambda q: EAVE+(x1-q)*rise_e+.13
        m.quad((.9, a, z(.9)), (2.9, a, z(2.9)), (2.9, b, z(2.9)), (.9, b, z(.9)),
               glass("76848c"))

    # Eight broad chimneys, all within 0.3 m of the same survey level.
    for x, y in ((-5.2, 22.45), (4.7, 22.5), (-4.75, 11.65), (7.0, 11.2),
                 (-4.95, -22.5), (4.45, -22.55), (-4.6, -11.95), (7.25, -11.6)):
        inner = abs(y) < 20
        z = EAVE+.05
        m.box(x, y, z, 2.3, 1.12, 18.18-z, CHIMNEY, top=False, bottom=False)
        m.box(x, y, 18.18, 2.48, 1.3, .22, brick("925640"), top="433b38")
        if m.detail:
            for i in (-.55, .55):
                m.box(x+i, y, 18.4, .7, .62, .05, "292827", bottom=False)
            if inner:
                m.box(x, y, 14.0 if abs(x) > 6 else 15.2, 2.4, 1.24, .12, COPPER,
                      top=False, bottom=False)


def lattice(m, a, b, z, h, panels):
    """Crossed white balustrade with corner post at a."""
    m.box(*a, z, .15, .15, h+.16, WHITE, bottom=False)
    if not m.detail:
        w = m.wall(a, b)
        w.box(w.length/2, z+h-.08, w.length, .07, .08, WHITE)
        w.box(w.length/2, z+h*.4, w.length, .05, .08, WHITE)
        return
    m.beam((*a, z+h), (*b, z+h), .045, WHITE, 4)
    m.beam((*a, z+.1), (*b, z+.1), .035, WHITE, 4)
    for i in range(panels):
        p = [a[j]+(b[j]-a[j])*i/panels for j in (0, 1)]
        q = [a[j]+(b[j]-a[j])*(i+1)/panels for j in (0, 1)]
        m.beam((*p, z+.1), (*q, z+h), .024, WHITE, 3)
        m.beam((*p, z+h), (*q, z+.1), .024, WHITE, 3)


def belfry(m):
    x, y = .1, .05
    ph = pi/8
    base = rectangle(x, y, 3.95, 3.95)
    m.prism(base, 15.5, 19.2, WHITE, cap=False)
    m.box(x, y, 19.2, 4.3, 4.3, .2, WHITE)
    m.box(x, y, 19.4, 4.62, 4.62, .25, WHITE, top="aaa79f")
    if m.detail:
        for w in m.walls(base):
            for i in range(5):
                w.panel(w.length/2, 17.0+i*.42, w.length, .05, "d5d1c7", .045)
    deck = rectangle(x, y, 4.3, 4.3)
    for a, b in zip(deck, deck[1:]+deck[:1]):
        lattice(m, a, b, 19.65, .8, 5)

    # Open octagonal bell stage.
    posts = circle(x, y, 1.36, 8, ph)
    for px, py in posts:
        m.column(px, py, 19.65, .15, 2.15, WHITE, 8 if m.detail else 5, .125, cap=False)
        if m.detail:
            m.box(px, py, 21.7, .36, .36, .1, WHITE)
            m.box(px, py, 19.65, .38, .38, .14, WHITE)
    for a, b in zip(posts, posts[1:]+posts[:1]):
        w = m.wall(a, b)
        n = 8 if m.detail else 4
        r = w.length/2-.12
        for o, flip in ((.09, False), (-.09, True)):
            for i in range(n):
                t, u = pi-pi*i/n, pi-pi*(i+1)/n
                s1, s2 = (w.length/2+r*cos(v) for v in (t, u))
                q = [w.pt(s1, 21.72+r*sin(t), o), w.pt(s2, 21.72+r*sin(u), o),
                     w.pt(s2, 22.45, o), w.pt(s1, 22.45, o)]
                m.quad(*(q[::-1] if flip else q), WHITE)
    m.cap(circle(x, y, 1.45, 8, ph)[::-1], 22.4, TRIM)
    m.lathe(x, y, [(.12, 21.6), (.3, 21.45), (.42, 21.0), (.62, 20.55), (.6, 20.5)],
            metal("4b4a46"), 10 if m.detail else 6)
    m.box(x, y, 21.55, 1.9, .14, .16, "4b4a46")
    m.box(x, y, 19.65, .16, .9, 1.0, "3a3b3b")
    m.column(x, y, 22.4, 1.52, .22, WHITE, 8, phase=ph)
    m.column(x, y, 22.62, 1.58, .13, WHITE, 8, 1.8, cap=False, phase=ph)
    m.column(x, y, 22.75, 1.8, .2, WHITE, 8, phase=ph, cap="b3b0a8")
    if m.detail:
        for w in m.walls(circle(x, y, 1.52, 8, ph)):
            for i in range(3):
                w.box((i+.5)*w.length/3, 22.5, .13, .2, .14, WHITE, .1, top=False)
    ring = circle(x, y, 1.6, 8, ph)
    for a, b in zip(ring, ring[1:]+ring[:1]):
        lattice(m, a, b, 22.95, .62, 2)

    # Louvred lantern, copper dome and forked vane.
    drum = circle(x, y, .93, 8, ph)
    m.prism(drum, 22.95, 24.85, WHITE, cap=False)
    if m.detail:
        for w in m.walls(drum):
            w.arch(w.length/2, 23.35, .4, 1.15, "c4c2bb", .025, 6)
            for i in range(5):
                w.panel(w.length/2, 23.45+i*.17, .36, .04, "7f7e79", .04)
    m.column(x, y, 24.85, .98, .15, WHITE, 8, 1.2, cap=False, phase=ph)
    m.column(x, y, 25.0, 1.2, .14, WHITE, 8, phase=ph)
    n = 16 if m.detail else 8
    m.lathe(x, y, [(1.1, 25.14), (1.13, 25.42), (1.02, 25.75), (.77, 26.04),
                   (.42, 26.25), (.14, 26.38), (.11, 26.62)], DOME, n)
    m.column(x, y, 26.6, .1, 2.5, DOME, 6, .045)
    m.ellipsoid(x, y, 28.98, .13, .13, .13, BRONZE, 7, 4)
    m.column(x, y, 29.1, .035, .6, BRONZE, 5, .012)
    # Generic swallowtail wind vane, solid so it reads from both sides.
    a = .5
    for s1, s2, z, h in ((-.38, .5, 29.32, .2), (.5, .88, 29.41, .09), (.5, .88, 29.26, .09)):
        c = (s1+s2)/2
        m.box(x+c*cos(a), y+c*sin(a), z, s2-s1, .045, h, BRONZE, a)


def lawn_terrace(m):
    """2022 granite podium. Depth and level are estimates checked against photos."""
    edge = -12.75
    ring = [(W+.02, N+.35), (edge, N+.35), (edge, -N-.35), (W+.02, -N-.35)]
    m.prism(ring, -1.1, FLOOR, GRANITE, cap=PAVING)
    steps = 6 if m.detail else 3
    drop = (FLOOR+.2)/steps
    for i in range(steps):
        d = 2.0*(i+1)/steps
        top = FLOOR-drop*(i+.5) if steps == 3 else FLOOR-drop*(i+.85)
        m.box(edge-d+1.0/steps, 0, -1.1, 2.0/steps, 9.7, top+1.1, GRANITE, top=PAVING, bottom=False)
    for s in (-1, 1):
        m.box(edge-.35, s*5.15, -1.1, .72, .6, 2.75, GRANITE, bottom=False)
        # Steps at each end of the podium.
        for i in range(3):
            m.box(-10.8, s*(N+.53+i*.36), -1.1, 3.3, .36, 1.86-i*.3, GRANITE,
                  top=PAVING, bottom=False)
    if m.detail:
        for y in (-2.4, 0, 2.4):
            a, b = (edge-.05, y, FLOOR+.9), (edge-2.0, y, .72)
            m.beam(a, b, .035, BRONZE, 5)
            m.beam((a[0], y, FLOOR), a, .03, BRONZE, 4)
            m.beam((b[0], y, -.3), b, .03, BRONZE, 4)
    # Accessible ramp climbs south from the central approach.
    y0, y1, a, b = -7.6, -18.0, edge-1.65, edge+.01
    m.quad((a, y1, FLOOR), (b, y1, FLOOR), (b, y0, .2), (a, y0, .2), PAVING)
    m.quad((a, y0, -1.1), (a, y1, -1.1), (a, y1, FLOOR), (a, y0, .2), GRANITE)
    m.box((a+b)/2, y1-.8, -1.1, b-a, 1.6, 1.1+FLOOR, GRANITE, top=PAVING, bottom=False)
    if m.detail:
        m.rail([(a+.08, y0, 1.1), (a+.08, y1, FLOOR+.9), (a+.08, y1-1.55, FLOOR+.9)], .03, BRONZE, 4)
        for i in range(8):
            t = i/7
            z = .2+.8*t
            y = y0+(y1-y0)*t
            m.beam((a+.08, y, z), (a+.08, y, z+.9), .025, BRONZE, 4)
        for i in range(9):
            shrub(m, edge-.95-(i % 2)*.45, 7.0+i*1.85, -.45, .62+.08*(i % 3),
                  ("6d7f55", "7f8763", "5c7650")[i % 3], 6)
        for i in range(8):
            shrub(m, a-.62, -7.2-i*1.75, -.45, .48+.07*(i % 3),
                  ("7f8763", "5c7650", "6d7f55")[i % 3], 6)


def rear_porches(m):
    """The post-2022 sheds, later than the lidar flight. Depth is estimated."""
    x, post = 12.5, 12.15
    low, high = 4.35, 5.4
    for s in (-1, 1):
        y0, y1 = sorted((s*(RY+.12), s*(N+.35)))
        yc, d = (y0+y1)/2, y1-y0
        m.quad((x, y0, low), (x, y1, low), (E, y1, high), (E, y0, high), ROOF)
        m.box((x-.12+E)/2, yc, 4.0, x-.12-E, d-.06, .3, WHITE, top=False)
        m.quad((x, y0, low-.09), (x, y1, low-.09), (x, y1, low), (x, y0, low), COPPER)
        m.tri((E, y0, 4.3), (x, y0, 4.3), (E, y0, high), WHITE)
        m.tri((x, y1, 4.3), (E, y1, 4.3), (E, y1, high), WHITE)
        # Floor, granite screens and a stair opposite the wing door.
        m.box((E+11.35)/2, yc, -1, 11.35-E, d-.2, 1+FLOOR, GRANITE, top=PAVING, bottom=False)
        door = s*BAYS[3]
        for a, b in ((y0+.1, door-1.15), (door+1.15, y1-.1)):
            m.box(post, (a+b)/2, -1, .5, b-a, 1+FLOOR, GRANITE, top=PAVING, bottom=False)
            if m.detail:
                m.beam((11.45, a+.1, FLOOR+.92), (11.45, b-.1, FLOOR+.92), .032, BRONZE, 4)
                k = max(2, round((b-a)/1.5))
                for i in range(k+1):
                    y = a+.1+(b-a-.2)*i/k
                    m.beam((11.45, y, FLOOR), (11.45, y, FLOOR+.92), .024, BRONZE, 4)
        for i in range(3):
            m.box(11.35+.19+i*.38, door, -1, .38, 2.3, 1.75-i*.25, GRANITE, top=PAVING, bottom=False)
        for i in range(7):
            y = s*(RY+.45+(N-RY-.45)*i/6)
            m.box(post, y, FLOOR, .34, .34, 3.02, WHITE, top=False, bottom=False)
        for i in (-1, 1):
            m.box(10.4, door+i*2.6, 3.9, .3, .3, .09, lit("ffd49a"), top=False)


def build(m):
    m.prism(outline(.07), -1.1, FLOOR, GRANITE, cap=GRANITE)
    m.prism(outline(0), FLOOR, 12.1, WALL, cap=False)
    facades(m)
    cornice(m)
    roof(m)
    belfry(m)
    lawn_terrace(m)
    rear_porches(m)
