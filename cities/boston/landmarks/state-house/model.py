"""The Massachusetts State House, including its Bulfinch front and Brigham annex."""
from math import tau, pi, cos, sin
from art import brass, brick, shingle, circle, rectangle, glass, metal, warm, window, lit, washed, glow
from details import hip, flag, statue, lamp, shrub

PLACE=dict(name="Massachusetts State House",group="civic",order=2,
           at=[-71.06383297,42.35858931],angle=11.4,view=[2,-40,16,17.73,57,13],
           replace=[[2,6,138,156]],clear=[[2,-76,54,48]],detail=100)

RED=brick("ca7359")
BRICK=brick("ae5843")
TRIM="fff1d6"
WHITE="fff8ea"
STONE="eadfcd"
BASE="bfb7aa"
BAY=glass("526170")
DARK=glass("354657")
SLATE=shingle("7b8793")
GOLD=brass("f7ba42")
RIM=metal("ffe181")
FLAME=glow("ffde9f")


def state_dome(m,x,y):
    n=40 if m.detail else 20
    m.column(x,y,23.5,8.41,3.92,WHITE,n)
    for r,z,h,p in [(8.65,26.02,.42,TRIM),(8.55,26.55,.45,WHITE),
                    (8.78,26.96,.25,FLAME),(8.32,27.15,.6,RIM)]:
        m.column(x,y,z,r,h,p,n)
    # Gold-leaf ribs sit just proud of a slightly elongated ellipsoid.
    m.dome(x,y,27.65,8.29,9.24,GOLD,n,11 if m.detail else 6)
    if m.detail:
        for i in range(n):
            a=tau*i/n
            def at(k):
                t=k*pi/22
                return (x+8.304*cos(a)*cos(t),y+8.304*sin(a)*cos(t),27.68+9.24*sin(t))
            m.rail([at(j) for j in range(11)],.031,RIM,3)
    m.lathe(x,y,[(2.63,36.43),(2.55,36.9),(2.97,37.13),(2.97,37.49),(2.19,37.58)],WHITE,n)
    m.column(x,y,37.48,1.81,4.49,window("667883"),16)
    for a in [tau*i/10 for i in range(10)]:
        m.column(x+2.08*cos(a),y+2.08*sin(a),37.58,.225,4.3,WHITE,7,.17)
    m.lathe(x,y,[(2.06,41.54),(2.67,41.84),(2.67,42.11),(2.28,42.14)],TRIM,n)
    m.dome(x,y,42.12,2.31,2.06,RIM,18,4)
    m.lathe(x,y,[(.51,44.04),(.56,44.57),(.29,44.73),(.62,45.49),(.51,46.22),(.12,46.83),(0,47.44)],GOLD,12)


