"""The rebuilt Copley plaza, between the library, Boylston and Trinity."""
from art import glass, water, washed, lit, rectangle, circle, scale
from details import bench, lamp, planter, statue, cafe, jet, hip, shrub
from math import pi, atan2

SQUARE = [
    (23.68,-12.67), (23.71,-7.56), (93.96,28.9), (-58.2,30.01), (-64.5,27.8),
    (-68.54,22.86), (-69.66,18.42), (-69.3,-25.19), (-67.3,-31.2), (-61.4,-36.12),
    (-4.7,-37.11), (17.65,-41.94), (17.45,-26.38), (15.66,-24.73), (11.05,-24.85),
    (11.1,-18.82), (16.81,-18.04), (17.39,-12.77),
]
PLACE=dict(area=SQUARE,name="Copley Square",group="park",order=8,
           angle=19.98,at=[-71.07623322,42.34997818],
           view=[2,0,8,17.99,55,83],detail=91,clear=[SQUARE],replace=[[-62,19.65,7.2,7.2]])
PAVING="e2d3c0"
STONE="cbbeb3"
EDGE="efdecb"
LAWN="9ecc73"

def fountain(m):
    x,y=9.77,12.85
    basin=[(-3.13,19.35),(-2.97,10.19),(1.73,5.56),(17.55,5.50),(22.63,10.63),(22.62,19.44)]
    for k,h,c in [(1.22,.31,EDGE),(1.127,.41,STONE),(1.086,.73,"c5b098"),(1,.76,EDGE)]:
        m.prism(scale(basin,k,x,y),.25,h,c)
    m.cap(scale(basin,.945,x,y),.79,water("64cbdc"))
    m.box(x,20.31,.38,19.21,2.32,2.38,"b09d92")
    m.box(x,20.13,2.72,19.64,2.49,.27,EDGE)
    m.box(x,20.11,2.98,18.83,2.04,.056,water("77d6e5"))
    if m.detail:
        for i in range(12):
            u=x+(i-5.5)*1.55
            m.box(u,18.87,2.49,.91,1.1,.46,"8d9489")
            p=(u,18.97,3.03)
            for j in range(6):
                t=(j+1)/6
                q=(u,18.97-1.59*t,3.03-2.24*t*t)
                m.beam(p,q,.211-.06*t,washed("d6f9ff"),6)
                p=q
            m.dome(u,17.38,.79,.54,.22,"d7f8ff",7,3)
            if i%2:m.light(u,17.36,1.13,4.82,"6bddff")
        for u,v in [(1,21.9),(18.88,21.91),(-4.7,11.58),(24.29,16.63)]:
            lamp(m,u,v,.42,4.21)
        for i in range(8):
            bench(m,x+(i-3.5)*2.74,2.14,.25,2.32,pi)

def market(m):
    # White market tents facing the steps of the library.
    for i in range(6):
        for j in range(2):
            if j==1 and i==5:continue
            x,y=-52.2+i*4.36,-19.23+j*10.31
            m.box(x,y,2.71,3.88,3.88,.32,"fff3e0")
            hip(m,x,y,3.01,3.91,3.91,1.41,"fffbf3")
            if m.detail:
                for a,b in rectangle(x,y,3.69,3.69):
                    m.column(a,b,.27,.047,2.52,"797977",4)
                m.box(x,y,.25,3.42,1.35,.87,"bd8c64")
                for t,c in enumerate(("c45434","e28e3d","9bb952")):
                    m.box(x+(t-1)*1.03,y,1.12,.95,.82,.24,c)
                m.light(x,y,2.48,5.7,"ffba72",True)

def build(m):
    with m.drape():
        m.prism(SQUARE,.073,.245,STONE,PAVING)
        grove=[(-57.15,3.82),(-56.62,21.31),(-33,22.43),(-16,11.5),(-22.1,-2.67),(-43.71,-2.59)]
        m.prism(grove,.25,.83,"af9d8c","e8d9bc")
        m.edge(grove,.85,.131,"f7ede1",5)
        grass=[(-20.2,-28.86),(16.89,-32.11),(16.91,-6.47),(10.88,-3.27),(-21.07,-18.61)]
        gardens=[grass, [(-25.9,21.22),(-18.31,14.44),(-7.21,5.38),(-5.66,20.41)],
                 [(28.81,4.6),(63.62,21.56),(29.45,21.34)],[(6.17,-1.73),(-1.45,2.72),(-14.81,10.83),(-17.31,-10.88)]]
        for path in gardens:
            m.prism(path,.245,.35,EDGE,LAWN)
        # A major diagonal leads to Boylston Street. Inlaid bands carry
        # this direction across the market paving.
        for side in [-1,1]:
            w=m.wall((-63.44,-33.83),(69.7,29.38))
            w.box(w.length*.5,.246,w.length,.37,.047,"bfb2a2",side*2.7)
        for i in range(7):
            m.box(-54+i*5.18,-14,.246,.12,21,.037,"c3b4a4")
        for i in range(11):
            for j in range(2 if i<=5 else 1):
                if i in (4,5,6):continue
                x=-56.15+10.39*i
                m.tree(x,24.13+5.33*j,.248,9.7+(i*7+j)%5,"Honeylocust")
        for i in range(3):
            for j in range(5):
                if j==4 and i==2:continue
                m.tree(-51.6+j*7.19+i*.85,2.63+6.78*i+(j%2)*.59,.83,10+(j*3+i)%5,"Honeylocust")
        for i in range(8):
            m.tree(-46.77+8.21*i,-30.29-i*.7,.28,10.23+(i*3)%4,"Honeylocust")
        if m.detail:
            statue(m,-13.18,11.11,.25,1.02)
            for x in (-57.84,-39.83,-16.3,5.38,19.88):
                lamp(m,x,-26.54,.27,4.22)
            for j in range(5):
                bench(m,-46.84+j*5.4,-2.38,.83,4.89)
                bench(m,-53.05+j*5.4,20.46,.83,4.88,pi)
                lamp(m,-54.44+j*8.13,12.69,.84,4.7)
            for j in range(7):
                cafe(m,-50.31+j*4.04,6.79+.52*(j%2),.83,None,j,"689776")
            for i in range(4):
                planter(m,-63.16,-18.17+i*7.1,.25,.82,bloom="ef977f")
        # The glass and copper ticket kiosk at Dartmouth and Boylston.
        x,y=-62,19.65
        m.column(x,y,.24,3.4,3.43,glass("467977"),8,phase=pi/8)
        m.column(x,y,.26,3.49,.76,"43595a",8,phase=pi/8)
        m.column(x,y,3.63,4.36,1.74,"709c91",8,1.11,phase=pi/8)
        m.column(x,y,5.37,1.12,.62,"294650",8,phase=pi/8)
        m.column(x,y,5.91,1.3,1.39,"699992",8,.09,phase=pi/8)
        if m.detail:
            for a,b in circle(x,y,3.43,8,pi/8):
                m.column(a,b,.24,.106,3.45,"2a4c4d",5)
            m.light(x+3.56,y,2.13,5,"ffb456")
        market(m)
        fountain(m)
