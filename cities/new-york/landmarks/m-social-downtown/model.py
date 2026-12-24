"""Smoked-glass hotel slab facing Church Street."""
from art import glass, metal, warm, window

PLACE = dict(name="M Social Hotel New York Downtown", at=[-74.010244, 40.7111396],
             angle=-31.12, group="building", view=[-6,-4,87,17.53,54,146],
             detail=54, replace=[[1.4,-.3,6,6]])

# Register the older roof survey to the current street edge.
SLAB = [(-13.92,-22.78), (.94,-22.78), (.94,-15.32), (1.62,-15.32),
        (1.62,7.99), (.79,7.99), (.79,14.79), (-13.92,14.79)]
WELL = [(-11.9,.5), (-2.3,.5), (-2.3,11.3), (-3.5,12.5),
        (-10.3,12.5), (-11.9,11.1)]
FRAME = metal("647c8c")
SMOKE = glass("203044")
VENT = "101d28"


def facade(m, wall, side, bays):
    width = wall.length
    pitch = width / bays
    # The projecting lift core has a broad uninterrupted middle.
    for floor in range(50):
        z = 20 + floor*2.96
        if m.detail or side in (0,6,7):
            wall.panel(width/2, z, width, .11, FRAME, .075)
        for i in range(bays):
            if side == 3 and 0 < i < bays-1:
                continue
            seed = (side*479 + i*43 + floor*73 + 19)**2 % 997
            occupied = seed < 164
            if not (occupied or m.detail or side == 7):
                continue
            color = ("35506a", "405c73", "334b61", "30465c")[seed % 4]
            pane = (warm(color) if seed % 3 else window(color)) if occupied else glass(color)
            s = (i+.5)*pitch
            wall.panel(s, z+.51, pitch-.32, 1.98, pane, .075)
            if m.detail:
                wall.panel(s, z+.51, .095, 1.98, SMOKE, .15)
    if m.detail:
        for i in range(1,bays):
            wall.panel(i*pitch, 0, .09, 177.8, FRAME, .085)
        for z in (4.6, 5, 8.7, 12.4, 16.1, 168, 172, 175):
            wall.panel(width/2, z, width, .13, FRAME, .09)
    if side in (0,6):
        for z in (15,169):
            wall.panel(width/2, z, 10.8, 4.2, VENT, .17)
            if m.detail:
                for j in range(9):
                    wall.panel(width/2, z+.25+j*.45, 10.6, .11, metal("354350"), .24)


def build(m):
    m.prism(SLAB, 0, 177.8, SMOKE, cap=False)
    for side, wall in enumerate(m.walls(SLAB)):
        bays = (4,2,0,6,0,2,4,10)[side]
        if bays:
            facade(m, wall, side, bays)
    m.prism(SLAB, 177.8, 178.1, FRAME, cap=False)
    m.cap(SLAB, 178.1, "899499", holes=[WELL])
    m.sides(WELL[::-1], 172.8, WELL[::-1], 178.1, VENT)
    m.cap(WELL, 172.8, "46545b")
    for y in (3.6,8.6):
        m.box(-7,y,172.8,6.8,4.3,2.8,FRAME,bottom=False)
        for x in (-8.6,-5.4):
            m.column(x,y,175.6,1.37,.42,metal("a1adb0"),12,cap=VENT)
            if m.detail:
                m.column(x,y,176.02,.34,.16,FRAME,8)

    # Low service wing behind the room block.
    wing = [(1.62,-3.69),(23.83,-3.69),(23.83,14.69),(21.24,14.69),
            (21.24,13.49),(.79,13.49),(.79,7.99),(1.62,7.99)]
    m.prism(wing,0,14.6,metal("46535e"),cap="83898a")
    for w in m.walls(wing)[:5]:
        for z in (1,5.6,10):
            w.panel(w.length/2,z,w.length-.22,2.9,SMOKE,.08)
    m.box(12,5,14.6,9,5,2,FRAME,bottom=False)

    # Church Street vestibule and bronze-edged canopy.
    front = m.wall(SLAB[7], SLAB[0])
    for j in range(6):
        s = 12.54+j*2.5
        front.panel(s,.18,2.32,3.93,warm("745945") if j in (1,4) else glass("496272"),.2)
        if m.detail:
            front.panel(s,.18,.12,3.93,FRAME,.28)
    front.box(18.79,4.24,16,3.1,.43,metal("a38c6c"),1.52)
    for s in (11.4,26.18):
        front.box(s,0,.28,.28,4.24,FRAME,2.82)
