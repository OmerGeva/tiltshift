"""Glazed volumes with inclined facades and an open, sloping parapet."""
from math import floor
from art import curtain, glass, metal, along, edges, washed, lit
from architecture import fins, ribbon

SILVER=metal("c2d6dd")
CHARCOAL=metal("46576a")
GLINT=washed("def8ff")


def tower(m,base,roof,z,top,paint,cap="929eaa",trim=SILVER,levels=0,spandrel=None,depth=.36):
    """Parallel floor plates with optional full-width spandrels."""
    m.prism(base,z,top,paint,cap,roof)
    if trim:
        fins(m,base,roof,z,top,trim,depth)
    if levels:
        ribbon(m,base,roof,z,top,levels,spandrel or CHARCOAL,.28,.083)
    if cap:
        m.edge(roof,top,.25,trim or SILVER,4)


def crown(m,shape,z,heights,tint,skin=glass("407193"),step=4.1):
    """High corners above a recessed plant room. The perforated A-frames
    are visible from above and support the open rim on the long diagonal.
    """
    cap=z-1.6
    m.prism(shape,cap,z,skin,"536276")
    peak=max(heights)
    m.edge(shape,z,.35,SILVER)
    for (p,q),(a,b) in zip(edges(shape),edges(heights)):
        wall=m.wall(p,q)
        m.quad((*p,z),(*q,z),(*q,b),(*p,a),skin)
        m.beam((*p,a),(*q,b),.43,GLINT,5)
        m.beam((*p,z),(*p,a),.43,SILVER,5)
        if not m.detail:continue
        for j in range(1,1+floor((max(a,b)-z)/step)):
            level=z+step*j
            t=(level-a)/(b-a) if a!=b else 0.
            if t<=0 or t>=1:
                left,right=0,1
            else:
                left,right=(t,1) if b>a else (0,t)
            w=wall.length
            if (right-left)*w>.31:
                m.quad(wall.pt(left*w,level-.17,.094),wall.pt(right*w,level-.17,.094),
                       wall.pt(right*w,level+.17,.094),wall.pt(left*w,level+.17,.094),tint)
        n=round(wall.length/5.45)
        for i in range(n):
            k=wall.length/n
            h=a+(b-a)*i/n
            m.beam(wall.pt(k*i,z,-.45),wall.pt(k*i,h,-.45),.168,SILVER,4)
            m.beam(wall.pt(k*(i+1),z,-.45),wall.pt(k*i,h,-.45),.125,SILVER,4)
    if m.detail:
        a,b=shape[1],shape[3]
        def end(t,side=0,z=0):
            u,v=along(a,b,t)
            return (u+side,v+side,heights[1]+(heights[3]-heights[1])*t+z)
        for side in [-1.35,1.35]:
            m.beam(end(0,side,-.8),end(1,side,-.8),.43,SILVER,5)
            for i in range(10):
                p=end(i/10,side,-.8);q=end((i+1)/10,side,-.8)
                m.beam((*p[:2],z),p,.24,SILVER,5)
                m.beam((*p[:2],z),q,.17,SILVER,5)
        m.quad(end(0,-1.33,-.32),end(1,-1.33,-.32),end(1,1.33,-.32),end(0,1.33,-.32),CHARCOAL)
        for p,h in zip(shape,heights):
            m.column(*p,h,.319,.54,lit("ff7161"),7)
        for i in range(4):
            x,y=along(shape[0],shape[1],.19+.21*i)
            x,y=along((x,y),along(shape[3],shape[2],.19+.21*i),.76 if i>=2 else .27)
            m.box(x,y,z,6.4,6.42,3.7,"75899b",top="adb5b9",bottom=False)
            m.column(x,y,z+3.69,2.43,.21,CHARCOAL,10)
            m.column(x,y,z+3.87,.59,.295,"798892",8)
    m.light(*shape[heights.index(peak)],peak+.35,13,"ff5740",True)
