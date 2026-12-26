"""Le Gendarme, former Ninth Precinct station. Charles Street is local south."""
from art import ashlar, brick, glass, metal, window, warm

PLACE = dict(name="135 Charles Street", at=[-74.007824, 40.734357], angle=10.4,
             group="building", detail=65, replace=[[0, 0, 5, 5]],
             view=[0, -3, 12, 19.82, 51, 2], anchor=[0, 0, 25])

BUFF = brick("e2cfa8")
BASE = ashlar("b4ab98")
STONE = "d1bea0"
TRIM = "f4e4c7"
SHADOW = "8e7e69"
FRAME = metal("39312d")
SLATE = "827f76"
PALE = "deddd1"
BLUE = glass("426078")
GOLD = window("90765d")
AMBER = warm("91674b")


def build(m):
    # Separate roof elevations, with the low east light court left open above 9.5 m.
    plan = [(-11.65,-9.5), (-4.12,-9.5), (-4.12,-7.5), (4.15,-7.5),
            (4.15,-8.9), (11.65,-8.9), (11.65,.7), (4.8,.7), (4.8,4),
            (11.65,4), (11.65,10.1), (-11.65,10.1), (-11.65,2),
            (-9.2,2), (-9.2,-.85), (-11.65,-.85)]
    m.prism(plan, 0, 7.7, BASE)
    m.prism(plan, 7.7, 20.7, BUFF, cap=SLATE)
    m.box(8.225, 2.35, 0, 6.85, 3.3, 9.5, BASE, top=SLATE)
    rear = [(-11.65,2), (4.8,2), (4.8,4), (11.65,4), (11.65,10.1), (-11.65,10.1)]
    m.prism(rear, 20.7, 21.4, BUFF, cap=PALE)
    pent = [(-9.2,-.85), (4.8,-.85), (4.8,6.6), (-1.1,6.6),
            (-1.1,4.8), (-4.7,4.8), (-4.7,2), (-9.2,2)]
    m.prism(pent, 21.4, 24.8, "cabea6", cap=PALE)
    m.box(-2.2, .575, 20.7, 14, 2.85, .7, STONE)
    for x, y, w, d in [(-7.885,-5.175,7.53,8.65), (7.9,-4.1,7.5,9.6),
                        (.015,-2.3,8.27,2.9)]:
        m.box(x,y,20.7,w,d,1.1,BUFF,top=SLATE)
    for x,y in [(-7.9,-9.5), (7.9,-8.9), (0,-7.5)]:
        tower = x != 0
        width = 7.5 if tower else 8.25
        wall = m.wall((x-5,y),(x+5,y))
        for z,h,out,c in [(1.65,.22,.22,STONE),(7.45,.38,.24,TRIM),
                          (17,.2,.23,SHADOW),(17.2,.31,.34,TRIM),
                          (20.02,.36,.32,SHADOW),(20.38,.32,.52,TRIM)]:
            wall.box(5,z,width+out,out,h,c,out*.46)
        if m.detail:
            for j in range(14):
                wall.box(5+width*((j+.5)/14-.5),19.87,.19,.42,.42,STONE,.19)
            for j in range(11):
                wall.panel(5,2+j*.48,width,.034,SHADOW,.025)
        if tower:
            wall.box(5,21.8,width,.21,.44,STONE)
            wall.box(5,22.24,width+.12,.35,.12,TRIM)
        offsets = [-1.06,1.06] if tower else [-2.6,0,2.6]
        for i,dx in enumerate(offsets):
            s = 5+dx
            for floor,(z,h) in enumerate([(.33,1.04),(2.6,3.84),(8.5,2.73),
                                           (13.2,3.05),(17.69,1.92)]):
                if not tower and floor in (0,1,4):
                    continue
                arch = floor == (4 if tower else 3)
                width_pane = 1.48 if tower else 1.55
                tint = [BLUE,BLUE,GOLD,BLUE,AMBER,BLUE,BLUE][(i*3+floor+round(x))%7]
                if arch:
                    for radius,t,c in [(.37,.06,STONE),(.25,.1,TRIM),(.14,.14,SHADOW),
                                       (.075,.17,FRAME),(0,.2,tint)]:
                        wall.arch(s,z,width_pane+2*radius,h+radius,c,t,10)
                else:
                    wall.panel(s,z-.09,width_pane+.21,h+.18,FRAME,.06)
                    wall.panel(s,z,width_pane,h,tint,.1)
                if m.detail:
                    wall.box(s,z-.19,width_pane+.45,.41,.15,TRIM,.15)
                    wall.panel(s,z+h*.58,width_pane,.085,FRAME,.24)
                    if floor == 1:
                        wall.panel(s,z,width_pane*.046,h,FRAME,.18)
                    if not arch:
                        wall.box(s,z+h+.1,width_pane+.38,.27,.15,STONE,.1)
            if m.detail and not tower:
                for side in [-1,1]:
                    m.column(x+dx+side*1.09,y-.16,12.9,.13,2.65,STONE,8)
                    wall.box(s+side*1.09,15.44,.43,.45,.19,TRIM,.16)
        if tower:
            for z in [12.18,16.77]:
                m.beam((x,y-.02,z),(x,y-.14,z),.42,TRIM,12)
                m.beam((x,y-.15,z),(x,y-.2,z),.29,"884d37",12)
            wall.box(5,16.25,4.3,.42,.2,TRIM,.17)

    # Raised entrance and columned portico.
    for j in range(10):
        m.box(0,-11.6+j*.31,0,5.8,.31,(j+1)*.2,BASE,top=STONE)
    m.box(0,-8,0,5.8,1,2,BASE)
    m.box(0,-7.65,2,3.65,.26,4.95,FRAME)
    for side in [-1,1]:
        m.box(side*.79,-7.81,2.4,1.36,.07,3.84,AMBER)
        m.column(side*2.51,-9.37,1.98,.43,4.84,STONE,12,.36)
        for z in [2,6.45]:
            m.box(side*2.51,-9.37,z,1.05,1.05,.39,TRIM)
        m.beam((side*2.68,-11.68,1.12),(side*2.68,-8.62,3.02),.06,FRAME)
        for j in range(4):
            m.column(side*2.68,-11.6+j*.93,.2+j*.6,.052,.96,FRAME,6)
    m.box(0,-8.8,6.8,6.25,2.59,.73,STONE)
    m.box(0,-8.8,7.53,6.65,2.94,.24,TRIM)
    m.dome(0,-8.35,5.54,1.94,1.12,"ebe3d3",16,5)
    m.column(0,-8.35,5.34,1.94,.2,SHADOW,16)
    if m.detail:
        for j in range(13):
            m.box((j-6)*.48,-10,7.77,.16,.22,.64,STONE)
        m.box(0,-10,8.41,6.15,.32,.14,TRIM)
        m.light(0,-9.9,4,5,"ffc57c")

    for k,(a,b,n) in enumerate([((11.65,10.1),(-11.65,10.1),10),
                                ((-11.65,-.85),(-11.65,-9.5),3),
                                ((11.65,-8.9),(11.65,.7),3),
                                ((-11.65,10.1),(-11.65,2),3),
                                ((11.65,4),(11.65,10.1),2)]):
        wall = m.wall(a,b)
        for f in range(6):
            for i in range(n):
                s = (i+.5)*wall.length/n
                z = 1.08+3.35*f
                tint = GOLD if (i*5+f*3+k)%9 in (1,4) else BLUE
                wall.panel(s,z,1.27,2.03,tint,.06)
                if m.detail:
                    wall.panel(s,z+1,1.27,.08,FRAME,.1)
                    wall.box(s,z-.14,1.55,.24,.13,STONE,.09)
    back = m.wall((4.8,6.6),(-1.1,6.6))
    for s in (1, 2.95, 4.9):
        back.panel(s,22,1.4,2,GOLD if s==1 else BLUE)
    for i in range(6):
        m.box(-7.9+2.15*i,-.89,22,1.49,.1,2.01,GOLD if i==2 else BLUE)
    if m.detail:
        for x,y,w,d in [(-7.8,-4.9,5.9,6.2),(-7.6,6,6,6)]:
            z = 21.8 if y<0 else 21.4
            m.box(x,y,z,w,d,.07,"a78668")
            for side in [-1,1]:
                m.box(x+side*(w/2-.34),y,z+.07,.58,d-.5,.46,"705344",top="596c39")
        for x,y,w,d in [(0,10,23.3,.2), (-11.55,6,.2,8), (11.55,7,.2,6),
                        (8.25,4.1,6.8,.2), (-11.55,-5.1,.2,8.4), (11.55,-4,.2,9.2)]:
            m.box(x,y,21.4 if y>0 else 21.8,w,d,.42,STONE,top=TRIM)
        for x,y in [(6,-6),(8.7,-5.6),(-3,-3)]:
            m.box(x,y,21.8,1.55,1.26,.65,"a4a39b",top=PALE)
            m.column(x,y,22.45,.43,.1,FRAME,10)
