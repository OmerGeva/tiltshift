"""Hotel San José · Austin, Texas."""
from art import (
    along, ceramic, glass, leaf, lit, lit_stone, pavers, rectangle, scale, warm, water,
    window,
)
from details import cafe, hip, planter, shrub

PLACE = {'name': 'Hotel San José',
 'at': [-97.74985879, 30.25063657],
 'angle': -17.5,
 'group': 'attraction',
 'order': 98,
 'view': [11.73, 1.77, 3.03, 19.365, 43, -16.5],
 'detail': 67,
 'replace': [[26.19, 6.54, 3, 3],
             [0.41, 7.13, 3, 3],
             [11.28, 25.04, 3, 3],
             [2.32, -10.28, 3, 3],
             [24.18, -10.33, 3, 3],
             [-0.03, -19.08, 3, 3],
             [23.68, -17.54, 3, 3]],
 'anchor': [23.61, 6.2, 7.82],
 'clear': [[12, 3.7, 46.17, 51.74], [-5.7, -23.91, 8.2, 8.3], [34.3, -5.04, 3.6, 16.82]]}


def canopy(m,face,s,z,w,d,trim,soffit, *, posts=True):
    """A lit overhang with an edge beam and optional streetfront posts."""
    face.box(s,z,w,d,.31,trim,d/2,top=soffit)
    if posts:
        for side in (-1,1):
            u=s+(w/2-.27)*side
            x,y=face.xy(u,d-.28)
            m.column(x,y,-.54,.135,z+.54,trim,6)
            if m.detail:
                m.column(x,y,-.54,.21,1.56,trim,8)
    if m.detail:
        n=max(1,round(w/3))
        for j in range(n):
            u=s+w*((j+.5)/n-.5)
            x,y=face.xy(u,d*.57)
            m.light(x,y,z-.23,min(6,d*1.9),"ffbd76",True)


def festoon(m,a,b,sag=.47,n=12,tint="ffe0a3"):
    """A slight catenary with individual bulbs on the near mesh."""
    def point(i):
        x,y,z=along(a,b,i/n)
        return x,y,z-sag*4*(i/n)*(1-i/n)
    if m.detail:
        for i in range(n):
            x,y,z=point(i)
            m.wire((x,y,z),point(i+1),.025,"584337")
            m.box(x,y,z-.164,.118,.118,.15,lit(tint))
            if i%5==2:
                m.light(x,y,z-.15,3.1,tint,True)


