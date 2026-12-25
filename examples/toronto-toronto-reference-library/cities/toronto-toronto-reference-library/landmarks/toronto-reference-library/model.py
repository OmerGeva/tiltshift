"""Toronto Reference Library. Asquith Avenue is on the negative Y side, Yonge Street on negative X.

Plan lines come from the City of Toronto massing survey. Diagonal lines are
written as x + y = k. Intermediate levels are estimates.
"""
from math import pi, hypot
from art import brick, glass, metal, warm, leaf, circle, edges, standing_seam

PLACE = dict(
    name="Toronto Reference Library",
    at=[-79.3867323, 43.6718383],
    angle=16.5,
    group="attraction",
    view=[4, 0, 13, 17.9, 54, 215],
    replace=[[(-42.9, -38.6), (53.8, -38.3), (56, -17.8), (57.2, -4), (55.9, 33.4), (54.8, 38),
              (-7.2, 40.4), (-15.4, 40.6), (-20, 44.4), (-27, 46.3), (-34, 44.4), (-38.3, 40.6), (-42.9, 40.4)]],
    lot=dict(
        ground=[(-44, -39.8), (55.2, -39.6), (58.4, -5), (57, 39.2), (-6, 41.6), (-14.6, 42),
                (-20, 45.6), (-27, 47.5), (-34, 45.6), (-39, 41.8), (-44, 41.6)],
        surface="plaza",
    ),
)

BRICK = brick("ad6a4f")
BASE = brick("7d4b3b")
COPING = "6f6259"
GRAVEL = "aaa295"
BALLAST = "8b6a55"
BRONZE = standing_seam("9a8c78")
LOUVER = "4a3a33"
PALE = metal("c9ced0")
PANE = glass("4f6e80")
SLOPE = glass("5f8090")
DARK = glass("2e3c46")
LIT = warm("8b9596")
COLUMN = "c9c1b2"


def occupied(i, j, share=4):
    """A fixed, irregular choice of lit rooms."""
    h = (i*374761393 + j*668265263 + 91) & 0xffffffff
    h = ((h ^ (h >> 13))*1274126177) & 0xffffffff
    return (h >> 16) % share == 0


def slab(m, a, b, base, za, zb, thick, paint):
    """An upright wall from A to B, extended to its left, with a sloped coping."""
    length = hypot(b[0]-a[0], b[1]-a[1])
    nx, ny = -(b[1]-a[1])/length*thick, (b[0]-a[0])/length*thick
    c, d = (b[0]+nx, b[1]+ny), (a[0]+nx, a[1]+ny)
    m.quad((*a, base), (*b, base), (*b, zb), (*a, za), paint)
    m.quad((*c, base), (*d, base), (*d, za), (*c, zb), paint)
    m.quad((*b, base), (*c, base), (*c, zb), (*b, zb), paint)
    m.quad((*d, base), (*a, base), (*a, za), (*d, za), paint)
    m.quad((*a, za), (*b, zb), (*c, zb), (*d, za), COPING)


def rim(m, ring, z, paint=COPING, r=.22):
    if m.detail:
        m.edge(ring, z, r, paint, 4)


def ribbon(m, a, b, z, h, seed, bay=3.0):
    """Upright glazing. Rooms are lit one bay at a time at both detail levels."""
    # Both ends stop inside the thickness of the sloping brick walls.
    w = m.wall(a, b)
    w = m.wall(w.xy(.45), w.xy(w.length-.45))
    w.panel(w.length/2, z, w.length, h, PANE, .14)
    n = max(1, round(w.length/bay))
    for i in range(n):
        s = w.length*(i+.5)/n
        if occupied(i, seed):
            w.panel(s, z+.2, w.length/n-.25, h-.4, LIT, .2)
        if m.detail and i:
            w.panel(w.length*i/n, z, .13, h, COPING, .25)
    if m.detail:
        w.panel(w.length/2, z+h-.18, w.length, .18, COPING, .27)


def incline(m, a, b, c, d, paint, ribs=0, tint=PALE):
    """Sloping strip: A-B is the low edge and D-C the high edge."""
    m.quad(a, b, c, d, paint)
    if m.detail:
        for i in range(1, ribs):
            t = i/ribs
            p = tuple(x+(y-x)*t for x, y in zip(a, b))
            q = tuple(x+(y-x)*t for x, y in zip(d, c))
            m.beam((p[0], p[1], p[2]+.05), (q[0], q[1], q[2]+.05), .07, tint, 3)


