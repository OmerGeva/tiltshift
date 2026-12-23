"""Madison Avenue arcade and setback office slab."""
from art import glass, metal, rectangle, window, lit

PLACE = dict(name="ITT American Building", at=[-73.97537864, 40.75736485],
             angle=-28.95, group="tower", replace=[[0, 0, 7, 7]],
             view=[0, 0, 85, 17.38, 43, 65], detail=65)

STONE = "dfd4bf"
TRIM = metal("a79479")
GLASS = glass("364958")
SPANDREL = glass("25303e")
LIGHT = window("758790")
BASE = (.55, -.75, 53.5, 46.1)
SHAFT = (1.8, -.6, 43.2, 32.6)


def offices(m, plan, lo, hi, floors, bays):
    x, y, w, d = plan
    m.box(x, y, lo, w, d, hi-lo, GLASS, top=False, bottom=False)
    rise = (hi-lo)/floors
    for side, wall in enumerate(m.walls(rectangle(*plan))):
        count = bays[side % 2]
        pitch = wall.length/count
        for level in range(floors):
            z = lo + rise*level
            wall.panel(wall.length/2, z, wall.length, rise*.34, SPANDREL, .06)
            for i in range(count):
                s = (i+.5)*pitch
                seed = (level+17)*137 + side*401 + i*71 + i*level*23 + floors
                if (seed*seed + 43*i) % 101 < 16:
                    wall.panel(s, z+rise*.39, pitch-.69, rise*.55, LIGHT, .105)
                elif m.detail and seed % 4 == 0:
                    wall.panel(s, z+rise*.37, pitch-.66, rise*.60, glass("465969"), .105)
        for i in range(count):
            if not m.detail:
                wall.panel(i*pitch, lo, .58, hi-lo, STONE, .21)
                continue
            wall.box(i*pitch, lo, .54, .54, hi-lo, STONE)
            if m.detail:
                wall.panel((i+.5)*pitch, lo, .09, hi-lo, TRIM, .16)
                wall.panel(i*pitch, lo, .32, hi-lo, "f1e7d4", .31)


def arcade(m, plan, z, height, bays):
    for side, wall in enumerate(m.walls(rectangle(*plan))):
        n = bays[side % 2]
        step = wall.length/n
        for i in range(n):
            s = i*step
            wall.box(s, z, .94, .94, height, STONE)
            if m.detail:
                for sign in (-1, 1):
                    a = s+sign*.46
                    b = s+sign*2.45
                    c = s+sign*.94
                    top = z+height
                    for u, v, h, k in [(a,c,1.3,.51),(c,b,.51,0)]:
                        points = [wall.pt(u,top-h,.42),wall.pt(v,top-k,.42),
                                  wall.pt(v,top,.42),wall.pt(u,top,.42)]
                        if not k:
                            points.pop(2)
                        if sign < 0:
                            points.reverse()
                        if k:
                            m.quad(*points, STONE)
                        else:
                            m.tri(*points, STONE)


def build(m):
    # Double-height storefront behind a free-standing colonnade.
    lobby = (.55, -.75, 49, 40)
    m.box(*lobby[:2], 0, *lobby[2:], 8, glass("486477"))
    for wall in m.walls(rectangle(*lobby)):
        n = round(wall.length/3)
        wall.row(n, .45, 4.7, 2.54, lambda i: LIGHT if i%3 else GLASS, out=.09)
        wall.box(wall.length/2, 5.4, wall.length, .3, .22, TRIM)
    arcade(m, BASE, 0, 8, (8, 7))
    m.box(-25.8, -.75, 4.8, 6, 10, .42, TRIM)
    m.box(-28.83, -.75, 4.88, .09, 9.8, .12, lit("ffdc9f"))
    m.box(.55, -.75, 8, 54.4, 47, 1.2, STONE)
    offices(m, BASE, 9.2, 52, 12, (16, 14))
    m.box(.55, -.75, 52, 54.5, 47.1, 1.2, STONE, top="a29989")
    # Open terrace beneath the tower transfer floor.
    m.box(1.8, -.6, 53.2, 36, 26, 4.9, GLASS)
    arcade(m, SHAFT, 53.2, 4.9, (6, 5))
    if m.detail:
        for wall in m.walls(rectangle(*BASE)):
            wall.box(wall.length/2, 53.2, wall.length, .2, .84, metal("899ba2"))
            for i in range(3):
                s = wall.length*(i+.5)/3
                wall.box(s, 53.2, 6, 1.5, .68, TRIM, -2)
                wall.box(s, 53.88, 5.8, 1.3, .76, "64805d", -2)
    m.box(1.8, -.6, 58.1, 44, 33.4, .95, STONE)
    offices(m, SHAFT, 59.05, 145.8, 25, (12, 9))
    m.box(1.8, -.6, 145.8, 44, 33.4, .95, STONE)
    # Dark mechanical screen and recessed service roof.
    m.box(1.8, -.6, 146.75, 43.2, 32.6, 2.75, SPANDREL, top="898785")
    for side, wall in enumerate(m.walls(rectangle(*SHAFT))):
        n = (12, 9)[side % 2]
        wall.box(wall.length/2, 149.5, wall.length, .4, 7.2, SPANDREL)
        overhang = .74 if side % 2 else -.74
        wall.box(wall.length/2, 156.7, wall.length+overhang, .74, .7, STONE)
        for i in range(n):
            wall.box(wall.length*i/n, 146.75, .85, .85, 9.95, STONE)
        if m.detail:
            for j in range(15):
                wall.panel(wall.length/2, 147+j*.64, wall.length, .14, metal("4d565c"), .28)
    m.box(-4.65, -.6, 149.5, 3.5, 26, 2.5, "b7b2a6")
    if m.detail:
        for j in range(4):
            m.box(9, -9+j*5.6, 149.5, 6, 5, 2, metal("a1a6a4"))
            m.column(9, -9+j*5.6, 151.5, 2, .3, SPANDREL, 12)
