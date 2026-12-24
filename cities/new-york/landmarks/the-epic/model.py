"""The Epic, looking along the cross streets of Midtown."""
from art import ashlar, brick, glass, metal, window, warm, leaf

PLACE = dict(name="The Epic", at=[-73.99014, 40.7487236], angle=-29,
             group="building", view=[-2, 4, 98, 17.42, 51, 61],
             detail=52, replace=[[-1, 1, 8, 8]])

silver = metal("c1c7ca")
limestone = ashlar("dfcfb9")
slate = metal("596674")
blue = glass("516f88")
pane = glass("7097ac")


def facade(m, a, b, base, top, floors, bays, seed, solid=False):
    wall = m.wall(a, b)
    dx, dz = wall.length / bays, (top-base) / floors
    for j in range(floors):
        z = base+j*dz
        if not solid:
            wall.panel(wall.length/2, z, wall.length, .22, silver, .095)
        for i in range(bays):
            key = (seed*374761393 + j*668265263 + i*2246822519) & 0xffffffff
            key = ((key ^ (key >> 13))*1274126177) & 0xffffffff
            if key % 11 < 2:
                color = warm("96a3ae") if key % 3 else window("849aa7")
            elif solid or (m.detail and key % 5 < 3):
                color = (blue, pane, glass("56788f"))[key % 3]
            else:
                continue
            wall.panel((i+.5)*dx, z+.42, dx*(.65 if solid else .94),
                       dz*(.65 if solid else .73), color, .055)
    if not solid:
        for i in range(1 if m.detail else 2, bays*2, 1 if m.detail else 2):
            wall.panel(i*dx/2, base, .075, top-base, silver, .135)


def build(m):
    # Through-block base. The friary projects beyond the glazed lobby.
    m.box(-5.85, -19, 0, 14.7, 28, 21.1, brick("c5ab91"), bottom=False)
    m.box(-5.85, -16.5, 21.1, 14.7, 20, 4.4, limestone)
    m.box(-10, -12.8, 25.5, 6, 12, 3.1, slate)
    facade(m, (-13.2,-33), (1.5,-33), 0, 21.1, 6, 4, 1, True)
    facade(m, (-13.2,-7), (-13.2,-33), 0, 21.1, 6, 8, 2, True)
    m.box(9.45, -15, 0, 15.9, 20.6, 10, blue, bottom=False)
    facade(m, (1.5,-25.3), (17.4,-25.3), 0, 10, 3, 6, 3)
    m.box(9.45, -14.4, 10, 15.9, 19.4, 11.1, pane)
    facade(m, (1.5,-24.1), (17.4,-24.1), 10, 21.1, 3, 6, 4)
    m.box(9.45,-26,9.6,15.9,4,.4,silver)
    m.box(3,-26,0,3,4,9.6,limestone)
    for x in (6,10,14):
        m.box(x,-25.7,10,3,1,.75,leaf("558153"))
    m.box(-1.05, 21, 0, 36.9, 16.4, 20, pane, bottom=False)
    m.box(-1.05, 17.4, 20, 36.9, 9.2, 5.6, slate)
    facade(m, (17.4,29.2), (-19.5,29.2), 4.7, 20, 5, 14, 5)
    facade(m, (17.4,13), (17.4,29.2), 0, 20, 6, 6, 6)
    m.box(-1.05,29.3,4.3,37,.7,.45,limestone)
    for x in range(-18,17,5):
        m.box(x,29.3,0,.55,.6,4.3,limestone)

    # Folded oriels interrupt the two long curtain walls.
    south = [(-22.2,-6.3),(.4,-6.3),(2.1,-6.75),(2.1,-5.2),(12.9,-5.2)]
    north = [(12.9,14.55),(9.6,14.55),(9.6,15.65),(-1.6,15.65),
             (-5.2,16.45),(-5.2,14.55),(-19.45,14.55)]
    plan = south + [(12.9,-4.15),(16.7,-4.15),(16.7,-1.45),(17.4,-1.45),
                    (17.4,2.1),(14.15,2.1),(14.15,6.55),(17.4,6.55),
                    (17.4,11.05),(16.7,11.05),(16.7,13.65),(12.9,13.65)] + north + [
                    (-19.45,5.35),(-22.2,5.35)]
    m.prism(plan,0,179.5,blue,cap=slate)
    for k,(points,counts) in enumerate(((south,[9,1,0,4]),(north,[1,0,5,2,0,6]))):
        for i,n in enumerate(counts):
            if n:
                facade(m,points[i],points[i+1],25.6,179.5,51,n,10+10*k+i)
    for i,(x,y,end) in enumerate([(16.7,-4.15,-1.45),(14.15,2.1,6.55),
                                   (16.7,11.05,13.65),(-19.45,14.55,5.35),
                                   (-22.2,5.35,-6.3)]):
        facade(m,(x,y),(x,end),25.6,179.5,51,round(abs(end-y)/2),30+i)
    # Pale paired blades flank the recessed vertical slot on the east end.
    for y,d in [(.325,3.55),(8.8,4.5)]:
        m.box(15.95,y,21.1,3.1,d+.1,172,limestone)
    m.box(-1.75,4.7,179.5,29.3,19.7,3.4,silver)
    m.box(.4,4.8,182.9,27.8,11.8,3.6,slate)
    for y in (-1.45,10.65):
        # Two coping edges climbing from west to east.
        for offset,sign in [(0,1),(.4,-1)]:
            a,b = (-13.5,y+offset),(14.5,y+offset)
            if sign == -1:
                a,b = b,a
            m.quad((*a,182.9),(*b,182.9),(*b,189.8+sign*3.3),
                   (*a,189.8-sign*3.3), limestone)
        m.quad((-13.5,y,186.5),(14.5,y,193.1),(14.5,y+.4,193.1),
               (-13.5,y+.4,186.5),silver)
    if m.detail:
        for x in (-8,-3,2,7):
            m.box(x,4.8,186.5,4,6,.65,silver)
            for v in (3.5,6.1):
                m.column(x,v,187.15,1.05,.22,slate,12)
        for y in (.325,8.8):
            for i in range(51):
                m.wall((17.5,y-1),(17.5,y+1)).panel(1,26+i*3.02,.68,1.65,blue)
