"""Small, optional context for scenes at walking height.

The locations of transient street furniture and vehicles are illustrative.
Keep these in the detailed version of a place.
"""
from math import cos, sin, pi, tau
from art import glass, lit, metal
from lettering import sign

DARK="303743"


def hydrant(m,x,y,z=.22,paint="35414b",cap="bcbdbc"):
    m.lathe(x,y,[(.21,z),(.21,z+.12),(.162,z+.146),(.162,z+.59),
                 (.2,z+.632),(.2,z+.68),(.18,z+.69)],paint,9)
    m.dome(x,y,z+.68,.178,.139,cap,9,3)
    m.column(x,y,z+.8,.046,.055,cap,5)
    for dx,dy in [(0,-1),(1,0),(-1,0)]:
        m.beam((x,y,z+.434),(x+.24*dx,y+.24*dy,z+.434),.09,paint,7)
        m.ellipsoid(x+.24*dx,y+.24*dy,z+.434,.101,.101,.099,cap,7,4)


def street_sign(m,x,y,z,name,cross,angle=0):
    m.column(x,y,z,.048,3.81,"787e7c",6)
    for j,text in enumerate([name,cross]):
        a=angle+j*pi/2
        width=.155*len(text)+.18
        u,v=.5*width*cos(a),.5*width*sin(a)
        h=z+3.33+.284*j
        m.box(x,y,h,width,.065,.286,"ebe8d3",a)
        for s in (-1,1):
            w=m.wall((x-s*u,y-s*v),(x+s*u,y+s*v))
            w.panel(width/2,h+.014,width-.035,.252,"286953",.042)
            sign(w,text,width/2,h+.064,.17,"fffde3",.057,width-.2)


def cycle(m,x,y,z=.25,a=0,paint="f6853a"):
    def p(u,h,d=0):
        return x+u*cos(a)-d*sin(a),y+u*sin(a)+d*cos(a),z+h
    for side in (-.53,.53):
        rim=[p(side+.321*cos(tau*i/16),.354+.321*sin(tau*i/16)) for i in range(16)]
        m.rail(rim,.034,DARK,4,True)
        for point in rim[::4]:
            m.beam(p(side,.354),point,.009,"969da6",3)
    m.rail([p(-.53,.36),p(-.04,.32),p(.36,.88),p(-.22,.78),p(-.53,.36)],.036,paint,4)
    m.beam(p(-.04,.32),p(-.24,.958),.031,paint,5)
    m.beam(p(.53,.36),p(.31,1.01),.029,paint,5)
    m.box(*p(-.24,.932),.27,.15,.061,DARK,a)
    m.beam(p(.31,1.01,-.274),p(.31,1.01,.274),.031,DARK,6)


def car(m,x,y,z=.2,heading=0,tint="c4d0dd",wagon=False,taxi=False):
    """A small parked car. The front faces +Y before rotation."""
    c,s=cos(heading),sin(heading)
    def p(u,v,h=0):
        return x+u*c-v*s,y+u*s+v*c,z+h
    def box(u,v,h,w,d,t,color):
        m.box(*p(u,v,h),w,d,t,color,heading)
    def section(l,r,front,back,h,bevel):
        return [p(u,v,h) for u,v in [(l+bevel,back),(r-bevel,back),(r,back+bevel),
                (r,front-bevel),(r-bevel,front),(l+bevel,front),(l,front-bevel),(l,back+bevel)]]
    def join(a,b,paint):
        for i,u in enumerate(a):
            j=(i+1)%len(a)
            m.quad(u,a[j],b[j],b[i],paint)
    body=metal(tint)
    a=section(-.86,.86,2.06,-2.1,.197,.21)
    b=section(-.925,.925,2.18,-2.18,.346,.19)
    d=section(-.902,.902,2.09,-2.14,.845,.252)
    join(a,b,DARK)
    join(b,d,body)
    m.cap([v[:2] for v in d],z+.845,body)
    roof=1.572 if wagon else 1.431
    shell=section(-.873,.873,1.43,-2.11 if wagon else -1.71,.852,.103)
    head=section(-.753,.753,.667,-1.84 if wagon else -1.017,roof-.067,.18)
    top=section(-.693,.693,.578,-1.72 if wagon else -.93,roof,.16)
    join(shell,head,glass("344456"))
    join(head,top,body)
    m.cap([v[:2] for v in top],z+roof,body)
    for i in (0,2,3,4,6,7):
        m.beam(shell[i],head[i],.061,body,5)
    for k in (-1,1):
        m.beam(p(.89*k,-.14,.836),p(.751*k,-.14,roof),.048,DARK,4)
        for v in (-1.345,1.371):
            a,b=p(.817*k,v,.352),p(.947*k,v,.352)
            m.beam(a,b,.346,DARK,12)
            for j in range(12):
                def at(i):
                    return p(.947*k,v+.346*sin(i*tau/12),.352+.346*cos(i*tau/12))
                m.tri(at(j),at(j+1),b,DARK)
            m.ellipsoid(*p(.955*k,v,.352),.018,.21,.21,"b2b6bf",10,4,heading)
        box(k*.587,2.11,.586,.383,.069,.161,"f0eede")
        box(k*.623,-2.148,.573,.362,.072,.156,"b83637")
        box(k*.966,.76,.928,.217,.146,.12,body)
    box(0,-2.171,.408,.364,.049,.177,"edb856")
    box(0,2.136,.393,.696,.056,.229,DARK)
    if taxi:
        box(0,-.26,roof,.172,.935,.389,lit("fffaeb"))
        box(0,-.26,roof+.39,.19,.951,.028,DARK)
