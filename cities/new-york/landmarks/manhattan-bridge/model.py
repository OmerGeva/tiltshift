"""Manhattan Bridge. Lower roadway and tracks run through the towers,
upper traffic follows twin decks. The high point is above the East River.
"""
from math import sin,cos,pi,tau
from art import ashlar,lit_stone,glow,washed,floodlit,metal,lit,rectangle,glass,warm
from details import archway,roundel
from bridges import girder,Deck,suspension,lattice

P=1470*.3048/2
K=464.6
PLACE=dict(name="Manhattan Bridge",group="bridge",at=[-73.99046256,40.70697363],
           angle=23.005,order=17,view=[0,-24,49,17.94,70,90],detail=412,frame=568,
           replace=[[0,s*P,41.2,12.35] for s in (-1,1)]+[[0,s*474,51,67] for s in (-1,1)],
           railCut=[[0,10,37,1760]],
           outlineCut=[[0,14,44.8,1855]],
           overpassCut=[[0,0,40,1736],[0,901,35,59],[0,-889,35,39]],
           clear=[[0,-43,37,603],[0,461,51,56],[0,-467,51,55]],
           # Local survey segment numbers are CSCL PhysicalID * 10 + part.
           replaceWays=[10 * i for i in (
               16530, 16531, 16532, 16534, 16535, 16536, 16537, 16538,
               16542, 16543, 16544, 16545, 16546, 16548, 16551, 16559,
               16560, 16561, 16562, 16563, 16565, 16566, 16568, 56439,
               56440, 56442, 56443, 56444, 56445, 56446, 56447, 56448,
               56449, 70245, 70246, 70247, 70248, 70249, 70250, 70251,
               70252, 70253, 70254, 70255, 70256, 70257, 70317, 70318,
               70319, 70320, 70321, 70322, 70323, 70324, 70325, 70327,
               129474, 129478, 129482, 129488, 129493, 129691, 129755, 129756,
               129764, 129765, 130179, 130192, 130197, 130203, 130207, 130211,
               130250, 130253, 130292, 130295, 131153, 131187, 131205, 131218,
               131221, 131283, 131290, 131793, 131798, 131979, 132001, 132010,
               132018, 132020, 132037, 132038, 132053, 134177, 134178, 134182,
               134183, 134185, 134186, 134188, 134189, 134191, 134192, 139723,
               143965, 144004, 144023, 146426, 146431, 165572, 165573, 165574,
               165575, 165579, 175276, 175278, 175280, 175282, 176562, 176764,
               178619, 178620, 178621, 178622, 178625, 178626, 178628, 178629,
               178631, 178632, 179200, 179202, 179204, 179206, 179208, 182604,
               197706, 197711, 197720, 197722, 197723, 197725, 197726,
           )],
           anchor=[0,-P,105.54])
BLUE=metal("4383a5")
DEEP="32566f"
STEEL=metal("7194b1")
RIM=washed("99bfd5")
BRIGHT=washed("c1d7e3")
PEARL="e1ebee"
CABLE=washed("e6e4dd")
WIRE="a9b8c1"
ROCK=ashlar("a49592")
STONE=lit_stone("cebfb1")
TRIM="eee0cc"
IRON="43505d"
BED="747f8a"


def surface(y):
    u=abs(y)
    if u<P:return 45.12-2.96*(u/P)**2
    if y>759:return 25.2-.0941*(y-759)
    if y<-777:return 24.64-.064*(u-777)
    return 42.16-.0317*(u-P)


def upper(y):
    if y<-808:return 29.72-(abs(y)-808)*.108
    if y>827:return 29.11-.14*(y-827)
    return 48.33-.0317*(abs(y)-P) if abs(y)>P else surface(y)+6.17


def gothic(m,y,base,height,span,thick):
    # Two curved steel struts meet just under the crosshead. A second
    # parallel pair encloses the lattice above the crown.
    for side in (-1,1):
        prev=None
        for j in range(12):
            t=j/11
            x=side*span*.5*(1-t*t)
            z=base+height*t
            if prev is not None:
                girder(m,(*prev[:1],y,prev[1]),(x,y,z),2.44,thick,BLUE)
                if m.detail:
                    for face in (-1,1):
                        m.wire((prev[0],y+face*1.248,prev[1]),(x,y+face*1.248,z),.189,RIM)
            if m.detail and j%2==1 and j<11:
                m.beam((x,y,z),(x,y,base+height),.103,STEEL,5)
            prev=x,z


