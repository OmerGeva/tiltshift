"""Hilton San Francisco Financial District, 750 Kearny Street.

Local metres. +X runs east along Washington Street, away from Kearny Street.
Elevations in E() are survey heights (NAVD88). See source.json.
"""
from art import earcut, edges, glass, metal, warm, window
import numpy as np

GROUND = 9.4                    # survey elevation at the model origin


def E(z):
    return z - GROUND


PLACE = dict(name="Hilton San Francisco Financial District", at=[-122.4042296, 37.7951559], angle=8.4,
             group="building", view=[-3, 0, 46, 17.95, 57, 48], anchor=[0, 0, 97], detail=60,
             replace=[[[-24, -19], [32, -19], [32, 19], [-24, 19]]])

CONCRETE, PALE, JOINT = "cbc4b6", "d6cfc1", "a39b8d"
SHADE, FLOOR = "9d968a", "b4afa5"
DARK, SLOPE = glass("35485a"), glass("3f505e")
VOID = "3d3b39"
STONE, HEDGE = "bda988", "5f7a48"
ROOM = [window("6c6453"), window("70614a"), window("5f5f5a")]

WALL, PANE, OUT = 9.6, 9.1, 12.1        # half depths: spandrel, glass, flared crown
FOOT, KNEE = 20.2, 15.0                 # half depth and elevation where the base stops sloping
RIBS = [-19.4 + 7.65*i for i in range(7)]
X0, X1 = -20.5, 28.0
SILL, STOREY, ROWS = 30.9, 2.9, 20
STAIR = [25.2 + 2.9*i for i in range(24)]    # floor lines on the Kearny Street end


def extrude(m, ring, x0, x1, tint):
    """A (y,z) outline, counterclockwise seen from the east, drawn out along X."""
    for (a, b), (c, d) in edges(ring):
        m.quad((x0, a, b), (x0, c, d), (x1, c, d), (x1, a, b), tint)
    pts = np.array(ring, dtype=np.float64)
    for i, j, k in earcut.triangulate_float64(pts, np.array([len(ring)], dtype=np.uint32)).reshape(-1, 3):
        p, q, r = ring[i], ring[j], ring[k]
        if (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0]) < 0:
            q, r = r, q
        m.tri((x1, *p), (x1, *q), (x1, *r), tint)
        m.tri((x0, *p), (x0, *r), (x0, *q), tint)


def side(ring, s):
    """Mirror a north side outline to the south and keep its winding."""
    return ring if s > 0 else [(-y, z) for y, z in reversed(ring)]


def face(m, s, x0, x1, a, b, tint):
    """A quad on the north (s=1) or south wall between (y,z) points a and b, a below b."""
    p = [(x1, s*a[0], a[1]), (x0, s*a[0], a[1]), (x0, s*b[0], b[1]), (x1, s*b[0], b[1])]
    m.quad(*(p if s > 0 else p[::-1]), tint)


def west(m, x, y0, y1, z0, z1, tint):
    m.quad((x, y1, z0), (x, y0, z0), (x, y0, z1), (x, y1, z1), tint)


def occupied(s, f, k):
    n = (f*31 + k*53 + (17 if s > 0 else 0) + f*k*5) % 43
    return n in (2, 9, 17, 25, 33, 40)


def ends(m):
    """Splayed concrete slabs that hold the tower at both ends."""
    for x0, x1, top in ((-24.6, X0, 100.6), (X1, 31.8, 99.9)):
        ring = [(12.6, E(4)), (FOOT, E(4)), (FOOT, E(KNEE)), (10.4, E(32.6)), (10.4, E(top-2.2)),
                (6.4, E(top)), (4.9, E(top)), (4.9, E(26.2)), (12.6, E(13.9))]
        for s in (1, -1):
            extrude(m, side(ring, s), x0, x1, CONCRETE)
    # The slot between each slab and the central shaft.
    m.box(-22, 0, E(4), 3.6, 11, 94, VOID, top=False, bottom=False)
    m.box(29.4, 0, E(4), 2.6, 11, 94, VOID, top=False, bottom=False)
    if m.detail:
        for z in STAIR:
            for s in (1, -1):
                for d in (0, .42) if z > 32 else ():      # formwork joints
                    west(m, -24.63, min(s*4.95, s*10.35), max(s*4.95, s*10.35), E(z+d), E(z+d+.1), JOINT)
                m.box(-24.3, s*4.68, E(z), 1.0, .5, .4, CONCRETE)
        for z in (19.5, 25.4, 29):                        # joints across the splayed base
            y = FOOT - (z-KNEE)*(FOOT-10.4)/(32.6-KNEE)
            i = max(5, 12.6-(z-13.9)*7.7/12.3)
            for s in (1, -1):
                west(m, -24.63, min(s*i, s*y), max(s*i, s*y), E(z), E(z+.12), JOINT)


