"""Commerce Department’s long limestone block and open courts."""
from art import rectangle, ashlar, washed, warm, metal, glass
from architecture import pillar, steps
from details import hip, flag

PLACE = dict(
    name='Herbert C. Hoover Building',
    at=[-77.03286512, 38.89383932],
    angle=0,
    group='civic',
    order=67,
    detail=62,
    replace=[[3.43, -3.8, 4, 4]],
    view=[5.84, 0.0, 19.11, 17.036, 61, -74],
)


limestone = ashlar("d8cfbe")
trim = washed("efe5d1")
sash = [warm("4c5659"),"414a52","49525b",warm("4f585c"),"424952"]
metalwork = metal("8e948d")


def block(m,x,y,w,d,sides,z=32.51,count=0):
    plan = rectangle(x,y,w,d)
    m.prism(plan,-4,z,limestone,metalwork)
    for i in sides:
        wall = m.walls(plan)[i]
        length = wall.length
        n = count or round(length/5.21)
        for bottom in (11.13,26.37,z-.72):
            wall.box(length/2,bottom,length+.35,.73,.61,trim,.09)
        if m.detail:
            for j in range(7):
                wall.row(n,4.37+j*3.97,2.48,2.47,lambda k:sash[(j+2*k)%5],out=.092)
        else:
            for j in (5.17,13.41,17.37,21.33,28.1):
                wall.panel(length/2,j,length-.41,1.94,sash[1],.08)
    return plan


def build(m):
    # Long outer ranges and five cross wings divide the block into six courts.
    block(m,-33.92,0,20.76,319.11,[0,1,2,3])
    block(m,37.23,0,20.63,179.73,[1,3],count=35)
    for side in (-1,1):
        block(m,46.37,side*124.39,19.23,69.61,[1,3],count=14)
        block(m,6.56,side*150.61,60.61,18.36,[0,2])
        block(m,31.87,side*98.2,10.09,19.54,[0,2])
        for y in (50.81,99.33):
            block(m,1.67,side*y,50.76,17.72,[0,2],30.71)
        # Arched vehicle portals in the recessed end links.
        w = m.walls(rectangle(37.23,0,20.63,179.73))[1]
        for j in range(3):
            s = w.length/2+side*(65.13+j*8.33)
            w.arch(s,3.11,6.16,7.63,"b1a596",.21,7)
            w.arch(s,3.14,5.27,7.16,"433f39",.32,7)
    block(m,1.67,-1.24,50.76,19.08,[0,2],30.17)
    block(m,6.76,-124.04,15.78,34.37,[1,3],29.28)
    for x,y,w,d in [(-33.92,0,16.87,313),(37.23,0,16.79,174),(46.37,-124.39,16,68),
                    (46.37,124.39,16,68),(6.56,-151,60,15),(6.56,151,60,15)]:
        hip(m,x,y,32.52,w,d,4.82,metalwork)
    for y in (-75.23,0,75.23):
        m.box(-33.92,y,36.05,9.32,31.67,4.77,"b0b3ae",top="999e99")
        if m.detail:
            for i in (-1,0,1):
                m.box(-33.92,y+i*8.89,40.82,5.53,6.48,.54,trim,top=glass("91b3bd"))
    east = m.walls(rectangle(37.23,0,20.63,179.73))[1]
    c = east.length/2
    east.box(c,-3,118.5,3.07,15.57,limestone,1.53)
    for j in range(24):
        pillar(m,*east.xy(c+4.89*(j-11.5),2.14),12.57,12.8,.97,limestone,trim)
    east.box(c,25.37,118.51,3.67,2.14,trim,1.83)
    for off in (-35.17,0,35.17):
        for k in (-1,0,1):
            east.arch(c+off+5.53*k,3.82,4.47,7.57,sash[0],3.21)
        steps(east,c+off,3.81,17.84,4.79,2.29,limestone,count=9,out=3.08)
        m.light(*east.xy(c+off,5.04),6.17,12.51,"ffcb7d")
    flag(m,43.07,0,34.05,11.27)
