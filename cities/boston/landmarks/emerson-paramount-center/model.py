"""Emerson Paramount Center: a 1932 movie palace front, a granite arcade
front and one long residence hall running back to Mason Street.

Plan positions are metres east and north of the Mason Street survey record.
Heights are survey elevations. S() and Z() bring both to the model origin.
"""
from math import sin, pi
from art import (ashlar, brick, glass, glow, lit, metal,
                 standing_seam, window, edges, along)

EAST, GROUND = 32, 8.03


def S(*ring): return [(x-EAST, y) for x, y in ring]
def Z(level): return level-GROUND


PLACE = dict(
    name="Emerson Paramount Center", group="attraction", order=40,
    at=[-71.0629210, 42.3538212], angle=0, detail=52,
    view=[43, 1, 12, 19.9, 42, -109], anchor=[44, -13, 31],
    # The survey joins this site to the opera house and a tower in one mesh.
    # Only the Mason Street record is replaced whole. The rest is clipped.
    replace=[S((-15.4, -1.8), (14, -3.8), (14.4, 1.9), (-12.4, 4))],
    buildingCut=[
        S((-15.6, -2), (14, -4), (25.1, -4.4), (82, -4.4), (90.8, 10.2),
          (89.4, 11.5), (64.5, 16.7), (-3.3, 22.6)),
        S((25.1, -17.4), (37.3, -19.75), (60.4, -20.85), (80, -4), (25.1, -4)),
        S((60.4, -20.8), (67.5, -23.9), (70.8, -24.5), (82.3, -5), (79.9, -3), (60.4, -3))])

LIMESTONE = ashlar("d6cdbf")
STONE = "ddd5c8"
CARVED = "bdb2a2"
GRANITE = ashlar("8f918f")
GRANITE_TRIM = "a5a6a2"
SLATE = standing_seam("4d535a")
PANEL = metal("98a2a8")
PANEL_DARK = metal("747f87")
SEAM = metal("828d94")
FRAME = "5b656c"
COPING = "c9cccb"
ROOF = "50565b"
NAVY = "26334f"
MARBLE = "2c3a37"
GLASS = glass("3e4e59")
ROOM = window("5b6469")
RED = glow("f2563c")
AMBER = glow("ffb83e")
CORAL = glow("ff8d78")


def lights_on(*key):
    """One fixed scatter of occupied rooms, shared by both detail levels."""
    n = 17
    for k in key:
        n = (n*31+k*57+11) % 1009
    return n % 9 < 2


def slab(m, ring, low, high, wall, parapet=.7, roof=ROOF, edge=COPING):
    """A flat roof behind a thin raised edge."""
    m.prism(ring, low, high, wall, cap=roof)
    for w in m.walls(ring):
        w.box(w.length/2, high, w.length, .35, parapet, edge, -.18)


def rooms(w, key, rows, margin=1.2, pitch=2.75, width=1.45, height=1.75):
    n = max(1, round((w.length-2*margin)/pitch))
    for r, z in enumerate(rows):
        for i in range(n):
            s = margin+(w.length-2*margin)*(i+.5)/n
            if w.model.detail:
                w.panel(s, z-.12, width+.24, height+.24, FRAME, .05)
                w.panel(s-width/2+.17, z, .06, height, COPING, .11)
            w.panel(s, z, width, height, ROOM if lights_on(key, r, i) else GLASS, .08)


def seams(w, low, high, step=3.3):
    if not w.model.detail:
        return
    z = low
    while z < high-.4:
        w.panel(w.length/2, z, w.length, .09, SEAM, .035)
        z += step


