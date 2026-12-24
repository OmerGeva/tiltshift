"""Petco Park. A blue bowl under a white steel canopy, sandstone garden
buildings around it and a brick warehouse holding the left-field corner.

Plan coordinates are metres east and north of the survey origin. Heights in
this file are survey elevations. up() moves them to the local ground.
"""
from math import cos, sin, pi, hypot, radians
from art import (along, circle, rectangle, edges, metal, turf, clay, lit, ashlar,
                 brick, curtain, glass, warm, display, standing_seam)
from architecture import stand, section

PLACE = dict(
    name='Petco Park',
    at=[-117.157, 32.707],
    angle=0,
    group='stadium',
    order=1,
    detail=70,
    replace=[],
    anchor=[-4.7, 40, 20],
    view=[-1, 18, 12, 17.15, 50, -14],
)

DATUM = 4.45
FIELD = 5.65             # turf 4.7 m, lifted clear of the smoothed ground
SEAT = "2f4a70"
SEAT2 = "28405f"
STEEL = "eef0ec"
FRAME = metal("e3e7e6")
STUCCO = "dcc6a0"
PALE = "e6d6b8"
SAND = ashlar("c79f68")
ROOF = "cfc5b2"
SLAB = "cbc4b6"
DARK = "3a4650"
NAVY = "25364f"
BRICK = brick("a9573f")
TRACK = clay("b5714c")
DIRT = clay("c98d61")
GRASS = turf("5f9f49")
STRIPE = turf("73b157")
CHALK = "fff8e8"
PANE = glass("4a6270")

HOME = (-4.7, 4.6)
WALL = [(-4.8,-8.3),(4,-6.3),(11.2,0),(25.6,17.6),(32,32),(41.6,48),(62.4,65.6),
        (65.4,72),(61.6,77),(60.8,88.8),(45,103.6),(28.8,118.4),(19.2,124.4),(8,125.6),
        (-20.8,125.3),(-33.6,124.4),(-41.6,116),(-57,100.6),(-72.8,84.8),
        (-73.2,76.3),(-73.4,70.4),(-54.4,54.4),(-54.4,48),(-33.6,14.4),(-20.8,0),(-13,-6.3)]
LAWN = [(-4.8,-4.4),(4.8,-.4),(22.4,19.2),(30.4,33.6),(38.4,49.6),(56,65.6),(56.6,84.6),
        (40,99.6),(19.2,118.2),(6.4,120.4),(-8,120.4),(-31,118.4),(-54,96.4),(-68.4,81.6),
        (-68.6,73),(-50.6,54.6),(-49.6,47),(-32,17.6),(-16,.8)]

# The bowl, from the left-field corner clockwise as seen from the outfield:
# field rail, terrace rail, upper rail, canopy lip and canopy back.
BOWL = [
    ((-73.4,70.6),(-79.3,75.6),(-83.5,75.6),(-96.3,75.6),(-107.5,75.6)),
    ((-55,52),(-79,49),(-83,49),(-96,50),(-107.3,50)),
    ((-53,45),(-78.6,36),(-82.5,35),(-95.5,31),(-107,28)),
    ((-44.6,31),(-69,23),(-73,21),(-86,17),(-97,13.6)),
    ((-38,20.6),(-59,8),(-63,6),(-74,-.4),(-82.7,-7.3)),
    ((-32.8,12.5),(-50.5,-1.5),(-54,-4.5),(-63.8,-12.5),(-72,-20)),
    ((-30.4,9.4),(-47,-4),(-51,-8),(-60,-17),(-68,-25)),
    ((-26,4.4),(-41,-9),(-44,-14),(-52,-25),(-59,-33)),
    ((-20.9,-.8),(-35,-15),(-38,-20),(-45,-32),(-50,-42)),
    ((-16,-4.8),(-28,-22),(-31,-27),(-36,-40),(-40,-50)),
    ((-11.4,-7.2),(-21,-27.5),(-23,-33.5),(-26,-45.5),(-29,-56)),
    ((-4.8,-8.8),(-6,-33.6),(-6.5,-37.8),(-8,-50),(-9,-61)),
    ((1.4,-7.4),(7,-32.5),(7.4,-36.8),(8,-48.4),(9,-59.8)),
    ((5.2,-5.8),(15,-26),(17,-31.6),(19,-45),(21,-55.6)),
    ((11.8,.2),(22,-19),(24.4,-24.4),(29,-38),(32,-49)),
    ((16.6,6),(28,-12),(31,-18),(37,-31),(42,-42)),
    ((21,11.2),(34,-6.8),(37,-12),(44,-23),(51,-33)),
    ((26,17.4),(39,-1.6),(43,-6),(51,-16),(59,-25)),
    ((29,24),(43.5,3),(47,-.4),(56,-11.3),(64,-19)),
    ((32.4,31.6),(51,11),(54.4,8.6),(66,1),(75.8,-3.6)),
    ((34.6,35.6),(53,15),(57,13),(69,6.8),(78,2)),
    ((39,43),(57,22),(61,20),(73,15),(84,11)),
    ((43,48.8),(61,29.4),(65,27.8),(78,24),(89,21)),
    ((50,54.9),(65,36.4),(69,35),(83,33),(96,31.6)),
    ((57,60.7),(69.6,42),(73.8,42),(87.5,41),(98.8,39)),
    ((62.6,65.6),(70,56),(74,56),(87.5,56),(99,56)),
    ((65.6,71.8),(70,72.6),(74.4,72.6),(87.5,72.6),(99,72.6)),
]
FRONT, TERRACE, UPPER, LIP, BACK = [list(r) for r in zip(*BOWL)]
GAPS = (4, 18)          # the two light towers interrupt the canopy here


