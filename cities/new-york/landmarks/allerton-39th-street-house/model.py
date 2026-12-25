"""Allerton 39th Street House (Pod 39), an H-shaped brick club hotel of 1918.

Local +X runs east along East 39th Street and -Y faces the street.
"""
from math import cos, sin, pi
from art import brick, ashlar, clay, glass, warm, window, metal, standing_seam, leaf

PLACE = dict(name="Allerton 39th Street House", at=[-73.976574, 40.7494052],
             angle=-29.18, group="building", view=[0, -1, 40, 18.95, 54, 14],
             detail=72, anchor=[0, 0, 73], replace=[[0, 0, 7, 7]])

BRICK = brick("927163")
SHADE = brick("755449")
PALE = brick("a88573")
TERRA = clay("ad6654")
STONE = ashlar("d3c8b6")
GRANITE = ashlar("bcb5aa")
STUCCO = "aaa191"
COPPER = standing_seam("7fb5a3")
COPPER_EDGE = metal("588c7e")
DECK = "a17f70"
GRAVEL = "8b7a6c"
STEEL = metal("a4a9a8")
IRON = metal("30343a")
PANES = [glass(c) for c in ("38434e", "424d57", "303b47")]
ROOMS = [warm("6a5a4b"), window("6c6a60"), warm("5c5148")]

W, S, N = 10.7, 12.95, 12.95      # half width, street and rear faces
IN = 4.8                          # inner faces of the two wings
TW, TS = 5.2, 5.98                # tower half extents
LOW, HIGH, PEAK = 55.2, 59.4, 72.4
EAVE = 66.9
FIRST, STOREY, UPPER = 6.35, 3.42, 14


def pane(face, floor, bay):
    code = (face*389 + floor*157 + bay*83 + floor*floor*29 + floor*bay*47) % 233
    return (True, ROOMS[code % 3]) if code < 33 else (False, PANES[code % 3])


def rooms(m, wall, face, bays, first=0, last=UPPER, z0=FIRST):
    """Repeat a list of (position, width, height). Occupied rooms match at both scales."""
    for k in range(first, last):
        z = z0 + k*STOREY
        for j, (s, w, h) in enumerate(bays):
            on, paint = pane(face, k, j)
            wall.panel(s, z + (1.85-h), w, h, paint, .09)
            if m.detail and w > .8:
                wall.panel(s, z-.17, w+.26, .16, STONE, .1)


def corbels(m, wall, s, z, width, n):
    """A small blind arcade under a projecting terra-cotta course."""
    wall.box(s, z+.62, width, .3, .3, TERRA, .1)
    if m.detail:
        pitch = width/n
        for i in range(n):
            wall.arch(s-width/2+(i+.5)*pitch, z-.1, pitch*.62, .72, SHADE, .13, 4)
        for i in range(n+1):
            x = s-width/2+i*pitch
            wall.panel(min(s+width/2-.09, max(s-width/2+.09, x)), z-.05, .18, .67, TERRA, .15)
    else:
        wall.panel(s, z, width, .62, TERRA, .1)


def slab(m, wall, outline, holes, thick, paint):
    """Upright pierced wall. Coordinates run along the wall and upward."""
    import numpy as np
    import mapbox_earcut as earcut
    pts = outline + [p for h in holes for p in h]
    ends = np.cumsum([len(outline)] + [len(h) for h in holes], dtype=np.uint32)
    cells = earcut.triangulate_float64(np.array(pts, dtype=np.float64), ends).reshape(-1, 3)
    for a, b, c in cells:
        p, q, r = pts[a], pts[b], pts[c]
        if (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0]) < 0:
            q, r = r, q
        m.tri(wall.pt(*p), wall.pt(*q), wall.pt(*r), paint)
        m.tri(wall.pt(*p, -thick), wall.pt(*r, -thick), wall.pt(*q, -thick), paint)

    def rim(path, tint):
        area = sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(path, path[1:]+path[:1]))
        path = path if area > 0 else path[::-1]
        for a, b in zip(path, path[1:]+path[:1]):
            yield a, b, tint
    for a, b, tint in rim(outline, TERRA):
        if min(a[1], b[1]) > LOW+.1:         # coping only
            m.quad(wall.pt(*a), wall.pt(*a, -thick), wall.pt(*b, -thick), wall.pt(*b), tint)
    for h in holes:
        for a, b, tint in rim(h, SHADE):
            m.quad(wall.pt(*a), wall.pt(*b), wall.pt(*b, -thick), wall.pt(*a, -thick), tint)


