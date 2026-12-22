"""Faceted sculpture from sections and swept profiles in metres."""
from math import sin,cos,tau,hypot
from art import edges


def stitch(m,rings,tint,closed=True,caps=True):
    """Join equal-length rings or strips by corresponding points."""
    for i,(bottom,top) in enumerate(zip(rings,rings[1:])):
        n=len(bottom)
        if n!=len(top):raise ValueError("Sections must have matching point counts")
        for j in range(n if closed else n-1):
            k=(j+1)%n
            paint=tint(i,j) if callable(tint) else tint
            m.quad(bottom[j],bottom[k],top[k],top[j],paint)
    if closed and caps:
        for ring in [rings[0][::-1],rings[-1]]:
            center=tuple(sum(v)/len(v) for v in zip(*ring))
            for a,b in edges(ring):
                m.tri(center,a,b,tint(0,0) if callable(tint) else tint)


def form(m,rows,tint,n=12):
    """Loft horizontal ellipses. Each section is z, x, y, radius x, radius y."""
    angles=[tau*i/n for i in range(n)]
    stitch(m,[[(x+rx*cos(a),y+ry*sin(a),z) for a in angles]
              for z,x,y,rx,ry in rows],tint)


def sweep(m,path,tint,n=7,axis=(0,0,1),aspect=1):
    """A variable radius stroke, with soft joins and optional flattening.
    Each control point is x,y,z,r. The short axis follows the hint vector.
    """
    def unit(p):
        size=hypot(*p)
        if size<1e-8:raise ValueError("Zero length direction")
        return tuple(q/size for q in p)
    def cross(u,v):
        a,b,c=u
        x,y,z=v
        return b*z-c*y,c*x-a*z,a*y-b*x
    rings=[]
    for i,p in enumerate(path):
        a=path[max(0,i-1)]
        b=path[min(len(path)-1,i+1)]
        normal=unit(tuple(b[k]-a[k] for k in range(3)))
        right=cross(axis,normal)
        if hypot(*right)<1e-6:
            right=cross((1,0,0) if abs(normal[0])<.9 else (0,1,0),normal)
        right=unit(right)
        axis=unit(cross(normal,right))
        ring=[]
        for j in range(n):
            u=p[3]*cos(tau*j/n)
            v=p[3]*sin(tau*j/n)*aspect
            ring.append(tuple(p[k]+u*right[k]+v*axis[k] for k in range(3)))
        rings.append(ring)
    stitch(m,rings,tint)