def slits(m, w, start, count, z, h, seed, pitch=1.55, width=.8):
    """Deep vertical windows in projecting metal frames."""
    for i in range(count):
        s = start+i*pitch
        if m.detail:
            w.box(s, z-.12, width+.26, .34, h+.24, COPING, .1)
        w.panel(s, z, width, h, LIT if occupied(i, seed, 5) else DARK, .3)


def lower_block(m):
    ring = [(-30.6, -38.3), (35.7, -38.3), (35.7, -28), (5, -28), (-32.5, 9.7),
            (-32.5, 40.4), (-42.8, 40.4), (-42.8, -26), (-31.6, -26)]
    m.prism(ring, 4.3, 13.7, BRICK, cap=GRAVEL, bottom=True)
    # Planted roofs behind the parapets.
    m.box(-38.3, -14.5, 13.7, 7.4, 21, .16, leaf("7d8450"), bottom=False)
    m.box(-40.7, 19, 13.7, 3.2, 41, .16, leaf("6f7a49"), bottom=False)
    m.box(-18.6, -34, 13.7, 17.5, 7, .16, leaf("8c8a55"), bottom=False)
    m.box(12.5, -36, 13.7, 42, 3, .16, leaf("978a58"), bottom=False)
    for a, b in (((-42.5, 40.2), (-42.5, -26)), ((-30.4, -38), (35.7, -38))):
        slab(m, a, b, 13.7, 14.3, 14.3, .45, BRICK)
    # Upper reading room slots facing Yonge and Asquith.
    west, south = m.wall((-42.8, 40.4), (-42.8, -26)), m.wall((-30.6, -38.3), (53.8, -38.3))
    slits(m, west, 41, 10, 7.2, 3.9, 1, 1.75)
    for s, seed in ((7, 2), (20, 4)):
        slits(m, west, s, 4, 9.6, 1.6, seed)
        slits(m, west, s, 4, 6.6, 1.6, seed+1)
    for i, s in enumerate((13, 19.5, 33, 42, 51)):
        slits(m, south, s, 3, 7.2, 3.9, i+3)
    if m.detail:
        m.wall((-42.8, 40.4), (-42.8, -26)).panel(33.2, 4.35, 66.4, .55, COPING, .06)
        south.panel(33.15, 4.35, 66.3, .55, COPING, .06)


def second_stage(m):
    m.prism([(-38.3, -1.9), (-33.7, -6.5), (-32.8, -6.5), (-32.8, 40.4), (-38.3, 40.4)],
            13.7, 18.8, BRICK, cap=BALLAST)
    m.prism([(-6.6, -33.7), (25.6, -33.7), (25.6, -28.5), (-11.2, -28.5), (-11.2, -29.1)],
            13.7, 18.8, BRICK, cap=BALLAST)
    rim(m, [(-38.1, -1.8), (-33.8, -6.1), (-33.8, 40.2), (-38.1, 40.2)], 18.85)
    rim(m, [(-6.5, -33.5), (25.6, -33.5), (25.6, -29.3), (-10.7, -29.3)], 18.85)


CORE = [(-33.7, 9.7), (5.1, -29.1), (21.1, -29.1), (25.6, -33.7), (35.7, -33.7),
        (35.7, -2.5), (-7.2, 40.4), (-33.7, 40.4)]


def core(m):
    m.prism(CORE, 0, 28.5, BRICK, cap=GRAVEL)
    rim(m, CORE, 28.55, r=.3)
    south = m.wall((25.6, -33.7), (35.7, -33.7))
    slits(m, south, 3.5, 3, 22.5, 1.7, 3)
    north = m.wall((-7.2, 40.4), (-33.7, 40.4))
    for z in (8, 14):
        slits(m, north, 8, 5, z, 2.7, int(z))
    if m.detail:
        north.panel(13, 25.2, 26, .5, "8d4d38", .05)
        m.wall((-33.7, 40.4), (-33.7, 9.7)).panel(15.3, 25.2, 30.7, .5, "8d4d38", .05)


