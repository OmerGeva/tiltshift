"""Interdisciplinary Science and Engineering Complex, 805 Columbus Avenue.

A two-lobed office pod in curved bronze fins leans against a taller zinc
laboratory bar. Plan corners and roof levels come from the Boston survey.
Local axes are east and north. Fins, glazing and planting are drawn by eye.
"""
from math import hypot, radians
from art import glass, warm, window, ashlar, along, circle, edges

PLACE=dict(name="Interdisciplinary Science and Engineering Complex",
           at=[-71.08695,42.33770],angle=0,group="attraction",
           view=[3,-4,14,18.1,63,-24],detail=70,
           replace=[[(12.2,18.8),(21,11),(30.6,.3),(46,-23),(45.6,-24.1),(33,-34.5),
                     (31.2,-34.7),(19.5,-20.7),(16.5,-23.6),(16.5,-26),(15.5,-27.8),
                     (11.7,-30.3),(6.1,-32.1),(.6,-32.3),(-4.6,-31.2),(-9.6,-29.4),
                     (-15.9,-26),(-22.2,-19.9),(-23.1,-18),(-22.5,-16.6),(-27.6,-11.6),
                     (-31.8,-6.2),(-39.1,5.6),(-39.5,7.6),(-39,10),(-37.7,11.6),
                     (-35.2,12.8),(-32.8,13.2),(-29.7,12.9),(-27.1,11.8),(-25.2,10.3),
                     (-22,15),(-24.2,16.4),(-24.5,17.9),(-14.6,33.4),(-10.8,38.3),
                     (-9.3,38.2),(7,27.3),(5.1,24)]])

BRONZE="bda27c"
BRONZE_DARK="9b8261"
CATWALK="3d3a38"
PANE=glass("355468")
PANE_LIGHT=glass("5b8398")
VEILED=glass("5d6b75")
SKYLIGHT=glass("3f5764")
SPANDREL="3b4650"
ZINC="8d979d"
ZINC_DARK="737e86"
LINE="c5cdd2"
WHITE="eceeec"
ROOF="e4e6e4"
WOOD="b98c5c"
CONCRETE=ashlar("c2beb4")
MECH="a4adb2"
DARK="333b42"
ROOMS=(warm("ffdf9f"),warm("ffd18a"),window("ffe9bd"))

FLOORS=(5,9.5,14,18.5,23)      # Six even storeys, estimated below the surveyed roof.
POD_ROOF=27.6
HIGH,LOW=40.5,35.9

# The survey corners, walked clockwise so that the outside is on the left.
EAST_LOBE=[(15.42,-23.64),(16.02,-24.68),(16.06,-25.88),(15.16,-27.46),(11.52,-29.86),
           (6.02,-31.56),(.62,-31.8),(-4.52,-30.74),(-9.38,-28.92),(-15.64,-25.58),
           (-21.82,-19.62)]
WEST_LOBE=[(-21.9,-16.62),(-27.18,-11.3),(-31.4,-5.88),(-38.64,5.82),(-39,7.62),
           (-38.62,9.78),(-37.46,11.2),(-35.1,12.34),(-32.86,12.72),(-29.84,12.42),
           (-27.4,11.42),(-25.18,9.48)]
BAR_WEST=[(-23.8,16.7),(-6.54,5.18),(7.54,-5.8),(19.5,-19.9),(31.44,-34.2)]
BAR_EAST=[(4.38,23.86),(11.9,18.3),(20.5,10.74),(30.14,.12),(45.48,-23.02)]
WELL=[(-23.2,17.1),(-6.2,5.7),(1.3,17.4),(-3,20.3),(-1.2,22.6),(-7,26.3),(-6.3,27.5),(-13.7,32.3)]


def noise(*n):
    k=7
    for i in n:k=(k*131+int(i)*977+41)%10007
    return k/10007


