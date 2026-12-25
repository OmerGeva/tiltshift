"""Rate Field. A covered horseshoe grandstand around a south-east facing diamond.

Coordinates are metres east and north of the site origin. Stations run
counterclockwise from the left-field end of the roof, around home plate, to
the right-field end. Their positions come from the 2017 USGS elevation survey.
"""
from math import atan2, cos, hypot, pi, sin, tau

import mapbox_earcut as earcut
import numpy as np

from art import along, circle, clay, display, glass, glow, leaf, lit
from art import pavers, rectangle, seats, turf, warm, washed

PLACE=dict(name="Rate Field",group="sport",at=[-87.634,41.83],angle=0,
           order=1,view=[8,0,10,17.12,50,146],detail=110,replace=[])

# Inner and outer edge of the main roof, measured at 29 stations.
INNER=[(108.5,38.5),(104.5,49.5),(98,57),(88.5,63),(77,66.5),(64.3,68.6),
       (49,70),(34.5,70.4),(15.5,70.4),(-1,70),(-14.3,68.2),(-27,65),
       (-38.5,61),(-48,55.5),(-56,47),(-62,37.5),(-65.3,26),(-65.2,13),
       (-63.8,0),(-61.5,-14),(-58,-29),(-54,-43),(-49.5,-56),(-44.5,-69),
       (-39,-80.5),(-33,-91),(-25,-100),(-13.5,-106.5),(0,-108.8)]
OUTER=[(126,38.5),(123.5,53),(114,66.5),(100.5,76),(86,81),(71.2,84.6),
       (53,86.8),(36.3,88),(14,88),(-5,87),(-22,85),(-36,81.5),
       (-49,76),(-60.5,69.5),(-71,57),(-78,43.5),(-82.2,29.5),(-82.9,14),
       (-81.3,-1),(-79,-16),(-75.5,-32),(-70.8,-47.5),(-66,-62),(-60.3,-76.5),
       (-54,-89.5),(-46.5,-102),(-35.5,-114),(-20.5,-122.8),(0,-126)]
# Field wall below each of those stations.
FRONT=[(83,36.5),(79.5,38.5),(73,39),(66,39.2),(57,39.5),(47,40),(36,40.2),
       (25,40.2),(12,40.2),(1,40),(-9,39.7),(-18,39),(-26,37.5),(-32,34.5),
       (-35.5,30),(-37,24),(-37,17),(-36.6,9),(-35,0),(-32,-10),(-28.5,-21),
       (-24.8,-32),(-21,-43),(-17,-54),(-14,-64),(-12,-73),(-10.5,-79),
       (-8,-82.5),(-4.2,-82.3)]
# Outfield fence, first row, and the rear of each block of seats.
RIGHT=[((-3.5,-81),(-3.5,-81.4),(0,-106)),((10,-79.6),(10,-80),(10,-105)),
       ((18.5,-79),(18.5,-79.4),(19,-104.6)),((18.5,-79),(18.6,-86),(19,-104.6)),
       ((36,-77.8),(37,-85),(39,-103)),((36,-77.8),(36.1,-78.2),(39,-103)),
       ((47,-74.4),(47.1,-74.8),(53,-99)),((58,-69.4),(58.2,-69.8),(68,-93)),
       ((66,-65.4),(66.2,-65.8),(77,-86.5))]
LEFT=[((85,-49),(85.4,-49.1),(103,-58)),((88,-36),(88.4,-36.1),(108,-43)),
      ((90.4,-22),(90.8,-22),(111,-26)),((91,-9),(91.4,-9),(111.5,-11)),
      ((89,3),(89.4,3),(110,3)),((86.3,13.5),(86.7,13.5),(107,12)),
      ((86.3,13.5),(93,14),(107,12)),((83,33),(91,34),(108,36))]
# Centre line of the outfield steel, from the right-field roof to left field.
FRAME=[(2,-120.5),(9,-120.5),(20,-120),(30,-118.5),(40,-116.5),(50,-114),
       (60,-111),(70,-107.5),(80,-103.5),(89,-98),(97,-91),(104,-83),
       (110,-74.5),(116,-65),(121,-56),(125,-46),(128,-36),(129.5,-25),
       (130,-14),(129.3,-3),(128,8)]
HOME=(-17.63,20.19)
TURN=atan2(33.9-HOME[1],82-HOME[0])-pi/2

STONE="d3b999"
PALE="e6d3b8"
SHADE="aa9279"
STEEL="343b40"
BLACK="262d31"
ROOF="6d6b73"
GREEN="315a49"
WALL="244d3e"
DECK="c9c1b1"
PANE=glass("4b8790")
DARK="303a3d"
GRASS=turf("5fa348")
STRIPE=turf("76b65a")
DIRT=clay("b9795a")
SCREEN=display("1f4657")
FLOOD=lit("fff6dc")
Z=.6


def out(i,d):
    """A point d metres outside the inner roof edge at station i."""
    (x,y),(u,v)=INNER[i],OUTER[i]
    n=hypot(u-x,v-y)
    return x+(u-x)*d/n,y+(v-y)*d/n


def offset(path,d):
    """Move an open path to its right."""
    result=[]
    for i in range(len(path)):
        (x,y),(u,v)=path[max(0,i-1)],path[min(len(path)-1,i+1)]
        n=hypot(u-x,v-y)
        result.append((path[i][0]+d*(v-y)/n,path[i][1]-d*(u-x)/n))
    return result


def sweep(m,a,b,za,zb,paint):
    """A face between two paths. It faces the field or sky if b is behind a."""
    for p,q,r,s in zip(a,a[1:],b,b[1:]):
        m.quad((*q,za),(*p,za),(*r,zb),(*s,zb),paint)