def portico(m,x):
    m.box(x,-49.45,0,54.24,19.33,4.38,BASE)
    m.box(x,-49.45,4.38,54.24,19.33,14.7,RED)
    for z,w,h,p in [(4.28,.21,.39,TRIM),(10.29,.25,.43,TRIM),
                    (16.24,.23,.20,TRIM),(18.97,.38,.78,WHITE),(19.78,.77,.43,TRIM)]:
        m.box(x,-49.45,z,54.24+w,19.33+w,h,p)
    hip(m,x,-49.45,20.2,54.32,19.47,3.51,"afa496")
    # Central arcade and recessed upper hall.
    m.box(x,-60.3,0,29.1,5.52,4.5,BASE)
    m.box(x,-60.3,4.5,29.1,5.52,6.45,BRICK)
    m.box(x,-60.32,10.62,29.6,6.17,.65,TRIM)
    m.box(x,-60.85,19.21,30.17,6.37,1.28,WHITE)
    m.box(x,-60.85,20.47,30.77,6.83,.42,TRIM)
    for i in range(8):
        u=x+(i-3.5)*3.93
        m.box(u,-62.34,11,1.39,1.42,.82,TRIM)
        m.column(u,-62.34,11.79,.51,6.99,WHITE,10,.4)
        m.column(u,-62.34,18.64,.47,.43,TRIM,10,.75)
        m.box(u,-62.34,19.04,1.45,1.45,.37,TRIM)
    m.box(x,-52,20.86,18.24,19.2,3.52,RED)
    m.box(x,-52,24.33,19.23,19.43,.43,TRIM,top="93b1a4")
    m.tri((x-9.56,-61.68,24.72),(x+9.56,-61.68,24.72),(x,-61.68,27.43),RED)
    m.rail([(x-9.93,-61.8,24.68),(x,-61.8,27.54),(x+9.93,-61.8,24.68)],.28,WHITE)
    if not m.detail:
        return
    for i,wall in enumerate(m.walls(rectangle(x,-49.45,54.24,19.33))):
        count=15 if not i%2 else 5
        for j in range(count):
            mid=(j+.5)*wall.length/count
            if i==0 and 3<=j<12:
                continue
            wall.panel(mid,1.36,1.6,1.95,BAY)
            wall.panel(mid,5.43,1.94,3.86,TRIM)
            wall.panel(mid,5.58,1.58,3.55,BAY,.08)
            wall.arch(mid,11.71,2.26,5.95,TRIM,.04)
            wall.arch(mid,11.93,1.84,5.56,warm("475d62"),.10,8)
            wall.panel(mid,7.7,1.63,.14,WHITE,.13)
            wall.panel(mid,15.66,1.92,.14,WHITE,.14)
            wall.panel(mid,11.97,.095,4.13,TRIM,.15)
    w=m.wall((x-14.55,-63.06),(x+14.55,-63.06))
    for i in range(7):
        u=(i-3)*3.93
        w.arch(u+14.55,4.42,2.43,5.47,"eb9678")
        w.arch(u+14.55,4.5,2.01,5.1,window("483937") if i%3==0 else DARK,.115)
        w.panel(u+14.55,8.4,2.15,.21,BRICK,.15)
        m.box(x+u,-59.22,11.67,2.72,.21,6.45,TRIM)
        m.box(x+u,-59.36,11.83,2.35,.08,5.97,window("504e47"))
        m.box(x+u,-59.45,15.37,2.38,.09,.15,STONE)
        m.box(x+u,-59.45,11.84,.11,.1,5.92,WHITE)
        for j in range(6):
            m.column(x+u-1.5+j*.6,-63,11.3,.064,1.1,"495963",5)
    m.box(x,-63,12.31,27.6,.19,.17,"495963")
    for i in (-2,-1,0,1,2):
        u=x+i*3.29
        m.box(u,-61.63,21.36,2.47,.16,2.51,TRIM)
        m.box(u,-61.76,21.64,1.81,.18,1.97,BAY)
    for i in range(37):
        m.box(x+(i-18)*.81,-63.93,20.17,.27,.46,.39,TRIM)


def wing(m,x,y,w,d,levels=4,h=22.63,trim=STONE):
    m.box(x,y,0,w,d,3.7,BASE)
    m.box(x,y,3.67,w,d,h-3.67,trim)
    for z,dw,dh,p in [(3.34,.34,.39,TRIM),(8.18,.44,.54,TRIM),(h-4.03,1.04,.66,WHITE),
                       (h-3.34,.38,.32,TRIM),(h-.5,.56,.46,TRIM),(h,.99,.39,WHITE)]:
        m.box(x,y,z,w+dw,d+dw,dh,p)
    hip(m,x,y,h+.37,w+.2,d+.2,2.88,SLATE)
    if not m.detail:
        return
    for wall in m.walls(rectangle(x,y,w,d)):
        n=max(3,round(wall.length/3.33))
        step=(wall.length-1.4)/n
        for i in range(n):
            mid=(i+.5)*step+.7
            wall.panel(mid,1.1,1.36,1.55,DARK)
            for j in range(levels):
                z=4.55+(h-4.26)*j/levels
                ht=(h-4.26)/levels*(.51 if j==levels-1 else .61)
                wall.panel(mid,z-.08,1.87,ht+.25,"c9bda9",.06)
                wall.panel(mid,z,1.61,ht,warm("535962") if (i+2*j)%4==0 else BAY,.11)
                wall.panel(mid,z+ht*.69,1.66,.124,TRIM,.15)
            if n<=5 or (i in (0,n-1)):
                wall.box(mid-step*.5,8.65,.83,.73,h-12.74,WHITE)
                wall.box(mid-step*.5,h-4.68,1.08,.78,.65,TRIM)
        wall.box(wall.length-.71,8.65,.83,.73,h-12.74,WHITE)