def curve(points,steps):
    """Catmull-Rom through the survey corners."""
    out=[]
    for i in range(len(points)-1):
        a,b=points[max(0,i-1)],points[i]
        c,d=points[i+1],points[min(len(points)-1,i+2)]
        for j in range(steps):
            t=j/steps
            out.append(tuple(.5*(2*q+(r-p)*t+(2*p-5*q+4*r-s)*t*t+(3*q-p-3*r+s)*t**3)
                             for p,q,r,s in zip(a,b,c,d)))
    return out+[points[-1]]


class Path:
    """Evenly spaced points and smoothed outward normals along a facade."""
    def __init__(self,points):
        self.p=points
        self.s=[0]
        for a,b in zip(points,points[1:]):self.s.append(self.s[-1]+hypot(b[0]-a[0],b[1]-a[1]))
        self.length=self.s[-1]

    def raw(self,s):
        s=max(0,min(self.length,s))
        i=0
        while i<len(self.p)-2 and self.s[i+1]<s:i+=1
        return along(self.p[i],self.p[i+1],(s-self.s[i])/(self.s[i+1]-self.s[i]))

    def at(self,s,inset=0):
        a,b=self.raw(s-1.3),self.raw(s+1.3)
        x,y=self.raw(s)
        dx,dy=b[0]-a[0],b[1]-a[1]
        k=hypot(dx,dy)
        return (x+dy/k*inset,y-dx/k*inset)

    def line(self,n,inset=0,a=0,b=None):
        b=self.length if b is None else b
        return [self.at(a+(b-a)*i/n,inset) for i in range(n+1)]


LOBES=[Path(curve(EAST_LOBE,4)),Path(curve(WEST_LOBE,4))]
# The upper veil crosses the joint between the lobes without a break.
VEIL=Path(curve(EAST_LOBE+[(-24.1,-16)]+WEST_LOBE[1:],4))


def ribbon(m,path,z,top,tint):
    """A wall along a clockwise path, facing out."""
    for a,b in zip(path,path[1:]):
        m.quad((*b,z),(*a,z),(*a,top),(*b,top),tint)


def bulge(z):
    keys=[(4.7,2.05),(9.5,.85),(14,.2),(18.5,0),(23,.45),(28.9,1.75)]
    for (a,p),(b,q) in zip(keys,keys[1:]):
        if z<=b:return p+(q-p)*(z-a)/(b-a)
    return keys[-1][1]


def wing_height(p):
    """The parapet drops in one S-curve towards Columbus Avenue."""
    t=(p[0]*.787-p[1]*.617-15.6)/8.2
    t=max(0,min(1,t))
    return HIGH-(HIGH-LOW)*t*t*(3-2*t)


def pod(m):
    detail=m.detail
    skin=[p.line(18 if detail else 9,2.55) for p in LOBES]
    # The body closes behind the laboratory bar.
    body=(skin[0]+skin[1]+[(-21.3,15),(7.5,-5.8),(18.6,-19.4)])[::-1]
    low=[p.line(18 if detail else 9,3.4+.7*(k==0)) for k,p in enumerate(LOBES)]
    m.cap(body,POD_ROOF,ROOF)
    m.cap(body[::-1],4.72,WOOD)
    for k,(path,base) in enumerate(zip(skin,low)):
        ribbon(m,path,4.72,POD_ROOF+.35,PANE)
        if k:
            # The slope towards the footbridge hides most of this storey.
            ribbon(m,base,-1,3,CONCRETE)
            ribbon(m,base,3,4.72,PANE_LIGHT)
        else:
            ribbon(m,base,-1,.45,SPANDREL)
            ribbon(m,base,.45,4.72,PANE_LIGHT)
        for z in FLOORS:
            line=LOBES[k].line(18 if detail else 9,2.47)
            ribbon(m,line,z-.28,z+.92,SPANDREL)
    # Returns close each lobe against the glazed joints.
    ribbon(m,[(18.6,-19.4),skin[0][0]],4.72,POD_ROOF,PANE)
    ribbon(m,[(18.6,-19.4),low[0][0]],-1,4.72,PANE_LIGHT)
    ribbon(m,[skin[1][-1],(-21.3,15)],4.72,POD_ROOF,PANE)
    ribbon(m,[low[1][-1],(-21.3,15)],-1,4.72,CONCRETE)
    n=m.wall((-21.3,15),skin[1][-1])
    for z in FLOORS[1:]:n.panel(n.length/2,z-.2,n.length,.8,SPANDREL,.05)
    # Lit rooms sit behind the fins, in the same bays at both distances.
    for k,p in enumerate(LOBES):
        n=round(p.length/3.1)
        for f,z in enumerate(FLOORS):
            for i in range(n):
                if noise(k,f,i)>.35 or not 0<i<n-1:continue
                a,b=p.at((i+.07)*p.length/n,2.43),p.at((i+.93)*p.length/n,2.43)
                ribbon(m,[a,b],z+1.05,z+3.65,ROOMS[(i+f)%3])
        base=n//2
        for i in range(base):
            if noise(k,9,i)>.45:continue
            a,b=p.at((i+.1)*p.length/base,3.3+.7*(k==0)),p.at((i+.9)*p.length/base,3.3+.7*(k==0))
            ribbon(m,[a,b],3.15 if k else .7,4.4 if k else 3.9,ROOMS[i%3])
        if detail:
            for i in range(round(p.length/2.6)+1):
                a=p.at(i*2.6,3.33+.7*(k==0))
                m.beam((*a,3 if k else 0),(*a,4.7),.07,SPANDREL,3)


