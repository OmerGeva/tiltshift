"""90 Columbus, the western slab behind the hotel on Columbus Drive."""
from art import metal, glass, window, warm

PLAN = [(-22,-12.6), (22.6,-12.6), (22.6,3.8), (-22,16)]
PLACE = dict(name="90 Columbus", at=[-74.04089144, 40.71948512], angle=-6.7,
             group="building", view=[0,0,80,17.52,59,37], detail=115,
             replace=[[-18,2,7,24], [0,0,21,10], [22,-4.5,4,5]])

ivory = metal("e9e7df")
silver = metal("b7c3c8")
slate = metal("586979")
blue = glass("46657c")
smoke = glass("324c62")


def elevation(m, wall, face, count):
    length = wall.length
    mid = length/2
    pitch = length/count
    # The light frame turns the corners around an inset double-height lobby.
    wall.panel(mid, 0, length, 6, smoke, -1.1)
    wall.box(mid, 5.65, length, 1.55, .55, ivory, -.54)
    for j in range(0, count, 2):
        wall.box(j*pitch+.45, 0, .9, .95, 5.65, ivory, -.31)
        if m.detail:
            wall.panel((j+1)*pitch, .45, pitch*1.4, 4.9,
                       warm("ad9877") if j%6 == 0 else blue, -1)
            wall.panel((j+1)*pitch, .45, .13, 4.9, silver, -.91)
    wall.panel(mid, 6.2, length, 145.8, blue, 0)
    wall.panel(mid, 6.25, length, 1.4, smoke, .07)
    wall.box(mid, 7.62, length, .45, .36, ivory)
    # A central bank of glazing breaks the regular stone piers.
    center = count//2
    for j in range(1, count):
        s = pitch*j
        wide = abs(j-center) >= 2
        width = .69 if wide else .16
        if abs(j-center) == 2:
            width = 1.04
        if m.detail:
            wall.box(s, 8, width, .45 if wide else .26, 144, ivory if wide else slate, .19)
            wall.panel(s-pitch/2, 8, .075, 144, silver, .155)
        else:
            wall.panel(s, 8, width, 144, ivory if wide else slate, .2)
    for floor in range(48):
        z = 8+floor*3
        wall.panel(mid, z, length, .62, slate, .05)
        if m.detail:
            wall.panel(mid, z+.55, length, .115, silver, .1)
        for j in range(count):
            code = ((face*113 + j*277 + floor*631 + 47)**3 // 173) % 107
            if code < 23:
                tint = window("7491a2") if code < 15 else warm("8899a1")
            elif m.detail and code < 64:
                tint = smoke
            else:
                continue
            wall.panel((j+.5)*pitch, z+.72, pitch-.83, 2.16, tint, .09)


def build(m):
    m.cap(PLAN, 152, metal("899599"))
    for face,(wall,count) in enumerate(zip(m.walls(PLAN), (14,6,14,10))):
        elevation(m, wall, face, count)
        # White perimeter screen steps down over the narrower end.
        length = wall.length
        split = length*.56 if face == 0 else length*.44
        parts = [[(0,split,161.2),(split,length,157.2)], [(0,length,157.2)],
                 [(0,split,157.2),(split,length,161.2)], [(0,length,161.2)]]
        for start,end,top in parts[face]:
            wall.box((start+end)/2, 152, end-start, .55, top-152, ivory, -.18)
            if m.detail:
                for i in range(1,round((end-start)/1.55)):
                    wall.panel(start+i*1.55, 152, .055, top-152, silver, .15)
                wall.box((start+end)/2, top-.16, end-start, .73, .18, silver, -.16)
    m.box(-5, 1.1, 152, 16.8, 11, 8.8, silver)
    m.box(16, -4, 152, 4, 12, 5, slate)
    if m.detail:
        for x in (-10,-5,0):
            m.box(x, 1, 160.8, 4, 7, .25, slate)
            for y in (-.65,2.65):
                m.column(x,y,161.05,1.42,.24,metal("394752"),12)
        for y in range(-9,2):
            m.box(16,y,157,3.7,.42,.2,silver)
        for i in range(5):
            m.box(-11,-15+i*.43,i*.16,9, .44,.16,silver)
        m.box(-11,-12.4,0,9,1.4,.8,silver)
        m.box(-11,-13.3,4.98,9.4,3.6,.25,slate)
        for x in (-14,-11,-8):
            m.light(x,-13,4.75,5,"ffcd91",True)
