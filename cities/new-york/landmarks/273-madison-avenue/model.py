"""Madison at East 40th. Local north faces the recessed entrance court."""
from art import masonry, metal, glass, warm, ashlar

PLACE = dict(name="273 Madison Avenue", at=[-73.979983285, 40.751203705],
             angle=-28.91, group="tower", replace=[[0, 0, 7, 7]], detail=95,
             view=[0, 0, 87, 17.78, 52, 167], anchor=[0, 0, 157.6])

IVORY = masonry("eee8d9")
PIER = ashlar("fff7e5")
TILE = "302f33"
GRANITE = metal("26262b")
SILVER = metal("bac5bf")
ROOF = "8a8880"
PANE = glass("486074")
LAMP = warm("5d6063")


def shops(m, wall, count, door):
    pitch = wall.length/count
    for i in range(count):
        s = (i+.5)*pitch
        width = pitch*.79
        wall.panel(s, .12, width, 8.6, glass("27515b") if i == door else PANE, .08)
        wall.panel(s, .2, width-.4, 3.6, LAMP if i == door or i%3 == 0 else PANE, .15)
        wall.panel(s, 5, width, 1.1, TILE, .17)
        for j in range(3):
            u = s+(j-1)*pitch/3
            wall.panel(u, 10.35, pitch*.23, 1.86, PANE, .08)
            if m.detail:
                wall.panel(u-pitch/6, 10.2, .24, 2.2, SILVER, .1)
        if m.detail:
            for j in range(6):
                wall.panel(s+(j/5-.5)*width, .12, .105, 8.65, SILVER, .21)
            wall.box(s, 3.8, width+.2, 1 if i == door else .26, .26, SILVER, .15)


def stripes(m, wall, lo, hi, floors, count, face, blind=()):
    pitch = wall.length/count
    step = (hi-lo)/floors
    width = min(2.05, pitch*.56)
    for i in range(count):
        s = pitch*(i+.5)
        wall.panel(s, lo, width, hi-lo, TILE, .065)
        if i in blind:
            continue
        for j in range(floors):
            seed = (i*37 + j*19 + face*61 + int(lo)*7 + i*j*13) % 101
            if m.detail or seed < 21:
                wall.panel(s, lo+(j+.22)*step, width-.09, step*.61,
                           LAMP if seed < 21 else PANE, .135)
        if m.detail and pitch > 2.8:
            wall.panel(s, lo, .105, hi-lo, GRANITE, .2)


# Trace each tier counterclockwise from the southwest corner. The rear
# projection stays full height through floor 23. Front runs are east to west.
def slab(m, lo, hi, floors, west, front, side_count):
    ring = [(west,-10.8), (6.8,-10.8), (6.8,-18.2), (18.7,-18.2),
            (18.7,-10.8), (22.3,-10.8)]
    for x, y, n in front:
        ring.extend([(ring[-1][0], y), (x,y)])
    m.prism(ring, lo, hi, IVORY, ROOF)
    for k, (_, y, n) in enumerate(front):
        a, b = ring[6+2*k:8+2*k]
        w = m.wall(a,b)
        stripes(m, w, lo, hi, floors, n, k)
        if m.detail:
            w.box(w.length/2, hi-.36, w.length, .33, .36, PIER)
        if k:
            recess = m.wall(ring[5+2*k], a)
            if recess.length > 2:
                stripes(m, recess, lo, hi, floors, round(recess.length/2.5), k+7)
    stripes(m, m.wall(ring[-1],ring[0]), lo, hi, floors, side_count, 4)
    stripes(m, m.wall(ring[2],ring[3]), lo, hi, floors, 4, 5)
    if lo >= 45:
        stripes(m, m.wall(ring[0],ring[1]), lo, hi, floors, 7, 6)
        stripes(m, m.wall((22.3,-9),(22.3,1)), lo, hi, floors, 3, 8)


