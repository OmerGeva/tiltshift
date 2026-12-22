"""A stepped garden over a split retail frontage on Kent Avenue."""
from math import pi, cos, sin
from art import pavers, metal, turf, glass, warm, rectangle, ceramic, lit, leaf

PLACE = dict(name="Domino Square", at=[-73.96767429,40.71371018], angle=-18.85,
             anchor=[3,0,4], view=[-2,0,4,18.58,46,108],
             order=21, group="park", detail=84,
             area=rectangle(0,0,52,54), replace=[[0,0,48,49]], clear=[[0,0,54,54]])
BAND = ceramic("d6c4ae")
RISER = "a38d77"
RUST = metal("ad593b")
WALK = pavers("dfd7c7")
SOIL = turf("72ac62")


def bowl(m):
    count = 28 if m.detail else 16
    def point(n,i):
        a = 2.48*(i/count*2-1)
        return (-6.9+(12.13+1.34*n)*cos(a),(15+1.08*n)*sin(a))
    # Open to the west. Each wing carries fewer risers toward the promenade.
    for n in range(10):
        for i in range(count):
            u = abs((i+.5)/count*2-1)
            if u>.98-.056*n:
                continue
            a,b,c,d = point(n,i),point(n+1,i),point(n+1,i+1),point(n,i+1)
            z = .33+.43*n
            top = z+.43
            m.quad((*a,z),(*d,z),(*d,top),(*a,top),RISER)
            m.quad((*a,top),(*b,top),(*c,top),(*d,top),BAND if i%7 else WALK)
            if n==9 or u>.98-.056*(n+1):
                m.quad((*b,.31),(*b,top),(*c,top),(*c,.31),RISER)
            for side,e,f in ((-1,a,b),(1,d,c)):
                if abs((i+.5+side)/count*2-1)>.98-.056*n:
                    m.quad((*e,.31),(*e,top),(*f,top),(*f,.31),RISER)
            if m.detail and n%3==1 and i%7:
                m.beam((*a,top+.05),(*d,top+.05),.091,"bf8050",4)


def build(m):
    with m.drape():
        m.box(0,0,-.4,52.38,54.53,.72,"cbbba1",top=WALK,bottom=False)
        bowl(m)
        for s in (-1,1):
            for j in range(5):
                x=11.72-j*5.03
                y=s*(22.49+1.6*(j%2))
                m.column(x,y,.15,2.74,1.23,RUST,9,cap=SOIL)
                m.tree(x,y,1.37,5.2+(j*1.7)%3.4,("oak","pine","honeylocust")[j%3])
        # Planting rises over two small shops. Leave the central passage open.
        for s in (-1,1):
            m.box(21.27,s*15.45,.15,10.32,21.84,4.81,glass("577572"),top=WALK)
            m.box(21.35,s*15.45,4.95,9.6,21,.64,RUST,top=SOIL)
            for i in range(6):
                y=s*(4.92+i*4.23)
                m.box(26.34,y,.26,.93,.49,4.86,"cbb99f")
                if m.detail:
                    m.box(26.48,y+s*1.53,3.68,.2,2.76,.92,warm("867f73"))
            for i in range(4):
                m.tree(20.6+i%2*2.6,s*(7.3+5*i),5.59,4.9+(i*5)%3,("pine","linden","oak")[i%3])
            for j in range(2):
                x=-21.3+6.45*j
                y=s*(23.27-j%2)
                m.column(x,y,.23,3.13,.85,RUST,10,cap=SOIL)
                m.tree(x,y,1.08,7.47-j*.54,("elm","pine","oak")[j])
            for j in range(3):
                m.tree(-23.73,s*(6.66+j*4.84),.35,6+1.27*j%2.74,"elm")
            if m.detail:
                for i in range(4):
                    m.column(-22+14*i,s*23.14,.29,.072,3.2,metal("645547"),6)
                    m.light(-22+14*i,s*23.14,3.56,8,"ffc57b",True)
                for i in range(3):
                    m.light(11.6-i*4.5,s*(4+5.22*i),3,6,"ffc582")
        m.box(21.3,0,4.09,10.41,9.43,.92,"c8b9a6",top=WALK)
        if m.detail:
            m.box(26.56,0,4,.54,9.11,.18,lit("ffdc97"))
            for i in range(11):
                y=-23+4.55*i
                m.box(24.15,y,4.91,2.56,2.09,.8,leaf("87ad54"))
