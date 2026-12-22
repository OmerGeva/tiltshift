"""The Brooklyn view. Factory facades on Washington north of Water Street.

NYC LPC report LP-2279, pp. 117–124, 145 and 185. Bay counts and the
shorter Gair extension follow the designation report. The upper residential
additions follow the later roof survey. Z here is relative to Water Street.
"""
from art import brick, glass, warm, setts, rectangle
from details import pediment, roundel, planter, bench
from lofts import loft, loading, canvas, escape, globe, IRON
from lettering import sign
from streetscape import hydrant, street_sign, cycle, car

PLACE = dict(name="Washington Street", group="street", order=22, at=[-73.98960603,40.70312496],
             angle=-2.26, view=[2.17,58.6,11.4,20.16,70,3.95], frame=456, anchor=[-7,22,22],
             replace=[[-20,42,24,65],[33,45,46,55]],
             clear=[[1.5,43,18,65]],detail=195)
RED=brick("b75c3f")
BROWN=brick("a95b49")
IRONWORKS=brick("ab4f3e")
ROOF="b2aa9d"
LINTEL=brick("bf6345")
PIER="65382e"


def mill(w,n,stories,bottom,top,paint,style='',front=True):
    m=w.model
    pitch=w.length/n
    opening=min(2.4,pitch*(.71 if style=='gair' else .62))
    step=(top-bottom-.39)/stories
    w.box(w.length*.5,top-.15,w.length+.52,.62,.32,IRON,.24)
    if not m.detail or not front:
        for i in range(stories):
            w.row(n,bottom+i*step+.37,step*.71,opening,glass("565b62"))
        return step
    w.box(w.length*.5,top-.49,w.length+.28,.28,.34,paint,.11)
    w.box(w.length*.5,bottom-.3,w.length,.31,.14,"c39b7f")
    for bay in range(n+1):
        s=bay*pitch
        width=pitch-opening-.12
        w.box(s,bottom-1.25,width,.18,top-bottom+.9,paint,.117)
        w.box(s,top-.7,.192,.53,.59,IRON,.183)
        for i in range(1,stories):
            at=bottom+i*step-.54
            if style=='gair':
                w.panel(s,at,.171,.23,PIER,.224)
                w.panel(s,at+.09,.284,.047,PIER,.233)
    for i in range(stories):
        z=bottom+i*step
        if (style=='gair' and i%2) or (style=='tubal' and i==4) or (style=='plymouth' and i in (1,5)):
            w.box(w.length*.5,z-.1,w.length+.17,.22,.118,
                  "d9ac85" if style!='gair' else "cc7250",.141)
        for j in range(n):
            s=pitch*(j+.5)
            if i==0:
                w.panel(s,bottom-1.7,opening*.98,1.12,glass("403e40"),.057)
            if i==0 and ((style=='gair' and j==5) or (style=='tubal' and j==7) or
                         (style=='plymouth' and j in (6,7))):
                w.panel(s,bottom-1.66,opening,step+1.14,IRON,.09)
                for side in (-1,1):
                    w.panel(s+side*.215*opening,bottom-1.43,opening*.38,2.31,warm("353e44"),.132)
                continue
            on=(i*37+j*71+n)%13 in (0,1,7,11)
            loft(w,s,z+.247,opening,step*.694,on,
                 divisions=3 if style=='gair' else 2,arch=LINTEL)
    return step


