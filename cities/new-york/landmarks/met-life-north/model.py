"""Layered limestone massing and corner archways of the North Building."""
from art import masonry, rectangle,glass,window,warm,glow,metal
PLACE=dict(name="Metropolitan Life North Building",group="detail",order=51,
           at=[-73.9864849,40.7415182],angle=-29.15,view=[-22,0,70,17.13,51,105],
           replace=[[0,0,110,47]],detail=82)

BASE="d9c7b5"
WALL="ece1cf"
HIGHLIGHT="f1e7d8"
SHADOW="b5a69b"
PANE=glass("637788")
LIGHT=window("647e8d")


def tier(m,x,y,w,d,lo,hi,n,p=WALL):
    outline=rectangle(x,y,w,d)
    m.prism(outline,lo,hi,p if m.detail else masonry(p),cap="c3bcb4")
    m.box(x,y,hi-1.1,w+.43,d+.43,1.24,HIGHLIGHT,top="c6bdb1")
    if not m.detail:return
    for k,wall in enumerate(m.walls(outline)):
        count=max(2,round((wall.length-1.5)/3.62))
        step=(wall.length-1.65)/count
        for i in range(count):
            mid=.82+step*(i+.5)
            height=(hi-lo-1)/n
            if lo==0 and (i in (0,1,2,count-1,count-2,count-3)):
                if i in (1,count-2):
                    wall.arch(mid,0,9.36,14.51,SHADOW,.12)
                    wall.arch(mid,0,7.91,13.27,warm("625954"),.21)
                    wall.panel(mid,8.24,7.96,.79,WALL,.31)
                    wall.panel(mid,7.85,7.3,.42,glow("ffda8b"),.29)
                continue
            for j in range(n):
                wall.panel(mid,lo+j*height+.81,min(2.08,step*.61),height*.59,
                           LIGHT if (i*13+j*3+k)%11<3 else PANE,.12)
            if i%3==0:
                wall.box(mid-step*.5,lo,.72,.63,hi-lo+1.22,HIGHLIGHT,.17)
                wall.box(mid-step*.5,hi-1.8,1.08,.97,1.63,BASE,.18)


def build(m):
    tier(m,0,0,128.48,58.82,0,16.6,3,BASE)
    tier(m,0,0,127.54,57.87,16.61,51.34,8)
    tier(m,0,0,119.42,48.39,51.36,81.67,7)
    tier(m,0,0,108.61,39.81,81.71,103.73,5)
    tier(m,0,0,89.6,33.52,103.75,126,5)
    tier(m,0,0,72.26,26.89,126.01,134.21,2)
    for sign in (-1,1):
        tier(m,sign*57.4,0,13.76,25.48,51.34,65.24,3)
        tier(m,sign*58.04,0,7.96,16.2,65.24,94.87,7)
        tier(m,sign*52.2,0,12.47,29.31,81.7,114.2,8)
        tier(m,sign*45.54,0,12.81,20.26,103.7,130.53,6)
        m.light(58.2*sign,-31.64,7.17,17.64,"ffdba3")
