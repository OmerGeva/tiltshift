"""Longhorn Dam · Austin, Texas."""
from art import ashlar, glass, lit, lit_stone, metal, rectangle
from bridges import Deck, girder

PLACE = {'name': 'Longhorn Dam',
 'at': [-97.7135013, 30.25039364],
 'angle': -5.41,
 'group': 'bridge',
 'order': 50,
 'view': [-2, 0, 10.5, 17.724, 62, 74.41],
 'detail': 120,
 'anchor': [-11, 1, 27.9],
 'clear': [[0, -3, 32, 193]],
 'roadCut': [[0, -11, 19.68, 215]],
 'overpassCut': [[0, 0, 18.6, 179]],
 'replaceWays': [63948939, 64015979]}


def build(m):
    granite=ashlar("b0a794")
    pale=lit_stone("e3d7bb")
    blue=metal("5c818f")
    edge=metal("718a92")
    iron="364e58"
    # The two approaches dip as the embankments narrow.
    def height(v):
        return 15.18-max(0,-82-v)*.071-max(0,v-72)*.052
    deck=Deck(m,height)
    for a,b in [(-123,-82),(-82,72),(72,109)]:
        deck.slab(-.4,a,b,14.29,0,1.24,"bfb39f","7c8282")
        for s in (-1,1):
            deck.line(-.58+s*.16,a,b,.143,"edbb66",.068)
            deck.line(-.43+s*5.69,a,b,.185,"f0eddf",.069)
            x=-8.47 if s<0 else 8.16
            deck.slab(x,a,b,2.79,.18,.41,"cbbfab","ddd5bc")
            for i in (-1,1):
                u=x+i*1.31
                deck.slab(u,a,b,.124,1.37,.131,edge)
                deck.slab(u,a,b,.13,.61,.091,edge)
                n=max(1,round((b-a)/(2.96 if m.detail else 13.48)))
                for j in range(n):
                    v=a+j*(b-a)/n
                    m.box(u,v,height(v)+.11,.14,.14,1.24,edge)
        if a!=-82:
            deck.slab(-.44,a,b,18.49,-1.2,11.86,granite)
    # The gate line runs parallel to the road along its upstream edge.
    m.box(-6.72,-4.25,-2.52,17.76,157.36,5.12,granite,top="9d9986")
    pitch=17.22
    for i in range(10):
        v=-81.68+i*pitch
        u=-11.62
        m.prism(rectangle(-3.39,v,24.86,2.06),-2.6,12.5,granite,
                roof=rectangle(-3.39,v,23.28,1.77))
        m.box(-2.24,v,12.5,20.79,1.94,1.51,pale)
        m.box(u,v,12.48,5.26,2.26,5.96,granite,top=pale)
        m.box(u,v,18.42,5.57,2.62,.41,pale)
        m.box(-14.32,v,4.36,.61,2,13.41,"847e71")
        m.box(-14.42,v,17.72,1.02,2.24,.61,pale)
        upper=23.79 if i<7 else 19.83
        m.box(u,v,18.78,3.81,2.09,upper-18.78,blue)
        m.box(u,v,upper,4.47,2.55,.34,edge,top="aebec0")
        if upper>21:
            m.wall((u-1.92,v+1),(u-1.92,v-1)).panel(1,20.45,1.41,2,glass("42677a"))
            m.box(u+1.94,v,20.15,.29,1.68,1.65,iron)
        if m.detail:
            for s in (-1,1):
                m.box(u-1.97,v+s*.79,18.89,.16,.18,upper-18.79,"afc0ca")
                m.box(6.57,v+s*1.05,3.16,.65,.29,10.41,"988f7d")
        m.light(u-3,v,18.14,5.43,"ffbb6e",True)
        if i==9:
            continue
        mid=v+pitch/2
        z=7.38 if i<7 else 5.69
        m.box(-11.98,mid,1.39,1.08,15.24,z-1.39,blue,top="acc3cf")
        for j in range(3):
            m.box(-12.57,mid,1.7+(z-2.39)*j*.5,.34,15.18,.26,edge)
        if i<7:
            m.box(-11.92,mid,19.31,.68,15.22,.68,edge)
            for k in (-1,1):
                m.wire((-12.41,mid+k*7.22,z),(-12.41,mid+k*7.22,19.5),.082,iron)
        if m.detail:
            for k in range(8):
                m.box(-12.74,mid-6.67+k*1.895,1.67,.33,.23,z-1.78,edge)
            for k in range(5):
                m.box(-6.17+k*2.79,mid,13.13,.64,15.51,.87,"ae9f87")
            for s in (-1,1):
                girder(m,(-10.01,mid+6.49*s,7.32),(1.63,mid+6.49*s,1.71),1.41,.96,pale)
    for v in (-79,-46,-11,23,57,89):
        x=6.87
        z=height(v)
        m.column(x,v,z,.156,7.14,edge,7,.09)
        m.wire((x,v,z+7.05),(4.06,v,z+7.52),.082,edge)
        m.light(4.06,v,z+7.37,13.31,"ffda95",True)
        if m.detail:
            m.box(4.06,v,z+7.27,1.24,.63,.16,lit("ffd091"))