def fins(m):
    """Pleated wedges. Broad and nearly closed at the ends, slim on the plaza."""
    pitch=.88 if m.detail else 2.7
    upper=(13.6,18.5,23,28.9) if m.detail else (13.6,18.5,28.9)
    split=LOBES[0].length
    for p,levels,back in ((VEIL,upper,0),(LOBES[0],(4.7,9.2,13.1),.4),(LOBES[1],(4.7,9.2,13.1),.85)):
        n=round(p.length/pitch)
        gap=p.length/n
        for i in range(n):
            s=(i+.5)*gap
            if p is LOBES[0] and p.length-s<3.4 or p is LOBES[1] and s<1.1:continue
            # Distance from the open middle of each lobe.
            u=s+split if p is LOBES[1] else s
            shut=abs(u/split-.55)*2 if u<split else (u-split)/LOBES[1].length*1.2
            shut=max(0,min(1,(shut-.25)/.6))
            w=gap*(.36+.46*shut)
            rows=[]
            for z in levels:
                d=bulge(z)+back
                rows.append((z,p.at(s-w/2,d+.5),p.at(s,d),p.at(s+w/2,d+.5)))
            for (z,a,o,b),(top,c,q,d) in zip(rows,rows[1:]):
                m.quad((*o,z),(*a,z),(*c,top),(*q,top),BRONZE)
                m.quad((*b,z),(*o,z),(*q,top),(*d,top),BRONZE_DARK)
    if m.detail:
        for z in (13.45,18.3,22.8,27.7):
            ribbon(m,VEIL.line(28,bulge(z)+.62),z,z+.3,CATWALK)
        ribbon(m,LOBES[0].line(14,bulge(9.3)+1,0,split-3.2),9.3,9.6,CATWALK)
        ribbon(m,LOBES[1].line(12,bulge(9.3)+1.4),9.3,9.6,CATWALK)
    # Fins climb past the roof. A dark backing keeps the crown readable.
    if m.detail:
        for p in LOBES:
            inner=p.line(18,2.6)
            for a,b in zip(inner,inner[1:]):
                m.quad((*a,POD_ROOF),(*b,POD_ROOF),(*b,POD_ROOF+.35),(*a,POD_ROOF+.35),WHITE)


