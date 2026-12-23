"""Two interlocking glass towers over a shared riverside garden."""
from art import metal, curtain, turf, pavers, water, lit
from architecture import glass_stack

PLACE = dict(name="420 Kent Avenue", at=[-73.96910766,40.70968424], angle=-9.68,
             order=34, anchor=[-9,15,69], replace=[[0,0,45,35]],
             view=[-6,5,33,17.34,59,61], detail=78)
GLASS = [curtain(s) for s in ("6f92a8","8badba","648c9e","759cab","587d98")]
FRAME = metal("445e74")
FLOORS = [0]+[4.53+3.05*i for i in range(22)]


def tower(m,x,y,offset):
    # Stack the two rows independently to expose the corner apartments.
    front=[(2,5,-22,22,3),(5,10,-27,18,1),(10,14,-20,23,3),
           (14,17,-25,19,0),(17,20,-21,22,2),(20,22,-21,16,1)]
    rear=[(2,6,-18,17,0),(6,9,-21,22,2),(9,13,-25,18,1),
          (13,16,-18,22,2),(16,19,-22,17,4),(19,22,-17,21,3)]
    for j,pattern in enumerate((front,rear) if offset else (rear,front)):
        glass_stack(m,y+9.56*(j-1),9.56,FLOORS,
                    [(a,b,x+u,x+v,(color+offset)%5) for a,b,u,v,color in pattern],
                    GLASS,FRAME)
    z=FLOORS[-1]
    m.box(x,y,z,17,10.6,2.6,FRAME,top="a0aaa9",bottom=False)
    m.box(x+11.6,y-1,z,5,11,1.66,"82949c",top="c8cbc8",bottom=False)
    if m.detail:
        for i in range(3):
            m.column(x-5.45+i*5.41,y,z+2.6,2.22,.37,"b9bfbc",12,cap="4e6670")
        for u in (-13.38,15.82):
            m.box(x+u,y,z,.8,14.7,.35,"779664")


def build(m):
    base=[(-44.3,-34.2),(-13.7,-33.9),(-13.5,-24.2),(23.2,-24.9),
          (23.8,-34.2),(46.8,-34.2),(35.8,30.9),(22,33.9),(21.9,36.8),
          (-.9,36.6),(-.7,32.1),(-40,29.8)]
    ground=FLOORS[2]
    m.prism(base,-3,ground,GLASS[4],pavers("d3c5ac"))
    for w in m.walls(base):
        w.panel(w.length/2,3.83,w.length,.31,FRAME)
        if m.detail:
            w.row(max(1,round(w.length/4.3)),0,3.83,.29,"c7bfae")
    tower(m,-6.4,21.03,1)
    tower(m,14.6,-14.48,0)
    for x,y,w,d in [(-34,15,11,24),(-28,-20,24,23),(26,18,13,16)]:
        m.box(x,y,ground,w,d,11.6,GLASS[0],top=pavers("bbb8ad"),bottom=False)
        if m.detail:
            for k in (1,2,3):
                m.box(x,y,ground+2.9*k,w+.1,d+.1,.14,FRAME)
    m.box(-27,-19,ground+11.6,18.8,5.9,.24,"eee6cf",top=water("60bad5"))
    m.box(-7,3.8,ground,48,12.8,.15,"7b8968",top=turf("94bc75"))
    # A winding path through the roof garden.
    for a,b in zip([(-31,2),(-26,8),(-20,0),(-15,7),(-10,0),(-4,7)],
                   [(-26,8),(-20,0),(-15,7),(-10,0),(-4,7),(9,2)]):
        path=m.wall(a,b)
        path.box(path.length/2,ground+.15,path.length+1.4,1.75,.08,"f2edde")
    for i in range(9):
        m.tree(-30+i*5.42,3.86+(-1)**i*5.45,ground+.15,3.8+i%3,"oak")
    if m.detail:
        for y in (-20,17):
            m.box(-41,y,4.4,6,10,.32,FRAME,top="c4c2b8")
            m.box(-44.08,y,4.36,.11,9.94,.22,lit("ffdf97"))
            m.light(-44,y,4.1,8,"ffe2a8")
        for j in range(4):
            m.box(-34+j*4.6,-25,ground+11.6,1.65,3.38,.42,"e8dbc3")
