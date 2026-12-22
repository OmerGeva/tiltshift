"""Metric glass and stone construction helpers shared by city recipes."""
from math import ceil, hypot
from art import along, scale, edges, metal


def outline(points, inset=.1):
    """Cut the corners of a convex footprint by a fixed distance."""
    out=[]
    for i,(x,y) in enumerate(points):
        for nx,ny in (points[i-1],points[(i+1)%len(points)]):
            amount=min(.48,inset/hypot(nx-x,ny-y))
            out.append(along((x,y),(nx,ny),amount))
    return out


def section(base, top, t):
    if len(base)!=len(top):
        raise ValueError("Each floor needs the same number of corners")
    return [along(a,b,t) for a,b in zip(base,top)]


def fins(m,base,roof,z,top,tint,r=.15,spacing=0):
    """Sloping edges and, optionally, a set of equally spaced fins."""
    for (a,b),(c,d) in zip(edges(base),edges(roof)):
        n=1
        if spacing and m.detail:
            n=max(1,round(hypot(b[0]-a[0],b[1]-a[1])/spacing))
        for i in range(n):
            m.beam((*along(a,b,i/n),z),(*along(c,d,i/n),top),r,tint,4)


def ribbon(m,base,roof,z,top,count,tint,width,over=.14,start=0,far=0):
    """Horizontal spandrels on a tapered shell, parallel to the floor plates."""
    if not m.detail and not far:return
    for i in range(1,count+1):
        if not m.detail and i%far:continue
        if i<=start:continue
        h=(top-z)/count
        a=section(base,roof,(i-width*.5/h)/count)
        b=section(base,roof,(i+width*.5/h)/count)
        for (u,v),(p,q) in zip(edges(a),edges(b)):
            w=m.wall(u,v)
            t=m.wall(p,q)
            m.quad(w.pt(0,z+h*i-width*.5,over),w.pt(w.length,z+h*i-width*.5,over),
                   t.pt(t.length,z+h*i+width*.5,over),t.pt(0,z+h*i+width*.5,over),tint)


def chamfered_slabs(m,ring,z,top,side,cap,bevel=.19):
    """A shallow canted top rim that catches light on a low roof or stair."""
    a=outline(ring,bevel)
    x,y=[sum(col)/len(a) for col in zip(*a)]
    diameter=max(hypot(u-x,v-y) for u,v in a)*2
    m.prism(a,z,top-bevel*.63,side,cap=False)
    m.prism(a,top-bevel*.63,top,cap,roof=scale(a,1-1.8*bevel/diameter,x,y))
