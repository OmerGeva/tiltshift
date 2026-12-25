"""St. Michael's Church, Mahim. The 1973 gabled hall at the head of the causeway.

Local -Y is the west front, on the street. Local -X is the open north side.
"""
from art import glass, lit, metal, pavers, standing_seam, window

CREAM = "ece0cb"
SHADE = "d9cbb4"
MAROON = "8c4039"
DEEP = "70332e"
WHITE = "f0ebe0"

F = -23.5            # plane of the front wall
BACK = 25.3
WALL = 7.9           # half width of the hall
EAVE = 9.2           # half width over the deep eaves
BAYS = 10

PLACE = dict(
    name="St. Michael's Church, Mahim", at=[72.84083017, 19.04275407], angle=-82.172,
    group="attraction", view=[0, -6, 6.5, 19.85, 63, 109], detail=54,
    replace=[[[-9.21, -25.48], [9.21, -25.48], [9.21, 3.34], [17, 3.34],
              [17, 18.8], [9.21, 18.8], [9.21, 25.48], [-9.21, 25.48]]],
    lot=dict(ground=[[-10.2, -29.5], [10.2, -29.5], [10.2, 2.4], [17.1, 2.4],
                     [17.1, 19.7], [10.2, 19.7], [10.2, 26.4], [-10.2, 26.4]],
             surface="plaza"))


def gable(half, eave, apex, foot=0.):
    """Five points of a gabled outline, seen from the street."""
    return [(-half, foot), (-half, eave), (0, apex), (half, eave), (half, foot)]


def face(m, x0, x1, z0, z1, y, paint):
    """One upright panel that looks at the street."""
    m.quad((x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1), paint)


def band(m, outer, inner, y, paint):
    """Front of a frame between two gabled outlines."""
    for (a, b), (c, d) in zip(zip(outer, outer[1:]), zip(inner, inner[1:])):
        m.quad((a[0], y, a[1]), (c[0], y, c[1]), (d[0], y, d[1]), (b[0], y, b[1]), paint)


def reveal(m, line, y0, y1, paint, outward=True):
    """Edge of a frame, running back from y0 to y1."""
    for a, b in zip(line, line[1:]):
        v = [(a[0], y0, a[1]), (b[0], y0, b[1]), (b[0], y1, b[1]), (a[0], y1, a[1])]
        m.quad(*(v if outward else v[::-1]), paint)


def front(m):
    line0, line1 = gable(8.1, 11.6, 14.8), gable(7.65, 11.22, 14.27)
    line2, recess = gable(7.1, 10.85, 13.75, 3.2), gable(5.25, 11.08, 13.2, 3.2)
    back = F + .95
    band(m, line0, line1, F - .25, MAROON)
    reveal(m, line0, F - .25, back, MAROON)
    reveal(m, line1, F - .25, F, DEEP, False)
    band(m, line1, gable(7.1, 10.85, 13.75), F, CREAM)
    # The back of the raised gable closes the step down to the roof.
    for a, b in zip(line0, line0[1:]):
        m.tri((a[0], back, a[1]), (b[0], back, b[1]), (0, back, 0), SHADE)
    # Inner frame: wide window strips below thin sloping members.
    band(m, line2, recess, F, MAROON)
    reveal(m, recess, F, F + .55, CREAM, False)
    y = F + .55
    face(m, -5.25, 5.25, 3.2, 11.08, y, CREAM)
    m.tri((-5.25, y, 11.08), (5.25, y, 11.08), (0, y, 13.2), CREAM)

    # Louvred stair windows, two groups in each strip.
    for side in (-1, 1):
        x = side*6.17
        for z, h in ((9.72, .82), (9.2, .3), (8.68, .3), (7.3, 1.16), (5.98, .3), (5.46, .3), (4.36, .88)):
            face(m, x-.52, x+.52, z, z+h, F - .03, glass("3c4548"))
            if m.detail and h > .5:
                for i in range(1, 4):
                    m.box(x, F-.05, z+h*i/4, 1.04, .05, .035, SHADE, bottom=False)

    # Tall relief cross with a pale border, lit from behind.
    for w, half, lo, hi, z0, z1, d, paint in (
            (.62, 2.18, 10.0, 11.16, 4.3, 12.66, .5, WHITE), (.45, 2.0, 10.17, 10.99, 4.3, 12.48, .58, MAROON)):
        yc = y - d/2
        m.box(0, yc, z0, 2*w, d, z1-z0, paint, bottom=False)
        for s in (-1, 1):
            m.box(s*(w+half)/2, yc, lo, half-w, d, hi-lo, paint)
    for s in (-1, 1):
        for z0, z1 in ((4.32, 9.96), (11.2, 12.4)):
            face(m, *sorted((s*.64, s*.76)), z0, z1, y-.03, lit("e0261c"))
        face(m, *sorted((s*.76, s*2.1)), 9.86, 9.97, y-.03, lit("e0261c"))

    # Slender blue line that follows the outer frame at night.
    trace = gable(7.88, 11.41, 14.54, .3)
    for a, b in zip(trace, trace[1:]):
        m.beam((a[0], F-.29, a[1]), (b[0], F-.29, b[1]), .032, lit("2f49d8"), 3)


