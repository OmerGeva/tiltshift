"""Ontario Court of Justice Toronto, 10 Armoury Street.

A pale glass tower in two offset wings over a cable-glazed atrium, layered
white canopies, a slender mast in the slot between the wings, and a solar roof.
Local -Y faces Armoury Street, +X faces Chestnut Street.
"""
from art import (clear_glass, edges, glass, lit, metal, pavers, rectangle, turf, warm)

W, E, N = -35.8, 29.5, 21.5          # side-street and north setbacks
S1, S2 = -38.5, -24.5                # west and east wing fronts
SLOT = 9.0
BASE, ROOF, SCREEN = 22.0, 91.3, 93.2
FLOOR = (ROOF-BASE)/13
TIP = 116.3
COURT = (-15.5, -7.5, 5.0, 9.5)      # level 16 roof garden opening
GARDEN = BASE+11*FLOOR

TOWER = [(W, S1), (-5, S1), (-5, -20.5), (-1, -20.5), (-1, S2), (E, S2),
         (E, 3.2), (E-1.5, 3.2), (E-1.5, 6.4), (E, 6.4), (E, N), (W, N),
         (W, SLOT), (W+1.4, SLOT), (W+1.4, SLOT-2.4), (W, SLOT-2.4)]
LOT = [(-39, -51), (34, -36), (34, 33.6), (-12.4, 33.6), (-12.4, 48.6), (-39, 48.6)]

PLACE = dict(name="Ontario Court of Justice Toronto", at=[-79.3861, 43.6541],
             group="attraction", angle=16.75, view=[-2, -4, 48, 17.25, 60, -47],
             detail=70,
             replace=[[(-36.5, -38.5), (-1, -38.5), (-1, -32), (29.5, -32), (29.5, 32.5),
                       (-13.4, 32.5), (-13.4, 47.6), (-36.5, 47.6)]],
             lot=dict(ground=LOT, surface="plaza"))

ICE = glass("d3e6ee")
PANE = [glass("a9cbdc"), glass("bcd8e4"), glass("7fa3b8"), glass("c6dfe9")]
LOBBY = glass("b4d3d0")
WHITE = metal("eef1f2")
SOFFIT = "e9e8e3"
PRECAST = "d9dad7"
JOINT = "bfc2c1"
CONCRETE = "c9c3b8"
DARK = glass("3d4d57")
SOLAR = glass("26344e")
YELLOW = "e6a90f"
ROOFING = "dfe1e0"
STEEL = metal("a8b0b5")
WARM = warm("f7dfb8")


