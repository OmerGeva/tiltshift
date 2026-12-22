"""1713 Old State House, with a small-scale reading of its heraldic figures."""
from math import tau,pi,cos,sin
from art import brass, brick, shingle, rectangle,glass,warm,metal,lit,washed,window
from details import sash,roundel,hip,pediment,lamp,flag,doric

PLACE=dict(name="Old State House",group="civic",order=13,
           at=[-71.05747830,42.35871984],angle=3.63,
           view=[2,0,12,19.24,55,-111],replace=[[0,0,23,8]],detail=52)
BRICK=brick("a85c50")
ROW="854d44"
TRIM="f7e8d6"
CREAM="f0dfc5"
FLAT="e1c8a7"
GOLD=brass("ffc45d")
VERDIGRIS=metal("90b7a2")
GLASS=glass("4b515d")
LIT=warm("444956")
CAP=shingle("5c7182")

def crest(w):
    # The lion and the unicorn sit on either side of the clock.
    m=w.model
    s=w.length/2
    for sign in (-1,1):
        a=s+sign*4.77
        def p(u,v):return w.pt(a+sign*u,13.81+v,.38)
        color=GOLD if sign==-1 else VERDIGRIS
        w.box(a,13.26,1.86,.95,.6,TRIM,.17)
        m.beam(p(.33,.22),p(-.07,1.34),.37,color,8,.267)
        m.beam(p(-.06,1.28),p(-.45,1.45),.29,color,8,.177)
        m.rail([p(.34,.43),p(.76,.96),p(.66,1.49)],.083,color)
        for h in [.38,.95]:
            m.rail([p(-.05,h),p(-.52,h+.26),p(-.73,h+.22)],.092,color)
        if sign==1:m.beam(p(-.11,1.49),p(-.67,2.12),.081,GOLD,6,.01)
        else:
            m.column(*w.xy(a+.14,.39),15.33,.25,.29,GOLD,7,.34)
    w.clock(s,15.56,1.03,.42,washed("2d4659"),"edb85d")


def tower(m):
    m.box(-.03,.22,13.8,5.21,5.18,7.31,CREAM)
    for z,h,width,c in [(19.97,.27,5.62,FLAT),(20.11,.42,5.85,TRIM),(20.49,.24,5.92,CAP),
                        (25.4,.33,4.69,TRIM),(25.71,.31,5.28,FLAT),(26.01,.18,5.44,CAP),
                        (28.49,.27,2.78,TRIM)]:
        m.box(0,.22,z,width,width,h,c)
    m.box(0,.22,20.64,4.34,4.34,4.83,TRIM)
    m.box(0,.22,26.06,2.36,2.36,2.55,TRIM)
    hip(m,0,.22,28.71,2.77,2.77,1.21,CREAM)
    for w in m.walls(rectangle(0,.22,4.34,4.34)):
        for d in (-1,1):sash(w,2.17+.79*d,21.61,1.17,3.04,LIT,FLAT)
        if m.detail:
            doric(m,*w.a,20.62,4.92,.225,TRIM,FLAT)
            for j in range(11):w.box(j*4.34/10,20.73,.084,.104,.69,TRIM,.49)
            w.box(2.17,21.39,5.57,.14,.13,TRIM,.49)
            m.light(*w.xy(2.17,1.69),23.52,6.32,"ca8944")
    for w in m.walls(rectangle(0,.22,2.36,2.36)):
        w.arch(1.18,26.42,1.21,1.81,GLASS,.07)
    m.column(0,.22,29.9,.061,2.18,GOLD,6)
    m.dome(0,.22,30.25,.244,.24,GOLD,7,4)
    m.beam((0,-.53,31.33),(0,.98,31.33),.074,GOLD)
    m.tri((0,-1.14,31.33),(0,-.46,31.61),(0,-.46,31.09),GOLD)


def build(m):
    walls=rectangle(0,0,34.08,11.46)
    m.prism(walls,-1.26,11.03,BRICK)
    hip(m,0,0,11.01,34.38,11.96,5.34,CAP,34.38)
    for i,w in enumerate(m.walls(walls)):
        s=w.length/2
        for z,d,h,tint in [(-1.12,.39,2.45,"87625b"),(1.29,.59,.23,ROW),(5.67,.47,.174,ROW),
                          (10.62,.96,.41,TRIM),(11.01,1,.26,CREAM)]:
            w.box(s,z,w.length+d,d,h,tint)
        n=3 if i%2 else 11
        step=(w.length-.52)/n
        for j in range(n):
            a=.26+(j+.5)*step
            if j==n//2 and not i%2:
                w.panel(a,.13,1.74,4.22,"734639",.09)
                w.box(a,4.26,3.26,1.26,.25,TRIM,.46)
                pediment(w,a,4.51,3.12,1.01,FLAT,TRIM,.98)
                for side in (-1,1):
                    doric(m,*w.xy(a+side*1.16,.77),.17,4.13,.184,CREAM,TRIM)
            else:
                sash(w,a,2.46,1.31,2.51,LIT if j%2 else GLASS,TRIM,arched=False)
                if i==1 or m.detail:
                    w.panel(a,-.15,1.54,.87,TRIM,.24)
                    w.panel(a,0,1.32,.57,GLASS,.28)
            sash(w,a,6.76,1.35,3.01,LIT if j%3 else GLASS,TRIM,arched=False)
        if not i%2:
            if m.detail:
                for j in [-2,-1,0,1,2]:
                    a=s+6.17*j
                    w.box(a,12.13,1.86,3.51,2.75,TRIM,-3.11)
                    w.panel(a,12.39,1.34,2.12,GLASS,-1.31)
                    pediment(w,a,14.91,2.01,.64,CREAM,CAP,-1.19)
            continue
        w.box(s,10.51,11.52,.46,2.86,BRICK,.045)
        w.box(s,13.31,7.7,.45,2.48,BRICK,.04)
        pediment(w,s,15.83,7.76,1.46,BRICK,ROW,.29)
        sash(w,s,11.32,1.26,2.83,GLASS,CREAM,.29,False)
        for d in [-1,1]:roundel(w,s+d*3.49,12.03,.52,LIT,TRIM,.41)
        if i==1:
            w.box(s,5.83,4.14,2.23,.36,TRIM,.96)
            w.panel(s,6.19,1.56,3.76,GLASS,.26)
            pediment(w,s,10.27,3.22,.71,TRIM,FLAT,.51)
            for side in [-1,1]:
                doric(m,*w.xy(s+side*1.21,.45),6.19,4.01,.161,TRIM,FLAT)
            w.box(s,7.17,4.13,.131,.113,TRIM,2.07)
            if m.detail:
                for j in range(15):w.box(s+2.01*(j/7-1),6.19,.084,.128,1.03,CREAM,2.07)
                crest(w)
                m.beam(w.pt(s,6.22,2.02),w.pt(s,10.12,4.09),.054,"a58465")
                flag(m,*w.xy(s,4.09),9.21,1,.69)
                m.light(*w.xy(s,3.44),8.36,9.04,"e3a558")
                m.light(*w.xy(s,1.88),14.25,7.22,"f5b963")
        else:
            roundel(w,s,15.42,.97,GLASS,GOLD,.4)
            for side in (-1,1):
                m.tri(w.pt(s,17.53,.17),w.pt(s+side*1.48,18.33,.17),w.pt(s+side*1.14,17.7,.17),GOLD)
            m.column(*w.xy(s,.17),17.21,.23,.96,GOLD,6)
    tower(m)
