"""Asymmetric ballpark with stacked blue decks and a diamond."""
from math import pi, sin, cos
from art import along, rectangle, edges, metal, turf, clay, lit, curtain, display
from architecture import stand, section, floodlights
from details import flag

PLACE = dict(
    name='Nationals Park',
    at=[-77.00748472, 38.8727633],
    angle=0,
    group='stadium',
    order=41,
    detail=62,
    replace=[[-10.79, -0.35, 4, 4]],
    clear=[[0, 0, 206, 207]],
    view=[-3.0, 4.0, 11.0, 16.939, 44, 8],
)


blue = "35638a"
dark = "193e62"
rim = "cfcec1"
rails = metal("a5adac")
warning = clay("ad7552")
field = [(-47,4),(-40,-22),(-29,-33),(-21,-36),(-11,-36),(11,-30),(40,-15),
         (50,-4),(77,3),(79,36),(46,76),(57,85),(53,90),(11,90),(5,100),
         (-22,100),(-22,91),(-52,77),(-46,52),(-49,33)]


def diamond(m):
    m.prism(field,-5.62,2.03,"8f8578",warning)
    grass = [(x*.94+1,y*.938+2) for x,y in field]
    m.cap(grass,2.084,turf("6da655"))
    if m.detail:
        for k in range(-10,11,2):
            ring = grass
            for s,b in [(1,k*7.9),(-1,(k+1)*7.9)]:
                clipped = []
                for p,q in edges(ring):
                    u,v = s*(p[0]+p[1]*.44-b),s*(q[0]+q[1]*.44-b)
                    if u>=0:
                        clipped.append(p)
                    if u*v<0:
                        clipped.append(along(p,q,u/(u-v)))
                ring = clipped
            if len(ring)>2:
                m.cap(ring,2.119,turf("78b65f"))
    a = .264
    def at(x,y):
        return -25.2+x*cos(a)-y*sin(a), -21.41+x*sin(a)+y*cos(a)
    mound = at(13.04,13.04)
    arc = [(mound[0]+29*cos(t),mound[1]+29*sin(t)) for t in
           (a-.41+2.39*i/30 for i in range(31))]
    m.cap(arc+[at(-1.52,27.5),at(-1.52,-1.51),at(27.5,-1.51)],2.16,clay("c3875d"))
    m.cap(rectangle(*at(13.71,13.71),24.21,24.21,a),2.192,turf("609d4b"))
    for i,j in ((0,0),(1,0),(1,1),(0,1)):
        x,y = at(i*27.43,j*27.43)
        m.column(x,y,2.18,3.28,.047,clay("c4865e"),15)
        m.box(x,y,2.23,.64,.64,.16,"fff9e1",a)
    m.column(*mound,2.192,2.79,.33,clay("bc825a"),18,2.05)
    m.box(*mound,2.522,.69,.24,.068,"fff7eb",a+pi/4)
    for u,v in ((102.1,0),(0,102.42)):
        x,y = at(u,v)
        m.wire((*at(0,0),2.301),(x,y,2.3),.114,"fffbe4")
        m.column(x,y,2,.17,22.6,lit("e7b329"),6)
    for w in m.walls(field):
        w.box(w.length/2,2.03,w.length,.63,2.84,"244765")
        w.box(w.length/2,4.87,w.length,.77,.23,"dea731")


def build(m):
    diamond(m)
    # Lower deck follows the dugouts and wraps tightly behind home.
    front = [(-52,77),(-46,52),(-49,33),(-47,4),(-43,-10),(-40,-22),(-35,-29),
             (-29,-33),(-21,-36),(-11,-36),(11,-30),(29,-21),(40,-15),(50,-4),(77,3)]
    rear = [(-75,91),(-73,52),(-76,32),(-75,-3),(-70,-19),(-64,-36),
            (-54,-49),(-41,-58),(-26,-65),(-6,-66),(22,-58),(42,-48),
            (56,-39),(68,-28),(92,-21)]
    back = [(-108,109),(-106,53),(-107,29),(-104,-11),(-96,-32),(-87,-54),
            (-74,-76),(-57,-85),(-32,-96),(1,-99),(36,-88),(60,-74),
            (76,-63),(89,-48),(110,-28)]
    stand(m,front,rear,4.92,12.93,16,blue,base=-5.11)
    for a,b in zip(rear,rear[1:]):
        w = m.wall(b,a)
        w.box(w.length/2,12.94,w.length,2.39,4.46,curtain("405966"),-1.21)
        w.panel(w.length/2,16.19,w.length,1.01,display("2c5079"),.06)
    stand(m,section(front,rear,.84),section(rear,back,.41),17.54,22.61,8,dark,base=16.18)
    stand(m,section(rear,back,.24),back,23.76,33.57,12,blue,base=22.31)
    for j,(a,b) in enumerate(zip(back,back[1:])):
        w = m.wall(a,b)
        w.box(w.length/2,-5.1,w.length,4.41,30,"b8b9b4")
        if m.detail:
            for k in range(3):
                w.box(w.length/2,4.2+6.05*k,w.length,5.91,.72,rim)
            for s in (1.19,w.length/2):
                w.box(s,-4.6,1.19,6.38,35.22,"b6bfc0")
        if j in (1,3,5,8,11,13):
            floodlights(m,*w.xy(w.length/2,-1.3),32.9,16,8.61,w.angle+pi)
    # Partial cover over the upper bowl, open toward the outfield.
    over = section(rear,back,.55)
    for i in range(3,11):
        a,b = back[i:i+2]
        p,q = over[i:i+2]
        m.quad((*a,36.04),(*b,36.04),(*q,37.01),(*p,37.01),rim)
        m.column(*a,33.57,.32,2.47,rails,5)
        if m.detail:
            m.wire((*a,36.27),(*q,37.29),.22,rails)
            m.wire((*p,37.28),(*q,37.29),.25,rails)
    stand(m,[(-52,77),(-22,91),(-22,100),(4.89,100)],
          [(-69,101),(-34,114),(-32,119),(7,119)],5.14,16.39,12,blue,base=-4.2)
    stand(m,[(77,3),(79,36),(46,76)],[(110,-1),(111,50),(70,93)],5.11,18.84,13,blue,base=-4.5)
    m.box(33.7,104,-4.2,52,26,18.52,"afa690",top="c3bfb5")
    m.box(33.7,96,14.32,49,3.8,18.2,dark)
    m.box(33.7,93.82,16.16,46.5,.9,14.37,display("205778"))
    for j in range(5):
        m.box(15.4+9.2*j,93.21,17.32,7.7,.41,1.09,display("d4b885"))
    m.box(-84,111,-2,45.51,23,15,"a57965",top="c6c0ab")
    m.box(-87,-88,-4.12,41,43,20.2,"a68671",top="c6c3b8")
    m.box(99,87,-3,20,37,15.23,"c1bdb0")
    for x,y in ((-4,109),(-34,105),(86,97)):
        flag(m,x,y,15.31,12.21,1.28)
