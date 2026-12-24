"""Gillette's South Boston plant. The 2009 glass lobby leads into the brick
headquarters block. A long 8 m shed and the later wings share its walls.

Rings follow the city roof survey. Heights are metres above the ground at the
lobby, checked against airborne lidar. Bay counts and pane sizes are estimates.
"""
from math import cos, hypot, radians, sin
import shapely as sh
from art import brick, curtain, edges, glass, lit, masonry, metal, mirror, rectangle, warm

OUTLINE=[(-22.2,1.7),(-15,9),(-11.9,9.6),(-1.5,5.3),(18.7,4.7),(26.4,28.4),(27.7,28),(31.3,39.9),
         (40.5,44.8),(83.2,30.4),(85.1,30.8),(184.8,266.4),(189.8,268.4),(218.4,256.2),(222.9,250.6),
         (227.2,248.8),(237.6,272.7),(233.1,274.6),(234.4,278.1),(246.1,273.9),(252,287.5),(255.5,285.8),
         (249.7,272.4),(280.5,259.5),(288.5,274.6),(286.4,275.7),(295.1,293.3),(296.8,292.4),(311.6,322),
         (324.1,315.9),(323,313.7),(351.7,299.4),(357,299.8),(365.8,291.3),(360.6,280.7),(355.7,283.1),
         (345.8,263.2),(351.5,260.4),(344.6,246.6),(336,232),(339.3,230.3),(335.9,223.8),(333.8,224.8),
         (308.8,166),(294.6,172),(289,158.6),(266.5,167.8),(269.2,174.2),(258.5,178.9),(260.9,184.3),
         (250.7,190.6),(238,192.5),(232.5,198.3),(225.6,182.2),(221.6,184),(217.1,173.4),(230,165.8),
         (225.7,156.1),(212.1,161.9),(210.2,157.2),(232.5,147.6),(230.4,142.6),(292.1,116.3),(283.6,96.4),
         (279.7,98),(273.1,85.9),(256,93.2),(242.7,97.4),(194.1,119.5),(164.5,49.5),(167.2,42.6),
         (158.5,22.5),(153.7,24.5),(150.4,16.6),(156.3,14),(148.1,-5.6),(222.5,-37.1),(207.4,-72.2),
         (203.5,-70.6),(200,-81.2),(167.7,-117.7),(158.1,-114.5),(151.1,-112.4),(122.8,-103.5),(132.8,-72.7),
         (117.4,-72.8),(105.4,-68.5),(98.4,-61.9),(82.8,-57.1),(80.4,-64.9),(116.3,-76.5),(108.9,-99.4),
         (16.8,-69.9),(20.6,-57.5),(16.7,-56.3),(12.6,-68.8),(-63.1,-45.2),(-64.1,-19),(-55.8,-18.1),
         (-50,.9),(-59.4,3.8),(-56.7,12.3)]
PLACE=dict(name="Gillette World Shaving Headquarters",group="building",at=[-71.0563576,42.343986],angle=0,
           view=[24,8,13,17.55,58,158],detail=95,anchor=[-6,-28,40],replace=[OUTLINE])

BRICK=brick("8f4b3c")
DARK=brick("7b4a3e")
TAN=masonry("c8b9a5")
STONE="d8d0c1"
STEEL=metal("a4abad")
SILVER=metal("b7bdbe")
WHITE="cdd1cf"
ROOF="c5c9c8"
GREY="8d8c88"
BLACK="59605f"
PANE=glass("4c6470")
ROOM=warm("877a62")
BASE=-2.5

