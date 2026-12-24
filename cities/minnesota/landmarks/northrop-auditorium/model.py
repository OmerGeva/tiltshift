"""Northrop Auditorium · University of Minnesota, Minneapolis.

Local frame: x east and y north of the hall axis, z above 258.2 m survey ground.
Massing comes from the USGS survey. Bay rhythm and dressings are by eye.
"""
from math import cos, sin, tau
from art import ashlar, brick, clear_glass, glass, lit, lit_stone, metal, warm
from details import lamp, shrub

PLACE=dict(name='Northrop Auditorium',at=[-93.23536912, 44.97644756],angle=0,group="attraction",
           view=[2,-6,13,18.05,56,-32],detail=60,replace=[],anchor=[0,-34,38])

BRICK=brick("a18470")
DEEP=brick("8b7060")
STONE=ashlar("d8cdb8")
PALE=lit_stone("e4dac6")
TRIM="e2d8c4"
ROOF="5d5f66"
DECK="a19d96"
MEMBRANE="d3d2cd"
PANE=glass("33424c")
ROOM=warm("e8b46c")
TEAL=metal("6f9690")
WOOD="9a5c33"
BASE=-2.2
# Occupied offices as (bay, floor), west then east.
LIT=({(0,1),(2,2),(3,0),(5,1),(6,2),(8,0),(9,2)},{(1,0),(1,2),(4,1),(5,2),(7,0),(8,1)})


def body(m,x0,x1,y0,y1,z,top,paint,cap=DECK):
    m.box((x0+x1)/2,(y0+y1)/2,z,x1-x0,y1-y0,top-z,paint,top=cap,bottom=False)


def parapet(m,x0,x1,y0,y1,z,top,paint,coping=TRIM,t=.45):
    """A hollow upstand, so the roof reads as recessed from above."""
    ring=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    well=[(x0+t,y0+t),(x1-t,y0+t),(x1-t,y1-t),(x0+t,y1-t)]
    m.prism(ring,z,top,paint,cap=False)
    m.prism(well[::-1],z,top,paint,cap=False)
    m.cap(ring,top,coping,holes=[well[::-1]])


def band(w,z,h,depth,paint,over=0):
    w.box(w.length/2,z,w.length+2*over,depth,h,paint,out=depth/2-.02)


def entablature(w,over=0,step=1.6):
    """Architrave, dentils and cornice share one level around the old building."""
    band(w,15.2,1.65,.22,STONE,over*.2)
    band(w,17.35,.65,.95,PALE,over)
    if w.model.detail:
        n=round(w.length/step)
        for i in range(n):
            w.box((i+.5)*w.length/n,16.88,.48,.52,.47,TRIM,out=.25)


def opening(w,s,z,width,h,on,out=.05,frame=TRIM,cross=True):
    """The pane is the same at both scales, so occupied rooms stay put."""
    w.panel(s,z,width,h,ROOM if on else PANE,out)
    if w.model.detail:
        w.box(s,z-.2,width+.4,.3,.2,TRIM,out=out+.06)
        w.box(s,z,.12,.08,h,frame,out=out+.05)
        if cross:
            w.box(s,z+h*.52,width,.07,.1,frame,out=out+.045)


def gable(m,points,y0,y1,base,wall,roof):
    """Extrude a west-to-east roof line, keeping its two end walls."""
    for (a,p),(b,q) in zip(points,points[1:]):
        m.quad((a,y0,p),(b,y0,q),(b,y1,q),(a,y1,p),roof)
        m.quad((a,y0,base),(b,y0,base),(b,y0,q),(a,y0,p),wall)
        m.quad((b,y1,base),(a,y1,base),(a,y1,p),(b,y1,q),wall)
    for (x,z),side in ((points[0],-1),(points[-1],1)):
        a,b=((x,y0),(x,y1)) if side>0 else ((x,y1),(x,y0))
        m.quad((*a,base),(*b,base),(*b,z),(*a,z),wall)


