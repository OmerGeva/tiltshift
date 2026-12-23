"""Anthony and Louise Viaer Alumni Hall · Austin, Texas."""
from math import cos, sin, sqrt, tau
from art import ashlar, leaf, lit_stone, rectangle, standing_seam, warm
from details import hip, sash, shrub

PLACE = {'name': 'Anthony and Louise Viaer Alumni Hall',
 'at': [-97.72263819, 30.265315],
 'angle': -22.08,
 'group': 'attraction',
 'order': 64,
 'view': [0.46, 0, 6.54, 19.942, 56, -44.92],
 'detail': 67,
 'replace': [[0.6, -0.15, 3, 3]],
 'anchor': [1.72, 0, 17.92]}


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


def gable(m,x,y,z,w,d,rise,roof,wall,*,over=.32,across=True):
    """Pair of pitches and end walls on a rectangular plan."""
    def p(u,v,h):
        return (x+u,y+v,z+h) if across else (x-v,y+u,z+h)
    a,b=(w/2,d/2) if across else (d/2,w/2)
    for s in (-1,1):
        m.tri(p(a*s,-b,0),p(a*s,b,0),p(a*s,0,rise),wall)
        k=a+over
        d0=(b+over)*s
        m.quad(p(-k,0,rise),p(k,0,rise),p(k,d0,-over*rise/b),p(-k,d0,-over*rise/b),roof)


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


def build(m):
    plaster="e4dfcc"
    sill=lit_stone("fbf7e7")
    base=ashlar("cec4ae")
    metalroof=standing_seam("646e71")
    windowframe="fff8e8"
    pane=warm("405666")
    x,y=2.12,-.14
    w,d=12.62,23.45
    plan=rectangle(x,y,w,d)
    m.box(x,y,-2,w+.57,d+.49,5.51,base,top=sill)
    m.box(x,y,3.51,w,d,8.44,plaster)
    for side,f in enumerate(m.walls(plan)):
        n=4 if side%2==0 else 8
        step=f.length/n
        for j in range(n):
            u=step*(j+.5)
            if side==1 and j in (0,7):
                continue
            f.panel(u,.68,1.26,1.84,pane,.314)
            for z in (4.13,8.29):
                if m.detail:
                    sash(f,u,z,1.49,2.8,pane,windowframe,arched=False)
                    f.panel(u,z+2.14,1.51,.09,windowframe,.171)
                    f.panel(u,z+1.02,1.51,.08,windowframe,.171)
                else:
                    f.panel(u,z,1.49,2.8,pane,.11)
        for z in (3.33,6.97,11.09,11.68):
            f.box(f.length/2,z,f.length+.54,.52,.23,sill)
    m.box(x,y,11.93,w+1.83,d+1.86,.26,"d0c4ae")
    hip(m,x,y,12.19,w+1.96,d+1.98,3.62,metalroof)
    m.box(-6.36,0,-1.8,4.41,15.19,9.24,base)
    m.box(-6.46,0,7.44,5.17,15.74,.35,sill,top=metalroof)
    fenestration(m,rectangle(-6.36,0,4.41,15.19),.25,7.38,2,2.34,pane,sill,sides=(0,2,3))
    for sign in (-1,1):
        # Dressed chimney caps above the shallow roof.
        cy=sign*5.84
        m.box(-1.49,cy,10.28,1.55,1.29,6.11,plaster)
        m.box(-1.49,cy,16.3,1.82,1.59,.46,sill,top="656053")
        # Both campus entries are one level above the downhill grade.
        v=sign*9.08
        m.box(9.42,v,-1,2.67,4.37,4.43,base,top=sill)
        for j in range(15):
            m.box(10.91+j*.299,v,-.59,.37,3.95,4.02-.194*j,base,top=sill)
        for side in (-1,1):
            yy=v+side*1.94
            m.box(10.39,yy,3.43,.57,.57,3.85,plaster)
            m.box(10.39,yy,6.89,.76,.74,.37,sill)
            m.wire((10.69,yy,4.33),(15.32,yy,1.29),.076,"474648")
            for j in range(5):
                m.box(10.96+j*1.03,yy,3.33-.692*j,.087,.089,.91,"515054")
        m.box(9.7,v,7.26,3.65,5.02,.34,sill)
        gable(m,9.7,v,7.6,3.61,5.02,1.41,metalroof,plaster,over=.31)
        m.box(8.49,v,3.43,.16,2.12,3.09,"75503b")
        for j in (-1,1):
            m.box(8.59,v+j*.48,4.36,.03,.73,1.87,pane)
        m.light(9.21,v,5.24,4.1,"ffd589",True)
        if m.detail:
            with m.drape():
                for i in range(6):
                    shrub(m,8.96,sign*(.66+i*1.04),.39,.83,"63834b")
                flowerbed(m,12.42,sign*5.68,.16,2.62,1.04,"d48171",2+sign)
        m.light(-8.8,sign*6,2.7,4.5,"ffc588")
