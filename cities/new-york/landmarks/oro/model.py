"""Rounded corner glazing and honey-colored piers at Gold and Johnson."""
from math import cos, pi, sin
from art import ashlar, curtain, metal, warm
from architecture import arcade, facade, mechanical

PLACE = dict(name="Oro", at=[-73.98361527, 40.69506244], angle=-2.641,
             group="tower", order=186, detail=84, view=[4, 0, 69.4, 17.6, 54.0, -165],
             anchor=[4, 0, 128.5], replace=[[3.53, 0.71, 9, 9]])

SITE = [(-10.3, 16.2), (-10.3, 14.0), (-20.6, 14.0), (-16.4, 4.6), (-10.2, 4.7), (-9.5, -12.7),
        (-7.4, -15.3), (-3.6, -16.2), (16.3, -16.2), (20.6, -11.9), (20.6, 13.7), (13.1, 13.7),
        (13.1, 16.2)]


def build(m):
    stone, rail = ashlar("debd82"), metal("bac7c9")
    arcade(m, SITE, 6, "c5ac86", warm("607480"), bay=4.6)
    facade(m, SITE, 6, 26.2, curtain("507185"), stone, bay=3.6, pier=1.3,
           floors=6, belt=1.03, crown=rail)
    plan = [(-13,12),(-13,4),(-9.8,4),(-9.8,-3.2),(-7,-3.2),(-7,-9)]
    for x,theta in ((-3,-pi),(12.3,-pi/2)):
        plan.extend((x+4*cos(theta+i*pi/8),-9+4*sin(theta+i*pi/8)) for i in range(1 if x<0 else 0,5))
    plan.extend([(16.3,10),(15.7,12),(13,13),(13,15.3),(-10,15.3),(-10,13)])
    facade(m, plan, 26.2, 122.5, curtain("5d7f92"), stone, bay=3.36,
           pier=1.14, floors=32, belt=1.01, crown=stone, sides=(0,2,4,9,14,18))
    for k in (5,6,7,8,10,11,12,13):
        w = m.walls(plan)[k]
        w.panel(.08, 26.2, .16, 96.3, rail, .07)
        if m.detail:
            for j in range(1,32):
                w.panel(w.length/2, 26.2+3.01*j, w.length, .37, rail, .09)
    mechanical(m, 3, .45, 122.5, 25.8, 7, 6, "9b9486")