def terraces(m):
    # Yonge and Asquith corner. The metal eave, then three glass steps.
    west, south = -33.7, -29.1

    def sw(k, z):
        return (west, k-west, z), (k-south, south, z)

    a, b = sw(-28.8, 26.5)
    d, c = sw(-24, 28.5)
    incline(m, a, b, c, d, BRONZE)
    for i, (k, z) in enumerate(((-28.8, 26.5), (-38.2, 22.5), (-47.6, 18.5))):
        p, q = sw(k, 0)
        ribbon(m, p[:2], q[:2], z-2.5, 2.5, i+1)
        a, b = sw(k-4.7, z-4)
        d, c = sw(k, z-2.5)
        incline(m, a, b, c, d, SLOPE, round(hypot(b[0]-a[0], b[1]-a[1])/3))
        e, f = sw(k-9.4 if i < 2 else -56.6, z-4)
        m.quad(e, f, b, a, BALLAST)
    e, f = sw(-56.6, 14.5)
    m.quad((*e[:2], 13.7), (*f[:2], 13.7), f, e, BRICK)
    slab(m, (west, 9.7), (west, -22.9), 13.7, 29, 14.8, .6, BRICK)
    slab(m, (-27.5, south), (5.1, south), 13.7, 14.8, 29, .6, BRICK)

    # Collier Street corner. Four larger steps descend close to the garden.
    east, north = 33.4, 38.1

    def ne(k, z):
        return (east, k-east, z), (k-north, north, z)

    for i, k in enumerate((33.2, 42.6, 51.8, 61)):
        z = 28.5-5.6*i
        p, q = ne(k, 0)
        ribbon(m, p[:2], q[:2], z-3.4, 3.4, i+5)
        a, b = ne(k+4.6, z-5.6)
        d, c = ne(k, z-3.4)
        incline(m, a, b, c, d, SLOPE, round(hypot(b[0]-a[0], b[1]-a[1])/3))
        if i < 3:
            e, f = ne((42.6, 51.8, 61)[i], z-5.6)
            m.quad(e, f, b, a, BALLAST)
        else:
            m.tri(a, (east, north, z-5.6), b, BALLAST)
    slab(m, (east, -.2), (east, north), 0, 29, 6.7, .6, BRICK)
    slab(m, (east, north), (-4.9, north), 0, 6.7, 29, .6, BRICK)
    wall = m.wall((east, north), (-4.9, north))
    slits(m, wall, 15, 5, 5.2, 2.6, 2)
    slits(m, wall, 28, 4, 11.5, 2.6, 6)


def skyline(m):
    top = 34.6
    # Two chamfered metal pavilions face each other across the atrium roof.
    m.prism([(-33, 9.3), (-28.2, 4.5), (-.6, 31.6), (-8.3, 39.6), (-33, 39.6)], 28.5, top, BRONZE,
            cap=GRAVEL, roof=[(-28.9, 6.9), (-27.1, 5.2), (-2.9, 29.2), (-10.9, 37.2), (-28.9, 37.2)])
    m.prism([(-5.2, -17.8), (5.4, -28.4), (21.4, -28.4), (25.9, -33), (35, -33), (35, -2.8), (22.4, 9.8)],
            28.5, top, BRONZE, cap=GRAVEL,
            roof=[(-4.5, -17.1), (1.7, -23.8), (22.8, -23.7), (27.2, -28.2), (32, -28.2), (32, -5.7), (19.5, 6.9)])
    # Atrium roof, twin white rooflights and the louvred screen toward Yonge.
    m.prism([(-26.6, 5.4), (-4.4, -16.9), (12.5, -.2), (-9.8, 22.2)], 28.5, 30.3, BRONZE, cap=GRAVEL)
    for k in (7.3, -1.7):
        # The strips span between the facing pavilion walls.
        cx, cy = (k+12.6)/2, (k-12.6)/2
        ex, ey = (k-32.1)/2, (k+32.1)/2
        o = 1.95
        a, b, c, d = (ex-o, ey-o), (cx-o, cy-o), (cx+o, cy+o), (ex+o, ey+o)
        for p, q in ((a, b), (c, d)):
            m.quad((*p, 30.3), (*q, 30.3), (*q, 31.1), (*p, 31.1), "d9dedd")
        r, s = (ex, ey, 32.1), (cx, cy, 32.1)
        m.quad((*a, 31.1), (*b, 31.1), s, r, "e6ebea")
        m.quad((*c, 31.1), (*d, 31.1), r, s, "eef1ef")
        if m.detail:
            for i in range(1, 12):
                t = i/12
                p = (ex+(cx-ex)*t, ey+(cy-ey)*t)
                for q in (-o, o):
                    m.beam((p[0]+q, p[1]+q, 31.14), (*p, 32.14), .05, "aeb9ba", 3)
    m.box(-15.9, -6, 28.5, 31.4, .7, 5.9, LOUVER, -pi/4, top=COPING)
    if m.detail:
        for i in range(8):
            m.box(-16.2, -6.3, 29.1+i*.66, 31.2, .3, .16, "6a554a", -pi/4)
        for i in range(5):
            m.dome(-17+i*3.6, -1.3-i*3.6, 30.3, .6, .7, "c8c5bc", 8, 2)
    # Cooling tower at the highest point, against the pavilion's inner face.
    tx, ty = 14.5, -7.3
    m.box(tx, ty, top, 8, 7.4, 1.6, LOUVER, -pi/4, top="b9c0c1")
    for q in (-1.4, 1.4):
        x, y = tx+q, ty-q
        m.column(x, y, 36.05, 1.35, .15, "59636a", 12 if m.detail else 6, cap="39434a")
    # Bronze pyramid rooflights and small plant.
    lights = [(-25, 34), (-20, 30), (-14, 33), (-24, 27), (-20.5, 21), (-25.5, 19), (-18, 25.5),
              (18, 1), (20.5, -2.5), (28, -9), (27, -13), (4, -20.5), (9, -20), (18, -21), (24.5, -21)]
    for i, (x, y) in enumerate(lights):
        if m.detail or i % 2 == 0:
            r = 1.05 if i % 3 else 1.4
            m.column(x, y, top, r, .95, "76584a", 4, upper=0, phase=pi/4)
    m.box(12.5, -21.2, top, 4.4, 2, 1.1, "c6cac8", bottom=False)
    m.box(28, -20.2, top, 2, 3.2, 1.1, "c6cac8", bottom=False)


