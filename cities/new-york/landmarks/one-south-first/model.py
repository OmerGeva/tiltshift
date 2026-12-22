"""A glazed lintel spanning an open portal, with folded white precast fins."""
from art import rectangle, metal, glass, warm, curtain, water, pavers, lit

PLACE = dict(name="One South First & Ten Grand", at=[-73.96670546,40.71598016],
             angle=-18.85, order=15, anchor=[13,0,132],
             view=[6,0,63,17.46,58,94], detail=68,
             replace=[[7,0,32,33]])
FINS = ("e2e4de","f6f6f0","faf9f4")
NEEDLE = metal("a1a9a9")
SHADE = metal("57666b")
WHITE = "edf1e9"


def fins(w, start, stop, floors, module, variant):
    # The precast face projects at a different angle across each bay.
    m = w.model
    n = round(w.length/module)
    span = w.length/n
    step = (stop-start)/floors
    for i in range(n+1):
        u = i*span
        c = (i*13+variant)%7
        a = (.21+c*.07)*(.91 if module < 2.4 else 1.25)
        b = u + (-1 if c in (2,3,6) else 1)*span*.132
        if m.detail:
            for s in (-1,1):
                p,q = (u+s*span*.211,.013),(b,.626)
                if s==1:
                    p,q=q,p
                m.quad(w.pt(p[0],start,p[1]),w.pt(q[0],start,q[1]),
                       w.pt(q[0],stop,q[1]),w.pt(p[0],stop,p[1]),
                       FINS[(i+s+variant)%3])
        else:
            w.panel(u,start,.32+a*.62,stop-start,FINS[c%3],.28)
    for j in range(floors+1):
        z = min(start+step*j,stop-.52)
        if m.detail:
            w.box(w.length/2,z,w.length+.43,.79,.51,WHITE,.327)
        else:
            w.panel(w.length/2,z,w.length,.45,WHITE,.418)
        if j<floors:
            for i in range(n):
                seed = (i*29+j*41+variant*17+13*i*j)%31
                if seed in (4,5,12,14,16,22):
                    w.panel((i+.5)*span,z+.52,span*.65,step-.55,warm("54727f"),.062)


def wing(m,x,y,width,depth,b,t,floors,module):
    ring=rectangle(x,y,width,depth)
    m.prism(ring,b,t,glass("628794"),"bfd0ce",bottom=True)
    for i,w in enumerate(m.walls(ring)):
        fins(w,b,t,floors,module,i+floors)


def build(m):
    lot = [(-19.7,-27.72),(28.35,-28.1),(28.14,30.13),(-2.33,29.84)]
    m.prism(lot,-3.7,14.3,glass("477380"),pavers("dacfc0"))
    for i,w in enumerate(m.walls(lot)):
        fins(w,0,14.3,3,4.61,i)
    # Lower workspace is wider and projects toward the river. The upper
    # bar touches both legs. Keep the opening completely clear.
    wing(m,13.1,-14.72,24.13,24.97,14.3,82.5,21,2.16)
    wing(m,11.15,19.26,29.55,19.55,14.3,82.5,16,3.04)
    wing(m,13.1,.32,24.13,55.05,82.5,126.1,13,2.16)
    m.box(13.1,-.6,126.1,18.86,47.5,1.28,NEEDLE,bottom=False)
    for i in (-1,1):
        m.box(14.9,17.68*i,127.38,10.62,11.71,5.21,"d2d9d5",top="afb7b5",bottom=False)
        if m.detail:
            for j in (-1,1):
                m.column(14.9,17.68*i+2.93*j,132.59,2.36,.54,SHADE,14,cap="73888c")
                m.box(9.54,17.68*i+2.93*j,128.3,.16,4.7,2.6,SHADE)
    m.box(-8.47,-14.6,14.3,6.64,20.74,.24,"e5d9bf",top=water("60c4c5"))
    for i in range(6):
        m.tree(2.76+i*3.8,4.7,14.3,4.4+i%3,"honeylocust")
        if m.detail:
            m.box(-2.61,-22.55+3.02*i,14.4,1.68,1.02,.25,"f8f0dd")
    if m.detail:
        m.box(14.3,-28.98,4.4,8.96,2.12,.37,SHADE,top=NEEDLE)
        m.box(14.3,-29.95,4.32,8.76,.17,.18,lit("ffcf90"))
        for x,y in ((-12,-29),(12,-29),(-11,6),(5,31),(22,31),(27,7)):
            m.light(x,y,4,10,"ffd18d")