def build(m):
    base = [(-23.3,-10.8),(6.8,-10.8),(6.8,-18.2),(18.7,-18.2),
            (18.7,-10.8),(22.3,-10.8),(22.3,11.7),(-23.3,11.7)]
    m.prism(base, 0, 13.8, GRANITE, ROOF)
    shops(m, m.wall(base[-2],base[-1]), 8, 3)
    shops(m, m.wall(base[-1],base[0]), 4, 1)
    slab(m,13.8,45.9,9,-23.3,[(8.8,11.7,4),(-9.7,7.4,6),(-23.3,11.7,4)],6)
    slab(m,45.9,52.7,2,-21.6,[(8.8,10.2,4),(-9.7,7.4,6),(-21.6,10.2,4)],6)
    slab(m,52.7,63.3,3,-19,[(8.8,6.7,4),(-9.7,7.4,6),(-19,7.3,3)],6)
    slab(m,63.3,66.7,1,-16.5,[(9,3.5,4),(-10.4,7.4,6),(-16.5,3.8,2)],5)
    slab(m,66.7,74.3,2,-16.5,[(5.9,3.5,5),(-7.5,7.4,4),(-16.5,3.8,3)],5)
    slab(m,74.3,77.8,1,-14,[(13,2.3,3),(2.6,3.8,3),(-3.9,7.4,2),(-14,3.8,3)],5)
    slab(m,77.8,84.3,2,-14,[(13,2.3,3),(-14,3.8,8)],5)

    shaft = [(-10.4,-10.8),(9.4,-10.8),(9.4,3.8),(-10.4,3.8)]
    m.prism(shaft, 84.3, 149.1, IVORY, ROOF)
    for face, (count, blind) in enumerate([(8,range(5)),(5,()),(6,()),(5,(3,4))]):
        w = m.wall(shaft[face],shaft[(face+1)%4])
        stripes(m,w,84.3,149.1,20,count,face,blind)
        pitch = w.length/count
        for i in range(count):
            s = (i+.5)*pitch
            w.panel(s,148.65,pitch*.74,.55,TILE,.18)
            if m.detail:
                for sign in (-1,1):
                    w.panel(s+sign*.34,148.4,.26,1.05,PIER,.24)
                if i:
                    w.box(s-pitch/2,145.8,.72,.55,4.4,PIER,.09)
        w.box(w.length/2,149.1,w.length-.56,.55,.48,PIER)

    pent = [(-4.4,-10.7),(5.6,-10.7),(8.8,-7.7),(8.8,1),(5.9,3.3),(-4.4,3.3)]
    m.prism(pent,149.1,155.6,glass("566e7a"),ROOF)
    for z in (151.8,155.1):
        for a,b in zip(pent,pent[1:]+pent[:1]):
            w = m.wall(a,b)
            w.panel(w.length/2,z,w.length,.5,SILVER,.07)
    m.box(-7.3,-7.55,149.1,5.8,6.4,3.9,IVORY,bottom=False)
    m.box(-7.8,-3,149.1,2.5,2.6,8.5,metal("858886"),bottom=False)
    if m.detail:
        m.column(8.97,-4,149.1,.19,6.1,SILVER,8)
        # Pipe rails on the exposed eastern terrace and penthouse.
        for ring, z in [(pent+[pent[0]],155.6),
                        ([(9.4,3.15),(12.5,3.15),(12.5,1.7),(21.7,1.7),(21.7,-10.2),(18.1,-10.2),
                          (18.1,-17.6),(7.4,-17.6),(7.4,-10.8)],84.3)]:
            for a,b in zip(ring,ring[1:]):
                w = m.wall(a,b)
                n = max(1,round(w.length/2.4))
                m.beam((*a,z+.94),(*b,z+.94),.065,SILVER,4)
                for i in range(n):
                    m.column(*w.xy(i*w.length/n),z,.06,.94,SILVER,4)
        for x in (-2,1,4):
            m.box(x,-3,155.6,2,3,.65,SILVER,bottom=False)
            m.column(x,-3,156.25,.79,.14,GRANITE,10)