# ring, wall top, roof drop behind the parapet, wall, roof, facade
VOLUMES=[
 ([(-62.5,-44.8),(12.2,-68.1),(29,-14.7),(-21.7,1.2),(-30.1,-27.5),(-58.9,-21.2),(-63.5,-19.9)],38.5,2.3,BRICK,ROOF,"office"),
 ([(-55.4,-18.8),(-30.1,-27.5),(-21.8,1),(-56.4,11.6),(-58.7,4.2),(-49.2,1.2)],7.3,1,SILVER,"626965","panel"),
 ([(-59,-21.4),(-57.7,-17.5),(-50.7,-19.6),(-51.9,-23.6)],41.2,0,BRICK,GREY,None),
 ([(15.4,-10.4),(27.6,-14.2),(40,23.4),(27.2,27.5)],8.5,0,SILVER,GREY,None),
 ([(14.9,-10.3),(15.5,-10.5),(27.8,27.3),(27.2,27.5)],13.4,0,SILVER,SILVER,"screen"),
 ([(28,27.2),(61.2,16.8),(66.9,35.6),(40.5,44.1),(31.8,39.5)],15.9,.7,DARK,ROOF,"works"),
 ([(61.2,16.8),(78.3,11.4),(83.3,24.7),(83.1,29.7),(66.9,35.6)],14.4,.6,DARK,ROOF,None),
 ([(32.8,1.6),(54.4,-5.1),(61.2,16.8),(40,23.4)],17,.4,DARK,ROOF,None),
 ([(54.4,-5.1),(58,-9.7),(66,14.8),(61.2,16.8)],14.8,0,DARK,GREY,None),
 ([(58,-9.7),(95.8,-22),(102.5,-2.5),(97,4.5),(65.7,14.5)],20.1,.8,DARK,GREY,"works"),
 ([(29.8,-7.6),(93.6,-28.5),(95.8,-22),(32.8,1.6)],4.8,0,DARK,BLACK,None),
 ([(27.6,-14.2),(88.1,-34),(93.6,-28.5),(29.8,-7.6)],8,0,DARK,GREY,None),
 ([(26.5,-40.8),(54.5,-51.5),(67,-55),(78.9,-39.3),(77.8,-31.2),(33.9,-17)],21.8,.8,BRICK,ROOF,"works"),
 ([(17.5,-69.5),(64.5,-84.8),(71.9,-61.3),(24.7,-46.4),(19.5,-43.1)],24.2,.9,BRICK,ROOF,"works"),
 ([(71.5,-62.6),(79.7,-65.3),(82.4,-56.4),(117.6,-71),(125.5,-46),(77.9,-30.8),(75.6,-38.3),(78.9,-39.3)],36.7,1.1,TAN,ROOF,"frame"),
 ([(64.5,-84.8),(108.5,-98.6),(115.5,-76.9),(71.5,-62.6)],5.6,.7,BRICK,BLACK,"low"),
 ([(123.6,-103.1),(158.9,-114.1),(167.5,-117),(199.5,-80.9),(201.6,-73.3),(135,-67.9)],13.1,.7,BRICK,ROOF,"works"),
 ([(135,-67.9),(172.9,-80.1),(178,-64.1),(140.1,-51.8)],17.6,0,SILVER,WHITE,None),
 ([(118.7,-67.5),(135,-72.8),(140.1,-51.8),(203.2,-69.8),(125.5,-46)],8,0,BRICK,ROOF,None),
 ([(88.1,-34),(207.1,-71.4),(221.6,-37.5),(141.3,-3.4),(129.8,-30.3),(97.7,-16.6)],8.1,0,BRICK,ROOF,"low"),
 ([(83.3,24.7),(78.3,11.4),(97,4.5),(102.5,-2.5),(97.7,-16.6),(129.8,-30.3),(228,200.8),(262.4,186.3),
   (308.4,166.8),(333.5,225.6),(278,253.2),(280.7,258.7),(256.8,268.6),(244.7,240.6),(222.5,250.2),
   (217.9,255.7),(189.7,267.7),(185.2,265.9),(85.5,30.3)],8.1,0,BRICK,ROOF,"hall"),
 ([(227.5,248),(244.7,240.6),(256.8,268.6),(239.7,276)],7,0,BRICK,ROOF,"low"),
 ([(278,253.2),(327.8,228.4),(338.7,250.3),(289.3,274.9)],7,0,BRICK,ROOF,"low"),
 ([(288.9,275.1),(344.4,247.4),(350.7,260.1),(345,262.9),(360.6,294.3),(322.2,313.4),(323.3,315.6),(311.9,321.2)],5.4,0,BRICK,ROOF,"low"),
 ([(247.2,189.4),(267.9,184),(270.5,190.2),(264.9,192.6),(269.7,203.8),(257.9,208.8)],12.6,0,SILVER,WHITE,None),
 ([(267.3,168.1),(288.7,159.4),(294.3,172.8),(273.1,181.8)],3.9,0,DARK,BLACK,None),
 ([(199.1,118),(272.8,86.7),(278.1,99.3),(221.5,123.4),(227.8,138.1),(210.7,145.4)],8.9,.4,BRICK,BLACK,"low"),
 ([(221.5,123.4),(283.2,97.2),(291.2,116),(229.5,142.2)],24.6,.6,BRICK,"6f7472","works"),
 ([(210,146),(228,138.3),(231.3,145.2),(213,153)],14.6,0,SILVER,GREY,None),
 ([(209.6,161.7),(224.7,156.6),(229.2,165.4),(215,171.5)],8.4,0,SILVER,WHITE,None),
 ([(153.4,25.3),(158.1,23.3),(166.4,42.2),(161.5,44.3)],3.8,0,BRICK,ROOF,None),
 ([(141,-3.4),(147.3,-5.9),(155.5,13.7),(149.6,16.2)],4.7,0,BRICK,ROOF,None),
 ([(194,120),(199,118),(214,153),(209,155)],4.2,0,BRICK,ROOF,None),
 ([(331,234),(335.2,231.7),(343.3,248),(339,250)],2.8,0,BRICK,GREY,None),
]

