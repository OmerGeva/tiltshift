"""Cable cars. Use a separate span-local datum for each moving mesh."""
from art import glass, lit, metal, warm, washed
from bridges import girder
from lettering import sign


def elevation(a,b,sag,y):
    """Interpolate between two supports in a frame with +Y along the cable."""
    t=(y-a[0])/(b[0]-a[0])
    if not -.00001<=t<=1.00001:
        raise ValueError("The carriage has left its span")
    return a[1]+(b[1]-a[1])*t-sag*4*t*(1-t)


def travel(a,b,sag,start,speed,seconds):
    z=elevation(a,b,sag,start)
    return [[t,0,t*speed,elevation(a,b,sag,start+t*speed)-z] for t in seconds]


CRIMSON=metal("de3543")
BODY="b12034"
LIGHT=washed("f94c4f")
BEAM=metal("78818b")
EDGE=metal("b1bbc5")
DARK="363e49"
GLASS=glass("344f62")
WINDOW=warm("314e61")


def cabin(m,support_a,support_b,sag,y):
    z=elevation(support_a,support_b,sag,y)
    x=0
    # The trolley pitches to follow the rope, but the car hangs plumb.
    def point(v,h=0):
        return 0,v,elevation(support_a,support_b,sag,y+v)+h
    for u in (-1.42,1.42):
        start,end=point(-3.35,.108),point(3.35,.108)
        girder(m,(start[0]+u,start[1],start[2]),(end[0]+u,end[1],end[2]),.376,.283,BEAM)
        m.box(x+u,0,z-.9,.37,2.17,1.06,EDGE)
    m.box(x,0,z-1.16,3.41,1.61,.368,BEAM)
    for s in (-1,1):
        girder(m,(x,s*.49,z-.75),(x,s*2.57,z-6.23),.38,.31,EDGE)
        girder(m,(x,s*.58,z-.75),(x,s*.76,z-6.23),.64,.18,BEAM)
    m.box(x,0,z-6.53,2.74,6.21,.58,BEAM)
    level=z-10.21
    # Chamfers at the four corners give the glass a curved silhouette.
    def ring(w,l,b):
        a=w/2
        c=l/2
        return [(x+u,v) for u,v in [(-a+b,-c),(a-b,-c),(a,-c+b),(a,c-b),
                                       (a-b,c),(-a+b,c),(-a,c-b),(-a,-c+b)]]
    lower=ring(4.21,8.36,.143)
    wide=ring(4.81,8.98,.27)
    roof=ring(4.26,8.16,.185)
    m.prism(lower,level,level+.55,BODY,False,wide,True)
    m.prism(wide,level+.55,level+1.2,CRIMSON,False)
    m.prism(wide,level+1.2,level+2.02,GLASS,False)
    m.prism(wide,level+2.02,level+3.29,GLASS,False,roof)
    m.prism(roof,level+3.29,level+3.61,LIGHT,EDGE)
    for w in m.walls(wide):
        if w.length<.65:continue
        n=4 if w.length>6 else 3
        half=w.length/2
        if not m.detail:
            w.panel(half,level+1.31,w.length*.83,.86,WINDOW,.044)
            continue
        for j in range(n+1):
            q=w.length*j/n
            v=.079 if n==4 else .067
            m.beam(w.pt(q,level+1.21,.04),w.pt(q,level+2.05,.054),v,DARK)
            m.beam(w.pt(q,level+2.03,.054),w.pt(q+.074*(half-q),level+3.36,-.209),v,DARK)
            if j==n:continue
            a,b=q+.114,q+w.length/n-.114
            u,v=a+.074*(half-a),b+.074*(half-b)
            m.quad(w.pt(a,level+1.26,.041),w.pt(b,level+1.26,.041),
                   w.pt(v,level+3.19,-.135),w.pt(u,level+3.19,-.135),WINDOW)
        w.panel(half,level+.407,w.length,.078,DARK,-.031)
        if n==4:
            sign(w,"ISLAND TRAM",half,level+.657,.379,"fff4e5",.142,5.46,.103)
        else:
            for t in (-1,1):
                w.panel(half+1.74*t,level+.73,.26,.169,lit("ffedb6"),.14)
            sign(w,"TRAM",half,level+.682,.358,"fff9eb",.136,1.89)
    if m.detail:
        m.column(x,0,z+.29,.108,.211,lit("ffa359"),7)
        for h in (-.228,.228):
            m.box(x+.462,h,z-5.49,.071,.071,4.16,EDGE)
        for j in range(7):
            m.box(x+.462,0,z-5.37+.531*j,.068,.48,.058,EDGE)
        for v in (-1.4,1.4):
            for j in (-2.49,2.49):
                u,w,h=point(j,.128)
                m.box(u+v,w,h,.56,1.21,.188,DARK)
                for k in (-.36,0,.36):
                    m.ellipsoid(u+v,w+k,h+.061,.168,.165,.17,"a0aab2",7,4)
