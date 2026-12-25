"""Conte Forum, Boston College. The enclosed arena and ice rink, Hoag Pavilion
and practice gym on the north, the curved south entrance, and the press box
and upper football stand that the arena carries on its east side.

X runs across the arena toward the football field. Heights share the city
survey datum, 1.4 m below the map's smoothed terrain at the anchor.
"""
from art import (brick, glass, curtain, window, metal, standing_seam, seats,
                 lit, edges)
from math import hypot, radians

FOOTPRINT = [(-44.3, -30.6), (-39.3, -44), (-.8, -44), (-2, -69.4), (-.4, -70),
             (12, -60.6), (46.2, -54), (46.2, -43.8), (49, -43.8), (49, 42),
             (46, 42), (46, 71.3), (36, 71.3), (36, 78.2), (-8, 77), (-8, 60),
             (-44.3, 52)]
PLACE = dict(name="Conte Forum", group="arena", at=[-71.16768132, 42.33509546],
             angle=2.09, offset=-1.4, order=60, detail=110,
             view=[0, 0, 13, 17.35, 56, 152], anchor=[0, 0, 37],
             replace=[FOOTPRINT], clear=[FOOTPRINT])

CREAM = "dccfb4"
JOINT = "bfb196"
COPING = "eee6d4"
TAN = brick("cdb189")
BROWN = brick("93573f")
LIME = "e6dfcd"
MEMBRANE = "454b51"
WHITE = "e3e4de"
COPPER = standing_seam("a6bcae")
STEEL = metal("a9b0b3")
FRAME = metal("d5cfc2")
DARK = glass("2f3d48")
ROOM = window("77858a")
SHADE = "343a40"
PANE = curtain("7fa3a6")
BENCH = seats("c3c8cb")

W, E, S, N = -38.7, 23., -43.3, 41.6     # arena hall
RIDGE, EAVE, ROOF = -25.4, 14.3, 20.8
BOX_E, STAND_E = 30.4, 48.6              # press box, foot of upper stand
STAND_T, STAND_B = 22.7, 14.2


def poly(m, points, tint):
    for b, c in zip(points[1:], points[2:]):
        m.tri(points[0], b, c, tint)


def ribbon(m, path, s0, s1, z, h, tint, out=.05):
    """An upright panel that follows a bent wall between two distances."""
    at = 0
    for a, b in zip(path, path[1:]):
        size = hypot(b[0]-a[0], b[1]-a[1])
        u, v = max(s0, at)-at, min(s1, at+size)-at
        if v-u > .01:
            m.wall(a, b).panel((u+v)/2, z, v-u, h, tint, out)
        at += size


def glazing(m, w, s0, s1, z, top, bay, levels=()):
    """Curtain wall with fine vertical fins and procedural room lighting."""
    w.panel((s0+s1)/2, z, s1-s0, top-z, PANE, .06)
    n = max(1, round((s1-s0)/bay))
    for level in levels:
        w.panel((s0+s1)/2, level-.16, s1-s0, .32, FRAME, .12)
    if m.detail:
        for i in range(n+1):
            w.box(s0+(s1-s0)*i/n, z, .1, .2, top-z, FRAME, .14)


