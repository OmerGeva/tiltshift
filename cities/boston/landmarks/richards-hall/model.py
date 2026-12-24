"""Richards Hall, the 1938 west side of Krentzman Quadrangle.

Local +X faces the quadrangle and +Y faces Huntington Avenue. The C-shaped
outline, roof tiers and stair walls come from Boston's 3D survey. Hayden Hall
and the low link share its survey record, so a clip leaves them in place.
"""
from art import ashlar, brick, glass, lit, metal, warm, rectangle, edges
from details import shrub

PLACE=dict(name="Richards Hall",group="civic",angle=28.16,at=[-71.08885134,42.33987704],
           view=[2,2,8,18.25,56,-146],detail=90,anchor=[2,0,24],
           buildingCut=[[0,.11,40.7,61.8]])

BRICK=brick("d3d4cf")
STONE=ashlar("d8ccb4")
STEP="bdb9b0"
TRIM="4a4f52"
ROOF="646b70"
SPANDREL=glass("343e49")
FAR=glass("61747f")  # Average of panes, frames and spandrels.
PANES=[glass("66808d"),glass("7893a0"),glass("a9b6b5"),glass("5a7280")]
ROOM=warm("91a0a0")
FRAME=metal("b4c1c3")
DOOR=metal("4a3b32")
STEEL="a5acae"
UNIT="b0b3b0"
DARK=metal("434a50")

BASE=-2.
TOP=19.9
LAND=2.6
SILL=2.95
HEAD=17.75
FLOOR=(HEAD-SILL)/4
DEEP=.34
S=-30.75
N=30.75
RING=[(-20,S),(20,S),(20,N),(-20,N),(-20,11.57),(-2.34,11.57),(-2.34,-11.66),(-20,-11.66)]


def strip(m,w,s,width,sill,key):
    """One recessed ribbon of windows, four storeys with dark spandrels."""
    a,b=s-width/2,s+width/2
    def side(u,flip):
        p=[w.pt(u,sill),w.pt(u,sill,-DEEP),w.pt(u,HEAD,-DEEP),w.pt(u,HEAD)]
        m.quad(*(p[::-1] if flip else p),BRICK)
    side(a,False)
    side(b,True)
    m.quad(w.pt(a,sill),w.pt(b,sill),w.pt(b,sill,-DEEP),w.pt(a,sill,-DEEP),STONE)
    m.quad(w.pt(a,HEAD,-DEEP),w.pt(b,HEAD,-DEEP),w.pt(b,HEAD),w.pt(a,HEAD),STONE)
    w.panel(s,sill,width,HEAD-sill,SPANDREL if m.detail else FAR,-DEEP)
    for f in range(4):
        z=SILL+f*FLOOR
        lo,hi=max(z,sill),z+FLOOR*.68
        if hi-lo<.6:
            continue
        n=(key*7+f*11+key*f*3)%19
        # The same occupied rooms glow in both levels of detail.
        if n in (2,9,14):
            w.panel(s,lo+.06,width-.12,hi-lo-.12,ROOM,-DEEP+.06)
        elif m.detail:
            w.panel(s,lo,width,hi-lo,PANES[n%4],-DEEP+.04)
        if m.detail:
            for t in (lo,lo+(hi-lo)*.32,hi):
                if t>sill+.2:
                    w.panel(s,t-.045,width,.09,FRAME,-DEEP+.12)
    if m.detail:
        for u in (a+.05,s,b-.05):
            w.panel(u,sill,.1,HEAD-sill,FRAME,-DEEP+.14)


def facade(m,w,bays,seed):
    """Bays are (centre, width, sill). Piers and infill meet edge to edge."""
    at=0
    for k,(s,width,sill) in enumerate(bays):
        a,b=s-width/2,s+width/2
        w.panel((at+a)/2,BASE,a-at,TOP-BASE,BRICK,0)
        w.panel(s,BASE,width,sill-BASE,BRICK,0)
        w.panel(s,HEAD,width,TOP-HEAD,BRICK,0)
        strip(m,w,s,width,sill,seed+k)
        at=b
    w.panel((at+w.length)/2,BASE,w.length-at,TOP-BASE,BRICK,0)


def regular(w,n,width=2.05,margin=1.6,sill=lambda s:SILL):
    step=(w.length-2*margin)/n
    return [(margin+(i+.5)*step,width,sill(margin+(i+.5)*step)) for i in range(n)]