def pod_roof(m):
    foot=Path(curve([(-22.3,-1.4),(-19.3,-8.1),(-12.7,-16),(-4.9,-20.7),(2.6,-22.6),
                     (8.8,-22.9),(13.6,-21.7)],3 if m.detail else 1))
    n=16 if m.detail else 7
    toe,plate=foot.line(n),foot.line(n,-2.9)
    for (a,b),(c,d) in zip(zip(toe,toe[1:]),zip(plate,plate[1:])):
        m.quad((*a,POD_ROOF+.01),(*b,POD_ROOF+.01),(*d,30.5),(*c,30.5),WHITE)
    m.cap(plate+[(15.6,-15.4),(7.5,-5.8),(-6.5,5.2),(-14.9,10.8)],30.5,ROOF)
    m.quad((-14.9,10.8,27.6),(*toe[0],27.6),(*plate[0],30.5),(-14.9,10.8,30.5),WHITE)
    m.quad((*toe[-1],27.6),(16,-15.8,27.6),(15.6,-15.4,30.5),(*plate[-1],30.5),WHITE)
    # Three lightwells with tops tipped towards the laboratory bar.
    for ring in ([(12.8,-15.1),(12.6,-12.9),(9.6,-9.5),(7.3,-8.6),(5.7,-9),(4.4,-9.9),
                  (3.4,-11.7),(3.8,-14),(5.5,-16),(9.8,-17),(11.6,-16.6)],
                 [(3.2,-5.9),(2.7,-3.3),(1.2,-1.5),(-1.4,-.1),(-4.2,.1),(-7.2,-3.3),
                  (-7.7,-7),(-6.5,-10),(-3.6,-11.2),(1.3,-8.9)],
                 [(-7.6,5.4),(-10.3,7.5),(-12.1,8),(-13.5,7.6),(-14.4,6.3),(-14.5,3.6),
                  (-12.7,1.2),(-10.4,.2),(-7.2,2.3)]):
        cx=sum(p[0] for p in ring)/len(ring)
        cy=sum(p[1] for p in ring)/len(ring)
        peak=33.55 if ring[0][0]>5 or ring[0][0]<-5 else 33.75
        def z(p):return peak-.13*((p[0]-cx)*.617+(p[1]-cy)*.787)
        inner=[along(p,(cx,cy),.13) for p in ring]
        for (a,b),(c,d) in zip(edges(ring),edges(inner)):
            m.quad((*a,30.45),(*b,30.45),(*b,z(b)),(*a,z(a)),WHITE)
            m.quad((*a,z(a)),(*b,z(b)),(*d,z(d)),(*c,z(c)),WHITE)
            m.quad((*c,z(c)),(*d,z(d)),(*d,z(d)-.45),(*c,z(c)-.45),"c8cfd0")
            m.tri((*c,z(c)-.45),(*d,z(d)-.45),(cx,cy,peak-.45),SKYLIGHT)
        if m.detail:
            for p in inner[::2]:
                m.beam((*p,z(p)-.38),(cx,cy,peak-.38),.06,LINE,3)


def outline(m):
    """Clockwise laboratory outline from the rail end to the avenue and back."""
    n=3 if m.detail else 2
    west=curve(BAR_WEST[1:4],n)
    east=curve(BAR_EAST,n)
    return west,east


