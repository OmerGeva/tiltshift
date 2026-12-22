"""Jersey City. The Central Railroad of New Jersey's riverfront terminal."""
from math import sin, cos, tau
from art import (rectangle, metal, brick, glass, warm, lit, washed, shingle,
                 standing_seam, pavement)
from details import hip, lamp, bench

PLACE = dict(name="Jersey Central Terminal",
             at=[-74.03489488,40.70722515], angle=-9.15, order=17,
             group="station", anchor=[0,.8,47.6], detail=174,
             view=[-3,0,16,18.46,66,-66], frame=566,
             replace=[[-174,-12,224,119]],clear=[[-147,-11,310,119]])

BRICK = brick("b5573b")
SUN = brick("c56948")
BROWN = brick("783827")
STONE = "d79268"
SHADOW = "653a36"
SLATE = shingle("546473")
COPPER = metal("54716c")
ZINC = standing_seam("717f82")
WINDOW = glass("304750")
GLOW = warm("4b6669")
BAR = metal("233f42")
RIM = metal("89a296")
FRAME = metal("755949")


def arch(w, s, z, width, h, detail, bright=False):
    # Keep the deep arch and sill legible even on the small model.
    w.arch(s,z-.09,width+.36,h+.39,BROWN,.067,8)
    w.arch(s,z,width,h,GLOW if bright else WINDOW,.112,8)
    w.box(s,z-.17,width+.42,.26,.2,STONE,.133)
    if detail:
        w.panel(s,z,.103,h,BAR,.191)
        w.panel(s,z+h-width/2-.13,width,.134,BAR,.193)
        if width>2:
            for i in (-1,1):
                w.panel(s+i*width*.24,z,.091,h-width/2,BAR,.196)


def dormer(m, x, y, width, z, height, sign=1):
    # A projecting window and a short hipped cap set into the long roof.
    m.box(x-sign*1.22,y,z,2.44,width,height,COPPER,bottom=False)
    wall = m.wall((x,y-sign*width/2),(x,y+sign*width/2))
    for i in range(2):
        wall.panel(width*(.26+.48*i),z+.27,width*.37,height-.51,GLOW,.09)
    hip(m,x-sign*1.22,y,z+height,2.93,width+.36,width*.64,SLATE,.34)


def wings(m):
    for sign in (-1,1):
        y = 17.51*sign
        m.box(-.84,y,-.92,11.13,15.2,11.51,BRICK)
        hip(m,-.84,y,10.59,11.57,15.74,5.91,SLATE,14.23)
        w = m.wall((4.725,y-7.6),(4.725,y+7.6))
        w.box(7.6,10.29,15.6,.48,.31,COPPER,.162)
        for i in range(4):
            s = 1.99+i*3.74
            arch(w,s,.68,2.24,4.43,m.detail,i%2==0)
            arch(w,s,6.48,1.83,2.91,m.detail,True)
            if m.detail:
                w.box(s-1.84,.21,.32,.43,9.89,SUN,.047)
            if i<3:
                dormer(m,4.28,y+(i-1)*4.18,3.13,10.48,2.65)
                if m.detail:
                    dormer(m,-5.91,y+(i-1)*4.18,3.13,10.48,2.65,-1)
        y = sign*28.57
        m.box(-1.22,y,-.94,12.89,7.79,11.55,SUN)
        hip(m,-1.22,y,10.61,13.51,8.57,8.55,SLATE,4.86)
        m.box(-.4,y,16.78,3.11,2.71,3.62,COPPER,top=RIM)
        m.beam((-2.41,y,20.4),(1.72,y,20.4),.15,BAR)
        for x in (-2.09,1.36):
            m.column(x,y,20.33,.122,1.16,RIM,6,.063)
        w = m.wall((5.225,y-3.895),(5.225,y+3.895))
        arch(w,3.895,.24,4.47,5.27,m.detail,True)
        for s in (2.4,5.39):
            arch(w,s,6.63,1.88,2.82,m.detail)
        dormer(m,5.02,y,2.41,10.56,3.53)
        flank = m.wall((-1.22+6.445*sign,y+sign*3.895),
                       (-1.22-6.445*sign,y+sign*3.895))
        for i in range(3):
            arch(flank,2.43+i*4.04,.81,2.36,4,m.detail)
            arch(flank,2.43+i*4.04,6.61,1.88,2.78,m.detail,True)