def entrance(m,w):
    mid=w.length/2
    for s,width,h,leaves in [(mid,3.45,4.55,3),(mid-5.6,2.15,3.75,2),(mid+5.6,2.15,3.75,2)]:
        z=LAND
        for d in (-1,1):
            w.box(s+d*(width/2+.22),z,.44,.42,h,STONE,.1)
        w.box(s,z+h,width+1.1,.55,.62,STONE,.13)
        w.panel(s,z,width,h,DOOR,.05)
        for i in range(leaves):
            u=s+(i-(leaves-1)/2)*width/leaves
            q=width/leaves-.22
            w.panel(u,z+.25,q,2.2,warm("5c6467"),.09)
            w.panel(u,z+2.7,q,h-2.85,SPANDREL,.09)
    # Paired lanterns between the centre and side doors.
    for d in (-1,1):
        s=mid+d*3.25
        if m.detail:
            w.box(s,LAND+2.55,1.35,.12,.1,DARK,.45)
            w.box(s,LAND+2.2,.22,.5,.5,DARK,.22)
            for e in (-.6,.6):
                x,y=w.xy(s+e,.45)
                m.column(x,y,LAND+2.65,.13,.62,lit("ffdf9d"),6,.23)
                m.column(x,y,LAND+3.27,.28,.42,DARK,6,.03)
        m.light(*w.xy(s,.7),LAND+2.9,6.5,"ffc582")


def stairs(m):
    n=15 if m.detail else 5
    rise=LAND/n
    run=4.6/n
    m.box(21.7,0,BASE,3.4,13.6,LAND-BASE,STEP,bottom=False)
    for i in range(n-1):
        x=23.4+i*run
        z=LAND-(i+1)*rise
        # Only the tread and exposed riser are needed between the cheek walls.
        m.quad((x,-6.8,z),(x+run,-6.8,z),(x+run,6.8,z),(x,6.8,z),STEP)
        m.quad((x+run,-6.8,z-rise),(x+run,6.8,z-rise),(x+run,6.8,z),(x+run,-6.8,z),"a19d95")
    m.quad((23.4,-6.8,LAND-rise),(23.4,6.8,LAND-rise),(23.4,6.8,LAND),(23.4,-6.8,LAND),"a19d95")
    for d in (-1,1):
        for x,length,z in [(21.75,3.5,LAND+.72),(25.75,4.5,1.35)]:
            m.box(x,d*7.11,BASE,length,.62,z-BASE,STONE,bottom=False)
            if m.detail:
                m.box(x,d*7.11,z,length+.12,.76,.13,"e2d8c4")
        if m.detail:
            y=d*2.7
            m.rail([(23.2,y,LAND),(23.2,y,LAND+.95),(27.7,y,1.05),(27.7,y,0)],.045,DARK,4)


def fans(m,x,y,w,d,across,down):
    m.box(x,y,TOP+.5,w,d,1.75,UNIT)
    if m.detail:
        for i in range(across):
            for j in range(down):
                u=x+w*((i+.5)/across-.5)
                v=y+d*((j+.5)/down-.5)
                m.column(u,v,TOP+2.25,.6,.14,DARK,9)


def pipe(m,path,z=TOP+.75,gap=.62):
    """Parallel insulated mains. One broad run remains from far away."""
    for a,b in zip(path,path[1:]):
        x,y=(a[0]+b[0])/2,(a[1]+b[1])/2
        lx,ly=abs(a[0]-b[0]),abs(a[1]-b[1])
        if not m.detail:
            m.box(x,y,z,max(lx,.85),max(ly,.85),.36,STEEL,bottom=False)
            continue
        for d in (-gap/2,gap/2):
            if lx>ly:
                m.box(x,y+d,z,lx+gap+.36,.36,.36,STEEL)
            else:
                m.box(x+d,y,z+.012,.36,ly+gap+.36,.36,STEEL)
        for t in range(int(max(lx,ly)/4)+1):
            k=(t+.5)/(int(max(lx,ly)/4)+1)
            m.box(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,TOP,1.1 if ly>lx else .12,
                  1.1 if lx>=ly else .12,z-TOP,DARK,bottom=False)


