"""A terracotta stack with changing scales of round-headed windows."""
from math import cos, pi, sin
from art import ceramic, curtain, rectangle, warm, washed
from architecture import arcade, facade

PLACE = dict(name="520 Fifth Avenue", at=[-73.98062385, 40.75449017], angle=-28.755,
             group="tower", order=83, detail=52, view=[-2, 0, 164.7, 16.65, 55.0, -73],
             anchor=[-2, 0, 305], replace=[[0.02, -0.0, 9, 9]])

SITE = [(-19.0, -13.0), (19.0, -13.0), (19.0, 13.0), (-19.0, 13.0)]


def build(m):
    cream = ceramic("e9cca1")
    recess = curtain("566879")
    arcade(m, SITE, 14.7, cream, warm("6b5950"), arch=True, bay=7.5, margin=.22)
    z = 14.7
    for k,(x,y,w,d,top,levels) in enumerate([
            (0,0,37.7,25.7,107,21), (-1,0,35,24,161,13), (-2,0,31,22,226,17),
            (-3,0,28,20,268,11), (-4,0,24,17.5,292,6), (-5,0,20,15,305,2)]):
        plan = rectangle(x,y,w,d)
        facade(m, plan, z, top, recess, cream, bay=4.9 if k<2 else 3.85, pier=.75,
               floors=levels, belt=.71, crown=washed("f5cf97"), cap="ceb99d")
        for wall in m.walls(plan):
            n = round(wall.length/(4.9 if k<2 else 3.85))
            step = wall.length/n
            if not m.detail:
                for j in range(1,n):
                    wall.panel(j*step,z,.75,top-z,cream,.14)
            for i in range(n):
                center = (i+.5)*step
                for j in range(levels):
                    if not m.detail and j<levels-1:
                        continue
                    spring = z+(j+1)*(top-z)/levels-1.79
                    for seg in range(4):
                        def at(a,r):
                            return wall.pt(center+r*cos(a*pi/4),spring+r*sin(a*pi/4)*.73,.22)
                        r = step*.5-.29
                        m.quad(at(seg,r-.32),at(seg+1,r-.32),at(seg+1,r),at(seg,r),cream)
        z = top
    for x in (-11,-3):
        m.box(x,0,305,4.5,7,.55,"ac9d8c",bottom=False)
