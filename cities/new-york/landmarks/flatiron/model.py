"""Burnham's three rounded corners, Broadway point and rooftop addition."""
from math import cos, sin, radians
from art import ashlar, masonry, glass, glow, lit, warm, washed, window

PLACE = dict(name="Flatiron Building", order=1, at=[-73.98965222,40.74101605],
             angle=-29.12, view=[-1,6,42,18.06,54,-138],
             replace=[[0,0,22,35],[19.7,22.9,6,8]], detail=46)

CREAM="f9edd8"
LIME="eddbc2"
EDGE="fff2d8"
BASE="d6b997"
BRONZE="835e47"
BLUE=glass("59747c")


def arc(cx,cy,r,a,b,n):
    return [(cx+r*cos(radians(a+(b-a)*i/n)), cy+r*sin(radians(a+(b-a)*i/n))) for i in range(n+1)]


def outline(q=0):
    return (arc(16.12,-20,2.78+q,-90,23,5) +
            arc(-5.86,28.52,3.73+q,23,180,8) +
            arc(-6.48,-19.65,3.13+q,180,270,4))


def build(m):
    shape=outline()
    m.prism(shape,0,5.2,BRONZE)
    m.prism(shape,5.2,14.5,BASE)
    m.prism(shape,14.5,70.65,ashlar(LIME) if m.detail else masonry(LIME))
    m.prism(shape,70.65,84.25,"d8bb9c" if m.detail else masonry("d8bb9c"))
    # The cornice owns the entire terrace. A second cap here would shimmer
    # under the camera as it rounds the point of the building.
    m.prism(shape,84.25,86.84,CREAM,cap=False)
    # Cornice bands hug the same filleted profile instead of scaling a triangle.
    for z,t,width,color in [(5,.48,.43,CREAM),(13.65,.42,.22,EDGE),(14.32,.58,.42,CREAM),
          (17.9,.32,.22,EDGE),(66.4,.36,.24,CREAM),(70.3,.66,.57,EDGE),
          (82.1,.47,.55,CREAM),(82.68,.72,.94,washed("ffdf9c")),
          (86.46,.32,.47,EDGE)]:
        m.prism(outline(width), z,z+t,color,bottom=True)
    m.prism(outline(.62),86.84,87.24,CREAM,cap="dac9b1",bottom=True)
    roof=[(-6.11,-18.70),(13.87,-18.75),(-3.6,23.28),(-4.38,24.04),(-5.28,24.14),(-6.11,23.4)]
    m.prism(roof,87.2,92.48,"bca580",cap="ddd3bc")
    for x,y,w,d,h in [(-.4,-14.6,2.71,2.93,1.99),(-1.35,-6.46,2.46,2.92,1.69)]:
        m.box(x,y,92.48,w,d,h,"aaa499",top="cfcac1",bottom=False)
    # Cowcatcher storefront aimed toward 23rd St.
    wedge=[(-9,29),(-3.92,30.65),(-7.75,38.65),(-8.96,38.7)]
    m.prism(wedge,.1,4.72,glass("455862"),cap="749a88")
    m.edge(wedge,4.65,.22,glow("a7b597"))
    if not m.detail:
        return
    plaza(m)
    for x,y in [(-12,-16),(-12,6),(-12,24),(-5,35),(7,18),(16,-4),(22,-18)]:
        m.light(x,y,4.9,13,"ffb352")
        m.light(x,y,79,10,"fecd83")
    for w in m.walls(roof):
        n=max(1, round(w.length/2.19))
        w.row(n,88.26,2.26,w.length/n*.68,lambda i: window("577079") if i%3==1 else BLUE)
    m.edge(roof,92.48,.24,EDGE)
    for w in m.walls(wedge):
        n=max(1,round(w.length/1.38))
        w.row(n,.42,3.58,w.length/n*.79,lambda i: warm("69868c") if i%2 else window("608186"))
    # Rhythmic triplets and projecting piers along each long face.
    for wi,wall in enumerate(m.walls(shape)):
        length=wall.length
        straight=length>10
        n=round(length/2.53) if straight else 1
        step=length/n
        if not straight and wi%2:
            continue
        for j in range(n):
            mid=(j+.5)*step
            ww=step*(.57 if straight else .74)
            wall.panel(mid,.28,step*.86,4.42,warm("4e6264"))
            wall.panel(mid,3.46,step*.9,.18,BRONZE,.078)
            for row in range(2):
                wall.panel(mid,6.14+row*3.89,ww,2.54,
                          window("56707d") if (j+wi+row)%3==0 else BLUE)
            for row in range(14):
                z=15.33+row*3.90
                pane=window("445d69") if (j*3+wi*7+row*5+row*j)%11<4 else glass("4e6470")
                wall.panel(mid,z-.12,ww+.26,2.9,"c09a74",.035)
                wall.panel(mid,z,ww,2.6,pane,.095)
                if straight:
                    wall.panel(mid,z+1.72,ww,.12,"b6a38b",.135)
                    wall.panel(mid,z-.23,ww+.4,.19,EDGE,.17)
            wall.arch(mid,71.2,ww*1.14,9.48,window("494c51") if j%3 else BLUE,.093,7)
            for z in (74.6,78.41):
                wall.panel(mid,z,ww*1.25,.55,BASE,.14)
            wall.panel(mid,84.0,ww,1.84,BLUE)
            if straight:
                if j%2==0:
                    wall.box(mid-step*.5,5.36,.38,.32,8.22,CREAM,.14)
                    wall.box(mid-step*.5,14.78,.26,.29,55.54,CREAM,.12)
                wall.box(mid-step*.50,70.96,.56,.61,10.92,CREAM,.24)
                wall.box(mid-step*.50,80.88,.84,.82,.68,EDGE,.29)
                wall.box(mid-step*.50,87.24,.47,.5,1.24,CREAM,-.22)
                for k in (-1,0,1):
                    wall.box(mid+k*step*.28,82.02,.28,.38,.57,CREAM,.45)
                for z in (8.51,12.01,69.14):
                    wall.box(mid,z,ww+0.48,.34,.23,CREAM,.16)
            else:
                wall.box(step*.035,71.08,.31,.37,10.93,CREAM,.1)
    m.edge(outline(-.5),88.31,.16,CREAM)
    for z in (7.4,9.14,11.7,16.64,67.8,81.77,84.15):
        m.edge(outline(.07),z,.07,CREAM)