def roof(m):
    m.cap(RING,TOP,ROOF)
    for w in m.walls(RING):
        w.box(w.length/2,TOP-.12,w.length+.3,.5,.42,TRIM,-.06)
    # Long surveyed penthouse, followed by the four smaller survey masses.
    m.box(2.2,-.2,TOP,7.1,35.3,3.04,BRICK,top="50575d",bottom=False)
    m.box(-.35,-21.05,TOP,5.4,2.7,3.04,UNIT,bottom=False)
    m.box(-12.3,-21.45,TOP,2.45,2.8,1.41,UNIT,bottom=False)
    m.box(16.62,21.78,TOP,2.3,3.76,2.13,UNIT,bottom=False)
    m.box(10.2,12.9,TOP,2.45,3.6,2.37,UNIT,bottom=False)
    m.box(8.45,6.95,TOP,3.8,2.8,1.41,UNIT,bottom=False)
    if m.detail:
        for x,y,w,d in [(2.2,17.45,7.4,.3),(2.2,-17.85,7.4,.3),(-1.35,-.2,.3,35.3),(5.75,-.2,.3,35.3)]:
            m.box(x,y,TOP+3.04,w,d,.2,TRIM)
        for y in range(-14,17,6):
            m.quad((-1.4,y+1,TOP+1),(-1.4,y-1,TOP+1),(-1.4,y-1,TOP+2.3),(-1.4,y+1,TOP+2.3),DARK)
    # Newer plant follows the arrangement seen from above. Sizes are estimates.
    fans(m,14.7,10.2,3.1,10,2,6)
    fans(m,-9,-26.2,12,3.2,8,2)
    m.box(-9.6,19.4,TOP+.35,8.4,2.3,1.8,UNIT)
    m.box(6.7,25.4,TOP+.25,2.9,2.8,2,DARK)
    m.box(-10.8,-16.7,TOP+.3,4,2.6,1.75,UNIT)
    m.box(16.3,-9.6,TOP+.3,1.7,6.8,1.6,UNIT)
    pipe(m,[(0,20.3),(18.5,20.3),(18.5,-27.7),(-2.2,-27.7)])
    pipe(m,[(18.5,1),(11.3,1),(11.3,-14.5),(18.5,-14.5)],TOP+.9)
    # Broad pale ducts bend at the Huntington corner and near the south end.
    duct=[(13.8,24.3),(13.8,28),(16.5,28),(16.5,24)]
    south=[(9,-20.2),(9,-23.4),(14.6,-23.4),(14.6,-20.8)]
    link=[(-5.4,19.4),(-3,19.4),(-3,14.4),(-1.2,14.4)]
    for path in (duct,south,link):
        for i,(a,b) in enumerate(zip(path,path[1:])):
            m.box((a[0]+b[0])/2,(a[1]+b[1])/2,TOP+.5+.015*(i%2),abs(a[0]-b[0])+.95,
                  abs(a[1]-b[1])+.95,.95,UNIT)
    if m.detail:
        for x,y in [(-14.8,26.5),(-3,26.8),(12.6,-4),(12.8,-10.6),(8.2,-8),(-16.7,-15),(8.2,-1.2)]:
            m.box(x,y,TOP,1.35,1.1,1,UNIT)
        for x,y in [(-17,23),(1.6,23.8),(8.3,-13),(-5.2,-14.5),(-16.8,-22)]:
            m.column(x,y,TOP,.26,.9,STEEL,7)


def link_sill(s):
    """Clear the two surveyed roofs where the south wall meets the link."""
    x=s-20
    if x<6.8:return SILL+FLOOR
    if x<16.2:return SILL+FLOOR+.95
    return SILL


def build(m):
    walls=m.walls(RING)
    facade(m,walls[0],regular(walls[0],10,sill=link_sill),3)
    mid=walls[1].length/2
    front=[]
    for i in range(-7,8):
        s=mid if i==0 else mid+(1 if i>0 else -1)*(5.6+(abs(i)-1)*3.6)
        front.append((s,3.45 if i==0 else 2.15,LAND+5.3 if i==0 else LAND+4.45 if abs(i)==1 else SILL))
    facade(m,walls[1],front,21)
    facade(m,walls[2],regular(walls[2],10),43)
    facade(m,walls[3],regular(walls[3],4),61)
    facade(m,walls[4],regular(walls[4],4,margin=1),71)
    facade(m,walls[5],regular(walls[5],6,margin=1),83)
    facade(m,walls[6],regular(walls[6],4,margin=1),97)
    facade(m,walls[7],regular(walls[7],4),109)
    entrance(m,walls[1])
    stairs(m)
    roof(m)
    # Yard plant between the wings.
    m.box(-8.3,8.1,BASE,7.2,3.9,2.6-BASE,UNIT,bottom=False)
    if m.detail:
        for i,w in enumerate(walls):
            gaps=[(0,w.length)] if i!=1 else [(0,mid-7.4),(mid+7.4,w.length)]
            for a,b in gaps:
                w.box((a+b)/2,SILL-.42,b-a,.2,.24,STONE,.05)
        for side in (-1,1):
            for i in range(6):
                shrub(m,21.7,side*(10+3.6*i),0,1.05+.2*(i%3),("55814f","668d53","47704a")[i%3],7)