# Rooftop rooms, monitors and plant. x, y, width, depth, top, bearing of the width
PLANT=[
 (-46,-38,28,17,40.7,-17,WHITE),(-24,-43.3,5,4.2,45,-17,GREY),(-35.6,-41,5.5,7.7,43,-18,WHITE),
 (-15.8,-5.3,4.4,6.2,39.3,-18,WHITE),(-18.5,-14.5,12,4.5,41.2,-17,WHITE),
 (-18.5,-20,8,6.6,40.1,-17,GREY),(-3.9,-50.5,7.4,12,41.7,-17,WHITE),(12.1,-42.9,5.6,7,39.2,-17,WHITE),
 (-9.4,-33.6,5.4,10,40,-17,"9c5b49"),(-15.9,-50.7,4.1,5.2,40.5,-17,GREY),
 (118.8,-55.6,7,12.4,39.6,-18,WHITE),(103.6,-65,4.6,4.4,45.4,-18,GREY),(108.7,-65.6,5.8,4.8,40,-18,GREY),
 (46.8,26.7,14.1,6.4,22.6,-17,WHITE),(76.3,5.5,5.5,10.3,22.6,-18,GREY),(85.4,5.3,5.6,3.1,22,-17,GREY),
 (86.5,-26.2,3.4,13.8,16.8,-18,STEEL),(30,-20.5,9.1,5.4,13.7,-17,STEEL),(32.5,-11.7,7.7,6.1,13.2,-18,STEEL),
 (40.1,-32.6,11.4,5.4,23.8,-18,"9c6a55"),(49.7,-37.1,9.6,2.8,23.5,-18,GREY),(58.7,-40.6,2.6,11.4,24.1,-17,GREY),
 (72.6,-49.7,5.8,7.7,24.2,-17,WHITE),(40.1,-74.7,5.8,4.1,27.7,-17,GREY),(54.7,-68.7,8.5,4,26.4,-10,WHITE),
 (60.5,-74.2,7.4,1.9,26.4,-15,WHITE),(146.2,-67.4,9.7,7.8,20.9,-18,WHITE),(139.9,-73.2,5.1,6,16.9,-18,WHITE),
 (75.2,-75.4,2.3,12.3,8.6,-18,GREY),(106.3,-24.5,5.3,10.8,12.2,-23,STEEL),(140.7,-14.7,3.6,10.7,12,-23,STEEL),
 (112.9,.2,3.3,8.8,11.8,-23,STEEL),(182.5,-47.5,11.5,2.6,11.4,-24,STEEL),(203.1,-44.5,3.3,10.6,10.9,-23,STEEL),
 (184.8,-36.9,3.4,10.6,10.9,-23,STEEL),(135.3,53.5,3.6,11.4,10.8,-23,STEEL),(155.5,139.4,7.8,3.5,12.3,-24,STEEL),
 (185,217.4,3,8.1,10.5,-23,STEEL),(190.6,215.1,2.7,8.2,11,-23,STEEL),(210.9,206.2,10.8,3.5,10.5,-22,STEEL),
 (213.6,212.2,10.7,3.4,10.5,-24,STEEL),(215.3,183.4,9.9,6.4,12.7,-23,WHITE),(245.1,233.7,2.7,12.2,10.6,-23,STEEL),
 (243.6,221.9,2.5,9.4,11,-23,STEEL),(254.8,217.1,2.5,9.6,11.9,-23,STEEL),(266.1,212.4,2.5,9.5,10.5,-23,STEEL),
 (277.3,207.6,2.5,9.6,10.1,-23,STEEL),(288.5,202.8,2.7,9.6,11.1,-22,STEEL),(299.6,198,2.6,9.2,11.1,-22,STEEL),
 (312.5,190.4,2.4,8.6,11.1,-23,STEEL),(253.4,256.2,1.7,8.8,11.3,-23,STEEL),(263,254.6,2.6,8.2,9.6,-23,STEEL),
 (315.8,253.4,3.5,10.8,10,-26,STEEL),(326.7,277.4,3.6,10.7,8.9,-26,STEEL),(328.3,290.2,3.6,10.7,9,-26,STEEL),
 (227,192.5,4.5,16,4.5,-23,GREY),
]