def plaza(m):
    # Broadway pedestrian plaza and the cycleway alongside Fifth.
    from details import planter,cafe,lamp,bench
    from art import rectangle
    with m.drape():
        m.cap([(0.6,31.8),(22.97,-21.7),(25.4,-22.4),(31.48,-22.1),
               (26.17,-3.67),(27.84,9),(17.63,43.1),(15.72,44.42),
               (-3.72,44.42),(-5.63,42.48)],.263,"ead4b6")
        m.cap(rectangle(-16.17,6.42,2.45,62.4),.284,"64b89f")
        m.cap(rectangle(-18.74,12.62,2.39,48.3),.264,"d2c5ad")
        for x in (-17.47,-14.89):
            m.cap(rectangle(x,6.42,.18,62.4),.302,"f3f0dc")
        for i in range(16):
            y=-22+i*4
            m.cap(rectangle(-16.2,y,.12,2.09),.31,"f2eddf")
        for a,b in [((-4,44.6),(17.9,44.6)),((22.7,-21.6),(-2.77,39.5)),((31,-21.9),(26.65,-4.03)),((27.4,10.65),(18,42.7))]:
            wall=m.wall(a,b)
            n=round(wall.length/1.52)
            for j in range(n):
                x,y=wall.xy(wall.length*(j+.4)/n)
                m.column(x,y,.27,.078,.91,"576264",6)
                m.column(x,y,1.09,.08,.074,lit("ffe2a1"),6)
        for i in range(7):
            planter(m,-2+3.22*i,43,.27,.68,green="70a44e" if i%3 else "46764b",bloom="f49982")
        for a,b in [((30.12,-20.03),(25.83,-2.77)),((26.65,10.4),(18.02,40.75))]:
            for j in range(6):
                u=a[0]+(b[0]-a[0])*j/5
                v=a[1]+(b[1]-a[1])*j/5
                planter(m,u,v,r=.72,green="78a44b" if j%2 else "428452")
        for i in range(6):
            bench(m,18.48-i*4.01,-7+9.43*i,.27,2.41,1.97)
        for x,y in [(24.6,5.13),(17.1,2.14),(14.52,10.72),(10.6,18.31),(14.21,23.56),
                    (9.77,26.41),(5.4,28.47),(8.98,32.2),(13.94,30.09),(4.57,34.72),
                    (1.27,37.24),(3.46,20.06),(23.44,-12.45),(9.34,38.12),(14.94,36.4)]:
            cafe(m,x,y,.27,None if (x,y) in [(3.46,20.06),(14.52,10.72)] or x>22 else "3c98cd",
                 .29*x)
        # Narrow food kiosk.
        x,y=19.69,22.89
        m.box(x,y,.27,3.18,6.6,3.13,"3b5750",.318)
        m.box(x,y,3.31,3.54,6.95,.31,"293e42",.318,"8e9d92")
        m.box(x,y,1.55,3.41,6.32,1.23,warm("7c9b93"),.318)
        m.box(x,y,1.51,3.84,6.71,.12,"fff0cf",.318)
        for x,y in [(24.4,-14.14),(18.26,1.6),(11.22,15.06),(.67,33.06),(16.64,34.22),(-18.96,32.65),(-18.92,4.05),(-18.8,-19.68)]:
            lamp(m,x,y,.27,4.12)
