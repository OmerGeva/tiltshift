"""Ruled deck surfaces. The long axis is local +Y and the datum is the river."""
from math import pi,cos,sin,atan2
from art import lit,along,rectangle,pavement


def girder(m, a, b, width, depth, tint, web=None):
    """Rectangular section along any 3D line. Depth follows the local up
    vector in the plane of the beam. A separate colour picks out the web.
    """
    from math import hypot
    dx,dy,dz=(v-u for u,v in zip(a,b))
    d=hypot(dx,dy)
    length=hypot(d,dz)
    if length<.001:return
    if d<.001:
        m.box(*a[:2],min(a[2],b[2]),width,depth,length,tint)
        return
    ux,uy=-dy/d,dx/d
    vx,vy,vz=-dx*dz/(d*length),-dy*dz/(d*length),d/length
    def end(p):
        def corner(i,j):
            u,v=i*width*.5,j*depth*.5
            return p[0]+u*ux+v*vx,p[1]+u*uy+v*vy,p[2]+v*vz
        return [corner(-1,-1),corner(1,-1),corner(1,1),corner(-1,1)]
    p,q=end(a),end(b)
    for i in range(4):
        m.quad(p[i-1],p[i],q[i],q[i-1],tint if i%2 or not web else web)
    m.quad(*p[::-1],tint)
    m.quad(*q,tint)


class Deck:
    def __init__(self,m,height):
        self.m=m
        self.height=height

    def point(self,x,y,z=0):
        return x,y,self.height(y)+z

    def slab(self,x,a,b,w,z,depth,color,top=None):
        u,v=x-w/2,x+w/2
        p=self.point
        self.m.quad(p(u,a,z),p(v,a,z),p(v,b,z),p(u,b,z),pavement(top or color) if w>=2.3 or top else color)
        base=z-depth
        self.m.quad(p(u,b,base),p(v,b,base),p(v,a,base),p(u,a,base),color)
        for i,j in [(u,a),(v,b)]:
            k=b if j==a else a
            self.m.quad(p(i,j,z),p(i,k,z),p(i,k,base),p(i,j,base),color)

    def line(self,x,a,b,w,color,z=.03):
        u,v=x-w/2,x+w/2
        p=self.point
        self.m.quad(p(u,a,z),p(v,a,z),p(v,b,z),p(u,b,z),pavement(color))

    def highway(self,x,a,b,width,lanes,z=.03):
        n=max(1,round((b-a)/8.2))
        for j in range(lanes+1):
            centre=x+(j/lanes-.5)*width
            if j in (0,lanes):
                self.line(centre,a,b,.183,"fff5d9" if j else "ffe195",z)
            else:
                for i in range(n):
                    d=(b-a)/n
                    self.line(centre,a+(i+.3)*d,a+(i+.65)*d,.24,"eaf0ec",z)

    def arch_light(self,x,y,h=7.3,r=2.2,side=1):
        m=self.m
        p=self.point
        dark="647987"
        m.column(*p(x,y,.51),.132,h,dark,6,.089)
        path=[p(x+side*r*(1-cos(i*pi/12)),y,h+.5+r*sin(i*pi/12)) for i in range(7)]
        m.rail(path,.111,dark,5)
        a,b,c=path[-1]
        m.box(a,b,c-.117,.93,.48,.19,lit("ffe8b0"))
        m.light(a,b,c-.12,1.53*(r+h),"ffb859",True)


def stay(m,a,b,r,tint,steel):
    """Cable and the larger anchorage sleeve where it meets the deck."""
    m.beam(a,b,r,tint,5 if m.detail else 4)
    if m.detail:
        m.beam(along(a,b,.94),b,r*1.76,steel,6)