def clip(poly,a,b,c):
    """Keep the side where ax+by >= c."""
    result=[]
    for p,q in zip(poly,poly[1:]+poly[:1]):
        u,v=a*p[0]+b*p[1]-c,a*q[0]+b*q[1]-c
        if u>=0:result.append(p)
        if u*v<0:result.append(along(p,q,u/(u-v)))
    return result


def tier(m,a,b,za,zb,rows,aisles=2):
    """Raked seats with radial concrete aisles."""
    n=rows if m.detail else 1
    for i,(p,q,r,s) in enumerate(zip(a,a[1:],b,b[1:])):
        for j in range(n):
            u,v=j/n,(j+1)/n
            z0,z1=za+(zb-za)*u,za+(zb-za)*v
            p0,p1,q0,q1=along(p,r,u),along(p,r,v),along(q,s,u),along(q,s,v)
            if m.detail:
                m.quad((*q0,z0),(*p0,z0),(*p0,z1),(*q0,z1),seats(GREEN))
                m.quad((*q0,z1),(*p0,z1),(*p1,z1),(*q1,z1),seats(GREEN))
            else:
                m.quad((*q0,z0),(*p0,z0),(*p1,z1),(*q1,z1),seats(GREEN))
        if hypot(p[0]-q[0],p[1]-q[1])+hypot(r[0]-s[0],r[1]-s[1])<3:continue
        lift=.09+(zb-za)/n if m.detail else .09
        width=max(5,hypot(r[0]-s[0],r[1]-s[1]))
        count=aisles if m.detail else 1
        for j in range(count):
            f=(j+.5)/count
            g=f+1.15/width
            m.quad((*along(p,q,g),za+lift),(*along(p,q,f),za+lift),
                   (*along(r,s,f),zb+lift),(*along(r,s,g),zb+lift),DECK)


def end_wall(m,i,flip):
    """Fill the cut end of the grandstand."""
    shape=[(-8.5,-.8),(21.2,-.8),(21.2,26.3),(19,26.3),(16.5,33.6),(12.2,34.8),
           (1,26),(1,25),(-.5,25),(-6.4,22.4),(-6.4,20.2),(-5,20.2),(-5,16.8),
           (-6.3,16.8),(-9.8,15),(-9.8,13.8),(-8.7,13.8),(-8.7,11),(-1,11),
           (-1,7.4),(-8.5,7.4)]
    index=earcut.triangulate_float64(np.array(shape,dtype=np.float64),
                                    np.array([len(shape)],dtype=np.uint32)).reshape(-1,3)
    points=[(*out(i,d),z) for d,z in shape]
    for a,b,c in index:
        m.tri(points[a],points[c if flip else b],points[b if flip else c],PALE)


def field(m):
    ring=FRONT[1:]
    for p in RIGHT+LEFT:
        if hypot(p[0][0]-ring[-1][0],p[0][1]-ring[-1][1])>.6:ring.append(p[0])
    m.cap(ring,Z,DIRT)
    n=len(ring)
    lawn=[]
    for i in range(n):
        (x,y),(u,v)=ring[i-1],ring[(i+1)%n]
        d=hypot(u-x,v-y)
        lawn.append((ring[i][0]-4.7*(v-y)/d,ring[i][1]+4.7*(u-x)/d))
    m.cap(lawn,Z+.07,GRASS)
    c,s=cos(TURN),sin(TURN)
    def at(u,v):return HOME[0]+u*c-v*s,HOME[1]+u*s+v*c
    # Mown bands run from the plate toward centre field.
    e=TURN+pi/4
    a,b=-sin(e),cos(e)
    middle=a*HOME[0]+b*HOME[1]
    width=6.1
    for i in range(-12,12,2):
        band=clip(clip(lawn,a,b,middle+(i-.5)*width),-a,-b,-middle-(i+.5)*width)
        if len(band)>2:m.cap(band,Z+.12,STRIPE)
    base=27.432
    # The skin is an arc about the pitcher's plate, 95 feet in radius.
    r0=18.44/2**.5
    arc=[]
    for i in range(33):
        t=(-19.8+129.6*i/32)*pi/180
        arc.append(at(r0+28.956*cos(t),r0+28.956*sin(t)))
    m.cap(arc+[at(-1.1,base),at(-1.1,-1.1),at(base,-1.1)],Z+.18,DIRT)
    m.cap([at(*p) for p in ((1.2,1.2),(base-1,1.2),(base-1,base-1),(1.2,base-1))],Z+.24,GRASS)
    m.cap(circle(*HOME,3.96,28),Z+.3,DIRT)
    m.column(*at(r0,r0),Z+.24,2.74,.27,DIRT,24,1.1)
    for u,v in ((102.1,0),(0,100.6)):
        w=m.wall(at(0,0),at(u,v))
        w.box(w.length/2,Z+.29,w.length,.32,.05,washed("fffaf0"))
    for u,v in ((base,0),(base,base),(0,base)):
        m.cap(circle(*at(u,v),2.7,16),Z+.27,DIRT)
        m.box(*at(u,v),Z+.29,.6,.6,.13,"fffaf0",TURN)
    if m.detail:
        m.box(*at(.2,.2),Z+.33,.48,.48,.04,"fffaf0",e)
        m.box(*at(r0,r0),Z+.52,.16,.62,.05,"fffaf0",e)
        for u,v in ((2.8,-8.5),(-8.5,2.8)):m.cap(circle(*at(u+5,v-3 if v<0 else v+3),2.1,16),Z+.19,DIRT)
        for i in (-1,1):
            p=at(.55-i*1.02,.55+i*1.02)
            m.edge(rectangle(*p,1.83,1.22,e),Z+.33,.05,"fffaf0",4)
    # Dugouts on the first and third base sides, with plain roofs.
    for i,j in ((4,7),(18,21)):
        front,rear=FRONT[i:j],[along(FRONT[k],out(k,-8.5),.13) for k in range(i,j)]
        sweep(m,front,front,Z,2.25,BLACK)
        sweep(m,front,rear,2.45,2.65,"3c4549")
        sweep(m,front,front,2.25,2.45,DECK)


