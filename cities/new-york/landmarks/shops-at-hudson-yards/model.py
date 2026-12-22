"""Seven-storey podium, faceted roof, glass bays and loggia along the square."""
from art import metal, glass, curtain, glow, lit, washed, warm, rectangle, along
from details import planter, lamp, bench
from architecture import fins
from skyline import CHARCOAL,SILVER,GLINT

PLACE=dict(name="The Shops at Hudson Yards",group="detail",angle=-29,
           at=[-74.00107003,40.75331625],order=75,detail=97,
           replace=[[0,27,104,57]],clear=[[0,0,108,100]],view=[0,0,28,16.92,48,118])
STONE=metal("b8ac99")
BRONZE=metal("957357")
GILT=washed("ffd291")
SKY=glass("346588")
REVEAL=metal("e7d1a7")
PODIUM=[(-50.5,-53.1),(55.9,-53.1),(56.82,53.47),(-49.52,53.47),(-54.67,-35.42)]


def build(m):
    m.prism(PODIUM,-2,56.35,STONE,"b4b6b7")
    m.prism(rectangle(2.55,-.52,95.47,98.17),56.34,58.38,CHARCOAL,"c6cecd")
    for w in m.walls(PODIUM):
        length=w.length
        w.panel(length*.5,-1.67,length,11.85,warm("597584"),.21)
        if m.detail:
            for i in range(round(length/2.91)):
                w.box(1.22+i*2.91,-1.67,.16,.52,11.96,CHARCOAL,.46)
            w.box(length*.5,10,length,.97,.43,REVEAL,.14)
    # One large canted bay overlooks the Vessel. The overhanging strip
    # catches the afternoon sun and frames the roof garden.
    west=m.wall(PODIUM[3],PODIUM[4]);l=west.length
    west.box(l*.5,12.54,l*.967,7.33,34.08,SKY,2.6,"d7c49e")
    west.box(l*.5,51,l*1.036,9.76,1.83,STONE,3,"f1e8d7")
    west.box(l*.5,50.68,l*1.036,9.85,.34,GILT,3)
    for j in range(17):
        west.box(l*.5,13.65+j*1.94,l*.971,.76,.44,REVEAL if j%4 else SILVER,6.42)
    east=m.wall(PODIUM[1],PODIUM[2])
    east.panel(53.3,15.21,88,33.81,curtain("6190a0"),.28)
    east.panel(26,11,39,37.84,metal("a9adad"),.81)
    if not m.detail:return
    for i in range(19):
        west.box(4.63+i*4.31,11.96,.21,1.2,34.66,SILVER,6.18)
        east.box(48+i*2.56,11.12,.2,.85,37.94,CHARCOAL,.94)
    for i in range(34):
        east.box(7+i*1.13,11.68,.29,.53,37.61,SILVER,.99)
    for s in (4.2,15.26,38.7,55.37,74,83):
        west.box(s,-.46,2.46,6.74,13.51,CHARCOAL,3.39)
        west.box(s,.4,1.79,.48,9.6,STONE,6.68)
        m.light(*west.xy(s,7.88),8.2,17,"fdbc61")
    for s in (11,46,69):
        west.box(s,7,14.38,8.9,.72,CHARCOAL,3.61)
        west.box(s,6.8,14.51,8.99,.29,GILT,3.61)
    for i in range(4):
        m.box(-30+i*20.4,15,58.43,18.2,21.8,3.5,glass("658d92"),top="a1c5ce")
        for j in range(5):
            m.box(-39+i*20.4+j*4.5,15,61.89,.14,21.82,.2,SILVER)
    m.box(-28,-17,58.4,23,33,4.3,"76838a",top="a5a9a9")
    for i in range(7):
        m.box(6+i*5.46,-6,58.62,5.14,12.7,3.18,"82898b",top="bbc1c2")
        for y in (-9,-3):
            m.column(6+i*5.46,y,61.8,2.27,.45,"64717a",10)
            m.column(6+i*5.46,y,62.21,1.98,.23,"899599",9)
    m.box(8,-37,58.38,45,12.8,7.31,SILVER,top="d9d4c8",bottom=False)
    m.box(7,34,58.38,77.4,13.4,6.18,SILVER,top="e0dcd2",bottom=False)