def annex(m):
    ring = [(35.7, -38.3), (53.8, -38.3), (55.2, -17), (55.2, 26.4), (33.4, 26.4), (33.4, -.2), (35.7, -2.5)]
    m.prism(ring, 4.3, 14, BRICK, cap=GRAVEL, bottom=True)
    rim(m, ring, 14.1, PALE, .26)
    # The glazed roof slopes down over the salon to the Collier Street garden.
    lo, hi = 33.4, 55.2
    incline(m, (hi, 33.4, 9.5), (lo, 33.4, 9.5), (lo, 26.4, 14), (hi, 26.4, 14), SLOPE, 14)
    m.quad((hi, 38, 7.6), (lo, 38, 7.6), (lo, 33.4, 9.5), (hi, 33.4, 9.5), PALE)
    m.quad((hi, 38, 4.3), (lo, 38, 4.3), (lo, 38, 7.6), (hi, 38, 7.6), BRICK)
    m.quad((lo, 38, 4.3), (hi, 38, 4.3), (hi, 26.4, 4.3), (lo, 26.4, 4.3), COPING)
    for x, turn in ((hi, 1), (lo, -1)):
        pts = [(x, 26.4, 4.3), (x, 38, 4.3), (x, 38, 7.6), (x, 33.4, 9.5), (x, 26.4, 14)]
        for i in (1, 2, 3):
            m.tri(*((pts[0], pts[i], pts[i+1])[::turn]), BRICK)
        m.beam((x, 26.4, 14.1), (x, 33.4, 9.6), .24, PALE, 4)
        m.beam((x, 33.4, 9.6), (x, 38, 7.7), .24, PALE, 4)
    m.box(44.3, 38, 4.3, 21.9, .3, .9, "39393a")
    for x in (36.2, 45.3, 54.3):
        for y in (33.8, 37.4):
            m.column(x, y, 0, .5, 4.3, "dedbd2", 10 if m.detail else 6, cap=False)
    side = m.wall((55.2, -17), (55.2, 26.4))
    side.panel(18, 10.9, 32, 2.6, metal("747a7d"), .06)
    for i in range(8):
        side.panel(4+i*4, 8.9, 3.6, 1.8, LIT if occupied(i, 3) else PANE, .06)
    slits(m, side, 36.5, 3, 1.1, 3.2, 1)
    # Roof plant and the angular equipment screen.
    for x, y, w, d in ((38, 18.5, 2.4, 8), (39, 7, 2.4, 11), (48.5, -11.5, 2.4, 7)):
        m.box(x, y, 14, w, d, 1.7, "d5d8d5", bottom=False)
    for x, y, w, d in ((41.5, -11, 1, 16), (46.8, -18.6, 10, 1), (49.3, -5.8, 9, 1)):
        m.box(x, y, 14, w, d, 2, PALE, bottom=False)


