"""Broadway and West 28th, with the grid rotated into local axes."""
from art import glass, metal, window, warm, rectangle

PLACE = dict(name="The Ritz-Carlton New York, NoMad",
             at=[-73.98903559, 40.74569749], angle=-29, group="building",
             view=[-5, 2, 83, 17.35, 62, -6], detail=105,
             replace=[[0, 0, 15, 9]])

stone = "d9d6cd"
rim = metal("a8b2ba")
frame = metal("384651")
slate = metal("505760")
blue = glass("456379")
panes = [glass(c) for c in ("54728a", "405e74", "608195", "49687e")]


def build(m):
    base = [(-29.39,-5.51), (2.83,-5.74), (2.5,-13.81), (10.02,-13.95),
            (9.85,-18.03), (28.82,-18.38), (16.62,12.87), (-29.38,12.82)]
    m.prism(base, 0, 15.7, slate, cap="838585")
    for i, wall in enumerate(m.walls(base)):
        if i in (6, 7):
            continue
        for z, h, portion in [(0.3,4.4,.96), (6,3.2,.66), (10.6,3.95,.82)]:
            width = wall.length * portion
            s = wall.length - width/2 if i == 4 else width/2
            wall.panel(s,z,width,h,glass("314d58"),.08)
            n = max(1,round(width/2))
            for j in range(n):
                u = s-width/2 + (j+.5)*width/n
                if (j+2*i+int(z)) % 5 == 1:
                    wall.panel(u,z+.15,width/n-.2,h-.3,warm("ae916e"),.13)
                if m.detail:
                    wall.panel(u-width/n/2,z,.11,h,frame,.16)
        if m.detail:
            for j in range(1,16):
                wall.panel(wall.length/2,j-.15,wall.length,.055,frame,.05)
    # Porte cochere along the recessed entrance.
    m.box(-9,-7.5,4.2,19,4.6,.55,frame)
    for x in (-17,-1):
        m.box(x,-9.3,0,.28,.28,4.2,metal("96846b"))
    for x in (-21,-7,7):
        m.box(x,4,15.7,9,13,12.3,slate,top=False,bottom=False)
        for y in (-2.6,10.6):
            for dx in (-4.45,4.45):
                m.box(x+dx,y,15.7,.52,.52,12.3,stone,top=False,bottom=False)
            m.box(x,y,21.6,9,.36,.45,stone)
            if m.detail:
                for j in range(22):
                    m.box(x,y,16+j*.54,8.3,.19,.09,frame)
    m.box(-6,3.5,28,44.6,17.9,1,rim)

    # Long horizontal ribbons turn the front corners into the side cores.
    for first, count, width in [(0,25,44), (25,9,40)]:
        step = (154.84-29)/34
        start = 29+first*step
        ring = rectangle(-6,3.5,width,17.4,0)
        m.box(-6,3.5,start,width,17.4,count*step,blue,top=False,bottom=False)
        for side, wall in enumerate(m.walls(ring)):
            end = side % 2
            n = 4 if end else 10
            pitch = wall.length/n
            if end:
                core = 12.9 if side == 1 else 4.5
                wall.panel(core,start,9,count*step,stone,.10)
            for f in range(first,first+count):
                z = 29+step*f
                s = (4.3 if side == 1 else 13.1) if end else width/2
                span = 8.6 if end else width
                wall.panel(s,z,span,.92,rim,.14)
                if m.detail:
                    wall.panel(s,z+.92,span,.19,frame,.14)
                    wall.panel(s,z+step-.16,span,.16,frame,.14)
                for j in range(n):
                    u = pitch*(j+.5)
                    narrow = end and abs(u-core)<4.5
                    if narrow and j in (0, 3):
                        continue
                    w = 2.25 if narrow else pitch-.18
                    seed = (f*37+j*71+side*19+f*j*13+f*f*3)%101
                    if seed < 18:
                        tint = window("9da7a5") if seed%3 else warm("c0ad93")
                    elif m.detail or narrow:
                        tint = panes[seed%4]
                    else:
                        continue
                    wall.panel(u,z+1.15,w,step-1.36,tint,.17)
                    if m.detail and not narrow:
                        wall.panel(u-w/2,z+1.1,.095,step-1.25,frame,.21)
        m.box(-6,3.5,start+count*step-.34,width+.42,17.82,.34,rim)

    # Terrace, inset lounge and the open frame carrying the louvered crown.
    m.box(-6,3.5,154.84,34,12,8.26,glass("293f51"),top=False,bottom=False)
    m.box(-6,3.5,163.1,39.6,17,10.7,frame)
    for sign in (-1,1):
        y = 3.5+sign*8.56
        m.box(-6,y,154.84,40,.15,1.05,blue)
        for k in range(6):
            m.box(-25.7+k*7.88,y,154.84,.49,.5,19.16,stone)
        for z in (163.1,173.65):
            m.box(-6,y,z,39.9,.54,.35,stone)
        if m.detail:
            for k in range(20):
                m.box(-6,y,163.7+k*.49,39.45,.17,.12,slate)
            for k in range(10):
                x = -21.3+k*3.4
                m.box(x,3.5+sign*6.08,155, .14,.2,8,slate)
        for k in (2,5,6):
            m.box(-19.6+k*3.4,3.5+sign*6.08,156,3,.09,4,warm("a28d71"))
    m.box(-8,4,173.8,11,6,1.2,slate,bottom=False)
