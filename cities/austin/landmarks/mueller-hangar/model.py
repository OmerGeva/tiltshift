"""Mueller’s Historic Browning Hangar · Austin, Texas."""
from math import cos, pi, sin
from art import along, ashlar, lit, metal, pavers, rectangle, standing_seam
from details import bench, visitor
from bridges import girder

PLACE = {'name': 'Mueller’s Historic Browning Hangar',
 'at': [-97.70724569, 30.29659894],
 'angle': 6.4,
 'group': 'attraction',
 'order': 52,
 'view': [0, 0, 5.3, 20.025, 62, -72.4],
 'detail': 67,
 'replace': [[0.0, -0.0, 3, 3]],
 'anchor': [0, 0, 13.38],
 'clear': [[0, 0, 25, 41]]}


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
    timber="bd8050"
    heart="85502f"
    steel=metal("565d58")
    zinc=standing_seam("a2b0b4")
    buff=ashlar("c7b79d")
    m.box(.02,0,-.58,23.51,40.37,.94,buff,top=pavers("cfc1ae"))
    # A shallow crown with a steep haunch over the concrete footings.
    n=28 if m.detail else 14
    def point(x,i,d=0):
        t=-pi/2+pi*i/n
        return x,(19.93+d)*sin(t),.87+(10.73+d)*cos(t)**.84
    for i in range(n):
        m.quad(point(-11.67,i),point(11.67,i),point(11.67,i+1),point(-11.67,i+1),zinc)
        if m.detail:
            m.quad(point(-11.63,i,-.12),point(-11.63,i+1,-.12),
                   point(11.63,i+1,-.12),point(11.63,i,-.12),"ad7949")
        for side in (-1,1):
            x=side*11.69
            m.quad(point(x,i),point(x,i+1),point(x,i+1,-.78),point(x,i,-.78),heart)
            m.wire(point(x,i,.02),point(x,i+1,.02),.106,steel)
    for j in range(5):
        x=(j-2)*5.59
        for i in range(n):
            girder(m,point(x,i,-.53),point(x,i+1,-.53),.39,.71,timber)
            if m.detail and j<4:
                m.wire(point(x+2.795,i,.08),point(x+2.795,i+1,.08),.047,steel)
        for side in (-1,1):
            y=side*19.23
            m.prism(rectangle(x,y,1.14,2.36),.3,2.17,buff,roof=rectangle(x,y,.79,1.69))
            m.box(x,y,2.17,.87,1.59,.29,steel)
            if m.detail:
                m.beam((x-.62,y,2.32),(x+.62,y,2.32),.153,steel,7)
    if m.detail:
        for i in range(1,n,2):
            girder(m,point(-11.37,i,-.17),point(11.37,i,-.17),.23,.23,heart)
            if i in (3,7,19,23):
                for j in range(4):
                    x=(j-2)*5.59
                    for a,b in [(i,i+3),(i+3,i)]:
                        m.wire(point(x,a,-.78),point(x+5.59,b,-.78),.051,steel)
        for x in (-8.3,-2.72,2.72,8.3):
            festoon(m,(x,-14.37,6.42),(x,14.36,6.42),1.26,19)
        for s in (-1,1):
            for j in range(4):
                x=-8.2+j*5.46
                y=12.31*s
                m.box(x,y,.41,3.16,1.22,1.06,heart,top=timber)
                for b in (-1,1):
                    for c in (-1,1):
                        m.box(x+1.52*b,y+.71*c,.36,.074,.074,2.32,steel)
                m.prism(rectangle(x,y,3.79,2.61),2.68,3.42,
                        ["d67441","ede0bd","6c9488","dbae4d"][j],roof=rectangle(x,y,2.43,.61))
            for j in range(3):
                bench(m,-7.3+j*7.23,s*5.91,.37,3.47,0)
        for i in range(7):
            visitor(m,-8.01+i*2.76,8.03*cos(i*3.49),.36,i,i*.31)
    for x in (-9,0,9):
        for y in (-11.41,0,11.41):
            m.light(x,y,6.36,7.21,"ffd393",True)
