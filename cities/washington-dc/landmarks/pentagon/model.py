"""Five limestone rings around a landscaped pentagonal court in Arlington."""
from math import cos, sin, pi, tau
from architecture import steps
from art import circle, masonry, washed, lit_stone, warm, pavers, shingle, metal


def ring(apothem):
    return circle(0, 0, apothem / cos(pi/5), 5, -pi/2)


PLACE = dict(
    name='The Pentagon', at=[-77.05594, 38.87105], angle=8,
    group='civic', order=9, detail=94,
    view=[0, 0, 9, 16.36, 48, 171],
    area=ring(194),
)

limestone = washed("d9cdb7")
cap = washed("eee5d3")
base = lit_stone("b3a996")
bays = masonry("d8d0bf")
slate = shingle("566675")
ridge = metal("98a3a3")
paving = pavers("d1c6b4")
glass = ["384653", "475560", warm("53606a"), "41515c", "43525c", "374755"]


def colonnade(w, center, span, count, depth):
    m = w.model
    w.box(center,-6,span+1,depth,10.3,base,depth/2,top="d8cebc")
    w.panel(center,4.3,span,11.4,"55626a",.11)
    for i in range(count):
        s = center + (span-1)*(i/(count-1)-.5)
        w.box(s,4.3,1.04,1.24,11.4,cap,depth-.45)
        if m.detail:
            w.box(s,15.14,1.37,1.49,.56,limestone,depth-.45)
            if i+1<count:
                w.panel(s+(span-1)/(2*(count-1)),4.44,1.3,3.02,warm("65594c"),.18)
    w.box(center,15.7,span+1,depth+.6,4.93,limestone,depth/2,top=slate)
    w.box(center,16.02,span+1.7,depth+1,.48,cap,depth/2)
    w.box(center,20.63,span+1.6,depth+.98,.35,cap,depth/2,top=slate)
    if depth>3:
        if m.detail:
            for sign in (-1,1):
                for out in (2.1,4.74):
                    w.box(center+sign*(span-1)/2,4.3,1.04,1.24,11.4,cap,out)
            for z in (7.66,11.49):
                w.box(center,z,span,.32,.39,base,.22)
        steps(w,center,4.3,span+1,11.5,4.1,"cfc6b7",count=18,out=depth,base=-6,rails=1.6)
    if m.detail:
        for j in range(count-1):
            w.panel(center+(j+1-count/2)*(span-1)/(count-1),16.93,
                    (span-1)/(count-1)-.19,3.15,"cec5b2",depth+.36)
        for s in (-.4,0,.4):
            m.light(*w.xy(center+s*span,depth+1),5,10,"ffdcaa")


def facade(w, side):
    c = w.length/2
    w.box(c,3.94,w.length,.64,.44,cap)
    w.box(c,15.59,w.length,.95,.51,cap)
    w.box(c,19.1,w.length,.87,.48,cap)
    colonnade(w,c,42.67,16 if w.model.detail else 8,7.8 if side in (1,2) else 1.2)
    if not w.model.detail:
        return
    for sign in (-1,1):
        colonnade(w,c+sign*85,12.4,5,1.17)
        for start,end,count in ((23,77,16),(93,c-3,13)):
            for j in range(count):
                s = c+sign*(start+(j+.5)*(end-start)/count)
                w.panel(s,1.21,1.43,1.67,"505856",.11)
                for k in range(3):
                    z = 4.93+3.62*k
                    w.panel(s,z,1.84,2.68,glass[(5*j+3*k+side)%6],.092)
                    w.panel(s,z+1.85,1.86,.115,"b2aca1",.151)
                    w.panel(s,z-.14,2.12,.16,cap,.19)


def office_ring(m, inner, outer, pitched, exterior=False):
    inside, outside = ring(inner), ring(outer)
    eave = 19.58 if pitched else 19.04
    m.sides(inside[::-1],-7,inside[::-1],eave,bays)
    if exterior and m.detail:
        m.sides(outside,-7,outside,4.1,base)
        m.sides(outside,4.1,outside,eave,limestone)
    else:
        m.sides(outside,-7,outside,eave,bays)
    if pitched:
        mid = ring((outer+inner)/2)
        m.sides(outside,eave,mid,21.64,slate)
        m.sides(inside[::-1],eave,mid[::-1],21.64,slate)
        if m.detail:
            for i in range(5):
                m.wire((*mid[i-1],21.69),(*mid[i],21.69),.16,ridge)
                m.wire((*outside[i],eave),(*mid[i],21.69),.14,ridge)
    else:
        m.cap(outside,eave,"acaeaa",[inside])
        if m.detail:
            # Small, repeated roof monitors and transverse joints break up the
            # broad fields of concrete. Leave the pitched cross wings clear.
            for w in m.walls(ring((inner+outer)/2)):
                c = w.length/2
                for j in range(-5,6):
                    u = c + j*c/6
                    if abs(j)==3:
                        continue
                    m.wire(w.pt(u,19.09,-6.72),w.pt(u,19.09,6.72),.072,"888e8e")
                for f in (-.79,-.22,.22,.79):
                    u = c*(1+f)
                    w.box(u,19.04,7.4,3.68,.61,"818b8e",top="dbdcd5")
                    w.box(u,19.65,6.57,2.94,.21,"778589")
                    for dx in (-1.8,0,1.8):
                        w.box(u+dx,19.86,.18,2.94,.14,"d5d6cd")
            for boundary in (inside,outside):
                for w in m.walls(boundary):
                    w.box(w.length/2,eave,w.length,.45,.57,"989e9a",top="dedbce")
    if inner==75 and m.detail:
        for w in m.walls(inside):
            w.box(w.length/2,18.86,w.length,1,.66,cap)
            w.box(w.length/2,4.5,w.length,.75,.48,base)
            for i in range(1,10):
                w.box(w.length*i/10,2.12,.83,.79,16.74,limestone)
    if exterior:
        for i,w in enumerate(m.walls(outside)):
            facade(w,i)