def ground_floor(m):
    ring = [(-27.9, -32.7), (52.8, -32.7), (54.9, -16), (54.9, 33.4), (34.5, 33.4), (33.2, 36),
            (-6, 36), (-10, 40.2), (-41.7, 40.2), (-41.7, -25.8), (-40.6, -25.8), (-40.6, -36), (-28, -36)]
    m.prism(ring, 0, 4.3, BASE, cap=False)
    runs = [((-41.7, 40.2), (-41.7, -25.8), 22, 1), ((-27.9, -32.7), (35, -32.7), 21, 2),
            ((-40.6, -25.8), (-40.6, -36), 4, 3), ((-40.6, -36), (-28, -36), 4, 6),
            ((54.4, 33.4), (35, 33.4), 7, 4)]
    for a, b, n, seed in runs:
        w = m.wall(a, b)
        w.panel(w.length/2, .35, w.length, 3.6, DARK, .05)
        for i in range(n):
            if occupied(i, seed, 3):
                w.panel(w.length*(i+.5)/n, .45, w.length/n-.4, 3.1, LIT, .1)
            if m.detail:
                w.panel(w.length*i/n, .35, .14, 3.6, COPING, .13)
    # Structural bays repeat every 30 feet along both arcades.
    n = 12 if m.detail else 5
    for x in (-28.8, -19.6, -10.5, -1.4, 7.8, 16.9, 26.1, 35.2, 44.4, 52.8):
        m.column(x, -37.6, 0, .5, 4.3, COLUMN, n, cap=False)
    for i in range(7):
        m.column(-42.25, 31-i*9.14, 0, .48, 4.3, COLUMN, n, cap=False)
    # The low glazed rotunda pushes out under the northwest corner.
    disc = circle(-26.9, 32.3, 14, 32)
    m.prism(disc, 0, 4.9, DARK, cap=GRAVEL)
    for i, (a, b) in enumerate(edges(disc)):
        if min(a[1], b[1]) > 40.3:
            w = m.wall(a, b)
            if occupied(i, 2, 3):
                w.panel(w.length/2, .4, w.length-.25, 3.7, LIT, .05)
            w.panel(w.length/2, 4.35, w.length, .6, PALE, .07)
            if m.detail:
                w.panel(.1, .2, .16, 4.2, PALE, .08)


def cube(m):
    ring = [(-42.2, -38.6), (-30.6, -37.4), (-31.6, -26), (-42.9, -26)]
    m.prism(ring, 4.3, 15.2, DARK, cap="b9bcb8", bottom=True)
    for face, (a, b) in enumerate((ring[:2], (ring[3], ring[0]))):
        w = m.wall(a, b)
        # Blank pale spandrel below four rows of glazing.
        w.panel(w.length/2, 4.3, w.length, 2, PALE, .06)
        for i in range(4):
            for j in range(4):
                tint = LIT if occupied(i, j+face, 3) else PANE
                w.panel(w.length*(i+.5)/4, 6.4+j*2.2, w.length/4-.2, 2, tint, .07)
        for i in range(5):
            w.box(w.length*i/4, 4.3, .2, .3, 10.9, PALE, .08)
        for j in range(5):
            if m.detail or j in (0, 4):
                w.box(w.length/2, 6.25+j*2.2, w.length, .28, .2, PALE, .08)
    m.edge(ring, 15.25, .2, PALE, 4)
    # Three blank poles on the lower roof behind the entrance.
    for x in (-37.2, -35.7, -34.2):
        m.beam((x, -24.6, 13.7), (x, -24.6, 19), .08, PALE, 4)
        m.quad((x, -24.6, 17.6), (x+1.1, -24.6, 17.5), (x+1.1, -24.6, 18.7), (x, -24.6, 18.8), "b44a42")
        m.quad((x, -24.55, 18.8), (x+1.1, -24.55, 18.7), (x+1.1, -24.55, 17.5), (x, -24.55, 17.6), "b44a42")


def build(m):
    m.cap([(-43.6, -39.4), (54.8, -39.2), (58, -5), (56.6, 38.8), (-6.2, 41.2), (-14.8, 41.6),
           (-20, 45.2), (-27, 47.1), (-34, 45.2), (-38.8, 41.4), (-43.6, 41.2)], .05, "b5aca0")
    ground_floor(m)
    lower_block(m)
    second_stage(m)
    core(m)
    terraces(m)
    skyline(m)
    annex(m)
    cube(m)
    for x, y in ((-36.4, -39), (-43.2, -20), (-43.2, 10), (0, -38.9), (28, -38.9)):
        m.light(x, y, 3.6, 5, "ffc98f")
    for y, h in ((14, 5.5), (21, 6)):
        m.tree(56.8, y, 0, h, "maple")
