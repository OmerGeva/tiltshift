"""88 Morgan Street, west end of the shared block."""
from art import ashlar, glass, metal, rectangle, water, window, warm

PLACE = dict(name="88 Morgan Residences", at=[-74.03636892, 40.71977328],
             angle=-8, group="building", view=[0, 0, 86, 17.47, 56, 32],
             detail=72, replace=[[0, 0, 36, 38], [9, 29, 18, 13]],
             buildingCut=[[4, 11, 56, 60]])

sand = ashlar("dfbd91")
ivory = ashlar("f4ebd6")
trim = metal("ccc5b3")
blue = glass("526e80")
slate = metal("717e83")


def facade(m, wall, bays, start, end, rows, paint, seed):
    # Spandrels and vertical piers form the grid over continuous dark glass.
    step = wall.length / bays
    pitch = (end-start) / rows
    width = step * .71
    sill = pitch * .28
    for j in range(rows):
        z = start + j*pitch
        wall.panel(wall.length/2, z, wall.length, sill, paint, .08)
        for i in range(bays):
            s = (i+.5)*step
            key = (seed*133 + j*79 + i*59 + i*j*17 + j*j*11) % 103
            if key < 22:
                wall.panel(s, z+sill, width, pitch-sill,
                           warm("71838b") if key < 14 else window("82919b"), .045)
            if m.detail:
                wall.panel(s, z+sill, .105, pitch-sill, trim, .12)
                wall.panel(s, z+pitch*.74, width, .09, trim, .13)
    for i in range(bays+1):
        w = (step-width)*(.5 if i in (0, bays) else 1)
        s = min(wall.length-w/2, max(w/2, i*step))
        wall.panel(s, start, w, end-start, paint, .17)
        if m.detail and 0 < i < bays:
            wall.box(s, start, w*.77, .24, end-start, paint, .21)


def build(m):
    # Low deck joins the retained eastern portion of the parking platform.
    m.box(6.5, 11.5, 0, 51, 56, 20.4, sand, top="c3b59d", bottom=False)
    for a, b in [((-19, 39.5), (-19, 20)), ((32, 39.5), (-19, 39.5)),
                 ((21, -16.5), (32, -16.5))]:
        w = m.wall(a, b)
        for j in range(5):
            w.row(round(w.length/3.6), 4.7+j*3, 1.55, 2.5, blue, out=.12)
        w.box(w.length/2, 19.6, w.length, .55, 1.1, ivory)
    m.box(10.5, 29, 20.4, 21, 16, 5.5, blue, top=slate, bottom=False)
    m.box(10.5, 29, 25.9, 21.5, 16.5, .55, ivory)
    for w in m.walls(rectangle(10.5, 29, 21, 16)):
        for i in range(1, 6):
            w.panel(i*w.length/6, 20.4, .45, 5.5, ivory, .14)
    m.box(-10, 29.5, 20.4, 9, 16, .22, ivory)
    m.box(-10, 29.5, 20.62, 7.5, 14.5, .09, water("55b6c5"))
    if m.detail:
        for side in (-16, -4):
            for j in range(6):
                m.box(side, 23+j*2.4, 20.4, 1.85, .77, .38, "f8e5c2")
    # Street frontage and the two-storey entrance portico.
    m.box(0, 1.5, 0, 42, 37, 23.5, blue, bottom=False, top="bdb6a9")
    for k, w in enumerate(m.walls(rectangle(0, 1.5, 42, 37))):
        if k in (1, 2):
            w.panel(w.length/2, 20.4, w.length, 3.1, ivory, .1)
            continue
        n = 12 if k == 0 else 10
        facade(m, w, n, 4.8, 23.5, 6, ivory, k+40)
        for i in range(n+1):
            w.box(w.length*i/n, 0, .63, .75, 4.8, sand)
        for z in (4.5, 22.8):
            w.box(w.length/2, z, w.length, .8, .55, ivory)
    m.box(4, -18.6, 6.6, 16, 4.1, .65, slate)
    m.box(4, -18.6, 7.25, 16.3, 4.3, .26, trim)
    for x in (-3, 11):
        m.box(x, -19.8, 0, .76, .76, 6.6, ivory)
    if m.detail:
        for x in (1, 4, 7):
            m.box(x, -17.52, 0, 2.8, .45, 3.8, warm("637980"))
            m.box(x, -17.8, 0, .12, .15, 3.8, trim)

    # Offset returns, broad west bays and projecting east centre.
    ring = [(-17,-13.5), (-3,-13.5), (-3,-12), (9,-12), (9,-11),
            (18,-11), (18,-6), (20.5,-6), (20.5,6), (18,6),
            (18,11), (9,11), (9,12), (-3,12), (-3,13.5), (-17,13.5)]
    m.prism(ring, 23.5, 164.2, blue, cap=slate)
    for k, (w, n) in enumerate(zip(m.walls(ring), [4,0,4,0,3,2,0,4,0,2,3,0,4,0,4,9])):
        if not n:
            w.panel(w.length/2, 23.5, w.length, 140.7, ivory, .1)
            continue
        facade(m, w, n, 23.5, 150.1, 44, sand, k)
        facade(m, w, n, 150.1, 163.3, 4, ivory, k+16)
        for z, h in [(149.6, .56), (163.3, .95)]:
            w.box(w.length/2, z, w.length+.3, .91, h, ivory)
    for sign in (-1, 1):
        m.box(-10, sign*14.6, 23.5, 14, 2.2, 118.5, blue, top=trim)
        w = m.wall((-10+7*sign, sign*15.7), (-10-7*sign, sign*15.7))
        facade(m, w, 4, 23.5, 141.5, 41, sand, sign+50)
        w.box(7, 141.5, 14.4, .75, .65, ivory)
        for x in (-17, -3):
            m.box(x, sign*14.6, 23.5, .45, 2.4, 118.5, sand)
    # Unequal mechanical setbacks with projecting limestone coping.
    for x, z, width, depth, h in [(3,164.2,26,18,3.7), (6,167.9,12,10,4.3),
                                (-5,167.9,10,17,4.3), (-1,172.2,16,8,3.6),
                                (-2,175.8,12,3,1.9)]:
        m.box(x, 0, z, width, depth, h-.45, trim, top=False, bottom=False)
        m.box(x, 0, z+h-.45, width+.65, depth+.65, .45, ivory)
        if m.detail:
            for w in m.walls(rectangle(x, 0, width, depth)):
                for j in range(3):
                    w.panel(w.length/2, z+.4+j*.32, w.length-.7, .13, slate, .1)