def hall(m):
    # Solid lower mass closes the slots beside the portico and stage.
    body(m,-24,24,-32,24,BASE,17,STONE)
    for a,b in ((-24,-21.98),(19.98,24)):
        body(m,a,b,23.98,28,BASE,17.7,BRICK)
    gable(m,[(-24,28.9),(-20,28.9),(0,36.3),(20,28.9),(24,28.9)],-30.7,24,17,BRICK,ROOF)
    # The street gable stands proud of the roof and has square shoulders.
    outline=[(-24,30.1),(-22.4,30.1),(-22.4,31),(-18,31),(0,36.9),(18,31),(22.4,31),(22.4,30.1),(24,30.1)]
    for (a,p),(b,q) in zip(outline,outline[1:]):
        if a==b:
            lo,hi=min(p,q),max(p,q)
            y=(-30.7,-32) if a<0 else (-32,-30.7)
            m.quad((a,y[0],lo),(a,y[1],lo),(a,y[1],hi),(a,y[0],hi),BRICK)
            continue
        m.quad((a,-32,17),(b,-32,17),(b,-32,q),(a,-32,p),BRICK)
        m.quad((b,-30.7,17),(a,-30.7,17),(a,-30.7,p),(b,-30.7,q),BRICK)
        m.quad((a,-32.15,p+.04),(b,-32.15,q+.04),(b,-30.6,q+.04),(a,-30.6,p+.04),TRIM)
        m.quad((a,-32.15,p-.24),(b,-32.15,q-.24),(b,-32.15,q+.04),(a,-32.15,p+.04),TRIM)
    for x in (-24,24):
        y=(-30.7,-32) if x<0 else (-32,-30.7)
        m.quad((x,y[0],17),(x,y[1],17),(x,y[1],30.1),(x,y[0],30.1),BRICK)
    # Limestone string course, level on the shoulders and raking below the ridge.
    course=[(-24,28.35),(-18,28.35),(0,34.25),(18,28.35),(24,28.35)]
    for (a,p),(b,q) in zip(course,course[1:]):
        m.quad((a,-32.28,p),(b,-32.28,q),(b,-32.28,q+.62),(a,-32.28,p+.62),PALE)
        m.quad((a,-32.28,p+.62),(b,-32.28,q+.62),(b,-32,q+.62),(a,-32,p+.62),TRIM)
        if m.detail:
            m.quad((a,-32,p),(b,-32,q),(b,-32.28,q),(a,-32.28,p),DEEP)
    south=m.wall((-24,-32),(24,-32))
    for i in (-1,0,1):
        south.panel(24+i*1.35,23.1,.95,1.65,PANE,.06)
        if m.detail:
            south.box(24+i*1.35,22.9,1.15,.2,.2,TRIM,out=.08)
    if m.detail:
        # Corbelled brick bands inside the tympanum follow the rake.
        for sign in (-1,1):
            for x0,x1 in ((3,8.7),(9.5,15.2)):
                z=lambda x:33.1-(x*5.9/18)
                m.beam((sign*x0,-32.02,z(x0)),(sign*x1,-32.02,z(x1)),.13,DEEP,4)
    for side in (-1,1):
        x=side*24
        w=m.wall((x,-30.7),(x,24)) if side>0 else m.wall((x,24),(x,-30.7))
        band(w,27.6,.45,.22,PALE)
        band(w,28.72,.2,.3,TRIM)
    if m.detail:
        m.beam((0,-30.5,36.33),(0,24,36.33),.16,"777980",5)
    for x in (-19.2,19.2):
        m.box(x,-32.45,26.7,.7,.9,.8,TRIM)
        m.column(x,-32.75,27.4,.13,14.4,"e9e7de",6,.07)


def stage(m):
    gable(m,[(-22,26.7),(-17,26.7),(-1,32.5),(15,26.7),(20,26.7)],24,36,12,BRICK,ROOF)
    for side in (-1,1):
        a,b=(-10.4,-3) if side<0 else (1,8.4)
        z=lambda x:32.5-abs(x+1)*5.8/16+.12
        m.quad((a,27.2,z(a)),(b,27.2,z(b)),(b,33.2,z(b)),(a,33.2,z(a)),"b9c0c1")
        if m.detail:
            for y in (29.2,31.2):
                m.beam((a,y,z(a)+.04),(b,y,z(b)+.04),.07,"858c90",4)
    w=m.wall((20,36),(-22,36))
    band(w,25.7,.4,.2,PALE)


def addition(m):
    """The 2014 stage extension and its two lower corners."""
    red=brick("967a69")
    body(m,-20,20,36,44,BASE,15.8,red)
    parapet(m,-20,20,36,44,15.8,16.3,red)
    for x0,x1 in ((-32,-19.98),(19.98,32)):
        body(m,x0,x1,28,40,BASE,13.75,red)
        parapet(m,x0,x1,28,40,13.75,14.4,red)
    west=m.wall((-32,40),(-32,28))
    east=m.wall((32,28),(32,40))
    n1=m.wall((-20,40),(-32,40))
    n2=m.wall((32,40),(20,40))
    back=m.wall((20,44),(-20,44))
    for k,w in enumerate((west,east,n1,n2,back)):
        band(w,BASE,5.7,.16,STONE)
        if k<2:
            for i in range(3):
                s=2.2+i*3.75
                w.panel(s,4.3,2.1,8.5,"b7a68c",.05)
                for f,z in enumerate((4.4,9.0)):
                    opening(w,s,z,1.86,3.0,(i*2+f+k)%5==1,.08,"55564f",False)