def ccw(ring):
    return ring if sh.LinearRing(ring).is_ccw else ring[::-1]


SHAPES=[(sh.Polygon(ccw(v[0])),v[1]) for v in VOLUMES]
for s,_ in SHAPES:sh.prepare(s)


def exposed(i):
    """Split each wall of a volume where the adjoining roof changes height."""
    shape,top=SHAPES[i]
    for a,b in edges(list(shape.exterior.coords)[:-1]):
        length=hypot(b[0]-a[0],b[1]-a[1])
        u,v=(b[0]-a[0])/length,(b[1]-a[1])/length
        n=max(1,round(length))
        low=[]
        for k in range(n):
            t=(k+.5)*length/n
            p=sh.Point(a[0]+u*t+.8*v,a[1]+v*t-.8*u)
            low.append(max([z for j,(s,z) in enumerate(SHAPES) if j!=i and s.contains(p)],default=BASE))
        start=0
        for k in range(1,n+1):
            if k==n or low[k]!=low[start]:
                if low[start]<top-.05:
                    s,e=start*length/n,k*length/n
                    yield (a[0]+u*s,a[1]+v*s),(a[0]+u*e,a[1]+v*e),low[start]
                start=k


def occupied(i,j,key,share=9):
    """The same scattered rooms are lit at both levels."""
    return (i*37+j*61+int(key)*13+i*j*7)%share==0


def rib(w,s,z,width,out,h,tint):
    """A projecting strip without its hidden back and ends."""
    a,b=s-width/2,s+width/2
    m=w.model
    for (u,p),(v,q) in (((a,0),(a,out)),((a,out),(b,out)),((b,out),(b,0))):
        m.quad(w.pt(u,z,p),w.pt(v,z,q),w.pt(v,z+h,q),w.pt(u,z+h,p),tint)


def windows(m,w,low,top,pitch,floor,width,height,sill,share,frame=None):
    n=max(1,round(w.length/pitch))
    for j in range(int((top-sill-height)/floor)+1):
        z=sill+j*floor
        if z<low+.3:continue
        if not m.detail and frame is None:
            # Merge small dark panes in the overview and keep the lit rooms.
            w.panel(w.length/2,z+.15,w.length-2,height-.3,"6b5052",.04)
        for i in range(n):
            s=(i+.5)*w.length/n
            on=occupied(i,j,w.length+low,share)
            if on or m.detail or frame:
                w.panel(s,z,width,height,ROOM if on else PANE,.05 if m.detail or frame else .08)
            if m.detail and frame:
                w.panel(s,z+height*.55,width,.09,frame,.09)
                w.panel(s,z,.1,height,frame,.09)
    return n


