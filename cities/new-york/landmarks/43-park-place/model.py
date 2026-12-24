"""The stalled Park Place tower, with the luffing crane still tied in."""
from art import glass, metal, rectangle

PLACE = dict(name="43 Park Place", at=[-74.00980262, 40.71371907], angle=-30.7,
             group="tower", detail=95, view=[0, 0, 126, 17.18, 59, 55],
             anchor=[0, 0, 196], replace=[[0, 0, 12, 10]])

PLAN = [(-13, -4.42), (-5.67, -4.42), (-5.67, -9.8), (13, -9.8),
        (13, 9.8), (-13, 9.8)]
FRAME = [(-12.8, -4.2), (-5.45, -4.2), (-5.45, -9.6), (12.8, -9.6),
         (12.8, 9.6), (-12.8, 9.6)]
UPPER = rectangle(0, 1, 20, 16)
HOIST = -8.4
STONE = "c1b9ae"
POST = "d6cfc3"
BLOCK = "b3aca2"
GREEN = "3f5f55"
MESH = ("b9573f", "a84c38", "c4674b")
SILVER = metal("dce2df")
RED = metal("bf4732")
DARK = metal("414853")


def crane(m):
    x, y = -15, 3
    corners = rectangle(x, y, 2.45, 2.45)
    for a in corners:
        m.box(*a, 0, .23, .23, 207, RED)
    for wall in m.walls(corners):
        for j in range(0, 69, 1 if m.detail else 3):
            z = 3*j
            a, b = wall.pt(0, z), wall.pt(2.45, z)
            m.wire(a, wall.pt(2.45, z+(3 if m.detail else 9)), .08, RED)
            if m.detail:
                m.wire(a, b, .07, RED)
    for z in range(20, 181, 20):
        # The upper frame steps back, so its ties reach farther.
        reach = 4 if z < 157 else 6
        m.box(-15.5+reach/2, y, z, reach, 2, .44, DARK)
    m.box(x-4, y, 207, 15, 4, 1.3, RED)
    if m.detail:
        for side in (-2, 2):
            for i in range(8):
                m.box(x-11+2*i, y+side, 208.3, .1, .1, 1.2, RED)
            m.box(x-4, y+side, 209.5, 14, .1, .1, RED)
    m.box(x-10, y, 208.3, 3, 3.8, 2.8, DARK)
    m.box(x+1, y-1, 208.3, 2.3, 2, 2.5, glass("859cac"))
    pivot = (x-7, y, 222)
    tip = (10, y, 250)
    for side in (-1, 1):
        m.beam((x, y+side, 208), pivot, .24, RED, 4)
        m.wire((x-11, y+side, 210), pivot, .09, DARK)
        m.beam((x+2, y+side, 208), tip, .19, RED, 4)
    m.wire(pivot, tip, .1, DARK)
    m.wire(tip, (10, y, 237), .06, DARK)
    m.box(10, y, 236, .62, .6, 1, RED)
    def chord(i, upper):
        t = i/21
        return (x+2+23*t-1.35*upper, y, 208+42*t+.75*upper)
    m.beam(chord(0, 1), chord(21, 1), .16, RED, 4)
    for i in range(21 if m.detail else 0):
        m.wire(chord(i, i%2), chord(i+1, 1-i%2), .1, RED)