def side(m,sign):
    """Office wings, corner pavilions and the tall blind attic."""
    x0,x1=(-32.5,-23.98) if sign<0 else (23.98,32.5)
    body(m,x0,x1,-24.02,16.02,BASE,24.3,BRICK)
    parapet(m,x0,x1,-24.02,16.02,24.3,25.2,BRICK)
    # Pale service roof beside the hall, with low plant.
    cx=sign*27.6
    m.box(cx,-3,24.3,5.6,33,.12,MEMBRANE,bottom=False)
    for i,(y,d,h) in enumerate(((-15,5,.75),(-7,6.4,.6),(1.5,4.6,.8),(9,4,.6))):
        m.box(cx+sign*(.5 if i%2 else -.4),y,24.42,3.3,d,h,"b9bcb9",bottom=False)
        if m.detail:
            for j in (-1,1):
                m.column(cx+sign*(.5 if i%2 else -.4),y+j*d*.24,24.42+h,.6,.1,"6d7475",9)
    w=m.wall((x1,-24),(x1,16)) if sign>0 else m.wall((x0,16),(x0,-24))
    band(w,BASE,6.15,.2,STONE)
    entablature(w)
    band(w,23.75,.42,.24,PALE)
    n=10
    for i in range(n):
        s=2+i*4
        for f,z in enumerate((4.75,8.25,11.75)):
            opening(w,s,z,2.2,2.55,(i,f) in LIT[sign>0])
            if m.detail and f:
                w.panel(s,z-.8,2.1,.55,DEEP,.04)
    for i in range(n+1):
        s=min(max(i*4,.65),39.35)
        w.box(s,3.95,1.3,.34,10.6,BRICK,out=.13)
        w.box(s,14.55,1.42,.4,.65,TRIM,out=.15)
        w.box(s,18,1.1,.3,5.2,BRICK,out=.12)
        if m.detail:
            w.box(s,22.35,1.16,.36,.34,TRIM,out=.13)
            w.box(s,18.9,1.16,.36,.28,TRIM,out=.13)
    # Limestone corner pavilions.
    for k,(y0,y1) in enumerate(((-32,-24),(16,28))):
        a,b=(-34,-23.96) if sign<0 else (23.96,34)
        body(m,a,b,y0,y1,BASE,18.0 if k else 18.8,STONE)
        parapet(m,a+.5*(sign<0),b-.5*(sign>0),y0+(.0 if k else .5),y1-(.5 if k else 0),17.95,19.4,BRICK)
        out=m.wall((b,y0),(b,y1)) if sign>0 else m.wall((a,y1),(a,y0))
        entablature(out,.9,1.2)
        far=(m.wall((b,y1),(a,y1)) if k else m.wall((a,y0),(b,y0)))
        entablature(far,0,1.2)
        # Broad stair-hall window in a bronze-green frame.
        s=out.length*(.5 if not k else (.66 if sign<0 else .34))
        out.panel(s,2.9,4.0,11.8,TEAL,.05)
        for f,z in enumerate((3.2,7.2,11.1)):
            for j in (-1,0,1):
                out.panel(s+j*1.18,z,1.02,3.2,ROOM if (f*2+j+k+(sign>0))%5==1 else PANE,.09)
        if k:
            out.panel(out.length*(.2 if sign<0 else .8),3.4,1.5,11.4,BRICK,.05)
        else:
            t=(lambda v:v) if sign<0 else (lambda v:far.length-v)
            far.panel(t(3.25),2.9,2.5,11.9,BRICK,.05)
            far.panel(t(8.0),2.9,2.7,11.9,BRICK,.05)
            for f,z in enumerate((4.3,8.0,11.5)):
                opening(far,t(8.0),z,1.25,1.95,f==1 and sign>0,.09)
        if m.detail:
            # Rusticated joints: a few shallow courses, not a drawn texture.
            for z in range(3,15,2):
                for e in (.55,out.length-.55):
                    out.box(e,z,1.1,.14,1.72,PALE,out=.05)