def office(m,w,low,top):
    """Ten floors of factory windows between brick piers. Two pale cornices."""
    if w.length<5:return
    n=windows(m,w,max(low,-1),35.5,4.4,3.55,3.05,2.5,.9,11,"2c3c44")
    for z,h,d in ((31.55,.75,.55),(35.75,.9,.8)):
        w.box(w.length/2,z,w.length+.5,d,h,STONE,d/2)
    if not m.detail:return
    z=max(low,BASE)
    for i in range(n+1):
        rib(w,min(max(i*w.length/n,.5),w.length-.5),z,.95,.34,31.55-z,BRICK)
    for j in range(9):
        if .75+j*3.55>low:w.panel(w.length/2,.7+j*3.55,w.length-.6,.2,STONE,.06)


def frame(m,w,low,top):
    if w.length<4:return
    n=windows(m,w,low,34.8,5.4,3.9,4.3,2.5,1.2,15,"626b6c")
    if m.detail:
        for i in range(n+1):
            rib(w,min(max(i*w.length/n,.4),w.length-.4),low,.62,.36,top-low-.8,DARK if i%3==0 else TAN)
        w.box(w.length/2,top-.5,w.length,.5,.5,STONE,.2)


def works(m,w,low,top):
    if w.length<8:return
    windows(m,w,low,top-.8,5.3,4.1,2.6,2.1,1.5,17,None)
    if m.detail:
        w.panel(w.length/2,top-.35,w.length,.35,STONE,.06)


def low_wall(m,w,low,top):
    if w.length<8 or low>0:return
    if m.detail:
        w.panel(w.length/2,BASE,w.length,3.3,"a9a398",.04)
        w.panel(w.length/2,top-.45,w.length,.45,WHITE,.06)
        n=max(1,round(w.length/9))
        for i in range(n):
            w.panel((i+.5)*w.length/n,1,3.1,min(3,top-2.2),STEEL if i%3 else PANE,.07)


def panel(m,w,low,top):
    """Grey metal wall beside the entrance drive."""
    if w.length<8 or low>0:return
    n=round(w.length/3.3)
    for i in range(n):
        s=(i+.5)*w.length/n
        w.panel(s,1.3,2.35,2.7,PANE if i%4 else "777d7d",.05)
        if m.detail:w.panel(s+w.length/n/2,BASE,.07,top-BASE,"858b8c",.04)
    if m.detail:
        w.panel(w.length/2,4.5,w.length,.07,"858b8c",.045)
        w.box(w.length/2,top-.2,w.length,.35,.2,STEEL,.1)


def screen(m,w,low,top):
    """Projecting vertical fins over a row of dark ground floor windows."""
    if w.length<12 or w.sn>0:return
    # The lobby roof covers the south end of this wall.
    lobby=26.2
    n=39 if m.detail else 20
    for i in range(n):
        s=(i+.5)*w.length/n
        z=3.7 if s<lobby else 10.7
        if m.detail:rib(w,s,z,.34,.3,top-z,"c6cbca")
        else:w.panel(s,z,.7,top-z,"c6cbca",.08)
    w.panel(lobby/2,BASE,lobby,3.6-BASE,"dad9d2",.04)
    for i in range(9):
        w.panel(1.6+i*2.15,.5,1.75,2.7,PANE,.08)
        if m.detail:w.panel(1.6+i*2.15,1.75,1.75,.1,WHITE,.11)
    w.panel(23.4,BASE,5.4,3.6-BASE,BRICK,.09)


def hall(m,w,low,top):
    """The parking side has tall patterned glass between brick panels."""
    if w.length<200:
        low_wall(m,w,low,top)
        return
    n=40
    for i in range(n):
        s=(i+.5)*w.length/n
        on=i%7 in (1,4,5)
        w.panel(s,1.1,3.2,6.1,warm("7d8f82") if on else glass("7d8f82"),.07)
        if m.detail:
            for k in (-1.6,0,1.6):w.panel(s+k,1.1,.12,6.1,"4c5048",.11)
            for z in (2.6,4.1,5.6):w.panel(s,z,3.2,.08,"4c5048",.1)
            rib(w,min(s+w.length/n/2,w.length-.3),1.1,.5,.45,6.35,DARK)
    w.panel(w.length/2,BASE,w.length,1.1-BASE,"aaa69c",.05)
    w.box(w.length/2,7.45,w.length,1.3,.65,WHITE,.6)
    # Roof sign. The boards stay blank.
    for s,length,z,h,face in ((w.length-162.5,21.6,9.1,5.3,lit("4a93ad")),
                              (w.length-136,16.5,9.2,2.1,lit("b84a40")),
                              (w.length-111,27,9.2,2.1,lit("b84a40")),
                              (w.length-75,39,9.2,2.1,lit("b84a40"))):
        w.box(s,z,length,.4,h,STEEL,-.9)
        w.panel(s,z+.15,length-.3,h-.3,face,-.65)
        if m.detail:
            for k in range(int(length/5)+1):
                w.box(s-length/2+.6+k*(length-1.2)/int(length/5),8.1,.22,.22,1.1,BLACK,-.9)