def up(z):
    return z-DATUM


def ccw(ring):
    turn = sum(a[0]*b[1]-b[0]*a[1] for a, b in edges(ring))
    return list(ring) if turn > 0 else list(ring)[::-1]


def slab(m, ring, low, high, side, cap=None):
    ring = ccw(ring)
    m.prism(ring, up(low), up(high), side, cap or side)


def deck(m, front, back, low, high, rows, paint, base, wall=SLAB):
    stand(m, front, back, up(low), up(high), rows, paint, wall, base=up(base))


def oriented(x, y, degrees):
    c, s = cos(radians(degrees)), sin(radians(degrees))
    return lambda u, v: (x+u*c-v*s, y+u*s+v*c)


def block(at, u0, u1, v0, v1):
    return [at(u0,v0), at(u1,v0), at(u1,v1), at(u0,v1)]


def field(m):
    z = up(FIELD)
    m.prism(WALL, up(3.4), z, TRACK)
    m.cap(LAWN, z+.05, GRASS)
    # Bank the outfield track over the ground that rises toward the park.
    outer = [(60.8,88.8),(45,103.6),(28.8,118.4),(19.2,124.4),(8,125.6),(-20.8,125.3),
             (-33.6,124.4),(-41.6,116),(-57,100.6)]
    inner = [(56.6,84.6),(40,99.6),(24.2,113.7),(16.6,118.6),(6.4,120.4),(-18,120.4),
             (-31,118.4),(-39,111),(-54,96.4)]
    rise = [.05,.4,.95,1.15,1.15,1.15,1.15,.7,.05]
    for i in range(8):
        m.quad((*inner[i+1],z+.06), (*inner[i],z+.06),
               (*outer[i],z+rise[i]), (*outer[i+1],z+rise[i+1]), TRACK)
    if m.detail:
        for k in range(-13, 13, 2):
            ring = LAWN
            for s, edge in ((1, k*6.1), (-1, (k+1)*6.1)):
                out = []
                for p, q in edges(ring):
                    u, v = s*(p[0]-HOME[0]-edge), s*(q[0]-HOME[0]-edge)
                    if u >= 0:
                        out.append(p)
                    if u*v < 0:
                        out.append(along(p, q, u/(u-v)))
                ring = out
                if not ring:
                    break
            if len(ring) > 2:
                m.cap(ring, z+.085, STRIPE)
    at = oriented(*HOME, 45)
    mound = at(13.04, 13.04)
    n = 30 if m.detail else 12
    arc = [(mound[0]+28.96*cos(t), mound[1]+28.96*sin(t))
           for t in (radians(-19+218*i/n) for i in range(n+1))]
    m.cap(arc+[at(-1.4,27.4), at(-1.4,-1.4), at(27.4,-1.4)], z+.12, DIRT)
    m.cap(block(at, 1.5, 26.2, 1.5, 26.2), z+.16, GRASS)
    m.cap(circle(*HOME, 4, 18), z+.19, DIRT)
    m.column(*mound, z+.16, 2.74, .25, DIRT, 14, 1.5)
    # The left pole stands on the warehouse corner.
    poles = [((-75.9,75.8), 28), ((66.2,75.5), 27)]
    for (x, y), top in poles:
        reach = .93*hypot(x-HOME[0], y-HOME[1])
        d = hypot(x-HOME[0], y-HOME[1])
        tip = along(HOME, (x,y), reach/d)
        w = m.wall(HOME, tip)
        m.quad(w.pt(1,z+.22,-.09), w.pt(1,z+.22,.09),
               w.pt(w.length,z+.22,.09), w.pt(w.length,z+.22,-.09), CHALK)
        m.column(x, y, z, .22, up(top)-z, lit("f0c63a"), 6)
    if m.detail:
        for u, v in ((27.43,0), (27.43,27.43), (0,27.43)):
            m.box(*at(u,v), z+.17, .5, .5, .12, CHALK, pi/4)
        m.box(*mound, z+.42, .6, .16, .05, CHALK)
        m.cap([at(0,0),at(.43,0),at(.6,.3),at(.3,.6),at(0,.43)], z+.22, CHALK)
        for s in (-1, 1):
            m.edge(rectangle(HOME[0]+s*1.1, HOME[1], 1.2, 1.8), z+.21, .05, CHALK, 3)
    # Padded wall, lower around the seats than across the outfield.
    for i, w in enumerate(m.walls(WALL)):
        high = 7.5 if 8 <= i <= 18 else 6.7
        if m.detail:
            w.box(w.length/2, z, w.length, .4, up(high)-z, NAVY, .2)
        else:
            w.panel(w.length/2, z, w.length, up(high)-z, NAVY, 0)
    # Dugout roofs sit flush with the first rows.
    for a, b in (((-30.6,8.6),(-20.2,-2.6)), ((13.2,1),(23.4,13.4))):
        w = m.wall(a, b)
        w.box(w.length/2, z, w.length, 2.5, 1.2, NAVY, -.9, top="5c7086")