def rect(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


def slab(m, w, s, e, n, z, h, tint=WHITE, top=None):
    m.box((w+e)/2, (s+n)/2, z, e-w, n-s, h, tint, top=top)


def occupied(face, floor, bay):
    """Lit rooms come in short runs, different on every floor and side."""
    room = bay//3
    return (face*37+floor*floor*11+room*room*7+floor*room*5+room*3) % 19 < 2


def curtainwall(m, wall, k):
    n = max(2, round(wall.length/1.55))
    step = wall.length/n
    for f in range(13):
        z = BASE+f*FLOOR+1.5
        if not m.detail:
            wall.panel(wall.length/2, z, wall.length-.5, 2.85, PANE[1], .06)
        for i in range(n):
            on = occupied(k, f, i)
            if on or m.detail:
                tint = WARM if on else PANE[(i*7+f*5+k+i//4) % 4]
                wall.panel((i+.5)*step, z, .98 if on else 1.02, 2.85, tint, .12)
    if m.detail:
        for f in range(14):
            wall.panel(wall.length/2, BASE+f*FLOOR-(.0 if f < 13 else .2), wall.length, .2, WHITE, .16)
        for i in range(n+1):
            # Each mullion is one projecting blade: two flanks and an edge.
            s = i*step
            a, b, c, d = (wall.xy(s-.07, 0), wall.xy(s-.07, .34), wall.xy(s+.07, .34), wall.xy(s+.07, 0))
            for p, q in ((a, b), (b, c), (c, d)):
                m.quad((*p, BASE), (*q, BASE), (*q, SCREEN), (*p, SCREEN), WHITE)
    else:
        for i in range(0, n+1, 4):
            wall.panel(i*step, BASE, .3, SCREEN-BASE, WHITE, .2)


def tower(m):
    m.sides(TOWER, BASE, TOWER, ROOF, ICE)
    m.cap(TOWER, ROOF, ROOFING, holes=[rect(*COURT)[::-1]])
    walls = m.walls(TOWER)
    for k, wall in enumerate(walls):
        if k in (0, 4, 5, 9, 11, 15):
            curtainwall(m, wall, k)
    # Clear lobby glass inside the slot, visible beside the mast.
    for k in (1, 2, 3):
        wall = walls[k]
        wall.panel(wall.length/2, BASE, wall.length, SCREEN-BASE, LOBBY, .05)
        for f in range(14 if m.detail else 0):
            wall.panel(wall.length/2, BASE+f*FLOOR, wall.length, .38, WHITE, .1)
    wall = walls[1]
    for f in range(13):
        if f % 4 != 2:
            wall.panel(12.4, BASE+f*FLOOR+.7, 4.2, 3.2, WARM, .13)
    # Glass screens fly past the roof edge on the three street fronts.
    for k, wall in enumerate(walls):
        if k in (0, 4, 5, 9, 11, 15):
            p, q = wall.a, wall.b
            m.quad((*p, ROOF), (*q, ROOF), (*q, SCREEN), (*p, SCREEN), ICE)
            m.quad((*q, ROOF), (*p, ROOF), (*p, SCREEN), (*q, SCREEN), ICE)
    for x, y in ((W, S1), (-5, S1), (E, S2), (-1, S2)):
        m.box(x, y, BASE, .75, .75, SCREEN+.35-BASE, WHITE)
    for k in (7, 13):
        walls[k].panel(walls[k].length/2, BASE, walls[k].length, ROOF-BASE, DARK, .05)
    # Outrigger shelves beside the recess on Chestnut Street.
    for f in (1, 2, 3, 4, 7, 8, 9, 11):
        slab(m, E-1.4, 3.7, E+2.2, 5.9, BASE+f*FLOOR, .32)
    # Precast north elevation with punched windows.
    north = walls[10]
    north.panel(north.length/2, BASE, north.length, ROOF-BASE+.9, PRECAST, .12)
    for f in range(13):
        for i in range(9):
            on = (f*5+i*7+f*i) % 17 == 0
            if on or m.detail:
                north.panel(3.4+i*4.3, BASE+f*FLOOR+1.5, 1.5, 2.6, WARM if on else DARK, .2)


def core(m):
    """Freestanding-looking precast service shaft at the northwest corner."""
    w, s, e, n = W-.9, N, -12.4, 36.4
    ring = rect(w, s, e, n)
    top = ROOF+1.6
    m.sides(ring, 16, ring, top, PRECAST)
    inner = rect(w+4.6, s+.8, e-.8, n-.8)
    m.cap(ring, top, WHITE, holes=[inner[::-1]])
    m.sides(inner[::-1], ROOF-2.6, inner[::-1], top, JOINT)
    m.cap(inner, ROOF-2.6, "aeb3b4")
    for i in range(4):
        x = -26.2+i*3.55
        m.box(x, 28.2, ROOF-2.6, 2.5, 8.2, 3.1, STEEL, top="c3c9cb")
        for j in range(4 if m.detail else 0):
            m.column(x, 25.2+j*2, ROOF+.5, .8, .16, "3f474b", 10)
    for k, wall in enumerate(m.walls(ring)):
        if k == 0:
            continue
        for f in range(14):
            z = 16+f*(top-16)/14
            if m.detail:
                wall.panel(wall.length/2, z, wall.length, .12, JOINT, .04)
            if k == 2:
                for i in range(3):
                    on = (f*3+i*5) % 13 == 0
                    if on or m.detail:
                        wall.panel(5+i*7, z+1.6, 1.3, 2.4, WARM if on else DARK, .06)
        for i in range(1, int(wall.length//4.8)+1 if m.detail else 0):
            wall.panel(i*4.8, 16, .1, top-16, JOINT, .04)


def roof(m):
    w, s, e, n = COURT
    hole = rect(*COURT)
    m.sides(hole[::-1], GARDEN, hole[::-1], ROOF, LOBBY)
    m.cap(hole, GARDEN, "cfc6b4")
    m.cap(rect(w+3, s+3, e-3, n-3), GARDEN+.35, turf("76884f"))
    for a, b in edges(hole):
        m.wall(b, a).box(m.wall(b, a).length/2, ROOF, m.wall(b, a).length+1.2, .8, .7, WHITE, -.4)
    for wall in m.walls(hole[::-1]):
        for f in range(2 if m.detail else 0):
            wall.panel(wall.length/2, GARDEN+(f+1)*FLOOR-.4, wall.length, .4, WHITE, .06)
    # Lift overrun, access hatches and the facade cradle.
    slab(m, -13.6, 15.6, -3.6, 20.8, ROOF, 95.7-ROOF, WHITE, ROOFING)
    slab(m, -9.8, -19.4, 1.8, -15.6, ROOF, 1.5, WHITE)
    slab(m, -9.8, -32, -6.6, -21, ROOF, .9, WHITE)
    slab(m, 24.2, 4, 27.4, 7.2, ROOF, 2.4, STEEL)

    def row(w, e, y):
        if e-w < 2:
            return
        z, d = ROOF+.42, 1.72 if m.detail else 3.7
        m.quad((w, y, z), (e, y, z), (e, y+d, z+.3), (w, y+d, z+.3), SOLAR)
        if m.detail:
            m.quad((e, y+d, z+.3), (e, y+d, ROOF), (w, y+d, ROOF), (w, y+d, z+.3), STEEL)
            for i in range(1, int((e-w)//4.1)+1):
                x = w+i*4.1
                m.quad((x-.05, y, z+.03), (x+.05, y, z+.03), (x+.05, y+d, z+.33), (x-.05, y+d, z+.33), STEEL)

    pitch = 2.15 if m.detail else 4.3
    y = -36.4
    while y < 19:
        t = y+pitch
        if t < -20.5:
            row(-34, -11, y)
        elif t < -14.5:
            row(-34, -11, y)
            row(3.4, 27.4, y)
        elif t < COURT[1]-.8:
            row(-34, 27.4, y)
        elif y < COURT[3]+1:
            row(-34, COURT[0]-1.6, y)
            row(COURT[2]+1.6, 23.2 if 0 < y < 8 else 27.4, y)
        elif t < 15.4:
            row(-34, 27.4, y)
        else:
            row(-26, -14.6, y)
            row(-2.6, 27.4, y)
        y += pitch


def mast(m):
    x, y = -2.5, -27.2
    m.column(x, y, TIP-89, .18, 9, WHITE, 8, .52)
    m.column(x, y, TIP-80, .52, 48, WHITE, 8, .46, cap=False)
    m.column(x, y, TIP-32, .46, 32, WHITE, 8, .07)
    for z in (32, 50, 68, 86):
        m.beam((-5, y, z), (x, y, z), .16, WHITE, 5)
        m.beam((-1, S2, z), (x, y, z), .16, WHITE, 5)


def canopy(m, w, s, e, n, z, h=1.0):
    """White cornice with a thin projecting lip."""
    slab(m, w+.55, s+.55, e-.55, n-.3, z, h*.55, SOFFIT)
    slab(m, w, s, e, n, z+h*.55, h*.45, WHITE)


def pair(m, x, y, top, across=True):
    for t in (-.62, .62):
        m.box(x+(t if across else 0), y+(0 if across else t), 0, .78 if across else 1.05,
              1.05 if across else .78, top, CONCRETE, top=False, bottom=False)
    if m.detail:
        m.box(x, y, 0, 2.4 if across else 1.4, 1.4 if across else 2.4, .3, STEEL)


def atrium(m):
    """Feature wall, galleries and stairs behind the tall cable-glass corner."""
    w, s, e, n = -1, -32, 24.5, -16
    m.cap(rect(w, s, e, n), .1, "e4e1da")
    back = m.wall((w, n), (e, n))
    back.panel(back.length/2, .1, back.length, 20.5, "d3d8d6", 0)
    # Quartz lift core.
    m.box(4.5, -19.5, .1, 9, 6.6, 20.4, YELLOW, top=False, bottom=False)
    for f, z in enumerate((5.4, 10.4, 15.4)):
        slab(m, 9, -21, e-.5, n, z, .7, "f1f0ec")
        back.panel(17.6, z+1, 12.4, 2.7, WARM, .08)
    back.panel(17.6, .6, 12.4, 3.4, WARM, .08)
    for x0, z0, x1, z1 in ((1.5, .3, 9.5, 5.5), (10, .3, 19, 5.5), (10, 5.9, 19, 10.6)):
        y = -24.6 if x0 < 5 else -26.4+(z0 > 1)*2.4
        for t in (-.7, .7) if m.detail else (0,):
            m.beam((x0, y+t, z0), (x1, y+t, z1), .22, WHITE, 4)
        m.quad((x0, y-.7, z0), (x1, y-.7, z1), (x1, y+.7, z1), (x0, y+.7, z0), "f1f0ec")
    pane = clear_glass("b9d9d6")
    for a, b in (((w, s), (e, s)), ((e, s), (e, n))):
        wall = m.wall(a, b)
        wall.panel(wall.length/2, .1, wall.length, 20.5, pane, 0)
        n_ = round(wall.length/3.2)
        for i in range(n_+1):
            if m.detail or i in (0, n_):
                wall.panel(i*wall.length/n_, .1, .12, 20.5, WHITE, .05)
        for z in (5.2, 10.4, 15.6):
            if m.detail:
                wall.panel(wall.length/2, z, wall.length, .12, WHITE, .05)
    m.light(12, -25, 9, 17, "ffd08a")


def storefront(m, wall, z, h, k, lit_every):
    n = max(1, round(wall.length/2.9))
    step = wall.length/n
    for i in range(n):
        on = (i*5+k*3) % lit_every == 0
        if on or m.detail:
            wall.panel((i+.5)*step, z+.35, step-.32, h-.6, WARM if on else PANE[(i+k) % 3], .05)


def podium(m):
    # Glazed courts recessed below the west wing, then the east and rear ranges.
    levels = ((0, 5.2), (5.2, 11.6), (12.6, 15.8), (16.8, 20.6))
    west = [(W+1.6, -33.5), (-1, -33.5), (-1, -16), (24.5, -16), (24.5, N), (W+1.6, N)]
    m.sides(west, 0, west, 20.6, glass("7d9aa5"))
    walls = m.walls(west)
    for k in (0, 3, 5):
        for f, (z, t) in enumerate(levels):
            storefront(m, walls[k], z, t-z, k+f*2, 3 if f == 0 else 5)
    # Layered cornices wrap the sides. The entrance canopy reaches farthest.
    canopy(m, -38.4, -45.4, 3.6, -30, 11.6, 1.15)
    canopy(m, -37.2, -42, 1.2, -30, 15.8, 1.0)
    for z in (5.2, 11.6, 15.8):
        canopy(m, W-.6, -30, W+2.6, N, z, .9)
        canopy(m, 23.5, -14.5, E+.6, N, z, .9)
    canopy(m, -31.5, -38.2, -5, -33.4, 4.7, .5)
    canopy(m, W-1.3, -41.2, E+3.2, N, 20.6, 1.4)
    for x in (-32.5, -24, -14.5, -6):
        pair(m, x, -38.6, 20.6)
    for y in (-37, -27.4):
        pair(m, 28.2, y, 20.6, False)
    for y in (-9, 1, 11):
        pair(m, 28.2, y, 20.6, False)
    # Blank panel where the entrance lettering hangs.
    m.box(-19.2, -38.75, 7.4, 7.2, .16, 2.5, clear_glass("c9d8dc"))
    for x in (-27, -19.2, -11):
        m.light(x, -40.5, 6, 8.5, "ffd9a0")
    m.light(28, -30, 6, 9, "ffdfae")
    # Low rear ranges and planted roofs beside the neighbouring towers.
    for ring, top, k in ((rect(-12.4, N, E-.6, 32.4), 13.2, 0),
                         (rect(W-.6, N, -13.4, 47.4), 16, 1)):
        m.sides(ring, 0, ring, top+.8, PRECAST)
        w, s = ring[0]
        e, n = ring[2]
        m.cap(ring, top+.8, WHITE, holes=[rect(w+.6, s, e-.6, n-.6)[::-1]])
        m.cap(rect(w+.6, s, e-.6, n-.6), top+.3, turf("7c8d5a"))
        faces = m.walls(ring)
        for face in (faces[1], faces[2], faces[3]):
            for i in range(int(face.length//4)):
                for z in (5.8, 10):
                    on = (i*3+int(z)+k) % 7 == 0
                    if on or m.detail:
                        face.panel(2.2+i*4, z, 1.7, 2.1, WARM if on else DARK, .05)
        street = faces[3] if k else faces[1]
        for s in ((6.5, 14, 21) if k else (6,)):
            street.panel(s, .1, 5, 4.2, metal("7c8487"), .06)
    if m.detail:
        for x in (18, 23):
            m.box(x, 27, 13.5, 3.4, 4.6, 1, STEEL)


def plaza(m):
    m.cap(LOT, .05, pavers("d8d5ce"))
    for i, x in enumerate((-22, -18.6, -15.2)):
        y = -46.2
        m.column(x, y, .05, .09, 10.2, WHITE, 6, .05)
        m.quad((x+.08, y, 8.1), (x+1.9, y-.25, 7.9), (x+1.9, y-.25, 9.5), (x+.08, y, 9.8), "c74a45" if i != 1 else "4c68a3")
        m.quad((x+.08, y, 9.8), (x+1.9, y-.25, 9.5), (x+1.9, y-.25, 7.9), (x+.08, y, 8.1), "c74a45" if i != 1 else "4c68a3")


def build(m):
    plaza(m)
    podium(m)
    atrium(m)
    tower(m)
    core(m)
    roof(m)
    mast(m)
