"""A six-column marble portico in front of the Broad Street trading floor."""
from math import cos, sin, tau
from art import ashlar, glass, metal, rectangle, warm, washed
from architecture import arcade

PLACE = dict(name="New York Stock Exchange", at=[-74.0112714, 40.70692471], angle=-27.464,
             group="landmark", order=113, detail=84, view=[21.0, 0.0, 20.0, 19.67, 39.0, -77],
             frame=365, anchor=[-3, 3, 50.9], replace=[[0.64, 1.41, 9, 9]])

SITE = [(21.4, 20.7), (-22.7, 20.7), (-22.0, -15.9), (1.2, -14.9), (1.1, -19.7), (22.7, -20.7)]


MARBLE = ashlar("e7e0d4")
TRIM = washed("fff1d2")
BRONZE = metal("665846")


def build(m):
    arcade(m,SITE,8.6,MARBLE,warm("635649"),bay=5.9,arch=True)
    body = [(-22,-15),(2,-14.7),(2,-19.7),(16.5,-19.7),(16.5,20.1),(-22,20.1)]
    m.prism(body,8.6,40.9,MARBLE,"9d9b92")
    for j,w in enumerate(m.walls(body)):
        if j==3:
            w.panel(w.length/2,9,30.7,17.55,glass("4d6061"),.09)
            if m.detail:
                for k in range(17):
                    w.panel(5.2+1.84*k,9,.22,17.55,BRONZE,.16)
                for k in range(6):
                    w.panel(w.length/2,9+2.9*k,30.7,.17,BRONZE,.23)
        else:
            for z in (10.2,17.4,24.5,32.1):
                w.row(max(1,round(w.length/4.8)),z,4.7,2.13,glass("667077"))
    for y in (-17.7,17.7):
        m.box(19.1,y,8.6,5.2,3.55,18.1,MARBLE,bottom=False)
    for j in range(6):
        y = (j-2.5)*5.7
        m.column(20.5,y,8.6,1.56,1.12,MARBLE)
        m.column(20.5,y,9.72,1.08,15.92,MARBLE,16,.91)
        m.column(20.5,y,25.64,1.06,1.24,TRIM,12,1.59)
        if m.detail:
            for i in range(14):
                a = i*tau/14
                m.beam((20.5+1.08*cos(a),y+1.08*sin(a),9.73),
                       (20.5+.91*cos(a),y+.91*sin(a),25.64),.068,"d8cdba",4)
    m.box(19.6,0,26.88,6.66,39.4,3.2,MARBLE)
    m.box(19.6,0,30.08,7.2,40.36,.7,TRIM)
    m.prism(rectangle(19.8,0,6.6,40),30.78,37.8,MARBLE,
            roof=rectangle(19.8,0,6.6,.25))
    m.rail([(23.2,-20,30.88),(23.2,0,37.95),(23.2,20,30.88)],.38,TRIM,5)
    m.prism(rectangle(-3.2,1,34,29.6),40.9,46.3,"a69f91",roof=rectangle(-3.2,1,31.2,27))
    m.prism(rectangle(-3.2,3.45,20.1,19.9),46.3,50.9,glass("8aa2ad"),
            roof=rectangle(-3.2,3.45,16,4))
    if m.detail:
        for x in range(-11,6,2):
            m.rail([(x,-6.5,46.32),(x,1.45,51),(x,5.45,51),(x,13.4,46.32)],
                   .14,"c1c2bf",4)
