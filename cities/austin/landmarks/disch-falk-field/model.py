"""UFCU Disch-Falk Field · Austin, Texas."""
from math import atan2, cos, hypot, pi, sin
from art import (
    along, brick, circle, clay, curtain, display, lit, lit_stone, metal, rectangle, seats,
    standing_seam, turf,
)

PLACE = {'name': 'UFCU Disch-Falk Field',
 'at': [-97.72631029, 30.27979126],
 'angle': 10.2,
 'group': 'attraction',
 'order': 80,
 'view': [-0.4, 1.9, 8.25, 17.513, 49, -148.2],
 'detail': 67,
 'replace': [[-48.1, -45.21, 3, 3], [55.63, -60.3, 3, 3]],
 'anchor': [-24, -23, 10],
 'clear': [[5, 6, 158, 147], [-20, -59, 108, 32]]}


def fenestration(m, plan, z, top, floors, pitch, pane, trim, *, arch=False, sides=None,
                 width=.55, height=.61, lintel=False, cornice=True):
    """Regular punched openings, keeping sills and recessed lights at street scale."""
    rise=(top-z)/floors
    for index,wall in enumerate(m.walls(plan)):
        if sides is not None and index not in sides:
            continue
        n=max(1,round(wall.length/pitch))
        step=wall.length/n
        w=min(width*step,1.73*height*rise if arch else step-.1)
        for i in range(floors):
            level=z+(i+.45*(1-height))*rise
            for j in range(n):
                u=(j+.5)*step
                if m.detail and (arch is True or (arch and i in arch)):
                    wall.arch(u,level,w,rise*height,pane,.078,6)
                else:
                    wall.panel(u,level,w,rise*height,pane,.078)
                if m.detail and lintel:
                    wall.panel(u,level-.12,w+.36,.16,trim,.14)
                    wall.panel(u,level+.044,.092,height*rise-.16,trim,.17)
        if cornice:
            wall.box(wall.length/2,top-.45,wall.length+.62,.53,.45,trim,.16)


def rake(m, near, far, z, h, color, concrete, *, rows=14, aisles=6, base=-3, portals=True, ends=(True, True)):
    """Stepped seating between two concourse edges, with radial aisles."""
    a,b=near
    c,d=far
    tier=seats(color)
    count=rows if m.detail else 1
    def edge(t):
        return along(a,c,t),along(b,d,t)
    for i in range(count):
        s,t=i/count,(i+1)/count
        left,right=edge(s)
        u,v=edge(t)
        low,top=z+s*(h-z),z+t*(h-z)
        if m.detail:
            m.quad((*left,low),(*right,low),(*right,top),(*left,top),tier)
            low=top
        m.quad((*left,low),(*right,low),(*v,top),(*u,top),tier)
    m.quad((*a,base),(*b,base),(*b,z),(*a,z),concrete)
    m.quad((*c,base),(*d,base),(*d,h),(*c,h),concrete)
    # Adjacent sections share the internal divider.
    for show,(p,q) in zip(ends,((a,c),(b,d))):
        if show:
            m.quad((*p,base),(*q,base),(*q,h),(*p,z),concrete)
    if not m.detail or not aisles:
        return
    width=max(hypot(b[0]-a[0],b[1]-a[1]),hypot(d[0]-c[0],d[1]-c[1]))
    for i in range(aisles):
        center=(i+.5)/aisles
        def mark(s,t,w,tint,above):
            def point(k,j):
                p,q=edge(k)
                return (*along(p,q,center+w*j/width),z+k*(h-z)+(h-z)/rows+above)
            m.quad(point(s,-1),point(s,1),point(t,1),point(t,-1),tint)
        mark(0,1,.68,"d5c5ae",.06)
        if portals and i%2==0:
            mark(.57,.7,1.87,"3a3b3a",.12)


