"""An ivory arcade and continuous marble piers on Fifth Avenue."""
from art import ashlar, curtain, metal, scale, warm
from architecture import arcade, facade, mechanical

PLACE = dict(name="General Motors Building", at=[-73.9722872, 40.76355615], angle=-29.027,
             group="tower", order=171, detail=84, view=[-5, 0, 116.1, 16.9, 49.0, 84],
             anchor=[-5, 0, 215], replace=[[1.79, -0.0, 9, 9]])

SITE = [(-42.7, 30.4), (-42.7, 14.8), (-50.1, 14.8), (-50.1, -15.1), (-42.7, -15.1), (-42.7,
        -30.4), (50.0, -30.4), (50.1, 30.4)]


def build(m):
    white, zinc = ashlar("e9e6dd"), metal("849097")
    arcade(m,SITE,12.6,white,warm("5a6870"),bay=6.1,margin=.19,depth=.56)
    plan = [(-49.5,-14.9),(-19,-14.9),(-19,-18.5),(17.4,-18.5),(17.4,-15.4),
            (41,-15.4),(41,14.5),(17.4,14.5),(17.4,17.6),(-19,17.6),(-19,14.6),(-49.5,14.6)]
    facade(m,plan,12.6,205.2,curtain("536575"),white,bay=2.94,pier=1.42,floors=46,
           belt=.31,rail=zinc,cap="959d9f")
    inner = scale(plan,.94,-4,0)
    m.sides(inner[::-1],205.2,inner[::-1],215,"abaca7")
    m.sides(plan,205.2,plan,215,white)
    m.cap(plan,215,white,[inner])
    for w in m.walls(plan):
        n = round(w.length/2.94)
        for j in range(n):
            w.panel(w.length*(j+.5)/n,205.2,min(1.2,w.length/n*.59),8.4,zinc,.08)
    mechanical(m,-22,1.3,205.2,31.5,17.6,6,"838d94",vents=4)
    mechanical(m,2,-1,205.2,6,12,8.6,"a4a6a5",vents=1)