def hall(m):
    # Side walls trace the sloping west eave and the flat main roof.
    for y in (S, N):
        ring = [(W, y, -1), (E, y, -1), (E, y, ROOF), (RIDGE, y, ROOF), (W, y, EAVE)]
        poly(m, ring if y == S else ring[::-1], CREAM)
        path = [(W, y, EAVE), (RIDGE, y, ROOF), (E, y, ROOF)]
        m.rail([(x, y, z+.12) for x, y, z in path], .24, COPING, 4)
    m.quad((W, N, -1), (W, S, -1), (W, S, EAVE), (W, N, EAVE), CREAM)
    m.quad((W-.45, S, EAVE-.12), (RIDGE, S, ROOF+.1), (RIDGE, N, ROOF+.1), (W-.45, N, EAVE-.12), COPPER)
    m.box(W-.45, (S+N)/2, EAVE-.5, .3, N-S, .42, STEEL)
    m.quad((RIDGE, S, ROOF), (E, S, ROOF), (E, N, ROOF), (RIDGE, N, ROOF), MEMBRANE)
    # Four east-west roof monitors, with copper hips where they meet the slope.
    for y in (-30.2, -10.7, 8.8, 28.3):
        a, b, c, d = ((RIDGE, y-2.6, ROOF+.12), (E, y-2.6, ROOF+.06),
                      (E, y+2.6, ROOF+.06), (RIDGE, y+2.6, ROOF+.12))
        p, q = (-18.2, y, 24.8), (E, y, 24.8)
        m.quad(a, b, q, p, standing_seam("eee9da"))
        m.quad(c, d, p, q, standing_seam("a3aaa3"))
        m.tri(d, a, p, COPPER)
        if m.detail:
            m.beam(p, q, .12, STEEL, 4)
            for x in (-20.5, 21.4):
                m.box(x+.4, y-2.95, ROOF, .5, .5, .35, STEEL)
    for y in (-20.6, -.8, 18.5):
        for x in (-11.1, 8.5):
            m.box(x, y, ROOF, 2.6, 2.6, .62, SHADE)
            m.box(x, y, ROOF+.62, 3, 3, .9, STEEL, top="c9cdcc")
    if m.detail:
        for y in (-37, -20.6, -.8, 18.5, 35):
            m.box(-1.2, y-5.4 if abs(y) < 30 else y, ROOF, 47, .09, .05, "5b6268")
        w = m.wall((W, S), (E, S))
        for z in (4.2, 7.6, 11):
            w.panel(w.length/2, z, w.length, .1, JOINT)
        for i in range(1, 8):
            w.panel(i*4.9, 1, .09, 12.7+min(5.6, i*2), JOINT)
        for s in (17, 23.5, 30):
            w.panel(s, 1.2, 3.9, 4, "8f918c", .09)
            w.box(s, 5.3, 4.5, .9, .24, STEEL, .4)
        for z in range(5):
            w.panel(30, 1.8+z*.7, 3.9, .06, "74777a", .12)


def west_range(m):
    """Service range beside the hillside, with the row of cooling units."""
    m.prism([(-43.6, -29.7), (W, -31.6), (W, N), (.5, N), (.5, 60.1), (-43.6, 51.3)],
            -1, 12.2, CREAM, cap=MEMBRANE)
    w = m.wall((-43.6, 51.3), (-43.6, -29.7))
    w.panel(w.length/2, 5.4, w.length, 3.4, TAN)
    for i in range(15):
        s = 6+i*5
        w.panel(s, 9.5, 3.1, 1.3, ROOM if i in (3, 10) else DARK, .08)
    if m.detail:
        for z in (5.3, 8.75, 11.2):
            w.panel(w.length/2, z, w.length, .16, LIME, .09)
    w.box(w.length/2, 12.2, w.length, .4, .7, COPING, -.2)
    for x, y, d, h in ((-40.5, 21.8, 7.2, 4.8), (-40.6, 9, 5.5, 5), (-40.6, -4.1, 5.6, 5),
                       (-40.7, -17.1, 5.4, 5), (-41.3, -26.4, 5.6, 5.7)):
        m.box(x, y, 12.9, 2.6, d, h-.7, STEEL, top="8f989a")
        for k in (-1, 1):
            m.column(x, y+k*d/4, 12.2+h, 1.02, .28, "c6cccb", 10, cap=SHADE)
        if m.detail:
            for k in range(4):
                m.box(x, y, 13.5+k*.8, 2.68, d+.08, .2, "70797c", top=False, bottom=False)
            m.beam((x+1.1, y-d/2, 13), (x+1.1, y-d/2-2.6, 13), .16, STEEL)
    # Roof plant behind Hoag Pavilion.
    m.box(-34.2, 49.3, 12.2, 14.3, 2.2, 3.4, STEEL, radians(8.6), top="939b9d")
    m.box(-25, 45.4, 12.2, 8.6, 3.2, 3.7, "c4c9c7")
    m.box(-32, 44.4, 12.2, 3.6, 3.2, 3.1, "d3d5d0")
    m.box(-12.4, 45.8, 12.2, 9, 3.4, 2.6, "c9cec6", radians(9))
    if m.detail:
        for i in range(9):
            t = (i-4)*1.5
            m.column(-34.2+t*.989, 49.3+t*.15, 15.6, .6, .16, "d0d4d2", 8, cap=SHADE)