def curtain_wall(m):
    """Floor-high panes in three-light bays between paired silver fins."""
    m.prism(PLAN, 0, 6, "394454", cap=False)
    m.prism(PLAN, 6, 110, glass("4a6d8b"), cap=False)
    panes = [glass(c) for c in ("4f7593", "466986", "547b99", "4a6f8d")]
    for side, wall in enumerate(m.walls(PLAN)):
        # The hoist bay at the west end of the north face was never glazed.
        w = 18.7 if side == 4 else wall.length
        n = max(1, round(w/4.7))
        bay = w/n
        for i in range(n):
            s = (i+.5)*bay
            wall.panel(s, .4, bay-.3, 4.8, glass("273948"))
            if m.detail:
                for j in range(26):
                    wall.panel(s, 6.3+4*j, bay-.2, 3.7,
                               panes[(i*5+j*3+j//4+side) % 4])
                for k in (1, 2):
                    wall.panel(i*bay+k*bay/3, 6, .09, 104, metal("8aa3b3"), .07)
        for i in range(n+1):
            s = min(max(i*bay, .16), w-.16)
            wall.box(s, 5.6, .24, .33, 104.4, SILVER, .09)
        wall.box(w/2, 5.25, w, .6, .42, DARK)


def open_floors(m):
    """Bare slabs and round columns. Netting hangs on the north and east."""
    m.box(.5, 1, 110, 11, 9, 66, "9b9184", top=False, bottom=False)
    for k in range(14):
        z = 110+4.7*k
        wide = k < 10
        plan = FRAME if wide else UPPER
        m.prism(plan, z, z+.37, STONE, bottom=True)
        # The tenth slab is the setback roof. The storey above it is recessed.
        x, south, north = (12.8, -9.6, 9.6) if k < 9 else (10, -7, 9)
        for wall, tone in ((m.wall((x, south), (x, north)), 0),
                           (m.wall((x, north), (HOIST+2.7, north)), 1)):
            n = 2 if tone == 0 else 3
            step = wall.length/n
            for i in range(n):
                # Netting sags by a different amount in each bay.
                drop = (.25, 1.0, .5, 1.6)[(k*3+i*5+tone) % 4]
                wall.panel((i+.5)*step, z+.37, step, 4.33-drop,
                           MESH[(k+2*i+tone) % 3], -.75)
        if m.detail:
            edge = m.walls(plan)
            for wall in (edge[:3]+edge[5:] if wide else edge[:1]+edge[3:]):
                wall.box(wall.length/2, z+1.4, wall.length-.7, .08, .08, RED, -.3)
    lower = [(12.35, -9.15), (12.35, 0), (12.35, 9.15), (6.3, -9.15),
             (.4, -9.15), (-5, -9.15), (-12.35, -3.75), (-12.35, 9.15),
             (-5.2, 9.15)]
    upper = [(9.55, -6.55), (9.55, 8.55), (3.2, -6.55), (-3.2, -6.55),
             (-9.55, -6.55), (-9.55, 8.55), (-5.2, 8.55)]
    n = 8 if m.detail else 5
    for x, y in lower:
        m.column(x, y, 110, .36, 42.3, POST, n, cap=False)
    # The outer posts stop at the tenth open slab, where the tower steps in.
    for x, y in upper:
        m.column(x, y, 152.5, .36, 23.3, POST, n, cap=False)


def hoist(m):
    """Green landing gates and one rack mast on the north face."""
    for y, z, top in ((9.8, 6, 110), (9.6, 110, 152.3), (9, 152.3, 175.8)):
        out = .04 if z < 110 else -.3
        wall = m.wall((HOIST+2.6, y), (HOIST-2.6, y))
        wall.panel(2.6, z, 5.2, top-z, GREEN, out)
        if m.detail:
            pitch = 4 if z < 110 else 4.7
            for j in range(round((top-z)/pitch)):
                wall.panel(2.6, z+pitch*j+.6, 2, pitch-1.2, "8b8f8b", out+.06)
                if z < 110:
                    wall.box(2.6, z+pitch*j, 5.2, .3, .3, STONE, .1)
    m.box(HOIST, 11.1, 0, .5, .5, 194, metal("c9a64a"))
    for j in range(20 if m.detail else 10):
        z = 12+9.4*j*(1 if m.detail else 2)
        inner = 9.8 if z < 110 else 9.6 if z < 152 else 9
        m.box(HOIST, (inner+10.9)/2, z, 1.5, 10.9-inner, .18, SILVER)
    if m.detail:
        for side in (-.55, .55):
            m.box(HOIST+side, 11.35, 0, .12, .12, 194, SILVER)
        for j in range(48):
            a = -.55 if j % 2 else .55
            m.wire((HOIST+a, 11.42, 4*j), (HOIST-a, 11.42, 4*j+4), .05, SILVER)


def crown(m):
    """Block-filled mechanical storeys below an open, west-weighted frame."""
    m.box(0, 1, 175.8, 20.4, 16.4, 12.2, STONE, bottom=True)
    for side, wall in enumerate(m.walls(rectangle(0, 1, 20.4, 16.4))):
        w = wall.length
        n = 3 if side % 2 else 4
        bay = w/n
        for i in range(n):
            if side == 2 and i == n-1:
                continue
            for z, h in ((176.6, 4.6), (182, 5.2)):
                wall.panel((i+.5)*bay, z, bay-.7, h, BLOCK)
        if side == 0:
            wall.panel(9, 183.2, 1.5, 3.8, DARK, .08)
            wall.panel(18.9, 182.6, 1.1, 4, DARK, .08)
        if side == 2:
            for z in (177, 181, 185):
                wall.panel(18, z, 2.8, 2.2, DARK, .08)
                wall.panel(16.1, z, .7, 2.2, GREEN, .08)
    # Tall bay beside the crane, then a lower bay toward the east.
    for y in (-6.2, 8.2):
        for x in (-9.2, -4.8, -.4):
            m.box(x, y, 188, .65, .65, 7.4, STONE)
        m.box(-4.8, y, 195.4, 9.45, .65, .6, STONE)
        m.box(-4.8, y, 191.6, 8.15, .45, .5, STONE)
        m.box(5.4, y, 188, .6, .6, 3.6, STONE)
        m.box(2.8, y, 191.6, 5.8, .6, .5, STONE)
    for x in (-9.2, -4.8, -.4):
        m.box(x, 1, 195.4, .6, 13.75, .6, STONE)
    m.box(5.4, 1, 191.6, .6, 13.8, .5, STONE)
    m.box(-4.2, 1, 188, 5.4, 7, 3.1, "a9a59d")


def build(m):
    curtain_wall(m)
    open_floors(m)
    hoist(m)
    crown(m)
    crane(m)
