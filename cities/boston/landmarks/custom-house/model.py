"""Boston Custom House. Greek Revival porticoes, a granite tower and four dials."""
from math import tau, pi, sin, cos
from art import ashlar, standing_seam, rectangle, edges, along, glass, lit, washed, warm, metal, glow
from details import hip, doric, pediment

PLACE = dict(name="Custom House Tower",group="tower",order=5,at=[-71.05356743,42.35904269],
             angle=12.12,view=[0,0,79,17.46,61,-50],replace=[[0,0,20,28]],detail=22)
BODY=ashlar("f2dfc6")
LIGHT="fff1dc"
RIM=washed("ffe6b7")
TRIM="d4c4aa"
GLASS=glass("466071")
WINDOW=warm("425768")
SLATE=standing_seam("6c7e82")
PATINA=metal("5f9593")
FACE=glow("ffdf98")


def porticoes(m):
    base=rectangle(0,0,24.42,44.05)
    m.prism(base,0,18.42,TRIM)
    m.box(0,0,18.42,24.8,44.4,1.15,LIGHT)
    hip(m,0,0,19.56,24.6,44.25,3.94,SLATE,23.56)
    m.box(0,0,0,30.78,22.03,3.3,TRIM)
    for i,w in enumerate(m.walls(base)):
        s=w.length*.5
        if m.detail:
            w.row(6 if i%2==0 else 12,5.2,10.8,2.,WINDOW,1.3)
            w.box(s,3.04,w.length+.21,.61,.47,LIGHT)
            w.box(s,17.65,w.length+.62,.66,.62,BODY)
        if i%2==0:
            if m.detail:
                for x in range(8):
                    doric(m,*w.xy(1.54+x*3.04,.12),3.39,13.82,.89,LIGHT,LIGHT)
        else:
            w.box(s,16.81,22.66,4,2.08,BODY,1.74)
            pediment(w,s,19.3,22.74,3.87,TRIM,LIGHT,3.71)
            for j in range(6):
                doric(m,*w.xy(s+(j-2.5)*3.9,2.31),3.3,13.55,1.14,LIGHT,LIGHT)
                if m.detail:
                    m.light(*w.xy(s+(j-2.5)*3.9,4.12),4.24,9.53,"ffb964")
            if m.detail:
                for j in range(13):
                    w.box(s,.15+j*.244,14,4.35-.305*j,.27,TRIM,5.16-.15*j)


