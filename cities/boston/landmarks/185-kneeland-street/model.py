"""185 Kneeland Street, the cast-concrete former Wang Laboratories office.

Five bays by three. A tall arcade carries six floors of paired windows and a
row of semicircular lunettes. The outline, roof, parapet and penthouse follow
the Boston 3D survey. Openings and joints are original estimates by eye.
Local -Y is the long front facing the expressway ramps, +Y the entrance.
"""
from math import cos, sin, pi
from zlib import crc32
import numpy as np
import mapbox_earcut as earcut
from art import glass, window, warm

PLACE = dict(name="185 Kneeland Street", at=[-71.0578005, 42.3487517], angle=-16.6,
             group="tower", view=[0, 0, 25, 18.2, 58, 146], detail=52,
             replace=[[0, 0, 12, 10]])

# Survey, metres above local ground.
W, D = 39.8, 24.45
ROOF, PARAPET, HOUSE, TOWER = 47.7, 49.2, 53.4, 54.7
RING = [(-W/2, -D/2), (W/2, -D/2), (W/2, D/2), (-W/2, D/2)]
PENTHOUSE = [(-17.2, -9.4), (-3.25, -9.4), (-3.25, 3.07), (3.98, 3.07), (3.98, 9.45), (-17.2, 9.45)]

# Estimates from photographs.
SPRING, ARCH = 9.35, 3.05          # arcade springing and radius
FLOOR0, PITCH = 15.0, 4.55         # first of six window rows
SILL, LUNETTE = 42.55, 3.05        # top-floor half circles
PANE_W, PANE_H = 2.5, 2.95

STONE = "c4c0b5"
REVEAL = "a9a59b"
TRIM = "cfcbc0"
JOINT = "a8a499"
DARK = glass("343b40")
UPPER = glass("46525a")
PANEL = "302f2f"
FRAME = "2b2a29"
LIT = window("59574f")
MEMBRANE = "c9cac6"
STEEL = "7d8486"


def occupied(side, floor, i):
    return crc32(f"kneeland/{side}/{floor}/{i}".encode()) % 100 < 21


def half_circle(s, z, r, n):
    """Counterclockwise from the right springing point to the left."""
    return [(s+r*cos(pi*i/n), z+r*sin(pi*i/n)) for i in range(n+1)]


def flat(m, wall, ring, tint, out, holes=()):
    """A single vertical surface, drawn in the plane of a wall."""
    pts = ring + [p for h in holes for p in h]
    ends = np.cumsum([len(ring)]+[len(h) for h in holes], dtype=np.uint32)
    where = [wall.pt(s, z, out) for s, z in pts]
    for a, b, c in earcut.triangulate_float64(np.array(pts, dtype=np.float64), ends).reshape(-1, 3):
        (x0, y0), (x1, y1), (x2, y2) = pts[a], pts[b], pts[c]
        if (x1-x0)*(y2-y0)-(y1-y0)*(x2-x0) < 0:
            b, c = c, b
        m.tri(where[a], where[b], where[c], tint)


def reveal(m, wall, ring, depth, tint):
    """Inner faces of an opening, looking towards its middle."""
    for (s, z), (t, y) in zip(ring, ring[1:]+ring[:1]):
        m.quad(wall.pt(s, z, 0), wall.pt(s, z, -depth), wall.pt(t, y, -depth), wall.pt(t, y, 0), tint)


def bar(m, wall, s, z, w, h, out, tint=FRAME):
    wall.panel(s, z, w, h, tint, out)


def archivolt(m, wall, s, z, r, n):
    """A shallow raised ring around an arch."""
    a, b = half_circle(s, z, r+.12, n), half_circle(s, z, r+.52, n)
    for i in range(n):
        p, q, t, u = a[i], b[i], b[i+1], a[i+1]
        m.quad(wall.pt(*p, .1), wall.pt(*q, .1), wall.pt(*t, .1), wall.pt(*u, .1), TRIM)
        m.quad(wall.pt(*q, .1), wall.pt(*q, 0), wall.pt(*t, 0), wall.pt(*t, .1), TRIM)
        m.quad(wall.pt(*u, .1), wall.pt(*u, 0), wall.pt(*p, 0), wall.pt(*p, .1), REVEAL)


