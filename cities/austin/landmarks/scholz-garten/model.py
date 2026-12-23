"""Scholz Garten · Austin, Texas."""
from art import along, brick, lit, lit_stone, metal, setts, standing_seam, warm
from details import hip, pediment, roundel
from architecture import mechanical

PLACE = {'name': 'Scholz Garten',
 'at': [-97.73622983, 30.27773584],
 'angle': -17.66,
 'group': 'attraction',
 'order': 37,
 'view': [-3.3, 1.35, 3.81, 19.348, 34, 128.66],
 'detail': 67,
 'replace': [[-1.89, 14.07, 2, 2], [9.06, 16.12, 2, 2]],
 'buildingCut': [[-10, 1.4, 26.04, 37.7]],
 'clear': [[-8.86, 1.1, 24.6, 36.4], [10, 1.1, 16.34, 33.1]],
 'anchor': [-14, -4, 7.38]}


def festoon(m,a,b,sag=.47,n=12,tint="ffe0a3"):
    """A slight catenary with individual bulbs on the near mesh."""
    def point(i):
        x,y,z=along(a,b,i/n)
        return x,y,z-sag*4*(i/n)*(1-i/n)
    if m.detail:
        for i in range(n):
            x,y,z=point(i)
            m.wire((x,y,z),point(i+1),.025,"584337")
            m.box(x,y,z-.164,.118,.118,.15,lit(tint))
            if i%5==2:
                m.light(x,y,z-.15,3.1,tint,True)


def build(m):
    brickwork=brick("b05536")
    butter=brick("e0c08d")
    cream=lit_stone("eed6ac")
    wood="885433"
    post=metal("3e554e")
    glassy=warm("4a4033")
    # The street-facing range has three different widths at the back.
    for x,y,w,d,h,c in [(-10.5,-6.34,15.98,21.85,5.81,butter),
                        (-11.83,12,13.85,14.71,5.38,"e4caa6"),
                        (-.18,-5.33,5.24,19.12,4.17,brickwork),
                        (-2.28,7.91,5.12,6.61,3.97,butter)]:
        m.box(x,y,-2,w,d,h+2,c,top="a49b85")
        m.box(x,y,h,w+.13,d+.27,.23,brickwork,top="b4a88c")
    w=m.wall((-18.78,19.34),(-18.78,-17.21))
    w.box(18.3,.38,36.54,.45,4.94,butter,-.16)
    w.box(18.3,5.16,36.54,.51,.33,brickwork,.07)
    w.box(24.35,5.47,23.95,.47,.57,butter,.1)
    for j in range(12):
        u=1.65+j*3.01
        entrance=j in (1,6,9)
        sill=1.02 if entrance else 1.68
        w.panel(u,sill,1.85,3.89-sill,brickwork,.105)
        w.panel(u,sill+.072,1.51,3.69-sill,glassy,.149)
        w.box(u,sill-.13,1.96,.23,.14,cream,.135)
        if m.detail:
            w.panel(u,sill,.136,3.75-sill,wood,.22)
            w.box(u,3.11,1.54,.11,.093,wood,.185)
            for k in range(4):
                w.panel(u+(k-1.5)*.54,4.57,.32,.23,brickwork,.24)
    pediment(w,23.46,5.87,9.82,1.31,butter,brickwork,.46)
    roundel(w,23.46,6.32,.34,cream,brickwork,.54,.085)
    w.box(18.5,3.53,35.99,3.11,.21,post,1.55,top=metal("697269"))
    for i in range(5):
        m.light(*w.pt(3.66+i*7.29,3.26,1.39),4.1,"ffcf82")
    for j in range(8):
        m.column(*w.xy(1.82+j*4.61,2.9),.53,.064,3.05,post,6)
    # The open-air courtyard stretches from the bar to a separate shelter.
    m.box(10.56,-.48,-1.77,15.91,32.33,2.28,"b09873",top=setts("c8af8a"))
    for x,y,wid,depth,h in [(-1.9,14.07,4.61,2.39,4.65),(9.06,16.12,7.3,4.31,4.26)]:
        m.box(x,y,-1.64,wid,depth,2.94,wood)
        for s in (-1,1):
            for q in (-1,1):
                m.column(x+s*wid*.46,y+q*depth*.46,1.23,.093,h-1.27,post,6)
        m.box(x,y,h-.23,wid+.29,depth+.31,.26,post)
        hip(m,x,y,h,wid+.61,depth+.56,.89,standing_seam("946747"))
    for j in range(4):
        x=4.37+j*4.05
        for k in range(6):
            y=-13.66+4.4*k
            if (j,k) in [(0,2),(2,3),(3,5)]:
                m.tree(x,y,.51,9.63,"oak")
            else:
                m.box(x,y,1.23,1.03,3.16,.12,"af7341")
                if m.detail:
                    for s in (-1,1):
                        m.box(x+.96*s,y,.91,.48,3.16,.13,"bd8547")
                        m.box(x,y+s*1.11,.49,2.2,.21,.79,wood)
    for y in (-13.1,-7.6,-2,3.56,9.66):
        m.column(17.51,y,.23,.083,4.6,post,6)
        festoon(m,(2.15,y,4.01),(17.5,y,4.77),.56,15)
        m.light(9.83,y,3.55,7.23,"ffbd69")
    if m.detail:
        mechanical(m,-10.1,-9.21,6.04,3.81,3.14,.81,"969586")
        for y in (-8.91,2.74,9.15):
            m.column(-6.24,y,5.62,.31,1.05,post,8)