def bowl(m):
    # Survey profile behind home: 5.4 to 8.9 m, 16 m, then 25.4 to 35 m.
    deck(m, FRONT, section(TERRACE, UPPER, 1), 6.6, 9.4, 14, SEAT, 3.4)
    club = section(UPPER, LIP, .55)
    deck(m, TERRACE, club, 16, 20.6, 7, SEAT2, 14.7, PALE)
    rear = section(LIP, BACK, .12)
    deck(m, UPPER, rear, 25.4, 35.4, 13, SEAT, 23.9, PALE)
    for i in range(len(BOWL)-1):
        # Concourse floors stay open behind white steel columns.
        core = section(rear, BACK, .45)
        a, b, c, d = core[i], core[i+1], BACK[i], BACK[i+1]
        for floor in (12.4, 22.2, 27.7):
            if m.detail:
                m.prism(ccw([a, c, d, b]), up(floor-.55), up(floor), PALE, SLAB, bottom=True)
            elif floor != 22.2:
                m.quad((*a,up(floor)), (*c,up(floor)), (*d,up(floor)), (*b,up(floor)), SLAB)
                m.quad((*c,up(floor-.55)), (*d,up(floor-.55)), (*d,up(floor)), (*c,up(floor)), PALE)
        p, q = rear[i], rear[i+1]
        m.quad((*UPPER[i+1],up(9.2)), (*UPPER[i],up(9.2)),
               (*UPPER[i],up(17.6)), (*UPPER[i+1],up(17.6)), DARK)
        w = m.wall(a, b)
        # Walls face away from the field.
        m.quad((*b,up(3)), (*a,up(3)), (*a,up(27.7)), (*b,up(27.7)), STUCCO)
        m.quad((*q,up(27.7)), (*p,up(27.7)), (*p,up(35.9)), (*q,up(35.9)), PALE)
        # Suites and the press level in the shadow of the upper bowl.
        s, t = along(TERRACE[i],UPPER[i],.95), along(TERRACE[i+1],UPPER[i+1],.95)
        m.quad((*t,up(20.8)), (*s,up(20.8)), (*s,up(23.8)), (*t,up(23.8)), curtain("46606e"))
        # Ribbon display along the club deck.
        e, f = TERRACE[i], TERRACE[i+1]
        if m.detail:
            r = m.wall(f, e)
            r.panel(r.length/2, up(14.95), r.length, .85, display("315a86"), .12)
            for k in (0, .5):
                s0 = along(c, d, k)
                m.box(*s0, up(3), .55, .55, up(27.7)-up(3), STEEL)
                g, h = along(c, d, k), along(c, d, k+.5)
                m.beam((*g,up(28.75)), (*h,up(28.75)), .07, FRAME, 4)
                g2 = along(a, b, k)
                m.beam((*g,up(12.4)), (*g2,up(21.7)), .16, STEEL, 4 if m.detail else 3)
            if i % 2:
                v = w.length/2
                w.panel(v, up(3.6), min(5,w.length*.6), 4.6, warm("6b6552"), .1)
                w.panel(v, up(13.2), min(6,w.length*.7), 3, PANE, .1)
    canopy(m)


def canopy(m):
    """The survey canopy: 45.4 m at the lip, 44.5 m at the back."""
    for i in range(len(BOWL)-1):
        if i in GAPS:
            continue
        a, b, c, d = LIP[i], LIP[i+1], BACK[i], BACK[i+1]
        top = [(*a,up(45.4)), (*c,up(44.6)), (*d,up(44.6)), (*b,up(45.4))]
        low = [(x,y,z-.55) for x,y,z in top]
        m.quad(*top, standing_seam("f1f2ed"))
        m.quad(*low[::-1], STEEL)
        for j in range(4):
            m.quad(low[j], low[(j+1)%4], top[(j+1)%4], top[j], STEEL)
        steps = (0, .5) if m.detail else (0,)
        if i+1 in GAPS or i == len(BOWL)-2:
            steps += (1,)
        for t in steps:
            p, q = along(a,b,t), along(c,d,t)
            foot = along(p, q, .16)
            tail = along(p, q, .86)
            m.beam((*tail,up(27.7)), (*tail,up(44.2)), .3, STEEL, 4 if m.detail else 3)
            if m.detail:
                m.beam((*foot,up(35.4)), (*foot,up(44.6)), .22, STEEL, 4)
                m.beam((*tail,up(38.2)), (*along(p,q,.5),up(44.3)), .17, STEEL, 4 if m.detail else 3)
                m.beam((*foot,up(40)), (*along(p,q,-.13),up(44.9)), .16, STEEL, 4 if m.detail else 3)
                m.beam((*foot,up(39.2)), (*tail,up(38.2)), .15, STEEL, 4 if m.detail else 3)
        if m.detail:
            e, f = along(a,c,-.13), along(b,d,-.13)
            m.beam((*e,up(44.95)), (*f,up(44.95)), .2, STEEL, 4 if m.detail else 3)
            for k in range(4):
                g = along(along(a,b,k/4), along(c,d,k/4), -.13)
                h = along(along(a,b,(k+.5)/4), along(c,d,(k+.5)/4), .1)
                g1 = along(along(a,b,(k+1)/4), along(c,d,(k+1)/4), -.13)
                m.beam((*g,up(44.95)), (*h,up(43.5)), .09, STEEL, 3)
                m.beam((*h,up(43.5)), (*g1,up(44.95)), .09, STEEL, 3)
        if i % 3 == 1:
            m.light(*along(along(a,b,.5),along(c,d,.5),.2), up(43), 11, "ffe2ad")