def grandstand(m):
    rows=list(range(len(INNER)))
    def path(d):return [out(i,d) for i in rows]
    paths={}
    def face(a,za,b,zb,paint,fine=False):
        if fine and not m.detail:return
        for d in (a,b):
            if d not in paths:paths[d]=path(d)
        sweep(m,paths[a],paths[b],za,zb,paint)
    sweep(m,FRONT,FRONT,-.8,1.5,WALL)
    tier(m,FRONT,path(-8.5),1.5,6.2,8)
    face(-8.5,6.2,-8.5,7.4,SHADE,True)
    face(-8.5,7.4,-1,7.4,DECK,True)
    face(-1,7.4,-1,11,DARK)
    face(-1,11,-8.7,11,STEEL,True)
    face(-8.7,11,-8.7,13.8,glass("3d5259"))
    face(-8.7,13.8,-9.8,13.8,STEEL,True)
    face(-9.8,13.8,-9.8,15,display("315469"))
    tier(m,path(-9.8),path(-6.3),15,16.8,3)
    face(-6.3,16.8,-5,16.8,DECK)
    face(-5,16.8,-5,20.2,glass("3d5259"))
    face(-5,20.2,-6.4,20.2,STEEL,True)
    face(-6.4,20.2,-6.4,22.4,"9d9d95")
    tier(m,path(-6.4),path(-.5),22.4,25,4)
    face(-.5,25,1,25,DECK,True)
    face(1,25,1,26,"9d9d95")
    tier(m,path(1),path(12.2),26,34.8,8)
    face(12.2,34.8,12.2,37.6,BLACK)
    # One thin roof plane. Its survey height rises slightly toward the field.
    face(0,38.8,0,39.75,STEEL)
    face(0,39.75,17.5,39.05,ROOF)
    face(17.5,39.05,17.5,38.15,STEEL)
    face(17.5,38.15,0,38.8,BLACK,True)
    # Pale translucent concourse wall below the dark steel eave.
    face(15.5,38.2,16.5,33.6,BLACK)
    face(16.5,33.6,19,26.3,glass("a4bcbd"))
    face(19,26.3,21.2,26.3,DECK)
    end_wall(m,0,False)
    end_wall(m,len(INNER)-1,True)
    for i in rows:
        # Roof frame and the raking steel visible beneath the eave.
        if not m.detail:continue
        m.beam((*out(i,8),30),(*out(i,8),38.5),.24,STEEL,3)
        m.beam((*out(i,19),27),(*out(i,17.4),38.2),.22,STEEL,3)
        m.beam((*out(i,.3),36.7),(*out(i,.3),38.9),.13,STEEL,3)
        m.beam((*out(i,.3),36.7),(*out(i,8),38.2),.14,STEEL,3)
        m.beam((*out(i,8),33.6),(*out(i,.3),36.7),.14,STEEL,3)
        m.beam((*out(i,0),39.86),(*out(i,17.4),39.16),.08,"97959b",3)
    for i in rows[:-1]:
        a,b=out(i,.3),out(i+1,.3)
        m.beam((*a,36.7),(*b,36.7),.16,STEEL,4 if m.detail else 3)
        p,q=out(i+1,21.2),out(i,21.2)
        w=m.wall(q,p)
        facade(m,i,w)
        if not m.detail:continue
        half=along(a,b,.5)
        m.beam((*a,36.7),(*half,38.9),.1,STEEL,3)
        m.beam((*half,38.9),(*b,36.7),.1,STEEL,3)
        # Glazing bars and rail on the raking concourse wall.
        for k in range(1,5):
            f=k/5
            g=f+.17/w.length
            low,high=(out(i,19.08),out(i+1,19.08)),(out(i,16.58),out(i+1,16.58))
            m.quad((*along(*low,f),26.4),(*along(*low,g),26.4),
                   (*along(*high,g),33.6),(*along(*high,f),33.6),"59676a")
        m.beam((*out(i,17.85),29.95),(*out(i+1,17.85),29.95),.09,"59676a",4)
        m.beam((*out(i,19),32.8),(*along(out(i,17.6),out(i+1,17.6),.5),38.2),.1,STEEL,3)
        m.beam((*out(i+1,19),32.8),(*along(out(i,17.6),out(i+1,17.6),.5),38.2),.1,STEEL,3)
    # Occupied suites. The same rooms stay lit in the distant version.
    for i in rows[:-1]:
        for level,(d,z,h) in enumerate(((-8.82,11.45,1.8),(-5.12,17.3,2.2))):
            for k in range(3):
                if (i*7+k*5+level*3)%11>3:continue
                a,b=out(i,d),out(i+1,d)
                w=m.wall(b,a)
                w.panel(w.length*(k+.5)/3,z,min(2.7,w.length*.22),h,warm("a97e4e"),.04)
    for i in range(2,28,4):
        m.light(*out(i,-3),10.4,8,"ffc58a")


