"""Rounded glazed bays clasp a tall concrete spine on Greenwich Street."""
from math import cos, pi, sin
from art import ashlar, curtain, glass, metal, scale, warm
from architecture import arcade, ribbon

PLACE = dict(name="125 Greenwich Street", at=[-74.01277945, 40.70911134], angle=-29.361,
             group="tower", order=121, detail=84, view=[0, 0, 158.0, 16.86, 51.0, -65],
             anchor=[0, 0, 278], replace=[[0.87, 0.25, 9, 9]])

SITE = [(-14.3, -11.7), (18.4, -11.9), (17.7, 11.9), (-18.4, 11.9)]


def build(m):
    concrete = ashlar("c8c5b9")
    silver = metal("9db0ba")
    glasswall = curtain("7899ab")
    arcade(m,SITE,9.1,concrete,warm("5a7780"),bay=4.6)
    plan = []
    n = 4 if m.detail else 2
    for j,(x,y) in enumerate([(13,7),(-11.8,7),(-11.8,-7),(13,-7)]):
        for i in range(n+1):
            a = (j+i/n)*pi/2
            plan.append((x+4.15*cos(a),y+4.15*sin(a)))
    for z,h in [(9.1,64.2),(68.4,167.1),(171.3,252.1),(256.3,275.3)]:
        m.prism(plan,z,h,glasswall,"a1a4a2",bottom=z>10)
        if m.detail:
            for w in m.walls(plan):
                bays = max(1,round(w.length/2.04))
                for i in range(bays):
                    w.panel(w.length*i/bays,z,.093,h-z,silver,.09)
            ribbon(m,plan,plan,z,h,round((h-z)/3.26),silver,.24)
        if h<260:
            m.prism(scale(plan,.87),h,h+4.2,metal("384351"),cap=False)
    for s in (-1,1):
        m.box(s*3.58,0,9.1,5.23,22.56,268.9,concrete,bottom=False)
    for s in (-1,1):
        m.box(0,s*11.22,9.1,1.93,.11,268.8,glass("415667"),bottom=False)
        if m.detail:
            for j in range(80):
                m.box(0,s*11.35,10+3.33*j,1.96,.17,.49,silver,bottom=False)