def pane(m, wall, side, floor, i, s, z, out):
    """Upper light over a dark panel, about a third of the opening."""
    h = PANE_H*.34
    wall.panel(s, z, PANE_W, h, PANEL, out)
    wall.panel(s, z+h, PANE_W, PANE_H-h, LIT if occupied(side, floor, i) else UPPER, out)
    if m.detail:
        bar(m, wall, s, z+h, .08, PANE_H-h, out+.05)


def lunette(m, wall, side, s, out, n):
    flat(m, wall, half_circle(s, SILL, LUNETTE, n), DARK, out)
    # Keep single lit panes inside the frame at both scales.
    for j, u in enumerate((-1.53, -.51, .51, 1.53)):
        if occupied(side, 9, round(s*10)+j):
            wall.panel(s+u, SILL+.12, .92, 1.2, LIT, out+.03)
    if m.detail:
        for u in (-2.04, -1.02, 0, 1.02, 2.04):
            bar(m, wall, s+u, SILL, .08, (LUNETTE**2-u*u)**.5, out+.06)
        bar(m, wall, s, SILL+1.4, 2*(LUNETTE**2-1.4**2)**.5, .08, out+.06)


def arcade(m, wall, side, i, count, s, out, n):
    entry = side == 2 and i == count//2
    flat(m, wall, [(s-ARCH, 0), (s+ARCH, 0)]+half_circle(s, SPRING, ARCH, n), DARK, out)
    # The solid band separates street level from two floors of offices.
    bar(m, wall, s, 3.55, 2*ARCH, 1.35, out+.03, PANEL)
    for level, z in ((1, 5.05), (2, 8.45)):
        for j, u in enumerate((-2.29, -.765, .765, 2.29)):
            if occupied(side, level, 10*i+j):
                bar(m, wall, s+u, z, 1.36, 1.55, out+.03, LIT)
    if entry:
        bar(m, wall, s, .12, 3.7, 2.75, out+.04, warm("665a49"))
    elif side == 3 and i == 1:
        bar(m, wall, s, .05, 3.6, 3.1, out+.04, "6d7170")
    if not m.detail:
        return
    for u in (-1.53, 0, 1.53):
        bar(m, wall, s+u, 4.9, .1, SPRING-4.9+(ARCH**2-u*u)**.5, out+.07)
        if not (side == 3 and i == 1):
            bar(m, wall, s+u, 0, .1, 3.55, out+.07)
    for z in (6.75, 8.25, 10.15):
        half = ARCH if z < SPRING else (ARCH**2-(z-SPRING)**2)**.5
        bar(m, wall, s, z, 2*half, .1, out+.07)
    if side != 2:
        bar(m, wall, s, 0, 2*ARCH, .5, out+.09, REVEAL)
    if entry:
        # Glass entrance canopy on slim steel ribs. The sign is left out.
        wall.box(s, 3.6, 7.0, 2.3, .09, glass("7fa5a2"), out=1.25)
        for k in range(6):
            wall.box(s-3.1+k*1.24, 3.33, .13, 2.2, .25, "514b43", out=1.2)


def facade(m, wall, side, bays):
    bay = wall.length/bays
    n = 14 if m.detail else 8
    centres = [bay*(i+.5) for i in range(bays)]
    depth, deep = (.38, .85) if m.detail else (0, 0)
    arches = [[(s+ARCH, -.02), *half_circle(s, SPRING, ARCH, n), (s-ARCH, -.02)] for s in centres]
    lunes = [half_circle(s, SILL, LUNETTE, n) for s in centres]
    boxes = []
    for f in range(6):
        for i, s in enumerate(centres):
            for j in (0, 1):
                c = s+(j-.5)*bay*.485
                boxes.append((f, 2*i+j, c, FLOOR0+f*PITCH))
    holes = [[(c-PANE_W/2, z), (c+PANE_W/2, z), (c+PANE_W/2, z+PANE_H), (c-PANE_W/2, z+PANE_H)]
             for _, _, c, z in boxes]
    outline = [(0, -1.2), (wall.length, -1.2), (wall.length, PARAPET), (0, PARAPET)]
    flat(m, wall, outline, STONE, 0, arches+lunes+holes)
    for f, i, c, z in boxes:
        pane(m, wall, side, f+3, i, c, z, -depth)
    for i, s in enumerate(centres):
        arcade(m, wall, side, i, bays, s, -deep, n)
        lunette(m, wall, side, s, -depth, n)
    if not m.detail:
        return
    for ring in holes+lunes:
        reveal(m, wall, ring, depth, REVEAL)
    for ring in arches:
        reveal(m, wall, ring, deep, REVEAL)
    for s in centres:
        archivolt(m, wall, s, SPRING, ARCH, n)
        archivolt(m, wall, s, SILL, LUNETTE, n)
    # Panel joints at bay lines and floors, broken around the openings.
    for i in range(1, bays):
        wall.panel(i*bay, 14.35, .1, SILL-14.35-.7, JOINT, .02)
    for f in range(1, 6):
        wall.panel(wall.length/2, FLOOR0+f*PITCH-.82, wall.length, .1, JOINT, .035)


