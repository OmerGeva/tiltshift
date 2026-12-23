"""590 Madison Avenue. A granite wedge above a sawtooth winter garden."""
from art import glass, metal, warm, window, leaf, clear_glass

PLACE = dict(name="IBM Building", at=[-73.973, 40.76215], angle=-28.9,
             group="tower", detail=84, view=[1, 1, 96, 17.21, 52, 68],
             anchor=[2, 3, 185], replace=[[-3.4, -4.2, 7, 7]])

# Square up the survey planes against the street edges of the footprint.
CROWN = [(11.2,-24.8), (25.15,-24.8), (25.15,25.05), (-23.8,25.05), (-23.8,11.8)]
BASE = CROWN[:2] + [(25.15,9), (9,25.05)] + CROWN[3:]
STONE = metal("485853")
JOINT = metal("263632")
PANE = glass("588285")
FRAME = metal("a1b7b6")


def offices(m):
    m.prism(BASE, 0, 14, STONE, cap=False)
    for i, w in enumerate(m.walls(BASE)):
        if i == 4:
            continue
        length = w.length
        w.panel(length/2, .15, length, 6.7, glass("264848"))
        bays = round(length/3)
        for j in range(bays):
            s = length*(j+.5)/bays
            if i == 2 or j % 4 == 1:
                w.panel(s, .4, length/bays-.32, 5.85, warm("648380"), .1)
            w.box(j*length/bays, 0, .23, .36, 6.9, JOINT)
        for z in (7.8, 11.8):
            w.panel(length/2, z, length, 1.65, PANE)
        if i == 2:
            w.box(length/2, 4.2, 13, 3.3, .32, FRAME, 1.5)
            for s in (length/2-3, length/2+3):
                m.light(*w.xy(s, 1), 3.8, 6, "ffc982", False)

    m.cap([CROWN[2], BASE[3], BASE[2]], 14, JOINT)
    m.prism(CROWN, 14, 178.7, STONE, metal("939e99"))
    for side, w in enumerate(m.walls(CROWN)):
        n = round(w.length/2.08)
        step = w.length/n
        for floor in range(38):
            z = 15.45 + floor*4.16
            if side == 4 and floor == 0:
                continue
            w.panel(w.length/2, z, w.length, 1.76, PANE, .06)
            if m.detail:
                w.panel(w.length/2, z-.14, w.length, .14, JOINT, .06)
            for bay in range(n):
                key = (floor*137 + side*317 + bay*73 + floor*bay*7) % 997
                if (key*key + 17*bay) % 23 < 4:
                    tint = window("79979a") if key % 3 else warm("839895")
                    w.panel((bay+.5)*step, z+.08, step-.25, 1.57, tint, .14)
        if m.detail:
            for j in range(1,n):
                w.panel(j*step, 14, .105 if j%2 else .16, 164.7, JOINT, .21)
        # Recessed service band and the high granite lip around the roof.
        w.panel(w.length/2, 172, w.length-4, 5.6, JOINT)
        if m.detail:
            for j in range(7):
                w.panel(w.length/2, 172.3+j*.76, w.length-4, .29, STONE, .12)
        w.box(w.length/2, 178.7, w.length, .52, 5.4, STONE, -.26, FRAME)


def plant(m):
    ring = [(21.4,-6.3), (1.2,14.2), (-9.7,3.5), (.7,-7.2), (5.8,-2.3), (15.4,-12.1)]
    m.prism(ring, 178.7, 184.8, metal("63716d"), metal("b6bfba"))
    if m.detail:
        for w in m.walls(ring):
            for j in range(5):
                w.panel(w.length/2, 180+j*.72, w.length-.6, .36, JOINT, .08)
        for i in range(4):
            x,y = 3+i*3.55, 6-i*3.55
            m.column(x,y,184.8,1.67,.18,FRAME,12)
            m.column(x,y,184.98,1.38,.06,JOINT,12)


def garden(m):
    m.box(-28.45,-3.55,0,7,42.5,17.4,STONE,bottom=False)
    m.box(-24.4,14.75,0,1.1,5.9,17.4,STONE,bottom=False)
    left, front = -24.95, -36.05
    def back(x):
        return 11.8 - max(0,x+23.8)*36.6/35

    for a,b in [((left,front),(11.2,front)), ((11.2,front),CROWN[0]),
                ((left,-24.8),(left,front))]:
        w = m.wall(a,b)
        w.panel(w.length/2, 0, w.length, 15, clear_glass("7fabae"), 0)
        count = round(w.length/2.6)
        for j in range(count):
            w.box(w.length*j/count, 0, .15, .19, 15, JOINT)
        for z in (4, 8, 12, 14.8):
            w.box(w.length/2, z, w.length, .22, .2, JOINT)

    for i in range(7):
        a = left+i*36.15/7
        b = left+(i+1)*36.15/7
        high, low = (a,front,17.4), (b,front,15)
        end = (a,back(a),17.4)
        m.quad(high,low,(b,back(b),15),end,glass("80aaaf"))
        m.quad((a,front,15),high,end,(a,back(a),15),PANE)
        m.tri((a,front,15), low, high, PANE)
        m.beam(high,end,.14,FRAME,4)
        m.beam(high,low,.14,JOINT,4)
        if m.detail:
            for j in range(1,10):
                y = front+j*3.6
                if y < back(b):
                    m.beam((a,y,17.45),(b,y,15.05),.08,FRAME,4)
            x = a+2.5
            m.column(x,-30,0,1.65,.7,STONE,8)
            m.column(x,-30,.7,.22,4,metal("797650"),5)
            m.column(x,-30,3,1.65,6,leaf("789653"),7,.65)


def build(m):
    offices(m)
    plant(m)
    garden(m)
