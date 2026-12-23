"""Littlefield Home · Austin, Texas."""
from math import cos, pi, sin, sqrt, tan, tau
from art import ashlar, brick, circle, leaf, lit_stone, metal, rectangle, shingle, warm
from details import hip, sash, shrub

PLACE = {'name': 'Littlefield Home',
 'at': [-97.74076619, 30.2881227],
 'angle': -2.19,
 'group': 'attraction',
 'order': 77,
 'view': [1.21, -2.33, 8.1, 19.623, 51, -34.81],
 'detail': 67,
 'replace': [[0.23, -0.29, 3, 3]],
 'anchor': [-0.13, -10.39, 23.56]}


def fenestration(m, plan, z, top, floors, pitch, pane, trim, *, arch=False, sides=None,
                 width=.55, height=.61, lintel=False, cornice=True):
    """Regular punched openings, keeping sills and recessed lights at street scale."""
    rise=(top-z)/floors
    for index,wall in enumerate(m.walls(plan)):
        if sides is not None and index not in sides:
            continue
        n=max(1,round(wall.length/pitch))
        step=wall.length/n
        w=min(width*step,1.73*height*rise if arch else step-.1)
        for i in range(floors):
            level=z+(i+.45*(1-height))*rise
            for j in range(n):
                u=(j+.5)*step
                if m.detail and (arch is True or (arch and i in arch)):
                    wall.arch(u,level,w,rise*height,pane,.078,6)
                else:
                    wall.panel(u,level,w,rise*height,pane,.078)
                if m.detail and lintel:
                    wall.panel(u,level-.12,w+.36,.16,trim,.14)
                    wall.panel(u,level+.044,.092,height*rise-.16,trim,.17)
        if cornice:
            wall.box(wall.length/2,top-.45,wall.length+.62,.53,.45,trim,.16)


def fascia(m,plan,z,h,tint,out=.10):
    for face in m.walls(plan):
        face.panel(face.length/2,z,face.length,h,tint,out)


def pickets(m,wall,z,h,color,spacing=1.98,*,base=True,end=True):
    """Return rail, top rail and slim metal uprights."""
    wall.box(wall.length/2,z+h-.09,wall.length,.09,.105,color)
    if base:
        wall.box(wall.length/2,z+.18,wall.length,.064,.074,color)
    n=round(wall.length/spacing) if m.detail else 2
    # End shared runs with a single post at the junction.
    for j in range(max(n,1)+int(end)):
        wall.box(j*wall.length/max(n,1),z,.084,.084,h,color)


def flowerbed(m,x,y,z,rx,ry,bloom,seed=0,*,mulch="638644",curb="c8ad86"):
    """An oval bed with clusters of color raised above the leaf plane."""
    n=16 if m.detail else 9
    ring=[(x+rx*cos(i*tau/n),y+ry*sin(i*tau/n)) for i in range(n)]
    m.prism(ring,z-.21,z+.19,curb,mulch)
    if m.detail:
        for j in range(min(19,round(rx*ry*2)+2)):
            a=j*2.39996+seed
            r=.85*sqrt((j+1)/(min(19,round(rx*ry*2)+2)))
            u,v=x+r*rx*cos(a),y+r*ry*sin(a)
            w=.24+.16*abs(sin(a*3))
            m.dome(u,v,z+.16,w,.39,leaf(mulch),5,2)
            m.dome(u+w*.13,v,z+.45,w*.8,.22,bloom if j%3 else "ffd889",5,2)


def pinnacle(m,x,y,z,r,h,stone,cap):
    m.column(x,y,z,r,h*.4,stone,6,r*.82)
    m.column(x,y,z+h*.38,r*1.1,h*.07,cap,6)
    m.column(x,y,z+h*.45,r*.89,h*.55,cap,6,.027)
    if m.detail:
        m.column(x,y,z+h*.84,r*.4,.076,stone,6)
        m.column(x,y,z+h,r*.158,.22,cap,6)