def ring_wall(m, outer, inner, z, top, tint):
    """Inside face and coping of a parapet. The facade owns the outside."""
    m.sides(inner[::-1], z, inner[::-1], top, tint)
    for i in range(4):
        j = (i+1) % 4
        m.quad((*outer[i], top), (*outer[j], top), (*inner[j], top), (*inner[i], top), TRIM)


def roof(m):
    t = .39
    inner = [(-W/2+t, -D/2+t), (W/2-t, -D/2+t), (W/2-t, D/2-t), (-W/2+t, D/2-t)]
    ring_wall(m, RING, inner, ROOF, PARAPET, REVEAL)
    m.cap(inner, ROOF, MEMBRANE)
    m.prism(PENTHOUSE, ROOF, HOUSE, "bbb7ad", MEMBRANE)
    # Cooling tower on a steel frame, over the notch in the penthouse.
    cx, cy, w, d = 8.0, -.13, 3.42, 5.78
    m.box(cx, cy, ROOF+2.2, w, d, TOWER-ROOF-2.2, STEEL, top="6f7678")
    if not m.detail:
        return
    for x in (cx-w/2+.15, cx+w/2-.15):
        for y in (cy-d/2+.15, cy, cy+d/2-.15):
            m.box(x, y, ROOF, .2, .2, 2.2, "747b7d", top=False, bottom=False)
    for y in (cy-1.42, cy+1.42):
        m.column(cx, y, TOWER, 1.24, .4, "858c8e", 16, cap="33393b")
        for a in (0, pi/3, 2*pi/3):
            m.box(cx, y, TOWER+.42, 2.1, .17, .05, "a4abac", a, bottom=False)
    for k in range(4):
        z = ROOF+2.9+k*.95
        m.box(cx, cy, z, w+.1, d+.1, .1, "6b7274", bottom=False)
    # Pipe runs from the penthouse to the tower.
    for y in (-2.4, -1.75, -1.1, -.45):
        m.beam((-3.25, y, ROOF+3.1), (cx-w/2, y, ROOF+3.1), .13, "b9bebc", 6)
    for x in (-1, 2.2, 5):
        m.box(x, -1.42, ROOF, .16, 2.5, 2.93, "7a8183", top=False, bottom=False)
    # Penthouse equipment, close to the north edge in the overhead view.
    m.box(-9.4, 4.8, HOUSE, 1.0, 2.5, 1.35, "a5aaa7")
    m.box(-7.1, 4.2, HOUSE, 3.2, .9, .3, "a9aca7")
    m.box(-3.9, 4.0, HOUSE, 1.7, .9, .3, "a9aca7")
    for x in (-12.1, -10.9):
        m.column(x, 5.0, HOUSE, .42, .65, "81888a", 10, cap="4d5355")
    m.box(-14.4, -4.3, HOUSE, .9, 1.2, .6, "a7aaa4")
    # Pale walkway pads and small vents on the lower roof.
    pads = [(13.2, .2, .7, 14), (10.35, -6.45, 5.0, .7), (16.8, .2, .7, 14), (15, 7.55, 2.9, .7),
            (15, -7.15, 2.9, .7), (3.6, -7.2, 7, .7)]
    for x, y, a, b in pads:
        m.box(x, y, ROOF, a, b, .06, "b2b3ad", bottom=False)
    for x, y in ((9.5, 7.8), (.2, -5.2), (3.1, -5.4), (18.2, 1.5)):
        m.box(x, y, ROOF, .8, .8, .75, "a1a6a4", bottom=False)


def build(m):
    for side, wall in enumerate(m.walls(RING)):
        facade(m, wall, side, 3 if side % 2 else 5)
        # Continuous courses above the arcade and at the coping.
        for z, h, out in ((13.65, .3, .16), (47.0, .28, .12)) if m.detail else ():
            wall.box(wall.length/2, z, wall.length+2*out, out, h, TRIM, out=out/2)
    roof(m)