def laboratory(m):
    west,east=outline(m)
    rail=[(-13.7,33.4),(-14.26,33.02),(-24.05,17.6),(-23.8,16.7)]
    avenue=[(31.44,-34.2),(32.15,-34.35),(32.78,-34.02),(45.2,-23.78),(45.55,-23.4),(45.48,-23.02)]
    # Counterclockwise solid. Split walls where the parapet falls.
    ring=rail[1:]+west+avenue+east[::-1]+[(4.4,23.8)]
    ring=[p for i,p in enumerate(ring) if i==0 or hypot(p[0]-ring[i-1][0],p[1]-ring[i-1][1])>.05]
    cuts=[15.6+8.2*j/(6 if m.detail else 3) for j in range((6 if m.detail else 3)+1)]
    def t(p):return p[0]*.787-p[1]*.617
    path=[]
    for a,b in edges(ring):
        path.append(a)
        inside=[c for c in cuts if min(t(a),t(b))+.01<c<max(t(a),t(b))-.01]
        for c in sorted(inside,reverse=t(b)<t(a)):path.append(along(a,b,(c-t(a))/(t(b)-t(a))))
    for a,b in edges(path):
        m.quad((*a,-1),(*b,-1),(*b,wing_height(b)),(*a,wing_height(a)),ZINC)
        if m.detail:m.beam((*a,wing_height(a)),(*b,wing_height(b)),.17,LINE,4)
    high=[p for p in path if t(p)<=cuts[0]+.02]
    m.cap(high,HIGH,ROOF,[WELL])
    low=[p for p in path if t(p)>=cuts[-1]-.02]
    m.cap(low,LOW,ROOF)
    for c,d in zip(cuts,cuts[1:]):
        # Each slice is a nearly flat strip across the bar.
        pick=lambda c:sorted((p for p in path if abs(t(p)-c)<.02),key=lambda p:p[1])
        a,b=pick(c),pick(d)
        if len(a)<2 or len(b)<2:continue
        m.quad((*a[0],wing_height(a[0])),(*b[0],wing_height(b[0])),
               (*b[-1],wing_height(b[-1])),(*a[-1],wing_height(a[-1])),ROOF)
    # The lower service block on the garage side.
    block=[(-14.26,33.02),(4.38,23.86),(6.4,27.08),(-9.48,37.7),(-10.1,37.88),(-10.9,37.6)]
    m.prism(block,-1,36.9,ZINC,cap=ROOF)
    # The open plant well.
    for a,b in edges(WELL):
        m.quad((*b,33.5),(*a,33.5),(*a,HIGH),(*b,HIGH),ZINC_DARK)
    m.cap(WELL,33.5,"b7bdbe")
    a=radians(57)
    m.box(-14.05,23.1,33.5,7.05,6.65,6.7,MECH,a)
    m.box(-8.45,11.75,33.5,3.35,8.2,4,MECH,a)
    m.box(-3.15,17.1,33.5,3.45,5.25,3.7,MECH,a)
    for x,y,top in ((-3.1,13.3,41.9),(-4.6,14.2,41.9),(-6.3,15.4,41.9),(-18.1,17.9,42.6),(-19.3,16.5,42.6)):
        m.column(x,y,33.5,.58,top-33.5,MECH,10 if m.detail else 6,cap=DARK)
    if m.detail:
        for x,y in ((-15,21.7),(-13.1,24.55)):
            m.column(x,y,40.2,1.5,.35,LINE,16,cap=DARK)
            for q in circle(x,y,1.4,4,.4):m.beam((x,y,40.62),(*q,40.62),.1,LINE,3)
        for i in range(4):
            x,y=26.6+1.75*i,-13.2-1.9*i
            m.column(x,y,LOW,.62,1.5,MECH,10,cap=DARK)
        for x,y,w,d in ((23.7,-13.5,1.7,1.2),(28.8,-9.4,1.4,1.4),(35.7,-19.2,2.2,1.1),(32.4,-24.4,1.3,1.3)):
            m.box(x,y,LOW,w,d,.85,MECH,radians(-50))


def sheet(m,w,points,tint,out):
    """A flat cutout on a wall, given as counterclockwise distance and height."""
    import mapbox_earcut as earcut
    import numpy as np
    for i,j,k in earcut.triangulate_float64(np.array(points,dtype=float),
                                            np.array([len(points)],dtype=np.uint32)).reshape(-1,3):
        m.tri(*[w.pt(*points[q],out) for q in (i,j,k)],tint)


def bays(m,w,a,b,z,h,seed,n,share=.33,pane=PANE):
    """Individual rooms over a dark glass strip. Same rooms at both distances."""
    w.panel((a+b)/2,z,b-a,h,pane,.07)
    step=(b-a)/n
    for i in range(n):
        if noise(seed,z*2,i)<share:
            w.panel(a+(i+.5)*step,z+.18,step*.84,h-.36,ROOMS[(i+seed)%3],.11)
        if m.detail:w.panel(a+i*step,z,.11,h,LINE,.13)