def portico(m):
    floor=3.4
    # Limestone pylons tie the colonnade to the brick hall.
    for sign in (-1,1):
        a,b=(-22,-17.6) if sign<0 else (17.6,22)
        body(m,a,b,-36,-31.9,-.5,22.1,STONE)
        w=m.wall((a,-36),(b,-36))
        s=1.55 if sign<0 else 2.85
        w.panel(s,4.4,1.6,10.2,BRICK,.05)
        w.panel(s,18.8,1.6,2.5,BRICK,.05)
        entablature(w,.1,1)
        r=m.wall((b,-36),(b,-32)) if sign>0 else m.wall((a,-32),(a,-36))
        entablature(r,0,1)
    # Porch floor, inner wall and the upper block over the columns.
    body(m,-18.5,18.5,-38,-31.95,-.5,floor,STONE,"cfc5b2")
    body(m,-17.65,17.65,-33.7,-31.9,floor,14.6,STONE)
    m.box(0,-34.95,14.6,37,6.1,3.4,STONE,top=False)
    m.box(0,-34.75,18,36.4,5.5,2.9,STONE,top=DECK,bottom=False)
    parapet(m,-18.2,18.2,-37.5,-32,20.9,22.8,STONE,t=.8)
    front=m.wall((-18.5,-38),(18.5,-38))
    band(front,17.35,.65,.95,PALE,.9)
    band(front,15.85,.18,.14,TRIM)
    for a,b in (((18.5,-38),(18.5,-36)),((-18.5,-36),(-18.5,-38))):
        r=m.wall(a,b)
        band(r,17.35,.65,.95,PALE)
    if m.detail:
        for i in range(38):
            front.box((i+.5)*37/38,16.88,.48,.52,.47,TRIM,out=.25)
        upper=m.wall((-18.2,-37.5),(18.2,-37.5))
        band(upper,18,.35,.2,TRIM)
        band(upper,21.6,.26,.24,TRIM)
        upper.panel(18.2,18.75,30,2.5,"e0d5c2",.03)
    # Ten Ionic columns, nine doors and tall lobby windows.
    pitch=3.78
    n=14 if m.detail else 8
    for i in range(10):
        x=(i-4.5)*pitch
        y=-36.95
        m.column(x,y,floor+.42,.79,10.1,PALE,n,.67,cap=False)
        if m.detail:
            m.box(x,y,floor,1.95,1.9,.2,TRIM,bottom=False)
            m.column(x,y,floor+.2,.95,.24,TRIM,n,.84)
            for sign in (-1,1):
                # Plain scroll drums at each side of the capital.
                m.beam((x+sign*.72,y-.83,13.98),(x+sign*.72,y+.83,13.98),.34,TRIM,9)
                for j in range(9):
                    p=[(x+sign*.72+.34*cos(-tau*(j+d)/9),y-.835,13.98+.34*sin(-tau*(j+d)/9)) for d in (0,1)]
                    m.tri((x+sign*.72,y-.835,13.98),p[1],p[0],TRIM)
        m.box(x,y,13.9 if not m.detail else 14.2,1.9,1.8,.42 if m.detail else .72,TRIM)
    inner=m.wall((-17.65,-33.7),(17.65,-33.7))
    for i in range(9):
        s=17.65+(i-4)*pitch
        inner.panel(s,8.2,2.35,5.7,ROOM if i in (2,6) else PANE,.05)
        inner.panel(s,floor,1.9,2.75,WOOD,.06)
        inner.box(s,7.5,2.6,.5,.2,TRIM,out=.25)
        if m.detail:
            inner.box(s,6.35,2.5,.35,.3,TRIM,out=.15)
            inner.box(s,8.5,2.5,.07,.08,TEAL,out=.42)
            for j in range(7):
                inner.box(s-1.2+j*.4,7.7,.055,.055,.85,TEAL,out=.42)
            for j in (-1,0,1):
                inner.box(s+j*.59,8.2,.07,.07,5.7,"4d625f",out=.08)
            for z in (9.9,12.0):
                inner.box(s,z,2.35,.07,.09,"4d625f",out=.08)
            inner.box(s,floor,.06,.06,2.75,"5c3520",out=.08)
            for j in (-1,1):
                for z in (3.75,5.0):
                    inner.panel(s+j*.46,z,.55,.9,"b57644",.085)
    for i in (0,2,4,6,8):
        m.light((i-4)*pitch,-35.3,7,7,"ffc889")
    # Broad stairs descend onto the existing raised plaza.
    count=9 if m.detail else 3
    for i in range(count):
        drop=(i+1)*1.72/(count+1)
        m.box(0,-38-(i+.5)*5/count,-.2,34.4,5/count,floor-drop+.2,"cfc6b5",bottom=False)
    for sign in (-1,1):
        m.box(sign*18.2,-40.6,-.2,2,5.2,3.5,STONE,top=TRIM,bottom=False)
        lamp(m,sign*18.2,-41.8,3.3,3.45,"30383a")
        if m.detail:
            for x in (sign*3.78,sign*11.34):
                m.beam((x,-38.3,4.25),(x,-42.9,2.75),.05,"3b4344",5)
                for t in (.05,.5,.95):
                    y=-38.3-4.6*t
                    m.box(x,y,1.7,.07,.07,2.53-1.5*t,"3b4344",top=False,bottom=False)