def garden(m):
    # Three flights follow the slope down to Beacon Street.
    for i,(a,b,z0,z1,n) in enumerate([(-97.4,-89.8,-.42,1.3,9),(-86.3,-78.5,1.3,2.86,9),(-74.6,-65,2.86,4.62,10)]):
        for j in range(n):
            z=z0+(j+1)*(z1-z0)/n
            m.box(2.24,a+(b-a)*(j+.5)/n,-1.4,9.32,(b-a)/n+.03,z+1.4,BASE,top=STONE,bottom=False)
        m.box(2.24,b+1.97,0,9.32,4.02,z1,STONE)
        for u in [-4.8,4.8]:
            m.beam((u+2.24,a,z0+.39),(u+2.24,b,z1+.39),.28,TRIM,5)
            m.box(u+2.24,b+2,z1,.47,4,.65,TRIM)
            m.box(u+2.24,b,z1,.77,.77,.93,WHITE)
        for u in [-3.58,0,3.58]:
            m.beam((u+2.24,a,z0+.93),(u+2.24,b,z1+.93),.073,"635c51")
            for j in range(4):
                m.column(u+2.24,a+(b-a)*j/3,z0+(z1-z0)*j/3,.066,.97,"635c51",5)
    with m.drape():
        for sign in (1,-1):
            u=2.35+sign*11.34
            statue(m,u,-74.34,.08,.97)
            flag(m,2+sign*21.22,-83,.18,17.28,.94,sign<0)
            lamp(m,2.24+sign*5,-97,.57,3.7)
            for j in range(14):
                shrub(m,2+sign*(6+j*1.45),-82,.09,.94,"609551",7)
        for i in range(5):
            lamp(m,54.6,9+15*i)
    # The Eagle monument.
    for w,z,h,p in [(3.17,0,2.9,BASE),(2.61,2.89,.49,TRIM),(1.92,3.38,7.5,TRIM),(2.03,10.88,.74,STONE)]:
        m.box(56.1,35.2,z,w,w,h,p)
    m.column(56.1,35.2,11.62,.365,2.25,metal("d8ad4e"),7,.1)


def build(m):
    wing(m,-58.47,-45.5,15.45,48.95)
    wing(m,61.76,-45.7,14.75,48.86)
    wing(m,-37.74,-33.07,26.2,15.9)
    wing(m,41.33,-33.07,26.19,15.9)
    wing(m,2.06,-20,50.46,41.3,4,23.1,"c99072")
    wing(m,2.27,37.44,51.51,76.84,5,24.8,"edd7b1")
    wing(m,2.3,74.3,28.13,15.1,5,26.1)
    m.column(-21,11.1,0,12.8,21.01,"e7c18f",24)
    m.column(-21,11.1,20.2,13.24,.93,TRIM,24)
    m.column(-21,11.1,21.1,13.18,4.22,SLATE,24,5.8)
    m.column(-21,11.1,25.21,5.83,.27,"9e9e96",16)
    for x,y,w,d in [(2,-13,6.69,17.76),(2,37,9,52),(18.6,44,4.3,15),(-15,54,3.67,11.9)]:
        m.box(x,y,24,w,d,4.37,STONE)
        hip(m,x,y,28.36,w+.4,d+.4,2.23,glass("80b8ca"),d)
        if m.detail:
            for i in range(round(d/2)):
                v=y-d*.5+i*2
                m.rail([(x-w/2-.3,v,28.45),(x,v,30.75),(x+w/2+.3,v,28.45)],.084,WHITE)
    portico(m,2.12)
    state_dome(m,2.73,-48.85)
    for x in (-60,-41,45,62):
        m.light(x,-78 if abs(x)>50 else -51,11,24,"debb8e")
    for x in (-14,1.8,16):
        m.light(x,-66,9.5,17.9,"ffad69")
    if m.detail:
        garden(m)
