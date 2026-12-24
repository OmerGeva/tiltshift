"""The Sheffield. Local east runs along West 57th Street."""
from art import ashlar, brick, glass, metal, window, warm

PLACE = dict(name="The Sheffield", at=[-73.9841, 40.7668], angle=-29.05,
             group="tower", view=[-3, -2, 80, 17.45, 60, 63], detail=95,
             anchor=[-3.6, -1, 150], replace=[[0, -1.8, 6, 6]])

# Street wing, east wing, rear wing, west wing
TOWER = [(-13.7,-28.9),(6.7,-28.9),(6.7,-15.7),(5,-15.7),(5,-10),
         (11,-10),(11,-11.6),(18.6,-11.6),(18.6,8.8),(11,8.8),
         (11,7.1),(5,7.1),(5,12.8),(6.3,12.8),(6.3,24.3),(-13.7,24.3),
         (-13.7,12.8),(-12.2,12.8),(-12.2,7.4),(-18,7.4),(-18,8.8),
         (-25.5,8.8),(-25.5,-11.6),(-18,-11.6),(-18,-10),(-12.2,-10),
         (-12.2,-15.7),(-13.7,-15.7)]
BASE = TOWER[:2]+[(7.8,-28.9),(7.8,-33.9),(18.6,-33.9),(18.6,26.7),
                   (7.8,26.7),(7.8,24.3)]+TOWER[14:]
WALL = brick("75564e")
FRAME = metal("493e40")
ROOF = metal("a59e91")
STONE = ashlar("ddc6a4")
PANE = glass("78909c")


def apartments(m, w, side):
    length = w.length
    if length < 3:
        return
    count = max(1, round(length/6.6))
    pitch = length/count
    for bay in range(count):
        center = (bay+.5)*pitch
        small = count == 3 and bay == 1
        if m.detail and not small:
            for sign in (-1,1):
                w.box(center+sign*(pitch/2-.24), 21.1, .36, .35, 118.5, WALL)
        for floor in range(42):
            z = 21.1 + floor*2.8 + .76
            if small:
                panes = [(center-1.25,1.08),(center+1.25,1.08)]
            else:
                width = pitch-.95
                panes = [(center-width/4,width/2),(center+width/4,width/2)]
                if not m.detail and length >= 7:
                    w.panel(center,z,width,1.55,PANE,.06)
                elif not m.detail and floor == 0:
                    w.panel(center,z,width,116.35,glass("52565b"),.06)
            for half,(x,width) in enumerate(panes):
                key = (side*337 + floor*73 + bay*19 + half*107)
                key = (key*key*13 + 37*key) % 997
                on = key < 203
                if not m.detail and not on:
                    continue
                paint = window("9ca9ab" if key%3 else "85949e") if on else (
                    PANE if key%4 else glass("617783"))
                if m.detail:
                    w.panel(x,z-.09,width+.02,1.76,FRAME,.055)
                w.panel(x,z,width-.10,1.55,paint,.145)
            if m.detail and not small:
                w.panel(center+.23*pitch,z-.39,1.04,.25,FRAME,.12)


def build(m):
    m.prism(BASE,0,5.5,STONE,cap=False)
    m.prism(BASE,5.5,21.1,WALL,cap=ROOF)
    for w in m.walls(BASE):
        if w.length < 3:
            continue
        n = max(1, round(w.length/6.6))
        for i in range(n):
            span = w.length/n
            x = (i+.5)*span
            w.panel(x,.38,span-.93,4.22,warm("ab865d") if i%3==1 else glass("514949"),.09)
            w.panel(x,5.5,span-.77,15.5,FRAME,.07)
            if m.detail:
                for j in range(4):
                    w.panel(x,6.1+j*3.85,span-.94,2.8,glass("57626a"),.15)
                for k in (-1,0,1):
                    w.box(x+k*(span-.8)/4,5.5,.13,.32,15.5,metal("413b39"),.16)
                w.box(x-span/2+.19,0,.56,.48,5,STONE)
    m.box(-3.5,-30.4,4.1,7.8,3.2,.23,metal("c3c8c4"))
    if m.detail:
        for i in range(4):
            m.box(-3.5,-30.9+i*.27,i*.12,10,4.2-i*.54,.12,STONE)
        for x in (-7,-.1):
            m.column(x,-31.5,.32,.11,3.78,FRAME,8)
    m.prism(TOWER,21.1,139.6,WALL,cap=ROOF)
    for side,w in enumerate(m.walls(TOWER)):
        apartments(m,w,side)
        if m.detail:
            w.box(w.length/2,139.4,w.length,.28,.46,FRAME)

    # Setback glazed club and terraces beneath the mechanical enclosure
    club = [(-12.2,-23.6),(5,-23.6),(5,-8),(7,-6.8),(15,-6.8),
            (16.7,-5.6),(16.7,3.4),(15,5),(7,5),(3.5,9),(3.5,19.6),
            (-10.6,19.6),(-10.6,9),(-14,5),(-23.4,5),(-24.6,4),
            (-24.6,-6),(-23.4,-6.8),(-14,-6.8),(-12.2,-8)]
    m.prism(club,139.6,142.6,glass("577887"),cap=ROOF)
    for w in m.walls(club):
        if m.detail:
            w.box(w.length/2,142.33,w.length,.32,.34,metal("ded4be"))
            w.row(max(1,round(w.length/2)),139.6,2.7,.15,FRAME,.1,.13)
    m.box(-3.6,-16.65,142.6,17,13.9,.9,ROOF)
    m.box(-3.55,16.1,142.6,14,6.8,1.5,ROOF)
    core = [(-9.6,-9.7),(2.3,-9.7),(4,-8.8),(5,-7.2),(5,4),
            (4.4,5.5),(2.7,7.1),(-9.7,7.1),(-11.4,6),(-12.3,4),
            (-12.3,-7),(-11.4,-8.6)]
    m.prism(core,142.6,149.9,WALL,cap=ROOF)
    for w in m.walls(core):
        if w.length > 6:
            w.panel(w.length/2,144,w.length-2,4.4,FRAME,.12)
            if m.detail:
                for i in range(8):
                    w.panel(w.length/2,144.2+i*.54,w.length-2,.12,metal("90837a"),.21)
    if m.detail:
        for x in (-7,0):
            m.box(x,-4,149.9,4,6,.37,metal("716c66"))
