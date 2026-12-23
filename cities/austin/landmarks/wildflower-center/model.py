"""Lady Bird Johnson Wildflower Center · Austin, Texas."""
from math import cos, pi, sin, sqrt, tau
from art import (
    ashlar, brass, leaf, lit_stone, metal, pavers, rectangle, scale, standing_seam, warm,
    water,
)
from details import archway, bench, sedge
from architecture import facade

PLACE = {'name': 'Lady Bird Johnson Wildflower Center',
 'at': [-97.8733861, 30.18583077],
 'angle': 1.45,
 'group': 'attraction',
 'order': 41,
 'view': [-10, -10, 4.98, 18.489, 48, 24.55],
 'detail': 67,
 'replace': [[8.87, 2.39, 3, 3], [16.54, -22.2, 3, 3], [5.69, -42.81, 3, 3], [-42.46, 22.59, 3, 3]],
 'anchor': [-20.2, 8, 16.4],
 'clear': [[-1, -14, 72, 52], [0, -45, 65, 24], [-37, 22, 42, 21]]}


def canopy(m,face,s,z,w,d,trim,soffit, *, posts=True):
    """A lit overhang with an edge beam and optional streetfront posts."""
    face.box(s,z,w,d,.31,trim,d/2,top=soffit)
    if posts:
        for side in (-1,1):
            u=s+(w/2-.27)*side
            x,y=face.xy(u,d-.28)
            m.column(x,y,-.54,.135,z+.54,trim,6)
            if m.detail:
                m.column(x,y,-.54,.21,1.56,trim,8)
    if m.detail:
        n=max(1,round(w/3))
        for j in range(n):
            u=s+w*((j+.5)/n-.5)
            x,y=face.xy(u,d*.57)
            m.light(x,y,z-.23,min(6,d*1.9),"ffbd76",True)


def storefront(m, wall, s, z, w, h, count, trim, pane, *, entry=(), out=.075):
    """Transomed front with recessed double doors in selected bays."""
    bay=w/count
    for i in range(count):
        x=s-w/2+bay*(i+.5)
        sill=.08 if i in entry else .39
        wall.panel(x,z+sill,bay-.16,h-sill,pane,out)
        if i in entry or m.detail:
            wall.panel(x,z+sill,.099,h-sill,trim,out+.067)
            wall.panel(x,z+h*.77,bay-.093,.113,trim,out+.074)
        if i in entry and m.detail:
            for sign in (-1,1):
                wall.box(x+sign*.129,z+.95,.05,.09,.52,brass("cfb974"),out+.158)
    for j in range(count+1):
        wall.box(s-w/2+j*bay,z,.161,.19,h+.12,trim,out+.089)
    wall.box(s,z+h,w+.19,.32,.13,trim,out+.057)


def gable(m,x,y,z,w,d,rise,roof,wall,*,over=.32,across=True):
    """Pair of pitches and end walls on a rectangular plan."""
    def p(u,v,h):
        return (x+u,y+v,z+h) if across else (x-v,y+u,z+h)
    a,b=(w/2,d/2) if across else (d/2,w/2)
    for s in (-1,1):
        m.tri(p(a*s,-b,0),p(a*s,b,0),p(a*s,0,rise),wall)
        k=a+over
        d0=(b+over)*s
        m.quad(p(-k,0,rise),p(k,0,rise),p(k,d0,-over*rise/b),p(-k,d0,-over*rise/b),roof)


def flowerbed(m,x,y,z,rx,ry,bloom,seed=0,*,mulch="638644",curb="c8ad86"):
    """An oval bed with clusters of color raised above the leaf plane."""
    n=16 if m.detail else 9
    ring=[(x+rx*cos(i*tau/n),y+ry*sin(i*tau/n)) for i in range(n)]
    m.prism(ring,z-.21,z+.19,curb,mulch)
    if m.detail:
        for j in range(min(19,round(rx*ry*2)+2)):
            a=j*2.39996+seed
            r=.85*sqrt((j+1)/(min(19,round(rx*ry*2)+2)))
            u,v=x+r*rx*cos(a),y+r*ry*sin(a)
            w=.24+.16*abs(sin(a*3))
            m.dome(u,v,z+.16,w,.39,leaf(mulch),5,2)
            m.dome(u+w*.13,v,z+.45,w*.8,.22,bloom if j%3 else "ffd889",5,2)


