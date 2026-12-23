"""Rounded glass corners and an ascending glass parapet on the West Side Highway."""
from math import cos, pi, sin
from art import curtain, edges, glass, metal, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="50 West Street", at=[-74.01502303, 40.70781307], angle=-24.501,
             group="tower", order=119, detail=84, view=[0, 0, 136.0, 17.11, 56.0, -45],
             anchor=[0, 0, 237.1], replace=[[-0.15, 0.99, 9, 9]])

SITE = [(-21.1, -5.6), (-17.2, -5.5), (-15.9, -9.0), (-13.0, -11.4), (-0.5, -12.2), (13.2, -11.0),
        (15.7, -5.7), (23.5, -5.5), (20.9, 12.2), (-23.5, 12.2)]


def curve(m):
    n = 6 if m.detail else 3
    result = []
    for j,(x,y) in enumerate([(10.1,5.9),(-10.1,5.9),(-10.1,-5.2),(10.1,-5.2)]):
        for i in range(n+1):
            a = pi*(j+i/n)/2
            result.append((x+5.8*cos(a),y+5.8*sin(a)))
    return result


def build(m):
    wall = curtain("658da4")
    steel = metal("a2b8c1")
    arcade(m,SITE,8.4,steel,warm("4c6671"),bay=4.1)
    facade(m,SITE,8.4,27.6,wall,steel,bay=2.63,floors=5)
    plan = curve(m)
    m.prism(plan,27.6,224,wall,"869498")
    for w in m.walls(plan):
        n = max(1,round(w.length/2.36))
        if m.detail:
            for j in range(n):
                w.panel(w.length*j/n,27.6,.14,196.4,steel,.16)
            for j in range(1,56):
                w.panel(w.length/2,27.6+3.46*j,w.length,.27,steel,.087)
        for z in (65.7,124.5,186.7,217.8):
            w.panel(w.length/2,z,w.length,.82,metal("b7c3c6"),.25)
    def tip(x,y):
        return x,y,232.4+.235*x+.105*y
    for a,b in edges(plan):
        p,q = tip(*a),tip(*b)
        m.quad((*a,224),(*b,224),q,p,glass("94b7c7"))
        m.beam(p,q,.23,washed("c4edff"),4)
        if m.detail:
            m.beam((*a,224),p,.13,steel,4)
    mechanical(m,0,0,224,15.6,12.3,4.32,"7e8c94")