def shafts(m):
    """Lift and stair shaft on Kearny Street, with two open hoods."""
    for s in (1, -1):
        ring = [(-27, .55), (-19, .55), (-19, 4.45), (-26.2, 4.45), (-27, 3.7)]
        ring = ring if s > 0 else [(x, -y) for x, y in reversed(ring)]
        m.prism(ring, E(4), E(102.6), CONCRETE, PALE)
        # Hood: a box with a sloping underside and a deep dark mouth.
        a, b = (.4, 4.75) if s > 0 else (-4.75, -.4)
        f, z0, z1 = -28.4, E(94.4), E(104.8)
        m.quad((-27, b, E(92.5)), (-27, a, E(92.5)), (f, a, z0), (f, b, z0), SHADE)
        for y, n in ((a, -1), (b, 1)):
            pts = [(f, y, z0), (-27, y, E(92.5)), (-19, y, E(92.5)), (-19, y, z1), (f, y, z1)]
            pts = pts if n < 0 else pts[::-1]
            for i in range(1, 4):
                m.tri(pts[0], pts[i], pts[i+1], CONCRETE)
        m.quad((f, a, z1), (-19, a, z1), (-19, b, z1), (f, b, z1), PALE)
        m.quad((-19, a, E(92.5)), (-19, b, E(92.5)), (-19, b, z1), (-19, a, z1), CONCRETE)
        w = .5
        for p, q, r, t in ((a, a+w, z0, z1), (b-w, b, z0, z1), (a+w, b-w, z0, z0+w), (a+w, b-w, z1-w, z1)):
            west(m, f, p, q, r, t, PALE)
        p, q, r, t = a+w, b-w, z0+w, z1-w                  # reveal, 1.6 m deep
        g = f+1.6
        west(m, g, p, q, r, t, VOID)
        m.quad((f, p, r), (f, q, r), (g, q, r), (g, p, r), SHADE)
        m.quad((g, p, t), (g, q, t), (f, q, t), (f, p, t), SHADE)
        m.quad((g, p, r), (g, p, t), (f, p, t), (f, p, r), SHADE)
        m.quad((f, q, r), (f, q, t), (g, q, t), (g, q, r), SHADE)
    # Stair windows, one to a floor, with solid concrete between.
    west(m, -26.5, -.55, .55, E(13.9), E(92.6), SHADE)
    for f, z in enumerate(STAIR[:-1]):
        on = f*7 % 5 < 2
        if on or m.detail:
            west(m, -26.54, -.5, .5, E(z+.75), E(z+2.5), ROOM[f % 3] if on else DARK)
    if m.detail:
        for z in STAIR[:-1]:
            for d in (0, .42):
                for p, q in ((-3.7, -.55), (.55, 3.7)):
                    west(m, -27.03, p, q, E(z+d), E(z+d+.1), JOINT)
    # East lift shaft, with a cap that falls toward Montgomery Street.
    m.box(30, 0, E(4), 7, 9.2, 98.6, CONCRETE, top=False, bottom=False)
    extrude_y = [(26.5, 102.6), (33.5, 102.6), (31, 104.8), (26.5, 104.8)]
    for (x, z), (u, v) in edges(extrude_y):
        if z == v == 102.6:
            continue
        m.quad((x, -4.6, E(z)), (u, -4.6, E(v)), (u, 4.6, E(v)), (x, 4.6, E(z)), PALE)
    for y in (-4.6, 4.6):
        p = [(x, y, E(z)) for x, z in extrude_y]
        m.quad(*(p if y < 0 else p[::-1]), CONCRETE)


def rooms(m):
    """Seven ribs frame six wide bays. Glass sits behind shallow spandrels."""
    for s in (1, -1):
        face(m, s, X0, X1, (PANE, E(29.8)), (PANE, E(89.4)), DARK)
        for f in range(ROWS):
            z = E(SILL + f*STOREY)
            if m.detail:
                face(m, s, X0, X1, (PANE, z-1.02), (WALL, z-1.02), SHADE)
            face(m, s, X0, X1, (WALL, z-1.02), (WALL, z), CONCRETE)
            face(m, s, X0, X1, (WALL, z), (PANE, z), PALE)
            for k in range(12):
                if occupied(s, f, k):
                    x = RIBS[0] + 7.65*(k+.5)/2
                    x += .13 if k % 2 == 0 else -.13
                    face(m, s, x-1.62, x+1.62, (PANE+.05, z+.05), (PANE+.05, z+1.78), ROOM[(f+k) % 3])
        for x in RIBS:                                     # rib, bending out under the crown
            ring = [(PANE, E(28)), (10.75, E(28)), (10.05, E(31.5)), (10.05, E(86.2)), (11.9, E(90.6)),
                    (11.9, E(93.9)), (PANE, E(93.9))]
            extrude(m, side(ring, s), x-.36, x+.36, PALE)
        if m.detail:
            for a in RIBS[:-1]:
                for j in range(1, 6):
                    x = a + 7.65*j/6
                    face(m, s, x-.055, x+.055, (PANE+.09, E(30.9)), (PANE+.09, E(88)), "4a4d50")