def build(m):
    buff=ashlar("dac49a")
    red=ashlar("ae6841")
    trim=lit_stone("eadaba")
    wood="825332"
    tin=standing_seam("829a99")
    edge=metal("536b69")
    pane=warm("486361")
    # Native groundcover and a limestone court between the two ranges.
    with m.drape():
        m.cap([(-71,10),(-45,-21),(-50,-52),(-28,-61),(-2,-55),(34,-68),
               (44,-42),(48,-17),(51,22),(20,24),(-11,46),(-54,39)],.136,"98b66c")
        for j in range(11):
            x=-53.6+9.9*j
            for y in (-56.1+3*cos(j*3.1),20+sin(j*1.57)*6):
                if (x< -7 and y>0) or (-2<x<22 and y<0):
                    continue
                m.tree(x,y,.21,5.7+j%4,"oak" if j%2 else "elm")
    m.box(-1.25,-19.52,-2,41.6,36.42,3,"b9a789",top=pavers("d9bc8d"))
    # West wing turns toward the approach meadow.
    for x,y,w,d,t in [(-55.2,12.5,12.3,30,.397),(-43.1,26.53,23.1,10.7,.397),
                      (-23.48,32.34,9.6,20.67,.397)]:
        ring=rectangle(x,y,w,d,t if x>-50 else -t)
        facade(m,ring,-2.21,7.87,buff,trim,bay=5.27,pier=.35,crown=trim)
        high=rectangle(x,y,w*.22 if w<d else w+.87,d*.22 if w>d else d+.7,t if x>-50 else -t)
        m.prism(scale(ring,1.04,x,y),7.87,9.03,tin,roof=high)
        for f in m.walls(ring):
            f.row(max(2,int(f.length/3.6)),1.19,3.17,1.46,pane,.68)
    # Main gallery. Its tall gable has a band of shaded glazing to the court.
    m.box(4.14,3.98,-2.3,25.88,17.77,9.72,buff,top=False)
    gable(m,4.14,3.98,7.41,25.91,17.77,3.77,tin,buff,over=.78)
    m.box(26.8,3.13,-2.32,14.36,25.76,8.93,buff,top=False)
    gable(m,26.8,3.13,6.6,14.39,25.76,1.94,tin,buff,across=False)
    hall=m.wall((-8.78,-4.92),(17.08,-4.92))
    storefront(m,hall,12.88,.98,24.9,4.9,10,wood,pane,entry=[1,2,7])
    canopy(m,hall,12.88,4.59,27.22,2.92,wood,tin)
    hall.row(10,6.16,.85,1.72,pane)
    for j in range(7):
        m.box(-7.87+3.99*j,-7.51,1,.27,.27,3.6,wood)
    for x,y,w,d,z in [(16.59,-22.5,4.58,10.36,5.18),(13.83,-44.77,12.36,30.45,5.47),
                      (-21.44,-37.99,13.83,12.86,5.17),(-6.95,-43.1,13.66,8.7,4.34),
                      (26.47,-43.74,13.64,9.57,5.48),(-26.93,-3.57,14.45,5.22,4.91)]:
        plan=rectangle(x,y,w,d)
        m.prism(plan,-2.4,z,buff,cap=False)
        gable(m,x,y,z,w,d,1.76,tin,buff,across=w>d,over=.46)
        if m.detail:
            for face in m.walls(plan):
                n=max(2,round(face.length/3.2))
                face.row(n,1.91,2.04,min(1.49,face.length/n*.65),pane)
    # Sandstone archways carry shallow horizontal water channels.
    for a,b,n in [((-32.1,-.7),(-9,-.7),5),((-19,-5.5),(-19,-31.3),6),
                  ((-18.45,-36.55),(8.12,-36.55),6)]:
        w=m.wall(a,b)
        step=w.length/n
        w.box(w.length/2,4.57,w.length+.54,1.08,.64,red)
        w.box(w.length/2,5.19,w.length+.68,1.22,.18,trim)
        for j in range(n+1):
            w.box(j*step,.45,.84,1.01,2.28,red)
            if j<n:
                archway(w,(j+.5)*step,2.65,step*.5-.37,.48,1.01,red,trim,.51,9 if m.detail else 5)
    # Planted observation tower, its outside stair wrapped around the tank.
    x,y=-20.27,8.12
    m.column(x,y,-2.44,2.91,15.01,red,18,2.51,cap=trim)
    m.column(x,y,12.53,2.8,.44,trim,18)
    m.column(x,y,12.97,2.61,.85,red,18,cap="89944a")
    m.column(x,y,13.82,2.74,.25,trim,18,cap="7e9340")
    if m.detail:
        for j in range(39):
            a=.267*j
            m.box(x+3.1*cos(a),y+3.1*sin(a),.61+j*.29,1.27,.95,.19,red,a)
            m.wire((x+3.72*cos(a),y+3.72*sin(a),1.83+j*.29),
                   (x+3.72*cos(a+.267),y+3.72*sin(a+.267),2.12+j*.29),.057,wood)
            if not j%3:
                m.box(x+3.72*cos(a),y+3.72*sin(a),.7+j*.29,.065,.065,1.19,wood)
        for j in range(8):
            sedge(m,x+1.74*cos(j*pi/4),y+1.74*sin(j*pi/4),14.04,.83,j)
    for x,y in ((-30,6),(-12,5),(35.63,2),(26,-15.87)):
        m.column(x,y,-.72,2.85,5.79,metal("a5afad"),16)
        m.column(x,y,5.07,3.01,1.23,tin,16,.41)
        if m.detail:
            for j in range(4):
                m.column(x,y,1.23+j*1.17,2.92,.11,edge,16)
    m.column(-3.21,-20,1,4.83,.39,red,22)
    m.column(-3.21,-20,1.39,4.47,.052,water("489896"),22)
    for i in range(4):
        a=i*pi/2+.53
        m.tree(-3.21+9.05*cos(a),-20+9.23*sin(a),1,6.39+i*.63,"oak")
    if m.detail:
        for j in range(9):
            x,y=-5.12+1.01*(j%5),-21+j%3
            m.column(x,y,1.44,.34,.067,"85a351",8)
        for x in (-13,6):
            for y in (-29,-23,-16,-11):
                flowerbed(m,x,y,1,1.74,1.95,["e08d4b","867cdb","ffa964"][y%3],y)
        for y in (-29,-22,-16,-11):
            bench(m,10,y,1,3.16,pi/2)
    for x in (-15,0,12):
        for y in (-7,-33):
            m.light(x,y,3.67,6.92,"ffcf91",True)
    m.light(-20,7,12.57,7.9,"ffde9c")
