"""Paramount Theatre · Austin, Texas."""
from art import (
    ashlar, brass, brick, ceramic, glass, lit, lit_stone, metal, rectangle, washed, window,
)
from details import archway, hip
from architecture import arcade, facade, mechanical

PLACE = {'name': 'Paramount Theatre',
 'at': [-97.74189317, 30.26934574],
 'angle': -17.27,
 'group': 'building',
 'order': 18,
 'view': [-25.4, 3, 10.2, 20.01, 45, 132.27],
 'detail': 67,
 'replace': [[0.39, -0.24, 3, 3]],
 'frame': 711,
 'anchor': [-27, 3.46, 21]}


def build(m):
    brickwork=brick("98483d")
    trim=lit_stone("f4d9ab")
    shade=window("413738")
    gold=brass("db9c47")
    red=washed("dc4334")
    light=washed("ffda8f")
    # The long block includes the tower on the corner and the lower State house.
    block=rectangle(.8,-34,49.85,21.85)
    arcade(m,block,6.7,"ceb894",shade,sides=[0,1,3])
    facade(m,block,6.7,51.68,window("544d4c"),ashlar("c4ad8e"),bay=3.1,pier=1.13,
           floors=12,belt=1.46,crown="ddc6a2",rail="b5a08b")
    mechanical(m,4.84,-31.6,51.68,21.8,11,5.11,metal("928573"),vents=3)
    for y,d,h in [(-16.48,13.14,12.32),(22.24,13.2,13.16),(36.8,15.63,6.72)]:
        plan=rectangle(.2,y,51.23,d)
        arcade(m,plan,4.63,"ae856d",shade,bay=3.6,sides=[1,3])
        facade(m,plan,4.63,h,glass("725544"),"cbab92",bay=3.39,pier=1.79,
               floors=2 if h>7 else 1,belt=1.29,crown="e3c6a1")
    # Fly house, lower auditorium, tiled entrance pavilion.
    m.box(1.72,2.93,-4,46.72,25.36,19.79,brickwork,top="a8a097",bottom=False)
    m.box(19.13,2.93,15.79,12,24.71,5.24,brickwork,top="918677",bottom=False)
    m.box(-17.81,2.93,-3.8,16.14,25.35,20.58,brickwork,bottom=False,top=False)
    hip(m,-17.81,2.93,16.78,16.94,26.43,2.12,ceramic("397362"),ridge=20.88)
    w=m.wall((-25.91,15.61),(-25.91,-9.75))
    for z in (4.58,6.08,12.47,16.24):
        w.box(12.68,z,25.53,.71,.43,trim,.18)
    for i in range(3):
        u=12.68+(i-1)*6.21
        w.arch(u,7.18,5.29,7.87,trim,.077,10)
        w.arch(u,7.57,4.37,6.49,shade,.16,8)
        archway(w,u,11.92,2.17,.45,.27,trim,gold,.48,10)
        for j in (-1,1):
            w.panel(u+j*.78,7.5,.19,6.15,trim,.26)
            w.box(u+j*2.67,6.47,.39,.38,6.01,trim,.21)
        w.panel(u,10.24,4.47,.39,trim,.31)
    for j in range(10):
        u=2.87+j*2.18
        w.panel(u,.16,1.92,4.42,shade,.11)
        if m.detail:
            w.panel(u,2.84,2.13,.13,gold,.22)
            w.panel(u,.23,.134,4.27,gold,.2)
    # Flat luminous marquee face and an unlettered blade projecting over Congress.
    for z,h,t in [(4.22,.27,red),(4.49,1.17,lit_stone("ffd5a2")),(5.66,.39,red),(6.05,.22,light)]:
        w.box(12.68,z,19.66,4.67,h,t,2.36)
    if m.detail:
        # Narrow lamps and the changeable tracks across the sign cabinet.
        for z in (4.86,5.18,5.50):
            w.box(12.68,z,19.52,.076,.051,gold,4.71)
        for i in range(32):
            w.box(3.26+i*.607,4.26,.13,.073,.13,lit("ffbf5f"),4.71)
    w.box(12.64,6.27,.78,3.23,13.75,metal("22604e"),2.09)
    for out in (.57,3.69):
        w.box(12.64,6.27,.92,.24,13.75,light,out)
    for dx in (-.43,.43):
        for i in range(13):
            w.box(12.64+dx,6.5+i*1.05,.18,.24,.52,red,3.72)
    w.box(12.64,19.88,1.04,3.61,.55,light,2.19)
    w.box(12.64,20.42,.93,2.68,.49,red,2.19)
    for i in range(3):
        m.light(-29,2.91+(i-1)*6.4,3.82,3.43,"ffb369",False)