def segmental(m,w,s,z,width,height,rise,paint,d):
    """A broad flattened arch, drawn as one fan."""
    n=8 if m.detail else 4
    edge=[]
    for i in range(n+1):
        u=width*(.5-i/n)
        edge.append(w.pt(s+u,z+height-rise+rise*(1-(2*u/width)**2)**.5,d))
    p,q=w.pt(s-width/2,z,d),w.pt(s+width/2,z,d)
    middle=w.pt(s,z,d)
    for a,b in zip([q]+edge,edge+[p]):m.tri(middle,a,b,paint)


def facade(m,i,w):
    """Tall precast arches at the main concourse. They break the outer ring."""
    m.quad(w.pt(0,-.8),w.pt(w.length,-.8),w.pt(w.length,26.3),w.pt(0,26.3),STONE)
    bays=2 if w.length>16 else 1
    pitch=w.length/bays
    for j in range(bays):
        s=pitch*(j+.5)
        width=pitch*.72
        open_bay=(i*5+j)%6==1 or i in (2,3,17,18)
        segmental(m,w,s,8.7,width+1.1,10.35,2.7,PALE,.06)
        segmental(m,w,s,9.2,width,9.35,2.45,DARK if open_bay else PANE,.13)
        if (i*3+j)%4!=2:w.panel(s,.1,width*.62,3.5,"44484a",.07)
        for k in range(4):
            if not open_bay and (i*7+j*3+k*5)%13<3:
                w.panel(s+width*(k-1.5)/4.4,9.7+2.25*((i+k)%3),width/5,1.75,warm("b18a59"),.17)
        if not m.detail:continue
        bar="59676a" if not open_bay else SHADE
        for k in range(-2,3):
            h=8.7-(abs(k)==2)*1.05
            w.panel(s+width*k/5.2,9.2,.2,h,bar,.2)
        for z in (11.5,13.8,16.1):w.panel(s,z,width*.97,.2,bar,.21)
        w.box(s,3.75,width*.68,1.5,.22,SHADE,.7)
        if (i+j)%2==0:m.light(*w.xy(s,1),3.4,5,"ffc27a")
    for s in ((0,) if bays==1 else (0,pitch)):
        if m.detail:w.box(s+.8,-.8,1.6,.55,20.9,"dcc4a5",.22)
        else:w.panel(s+.8,-.8,1.6,20.9,"dcc4a5",.2)
    for z,h,d in ((7.65,.5,.7),(20.1,.6,.8),(25.75,.55,.6)):
        if m.detail:w.box(w.length/2,z,w.length,d,h,PALE,d*.4)
        else:w.panel(w.length/2,z,w.length,h,PALE,.25)


def outfield(m):
    for block in (RIGHT,LEFT):
        fence,first,rear=(list(p) for p in zip(*block))
        sweep(m,first,first,-.8,2.6,SHADE)
        tier(m,first,rear,2.6,7,8,2)
        sweep(m,rear,rear,7,7.5,DECK)
        for i in (0,len(block)-1):
            a,b=first[i],rear[i]
            if i:a,b=b,a
            if i:m.quad((*b,0),(*a,0),(*a,7.5),(*b,2.6),DECK)
            else:m.quad((*b,0),(*a,0),(*a,2.6),(*b,7.5),DECK)
            if i:m.quad((*a,0),(*b,0),(*b,2.6),(*a,7.5),DECK)
            else:m.quad((*a,0),(*b,0),(*b,7.5),(*a,2.6),DECK)
    fence=[]
    for p in RIGHT+LEFT:
        if not fence or hypot(p[0][0]-fence[-1][0],p[0][1]-fence[-1][1])>.6:fence.append(p[0])
    fence.append((83,36.5))
    back=offset(fence,.35)
    sweep(m,fence,fence,-.8,3.05,WALL)
    sweep(m,fence,back,3.05,3.05,"d9c24a")
    sweep(m,back,back,3.05,-.8,WALL)
    # Close the left-field corner between the two raked seating blocks.
    m.quad((91,34,2.6),(108,36,7.5),(100,38.5,6.2),(83,36.5,1.5),DECK)
    # Two open bullpens behind the fence.
    for ring in ([(18.8,-85.8),(36.8,-84.8),(36,-78.4),(18.6,-79.5)],
                 [(86.8,13.9),(93,14.2),(91,33.8),(83.4,33)]):
        m.cap(ring,Z+.05,GRASS)
        a,b=along(ring[0],ring[3],.5),along(ring[1],ring[2],.5)
        if hypot(ring[0][0]-ring[1][0],ring[0][1]-ring[1][1])<9:
            a,b=along(ring[0],ring[1],.5),along(ring[3],ring[2],.5)
        for f in (.13,.87):m.cap(circle(*along(a,b,f),1.35,12),Z+.13,DIRT)
    rear=[p[2] for p in RIGHT+LEFT]
    front=[p for i,p in enumerate(rear) if not i or p!=rear[i-1]]
    ring=front[::-1]+FRAME+[(125,36)]
    m.cap(ring,7.45,DECK)
    for p in ((82,33.7),(-4,-80.9)):
        m.column(*p,Z,.2,27,glow("f3cf3c"),7)
        if m.detail:
            u,v=HOME[0]-p[0],HOME[1]-p[1]
            n=hypot(u,v)
            for k in range(9):
                m.beam((*p,7.5+k*2.35),(p[0]+1.1*u/n,p[1]+1.1*v/n,7.5+k*2.35),.05,"f3cf3c",4)
            m.beam((p[0]+1.1*u/n,p[1]+1.1*v/n,7),(p[0]+1.1*u/n,p[1]+1.1*v/n,27.5),.06,"f3cf3c",4)
    # Concession building and concourse outside the steel frame.
    outside=offset(FRAME,8.2)
    sweep(m,FRAME,FRAME,7.45,11.75,"555c5b")
    sweep(m,FRAME,outside,11.75,11.75,"b9b4a8")
    sweep(m,outside,outside,11.75,-.8,STONE)
    for i,(a,b) in enumerate(zip(outside,outside[1:])):
        w=m.wall(a,b)
        for z,h in ((7.4,.35),(11.3,.5)):
            if m.detail:w.box(w.length/2,z,w.length,.45,h,PALE,.16)
            else:w.panel(w.length/2,z,w.length,h,PALE,.12)
        if w.length>7:
            segmental(m,w,w.length/2,1,w.length*.67,5.7,1.5,DARK,.08)
            if m.detail:
                for s in (.32,.5,.68):w.panel(w.length*s,1,.18,5.4,SHADE,.15)
        c,d=FRAME[i],FRAME[i+1]
        v=m.wall(d,c)
        if i%3!=1:v.panel(v.length/2,8.3,v.length*.52,1.7,warm("bd8850"),.06)
    # Measured low service and entry annexes on the east and south.
    for x,y,w,d,h,a in ((143,-15.5,11,13,7.6,.03),(141.5,-49,7,14,5.6,.42),(24,-134.5,22,8.5,2.9,.08)):
        m.box(x,y,-.8,w,d,h+.8,STONE,a,top="b9b4a8")