def clocktower(m):
    m.box(-1.46,0,-1,13.17,19.89,15.81,SUN)
    hip(m,-1.46,0,14.81,14.09,20.36,10.38,SLATE,4.4)
    m.box(1.29,0,-.92,8.38,7.16,24.94,BRICK)
    hip(m,1.29,0,24.02,8.91,7.42,4.72,SLATE,.61)
    # Brick pediment faces the old ferry slips.
    m.tri((5.62,-3.51,23.93),(5.62,3.51,23.93),(5.62,0,28.32),BRICK)
    for sign in (-1,1):
        m.beam((5.7,sign*3.83,23.97),(5.7,0,28.55),.154,COPPER,5)
        wing = m.wall((5.125,sign*6.73-3.16),(5.125,sign*6.73+3.16))
        arch(wing,3.16,.36,4.49,5.65,m.detail,True)
        for i in range(2):
            arch(wing,1.83+i*2.66,6.81,1.77,2.84,m.detail)
        for i in range(3):
            arch(wing,1.33+i*1.84,11.14,1.07,2.82,m.detail,True)
        wing.box(3.16,14.39,6.44,.52,.45,COPPER,.14)
        wing.box(3.16,10.27,6.44,.39,.17,STONE,.123)
    front = m.wall((5.48,-3.58),(5.48,3.58))
    front.clock(3.58,20.1,2.44,.4,washed("ffedc5"),"433b38",10,9)
    for i in range(3):
        s = 1.58+2*i
        arch(front,s,11.94,1.27,3.22,m.detail,True)
        front.arch(s,7.61,1.53,2.62,SUN,.1,7)
        front.panel(s,.42,1.83,4.32,GLOW,.09)
        front.panel(s,.42,.127,4.32,COPPER,.18)
    for s in (.06,7.1):
        front.box(s,.31,.47,.53,23.89,SUN,.16)
    for z in (5.17,10.83,16.09,23.66):
        front.box(3.58,z,7.51,.43,.32,STONE,.16)
    m.box(6.53,0,5,2.97,6.3,.41,COPPER,top=RIM)
    for y in (-2.8,2.8):
        m.column(7.71,y,.26,.134,4.75,BAR,6)
        m.light(8.12,y,4.44,8.35,"ffb46b",True)
    # Open two-tier lantern. The roof returns reach 42.1 m at the tip.
    m.lathe(0,0,[(2.43,24.13),(2.29,27.21),(1.92,28.19),
                 (1.9,29.18),(2.42,29.21),(2.01,29.61)],COPPER,8)
    m.column(0,0,29.57,1.21,2.57,GLOW,8)
    for i in range(8):
        a = i*tau/8
        m.column(1.7*cos(a),1.7*sin(a),29.53,.176,2.65,COPPER,6)
    m.lathe(0,0,[(1.85,32.16),(2.34,32.25),(2.14,32.66),
                 (1.79,33.07),(.64,38.16),(.84,38.39)],ZINC,8)
    m.column(0,0,38.39,.56,1.53,GLOW,8)
    m.column(0,0,39.92,.93,1.36,COPPER,8,.05)
    m.column(0,0,41.28,.069,.82,BAR,6)
    m.column(0,0,42,.112,.1,lit("ffdf9f"),6)


def waiting_room(m):
    # High center aisle, lower side offices and the cross-platform concourse.
    m.box(-21.52,0,-.84,30.09,43.8,10.24,BRICK,top=ZINC)
    m.box(-20.94,0,9.37,29.5,21.51,5.63,SUN)
    hip(m,-20.94,0,15,30.22,22.11,6.72,SLATE,29.98)
    m.box(-20.67,0,21.43,27.41,1.39,.79,COPPER)
    for sign in (-1,1):
        wall = m.wall((-21.52+sign*15,21.9*sign),(-21.52-sign*15,21.9*sign))
        for j in range(6):
            arch(wall,2.55+5*j,.62,3.81,6.76,m.detail,j%3!=0)
        for x in (-30.31,-23.44,-16.57,-9.7):
            m.box(x,sign*9.82,14.85,3.11,3.53,1.97,BRICK)
            hip(m,x,sign*9.82,16.82,3.41,3.78,2.47,SLATE,.4)
    m.box(-44.21,-10.1,-1.1,17.91,111.12,10.32,BRICK)
    hip(m,-44.21,-10.1,9.22,18.33,111.75,2.72,ZINC,108.81)
    for sign in (-1,1):
        w = m.wall((-44.21+sign*8.955,-10.1+55.56*sign),
                   (-44.21-sign*8.955,-10.1+55.56*sign))
        for s in (3.45,8.96,14.47):
            arch(w,s,1,3.72,6.87,m.detail,True)
    east = m.wall((-35.255,-65.66),(-35.255,45.46))
    for i in range(17):
        arch(east,3.68+i*6.44,.6,5.48,6.81,m.detail,i%3==0)