def sweep(m, path, thickness=1.04, curb="bfb398", asphalt="76808a", rail="e0cfaf",
          lines=True, side=.39, divider=False):
    """A continuous deck along a bend. Each sample is (x, y, z, width).
    Intersect the two side lines at each knot so a turn has no cracks.
    """
    from math import hypot
    vec=[]
    for a,b in zip(path,path[1:]):
        dx,dy=b[0]-a[0],b[1]-a[1]
        t=hypot(dx,dy)
        vec.append((-dy/t,dx/t))
    frames=[]
    for (x,y,z,w),u,v in zip(path,vec[:1]+vec,vec+vec[-1:]):
        s=max(.65,1+u[0]*v[0]+u[1]*v[1])
        frames.append((x,y,z,w,(u[0]+v[0])/s,(u[1]+v[1])/s))
    def p(pos,d,h):
        x,y,z,w,u,v=pos
        return x+u*d,y+v*d,z+h
    for a,b in zip(frames,frames[1:]):
        def at(q,s,h=0,offset=0):
            return p(q,s*(q[3]/2-offset),h)
        def strip(s,i,j,h,k,tint):
            m.quad(at(a,s,h,i),at(b,s,h,i),at(b,s,k,j),at(a,s,k,j),tint)
        m.quad(at(a,1),at(a,-1),at(b,-1),at(b,1),pavement(asphalt))
        m.quad(at(a,-1,-thickness),at(a,1,-thickness),at(b,1,-thickness),at(b,-1,-thickness),curb)
        for s in (-1,1):
            strip(s,0,0,-thickness,.19,curb)
            strip(s,0,side,.19,.19,curb)
            strip(s,side,side,.19,0,curb)
            if lines:strip(s,side+.16,side+.29,.04,.04,"ffe3ae")
            if not rail:continue
            p0=at(a,s,1.24,.14)
            p1=at(b,s,1.24,.14)
            m.beam(p0,p1,.123,rail,5)
            if not m.detail:continue
            m.beam(at(a,s,.64,.14),at(b,s,.64,.14),.071,rail,4)
            n=max(1,round(hypot(a[0]-b[0],a[1]-b[1])/1.3))
            for i in range(n):
                q=along(p0,p1,i/n)
                m.beam(q,(*q[:2],q[2]-1.12),.066,rail,4)
        if divider:
            m.quad(p(a,-.086,.041),p(b,-.086,.041),p(b,.086,.041),p(a,.086,.041),"ffdf7e")


def viaduct(m,samples,width,lanes=2,posts=(),lamps=(),asphalt="667380",line="fff5dc",
            beam="637486",edge="c7cad0",concrete="b2b1ad"):
    """A continuous graded motorway span with dashed lane markings.

    Vertices supply x, y and the road surface elevation. Supports and lights
    follow selected transverse sections so their feet can clear rail lines.
    """
    from math import hypot
    path=[]
    for i,(x,y,z) in enumerate(samples):
        a,b=samples[max(0,i-1)],samples[min(len(samples)-1,i+1)]
        dx,dy=b[0]-a[0],b[1]-a[1]
        length=hypot(dx,dy)
        path.append((x,y,z,-dy/length,dx/length))
    def p(f,offset,h):
        x,y,z,u,v=f
        return x+u*offset,y+v*offset,z+h
    advance=0
    w=width*.5
    for a,b in zip(path,path[1:]):
        def band(x,y,z,q,paint):
            m.quad(p(a,x,z),p(b,x,z),p(b,y,q),p(a,y,q),paint)
        band(w,-w,0,0,pavement(asphalt))
        band(-w,w,-1.47,-1.47,beam)
        length=hypot(a[0]-b[0],a[1]-b[1])
        for side in (-1,1):
            x=w*side
            y=(w-.377)*side
            band(x,x,-1.48,-.48,beam)
            band(x,x,-.49,.939,edge)
            band(x,y,.94,.94,"ebebe4")
            band(y,y,.94,-.13,edge)
            band((w-.94)*side,(w-1.093)*side,.051,.051,line if side<0 else "ffd875")
        if m.detail:
            for j in range(1,lanes):
                center=(1-2*j/lanes)*(w-1.09)
                start=-(advance%8.64)
                while start<length:
                    u,v=max(start,0)/length,min(1,(start+3.31)/length)
                    if u<v:
                        def at(t,s):return along(p(a,center+s*.097,.047),p(b,center+s*.097,.047),t)
                        m.quad(at(u,1),at(v,1),at(v,-1),at(u,-1),line)
                    start+=8.64
        advance+=length
    for idx in posts:
        f=path[idx]
        z=f[2]
        if z<1.66:continue
        angle=atan2(f[4],f[3])
        m.box(f[0],f[1],-4.54,2.61,3.2,z+1.75,concrete,angle)
        m.prism(rectangle(*f[:2],2.61,3.2,angle),z-2.91,z-1.41,concrete,
                roof=rectangle(*f[:2],width*.79,3.2,angle))
    if m.detail:
        for idx in lamps:
            f=path[idx]
            foot=p(f,-w+.22,.84)
            head=p(f,-w+.21,7.31)
            lamp=p(f,-w+2.4,8.31)
            m.beam(foot,head,.084,beam,5)
            m.beam(head,lamp,.089,beam,5)
            m.box(*lamp,.56,.88,.154,lit("ffdf95"))
            m.light(*lamp,13,"ffae56",True)


