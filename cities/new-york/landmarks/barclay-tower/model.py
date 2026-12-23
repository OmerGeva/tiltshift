"""Barclay Tower, with a glazed shoulder on each side of the high shaft."""
from art import ashlar, glass, metal, window, warm

PLACE = dict(name="Barclay Tower", at=[-74.00915, 40.71223], angle=-31,
             group="tower", detail=84, anchor=[1, 0, 203.6],
             view=[0, 0, 111, 17.32, 48, 9], replace=[[0, 0, 7, 7]])

STONE = ashlar("d9ceba")
TRIM = "eee5d3"
BLUE = glass("45617c")
BRONZE = metal("675344")
BASE = [(-22.6,-15.3),(-6,-15.3),(-6,-19.4),(1.5,-19.4),(1.5,-14.6),
        (22.6,-14.6),(22.6,-11.7),(23.8,-10.6),(23.8,8.5),(22.6,9.4),
        (22.6,14.7),(-22.6,14.7),(-22.6,9.4),(-24,8.5),(-24,-6),(-22.6,-7)]
LOW = [(-22.6,-7.1),(-6.4,-7.1),(-6.4,-10.3),(-5.5,-11.1),(1.5,-11.1)] + BASE[4:-1]
MID = [(-22.6,-7.1),(-6.4,-7.1),(-6.4,-10.3),(-5.5,-11.1),(7.9,-11.1),
       (8.9,-10.3),(9.7,-11.7),(15,-11.7),(16,-10.7),(17,-11.7),
       (22.6,-11.7),(23.8,-10.6),(23.8,7.7),(22.7,8.5),(17,8.5),
       (16.4,7.5),(15.5,8.5),(-13,8.5),(-13.7,7.5),(-15,8.5),
       (-22.7,8.5),(-24,7.5),(-24,1.6),(-23,0.6),(-24,-0.3),(-24,-6)]
HIGH = [(-13,-7.1)] + MID[1:6] + [(8.9,-7.1),(15.2,-7.1),(16.4,-6),
        (16.4,7.5),(15.5,8.5),(-13,8.5),(-13.7,7.5),(-13.7,-6)]
SCREEN = [(-11,-5.3),(13.4,-5.3),(14.5,-4.1),(14.5,5.6),
          (13.4,6.7),(-11,6.7),(-12,5.6),(-12,-4.1)]


def apartments(m, ring, z, top, levels, seed):
    m.prism(ring, z, top, STONE, cap=False if ring is HIGH else "958e83")
    step = (top-z)/levels
    for side, wall in enumerate(m.walls(ring)):
        length = wall.length
        if length < 2:
            wall.panel(length/2, z, length*.88, top-z-.35, BLUE, .09)
            continue
        count = max(1, round(length/3.05))
        pitch = length/count
        for bay in range(count):
            s = (bay+.5)*pitch
            width = pitch-.59
            if not m.detail:
                wall.panel(s, z+.4, width, top-z-.85, BLUE, .08)
            else:
                wall.panel(s, z+.12, width+.1, top-z-.4, "85909a", .07)
                wall.panel(s+pitch/2-.13, z, .23, top-z, TRIM, .1)
            for level in range(levels):
                r = (level*37 + bay*71 + side*29 + seed + bay*bay*17 + level*bay*13) % 103
                occupied = r < 19
                if not occupied and not m.detail:
                    continue
                color = window("587189") if occupied else BLUE
                bottom = z+level*step+.51
                wall.panel(s, bottom, width, step-.99, color, .16)
                if m.detail:
                    wall.panel(s, bottom-.14, width+.08, .14, TRIM, .2)
            if m.detail:
                wall.panel(s+.24*width, z+.23, .095, top-z-.5, metal("afbcc3"), .22)
        wall.panel(length/2, top-.36, length, .36, TRIM, .14)


def build(m):
    m.prism(BASE, 0, 6, STONE, cap="a19a92")
    m.prism(LOW, 6, 11, STONE, cap=False)
    front = m.wall((22.6,14.7),(-22.6,14.7))
    for i in range(6):
        s = 4.6+i*7.2
        front.panel(s, .15, 5.7, 9.75, BRONZE, .1)
        front.panel(s, .2, 5.35, 6.3, warm("756354") if i in (2,3) else BLUE, .2)
        if m.detail:
            front.box(s-3.5, 0, 1, .44, 10.4, TRIM, .12)
            for j in range(-2,3):
                front.panel(s+j, .2, .12, 6.3, BRONZE, .3)
                for sign in (-1,1):
                    m.beam(front.pt(s+j-.5*sign,6.8,.24), front.pt(s+j+.5*sign,9.7,.24),
                           .085, metal("aa8960"))
    front.box(22.6, 10.45, 46, .85, .55, TRIM, .22)
    apartments(m, LOW, 11, 27.5, 5, 13)
    apartments(m, MID, 27.5, 169.5, 45, 27)
    apartments(m, HIGH, 169.5, 188.4, 6, 41)
    m.prism(HIGH, 188.4, 194.4, STONE, cap="aaa69a")
    for wall in m.walls(HIGH):
        if m.detail and wall.length > 4:
            for i in range(round(wall.length/3)):
                wall.box((i+.5)*wall.length/round(wall.length/3), 186, .34, .46, 8.7, TRIM, .14)
    # Open metal tracery between the rooftop service blades.
    m.box(1.2,.7,194.4,21,8,5.1,metal("7c8589"))
    for wall in m.walls(SCREEN):
        n = max(1,round(wall.length/3))
        w = wall.length/n
        wall.box(wall.length/2,194.4,wall.length,.4,2.5,STONE)
        wall.box(wall.length/2,203.2,wall.length,.36,.4,TRIM)
        for i in range(n):
            wall.box(i*w,196.9,.28,.32,6.3,metal("576267"))
            if m.detail:
                for j in range(2):
                    z = 196.9+3.15*j
                    for a,b in [(i,i+1),(i+1,i)]:
                        m.beam(wall.pt(a*w,z),wall.pt(b*w,z+3.15),.15,metal("607376"))
    for x in (-8,-2,4,10):
        m.box(x,.7,194.4,.68,12.6,9.2,TRIM)
