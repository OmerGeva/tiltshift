"""A map marker for the public square. No replica of the artwork."""
from math import cos, sin, pi, tau
from art import ashlar, circle, pavers, metal, glow, lit, leaf
from details import lamp, bench

PLACE = dict(name="Vessel · Public Square", at=[-74.00216076,40.75380701],
             angle=-29, group="attraction", order=48, detail=86,
             view=[0,1,2.3,18.34,40,28], anchor=[0,0,8.6],
             replace=[[0,0,48,48]], clear=[[0,3,59,53]])
STONE = ashlar("ddd3c6")
COPPER = metal("bf6d46")
AMBER = glow("ffb36e")


def band(m,x,y,z,inner,outer,tint):
    a,b=circle(x,y,inner,48),circle(x,y,outer,48)
    for i in range(48):
        m.quad((*a[i-1],z),(*b[i-1],z),(*b[i],z),(*a[i],z),tint)


def build(m):
    # Circular paving and a low, two-tone cartographic point symbol.
    with m.drape():
        m.cap(circle(0,0,29,56),.15,pavers("d6cabc"))
        band(m,0,0,.2,21.7,22.13,"a79486")
        band(m,0,0,.23,24.6,25.2,"e5d9c7")
        for a,b in ((.12,1.33),(1.73,2.62),(3.42,4.25),(4.79,5.23)):
            steps=max(5,round(17*(b-a)))
            for i in range(steps):
                t=a+(b-a)*i/steps
                u=a+(b-a)*(i+1)/steps
                p=[(r*cos(q),r*sin(q)) for r,q in
                   [(25.8,t),(29.4,t),(29.4,u),(25.8,u)]]
                m.prism(p,.05,.58,STONE,cap=leaf("83a866"))
                if m.detail and i%4==1:
                    m.tree(27.6*cos(t),27.6*sin(t),.46,6+i%3,"honeylocust")
                if m.detail and i%6==1:
                    bench(m,24.86*cos(t),24.86*sin(t),.25,2.56,t+pi/2)
            if m.detail:
                lamp(m,25.35*cos(b),25.35*sin(b),.24,4.1)
    m.column(0,0,-.54,7.7,1,STONE,40,cap="b2a69a")
    band(m,0,0,.52,5.62,6.26,COPPER)
    band(m,0,0,.54,3.92,4.21,AMBER)
    m.column(0,0,.46,2.93,.38,COPPER,32)
    m.column(0,0,.84,2.66,.11,lit("fff4d4"),32)
    m.column(0,0,.95,1.78,.09,"dc6839",32)
    if m.detail:
        for i in range(16):
            a=tau*i/16
            m.box(7*cos(a),7*sin(a),.465,.63 if i%4==0 else .35,.095,.07,COPPER,a)
        for x,y in circle(0,0,4.8,6):
            m.light(x,y,1.2,6,"ffac6a")
