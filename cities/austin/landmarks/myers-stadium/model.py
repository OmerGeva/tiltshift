"""Mike A. Myers Stadium · Austin, Texas."""
from math import atan2, cos, hypot, pi, sin, tau
from art import (
    along, brick, circle, curtain, display, lit, lit_stone, metal, pavers, rectangle, seats,
    turf, window,
)

PLACE = {'name': 'Mike A. Myers Stadium',
 'at': [-97.73005656, 30.28257225],
 'angle': -14.5,
 'group': 'attraction',
 'order': 81,
 'view': [-9, 0.6, 8.12, 17.238, 45, -48.5],
 'detail': 67,
 'replace': [[-88.04, -6.57, 3, 3]],
 'clear': [[-5, 2, 184, 160], [0, 0, 86, 179]],
 'anchor': [-1, 3, 8.42]}


def rake(m, near, far, z, h, color, concrete, *, rows=14, aisles=6, base=-3, portals=True):
    """Stepped seating between two concourse edges, with radial aisles."""
    a,b=near
    c,d=far
    tier=seats(color)
    count=rows if m.detail else 1
    def edge(t):
        return along(a,c,t),along(b,d,t)
    for i in range(count):
        s,t=i/count,(i+1)/count
        left,right=edge(s)
        u,v=edge(t)
        low,top=z+s*(h-z),z+t*(h-z)
        if m.detail:
            m.quad((*left,low),(*right,low),(*right,top),(*left,top),tier)
            low=top
        m.quad((*left,low),(*right,low),(*v,top),(*u,top),tier)
    m.quad((*a,base),(*b,base),(*b,z),(*a,z),concrete)
    m.quad((*c,base),(*d,base),(*d,h),(*c,h),concrete)
    for p,q in ((a,c),(b,d)):
        m.quad((*p,base),(*q,base),(*q,h),(*p,z),concrete)
    if not m.detail or not aisles:
        return
    width=max(hypot(b[0]-a[0],b[1]-a[1]),hypot(d[0]-c[0],d[1]-c[1]))
    for i in range(aisles):
        center=(i+.5)/aisles
        def mark(s,t,w,tint,above):
            def point(k,j):
                p,q=edge(k)
                return (*along(p,q,center+w*j/width),z+k*(h-z)+(h-z)/rows+above)
            m.quad(point(s,-1),point(s,1),point(t,1),point(t,-1),tint)
        mark(0,1,.68,"d5c5ae",.06)
        if portals and i%2==0:
            mark(.57,.7,1.87,"3a3b3a",.12)


def sportlight(m,x,y,z,axis,r=16):
    """A bank of floodlights inset into a canopy or on a stand."""
    m.box(x,y,z,5.39,.63,1.55,"575e64",axis)
    if m.detail:
        for j in range(6):
            u=(j-2.5)*.86
            m.box(x+u*cos(axis),y+u*sin(axis),z+.19,.73,.75,1.17,lit("fff5da"),axis)
    m.light(x,y,z+.64,r,"fff3d6",True)


def soccer(m,z):
    """The playing surface, technical areas and recessed goals."""
    white="f2f6e9"
    def box(x,y,w,d):
        m.cap(rectangle(x,y,w,d),z+.069,white)
    for j in range(14):
        m.cap(rectangle(0,(j-6.5)*7.5,68,7.5),z,turf("588e48" if j%2 else "699c52"))
    for side in (-1,1):
        box(side*34,0,.28,105.2)
        box(0,side*52.5,68.1,.28)
        for w,d in [(40.32,16.5),(18.32,5.5)]:
            for s in (-1,1):
                box(s*w/2,side*(52.5-d/2),.23,d)
            box(0,side*(52.5-d),w,.23)
        m.cap(circle(0,side*41.5,.34,8),z+.074,white)
        for x in (-3.66,3.66):
            m.wire((x,52.5*side,z),(x,52.5*side,z+2.44),.108,white)
            m.wire((x,52.5*side,z+2.44),(x,54.1*side,z),.076,white)
        m.wire((-3.66,52.5*side,z+2.44),(3.66,52.5*side,z+2.44),.13,white)
        if m.detail:
            for j in range(13):
                x=(j-6)*.61
                m.wire((x,52.5*side,z+2.44),(x,54.1*side,z),.047,white)
    box(0,0,68,.24)
    m.cap(circle(0,0,9.27,36),z+.086,white,[circle(0,0,8.98,36)])


