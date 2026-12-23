"""Gregory Gymnasium · Austin, Texas."""
from art import ashlar, brick, clay, curtain, lit_stone, metal, pavers, rectangle, warm, water
from details import sash
from architecture import facade, mechanical

PLACE = {'name': 'Gregory Gymnasium',
 'at': [-97.73627881, 30.2839823],
 'angle': -5.07,
 'group': 'attraction',
 'order': 76,
 'view': [-2, 1.57, 10.28, 18.036, 51, 68.07],
 'detail': 67,
 'replace': [[-10.44, 2.79, 3, 3]],
 'anchor': [-18, 25, 28.64]}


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


def build(m):
    red=brick("b96542")
    tile=clay("bc5b3e")
    beige=ashlar("d8c3a0")
    cornice=lit_stone("eed8b7")
    pale="f6e6cb"
    pane=warm("384d58")
    dark=metal("3b5356")
    # Raised central monitor on the older exhibition hall.
    x,y=-24.95,25.04
    m.box(x,y,-2.2,61.62,46.53,18.01,red)
    gable(m,x,y,15.81,61.62,46.53,9.26,tile,red,over=.59)
    m.box(x,y,18.7,62.81,15.41,3.62,red)
    gable(m,x,y,22.32,62.81,15.41,3.16,tile,red,over=.43)
    for sign in (-1,1):
        f=m.wall((x+30.81*sign,y+23.28*sign),(x-30.81*sign,y+23.28*sign))
        for i in range(12):
            s=(i+.5)*5.135
            sash(f,s,4.24,2.91,8.29,pane,cornice)
            f.box(i*5.135+.24,1.27,.91,1.1,14.44,red,.22)
        f.box(30.81,14.97,62,.81,.56,cornice)
        f.box(30.81,.78,62,.74,1.79,beige)
    # West gable and the steps from Speedway.
    entry=m.wall((-55.78,48.32),(-55.78,1.76))
    for i in range(9):
        u=23.28+(i-4)*4.83
        if abs(i-4)>2:
            for z,h in ((2.82,4.71),(8.67,5.91)):
                sash(entry,u,z,2.21,h,pane,cornice)
        else:
            sash(entry,u,11.74,2.83,6.01,pane,cornice)
    for i in range(12):
        u=23.28+(i-5.5)*2.95
        entry.arch(u,17.98-.37*abs(u-23.28),1.53,1.74,"974c35",.12)
    m.box(-57.41,y,-1.93,3.94,25.23,13.46,red,top="a76242")
    port=m.wall((-59.41,y+12.62),(-59.41,y-12.62))
    for j in range(5):
        u=12.62+(j-2)*4.56
        port.arch(u,1.42,3.91,7.66,beige,.12)
        port.arch(u,1.47,3.21,7.21,pane,.29)
        port.box(u,1.49,.11,.22,5.75,cornice,.34)
        port.box(u,5.57,3.42,.27,.14,cornice,.31)
        if m.detail:
            m.light(*port.pt(u,4.84,.8),5.69,"ffdd9f")
    for z in (1.17,9.19,10.97):
        port.box(12.62,z,25.73,.63,.53,cornice)
    for j in range(10):
        m.box(-59.67-j*.49,y,-1.96,.56,25.31+j*.54,3.43-.193*j,beige,top="efdecb")
    for i in (-1,1):
        m.box(-56.13,y+i*14.17,-1.43,2.42,2.64,18.55,red)
        m.box(-56.13,y+i*14.17,16.88,2.84,2.99,.58,cornice)
    # Glass along the link to the southern recreation wing.
    facade(m,rectangle(-16.12,-1.67,77.36,7.44),-.97,16.04,curtain("527585"),dark,bay=2.39,pier=.15,floors=3,crown=pale)
    m.box(-21.74,-26.92,-2.72,86.88,43.09,15.76,red,top="b59278")
    m.box(-20.57,-24.81,13.04,73.84,36.98,3.95,beige,top="b6b3a3")
    for k,wall in enumerate(m.walls(rectangle(-21.74,-26.92,86.88,43.09))):
        if k==2:
            continue
        n=round(wall.length/6.17)
        for j in range(n):
            u=(j+.5)*wall.length/n
            wall.box(u,1.48,4.06,.39,9.21,beige)
            wall.panel(u,2.16,3.41,7.85,curtain("596572"),.26)
            for z in (4.52,7.17):
                wall.box(u,z,3.67,.24,.45,cornice,.27)
        wall.box(wall.length/2,11.92,wall.length+.38,.52,.84,beige)
    # Low warm-grey seams keep the wide flat court roof legible.
    if m.detail:
        for j in range(7):
            m.box(-20.57,-40.56+j*5.31,16.99,73.16,.13,.09,"d0c9b4",bottom=False)
        for i in range(2):
            mechanical(m,-46.6+i*8.2,-9.47,16.99,5.7,4.3,1.57,"b5ab96",vents=1)
    # Vertical courts and pool hall behind.
    facade(m,rectangle(13.87,26.81,16.48,38.25),-2.3,24.51,red,beige,bay=4.62,pier=.34,crown=cornice)
    mechanical(m,13.41,24.59,24.51,6.94,19.27,2.55,"afa692")
    m.box(39.07,25.21,-2.26,35.94,38.51,14.05,red,top="a69d8f")
    m.box(37.74,25.21,11.79,13.84,37.94,2.58,beige,top="c0b7a7")
    m.box(61.16,25.91,-1.24,8.51,10.48,9.68,beige)
    for f in m.walls(rectangle(39.07,25.21,35.94,38.51))[:3]:
        f.row(7,2.42,7.39,3.27,curtain("547589"))
    with m.drape():
        # Retain the mapped pool underneath a thin water surface and floating lane dividers.
        m.cap(rectangle(58.18,-14.39,39.85,30.02),.174,pavers("d5cbb1"))
        m.cap(rectangle(58.18,-14.39,31.27,23.19),.29,water("50b9d7"))
        for sign in (-1,1):
            m.box(58.18,-14.39+sign*11.87,.18,32.41,.64,.21,pale)
            m.box(58.18+sign*15.91,-14.39,.18,.64,24.13,.21,pale)
        if m.detail:
            for i in range(13):
                u=42.87+i*2.55
                m.box(u,-14.39,.31,.084,22.89,.11,"d98046" if i%3==0 else "edf0df")
                if i<12:
                    m.box(u+1.28,-26.48,.36,.67,.88,.52,beige,top="f3eae1")
            for j in range(6):
                m.box(76.83,-24.16+3.69*j,.22,2.25,.85,.31,"e8e3dd")