def steelwork(m):
    outer=offset(FRAME,3.2)
    for i,(a,b) in enumerate(zip(FRAME,outer)):
        m.beam((*a,7.4),(*a,26.7),.23,STEEL,4 if m.detail else 3)
        if not m.detail:continue
        m.beam((*b,11.7),(*b,22.1),.18,STEEL,3)
        m.beam((*b,22.1),(*a,26.7),.14,STEEL,3)
        m.beam((*b,15),(*a,22.1),.12,STEEL,3)
    for i,(a,b,c,d) in enumerate(zip(FRAME,FRAME[1:],outer,outer[1:])):
        for z in (22.4,26.7):m.beam((*a,z),(*b,z),.2,STEEL,4 if m.detail else 3)
        if m.detail:
            m.beam((*c,22.1),(*d,22.1),.16,STEEL,3)
            half=along(a,b,.5)
            for p,q in ((a,half),(half,b)):
                m.beam((*p,22.4),(*q,26.7),.1,STEEL,3)
                m.beam((*p,26.7),(*q,22.4),.1,STEEL,3)
            m.beam((*a,14),(*b,14),.12,STEEL,3)
            m.beam((*a,14),(*b,22.4),.1,STEEL,3)
    # Plain display faces. No sign lettering or advertisements.
    for a,b,z,top,screen in (((8,-118.9),(31,-117),13.6,27.5,True),
                             ((41,-115),(61,-109.3),13.6,22.3,False),
                             ((69,-106.2),(85,-99.5),13.6,22.3,False),
                             ((121.8,-50),(126.4,-36.5),13.6,22.3,False),
                             ((128.1,-22),(128.2,0),13.6,23.8,True)):
        w=m.wall(b,a)
        w.box(w.length/2,z,w.length,.7,top-z,BLACK,0)
        w.panel(w.length/2,z+.4,w.length-.8,top-z-.8,SCREEN if screen else "4d6467",.4)
        if m.detail:
            for k in (1,2) if screen else ():
                w.panel(w.length*k/3,z+.6,.12,top-z-1.2,"6d9eab",.43)


def rack(m,x,y,facing,z,h,width,legs):
    """A floodlight bank. Its panel count changes with detail, not its area."""
    c,s=cos(facing),sin(facing)
    a,b=(x+s*width/2,y-c*width/2),(x-s*width/2,y+c*width/2)
    # Wall has its outside to the right of travel.
    w=m.wall(b,a) if (b[0]-a[0])*s-(b[1]-a[1])*c>0 else m.wall(a,b)
    w.box(width/2,z,width,.35,.25,STEEL)
    w.box(width/2,z+h-.25,width,.35,.25,STEEL)
    n=4 if m.detail else 1
    for k in range(n+1):
        w.box(.12+(width-.24)*k/n,z,.2,.35,h,STEEL)
    columns,levels=(round(width/1.35),5) if m.detail else (4,2)
    u,v=(width-.5)/columns,(h-.6)/levels
    for i in range(columns):
        for j in range(levels):
            p=.25+u*(i+.5)
            if m.detail:w.panel(p,z+.3+v*j+v*.09,u*.82,v*.78,STEEL,.3)
            w.panel(p,z+.3+v*j+v*.18,u*.65,v*.6,FLOOD,.37)
    for i in legs:
        p=w.xy(width*(.5+i),0)
        q=w.xy(width*(.5+i),-3.6)
        m.beam((*p,39.2),(*p,z+h),.17,STEEL,3)
        m.beam((*q,39.2),(*p,z+h*.6),.15,STEEL,3)
        if m.detail:m.beam((*w.xy(width*(.5+i*.4),0),39.2),(*p,z+1),.12,STEEL,3)


