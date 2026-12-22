"""Two Northside Piers. Long, slightly deflected curtain wall above the inlet."""
from art import glass, metal, warm, washed, pavers, rectangle

PLACE = dict(name="Two Northside Piers", at=[-73.96422062,40.71972285], angle=-39,
             group="building", order=19, anchor=[6,0,107],
             view=[2,0,51,17.65,60,-178], detail=94, replace=[[0,0,33,15]])

GLAZE = glass("64879d")
BALCONY = glass("526875")
BLUE = glass("415d70")
LIGHT = warm("7f98a1")
SLATE = metal("76888d")
PALE = "ece6d7"
ALUMINUM = metal("d0cfbf")
ROOF = "b0b4b0"


def deck(w, s, z, width, detail):
    if detail:
        w.box(s,z,width,1.58,.183,PALE,.72,top="b4ad95")
        w.panel(s,z+.183,width,.96,BALCONY,1.51)
        w.box(s,z+1.13,width,.108,.094,ALUMINUM,1.52)
        for x in (-1,1):
            w.box(s+x*width*.49,z+.18,.086,1.47,1,SLATE,.72)
    else:
        w.panel(s,z+.193,width,.95,BALCONY,1.46)
        w.panel(s,z,width,.196,PALE,1.48)


def build(m):
    ring = [(-19,-5.7),(22.7,-7.4),(24.1,-5.2),(24.3,6.9),
            (27.1,10.31),(-16.59,8.63),(-16.71,2.94),(-18.53,2.61)]
    m.prism(ring,-.85,92.49,GLAZE,cap=pavers("c9c7bd"))
    wing = [(-19,-9.1),(22.35,-10.55),(22.7,-7.4),(-19,-5.7)]
    m.prism(wing,-.83,79.73,BLUE,cap="cdbfae")
    for side, w in enumerate(list(m.walls(ring))+[m.wall(wing[0],wing[1])]):
        # The lower southern floors sit behind the projecting terrace wing.
        start = 25 if side==0 else 0
        stop = 25 if side==8 else 29
        count = max(1,round(w.length/1.49))
        dx = w.length/count
        dz = 3.011
        z0 = 4.43+start*dz
        for i in range(count):
            if m.detail or i%4==0:
                w.panel(i*dx,z0,.104,(stop-start)*dz,"a4b9bf",.142)
            if m.detail and side!=0:
                w.box(i*dx,-.15,.192,.23,4.61,SLATE,.124)
        for k in range(start,stop):
            z = 4.43+k*dz
            w.panel(w.length/2,z,w.length,.325,SLATE,.077)
            w.panel(w.length/2,z+.29,w.length,.216,ALUMINUM,.11)
            for j in range(count):
                if (k*23+j*37+side*11+k*j*19)%67 < 13:
                    w.panel(dx*(j+.5),z+.48,dx-.13,2.37,LIGHT,.061)
            if side==4 and 3<=k<=27:
                deck(w,3.24,z,4.68,m.detail)
                deck(w,w.length-2.7,z,4.22,m.detail)
            if side==8 and k>3:
                deck(w,3.17,z,4.93,m.detail)
        w.box(w.length/2,4.43+stop*dz,w.length+.168,.32,.47,PALE,.086)
    # Roof break over the two end apartments and elevator screen.
    m.box(1.29,-2.09,92.49,27.54,7.31,3.3,BLUE,top=ROOF,bottom=False)
    m.box(-15.53,-2.03,92.49,5.92,6.46,.61,SLATE,top=ROOF,bottom=False)
    m.box(19.57,-1.78,92.49,8.52,6.27,.34,SLATE,top=ROOF,bottom=False)
    fin = [(-16.42,1.34),(23.97,1.34),(23.97,6.9),(14.1,7.28),(-16.33,5.07)]
    m.prism(fin,92.49,98.6,ALUMINUM,cap=ROOF)
    m.box(10.53,.53,92.49,9.3,7.27,8.65,SLATE,top=PALE,bottom=False)
    for w in m.walls(fin):
        if w.length>14:
            w.panel(w.length/2,93.01,w.length*.86,4.49,BLUE,.16)
            if m.detail:
                for i in range(7):
                    w.panel(w.length/2,93.29+i*.59,w.length*.86,.157,SLATE,.22)
        w.box(w.length/2,98.01,w.length+.21,.48,.77,PALE,.093)
    for w in m.walls(rectangle(10.53,.53,9.3,7.27)):
        w.panel(w.length/2,99.8,w.length*.81,.82,BLUE,.17)
    m.column(10.53,.53,101.14,.15,.22,washed("fb6852"),6)
    # Low waterfront lobby in front of the silver mullions.
    lobby = [(-30.41,-10.68),(-19,-9.1),(-18.53,2.61),(-30.61,1.2)]
    m.prism(lobby,-.85,5.89,BLUE,cap=pavers("ceccc6"))
    for w in m.walls(lobby):
        count = round(w.length/2.79)
        for i in range(count):
            w.box(i*w.length/count,-.24,.48,.51,6.19,PALE,.21)
            w.panel((i+.5)*w.length/count,.58,w.length/count-.53,3.5,LIGHT,.076)
        w.box(w.length/2,5.64,w.length+.38,.61,.44,ALUMINUM,.12)
    for x,y in ((-31,-5),(-16,10),(12,-11),(23,11)):
        m.light(x,y,3.9,8.2,"ffd29f")