def build(m):
    plaster=lit_stone("e8dfc6")
    sand="d8caad"
    oak="845c3f"
    tile=ceramic("a55537")
    ridge="d8784c"
    frame="55594b"
    olive="677453"
    glasswork=warm("556159")
    ivy=leaf("5f7941")
    # A series of low courtyard bungalows. Most rooms face a sheltered path.
    def house(x,y,w,d,z,h,j,n,*,levels=1,vines=False,porch=False):
        plan=rectangle(x,y,w,d)
        eave=z+h*levels
        m.prism(plan,z-2.81,eave,plaster,cap=sand)
        rise=min(1.86,min(w,d)*.219)
        claywork=tile if j%2==0 else ceramic("b7613c")
        hip(m,x,y,eave,w+.61,d+.61,rise,claywork)
        if m.detail:
            # Splayed tile ridges and flues.
            if w>d:
                for sign in (-1,1):
                    for edge in (-1,1):
                        m.wire((x+sign*(w-d)/2,y,eave+rise+.041),(x+sign*(w+.61)/2,y+edge*(d+.61)/2,eave),.097,ridge)
            else:
                for sign in (-1,1):
                    for edge in (-1,1):
                        m.wire((x,y+sign*(d-w)/2,eave+rise+.041),(x+edge*(w+.61)/2,y+sign*(d+.61)/2,eave),.097,ridge)
            if w>11:
                m.box(x-w*.36,y-d*.18,eave+.11,.83,.79,rise+.21,plaster)
                m.box(x-w*.36,y-d*.18,eave+rise+.32,.98,.9,.16,ridge)
        if w>d:
            m.box(x,y,eave+min(1.86,d*.219)-.07,w-d+.21,.21,.19,ridge)
        else:
            m.box(x,y,eave+min(1.86,w*.219)-.07,.21,d-w+.21,.19,ridge)
        for k,f in enumerate(m.walls(plan)):
            if k!=j:
                if f.length>4.21 and m.detail:
                    for t in range(levels):
                        f.row(round(f.length/3.65),z+t*h+1.04,1.22,1.21,glass("576457"))
                continue
            pitch=f.length/n
            for t in range(levels):
                low=z+t*h
                if porch:
                    f.box(f.length/2,low+.04,f.length,1.41,.17,oak,.7)
                    f.box(f.length/2,low+h-.31,f.length+.32,1.64,.21,oak,.79,top=tile)
                    if t:
                        f.box(f.length/2,low+1.18,f.length,.12,.15,frame,1.36)
                for i in range(n):
                    s=(i+.5)*pitch
                    f.panel(s-.81,low+.23,.98,2.27,olive,.09)
                    f.panel(s+.71,low+.84,1.15,1.44,glasswork if (i+t)%3 else glass("4e6257"),.076)
                    if porch:
                        f.box(s-pitch*.49,low+.11,.13,.13,h-.19,oak,1.31)
                    if m.detail:
                        f.panel(s+.71,low+.84,.08,1.44,frame,.14)
                        f.box(s+.71,low+.76,1.28,.21,.08,oak,.13)
                        f.box(s-.81,low+2.48,1.19,.16,.08,oak,.14)
                        if porch and t:
                            for a in range(6):
                                f.box(s+pitch*(a/6-.43),low+.17,.043,.08,.99,frame,1.32)
                        if not t and vines:
                            q=s+pitch*.42
                            f.panel(q,low+.12,.85,h-.24,ivy,.14)
                            f.panel(q-.41,low+h-.72,1.3,.56,leaf("79984f"),.18)
                            f.panel(q+.31,low+h-.97,.74,.76,ivy,.21)
            for i in range(0,n,2):
                m.light(*f.xy(pitch*(i+.48),1.17),z+2.36,4.87,"ffca8e",True)
    house(11.63,25.18,41.29,6.86,-1.24,3.41,0,10,levels=2,porch=True,vines=True)
    house(-.6,7.11,16.91,18.02,.17,2.99,1,4,levels=2,vines=True,porch=True)
    house(2.37,-10.38,22.37,6.46,.37,3.12,2,5,vines=True)
    house(24.39,-10.36,16.63,6.41,.37,3.12,2,4,vines=True)
    house(2.39,-17.51,22.24,5.67,.94,3.11,0,5,porch=True)
    house(24.21,-17.61,15.49,5.81,.94,3.17,0,4,porch=True)
    house(-5.71,-23.73,6.24,6.74,1.21,2.99,1,1)
    # Entrance court, with a tiled lobby roof and recessed arches.
    house(27.18,5.88,12.51,13.43,-.22,3.98,1,3,vines=True)
    m.box(18.61,8.64,-2.51,5.13,7.96,5.71,plaster)
    hip(m,18.61,8.64,3.2,5.83,8.49,1.26,tile)
    porch=m.wall((21,-.96),(33.44,-.96))
    for j in range(4):
        x=1.55+j*3.11
        porch.arch(x,-.09,2.29,3.16,plaster,.19)
        porch.arch(x,-.09,1.96,2.93,window("4a564b"),.24)
        m.light(21+x,-1.38,1.35,4.06,"ffce8a")
    canopy(m,porch,6.28,3.07,12.87,1.73,oak,tile,posts=True)
    # The small raised coping follows the notch in the north side of the survey pool.
    pool=[(10.34,-.81),(18.52,-1.21),(18.62,1.57),(15.67,1.61),
          (15.63,2.71),(13.21,2.73),(13.18,1.73),(10.32,1.76)]
    m.box(14.68,.96,-1.33,10.77,6.84,1.45,sand,top=pavers("d2c3a2"))
    m.prism(scale(pool,1.061,14.41,.4),.12,.31,"f2e5c7")
    m.cap(pool,.35,water("4fb6b6"))
    m.light(14.47,.77,1.42,5.77,"89efdd")
    for i in range(3):
        m.box(11.74+i*2.53,-1.88,.12,1.84,.62,.36,"ece0c7")
    # Decomposed granite and covered passages, kept close to the rolling terrain.
    with m.drape():
        for x,y,w,d in [(12.59,-4.49,44.22,4.07),(12.38,16.93,42.27,4.75),
                        (12.44,9.41,5.41,11.11),(14.86,-15.21,2.14,17.46)]:
            m.cap(rectangle(x,y,w,d),.18,pavers("d5c3a5"))
        for y,d in [(-14.63,13.68),(8.64,21.76)]:
            m.box(34.26,y,-.27,.38,d,2.37,plaster,top=sand)
            for k in range(round(d/3.16)):
                m.box(34.57,y-d/2+1.66+k*3.12,.04,.34,1.94,1.92,ivy)
        for x,y,h in [(-7.72,18.12,6.72),(2.6,17.56,5.72),(9.62,14.32,6.73),
                      (18.81,4.13,5.01),(31.68,17.43,7.25),(6.23,-4.43,4.37),
                      (20.55,-4.92,4.56),(-7.46,-4.63,6.34),(32.08,-23.37,6.75)]:
            m.tree(x,y,.19,h,"oak")
        for x,y,h in [(-10.3,6.61,7.52),(-9.47,-6,7.87),(11.09,3.83,3.76),
                      (24.23,14.68,4.93),(16.91,16.42,4.37),(25.13,-5.82,4.81),
                      (13.81,-22.43,5.43),(-.17,-21.52,4.89),(35.43,-16.39,5.78),
                      (32.87,-2.25,4.48),(0,29.57,7.2),(8.92,29.86,6.2)]:
            m.tree(x,y,.2,h,"oak")
        if m.detail:
            for i in range(13):
                for y in (-6.18,19.66):
                    x=-6.31+i*3.12
                    if 8<x<16 or x>22 and y<0:
                        continue
                    shrub(m,x,y,.17,.63+.16*(i%4),"557332" if i%2 else "73924c",6)
            for i in range(23):
                y=-19.72+i*1.74
                if -7<y<-2:
                    continue
                x=34.61
                r=.67+.16*(i%4)
                shrub(m,x,y,.12,r,"698044" if i%2 else "617c3c",6)
        for x,y in [(-3.27,-5.82),(10.43,8.41),(16.47,16.78),(28.64,14.65),(29.11,-6.03)]:
            if m.detail:
                planter(m,x,y,.21,.64,"99583e","658347","dc8350")
        if m.detail:
            for x,y in [(23,16.7),(27,16.64),(12.5,6.77),(12.5,11.44)]:
                cafe(m,x,y,.2,"e9cd9c",.32,olive)
    for x in (22.61,26.83,31.04,34.22):
        for y in (-6.17,-3.34):
            m.box(x,y,-.43,.15,.15,3.46,oak)
    for y in (-6.17,-3.34):
        m.box(28.41,y,2.87,11.93,.16,.21,oak)
    for i in range(17 if m.detail else 7):
        m.box(22.68+i*(.72 if m.detail else 1.92),-4.73,3.11,.21,3.37,.16,olive if i%3 else oak)
    festoon(m,(8,14,3.62),(29.84,12.21,3.21),.89,17)
    festoon(m,(7.36,-1.79,3.23),(22.61,-3.34,3.09),.57,13)
    m.column(34.74,-1.28,-1.23,.12,6.37,frame,7)
    m.box(34.74,-1.28,3.56,.41,3.38,1.58,"903c2d")
    for z in (3.56,5.08):
        m.box(34.74,-1.28,z,.46,3.46,.083,lit("ff6245"))
    m.light(35.19,-1.28,4.44,4.37,"ff5341",True)