def gairow(m):
    a,b,c,d,e,f=[(-33.14,15.61),(-7.11,15.78),(-7.43,63.44),
                 (-30.15,63.29),(-29.92,28.96),(-33.23,28.93)]
    m.prism([a,b,c,d,e,f],-2.48,24.15,RED,ROOF)
    washington=m.wall(b,c)
    water=m.wall(a,b)
    mill(washington,15,6,1.34,24.15,RED,'gair')
    mill(water,8,6,1.34,24.15,RED,'gair')
    mill(m.wall(d,e),9,6,1.34,24.15,RED,front=False)
    # Rear wing and setback penthouses, elevator and mechanical stack.
    m.box(-20.09,40.89,24.15,15.72,40.65,3.51,BROWN,top=ROOF)
    m.box(-21.97,42.9,27.66,10.87,14.7,2.77,IRON,top=ROOF)
    m.box(-20.8,29.1,27.66,7.18,7.85,3.62,IRON,top=ROOF)
    m.box(-21.12,46.35,30.43,8.49,8.07,2.36,"938c88",top=ROOF)
    m.box(-31.62,17.56,23.96,3.12,4.3,6.06,RED,top=ROOF)
    a1,b1=(-40.03,75.8),(-7.51,76.05)
    m.prism([d,c,b1,a1,(-39.98,67.51),(-43.21,67.49),(-43.18,63.2)],
            -2.84,15.84,BROWN,ROOF)
    mill(m.wall(c,b1),5,4,1.34,15.84,BROWN,'gair')
    mill(m.wall(b1,a1),7,4,1.34,15.84,BROWN,'gair')
    m.box(-19.04,69.3,15.84,23.41,5.06,1.74,BROWN,top=ROOF)
    if not m.detail:return
    crest=5*washington.length/15
    washington.box(crest,24.29,7.37,.66,1.16,IRON,.08)
    pediment(washington,crest,25.47,7.68,1.25,IRON,"97856e")
    sign(washington,"ROBERT GAIR BUILDING",crest,24.6,.48,"ffdb93",.48,6.79,.064)
    roundel(water,1.52,27.21,1.076,glass("2c3b40"),"c0694f",.18,.192)
    for i in (0.22,4,7,14.9):
        globe(washington,i*washington.length/15,3.09)
    globe(water,water.length-.38,3.09)
    canvas(washington,5.5*washington.length/15,2.87,3.04,3.26,"713f41")
    for y in (21,40.93,62.91):
        m.box(-20.04,y,24.12,15.5,.074,1.03,IRON)
    # Basement areaway, railings and slope of the entrance walk.
    with m.drape():
        for y in range(17,32):
            m.column(-5.37,y,.24,.037,1.055,"8d8881",5)
        for z in (.56,1.29):
            m.box(-5.37,24,z,.09,14.2,.066,"a29486")
        m.box(-5.78,33.21,.17,2.83,3.19,.39,"c3a48f")
        m.box(-5.6,33.21,.17,3.87,4.11,.22,"b8a18e")


def ironworks(m):
    a,b,c,d=(11.23,15.9),(29.26,16.02),(29.52,45.96),(11.03,45.84)
    m.prism([a,b,c,d],-2.26,26.09,IRONWORKS,ROOF)
    washington=m.wall(d,a)
    water=m.wall(a,b)
    step=mill(washington,10,6,1.03,26.09,IRONWORKS,'tubal')
    mill(water,6,6,1.03,26.09,IRONWORKS,'tubal')
    mill(m.wall(b,c),10,6,1.03,26.09,BROWN,front=False)
    m.box(23.35,42.7,26.08,7.67,4.17,4.87,IRONWORKS)
    m.box(28.69,17.4,25.94,1.37,1.47,5.56,BROWN)
    m.box(28.69,17.4,31.41,1.59,1.68,.36,PIER)
    if m.detail:
        floors=[.94+i*step for i in range(1,6)]
        escape(washington,12.08,4.99,floors)
        escape(water,8.86,5.04,floors)
        canvas(washington,22.45,3.86,2.16,1.74,"b83632")
        for i in range(9):
            washington.box(22.45,1.12-.18*i,2.16,.292,.22,"766760",.26+.273*i)
        for side in (-1,1):
            u=22.45+side*1.048
            m.beam(washington.pt(u,2.24,.16),washington.pt(u,.71,2.61),.042,IRON)
        for s in (2.73,20.88,23.95,29.61):
            globe(washington,s,3.17)
        loading(washington,2.06,3.09,3.71,2.58)


