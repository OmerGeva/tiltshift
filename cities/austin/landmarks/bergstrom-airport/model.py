"""Austin-Bergstrom – Barbara Jordan Terminal · Austin, Texas."""
from math import atan2, cos, sin, tau
from art import ashlar, curtain, glass, lit_stone, metal, silvered, standing_seam
from bridges import girder

PLACE = {'name': 'Austin-Bergstrom – Barbara Jordan Terminal',
 'at': [-97.66678234, 30.20205359],
 'angle': 2,
 'group': 'attraction',
 'order': 51,
 'view': [0, -1, 13.5, 15.989, 58, -15],
 'detail': 185,
 'replace': [[26.27, 16.64, 3, 3]],
 'anchor': [0, 3, 37],
 'clear': [[0, 2, 821, 114]],
 'roadCut': [[141, 32, 85, 40]]}


def fascia(m,plan,z,h,tint,out=.10):
    for face in m.walls(plan):
        face.panel(face.length/2,z,face.length,h,tint,out)


def aircraft(m,x,y,fin):
    """An unmarked short-haul jet. Nose points to the terminal."""
    enamel="f0f3f0"
    gray=metal("aebac3")
    dark="334551"
    # Circular barrel sections taper toward the radome and tail cone.
    sections=[(-19,.18,4.6),(-12,1.39,3.5),(-8,1.91,3.03),(12,1.91,3.03),
              (15,1.7,2.91),(17.8,.84,2.61),(18.7,.2,2.52)]
    for a,b in zip(sections,sections[1:]):
        def point(t,j):
            v,r,z=t
            return (x+r*cos(tau*j/10),y+v,z+r*sin(tau*j/10))
        for j in range(10):
            m.quad(point(a,j),point(b,j),point(b,j+1),point(a,j+1),
                   dark if a[0]==15 and j in (1,2,3) else enamel)
    for s in (-1,1):
        for wing,v,z in [(1,0,3.41),(.38,-13.1,4.21)]:
            data=[(1,-3.1),(17.6,-9.04),(17.6,-7.65),(1.04,4.03)]
            pts=[(x+s*u*wing,y+v+k*wing) for u,k in data]
            m.prism(pts if s==1 else pts[::-1],z-.47,z,gray,cap=enamel,bottom=True)
        m.beam((x+5.57*s,y-.96,2.91),(x+5.57*s,y+3.36,2.91),1.16,fin,9)
        m.beam((x+5.57*s,y+3.36,2.91),(x+5.57*s,y+3.52,2.91),.91,dark,9)
        if m.detail:
            m.box(x+1.91*s,y+2.3,3.23,.091,18.16,.38,dark)
    for s in (-1,1):
        m.quad((x+s*.21,y-11.4,4.77),(x+s*.21,y-16.85,4.69),
               (x+s*.21,y-19.12,11.57),(x+s*.21,y-17.34,11.57),fin)
    for u,v in [(0,12.1),(-2.91,-1.68),(2.91,-1.68)]:
        m.box(x+u,y+v,-.13,.63,1.5,2.18,dark)


