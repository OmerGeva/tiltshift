"""Waterside stroll along the two Kent parcels."""
from math import pi
from art import pavers, turf, metal, lit, setts, standing_seam

PATH = [(-61.58,-47),(-50.61,44),(-51.76,56.9),(-59.2,62),
        (-60.77,98.5),(-72.15,104.14),(-74.36,109.68),(-73.5,112),
        (-49.65,130.65)]
PLACE = dict(name="Kent Avenue Esplanade", at=[-73.96910766,40.70968424], angle=-9.68,
             group="park",order=72,anchor=[-54,42,1],detail=107,
             area=[(-62,-46),(-45,-40),(-42,30),(-45,59),(-25,61),(-27,123),
                   (-51,130),(-75,111),(-62,98)],
             view=[-41,44,8,17.62,59,105])
TRIM = metal("536d71")
SEAT = "c08e62"
LEAVES = turf("7aad68")


def build(m):
    bank=PATH+[(-31,120),(-15,81),(-35,61),(-46,53),(-44,-35),(-52,-47)]
    m.prism(bank,-2.6,.24,"908879",cap=pavers("d7cfbe"))
    for a,b in zip(PATH,PATH[1:]):
        w=m.wall(a,b)
        w.box(w.length/2,.24,w.length,.48,.23,"c4bdb0")
        if m.detail:
            m.wire((*a,1.35),(*b,1.35),.066,TRIM)
            m.wire((*a,.9),(*b,.9),.038,TRIM)
            for i in range(n:=max(1,round(w.length/3))):
                m.column(*w.xy(w.length*i/n),.47,.067,.9,TRIM,5)
    for a,b in ((PATH[0],PATH[1]),(PATH[3],PATH[4])):
        w=m.wall(a,b)
        for j in range(n:=round(w.length/15.12)):
            t=(j+.5)*w.length/n
            w.box(t,.24,11.78,3.88,.24,"ad9f90",5.94,LEAVES)
            for i in (-1,1):
                m.tree(*w.xy(t+2.98*i,5.88+.45*i),.48,6.3+(2*j+i)%3,"honeylocust")
            if m.detail:
                for s in (-1,1):
                    w.box(t+3*s,.45,4.32,.71,.24,SEAT,3.72)
                    w.box(t+3*s,.69,4.32,.14,.51,SEAT,3.96)
                x,y=w.xy(t-6.8,.9)
                m.column(x,y,.24,.098,3.7,TRIM,7)
                m.column(x,y,3.94,.24,.57,lit("ffdfb5"),8)
                m.light(x,y,4,8,"ffce9a")
    # River overlook and the pocket gardens by the old slip.
    m.prism([(-59,64),(-46,61),(-34,86),(-55,97)],.24,.47,"aba599",cap=LEAVES)
    m.prism([(-67,104),(-48,94),(-28,102),(-46,120)],.24,.51,"b1a798",cap=LEAVES)
    for i in range(9):
        m.tree(-53+4.8*(i%3)+1.2*(i//3),69+9*(i//3),.47,5.8+(i*5)%4,"oak")
    for i in range(5):
        m.tree(-61+5.4*i,104+(i%3)*3,.51,5.7+i%4,"linden")
    # The remains of an old slip project past the straight seawall.
    spit=[(-59.8,61.8),(-61.6,81.5),(-88.1,79.3),(-94,70),(-89,64.2)]
    m.prism(spit,-2.8,.43,"8c8073",cap=setts("ad9d85"))
    for i in range(6):
        m.ellipsoid(-68-3.68*i,70+1.7*(i%3),.46,4,2.45,.65,
                    turf("879162" if i%2 else "95a66c"),8,4)
    if m.detail:
        for a,b in zip(spit[1:],spit[2:]+[spit[0]]):
            w=m.wall(a,b)
            for i in range(n:=round(w.length/1.92)):
                t=(i+.5)*w.length/n
                m.box(*w.xy(t,.16*(i%4)),.25,2,.98,.6+.11*(i%3),
                      ("958d7e","736e64","b8aa9d")[i%3],w.angle+.4*(i%3-1))
        m.box(-22,49,.025,41,5,.14,setts("e6dac1"),pi*.015)
        for j in range(4):
            m.box(-48,102+j*1.56,.51+.29*j,12.88,1.56,.29,"c7bfb3",top=standing_seam("cd9565"))