def bank(m, at, v0, v1, low, high, u=0, rows=4, tint="fff6dc"):
    """An array of field lamps. +u is toward the field."""
    a, b = at(u,v1), at(u,v0)
    w = m.wall(b, a) if ((b[0]-a[0])*(at(1,0)[1]-at(0,0)[1])
                         -(b[1]-a[1])*(at(1,0)[0]-at(0,0)[0])) < 0 else m.wall(a, b)
    step = (high-low)/rows
    for j in range(rows):
        lean = .34*j
        if m.detail:
            w.box(w.length/2, up(low+step*j), w.length, .5, step*.24, FRAME, lean)
        if m.detail:
            count = max(4, round(w.length/1.35))
            for k in range(count):
                w.panel(w.length*(k+.5)/count, up(low+step*(j+.28)), .92, step*.66,
                        lit(tint), lean+.44)
            w.box(w.length/2, up(low+step*(j+.3)), w.length-.3, .4, step*.6, DARK, lean+.2)
        else:
            w.panel(w.length/2, up(low+step*(j+.28)), w.length-.4, step*.66, lit(tint), lean+.44)
            if j == rows-1:
                w.box(w.length/2, up(low), w.length-.3, .3, high-low, DARK, lean*.5-.2)
    for s in ((.3, w.length/2, w.length-.3) if m.detail else (.3, w.length-.3)):
        m.beam(w.pt(s,up(low-.4),-.5), w.pt(s,up(high-.15),rows*.34-.75), .16, STEEL, 4 if m.detail else 3)
    m.light(*w.xy(w.length/2,2), up((low+high)/2), 34, "fff0cf")


def canopy_lights(m):
    # Survey returns run from 53.2 to 58.8 m on four roof frames.
    for x, y, angle, half in ((-103.4,56.2,0,12.8), (95.1,57.4,180,12.8),
                              (-58.6,-29.9,45,7), (49.8,-29.6,135,7)):
        at = oriented(x, y, angle)
        bank(m, at, -half, half, 53.3, 58.6, .4)
        for v in (-half*.62, half*.62):
            for dv in (-half*.32, half*.32):
                m.beam((*at(-1.5,v),up(44.6)), (*at(0,v+dv),up(53.4)), .21, STEEL, 4 if m.detail else 3)
            m.beam((*at(4.2,v),up(44.9)), (*at(0,v),up(53.4)), .16, STEEL, 4 if m.detail else 3)


def tower(m, x, y, angle):
    """Paired stucco slabs with a lamp frame between them. +u faces the field."""
    at = oriented(x, y, angle)
    slab(m, block(at,-8.8,4.2,-5,4.6), 3.2, 50.9, STUCCO, ROOF)
    for v0, v1 in ((-5,-3.1), (2.7,4.6)):
        slab(m, block(at,-8.8,4.2,v0,v1), 50.9, 63.3, STUCCO, PALE)
    bank(m, at, -3, 2.6, 52, 68.4, 4.9, rows=9)
    for v in (-2.7, 2.3):
        m.beam((*at(3.4,v),up(51)), (*at(3.4,v),up(67)), .2, STEEL, 4 if m.detail else 3)
    # Balconies stacked between the two halves of the upper bowl.
    for j, z in enumerate((28.6, 33.2, 37.8, 42.4)):
        run = 9.2-1.35*j
        slab(m, block(at,4.2,run,-4.7,4.3), z-.5, z+.55, PALE, SLAB)
        if m.detail:
            m.quad((*at(4.32,-4.1),up(z+.6)), (*at(4.32,3.7),up(z+.6)),
                   (*at(4.32,3.7),up(z+3.5)), (*at(4.32,-4.1),up(z+3.5)), PANE)
            m.edge(block(at,4.4,run,-4.6,4.2), up(z+1.3), .06, FRAME, 3)
    if m.detail:
        w = m.wall(at(-8.8,4.6), at(-8.8,-5))
        for z in (12, 20, 28, 36, 44):
            w.panel(w.length*.34, up(z), .8, 4.6, PANE, .06)
        for z in (10.4, 18.5, 26.6, 34.7, 42.8):
            for q in m.walls(block(at,-8.8,4.2,-5,4.6)):
                q.panel(q.length/2, up(z), q.length, .12, "bda47c", .05)
    m.column(*at(-7.8,-4), up(63.3), .16, .9, lit("ff5448"), 6)


