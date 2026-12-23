"""Battle Hall · Austin, Texas."""
from math import pi
from art import ashlar, clay, lit_stone, metal, rectangle, warm
from details import archway, bench, hip, roundel, sash, shrub
from architecture import mechanical

PLACE = {'name': 'Battle Hall',
 'at': [-97.74043723, 30.28542342],
 'angle': -4.5,
 'group': 'attraction',
 'order': 75,
 'view': [0.42, 1.43, 8.58, 19.017, 46, -61.5],
 'detail': 67,
 'replace': [[-0.29, 1.63, 3, 3]],
 'anchor': [16, 2.65, 21.21]}


def pickets(m,wall,z,h,color,spacing=1.98,*,base=True):
    """Return rail, top rail and slim metal uprights."""
    wall.box(wall.length/2,z+h-.09,wall.length,.09,.105,color)
    if base:
        wall.box(wall.length/2,z+.18,wall.length,.064,.074,color)
    n=round(wall.length/spacing) if m.detail else 2
    for j in range(max(n,1)+1):
        wall.box(j*wall.length/max(n,1),z,.084,.084,h,color)


def build(m):
    stone=ashlar("e1cfab")
    pale=lit_stone("f3e2bf")
    trim="f5e7cb"
    iron=metal("454840")
    timber="73513b"
    roof=clay("be5e3d")
    pane=warm("415562")
    # Main public room to the east, connected stack building behind it.
    m.box(.66,2,-2.38,17.79,27.38,18.31,"cbbb9b",top="a8a395")
    for side in (-1,1):
        f=m.wall((side*7.93,2+13.72*side),(-side*7.93,2+13.72*side))
        f.row(5,4.12,8.82,1.63,pane)
        for i in range(5):
            f.box(1.58+i*3.17,8.21,1.88,.23,.23,trim)
    mechanical(m,1.69,4.43,15.93,9.85,13.76,1.46,"c8b596","d8caad")
    for x,y,w,d,h,peak in [(17.05,1.78,19.04,41.36,14.47,18.99),(-17.62,2.12,18.71,40.76,15.08,19.41)]:
        plan=rectangle(x,y,w,d)
        m.prism(plan,-3.37,h,stone)
        m.box(x,y,h,w+2.06,d+2.29,.39,timber,top="a95d3b")
        hip(m,x,y,h+.39,w+2.42,d+2.55,peak-h-.39,roof)
        m.wire((x,y-10.81,peak),(x,y+10.81,peak),.155,"d98251")
        for k,f in enumerate(m.walls(plan)):
            s=f.length/2
            for z,dw,dz in [(2.57,.22,.36),(6.73,.41,.43),(13.61,.36,.22),(h-.39,.65,.45)]:
                f.box(s,z,f.length+dw,dw,dz,pale)
            if m.detail:
                n=round(f.length/1.32)
                for j in range(n):
                    u=(j+.5)*f.length/n
                    f.box(u,h-.5,.18,1.45,.32,timber,.48)
                    m.wire(f.pt(u,h-.94,.13),f.pt(u,h-.37,1.03),.107,timber)
            if k==1 and x>0:
                # Tier of high round arches over the rusticated base.
                for j in range(7):
                    u=s+(j-3)*5.53
                    sash(f,u,7.43,2.7,5.47,pane,trim)
                    if j!=3:
                        sash(f,u,3.31,1.64,2.64,pane,trim,arched=False)
                    else:
                        f.box(u,2.37,4.21,.49,4.54,pale,.19)
                        f.box(u,2.41,3.22,.25,4.18,"83a794",.43)
                        for sign in (-1,1):
                            f.panel(u+.76*sign,4.17,1.21,1.82,pane,.61)
                            f.panel(u+.76*sign,2.64,1.18,1.29,"6c9586",.62)
                        f.box(u,2.48,.087,.17,3.96,iron,.58)
                        f.box(u,6.55,4.74,1.03,.43,trim,.34)
                        for step in range(4):
                            f.box(u,1.61,4.94+step*.42,.49,.84-.15*step,stone,.49+step*.39,top=pale)
                    f.box(u,7.13,3.28,1.02,.24,pale,.32)
                    pickets(m,m.wall(f.xy(u-1.43,.81),f.xy(u+1.43,.81)),7.37,.91,iron,.28)
                    if m.detail:
                        for off in (-.59,.59):
                            f.panel(u+off,7.66,.077,4.92,iron,.19)
                        archway(f,u,11.57,1.47,.29,.17,pale,trim,.24,10)
                        if j<6:
                            roundel(f,u+2.77,12.52,.48,"ad7658",trim,.27,.136,12)
                    if j%2==0:
                        m.light(*f.pt(u,3.09,.96),5.68,"ffce8d")
            elif k%2 and ((x<0)==(k==3)):
                f.row(11,3.01,3.16,1.51,pane)
                f.row(11,7.67,4.96,1.64,pane)
            elif not k%2:
                for j in range(4):
                    for z in (3.26,7.59,10.87):
                        sash(f,(j+.5)*f.length/4,z,1.62,2.43,pane,pale,arched=False)
            if k in (0,2) and x>0:
                f.box(s,2.47,5.03,1.96,.34,pale,.68)
                f.box(s,2.81,3.22,.83,3.58,timber,.29)
                for j in (-1,1):
                    f.panel(s+.69*j,3.26,.95,2.66,pane,.73)
                f.box(s,6.3,4.63,1.19,.42,trim,.42)
    for i in (0,1):
        m.box(-21.04+6.14*i,-20.72,-2.57,3.81,5.86,10.64,stone,top=pale)
        hip(m,-21.04+6.14*i,-20.72,8.07,4.34,6.32,1.17,roof)
    with m.drape():
        for j in range(2):
            for i in (-1,1):
                bench(m,30.21,1.6+i*(6.15+j*8.52),.19,2.64,pi/2)
            if m.detail:
                for i in (-1,1):
                    shrub(m,27.81,1.6+i*(3.13+j*1.74),.44,.86,"78894f")
