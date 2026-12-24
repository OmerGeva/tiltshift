"""A pale marble cube cantilevered over a folded dark plinth and corner stair."""
from art import alabaster,ashlar,glass,metal,warm,along
PLACE=dict(name="Perelman Performing Arts Center",group="landmark",order=35,
           at=[-74.01227194,40.71263396],angle=-13.44,view=[0,0,18,18.4,62,30],
           replace=[[0,0,43,43]],detail=46)

W,E,S,N=-25.6,25.6,-24.4,24.5
BASE,TOP=6.4,42.67                      # soffit, municipal roof height
COLS,ROWS=34,36                         # 4,896 marble panels over four sides
STONE=ashlar("53575b")
FOLD=metal("5b5f63")
COPPER=metal("8d7a6c")
SOFFIT=metal("8b8783")
ROOF="e6e6e1"
LAND=3.9                                # lobby landing
FOOT_L,FOOT_R=(-17.3,-20.2),(-10.03,S)
RUN=(.5,.866)                           # the stair climbs into the building


def ahead(p,d):return (p[0]+RUN[0]*d,p[1]+RUN[1]*d)


def marble(m):
    corners=[(W,S),(E,S),(E,N),(W,N)]
    m.prism(corners,BASE,TOP,alabaster("f9ead0"),cap=False)
    if not m.detail:return
    # Original simplified veining, not a copy of the real slabs. Wavy diagonals
    # cross one quadrant, mirrored about both axes. Near the middle they fold
    # every three rows into a stack of small lozenges.
    # Plain paint keeps the veins dark against the glowing stone at night.
    for wall in m.walls(corners):
        w,h=wall.length/COLS,(TOP-BASE)/ROWS
        for i in range(COLS//2):
            for j in range(ROWS//2):
                fold=i<6 and j//3%2
                run=i+(2-j%3 if fold else j)
                if run%3==2 or (i*7+run*5)%9==4:continue
                t=.26 if run%3==0 else .14
                tint="c6baa5" if run%2 else "d1c6b1"
                z0,z1=(j+1+.09*((k*5+run*3)%5-2) for k in (i,i+1))
                if fold:z0-=1
                else:z1-=1
                def keep(z):return min(ROWS/2,max(0,z))
                p=[(i,keep(z0-t)),(i+1,keep(z1-t)),(i+1,keep(z1)),(i,keep(z0))]
                for sx in (-1,1):
                    for sz in (-1,1):
                        q=[wall.pt(wall.length/2+sx*u*w,(BASE+TOP)/2+sz*v*h,.05) for u,v in p]
                        m.quad(*(q if sx*sz>0 else q[::-1]),tint)


def plinth(m):
    top_l,top_r=ahead(FOOT_L,9),ahead(FOOT_R,9)
    back_l,back_r=ahead(top_l,3.6),ahead(top_r,3.6)
    crease=(24,S,BASE)
    # Full-height sides, stopping where the southwest corner lifts clear.
    m.quad((E,S,-.5),(E,N,-.5),(E,N,BASE),(E,S,BASE),STONE)
    m.quad((E,N,-.5),(W,N,-.5),(W,N,BASE),(E,N,BASE),STONE)
    m.quad((W,N,-.5),(W,-12,-.5),(W,-4,BASE),(W,N,BASE),STONE)
    # South wall tapers to nothing at the foot of the stair.
    m.quad((*FOOT_R,-.5),(E,S,-.5),(E,S,BASE),crease,STONE)
    m.tri((*FOOT_R,-.5),crease,(*FOOT_R,0),STONE)
    # Folded planes either side of the stair.
    m.tri((*FOOT_R,0),crease,(*top_r,LAND),COPPER)
    m.quad((W,-12,-.1),(*FOOT_L,-.1),(*top_l,BASE),(W,-4,BASE),FOLD)
    m.tri((*FOOT_L,0),(*top_l,LAND),(*top_l,BASE),FOLD)
    m.quad((*top_l,LAND),(*back_l,LAND),(*back_l,BASE),(*top_l,BASE),FOLD)
    # The landing and the glazed lobby behind it.
    m.quad((*top_l,LAND),(*top_r,LAND),(*back_r,LAND),(*back_l,LAND),"a7a39c")
    m.tri((*top_r,LAND),crease,(*top_r,BASE),glass("596a74"))
    m.quad((*back_r,LAND),(*top_r,LAND),(*top_r,BASE),(*back_r,BASE),glass("596a74"))
    lobby=m.wall(back_l,back_r)
    for i in range(6):
        s=lobby.length*(i+.5)/6
        lobby.panel(s,LAND,lobby.length/6,BASE-LAND,
                    warm("8c755c") if i in (1,2,4) else glass("596a74"),0)
    m.quad((W,N,BASE),(E,N,BASE),(E,S,BASE),(W,S,BASE),SOFFIT)
    # Greenwich Street doors.
    doors=m.wall((E,S),(E,N))
    for i in range(4):
        doors.panel(31+i*1.5,0,1.42,4.2,warm("8c755c") if i==1 else glass("596a74"),.06)
    if not m.detail:
        m.quad((*FOOT_L,0),(*FOOT_R,0),(*top_r,LAND),(*top_l,LAND),"9a9892")
        return
    steps=24
    for i in range(steps):
        a,b=ahead(FOOT_L,9*i/steps),ahead(FOOT_R,9*i/steps)
        c,d=ahead(FOOT_R,9*(i+1)/steps),ahead(FOOT_L,9*(i+1)/steps)
        z,q=LAND*i/steps,LAND*(i+1)/steps
        m.quad((*a,z),(*b,z),(*b,q),(*a,q),"77766f")
        m.quad((*a,q),(*b,q),(*c,q),(*d,q),"b9b6ae")
    for t in (.03,.5,.97):
        a,b=along(FOOT_L,FOOT_R,t),along(top_l,top_r,t)
        m.beam((*a,1.05),(*b,LAND+1.05),.045,metal("c9cccb"),4)
        for i in range(6):
            p=along(a,b,(i+.1)/5.2)
            z=LAND*(i+.1)/5.2
            m.beam((*p,z),(*p,z+1.05),.035,metal("c9cccb"),4)
    for d,z in ((1.5,3.2),(6,4.6),(10.5,5.8)):
        p=ahead(along(FOOT_L,FOOT_R,.5),d)
        m.light(*p,z,8,"ffd3a0")


def roof(m):
    deck=TOP-.45
    outer=[(W,S),(E,S),(E,N),(W,N)]
    inner=[(W+.9,S+.9),(E-.9,S+.9),(E-.9,N-.9),(W+.9,N-.9)]
    m.cap(outer,TOP,"d5d5d0",[inner[::-1]])
    m.sides(inner[::-1],deck,inner[::-1],TOP,"d5d5d0")
    m.cap(inner,deck,ROOF)
    # Two long service slots and one hatch, as seen from above.
    for x,y,w,d in ((-20.8,.8,2.5,39),(20.7,-1.5,2.3,37)):
        m.box(x,y,deck,w,d,.16,"4b5054",bottom=False)
        if m.detail:
            for i in range(14):
                m.box(x,y-d/2+d*(i+.5)/14,deck+.16,w-.3,.22,.12,"8b9092",bottom=False)
    m.box(-.4,6,deck,5,1.5,.35,"4b5054",bottom=False)
    if m.detail:
        m.box(5.6,12.5,deck,1.6,1.6,.4,"cfcfca",bottom=False)


def build(m):
    marble(m)
    plinth(m)
    roof(m)
