"""The High Line, from Gansevoort to the western rail yards."""
from math import atan2, cos, hypot, sin
from random import Random
from art import metal, lit, glass, brick, curtain, warm, rectangle

PLACE = dict(name="The High Line", at=[-74.005382,40.747004], angle=-29,
             group="attraction", view=[25,-324,10,19.1,47,5],
             anchor=[0,45,10], detail=950,
             replace=[[-9,-232,76,49],[7,-172,60,24],
                      [106,-617,27,26],[132,-715,41,45]],
             buildingCut=[[76,-459,28,64],[74,-388,21,49]])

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


def meadow(m, point, length, sign, inner, seed, width):
    # Drifts follow the retained track. Bury the trunks of the low canopy
    # instances in the planting substrate to make an irregular shrub layer.
    rng = Random(seed)
    count = max(1,round(length/2.1))
    for j in range(count):
        t = (j+rng.uniform(.18,.82))/count
        margin = sign*(inner+.08)
        outer = sign*.91
        crown = rng.uniform(1.05,2.45)
        species = rng.choice(("oak","elm","dogwood","hornbeam"))
        offset = rng.uniform(margin,outer)
        if m.detail or j%3==0:
            m.tree(*point(t,offset,-.37*crown),crown,species)
        if not m.detail:
            continue
        # Broken ribbons of seed heads and flowering perennials.
        plant = rng.choice(("9eaf54","7a9941","b6b85f","628346","96a54b"))
        bloom = rng.choice(("e9c46b","d6ab60","b898bc","f1dcac","bb7864"))
        for k in range(3 if width>6 else 2):
            u = (j+(k+.55)/3)/count
            s = rng.uniform(margin,outer)
            x,y,z = point(u,s,.08)
            if k==0 and width>5:
                m.tree(*point(u,s,-.74),2.05,"elm")
            r = rng.uniform(.48,.93)
            h = rng.uniform(.42,1.06)
            top = (x+.11,y-.07,z+h)
            ring = [(x-r,y-.22,z),(x+.13,y-r,z),(x+r,y+.17,z),(x-.12,y+r,z)]
            for a,b in zip(ring,ring[1:]+ring[:1]):
                m.tri(a,b,top,plant)
            if k==1:
                for dx,dy in ((.12,.28),(-.27,-.05),(.26,-.18)):
                    m.tri((x,y,z+.18),(x+dx-.09,y+dy,z+h+.17),
                          (x+dx+.1,y+dy+.12,z+h+.09),bloom)


def lantern(m):
    # West and east wings leave the full viaduct open above the low lobby.
    m.box(5,-239,-2,23,15,7.7,glass("709091"))
    m.box(5,-239,5.7,23.2,15.2,.24,metal("706960"))
    for x,y,w,d,floors in [(-32,-246,52,27,22),(-10,-218,14,27,10),
                           (25,-231.5,22,54,10)]:
        roof = floors*3.42+1
        ring = rectangle(x,y,w,d)
        m.prism(ring,-3,roof,brick("796f65"),cap="918b81")
        m.box(x,y,roof,w*.48,d*.52,2.4,metal("736e66"))
        for wall in m.walls(ring):
            n = round(wall.length/4.2)
            bay = wall.length/n
            for j in range(n):
                s = (j+.5)*bay
                if not m.detail:
                    wall.panel(s,1,bay*.76,roof-2,curtain("577078"),.12)
                    continue
                for f in range(0,floors,2):
                    base = f*3.42+.6
                    # Faceted double-height bow, bronze spandrel and mullions.
                    edges = [(s-bay*.41,.02),(s-bay*.28,.84),
                             (s+bay*.28,.84),(s+bay*.41,.02)]
                    for (a,u),(b,v) in zip(edges,edges[1:]):
                        low,high = base+.18,base+6.52
                        ink = warm("66818a") if (f*3+j)%7<2 else glass("4d6873")
                        m.quad(wall.pt(a,low,u),wall.pt(b,low,v),
                               wall.pt(b,high,v),wall.pt(a,high,u),ink)
                        m.wire(wall.pt(a,base+3.42,u),wall.pt(b,base+3.42,v),.11,"57493e")
                        m.wire(wall.pt(a,low,u),wall.pt(a,high,u),.07,"493e36")
                    m.quad(*(wall.pt(a,high,v) for a,v in edges),"96836b")
                    m.quad(*(wall.pt(a,low,v) for a,v in reversed(edges)),"665447")
                    m.wire(wall.pt(s,low,.85),wall.pt(s,high,.85),.046,"413f39")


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

        covered = path is LINE and i==7
        band(-1,1,0,"d9d1c1")
        band(1,-1,-1.65,STEEL)
        for t in (0,1):
            if (t==0 and i==0) or (t==1 and i==len(path)-2):
                m.quad(point(t,-1),point(t,1),point(t,1,-1.65),point(t,-1,-1.65),STEEL)
        for sign in (-1,1):
            m.quad(point(0,sign,-1.65),point(1,sign,-1.65),
                   point(1,sign),point(0,sign),STEEL)
            inner = .33 if sign==1 else .46
            if path is LINE and i==10 and sign==1:
                m.wire(point(0,1,2.12),point(1,1,2.12),.075,STEEL)
                for j in range(17):
                    m.wire(point(j/16,1,0),point(j/16,1,2.12),.06,STEEL)
                # The timber amphitheatre facing Tenth Avenue.
                for j in range(6):
                    band(.33+j*.1,.43+j*.1,.14+j*.19,WOOD)
                    s = .33+j*.1
                    m.quad(point(0,s,.14+j*.19),point(1,s,.14+j*.19),
                           point(1,s),point(0,s),"785039")
                continue
            band(*sorted((sign*inner,sign*.96)),.08,BEDS[(i+sign)%5])
            if not covered:
                meadow(m,point,length,sign,inner,1000*i+sign+7,min(a[3],b[3]))
            if not m.detail:
                continue
            for h in (-1.58,-.18,1.15,.58):
                m.wire(point(0,sign,h),point(1,sign,h),.09 if h<0 else .045,RIM)
            posts = max(1,round(length/4.5))
            for j in range(posts):
                t = j/posts
                m.wire(point(t,sign,-1.6),point(t,sign,1.15),.065,STEEL)
            # Cedar benches on paired feet with a recessed strip light.
            for j in range(int(length/17)):
                t = (j+(.32 if sign>0 else .68))*17/length
                seat = sign*(inner-.035)
                for offset in (-1.05,1.05):
                    box(t+offset/length,seat,.02,.19,.5,.39,STEEL)
                for offset in (-.2,0,.2):
                    box(t,seat+offset/min(a[3],b[3]),.41,3,.18,.11,WOOD)
                box(t,seat,.32,2.15,.52,.065,lit("ffbb77"))

        if m.detail:
            # Weathered ties and twin rails sit above the planting soil.
            ties = round(length/1.45)
            for j in range(ties):
                t = (j+.5)/ties
                m.wire(point(t,-.91,.145),point(t,-.51,.145),.104,"685448")
            for side in (-.84,-.59):
                m.wire(point(0,side,.245),point(1,side,.245),.077,"935432")
            for side in (-.39,-.31,-.23,-.15,-.07,.01,.09,.17,.25):
                m.wire(point(0,side,.045),point(1,side,.045),.021,"aaa396")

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
            if covered:
                continue
            m.tree(*point(t,.71*side,.14),3.7+(i*3+j*7)%5*.69)
            if m.detail:
                m.tree(*point(t+.28/count,.72*side,.14),2.7+(i+j)%3)
                m.light(*point(t,-.38,.72),4,"ffb566",True)


