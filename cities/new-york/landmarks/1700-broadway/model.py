"""1700 Broadway, local west facing the avenue."""
from art import glass, metal, window

BASE = [(-15.5, -25.9), (31.1, -25.9), (31.1, -15.7),
        (15.5, -15.7), (15.5, 25.9), (-15.5, 25.9)]
SHAFT = [(-9.4, -20.2), (15.5, -20.2), (15.5, 20), (-9.4, 20)]
PLACE = dict(name="1700 Broadway", at=[-73.98230245, 40.76355894],
             angle=-28.74, group="building", replace=[BASE],
             view=[2, 0, 86, 17.5, 43, 124], detail=120)

steel = metal("909ca5")
rib = metal("bac3c7")
slate = metal("384250")
shadow = metal("222e3b")
panes = glass("557184")
rooms = [window("b99f79"), window("89a0ac")]


def offices(m, wall, bottom, top, floors, seed):
    length = wall.length
    bays = round(length / 1.55)
    dx = length / bays
    dz = (top - bottom) / floors
    for f in range(floors):
        z = bottom + f * dz
        if floors > 20 and f == 14:
            wall.panel(length/2, z, length, dz, shadow, .06)
            if m.detail:
                for j in range(5):
                    wall.panel(length/2, z + .3 + j*.68, length, .11, slate, .1)
            continue
        wall.panel(length/2, z, length, 1.24, slate, .06)
        if m.detail:
            wall.panel(length/2, z + .43, length, .13, steel, .1)
            wall.panel(length/2, z + 1.18, length, .09, rib, .1)
        for i in range(bays):
            value = (seed*71 + f*137 + i*43 + f*i*17 + i*i*11 + f*f*7) % 101
            if value < 17:
                wall.panel((i+.5)*dx, z+1.26, dx-.19, dz-1.36,
                           rooms[value % 2], .045)
            elif m.detail and value > 84:
                wall.panel((i+.5)*dx, z+1.26, dx-.19, dz-1.36, glass("43596b"), .045)
    for i in range(bays+1):
        major = i % 4 == 0 or i == bays
        if m.detail or major:
            s = min(length-.1, max(.1, i*dx))
            wall.panel(s, bottom, .21 if major else .12, top-bottom, steel, .16)
    wall.panel(length/2, top-.32, length, .32, rib, .21)


def build(m):
    m.prism(BASE, -.6, 5.6, glass("304552"), cap=False)
    m.prism(BASE, 5.6, 41.2, panes, "8b9192")
    for i, wall in enumerate(m.walls(BASE)):
        offices(m, wall, 5.6, 41.2, 10, i)
        n = round(wall.length / 5)
        for j in range(n):
            s = (j+.5)*wall.length/n
            wall.panel(s, .4, wall.length/n-.55, 4, window("998164") if j%3 == 1
                       else glass("587986"), .06)
            if m.detail:
                wall.box(s, 0, .24, .32, 4.6, steel, .15)
        wall.box(wall.length/2, 4.6, wall.length, .42, 1, shadow, .12)

    # Shallow cantilever over the bronze-framed Broadway doors.
    m.box(-17.1, 0, 4.42, 3.4, 10, .26, steel)
    if m.detail:
        for y in range(-5, 6, 2):
            m.box(-15.92, y, 0, .22, .15, 4.42, metal("aa946d"))
            m.box(-17.1, y, 4.68, 3.4, .12, .12, slate)

    m.prism(SHAFT, 41.2, 154.3, panes, "707b83")
    for i, wall in enumerate(m.walls(SHAFT)):
        if i == 1:
            for start, end in [(0, 14.2), (32.8, 40.2)]:
                offices(m, m.wall(wall.xy(start), wall.xy(end)), 41.2, 154.3, 31, int(end))
            wall.panel(23.5, 41.2, 18.6, 113.1, slate, .08)
            for j in range(13):
                wall.panel(14.3 + j*1.53, 41.2, .2, 113.1, steel, .14)
        else:
            offices(m, wall, 41.2, 154.3, 31, i+7)

        # Open mechanical screen around the lower roof.
        w = wall.length
        wall.box(w/2, 154.3, w, .34, 8.3, metal("647280"), -.17)
        wall.panel(w/2, 161.95, w, .65, slate, .06)
        n = round(w/1.55)
        for j in range(n):
            wall.panel((j+.5)*w/n, 154.5, .19 if m.detail else .28, 7.45, rib, .09)

    m.box(12.15, 3.3, 154.3, 5.9, 18.6, 8, steel, bottom=False)
    for y in (-11, 0, 11):
        m.box(.4, y, 154.3, 10, 7, 3, slate, bottom=False)
        if m.detail:
            for x in (-2, 2.8):
                m.column(x, y, 157.3, 2, .5, steel, 12)
                m.column(x, y, 157.8, 1.65, .12, shadow, 12)
