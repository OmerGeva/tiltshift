"""The High Line, from Gansevoort to the western rail yards."""
from math import atan2, cos, hypot, sin
from art import metal, lit

PLACE = dict(name="The High Line", at=[-74.005382,40.747004], angle=-29,
             group="attraction", view=[47,-351,10,18.55,48,5],
             anchor=[0,45,10], detail=480)

# Survey stations in the avenue grid, with deck half-widths. X datum is
# 230 m east of the model origin so the long central run sits near X=0.
LINE = [
    (-32,-853,8),(-73,-767,8.4),(-105,-670,8.5),(-133,-598,9),
    (-153,-543,10),(-155,-510,9),(-155,-486,12),(-155,-430,12),
    (-153,-410,8),(-160,-391,9),(-179,-362,11),(-208,-320,8),
    (-220,-297,7),(-224,-275,6),(-226,-204,5),(-229,-180,4.4),
    (-230,19,4.6),(-232,25,7),(-232,128,7),(-230,134,4.6),
    (-230,270,4.6),(-232,298,6),(-232,345,7),(-233,385,5),
    (-233,583,5),(-236,602,5.5),(-243,622,6),(-255,641,6),
    (-271,657,6),(-291,670,6),(-314,680,6),(-339,686,7),
    (-450,686,7),(-578,686,7),(-615,687,7),(-635,691,7),
    (-653,698,7),(-669,708,7),(-685,724,7),(-697,743,7),
    (-704,765,7),(-706,787,7),(-706,875,7),(-703,898,7),
    (-696,918,7),(-685,935,7),(-671,948,7),(-653,960,7),
    (-628,967,7),(-603,968,6),(-570,962,5),(-545,959,5)]
SPUR = [(-300,678,5),(-243,681,5),(-214,680,6),(-195,676,9),
        (-173,667,11),(-153,667,7)]
STEEL = metal("39454a")
RIM = metal("697678")
WOOD = "b67648"
BEDS = ["73964b","96ad55","63834a","a9af5d","668c50"]


# Segment and bent indices where either foot would fall in a roadbed.
# The entire Spur spans the junction.
CROSSINGS = {
    (1,0),(1,4),(3,0),(5,0),(7,0),(9,0),(9,1),(10,0),(10,1),
    (13,0),(14,0),(15,6),(17,0),(17,4),(19,3),(20,0),(22,0),
    (23,2),(23,6),(24,0),(28,0),(29,0),(31,5),(32,0),(43,0),
}


def run(m, path):
    # Shared cross sections keep the inside and outside of bends watertight.
    sections = []
    for i,(x,y,w) in enumerate(path):
        a,b = path[max(0,i-1)],path[min(len(path)-1,i+1)]
        angle = atan2(b[1]-a[1],b[0]-a[0])
        z = 9.2 if path is LINE else 9.32
        if path is LINE and i >= 42:
            z -= (0,.6,1.4,2.2,3,4,5,6,7.5,8.8)[i-42]
        sections.append((x+230,y,z,w,-sin(angle),cos(angle)))

    for i,(a,b) in enumerate(zip(sections,sections[1:])):
        dx,dy = b[0]-a[0],b[1]-a[1]
        length,angle = hypot(dx,dy),atan2(dy,dx)

        def point(t, side, h=0):
            x,y,z,w,u,v = (p+(q-p)*t for p,q in zip(a,b))
            return x+side*w*u,y+side*w*v,z+h

        def band(l,r,h,color,start=0,end=1):
            m.quad(point(start,l,h),point(end,l,h),point(end,r,h),
                   point(start,r,h),color)

        def box(t,side,h,l,w,d,color):
            m.box(*point(t,side,h),l,w,d,color,angle,top=False if h < -3 else None,bottom=False)

        band(-1,1,0,"d7cebb")
        band(1,-1,-1.65,STEEL)
        for t in (0,1):
            if (t==0 and i==0) or (t==1 and i==len(path)-2):
                m.quad(point(t,-1),point(t,1),point(t,1,-1.65),point(t,-1,-1.65),STEEL)
        for sign in (-1,1):
            m.quad(point(0,sign,-1.65),point(1,sign,-1.65),
                   point(1,sign),point(0,sign),STEEL)
            inner = .33 if sign==1 else .46
            if path is LINE and i==10 and sign==1:
                # The timber amphitheatre facing Tenth Avenue.
                for j in range(6):
                    band(.33+j*.1,.43+j*.1,.14+j*.19,WOOD)
                    s = .33+j*.1
                    m.quad(point(0,s,.14+j*.19),point(1,s,.14+j*.19),
                           point(1,s),point(0,s),"785039")
                continue
            band(*sorted((sign*inner,sign*.96)),.08,BEDS[(i+sign)%5])
            if not m.detail:
                continue
            for h in (-1.58,-.18,1.15,.58):
                m.wire(point(0,sign,h),point(1,sign,h),.09 if h<0 else .045,RIM)
            posts = max(1,round(length/4.5))
            for j in range(posts):
                t = j/posts
                m.wire(point(t,sign,-1.6),point(t,sign,1.15),.065,STEEL)
            for j in range(int(length/8)):
                t = (j+.5)*8/length
                box(t,sign*.65,.08,3.6+(i+j)%4,min(a[3],b[3])*.33,
                    .24+(j%3)*.13,BEDS[(i+j+sign)%5])
                if j%3==1:
                    box(t,sign*inner,.08,3,.63,.47,WOOD)
                elif (i+j)%2:
                    # Narrow fingers of grass between the concrete planks.
                    m.tri(point(t-3/length,sign*inner,.085),
                          point(t+3/length,sign*inner,.085),
                          point(t+2/length,sign*(inner-.14),.04),BEDS[i%5])

        if m.detail:
            for side in (-.84,-.59):
                m.wire(point(0,side,.13),point(1,side,.13),.085,"805739")
            for side in (-.25,-.09,.07,.23):
                m.wire(point(0,side,.025),point(1,side,.025),.018,"a9a392")

        count = max(1,round(length/20))
        for j in range(count):
            t = (j+.5)/count
            w = a[3]+(b[3]-a[3])*t
            h = point(t,0)[2]
            if h>2.5 and path is LINE and (i,j) not in CROSSINGS:
                for side in (-.71,.71):
                    box(t,side,-h-4,1,1,h+2.36,STEEL)
                if m.detail:
                    box(t,0,-2.22,1.15,w*1.93,.6,STEEL)
            side = 1 if (j+i)%2 else -1
            if path is LINE and i==10:
                side = -1
            m.tree(*point(t,.71*side,.14),3.7+(i*3+j*7)%5*.69)
            if m.detail:
                m.tree(*point(t+.28/count,.72*side,.14),2.7+(i+j)%3)
                box(t,-.38,.05,2.6,.19,.24,lit("ffc074"))
                m.light(*point(t,-.38,.72),4,"ffb566",True)


def build(m):
    run(m,LINE)
    run(m,SPUR)
