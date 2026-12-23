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


def bays(m, plan, z, top, stone, trim, panes, *, floors=2, bay=4.2,
         sides=None, arch=False, cap="999e9d", width=.46, base=-3,
         piers=False, cornice=.44):
    """Masonry with a sill, window reveals and a projecting roof line.

    'z' starts the first occupied floor, above a solid plinth. A list of
    paints alternates lit and dark panes. Keep major openings at a distance.
    """
    from art import rectangle
    if len(plan) == 4 and isinstance(plan[0], (int, float)):
        plan = rectangle(*plan)
    if not (0 < width < 1 and floors > 0 and bay > 0 and base <= z < top):
        raise ValueError("Check bay dimensions and storey heights")
    h = (top-z)/floors
    m.prism(plan, base, top, stone, cap)
    for i, w in enumerate(m.walls(plan)):
        if w.length < 1 or (sides is not None and i not in sides):
            continue
        c = w.length/2
        count = max(1, round((w.length-.5)/bay))
        step = (w.length-.42)/count
        size = step*width
        if cornice:
            w.box(c, top-cornice, w.length+cornice, cornice, cornice, trim, cornice*.19)
        if m.detail and z > base+.3:
            w.panel(c, z-.25, w.length, .25, trim, .082)
        for j in range(floors):
            b = z + (j+.17)*h
            rounded = arch and j == floors-1
            if m.detail and j:
                w.panel(c, b-.28*h, w.length, h*.045, trim, .071)
            if not m.detail and count*floors > 36:
                w.panel(c, b+.06*h, w.length-.65, .46*h,
                        panes[0] if isinstance(panes,list) else panes, .073)
                continue
            for k in range(count):
                p = .21+step*(k+.5)
                glass = panes[(3*k+j+i)%len(panes)] if isinstance(panes,list) else panes
                if rounded:
                    w.arch(p, b, min(size,h*.96), .67*h, glass, .094, 6 if m.detail else 3)
                else:
                    w.panel(p, b, size, .60*h, glass, .094)
                if m.detail:
                    w.panel(p, b-.13, size+.27, .13, trim, .146)
                    if size > 1.95:
                        w.panel(p, b, .11, .62*h if rounded else .60*h, trim, .16)
        if m.detail and piers:
            for j in range(count+1):
                w.box(.21+step*j, z, min(.56, step*.22), .36, top-z-.18, trim, .07)


def steps(w, s, z, width, run, drop, stone, *, count=8, out=0, base=None, rails=0):
    """Descending steps in front of a wall, with optional solid cheek walls."""
    n = count if w.model.detail else min(count, 3)
    foot = z-drop-.3 if base is None else base
    if foot >= z-drop or min(n, run, width, drop) <= 0:
        raise ValueError("Check stair base, count, width, run and drop")
    for j in range(n):
        w.box(s, foot, width, run/n, z-drop*j/n-foot, stone, out+run*(j+.5)/n)
    if rails:
        for sign in (-1,1):
            x = s+sign*width/2
            a,b = x-rails/2,x+rails/2
            path = [w.xy(a,out+run),w.xy(b,out+run),w.xy(b,out),w.xy(a,out)]
            top = [(*p,z+rails*.78-(drop if j<2 else 0)) for j,p in enumerate(path)]
            w.model.quad(*top, stone)
            for j in range(4):
                w.model.quad((*path[j-1],foot),(*path[j],foot),top[j],top[j-1],stone)


def pillar(m, x, y, z, height, r, stone, trim, *, n=8):
    """Tapered shaft and square capital. Only the shaft survives at a distance."""
    m.column(x,y,z,r,height,stone,n if m.detail else 5,r*.83,cap=False)
    if m.detail:
        m.column(x,y,z,r*1.19,height*.044,trim,n)
        m.column(x,y,z+height*.924,r*.86,height*.05,trim,n,r*1.21)
        m.box(x,y,z+height*.972,r*2.44,r*2.44,height*.028,trim)


def portico(w, s, z, width, depth, height, count, stone, trim, *,
            rise=0, radius=None, base=-3, run=0, drop=None, roof=None, double=False):
    """Colonnade from the given facade. Height ends under the entablature."""
    if count < 2 or min(width, depth, height) <= 0:
        raise ValueError("Check dimensions and number of columns")
    m = w.model
    r = radius or min(height*.056, width/count*.218)
    h = height*.147
    if z>base:
        w.box(s, base, width+.42, depth, z-base, stone, depth/2)
    if run:
        steps(w,s,z,width,run,z if drop is None else drop,trim,
              out=depth,count=max(5,round(run/.5)),base=base,rails=min(r*1.44,1.7))
    span = width-3.25*r
    for k in range(count):
        u = s+span*(k/(count-1)-.5)
        for v in ([depth-1.6*r,depth*.38] if double and m.detail else [depth-1.6*r]):
            pillar(m,*w.xy(u,v),z,height,r,stone,trim)
    a = z+height
    w.box(s,a,width,depth,h,stone,depth/2,top=roof or trim)
    for e in (0,h*.84):
        w.box(s,a+e,width+.43,depth+.3,h*.16,trim,depth/2+.16)
    if rise:
        a+=h
        for sign in (-1,1):
            u = s+sign*(width/2+.24)
            m.quad(w.pt(u,a,0),w.pt(u,a,depth+.33),w.pt(s,a+rise,depth+.33),
                   w.pt(s,a),roof or trim)
        left = w.pt(s-width/2,a,depth+.25)
        right = w.pt(s+width/2,a,depth+.25)
        peak = w.pt(s,a+rise,depth+.25)
        m.tri(left,right,peak,stone)
        if m.detail:
            m.rail([left,peak,right],min(.26,width*.01),trim,5)


