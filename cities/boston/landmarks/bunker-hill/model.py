"""Bunker Hill Monument, the Lodge and the hilltop walk.
Proportions from NPS, Bunker Hill Monument By the Numbers.
https://www.nps.gov/articles/000/bhm-by-the-numbers.htm
"""
from math import pi
from art import rectangle, washed, glass, ashlar, metal, shingle, warm
from details import pediment, hip, flag, doric, statue, bench
from architecture import ribbon
PLACE=dict(name="Bunker Hill Monument",at=[-71.06076736,42.37635229],angle=-17.36,
           group="civic",order=14,view=[0,0,26.8,18.39,66,-16.5],detail=82,
           replace=[[.18,-1.58,8,8],[.84,17.43,9.75,10.15]],clear=[[0,10,14,35]],frame=431)
GRANITE=ashlar("e5d9c8")
LIGHT="f9edde"
DARK="b3a799"
LINTEL=washed("e3d9ce")
GLASS=glass("4d606a")
SLATE=shingle("81868a")
BRONZE=metal("514b44")


LAWNS = [
    [
        (9.13,55.36), (8.18,37.65), (41.86,31.52), (44.78,26.09), (42.31,-2.3),
        (55.68,-4.75), (58.82,-3.69), (62.64,49.64), (10.84,56.97),
    ],
    [
        (53.92,-11.34), (42.78,-9.64), (41.46,-10.59), (41.62,-14.13), (46.52,-15.74),
        (43.55,-54.17), (41.59,-58.66), (38.11,-61.18), (12.72,-68.26), (12.43,-70.52),
        (53.64,-75.64), (58.5,-14.57),
    ],
    [
        (14.62,1.42), (38.91,-1.96), (41.39,25.84), (40.35,28.37), (33.79,30.56),
        (16.26,32.71), (15.1,31.65),
    ],
    [
        (4.63,-66.51), (37.34,-57.11), (39.01,-55.36), (39.58,-51.3), (37.88,-50.59),
        (34.71,-54.49), (30.56,-55.45), (3.07,-52.32), (0.87,-63.88),
    ],
    [
        (6.8,-18.07), (3.26,-48.73), (29.2,-52.51), (33.37,-51.79), (34.76,-49.52),
        (36.26,-37.18), (38.19,-9.27), (15.03,-5.63), (13.31,-16.06),
    ],
    [
        (-7.08,3.71), (-6.73,-7.84), (6.8,-7.8), (6.77,4.7), (-5.91,4.99),
    ],
    [
        (-54.54,10.36), (-41.42,9.39), (-39.39,32.86), (-36.67,38.44), (-33.89,40.61),
        (-27.45,41.79), (-1.87,39.06), (-0.43,58.09), (-53.62,65.16), (-57.98,13.45),
    ],
    [
        (-38.05,1.21), (-39.2,0.13), (-41.56,-41.17), (-38.97,-43.14), (-12.45,-46.55),
        (-9.08,-17.98), (-14.26,-15.16), (-14.45,-3.56),
    ],
    [
        (-58.82,1.64), (-63.19,-59.72), (-16.91,-66.42), (-15.84,-63.15), (-13.67,-61.76),
        (-12.73,-49.98), (-40.35,-45.89), (-44.67,-41.45), (-42.12,1.61), (-55.2,3.81),
    ],
    [
        (-35.98,34.07), (-38.1,8.46), (-14.67,4.13), (-14.07,36.16), (-29.18,38.94),
        (-33.04,37.72),
    ],
]


