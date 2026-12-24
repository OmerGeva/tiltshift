"""633 Third Avenue, Manhattan. Local west faces Third Avenue."""
from art import glass, metal, window

PLACE = dict(name="633 Third Avenue", at=[-73.9746242, 40.7495666],
             angle=-28.84, group="attraction", view=[-6, 0, 76, 17.63, 49, 177],
             detail=70, replace=[[-6, 0, 48, 29]])

JADE = "405754"
FIN = metal("b1bfba")
ROOF = "aaa99e"
SHADE = glass("24363e")
PANES = [glass(c) for c in ("47616b", "364c56", "607a80", "354b55", "83a3a3")]
ROOM = window("829693")


def build(m):
    # Expose only the portion of each elevation above the next roof.
    def face(a, b, base, top, bays, seed, crown=False):
        wall = m.wall(a, b)
        mid = wall.length / 2
        wall.panel(mid, base, wall.length, top-base, JADE, 0)
        wall.box(mid, top-.25, wall.length, .21, .25, FIN)
        if not bays:
            return
        pitch = wall.length / bays
        end = 141.7 if crown else top-.5
        for i in range(bays):
            s = (i+.5)*pitch
            wall.panel(s, max(base, 5), pitch*.54, end-max(base, 5), SHADE, .07)
            if crown:
                wall.panel(s, end, pitch*.63, top-end-.3, glass("1c2b34"), .07)
                if m.detail:
                    for j in range(1, 14):
                        wall.panel(s, end+j*1.12, pitch*.63, .09, "485654", .16)
            if base == 0:
                wall.panel(s, .3, pitch*.91, 4.45, glass("273a41"), .09)
            if m.detail:
                wall.box(s+pitch*.31, max(base, 5), .105, .32,
                         top-max(base, 5)-.25, FIN, .13)
            else:
                wall.panel(s+pitch*.31, max(base, 5), .14,
                           top-max(base, 5)-.25, FIN, .13)
            for floor in range(36):
                z = 5.7 + floor*3.78
                if z < base+.12 or z+2.08 > end:
                    continue
                key = (i*31 + seed*43 + floor*17 + i*floor*7 + floor**2*13) % 101
                lit = key < 14
                if m.detail or lit:
                    wall.panel(s, z, pitch*.49, 2.08, ROOM if lit else PANES[key % 5], .15)
                if m.detail:
                    wall.panel(s, z+1.43, pitch*.51, .09, "82928e", .23)

    # Slab, including the short returns visible above the front shoulders.
    tower = [(-33.5,-14.8), (15.8,-14.8), (15.8,16.1), (-33.5,16.1)]
    m.cap(tower, 157.7, ROOF)
    for i, (a,b) in enumerate(zip(tower, tower[1:]+tower[:1])):
        face(a, b, 0 if i == 3 else 43.6, 157.7, (16,10,16,10)[i], i, True)
    for sign, y, outer, high in [(-1,-14.8,-27.7,39.1),(1,16.1,30.4,38.2)]:
        def side(a,b,base,top,n):
            if sign > 0:
                a,b = b,a
            face(a,b,base,top,n,round(a[0]+b[1]*3))
        step = y + sign*7.3
        rear = 27.9 if sign > 0 else outer
        lip = y + sign*1.7
        ring = [(-36.2,outer),(-.7,outer),(-.7,step),(-27.7,step),
                (-27.7,y),(-33.5,y),(-33.5,lip),(-36.2,lip)]
        m.cap(ring[::-sign], high, ROOF)
        side(ring[0],ring[1],0,high,11)
        side(ring[1],ring[2],27.3,high,2)
        if outer > rear:
            side((-.7,outer),(-.7,rear),0,27.3,0)
        side(ring[5],ring[6],0,high,0)
        side(ring[6],ring[7],0,high,0)
        side(ring[7],ring[0],0,high,4)
        side((-33.5,y),(-27.7,y),high,43.6,1)
        side((-27.7,y),(-27.7,step),high,43.6,0)
        side((-27.7,step),(-.7,step),high,43.6,8)
        side((-.7,step),(24.8,step),27.3,43.6,8)
        m.cap([(-.7,rear),(24.8,rear),(24.8,step),(-.7,step)][::-sign],27.3,ROOF)
        side((-.7,rear),(24.8,rear),0,27.3,8)
        side((24.8,rear),(24.8,step),0,27.3,2)
    m.cap([(-27.7,-22.1),(24.8,-22.1),(24.8,23.4),(-27.7,23.4),
           (-27.7,16.1),(15.8,16.1),(15.8,-14.8),(-27.7,-14.8)],43.6,ROOF)
    face((24.8,-22.1),(24.8,23.4),0,43.6,14,7)

    # Bronze portal, projecting glass canopy and entrance doors.
    m.box(-33.95,.65,0, .7, 24, 9, glass("213a40"))
    m.box(-34.2,.65,9, 1.6, 24.6,.36,metal("d5bc90"))
    m.box(-35.6,.65,5.2, 4, 13,.36,metal("809fa3"))
    for i in range(-3,4):
        m.box(-34.4,.65+i*1.58,.12,.18,1.48,3.6,
              window("967e60") if i%3 == 0 else PANES[2])
    if m.detail:
        for i in range(-7,8):
            m.box(-34.36,.65+i*1.58,0,.15,.1,9,FIN)
        for i in (-1,1):
            m.box(-34.25,.65+i*12,0,1,.65,9,metal("b19a77"))
            m.light(-36,.65+i*4,4.8,7,"ffce94",False)

    m.box(-7,2.8,157.7,6.7,8.6,3.1,"435152",top="918d81",bottom=False)
    if m.detail:
        for x in (-21,5):
            for y in (-7,0,7):
                m.box(x,y,157.7,4,2.4,.8,"737e7c",top=FIN,bottom=False)
                for dx in (-1,1):
                    m.column(x+dx,y,158.5,.81,.16,"455051",10)