def residence(m):
    # Dormitory floors, continuous from the Mason Street setback to the
    # wall that stands behind the arcade front.
    tall = S((-3.4, 5), (14.1, 3.7), (25.2, 2.9), (42.4, 1.7), (78.5, -1.6),
             (78.5, 13.2), (61.3, 16.2), (38, 18.6), (-3.4, 21.4))
    slab(m, tall, Z(27.2), Z(41.05), PANEL)
    floors = [Z(28.7), Z(31.8), Z(34.9), Z(38)]
    ws = m.walls(tall)
    for k in (0, 3, 5, 6, 7, 8):
        rooms(ws[k], k, floors)
    for w in ws:
        seams(w, Z(30.95), Z(41), 3.1)
    # Blank panelled end that rises over the old arcade.
    if m.detail:
        for i in range(1, 6):
            ws[4].panel(i*ws[4].length/6, Z(33.5), .08, 7.4, SEAM, .04)

    # The five-storey Mason Street wing with its skewed street wall.
    # Its south edge tucks inside the residence, where lidar shows no ledge.
    low = S((-15.45, -1.85), (14, -3.85), (25.2, -4.3), (25.2, 3.3), (42.4, 2.1), (78.3, -1.2),
            (78.3, 13.3), (64.5, 16.6), (-3.3, 22.5))
    slab(m, low, -1.2, Z(30), PANEL_DARK, .75)
    street = m.wall(low[8], low[0])
    alley = m.wall(low[0], low[1])
    north = m.wall(low[7], low[8])
    levels = [Z(14.3), Z(18.1), Z(21.9), Z(25.7)]
    rooms(street, 21, levels, 1.1, 3.1, 2.15, 2.15)
    rooms(alley, 22, levels, 1.4, 4.1, 1.5, 1.9)
    rooms(north, 23, levels[3:], 1.5, 4.4, 1.5, 1.7)
    base = Z(9)
    street.box(street.length/2, Z(13.3), street.length+.3, .34, .32, COPING, .1)
    street.panel(street.length/2, base-.9, street.length, 5.2, "6b6d6c", .06)
    for s, wide, tint in [(4.4, 4.5, metal("656f75")), (10.3, 4.5, metal("656f75")),
                          (17.4, 5.6, GLASS), (23.7, 3.1, window("6f706a"))]:
        street.panel(s, base, wide, 3.35, tint, .12)
        if m.detail:
            street.box(s, base+3.35, wide+.35, .45, .2, COPING, .2)
            for i in range(1, 5):
                if s < 12:
                    street.panel(s, base+i*.67, wide, .05, FRAME, .15)
                else:
                    street.panel(s-wide/2+i*wide/5, base, .07, 3.35, FRAME, .15)
    if m.detail:
        for z in levels:
            street.box(street.length/2, z-.72, street.length, .1, .16, SEAM, .05)
        m.light(*street.xy(17.4, 2), base+3, 7, "ffc886")

    # The stair and riser block that steps out over the alley.
    riser = S((14.1, -4), (22.3, -4.5), (22.6, 3), (14.4, 3.7))
    slab(m, riser, Z(29.5), Z(43.7), PANEL_DARK, .8)
    w = m.wall(riser[0], riser[1])
    for r, z in enumerate(floors):
        w.panel(w.length/2, z, 1.1, 1.75, ROOM if r == 1 else GLASS, .08)


def rooftop(m):
    # Pale ribbed-metal penthouse with an open well cut from one corner.
    plan = S((26, 5), (33.6, 4.4), (33.6, 11.2), (41.4, 10.6), (41.4, 3.8),
             (42.2, 3.75), (42.2, 17.2), (26, 18.5))
    m.prism(plan, Z(41), Z(48.65), standing_seam("bcc5c8"), cap=standing_seam("d0d6d6"))
    front = m.wall(plan[1], plan[4])
    front.box(front.length/2, Z(41), front.length, .3, 7.65, standing_seam("bcc5c8"), -.15)
    m.box(37.5-EAST, 7.5, Z(41), 5.2, 4.4, 5.4, metal("a6afb1"))
    m.box(37.5-EAST, 7.3, Z(46.4), 2.6, 2.7, 1.1, metal("d1d4d0"))
    # Cooling towers in their screen.
    m.box(12-EAST, 13.1, Z(41), 7.6, 11.3, 5.2, metal("8b969b"), top="6b757a", bottom=False)
    for x, y, w, d in [(8.3, 13.1, .3, 11.6), (15.7, 13.1, .3, 11.6),
                       (12, 7.4, 7.6, .3), (12, 18.8, 7.6, .3)]:
        m.box(x-EAST, y, Z(41), w, d, 7, metal("aab3b6"))
    for dx in (-1.75, 1.75):
        for y in (11.1, 15.1):
            m.column(12+dx-EAST, y, Z(46.2), 1.45, .8, metal("d4d8d6"), 12 if m.detail else 7,
                     cap="39444a")
            if m.detail:
                for a in (0, pi/3, 2*pi/3):
                    m.box(12+dx-EAST, y, Z(47.02), 2.6, .26, .08, metal("e1e4e2"), a)
    if m.detail:
        m.box(21-EAST, 17.4, Z(41.4), 9.3, .6, .55, metal("c4cac9"))
        m.box(20.7-EAST, 6.1, Z(41), 5.4, .7, 1, metal("b9c0c0"), -.08)
        m.box(23.8-EAST, 13, Z(41), 2, 1.7, 1.8, metal("c5cac8"))
        m.box(18.3-EAST, -1.1, Z(43.7), 2.1, 1.4, .9, metal("c5cac8"))
        for x, y, s in [(1.4, 13, .7), (47.2, 6.4, 1), (51, 12.6, .7), (55, 3.7, .9),
                        (59.4, 14.2, .8), (62.2, 3.2, 1.1), (66.6, 9.8, .7), (71.5, 5, .8)]:
            m.box(x-EAST, y, Z(41.05), s, s, .85, metal("ccd0cd"))


