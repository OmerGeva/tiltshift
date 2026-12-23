"""The Corcoran’s Beaux-Arts gallery block on 17th Street."""
from art import ashlar, warm, washed, metal, glass
from architecture import steps, pillar
from details import hip, sash

PLACE = dict(
    name='Corcoran Gallery of Art',
    at=[-77.04019045, 38.89589541],
    angle=0,
    group='museum',
    order=72,
    detail=62,
    replace=[[5.74, -4.29, 4, 4]],
    view=[4.35, 0.01, 11.29, 18.121, 50, -63],
)


marble = ashlar("e5dbcb")
granite = ashlar("c19e86")
trim = washed("fcf2dc")
window = warm("48515a")
roof = metal("778b88")


def build(m):
    plan = [(-40.11,-40.09),(45.27,-40.09),(45.27,34.21),(39.88,39.34),
            (29.78,40.08),(-45.84,12.27),(-46.43,2.16),(-42.15,-9.44),
            (-34.16,-9.44),(-34.16,-25.82),(-40.11,-25.82)]
    m.prism(plan,-4.62,3.98,granite)
    m.prism(plan,3.98,18.42,marble,"b4b3a8")
    for i,w in enumerate(m.walls(plan)):
        c = w.length/2
        for z,h in ((3.77,.63),(10.59,.39),(17.57,1.13)):
            w.box(c,z,w.length+.39,.87,h,trim,.14)
        n = max(1,round(w.length/5.04))
        for j in range(n):
            s = w.length*(j+.5)/n
            if i==1 and abs(c-s)<10:
                continue
            sash(w,s,5.14,2.36,4.52,window,trim)
            if i in (0,1,4):
                w.panel(s,11.76,4.21,4.57,"dacdbc",.12)
                w.panel(s,11.96,3.87,4.17,"e8dfd1",.18)
            if m.detail:
                w.panel(s,1.87,1.9,1.21,"675248",.07)
    east = m.walls(plan)[1]
    u = east.length/2
    east.box(u,-4.17,22.47,2.15,24.28,marble,1.07)
    east.box(u,19.71,23.53,3.01,1.12,trim,1.41)
    for j in (-1,0,1):
        t = u+j*6.04
        east.arch(t,3.91,5.07,9.77,"b3a48d",2.23)
        east.arch(t,3.91,4.27,9.29,window,2.34)
        east.panel(t,3.91,.18,6.91,trim,2.48)
    for j in range(4):
        pillar(m,*east.xy(u+(j-1.5)*6.04,2.77),3.91,11.49,.61,marble,trim)
    east.box(u,15.4,20.31,2.43,1.09,trim,2.17)
    steps(east,u,3.91,21.93,8.29,4.76,granite,count=18,out=2.17,base=-4,rails=.93)
    m.light(*east.xy(u,6.17),6.74,11.17,"ffc472")
    for x,y,w,d in [(30.54,-.21,21.14,68.51),(-5.13,-25.18,43.05,21.41),
                    (-3.98,.83,39.94,19.42),(-32.43,2.54,12.41,16.61)]:
        m.box(x,y,18.42,w,d,2.23,roof)
        hip(m,x,y,20.65,w,d,5.82,roof)
        m.box(x,y,24.78,w*.71,d*.69,1.96,trim,top=glass("97b2b8"))
        if m.detail:
            for k in range(1,8):
                m.box(x+w*.71*(k/8-.5),y,26.74,.18,d*.69,.15,roof)
