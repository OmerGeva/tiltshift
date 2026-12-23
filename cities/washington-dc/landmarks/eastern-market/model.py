"""Eastern Market’s two main halls and brick cross pavilions."""
from art import rectangle, brick, warm, washed, standing_seam, metal
from architecture import arcade, bays
from details import hip, roundel

PLACE = dict(
    name='Eastern Market',
    at=[-76.99648311, 38.88658778],
    angle=4.16,
    group='market',
    order=52,
    detail=62,
    replace=[[0.61, 0.51, 4, 4]],
    view=[2.89, 0.18, 5.67, 18.59, 49, -68.16],
)


red = brick("af523b")
cream = washed("f3cd99")
slate = standing_seam("606567")
panes = warm("354b50")


def hall(m,x,y,w,d,h):
    plan = rectangle(x,y,w,d)
    arcade(m,plan,h,red,panes,bay=4.07,arch=True,depth=.39,sill=.77,margin=.36)
    hip(m,x,y,h,w+.37,d+.48,4.51,slate,ridge=d-3.2)
    for i,wall in enumerate(m.walls(plan)):
        c = wall.length/2
        wall.box(c,h-.18,wall.length+.62,.48,.41,cream,.18)
        if i%2:
            if m.detail:
                n = round(d/4.07)
                for j in range(1,n):
                    wall.box(j*d/n,1.07,.78,.46,h-1.18,red,.33)
                    wall.box(j*d/n,4.69,.89,.54,.24,cream,.38)
        else:
            a,b,p = wall.pt(0,h,0),wall.pt(w,h,0),wall.pt(c,h+4.67,0)
            m.tri(a,b,p,red)
            m.rail([a,p,b],.23,cream)
            roundel(wall,c,h+1.91,1.25,panes,cream,.24,.19,14)
    bays(m,(x,y,2.29,d-6.72),h+4.02,h+5.27,red,cream,panes,base=h+3.79,
         floors=1,bay=2.12,width=.72,cornice=.24)
    hip(m,x,y,h+5.27,2.68,d-5.93,.83,slate)


def build(m):
    hall(m,-1.74,-20.32,17.31,56.46,7.41)
    hall(m,3.56,28.43,17.43,40.96,7.06)
    for x,y in ((9.33,-16.44),(-8.42,18.04)):
        arcade(m,rectangle(x,y,8.16,14.04),8.97,red,panes,arch=True,bay=5.26,margin=.26)
        hip(m,x,y,8.97,8.52,14.41,3.73,slate)
        m.light(x+(5 if x>0 else -5),y,3.15,8.54,"ffbb6d")
    # Reversible fabric awnings and unlettered market stalls on 7th Street.
    for j in range(6):
        x,y = (11.58,-43+j*4.92) if j<4 else (16.27,15+(j-4)*4.92)
        cloth = ["f5ecd7","e2a144","c04f39"][j%3]
        hip(m,x,y,2.72,4.63,4.74,1.43,cloth)
        m.box(x,y,2.43,4.64,4.75,.31,cloth)
        m.box(x,y,.06,1.17,3.84,1.04,"986c46",top=cream)
        for u,v in rectangle(x,y,4.27,4.28):
            m.column(u,v,-1,.085,3.52,metal("9c9d94"),5)
        if m.detail:
            for k,color in enumerate(("b64431","96a345","efab3b","ad5f38")):
                m.box(x,y-1.41+k*.93,1.1,.94,.76,.17,color)