def pavilion(m):
    """Hoag Pavilion, the Gate C lobby and the glazed training room."""
    a, b = (-43.6, 51.3), (-7.6, 58.6)
    w = m.wall(b, a)
    # White roof band behind the long glass front, with a slim eave.
    def inset(s, d, z):
        return w.pt(s, z, -d)
    L = w.length
    m.quad(inset(L, 0, 12.75), inset(L, 5.2, 12.75), inset(0, 5.2, 12.75), inset(0, 0, 12.75), WHITE)
    m.quad(inset(0, 5.2, 12.2), inset(0, 5.2, 12.75), inset(L, 5.2, 12.75), inset(L, 5.2, 12.2), WHITE)
    w.box(L/2, 12.2, L, .5, .5, FRAME, .1)
    glazing(m, w, 12.2, L-.3, .4, 12.2, 1.5, (6.9,))
    w.panel(24, 6.1, 23, .75, SHADE, .15)
    # Lobby. Doors stand at the top of a broad stair.
    w.panel(6.1, .4, 12, 3, LIME, .06)
    glazing(m, w, .1, 12.1, 6.7, 12.2, 1.5, (9.4,))
    w.panel(6.1, 3.4, 11.8, 3.3, "cdbda1", .08)
    for i in range(6):
        w.panel(1.35+i*1.9, 3.45, 1.45, 2.55, ROOM if i in (1, 2, 4) else DARK, .13)
        if m.detail:
            w.box(1.35+i*1.9, 3.4, .09, .12, 2.6, FRAME, .16)
    w.box(6.1, 6.25, 12, .8, .5, LIME, .4)
    steps = 8 if m.detail else 3
    for i in range(steps):
        z = 3.4-(i+1)*2.2/steps
        w.box(6.1, -.6, 11.6, 3.5/steps, z+.6, "b9b4a8", 2.1+3.5*(i+.5)/steps)
    w.box(6.1, -.6, 11.6, 2, 4, "c6c1b4", 1.05)
    if m.detail:
        for i in range(6):
            s = .7+i*2.16
            p, q = w.pt(s, 4.3, 2.1), w.pt(s, 2.2, 5.6)
            m.beam(p, q, .045, SHADE, 4)
            for t in (p, q):
                m.beam((t[0], t[1], t[2]-.95), t, .04, SHADE, 4)
    # Training room projects from the taller practice gym.
    room = [(-7.6, 58.6), (.5, 60.1), (.5, 76.4), (-7.6, 76.4)]
    m.prism(room, -1, 12.2, FRAME, cap=False)
    m.prism(room, 12.2, 12.75, FRAME, cap=WHITE)
    for p, q in ((room[3], room[0]), (room[2], room[3])):
        g = m.wall(p, q)
        glazing(m, g, .15, g.length-.15, .6, 12.1, 1.5, (6.9,))
    if m.detail:
        for s in (1.2, 11.2, 21, 31):
            m.light(*w.xy(s, 2), 5, 7, "ffdca0")


