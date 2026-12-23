"""Dupont Circle’s 1921 marble memorial fountain."""
from math import pi, cos, sin
from art import circle, washed, water, cascade, ashlar, pavers
from details import jet

PLACE = dict(
    name='Dupont Circle Fountain',
    at=[-77.04344162, 38.90965168],
    angle=0,
    group='monument',
    order=62,
    detail=62,
    view=[0.0, 0.0, 2.07, 21.407, 55, 38],
)


stone = "e4daca"
rim = washed("f1e3ce")
granite = ashlar("b4ada3")
stream = cascade("abdbda")


def figure(m,a):
    def point(r,t,z):
        return (r*cos(a)-t*sin(a),r*sin(a)+t*cos(a),z)
    m.column(*point(.7,0,.93),.44,.91,stone,7,.3)
    m.column(*point(.72,0,1.84),.32,.93,stone,7,.39)
    m.ellipsoid(*point(.83,0,3.02),.21,.24,.3,stone,8,5,a)
    for s in (-1,1):
        m.beam(point(.64,.31*s,2.67),point(.72,.52*s,2.27),.117,stone,5)
        m.beam(point(.72,.52*s,2.27),point(.99,.49*s,2.51),.112,stone,5,.084)
        if m.detail:
            m.beam(point(.98,.21*s,.96),point(.97,.11*s,2.26),.092,"f1e6d2",5,.04)


def build(m):
    n = 44 if m.detail else 24
    m.column(0,0,-1.32,5.11,1.56,granite,n,cap=pavers("dad4c8"))
    m.lathe(0,0,[(4.91,.24),(4.83,.32),(4.77,.61),(4.86,.68),(4.84,.79),
                 (4.47,.79),(4.42,.62)],stone,n)
    m.cap(circle(0,0,4.48,n),.64,water("609da5"))
    m.column(0,0,.64,1.31,.32,stone,n,1.26)
    m.column(0,0,.96,.72,2.36,stone,16,.67)
    for j in range(3):
        figure(m,2*pi*j/3-.79)
    m.lathe(0,0,[(.65,3.14),(.81,3.41),(1.26,3.56),(1.59,3.79),
                 (1.72,4.08),(1.77,4.2),(1.73,4.26),(1.54,4.26)],stone,n)
    m.cap(circle(0,0,1.67,n),4.27,water("7ebdc5"))
    for j in range(12 if m.detail else 6):
        a = 2*pi*j/(12 if m.detail else 6)
        b = a+.095
        def at(t,r,z):
            return (r*cos(t),r*sin(t),z)
        m.quad(at(a,2.18,.65),at(b,2.18,.65),at(b,1.78,4.25),at(a,1.78,4.25),stream)
        if m.detail:
            m.dome(*at(a,2.18,.65),.22,.14,"afdeda",6,3)
        if j%6==0:
            m.light(*at(a,1.69,1.14),1.73,"be9b71")
    jet(m,0,0,4.27,.66,width=.09)
