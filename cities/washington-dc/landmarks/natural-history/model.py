"""Domed rotunda of Natural History and matching end wings."""
from math import pi, cos, sin
from art import rectangle, circle, warm, washed, metal, glass, ashlar
from architecture import bays, portico, pillar
from details import hip, archway

PLACE = dict(
    name='National Museum of Natural History',
    at=[-77.0259811, 38.89124861],
    angle=0.96,
    group='museum',
    order=17,
    detail=62,
    replace=[[0.26, 2.33, 4, 4]],
    clear=[[0, -20, 165, 56]],
    view=[0.0, -0.49, 21.11, 17.121, 54, -21.96],
)


lime = washed("e7dcc3")
trim = "fff0d3"
copper = metal("6e9d96")
panes = ["394756",warm("445861"),"364659","465669",warm("536269")]


def build(m):
    # Older central galleries between the later, differently fenestrated wings.
    for sign in (-1,1):
        bays(m,(sign*113.5,9.5,46.7,56.3),2,26.76,ashlar("d7c9ac"),trim,panes,
             floors=6,bay=4.17,piers=True,base=-5,cap="b2aa9e")
        m.box(sign*113.5,10,26.76,33,46,2.57,lime,top="9e9b8f")
        for y in (-4,10,24):
            m.box(sign*113.5,y,29.33,24,8,.44,"79817f",top="b5b7ab")
        m.box(sign*83.23,10,-4.74,17.4,47,27.62,lime,top="bcb3a3")
        bays(m,(sign*49.4,-29.67,71.62,35.31),3.32,22.67,lime,trim,panes,bay=5.48,
             floors=3,arch=True,piers=True,cap="aaa598")
        hip(m,sign*49.4,-29.67,22.67,71.62,35.31,4.06,copper)
        bays(m,(sign*47.42,18.48,59.23,59.52),1.47,23.8,lime,trim,panes,
             bay=4.24,floors=4,cap="b0a99d")
        m.box(sign*48.12,19,23.8,47.5,45.9,2.74,"ddd1b4",top="aba397")
        for y in (4,18,32):
            m.box(sign*48.12,y,26.54,36.6,7.9,1.4,"afa695",top=glass("7a98a7"))
    m.box(0,-.49,-4,38,94,30.96,lime,top="aba398")
    for side in (0,2):
        w = m.walls(rectangle(0,-.49,38,94))[side]
        portico(w,19,7.22,28.41,8.34,15,8,lime,trim,radius=.9,
                run=12.6,drop=5.31 if not side else 7.3,base=-4.59,roof=copper)
        w.arch(19,8.12,13.6,15.36,warm("425461"),.29)
        if m.detail:
            archway(w,19,16.68,6.8,.73,.21,lime,trim,.54)
            for k in range(-2,3):
                w.panel(19+2.36*k,8.26,.39,13.6-.55*k*k,trim,.44)
        w.box(19,24.43,28.3,7,2.54,lime,4,top=trim)
        m.light(*w.xy(19,7.15),9,12,"ffcd82")
    m.column(0,-12.7,24.1,21.03,6.43,lime,32)
    for j,w in enumerate(m.walls(circle(0,-12.7,21.03,32))):
        w.arch(w.length/2,25.32,2.52,4.52,panes[j%5],.07,5)
        if m.detail:
            pillar(m,*w.xy(0,.34),24.68,5.86,.35,trim,trim,n=6)
    m.column(0,-12.7,30.53,21.74,1.27,trim,32)
    m.dome(0,-12.7,31.8,20.8,16.77,copper,32 if m.detail else 20,9 if m.detail else 5)
    m.column(0,-12.7,48.49,2.87,.94,trim,14)
    m.dome(0,-12.7,49.43,2.41,.83,glass("abc0c1"),14,4)
    if m.detail:
        for j in range(16):
            a = j*pi/8
            path = [(20.89*cos(t)*cos(a),-12.7+20.89*cos(t)*sin(a),31.83+16.84*sin(t))
                    for t in (k*pi/18 for k in range(10))]
            for p,q in zip(path,path[1:]):
                m.wire(p,q,.106,"92b8ad")