def gym(m):
    ring = [(.5, N), (45.5, N), (45.5, 70.8), (35.7, 70.8), (35.7, 77.6), (.5, 77.6)]
    m.prism(ring, -1, 17.4, CREAM, cap=MEMBRANE)
    for p, q in list(edges(ring))[1:]:
        w = m.wall(p, q)
        w.box(w.length/2, 17.4, w.length, .45, .6, COPING, -.22)
    front = m.wall((35.7, 77.6), (.5, 77.6))
    glazing(m, front, 1, front.length-1, 2.3, 16.5, 1.5, (7.2, 12))
    side = m.wall((45.5, N), (45.5, 70.8))
    for i in range(6):
        side.panel(3+i*4.6, 11.2, 2.8, 1.7, ROOM if i == 2 else DARK, .06)
    if m.detail:
        for z in (5.6, 9.8, 14):
            side.panel(side.length/2, z, side.length, .1, JOINT)
            m.wall((.5, 77.6), (.5, 60.1)).panel(8.7, max(z, 13), 17.2, .1, JOINT)
        m.box(13, 57.6, 17.4, 1.8, 1.8, 1.4, STEEL, top="c9cdcc")
        for x, y in ((29, 72), (33, 68), (33, 61), (30, 54), (33, 55)):
            m.box(x, y, 17.4, 1, 1, .5, "c9cdcc")


def south_entrance(m):
    path = [(-.9, -69), (.9, -66.8), (3.2, -64.5), (5.8, -62.8), (9.9, -60.5),
            (14.2, -59.2), (22, -57.8), (45.6, -53.3)]
    ring = path + [(45.6, S), (0, S), (0, -66.4), (-1.5, -68.5)]
    m.prism(ring, -1, 14, TAN, cap=MEMBRANE)
    for p, q in list(edges(ring))[:8] + list(edges(ring))[9:]:
        w = m.wall(p, q)
        w.box(w.length/2, 14, w.length, .4, .5, COPING, -.2)
    size = sum(hypot(q[0]-p[0], q[1]-p[1]) for p, q in zip(path, path[1:]))
    def at(s0, s1, z, h, tint, out=.05):
        ribbon(m, path, s0, s1, z, h, tint, out)
    # The curve holds four deep portals below a pale band and square windows.
    at(0, 26, 8.9, .8, LIME, .08)
    at(26, size, 8.9, .8, BROWN, .08)
    for i in range(4):
        s = 2.2+i*6
        at(s, s+4.6, 2, 5.1, DARK, .07)
        at(s-.25, s, 2, 5.3, LIME, .12)
        at(s+4.6, s+4.85, 2, 5.3, LIME, .12)
        at(s-.25, s+4.85, 7.1, .28, LIME, .13)
        if i:
            for k in (0, 1, 2):
                at(s+.5+k*1.25, s+1.55+k*1.25, 2.1, 2.45,
                   ROOM if (i, k) in ((1, 1), (2, 0), (3, 1)) else glass("506571"), .1)
        at(s+.3, s+4.1, 9.85, 1.9, ROOM if i == 1 else glass("4b5f6a"), .1)
    for i in range(7):
        s = 27.6+i*2.9
        at(s, s+2.6, 9.9, 1.8, ROOM if i in (2, 5) else glass("4b5f6a"), .1)
    for s in (33, 41):
        at(s, s+2.4, 5, 1.7, DARK, .1)
    if m.detail:
        for z in (3.1, 5.2, 7.3):
            at(26.4, size, z, .28, LIME, .07)
        at(0, size, 12.4, .12, LIME, .07)
        for i in range(4):
            for k in range(1, 4):
                at(2.2+i*6+k*1.15-.05, 2.2+i*6+k*1.15+.05, 2, 5.1, STEEL, .15)
                at(2.5+i*6+k*.95-.04, 2.5+i*6+k*.95+.04, 9.85, 1.9, FRAME, .15)
            m.light(4.5+i*5.4, -65.2+i*2.2, 5.5, 6, "ffd79a")
    # Side door with its maroon awning, and the low garden wall by the terrace.
    w = m.wall((22, -57.8), (45.6, -53.3))
    w.panel(4.6, 2, 2.6, 2.9, DARK, .11)
    p, q, r, s = w.pt(3, 5.5, .1), w.pt(6.2, 5.5, .1), w.pt(6.2, 4.8, 2), w.pt(3, 4.8, 2)
    m.quad(p, s, r, q, "812b38")
    m.quad(s, r, q, p, "812b38")
    m.box(44.7, -61.8, 0, .6, 16.4, 3.6, TAN, top=COPING)
    # Wide landing and steps toward the turning circle.
    curve = path[1:7]
    for i in range(3):
        outer = [(x+.5+i*.35, y-1.4-i*.5) for x, y in curve]
        m.prism(outer+curve[::-1], 0, 2.75-i*.18, "c9c4b7")


