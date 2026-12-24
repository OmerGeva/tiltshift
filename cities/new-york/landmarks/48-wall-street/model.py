"""48 Wall Street. The local axes follow the bank's two main street walls."""
from math import pi, sin, cos
from art import ashlar, glass, metal, rectangle, window

PLACE = dict(name="Bank of New York Building", at=[-74.00909619, 40.70649975],
             angle=-34.625, group="tower", view=[0, 0, 91, 17.9, 48, 61],
             anchor=[0, 0, 152], detail=80, replace=[[-1.9, -.2, 8, 8]])

stone = ashlar("decfb7")
trim = "f5e7cd"
shade = "afa18d"
roof = "918e85"
bronze = metal("544c41")
dark = glass("425866")
panes = [dark, glass("526977"), glass("374b5b"), glass("617681")]
lights = [window("ffce87"), window("ffe2af")]

# From the street corner along Wall, then up the party wall to the rear stairs.
base = [(-15,-19), (10.7,-19), (10.7,-20.8), (15,-20.8),
        (13.94,13), (9.5,13), (9.5,16), (-2,16), (-2,19.3), (-15,19.3)]
court = [(-11.3,-14.7), (10.7,-15.7), (10.7,-13.8), (14.8,-13.8),
         (13.94,13), (9.5,13), (9.5,16), (-2.6,16), (-2.6,19.3),
         (-10.5,19.3), (-10.5,15.3), (-11.3,15.3), (-11.3,5),
         (-7.7,5), (-7.7,-3.6), (-11.3,-3.6)]
shaft = [(-7.7,-10.8), (7.4,-11.6), (7.4,-8.6), (14.55,-9.2),
         (13.94,13), (9,13), (9,16), (-6.6,16), (-6.6,12), (-7.7,12)]
upper = [(-5.9,-9.7), (5.8,-10.6), (5.8,-8.5), (14.55,-9.2),
         (13.94,13), (9,13), (9,16), (-4.4,16), (-4.4,11), (-5.9,11)]
tower = [(-5.9,-8.5), (5.2,-8.5), (5.2,-3.1), (14.3,-3.7),
         (13.94,13), (9,13), (9,16), (-2.6,16), (-2.6,10.2), (-5.9,10.2)]


def rooms(m, w, bays, z, top, floors, face, groups=()):
    step = (w.length-1)/bays
    rise = (top-z)/floors
    width = min(1.66, step*.62)
    for i in range(bays):
        x = .5 + (i+.5)*step
        for k in range(floors):
            seed = (i*37 + k*71 + face*29 + k*i*11 + int(z)) % 97
            color = lights[seed%2] if seed < 23 else panes[seed%4]
            y = z + (k+.19)*rise
            h = rise*.57
            w.panel(x,y,width,h,color,.09)
            if m.detail:
                w.panel(x,y-.14,width+.26,.15,trim,.14)
                w.panel(x,y+.64*h,width,.085,bronze,.15)
                w.panel(x,y,.075,h,bronze,.16)
                w.panel(x,y+h,width+.19,.13,shade,.12)
    for i in groups:
        x = .5+i*step
        if m.detail:
            w.box(x,z,.59,.28,top-z,trim)
            w.box(x,top-.66,.87,.41,.39,shade)
        else:
            w.panel(x,z,.55,top-z,trim,.16)


def belt(w, z, height=.42):
    w.box(w.length/2,z,w.length+.32,.62,height,trim)
    if w.model.detail:
        w.panel(w.length/2,z-.19,w.length,.19,shade,.12)


def banking_hall(m,w,n):
    step = w.length/n
    for i in range(n):
        x = step*(i+.5)
        door = (n==5 and i in (2,4)) or (n==8 and i==0)
        w.panel(x,0 if door else 1.05,3 if door else 2.5,4 if door else 2.5,
                bronze if door else dark,.12)
        if door:
            for dx in (-.86,0,.86):
                w.panel(x+dx,.15,.72,3.24,lights[0],.19)
            w.box(x,4,3.9,.96,.38,trim)
        span = min(3.7,step*.68)
        if i in (0,n-1):
            w.panel(x,5.9,2.25,5,dark,.16)
            w.panel(x,11.5,2.25,1.45,dark,.16)
        else:
            w.arch(x,5.6,span+.56,8,shade,.14)
            w.arch(x,5.85,span,7.38,dark,.22)
            if m.detail:
                spring = 13.23-span/2
                for j in range(1,8):
                    a = j*pi/8
                    m.beam(w.pt(x,spring,.29),w.pt(x+cos(a)*span/2,spring+sin(a)*span/2,.29),
                           .055,bronze,4)
                for j in (-1,0,1):
                    w.panel(x+j*span/4,5.85,.105,spring-5.85,bronze,.31)
                for y in (7.6,9.55,spring):
                    w.panel(x,y,span,.11,bronze,.32)
                w.box(x,13.18,.59,.65,.84,trim)
    if m.detail:
        for j in range(1,20):
            w.panel(w.length/2,j*.73,w.length,.055,shade,.045)
    belt(w,4.6)
    belt(w,17.62,.63)