def lights(m):
    target=(25,-15)
    # Four banks above the roof, aligned to their measured plan strips.
    for x,y,direction,top,width in ((53.5,76.4,-1.6,53.1,20.5),(-8.6,76.4,-1.48,52.9,16.5),
                                   (-70.8,-6,.17,52.3,16.5),(-53.4,-65.5,.36,52.3,17.5)):
        rack(m,x,y,direction,top-6.5,6.5,width,(-.32,.32))
    for x,y,top in ((37.4,-118,51.9),(67.3,-111,51.1),(130.8,-26,51.1),(129.4,5,51.7)):
        facing=atan2(target[1]-y,target[0]-x)
        c,s=cos(facing),sin(facing)
        def point(u,v,z):return (x+c*u-s*v,y+s*u+c*v,z)
        corners=[(-1.8,-1.9),(1.2,-1.9),(1.2,1.9),(-1.8,1.9)]
        for u,v in corners:m.beam(point(u,v,7.4),point(u*.8,v*.85,top-.4),.19,STEEL,4 if m.detail else 3)
        steps=7
        for k in range(steps if m.detail else 3):
            n=steps if m.detail else 3
            z0,z1=11+(top-19)*k/n,11+(top-19)*(k+1)/n
            for i in range(4):
                p,q=corners[i],corners[(i+1)%4]
                if not m.detail and i%2:continue
                m.beam(point(p[0]*.9,p[1]*.92,z0),point(q[0]*.9,q[1]*.92,z1),.1,STEEL,3)
                if m.detail:m.beam(point(p[0]*.9,p[1]*.92,z0),point(q[0]*.9,q[1]*.92,z0),.1,STEEL,3)
        # The lamp bank stands in front of its own four-leg mast.
        rack(m,x+c*1.5,y+s*1.5,facing,top-8.4,8.4,5.6,())
    for x,y in ((5,15),(35,8),(50,-25),(15,-35),(20,-65),(75,5)):
        m.light(x,y,5,27,"b9c1a0")


def scoreboard(m):
    # Centre board. The curved head carries seven simplified pinwheels.
    c,s=cos(.945),sin(.945)
    x,y=107,-78
    a,b=(x+20.4*c,y+20.4*s),(x-20.4*c,y-20.4*s)
    w=m.wall(a,b)
    n=12 if m.detail else 6
    def crown(u):
        t=min(1,abs(u)/16.2)
        return 32.8+3.2*(1-t*t)**.5 if t<1 else 32.8
    marks=[-20.4]+[-16.2+32.4*k/n for k in range(n+1)]+[20.4]
    for u,v in zip(marks,marks[1:]):
        zu,zv=crown(u),crown(v)
        p,q,r,t=(w.pt(20.4+e,z,d) for e,z,d in ((u,13.2,.7),(v,13.2,.7),(v,zv,.7),(u,zu,.7)))
        m.quad(p,q,r,t,BLACK)
        p1,q1,r1,t1=(w.pt(20.4+e,z,-.8) for e,z in ((u,13.2),(v,13.2),(v,zv),(u,zu)))
        m.quad(q1,p1,t1,r1,"4a5457")
        m.quad(t,r,r1,t1,BLACK)
        m.quad(p1,q1,q,p,BLACK)
    for e,z,flip in ((0,32.8,False),(40.8,32.8,True)):
        p,q=w.pt(e,13.2,.7),w.pt(e,13.2,-.8)
        if flip:p,q=q,p
        m.quad(q,p,(*p[:2],z),(*q[:2],z),BLACK)
    w.panel(20.4,14.1,39.4,17.9,SCREEN,.76)
    if m.detail:
        for u in (10.4,30.4):w.panel(u,14.5,.14,17.1,"6d9eab",.81)
        w.panel(20.4,17.6,19.8,.14,"6d9eab",.81)
        for k in range(6):
            p=w.pt(2.5+7.16*k,0,-3.6)
            m.beam((p[0],p[1],7.4),w.pt(2.5+7.16*k,31.5,-.9),.18,STEEL,3)
            for z in (17,22,27):m.beam((p[0],p[1],z-4),w.pt(2.5+7.16*k,z,-.9),.1,STEEL,3)
    for e in (6,20.4,34.8):w.box(e,7.4,.8,.8,5.9,STEEL)
    colors=("4c83dc","e25151","41ae72","edc34d","41ae72","e25151","4c83dc")
    for k,color in enumerate(colors):
        u=(k-3)*4.45
        z=42.35-.28*abs(k-3)
        base=crown(u)
        w.box(20.4+u,base-.15,.85,.6,z-base+.15,STEEL)
        blades=16 if m.detail else 8
        hub=w.pt(20.4+u,z-2.2,.72)
        rim=[w.pt(20.4+u+1.65*sin(tau*j/blades),z-2.2+1.65*cos(tau*j/blades),.62) for j in range(blades)]
        for j in range(blades):
            paint=glow(color if j%2 else "fff5de")
            m.tri(hub,rim[(j+1)%blades],rim[j],paint)
            m.tri(w.pt(20.4+u,z-2.2,.3),rim[j],rim[(j+1)%blades],STEEL)
    # Ivy tiers of the batter's eye below a two-level spectator terrace.
    turn=atan2(.785,.619)
    first,rear=((66.2,-65.8),(77,-86.5)),((85.4,-49.1),(103,-58))
    def bed(near,far,base,top,paint,cap):
        ring=[along(*first,near),along(*first,far),along(*rear,far),along(*rear,near)]
        m.prism(ring,base,top,paint,cap=cap)
    for near,far,top in ((.03,.24,4.4),(.24,.43,7),(.43,.62,9.6)):
        bed(near,far,-.5,top,leaf("477743"),leaf("62964e"))
    bed(.62,1,5,7.46,SHADE,DECK)
    centre=(94,-67)
    def deck(grow):
        ring=[(-14,-3.5),(-11,-6.5),(11,-6.5),(14,-3.5),(14,3.5),(11,6.5),(-11,6.5),(-14,3.5)]
        ct,st=cos(turn),sin(turn)
        return [(centre[0]+grow*(u*ct-v*st),centre[1]+grow*(u*st+v*ct)) for u,v in ring]
    m.prism(deck(.92),7.3,13,"3c4648",cap=False)
    m.prism(deck(1),9.8,10.9,"62706d",cap=DECK,bottom=True)
    m.prism(deck(1),12.5,13.5,"62706d",cap=DECK,bottom=True)
    if m.detail:
        ring=deck(.99)
        m.edge(ring,14.45,.05,STEEL,3)
        for p in ring:m.beam((*p,7.4),(*p,14.45),.09,STEEL,3)


