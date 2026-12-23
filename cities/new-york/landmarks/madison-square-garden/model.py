"""A cable roof above a fluted arena drum and four perimeter stairs."""
from math import cos, pi, sin, tau
from art import circle, curtain, metal, rectangle, washed
from architecture import facade

PLACE = dict(name="Madison Square Garden", at=[-73.99331361, 40.75045565], angle=-29.032,
             group="landmark", order=92, detail=84, view=[-16, 0, 25, 17.45, 45.0, 75],
             anchor=[-16, 0, 45.3], replace=[[-8.33, -0.09, 9, 9]])

SITE = [(-53.1, 54.3), (-59.1, 57.2), (-69.9, 46.8), (-78.5, 35.1), (-87.4, 35.1), (-87.2, -35.1),
        (-77.4, -37.2), (-68.7, -49.3), (-59.8, -57.5), (-53.1, -54.2), (-53.2, -52.7), (-34.3,
        -61.5), (-17.3, -64.5), (2.5, -62.3), (24.9, -52.1), (24.8, -54.0), (30.9, -57.1), (43.1,
        -45.0), (39.9, -38.7), (38.4, -38.9), (37.9, -37.6), (42.9, -29.4), (51.5, -33.7), (54.9,
        -24.2), (87.6, -24.2), (87.6, 24.0), (54.8, 24.0), (51.4, 33.8), (42.8, 29.6), (38.0,
        37.4), (42.9, 45.0), (30.7, 57.3), (23.2, 52.3), (13.1, 58.3), (3.2, 62.0), (-15.9, 64.5),
        (-34.1, 61.5), (-52.8, 52.0)]


X = -16.4


def build(m):
    zinc = metal("99a4a9")
    champagne = metal("d0b18b")
    rim = washed("ffe1ad")
    n = 96 if m.detail else 48
    m.prism(SITE,-4,4.7,"9b9388","c1bdb6")
    facade(m, rectangle(65,0,44,45),4.7,15.2,curtain("60818f"),zinc,
           bay=4.6, pier=.5, crown=rim)
    m.column(X,0,4.7,61.5,10.2,curtain("486173"),n,63,cap=False)
    m.column(X,0,14.9,63,2,rim,n,64,cap=False)
    m.column(X,0,16.9,64,22.5,"987b66",n,cap=False)
    for i in range(192 if m.detail else 96):
        a = tau*i/(192 if m.detail else 96)
        x,y = X+64.1*cos(a),64.1*sin(a)
        m.box(x,y,16.9,.93,.75 if m.detail else 1.6,22.5,champagne,a,
              top=False,bottom=False)
    for j in range(4):
        a = pi/4+j*pi/2
        x,y = X+64*cos(a),64*sin(a)
        m.box(x,y,4.7,14,13,36.9,"b6a189",a,top="e1d9c9",bottom=False)
        m.box(X+71*cos(a),71*sin(a),7,1.5,6,33,curtain("566674"),a,bottom=False)
    # Only the annulus and shallow suspended dish are visible from above.
    m.lathe(X,0,[(64,39.4),(63.7,41.9),(57.7,45.3),(49,45.3)],"dfdad1",n)
    m.lathe(X,0,[(49,45.3),(24,42.3),(7,41.7)],metal("939493"),n)
    m.column(X,0,41.7,7,1.9,"b4aba0",n,6.6,cap="dfd8c8")
    for j in range(48):
        a = tau*j/48
        def pt(r,z):
            return (X+r*cos(a),r*sin(a),z)
        m.rail([pt(6.9,41.86),pt(24,42.48),pt(49,45.46)],.18,"c3c1bc",4)
        if m.detail:
            m.box(*pt(54,45.3),6.3,.86,.28,zinc,a,bottom=False)
            m.box(*pt(34,43.65),1.9,1.5,.7,"697685",a,bottom=False)
    m.edge(circle(X,0,63.9,96),40,.58,rim,4)