FACADES=dict(office=office,frame=frame,works=works,low=low_wall,panel=panel,screen=screen,hall=hall)


def smooth(points,n):
    """An open Catmull-Rom curve through the surveyed front of the lobby."""
    p=[points[0],*points,points[-1]]
    path=[]
    for a,b,c,d in zip(p,p[1:],p[2:],p[3:]):
        for i in range(n):
            t=i/n
            path.append(tuple(.5*(2*q+(r-o)*t+(2*o-5*q+4*r-s)*t*t+(3*q-o-3*r+s)*t**3)
                              for o,q,r,s in zip(a,b,c,d)))
    return path+[points[-1]]


def lobby(m):
    front=smooth([(17.9,2.7),(8,3.55),(-1.6,4.72),(-10.3,8.48),(-14.65,8.44),(-20.57,2.32)],3 if m.detail else 2)
    front.append((-21.1,.5))
    back=[(-21.1,.5),(14.2,-10.1)]
    ring=ccw(front+back[1:])
    m.cap(ring,10.1,"c9cdca")
    m.cap(ring[::-1],3.7,STEEL)
    inner=ccw(list(sh.Polygon(ring).buffer(-1.3,join_style=2).simplify(.12).exterior.coords)[:-1])
    m.sides(inner,BASE,inner,3.75,glass("55757a"))
    length=0
    for a,b in edges(ring):
        w=m.wall(a,b)
        middle=((a[0]+b[0])/2,(a[1]+b[1])/2)
        # The rear wall joins the brick block and the east end meets the fins.
        if middle[1]<-3.5 and w.length>8:continue
        w.panel(w.length/2,3.7,w.length,6.8,curtain("86b0ad"),0)
        if m.detail:
            w.box(w.length/2,3.55,w.length+.06,.24,.3,SILVER,.06)
            w.box(w.length/2,10.3,w.length+.06,.34,.3,SILVER,.06)
        else:
            w.panel(w.length/2,3.5,w.length,.4,SILVER,.06)
            w.panel(w.length/2,10.2,w.length,.4,SILVER,.06)
        m.quad((*b,10.1),(*a,10.1),(*a,10.6),(*b,10.6),SILVER)
        if m.detail:
            w.panel(w.length/2,6.85,w.length,.1,SILVER,.07)
            n=max(1,round(w.length/1.45))
            for i in range(n):rib(w,(i+.5)*w.length/n,3.85,.09,.2,6.45,SILVER)
        length+=w.length
    # White columns under the overhang.
    line=sh.LineString(front).parallel_offset(.65,"left")
    count=11
    for i in range(count):
        p=line.interpolate((i+.5)/count,normalized=True)
        m.column(p.x,p.y,BASE,.2,3.7-BASE,WHITE,8 if m.detail else 4,cap=False)
    # Entrance and its slatted canopy at the rounded west end.
    a,b=(-16.1,7.4),(-20.2,3)
    door=m.wall(a,b)
    door.box(door.length/2,-.6,4.7,.5,3.4,glass("36525a"),-.35,SILVER)
    door.panel(door.length/2,2.3,4.4,.35,lit("ffdda8"),-.06)
    if m.detail:
        for k in range(5):door.panel(door.length/2-2.2+k*1.1,-.6,.09,2.9,SILVER,-.05)
        for k in range(7):door.box(door.length/2-2.7+k*.9,3.3,.14,2,.18,SILVER,1)
    door.box(door.length/2,3.42,5.8,.16,.16,SILVER,2)
    m.light(-20,7.5,2.8,8,"ffd29a")
    m.light(-4,8.5,2.8,8,"ffd9a6")


