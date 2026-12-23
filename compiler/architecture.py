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


def facade(m, plan, z, top, surface, trim, *, bay=0, pier=.26, floors=0, belt=.32,
           rail=None, cap="a2afb3", crown=None, sides=None):
    """Build one storey range. 'plan' follows the outside counterclockwise.

    Keep the same envelope, room shader, corner piers and parapet at both
    scales. Add intermediate mullions and spandrels only for a near view.
    'sides' selects the dressed faces without opening the rest of the shell.
    """
    if top <= z or min(floors, bay, belt, pier) < 0:
        raise ValueError("Expected a rising facade with nonnegative dimensions")
    m.prism(plan, z, top, surface, cap)
    for i, w in enumerate(m.walls(plan)):
        width = w.length
        if width < .18 or (sides is not None and i not in sides):
            continue
        if crown:
            h = min(.72, (top-z)*.29)
            w.panel(width/2, top-h, width, h, crown, .21)
        if bay and pier:
            count = max(1, round(width/bay))
            size = min(pier, width/count*.78)
            for j in range(count+1):
                if not m.detail and j not in (0, count):
                    continue
                w.panel(size/2+(width-size)*j/count, z, size, top-z, trim, .14)
        if m.detail and floors and belt:
            height = (top-z)/floors
            for j in range(1, floors):
                w.panel(width/2, z+j*height-belt/2, width, belt, rail or trim, .073)


def arcade(m, plan, top, stone, glazing, *, bay=5.2, arch=False, base=-3.4,
           sill=.35, depth=.26, margin=.19, sides=None, cap="b7b8b6"):
    """A recessed shopfront or an arched colonnade on the selected frontages."""
    if bay <= 0 or not base <= sill < top-.85 or not 0 < margin < 1:
        raise ValueError("Check the arcade's bay, sill, top and pier fraction")
    m.prism(plan, base, top, stone, cap)
    for i, w in enumerate(m.walls(plan)):
        if w.length < 2 or (sides is not None and i not in sides):
            continue
        n = max(1, round(w.length/bay))
        step = w.length/n
        width = min(step*(1-margin), 1.75*(top-sill-.72)) if arch else step*(1-margin)
        height = top-sill-.72
        for j in range(n):
            x = step*(j+.5)
            if arch:
                w.arch(x, sill, width, height, glazing, .076, 9 if m.detail else 4)
            else:
                w.panel(x, sill, width, height, glazing, .076)
            if m.detail:
                spring = height - (width/2 if arch else 0)
                if width > 2.3:
                    w.panel(x, sill, .135, height, stone, .126)
                if spring > 3.8:
                    w.panel(x, sill+spring*.71, width, .16, stone, .163)
                if j and depth:
                    w.box(j*step, sill, step*margin*.74, depth, height, stone, depth*.46)
        w.panel(w.length/2, top-.52, w.length, .33, stone, .17+depth/2)


def mechanical(m, x, y, z, width, depth, height, screen, rim="bfc4c4", *, vents=2):
    """Recess the fan housings within a screened rooftop enclosure."""
    from art import rectangle
    plan = rectangle(x, y, width, depth)
    m.prism(plan, z, z+height, screen, rim)
    if not m.detail:
        return
    for w in m.walls(plan):
        for j in range(1, min(9, round(height/.62))):
            w.panel(w.length/2, z+.62*j, w.length, .16, rim, .087)
    for j in range(vents):
        a = x+width*((j+.5)/vents-.5)
        r = min(width/vents, depth)*.32
        m.column(a, y, z+height, r, .24, "53636e", 12)
        m.column(a, y, z+height+.24, r*.44, .14, rim, 9)
