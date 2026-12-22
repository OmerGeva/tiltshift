"""Two folded sheets meet at diagonal reveals beside Flatbush Avenue."""
from art import curtain, glass, metal, washed, warm, water, along, edges

PLACE = dict(name="Brooklyn Point",at=[-73.98295642,40.69179298],angle=-2.38,
             order=32,group="tower",detail=72,view=[-1,0,114,16.95,60,134],
             replace=[[0,0,16,12]])
BASE = [(-26.4,-16.5),(-23.1,-16.5),(-23.1,-13.1),(8,-13.1),
        (8,-16.6),(31.5,-15.9),(18.4,15.8),(-25.1,16.3),(-25.1,7.1),(-26.3,7.1)]
TOWER = [(-24.9,-11.3),(-22.8,-13.1),(27.8,-13.1),(17.6,12.6),
         (15.5,14.7),(-24.9,14.7)]
RIM = [219.4,218.5,220.9,226.08,227.08,223.5]
FRAME = metal("d5e4eb")
EDGES = washed("f0eeee")
SIDE = metal("839bac")
SKY = curtain("407494")


def bay(w, x, z, width, rise, flip, shallow):
    # Faceted jambs, with the fold switching sides every two floors.
    m = w.model
    a,b = x-width*.5,x+width*.5
    top = z+rise
    p,q = (.17,.79) if flip else (.79,.17)
    if shallow:
        w.panel(x,z,width,rise,SIDE,.11)
        return
    m.quad(w.pt(a,z,p), w.pt(b,z,q), w.pt(b,top,q), w.pt(a,top,p),FRAME)
    m.quad(w.pt(a,z,.027), w.pt(a,z,p), w.pt(a,top,p), w.pt(a,top,.027),EDGES)
    m.quad(w.pt(b,z,q), w.pt(b,z,.027), w.pt(b,top,.027), w.pt(b,top,q),SIDE)


def build(m):
    m.prism(BASE,-3,33.82,curtain("637d88"),"c2c3ba")
    for w in m.walls(BASE):
        if w.length<5:
            continue
        n = max(2,round(w.length/4))
        for j in range(n):
            w.box((j+.5)*w.length/n,.4,.59,.65,32.84,FRAME,.29)
        w.panel(w.length*.5,1.4,w.length,3.71,warm("537486"),.082)
        w.box(w.length*.5,6.55,w.length,.89,.42,metal("a7784b"),.48)
    bottom,top = 33.82,214.6
    m.prism(TOWER,bottom,top,SKY,"b4bbc3")
    for i,w in enumerate(m.walls(TOWER)):
        if i in (0,3):
            w.panel(w.length*.5,bottom,w.length,top-bottom,glass("214662"),.042)
            continue
        n = round(w.length/3.73)
        step = w.length/n
        dh = (top-bottom)/30
        if m.detail:
            for j in range(30):
                z = bottom+j*dh
                for a in range(n+1):
                    bay(w,step*a,z,.7 if a in (0,n) else .54,dh-.05,(a+j+i)%2,False)
                w.panel(w.length/2,z,w.length,.466,FRAME,.147)
                w.panel(w.length/2,z+3.08,w.length,.121,SIDE,.072)
        else:
            for a in range(n+1):
                w.panel(step*a,bottom,.58,top-bottom,FRAME,.23)
            for j in range(0,30,2):
                w.panel(w.length/2,bottom+j*dh,w.length,.37,FRAME,.14)
        a,b = RIM[i],RIM[(i+1)%6]
        m.quad(w.pt(0,top),w.pt(w.length,top),w.pt(w.length,b),w.pt(0,a),glass("5984a1"))
        m.beam(w.pt(0,a,.25),w.pt(w.length,b,.25),.48,EDGES,4)
        for j in range(n+1):
            s = step*j
            w.box(s,top,.62,.67,a+(b-a)*j/n-top,FRAME,.24)
    # Inset pool, cabana, sun deck and warm entrance canopy.
    m.box(-13.2,-1.8,214.59,17.9,18.2,3.68,"c8c8c1",top="dce2e0",bottom=False)
    m.box(9,4.8,214.59,22.1,7.6,1.15,metal("dfe8ed"),bottom=False)
    m.box(9,4.8,215.74,21.11,6.76,.084,water("33c4d3"),bottom=False)
    m.box(-2,15.84,5.1,18.5,4.18,.68,metal("b88a5b"))
    if m.detail:
        for i in range(8):
            m.box(.7+i*2.25,-1.6,214.61,1.04,2.86,.49,"eae6db")
        for i in range(6):
            m.box(-20+i*2.7,-4,218.27,.52,10,1.06,FRAME,bottom=False)
        for x in [-9,0,7]:
            m.light(x,16.35,5.88,8.8,"ffd789")
        m.light(9,5,217,10.6,"70e1ff")