def press_box(m):
    x = (E+BOX_E)/2
    m.prism([(E, S), (BOX_E, S), (BOX_E, N), (E, N)], -1, 33.1, CREAM, cap=MEMBRANE)
    m.box(E+.2, (S+N)/2, 33.1, .4, N-S, .45, COPING)
    m.box(BOX_E-.3, -.9, 33.1, .6, 74.4, 1.2, CREAM, top=COPING)
    for y in (-40, 38.1):
        m.box(BOX_E-2.4, y, 33.1, 4.8, 3.6, 2.5, CREAM, top=COPING)
    # Suites and the two press levels look across the football field.
    w = m.wall((BOX_E, S), (BOX_E, N))
    for level, (z, h) in enumerate(((23.7, 2.5), (27.3, 2), (30.2, 2.1))):
        w.panel(w.length/2, z, 74, h, DARK, .06)
        for i in range(13):
            s = 5.5+74*(i+.5)/13
            if (i*5+level*3) % 13 in (1, 6):
                w.panel(s, z+.25, 3.6, h-.6, ROOM, .1)
            if m.detail:
                w.box(5.5+74*i/13, z, .28, .5, h, CREAM, .2)
        w.box(w.length/2, z+h, 75, 1, .28, COPING, .45)
    # Small square stair windows punched in the end towers.
    for a, b in (((E, S), (BOX_E, S)), ((BOX_E, N), (E, N))):
        w = m.wall(a, b)
        for z in (24.6, 29.6):
            for s in (2, 5.2):
                w.panel(s, z, .85, 1, DARK, .06)
        if m.detail:
            for z in range(18, 34, 2):
                w.panel(3.7, z, 7.4, .08, JOINT, .04)
    w = m.wall((E, N), (E, S))
    for s in (14, 28, 42, 56, 70):
        w.panel(s, 28.6, 1.6, 1.2, DARK, .06)
    if m.detail:
        for z in (25.6, 27.9, 30.6):
            w.panel(w.length/2, z, w.length, .09, JOINT, .04)
        for i in range(1, 12):
            w.panel(i*w.length/12, 24.9, .08, 8.1, JOINT, .04)
        for y in (-29, -16, -3, 9, 21, 32):
            m.box(x-.6, y, 33.1, 1.6, 2.2, .8, STEEL, top="c9cdcc")
    # Low racks of field lights stand along the stadium edge.
    for y in (-27, -9, 9, 27):
        m.box(BOX_E-.3, y, 35.3, .3, 6, 1.5, SHADE)
        for k in (-2.4, 2.4):
            m.box(BOX_E-.5, y+k, 34.3, .16, .16, 1.1, SHADE)
        for i in range(6 if m.detail else 3):
            t = (i-2.5) if m.detail else (i-1)*2
            m.quad(*[(BOX_E-.12, y+t+a, 36+b) for a, b in
                     ((-.3, -.35), (.3, -.35), (.3, .35), (-.3, .35))], lit("fff1d2"))


