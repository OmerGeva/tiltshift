"""Fittings for mill buildings and storehouses, measured along a Wall."""
from math import pi, sin, cos
from art import warm, glass, lit, metal

IRON = "40404b"
SASH = "372f34"
SILL = "c19d83"


def segment(w, s, z, span, drop, thickness, paint, out=.17, n=6):
    """Shallow segmental window head. z is the spring line."""
    def at(i, dz):
        t = i*2/n-1
        return w.pt(s+t*span/2,z+dz+drop*(1-t*t),out)
    for i in range(n):
        w.model.quad(at(i,0),at(i+1,0),at(i+1,thickness),at(i,thickness),paint)


def loft(w, s, z, span, h, on=False, divisions=2, out=.06, arch=True, sill=SILL, edge=SASH):
    tint = warm("606974") if on else glass("455362")
    w.panel(s,z,span,h,edge,out)
    w.panel(s,z+.08,span-.16,h-.18,tint,out+.024)
    w.panel(s,z+h*.654,span-.1,.074,edge,out+.04)
    for i in range(1,divisions):
        w.panel(s+span*(i/divisions-.5),z,.072,h,edge,out+.04)
    if arch:
        segment(w,s,z+h-.11,span,.088,.1,edge,out+.048)
        segment(w,s,z+h-.011,span+.33,.12,.235,arch,out+.12)
    w.box(s,z-.16,span+.26,.26,.145,sill,out)


def escape(w, center, width, floors, depth=1.28, paint=IRON):
    """Iron landings, diagonal stairs and balustrades. Heights are absolute."""
    m = w.model
    lo = center-width/2
    hi = center+width/2
    for j,z in enumerate(floors):
        w.box(center,z,width,depth,.105,paint,.125+depth/2)
        for x in (lo+.03,hi-.03):
            m.beam(w.pt(x,z-.87,.14),w.pt(x,z,depth),.048,paint,4)
            w.box(x,z,.065,depth,.94,paint,.12+depth/2)
            m.wire(w.pt(x,z+.99,.1),w.pt(x,z+.99,depth+.12),.035,paint)
        for h in (.15,.84,1.02):
            m.wire(w.pt(lo,z+h,depth+.12),w.pt(hi,z+h,depth+.12),.036,paint)
        n=round(width/.155)
        for i in range(n+1):
            s=lo+width*i/n
            m.wire(w.pt(s,z+.1,depth+.12),w.pt(s,z+1.02,depth+.12),.02,paint)
        if j==0:
            continue
        prev=floors[j-1]
        a,b=lo+.44,hi-.44
        for d in (.27,depth-.12):
            for h in (0,.79):
                m.beam(w.pt(a,prev+h,d),w.pt(b,z+h,d),.061 if not h else .036,paint,5)
        for i in range(1,17):
            w.box(a+(b-a)*i/17,prev+(z-prev)*i/17,.236,depth-.31,.064,paint,depth/2+.07)


def loading(w, s, z, width, depth=2.1, tint=IRON):
    m = w.model
    w.box(s,z,width,depth,.155,tint,depth*.48)
    w.box(s,z+.07,width+.1,.09,.21,tint,depth-.03)
    w.panel(s,z+.265,width,.057,"888895",depth+.023)
    for x in (s-width*.4,s+width*.4):
        m.wire(w.pt(x,z+.16,depth*.919),w.pt(x,z+2,.09),.036,IRON)
        w.box(x,z-.08,.72,.16,.074,lit("ffdeaa"),depth*.7)
        m.light(*w.pt(x,z-.147,depth*.7),5.4,"ffc477")


def canvas(w,s,z,width,depth,paint="af4032"):
    """A fabric barrel canopy with a piping edge."""
    m=w.model
    def point(k,d):
        return w.pt(s+.5*width*cos(k*pi/10),z+.36*width*sin(k*pi/10),d)
    for k in range(10):
        m.quad(point(k,.02),point(k,depth),point(k+1,depth),point(k+1,.02),paint)
        m.tri(w.pt(s,z,depth),point(k,depth),point(k+1,depth),paint)
        m.wire(point(k,depth),point(k+1,depth),.026,"e8cfad")
    w.box(s,z-.18,width,.06,.182,paint,depth)


def globe(w,s,z,arm=.63):
    """Bracket lamp attached to one of the piers."""
    m=w.model
    w.box(s,z-.3,.19,.19,.35,IRON,.12)
    m.beam(w.pt(s,z-.18,.14),w.pt(s,z-.18,arm),.043,IRON)
    m.beam(w.pt(s,z-.18,arm),w.pt(s,z,arm),.06,IRON)
    m.ellipsoid(*w.pt(s,z+.11,arm),.157,.157,.178,lit("fff5d4"),8,5)
    m.light(*w.pt(s,z+.11,arm),5.6,"ffc163",True)


def tank(m,x,y,z,r=1.86,paint="916757",height=3.94):
    """Cedar rooftop tank on four cross-braced steel legs."""
    d=.64*r
    for side in (-d,d):
        for t in (-d,d):
            m.column(x+side,y+t,z,.094,2.45,IRON,5)
            m.wire((x+side,y+t,z+.17),(x-side,y+t,z+2.35),.041,IRON)
            m.wire((x+side,y+t,z+.17),(x+side,y-t,z+2.35),.041,IRON)
    m.column(x,y,z+2.43,r,height,paint,16)
    for i in range(6):
        m.column(x,y,z+2.48+i*(height-.18)/5,r+.03,.054,IRON,16)
    m.column(x,y,z+2.43+height,r+.17,r*.53,metal("777778"),16,.05)


def works(w,n,nz,bottom,top,divisions=3,paint="ded2bc",arched=False,far=False):
    """Concrete daylight factory with deep columns and inset spandrels."""
    step=w.length/n
    height=(top-bottom)/nz
    if w.model.detail and not far:
        w.box(w.length/2,top-.41,w.length+.44,.62,.48,paint,.17)
        w.box(w.length/2,bottom+height*2-.46,w.length+.38,.48,.37,paint,.12)
        for j in range(n+1):
            s=j*step
            w.box(s,bottom-.22,.79,.38,top-bottom-.11,paint,.048)
            w.box(s,top-1.46,.916,.52,.34,paint,.058)
    for i in range(nz):
        z=bottom+i*height+.24
        width=step*.766
        h=height*.657
        if not w.model.detail or far:
            w.row(n,z,h,width,glass("646d74"))
            continue
        for j in range(n):
            s=step*(j+.5)
            on=(i*17+j*13+nz*12+int(w.a[0]))%11 in (0,1,6)
            if arched and i in (0,1,nz-2):
                segment(w,s,z+h-.15,width,.179,.172,paint,.17)
            w.panel(s,z,width,h,"454244")
            w.panel(s,z+.084,width-.166,h-.158,
                    warm("687380") if on else glass("5b6d79"),.068)
            w.panel(s,z+h*.642,width,.083,DARK_GLASS,.094)
            for d in range(1,divisions):
                w.panel(s+width*(d/divisions-.5),z,.117,h,DARK_GLASS,.096)
            if i<nz-1:
                w.panel(s,z+h+.178,width*.88,.139,"b6a998",.045)

DARK_GLASS="453e40"
