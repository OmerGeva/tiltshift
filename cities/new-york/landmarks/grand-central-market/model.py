"""Grand Central Market, the low hall between the Hyatt and Graybar buildings.

Local +X runs out through the Lexington Avenue front. The envelope follows
BIN 1035384 and the roof follows classified USGS returns.
"""
from art import ashlar, brass, glass, lit, metal, rectangle, warm

PLACE=dict(name="Grand Central Market",at=[-73.9759925,40.7523035],angle=-28.92,
           replace=[[0,0,59,13.4]],view=[27,0,7,19.65,54,-61],detail=95)
STONE=ashlar("d6cbbb")
BASE="b09a90"
OLIVE=metal("7d7c60")
BRONZE=brass("b3925c")
DARK=glass("3f4d4c")
ROOM=warm("67664f")
SHOP=warm("776a4e")
ROOF="77797a"
UNIT="b0aea4"
STEEL="686e6e"
FRONT=30.5           # glazing line, 0.4 m behind the limestone
DECK=10.97
WIDTH=14.14
# Lites from south to north: three, five and three between broad posts.
BAYS=((1.9,4.5,3),(4.85,9.35,5),(9.7,12.3,3))
ROWS=((.55,3.05,"shop"),(3.72,5.82,"low"),(5.94,7.95,"high"))


def lites():
    n=0
    for a,b,count in BAYS:
        for j in range(count):
            yield n,a+(b-a)*(j+.5)/count,(b-a)/count,(a+b)/2
            n+=1


def front(m):
    w=m.wall((FRONT,-WIDTH/2),(FRONT,WIDTH/2))
    c=WIDTH/2
    for n,s,width,middle in lites():
        door=4.85<s<9.35
        for z,top,row in ROWS:
            if row=="shop":
                if door:continue
                paint=SHOP if n in (0,2,9) else DARK
            else:
                paint=ROOM if (5*n+(row=="high")*3)%7<2 else DARK
            w.panel(s,z,width-.02,top-z,paint,.04)
    # Limestone jambs on a granite plinth, then metal and stone overhead.
    for s in (.95,WIDTH-.9):
        size=1.9 if s<c else 1.8
        w.box(s,-1.2,size,.44,2.1,BASE,.22)
        w.box(s,.9,size,.4,7.1,STONE,.2)
    w.box(c,8,WIDTH,.5,.47,OLIVE,.25)
    w.box(c,8.47,WIDTH,.4,1.95,STONE,.2)
    w.box(c,10.42,WIDTH,.46,.46,OLIVE,.23)
    w.box(c,10.88,WIDTH,.62,.32,OLIVE,.31)
    for s in (4.675,9.525):
        w.box(s,0,.35,.3,8,OLIVE,.15)
    # Paired brass doors sit below the canopy, with one pair in each half.
    w.panel(7.1,.12,4.5,3.05,BRONZE,.03)
    for j in range(4):
        s=5.47+j*1.0867
        w.panel(s,.42,.76,1.95,SHOP if j in (0,2) else DARK,.075)
    w.box(7.1,-1.2,10.4,.34,1.32,BASE,.17)
    for s in (3.2,11):
        w.box(s,.12,2.6,.24,.43,OLIVE,.12)
    # Lidar puts the canopy top at 3.66 m and its lip at local x 32.7.
    m.box(31.61,-.4,3.05,2.22,5,.61,"77765c")
    if not m.detail:
        return
    for a,b,count in BAYS:
        for j in range(count+1):
            s=a+(b-a)*j/count
            w.box(s,3.6,.075,.12,4.4,OLIVE,.09)
            if count==3:w.box(s,.55,.06,.1,2.6,OLIVE,.08)
        mid=(a+b)/2
        for z,h in ((3.05,.67),(5.82,.12),(7.92,.1)):
            w.box(mid,z,b-a,.15,h,OLIVE,.075)
    for z in (4.75,6.95):
        w.panel(7.1,z,10.4,.045,OLIVE,.055)
    # Door pulls and the blank brass header.
    w.box(7.1,2.58,4.42,.14,.38,BRONZE,.1)
    for s in (5.9,6.13,8.08,8.31):
        w.box(s,1.04,.045,.09,.72,BRONZE,.12)
    # Panel joints in the two metal bands, one quiet reveal in the frieze.
    for j in range(1,9):
        w.panel(j*WIDTH/9,10.45,.035,.42,"5f604d",.47)
        w.panel(j*WIDTH/9,8.03,.035,.4,"5f604d",.51)
    w.panel(c,8.67,WIDTH-.7,.05,"b9ad9d",.415)
    w.panel(c,10.17,WIDTH-.7,.05,"b9ad9d",.415)
    for s in (.95,WIDTH-.9):
        w.panel(s,2.05,.62,.42,"434845",.42)
    m.box(31.61,-.4,3.66,2.36,5.14,.08,"6c6c55")
    for x in (31.15,32.45):
        for j in range(12):
            m.box(x,-2.65+j*.41,2.965,.11,.11,.09,lit("ffd187"))
    m.light(32.1,-.4,1.1,4.6,"ffc27a")