def sportlight(m,x,y,z,axis,r=16):
    """A bank of floodlights inset into a canopy or on a stand."""
    m.box(x,y,z,5.39,.63,1.55,"575e64",axis)
    if m.detail:
        for j in range(6):
            u=(j-2.5)*.86
            m.box(x+u*cos(axis),y+u*sin(axis),z+.19,.73,.75,1.17,lit("fff5da"),axis)
    m.light(x,y,z+.64,r,"fff3d6",True)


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


def build(m):
    wall=brick("bd8866")
    chalk="fff5d9"
    cream=lit_stone("ead4af")
    steel=metal("818c90")
    glasswork=curtain("416174")
    soil=clay("b76a45")
    green=turf("629446")
    z=1.94
    # The measured fence distances are taken from a plate just inside the arc of seats.
    post=(-21,82.63)
    right=(78.06,-21)
    fence=[(-26,81.8),post,(-3,84.2),(49.7,73.2),(65.21,65.21),(76.6,48.2),(84,12.1),(81.7,-4),right,(76,-26)]
    surface=[(-38.8,5),(-38.8,-24),(-35,-32),(-26,-37.3),(16,-37.3),(62,-29),(76,-26)]+fence[-2::-1]
    m.prism(surface,-3.76,z,"a99273",cap=green)
    # The synthetic infield is separated from the outfield by a broad dirt-coloured arc.
    dirt=[(-24.1,-24.1),(16.9,-24.1)]+[(-7.3+28.3*cos(j*pi/32),-7.3+28.3*sin(j*pi/32)) for j in range(-3,20)]
    m.cap(dirt,z+.038,soil)
    m.cap(rectangle(-7.27,-7.27,23.61,23.61),z+.084,turf("729d4e"))
    for x,y,r in [(-21,-21,4.72),(-21,6.43,3.97),(6.43,-21,3.97),(6.43,6.43,4.19),(-7.94,-7.94,2.79)]:
        m.cap(circle(x,y,r,24 if m.detail else 12),z+.131,soil)
        m.cap(rectangle(x,y,.91,.89),z+.19,chalk)
    for x,y in (post,right):
        m.column(x,y,z,.19,13.8,"f7c639",6)
        m.cap(rectangle((x-21)/2,(y-21)/2,max(.26,x+21),max(.26,y+21)),z+.156,chalk)
    if m.detail:
        for y in (-23.2,-18.88):
            path=rectangle(-21,y,1.23,1.8,pi/4)
            m.cap(path,z+.181,chalk,[rectangle(-21,y,.99,1.57,pi/4)])
        for x,y in [(1,-29.4),(-29.4,1)]:
            m.cap(rectangle(x,y,6 if x>0 else 1,6 if x<0 else 1),z+.164,chalk)
    # A narrow warning track just inside the outfield wall.
    stripe=[along(pt,(-21,-21),.042) for pt in fence]
    for j,(a,b) in enumerate(zip(fence,fence[1:])):
        m.cap([a,b,stripe[j+1],stripe[j]],z+.084,clay("a76b4d"))
    mound=[(-57,43),(-34.6,43),(-28,74.3),(-49,75)]
    m.prism(mound,-2.94,5.09,"b6976e",cap=turf("82a451"),roof=[(-54,47),(-42,47),(-36,71),(-48,71)])
    for k,(a,b) in enumerate(zip(fence,fence[1:])):
        w=m.wall(a,b)
        h=5.97 if k in (3,4) else 2.77
        w.box(w.length/2,z-.27,w.length,.36,h+.27,"345141")
        w.box(w.length/2,z+h,w.length,.45,.19,"f1c461")
        m.light(*a,z+2,18,"ffe4b6")
    # Radial seating narrows towards the plate. Four canopy strips meet on the mitres.
    lower=[(-39,10),(-39,-25),(-35,-32),(-26,-38),(6,-38)]
    upper=[(-78,10),(-78,-44),(-63,-60),(-43,-75),(6,-75)]
    rim=[(-54,10),(-54,-31),(-47,-40),(-36,-51),(6,-51)]
    for j in range(4):
        near=lower[j:j+2]
        rear=upper[j:j+2]
        front=rim[j:j+2]
        rake(m,near,rear,2.51,14.32,"b55428","c9a678",rows=21,aisles=4 if j in (0,3) else 2,ends=(j==0,j==3))
        a,b=front
        c,d=rear
        m.quad((*c,17.91),(*d,17.91),(*b,21.59),(*a,21.59),standing_seam("ced3ce"))
        m.quad((*a,20.23),(*b,20.23),(*b,21.59),(*a,21.59),cream)
        m.quad((*c,13.62),(*d,13.62),(*d,18.02),(*c,18.02),wall)
        back=m.wall(d,c)
        back.box(back.length/2,-4,back.length,.58,18.12,wall)
        back.box(back.length/2,11.61,back.length,.83,1.24,cream)
        if m.detail:
            back.row(max(3,round(back.length/6)),2.42,6.8,3.27,glasswork,out=.44)
            back.row(max(3,round(back.length/4)),14.1,2.86,2.88,glasswork,out=.35)
            for i in range(6):
                start,end=along(c,d,i/6),along(a,b,i/6)
                m.wire((*start,18.08),(*end,21.81),.17,steel)
                m.wire((*start,14.6),(*end,20.39),.23,cream)
                m.wire((*start,13),(*start,18),.25,cream)
            m.light(*along(a,b,.5),18.92,21,"fff3ce",True)
    for x,y,w,d in [(-45.6,26,16.7,32.2),(18.9,-46.1,25.94,17.82)]:
        rake(m,((x+w/2,y-d/2),(x+w/2,y+d/2)) if x<0 else ((x-w/2,y+d/2),(x+w/2,y+d/2)),
             ((x-w/2,y-d/2),(x-w/2,y+d/2)) if x<0 else ((x-w/2,y-d/2),(x+w/2,y-d/2)),2.45,7.68,"bb6536","d6c5a9",rows=12,aisles=3)
    for x,y,a in [(-38,-6,pi/2),(-5,-37,0)]:
        m.box(x,y,z,22.78,3.28,2.91,glasswork,a,top="c58151")
        m.box(x,y,4.81,23.11,3.68,.39,cream,a)
    m.box(-60,-57,11.88,23.79,10.06,8.71,glasswork,-pi/4)
    m.box(-60,-57,20.59,24.74,10.89,.72,cream,-pi/4)
    m.box(-71,-69,-4,13.42,13.42,23.26,wall,top="bec6c6")
    for x,y,w,d,h in [(55.56,-60.79,47.35,31.54,12.66),(28.19,-72.63,9.16,7.11,6.74)]:
        m.box(x,y,-3.93,w,d,h+3.93,wall,top="c6c0ae")
        m.box(x,y,h-.94,w+.6,d+.61,.68,cream)
        if m.detail:
            fenestration(m,rectangle(x,y,w,d),1.01,h-1.25,2,5.62,glasswork,cream)
    gable(m,55.58,-60.83,12.67,45.84,29.3,1.46,standing_seam("b1bfbd"),cream)
    for x,y,a,w,h in [(29.4,84.26,-.18,22,16.9),(82,26.3,1.7,16.64,11.9)]:
        for sign in (-1,1):
            m.column(x+sign*w*.38*cos(a),y+sign*w*.38*sin(a),-2,.4,h-3.1,steel,6)
        m.box(x,y,h-8.24,w,1.35,8.24,"3e4a52",a)
        m.box(x,y,h-7.6,w-1.27,1.49,6.48,display("52636c"),a)
        m.box(x,y,h-.88,w,1.55,.86,"cb6536",a)
    for x,y,h in [(-63,40,39.88),(1,87,39.1),(38,-63,39),(47,80,39),(83,-3,38),(78,49,38)]:
        a=atan2(x,-y)
        m.column(x,y,-3,.64,h+3,steel,8,upper=.29)
        sportlight(m,x,y,h-1,a,26)
        if m.detail:
            sportlight(m,x,y,h-2.74,a,16)
    for x,y in [(-18,-18),(-1,42),(46,-5),(46,48)]:
        m.light(x,y,z+11.36,40,"dbcca4")