def garage(m,ring,top,floors):
    """An open ramp building with tan parapets and deep shaded floors."""
    x=sum(p[0] for p in ring)/len(ring)
    y=sum(p[1] for p in ring)/len(ring)
    core=[(x+(a-x)*.93,y+(b-y)*.93) for a,b in ring]
    m.prism(core,-.8,top-.3,DARK,cap=False)
    for k in range(1,floors+1):
        z=top*k/floors
        m.prism(ring,z-1.6,z,STONE,cap="bdb5a6" if k==floors else False,bottom=m.detail)
    for a,b in zip(ring,ring[1:]+ring[:1]):
        w=m.wall(a,b)
        if w.length<5:continue
        n=max(1,round(w.length/(7 if m.detail else 16)))
        for k in range(n):
            if m.detail:w.box(w.length*(k+.5)/n,-.8,.65,.65,top-.5,STONE,-.34)
            else:w.panel(w.length*(k+.5)/n,-.8,.9,top-.5,STONE,-.1)
        if m.detail and w.length>9:
            for k in range(1,floors):
                m.light(*w.xy(w.length*(.3+.4*(k%2)),-.2),top*k/floors+2.9,4,"ffc785")


def outbuildings(m):
    garage(m,[(-115,34),(-114,0),(-109,-14),(-91,-14),(-95,0),(-97,34)],21.6,4)
    garage(m,[(-99,-46),(-92,-74),(-85,-97),(-69,-97),(-66.5,-88),(-76,-64),(-79.5,-46)],21.5,4)
    garage(m,[(-44,-119),(-49,-131),(-38,-141),(-24,-149),(-1,-149),(-1,-129.4),(-20,-128),(-34,-121.5)],21.5,4)
    garage(m,[(104,83.5),(118,69.5),(128,54.5),(129,46),(146,48),(146,53.5),(138,66),(128,80),(118,89.5),(113,90)],21.4,4)
    # Broad stair and escalator structure at the left-field corner.
    m.prism([(124,10.5),(137,10.5),(138,43),(129.5,45),(124,38.3)],-.8,22.7,STONE,cap="b9b4a8")
    m.prism([(107.5,12),(124,11),(124,38.3),(108.2,38.3)],7.3,14.6,"596564",cap=pavers("b9a083"))
    m.prism([(113,30),(124,30),(124,38.3),(112.5,38.3)],14.6,23.4,"596564",cap="8b9191")
    w=m.wall((121.3,29.4),(123.6,11.8))
    w.box(w.length/2,14.6,w.length,.7,15,BLACK)
    w.panel(w.length/2,23.4,w.length-.8,5.5,SCREEN,.4)
    for z in (15.6,19.5):
        w.panel(w.length/2,z,w.length-.8,2.4,"587375",.4)
    if m.detail:
        w=m.wall((124,11),(107.5,12))
        w.row(5,8.4,4.5,2.4,glass("4b7178"),1)
        w=m.wall((108.2,38.3),(107.5,12))
        w.row(8,8.5,4.6,2.5,lambda k:warm("b18752") if k in (1,4,5) else glass("476a70"),1,.06)
        m.rail([(108.4,30,15.7),(107.8,12.3,15.7),(123.6,11.3,15.7)],.06,STEEL,3)
        m.column(114.5,22,14.62,4.3,.12,"5ba6aa",20)
        w=m.wall((137,10.5),(138,43))
        for z in (4.5,10,15.5):w.row(5,z,3.2,3.9,PANE,1.2)
    # Glass concourse hall between the two western ramps, then links.
    hall=[(-103,-19),(-97.5,-43),(-87.5,-43),(-91.5,-19)]
    m.prism(hall,-.8,27.9,STONE,cap="b9b4a8")
    w=m.wall(hall[0],hall[1])
    for z in (2,8.4,14.8,21.2):
        w.row(6,z,4.9,3.2,PANE,1,.08)
        for k in range(6):
            if (k*5+int(z))%7<2:w.panel(1+(w.length-2)*(k+.5)/6,z+.5,1.9,2,warm("b18a59"),.13)
    if m.detail:
        for z in (7.5,13.9,20.3):w.box(w.length/2,z,w.length,.5,.5,PALE,.2)
    for ring,low,top in (([(-97,-7),(-82,-7),(-84,7),(-97,7)],5.2,22),
                         ([(-90,-57),(-72,-60),(-76,-46),(-90,-45)],5.2,22.2)):
        level(m,ring,low,top)
    # Gate 5 stays separate across 35th Street.
    m.prism([(-12.5,113),(-2,113),(18,117),(30,121),(28,136),(16,134.2),(-10,126)],-.8,29.2,STONE,cap="c5c1b7")
    garage(m,[(-61,130),(-50,117),(-36,111),(-12.5,111.5),(-11,127),(-24,130.5),(-42,133),(-52,140)],22.3,4)
    ring=[(24,111),(62,112),(64,144),(48,149),(24,149),(20,138),(28.2,136),(30.2,121)]
    m.prism(ring,-.8,12.2,STONE,cap=pavers("c1af94"))
    for a,b in zip(ring,ring[1:]+ring[:1]):
        w=m.wall(a,b)
        if w.length<14:continue
        n=round(w.length/6)
        for k in range(n):
            s=w.length*(k+.5)/n
            w.panel(s,1,4.2,3.5,warm("ad8353") if k%4==1 else PANE,.06)
            w.panel(s,6.5,4.2,3.6,PANE if k%3 else DARK,.06)
        if m.detail:w.box(w.length/2,5.35,w.length,.5,.5,PALE,.2)
    w=m.wall((-2,113.2),(18,117.2))
    for z in (8,14.5,21):w.row(4,z,4.5,3.7,PANE,1)
    # Escalator hall glazing and doors toward the northern forecourt.
    w=m.wall((16,134.2),(-10,126))
    for z in (7.5,14,20.5):
        w.row(5,z,4.8,4,PANE,1)
        w.panel(1+(w.length-2)*(int(z)%5+.5)/5,z+.6,1.9,2,warm("b18a59"),.12)
    w.panel(w.length/2,0,11,4,DARK,.06)
    if m.detail:
        for z in (6.4,12.9,19.4):w.box(w.length/2,z,w.length,.5,.45,PALE,.2)
        w.box(w.length/2,4.3,13,2.4,.3,STEEL,1.1)
    if m.detail:
        for x,y in ((5,121),(15,125)):m.box(x,y,29.2,7,3,.5,"d6d5cb",.25)
        for x,y in ((36,140),(48,137),(50,122)):m.box(x,y,12.2,5,3.2,1,"9da4a2")
    # Clear carriageway below both footbridges.
    level(m,[(-20,90),(-8,90),(-8,113),(-20,113)],7.2,26.5,3)
    level(m,[(28,90),(38.5,90),(38.5,112),(28,112)],6.6,12.2,1)