def build(m):
    red=brick("a14935")
    sandstone=ashlar("b66849")
    tan=lit_stone("edba88")
    rim="f0cda3"
    iron=metal("454d48")
    slate=shingle("4b5660")
    tile=shingle("835e58")
    pane=warm("3e4545")
    # Interlocking hipped roofs and a polygonal northeast projection.
    for x,y,w,d,h,r in [(-.48,-1.19,17.53,19.94,10.75,4.49),(-5.47,9.57,12.03,10.53,10.68,3.57),
                        (-8.56,3.34,4.24,10.23,9.72,3.25),(7.78,.45,5.28,8.43,10.34,3.41)]:
        plan=rectangle(x,y,w,d)
        m.prism(plan,-1.81,h,red)
        for z in (1.22,5.68,h-.31):
            fascia(m,plan,z,.28,tan)
        m.box(x,y,h,w+.64,d+.72,.31,sandstone,top=tan)
        hip(m,x,y,h+.31,w+.78,d+.78,r,slate)
        fenestration(m,plan,1.49,h-.58,2,3.29,pane,tan,arch=(0,),lintel=True,cornice=False)
    upper=circle(8.27,7.87,3.41,8,pi/8)
    m.prism(upper,-.87,9.84,red,cap=tan)
    m.column(8.27,7.87,9.84,3.87,3.14,slate,8,.57,phase=pi/8)
    for f in m.walls(upper)[:5]:
        for z in (1.97,6.06):
            sash(f,f.length/2,z,1.13,2.62,pane,tan)
    for x,y in [(-6.25,-2.4),(2.35,4.1),(-5.83,9.91)]:
        m.box(x,y,9.59,1.38,1.06,5.71,red)
        m.box(x,y,14.88,1.56,1.24,.26,tan)
        m.box(x,y,15.29,1.67,1.31,.29,sandstone)
    # Stacked south and east verandas with slender iron columns.
    porch=[(-8.63,-14.33),(8.21,-14.33),(11.9,-10.78),(11.9,3.22),
           (8.23,3.22),(8.23,-11.11),(-8.63,-11.11)]
    m.prism(porch,-.91,1.39,sandstone,cap="d8b98f")
    for z in (5.81,9.89):
        m.prism(porch,z,z+.26,tan,cap=slate,bottom=True)
    for i,f in enumerate(m.walls(porch)[:3]):
        n=(5,2,4)[i]
        pitch=f.length/n
        for j in range(n+1):
            s=j*pitch
            if j==n and i<2:
                continue
            for z in (1.39,6.07):
                px,py=f.xy(s,-.26)
                m.column(px,py,z,.15,4.39 if z<5 else 3.82,iron,7)
                if m.detail:
                    m.column(px,py,z,.32,.67,sandstone,8)
                    m.column(px,py,z+3.49,.24,.27,tan,8)
                    for sign in (-1,1):
                        if j==0 and sign<0:
                            continue
                        m.wire(f.pt(s,z+2.97,-.26),f.pt(s+.83*sign,z+3.78,-.26),.064,iron)
        for z in (1.39,6.07):
            for j in range(n):
                if i==0 and j==2 and z<4:
                    continue
                rail=m.wall(f.xy(j*pitch,-.21),f.xy((j+1)*pitch,-.21))
                if m.detail:
                    pickets(m,rail,z,1.06,iron,.37,end=j==n-1 or (i==0 and j==1 and z<4))
                else:
                    rail.panel(pitch/2,z+.87,pitch,.18,iron)
    for k in range(8):
        m.box(-.19,-14.39-k*.41,-.63,4.72+k*.27,.51,1.96-.19*k,sandstone,top="e0bb9a")
    # Central square shaft and a glazed octagonal cupola below the crest.
    x,y=-.21,-10.48
    m.box(x,y,-.88,5.22,5.84,16.32,red)
    for i,f in enumerate(m.walls(rectangle(x,y,5.22,5.84))):
        s=f.length/2
        for z in (5.61,10.04,14.97):
            f.box(s,z,f.length+.58,.63,.33,tan)
        if i==0:
            f.arch(s,1.47,2.67,3.92,pane,.11)
            f.panel(s,1.47,2.39,2.72,"613a2a",.18)
            f.panel(s,1.47,.143,2.73,tan,.27)
        for j in (-1,1):
            for z in (6.44,10.79):
                sash(f,s+j*.91,z,1.13,3.32,pane,tan)
    m.box(x,y,15.44,6.17,6.48,.49,sandstone,top=tan)
    hip(m,x,y,15.93,6.26,6.59,1.84,slate)
    cup=circle(x,y,2.09,8,pi/8)
    m.prism(cup,16.66,19.32,red)
    for f in m.walls(cup):
        sash(f,f.length/2,17.04,1.1,1.96,pane,tan)
    m.column(x,y,19.29,2.38,.35,tan,8,phase=pi/8)
    m.dome(x,y,19.64,2.27,1.61,metal("535d60"),12,5)
    pinnacle(m,x,y,21.21,.39,1.83,iron,tan)
    # The smaller round turret sits to the right of the porch.
    x,y=7.43,-11.21
    tur=circle(x,y,2.55,12,pi/12)
    m.prism(tur,.27,12.25,red)
    for i,f in enumerate(m.walls(tur)):
        if i%2==0:
            for z in (1.84,6.34,10.38):
                sash(f,f.length/2,z,.77,2.95 if z<10 else 1.44,pane,tan)
    for z in (1.26,5.69,9.94,12.22):
        m.column(x,y,z,2.74,.29,tan,12,phase=pi/12)
    m.lathe(x,y,[(2.95,12.51),(2.23,13.77),(2.04,14.19),(.08,18.29)],slate,16)
    m.column(x,y,13.91,2.23,.4,tile,16,2)
    m.column(x,y,18.22,.081,1.17,tan,8)
    for x,y,z in [(-.2,-13.83,4.12),(8.18,-14,3.06),(11.71,-2.3,4.23),(-8,-14.47,3.12)]:
        m.light(x,y,z,4.32,"ffcf83",True)
    with m.drape():
        if m.detail:
            for x in (-6,6):
                flowerbed(m,x,-16.74,.18,2.55,1.08,"c95b56",x)
            for j in range(8):
                shrub(m,12.63,-8.43+j*1.42,.18,.82,"728c49")
