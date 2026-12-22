"""Small waterfront details. Z is the local height of the water."""
from math import cos, sin, pi, atan2, hypot

from art import lit, metal, glass, along


def launch(m, x, y, z, length=10, heading=0, hull="327199", sail=False):
    """A cabin launch or a moored sloop. Bow points along +Y at heading zero."""
    k=length/10
    c,s=cos(heading),sin(heading)
    ivory="f6f2df"
    teak="cfaf80"
    gunmetal=metal("596e7b")
    def pt(u,v,h):
        return x+k*(c*u-s*v), y+k*(s*u+c*v), z+k*h
    def box(u,v,h,w,d,t,color):m.box(*pt(u,v,h),w*k,d*k,t*k,color,heading)
    def ring(scale):
        return [pt(u*scale,v*scale,0)[:2] for u,v in [
            (-1.22,-4.85),(1.22,-4.85),(1.53,-4.2),(1.63,-1.8),(1.46,1.3),
            (.97,3.15),(0,5.15),(-.97,3.15),(-1.46,1.3),(-1.63,-1.8),(-1.53,-4.2)]]
    deck=ring(1)
    m.prism(ring(.78),z-.6*k,z+.88*k,hull,ivory,roof=deck)
    if m.detail:
        m.prism(deck,z+.864*k,z+1.003*k,ivory,teak,roof=ring(.965))
        m.edge(deck,z+.71*k,.049*k,ivory,5)
    box(0,-.32,.95,2.43,4.57,.414,ivory)
    cabin=1.72 if sail else 2.28
    box(0,-.23,1.32,2.19,3.68,cabin-1.33,glass("325a70"))
    box(0,-.23,cabin-.05,2.38,3.82,.2,ivory)
    if m.detail:
        for side in (-1,1):
            for v in (-2.03,-.24,1.58):
                box(side*1.097,v,1.26,.12,.12,cabin-1.24,ivory)
            box(side*1.14,-3.54,1,.41,1.76,.48,ivory)
            box(side*1.14,-3.54,1.442,.39,1.71,.08,hull)
    if sail:
        m.column(*pt(0,.44,1.7),.083*k,11*k,ivory,6,.062*k)
        m.beam(pt(0,.44,3.12),pt(0,-4.3,3.12),.14*k,hull,6)
        if m.detail:
            for u,v in [(1.48,-1.2),(-1.48,-1.2),(0,4.84),(0,-4.6)]:
                m.beam(pt(u,v,.94),pt(0,.44,12.43),.023*k,gunmetal,3)
    else:
        box(0,-4.85,.12,.946,.65,1.12,gunmetal)
        box(0,-.74,cabin+.12,1.06,1.4,.19,gunmetal)
        m.column(*pt(0,-.58,cabin+.24),.066*k,.99*k,ivory,5)
        box(0,-.58,cabin+1.15,.73,.12,.128,lit("ffce80"))


def fender(m, a, b, top=1.27, width=1.6, color="725540", cap="dacab4"):
    """Timber guide wall with paired piles."""
    dx,dy=b[0]-a[0],b[1]-a[1]
    angle=atan2(dy,dx)
    length=hypot(dx,dy)
    m.box(*along(a,b,.5),top-3.85,length+.14,width,3.76,color,angle,cap)
    m.box(*along(a,b,.5),top-.24,length,width+.05,.23,cap,angle)
    if m.detail:
        n=max(1,round(length/2.76))
        for i in range(n):
            x,y=along(a,b,(i+.5)/n)
            for side in (-1,1):
                m.column(x-side*width*.5*sin(angle),y+side*width*.5*cos(angle),
                         top-3.47,.214,3.73,color,6,cap=cap)


def skiff(m,x,y,z,heading=0,hull="398e90"):
    """An open rowboat, 4.45 m from stem to transom."""
    c,s=cos(heading),sin(heading)
    def pt(u,v,h):return x+u*c-v*s,y+u*s+v*c,z+h
    def ring(f):
        return [pt(f*u,f*v,0)[:2] for u,v in [(-.47,-2.15),(.47,-2.15),
                (.689,-.94),(.687,.52),(.517,1.32),(.313,1.88),
                (0,2.3),(-.313,1.88),(-.517,1.32),(-.687,.52),(-.689,-.94)]]
    m.prism(ring(.71),z-.17,z+.29,hull,False,roof=ring(1))
    m.cap(ring(1),z+.27,"6d5647")
    m.edge(ring(1),z+.29,.053,"f2daae",5)
    if not m.detail:return
    for j in range(3):
        m.box(*pt(0,-1.21+j*1.14,.27),1.17,.26,.068,"e1ae74",heading)
    for side in (-1,1):
        m.beam(pt(side*.46,-1.78,.365),pt(side*.52,1.56,.359),.032,"b88151",6)
        m.box(*pt(side*.45,-1.51,.356),.156,.56,.052,"bf8346",heading)