def opening(s, width, sill, spring, arched, n):
    r = width/2
    ring = [(s-r, sill), (s+r, sill), (s+r, spring)]
    if arched:
        ring += [(s+r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(1, n)]
    return ring + [(s-r, spring)]


def loggia(m):
    """Roof garden screens. Two solid arcades frame a lower five-bay colonnade."""
    arc = 8 if m.detail else 4
    sill, t = LOW+1.05, .55
    front = m.wall((-W, -S), (W, -S))
    for side in (0, 1):
        x0 = 0 if side == 0 else 2*W-7
        holes = [opening(x0+3.5+d, 1.42, sill, LOW+3.0, True, arc) for d in (-1.75, 0, 1.75)]
        slab(m, front, [(x0, LOW), (x0+7, LOW), (x0+7, 60.35), (x0, 60.35)], holes, t, BRICK)
        for d in (-.875, .875):
            for back in ((-.12, -.43) if m.detail else (-.28,)):
                m.column(*front.xy(x0+3.5+d, back+.02), sill, .135, 1.95, TERRA, 7, cap=False)
        corbels(m, front, x0+3.5, LOW-.35, 5.9, 9)
        # Return walls close the inner ends of the arcades.
        x = -W+7 if side == 0 else W-7
        m.box(x+(-.2 if side == 0 else .2), -S+.95, LOW, .4, .8, 5.15, BRICK, top=TERRA, bottom=False)
    mid, span = W, 2*W-14
    front.box(mid, LOW, span, .5, 1.05, BRICK, -.27, TERRA)
    front.box(mid, 59.25, span, .5, .5, TERRA, -.27)
    for i in range(6):
        m.column(*front.xy(7+.2+i*(span-.4)/5, -.27), sill, .16, 2.95, TERRA, 8, cap=False)
    corbels(m, front, mid, LOW-.35, span-.5, 11)
    # Gabled side screens, with the raised central arch and square flankers.
    depth = S-IN
    for face, wall in ((1, m.wall((W, -S), (W, -IN))), (3, m.wall((-W, -IN), (-W, -S)))):
        c = depth/2
        holes = [opening(c, 1.95, sill, LOW+3.35, True, arc),
                 opening(c-1.95, 1.5, sill, LOW+3.3, False, arc),
                 opening(c+1.95, 1.5, sill, LOW+3.3, False, arc)]
        line = [(0, LOW), (depth, LOW), (depth, 60.35), (c+2.4, 60.75), (c, 61.9),
                (c-2.4, 60.75), (0, 60.35)]
        slab(m, wall, line, holes, t, BRICK)
        for d in (-1.09, 1.09, -2.58, 2.58):
            m.column(*wall.xy(c+d, -.28), sill, .15, 2.3, TERRA, 8, cap=False)
        wall.panel(c, LOW+.4, 5.6, .24, TERRA, .05)
        corbels(m, wall, c, LOW-2.0, 4.6, 7)


def front_facade(m):
    f = m.wall((-W, -S), (W, -S))
    L = f.length
    f.box(L/2, -1, L, .4, 2.35, GRANITE, .08)
    f.box(L/2, 1.35, L, .46, .22, STONE, .11)
    left = [(2.0, 1.1, 1.85), (3.55, .52, 1.15), (5.1, 1.1, 1.85)]
    middle = [(8.05, 1.12, 1.85), (10.7, 1.12, 1.85), (13.35, 1.12, 1.85)]
    right = [(L-5.1, 1.1, 1.85), (L-3.55, .52, 1.15), (L-2.0, 1.1, 1.85)]
    rooms(m, f, 0, left+middle+right)
    # Slim raised strips give the shaft its long vertical shadows.
    for s in (.35, .95, 6.1, 6.7, 9.35, 12.05, L-6.7, L-6.1, L-.95, L-.35):
        z = 11.2 if s in (9.35, 12.05) else 1.6
        f.box(s, z, .24, .2, 53.0-z, BRICK, .04)
    # Balconettes at the third floor and the matching central corbel course.
    for s in (3.55, L-3.55):
        f.box(s, 8.65, 4.7, .85, 1.12, TERRA, .42)
        for d in (-2.1, -.7, .7, 2.1):
            f.box(s+d, 7.85, .27, .62, .8, TERRA, .3)
        if m.detail:
            f.panel(s, 9.55, 4.7, .13, PALE, .87)
            for d in (-1.25, 1.25):
                f.box(s+d, 8.83, .5, .1, .66, PALE, .87)
    corbels(m, f, L/2, 8.7, 6.7, 13)
    if m.detail:
        for s, _, _ in middle:
            f.panel(s, 8.12, .4, .5, TERRA, .16)
            for k in range(1, UPPER-1):
                f.panel(s, FIRST+k*STOREY+2.42, 1.05, .72, PALE, .07)
        for s in (2.0, 5.1, L-5.1, L-2.0):
            for k in range(1, UPPER-1):
                f.panel(s, FIRST+k*STOREY+2.42, 1.02, .72, PALE, .07)
        for s, _, _ in middle:
            corbels(m, f, s, FIRST+9*STOREY+2.3, 1.7, 3)
        # Raised headers form diamonds at the top four central floors.
        for k in range(10, 13):
            for s in (9.0, 9.7, 11.7, 12.4):
                z, r = FIRST+k*STOREY+.95, .34
                m.quad(f.pt(s, z-r, .05), f.pt(s+r*.7, z, .05), f.pt(s, z+r, .05), f.pt(s-r*.7, z, .05), PALE)
    # Arched ground-floor openings in pale surrounds.
    n = 8 if m.detail else 4
    for i, s in enumerate((1.9, 4.6, L-4.6, L-1.9)):
        f.box(s, 1.57, 1.95, .16, 3.55, STONE, .06)
        f.box(s, 5.12, 2.2, .34, .2, STONE, .12)
        f.arch(s, 1.75 if i in (1, 2) else .25, 1.16, 3.0 if i in (1, 2) else 4.5,
               ROOMS[0] if i in (1, 2) else PANES[2], .17, n)
    # Main entrance, blank classical surround and a plain barrel canopy.
    e = L/2
    f.box(e, 0, 3.4, .42, 5.35, STONE, .12)
    f.box(e, 5.35, 3.8, .6, .3, STONE, .2)
    f.panel(e, .3, 1.95, 3.5, ROOMS[0], .35)
    f.box(e, 0, 3.0, 1.0, .28, GRANITE, .5)
    if m.detail:
        for d in (-.33, .33):
            f.panel(e+d, .3, .07, 3.5, IRON, .38)
        f.panel(e, 2.75, 1.95, .09, IRON, .39)
        for d in (-2.75, 2.75):
            f.panel(e+d, 2.1, .62, 2.25, IRON, .06)
            f.box(e+d, 3.5, .36, .36, .62, ROOMS[0], .24, IRON)
    m.light(*f.pt(e, 3.2, 1.4), 5, "ffc27c", False)


def wing_sides(m):
    """End walls and the four short courtyard faces."""
    d = S-IN
    ends = [(d/2+x, .9, 1.6) for x in (-1.45, 0, 1.45)]
    for face, wall, first in ((1, m.wall((W, -S), (W, -IN)), 8), (2, m.wall((W, IN), (W, N)), 8),
                              (3, m.wall((-W, -IN), (-W, -S)), 5), (4, m.wall((-W, N), (-W, IN)), 5)):
        rooms(m, wall, face, ends, first)
        if m.detail:
            for s in (.35, .95, 1.5, d-1.5, d-.95, d-.35):
                wall.box(s, FIRST+first*STOREY-1, .2, .13, 52.5-FIRST-first*STOREY, BRICK, .03)
        if face in (2, 4):
            corbels(m, wall, d/2, LOW-2.0, 4.6, 7)
            wall.panel(d/2, 55.0, 5.1, 2.55, STUCCO, .05)
            for x in (-1.6, 0, 1.6):
                on, paint = pane(face, 15, int(x+2))
                wall.panel(d/2+x, 55.3, 1.25, 1.95, paint, .1)
    # Courtyard faces have one window near each reentrant corner.
    c = W-TW
    for face, a, b in ((5, (W, -IN), (TW, -IN)), (6, (-TW, -IN), (-W, -IN)),
                       (7, (TW, IN), (W, IN)), (8, (-W, IN), (-TW, IN))):
        rooms(m, m.wall(a, b), face, [(c*.3, 1.0, 1.7), (c*.7, 1.0, 1.7)], 5)
    # Tower flanks above and between the wings.
    for face, a, b in ((9, (TW, -IN), (TW, IN)), (10, (-TW, IN), (-TW, -IN))):
        wall = m.wall(a, b)
        rooms(m, wall, face, [(2.0, 1.0, 1.7), (4.8, 1.0, 1.7), (7.6, 1.0, 1.7)], 5)


def rear(m):
    r = m.wall((W, N), (-W, N))
    L = r.length
    outer = [(1.5+i*1.75, 1.0, 1.7) for i in range(4)]
    centre = [(9.35, .6, 1.2), (10.7, .95, 1.7), (12.05, .6, 1.2)]
    bays = outer+centre+[(L-s, w, h) for s, w, h in outer[::-1]]
    rooms(m, r, 11, bays, 2, 12)
    rooms(m, r, 12, centre, 12, 14)
    # The formerly open top storey is enclosed, over a stuccoed band.
    r.panel(L/2, 49.7, L-.3, 5.0, STUCCO, .035)
    rooms(m, r, 13, bays, 0, 1, 55.9)
    r.box(L-0.5, 48.9, 1.0, .5, .12, COPPER_EDGE, .2)
    # Surviving boiler flue at the northeast corner.
    m.column(W-.55, N+.38, 4, .29, 58.2, metal("41464b"), 10 if m.detail else 6)
    if m.detail:
        for z in range(9, 60, 7):
            m.column(W-.55, N+.38, z, .36, .16, STEEL, 10, cap=False)


def tower(m):
    ring = [(-TW, -TS), (TW, -TS), (TW, TS), (-TW, TS)]
    m.prism(ring, LOW, EAVE, BRICK, False)
    arc = 7 if m.detail else 4
    for face, w in enumerate(m.walls(ring)):
        c = w.length/2
        if face in (1, 3):
            for j, s in enumerate((c-2.0, c+2.0)):
                on, paint = pane(20+face, 1, j)
                w.arch(s, 57.6, 1.75, 3.2, paint, .08, arc)
                if m.detail:
                    w.box(s, 57.35, 2.1, .6, .12, IRON, .3)
                    w.panel(s, 57.47, 2.1, .75, IRON, .6)
            for j, s in enumerate((c-2.7, c, c+2.7)):
                on, paint = pane(20+face, 2, j)
                w.arch(s, 63.0, 1.15, 2.25, paint, .08, arc)
                if m.detail:
                    w.panel(s, 62.8, 1.5, .17, STONE, .1)
        elif face == 0:
            for j, s in enumerate((c-3.1, c+3.1)):
                w.arch(s, LOW+.1, 1.3, 2.7, ROOMS[j], .08, arc)
        if m.detail:
            for i in range(9):
                w.panel((i+.5)*w.length/9, 65.95, .42, .42, TERRA, .06)
    # Copper hip, broad eaves, one low dormer per slope and the vent platform.
    o, k = .72, .85
    eave = [(-TW-o, -TS-o), (TW+o, -TS-o), (TW+o, TS+o), (-TW-o, TS+o)]
    crown = [(-k, -k), (k, -k), (k, k), (-k, k)]
    m.prism(eave, EAVE, EAVE+.32, COPPER_EDGE, False, bottom=True)
    m.prism(eave, EAVE+.32, 71.35, COPPER, False, roof=crown)
    m.box(0, 0, 71.3, 1.75, 1.75, .3, COPPER_EDGE, bottom=False)
    m.column(0, 0, 71.6, .62, PEAK-71.6, IRON, 10 if m.detail else 6)
    rise = 71.35-EAVE-.32
    for sx, sy in ((0, -1), (1, 0), (0, 1), (-1, 0)):
        half = (TS if sy else TW)+o
        run = half-k
        q = .47                                  # fraction up the slope
        z = EAVE+.32+rise*q
        r0 = half-run*q
        back = half-run*(q+.24)                  # ridge meets the slope
        top = z+rise*.24
        u = (-sy, sx)
        def p(out, side, h):
            return (sx*out+u[0]*side, sy*out+u[1]*side, h)
        a, b, t, e = p(r0, -.62, z), p(r0, .62, z), p(r0, 0, top), p(back, 0, top)
        m.tri(a, b, t, COPPER_EDGE)
        if m.detail:
            f = r0+.04
            m.tri(p(f, -.3, z+.12), p(f, .3, z+.12), p(f, 0, z+(top-z)*.62), IRON)
        m.tri(b, e, t, COPPER)
        m.tri(e, a, t, COPPER)
    if m.detail:
        for w in m.walls(ring):
            for i in range(7):
                w.box((i+.5)*w.length/7, EAVE-.3, .15, .62, .3, COPPER_EDGE, .31)


def roofs(m):
    # Rear parapet surrounds the higher north roof.
    t = .35
    for x, y, w, d in ((0, N-t/2, 2*W, t), (W-t/2, (N+IN-t)/2, t, N-IN-t),
                       (-W+t/2, (N+IN-t)/2, t, N-IN-t),
                       ((W+TW)/2-t/2, IN+t/2, W-TW-t, t), (-(W+TW)/2+t/2, IN+t/2, W-TW-t, t)):
        m.box(x, y, HIGH, w, d, .75, BRICK, top=TERRA, bottom=False)
    for sx in (-1, 1):
        m.box(sx*(W+TW)/2-sx*.25, -IN-.15, LOW, W-TW-.5, .3, 1.05, BRICK, top=TERRA, bottom=False)
    # Twin-fan cooler, green-roofed plant room and smaller machinery.
    m.box(-1.0, 8.5, HIGH+.35, 5.4, 2.3, 1.85, STEEL)
    for x in (-2.35, .35):
        m.column(x, 8.5, HIGH+2.2, .95, .24, IRON, 12 if m.detail else 6)
    m.box(6.15, 8.85, HIGH, 2.1, 6.1, 2.2, metal("70777a"), top=metal("45a99c"), bottom=False)
    m.box(-8.4, 7.7, HIGH, 1.6, 3.5, 1.25, STEEL, bottom=False)
    # Pale terrace canopy against the south side of the tower.
    m.box(-.7, -7.55, LOW+2.75, 6.0, 2.7, .16, "e4e2da")
    for x in (-3.5, 2.1):
        m.column(x, -8.7, LOW, .07, 2.75, IRON, 5, cap=False)
    if m.detail:
        for x in (-2.35, .35):
            m.box(x, 8.5, HIGH+2.45, 1.6, .16, .05, STEEL)
            m.box(x, 8.5, HIGH+2.45, .16, 1.6, .05, STEEL)
        m.box(-3.9, 8.5, HIGH, .16, 2.9, 2.5, STEEL, bottom=False)
        for x, y in ((3.2, 7.4), (3.2, 9.4), (8.9, 7.1), (8.9, 9.2), (8.9, 11.1), (-6.2, 11.2), (-3.6, 11.4), (.4, 11.4)):
            m.box(x, y, HIGH, 1.1, .9, .85, STEEL, bottom=False)
        for x, y in ((-8.7, -8.1), (-6.2, -9.5), (6.1, -9.7), (8.6, -8.2), (-7.9, -10.8), (7.8, -11), (3.9, -10.6), (-3.4, -10.8)):
            m.column(x, y, LOW+.7, .42, .06, "ded8cb", 8)
            m.column(x, y, LOW, .05, .7, IRON, 4, cap=False)
        for x in (-9.5, -4.6, 4.6, 9.5):
            m.box(x, -6.1, LOW, .9, .9, .5, TERRA, bottom=False)
            m.dome(x, -6.1, LOW+.5, .55, .95, leaf("6d8b52"), 7, 3)


def build(m):
    # One continuous H-shaped shell, without hidden walls between its parts.
    south = [(-W, -S), (W, -S), (W, -IN), (TW, -IN), (-TW, -IN), (-W, -IN)]
    for a, b in ((south[0], south[1]), (south[1], south[2]), (south[2], south[3]),
                 (south[4], south[5]), (south[5], south[0])):
        m.quad((*a, -1), (*b, -1), (*b, LOW), (*a, LOW), BRICK)
    m.cap([(-W, -S), (W, -S), (W, -IN), (-W, -IN)], LOW, DECK)
    north = [(TW, IN), (W, IN), (W, N), (-W, N), (-W, IN), (-TW, IN)]
    for a, b in zip(north, north[1:]):
        m.quad((*a, -1), (*b, -1), (*b, HIGH), (*a, HIGH), BRICK)
    m.cap([(-W, IN), (W, IN), (W, N), (-W, N)], HIGH, GRAVEL)
    for a, b in (((TW, -IN), (TW, IN)), ((-TW, IN), (-TW, -IN))):
        m.quad((*a, -1), (*b, -1), (*b, LOW), (*a, LOW), BRICK)
    front_facade(m)
    wing_sides(m)
    rear(m)
    loggia(m)
    tower(m)
    roofs(m)
