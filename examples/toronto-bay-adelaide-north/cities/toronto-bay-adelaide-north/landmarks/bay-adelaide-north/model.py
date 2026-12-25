"""Bay Adelaide North, the glass office tower at 40 Temperance Street, Toronto.

Local axes follow the tower. South is Temperance Street, north is Richmond Street West.
Plans come from City of Toronto 3D Massing 2026, record 2584. Intermediate heights are estimates.
"""
from art import clear_glass, glass, leaf, lit_stone, metal, pavers, rectangle, turf, warm

W, D = 47.84, 53.44          # tower plan
SOFFIT, STOREY = 8.7, 4.0    # estimates, 32 storeys in all
TERRACE = SOFFIT+8*STOREY    # roof of the nine storey podium
DECK, TOP = 134.4, 140.1     # gallery behind the glass screen, surveyed top
WEST = [(-43.9, -26.71), (-26.9, -26.71), (-26.9, 26.72), (-38.05, 26.72),
        (-38.05, 3.96), (-39.32, 3.96), (-39.32, -.23), (-43.9, -.23)]
OUTLINE = [(-43.9, -26.71), (-26.9, -26.71), (-26.9, -25.56), (-23.92, -25.56),
           (-23.92, -26.72), (23.92, -26.72), (23.92, 26.72), (-23.92, 26.72),
           (-23.92, 25.56), (-26.9, 25.56), (-26.9, 26.72), (-38.05, 26.72),
           (-38.05, 3.96), (-39.32, 3.96), (-39.32, -.23), (-43.9, -.23)]

PLACE = dict(name="Bay Adelaide North", at=[-79.380243075, 43.6510638], angle=16.834,
             group="attraction", view=[-4, 0, 60, 17.3, 57, 238], detail=70,
             replace=[OUTLINE],
             lot=dict(ground=[(-44.2, -27.7), (24.9, -27.7), (24.9, 27.7), (-39.1, 27.7),
                              (-39.1, 4.2), (-39.6, 4.2), (-39.6, 0), (-44.2, 0)],
                      surface="plaza"))

GLASS = glass("9dbccb")
BAND = glass("b2cbd5")
SCREEN = glass("b9d0da")
SILVER = metal("c3ced5")
FINE = metal("90a6b4")
STEEL = metal("b5b1a7")
WHITE = "eceeec"
ROOMS = (warm("8fb0c0"), warm("9db4bb"), warm("86a8bb"))
MARBLE = lit_stone("f3dfb6")
WOOD = "8f4e31"
GREEN = turf("81905a")
GREY = metal("a8aeb0")


def occupied(side, floor, bay):
    """Rooms of one to three bays with a dark bay between them, scattered by floor and frontage."""
    place = bay + floor*3 + side
    room = place // 4
    n = (room*7919 + floor*104729 + side*15485863 + room*floor*389) % 1009
    return place % 4 < 1 + n % 3 and n < (430 if floor < 27 else 260)


def facade(m, wall, side, first, last, top, bay=2.98):
    """One flush curtain wall. Each storey keeps the same lit rooms at both detail levels."""
    n = round(wall.length/bay)
    step, s = wall.length/n, wall.length/2
    base = SOFFIT+first*STOREY
    wall.panel(s, base, wall.length, top-base, GLASS, 0)
    for f in range(first, last):
        z = SOFFIT+f*STOREY
        if m.detail:
            wall.panel(s, z, wall.length, .82, BAND, .03)
        for i in range(n):
            if occupied(side, f, i):
                wall.panel((i+.5)*step, z+1.0, step-.2, 2.55, ROOMS[(i+f*2) % 3], .06)
    z = base
    while z < top-.5:
        if m.detail:
            wall.box(s, z-.13, wall.length+.2, .24, .26, SILVER, .1)
        else:
            wall.panel(s, z-.15, wall.length, .3, SILVER, .12)
        z += STOREY
    if m.detail:
        for i in range(1, n*2):
            wall.panel(i*step/2, base, .09, top-base, FINE, .1)


def ring(m, w, d, y, z, top, thick, paint):
    """A thin upstand on four sides, seen from both faces."""
    for x in (-w/2+thick/2, w/2-thick/2):
        m.box(x, y, z, thick, d, top-z, paint, bottom=False)
    for t in (-d/2+thick/2, d/2-thick/2):
        m.box(0, y+t, z, w-2*thick, thick, top-z, paint, bottom=False)


