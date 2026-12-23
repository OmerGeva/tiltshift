"""The gray granite office building with a steep Second Empire roof."""
from art import rectangle, ashlar, metal, shingle, warm, washed, glass
from architecture import bays, portico, mansard
from details import flag

PLACE = dict(
    name='Eisenhower Executive Office Building',
    at=[-77.03871039, 38.89757724],
    angle=0,
    group='civic',
    order=45,
    detail=62,
    replace=[[0.24, -1.85, 4, 4]],
    view=[0.0, 0.0, 18.16, 17.769, 50, 67],
)


wall = ashlar("b6b6b1")
trim = washed("e0dacc")
slate = shingle("475865")
panes = [warm("414c54"),"334651","36434d",warm("444c56"),"384552"]


def build(m):
    # Long ranges around the two courts.
    for sign in (-1,1):
        for x,y,w,d in [(25.46*sign,.12,21.13,107.73),(.01,62.98*sign,74.41,20.49)]:
            bays(m,(x,y,w,d),1.37,23.72,wall,trim,panes,bay=3.64,floors=4,arch=True,
                 base=-4,piers=False,cornice=.92,cap=slate)
            mansard(m,x,y,23.72,w+.72,d+.74,7.33,slate,trim,panes[0],bay=4.38,
                    sides=[1,3] if d>w else [0,2])
            if m.detail:
                for u in (-1,1):
                    tx,ty = x+(16*u if w>d else 0),y+(21*u if d>w else 0)
                    m.box(tx,ty,30.92,9.14,9.81,.62,metal("8e9897"),top=glass("819aa7"))
        for side in (-1,1):
            x,y = sign*34.72,side*61.87
            bays(m,(x,y,16.62,16.51),2.62,25.1,wall,trim,panes,bay=3.91,
                 arch=False,floors=4,cap=slate)
            mansard(m,x,y,25.1,17.27,17.18,9.39,slate,trim,panes[0],bay=4.42,
                    sides=[1 if sign>0 else 3,2 if side>0 else 0])
            m.box(x,y,34.22,9.62,9.59,.47,trim,top="59646a")
            for u,v in rectangle(x,y,9.1,9.1):
                m.column(u,v,34.69,.28,1.72,metal("606668"),5,.1)
    m.box(0,0,-4,30.27,20,28.09,wall,top=slate)
    m.box(0,-40.61,-2.14,24.32,22.69,17.63,wall,top=glass("87a2a1"))
    for i,w in enumerate(m.walls(rectangle(0,0,72.1,144.94))):
        s = w.length/2
        w.box(s,-3.5,21.43,7.1,29.43,wall,1.52)
        x,y = w.xy(s,-1.44)
        mansard(m,x,y,25.93,15.45 if i%2 else 21.83,21.83 if i%2 else 15.45,
                9.73,slate,trim,panes[0],bay=4.21)
        portico(w,s,4.21,19.44,7.83,16.47,6,trim,trim,run=6.2,drop=5.51,
                rise=3.81,base=-4.41,roof=slate)
        for dx in (-5.66,0,5.66):
            w.arch(s+dx,4.24,3.53,6.82,panes[0],5.16,8)
            w.panel(s+dx,12.64,2.37,4.32,panes[0],5.16)
        m.light(*w.xy(s,7.19),6.11,10.6,"ffda9a")
    flag(m,0,-67,33.59,9.51,.88)