def sheds(m):
    # Ten platform runs. Keep the eastern framing open and give the west
    # end less roof over the shortened southern platforms.
    for i in range(10):
        y = -65.69+11.78*i
        end = -259.5 if i<2 else -301.39
        start = (-128,-161,-184,-167,-140,-195,-192,-161,-153,-119)[i]
        deck = rectangle((end-53)/2,y,-53-end,11.66)
        m.prism(deck,-1,.43,"7c7a6f",cap="938b7a")
        for sign in (-1,1):
            m.box((end-53)/2,y+sign*3.88,.43,-53-end,.34,.12,FRAME)
            m.box((end-53)/2,y+sign*2.56,.43,-53-end,.34,.12,FRAME)
            m.box((end-53)/2,y+sign*5.59,4.69,-53-end,.31,.49,FRAME)
        length = start-end
        hip(m,end+.5*length,y,4.97,length,11.51,1.68,"7d8377",length-.48)
        step = 11.32 if m.detail else 22.64
        for j in range(round((-53-end)/step)):
            x = end+step*.48+j*step
            m.box(x,y,.44,.35,.41,5.81,FRAME)
            for sign in (-1,1):
                m.beam((x,y,6.4),(x,y+sign*5.67,4.88),.175,FRAME,4)
        if m.detail:
            for k in range(7):
                x = start+2.2+8.32*k
                if x < -56:
                    m.tree(x,y+1.71,.49,4.87+(i*7+k*3)%9*.44,"oak")


def build(m):
    sheds(m)
    waiting_room(m)
    wings(m)
    clocktower(m)
    # The river edge follows the municipal hydrographic line here. The
    # grouped fenders suggest the former slips without modeling ferry traffic.
    with m.drape():
        m.cap([(-35,-68),(-30.7,-68),(-30.7,-38.7),(5.12,-38.7),
               (5.12,-48),(35.4,-48),(35.15,45),(-35,45)],.195,pavement("cfa890"))
        m.cap([(21.3,-48),(27.4,-48),(27.4,45),(21.3,45)],.227,pavement("ddc6ab"))
        m.cap([(-34.8,40.92),(12,40.92),(12,77.5),(-56.21,78.88),
               (-56.21,74.32),(6.4,72.41),(6.4,45.26),(-34.8,45.26)],
              .17,pavement("c8bfb0"))
    m.box(35.13,-1.48,-2.98,1.06,93.21,3.39,FRAME,top="d5c7b4")
    for j in range(5):
        y = (j-2)*17.46
        for k in range(5 if m.detail else 3):
            x = 36.8+5.16*k
            m.column(x,y,-3.68,.41,3.58+.36*((j+k)%3),FRAME,7)
            if m.detail:
                m.column(x-.27,y+1.12,-3.68,.37,3.71+.25*(j%2),FRAME,7)
        if m.detail:
            for y0 in (y-2.17,y+2.17):
                m.column(34.78,y0,.36,.22,.42,BAR,7)
                m.column(34.78,y0,.78,.28,.13,BAR,7)
    for i in range(10):
        m.box(34.48,-43.1+i*9.13,.46,.113,8.96,.111,BAR)
        for j in (-1,1):
            m.box(34.48,-43.1+i*9.13+j*4.49,.08,.138,.138,1.14,BAR)
        m.box(34.48,-43.1+i*9.13,1.13,.113,8.96,.122,BAR)
    for s in (-1,1):
        for y in (10.69,21.67,32.81):
            if m.detail:
                lamp(m,11.64,y*s,.22,4.33,BAR)
                bench(m,10.06,y*s-1.93,.22,2.38,1.571)
            m.light(5.87,y*s,4.03,7.29,"ffad66")