def facades(m):
    # The avenue face, clear at the street under a folded zinc skin.
    end=m.wall((32.78,-34.02),(45.2,-23.78))
    side=m.wall((19.5,-19.9),(31.44,-34.2))
    rail=m.wall((-14.26,33.02),(-24.05,17.6))
    L,S,R=end.length,side.length,rail.length
    for j,z in enumerate((.35,5)):
        bays(m,end,.2,11.1-j*.5,z,4.1,11,6,.45)
        bays(m,side,.3,S-.3,z,4.1,12,9,.42)
    opening=[(0,9.3),(7.8,9.5),(6.6,10.8),(3.3,22.5),(1.9,23.2),(0,23.2)]
    sheet(m,side,opening,PANE_LIGHT,.05)
    for j,z in enumerate((9.85,14.35,18.85)):
        bays(m,end,.5,L-.5,z+.45,3.05,21,8,.38,VEILED)
        # The windows stop short of the folded edge beside the stair.
        reach=(7.6,6,4.8)[j]
        bays(m,side,reach,S-.4,z+.45,3.05,22,(5,6,7)[j],.36,VEILED)
        side.panel(1.6+.2*(2-j),z-.45,2.8+.9*(2-j),.4,SPANDREL,.08)
    # Raised skin borders the opening with one sweeping, pale edge.
    edge=[(1.9,23.2),(3.3,22.5),(6.6,10.8),(7.8,9.5),(S,9.5)]
    m.rail([side.pt(s,z,.16) for s,z in edge],.17,LINE,5)
    drop=[(0,9.5),(9.7,9.5),(10.7,8.8),(12.1,0)]
    m.rail([end.pt(s,z,.16) for s,z in drop],.17,LINE,5)
    for z in (14,18.5,23,31.1):
        side.box(S/2+(2.6 if z<23 else 1.2),z-.08,S-(5.2 if z<23 else 2.4),.16,.16,LINE,.08)
        end.box(L/2,z-.08,L,.16,.16,LINE,.08)
    # The rail end repeats the cut skin above a plain service base.
    for j,z in enumerate((5.1,9.7,14.2,18.7)):
        start=(7.4,6.5,5.7,4.8)[j]
        bays(m,rail,start,R-.4,z,3.75,31,5,.4)
    rail.panel(R/2,-.9,R,5.2,CONCRETE,.06)
    m.rail([rail.pt(s,z,.16) for s,z in ((7.7,4.4),(4.5,22.2),(5.6,23),(R,23))],.16,LINE,5)
    # The garage side is mostly metal, with a regular laboratory window bay.
    # Bands follow the shallow curve of the wall.
    west,east=outline(m)
    back,front=Path(east),Path(west[::-1])
    n=16 if m.detail else 10
    for z in FLOORS[:4]:
        ribbon(m,back.line(n,-.08,.8,back.length-1),z+1.15,z+3.4,PANE)
        for i in range(20):
            if noise(43,z*2,i)>.3:continue
            u=1+(back.length-2.2)*i/20
            ribbon(m,back.line(1,-.15,u,u+2),z+1.3,z+3.25,ROOMS[i%3])
    ribbon(m,back.line(n,-.06,.6,back.length-.6),-.9,4.6,ZINC_DARK)
    if m.detail:
        for z in (9.5,14,18.5,23,31.1):ribbon(m,back.line(n,-.13),z-.08,z+.08,LINE)
        for i in range(1,21):
            u=.8+(back.length-1.8)*i/21
            for z in FLOORS[:4]:ribbon(m,back.line(1,-.17,u-.06,u+.06),z+1.15,z+3.4,LINE)
    dock=m.wall((6.4,27.08),(-9.48,37.7))
    for z in FLOORS[1:4]:bays(m,dock,1.2,dock.length-1.2,z+1.15,2.25,51,7,.27)
    if m.detail:
        for i in range(3):dock.panel(4.2+5.3*i,.1,3.7,4.1,DARK,.08)
        for w in (side,end,rail):
            for i in range(1,round(w.length/3.4)):
                s=i*3.4
                w.panel(s,23.3,.16,7.6,ZINC_DARK,.1)
                w.panel(s,31.4,.16,4.1,ZINC_DARK,.1)
    # A darker curving panel marks the falling parapet above the pod.
    p=front
    a,b=14.4,31
    steps=14 if m.detail else 8
    for i in range(steps):
        u,v=p.at(a+(b-a)*i/steps,-.1),p.at(a+(b-a)*(i+1)/steps,-.1)
        m.quad((*v,30.6),(*u,30.6),(*u,max(30.6,wing_height(u)-.35)),
               (*v,max(30.6,wing_height(v)-.35)),ZINC_DARK)


