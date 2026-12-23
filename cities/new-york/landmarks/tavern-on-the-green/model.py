"""The former Sheepfold. Local -Y opens onto the garden and West Drive."""
from math import cos, sin, pi, tau
from art import brick, shingle, glass, warm, metal, lit, washed, pavers, circle

PLACE = dict(name="Tavern on the Green", at=[-73.97762323, 40.77218016], angle=74,
             group="attraction", view=[0,-5,3.4,19.18,43,-84], detail=72,
             anchor=[0,10,11], replace=[[0,0,37,35]],
             clear=[[0,-6,55,36], [0,17,32,16], [21,-26,10,10], [-1,-30,9,10]])

WALL = brick("b45d44")
IVORY = washed("ffe2b7")
BAND = "dcaf82"
SLATE = shingle("556172")
RIDGE = metal("364449")
IRON = "2a4041"
COPPER = metal("56817b")
PANE = warm("485d60")
LAMP = lit("ffb451")


def build(m):
    def box(x,y,z,w,d,h,color):
        m.box(x,y,z,w,d,h,color,bottom=False)

    def bays(a,b,n):
        wall = m.wall(a,b)
        length = wall.length
        for z,h,color in ((.3,.55,BAND),(4.65,.22,IVORY),(5.18,.36,IVORY)):
            wall.box(length/2,z,length,.19,h,color,.03)
        for i in range(n):
            u = length*(i+.5)/n
            if m.detail:
                wall.arch(u,1,2.24,3.43,IVORY,.09,8)
                wall.arch(u,1.14,1.94,3.13,IRON,.14,8)
                wall.arch(u,1.23,1.67,2.92,PANE,.19,8)
                wall.panel(u,1.23,.1,2.91,IRON,.24)
                wall.panel(u,3.26,1.82,.12,IRON,.24)
                wall.box(u,.92,2.35,.4,.16,IVORY,.16)
                wall.box(u,4.23,.34,.24,.32,BAND,.1)
                wall.box(u,4.91,.28,.48,.29,IRON,.19)
            else:
                wall.panel(u,1,1.85,3.1,PANE,.12)
            if i and m.detail:
                wall.box(u-length/n/2,.6,.49,.46,4.6,WALL,.1)
                wall.box(u-length/n/2,3.2,.55,.52,.19,IVORY,.1)

    def gable(left,right,h):
        mid = tuple((a+b)/2 for a,b in zip(left,right))
        apex = (*mid,h)
        m.tri((*left,5.5),(*right,5.5),apex,WALL)
        face = m.wall(left,right)
        u = face.length/2
        face.box(u,5.48,2*u+.4,.42,.23,IVORY,.14)
        face.arch(u,5.98,1.65,2.12,BAND,.09,8)
        face.arch(u,6.09,1.32,1.82,PANE,.16,8)
        for pt in (left,right):
            m.beam((*pt,5.55),apex,.18,IVORY,5)
        if m.detail:
            face.panel(u,6.07,.1,1.86,IRON,.2)
            face.panel(u,7.2,1.4,.1,IRON,.2)
            for k in (-2,-1,0,1,2):
                face.box(u+k*.44,8.34,.25,.14,.25,IVORY,.06)

    def wing(rows,counts):
        # Each cross section meets the next one at a mitred bend.
        for i,((a,b),(c,d)) in enumerate(zip(rows,rows[1:])):
            m.prism([a,b,d,c],-3,5.5,WALL,cap=False)
            bays(c,a,counts[i])
            bays(b,d,counts[i])
            r = tuple((x+y)/2 for x,y in zip(a,b))+(9.35,)
            t = tuple((x+y)/2 for x,y in zip(c,d))+(9.35,)
            m.quad((*a,5.5),r,t,(*c,5.5),SLATE)
            m.quad(r,(*b,5.5),(*d,5.5),t,SLATE)
            m.beam(r,t,.18,RIDGE,5)
            if m.detail:
                # Bands of contrasting slate on both sides of the hip.
                for left,right in ((a,c),(b,d)):
                    def slope(f):
                        return [(u+(v-u)*f,w+(q-w)*f,5.61+3.85*f)
                                for (u,w),(v,q,_) in ((left,r),(right,t))]
                    for f,width in ((.18,.07),(.3,.025),(.77,.045)):
                        m.quad(*slope(f),*reversed(slope(f+width)),shingle("758087"))
                m.beam((*a,5.5),r,.11,RIDGE,4)
                m.beam((*b,5.5),r,.11,RIDGE,4)
        a,b = rows[0]
        bays(a,b,2)
        gable(a,b,9.35)

    wing([((-27.1,-22.3),(-19.5,-22.3)),((-27.1,-3.8),(-19.5,-7.3)),
          ((-14.4,8.9),(-7.6,3.4))],[4,4])
    wing([((17.4,-30.3),(25.3,-30.3)),((17.4,-7.8),(25.3,-5.3)),
          ((6,4.8),(13.3,8.5))],[6,4])

    # Long central hall with two cross gables framing the conservatory.
    box(-.55,15.95,-3,27.9,15.5,8.5,WALL)
    bays((13.4,23.7),(-14.5,23.7),7)
    bays((-14.5,23.7),(-14.5,8.2),4)
    bays((13.4,8.2),(13.4,23.7),4)
    for y,other in ((8.2,23.7),(23.7,8.2)):
        a,b = (-14.5,13.4) if y<other else (13.4,-14.5)
        m.quad((a,y,5.5),(b,y,5.5),(b,15.95,10.63),(a,15.95,10.63),SLATE)
        m.tri((b,y,5.5),(b,other,5.5),(b,15.95,10.63),WALL)
    box(-.55,15.95,10.5,28,.36,.3,RIDGE)
    for x in (-10.65,9.55):
        box(x,8.85,-3,7.66,8,8.48,WALL)
        gable((x-3.85,4.85),(x+3.85,4.85),10.35)
        for side in (-1,1):
            u = x+side*3.85
            m.quad((u,4.85,5.5),(x,4.85,10.35),(x,15.9,10.35),(u,15.9,5.5),SLATE)
        box(x,10.37,10.25,.29,11.05,.22,RIDGE)
    # Ventilating dormers in the rear slope.
    for x in (-9,-.55,7.9):
        box(x,20.5,6.2,3.1,3,2.15,WALL)
        m.tri((x-1.55,22,8.35),(x+1.55,22,8.35),(x,22,9.85),WALL)
        for dx in (-1.7,1.7):
            m.quad((x+dx,22.2,8.28),(x,22.2,9.94),
                   (x,16.9,9.94),(x+dx,16.9,8.28),SLATE)
            m.beam((x+dx,22.2,8.28),(x,22.2,9.94),.11,IVORY,4)
        box(x,22.04,7.05,1.86,.15,1.45,IVORY)
        box(x,22.14,7.18,1.54,.12,1.18,PANE)
        box(x,22.22,7.18,.1,.1,1.18,IRON)
    for x,y,z in [(-23.3,-12,10.4),(21.35,-19,10.2),(-7,16,12.45),(6,16,12.45)]:
        box(x,y,7,1.55,1.2,z-7,WALL)
        box(x,y,z,1.87,1.52,.27,BAND)
        box(x,y,z+.27,1.7,1.35,.34,WALL)
        if m.detail:
            for dx in (-.4,.4):
                m.column(x+dx,y,z+.61,.26,.55,"9b503b",8,.21)
                m.column(x+dx,y,z+1.16,.28,.12,IRON,8)

    # Round bay facing the West 67th Street approach.
    ring = circle(19.65,1.1,5.77,20)
    m.prism(ring,-3,5.48,WALL,cap=False)
    for k in range(14):
        w = m.wall(ring[k-3],ring[k-2])
        w.panel(w.length/2,1.1,1.42,3.55,IVORY)
        w.panel(w.length/2,1.26,1.22,3.2,PANE,.11)
        if m.detail:
            w.panel(w.length/2,3.65,1.32,.12,IRON,.16)
    m.column(19.65,1.1,5.32,6,.32,IVORY,20)
    m.column(19.65,1.1,5.64,6.12,3.85,SLATE,20,.6)
    m.column(19.65,1.1,9.49,.68,1.28,COPPER,10,.06)

    # Glass dining room with a fine iron frame.
    box(-.8,4.1,-3,13.6,8.2,7.94,warm("65858a"))
    for a,b,n in [((-7.6,0),(6,0),9),((6,0),(6,8.2),5),((-7.6,8.2),(-7.6,0),5)]:
        w = m.wall(a,b)
        for i in range(n+1):
            w.box(w.length*i/n,.28,.14,.21,4.72,IRON,.06)
        for z in (.4,3.73,4.82):
            w.box(w.length/2,z,w.length,.22,.14,IRON,.06)
    box(-.8,4.08,4.95,14,8.44,.22,RIDGE)
    m.quad((-7.6,0,5.18),(6,0,5.18),(6,8.2,6.83),(-7.6,8.2,6.83),glass("79a6ab"))
    for x in (-7.6,6):
        m.tri((x,0,5.17),(x,8.2,5.17),(x,8.2,6.83),PANE)
    for i in range(10):
        x = -7.6+13.6*i/9
        m.beam((x,0,5.21),(x,8.2,6.86),.092,IRON,4)
    for j in range(5):
        box(-.8,j*2.05,5.19+j*.4125,13.7,.13,.1,IRON)

    # Paired doors and striped canvas shade over the garden entry.
    for x in (-1.55,-.05):
        box(x,-.16,.32,1.49,.18,3.4,IRON)
        box(x,-.27,.87,1.26,.08,2.62,warm("496568"))
        box(x,-.34,1.7,.98,.1,.09,BAND)
    for i in range(11):
        x = -3.55+i*.5
        fabric = "23554b" if i%2 == 0 else "fff3da"
        m.quad((x,-1.8,3.35),(x+.5,-1.8,3.35),(x+.5,-.1,4),(x,-.1,4),fabric)
        box(x+.25,-1.8,3.08,.5,.09,.28,fabric)
    garden(m,box)