def mansard(m, x, y, z, w, d, rise, paint, trim, panes, *, inset=None, bay=4.6, sides=None):
    """Truncated steep roof with a shallow top slope and projecting dormers."""
    from art import rectangle
    from details import hip
    a = min(w*.19,d*.19,rise*.41) if inset is None else inset
    if a<=0 or 2*a>=min(w,d) or bay<=0 or rise<=0:
        raise ValueError("Check mansard footprint, rise and inset")
    plan = rectangle(x,y,w,d)
    top = rectangle(x,y,w-2*a,d-2*a)
    m.prism(plan,z,z+rise*.82,paint,cap=False,roof=top)
    hip(m,x,y,z+rise*.82,w-2*a,d-2*a,rise*.18,paint)
    for i,wall in enumerate(m.walls(plan)):
        wall.box(wall.length/2,z-.29,wall.length+.31,.42,.36,trim)
        if not m.detail or (sides is not None and i not in sides):
            continue
        n = max(1,round((wall.length-2*a)/bay))
        step = (wall.length-2*a)/n
        size = min(1.93,step*.57,.41*rise)
        for j in range(n):
            s = a+(j+.5)*step
            depth = .69*a
            wall.box(s,z+.07*rise,size,depth,.51*rise,trim,-depth/2)
            wall.arch(s,z+.11*rise,size*.73,.42*rise,panes,.06,5)
            wall.box(s,z+.58*rise,size+.22,depth+.21,.14,trim,-depth/2)


def marquee(w, s, z, width, depth, height, enamel, light, *, out=0, bulbs=0):
    """Blank, projecting theatre canopy. Paint the bands and bulbs separately."""
    w.box(s,z,width,depth,height,enamel,out+depth/2)
    for a in (.07,.83):
        w.box(s,z+height*a,width+.18,depth+.09,height*.095,light,out+depth/2+.045)
    for j in range(bulbs if w.model.detail else 0):
        x = s+width*((j+.5)/bulbs-.5)
        w.model.light(*w.xy(x,out+depth),z+.07,.83,"ffb559",True)
    w.model.light(*w.xy(s,out+depth*.8),z-.22,depth*1.55,"ffc57e")


def stand(m, front, back, z, top, rows, color, concrete="bcb9ad", *, base=None, aisle=1.6):
    """One straight or curved seating deck. Use matching open polylines.

    Each panel owns half an aisle at either end. At a distance replace the
    individual risers with a continuous incline, leaving the fascia in place.
    """
    from art import seats
    if len(front)!=len(back) or len(front)<2 or rows<1 or z>=top:
        raise ValueError("Check stand sections and rake")
    bottom = z-1.35 if base is None else base
    for (a,b),(p,q) in zip(zip(front,front[1:]),zip(back,back[1:])):
        m.quad((*a,bottom),(*b,bottom),(*b,z),(*a,z),concrete)
        m.quad((*q,bottom),(*p,bottom),(*p,top),(*q,top),concrete)
        if not m.detail:
            m.quad((*a,z),(*b,z),(*q,top),(*p,top),seats(color))
            continue
        cut = min(.2,aisle/(2*max(.1,hypot(b[0]-a[0],b[1]-a[1]))))
        a1,b1 = along(a,b,cut),along(b,a,cut)
        p1,q1 = along(p,q,cut),along(q,p,cut)
        for c,d,r,s in [(a,a1,p,p1),(b1,b,q1,q)]:
            m.quad((*c,z+.05),(*d,z+.05),(*s,top+.05),(*r,top+.05),concrete)
        for j in range(rows):
            h = z+(top-z)*j/rows
            t = z+(top-z)*(j+1)/rows
            left,right = along(a1,p1,j/rows),along(b1,q1,j/rows)
            u,v = along(a1,p1,(j+1)/rows),along(b1,q1,(j+1)/rows)
            m.quad((*left,h),(*right,h),(*right,t),(*left,t),seats(color))
            m.quad((*left,t),(*right,t),(*v,t),(*u,t),seats(color))
        m.quad((*p,top),(*q,top),(*q,top+.81),(*p,top+.81),concrete)
    for i in (0,-1):
        a,b = front[i],back[i]
        m.quad((*a,bottom),(*b,bottom),(*b,top),(*a,z),concrete)


def floodlights(m, x, y, z, width, height, bearing, *, rows=2, posts=2):
    """Aim a bank at the field. Bearing is the orientation of the crossbar in radians."""
    from math import sin, cos
    from art import metal, lit
    steel = metal("819092")
    dx,dy = width*.5*cos(bearing),width*.5*sin(bearing)
    w = m.wall((x-dx,y-dy),(x+dx,y+dy))
    for j in range(posts):
        p = w.xy((j+.5)*width/posts)
        m.column(*p,z,.31,height,steel,6,.17)
    w.box(width/2,z+height-.1,width,.62,rows*.83+.22,steel)
    for j in range(rows):
        w.panel(width/2,z+height+j*.83,width-.53,.67,lit("fffae2"),.36)
    if m.detail:
        for j in range(1,round(width)):
            w.panel(j,z+height,.12,rows*.82,steel,.41)
    m.light(*w.xy(width/2,1),z+height,12,"ffefc7")