def crown(m):
    x0, x1 = -19.9, 27.1
    for s in (1, -1):
        for a, b in zip(RIBS, RIBS[1:]):
            a, b = a+.36, b-.36
            face(m, s, a, b, (PANE, E(88)), (11.7, E(90.9)), SHADE)            # soffit
            face(m, s, a, b, (11.7, E(90.9)), (11.7, E(91.3)), PALE)
            face(m, s, a, b, (11.7, E(91.3)), (10.8, E(91.3)), FLOOR)
            face(m, s, a, b, (10.8, E(91.3)), (10.8, E(93.9)), VOID)           # open gallery
        ring = [(10.9, E(93.8)), (OUT, E(93.8)), (OUT, E(97.7)), (10.9, E(97.7))]
        extrude(m, side(ring, s), x0, x1, PALE)
    for x, y in ((x0+.3, 7.9), (x1-.3, 7.9)):
        for s in (1, -1):
            m.box(x, s*y, E(88), .6, 6, 9.7, CONCRETE, bottom=False)
    m.quad((x0, -10.9, E(95.3)), (x1, -10.9, E(95.3)), (x1, 10.9, E(95.3)), (x0, 10.9, E(95.3)), "b6b8b6")


def roof(m):
    # Raised terrace around a pale sunken court, with blue wind screens.
    z, top = E(95.3), 2.4
    x0, x1, y0, y1 = -12, 4.6, -5.4, 7.5
    a0, a1, b0, b1 = -9.8, 2, -2.1, 3.6
    deck = "ad8478"
    for p, q, r, t in ((x0, x1, y0, b0), (x0, x1, b1, y1), (x0, a0, b0, b1), (a1, x1, b0, b1)):
        m.box((p+q)/2, (r+t)/2, z, q-p, t-r, top, deck, bottom=False)
    m.box((a0+a1)/2, (b0+b1)/2, z, a1-a0, b1-b0, 1.1, "dedfd9", bottom=False)
    screen = glass("6fa3bd")
    for x in (x0-.1, x1+.1):
        m.box(x, 1.05, z, .2, 13, 3.8, screen, bottom=False)
    m.box(-3.7, y1+.1, z, 16.6, .2, 2.9, screen, bottom=False)
    # Plant toward the east end.
    grey = metal("a3a8a8")
    for x, y, w, d, h, c in ((10, -7.2, 6.4, 2.4, 2, grey), (22.6, -3.6, 3, 4, 1.8, grey),
                             (15.6, 1, 4.6, 3.4, 1.1, "c4c5c0"), (-15.2, 5.6, 2.2, 3, 2.4, "d2d0c8"),
                             (-15.2, -6.4, 2.6, 2.4, 2.4, grey), (20.6, 6.4, 3.2, 2.6, 1.3, "c4c5c0")):
        m.box(x, y, z, w, d, h, c, bottom=False)
    if m.detail:
        for x in (8.4, 11.6):
            m.column(x, -7.2, z+2, .85, .25, "565c5e", 10)
        for x, y in ((8, 3.5), (11.6, -1.8), (17.5, -3), (18.4, -7.8), (12.6, 7.4), (24, 5)):
            m.box(x, y, z, 1.2, 1.1, .9, "c9cac5", bottom=False)
        for y in (-1.6, 1.4):
            m.box(8.6+y, y, z, 5.5, .35, .4, grey, bottom=False)


