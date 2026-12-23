"""Seaholm Power Plant · Austin, Texas."""
from art import ashlar, lit_stone, metal, rectangle, window
from architecture import mechanical

PLACE = {'name': 'Seaholm Power Plant',
 'at': [-97.75258299, 30.26659585],
 'angle': -18.19,
 'group': 'building',
 'order': 27,
 'view': [0, 3, 11, 18.563, 53, -21.81],
 'detail': 67,
 'replace': [[-3.2, -5.28, 3, 3]],
 'anchor': [-1, 30, 38]}


def build(m):
    stone=ashlar("d6c7a9")
    light=lit_stone("f2e4c8")
    dark=metal("475b61")
    green=window("36505a")
    copper=metal("bc7648")
    concrete="adac9f"
    hall=rectangle(-2.42,-9.98,83.64,26.1)
    m.prism(hall,-6,15.31,stone,"b5b0a2")
    m.box(-2.42,-25.45,-5,83.64,5.12,15.5,stone,top="bbb7aa",bottom=False)
    # Tall metal sash on the south. Narrow piers continue through the parapet.
    for j,w in enumerate(m.walls(hall)):
        count=12 if j%2==0 else 4
        for k in range(count):
            step=w.length/count
            u=step*(k+.5)
            w.panel(u,2.34,step-1.21,11.89,green,.1)
            w.box(step*k,0,.87,.61,16.57,light,.15)
            if m.detail:
                for i in (-1,0,1):
                    w.panel(u+i*step*.211,2.34,.13,11.88,dark,.16)
                for z in range(4,15,2):
                    w.panel(u,z,step-1.18,.14,light,.19)
        w.box(w.length/2,15.09,w.length+.41,.71,1.17,light,.12)
    w=m.wall((-44.34,-28.04),(39.4,-28.04))
    for j in range(12):
        u=(j+.5)*6.98
        w.panel(u,.47,5.53,8.97,green,.14)
        if m.detail:
            for d in range(-2,3):
                w.panel(u+d*1.04,.47,.14,8.97,light,.22)
            for z in [3,5.5,8]:
                w.panel(u,z,5.54,.19,light,.26)
        w.box(u-3.49,-1,.76,1.07,12.3,stone,.42)
    w.box(41.87,10.66,84.35,1.44,.61,light,.72)
    # Raised transformer gallery and five boiler positions.
    m.box(-2.62,6.88,-4,83.27,8,15.37,stone,top="a4a9a6",bottom=False)
    m.box(-32.42,16.5,-4,13.99,24.3,26.09,stone,top="b0ab9f",bottom=False)
    for j,(x,y,h) in enumerate([(-33.4,35.21,37.98),(-16.81,30.59,38.05),(-1.65,30.71,38.11),
                                 (12.64,31.1,25.8),(27.8,31,25.92)]):
        if j:
            m.box(x,15.9,-4,8.14,10.65,16.47,stone,top="b5b1a6",bottom=False)
            mechanical(m,x,16.54,12.47,5.17,6.55,2.72,dark,vents=1)
        m.column(x,y,-4,3.45,8.57,stone,14,3.17)
        m.column(x,y,4.57,2.57,h-4.57,metal("939c9f"),16,1.89,cap=dark)
        for z in (5.34,h*.71,h-.75):
            r=2.8-.64*z/h
            m.column(x,y,z,r,.59,metal("636a6a"),12,cap=False)
        if m.detail:
            m.column(x,y,h,2.02,.29,"c6c8bd",16,cap="343b3c")
            m.wire((x+2.6,y,5.11),(x+1.95,y,h-.59),.13,copper)
            for z in [6.88,7.97]:
                m.beam((x,y,z),(x,18,z),.45,concrete,8)
        m.light(x,y+2,8.1,12.3,"ffbc72")
    for x in (-35,-14,7,28):
        m.light(x,-28.76,8.5,12.1,"ffc673")
