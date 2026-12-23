"""Lamar Boulevard Bridge · Austin, Texas."""
from art import ashlar, lit_stone, rectangle
from bridges import Deck, girder

PLACE = {'name': 'Lamar Boulevard Bridge',
 'at': [-97.75656429, 30.26581153],
 'angle': -19.6,
 'group': 'bridge',
 'order': 49,
 'view': [0, -2, 6, 17.431, 66, 134.6],
 'detail': 120,
 'anchor': [0, 0, 12],
 'roadCut': [[0, -8, 16.25, 163]],
 'overpassCut': [[0, -0.3, 17, 169]],
 'clear': [[0, 0, 15, 230]],
 'replaceWays': [64016776, 63943068, 63943031, 64016775]}


def build(m):
    buff=ashlar("d4bfa4")
    cap=lit_stone("eadbbf")
    side="b8aa96"
    def height(y):
        return 8.34-.000018*y*y-.085*max(0,abs(y)-139)
    deck=Deck(m,height)
    for a,b in [(-144,-90),(-90,-35),(-35,18),(18,70),(70,111),(111,153)]:
        deck.slab(-.17,a,b,14.53,0,.79,side,"71777b")
        for s in (-1,1):
            x=-.17+s*6.59
            deck.line(-.17+s*.138,a,b,.151,"e3b958",.088)
            deck.slab(x,a,b,1.22,.2,.28,buff,cap)
            deck.slab(x+s*.47,a,b,.27,1.08,.21,cap)
            deck.slab(x+s*.47,a,b,.31,.45,.27,buff)
            count=round((b-a)/1.84) if m.detail else 2
            for j in range(count):
                y=a+(b-a)*j/count
                d=.47 if j%6==0 else .17
                m.box(x+s*.47,y,height(y)+.34,.27,d,.66,buff)
            if m.detail:
                for i in range(round((b-a)/8.2)):
                    y=a+i*8.2
                    deck.line(-.17+s*3.02,y,y+2.68,.16,"efebd9",.095)
        if a==-144 or a>=111:
            deck.slab(-.17,a,b,13.82,-.82,6.15,buff)
    # The northern end has a shorter, flat crossing above the street.
    for x in (-5.14,4.8):
        deck.slab(x,69,111,1.4,-.71,.95,buff)
        for y in (69,102,110):
            m.box(x,y,-2,1.68,1.91,8.96,buff)
    span=26.44
    for i in range(7):
        y=-89.4+i*span
        m.prism(rectangle(-.17,y,13.35,3.7),-2.7,2.37,buff,roof=rectangle(-.17,y,12.61,3.03))
        m.box(-.17,y,2.35,12.72,3.24,.35,cap)
        for x in (-5.08,4.74):
            m.box(x,y,2.65,2.07,1.72,4.78,buff)
        m.box(-.17,y,6.96,13.57,1.95,.67,buff)
        if i==6:
            continue
        n=14 if m.detail else 7
        def rib(t):
            return 2.18+4.48*(1-(2*t-1)**2)
        for x in (-5.08,4.74):
            for j in range(n):
                girder(m,(x,y+j*span/n,rib(j/n)),(x,y+(j+1)*span/n,rib((j+1)/n)),1.44,.95,buff,cap)
            for j in (1,2,3,4,5,6,7) if m.detail else (2,6):
                z=rib(j/8)+.24
                m.box(x,y+j*span/8,z,1.12,.62,7.52-z,side)
                if m.detail and x<0:
                    m.box(-.17,y+j*span/8,7.02,11.3,.72,.49,buff)
        for s in (-1,1):
            m.light(-.17+s*5.8,y,6.2,6.8,"ffd498")
    for j in range(7):
        y=-88+j*26.45
        s=1 if j%2 else -1
        if m.detail:
            deck.arch_light(-.17+s*6.64,y,6.5,1.91,-s)
        else:
            m.light(-.17+s*6.1,y,15.34,12,"ffc587",True)
