"""Brutalist office block spanning an inner court."""
from art import rectangle, curtain, warm
from architecture import facade, arcade, mechanical
from details import flag

PLACE = dict(
    name='J. Edgar Hoover Building',
    at=[-77.02498139, 38.89517818],
    angle=0,
    group='civic',
    order=49,
    detail=62,
    replace=[[2.65, 15.21, 4, 4]],
    view=[0.0, -0.04, 23.89, 17.23, 53, -28],
)


cast = "b6aa97"
band = "c8bcac"
shadow = "837a73"
panes = curtain("4f5356")
entry = warm("3e454c")


def block(m,ring,z,top,floors,sides=None,trim=cast):
    facade(m,ring,z,top,panes,trim,bay=3.27,pier=.92,floors=floors,belt=1.77,
           sides=sides,crown=band,cap="998f80")
    for i,w in enumerate(m.walls(ring)):
        if sides is None or i in sides:
            s = w.length/2
            w.box(s,z,w.length+.16,.73,1.72,trim,.11)
            w.box(s,top-1.39,w.length+.31,.92,1.43,band,.17)
            if m.detail:
                for j in range(1,floors):
                    w.box(s,z+(top-z)*j/floors-.75,w.length,.65,1.52,trim,.02)


def build(m):
    # The Pennsylvania Avenue wing follows the avenue rather than the grid.
    south = [(-53,-53),(50,-89),(58,-63),(-44,-28)]
    arcade(m,south,7.86,shadow,entry,bay=6.4,depth=1.13,margin=.4)
    block(m,south,7.86,32.14,6)
    for sign in (-1,1):
        x = sign*45
        length = 63+15*sign
        plan = rectangle(x,11-length/2,28,length)
        arcade(m,plan,8.04,cast,panes,bay=5.72,depth=.92)
        block(m,plan,8.04,34.37,6)
        m.box(sign*53.47,-20,-3,12.27,12.54,40.11,cast,top=band)
        m.box(sign*53.47,-20,37.11,10.04,9.52,1.24,shadow)
        mechanical(m,x,-11,34.37,10.01,20.2,2.1,shadow)
    arcade(m,rectangle(0,40.53,113,77),10.43,cast,entry,bay=7.26,depth=1.12,sill=3,margin=.42)
    block(m,rectangle(0,40.53,117,80),10.43,35.12,6)
    # Three oversailing upper floors and a deep soffit on E Street.
    m.box(0,45.12,34.62,139,87.74,1.21,shadow,top=False)
    block(m,rectangle(0,45.12,139,87.74),35.83,48.32,3,trim=band)
    for x in (-38,38):
        mechanical(m,x,45.12,48.32,39.69,48.34,6.85,cast,rim="b3a99d",vents=5)
    mechanical(m,0,49,48.32,31,28.5,8.19,shadow)
    for dx in (-36,-16,4,24,44):
        m.light(dx,-55-.35*dx,3.18,10.41,"ffc584")
    flag(m,4,-74,32.14,11.91)
