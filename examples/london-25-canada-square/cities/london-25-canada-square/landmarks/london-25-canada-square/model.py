"""25 Canada Square, Canary Wharf, as reopened in 2026. The tower alone, without 33 Canada Square."""
from art import clear_glass, glass, leaf, metal, pavers, rectangle, warm, window

X, Y = 28.1, 31.8        # half width and half depth of the shaft
BASE = 16.4              # top of the glazed street storeys
STOREY = 4.1
MID = BASE + 15*STOREY   # planted winter gardens, two storeys
UPPER = MID + 2*STOREY
SHOULDER = UPPER + 17*STOREY
CROWN = SHOULDER + 4*STOREY
PLANT = CROWN + 3*STOREY
TOP = 200

PLACE = dict(name="25 Canada Square", at=[-0.01778, 51.504002], angle=-10,
             group="tower", anchor=[0, 0, 204], view=[0, 0, 99, 16.95, 60, 218], detail=60,
             replace=[[(-28.5, -32.2), (28.5, -32.2), (28.5, 32.2), (-28.5, 32.2)]],
             lot=dict(ground=[-29.5, -33.2, 29.5, 33.2], surface="plaza"))

GLASS = glass("3c5a70")
CROWN_GLASS = glass("587686")
ROOM = window("4b687c")
GARDEN = warm("7d8d8c")
CLEAR = clear_glass("b5d3da")
SPANDREL = metal("71899a")
STEEL = metal("c3ccd0")
DARK = metal("44535e")
BLANK = metal("8fa1aa")
ROOF = "8d9294"
GREEN = leaf("5f8a4b")


def notched(n):
    """Square re-entrant corners below the shoulder."""
    x, y, a, b = X, Y, X-n, Y-n
    return [(x, -b), (x, b), (a, b), (a, y), (-a, y), (-a, b), (-x, b), (-x, -b),
            (-a, -b), (-a, -y), (a, -y), (a, -b)]


def stepped(end=7.6, back=3.4):
    """Four projecting faces around the square crown."""
    q = [(X, Y-end), (X-back, Y-end), (X-back, Y-back), (X-end, Y-back), (X-end, Y)]
    return (q + [(-x, y) for x, y in q[::-1]] + [(-x, -y) for x, y in q]
            + [(x, -y) for x, y in q[::-1]])


LOWER, HIGH = notched(2.8), stepped()
CORE = rectangle(0, 0, 2*X-6.8, 2*Y-6.8)


def fin(m, wall, s, z, w, depth, h, tint):
    """A pier with three exposed faces, open where it meets the glass."""
    a, b = s-w/2, s+w/2
    top = z+h
    m.quad(wall.pt(a, z, depth), wall.pt(b, z, depth), wall.pt(b, top, depth), wall.pt(a, top, depth), tint)
    m.quad(wall.pt(a, z), wall.pt(a, z, depth), wall.pt(a, top, depth), wall.pt(a, top), tint)
    m.quad(wall.pt(b, z, depth), wall.pt(b, z), wall.pt(b, top), wall.pt(b, top, depth), tint)


def occupied(side, floor, bay):
    # Scrambled so that lit rooms never line up in rows or diagonals.
    v = (side*73856093 ^ floor*19349663 ^ bay*83492791) & 0xffffffff
    v = (v ^ v >> 13)*1274126177 & 0xffffffff
    return (v ^ v >> 16) % 100 < 19


def bays(wall):
    return max(1, round(wall.length/5.6))


def shaft(m, ring, low, floors, seed):
    top = low + floors*STOREY
    m.prism(ring, low, top, GLASS, cap=ROOF)
    for side, wall in enumerate(m.walls(ring)):
        n, w = bays(wall), wall.length
        broad = w > 20
        for i in range(floors):
            z = low + i*STOREY
            if broad or m.detail:
                wall.panel(w/2, z, w, 1.05, SPANDREL, .06)
            if m.detail and broad:
                wall.panel(w/2, z+1.05, w, .14, STEEL, .1)
            if not broad and i % 3:
                continue
            for j in range(n):
                if occupied(side, i+seed, j):
                    wall.panel(w*(j+.5)/n, z+1.25, w/n*.8, 2.55, ROOM, .08)
        if broad:
            for j in range(n+1):
                fin(m, wall, w*j/n, low, .62, .55, top-low, STEEL)
            if m.detail:
                for j in range(2*n):
                    wall.panel(w*(j+.5)/(2*n), low, .16, top-low, STEEL, .13)
        elif m.detail:
            wall.panel(w/2, low, .16, top-low, STEEL, .13)


def planting(m, x, y, z, size):
    m.ellipsoid(x, y, z+size*.75, size*.7, size*.7, size*.75, GREEN,
                6 if m.detail else 4, 4 if m.detail else 2)