def truss(m, a, b, low, high, bays, r=.24):
    """A plane of white bolted steel between two plan points."""
    for z in (low, high):
        m.beam((*a,up(z)), (*b,up(z)), r, STEEL, 4 if m.detail else 3)
    for k in range(bays+1):
        if not m.detail and k % bays:
            continue
        p = along(a, b, k/bays)
        m.beam((*p,up(low)), (*p,up(high)), r, STEEL, 4 if m.detail else 3)
        if k < bays and m.detail:
            q = along(a, b, (k+1)/bays)
            s, t = (low, high) if k % 2 else (high, low)
            m.beam((*p,up(s)), (*q,up(t)), r*.7, STEEL, 4 if m.detail else 3)


def left_field(m):
    # +u faces the field, +v runs along the scoreboard to the west.
    at = oriented(-64, 124, -45)
    front, back = 21.2, 16.6
    low = [at(front,20), at(front,0), at(front,-20)]
    mid = [at(back,20.4), at(back,0), at(back,-20.4)]
    deck(m, low, mid, 6.9, 9.2, 5, SEAT, 4)
    a = [at(17,20.4), at(17,0), at(17,-20.4)]
    b = [at(3.6,20.4), at(3.6,0), at(3.6,-20.4)]
    deck(m, a, b, 11.2, 17.4, 11, SEAT, 9.8, PALE)
    w = m.wall(a[2], a[0])
    w.panel(w.length/2, up(9.95), w.length, 1.1, display("3f7fa8"), .12)
    slab(m, block(at,-4.6,3.4,-20.4,20.4), 11.6, 12.4, PALE, SLAB)
    # The 2015 video board, 37.7 by 18.7 m, on the surveyed frame.
    slab(m, block(at,-.6,2,-18.85,18.85), 21.3, 39.95, DARK, metal("aab3b5"))
    w = m.wall(at(2.02,-18.85), at(2.02,18.85))
    w.panel(w.length/2, up(21.75), w.length-.9, 17.75, display("3e78a6"), .06)
    slab(m, block(at,-.2,.8,-7,13), 41, 45.8, NAVY, metal("aab3b5"))
    for u in (-3.6, -.8):
        truss(m, at(u,-19.4), at(u,19.4), 12.4, 40.2, 6)
        truss(m, at(u,-15.6), at(u,15.6), 40.2, 46.1, 6, .19)
    for v in (-19.4, -6.5, 6.5, 19.4):
        for z in (12.4, 21, 30.6, 40.2):
            m.beam((*at(-3.6,v),up(z)), (*at(-.8,v),up(z)), .2, STEEL, 4 if m.detail else 3)
        m.beam((*at(-3.6,v),up(4.6)), (*at(-3.6,v),up(12.4)), .42, STEEL, 5)
        m.beam((*at(3.2,v),up(4.6)), (*at(3.2,v),up(12.4)), .42, STEEL, 5)
    for v in (-5.6, 5.6):
        m.beam((*at(-1,v),up(40)), (*at(-1,v),up(65)), .42, STEEL, 5)
        m.beam((*at(-1,v),up(46.2)), (*at(-1,0),up(56.6)), .24, STEEL, 4 if m.detail else 3)
        m.column(*at(-1,v), up(65), .16, .5, lit("ff5448"), 6)
    m.beam((*at(-1,-5.6),up(56.8)), (*at(-1,5.6),up(56.8)), .24, STEEL, 4 if m.detail else 3)
    bank(m, at, -5.8, 5.8, 57.3, 65.1, -.4, rows=5)
    m.column(*at(-1.4,5.6), up(46), .12, 24.6, STEEL, 5, .07)


    slab(m, [(-73.3,85.4),(-63.4,94.6),(-75.9,106.6),(-77,106.6),(-77,85.4)], 4, 7, SLAB)


