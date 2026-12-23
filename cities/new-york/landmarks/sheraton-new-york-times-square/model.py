"""Seventh Avenue and West 52nd Street. Local x follows the cross street."""
from art import ashlar, glass, metal, window

PLACE = dict(name="Sheraton New York Times Square Hotel",
             at=[-73.98147130, 40.76235814], angle=-29.1,
             group="attraction", view=[0, 0, 75, 17.43, 45, 70],
             detail=52, replace=[[0, 3.5, 26, 20]])

stone = ashlar("b3a59e")
marble = ashlar("eee9df")
buff = "d5ae7b"
roof = "686765"
pane = glass("37434e")
steel = metal("afa99e")


def rooms(m, a, b, bays, count, seed, base=18.2):
    w = m.wall(a, b)
    pitch = w.length / bays
    for floor in range(count):
        z = base + floor * 2.96 + .44
        w.panel(w.length/2, z, w.length, 1.76, pane, .065)
        if m.detail:
            w.panel(w.length/2, z-.12, w.length, .12, steel, .07)
        for i in range(bays):
            x = pitch * (i+.5)
            key = (seed*317 + floor*97 + i*173 + floor*i*37) % 997
            if key % 11 < 2:
                w.panel(x, z+.07, pitch*.78, 1.61, window("8c8170"), .13)
            elif m.detail and key % 4 == 0:
                w.panel(x, z+.07, pitch*.82, 1.61, glass("505860"), .13)
            if m.detail:
                w.panel(x-pitch*.46, z, .11, 1.76, metal("736961"), .14)


def build(m):
    # Low meeting halls step up from 52nd Street toward 53rd.
    base = [(-34,-27),(42.4,-27),(42.4,-3),(43.3,-3),(43.3,33.4),
            (-13.8,33.4),(-13.8,30.7),(-19.5,29.6),(-20.7,33),
            (-47.2,33),(-38.7,-3),(-41.5,-4),(-41.4,-5.6),
            (-47.3,-5.6),(-47.8,-10.3),(-47.3,-15.6),(-44.9,-19.4),
            (-41.2,-21.3),(-37,-22.4),(-34,-22.1)]
    m.prism(base, 0, 10, stone, cap=roof)
    m.prism([(-38.7,-3),(-13,2),(-20.7,33),(-47.2,33)], 10, 12.2, stone, cap=roof)
    m.prism([(-13.2,2.5),(39,-5.5),(43.3,-3),(43.3,33.4),
             (-13.8,33.4),(-13.8,30.7),(-19.5,29.6)], 10, 18.2, stone, cap=roof)
    m.box(29.45,-20.05,10,25.9,13.9,5.2,stone,top=roof,bottom=False)
    m.box(35.7,-18.8,15.2,13,9,3.7,"a29b91",bottom=False)
    for index, bays in [(0,12),(3,6),(4,9),(9,6),*( (i,1) for i in range(13,19) )]:
        w = m.wall(base[index], base[index+1])
        step = w.length/bays
        w.panel(w.length/2, 8.95, w.length, .45, marble, .09)
        for j in range(bays):
            x = (j+.5)*step
            w.panel(x,.45,step-.64,4.65,window("756855") if j%3==0 else pane,.08)
            w.panel(x,6,step-.85,2.25,pane,.08)
            if m.detail:
                w.box(x-step/2,0,.48,.55,9,marble,.1)
                w.panel(x,.45,.12,4.65,steel,.16)
                w.panel(x,4,step-.64,.12,steel,.16)
    # Entrance and projecting glass hood on the avenue
    m.box(-44,13,4.45,8,14,.65,metal("73675f"),-.232)
    if m.detail:
        for y in (7,19):
            m.column(-46.6-(y-13)*.235,y,0,.24,4.45,steel,8)
            m.light(-45,y,4,6,"ffcf89",False)

    slab = [(-40.3,-21.1),(-5.8,-13.2),(39.6,-13.1),(39.6,3.8),
            (-7.2,3.7),(-38.4,-2.8)]
    m.prism(slab, 10, 140.8, buff, cap=roof)
    wing = [(-28.1,-.75),(-13.2,2.35),(-19.9,31.4),(-34.2,28.4)]
    m.prism(wing, 12.2, 60, buff, cap=roof)
    for i, n in [(0,10),(1,13),(3,13),(4,9)]:
        rooms(m, slab[i], slab[i+1], n, 41, i+1)
    for i in (1,3):
        rooms(m, wing[i], wing[(i+1)%4], 8, 14, i+6)
    for ring, i, top in [(slab,2,140.8),(slab,5,140.8),(wing,2,60)]:
        w = m.wall(ring[i],ring[(i+1)%len(ring)])
        w.panel(w.length/2,10,w.length,top-10,marble,.075)
        if m.detail:
            for z in range(21,int(top),9):
                w.panel(w.length/2,z,w.length,.105,"b9b4ab",.16)
            for k in range(1,5):
                w.panel(w.length*k/5,10,.085,top-10,"c4beb6",.17)
    m.box(41,-2.5,10,2.8,6,131.6,marble,bottom=False)
    # Two offset penthouse screens follow the fold of the guest floors.
    west = [(-25.4,-15.8),(-5.5,-10.8),(-5.9,1.7),(-28.1,-.6)]
    east = [west[1],(32,-10.6),(31.6,1.9),west[2]]
    for ring, top in [(west,151.4),(east,152.4)]:
        m.prism(ring,140.8,top,marble,cap="96938a")
        for i in (0,2):
            w = m.wall(ring[i],ring[i+1])
            w.panel(w.length/2,142,w.length-1,top-144,metal("706d68"),.08)
            if m.detail:
                for j in range(1,int(w.length)):
                    w.panel(j,142,.17,top-144,steel,.16)
