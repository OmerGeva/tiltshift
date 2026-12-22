"""The Empire State Building, from the Fifth Avenue portal to the antenna.
The shoulders and the two recesses in the long faces follow CityGML BIN 1015862.
"""
from math import pi, sin, cos, tau
from art import rectangle, circle, along, scale, glass, warm, window, metal, washed, lit, floodlit, masonry

PLACE=dict(name="Empire State Building",group="tower",order=5,
           at=[-73.98570527,40.74845306],angle=-28.94,
           replace=[[0,0,82,45]],view=[4.63,.16,213,15.95,63,-96],detail=52,frame=366)
X,Y=4.62,.16
LIME="efdbb9"
WARM="dfc7a3"
CREAM="fff0ce"
RIDGE="fff2d7"
DECK="bda890"
STONE="d1b599"
BRONZE="67594f"
GLASS=glass("76878a")
PANEL="968877"
IRON=metal("8194a1")
WHITE=floodlit("ffdfaf")
BEACON=lit("fc6256")


def setback(end,side,outer,inner,depth):
    """The H plan shrinks in 5 principal steps, with light wells on both sides."""
    q=[(end,0),(end,side),(outer,side),(outer,depth),(inner,depth),(inner,14.31),(0,14.31)]
    if outer==end:q=q[:1]+q[3:]
    half=q[:-1]+[(-x,y) for x,y in reversed(q)]
    ring=half[:-1]+[(x,-y) for x,y in reversed(half)][:-1]
    return [(X+x,Y+y) for j,(x,y) in enumerate(ring) if abs(x)>.01 and abs(y)>.01]


def tier(m,shape,z,top,floors,seed,stone=LIME):
    h=top-z
    m.prism(shape,z,top,stone if m.detail else masonry(stone),cap=DECK)
    m.prism(scale(shape,1.011,X,Y),top-.84,top+.14,CREAM,cap=DECK)
    for k,w in enumerate(m.walls(shape)):
        if w.length < 2.18:continue
        mid=w.length*.5
        n=max(1,round((w.length-.99)/3.09))
        step=(w.length-1.12)/n
        ph=min(1.97,step*.58)
        if not m.detail:
            if w.length>7 and z>70:
                for s in (.55,w.length-.55):w.panel(s,z,.75,h,RIDGE,.13)
            continue
        for i in range(n):
            s=.56+(i+.5)*step
            if seed==1 and k==1 and abs(s-mid)<6.76:continue
            w.panel(s,z+.75,ph+.29,h-1.86,PANEL,.074)
            for floor in range(floors):
                a=(h-1)/floors
                tone=(i*19+13*floor+k*11+floor*i*3+seed)%37
                tint=(window("78929c") if tone<4 else warm("697e86") if tone<12
                      else glass("6c7d83") if tone<20 else GLASS)
                w.panel(s,z+.72+floor*a,ph,a*.647,tint,.145)
            if i%3==0 and i>0:
                w.box(s-step*.5,z+.15,.64,.63,h+.36,RIDGE,.19)
            elif step>2.39:
                w.panel(s-step*.5,z,.49,h,RIDGE,.22)
        for side in [-1,1]:
            w.box(mid+side*(mid-.54),z,.71,.56,h+.33,RIDGE,.14)
            if top>=266 and w.length>6:
                m.light(*w.xy(mid+side*(mid-1.6),1.57),top-1,11.6,"d8a95e")
        w.box(mid,top-.77,w.length+.3,.76,.76,CREAM,.13,top=STONE)
        if top>=265:
            w.box(mid,top-.81,w.length+.21,.78,.21,washed("ffedc3"),.18)


def base(m):
    m.box(-69.46,-13.67,-1.15,20.88,23.72,17.04,WARM,top=DECK)
    body=rectangle(4.63,.63,128.43,58.05)
    tier(m,body,-.19,25.52,6,1,WARM)
    walls=m.walls(body)
    for w in walls:
        s=w.length/2
        w.box(s,4.46,w.length+.37,.77,.71,LIME,.29)
        if m.detail:
            for j in range(round(w.length/3.62)):
                a=(j+.5)*w.length/round(w.length/3.62)
                w.panel(a,.38,3.12,3.91,warm("586d73"),.37)
                w.panel(a,3.42,3.28,.29,"928670",.39)
    w=walls[1]
    s=w.length/2
    w.box(s,-1.15,15.67,2.18,27.55,LIME,.51)
    w.panel(s,0,10.41,19.14,warm("49585c"),1.67)
    w.box(s,.25,11.27,1.71,4.96,"46565b",1.71)
    for side in [-1,1]:
        for i in range(4):
            w.box(s+side*(5.18+i*.61),.36,.51,1.24,27-i*.42,CREAM,2.08-i*.25)
        w.panel(s+side*1.86,20.38,1.69,2.84,GLASS,1.72)
    if not m.detail:return
    w.box(s,24.55,8.12,.22,.45,washed("ffc968"),1.78)
    for j in range(-3,4):
        w.panel(s+j*1.53,1,.18,18,IRON,1.84)
        w.panel(s+j*1.53,.52,.21,3.37,STONE,2.62)
    for side in [-1,1]:
        m.light(*w.xy(s+side*4.11,3.56),4.96,11,"ffb45a")
    for x in [-51,-44.21,-37.5,46.41,53.22,60.3]:
        m.box(x,.4,25.58,3.86,5.71,.71,IRON)
    for signY in [-1,1]:
        for x in [-39.5,-27.6,-14.8,0,12.2,26.72,40]:
            m.light(x,signY*30.36,5.1,11.2,"f4b264")