def right_field(m):
    # +u faces the field, +v runs north along the lower deck.
    at = oriented(83, 123, -135)
    # The outside of the grandstand meets the field wall at a constant setback.
    a = [(61.2,77), (61.2,89), (45.4,104), (29.4,118.8)]
    b = [(80,79), (80,97.4), (64.8,113.4), (45,131.6)]
    deck(m, a, b, 6.9, 13.4, 13, SEAT, 4)
    slab(m, [(62.2,77),(66.2,72.4),(80,72.8),(80,79.2)], 4, 7, SLAB)
    front = [at(20,-22.4), at(20,2), at(20,26)]
    back = [at(-1.2,-22.4), at(-1.2,2), at(-1.2,26)]
    deck(m, front, section(front,back,.36), 19, 22.2, 5, SEAT2, 17.6, PALE)
    deck(m, section(front,back,.4), back, 23.4, 29.5, 9, SEAT, 21.9, PALE)
    w = m.wall(front[0], front[2])
    if w.xy(0,1)[0] > w.xy(0,0)[0]:
        w = m.wall(front[2], front[0])
    w.panel(w.length/2, up(17.8), w.length, 1.05, display("315a86"), .12)
    slab(m, block(at,-13.4,19,-22.4,26), 12, 12.7, PALE, SLAB)
    slab(m, block(at,-13.4,-1.2,-19,24), 21.7, 27.6, PALE, SLAB)
    slab(m, block(at,-11.5,-2,-18,22), 4, 12, STUCCO)
    # Low clubhouse between the stand and the east gate.
    slab(m, [(80,86),(107,86),(107,109),(100,116),(80,97.5)], 4, 22.3, STUCCO, SLAB)
    # Three blank screens hang on the surveyed 40 m frame.
    truss(m, at(-2.2,-19.6), at(-2.2,19.6), 29.5, 40.8, 6)
    truss(m, at(-4.4,-19.6), at(-4.4,19.6), 27.6, 40.8, 6, .2)
    for v in (-19.6, -6.6, 6.6, 19.6):
        m.beam((*at(-2.2,v),up(40.8)), (*at(-4.4,v),up(40.8)), .2, STEEL, 4 if m.detail else 3)
    for v0, v1, tint in ((-19.4,-6.9,"3f7892"), (-6.5,6.5,"396da0"), (6.9,19.4,"3f7892")):
        slab(m, block(at,-1.9,-1.3,v0,v1), 32.6, 40.6, DARK)
        w = m.wall(at(-1.28,v1), at(-1.28,v0))
        if (w.xy(0,1)[0]-w.xy(0,0)[0]) > 0:
            w = m.wall(at(-1.28,v0), at(-1.28,v1))
        w.panel(w.length/2, up(32.95), w.length-.5, 7.3, display(tint), .05)
    for v in (-6.3, 6.3):
        m.beam((*at(-2.2,v),up(40.8)), (*at(-2.2,v),up(60.8)), .4, STEEL, 5)
        m.beam((*at(-2.2,v),up(41)), (*at(-2.2,v*.35),up(52.8)), .22, STEEL, 4 if m.detail else 3)
    m.beam((*at(-2.2,-6.3),up(53)), (*at(-2.2,6.3),up(53)), .24, STEEL, 4 if m.detail else 3)
    bank(m, at, -6.4, 6.4, 53.6, 61, -1.6, rows=5)
    # Sandstone stair tower on the park side.
    slab(m, block(at,-21,-13.4,-8,2), 4, 29.4, SAND, ROOF)
    slab(m, block(at,-21,-16,-8,-3), 29.4, 31.6, SAND, ROOF)
    if m.detail:
        w = m.wall(at(-21,2), at(-21,-8))
        if (w.xy(0,1)[0]-w.xy(0,0)[0]) < 0:
            w = m.wall(at(-21,-8), at(-21,2))
        for z in (9, 13.5, 18, 22.5):
            for s in (2.4, 7.6):
                w.panel(s, up(z), .9, 1.7, PANE, .06)


def warehouse(m):
    """The 1909 brick warehouse, its roof deck and the seats bolted to it."""
    x0, x1, y0, y1 = -108.4, -77, 76.4, 106.8
    plan = [(x0,y0), (x1,y0), (x1,y1), (x0,y1)]
    slab(m, plan, 3.4, 27.4, BRICK, "aa9d8a")
    for i, w in enumerate(m.walls(plan)):
        n = 7
        w.box(w.length/2, up(26.9), w.length+.5, .5, .75, "8e4937", .1)
        w.panel(w.length/2, up(9.6), w.length, .4, "d6c2a3", .07)
        if i != 1:
            w.panel(w.length/2, up(23.7), w.length*.9, 2.5, "32343a", .07)
        for f, z in enumerate((5, 10.9, 15.2, 19.5)):
            for k in range(n):
                s = w.length*(k+.5)/n
                on = (3*k+5*f+2*i) % 7 in (0, 4)
                if m.detail:
                    w.panel(s, up(z+.15), 2.35, 3.05, warm("71828a") if on else PANE, .1)
                    w.panel(s, up(z+1.7), 2.35, .14, "2f3a35", .14)
                elif on:
                    w.panel(s, up(z+.15), 2.35, 3.05, warm("71828a"), .1)
                else:
                    w.panel(s, up(z+.15), 2.35, 3.05, PANE, .1)
    # Balcony seating on the field side, one level at each floor.
    for z in (10.2, 14.6, 19, 23.4):
        slab(m, [(x1,y0),(x1+3.7,y0),(x1+3.7,y1-1),(x1,y1-1)], z-.45, z, STEEL, SLAB)
        w = m.wall((x1+3.7,y0), (x1+3.7,y1-1))
        w.panel(w.length/2, up(z), w.length, .95, NAVY, .03)
        if m.detail:
            for k in range(5):
                m.box(x1+3.5, y0+.4+7.1*k, up(z-4.4), .24, .24, 4, FRAME)
    # Rooftop bleachers, lounge and shade frame.
    slab(m, [(-99.5,y0+.4),(-85,y0+.4),(-85,94.4),(-99.5,94.4)], 27.4, 30.4, STUCCO, ROOF)
    slab(m, [(-97,79),(-89,79),(-89,86),(-97,86)], 30.4, 32.4, metal("a9b2b2"))
    stand(m, [(-78.2,103.6),(-78.2,78)][::-1], [(-83.6,103.6),(-83.6,78)][::-1],
          up(27.6), up(29.8), 4, SEAT, base=up(27.4))
    for x in (-105.5, -100.5):
        for y in (80, 92, 104):
            m.beam((x,y,up(27.4)), (x,y,up(30.7)), .13, FRAME, 4)
    for x in ((-105.5,-104.25,-103,-101.75,-100.5) if m.detail else (-105.5,-103,-100.5)):
        m.beam((x,79,up(30.7)), (x,105,up(30.7)), .13, FRAME, 4)
    # Stucco stair tower and link at the north side.
    slab(m, [(-90,106.8),(-79,106.8),(-79,117.4),(-90,117.4)], 4, 26, STUCCO, SLAB)
    stair = [(-96,106.8),(-90,106.8),(-90,125),(-96,125)]
    slab(m, stair, 4, 35.8, STUCCO, ROOF)
    w = m.wall((-96,125), (-96,106.8))
    w.panel(5.2, up(7), .6, 24, PANE, .06)
    if m.detail:
        for z in (11, 18, 25):
            m.quad(w.pt(7,up(z)), w.pt(12.5,up(z+3)), w.pt(12.5,up(z+3.6)), w.pt(7,up(z+.6)), DARK)
        for y in (110, 121):
            m.box(-93, y, up(35.8), 1.6, 1.3, .7, metal("a9b2b2"))