def east_canopy(m):
    """The surveyed hipped glass drop-off canopy, with its enclosed lobby."""
    x0,x1,y0,y1=38,50,-22,14
    a,b=(44,-17.4,7.1),(44,9.4,7.1)
    e=4.95
    sheet=glass("587a7d")
    p,q,r,s=(x0,y0,e),(x1,y0,e),(x1,y1,e),(x0,y1,e)
    m.tri(p,q,a,sheet); m.quad(q,r,b,a,sheet); m.tri(r,s,b,sheet); m.quad(s,p,a,b,sheet)
    for u,v in ((p,q),(q,r),(r,s),(s,p)):
        c=((u[0]+v[0])/2,(u[1]+v[1])/2)
        m.box(*c,4.4,abs(u[0]-v[0]) or .35,abs(u[1]-v[1])+.35 if u[0]==v[0] else .35,.5,TEAL)
    for u,v in ((a,b),(p,a),(q,a),(r,b),(s,b)):
        m.beam(u,v,.1,"c4cfcd",4)
    for i in range(1,14 if m.detail else 4):
        y=a[1]+(b[1]-a[1])*i/(14 if m.detail else 4)
        for x in (x0,x1):
            m.beam((x,y,e+.03),(44,y,7.13),.06,"c4cfcd",4)
    if m.detail:
        for k in (.36,.7):
            for x in (x0,x1):
                m.beam((x+(44-x)*k,y0+4.6*k,e+2.15*k+.04),(x+(44-x)*k,y1-4.6*k,e+2.15*k+.04),.045,"c4cfcd",4)
    for i in range(6):
        y=y0+1+i*(y1-y0-2)/5
        for x in (x0+.8,x1-.8):
            m.box(x,y,-1,.8,.8,5.4,STONE,top=False,bottom=False)
    m.box(35.3,-5,3.9,5.7,18,.6,STONE,top=DECK)
    m.box(41,8.6,-1,4.6,7.4,.95+.9,STONE,bottom=False)
    m.box(41,8.6,.85,4.4,7.2,2.9,clear_glass("7fa3a5"),top=False,bottom=False)
    w=m.wall((32.5,-24),(32.5,16))
    for i in range(5):
        w.panel(19-6.4+i*3.2,-.3,1.7,2.75,WOOD if i%2 else "493022",.24)
    for y in (-15,-4,7):
        m.light(44,y,3.8,8,"ffd19b")


def west_canopy(m):
    """Flat metal porch at the mall-side walk, serving four timber doors."""
    m.box(-35.7,-3,2.75,6.4,14.6,.38,"4b5355",top="555c5f")
    for y in (-9.6,-5.2,-.8,3.6):
        m.column(-38.4,y,-1.5,.11,4.25,"697376",6,cap=False)
    w=m.wall((-32.5,16),(-32.5,-24))
    for i in range(4):
        w.panel(19-5.1+i*3.4,-.6,1.7,2.7,lit("c98545") if i in (1,2) else WOOD,.24)
        if m.detail:
            w.box(19-5.1+i*3.4,-.6,.07,.07,2.7,"5c3520",out=.27)
    for y in (-7,1):
        m.light(-35.5,y,2.2,6,"ffd19b")


def build(m):
    hall(m)
    stage(m)
    addition(m)
    for sign in (-1,1):
        side(m,sign)
    portico(m)
    east_canopy(m)
    west_canopy(m)
    # Low foundation planting either side of the entrance stairs.
    if m.detail:
        with m.drape():
            for sign in (-1,1):
                for i in range(5):
                    shrub(m,sign*(24.8+i*2),-34.4,0,.72+.12*(i%2),("5d7a45","708a4c")[i%2],7)