def lobby(m):
    m.prism(OUTLINE, 0, .12, pavers("c9c8c3"))
    m.box(-9.26, 0, .12, 57.4, 45.4, .16, lit_stone("d8cdb8"), bottom=False)
    # Marble clad core and the closed service side against 365 Bay Street.
    m.box(-5.1, 0, .28, 19.2, 34, SOFFIT-.63, MARBLE, top=False, bottom=False)
    m.box(-31, 11, .12, 14, 21, SOFFIT-.47, MARBLE, top=False, bottom=False)
    m.box(-34, -11, .12, 19, 21, SOFFIT-.47, MARBLE, top=False, bottom=False)
    for wall in m.walls(rectangle(-5.1, 0, 19.2, 34))[:3]:
        for k in (.27, .73):
            wall.panel(wall.length*k, .28, 2.7, SOFFIT-.7, WOOD, .06)
    # Closed party walls at the ground floor, beside 365 Bay Street.
    for wall in m.walls(WEST)[3:]:
        wall.panel(wall.length/2, .12, wall.length, SOFFIT-.47, GREY, 0)
    # Garage portal on Richmond Street, in the recess of the surveyed ground plan.
    m.box(-36.2, 24.6, .12, 3.6, 4, SOFFIT-.47, GREY, top=False, bottom=False)
    m.box(-10.65, 19.2, .12, 8.1, .3, SOFFIT-.47, GREY, bottom=False)
    m.wall((-7.4, 19.5), (-13.9, 19.5)).panel(3.25, .14, 6.5, 4.6, metal("4c575e"), .05)
    for x in (-14.72, -6.58):
        m.box(x, 21, .12, .3, 3.5, SOFFIT-.47, GREY, bottom=False)
    # Full height lobby glass, set back under the tower.
    south = m.wall((-38.9, -22.75), (19.52, -22.75))
    east = m.wall((19.52, -22.75), (19.52, 22.75))
    north = m.wall((19.52, 22.75), (-6.58, 22.75))
    shops = m.wall((-14.72, 22.75), (-34.44, 22.75))
    for wall in (south, east, north, shops):
        # Panes this clear are left open, so the lit stone shows between slim mullions.
        n = round(wall.length/(1.5 if m.detail else 6))
        for i in range(n+1):
            wall.panel(wall.length*i/n, .28, .06 if m.detail else .1, SOFFIT-.63, metal("52616a"), .03)
    # Revolving doors with blank heads.
    for wall, at in ((south, 31.5), (south, 52.5), (north, 6)):
        wall.box(at, .28, 3.4, 1.7, 2.5, clear_glass("a9c3cb"), .4)
        wall.box(at, 2.78, 3.8, 2, .3, STEEL, .4)
    for x in (-18, -6, 6, 18):
        for y in (-25.85, 25.85):
            m.column(x, y, .12, .56, SOFFIT-.47, STEEL, 16 if m.detail else 8, cap=False)
    for y in (-13.5, -4.5, 4.5, 13.5):
        m.column(23.05, y, .12, .56, SOFFIT-.47, STEEL, 16 if m.detail else 8, cap=False)
    m.prism(OUTLINE, SOFFIT-.35, SOFFIT, lit_stone("efe6d6"), bottom=True)
    for x in (-12, 0, 12):
        m.light(x, -24.4, 5, 7, "ffd49a")
        m.light(x, 24.4, 5, 7, "ffd49a")
    for y in (-13, 0, 13):
        m.light(16, y, 5, 8, "ffd49a")
    if m.detail:
        for i in range(3):
            m.box(-4, -23.1-i*.38, .12, 44, .38, .16-.05*i, "bcbcb7", bottom=False)