def plymouth(m):
    a,b,c,d=(11.03,45.84),(45.9,46.08),(45.8,76.4),(10.81,76.18)
    m.prism([a,b,c,d],-2.41,22.51,BROWN,ROOF)
    washington=m.wall(d,a)
    mill(washington,10,6,.31,22.51,BROWN,'plymouth')
    mill(m.wall(c,d),11,6,.31,22.51,BROWN,'plymouth')
    mill(m.wall(b,c),10,6,.31,22.51,BROWN,front=False)
    m.box(30.78,58.5,22.49,30.49,24.92,7.32,"73747a",top="c9c7be")
    m.box(29.85,59.59,29.81,25.71,10.27,2.47,"a9a5a0")
    m.box(30.44,59.6,32.24,16.16,8.6,3.45,"73747a")
    m.box(29.73,58.4,35.66,7.03,5.81,2.9,"b1aba6")
    m.prism([b,(59.94,46.16),(59.0,52.9),(48.07,76.42),c],-1.84,9.16,BROWN,ROOF)
    for x,y,w,h in [(33.72,30.4,8.62,3.1),(33.72,21.3,8.62,6.14),
                    (44.45,31.28,10,3.95),(49.37,21.7,6.3,12.45)]:
        m.box(x,y,-1.91,w,h,9.11,BROWN)
    # Contemporary infill between the ironworks and the bridge exit.
    m.box(49.12,30.24,-2.31,20.26,28.36,39.66,"988076",top="c6bcb5")
    m.box(47.72,27.08,37.34,10.11,18.01,5.74,"96867e",top=ROOF)
    for a,b,n in [((39,16.06),(59.25,16.06),7),((59.25,44.42),(39,44.42),7),
                  ((59.25,16.06),(59.25,44.42),9),((39,44.42),(39,16.06),9)]:
        w=m.wall(a,b)
        for i in range(10):
            w.row(n,.02+3.63*i,2.41,1.81,glass("586d7d"))
    if not m.detail:return
    loading(washington,21.18,3.53,6.19,3.74)
    sign(washington,"WASHINGTON",21.18,3.62,.18,"eddbb7",3.786,2.31)
    for i in (2,9,17.99,24.2):
        globe(washington,i,3.09)
    for edge in m.walls(rectangle(30.78,58.5,30.49,24.92)):
        for z in (23.03,26.52):
            edge.row(int(edge.length/3),z,2.58,2.39,glass("4e6570"))
    with m.drape():
        for x,y in [(8.62,51.82),(8.62,58.32),(8.99,42.26),(-4.8,35.82),
                    (-5,61),(-5,55),(-4.61,28.32)]:
            planter(m,x,y,.24,.49,"705f5b","6d983b")


def street(m):
    with m.drape():
        m.cap([(-3.57,-59.15),(5.72,-59.24),(6.12,1.61),(-3.1,1.61)],.191,setts("948f8f"))
        m.cap([(-2.88,14.16),(6.63,14.16),(6.75,75.41),(-2.51,75.39)],.19,setts("958e88"))
        if not m.detail:return
        for y in (16.1,26.26,36.49,46.7,56.9,67.1,74.9):
            x=-2.86+.006*(y-14.1)
            for t in (x-.1,6.76):
                m.box(t,y,.193,.31,1.15,.06,"817672")
        for y in (20.34,46.24,64.9):
            m.column(1.18,y,.19,.26,.024,"645e60",11)
        street_sign(m,-3.71,12.86,.22,"WATER ST","WASHINGTON ST")
        hydrant(m,-3.55,18.13)
        hydrant(m,7.52,59.01)
        for x,y,tint in ((8.4,32.5,"5c8bba"),(7.95,34.4,"9b4146"),(-3.97,54.8,"ce7221")):
            cycle(m,x,y,.24,1.74,tint)
        car(m,5.5,28.13,.2,.01,"536476",wagon=True)
        car(m,5.59,36.36,.2,-.042,"e2dcd3")
        car(m,-1.58,50.83,.2,3.12,"68808c")
        car(m,-1.45,60.32,.2,3.14,"733f47",wagon=True)
        car(m,5.59,65.17,.2,0,"f6b638",taxi=True)
        for x,y in [(-4.73,45.63),(-4.74,39.72),(8.16,69.78)]:
            bench(m,x,y,.24,2.02,1.57)
        for x,y,h in ((-4.91,50.32,7.19),(-5.27,69.05,7.22),(8.3,72.58,7.1)):
            m.tree(x,y,.18,h,'honey locust')
        for x,y in ((7.5,15.8),(-3.47,13.2),(-3.18,27.5),(7.4,40.68),(-3.16,48.67),
                    (7.6,54.86),(-3.32,67.89),(7.47,73)):
            m.column(x,y,.19,.139,.77,IRON,7,.108)
            m.column(x,y,.93,.124,.053,"cab58f",7)


def build(m):
    gairow(m)
    ironworks(m)
    plymouth(m)
    street(m)
