"""Metropolitan Life Tower. Four dials below an arcaded belfry and lantern."""
from math import sin,cos,pi
from art import masonry, rectangle,circle,along,glass,warm,window,glow,metal,washed,lit

PLACE=dict(name="Met Life Tower",group="tower",at=[-73.9873584,40.7412765],
           angle=-29.15,view=[0,0,107,16.85,61,100],replace=[[0,0,23,19]],order=21,detail=29)
STONE="f2e4cd"
BAND="d7c9b4"
TRIM="fff5df"
EAVE=washed("ffdfaa")
GOLD=metal("e3b050")
PANE=glass("526578")
RING=metal("71a697")


def build(m):
    main=rectangle(0,0,26.1,22.84)
    m.prism(main,0,15.8,"cdbdaa")
    m.prism(main,15.78,135,STONE if m.detail else masonry(STONE))
    for z,w,d,h,t in [(14.56,26.71,23.32,1.41,TRIM),(16.16,26.63,23.26,.64,BAND),
                       (126.22,26.82,23.45,.91,BAND),(132.1,27.7,24.14,.91,TRIM),
                       (133.24,28.5,24.86,1.41,EAVE),(134.65,27.3,23.93,1.19,TRIM),
                       (135.78,24.8,21.65,16.75,"dac7ac"),(151.5,25.77,22.4,1.1,TRIM),
                       (152.36,26.43,22.9,.98,EAVE),(153.32,21.78,19.82,12.34,STONE),
                       (165.33,22.55,20.7,1.35,TRIM),(166.67,23.45,21.35,.83,EAVE)]:
        m.box(0,0,z,w,d,h,t)
    roof=rectangle(0,0,21.5,19.23)
    collar=rectangle(0,0,8.4,8)
    m.prism(roof,167.45,194.61,metal("cabd9e"),roof=collar)
    m.box(0,0,194.43,9.77,9.27,1.21,TRIM)
    m.box(0,0,195.64,10.49,9.84,.68,EAVE)
    m.column(0,0,196.28,3.61,7.31,"f0d6a6",16)
    m.column(0,0,197.21,3.88,5.46,window("59565a"),12)
    for x,y in circle(0,0,3.91,10):m.column(x,y,197.21,.28,5.63,TRIM,8)
    m.column(0,0,202.74,4.36,.71,EAVE,16)
    m.dome(0,0,203.45,4.08,3.75,GOLD,18,5)
    m.lathe(0,0,[(1,206.66),(.58,208.36),(1.13,208.77),(.71,209.58),(.16,212.8),(0,213.41)],washed("ffca65"),10)
    m.light(0,0,212.87,7.87,"ffd37f",True)
    for wall in m.walls(main):
        s=wall.length/2
        if m.detail:
            for i in range(3):
                wall.arch(s+(i-1)*s*.6,.6,4.78,10.62,warm("515859"))
            for j in range(31):
                z=17.09+j*3.69
                for k in range(3):
                    u=s+(k-1)*s*.584
                    if k==1 and 107<z<120:continue
                    for col in range(3):
                        tint=window("667580") if (7*col+61*j+11*k+j*k)%15<5 else PANE
                        wall.panel(u+(col-1)*s*.143,z,s*.117,2.21,tint,.092)
                wall.panel(s,z-.51,wall.length,.23,BAND,.09)
            for u in (1.22,s-.302*s,s+.302*s,wall.length-1.22):
                wall.box(u,16.79,.56,.33,115.98,TRIM,.17)
            wall.box(s,107.97,10.86,.62,11.18,BAND,.24)
            wall.clock(s,113.53,4.08,.69,washed("c3e4ce"),"435f60")
            for j in range(8):
                wall.box(.85+j*(wall.length-1.7)/7,131.01,1.13,1.64,1.25,TRIM,.42)
        else:
            wall.clock(s,113.53,4.12,.29,washed("c3e4ce"),"435f60")
    for w in m.walls(rectangle(0,0,24.8,21.65)):
        step=(w.length-2.29)/5
        for i in range(5):
            u=1.145+(i+.5)*step
            w.arch(u,136.67,step*.74,10.42,window("504d4a") if i%2==0 else warm("544841"),.14,8)
            if m.detail:
                w.panel(u,140.49,step*.81,.86,BAND,.18)
                w.box(u-step*.49,136.41,.55,.73,9.27,TRIM,.21)
                w.panel(u,148.55,1.75,1.89,PANE,.12)
        m.light(*w.xy(w.length/2,2.27),139,12.62,"ffb765")
    if not m.detail:return
    for w in m.walls(rectangle(0,0,21.78,19.82)):
        for z in (156.48,161.18):w.row(4,z,1.98,1.36,PANE,2)
    for i,(a,b) in enumerate(zip(roof,collar)):
        m.beam((*a,167.45),(*b,194.7),.47,TRIM,6)
        wall=m.wall(a,roof[(i+1)%4])
        for j,n in enumerate([3,2,1,1]):
            z=171.61+5.6*j
            for k in range(n):
                u=wall.length/2+(k-(n-1)/2)*4.06
                wall.box(u,z,1.86,1.85,2.15,BAND,-(z-167.46)*.218-.45)
                wall.arch(u,z+.05,1.39,1.84,PANE,-(z-167.46)*.218+.49,6)
        for k in [-1,0,1]:
            m.beam((*along(a,roof[(i+1)%4],.5+k*.31),167.51),
                   (*along(b,collar[(i+1)%4],.5+k*.31),194.75),.08,TRIM,4)
        m.light(*wall.xy(wall.length/2,1.76),172,21.62,"fcd092")
