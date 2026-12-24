"""Beach Street vent building, a ventilation stack for the I-93 Dewey Square Tunnel.

Plan, bearing and height come from Boston's 3D survey. The composition of
brick, limestone and granite is an original simplification made by eye.
The fabric art wrap and the base murals are deliberately left out.
"""
from art import ashlar, brick, edges, glass, metal, rectangle

W, L, TOP = 5.04, 19.31, 17.6
PLACE = dict(name="Beach Street Vent Building", at=[-71.05972527, 42.35100586], angle=-12.2,
             group="building", view=[0, 0, 8, 19.5, 55, -38], detail=52,
             replace=[[0, 0, 3.6, 16]])

RED = brick("a9694c")        # north part and north corners
BROWN = brick("8a6250")      # darker flashed brick to the south
CREAM = brick("d9ccb2")      # south corner blocks
STONE = ashlar("c4baa0")     # limestone strips, belt and coping
GRANITE = "aeb0b0"
JOINT = "84888a"
SHAFT = "555351"
DARK = glass("202a2c")
STEEL = metal("4d5a62")
BASE = 2.2                   # top of the granite
CROWN = TOP - .28            # underside of the coping
QUOIN = 1.02
SEAM = .39                   # brick colour change, as a share from the north end
BAYS = 3


def face(wall, s, e, z, top, paint):
    wall.panel((s+e)/2, z, e-s, top-z, paint, 0)


def long_side(m, wall, north):
    """`north` maps a distance from the north end to a distance along the wall."""
    def span(a, b, z, top, paint):
        s, e = sorted((north(a), north(b)))
        face(wall, s, e, z, top, paint)
    seam = SEAM*L
    span(0, seam, BASE, CROWN, RED)
    span(seam, L, BASE, CROWN, BROWN)
    wall.box(north(.45*L), 5.75, .73*L, .22, .68, STONE)
    for share, z in ((.13, 6.43), (.26, 6.43), (SEAM, BASE)):
        wall.box(north(share*L), z, .24, .14, CROWN-z, STONE)
    for z in (3.95, 7.75, 9.85, 11.95):
        s = north(.195*L)
        wall.panel(s, z, .68, .82, DARK, .04)
        if m.detail:
            wall.box(s, z-.12, .84, .16, .12, STONE)
            wall.panel(s, z+.38, .68, .06, STEEL, .06)


def corners(m):
    for y, paint in ((-1, CREAM), (1, RED)):
        for x in (-1, 1):
            # An L of two shallow returns stays inside the shaft wall.
            t, rest = .5, QUOIN-.5
            ex, ey = x*(W/2+.07), y*(L/2+.07)
            legs = ((ex-x*QUOIN/2, ey-y*t/2, QUOIN, t),
                    (ex-x*t/2, ey-y*(t+rest/2), t, rest))
            n = 24 if m.detail else 1
            gap = .03 if m.detail else 0
            step = (CROWN-BASE)/n
            for i in range(n):
                for cx, cy, w, d in legs:
                    m.box(cx, cy, BASE+i*step+gap, w, d, step-2*gap, paint,
                          top=None if m.detail else False, bottom=m.detail)


def crown(m):
    """Three open shafts inside a limestone rim, with crossed steel below it."""
    outer = rectangle(0, 0, W+.26, L+.26)
    wall, rib = .62, .5
    width = W-2*wall
    bay = (L-2*wall-(BAYS-1)*rib)/BAYS
    holes = []
    deep = TOP-5.5
    for i in range(BAYS):
        y = (i-(BAYS-1)/2)*(bay+rib)
        hole = rectangle(0, y, width, bay)
        holes.append(hole)
        for a, b in edges(hole):     # reversed, so the faces look into the shaft
            m.quad((*b, deep), (*a, deep), (*a, TOP), (*b, TOP), SHAFT)
        m.cap(hole, deep, "242729")
        x, d, z = width/2, bay/2, TOP-1.3
        m.beam((-x, y-d, z), (x, y+d, z), .09, STEEL, 4)
        m.beam((-x, y+d, z-.2), (x, y-d, z-.2), .09, STEEL, 4)
    m.sides(outer, CROWN, outer, TOP, STONE)
    m.cap(outer, TOP, STONE, holes)


def build(m):
    south, east, north, west = m.walls(rectangle(0, 0, W, L))
    m.prism(rectangle(0, 0, W+.1, L+.1), -.6, BASE, GRANITE)
    long_side(m, east, lambda d: L-d)
    long_side(m, west, lambda d: d)
    face(south, 0, W, BASE, CROWN, BROWN)
    face(north, 0, W, BASE, CROWN, RED)
    south.box(W/2, CROWN-.9, W-2*QUOIN, .12, .9, CREAM)
    for s in (.34, .66):
        south.box(s*W, BASE, .22, .22, CROWN-BASE, STONE)
    corners(m)
    crown(m)
    # Service door on the Hudson Street side.
    west.panel(SEAM*L-.05, .02, 1.0, 2.0, "686e70", .09)
    if m.detail:
        for wall, n in ((south, 3), (east, 7), (north, 3), (west, 7)):
            for i in range(1, n):
                wall.panel(wall.length*i/n, 0, .05, BASE, JOINT, .085)
        west.box(.14*L, 1.85, .26*L, .18, .16, STEEL, .06)
        for s in (.3, .7):
            west.panel(s*L, 4.75, .36, .3, DARK, .04)