def porch(m):
    # Ground floor: solid ends, maroon piers and dark glazed doors.
    for s in (-1, 1):
        face(m, *sorted((s*5.6, s*7.1)), 0, 3.2, F, CREAM)
        m.quad(*[(s*5.6, *p) for p in ((F, 0), (F+.9, 0), (F+.9, 3.2), (F, 3.2))][::-s], CREAM)
    face(m, -5.6, 5.6, 0, 3.2, F+.9, glass("39403f"))
    for x in (-5.35, -1.85, 1.85, 5.35):
        m.box(x, F+.6, 0, .42, .5, 3.2, MAROON, top=False, bottom=False)
    if m.detail:
        for x in (-4.2, -3, -.62, .62, 3, 4.2):
            m.box(x, F+.84, 0, .09, .1, 3.2, DEEP, top=False, bottom=False)
        m.box(0, F+.82, 2.35, 11, .1, .1, DEEP)
        for x in (-3.6, 0, 3.6):
            face(m, x-.5, x+.5, .2, 2.3, F+.87, window("f2bd7c"))
    # Concrete canopy with a blank fascia panel.
    m.box(0, F-.97, 3.2, 13.2, 1.96, 1.1, CREAM)
    if m.detail:
        face(m, -5.9, 5.9, 3.38, 4.12, F-1.97, WHITE)
        for z in (3.33, 4.13):
            m.box(0, F-1.97, z, 11.9, .05, .05, SHADE)
        for s in (-1, 1):
            m.box(s*5.92, F-1.97, 3.33, .05, .05, .85, SHADE)
    m.box(0, F-.2, 0, 11.2, 2.2, .14, "b9aea0", bottom=False)
    m.light(0, F-1.2, 2.9, 6.5, "ffd6a0")


def pointed(m, s, y, w, z0, z1, spring, out, paint):
    """A pointed upright panel on a long side."""
    x, h = s*(WALL+out), w/2
    v = [(x, y-h, z0), (x, y+h, z0), (x, y+h, spring), (x, y, z1), (x, y-h, spring)]
    if s < 0:
        v = v[::-1]
    for i in (1, 2, 3):
        m.tri(v[0], v[i], v[i+1], paint)


def long_sides(m):
    y0, y1 = F+.9, BACK
    step = (y1-y0-1.4)/BAYS
    for s in (-1, 1):
        v = [(s*WALL, y0, 0), (s*WALL, y1, 0), (s*WALL, y1, 9.6), (s*WALL, y0, 9.6)]
        m.quad(*(v if s > 0 else v[::-1]), CREAM)
        m.box(s*(WALL+EAVE)/2, (y0+y1)/2, 9.55, EAVE-WALL, y1-y0, 1.42, WHITE)
        for i in range(BAYS):
            y = y0+.7+step*(i+.5)
            annex = s > 0 and 2.4 < y < 19.8
            if not annex:
                pointed(m, s, y, 1.62, 4.05, 9.1, 7.95, .06, MAROON)
                hot = (i*7+(s > 0)*3) % 5
                for k, (a, b, c) in enumerate(((4.6, 6.2, 6.199), (6.6, 8.55, 7.8))):
                    on = hot == 1+k or (hot == 4 and k == 0 and i % 2)
                    pointed(m, s, y, .98, a, b, c, .1, window("edb66c") if on else glass("65706d"))
                    if m.detail:
                        m.box(s*(WALL+.12), y, a, .05, .06, b-a, WHITE, bottom=False)
                        m.box(s*(WALL+.12), y, a+(c-a)*.55, .05, .98, .06, WHITE)
                        m.box(s*(WALL+.13), y, a-.1, .2, 1.16, .1, WHITE)
                door = i in (2, 6)
                pointed(m, s, y, 1.5 if door else 1.2, .1 if door else 1.0, 2.75, 2.749, .06,
                        "765447" if door else glass("59645e"))
                if m.detail and not door:
                    m.box(s*(WALL+.09), y, 1, .05, .06, 1.75, WHITE, bottom=False)
        # Continuous sunshade above the ground floor.
        for a, b in ((y0, y1),) if s < 0 else ((y0, 3.3), (18.85, y1)):
            m.box(s*(WALL+.55), (a+b)/2, 3.12, 1.1, b-a, .22, MAROON)