def eagle(m):
    """A simplified bird for the 1898 station eagle, about 4 m across."""
    iron="6d4c39"
    wing="805b43"
    m.box(29.02,.05,10.95,1.15,1.15,.36,STONE)
    m.ellipsoid(29.02,.05,11.8,.55,.55,.53,"c9c3b5",10 if m.detail else 6,6 if m.detail else 4)
    m.ellipsoid(29.02,.05,12.83,.42,.4,.72,iron,8 if m.detail else 5,5 if m.detail else 3)
    m.ellipsoid(29.12,-.08,13.62,.23,.2,.27,"d5c7ad",7 if m.detail else 5,4 if m.detail else 3)
    if m.detail:
        m.beam((29.24,-.2,13.6),(29.42,-.4,13.49),.09,"c49a4c",5,.015)
        for y in (-.14,.24):
            m.beam((29.12,y,12.35),(29.2,y,12.1),.12,"c49a4c",5,.17)
        m.prism([(28.55,-.18),(28.78,-.24),(28.78,.34),(28.55,.28)],11.98,12.6,iron)
    for side in (-1,1):
        # Two shallow planes describe the shoulder and the outer feathers.
        def at(u,z,x=29.02):return x,.05+side*u,z
        root=at(.22,13.3),at(.24,12.45)
        elbow=at(1.02,13.78,28.86),at(.98,12.62,28.8)
        tip=at(2,13.62,28.72),at(1.72,12.98,28.66)
        for a,b in ((root,elbow),(elbow,tip)):
            m.quad(a[0],a[1],b[1],b[0],wing)
            m.quad(*[(x-.09,y,z) for x,y,z in (b[0],b[1],a[1],a[0])],iron)
            m.quad(a[0],b[0],*[(x-.09,y,z) for x,y,z in (b[0],a[0])],wing)
        if m.detail:
            for j in range(6):
                u=.62+j*.22
                m.beam(at(u,13.14+.035*j,28.98-.05*j),at(u+.1,12.38+.09*j,28.93-.05*j),
                       .085,wing,4,.045)


def roof(m):
    # Three screened air handlers, each with a short north stub. Heights
    # are separate because the eastern set stands about half a metre taller.
    for a,b,top,n0,n1 in ((-21.7,-11.25,14.18,-19.25,-17.05),
                          (-9.45,1.2,14,-7.5,-5.2),
                          (4.75,15.5,14.56,6.9,9.45)):
        m.box((a+b)/2,-2.2,DECK,b-a,3.6,top-DECK,UNIT,bottom=False)
        m.box((n0+n1)/2,.725,DECK,n1-n0,2.25,top-.08-DECK,"a3a298",bottom=False)
        if not m.detail:continue
        for wall in (m.wall((a,-4),(b,-4)),m.wall((b,-.4),(a,-.4)),m.wall((b,-4),(b,-.4))):
            count=max(2,round(wall.length/1.75))
            for j in range(1,count):
                s=j*wall.length/count
                x,y=wall.xy(s)
                if y>-.5 and n0-.2<x<n1+.2:continue
                wall.panel(s,DECK+.12,.07,top-DECK-.24,"888a85",.035)
        south=m.wall((a,-4),(b,-4))
        for j in range(4):
            south.panel(south.length*(j+.5)/4,DECK+.75,1.65,1.25,STEEL,.05)
        # The overhead photo shows plain lids, so only casing joints here.
        for j in range(1,4):
            m.box(a+(b-a)*j/4,-2.2,top,.09,3.6,.05,"949690",bottom=False)
    # Low supply duct along the hotel side, with its two measured lengths.
    for a,b in ((-24,-11.3),(-9.4,1.4)):
        m.box((a+b)/2,-5.6,DECK+.35,b-a,1.3,1.27,"989b98")
        if m.detail:
            for j in range(1,6):
                m.box(a+(b-a)*j/6,-5.6,DECK+.31,.1,1.38,1.35,"858a88")
            for j in range(3):
                x=a+(b-a)*(j+.5)/3
                m.box(x,-4.45,DECK+.65,.75,1,.75,"989b98")
    for x,y,w,d,top in ((-19.6,4.55,4.5,2.4,13.48),(10.5,4,3.7,1.4,13.32)):
        m.box(x,y,DECK,w,d,top-DECK,"999a92",bottom=False)
        if m.detail:
            m.box(x,y,top,w+.16,d+.16,.12,STEEL)
            m.wall((x-w/2,y-d/2),(x+w/2,y-d/2)).panel(w/2,DECK+.05,.95,2.05,STEEL,.04)
    # A narrow line of returns at 15.07 m reads as an equipment frame.
    m.box(-2.8,2.65,14.86,45.6,.24,.21,STEEL)
    for j in range(10 if m.detail else 4):
        x=-25.4+j*(45.2/(9 if m.detail else 3))
        m.box(x,2.65,DECK,.16,.16,14.86-DECK,STEEL,bottom=False)
    if not m.detail:
        return
    m.box(-2.8,2.65,12.9,45.6,.1,.12,STEEL)
    # Guard behind the cornice, interrupted by the eagle.
    for a,b in ((-6.9,-1.25),(1.35,6.9)):
        for z in (11.48,11.98):
            m.box(29.75,(a+b)/2,z,.05,b-a,.05,"4d5350")
        for j in range(8):
            m.box(29.75,a+.03+(b-a-.06)*j/7,DECK,.05,.05,1.03,"4d5350",bottom=False)
    for x,y in ((-26.5,-3),(3.2,4.8),(19,-3),(22,3.8),(25.4,-4)):
        m.column(x,y,DECK,.19,.7,STEEL,7)
        m.column(x,y,DECK+.7,.32,.13,"92978f",7)
    m.box(22.5,-2,DECK,1.15,1.15,.55,"92978f",top=STEEL)


def build(m):
    m.prism(rectangle(.27,0,60.46,WIDTH),-3,DECK,"a59b8c",cap=ROOF)
    front(m)
    eagle(m)
    roof(m)