def build(m):
    m.prism(base,0,60,stone,roof)
    walls = list(m.walls(base))
    for idx,n,bays,groups in [(0,5,10,(2,8)), (9,8,14,(1,5,9,13))]:
        w = walls[idx]
        banking_hall(m,w,n)
        rooms(m,w,bays,14.1,17.6,1,idx)
        rooms(m,w,bays,18.3,51.7,9,idx,groups)
        rooms(m,w,bays,52,59.5,2,idx,range(2,9) if idx==0 else groups)
        for level in (22,51.6,59.4):
            belt(w,level)
        if m.detail:
            for j in range(2*bays):
                w.panel((j+.5)*w.length/(2*bays),58.9,.47,.47,trim,.17)
    rooms(m,walls[2],1,5,59.4,14,2)
    rooms(m,walls[8],4,18.3,59.5,11,8)
    # The projecting fifteenth floor meets the recessed facade behind it.
    m.prism([(-7,-19),(6.1,-19),(6.1,-15.4),(-7,-14.8)],60,63.8,stone,roof)
    front = m.wall((-7,-19),(6.1,-19))
    rooms(m,front,5,60,63.6,1,4,(1,2,3,4))
    belt(front,63.45)
    for ring,z,top,count,faces in [
        (court,60,81.2,6,{0:8,2:1,8:3,11:4,13:3,15:4}),
        (shaft,81.2,99.7,5,{0:5,2:2,6:5,9:8}),
        (upper,99.7,103.4,1,{0:4,2:2,6:4,9:7}),
        (tower,103.4,110.5,2,{0:3,2:3,6:4,9:6}),
        (tower[:6]+[(9,10.2),(-5.9,10.2)],110.5,118.2,2,{0:3,2:3,6:5,7:6})
    ]:
        m.prism(ring,z,top,stone,roof)
        for j,w in enumerate(m.walls(ring)):
            if j in faces:
                n = faces[j]
                rooms(m,w,n,z,top-.32,count,j,range(1,n) if n==3 else (1,n-1) if n>3 else ())
                belt(w,top-.36,.36)
    # Rear elevator wing remains high against the adjoining property.
    wing = [(5.2,.3),(14.15,.3),(13.94,13),(9,13),(9,6.1),(5.2,6.1)]
    m.prism(wing,118.2,125.3,stone,roof)
    rooms(m,m.wall(wing[0],wing[1]),3,118.2,125.3,2,3)
    lantern(m)


def lantern(m):
    plinth = rectangle(-.35,.65,11.1,10.9)
    m.prism(plinth,118.2,125.3,stone,roof)
    for j,w in enumerate(m.walls(plinth)):
        if j%2:
            rooms(m,w,3,118.2,125,2,j)
        belt(w,125,.38)
    for sign in (-1,1):
        y = .65+sign*7.4
        m.box(0,y,118.2,5,4,7.3,stone,bottom=False)
        w = m.wall((2.5*sign,y+sign*2),(-2.5*sign,y+sign*2))
        w.arch(2.5,118.55,2.38,6.25,dark,.13)
        for i in (.5,4.5):
            w.box(i,118.2,.65,.51,7.2,trim)
        m.tri(w.pt(0,125.5),w.pt(5,125.5),w.pt(2.5,126.9),trim)
        ridge = w.pt(2.5,126.9,-4)
        m.tri(w.pt(5,125.5,-4),w.pt(0,125.5,-4),ridge,trim)
        for a,b in ((0,2.5),(2.5,5)):
            za,zb = (125.5,126.9) if a==0 else (126.9,125.5)
            m.quad(w.pt(a,za),w.pt(b,zb),w.pt(b,zb,-4),w.pt(a,za,-4),roof)
        for i in (0,5):
            m.beam(w.pt(i,125.46,.16),w.pt(2.5,126.94,.16),.21,shade,4)
        if m.detail:
            for x in (-5,4.4):
                m.lathe(x,.65+sign*4.75,[(.45,125.3),(.28,125.9),(.69,126.75),(.61,127)],trim,8)
    m.column(0,.65,125.3,4.62,6.4,stone,8,phase=pi/8)
    if m.detail:
        for w in m.walls(rectangle(0,.65,8.54,8.54)):
            for radius,depth,color in [(1.24,.08,trim),(.95,.15,shade)]:
                def rim(i):
                    a = i*pi/8
                    return w.pt(4.27+radius*cos(a),128.5+radius*sin(a),depth)
                for i in range(16):
                    m.tri(w.pt(4.27,128.5,depth),rim(i),rim(i+1),color)
    m.column(0,.65,131.25,4.92,.5,trim,8,phase=pi/8)
    m.box(0,.65,131.75,4.9,4.9,10.3,stone,bottom=False)
    for w in m.walls(rectangle(0,.65,4.9,4.9)):
        w.panel(2.45,133,3.1,6.5,dark,.12)
        for x in (.52,4.38):
            m.column(*w.xy(x,.86),131.75,.42,8.25,trim,8)
            if m.detail:
                w.box(x,139.4,1.1,1.1,.6,shade,.86)
        w.box(2.45,140,5.25,1.66,2.1,stone,.77)
        w.box(2.45,141.75,5.53,1.95,.45,trim,.77)
    m.column(0,.65,142.05,3.53,1,stone,8,phase=pi/8)
    m.box(0,.65,143.05,4.35,4.35,3.2,stone,bottom=False)
    for w in m.walls(rectangle(0,.65,4.35,4.35)):
        w.panel(2.175,143.6,2.25,1.99,dark,.1)
    m.prism(rectangle(0,.65,4.7,4.7),146.25,148.4,metal("64827a"),
            roof=rectangle(0,.65,1.22,1.22))
    # A simple metal finial stands in for the sculptural crest.
    m.lathe(0,.65,[(.55,148.4),(.88,149.2),(.45,150),(.09,151.7)],bronze,8)