def build(m):
    trim=metal("d4dfe1")
    sill=lit_stone("f1e6d2")
    fascia=metal("85929c")
    pale=standing_seam("c2cccc")
    curtainwall=curtain("618ca3")
    granite=ashlar("b5917b")
    # Central fan. Pair every station on the bowed edge with a straight
    # interior chord. The roof lifts toward the airfield.
    def arc(x):
        return -34.73+.001335*(x+13.7)**2
    count=22 if m.detail else 10
    for j in range(count):
        x=-184+j*343/count
        t=x+343/count
        a,b=(x,arc(x)),(t,arc(t))
        m.prism([a,b,(t,17),(x,17)],-2.57,7.1,granite,cap=False)
        m.prism([a,b,(t,17),(x,17)],7.1,21.14,curtainwall,cap=False)
        m.quad((x,a[1]-2.82,22.69),(t,b[1]-2.82,22.69),(t,16.8,20.05),(x,16.8,20.05),pale)
        m.quad((x,a[1]-2.82,21.1),(t,b[1]-2.82,21.1),(t,b[1]-2.82,22.71),(x,a[1]-2.82,22.71),trim)
        front=m.wall(a,b)
        for z in (7.08,13.7,20.98):
            front.box(front.length*.5,z,front.length,.44,.44,sill,.2)
        if m.detail:
            for q in (0,.33,.66):
                front.box(front.length*q,6.86,.26,.68,14.52,trim,.4)
            girder(m,(x,a[1]-2.83,22.98),(x,16.88,20.28),.67,.58,trim)
            front.box(front.length*.5,2.43,front.length*.69,.52,2.61,"435460",.32)
        if not j%2:
            m.light(x,a[1]-3.82,13.75,15.2,"ffe2b5")
    # Baggage hall, land-side entry canopies and clerestory volumes.
    for x,w,z in [(-184.5,80,12.41),(-122,45,15.28),(-52,95,19.82),
                  (27.8,64.6,15.49),(101.04,81.68,20.45),(176,68,12.6)]:
        m.box(x,29.72,-2.81,w,26.84,z+2.81,curtainwall,top=pale)
        m.box(x,29.72,z-.56,w+.71,27.81,.78,trim,top=pale)
        if m.detail:
            for i in range(round(w/8)):
                m.box(x-w*.5+i*8,43.37,-1.88,.57,1.02,z+1.96,sill)
            for y in (22.44,31.32):
                m.box(x,y,z+.29,w*.64,2.87,1.16,fascia,top=silvered("7c9fac"))
    for x,w in [(-101.81,36.46),(-44.68,24.81),(15.54,24.8),(71.76,36.68)]:
        m.box(x,51.03,10.47,w,18.61,.81,trim,top=pale)
        for dx in (-.38*w,.38*w):
            m.column(x+dx,57.25,-1,.63,11.58,sill,7)
    # The extension has staggered landside gates and a broad hammerhead.
    for x,y,w,d,h in [(-305.08,27.56,201.79,29.23,20.78),(-197.96,10.69,44.9,15.42,20.96),
                      (196.01,16.29,83.09,20.62,20.96),(301,19.83,132.08,41.38,22.37),
                      (374.17,19.57,50.47,57.19,23.05)]:
        m.box(x,y,-2.37,w,d,9.3,granite,top=False)
        m.box(x,y,6.93,w,d,h-6.93,curtainwall,top=False)
        m.box(x,y,h-.18,w+3.03,d+2.93,1.26,trim,top=pale)
        m.box(x,y,7.07,w+1.27,d+1.27,.72,trim)
        m.box(x,y,13.48,w+.72,d+.72,.51,fascia)
        for s in (-1,1):
            if m.detail:
                for j in range(1,round(w/6.12)):
                    u=x-w/2+6.12*j
                    m.box(u,y+s*d/2,7.39,.39,1.12,h-7.25,trim)
                    if j%2==0 and s==1:
                        m.box(u,y,h+1.15,.91,d+2.83,.72,trim)
            for j in range(round(w/26)):
                m.light(x-w/2+15.2+j*26,y+s*(d/2+3),11.3,14.27,"ffdead")
    # Gate centres are sampled from the ends of the survey fingers.
    fingers=[(-399,15,-434,2),(-389,15,-406,-16),(-346,15,-360,-18),(-295,14,-309,-19),
             (-250,13,-261,-21),(-209,11,-216,-21),(-183,4,-174,-25),(-135,-12,-133,-42),
             (-88,-25,-84,-55),(-45,-32,-45,-71),(-11,-33,-9,-66),(14,-32,27,-59),
             (59,-27,74,-62),(96,-17,104,-46),(145,3,157,-30),(183,8,195,-24),
             (237,5,254,-39),(283,0,298,-36),(330,-1,343,-31),(356,-6,380,-33),
             (389,-8,424,-17),(398,1,431,-6),(398,38,433,34),(389,46,412,57),
             (353,44,378,68),(346,39,345,70),(323,40,308,67),(266,40,249,71),
             (235,39,220,63),(-250,41,-264,76),(-295,41,-322,60),(-347,41,-366,68),(-393,41,-401,74)]
    for i,(x,y,u,v) in enumerate(fingers):
        girder(m,(x,y,7.61),(u,v,5.71),3.63,3.27,trim)
        m.box(u,v,3.74,5.23,5.83,4.14,fascia,atan2(v-y,u-x),top=sill)
        if m.detail:
            girder(m,(x,y,8.13),(u,v,6.23),3.74,.74,glass("567989"))
            m.column(u,v,-1.61,.63,5.39,fascia,8)
            m.light(u,v,5.28,8.63,"ffbc70",True)
            if v<0:
                with m.drape():
                    m.box(u+4.17,v-18.55,.19,.41,46,.05,"f6ca55")
    for i,(x,y) in enumerate([(-357,-33),(-132,-57),(-43,-86),(108,-62),(257,-55),(346,-47)]):
        aircraft(m,x,y,["358fa6","df6c44","43699a"][i%3])
