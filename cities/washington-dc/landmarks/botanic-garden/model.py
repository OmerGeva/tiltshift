"""The palm house and glass ranges around two courts."""
from art import rectangle, glass, warm, washed, curtain
from architecture import facade, portico
from details import shrub

PLACE = dict(
    name='United States Botanic Garden Conservatory',
    at=[-77.01291612, 38.88800415],
    angle=0,
    group='park',
    order=24,
    detail=62,
    replace=[[-0.15, 3.15, 4, 4]],
    clear=[[0, 0, 80, 46]],
    view=[0.0, 2.21, 9.71, 18.45, 51, 158],
)


frame = "ecede4"
stone = washed("e5dbca")
green = glass("83a9a2")


def glasshouse(m,x,y,w,d,eave,rise,axis=False):
    base = rectangle(x,y,w,d)
    m.prism(base,-1.91,1.41,"b8b29e",False)
    facade(m,base,1.41,eave,curtain("799c96"),frame,bay=1.92,pier=.144,floors=2,belt=.13,cap=False)
    peak = rectangle(x,y,2.3 if axis else w-1.87,d-1.87 if axis else 2.32)
    m.prism(base,eave,eave+rise,green,frame,peak)
    for a,b in zip(m.walls(base),m.walls(peak)):
        n = 2 if not m.detail else max(5,round(a.length/1.79))
        for j in range(n):
            m.wire(a.pt(a.length*j/n,eave,.094),b.pt(b.length*j/n,eave+rise,.11),.091,frame)
        if m.detail:
            for j in range(1,5):
                s = j/5
                def point(i):
                    p,q = a.pt(a.length*i,eave,.13),b.pt(b.length*i,eave+rise,.16)
                    return tuple(x+s*(y-x) for x,y in zip(p,q))
                m.wire(point(0),point(1),.052,frame)
    m.box(x,y,eave+rise,2.33 if axis else w-1.87,d-1.87 if axis else 2.36,.66,frame,top="b6c4b6")


def build(m):
    glasshouse(m,0,21,86.8,18.5,8.71,4.53)
    glasshouse(m,0,-1.5,26.7,30.1,14.41,8.06,True)
    glasshouse(m,0,-19.64,78.3,10.34,6.38,3.62)
    glasshouse(m,0,-28.2,56,10.16,5.13,3.14)
    for sign in (-1,1):
        glasshouse(m,35.39*sign,-1.45,9.43,31.49,6.81,3.53,True)
        for i in range(3):
            x = sign*(19.1+(i%2)*5.71)
            m.tree(x,4.7-6.92*i,.04,8.3+i*1.34,"palm")
            if m.detail:
                shrub(m,x+sign*3.7,5.31-6.91*i,.07,1.63)
    plan = rectangle(0,25.8,23.8,13.63)
    m.prism(plan,-1.32,12.8,stone,"c1c2b9")
    for face in m.walls(plan)[::2]:
        for j in range(5):
            face.arch(3.41+j*4.24,.91,2.97,8.83,warm("587178"),.24,7)
    face = m.walls(plan)[2]
    portico(face,11.9,1,22.93,2.63,8.72,6,stone,frame,rise=2.93,run=2.6,roof="a9b1aa")
    for x in (-8,8):
        m.light(x,35.6,3.61,7.47,"ffcf88")
    if m.detail:
        for x,y in ((-40.7,26),(40.7,26),(-27,-28),(27,-28)):
            m.column(x,y,8,.17,1.52,frame,5)