def garden(m, ring, low, high, levels, step):
    """An open band of planted rooms behind clear glass."""
    core = rectangle(0, 0, 2*X-9.4, 2*Y-9.4)
    m.prism(core, low, high, glass("61767b"), cap=False)
    m.cap(ring, low+.05, ROOF)
    for side, wall in enumerate(m.walls(core)):
        n = bays(wall)
        w = wall.length/n
        for j in range(n):
            for k in range(levels):
                if (j*3+k*5+side*2) % 5 < 2:
                    wall.panel(w*(j+.5), low+.7+k*(high-low)/levels, w*.78, 2.5, GARDEN, .08)
    for side, wall in enumerate(m.walls(ring)):
        w, broad = wall.length, wall.length > 20
        wall.panel(w/2, low, w, high-low, CLEAR, 0)
        if broad or m.detail:
            for z in (low, high-.5):
                wall.panel(w/2, z, w, .5, STEEL, .12)
        if broad:
            n = bays(wall)
            for j in range(n+1):
                fin(m, wall, w*j/n, low, .34, .28, high-low, STEEL)
            for j in range(n):
                if (j*2+side) % 3 < 2 and (m.detail or j % 4 < 2):
                    planting(m, *wall.xy(w*(j+.5)/n, -1.55), low+.1, step+(j % 3)*.35)
        if m.detail:
            wall.panel(w/2, (low+high)/2-.12, w, .24, STEEL, .1)


def street(m):
    m.box(0, 0, 0, 59, 66.4, .08, pavers("b9b6ae"), bottom=False)
    ring = rectangle(0, 0, 57, 64.4)
    m.prism(ring, .08, BASE, glass("56727c"), cap=ROOF)
    for side, wall in enumerate(m.walls(ring)):
        w, n = wall.length, 10 if side % 2 == 0 else 11
        for z in (4.6, 8.5, 12.4, BASE-.7) if m.detail else (4.6, BASE-.7):
            wall.panel(w/2, z, w, .55, STEEL, .1)
        for j in range(n+1):
            fin(m, wall, w*j/n, .08, .6, .3, BASE-.08, STEEL)
        for j in range(n):
            s = w*(j+.5)/n
            for k in range(4):
                z = (.35, 5.4, 9.3, 13.2)[k]
                if j in (0, n-1) and k:
                    # Planted corner rooms seen through the lowest storeys.
                    wall.panel(s, z, w/n*.74, 1.5, GREEN, .09)
                elif (j*7+k*3+side*5) % 9 < 4:
                    wall.panel(s, z, w/n*.76, 2.5 if k else 3.9, GARDEN, .09)
        if side % 2 == 0:
            # North and south doors, joined by the public route through the lobby.
            wall.box(w/2, 5.15, 13, 3.4, .35, STEEL, -.4)
            wall.panel(w/2, .1, 11, 4.4, GLASS, .16)
            if m.detail:
                for j in range(6):
                    wall.panel(w/2+(j-2.5)*2.1, .1, .16, 4.4, STEEL, .22)


def crown(m):
    m.prism(CORE, PLANT, TOP, CROWN_GLASS, cap=False)
    x, y = X-3.4, Y-3.4
    inner = rectangle(0, 0, 2*x-1.2, 2*y-1.2)
    m.cap(CORE, TOP, STEEL, [inner[::-1]])
    m.sides(inner[::-1], TOP-3.2, inner[::-1], TOP, DARK)
    m.cap(inner, TOP-3.2, ROOF)
    for a, b, w, d, h in ((-8, 9, 24, 17, 2.4), (9, -12, 18, 20, 2.1), (-12, -14, 11, 12, 1.7)):
        m.box(a, b, TOP-3.2, w, d, h, metal("9ca5a8"), top="a7adac", bottom=False)
        if m.detail:
            for i in range(3):
                m.column(a+(i-1)*w*.29, b, TOP-3.2+h, min(w*.12, 2.2), .35, DARK, 10)
    for wall in m.walls(CORE):
        w, n = wall.length, bays(wall)
        for z in (PLANT, PLANT+5, PLANT+10, TOP-.55):
            wall.panel(w/2, z, w, .5, STEEL, .1)
        for j in range(n+1):
            fin(m, wall, w*j/n, PLANT, .42, .35, TOP-PLANT, STEEL)
        # Louvres either side of a blank framed panel. No lettering or logo.
        for j in (1, 2, n-3, n-2):
            wall.panel(w*(j+.5)/n, PLANT+5.5, w/n-.5, 4.3, DARK, .08)
            if m.detail:
                for k in range(4):
                    wall.panel(w*(j+.5)/n, PLANT+6+k, w/n-.6, .2, BLANK, .14)
        wall.box(w/2, PLANT+3.6, 11.4, .5, 8, STEEL, .3)
        wall.panel(w/2, PLANT+4, 10.6, 7.2, BLANK, .6)
    for a in (-1, 1):
        for b in (-1, 1):
            m.column(a*(x-.35), b*(y-.35), TOP, .22, .55, DARK, 6)
            m.light(a*(x-.35), b*(y-.35), TOP+.7, 3, "ff5148", True)


def build(m):
    street(m)
    shaft(m, LOWER, BASE, 15, 0)
    garden(m, LOWER, MID, UPPER, 2, 2.3)
    shaft(m, LOWER, UPPER, 17, 17)
    shaft(m, HIGH, SHOULDER, 4, 34)
    # Planters on the four corner terraces, where the shaft narrows.
    for a in (-1, 1):
        for b in (-1, 1):
            for x, y, size in ((X-1.7, Y-5.2, 1.7), (X-5.2, Y-1.7, 2.1)):
                m.box(a*x, b*y, SHOULDER, 2.4, 2.4, .7, STEEL, bottom=False)
                planting(m, a*x, b*y, SHOULDER+.5, size)
    garden(m, HIGH, CROWN, PLANT, 3, 3)
    # Roof of the projecting faces, around the foot of the crown.
    m.cap(HIGH, PLANT, ROOF)
    crown(m)