def build(m):
    base=brick("bb8e6f")
    cream=lit_stone("e1c8a5")
    steel=metal("859699")
    dark=metal("415969")
    ivory="f9edd6"
    track="b7573a"
    z=2.52
    # The measurement line runs 30 cm inside the first running lane.
    half=(400-tau*39.30)/4
    def oval(r):
        n=36 if m.detail else 15
        return [(sign*r*cos(i*pi/n),sign*(half+r*sin(i*pi/n))) for sign in (1,-1) for i in range(n+1)]
    m.prism(oval(52.63),-5.74,z,base,cap=pavers("ddc8a3"))
    m.cap(oval(51.41),z+.062,track)
    m.cap(oval(38.8),z+.087,turf("5d8a44"))
    soccer(m,z+.13)
    for i in (range(10) if m.detail else (0,9)):
        r=39+1.2192*i
        m.cap(oval(r+.082),z+.139,ivory,[oval(r-.082)])
        if m.detail and i<9:
            k=2*pi*i*1.2192/r
            m.cap(rectangle((r+.61)*cos(k),half+(r+.61)*sin(k),1.2,.22,k),z+.179,ivory)
    for sign in (-1,1):
        x=sign*44.47
        m.cap(rectangle(x,-sign*half,11.27,.34),z+.177,ivory)
        m.cap(rectangle(sign*37.04,0,1.61,68.6),z+.142,track)
        m.cap(rectangle(sign*37.04,33.89*sign,2.86,7.84),z+.163,"ddbc8f")
        m.cap(rectangle(0,sign*62.59,34.79,12.11),z+.15,track)
        m.cap(circle(0,sign*62.59,2.12,18),z+.19,ivory)
        for j in (-1,1):
            m.cap(rectangle(j*18.61,sign*60.37,2.37,7.72),z+.161,"e0b982")
    # Support rooms and the long gallery occupy the wider block facing Robert Dedman.
    m.box(-93,-6,-10.94,39.76,158.19,17.01,base,top="c5b5a0")
    m.box(-87.4,-89.91,-10.83,49.51,14.07,15.46,base,top=pavers("dfceb6"))
    m.box(-91.52,-5.21,5.84,24.21,125.21,.47,cream)
    for side in (-1,1):
        x1,x2=(52.9,81.91) if side==1 else (-60.13,-84.2)
        h=13.51 if side==1 else 10.66
        run=75.1 if side==1 else 78.41
        rake(m,[(x1,-run),(x1,run)],[(x2,-run),(x2,run)],z+.69,h,"c98555" if side<0 else "c5ac94","bc9777",rows=25,aisles=16,base=-10.1)
        m.box(x2+side*2.1,0,-9.43,4.48,run*2,h+9.43,base,top=cream)
        m.box(x2+side*4.16,0,h-.81,1.11,run*2+.3,1.92,cream)
        for k in (-1,1):
            m.box(x2+side*4.21,54.31*k-1.16,h-1,7.46,10.57,2.69,cream)
            x,y=x2+side*3.53,k*51.31
            m.column(x,y,h,.71,40.2-h,steel,8,upper=.34)
            a=atan2(x,-y)
            sportlight(m,x,y,40.1,a,28)
            if m.detail:
                for j in (-1,1):
                    sportlight(m,x+5.54*j*cos(a),y+5.54*j*sin(a),40.1,a,18)
        if m.detail:
            # Short breaks within the seating pick out the upper and lower banks.
            m.box(x1+(x2-x1)*.62,0,z+.96+(h-z-.69)*.62,1.52,run*2,.32,cream)
            back=m.wall((x2+side*4.77,side*-run),(x2+side*4.77,side*run))
            back.row(19,h-6.12,4.62,6.24,window("766a5a"))
            for j in range(-4,5):
                m.light(x1,j*17.18,8.1,16,"fbe0b0",True)
    # Press, team areas, end boards and the covered street entrance.
    m.box(-81.41,2.76,9.83,10.27,34.51,4.47,curtain("476372"))
    m.box(-81.41,2.76,14.3,11.63,35.09,.49,cream)
    m.box(-109.41,-2.18,5.89,7.16,55.59,4.67,base,top="acafa5")
    m.box(-113.1,-2.18,10.51,6.11,57,.53,cream)
    if m.detail:
        w=m.wall((-112.92,73.04),(-112.92,-85.06))
        for i in range(18):
            w.arch((i+.5)*w.length/18,-3.6,6.52,8.88,window("6b594f"),out=.19)
        w.row(11,6.71,2.68,3.73,window("41626c"),margin=52,out=.18)
        for i in range(8):
            m.column(-115.1,-28.2+7.4*i,-9.1,.34,19.65,cream,7)
        for i in range(10):
            m.box(-76.14,-13.85+i*3.69,9.99,.32,.21,4.35,cream)
    for x,y,h in [(4,97.81,16.3),(5.71,-95.47,9.4)]:
        span=19.1 if y>0 else 14.93
        for j in (-1,1):
            m.column(x+j*span*.36,y,-5,.52,h,steel,6)
        m.box(x,y,h-7.36,span,1.36,7.32,dark)
        m.box(x,y,h-6.93,span-1.09,1.52,5.66,display("734633"))
        m.box(x,y,h-1.07,span+.45,1.6,1.07,cream)
    for x in (-29,29):
        for y in (-45,0,45):
            m.light(x,y,14.53,43,"ded6b6")