def upper_stand(m):
    run, rise = STAND_E-BOX_E, STAND_T-STAND_B
    def slope(x):
        return STAND_T-(x-BOX_E)*rise/run
    # Precast ends and a shadowed concourse above the lower stadium deck.
    south = [(BOX_E, S, -1), (46.4, S, -1), (46.4, S, 12.6), (STAND_E, S, 12.6),
             (STAND_E, S, STAND_B), (BOX_E, S, STAND_T)]
    # Fan from the upper corner so the concave notch stays open.
    poly(m, south[-1:]+south[:-1], CREAM)
    poly(m, [(x, N, z) for x, y, z in (south[-1:]+south[:-1])][::-1], CREAM)
    m.quad((46.4, S, -1), (46.4, N, -1), (46.4, N, 12.6), (46.4, S, 12.6), SHADE)
    m.quad((46.4, N, 12.6), (STAND_E, N, 12.6), (STAND_E, S, 12.6), (46.4, S, 12.6), JOINT)
    m.quad((46.4, S, 8.85), (STAND_E, S, 8.85), (STAND_E, N, 8.85), (46.4, N, 8.85), "b5b3aa")
    m.quad((STAND_E, S, 6), (STAND_E, N, 6), (STAND_E, N, 8.85), (STAND_E, S, 8.85), CREAM)
    m.quad((STAND_E, S, 12.6), (STAND_E, N, 12.6), (STAND_E, N, STAND_B), (STAND_E, S, STAND_B), CREAM)
    for i in range(11):
        m.box(47.9, S+.6+i*(N-S-1.2)/10, 8.85, .6, .6, 3.75, CREAM, top=False)
    mouths = (-33, -16.5, 0, 16.5, 33)
    if m.detail:
        rows = 22
        dx, dz = run/rows, rise/rows
        aisles = [y+k for y in mouths for k in (-2, 6.2)][:-1]
        for i in range(rows):
            x, z = STAND_E-i*dx, STAND_B+i*dz
            m.quad((x, S, z), (x, N, z), (x-dx, N, z), (x-dx, S, z), BENCH)
            m.quad((x-dx, S, z), (x-dx, N, z), (x-dx, N, z+dz), (x-dx, S, z+dz), "858c91")
            for y in aisles:
                m.quad((x, y-.55, z+.04), (x, y+.55, z+.04), (x-dx, y+.55, z+.04),
                       (x-dx, y-.55, z+.04), "959a9c")
    else:
        m.quad((STAND_E, S, STAND_B), (STAND_E, N, STAND_B), (BOX_E, N, STAND_T),
               (BOX_E, S, STAND_T), BENCH)
    for y in mouths:
        m.prism([(39.6, y-1.2), (43, y-1.2), (43, y+1.2), (39.6, y+1.2)],
                slope(43)-.5, slope(39.6)+.7, "b9bcb9", cap=SHADE)
        m.quad((43.05, y-.95, slope(43)), (43.05, y+.95, slope(43)),
               (43.05, y+.95, slope(39.6)+.5), (43.05, y-.95, slope(39.6)+.5), SHADE)
    if m.detail:
        for z in (.6, 1.1):
            m.beam((STAND_E-.1, S, STAND_B+z), (STAND_E-.1, N, STAND_B+z), .04, STEEL, 4)
        for i in range(22):
            y = S+.1+i*(N-S-.2)/21
            m.beam((STAND_E-.1, y, STAND_B), (STAND_E-.1, y, STAND_B+1.1), .035, STEEL, 4)
    for y in (S+.12, N-.12):
        m.beam((STAND_E, y, STAND_B+.5), (BOX_E, y, STAND_T+.5), .2, COPING, 4)


def build(m):
    hall(m)
    west_range(m)
    pavilion(m)
    gym(m)
    south_entrance(m)
    press_box(m)
    upper_stand(m)
