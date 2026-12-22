"""A zinc bridge between two stepped apartment wings and a copper base."""
from art import rectangle, glass, metal, warm, turf, pavers, leaf

PLACE = dict(name="325 Kent Avenue", at=[-73.96662111,40.71343669], angle=-18.85,
             view=[-11,1,23,17.93,55,131], anchor=[-36,0,52],
             replace=[[0,0,58,39]], detail=95, order=22)
ZINC = metal("c5c7bf")
BRONZE = metal("a36449")
PANE = glass("426471")
SLATE = "726967"
RAIL = metal("6b858a")
STONE = pavers("cbc0a9")


def apertures(m, a, b, z, rows, pitch, variant=0, balconies=False):
    w=m.wall(a,b)
    n=round(w.length/2.88)
    span=w.length/n
    for i in range(rows):
        for j in range(n):
            seed=(41*i+71*j+i*j*19+variant)%47
            mid=span*(j+.5)
            pane=warm("5a6c70") if seed<10 else PANE
            y=z+i*pitch+.37
            if m.detail and seed%4:
                w.panel(mid-.18*span,y,.36*span,pitch*.71,pane,.09)
                w.panel(mid+.26*span,y,.23*span,pitch*.71,PANE,.09)
            else:
                w.panel(mid,y,.59*span,pitch*.71,pane,.09)
        if balconies and m.detail:
            w.box(w.length*.5,y-.33,w.length,.99,.21,ZINC,.41)
            w.box(w.length*.5,y+.52,w.length,.075,.176,RAIL,.83)
            for k in range(n):
                w.box(span*(k+.5),y-.29,.08,.08,.86,RAIL,.83)


def build(m):
    # Low two-storey retail slab, sunken garden in the centre.
    m.box(-.37,.29,-2.2,95.55,54.17,9.67,BRONZE,top=STONE,bottom=False)
    for a,b in (( (-48.15,-26.8),(47.4,-26.8)),((47.4,-26.8),(47.4,27.37)),
                ((47.4,27.37),(-48.15,27.37)),((-48.15,27.37),(-48.15,-26.8))):
        apertures(m,a,b,.18,2,3.56,8)
    m.box(39.45,.29,7.47,15.61,18.12,6.87,BRONZE,top=STONE,bottom=False)
    apertures(m,(47.32,-8.77),(47.32,9.35),7.47,2,3.4)
    m.box(-5.68,.29,7.47,57.75,11.1,.21,"8e8369",top=turf("73a85a"))
    for i in range(8):
        m.tree(-32.2+i*7.5,3.45*(-1)**i,7.64,5.36+(i*13)%4,"linden")
    floor = 2.953
    top = 16.04+12*floor
    for side in (-1,1):
        cy = side*17.97+.29
        inner, outer = cy-8.91*side,cy+8.91*side
        m.box(-.37,cy,7.47,95.55,17.82,8.57,BRONZE,top=STONE,bottom=False)
        left,right=-48.145,47.405
        for y in (inner,outer):
            a,b=(left,y),(right,y)
            if (y>cy):
                a,b=b,a
            apertures(m,a,b,7.47,3,2.84,5*side)
        for x in (left,right):
            a,b=(x,cy-8.91),(x,cy+8.91)
            if x<0:
                a,b=b,a
            apertures(m,a,b,7.47,3,2.84,side)
        # Taller toward Kent. Extended terraces descend to the low blocks.
        for i, (x0,x1,rows) in enumerate(((-48.1,-26.8,12),(-26.8,-10.5,11),
                                          (-10.5,3.9,9),(3.9,15.4,7),
                                          (15.4,26.9,5),(26.9,36.7,3),(36.7,47.3,1))):
            z = 16.04+rows*floor
            m.box((x0+x1)*.5,cy,16.04,x1-x0,17.82,z-16.04,ZINC,top=STONE,bottom=False)
            a,b=(x0,outer),(x1,outer)
            c,d=(x1,inner),(x0,inner)
            if side==1:
                a,b,c,d=b,a,d,c
            apertures(m,a,b,16.04,rows,floor,3*side+i,balconies=i in (1,2))
            apertures(m,c,d,16.04,rows,floor,9+i)
            apertures(m,(x1,cy-8.91),(x1,cy+8.91),max(16.04,z-2*floor),min(rows,2),floor,4+i)
            if not i:
                apertures(m,(x0,cy+8.91),(x0,cy-8.91),16.04,rows,floor,side)
            else:
                m.box(x1-1.08,cy,z,.89,15.71,.63,"8b704f",top=leaf("92b962"))
                if m.detail:
                    m.tree(x1-2.92,cy+side*5.34,z,3.84+i%2,"maple")
                    m.box(x1-4,cy+side*.56,z,1.96,3.22,.69,"e4d9c1")
        m.box(-33.68,cy,top,6.21,11.2,2.79,"848785",top="a7a9a5",bottom=False)
        if m.detail:
            for i in (-1,1):
                m.column(-33.68,cy+3*i,top+2.79,1.91,.43,RAIL,14,cap="596565")
                m.tree(-41.88,cy+i*5.09,top,3.64,"elm")
    # Keep the full-height opening clear and expose the bridge soffit.
    base = top-3*floor
    m.box(-39.26,.29,base,17.68,18.12,3*floor,ZINC,top=STONE)
    for x in (-48.1,-30.42):
        a,b=(x,-8.77),(x,9.35)
        if x< -40:
            a,b=b,a
        apertures(m,a,b,base,3,floor,3)
    if m.detail:
        for i in range(7):
            m.box(-46.7+2.4*i,.29,base-.19,.48,18.12,.21,SLATE)
        for y in (-19,-10,10,19):
            m.light(-49.25,y,4.2,8.35,"ffb873")