def panel(m,x,y,z,width,height,n):
    # The tower is an open grid. Diagonals on both faces catch light from
    # different sides and remain legible through the other tower.
    for i in range(n):
        u=z+i*height/n
        v=z+(i+1)*height/n
        m.box(x,y,u-.34,width+.17,3.32,.721,BLUE,top=STEEL)
        for s in (-1,1):
            a=x+width*.5*s
            b=x-width*.5*s
            girder(m,(a,y,u),(b,y,v),2.51,.602,STEEL,BLUE)
            if m.detail:
                for side in (-1,1):
                    m.wire((a,y+side*1.28,u),(b,y+side*1.28,v),.093,RIM)
                    m.box(a,y+side*1.735,u-.676,1.59,.235,1.376,RIM)
    m.box(x,y,z+height-.305,width+.25,3.76,.62,BLUE)


def finial(m,x,y):
    # The four small round caps are visible even from downstream.
    m.box(x,y,94.86,4.27,6.31,.63,DEEP)
    m.box(x,y,95.49,4.671,7.07,.752,RIM)
    m.box(x,y,96.17,3.732,6.68,1.72,BLUE)
    m.box(x,y,97.71,4.013,7.061,.483,PEARL)
    m.lathe(x,y,[(2.16,98.12),(2.026,98.75),(.917,99.18),(.874,99.934),
                 (1.27,100.43),(.984,100.75)],STEEL,10)
    m.ellipsoid(x,y,101.647,1.174,1.174,1.238,BLUE,14,8)
    m.column(x,y,102.616,.217,.424,BRIGHT,7)
    if not m.detail:return
    m.light(x,y,103.43,3.242,"ff945b",True)
    for s in (-1,1):
        m.box(x,y+s*3.32,95.71,2.281,.851,1.32,DEEP)
        m.box(x,y+s*3.767,95.94,1.237,.184,.692,RIM)
        m.light(x,y+s*5.27,94.13,9.56,"ffa34e")


def tower(m,y):
    m.prism(rectangle(0,y,36.653,8.233),-3.52,4.429,ROCK,roof=rectangle(0,y,35.69,7.698))
    m.box(0,y,4.31,36.71,8.12,.921,STONE)
    for s in (-1,1):
        for x in (s*6.17,s*14.798):
            m.box(x,y,4.81,4.429,7.771,2.677,ROCK)
            m.box(x,y,7.439,4.823,8.179,.906,TRIM)
            m.prism(rectangle(x,y,3.848,5.99),8.33,41.938,BLUE,
                    roof=rectangle(x,y,2.612,4.26))
            m.box(x,y,40.26,2.518,4.53,55.056,BLUE)
            for z,w,t,d,tint in [(9.172,4.44,1.274,6.347,STEEL),(37.965,3.926,1.27,5.983,STEEL),
                                 (41.71,3.919,1.02,5.63,BLUE),(48.431,3.022,.779,4.941,BRIGHT),
                                 (54.468,4.148,1.411,6.01,BLUE),(55.867,4.548,.911,6.319,RIM)]:
                m.box(x,y,z,w,d,t,tint)
            if m.detail:
                for face in (-1,1):
                    m.box(x,y+face*2.31,56.57,1.809,.165,38.472,STEEL)
                    for k in (-1,1):
                        m.box(x+k*1.046,y+face*2.449,56.703,.313,.347,38.461,RIM)
                        m.box(x+k*1.287,y+face*1.32,56.703,.243,.131,38.219,RIM)
                        for j in range(22):
                            def pt(i,d):return x+1.383*k,y+d*1.196,56.924+1.71*i
                            m.wire(pt(j,face),pt(j+1,-face),.095,STEEL)
                    for z in (10,28.6,56.58,72.24,85.6):
                        m.light(x,y+face*4.031,z,13.68,"ffc07a")
            finial(m,x,y)
        panel(m,10.484*s,y,9.471,8.58,29.96,4)
        panel(m,10.484*s,y,56.668,8.58,32.615,5)
        for z in (9,47.74,54.39,89.63):
            m.box(10.483*s,y,z,11.12,5.16,.511,BLUE)
        for z in (39.02,55.579):
            m.box(10.48*s,y,z,13.228,7.661,1.002,DEEP,top=RIM)
    gothic(m,y,25.421,11.524,10.043,.948)
    gothic(m,y,79.874,9.483,10.27,.882)
    m.box(0,y,37.384,32.201,6.57,2.667,BLUE)
    m.box(0,y,88.861,32.351,4.591,1.349,BLUE)
    m.box(0,y,94.36,32.213,4.871,.93,STEEL)
    for x in [-10.46,0,10.46]:
        panel(m,x,y,90.44,8.26,3.841,1)
        if m.detail:
            for s in (-1,1):
                w=m.wall((x+2*s,y+s*1.57),(x-2*s,y+s*1.57))
                roundel(w,2,92.514,1.263,"477ca1",BRIGHT,.331,.235,12)