def base(m):
    """Sloping glass between low ribs, then a concrete street wall."""
    hi, lo = (9.7, E(30)), (19.3, E(14.4))

    def at(t, out=0):
        return (hi[0]+(lo[0]-hi[0])*t+out*.85, hi[1]+(lo[1]-hi[1])*t+out*.52)

    for s in (1, -1):
        face(m, s, X0, X1, at(1), at(0), SLOPE)
        face(m, s, X0, X1, (19.3, E(3.5)), (19.3, E(14.4)), CONCRETE)
        for x in RIBS:
            ring = [(19.1, E(3.5)), (20.2, E(3.5)), (20.2, E(15.1)), (10.6, E(31.2)), (9.4, E(30.4)), (19.1, E(14.2))]
            extrude(m, side(ring, s), x-.36, x+.36, PALE)
        cuts = (.24, .5, .77) if m.detail else (.5,)
        for t in cuts:
            face(m, s, X0, X1, at(t+.02, .12), at(t-.02, .12), CONCRETE)
        # Low lit studios behind the slope: a few separate panes.
        for i, t in ((0, .62), (2, .12), (4, .62), (5, .37)) if s > 0 else ((1, .62), (3, .12), (4, .37)):
            a = RIBS[i]+.6
            face(m, s, a, a+3.0, at(t+.09, .05), at(t-.09, .05), ROOM[i % 3])
        for i, (a, b) in enumerate(zip(RIBS, RIBS[1:])):   # openings along the side streets
            street = 11.4 - .062*((a+b)/2+20)
            face(m, s, a+.9, b-.9, (19.34, E(street-1.2)), (19.34, E(street+2.5)), VOID if i % 3 else DARK)
        m.box(33, s*16, E(4), 2.4, 5, 10, CONCRETE, bottom=False)
    # Close the ends of the sloping hall behind the slabs.
    m.box(29.9, 0, E(4), 3.6, 24, 10, CONCRETE, bottom=False)


def entrance(m):
    """The Kearny Street front as it stands without the footbridge."""
    pane, x = glass("506268"), -24.3
    for s in (1, -1):
        def panel(z0, z1, tint, d=0):
            def y(z):
                return min(12.6, 12.6-(z-13.9)*7.7/12.3)
            a = [(x-d, s*4.4, E(z0)), (x-d, s*4.4, E(z1)), (x-d, s*y(z1), E(z1)), (x-d, s*y(z0), E(z0))]
            m.quad(*(a if s > 0 else a[::-1]), tint)
        panel(13.9, 18.2, pane)
        panel(18.2, 19, PALE, .1)
        panel(19, 22, pane)
        panel(22, 22.5, SHADE, .1)
        panel(22.5, 25.3, pane)
        for y in (5.6, 9.4):
            west(m, x-.05, min(s*y, s*(y+1.9)), max(s*y, s*(y+1.9)), E(14.3), E(17.2), warm("a58f6c"))
        if m.detail:
            for y in (5.3, 7.7, 9.2):
                west(m, x-.08, s*y-.06, s*y+.06, E(13.9), E(18.2), "575a58")
        # Terraced stone planters beside the steps.
        yc, d = s*15.2, 9.2
        m.box(-32.6, yc, E(9.5), 15.6, d, 4.4, STONE, bottom=False, top=HEDGE)
        m.box(-28.6, s*15.6, E(13.8), 7, 7.4, 1, HEDGE, bottom=False)
        if m.detail:
            for i in range(8):
                m.ellipsoid(-38.8+1.9*i, yc+(1.9 if i % 2 else -2.1), E(13.8), 1.1, 1.1, 1.3,
                            ("66814b", "587243", "748a54")[i % 3], 7, 4)
    # Front door, blank canopy fascia and entrance landing.
    west(m, -27.06, -1.5, 1.5, E(13.9), E(17.1), warm("9b8868"))
    if m.detail:
        west(m, -27.09, -.06, .06, E(13.9), E(17.1), "575a58")
        west(m, -27.09, -1.7, 1.7, E(17.1), E(17.4), SHADE)
    rust = "6d4238"
    m.box(-26.7, 0, E(25.3), 4.6, 12.8, .8, rust, top="857a70")
    m.box(-28.6, 0, E(9.5), 8, 21.2, 4.4, STONE, bottom=False, top="cfc5b1")
    for i in range(4 if m.detail else 2):
        h = 4.4 - (.42 if m.detail else .75)*(i+1)
        m.box(-32.6-(.45 if m.detail else .9)*(i+.5), 0, E(9.5), .45 if m.detail else .9, 12, h, "c4b79e", bottom=False)
    if m.detail:
        for y in (-6, -2, 2, 6):
            m.beam((-32.5, y, E(14.8)), (-34.4, y, E(13.3)), .06, metal("8f9495"), 4)
            for x1, z in ((-32.5, 13.9), (-34.4, 12)):
                m.beam((x1, y, E(z)), (x1, y, E(z+(.9 if z > 13 else 1.3))), .05, metal("8f9495"), 4)


def build(m):
    base(m)
    ends(m)
    rooms(m)
    crown(m)
    shafts(m)
    roof(m)
    entrance(m)
