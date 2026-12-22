"""The Public Garden promenade, lagoon edging and smaller fountains.
Shore reconstructed from low laser returns, public water and a path survey.
"""
from math import cos, sin, tau, pi
from art import ashlar, metal, glass, ceramic, water, leaf, circle, rectangle, edges, along
from details import jet, shrub, statue, roundel

PLACE=dict(name="Public Garden promenade",at=[-71.06991354,42.35411679],angle=19.71757,group="detail",
           waterCut=[[-12,-21,156,302]],
           clear=[[-90.62,-.5,10,8],[-92.97,115.89,12,12],[58.44,-20.89,3,3],[54.58,42.36,4,4]],
           order=97,detail=263,view=[-84.8,.7,4.6,19.14,62,68.4],frame=440)
GREEN=metal("325a53")
STONE=ashlar("ddcab0")
CAP="efdfc5"
MARBLE=ceramic("f2e8d4")
RING = [
    (-73.96,-112.75), (-68.43,-130.54), (-54.25,-137.66), (-51.69,-141.99), (-45.32,-147.75),
    (-38.32,-156.73), (-22.17,-160.04), (-19.61,-158.97), (-13.75,-152.11), (-6.61,-150.17),
    (-1.49,-140.31), (3.68,-136.31), (16.42,-131.43), (26.18,-132.18), (34.04,-128.76),
    (44.33,-119.21), (46.44,-114.88), (53.18,-107.54), (55.48,-79.39), (54.65,-75.61),
    (55.36,-64.47), (53.35,-56.19), (45.71,-43.35), (32.36,-31.42), (29.56,-30.6),
    (23.68,-32.05), (18.98,-29.44), (17.64,-25.51), (19.07,-17.28), (14.64,-8.33),
    (15.85,-4.75), (15.74,3.59), (14.6,5.34), (10.65,6.29), (9.57,8.37),
    (10.23,14.05), (15.53,20.84), (28.06,43.83), (26.93,51.68), (20.98,62.58),
    (20.9,75.18), (24.4,83.55), (28.93,88.68), (30.11,96.21), (29.25,103.55),
    (26.09,109.5), (22.08,113.02), (9.48,117.82), (5.25,113.87), (1.29,114.76),
    (-0.07,116.93), (0.36,120.4), (-1.5,121.79), (-13.39,121.6), (-30.13,116.71),
    (-44.79,108.15), (-49.4,104.47), (-52.45,99.81), (-53.99,92.19), (-54.39,76.71),
    (-49.49,67.11), (-49.15,61.12), (-45.69,54.16), (-25.13,33.33), (-12.57,15.24),
    (-11.45,7.74), (-15.21,5.02), (-15.85,3.06), (-15.79,-4.54), (-13.05,-8.89),
    (-15.21,-13.82), (-27.97,-28.61), (-27.84,-39.79), (-25.7,-54.93), (-26.67,-63.55),
    (-28.88,-70.11), (-33.99,-75.81), (-55.33,-90.51), (-62.21,-99.26), (-70.44,-105.03),
    (-73.41,-109.61),
]

# Alternate broad and narrow drifts in pairs along the promenade.
BEDS = [
    (x, side*4.15, length, 2.15, 0)
    for x,length in [(-69,9),(-56,8.25),(-43,10),(-31,7.25)]
    for side in (-1,1)
] + [
    (x, side*y, 6.4, 2.15, 1)
    for x in (-62,-55) for y in (11,21,31) for side in (-1,1)
]


def beds(m):
    import random
    rng=random.Random(9)
    for i,(x,y,length,w,k) in enumerate(BEDS):
        a=pi*k*.5
        def pt(u,v):return (x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a))
        outline=[pt(length*.49*cos(t*tau/12),w*.46*sin(t*tau/12)) for t in range(12)]
        tone=("f25c66","ffbe31","f38681","eb5477","f7ece3","dd6748")[i%6]
        m.prism(outline,.17,.426,"658647",cap="507e45" if m.detail else tone)
        if not m.detail:continue
        for j in range(19):
            u=(j%10-4.5+(.5 if j>=10 else 0))*length*.087
            v=(.161 if j>9 else -.161)*w*rng.uniform(.63,1.33)
            c=rng.choice([tone,tone,"ffdc74","fff5cb"])
            m.ellipsoid(*pt(u,v),.47,length*.069,.3,rng.uniform(.21,.46),c,5,3,a)
        for j in (-1,0,1):
            m.ellipsoid(*pt(j*length*.257,0),.56,.347,.302,.433,"719e48",6,3)


