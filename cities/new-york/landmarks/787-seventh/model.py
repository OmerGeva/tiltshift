"""Granite office tower, raised link and an arched boardroom above Seventh Avenue."""
from math import sqrt
from art import ashlar, curtain, glass, metal, rectangle, warm, washed
from architecture import arcade, facade

PLACE = dict(name="787 Seventh Avenue", at=[-73.98179068, 40.76170518], angle=-29.103,
             group="tower", order=162, detail=84, view=[0, 0, 124.0, 16.93, 56.0, -162],
             anchor=[0, 0, 229.6], replace=[[0.62, -0.0, 9, 9]])


def build(m):
    granite, rim = ashlar("856b69"), metal("ab9994")
    low = [(-60.8,-27),(26.4,-27),(26.4,27),(-60.8,27),(-60.8,11),(-57.8,11),
           (-57.8,-11),(-60.8,-11)]
    for j,(plan,up) in enumerate(((low,27),(rectangle(47,0,28,54),39))):
        arcade(m,plan,10,granite,warm("5c5962"),arch=True,bay=7.6)
        facade(m,plan,10,up,curtain("586378"),granite,bay=3.4,pier=.76,
               floors=4+3*j,belt=1.3,crown=rim)
    m.box(29.7,0,18,6.8,52,8.7,curtain("706d72"),top="bbb4af")
    z = 27
    for depth,up,n in ((54,58.6,8),(46,159.6,24),(37,210.3,12)):
        wing = rectangle(.3,0,52,depth)
        facade(m,wing,z,up,curtain("566b81"),granite,bay=3.2,pier=.43,
               floors=n,belt=1.23,crown=granite)
        for w in m.walls(wing):
            for u in (1.2,w.length-1.2):
                w.panel(u,z,2.4,up-z,granite,.28)
        z = up
    top = rectangle(.3,0,51.7,20.6)
    facade(m,top,210.3,229.6,glass("71899a"),granite,bay=6,pier=1.26,crown=washed("c3a391"))
    for j in (1,3):
        w = m.walls(top)[j]
        w.arch(10.3,211,18,17,granite,.31)
        w.arch(10.3,211,15.7,15.8,warm("515e71"),.36)
        if m.detail:
            for u in (5,7.7,10.3,12.9,15.6):
                w.panel(u,211,.3,8+sqrt(7.8**2-(u-10.3)**2),rim,.44)