def auditorium(m):
    stage = S((25.2, -17.3), (38.6, -18), (38.6, 1.9), (25.2, 2.9))
    house = S((38.6, -19.95), (60.4, -20.95), (63.9, -22.5), (66.9, -23.7), (79.2, -2.8),
              (78.4, -1.5), (38.6, 1.9))
    slab(m, stage, -1.2, Z(28.95), brick("95614f"), .6)
    slab(m, house, -1.2, Z(27.35), brick("95614f"), .3)
    for x, y, w, d in [(30.9, -6.7, 4, 2.1), (30.9, -9.8, 4, 2.1)]:
        m.box(x-EAST, y, Z(28.95), w, d, 1.1, metal("b26f5d"))
    m.box(28.3-EAST, .2, Z(28.95), 1.4, 1.4, .7, metal("c98f7a"))
    if m.detail:
        for x, y in [(47, -4.6), (56, -15.8), (68.4, -4.8), (67.2, -11.6)]:
            m.box(x-EAST, y, Z(27.35), 1.1, 1.8, .9, metal("aeb6b6"))


def movie_front(m):
    a, b = S((67.6, -24.1), (79.9, -3.1))
    w = m.wall(a, b)
    n, base, c = w.length, Z(7.3), 12.15
    # Stepped limestone screen: outer wings, shoulders and fluted pylons.
    for s, wide, top, deep in [(2.75, 5.5, 28.6, 1.1), (n-2.75, 5.5, 28.6, 1.1),
                               (c, n-11, 30.1, 1.2)]:
        w.box(s, base+3.3, wide, deep, Z(top)-base-3.3, LIMESTONE, -deep/2, top=STONE)
        w.box(s, Z(top), wide+.06, deep+.12, .16, STONE, -deep/2)
    for d in (-1, 1):
        s = c+d*4.45
        w.box(s, base+3.3, 3.1, 1.6, Z(31.1)-base-3.3, LIMESTONE, -.55, top=STONE)
        w.box(s+d*1.85, base+3.3, .6, 1.4, Z(30.6)-base-3.3, LIMESTONE, -.6, top=STONE)
        w.panel(s, Z(28.7), 2.1, 1.9, CARVED, .3)
        if m.detail:
            for i in range(7):
                w.box(s-1.08+i*.36, base+7.2, .15, .13, 13.8, STONE, .3)
            for i in range(3):
                w.box(s-.6+i*.6, Z(29), .3, .16, 1.15, STONE, .35)
        # Bronze grilles and plain medallions. No emblem or lettering.
        s = c+d*9.35
        w.panel(s, base+7.2, 1.95, 9.5, "384640", .06)
        if m.detail:
            for i in range(3):
                w.box(s-.6+i*.6, base+7.2, .09, .08, 9.5, metal("65756b"), .1)
            for i in range(10):
                w.box(s, base+7.5+i, 1.9, .08, .1, metal("65756b"), .1)
        ring = []
        for i in range(12):
            t = 2*pi*i/12
            ring.append(w.pt(s+.95*sin(t), base+18.7+.95*sin(t+pi/2), .09))
        for p, q in edges(ring):
            m.tri(w.pt(s, base+18.7, .09), q, p, CARVED)
            if m.detail:
                m.beam(p, q, .1, STONE, 4)
    # Black marble entrance under the canopy.
    w.box(n/2, base-.9, n, .9, 4.2, MARBLE, -.6, top=False)
    for s, wide, tint in [(3, 4, GLASS), (8.8, 4.6, window("b58248")), (15.5, 4.6, window("b58248")),
                          (21.2, 4, GLASS)]:
        w.panel(s, base+.05, wide, 2.6, tint, -.1)
        if m.detail:
            for i in range(5):
                w.panel(s-wide/2+i*wide/4, base+.05, .11, 2.6, "7a4a35", -.06)
    if m.detail:
        w.box(12.15, base, 1.5, .8, 3.2, "6a5138", .1)

    # Marquee: a navy canopy, blank message band and stepped neon crest.
    out, deep = 1.65, 3.3
    w.box(n/2, base+3.3, n-.3, deep, .55, NAVY, out)
    if m.detail:
        for i in range(24):
            w.box(.8+i*(n-1.6)/23, base+3.2, .16, deep-.4, .08, AMBER, out)
    w.box(n/2, base+3.85, n-.5, deep-.15, 1.95, NAVY, out)
    w.panel(n/2, base+4.35, n-2.3, 1, lit("e8c6b8"), 3.3)
    for z in (3.93, 5.5):
        w.box(n/2, base+z, n-.45, deep-.1, .24, RED if z < 5 else AMBER, out+.09)
    for s, wide, high in [(n/2, n-3, .62), (n/2, n-9.5, 1.08), (n/2, 5, 1.62)]:
        w.box(s, base+5.8, wide, .5, high, NAVY, 2.95)
        w.box(s, base+5.8+high, wide+.1, .6, .16, AMBER, 2.95)
        w.panel(s, base+5.72+high, wide, .11, RED, 3.24)
    for s in (.27, n-.27):
        side = -1 if s < 1 else 1
        w.box(s+side*.1, base+4.35, .12, 2.4, 1, lit("e8c6b8"), out)
        w.box(s, base+5.8, .3, 1.8, 1, NAVY, 2.1)
        w.box(s, base+6.8, .36, 1.9, .16, AMBER, 2.1)
        w.box(s, base+5.8, .3, .7, 2.1, RED, .6)
    if m.detail:
        for s in (5.5, 9.1, 15.2, 18.8):
            w.box(s, base+6.04, 1.8, .06, .11, "d9dee1", 3.25)
            w.box(s, base+6.22, 1.2, .06, .1, "d9dee1", 3.25)
        for s in (1.7, 6.1, n-6.1, n-1.7):
            m.beam(w.pt(s, base+9.2, .1), w.pt(s, base+6, 2.4), .05, "7f5b4b")

    # Projecting blade sign. Eight blank fields keep its rhythm without a name.
    low, top = base+9.6, base+28.6
    w.box(c, low+1.6, .95, 1.75, top-low-1.6, NAVY, 2.55)
    w.box(c, low+1.6, .85, 1.35, 14.1, NAVY, 1.05)
    w.box(c, low+15.7, .75, .7, 2.5, NAVY, 1.35)
    for i, (d, h) in enumerate([(1.3, .45), (1.9, .5), (2.5, .5)]):
        w.box(c, low+.15+i*.48, .8+.1*i, d, h, RED if i % 2 else AMBER, 1.9)
    w.box(c, top, 1, 1.45, .22, AMBER, 2.55)
    w.box(c, low+1.6, 1.02, .24, top-low-.6, AMBER, 1.62)
    pitch = (top-low-1.75)/8
    for side in (-1, 1):
        def face(o, z, wide, high, tint, lift):
            p = [w.pt(c+side*lift, z+dz, o+dx) for dx, dz in
                 ((-wide/2, 0), (wide/2, 0), (wide/2, high), (-wide/2, high))]
            m.quad(*(p if side > 0 else p[::-1]), tint)
        for i in range(8):
            z = low+1.75+i*pitch
            face(2.63, z+pitch-.09, 1.55, .09, "dbe0e2", .5)
            face(2.63, z+.55, .7, pitch-1.05, CORAL, .5)
            if m.detail:
                face(2.63, z+.8, .34, pitch-1.55, NAVY, .53)
                tint = (RED, AMBER, CORAL)[i % 3]
                if 2 < i:
                    face(.98, z-.6, .46, .46, tint, .45)
                for j in range(4):
                    o = 1.62+.11*(-1)**j
                    face(o, z+j*pitch/4, .16, pitch/4, RED, .54)
        for o, z, wide, high in [(.42, low+1.65, .1, 14), (.98, low+15.6, 1.1, .11),
                                 (1.02, low+15.7, .1, 2.45), (.98, low+1.7, .55, .1),
                                 (.72, low+2, .09, 3.4), (1.22, low+2, .09, 3.4)]:
            face(o, z, wide, high, AMBER, .46)
    if m.detail:
        for z in (low+4, low+13.5):
            m.beam(w.pt(c, z, -.5), w.pt(c, z, 1), .09, FRAME, 4)
        for d in (-1, 1):
            m.beam(w.pt(c+d*3.2, Z(31), -.6), w.pt(c, base+26.6, 1.8), .07, FRAME, 4)
    m.light(*w.xy(c, 4.2), base+3.2, 12, "ffad55")
    m.light(*w.xy(c-4.2, 2.4), base+13, 8.5, "ff7a50")
    m.light(*w.xy(c+4.2, 2.4), base+13, 8.5, "ff7a50")


