"""Bartholdi’s 1876 Fountain of Light and Water."""
from math import tau, cos, sin
from art import metal, circle, ashlar, lit, water, spray
from details import jet

PLACE = dict(
    name='Bartholdi Fountain',
    at=[-77.01267181, 38.88713998],
    angle=0,
    group='monument',
    order=91,
    detail=62,
    waterCut=[[0, 0, 29.48, 29.48]],
    clear=[[0, 0, 28.64, 28.64]],
    view=[0.0, 0.0, 3.59, 20.277, 61, -23],
)


iron = metal("344c45")
patina = "507164"
brim = metal("987c4f")
stone = ashlar("d5c5a7")
pool = water("579d9e")
mist = spray("ccf7fa")


def support(m,a):
    # Three long, draped figures under the main bowl.
    c,s = cos(a),sin(a)
    def pos(d,y,z):
        return c*d-s*y,s*d+c*y,z
    m.beam(pos(.91,.03,1.48),pos(1.01,.1,3.34),.49,iron,8,.31)
    m.beam(pos(1.01,.1,3.34),pos(.91,-.04,4.04),.32,iron,8,.41)
    m.ellipsoid(*pos(.99,-.05,4.39),.22,.21,.28,iron,8,4)
    if m.detail:
        m.column(*pos(.97,-.05,4.58),.26,.24,patina,9,.34)
        for k in range(-1,2):
            m.beam(pos(1.35,.22*k,1.57),pos(1.26,.1+.13*k,3.27),.088,patina,5,.036)
    for d in (-1,1):
        m.beam(pos(.92,.27*d,3.94),pos(1.26,.46*d,4.36),.129,iron,6,.09)
        m.beam(pos(1.26,.46*d,4.36),pos(1.28,.37*d,4.88),.096,iron,6,.07)
    m.beam(pos(.41,.01,5.49),pos(.52,.01,6.91),.29,patina,7,.13)


def build(m):
    # The flat pond is bounded by a raised lip over the sloping lawn.
    n = 56 if m.detail else 24
    m.column(0,0,-1.16,14.43,1.73,stone,n)
    m.column(0,0,.57,13.87,.04,stone,n,cap=pool)
    m.edge(circle(0,0,14.17,n),.62,.17,"e7d9be",6 if m.detail else 4)
    n = 28 if m.detail else 12
    m.lathe(0,0,[(1.96,.61),(1.93,.91),(1.63,1.02),(1.54,1.44),(1.26,1.61),
                 (.65,1.86),(.52,4.33),(1.12,4.81),(2.41,5.03),(2.62,5.29)],iron,n)
    m.column(0,0,5.29,2.67,.16,brim,n,cap=pool)
    m.lathe(0,0,[(.64,5.44),(.34,5.82),(.26,6.82),(1.29,7.19),(1.34,7.4)],iron,n)
    m.column(0,0,7.4,1.42,.11,brim,n,cap=pool)
    m.lathe(0,0,[(.49,7.51),(.27,8.43),(.63,8.87),(.62,9.25)],patina,n)
    m.column(0,0,9.25,.67,.13,iron,n,cap=pool)
    for j in range(3):
        support(m,tau*(j+.04)/3)
    for i in range(12):
        a = tau*i/12
        u,v = cos(a),sin(a)
        x,y = 2.82*u,2.82*v
        if m.detail:
            m.box(.57*u,.57*v,9.36,.26,.19,.26,iron,a)
            m.beam((u*2.26,v*2.26,5.03),(x,y,5.28),.061,brim)
            m.column(x,y,5.24,.06,.71,iron,7)
            m.column(x,y,5.94,.12,.4,lit("fff5c2"),6,.21)
            m.column(x,y,6.34,.23,.17,iron,6,.03)
            jet(m,u*1.77,v*1.77,.62,1.18,4.27,a,.057,n=8)
            for r,z,drop in ((2.64,5.45,.65),(1.41,7.51,5.49)):
                ang = a+.16
                m.beam((r*cos(ang),r*sin(ang),z),((r+.37)*u,(r+.37)*v,drop),.054,mist,4,.026)
        m.light(x,y,6.13,3.04,"ffcf70",True)
    jet(m,0,0,9.38,.51,width=.13,n=4)
    if m.detail:
        for i in range(3):
            a = tau*(i+.55)/3
            jet(m,1.43*cos(a),1.43*sin(a),.62,3.28,7.17,a,.084,n=11)
            m.light(3.67*cos(a),3.67*sin(a),1.29,6.37,"7fdfdf")
