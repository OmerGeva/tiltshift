"""The Austonian · Austin, Texas."""
from math import cos, pi, sin, tau
from art import (
    ashlar, curved_glass, edges, glass, lit_stone, metal, rectangle, turf, washed, water,
    window,
)
from architecture import arcade, facade

PLACE = {'name': 'The Austonian',
 'at': [-97.74449253, 30.26479538],
 'angle': -17.91,
 'group': 'building',
 'order': 26,
 'view': [-6, 0, 96, 17.446, 48, 141.91],
 'detail': 67,
 'replace': [[-0.1, 0.19, 3, 3]],
 'anchor': [-8, -1, 208]}


def roof_pool(m,x,y,z,w,d,deck,chairs=True):
    """Sun terrace around a contrasting tile coping and a recessed pool."""
    m.box(x,y,z,w+2.24,d+2.24,.24,deck,bottom=False)
    m.box(x,y,z+.24,w+.36,d+.36,.26,"eee9d6",top=water("57baca"),bottom=False)
    if not (m.detail and chairs):
        return
    n=max(2,round(max(w,d)/3))
    for i in range(n):
        q=(i+.5)/n-.5
        a,b=(x+q*w,y+d/2+2.58) if w>=d else (x+w/2+2.58,y+q*d)
        angle=.18 if w>=d else pi/2+.14
        m.box(a,b,z+.26,1.13,2.32,.4,"f1ebd6",angle)
        m.box(a-.81*sin(angle),b+.81*cos(angle),z+.65,1.1,.58,.18,"fef6d5",angle)


def terrace(m,x,y,z,width,depth,count,shade="729754"):
    """Low linear planter on a high setback."""
    m.box(x,y,z,width,depth,.71,"b8b1a3",top=turf(shade),bottom=False)
    for i in range(count):
        q=(i+.5)/count-.5
        px,py=(x+q*width,y) if width>depth else (x,y+q*depth)
        m.tree(px,py,z+.7,3.2+(i*7)%4*.53,"oak")


def build(m):
    stone=ashlar("d2c4ad")
    metalwork=metal("a1b7c3")
    pearl=lit_stone("ece4d4")
    blue=curved_glass("497b98")
    dark=metal("405867")
    base=rectangle(0,0,47.22,54.4)
    arcade(m,base,6.49,stone,glass("324a5c"),bay=5.21)
    facade(m,base,6.49,32.18,window("637381"),stone,bay=5.71,pier=2.37,
           floors=8,belt=1.63,rail=stone,crown=pearl,cap="bcae94")
    roof_pool(m,14.76,-2.86,32.18,6.49,27.4,"e6d5c0")
    terrace(m,15.84,20,32.18,13.82,4.33,4)
    # The plate is longer north-south. Thin radiused rails catch light at its ends.
    n=28 if m.detail else 16
    def loop(rx,ry):
        return [(-8.24+rx*cos(tau*j/n),-1.11+ry*sin(tau*j/n)) for j in range(n)]
    plate=loop(14.33,24.33)
    m.prism(plate,32.18,188.41,blue,"8498a2")
    for j,(a,b) in enumerate(edges(plate)):
        w=m.wall(a,b)
        w.panel(.11,32.18,.21,156.23,metalwork,.13)
        if m.detail:
            w.panel(w.length/2,32.18,.131,156.23,metalwork,.11)
            for k in range(1,46):
                w.panel(w.length/2,32.18+3.396*k,w.length,.265,metalwork,.073)
        if abs(sin((j+.5)*tau/n))>.69:
            for k in range(0,46,1 if m.detail else 3):
                z=32.18+3.396*k
                w.panel(w.length/2,z,w.length+.34,.42,pearl,1.07)
                if m.detail:
                    w.panel(w.length/2,z+.42,w.length+.22,.97,glass("62849a"),.97)
    # Two receding shells carry the pale, illuminated lantern.
    middle=loop(13.51,21.2)
    upper=loop(11.91,15.96)
    m.prism(plate,188.41,195.93,glass("52819a"),"b4bdc0",roof=middle)
    m.prism(upper,195.93,205.57,washed("a3c9d7"),dark)
    for i,(x,y) in enumerate(upper):
        if not i%2:
            m.column(x,y,195.93,.26,9.93,metalwork,5)
    m.prism(loop(12.5,16.47),205.57,206.44,pearl,"95a5ad")
    m.prism(loop(8.97,12.34),206.44,208.2,metalwork,"b1b7b4")
    for x,y in upper[::max(1,n//4)]:
        m.light(x,y,201.7,10.84,"c4ecff")
