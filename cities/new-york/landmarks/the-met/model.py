"""The Met. Local +X runs uptown and +Y into the park."""
from math import pi, cos, sin
from art import ashlar, glass, metal, washed, warm, water, spray, pavers, lit, window

PLACE = dict(name="The Metropolitan Museum of Art", at=[-73.963495, 40.779464],
             angle=61, group="museum", view=[0, -37, 10, 17.19, 33, -72],
             anchor=[0, -53, 32], detail=128, replace=[[0, 0, 170, 106]],
             clear=[[0, -89, 298, 39], [0, 0, 282, 112], [0, 74, 55, 39]])

STONE = ashlar("ddc8ab")
TRIM = "fff0d3"
SHADE = "ae9177"
LIME = washed("f4dfbe")
ROOF = metal("a69683")
ZINC = metal("658180")
SKY = glass("527984")
DARK = "423c38"
PANE = warm("47606a")
RED = "c72f38"


def build(m):
    def box(x, y, z, w, d, h, color):
        m.box(x, y, z, w, d, h, color, bottom=False)

    def block(x, y, w, d, h, color=STONE):
        box(x, y, -6, w, d, h+5, color)
        box(x, y, h-1, w+.9, d+.9, 1, TRIM)
        box(x, y, h, w-1, d-1, .25, ROOF)
        if m.detail:
            box(x, y, h-1.65, w+.35, d+.35, .4, SHADE)

    def lantern(x, y, z, w, d, rise=2.5):
        # Hipped roof lights with narrow standing ribs.
        box(x, y, z, w+.6, d+.6, .65, ZINC)
        z += .65
        foot = [(x+i*w/2, y+j*d/2, z) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
        top = [(u+(x-u)*.34, v+(y-v)*.58, z+rise) for u,v,_ in foot]
        copper = metal("587f78") if y < -50 or w == 33 else metal("7c8884")
        for k in range(4):
            m.quad(foot[k-1], foot[k], top[k], top[k-1], SKY if y == 56 else copper)
        m.quad(*top, warm("927e60") if y < -50 or w == 33 else glass("72989f"))
        if m.detail:
            for i in range(-int(w/6), int(w/6)+1):
                m.wire((x+i*1.716,y-d*.21,z+rise+.07),
                       (x+i*1.716,y+d*.21,z+rise+.07),.105,"475b57")
                for sign in (-1,1):
                    m.wire((x+i*2.6, y+sign*d/2, z+.05),
                           (x+i*1.716, y+sign*d*.21, z+rise+.05), .09, "485e5c")

    # Central spine, crossing and galleries around the original building.
    block(0, 5.5, 178, 103, 16)
    block(0, -9, 42, 74, 23)
    block(0, 36, 113, 36, 20)
    lantern(0, -10, 23.25, 33, 53, 5)
    for x in (-36, 0, 36):
        lantern(x, 38, 20.25, 30, 21, 3)
    # Service courts with brick monitor roofs and louvred plant.
    if m.detail:
        for sign in (-1, 1):
            for j in range(4):
                x, y = 33*sign, -36+j*15
                box(x,y,16.25,19,12,2,"ad8063")
                box(x,y,18.25,19.6,12.6,.4,TRIM)
                box(x,y,18.65,17,10,.4,ZINC)
                if (j+sign) % 3:
                    lantern(x,y,19.05,15,8,1.2)
                    continue
                for u in (-5,0,5):
                    box(x+u,y,19.05,3.8,8,.8,ROOF)
                    for v in (-2,2):
                        m.column(x+u,y+v,19.85,1.35,.22,"606563",8)
            for x in (71,81):
                for y in (24,37,50):
                    box(sign*x,y,16.25,8,10,1,ZINC)
                    box(sign*x,y,17.25,6,8,.3,SKY)
    # Faceted park overlook.
    ring = [(-29,54),(28,54),(28,77),(5,100),(-6,100),(-29,77)]
    m.prism(ring, -6, 15, ashlar("ccb396"), cap=ZINC)
    for a,b in zip(ring[1:], ring[2:]):
        wall = m.wall(a,b)
        wall.panel(wall.length/2, 5, wall.length, 8.5, SKY)
        if m.detail:
            wall.row(round(wall.length/2), 5, 8.5, .23, TRIM, out=.16)
    lantern(0, 68, 15, 35, 16)

    for side in (-1, 1):
        block(118*side, -16.5, 58, 59, 15)
        block(116*side, 23.5, 54, 21, 18)
        block(116*side, 57, 52, 46, 14)
        for x in (55, 76):
            block(side*x, -12, 20, 63, 19)
            for y in (-32,-12,8):
                lantern(side*x, y, 19.25, 15, 15)
        for x in (101,118,135):
            lantern(side*x, -17, 15.25, 13, 47)
        if side < 0:
            # Broad inclined glazing to the south.
            m.quad((-142,35,14.3),(-91,35,14.3),(-91,79,22),(-142,79,22),SKY)
            box(-116.5,79,14.25,51,1,7.8,ZINC)
            for x in (-142,-91):
                m.tri((x,35,14.3),(x,79,14.3),(x,79,22),ZINC)
            if m.detail:
                for x in range(-141,-91,3):
                    m.wire((x,35,14.4),(x,79,22.1),.15,TRIM)
        else:
            # The north glass court looks into Central Park.
            lantern(116, 56, 14.25, 48, 41, 6)
            box(116,80.1,1,49,.5,12,SKY)
            if m.detail:
                for x in range(92,142,3):
                    box(x,80.5,1,.24,.5,12,TRIM)
        if m.detail:
            # Roof terraces, capped parapets and planted borders.
            x = 116*side
            box(x,23.5,18.25,51,18,.2,"d2ba98")
            for v in (16,31):
                box(x,v,18.45,49,1.5,.8,TRIM)
                for u in range(-22,23,4):
                    box(x+u,v,19.25,3.85,1.4,1+(u%3)*.16,"61814e")
            for u in (-18,-9,0,9,18):
                box(x+u,23,18.45,4,4,1.2,STONE)
                box(x+u,23,19.65,4.5,4.5,.4,ZINC)
            rear = m.wall((88*side,57),(32*side,57))
            rear.row(9,4,9,4,PANE,out=.1*side)
            rear.row(9,8, .4,4,TRIM,out=.19*side)
        # Fifth Avenue galleries and projecting end pavilions.
        block(62*side, -60.5, 54, 29, 18)
        block(121*side, -67.5, 64, 43, 21)
        lantern(121*side,-66,21.25,54,30)
        lantern(62*side,-60,18.25,46,19)
        for cx,y,n,h in ((62,-75,9,18),(121,-89,11,21)):
            wall = m.wall((cx*side-32,y),(cx*side+32,y))
            box(cx*side,y-.35,0,n*5.6,1,4.1,SHADE)
            box(cx*side,y-.6,4.1,n*5.6,1.4,.5,TRIM)
            for i in range(n):
                dx = (i-n//2)*5.6
                x = cx*side+dx
                wall.panel(32+dx,5.3,2.9,h-9,DARK)
                if m.detail:
                    wall.panel(32+dx,5.6,2.4,h-9.6,window("57717a"),.12)
                    box(x,y-.35,9.3,3,.9,.45,TRIM)
                    box(x,y-.35,h-3.9,3.6,1,.45,LIME)
                    box(x+2.8,y-.32,4.6,1.1,.8,h-6.5,LIME)
                    wall.panel(32+dx,1.2,2.25,2,DARK,.92)
            for sign in (-1,1):
                x = cx*side+sign*n*2.8
                box(x,y-.65,0,2.2,1.6,h-1,STONE)
                box(x,y-.65,h-1,2.8,2,1.1,TRIM)
                m.light(x,y-2,5,10,"ffcd88")
        if m.detail:
            flank = m.wall((153*side,-89),(153*side,-46))
            flank.row(7,5,11,3,PANE,out=.12*side)

    block(0,-60.5,70,31,26.8,LIME)
    for x in (-21,0,21):
        lantern(x,-59,27.05,17,22,3)
    # Great Hall portico. Recessed fanlights, radial muntins, projecting cornice.
    box(0,-76.75,4.7,70,1.5,15.8,LIME)
    front = m.wall((-35,-77.5),(35,-77.5))
    box(0,-78,0,70,5,4.7,STONE)
    box(0,-77.6,20.5,71,5.6,2.8,LIME)
    box(0,-77.6,23.3,72,6.4,.8,TRIM)
    box(0,-77,24.1,70,5,2.6,STONE)
    for x in (-16,0,16):
        m.light(x,-80,10,9,"ffcb85")
        front.arch(35+x,4.7,11.8,14.7,TRIM,.12)
        front.arch(35+x,4.7,10.5,13.9,DARK,.24)
        front.arch(35+x,9,9,8.75,PANE,.36)
        box(x,-78.2,8.6,11,1.5,.55,TRIM)
        for u in (-3,0,3):
            box(x+u,-77.9,4.7,2.45,.85,3.8,warm("956138"))
        if m.detail:
            for i in range(1,10):
                t = pi*i/10
                m.beam((x,-78.05,13.25),(x+4.55*cos(t),-78.05,13.25+4.55*sin(t)),.11,DARK,4)
            for u in (-3,-1,1,3):
                box(x+u,-78.0,9,.2,.26,4.25,DARK)
            box(x,-78.1,13.15,10,.45,.3,DARK)
            box(x,-78.4,18.45,1.45,2,1.6,TRIM)
            box(x,-79.6,24.7,12,.4,1.4,ZINC)
    for x in (-24,-8,8,24):
        box(x,-78.6,24.1,6.8,5,3.7,LIME)
        for u in (-1.55,1.55):
            a = x+u
            box(a,-79,4.7,2.75,2.75,1.5,TRIM)
            m.column(a,-79,6.2,1.06,12.9,LIME,12 if m.detail else 6,.88,False)
            m.column(a,-79,19.1,.9,1.4,TRIM,8,1.55,False)
            if m.detail:
                for z,r in ((6.2,1.28),(18.8,1.06),(20.2,1.6)):
                    m.column(a,-79,z,r,.33,TRIM,12)
                box(a,-78.6,27.8,2.7,4,1.3,STONE)
        m.light(x,-81,6,14,"ffd598")
    for x in (-30,30):
        front.arch(x+35,5,6,14,SHADE)
        box(x,-78.3,7,5.3,.55,13,RED)
        if m.detail:
            box(x,-78.3,20,6,.85,.32,DARK)
    if m.detail:
        for x in range(-34,35,2):
            box(x,-81,22.8,.8,.75,.6,TRIM)
    # Stone stairs and landings.
    count = 16 if m.detail else 6
    for i in range(count):
        y = -99+i*18.5/count
        z = 1.75+(i+1)*2.95/count
        m.quad((-25,y,z-2.95/count),(25,y,z-2.95/count),(25,y,z),(-25,y,z),SHADE)
        m.quad((-25,y,z),(25,y,z),(25,y+18.5/count,z),(-25,y+18.5/count,z),TRIM)
    box(0,-98.9,-2,50,.2,3.75,STONE)
    for side in (-1,1):
        for j in range(4):
            box(side*25.5,-96.75+j*4.625,-2,1.6,4.625,5.1+j*.76,STONE)
        if m.detail:
            for x in (6,17):
                m.wire((side*x,-99,2.9),(side*x,-80.5,5.8),.09,DARK)
                for i in range(5):
                    m.wire((side*x,-98+i*4,2+i*.63),(side*x,-98+i*4,3.05+i*.63),.08,DARK)
    with m.drape():
        box(0,-91,-.35,306,31,.5,pavers("d4c6b7"))
        for side in (-1,1):
            x = 45*side
            box(x,-91,.15,16,16,.55,"776f67")
            box(x,-91,.7,14.9,14.9,.08,water("469695"))
            for j in range(12 if m.detail else 4):
                t = j*pi/(6 if m.detail else 2)
                m.column(x+4*cos(t),-91+4*sin(t),.8,.47,2.8,spray("d5ffff"),5,.09)
            m.light(x,-91,2,10,"7bedea")
            for a in (62,71,80,94,104,114,124,134,144):
                for y in ([-82,-91,-100] if a<90 else [-95,-103]):
                    m.tree(side*a,y,.15,8+a%3,"London planetree")
            for a in (29,54):
                for y in (-101,-82):
                    m.column(side*a,y,.15,.15,4.3,DARK,6)
                    m.column(side*a,y,4.45,.43,.85,lit("ffdfa1"),6,.29)
                    m.light(side*a,y,4.7,9,"ffcf8e",True)
            for a in (58,67,76,85):
                m.column(side*a,-95,.15,.12,3.2,DARK,5)
                m.column(side*a,-95,3.35,3.25,1.05,RED,8,.15)
                m.light(side*a,-95,2.7,6,"ffca89",True)