def peak(m):
    for z,w,d,h,tint in [(96.54,17.65,16.82,7.46,BODY),(101.12,18.18,17.35,1.11,RIM),
                         (102.56,15.9,16,19.65,BODY),(122.13,16.86,16.86,1.67,TRIM),
                         (123.58,17.82,17.82,1.05,RIM),(124.46,14.71,14.71,4.22,SLATE),
                         (127.83,15.93,15.93,1.17,RIM),(128.94,14.07,14.07,1.2,BODY)]:
        m.box(0,0,z,w,d,h,tint)
    pyramid=rectangle(0,0,13.84,13.84)
    point=(0,0,151.19)
    for a,b in edges(pyramid):
        m.tri((*a,130.05),(*b,130.05),point,RIM)
        m.beam((*a,130.05),point,.27,LIGHT,6,.092)
    m.column(0,0,150.69,.39,1.49,metal("ffd084"),8,.08)
    for w in m.walls(rectangle(0,0,15.96,15.94)):
        s=w.length*.5
        w.box(s,102.15,w.length+.45,.56,1.24,RIM,.11)
        w.box(s,103.36,w.length+.18,.47,.55,TRIM,.074)
        for sign in (-1,1):
            a=s+sign*6.45
            w.box(a,103.86,2.16,.42,18.47,LIGHT,.11)
            if m.detail:w.box(a,104.12,.52,.12,17.68,TRIM,.38)
            w.box(a,124.14,.88,.87,3.89,TRIM,-.34)
            if m.detail:
                for z in (105.4,112,118.4):w.panel(a,z,.48,1.31,GLASS,.49)
                m.light(*w.xy(a,1.61),105,11.15,"ffca71")
        if m.detail:
            w.row(5,105.34,4.17,1.35,GLASS,2.74,.25)
            w.row(5,97.55,3.31,1.08,WINDOW,2.56,.92)
            w.box(s,109.6,10.45,.62,.48,TRIM,.33)
            w.row(11,124.58,1.11,.86,PATINA,.24,.52)
            w.row(5,125.59,1.96,1.92,GLASS,1.9,-.49)
            w.box(s,125.69,15.97,.16,.21,LIGHT,.45)
            for j in range(16):
                w.box((j+.5)*w.length/16,121.57,.48,.67,.66,TRIM,.32)
            for j in range(3):
                u=2.46-j*.65
                z=131.76+j*4.62
                depth=-1.3-j*1.48
                count=3-j
                for k in range(count):
                    x=s+(k-(count-1)*.5)*u*1.44
                    w.box(x,z,u,1.41,u*1.37,LIGHT,depth-.31)
                    w.arch(x,z+.21,u*.57,1.12*u,GLASS,depth+.44)
                    pediment(w,x,z+u*1.38,u*1.07,u*.61,TRIM,BODY,depth+.49)
            m.light(*w.xy(s,.36),131.54,15,"ffce73")
            w.clock(s,115.51,3.48,.57,FACE,"3f6291")
        else:
            for j in range(16):
                m.tri(w.pt(s,115.51,.35),w.pt(s+3.42*cos(tau*j/16),115.51+3.42*sin(tau*j/16),.35),
                      w.pt(s+3.42*cos(tau*(j+1)/16),115.51+3.42*sin(tau*(j+1)/16),.35),FACE)
        m.light(*w.xy(s,1),115.51,6.8,"ffe7a4")


def build(m):
    porticoes(m)
    body=rectangle(0,0,20.82,18.04)
    m.prism(body,18.22,94.1,BODY)
    for w in m.walls(body):
        s=w.length*.5
        if m.detail:
            for floor in range(12):
                for j in range(3):
                    for k in (-1,1):
                        x=s+(j-1)*3.97+.81*k
                        z=22.42+floor*4.12
                        w.panel(x,z,1.29,2.57,WINDOW if (j*4+k+floor*7)%9<2 else GLASS)
                        w.panel(x,z+1.55,1.33,.105,BODY,.091)
                        w.box(x,z-.12,1.61,.28,.18,LIGHT,.104)
            for j in range(4):
                w.box(s+(j-1.5)*3.96,21.38,.57,.36,50.68,LIGHT)
            for a in (2.32,w.length-2.32):
                w.box(a,21.38,.42,.22,50.68,TRIM)
                for z in (23,42,61):m.light(*w.xy(a,2.3),z,16.2,"ffc073")
        else:
            for j in range(3):w.panel(s+(j-1)*4,22.76,2.58,48.04,GLASS)
        w.panel(s,74.2,13.73,16.61,GLASS)
        for j in range(4):
            doric(m,*w.xy(s+(j-1.5)*4.09,.47),74.41,16.8,.68,LIGHT,TRIM)
        for z in (78.04,82.13,86.33):
            w.box(s,z,14.42,.46,.56,BODY,.16)
        for a in (3.23,w.length-3.23):
            m.light(*w.xy(a,2.23),74.77,17,"ffd490")
            if m.detail:
                m.column(*w.xy(a,.62),96.65,.74,2.25,LIGHT,7,.34)
                m.dome(*w.xy(a,.62),98.72,.48,.44,TRIM,7,3)
        if m.detail:
            for j in range(18):w.box((j+.5)*w.length/18,93.95,.63,.84,.72,LIGHT,.62)
    for z,p,h,tint in [(21.3,.39,.81,LIGHT),(72,.57,1.41,TRIM),(73.4,.76,.74,RIM),
                       (90.53,.67,1.09,TRIM),(91.51,.8,2.57,BODY),(94.54,1.25,.83,LIGHT),
                       (95.31,1.53,1.34,RIM)]:
        m.box(0,0,z,20.82+2*p,18.04+2*p,h,tint)
    peak(m)
