"""360 Condominiums · Austin, Texas."""
from math import cos, pi, sin
from art import curtain, glass, lit, lit_stone, metal, mirror, pavers, turf, washed, water
from architecture import arcade, facade, mechanical

PLACE = {'name': '360 Condominiums',
 'at': [-97.74971081, 30.26744007],
 'angle': -16.96,
 'group': 'building',
 'order': 85,
 'view': [9.08, -5.71, 73.54, 17.58, 46, 80.96],
 'detail': 67,
 'replace': [[4.85, -3.45, 3, 3]],
 'anchor': [13.71, -39.55, 177.1]}


def balconies(m,wall,s,z,top,width,n,deck,rail,deep=1.82):
    """A repeated stack of projected residential slab edges and glazed rails."""
    rise=(top-z)/n
    for j in range(n):
        low=z+j*rise
        if m.detail:
            wall.box(s,low,width,deep,.24,deck,deep/2-.02)
            wall.panel(s,low+.24,width-.14,1.08,rail,deep-.12)
            wall.panel(s,low+1.24,width,.13,deck,deep-.045)
        elif not j%2:
            wall.panel(s,low,width,.42,deck,deep-.17)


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
    stone=lit_stone("e2dbca")
    wall="bca98e"
    glasswork=mirror("437b9c")
    pale=metal("bbcacc")
    rail=glass("688899")
    dark=metal("42576b")
    plan=[(-29.2,-41.34),(-10,-41.34),(-10,-38.76),(29.03,-38.76),
          (29.03,37.38),(-8.99,37.38),(-8.99,18.74),(-12.41,18.74),(-12.41,-4.45),(-29.2,-4.45)]
    arcade(m,plan,6.34,wall,curtain("49657a"),base=-3.3,bay=6.43)
    facade(m,plan,6.34,30.88,"766c61",wall,bay=5.9,pier=1.32,floors=8,
           belt=1.45,rail="b8a88f",crown=stone,cap=pavers("ddd1ba"))
    roof_pool(m,-15.21,-22.16,30.88,8.1,23.08,"f2ead5")
    for i in range(4):
        for x in (-23.47,-6.27):
            m.tree(x,-32+i*6.69,30.9,5.16+(i%2)*1.25,"palm")
    terrace(m,-4.62,6.13,30.88,3.31,33.47,5)
    shoulder=[(-.1,-1.09),(28.93,-1.09),(28.93,36.16),(21.1,39.1),(1.05,39.1)]
    facade(m,shoulder,30.88,55.63,curtain("52819a"),pale,bay=3.87,pier=.35,
           floors=8,belt=.53,crown=stone,cap="abaea8")
    mechanical(m,15.44,30.1,55.63,9.66,8.71,2.02,dark)
    # Residence floor plates taper into a short north face.
    shaft=[(5.02,-37.6),(23.51,-37.6),(26.35,-32.13),(26.35,1.51),(19.46,16.96),
           (9.83,16.96),(2.41,1.51),(2.41,-32.13)]
    facade(m,shaft,30.88,143.84,glasswork,pale,bay=2.53,pier=.15,floors=35,
           belt=.31,rail="8daaba",crown=stone,cap="939c9d")
    for j,w in enumerate(m.walls(shaft)):
        if j in (2,6):
            for k in (4.1,17.44,29.51):
                balconies(m,w,k,30.99,143.61,6.23,35,stone,rail,1.74)
            for k in (9.67,23.63):
                w.box(k,30.89,.66,.87,113.34,stone,.4)
        if j in (3,5):
            balconies(m,w,w.length*.51,55.63,143.56,8.55,27,stone,rail,1.24)
        if j in (0,4):
            bottom=55.63 if j==4 else 31
            w.box(w.length/2,bottom,8.83,1.2,143.84-bottom,curtain("305e75"),.53)
            for side in (-1,1):
                w.box(w.length/2+side*4.5,bottom,.51,1.31,145.18-bottom,stone,.59)
        if m.detail and j in (1,7):
            w.panel(w.length/2,30.88,.68,113.52,stone,.09)
    # A setback plant enclosure and tall, narrow spire on the southern parapet.
    mechanical(m,14.31,-12.64,143.84,10.38,19.76,5.04,pale)
    m.box(13.79,-38.55,134.4,9.53,5.17,17.13,glass("4e7c9a"),top=pale)
    for side in (-1,1):
        m.box(13.77+side*4.48,-39.09,138.48,.73,4.25,13.32,stone)
    for k in range(4):
        m.box(13.79,-41.18,145.52+k*1.48,9.53,.34,.26,pale)
    m.box(13.73,-39.39,151.53,3.53,3.97,13.32,glass("6393aa"),top=pale)
    for dx in (-1.61,1.61):
        for dy in (-1.86,1.86):
            m.box(13.73+dx,-39.39+dy,151,.26,.32,14.09,washed("c7edf6"))
    m.column(13.73,-39.39,164.85,.76,11.94,pale,9,upper=.16)
    m.column(13.73,-39.39,176.79,.19,.31,lit("ff9776"),7)
    m.light(13.73,-39.39,177.1,7.7,"ff7c59",True)
    m.light(13.72,-40.18,160.55,10,"9be3fb")
