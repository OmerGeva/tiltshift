"""Open LIRR storage tracks west of Eleventh Avenue, viewed from the High Line."""
from art import lit, metal

PLACE = dict(name="West Side Yard", at=[-74.0048, 40.755], angle=-29,
             group="attraction", view=[32, 20, -2, 17.32, 58, 102], offset=-6.8, detail=58,
             area=[(-84,-55),(151,-55),(151,96),(-84,96)],
             cut=[[33.5,20.5,235,151]], railCut=[[33,20,237,153]])

# Western buffer x, track y, south to north. Short tracks clear the two sheds.
TRACKS = [(28,-52.9),(-74,-48.4),(-52,-43.4),(-49,-37.6),(-50,-32.6),
          (-50,-28),(-50,-22.4),(-50,-17.8),(-79,-13.2),(-79,-7.3),
          (-79,-2.5),(-79,1.9),(-79,8),(-79,12.6),(-80,18.4),
          (-80,23.1),(-79,27.8),(-77,32.7),(-78,37.4),(-79,43.1),
          (-81,47.8),(-62,53.7),(-62,58.5),(-62,63.2),(-62,68.9),
          (-62,73.7),(-69,78.8),(-71,83.4),(-67,88.9),(-67,93.6)]

# Track index, west cab, number of cars. Leave aisles of open rail.
TRAINS = [(1,-65,8),(3,-35,6),(4,34,4),(7,-43,6),(9,-67,8),
          (10,-51,8),(13,-20,6),(15,-72,8),(16,9,4),(19,-62,8),
          (22,-35,6),(23,-51,8),(26,30,4),(28,-57,8)]


def strip(m, a, b, y, width, z, color):
    lo, hi = y-width/2, y+width/2
    m.quad((a,lo,z),(b,lo,z),(b,hi,z),(a,hi,z),color)


def track(m, i, x, y):
    end = 125.6 if i == 0 else 150.6
    strip(m,x,end,y,3.55,.22,("766f67","726e6b","80786e")[i%3])
    if m.detail:
        for side in (-.76,.76):
            strip(m,x,end,y+side,.18,.38,metal("c8c4ba"))
    else:
        strip(m,x,end,y,1.8,.35,"545457")
    if m.detail:
        parked = next(((start,start+25*n) for j,start,n in TRAINS if j == i), None)
        for a in range(x, int(end), 2):
            if parked and parked[0] < a < parked[1]:
                continue
            strip(m,a,a+.43,y,2.62,.30,"4f4844")
        m.box(x,y,.25,.85,2.6,.85,"474951")
        m.box(x,y,1.1,.48,2.9,.36,"da6538")


def train(m, x, y, count):
    for i in range(count):
        c = x+12.5+25*i
        roof = ("c3c9ce","d2d5d4","bcc5ca")[i%3]
        m.box(c,y,.72,24.5,3.12,3.32,"aebbc4",top=metal(roof),bottom=False)
        if not m.detail:
            continue
        m.box(c,y,.37,24.85,2.7,.69,"343946",bottom=False,top=False)
        for sign in (-1,1):
            side = y+sign*1.58
            def panel(a,b,z,h,tint):
                l,r = (c+a,c+b) if sign < 0 else (c+b,c+a)
                m.quad((l,side,z),(r,side,z),(r,side,z+h),(l,side,z+h),tint)
            panel(-12,12,1.59,.38,"265893")
            for j in range(8):
                a = -9.22+j*2.35
                panel(a,a+1.97,2.18,1.13,lit("ffc579") if (j+i*7+int(y))%11==0 else "203849")
            k = c+sign*8.4
            m.box(k,y,4.04,4.45,2.16,.31,metal("929ea8"),bottom=False)
            strip(m,k-1.55,k+1.55,y,1.48,4.37,"596775")
            strip(m,k-.12,k+.12,y,1.5,4.39,"a3afb8")
            panel(-11.37,-10.04,1.18,2.36,"64798a")
            panel(10.04,11.37,1.18,2.36,"64798a")
        strip(m,c-5.5,c+5.5,y,.87,4.07,"dfe3e1")
    for sign,cab in [(-1,x+.25),(1,x+25*count-.25)]:
        m.box(cab,y,1.08,.49,3.13,2.89,"ffbd2f",bottom=False)
        m.box(cab+sign*.25,y,2.12,.12,2.91,1.53,"1f303e",bottom=False)
        if m.detail:
            m.box(cab+sign*.33,y,1.21,.14,.86,2.56,"667584")
            for s in (-1,1):
                m.box(cab+sign*.28,y+s,1.64,.13,.38,.27,lit("ff6338"))


def enclosure(m):
    # Level track datum. Retaining walls and the bridge lip meet the sloping
    # street above, with a skirt below the floor to avoid daylight at the seams.
    with m.drape():
        for y in (-55,96):
            for x in range(-84,151,16):
                length = min(16,151-x)
                mid = x+length/2
                m.box(mid,y,-11,length,1,11.7,"857e74",top="dbcdb5",bottom=False)
                m.box(mid,y,.70,length,1.16,.22,"c9c1b3",bottom=False)
                if m.detail:
                    m.box(x,y,-10,.74,1.54,10.6,"a19789",bottom=False)
        for y in range(-55,96,16):
            width = min(16,96-y)
            mid = y+width/2
            m.box(-84,mid,-11,1,width,11.6,"827e75",top="d6caba",bottom=False)
            # A narrow sidewalk cantilevers over the mouths of the tracks.
            m.box(148,mid,-1.38,7.4,width,1.56,"585e60",top="cfc5b4")
            m.box(144.6,mid,.18,.77,width,1.02,"908c83",top="eee2ca",bottom=False)
            m.box(144.3,mid,-1.58,.6,width,.4,"464f55")
            m.box(150.9,mid,-11,.42,width,11,"181f26",bottom=False)
        for y in (-46,-35,-15.5,5,25.45,40.25,60.85,81.1):
            m.box(146.1,y,-11,2.9,1.24,9.65,"807e77",bottom=False)
            m.box(146.1,y,-2.12,3.3,2.3,.72,"98948a",bottom=False)
        # Keep the two existing service buildings on solid foundations.
        for x,y,w,h in [(-65.5,-30,20,27),(-75,64,15,23)]:
            m.box(x,y,-10,w,h,10.18,"80796f",top="aba396",bottom=False)


def build(m):
    enclosure(m)
    strip(m,-84.5,151.5,20.5,152,.13,"938d83")
    for i,(x,y) in enumerate(TRACKS):
        track(m,i,x,y)
    for i,x,count in TRAINS:
        train(m,x,TRACKS[i][1],count)
    for y in (-34.99,-10.25,15.5,50.75,66.05):
        for x in range(-48,150,20):
            strip(m,x,min(x+20,150),y,1.65,.32,"c7bba4")
    for row,y in enumerate((-35,-10.25,15.5,50.75,66.05)):
        for x in range(-41+row%2*24,145,57):
            m.box(x,y,.28,.29,.29,12,"58606a",bottom=False)
            m.box(x,y,12.28,1.1,3.1,.42,"47525d",bottom=False)
            m.light(x,y,12.2,19,"ffd396",True)
            if m.detail:
                m.box(x+1.5,y,.32,1.7,1.07,1.65,"79868d",top="c4c7c5")
                for s in (-1,1):
                    m.box(x,y+s,12.06,1.2,.95,.26,lit("ffdfac"))