def terraces(m, ring, low, floors, top, stone, cap=ROOF, bay=8.4, seed=0):
    """Garden buildings: stone below, stucco above and dark deep-set openings."""
    ring = ccw(ring)
    slab(m, ring, low, top, stone, cap)
    for i, w in enumerate(m.walls(ring)):
        if w.length < 5:
            continue
        n = max(1, round(w.length/bay))
        for j in range(floors):
            z = 5.4+j*(top-5.4)/floors
            h = (top-5.4)/floors
            if m.detail:
                w.panel(w.length/2, up(z+h*.88), w.length, .3, PALE, .1)
            for k in range(n):
                on = (5*k+3*j+2*i+seed) % 9 in (1, 5)
                if not m.detail and not on:
                    continue
                w.panel(w.length*(k+.5)/n, up(z+h*.2), w.length/n*.52, h*.46,
                        warm("6f6a58") if on else PANE, .08)


def garden(m):
    # West offices, parallel to 7th Avenue.
    terraces(m, [(-107,-32.6),(-97,-32.6),(-97,-18),(-97,6),(-107,24)],
             3, 3, 23.6, STUCCO)
    slab(m, [(-97,-18),(-81.4,-18),(-76.5,-13.4),(-84,-5.4),(-97,10)], 3, 27.6, PALE, SLAB)
    # The southwest corner leans back like a cliff.
    foot = [(-91,-37.6),(-72,-27.8),(-58,-42.4),(-62,-64),(-71,-66.6)]
    crown = [(-86.2,-43),(-70.8,-32),(-58,-43.4),(-62,-64),(-71,-66.6)]
    m.prism(ccw(foot), up(3), up(27.7), SAND, ROOF, roof=ccw(crown))
    slab(m, [(-80,-46.6),(-69,-34.4),(-60.4,-43),(-68.6,-50.4)], 27.7, 31.2, STUCCO, ROOF)
    terraces(m, [(-81.8,-50.4),(-74.6,-49.2),(-64.4,-60.6),(-70.6,-67)], 3, 5, 35.7, SAND, seed=2)
    # Southern wing with a planted podium in front.
    slab(m, [(-71,-67),(-62,-64),(-24,-92),(-16,-104),(-23,-110.6),(-43,-102),(-58,-89.4)],
         2.5, 12.4, SAND, SLAB)
    terraces(m, [(-66,-69.6),(-57.6,-62.6),(-40,-74.6),(-21.8,-88.6),(-26,-96)], 3, 3, 27.2,
             STUCCO, seed=4)
    slab(m, [(-57.6,-62.6),(-50,-54),(-33,-64),(-22,-82),(-22,-88)], 3, 21.6, PALE, SLAB)
    # The tall stone gate tower and its bridge to the upper concourse.
    terraces(m, [(-25.2,-96),(-16.4,-85.6),(-11.6,-88.8),(-17.6,-101.6)], 3, 5, 35.7, SAND, seed=1)
    terraces(m, [(-17.8,-94.8),(-11.2,-93.6),(-3.8,-98.8),(-9.4,-107.4),(-18.6,-101.4)],
             3, 6, 46.4, STUCCO, bay=6, seed=3)
    bridge = [(-20.8,-84),(-15.2,-86.4),(-.2,-62.2),(-7.4,-60.6)]
    m.prism(ccw(bridge), up(26.4), up(27.7), PALE, SLAB, bottom=True)
    for k in (.25, .6):
        a = along(along(bridge[0],bridge[1],.5), along(bridge[3],bridge[2],.5), k)
        m.column(*a, up(4), .7, up(26.4)-up(4), PALE, 8)
    if m.detail:
        for a, b in ((bridge[0],bridge[3]), (bridge[1],bridge[2])):
            m.beam((*a,up(28.8)), (*b,up(28.8)), .08, FRAME, 4)
    # Raised concourse and walkways between the bowl and its buildings.
    outer = [(-14,-70),(4,-71.4),(24,-64),(42,-53)]
    inner = [(-9,-60),(9,-59),(23,-54),(38,-44)]
    m.prism(ccw(outer+inner[::-1]), up(11.6), up(12.4), PALE, SLAB, bottom=True)
    if m.detail:
        for a, b in zip(outer, outer[1:]):
            for t in (.1, .4, .7):
                m.column(*along(a,b,t), up(4), .32, up(11.6)-up(4), STEEL, 6)
            m.beam((*a,up(13.5)), (*b,up(13.5)), .07, FRAME, 4)
    # Southeast offices along Park Boulevard.
    terraces(m, [(40.4,-55),(54,-68.4),(73,-47.4),(61,-35.4)], 3, 4, 28, SAND, seed=5)
    slab(m, [(45.4,-56.2),(53.8,-65),(57,-61.6),(48.6,-52.8)], 28, 34, STUCCO, ROOF)
    slab(m, [(57,-48),(65,-52),(71,-46.6),(63.4,-38.6)], 28, 31.2, STUCCO, ROOF)
    terraces(m, [(66,-43.4),(73.4,-46.6),(89,-29),(80.4,-22.6)], 3, 5, 35.7, STUCCO, seed=7)
    terraces(m, [(80.4,-22.6),(89,-29),(104,-.4),(92.4,3)], 3, 3, 22.2, SAND, seed=6)
    slab(m, [(63.4,-38.6),(76,-24),(72,-18.6),(58,-31)], 3, 12.4, PALE, SLAB)
    # East building ends in a second leaning wall.
    foot = [(92.4,3),(104,-.4),(109,-1.4),(126,29),(113,41)]
    crown = [(92.4,3),(104,-.4),(109,-1.4),(122,22.6),(107.4,31)]
    m.prism(ccw(foot), up(4), up(27.7), SAND, ROOF, roof=ccw(crown))
    slab(m, [(92.4,6.6),(107.6,-1),(110,3.6),(94.8,14)], 27.7, 35.7, STUCCO, ROOF)
    slab(m, circle(110, 20, 4.6, 14 if m.detail else 8, .4), 27.7, 30.8, STUCCO, ROOF)
    slab(m, [(-107,24),(-97,8),(-84,-6),(-90,4),(-97,13.6),(-107,28)], 26.9, 27.7, PALE, SLAB)
    slab(m, [(-72,-27.6),(-68,-25),(-59,-33),(-50,-42),(-50,-54),(-58,-42.4)], 3, 12.4, STUCCO, SLAB)
    # East terrace and the gate that crosses to the park.
    slab(m, [(99.4,37),(105,34),(116,43),(116,72),(99.4,72)], 4.5, 12.4, STUCCO, SLAB)
    slab(m, [(80,72.8),(106.8,72.8),(106.8,86),(80,86)], 4.5, 26.6, STUCCO, SLAB)
    if m.detail:
        w = m.wall((106.8,72.8), (106.8,86))
        for s in (3.3, 9.9):
            w.panel(s, up(7.8), 4.6, 7, warm("77705c"), .08)
            w.panel(s, up(17), 4.6, 5.4, PANE, .08)