def links(m):
    """The glazed joints. An avenue stair zigzags behind the taller one."""
    w=m.wall((14.4,-22.4),(20.2,-20.75))
    m.quad(w.pt(0,-1),w.pt(w.length,-1),w.pt(w.length,27.5),w.pt(0,27.5),PANE)
    for f,z in enumerate((0,*FLOORS)):
        w.panel(w.length/2,z-.18,w.length,.35,LINE,.06)
        if noise(61,f)<.6:w.panel(w.length*.5,z+.4,w.length*.42,3.4,ROOMS[f%3],.05)
        if f==5:continue
        rise=(5 if f==0 else 4.5)/2
        for a,b,h in ((.5,w.length-.5,0),(w.length-.5,.5,rise)):
            m.beam(w.pt(a,z+h,.22),w.pt(b,z+h+rise,.22),.2 if m.detail else .26,"dfe4df",4)
    m.quad((18.6,-19.4,27.52),(14.2,-21.4,27.52),(14.4,-22.4,27.52),(20.2,-20.75,27.52),ROOF)
    # Front doors under a thin canopy, with an unlettered concrete marker.
    w.box(w.length/2,3.5,5.6,2.6,.28,ZINC_DARK,1.2)
    w.panel(w.length/2,.05,3.6,3.1,warm("ffe0a6"),.12)
    if m.detail:
        for i in range(5):w.panel(w.length/2-1.8+.9*i,.05,.09,3.1,DARK,.16)
        m.light(*w.xy(w.length/2,1.8),3.2,8,"ffd59a")
    m.box(23.6,-27.3,-.4,4.3,.5,2.2,CONCRETE,radians(-50))
    # Clear blue slot where the two lower veils part.
    slot=m.wall((-22.5,-16.2),(-18.2,-20.6))
    slot.box(slot.length/2,-.5,slot.length,2.4,14.1,PANE_LIGHT,-1.6)
    for z in (5,9.5):slot.panel(slot.length/2,z-.2,slot.length,.4,SPANDREL,-.36)
    slot.panel(slot.length*.5,5.4,slot.length*.4,3.4,ROOMS[0],-.36)
    if m.detail:
        for i in range(1,3):slot.panel(slot.length*i/3,.1,.1,13.3,SPANDREL,-.34)


def garden(m):
    """Low beds immediately around the pod. The shared plaza stays as mapped."""
    with m.drape():
        for k,(a,b,near,far) in enumerate(((9,25,-.2,-4.6),(27,38,-.6,-4))):
            p=LOBES[0]
            n=8 if m.detail else 4
            ring=p.line(n,far,a,b)+p.line(n,near,a,b)[::-1]
            m.prism(ring[::-1],.05,.42,"8d6148",cap="7f9b5b")
        p=LOBES[1]
        n=8 if m.detail else 4
        m.prism((p.line(n,-5,5,24)+p.line(n,-.4,5,24)[::-1])[::-1],.05,.42,"8d6148",cap="86a55f")
        if m.detail:
            for k,s,out,h,kind in ((0,13,2.8,6.8,"Honeylocust"),(0,20,2.7,7.6,"Honeylocust"),
                                   (0,33,2.3,6.4,"Honeylocust"),(1,8,2.9,7,"Honeylocust"),
                                   (1,14.5,3,6.2,"Spruce"),(1,21,2.7,6.9,"Spruce")):
                m.tree(*LOBES[k].at(s,-out),.4,h,kind)


def build(m):
    pod(m)
    fins(m)
    pod_roof(m)
    laboratory(m)
    facades(m)
    links(m)
    garden(m)