def passages(m):
    # 505 W 19th: two wings sharing a low base.
    m.box(7,-172,-2,64,26,7.7,glass("5b6768"))
    for x,w in ((-16,19),(23,33)):
        m.box(x,-172,5.7,w,27,25.3,curtain("62747b"),top="a69989")
        if m.detail:
            for level in range(8):
                m.box(x,-172,6+level*3.45,w+.24,27.24,.24,"c4b8a7")
    # The Standard's glazed slab on exposed piers above the southern walk.
    for x,y,a in ((120,-714,-.17),(147,-718,-.34)):
        m.box(x,y,18,29,16,61,curtain("7195a0"),a,top="a5a69e")
        pier = 119 if x==120 else 157
        for offset in (-4,4):
            for direction in (-1,1):
                m.beam((pier,y+offset,-3),(pier+direction*3,y+offset,18),
                       1.28,"c7bfb2",4,.99)
        if m.detail:
            for z in range(18,79,4):
                m.box(x,y,z,29.24,16.24,.26,"ded9c9",a)
    m.box(112,-714,-3,29,25,9,glass("536971"),top="9f9886")
    m.box(148,-720,-3,26,21,8,brick("896d58"),top="a09387")
    for x in (108,119,146):
        m.box(x,-716,79,6,5,1.35,metal("827e75"))
    # Covered galleries. Keep the eastern portions of the long blocks and
    # close the exposed western faces with matching inner walls.
    for x,y,w,d,h in ((106,-617.5,30,31,62),(79,-459,22,62,37.7),
                      (76,-386,17.3,46,79)):
        finish = brick("af9783") if x==79 else curtain("708590") if x==76 else brick("aa8265")
        m.box(x,y,18,w,d,h-18,finish,top="beb8af")
        m.box(x,y,h,w+.28,d+.28,.45,metal("8f8e87"))
        m.box(x,y,h+.45,w*.49,d*.36,1.6,metal("aaa59a"))
        for yy in (-.33,.33):
            m.box(x,y+yy*d,h+.45,3,4,.72,metal("8b8b80"))
        m.box(x+w/2-.55,y,-3,1.1,d,21,brick("806855"))
        m.box(x,y,17.65,w+.15,d+.1,.35,metal("575352"))
        if m.detail:
            for wall in m.walls(rectangle(x,y,w,d)):
                if x==76:
                    for z in range(19,int(h)-2,4):
                        wall.panel(wall.length/2,z,wall.length,.32,"a9b6bc",.08)
                    continue
                bays = round(wall.length/3.45)
                for z in range(19,int(h)-2,4):
                    wall.row(bays,z,2.64,2.13,warm("546471"))
                    wall.panel(wall.length/2,z-.24,wall.length,.27,"cbbdab",.09)
                for j in range(1,bays):
                    wall.box(wall.length*j/bays,18,.32,.33,h-18,"a5927f",.09)
            # Keep structural legs outside the walk on the open side.
            if x!=76:
                for yy in (-.44,0,.44):
                    m.box(x-w/2+.5,y+yy*d,-3,.95,1,21,STEEL)
            for j in range(round(d/6)):
                m.box(x,y-d/2+3+6*j,17.38,w,.28,.27,STEEL)
                m.box(x,y-d/2+3+6*j,17.27,4,.16,.11,lit("ffda9b"))


def build(m):
    lantern(m)
    passages(m)
    run(m,LINE)
    run(m,SPUR)