def arcade_front(m):
    a, b = S((79.9, -3.1), (89.2, 11.4))
    body = [a, b, *S((78.45, 13.3), (78.45, -1.6))]
    w = m.wall(a, b)
    n, base = w.length, Z(7.3)
    cornice = Z(25.6)
    m.prism(body, -1.7, cornice, GRANITE, cap=False)
    # Slate mansard and the glass lean-to behind it.
    inset = [w.xy(.35, -1.1), w.xy(n-.35, -1.1), body[2], body[3]]
    m.prism(body, cornice, Z(28.6), SLATE, cap=ROOF, roof=inset)
    foot, head = Z(28.65), Z(34.2)
    lo = [w.pt(1.3, foot, -1.7), w.pt(n-1.1, foot, -1.7)]
    hi = [(78.6-EAST, -.7, head), (78.6-EAST, 12.4, head)]
    # The street and the rear wall are not parallel, so the glass is ruled.
    for i in range(7):
        m.quad(along(*lo, i/7), along(*lo, (i+1)/7), along(*hi, (i+1)/7), along(*hi, i/7),
               glass("8ea6a7"))
    m.tri(lo[0], hi[0], (78.6-EAST, -.7, foot), glass("71878c"))
    m.tri(lo[1], (78.6-EAST, 12.4, foot), hi[1], glass("71878c"))
    for i in range(8 if m.detail else 0):
        m.beam(along(*lo, i/7), along(*hi, i/7), .07, metal("d2d8d6"), 4)
    for t in (.33, .67) if m.detail else ():
        m.beam(along(lo[0], hi[0], t), along(lo[1], hi[1], t), .06, metal("d2d8d6"), 4)

    centres = [f*n for f in (.086, .193, .305, .482, .668, .789, .914)]
    # Seven bays: three narrow, one broad, three narrow.
    for r, (z, h) in enumerate([(6, 2.95), (10.25, 3), (14.15, 2.9)]):
        for i, s in enumerate(centres):
            wide = 2.1 if i == 3 else 1.2
            steps = 8 if m.detail else 4
            w.arch(s, base+z-.08, wide+.5, h+.36, GRANITE_TRIM, .06, steps)
            w.arch(s, base+z, wide, h, ROOM if lights_on(41, r, i) else GLASS, .11, steps)
            if m.detail:
                w.box(s, base+z-.24, wide+.7, .3, .18, GRANITE_TRIM, .12)
                w.panel(s, base+z, .07, h-.1, FRAME, .15)
                w.panel(s, base+z+h*.48, wide, .07, FRAME, .15)
        if r:
            w.box(n/2, base+z-.72, n, .3, .24, GRANITE_TRIM, .1)
    # Street level: two glazed shops beside a rusticated central arch.
    for s, wide, tint in [(3.25, 5.4, window("c9b998")), (13.75, 5.6, GLASS)]:
        w.panel(s, base+.45, wide, 4.45, tint, .1)
        w.box(s, base+3.35, wide, .3, .22, FRAME, .16)
        if m.detail:
            for i in range(6):
                w.box(s-wide/2+i*wide/5, base+.4, .12, .14, 4.5, FRAME, .14)
    if m.detail:
        w.box(13.75, base+3.55, 5.6, .5, .6, "8d3d32", .3)
    for s in (.25, 6.55, 10.35, n-.25):
        w.box(s, base-.9, .55, .36, 6.2, GRANITE_TRIM, .12)
    w.arch(.482*n, base, 3.05, 4.95, GRANITE_TRIM, .16, 10)
    w.arch(.482*n, base, 2.25, 4.45, window("a28e6b"), .22, 10)
    w.panel(.482*n, base+2.75, 2.25, .2, FRAME, .26)
    w.box(n/2, base+5.15, n, .55, .42, GRANITE_TRIM, .15)
    w.box(n/2, cornice-.95, n, .5, .4, GRANITE_TRIM, .12)
    w.box(n/2, cornice-.32, n+.1, 1.25, .42, GRANITE_TRIM, .35)
    if m.detail:
        for i in range(29):
            w.box(.35+i*(n-.7)/28, cornice-.62, .22, .75, .32, GRANITE_TRIM, .3)
    for i, f in enumerate((.09, .3, .485, .68, .9)):
        s = f*n
        w.box(s, cornice+.1, 1.45, 1.35, 2.5, SLATE, -.5, top="5e646a")
        w.panel(s, cornice+.5, .95, 1.7, ROOM if i in (1, 4) else GLASS, .22)
        if m.detail:
            w.box(s, cornice+2.5, 1.7, 1.55, .16, GRANITE_TRIM, -.45)


def build(m):
    residence(m)
    rooftop(m)
    auditorium(m)
    movie_front(m)
    arcade_front(m)
