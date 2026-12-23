"""Alamo Drafthouse South Lamar · Austin, Texas."""
from art import ashlar, brass, brick, lit, metal, pavers, warm, washed
from details import cafe

PLACE = {'name': 'Alamo Drafthouse South Lamar',
 'at': [-97.76355973, 30.25615553],
 'angle': -29,
 'group': 'attraction',
 'order': 54,
 'view': [3, -4.8, 5.2, 18.103, 44, -35],
 'detail': 67,
 'replace': [[0.72, 8.33, 3, 3]],
 'anchor': [29, -2, 17],
 'clear': [[33.2, -2, 13.54, 61]]}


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


def build(m):
    concrete="c0b7a3"
    iron=metal("43484c")
    sand=ashlar("d3b997")
    red=washed("dc3427")
    dark="962322"
    rust=brick("85523e")
    glasswork=warm("3c5058")
    # Continuous cinema volume with separate high auditoria and projecting bar.
    back=[(-38.42,-20.16),(-32.88,-20.16),(-32.88,-76.95),(-20.12,-76.95),
          (-20.12,-16.78),(27.92,-16.78),(27.92,67),(-38.42,67)]
    m.prism(back,-4.24,10.81,concrete,cap="a39e91")
    m.box(1.7,-7.22,10.8,13.22,28.11,4.7,sand,top="c7bfae")
    m.box(15.78,30.91,10.8,22.66,20.37,4.12,concrete,top="b9b7aa")
    m.box(12.58,31.87,14.92,7.3,12.81,1.44,iron,top="9d9e97")
    m.box(.12,72.27,-3.22,77.5,11.05,11.5,rust,top="aeaa9d")
    m.box(33.02,41.93,-3.26,10.6,51.69,13.85,rust,top="9b9a91")
    m.box(14.17,-41.15,-2.12,48.39,49.42,12.19,sand,top="aaa59b")
    m.box(33.02,-10.26,-1.54,10.48,12.01,11.94,dark,top="858079")
    # An east-facing entry between shops. Tall vertical pleats catch alternating light.
    for x,y1,y2,h in [(28.21,-9.77,15.98,12.08),(38.46,-26.47,-9.77,11.92)]:
        w=m.wall((x,y1),(x,y2))
        span=w.length
        n=round(span/.91) if m.detail else 8
        w.box(span/2,4.67,span,1.03,h-4.67,dark,-.34)
        for j in range(n):
            a=j*span/n
            b=(j+1)*span/n
            c=(a+b)/2
            for u,v,t,s,color in [(a,c,.21,.76,red),(c,b,.76,.21,"b81f1d")]:
                m.quad(w.pt(u,4.61,t),w.pt(v,4.61,s),w.pt(v,h,s),w.pt(u,h,t),color)
        w.box(span/2,h,span+.4,1.47,.21,red,.18)
        storefront(m,w,span/2,.38,span,4.16,round(span/2.18),iron,glasswork,entry=[2,3,4,5],out=.09)
        # Lit bands at the lip of the marquee, left blank above.
        w.box(span/2,4.16,span+.62,4.57,.81,iron,2.07,top="643636")
        for k in range(3):
            w.box(span/2,4.25+k*.265,span+.61,.16,.093,lit("ffc982"),4.379)
        if m.detail:
            for j in range(round(span/.6)):
                w.box(j*.6+.36,4.08,.19,.23,.17,lit("ffcd80"),3.71)
        for j in range(4):
            u,v=w.xy((j+.5)*span/4,3.78)
            m.light(u,v,3.81,6.27,"ffbd69",True)
    m.box(33.18,3.4,-1.75,10.46,24.48,2.11,"bdb2a5",top=pavers("d7c2a1"))
    m.box(33.09,15.87,-.37,11.34,.84,12.28,dark)
    for f,count,z,c in [(m.wall((38.43,16.22),(38.43,68)),15,-.82,rust),
                        (m.wall((38.42,-65.62),(38.42,-26.52)),12,1.45,rust),
                        (m.wall((38.45,77.88),(-38.66,77.88)),20,-1.73,rust),
                        (m.wall((-9.97,-65.94),(38.37,-65.94)),14,1.46,sand)]:
        w=f.length
        f.box(w/2,z+4.47,w,.47,4.22,c,.17)
        storefront(m,f,w/2,z,w,4.51,count,iron,glasswork,entry=range(1,count,4),out=.16)
        canopy(m,f,w/2,z+3.97,w,1.51,iron,"7c7469",posts=False)
        for j in range(0,count,4):
            u,v=f.xy((j+.62)*w/count,1.69)
            m.light(u,v,z+3.41,5.8,"ffc589")
    f=m.wall((-38.45,66.98),(-38.45,-20.17))
    for j in range(12):
        f.box(j*7.27+.58,-3,.84,.68,13.92,sand)
        if j%3==0:
            f.panel(j*7.27+3.43,-1.3,3.58,4.81,iron)
    if m.detail:
        for x,y,z in [(-29,12,10.81),(-24,-54,10.81),(-12,19,10.81),(-1,47,10.81),
                      (13,-36,10.07),(21,-56,10.07),(13,61,10.81)]:
            m.box(x,y,z,4.39,7.71,1.81,"9b9d98",top="d5cfc1")
            for v in (-2.21,2.21):
                m.column(x,y+v,z+1.83,1.52,.32,iron,12)
        for j in range(4):
            cafe(m,34.86,-5.88+5.52*j,.37,"dc6d3b" if j%2 else "ecd8aa",.8)
    with m.drape():
        for i,y in enumerate((-61,-48,-36,-26,21,29,47,58,68)):
            m.tree(41.24,y,.2,4.8+i%3,"elm")
