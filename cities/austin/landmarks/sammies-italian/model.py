"""Sammie’s Italian, the former Hut’s Hamburgers · Austin, Texas.

Local +X follows West Sixth Street toward downtown and +Y faces the street.
Wall positions follow the city outline. Roof levels follow the lidar tiers.
"""
from math import cos, pi, sin
from art import circle, glass, lit, metal, rectangle, warm
from details import cafe, planter

PLACE = {'name': 'Sammie’s Italian',
         'at': [-97.7511546, 30.2702463],
         'angle': -23.85,
         'group': 'attraction',
         'view': [0, 3, 2.5, 20.7, 54, 267],
         'detail': 52,
         'anchor': [0, 3, 7.4],
         'replace': [[0, 0, 3, 3]]}

F = .75       # dining room floor over the smoothed map terrain
BASE = -2.6   # the lot falls toward Shoal Creek

RED, DEEP, SCORE = "c9413f", "97282d", "b23736"
ROOF, COPING = "e6e0d5", "a83034"
CREAM, TEAL = "f3e3c6", "4f9b91"
STEEL = metal("8f979a")
DARK = glass("2f3a3f")
ROOM = warm("5b3d2c")


def parapet(m, a, b, z, top, thick=.24):
    """A low wall on the roof edge with a slim painted cap."""
    w = m.wall(a, b)
    w.box(w.length/2, z, w.length, thick, top-z-.09, RED, -thick/2)
    w.box(w.length/2, top-.09, w.length+.05, thick+.1, .09, COPING, -thick/2)


def awning(m, w, s, z, width, depth=.95, fall=.5):
    """Striped canvas. The distant version uses the average of both stripes."""
    n = max(3, round(width/.24)) | 1 if m.detail else 1
    for j in range(n):
        a, b = s+width*(j/n-.5), s+width*((j+1)/n-.5)
        paint = ("cc3b3c" if j % 2 == 0 else CREAM) if m.detail else "dc8778"
        p, q = w.pt(a, z-fall, depth), w.pt(b, z-fall, depth)
        m.quad(p, q, w.pt(b, z, .05), w.pt(a, z, .05), paint)
        m.quad(w.pt(a, z-fall-.2, depth), w.pt(b, z-fall-.2, depth), q, p, paint)
    for x in (s-width/2, s+width/2):
        ends = w.pt(x, z, .05), w.pt(x, z-fall, depth), w.pt(x, z-fall, .05)
        m.tri(*ends, "cc3b3c")
        m.tri(*ends[::-1], "cc3b3c")


def opening(m, w, s, width, on, *, sill=.85, head=2.2, shade=True, cafe_curtain=False):
    """Timber framed window. Lit rooms stay the same at both scales."""
    z, h = F+sill, head-sill
    w.panel(s, z-.09, width+.2, h+.18, DEEP, .035)
    w.panel(s, z, width, h, ROOM if on else DARK, .07)
    if cafe_curtain:
        w.panel(s, z, width, h*.42, TEAL, .085)
    if m.detail:
        w.panel(s, z, .06, h, DEEP, .1)
        w.box(s, z-.13, width+.3, .14, .07, DEEP, .07)
    if shade:
        awning(m, w, s, F+head+.38, width+.35)


def door(m, w, s, width=1.7, on=False):
    w.panel(s, F, width+.24, 2.3, DEEP, .035)
    for side in (-1, 1):
        w.panel(s+side*width/4, F+.12, width/2-.1, 2.02, RED, .07)
        w.panel(s+side*width/4, F+.85, width/2-.32, 1.05, ROOM if on else DARK, .095)
        if m.detail:
            w.box(s+side*.1, F+.8, .05, .08, .5, metal("d8c27e"), .13)


def unit(m, x, y, z, w, d, h):
    """Packaged roof equipment, kept as a plain box at a distance."""
    m.box(x, y, z, w, d, h, "a9aca8", bottom=False)
    if m.detail:
        m.box(x, y, z+h*.3, w+.05, d+.05, h*.34, "7c8280", bottom=False, top=False)
        m.column(x, y, z+h, min(w, d)*.34, .07, "59605f", 12)