def level(m,ring,low,top,floors=3):
    """Raised multi-level passage, open below its first deck."""
    x=sum(p[0] for p in ring)/len(ring)
    y=sum(p[1] for p in ring)/len(ring)
    m.prism([(x+(a-x)*.88,y+(b-y)*.99) for a,b in ring],low+.3,top-.2,DARK,cap=False,bottom=True)
    step=(top-low)/floors
    for k in range(floors+1):
        z=low+step*k
        if k==floors:m.prism(ring,z-.6,z,STONE,cap="c5c1b7",bottom=True)
        else:m.prism(ring,z,z+1.35,STONE,cap=DECK,bottom=True)
    if m.detail:
        for a,b in zip(ring,ring[1:]+ring[:1]):
            for f in (.02,.34,.66,.98):
                p=along(a,b,f)
                m.beam((*p,low),(*p,top-.1),.16,SHADE,4)


def gates(m):
    # Brick forecourt at the home-plate entry. Its artwork is left out.
    with m.drape():m.cap(rectangle(-91.5,73,16,15,.1),.07,pavers("a87f6c"))
    # The broad main entry bay projects from the curved home-plate facade.
    for x,y,direction,width,depth,top in ((-79,62.8,2.43,14,13,28.4),(-57,-100,-2.53,11.5,9,27.4)):
        turn=direction+pi/2
        m.box(x,y,-.8,width,depth,top+.8,STONE,turn,top="cec5b7")
        c,s=cos(direction),sin(direction)
        x0,y0=x+c*depth/2,y+s*depth/2
        # Travel in a direction whose right side faces outward.
        a,b=(x0+s*width/2,y0-c*width/2),(x0-s*width/2,y0+c*width/2)
        w=m.wall(a,b)
        if (w.xy(w.length/2,1)[0]-x0)*c+(w.xy(w.length/2,1)[1]-y0)*s<0:w=m.wall(b,a)
        for u in (.9,width-.9):w.box(u,-.8,1.8,.9,top+.3,STONE,.25)
        w.panel(width/2,12.2,width*.52+.8,12.8,PALE,.06)
        w.panel(width/2,12.6,width*.52,12,PANE,.12)
        segmental(m,w,width/2,5.6,4.9,3.4,2.2,PALE,.06)
        segmental(m,w,width/2,5.9,4.2,2.8,1.9,warm("a78457"),.12)
        w.panel(width/2,0,7.6,3.8,DARK,.08)
        w.box(width/2,10.5,width,.85,.6,PALE,.3)
        w.box(width/2,top-1.1,width,.9,.6,PALE,.3)
        w.box(width/2,4.1,9,2.6,.3,STEEL,1.2)
        ring=rectangle(x,y,width*.62,depth*.62,turn)
        m.prism(ring,top,top+1.6,glass("abc6c5"),cap=False,roof=rectangle(x,y,.3,.3,turn))
        m.light(*w.xy(width/2,2.4),3.6,9,"ffc98b")
        if m.detail:
            for k in range(-1,2):w.box(width/2+k*width*.13,12.6,.13,.18,12,"59676a",.14)
            for z in (15,17.4,19.8,22.2):w.box(width/2,z,width*.52,.18,.13,"59676a",.14)
            for k in range(-2,3):w.box(width/2+k*1.6,0,.12,.16,3.8,SHADE,.12)


def build(m):
    field(m)
    grandstand(m)
    outfield(m)
    steelwork(m)
    scoreboard(m)
    lights(m)
    gates(m)
    outbuildings(m)