def top_at(x,y):
    """Roof under a point, allowing for the drop behind a parapet."""
    p=sh.Point(x,y)
    return max((v[1]-v[2] for v,(s,_) in zip(VOLUMES,SHAPES) if s.contains(p)),default=BASE)


PIT=[(-7.4,-32.4),(-5.4,-38.8),(8.3,-43.1),(11.6,-33.4),(-3,-29)]


def build(m):
    for i,(ring,top,drop,wall,roof,style) in enumerate(VOLUMES):
        ring=ccw(ring)
        holes=[ccw(PIT)] if style=="office" else []
        for a,b,low in exposed(i):
            w=m.wall(a,b)
            w.panel(w.length/2,low,w.length,top-low,wall,0)
            if style:FACADES[style](m,w,low,top)
        # Tall blocks keep their recessed roofs in the overview.
        if drop and (m.detail or top>30):
            inner=ccw(list(sh.Polygon(ring).buffer(-.45,join_style=2).exterior.coords)[:-1])
            m.cap(ring,top,STONE if style in ("office","frame") else wall,[inner[::-1]])
            m.sides(inner[::-1],top-drop,inner[::-1],top,wall)
            m.cap(inner,top-drop,roof,holes)
        else:
            m.cap(ring,top,roof,holes)
        for h in holes:
            m.sides(h[::-1],5.7,h[::-1],top-drop,BRICK)
            m.cap(h,5.7,GREY)

    for x,y,w,d,top,angle,tint in PLANT:
        z=top_at(x,y)-.1
        a=radians(angle)
        m.box(x,y,z,w,d,top-z,tint,a,bottom=False)
        if m.detail and tint is STEEL and min(w,d)>2.4:
            # A dark intake on the long rooftop units.
            m.box(x,y,top,w*.72,d*.82,.12,BLACK,a,bottom=False)

    # Two green pyramids beside the headquarters light court.
    for x,y in ((-13.6,-26.5),(-15.9,-34.2)):
        base=rectangle(x,y,4.3,4.4,radians(-17))
        m.prism(base,36.1,40.1,WHITE,cap=False)
        for a,b in edges(rectangle(x,y,4.8,4.9,radians(-17))):
            m.tri((*a,40.05),(*b,40.05),(x,y,42.2),metal("789b8c"))

    # Boiler stack
    m.column(47.7,38.4,15.2,1.35,33.2,"8e8b85",16 if m.detail else 8,1.2,cap="3b3d3d")
    if m.detail:
        for z in (24,32,40,47.6):m.column(47.7,38.4,z,1.42,.3,STEEL,16)

    # Sloping skylight on the boiler house
    a,b,c,d=(42.6,4.8),(45.2,4),(50.2,19.9),(47.7,20.7)
    m.quad((*a,16.65),(*b,19.4),(*c,19.4),(*d,16.65),mirror("7896a0"))
    m.quad((*c,16.65),(*c,19.4),(*b,19.4),(*b,16.65),WHITE)
    m.tri((*a,16.65),(*b,16.65),(*b,19.4),WHITE)
    m.tri((*d,16.65),(*c,19.4),(*c,16.65),WHITE)
    if m.detail:
        for i in range(1,9):
            t=i/9
            m.beam((a[0]+(d[0]-a[0])*t,a[1]+(d[1]-a[1])*t,16.75),
                   (b[0]+(c[0]-b[0])*t,b[1]+(c[1]-b[1])*t,19.5),.07,WHITE,4)

    # Four white tanks behind the fins
    u,v=cos(radians(-18)),sin(radians(-18))
    for k in range(4):
        x,y=24.85+.82*k,-9.3+2.56*k
        p,q=(x-2.7*u,y-2.7*v,10.15),(x+2.7*u,y+2.7*v,10.15)
        m.beam(p,q,.98,WHITE,10 if m.detail else 6)
        if m.detail:
            for s in (-1.6,1.6):m.box(x+s*u,y+s*v,8.4,.3,1.7,1,BLACK,radians(-18),bottom=False)

    # Shallow vents on the southeast roof
    if m.detail:
        for i in range(6):
            for j in range(2):
                m.box(150.5+i*3.7+j*-1.4,-61.8-i*1.2-j*4.6,17.6,2.2,3.2,.7,STEEL,radians(-18),bottom=False)

    lobby(m)