def crossings(m):
    # Two pitched cross wings per face converge toward the court.
    for w in m.walls(ring(75)):
        for sign in (-1,1):
            u = w.length/2 + sign*25.1
            a,b = w.xy(u,7),w.xy(u+sign*32,109)
            wall = m.wall(a,b)
            width = 13.2
            wall.box(wall.length/2,1.8,wall.length,width,17.6,bays,top=False)
            for side in (-1,1):
                m.quad(wall.pt(0,19.4,side*width/2),wall.pt(wall.length,19.4,side*width/2),
                       wall.pt(wall.length,21.42),wall.pt(0,21.42),slate)
            if m.detail:
                m.wire(wall.pt(0,21.46),wall.pt(wall.length,21.46),.15,ridge)


def courtyard(m):
    m.cap(ring(75),2.12,paving)
    m.cap(ring(68),2.16,"89ab60")
    m.cap(circle(0,0,15,30),2.22,paving)
    for i in range(10):
        a = i*tau/10 - pi/2
        end = 68/cos(pi/5) if i%2==0 else 68
        mid = (14+end)/2
        m.box(mid*cos(a),mid*sin(a),2.17,end-14,3.8,.035,paving,a,bottom=False)
        m.light(52*cos(a),52*sin(a),4,12,"ffdeaf")
        for j,r in enumerate((26,38,54,61)):
            b = a + .2 + .18*(j%2) + .065*sin(i*13+j)
            m.tree(r*cos(b),r*sin(b),2.17,8+(i+3*j)%6,"Quercus")
    m.cap(ring(47),2.24,paving,[ring(44)])
    m.column(0,0,2.22,7.6,3.6,"7d8179",10)
    m.column(0,0,5.82,9,2.6,slate,10,1.4)
    if m.detail:
        for w in m.walls(circle(0,0,7.6,10)):
            w.panel(w.length/2,2.67,w.length-.46,2.57,warm("435059"),.09)


def lamp(m,point):
    x,y = point
    m.light(x,y,3.8,12,"ffdcad",True)
    if m.detail:
        m.column(x,y,.05,.14,3.75,"404849",5,.095)
        m.column(x,y,3.74,.33,.49,warm("f5ddaf"),6,.39)
        m.column(x,y,4.23,.44,.31,"404849",6,.06)


def grounds(m):
    # A narrow lawn follows the surveyed slope. The two broad terraces
    # are abbreviated to stay within the immediate architectural setting.
    with m.drape():
        m.cap(ring(202),.15,paving,[ring(192.9)])
        m.cap(ring(219),.105,"9ab777",[ring(202)])
        m.cap(ring(222),.145,paving,[ring(219)])
        for i,w in enumerate(m.walls(ring(203))):
            c = w.length/2
            terrace = i in (1,2)
            w.box(c,.04,52 if terrace else 41,21,.19,paving,8.8)
            if terrace:
                w.box(c,.04,107,41,.27,paving,39.8)
                for sign in (-1,1):
                    w.box(c+sign*29,.31,30,31,.16,"8ba96b",39.8)
                    for j in range(4):
                        m.tree(*w.xy(c+sign*38,28+8*j),.47,8+j%3,"Quercus")
                    for j in range(3):
                        lamp(m,w.xy(c+sign*11,24+15*j))
            for sign in (-1,1):
                w.box(c+sign*89,.09,14,21,.14,paving,8.9)
                for j in range(9):
                    if j==4:
                        continue
                    s = c+sign*(33+14*j)
                    m.tree(*w.xy(s,6+2*sin(j)),.13,9+j%4,"Quercus")
                    if j%2:
                        lamp(m,w.xy(s))


def build(m):
    m.cap(ring(193.35),1.76,"bab5a7",[ring(75)])
    for inner,outer in ((75,90),(100,114),(125,139),(150,164),(175,193.35)):
        office_ring(m,inner,outer,inner in (75,175),inner==175)
    crossings(m)
    courtyard(m)
    grounds(m)
