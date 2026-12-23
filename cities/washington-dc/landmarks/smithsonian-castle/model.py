"""A red sandstone castle with unequal towers and turrets."""
from art import rectangle, warm, lit_stone, shingle, metal
from architecture import bays
from details import hip, flag, roundel

PLACE = dict(
    name='Smithsonian Castle',
    at=[-77.02594543, 38.88879522],
    angle=0.5,
    group='museum',
    order=6,
    detail=62,
    replace=[[-0.94, -1.73, 4, 4]],
    clear=[[0, -2, 128, 19], [-3, 0, 20, 45]],
    view=[-1.03, -0.09, 18.62, 18.189, 47, 160.5],
)


sand = lit_stone("a75d4e")
band = "d39072"
slate = shingle("4e505d")
dark = ["412c37",warm("4b3541"),"362937",warm("4c4042"),"453037"]


def tower(m, x, y, w, d, z, h, crown=False):
    plan = rectangle(x,y,w,d)
    bays(m,plan,z*.59,z,sand,band,dark,floors=2,bay=2.18,arch=True,
         base=0,cap="855245",cornice=.41)
    for wall in m.walls(plan):
        s = wall.length/2
        wall.box(s,z*.58,wall.length+.13,.38,.45,band,.17)
        wall.box(s,z*.46,wall.length+.08,.37,.19,band,.15)
        if m.detail:
            for j in range(round(wall.length/.89)):
                wall.box(.42+j*.89,z-.96,.36,.51,.6,sand,.03)
            for j in (1,-1):
                wall.box(s+j*(s-.28),z*.32,.57,.5,z*.68,"bb725b")
    if crown:
        for wall in m.walls(plan):
            for j in range(5):
                wall.box(wall.length*j/5,z,wall.length*.103,.53,.74,sand)
    else:
        hip(m,x,y,z,w+.65,d+.65,h,slate,ridge=.36)
        m.column(x,y,z+h,.17,1.23,metal("503e3b"),6,.035)


def build(m):
    bays(m,(-3.5,-2.6,56.8,16.8),1.12,15.1,sand,band,dark,
         arch=True,bay=3.57,floors=2,piers=True)
    hip(m,-3.5,-2.6,15.1,57.25,17.4,6.24,slate,ridge=52)
    for x in (-42,36):
        bays(m,(x,-2.4,22,15.9),1,10.3,sand,band,dark,bay=2.7,arch=True)
        hip(m,x,-2.4,10.3,22.5,16.3,4.1,slate)
    for x,y,w,d,h in ((-59,-3,13.8,21.9,14.9),(54,-2.5,16.5,25.5,18.4)):
        bays(m,(x,y,w,d),.68,h,sand,band,dark,arch=True,bay=3,floors=3,piers=True)
        hip(m,x,y,h,w+.7,d+.6,6.5,slate,ridge=d-4)
    # Unequal square towers, an embedded campanile and corner stair turrets.
    tower(m,-8.2,11.8,9.45,10.75,33.3,9.8)
    tower(m,2.9,11.35,7.93,10.94,30.8,0,True)
    tower(m,-3.79,-16.4,10.9,11.4,27.7,0,True)
    tower(m,29.91,4.6,5.2,5.2,28.6,7.32)
    tower(m,-59.25,8.42,5.81,6.6,21.4,0,True)
    for x,y,h,r in [(-3.6,18.9,23,3.25),(-32.7,-10.7,17.9,2.29),
                    (62.77,-3.36,22.8,3.17),(-65.9,6.07,18.3,2.11)]:
        n = 12 if m.detail else 8
        m.column(x,y,-1.2,r,h+1.2,sand,n)
        m.column(x,y,h,r+.25,.68,band,n)
        m.column(x,y,h+.68,r+.35,5.1,slate,n,.12)
    flag(m,2.9,11.35,30.8,8,.73)
    for x,y,w,side in [(-3.7,21.55,6.2,2),(-3.8,-22.14,8,0)]:
        wall = m.walls(rectangle(x,y,w,.4))[side]
        wall.arch(w/2,.18,4.37,6.48,band,.11)
        wall.arch(w/2,.18,3.48,5.96,warm("3a2b33"),.18)
        if m.detail:
            roundel(wall,w/2,10.3,1.43,dark[1],band,.24)
        m.light(x,y,3.7,9,"ffae68")
    for x in (-58,-28,22,55):
        m.light(x,8,.71,11,"ffce9a")
