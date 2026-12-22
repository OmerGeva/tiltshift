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


def glass_stack(m, y, depth, floors, blocks, colors, frame):
    """Compose a long glass facade from interlocking runs. Each block
    contains floor indices, west and east limits, and a tint index. Each
    run owns only the exposed part of each horizontal shared face.
    """
    for k,(low,high,a,b,color) in enumerate(blocks):
        base, top = floors[low], floors[high]
        ring = [(a,y),(b,y),(b,y+depth),(a,y+depth)]
        m.sides(ring,base,ring,top,colors[color])
        for z,idx in ((base,k-1),(top,k+1)):
            if not 0<=idx<len(blocks):
                if z==top:
                    m.cap(ring,z,"b4c0c3")
                continue
            u,v=blocks[idx][2:4]
            for x,x2 in ((a,min(u,b)),(max(a,v),b)):
                if x2-x>.02:
                    m.quad((x,y,z),(x2,y,z),(x2,y+depth,z),(x,y+depth,z),"ccd0cb")
        if not m.detail:
            continue
        for w in m.walls(ring):
            width=w.length
            for j in range(low,high):
                w.panel(width/2,floors[j],width,.14,frame,.046)
            n=max(2,round(width/3.12))
            for i in range(n):
                w.panel(.06+i*width/n,base,.13,top-base,frame,.064)
            w.panel(width/2,top-.17,width,.17,metal("bac8c8"),.044)