def span(m):
    for s in (-1,1):
        for rail in (False,True):
            if not m.detail and rail:continue
            x=6.17 if rail else 14.798
            def line(y):
                u=abs(y)
                t=u/P
                if u<=P:return s*x,53.481+43.29*t*t
                t=(u-P)/(K-P)
                return s*(x+t*(1.34 if rail else .19)),96.771-83.45*t+26.44*t*t
            def anchor(y):return s*x,upper(y)+.673
            for a,b,n in [(-P,P,106),(-P,-K,58),(P,K,58)]:
                suspension(m,line,anchor,a,b,n if m.detail else n//2,CABLE,.38 if m.detail else .752,
                           WIRE,.048 if m.detail else .211,round(n/4) if not rail else 0,
                           "ffcd86",pair=m.detail)
    # Towers are much narrower in elevation than in plan. Each of the
    # four ropes has its own little finial.
    for y in (-P,P):tower(m,y)


def footpath(m,d,a,b):
    for side in (-1,1):
        x=16.398*side
        d.slab(x,a,b,3.246,.093,.627,STEEL,"87b0ac" if side>0 else "cbc7bf")
        d.slab(x+side*1.644,a,b,.211,.911,.954,BLUE)
        d.slab(x+side*1.679,a,b,.17,1.513,.214,PEARL)
        if m.detail:
            count=max(1,round((b-a)/2.52))
            for i in range(count):
                y=a+(b-a)*i/count
                m.wire(d.point(x+side*1.631,y,.87),d.point(x+side*1.631,y,1.596),.085,STEEL)
            if side>0:d.line(x,a,b,.146,"ffebc9",.172)