def fountains(m):
    for x,y in [(-118.63,13.51),(-119.07,-16.44),(58.44,-20.89),(54.58,42.36)]:
        r=3.74 if x<0 else 2.77
        m.column(x,y,.11,r,.59,STONE,18,cap=water("5ac1cd"))
        m.edge(circle(x,y,r,18),.7,.173,CAP,5)
        m.column(x,y,.7,.54,.67,CAP,12,.38)
        m.lathe(x,y,[(.35,1.33),(.27,2.05),(.47,2.43),(.24,2.57),(.21,2.88),(0,2.93)],GREEN,8)
        if not m.detail:continue
        for j in range(5):
            jet(m,x,y,1.19,1.18,r*.69,j*tau/5,.062,n=6)
        m.light(x+.47,y-.75,1.24,5.11,"ffe2a3")


def promenade(m):
    # A small bronze equestrian silhouette on the granite pedestal.
    x,y=-90.62,-.5
    for z,w,d,h,c in ((.13,9.12,6.53,.31,STONE),(.44,8.64,6.09,.27,CAP),(.71,7.97,5.58,.26,STONE),
                      (.97,6.83,4.73,.42,CAP),(1.39,6.11,4.1,.36,STONE),(1.75,5.6,3.62,2.49,STONE),
                      (4.23,5.91,4.02,.26,CAP),(4.49,6.21,4.17,.47,BAND),(4.95,5.71,3.91,.28,CAP)):
        m.box(x,y,z,w,d,h,c)
    def p(u,v,h):return x+u,y+v,5.19+h
    m.ellipsoid(*p(0,0,1.95),1.49,.51,.73,GREEN,10,6)
    m.beam(p(-.95,0,2.05),p(-1.53,0,3.32),.47,GREEN,8,.31)
    m.beam(p(-1.46,0,3.32),p(-2.27,0,2.89),.362,GREEN,8,.186)
    for s in (-1,1):
        m.beam(p(-1.51,.21*s,3.44),p(-1.53,.28*s,3.84),.115,GREEN,6,.01)
        m.beam(p(.92,.26*s,1.84),p(.91+s*.19,.29*s,.78),.28,GREEN,6,.127)
        m.beam(p(.91+s*.19,.29*s,.82),p(.71+s*.55,.26*s,.08),.139,GREEN,6,.106)
        m.beam(p(-.92,.27*s,1.81),p(-1.06+s*.31,.27*s,.93),.22,GREEN,6,.132)
        m.beam(p(-1.06+s*.31,.27*s,.93),p(-.78+s*.48,.26*s,.08 if s<0 else .61),.127,GREEN,6,.092)
    m.beam(p(1.3,0,2.07),p(1.95,.16,.64),.249,GREEN,7,.073)
    m.lathe(x,y,[(.41,7.41),(.33,8.19),(.45,8.83),(.17,8.98),(.25,9.27),(.13,9.56)],GREEN,8)
    m.column(x,y,9.47,.39,.126,GREEN,9)
    m.light(x-3,y+1.3,6.49,9.14,"ffce78")
    # Octagonal base and four pink granite shafts of the Ether Monument.
    x,y=-92.97,115.89
    m.box(x,y,.16,9.66,9.66,.43,STONE)
    m.column(x,y,.54,3.49,3.29,STONE,8,2.51)
    for s in (-1,1):
        for t in (-1,1):
            m.column(x+s*.62,y+t*.62,3.81,.53,5.42,"b77566",9,.39)
    m.column(x,y,8.89,1.66,.73,CAP,8)
    m.dome(x,y,9.52,1.09,1.66,MARBLE,8,4)
    m.ellipsoid(x-.37,y,11.47,.36,.36,.74,MARBLE,8,5)


BAND="bfa98d"


def build(m):
    with m.drape():
        m.cap(RING,.164,water("59bfd1"))
        promenade(m)
        beds(m)
        fountains(m)
        if m.detail:
            # Follow the shoreline independently of its tile boundaries.
            for a,b in edges(RING):
                m.beam((*a,.134),(*b,.134),.192,"ae9975",6)
            for j,(x,y) in enumerate(RING):
                if j%4 or abs(y)<12:continue
                for i in range(4):
                    u,v=along((x,y),RING[(j+1)%len(RING)],i*.061)
                    m.ellipsoid(u,v,.19,.43,.39,.32,leaf("769c4a"),6,4)