def roof(m):
    y0, y1 = F+.9, BACK
    ridge, edge, drop = 14.42, 8.95, 14.42-.395*8.95
    paint = standing_seam("a9aaa5")
    m.quad((0, y0, ridge), (-edge, y0, drop), (-edge, y1, drop), (0, y1, ridge), paint)
    m.quad((edge, y0, drop), (0, y0, ridge), (0, y1, ridge), (edge, y1, drop), paint)
    if m.detail:
        m.box(0, (y0+y1)/2, ridge-.05, .5, y1-y0, .14, metal("8d8f8b"), bottom=False)
    # Plain east gable behind the altar.
    e = [(WALL, y1, 0), (-WALL, y1, 0), (-WALL, y1, 11.3), (0, y1, ridge), (WALL, y1, 11.3)]
    for i in (1, 2, 3):
        m.tri(e[0], e[i], e[i+1], CREAM)
    for s in (-1, 1):
        v = [(s*WALL, y1, 10.9), (s*edge, y1, drop), (s*WALL, y1, 11.3)]
        m.tri(*(v if s < 0 else v[::-1]), CREAM)

    # Roof cross on the street gable.
    y = F+.3
    m.box(0, y, 14.6, .55, .55, .35, MAROON, bottom=False)
    m.box(0, y, 14.9, .24, .24, 2.75, MAROON, bottom=False)
    m.box(0, y, 16.62, 1.5, .24, .24, MAROON)
    for dy in (-.14, .14):
        m.beam((0, y+dy, 15), (0, y+dy, 17.55), .035, lit("e0261c"), 3)
        m.beam((-.68, y+dy, 16.74), (.68, y+dy, 16.74), .035, lit("e0261c"), 3)


def annex(m):
    """Two-storey side wing with the gallery, open to the hall near the altar."""
    x0, x1, y0, y1, h = WALL, 17., 3.34, 18.8, 8.7
    m.box((x0+x1)/2, (y0+y1)/2, 0, x1-x0, y1-y0, h, CREAM, top="b5b0a5", bottom=False)
    for x, y, w, d in (((x0+x1)/2, y0+.11, x1-x0, .22), ((x0+x1)/2, y1-.11, x1-x0, .22),
                       (x1-.11, (y0+y1)/2, .22, y1-y0-.44)):
        m.box(x, y, h, w, d, .5, WHITE, bottom=False)
    for j, wall in enumerate((m.wall((x0, y0), (x1, y0)), m.wall((x1, y1), (x0, y1)))):
        for i in range(3):
            s = 2.35+i*2.55
            for k, z in enumerate((1.05, 5.1)):
                wall.panel(s, z, 1.55, 1.75, window("e8bd80") if (i+2*k+j) % 5 == 1 else glass("66706c"), .04)
                if m.detail:
                    wall.box(s, z-.1, 1.7, .16, .1, WHITE, .06)
                    wall.panel(s, z, .06, 1.75, WHITE, .06)


def forecourt(m):
    m.box(0, -26.4, 0, 18.4, 5.6, .06, pavers("b8a797"), bottom=False)
    # Low railing with a wide opening in front of the doors.
    for a, b in ((-9.1, -2.4), (2.4, 9.1)):
        n = 28 if m.detail else 4
        for z in (.35, 1.2):
            m.box((a+b)/2, -29.1, z, b-a, .06, .06, metal("c3ad83"))
        for i in range(n+1):
            m.box(a+(b-a)*i/n, -29.1, .06, .045, .045, 1.3, metal("c3ad83"), bottom=False)
        for x in (a, b):
            m.box(x, -29.1, 0, .3, .3, 1.6, SHADE, bottom=False)


def build(m):
    front(m)
    porch(m)
    long_sides(m)
    roof(m)
    annex(m)
    forecourt(m)