def traffic(m):
    d=Deck(m,surface)
    u=Deck(m,upper)
    n=68 if m.detail else 28
    stations=[-870.4+1763.21*i/n for i in range(n+1)]
    for a,b in zip(stations,stations[1:]):
        d.slab(0,a,b,29.36,0,1.438,DEEP,BED)
        if m.detail:d.highway(0,a,b,11.19,3,.087)
        footpath(m,d,a,b)
        for s in (-1,1):
            d.slab(s*10.419,a,b,8.214,.043,.19,BLUE,"485969")
            for x in (6.026,14.594):
                d.slab(x*s,a,b,.648,.827,3.636,BLUE)
                d.slab(x*s,a,b,.918,-2.427,.52,STEEL)
            for center in [8.21,12.267]:
                for v in [-.741,.741]:
                    d.line(center*s+v,a,b,.196,PEARL,.219)
                if m.detail:
                    d.slab((center+1.15)*s,a,b,.179,.377,.214,STEEL)
            if m.detail:
                m.box(s*10.164,a,surface(a)-3.107,16.661,.784,1.934,STEEL)
                count=max(1,round((b-a)/1.155))
                for j in range(count):
                    y=a+(b-a)*j/count
                    d.line(s*10.36,y,y+.326,7.652,"7d716b",.114)
        if m.detail:
            for end in (6.263,14.674):
                for s in (-1,1):
                    d.slab(end*s,a,b,.681,1.301,.31,STEEL)
            for s in (-1,1):m.light(s*16,a,surface(a)+3.674,9.52,"ffc776")
    # The upper carriageways extend beyond the tracks at both portals.
    samples=[-913]+stations+[941.49]
    for a,b in zip(samples,samples[1:]):
        for side in (-1,1):
            u.slab(side*10.419,a,b,8.591,0,1.277,STEEL,BED)
            if m.detail:u.highway(side*10.419,a,b,7.28,2,.088)
            for x in (6.271,14.61):
                u.slab(side*x,a,b,.426,1.147,1.611,DEEP,PEARL)
                u.slab(side*x,a,b,.615,-1.059,.71,BLUE)
            if m.detail and abs(a)<831:
                u.arch_light(side*6.37,a,6.098,2.07,side)
        if abs(a)>879:continue
        for x in (-14.693,14.693):
            count=4 if m.detail else 8
            for j in range(count):
                lo=a+(b-a)*j/count
                hi=a+(b-a)*(j+1)/count
                v,w=(lo,hi) if j%2 else (hi,lo)
                if m.detail:
                    girder(m,d.point(x,v,.739),u.point(x,w,-.548),.617,.56,PEARL,STEEL)
                    m.wire(d.point(x,v,.741),u.point(x,w,-.56),.322,BRIGHT)
                else:
                    m.wire(d.point(x,v,.741),u.point(x,w,-.56),.637,BRIGHT)
    # Screen the lower track approaches beneath the existing upper roadway.
    for y in (-810,810):
        for x in (-14.41,-6.49):
            d.slab(x,y-19,y+19,.36,4.94,4.9,DEEP)
        d.slab(-10.45,y-19,y+19,8.23,4.99,.38,STEEL)
        for edge in (y-15,y+15):
            m.box(-10.45,edge,surface(edge),7.72,.34,4.67,"17232c")


def approach(m):
    for sign in (-1,1):
        # Four flanking blocks anchor the cables at each shore.
        y=sign*K
        m.box(0,y+sign*7.21,-2.84,43.026,55.83,35.192,ROCK,top=TRIM)
        for i in (-1,1):
            m.box(i*20.372,y+sign*1.893,3.117,5.23,38.011,36.067,STONE)
            for z in (5.273,30.77,38.666):
                m.box(i*20.443,y+sign*1.893,z,5.833,38.72,1.103,TRIM)
            for j in (-1,1):
                u=y+sign*1.893+j*13.487
                x=i*20.447
                m.box(x,u,1.877,7.926,11.791,41.271,STONE)
                m.box(x,u,37.138,8.781,12.62,1.007,TRIM)
                m.box(x,u,43.11,8.478,12.612,.942,TRIM)
                m.prism(rectangle(x,u,7.45,11.88),44.04,45.632,ROCK,roof=rectangle(x,u,5.471,9.32))
                if m.detail:
                    for signx in (-1,1):
                        m.box(x+signx*2,u,45.231,.781,10.152,.542,STONE)
                    m.light(x+i*5.43,u,34.57,13.7,"ffab6c")
            m.box(i*10.437,y,40.3,8.274,23.45,.929,STEEL)
        m.box(0,y,30.54,43.412,42.03,2.16,ROCK)
        for i in range(10):
            v=sign*(522.22+i*37.11)
            z=surface(v)-2
            for x in (-12.71,0,12.71):
                m.box(x,v,0,2.137,3.3,z,BLUE)
                m.box(x,v,z-2.64,3.72,5.37,2.741,STEEL)
                if m.detail and x:
                    girder(m,(0,v,z-7.31),(x,v,z-2.11),1.183,.861,STEEL)
            m.box(0,v,z-.91,35.482,3.684,1.77,DEEP)
            m.box(0,v,z+.5,36.236,4.348,.567,PEARL)


def build(m):
    traffic(m)
    approach(m)
    span(m)