def crown(m):
    # Chamfered observation deck and the octagonal base of the mast.
    def octagon(w,d,b):
        return [(X+x,Y+y) for x,y in [(-w+b,-d),(w-b,-d),(w,-d+b),(w,d-b),
                (w-b,d),(-w+b,d),(-w,d-b),(-w,-d+b)]]
    deck=octagon(22.25,14.35,2.48)
    m.prism(deck,299,315.5,LIME,cap=STONE)
    for w in m.walls(deck):
        s=w.length/2
        n=max(1,round(w.length/3.37))
        for j in range(n):
            a=(j+.5)*w.length/n
            w.panel(a,299.5,1.52,4.34,warm("687783"),.118)
            w.panel(a,305.06,1.38,2.11,BRONZE,.124)
            if m.detail:
                w.box(a-w.length/n*.5,299,.62,.66,17.4,WHITE,.21)
                w.panel(a,311,1.4,1.7,GLASS,.12)
        if m.detail:
            w.box(s,314.67,w.length,.77,.92,RIDGE,.21)
            for sign in (-1,1):
                m.light(*w.xy(s+sign*s*.68,4.4),307.68,16.3,"ffdba2")
    for width,depth,z,top,tint in [(22.9,15,314.8,316,WHITE),(20.31,12.76,316,322.4,GLASS),
            (20.87,13.17,322,322.93,WHITE),(16.66,10.11,322.81,328.34,IRON),
            (14.45,9.31,328.22,330.48,WHITE),(10.54,8.77,330.45,333.23,IRON)]:
        shell=octagon(width,depth,2.39)
        m.prism(shell,z,top,tint,cap="8b8780")
        if m.detail:
            for w in m.walls(shell):
                for j in range(round(w.length/2.46)):
                    w.box(.55+j*2.46,z,.29,.38,top-z,LIME,.11)
                if z==316:w.box(w.length/2,318.9,w.length+.29,.4,.77,BRONZE,.23)
    if m.detail:
        m.edge(deck,317.27,.12,IRON)
        for w in m.walls(deck):
            for j in range(round(w.length/1.95)):
                w.box(.68+j*1.95,315.92,.121,.15,1.42,IRON,.051)
        for x,y in octagon(15.2,8.5,4.2):
            m.column(x,y,328,.21,6.86,IRON,6,.085)


def mast(m):
    m.lathe(X,Y,[(8.73,332.97),(8.66,335.09),(6.72,342.57),(6.31,357.22),
        (5.96,370.14),(5.44,374.26)],IRON,24)
    m.column(X,Y,334.93,7.16,37.06,washed("e2ebe5"),16,5.34)
    for j in range(8):
        a=tau*j/8
        p,q=cos(a),sin(a)
        def pt(r,z):return X+r*p,Y+r*q,z
        for r,s,z,t in [(8.9,6.86,333.2,341.81),(6.86,5.89,341.81,370.87),(5.89,5.48,370.87,374.31)]:
            m.beam(pt(r,z),pt(s,t),.72,WHITE if j%2 else washed("e7e1d6"),5,.59)
        if m.detail and j%2==0:
            m.beam(pt(8.62,333.11),pt(11.85,333.11),.43,IRON,6)
            m.light(*pt(8.21,346.09),14.36,"cfdee4")
            for z in (343,351.44,359.25,365):
                r=7.84-(z-343)*.039
                m.beam(pt(r-.94,z),pt(r+.19,z),.22,IRON)
    for r,h,z,c in [(6.51,.75,370.38,WHITE),(5.98,4.4,371.14,GLASS),(6.13,.72,375.53,WHITE),
                     (5.26,3.71,376.19,IRON),(4.82,1.5,379.73,WHITE),(3.42,2.66,381.09,IRON)]:
        m.column(X,Y,z,r,h,c,20)
    # The original mooring mast is followed by a much narrower broadcast stack.
    m.column(X,Y,383.1,2.03,34.3,"8a8e8e",9,1.41)
    m.column(X,Y,417.3,1.03,17.83,IRON,8,.74)
    m.column(X,Y,435.12,.59,7.87,"e9d7be",8,.32)
    if m.detail:
        for j in range(4):
            a=pi*j/2
            def pt(r,z):return X+cos(a)*r,Y+sin(a)*r,z
            m.beam(pt(2.3,383.93),pt(1.94,418.19),.27,"938d86")
            for z in range(385,416,5):
                m.beam(pt(2.64,z),pt(2.46,z+4.03),.231,IRON)
        for z in (386,392,401,407,414,417,424,432,435,441):
            m.column(X,Y,z,2.51 if z<420 else 1,.58,BRONZE,10)
    for r,z in [(2.24,418.1),(.94,435.1),(.59,442.79)]:
        m.column(X,Y,z,r,.43,BEACON,9)
        m.light(X,Y,z+.43,7.91,"ff543d",True)


def build(m):
    base(m)
    tier(m,setback(46.9,20.5,35.74,14.15,25),25.52,81.23,15,2)
    tier(m,setback(35.74,20.5,35.74,14.15,25),81.23,95.31,4,3)
    tier(m,setback(34.68,14.46,28.23,8.42,20.5),95.31,115.64,5,4)
    tier(m,setback(28.23,20.5,28.23,8.42,20.5),115.64,266.22,40,5)
    tier(m,setback(26.22,18.37,26.22,10.51,18.37),266.22,299,9,6,"f7e8ca")
    crown(m)
    mast(m)