def centre_field(m):
    # Dark batter's eye with a pale rail and low service roof.
    slab(m, [(-20,136),(7.4,136),(7.4,142.4),(-20,142.4)], 5, 18.2, "2d3b3f", SLAB)
    slab(m, [(-21,129.6),(10,129.6),(10,136),(-21,136)], 5, 8.2, NAVY, "4d5a55")
    m.beam((-20,136.2,up(18.45)), (7.4,136.2,up(18.45)), .16, FRAME, 4)
    # Small field-side bleacher at right centre, beyond the wall.
    stand(m, [(28,121),(12,127.2)], [(35,135),(14,137.6)], up(6.2), up(8.4), 5, SEAT, base=up(5))
    if m.detail:
        for x in range(-18, 7, 4):
            m.box(x, 142.52, up(5.4), .4, .3, 12.6, "3b4b4f")


def planting(m):
    # Palms at the western court and southern terraces, positions schematic.
    for i, (x, y) in enumerate(((-102,124),(-101,132),(-90,130),(-84,126),(-83,134))):
        m.tree(x, y, up(6), 11.8+.5*(i%3), "palm")
    for x, y in ((-54,-85),(-46,-93),(-36,-98),(-27,-103)):
        m.tree(x, y, up(12.4), 5.6, "palm")


def build(m):
    field(m)
    bowl(m)
    canopy_lights(m)
    tower(m, -71, -9, 45)
    tower(m, 62.3, -8.4, 135)
    left_field(m)
    right_field(m)
    warehouse(m)
    garden(m)
    centre_field(m)
    planting(m)