def sign(m):
    """Double-faced pole sign over the pavement. Its panel is left blank."""
    x, y = -4.6, 8.05
    m.column(x, y, BASE, .13, 6+F-BASE, DEEP, 10)
    m.beam((x-.85, y, F+5.85), (x, y, F+5.45), .07, DEEP, 6)
    # The panel starts beside the pole and reaches out toward the traffic.
    m.box(x, y+1.68, F+3.25, .34, 3.0, 1.55, "762333")
    for side in (-1, 1):
        u = x+side*.19
        for z in (3.38, 4.62):
            m.box(u, y+1.68, F+z, .035, 2.72, .05, lit("ffb765"))
        for v in (.34, 3.02):
            m.box(u, y+v, F+3.38, .035, .05, 1.29, lit("ffb765"))
    # Green arrow above the panel, pointing back to the entrance.
    m.beam((x, y+1.25, F+5.42), (x, y+.72, F+5.12), .13, lit("54dc91"), 6)
    m.beam((x, y+.72, F+5.12), (x, y+.3, F+4.86), .3, lit("54dc91"), 6, .02)
    m.light(x, y+1.7, F+3.9, 5, "ff9a5c")


def build(m):
    # Main dining room of 1954, west.
    west = [(-9.2, -7.15), (-3.5, -7.15), (-3.5, 7), (-9.2, 7)]
    m.prism(west, BASE, F+3.35, RED, ROOF)
    for i, top in ((0, 3.72), (2, 3.75), (3, 3.55)):
        parapet(m, west[i], west[(i+1) % 4], F+3.35, F+top)

    # The 1939 drive-in with its rounded bay toward the street.
    n = 16 if m.detail else 10
    bay = [(-1.6+2.02*cos(pi*i/n), 7.28+2.02*sin(pi*i/n)) for i in range(n+1)]
    old = [(-3.5, -3.3), (1.3, -3.3), (1.3, 7), (.42, 7)]+bay+[(-3.62, 7), (-3.5, 7)]
    m.prism(old, BASE, F+3.5, RED, ROOF)
    parapet(m, (-3.5, -3.3), (1.3, -3.3), F+3.5, F+3.78)
    for a, b in zip([(.42, 7)]+bay, bay+[(-3.62, 7)]):
        parapet(m, a, b, F+3.5, F+3.9)
    parapet(m, (-3.5, 7), (-3.5, -3.3), F+3.5, F+3.72)

    # Kitchen tier behind and the taller entry corner in front.
    m.prism([(-3.5, -6.5), (3.4, -6.5), (3.4, -3.3), (-3.5, -3.3)], BASE, F+2.72, RED, ROOF)
    entry = [(1.3, -3.3), (4.9, -3.3), (4.9, 5.1), (3.8, 5.1), (3.8, 7), (1.3, 7)]
    m.prism(entry, BASE, F+2.9, RED, ROOF)
    parapet(m, (4.9, 2.4), (4.9, 5.1), F+2.9, F+3.85)
    parapet(m, (4.9, 5.1), (3.8, 5.1), F+2.9, F+3.85)
    parapet(m, (3.8, 5.1), (3.8, 7), F+2.9, F+3.85)
    parapet(m, (3.8, 7), (.42, 7), F+2.9, F+3.85)

    # East dining room of 1947. The street end is a step lower.
    east = [(3.4, -7.4), (9.7, -7.4), (9.7, 2.6), (4.9, 2.6), (4.9, -3.3), (3.4, -3.3)]
    m.prism(east, BASE, F+3.12, RED, ROOF)
    front = [(4.9, 2.6), (9.7, 2.6), (9.7, 5.3), (4.9, 5.3)]
    m.prism(front, BASE, F+2.7, RED, ROOF)
    parapet(m, (3.4, -7.4), (9.7, -7.4), F+3.12, F+3.3)
    parapet(m, (9.7, -7.4), (9.7, 2.6), F+3.12, F+3.3)
    m.box(7.3, 5.33, F+2.56, 4.8, .2, .17, COPING)
    m.box(10.55, -3.95, BASE, 1.7, 3.3, F+2.7-BASE, RED, top=ROOF)

    # Rounded pylon and the flat canopy that turns the entry corner.
    fin = [(2.75+.52*cos(pi*i/6), 5.62+.52*sin(pi*i/6)) for i in range(7)]
    fin += [(2.23, 4.2), (3.27, 4.2)]
    m.prism(fin, F+2.9, F+5.7, RED, COPING)
    for z in (4.75, 5.05, 5.35):
        m.column(2.75, 5.66, F+z, .68, .1, COPING, 14 if m.detail else 8)
    slab = [(.45, 6.9), (3.7, 6.9), (3.7, 5.15), (4.75, 5.15), (4.75, 7.45),
            (4.3, 7.9), (.45, 7.9)]
    m.prism(slab, F+2.42, F+2.7, COPING, ROOF, bottom=True)

    # Street openings, counted east to west along each wall.
    w = m.wall((3.8, 7), (.42, 7))
    door(m, w, 1.75, on=True)
    side = m.wall((3.8, 5.1), (3.8, 7))
    side.panel(.95, F+.85, .95, 1.3, DARK, .07)
    w = m.wall((9.7, 5.3), (4.9, 5.3))
    opening(m, w, 1.62, 2.1, True, sill=.65, head=2.1, cafe_curtain=True)
    door(m, w, 3.75, 1.05)
    awning(m, w, 3.75, F+2.5, 1.5)
    for t, on in ((.24, True), (.5, False), (.76, True)):
        a = pi*t
        x, y = -1.6+2.02*cos(a), 7.28+2.02*sin(a)
        dx, dy = -sin(a)*.6, cos(a)*.6
        opening(m, m.wall((x-dx, y-dy), (x+dx, y+dy)), .6, .96, on, head=2.05)
    w = m.wall((-3.62, 7), (-9.2, 7))
    opening(m, w, 1.6, 1.65, False)
    opening(m, w, 4.0, 1.65, True)

    # Side and yard openings are interpretations of the restaurant layout.
    w = m.wall((9.7, -2.2), (9.7, 5.3))
    opening(m, w, 1.5, 1.35, False, shade=False)
    opening(m, w, 3.6, 1.35, True, shade=False)
    opening(m, w, 6.2, 1.35, False, shade=False)
    w = m.wall((-9.2, 7), (-9.2, -7.15))
    for j, on in enumerate((False, True, False, False)):
        opening(m, w, 2.2+3.2*j, 1.5, on, shade=False)
    w = m.wall((-3.5, -6.5), (3.4, -6.5))
    w.panel(1.5, F, 1.05, 2.15, DEEP, .05)
    w.panel(4.6, F+1.1, 1.3, .8, DARK, .05)

    # Roof plant. Positions are approximate.
    unit(m, -4.7, -1.1, F+3.35, 1.15, 2.1, .8)
    unit(m, -.9, -1.5, F+3.5, 1.6, 1.35, .85)
    unit(m, .9, -5.1, F+2.72, 1.5, 1.3, 1.05)
    unit(m, 5.9, -4.6, F+3.12, 1.05, 1.05, .45)
    unit(m, 7.7, -4.3, F+3.12, 1.05, 1.05, .45)
    for x, y in ((4.3, .4), (5.9, .1), (6.2, -1.5)):
        m.column(x, y, F+(2.9 if x < 4.9 else 3.12), .24, .5, STEEL, 8 if m.detail else 5)

    sign(m)
    m.light(2.1, 8.1, F+2.3, 4.5, "ffc27a")
    m.light(7.3, 6.4, F+2.1, 4.5, "ffc27a")

    # Small dining terrace in the angle between the entry and east room.
    with m.drape():
        m.cap([(4.95, 5.45), (9.7, 5.45), (9.7, 8.35), (4.95, 8.35)], .07, "a8604e")
        for x, y, a, b in ((7.32, 8.4, 4.9, .16), (9.75, 6.95, .16, 2.75)):
            m.box(x, y, 0, a, b, .8, RED, top=COPING, bottom=False)
        if m.detail:
            for x in (6.1, 8.45):
                cafe(m, x, 7.0, .08, umbrella=None, angle=.5, chair="343638")
            for x in (5.35, 7.3, 9.3):
                planter(m, x, 7.95, .07, .36, "6d2a2c", "4f8748")
