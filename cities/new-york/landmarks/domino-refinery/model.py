"""The 1880s refinery walls, central stack and new glazed barrel vault."""
from math import pi, sin, cos
from art import (brick, glass, warm, glow, metal, washed, curtain, rectangle,
                 curved_glass, standing_seam, lit)

PLACE = dict(name="The Refinery at Domino", group="landmark", order=9,
             at=[-73.96731172,40.71443435],angle=-18.85,
             anchor=[-8,0,54],view=[-3,0,29,18.12,58,111],
             detail=84,frame=600,replace=[[0,0,13,16]])
CLAY = brick("b56241")
SUN = brick("cd7750")
SILL = "e1a179"
SOOT = glass("2b4248")
BLUE = glass("1e6178")
BRONZE = metal("534441")
SEAM = metal("76b4c2")


def vault(m):
    count = 22 if m.detail else 10
    def pt(j,y):
        a = j*pi/count
        return (-3.4+14.51*cos(a),y,45.68+10.13*sin(a))
    for j in range(count):
        m.quad(pt(j,-34.16),pt(j,34.16),pt(j+1,34.16),pt(j+1,-34.16),
               [BLUE,glass("387d90"),glass("4d94a6"),glass("6ca6b7")][int(3.8*sin((j+.5)*pi/count))])
        for side in (-34.16,34.16):
            m.tri((-3.4,side,45.67),pt(j,side),pt(j+1,side),glass("2f7182"))
        if m.detail:
            m.beam(pt(j,-34.16),pt(j,34.16),.065,SEAM,4)
    for k in range(27):
        if m.detail or k%2==0:
            y = -34.16+k*68.32/26
            m.rail([pt(j,y) for j in range(count+1)],.09,BRONZE,4)
    for side in (-1,1):
        if m.detail:
            for j in range(-6,7):
                x = j*2.1
                m.beam((x-3.4,side*34.18,45.6),
                       (x-3.4,side*34.18,45.68+10.13*(1-(x/14.51)**2)**.5),.069,SEAM,4)
        m.light(-4,side*28,49,12,"ffce84")


def bays(w,rows,n,height):
    m = w.model
    dx = w.length/n
    step = (height-2.1)/rows
    for col in range(n):
        mid = (col+.5)*dx
        if col and col%2==0:
            w.box(col*dx,.3,.57,.58,height-.39,SUN,.18)
        for j in range(rows):
            z = .74+j*step
            width = dx*(.432 if j else .58)
            h = step*(.584 if j else .71)
            pane = warm("506475") if (col*11+j*23+col*j)%9<3 else SOOT
            if m.detail:
                w.arch(mid,z,width,h,pane,.115,6)
                w.panel(mid,z-.144,width+.28,.15,SILL,.167)
                if not j:
                    w.panel(mid,z,width*.05,h,BRONZE,.174)
            else:
                w.panel(mid,z,width,h,pane,.143)
    w.box(w.length*.5,height-.83,w.length+.36,.93,.57,SUN,.24)
    for z in (.74 + i*step-.58 for i in (1, rows//2, rows-1)):
        w.box(w.length*.5,z,w.length,.48,.24,"98573d",.189)


def build(m):
    # Progressively shallower masonry ranges give way to the office insert.
    m.box(13.38,0,-3,14.38,75.7,36.42,CLAY,top="8a7462",bottom=False)
    for w in (m.wall((20.57,-37.85),(20.57,37.85)),
              m.wall((-19.91,37.86),(-19.91,-37.86))):
        height = 45.79 if w.a[0]<0 else 33.42
        bays(w,11 if height>40 else 8,22,height)
    m.box(-6.86,0,-3,26.1,75.72,48.79,CLAY,top="92644b",bottom=False)
    for s in (-1,1):
        y = s*37.86
        a,b,c = (-19.91,y),(6.19,y),(20.57,y)
        bays(m.wall(b,a) if s==1 else m.wall(a,b),11,8,45.79)
        bays(m.wall(c,b) if s==1 else m.wall(b,c),8,4,33.42)
        m.box(-20.02,s*36.71,-1,2.04,2.37,47.2,SUN,bottom=False)
        for z in (43.15,45.73,46.18):
            m.box(-20.02,s*36.71,z,2.41,2.75,.33,"bd7651")
    m.box(-3.4,0,33.4,29.02,68.32,12.32,curtain("336c76"),top=False,bottom=False)
    vault(m)
    # Square footing and round upper stack. Leave the glazing unbranded.
    x,y = -21.29,1.6
    m.box(x,y,-2.33,6.55,6.57,46.4,brick("a45739"),bottom=False)
    m.column(x,y,44.07,3.26,23.18,brick("b66943"),20,2.92,cap="5c372b")
    for z in (4.84,39.8,42.98,43.78):
        m.box(x,y,z,6.87,6.88,.42,SUN)
    for i in range(8):
        m.column(x,y,46.9+2.78*i,3.29-.039*i,.13,BRONZE,20)
    m.column(x,y,66.91,3.12,.39,SUN,20,cap="482f2d")
    if m.detail:
        for j in range(5):
            m.box(15,12*j-24,33.4,5.76,9.54,1.28,standing_seam("827a72"),bottom=False)
        for i in (-30,-17,-4,8,19,31):
            m.light(-21.6,i,5.9,10,"ffae69")
            m.light(-20.79,i,41,9.2,"ffaa56")
        for j in range(4):
            m.column(15,-18+10*j,34.68,2.11,.52,metal("778687"),14)