def podium(m):
    walls = m.walls(WEST)
    for i, side in ((0, 5), (1, 6), (2, 7)):
        if i != 1:
            facade(m, walls[i], side, 0, 8, TERRACE+1.1, 2.9)
    # Mostly hidden sides facing the tower and 365 Bay Street.
    for i in (1, 3, 4, 5, 6, 7):
        w = walls[i]
        w.panel(w.length/2, SOFFIT, w.length, TERRACE+1.1-SOFFIT, GLASS if i == 1 else GREY, 0)
    for y, a, b in ((-25.56, -26.9, -23.92), (25.56, -23.92, -26.9)):
        w = m.wall((a, y), (b, y))
        w.panel(w.length/2, SOFFIT, w.length, TERRACE+1.1-SOFFIT, glass("4d6b80"), 0)
    m.cap(OUTLINE[:4]+[(-23.92, 25.56)]+OUTLINE[9:], TERRACE, pavers("c6c3bb"))
    for w in walls[:1]+walls[2:]:
        w.box(w.length/2, TERRACE, w.length, .3, 1.15, SILVER, -.15)
    # Lift housing on the west strip, then the tenth floor terrace.
    m.box(-41.1, -9.3, TERRACE, 5, 17.8, 3.4, GREY, top="d3d5d2", bottom=False)
    m.box(-33.4, 14.5, TERRACE, 5.2, 6.7, 2.6, metal("6f777b"), top="8d9190", bottom=False)
    m.box(-30.2, -4, TERRACE, 8.5, 13, .1, "a67c5c", bottom=False)
    m.box(-36.2, -8, TERRACE, 1.1, 15, 2.5, "a86f4c", bottom=False)
    if m.detail:
        for y, h in ((-20, 6), (-13.6, 4), (6.5, 6), (14.5, 7), (21.5, 4)):
            m.box(-29.4, y, TERRACE, 1.5, h, .65, "aaa9a2", top=leaf("6e8652"), bottom=False)
        for i in range(5):
            m.box(-35, -14+i*3, TERRACE+2.5, 3.4, .16, .16, "a86f4c")


def crown(m):
    for wall in m.walls(rectangle(0, 0, W-.5, D-.5)):
        # Inner face of the transparent screen.
        a, b = wall.pt(0, DECK), wall.pt(wall.length, DECK)
        m.quad(b, a, (*a[:2], TOP), (*b[:2], TOP), SCREEN)
        if m.detail:
            n = round(wall.length/3)
            for i in range(1, n):
                wall.box(wall.length*i/n, TOP-1.6, .16, 3.8, .16, SILVER, -1.9)
            wall.box(wall.length/2, TOP-1.8, wall.length-4, .2, .2, SILVER, -2)
    ring(m, W, D, 0, TOP-.22, TOP, .28, SILVER)
    m.cap(rectangle(0, 0, W-.5, D-.5), DECK, GREY)
    # Two surveyed roof tiers inside the screen, with planted roofs.
    ring(m, 39.48, 44.76, 0, DECK, 138.7, 1.1, WHITE)
    m.cap(rectangle(0, 0, 37.28, 42.56), 137.5, GREEN)
    ring(m, 29.86, 32.1, -.95, 137.5, 139.4, .45, WHITE)
    m.box(1.8, 2.4, 137.5, 15.6, 19.4, 2.3, WHITE, bottom=False)
    m.box(1.8, 2.4, 139.8, 12.8, 16.6, .12, GREEN, bottom=False)
    for i in range(7):
        y = 11.8-i*3.75
        m.box(-11.3, y, 137.5, 3.1, 2.9, 1.65, "d5d9d8", bottom=False)
        if m.detail:
            for dx in (-.72, .72):
                for dy in (-.68, .68):
                    m.column(-11.3+dx, y+dy, 139.15, .54, .1, "4e595e", 8)
    m.box(-4.4, -10.1, 137.5, 3.1, 2.9, 1.65, "d5d9d8", bottom=False)
    m.box(5.8, -9.8, 137.5, 16, 1.7, 1.5, "c1c6c6", bottom=False)
    m.box(12.1, 2.2, 137.5, 2, 6.2, 1.7, WHITE, bottom=False)
    m.box(4.6, -13.5, 137.5, 3, 2.2, .7, WHITE, bottom=False)
    # Window cleaning cradle stowed inside the screen.
    m.box(-18.4, 23.9, DECK+3.9, 4, .8, .9, "dfe1dd")


def build(m):
    lobby(m)
    podium(m)
    south, east, north, west = m.walls(rectangle(0, 0, W, D))
    facade(m, south, 0, 0, 31, TOP)
    facade(m, east, 1, 0, 31, TOP)
    facade(m, north, 2, 0, 31, TOP)
    facade(m, west, 3, 8, 31, TOP)
    crown(m)