def garden(m,box):
    # Dinner terrace with a low planted perimeter and an open entry.
    patio = [(-19.5,-22.3),(-12,-26),(9,-26),(17.4,-27),(17.4,-7.8),
             (6,4.8),(-7.6,3.4),(-19.5,-7.3)]
    m.prism(patio,-3,.32,pavers("c99d82"),cap=pavers("dfc2a1"))
    for a,b in [((-19,-22),(-12,-25.5)),((-12,-25.5),(-4,-25.5)),
                ((2,-25.5),(16.8,-26.4)),((16.8,-26.4),(16.8,-22))]:
        w = m.wall(a,b)
        w.box(w.length/2,.32,w.length,1,.62,BAND)
        w.box(w.length/2,.94,w.length,.95,.8,"497548")
        if m.detail:
            for j in range(int(w.length)):
                w.box(j+.5,1.74,.83,.9,.16+.1*(j%3),"729747")
    for x,y in [(-16,-19),(-12,-23),(13,-22),(14,-7),(-16,-8),(-11,-4)]:
        m.column(x,y,.32,1.16,.73,"a35c47",10,1.35)
        m.column(x,y,1.05,1.34,.19,"537438",10)
        m.tree(x,y,1.1,5.5,"cherry")
        m.light(x,y,1.5,5,"ffc76c")
    # Garden gate, lanterns and approach to the park walk.
    with m.drape():
        box(-1,-31.25,-.25,4.4,11.5,.37,pavers("d5bd9e"))
        for side in (-1,1):
            x = -1+side*3.15
            box(x,-29,.11,1.52,5.9,.38,"456d41")
            if m.detail:
                for j in range(6):
                    box(x,-26.55-j,.49,1.43,.94,.28,"69874b")
                    for k in (-.4,0,.4):
                        m.column(x+k,-26.55-j,.77,.16,.18,
                                 "fac196" if j%2 else "db6963",5)
    for x in (-3.55,1.55):
        box(x,-25.4,-1,.86,.9,2.65,WALL)
        box(x,-25.4,1.65,1,1,.18,BAND)
        m.column(x,-25.4,1.83,.14,.66,IRON,6)
        m.column(x,-25.4,2.49,.29,.64,LAMP,6,.36)
        m.column(x,-25.4,3.13,.43,.34,COPPER,6,.03)
        m.light(x,-25.4,2.74,6,"ffb869",True)
    if m.detail:
        for x in (-12,-8,-4,2,6,10):
            for y in (-5,-10,-15,-20):
                if (x,y) in [(-12,-5),(-12,-20),(10,-5),(10,-20)]: continue
                m.column(x,y,.32,.14,.78,IRON,6)
                m.column(x,y,1.1,.92,.12,"ffedcd",10)
                m.column(x,y,1.22,.12,.25,LAMP,5)
                for i in range(4):
                    a = i*pi/2
                    u,v = cos(a),sin(a)
                    m.box(x+1.14*u,y+1.14*v,.32,.5,.58,.52,"956041",a,bottom=False)
                    m.box(x+1.39*u,y+1.39*v,.84,.1,.58,.52,IRON,a,bottom=False)
    # Catenary-like swags converge on the high centre pole.
    m.column(-1,-13,.32,.16,7.8,IRON,8)
    m.column(-1,-13,8.12,.28,.44,LAMP,8)
    for i in range(16):
        a = tau*(i+.5)/16
        dx,dy = 15.25*cos(a),11.9*sin(a)
        m.column(-1+dx,-13+dy,.32,.077,4.56,IRON,5)
        prev = (-1,-13,8)
        for j in range(1,11):
            t = j/10
            x,y,z = -1+dx*t,-13+dy*t,8-3.2*t-4.4*t*(1-t)
            m.wire(prev,(x,y,z),.032,IRON)
            prev = (x,y,z)
            if m.detail or j%3 == 0:
                m.column(x,y,z-.19,.119,.21,LAMP,5)
        if i%2 == 0:
            m.light(-1+dx*.79,-13+dy*.79,3.7,9,"ffa754")
    m.light(-1,-13,3.5,12,"ffa965")
    for x in (-24,21):
        m.light(x,-24 if x<0 else -32,3,8,"ffce91")