def suspension(m, cable, deck, a, b, count, paint, radius=.25, wire="797779",
               strand=.055, sparkle=0, hue="fff1de", links=1, pair=False):
    """Draw one span between two stations. cable(y) and deck(y) supply
    (x,z) at station y. Intermediate verticals follow the same catenary
    approximation and grade as their attachments. No pre-baked viewpoint.
    """
    n=count if m.detail else max(6,round(count*.5))
    def top(y):
        x,z=cable(y)
        return x,y,z
    point=top(a)
    for i in range(1,n+1):
        y=a+(b-a)*i/n
        next_point=top(y)
        m.wire(point,next_point,radius,paint)
        point=next_point
        if i==n:continue
        x,z=deck(y)
        if i%links==0 and point[2]>z+.42:
            if pair and m.detail:
                for sign in (-1,1):
                    off=sign*radius*.745
                    m.wire((point[0]+off,y,point[2]),(x+off,y,z),strand,wire)
            else:
                m.wire(point,(x,y,z),strand*(1.35 if pair else 1.),wire)
        if sparkle and i%max(1,round(n/sparkle))==0:
            x,y,z=point
            m.light(x,y,z+radius+.13,5.7,hue,True)
            if m.detail:
                m.ellipsoid(x,y,z+radius+.13,.244,.281,.259,lit(hue),6,3)


def lattice(m,x,level,y0,y1,bottom,top,n,tint,width=.123,cross=False):
    """One Warren truss. Use for railings and the webs of long viaducts."""
    for i in range(n):
        y=y0+(y1-y0)*i/n
        v=y0+(y1-y0)*(i+1)/n
        def p(q,upper):return x,q,level(q)+(top if upper else bottom)
        m.wire(p(y,i%2),p(v,(i+1)%2),width,tint)
        if cross:m.wire(p(y,(i+1)%2),p(v,i%2),width,tint)


def trestle(m,x,y,z,h,foot,crown,panel_count,rib,base,pale,dark,thin=False):
    """Battered steel pier. The four tapered legs share their panel nodes."""
    def point(i,j,k):
        t=k/panel_count
        return (x+i*(foot[0]*(1-t)+crown[0]*t)*.5,
                y+j*(foot[1]*(1-t)+crown[1]*t)*.5,z+t*h)
    for a,b in ((-1,-1),(-1,1),(1,1),(1,-1)):
        c,d=b,-a
        p,q=point(a,b,0),point(a,b,panel_count)
        girder(m,p,q,rib,rib,base,pale)
        if not m.detail and thin:continue
        for j in range(panel_count):
            lo,hi=point(a,b,j),point(a,b,j+1)
            far,other=point(c,d,j),point(c,d,j+1)
            if m.detail:
                m.wire(lo,far,rib*.24,base)
                girder(m,lo,other,.298*rib,.402*rib,pale)
                m.wire(hi,far,rib*.161,base)
                if not thin:
                    m.wire(along(lo,other,.35),along(hi,far,.35),rib*.081,dark)
                    m.wire(along(lo,other,.65),along(hi,far,.65),rib*.081,dark)
                m.box(*lo,rib*1.13,rib*1.13,rib*.5,base)
            else:
                m.wire(hi,far,rib*.201,base)
                m.wire(lo,other,rib*.201,pale)