def lodge(m):
    # The hill slopes down toward the rear. The bottom course is a retaining
    # wall so the pediment, cornice and thresholds share a horizontal datum.
    z=-1.19
    x,y=.25,17.25
    m.box(x,y,-4.64,12.44,16.17,4.76+z,DARK)
    m.box(x,y,z,12.6,16.27,.42,LIGHT)
    m.box(x,y,z+.37,12.17,15.79,4.92,GRANITE)
    m.box(x,y,z+5.25,12.53,16.14,.39,LIGHT)
    m.box(x,y,z+5.61,12.77,16.34,.16,DARK)
    hip(m,x,y,z+5.7,12.82,16.33,1.16,SLATE,15.88)
    side=m.wall((6.34,9.35),(6.34,25.15))
    for s in (2.43,13.37):
        side.panel(s,z+2.01,.85,1.91,GLASS)
        side.panel(s,z+1.04,.86,.64,BRONZE)
        if m.detail:
            side.box(s,z+3.93,1.34,.16,.21,LIGHT,.071)
            side.box(s,z+1.91,1.13,.17,.17,LIGHT,.059)
    side.panel(7.9,z+.41,1.88,3.17,GLASS)
    side.box(7.9,z+5.41,7.93,3.41,.38,LIGHT,1.42)
    side.box(7.9,z+5.79,7.97,3.4,.15,DARK,1.48)
    side.box(7.9,z+.16,7.98,3.54,.27,LIGHT,1.47)
    for off in (0,1.5,3.1,4.8,6.4,7.9):
        doric(m,*side.xy(3.95+off,2.63),z+.37,5.11,.26,GRANITE,LIGHT)
    for j in range(10):
        side.box(7.9,z+.19-j*.196,7.94,.44,.24,"ded1bd",3.37+j*.42)
    pediment(side,7.9,z+5.91,8.24,1.41,GRANITE,LIGHT,3.3)
    a,b,c=side.pt(3.77,z+5.91,3.32),side.pt(12.03,z+5.91,3.32),side.pt(7.9,z+7.34,3.32)
    m.quad(a,c,side.pt(7.9,z+7.34,-2.61),side.pt(3.77,z+5.91,-2.61),SLATE)
    m.quad(c,b,side.pt(12.03,z+5.91,-2.61),side.pt(7.9,z+7.34,-2.61),SLATE)
    m.box(.23,6.92,-.97,3.82,5.83,3.48,GRANITE,top=SLATE)
    if m.detail:
        for sx in (-1,1):
            flag(m,10.1,y+sx*3.32,z-1.19,9.55,.55,sx<0)
            m.light(9.94,y+sx*3.25,z+1.8,7)
        m.light(10.02,y,z+2.49,7.76,"ffdea0")


def build(m):
    lodge(m)
    # 78 courses below the four-sided cap. The .81 m stone pattern still
    # reads when very close, without adding geometry to the skyline model.
    x,y=.18,-1.58
    base=rectangle(x,y,9.14,9.14)
    top=rectangle(x,y,4.57,4.57)
    m.box(x,y,-1.9,9.46,9.46,2.32,"cfc4b8")
    m.sides(base,.31,top,63.82,LINTEL)
    m.sides(top,63.82,[(x,y)]*4,67.77,GRANITE)
    if m.detail:
        ribbon(m,base,top,.31,63.82,78,"c9c1b6",.031,.018)
    for i,w in enumerate(m.walls(top)):
        w.panel(2.285,60.76,.93,1.55,GLASS,.13)
        if m.detail:
            w.panel(2.285,60.76,.068,1.55,DARK,.134)
            w.box(2.285,60.67,1.14,.29,.117,LIGHT,.06)
            if i==2:
                for j in range(7):
                    z=7.18+j*7.21
                    w.panel(2.285,z,.18,.5,BRONZE,2.32-z*.0359)
        m.light(*w.xy(2.28,2.68),.92,5.2,"eeab64")
        m.light(*w.xy(2.28,.62),62.48,4.8,"ffdc9e")
    with m.drape():
        for i,ring in enumerate(LAWNS):
            m.cap(ring,.145,("90c276","96c67b","8abc71")[i%3])
        statue(m,-1.72,-23.74,.18,1.07,BRONZE,GRANITE)
        if m.detail:
            for sx in (-1,1):
                for y in (-6.52,5.96):
                    bench(m,sx*9.14,y,.23,2.46,pi*sx*.5)
