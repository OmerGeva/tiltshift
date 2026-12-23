"""St. Matthew’s brick cathedral and lofty copper dome."""
from math import pi, cos, sin
from art import rectangle, circle, brick, warm, ashlar, washed, shingle, metal, brass
from architecture import bays, steps, pillar
from details import hip, roundel, sash

PLACE = dict(
    name='Cathedral of St. Matthew the Apostle',
    at=[-77.04017372, 38.90643603],
    angle=24.15,
    group='landmark',
    order=77,
    detail=62,
    replace=[[-3.49, -2.33, 4, 4]],
    view=[0.62, -4.33, 24.32, 18.463, 49, -8.15],
)


red = brick("a1533f")
sand = ashlar("d69663")
trim = washed("ebc284")
slate = shingle("6e6058")
copper = metal("667d77")
glass = warm("454155")
gold = brass("d7ae5c")


def build(m):
    bays(m,(-8.77,-1.74,39.37,46.53),1.16,17.86,red,sand,glass,arch=True,
         sides=[1,2,3],floors=2,bay=5.46,cap=slate)
    bays(m,(17.61,.33,12.94,34.67),1.43,15.77,red,sand,glass,bay=3.28,floors=4)
    bays(m,(23.43,-15.74,12.51,20.67),1.04,17.16,red,sand,glass,bay=3.56,floors=4)
    hip(m,23.43,-15.74,17.16,12.77,20.96,4.01,slate)
    m.box(-8.77,-1,17.86,20.53,47.36,6.12,red,top=slate)
    hip(m,-8.77,-1,23.98,20.89,47.72,6.45,slate,ridge=47.72)
    front = m.walls(rectangle(-8.77,-1.74,39.37,46.53))[0]
    c = front.length/2
    m.tri(front.pt(c-10.4,23.97),front.pt(c+10.4,23.97),front.pt(c,30.43),red)
    m.rail([front.pt(c-10.4,24,.17),front.pt(c,30.43,.17),front.pt(c+10.4,24,.17)],.31,sand)
    front.box(c,17.83,20.53,1.26,6.16,red,-.46)
    for sign in (-1,1):
        t = c+sign*14.48
        front.box(t,-3,7.21,5.67,24.56,red,-2.18)
        front.box(t,21.56,7.58,5.88,.76,sand,-2.18)
        for z in (4.74,13.01):
            for k in (-1,0,1):
                sash(front,t+1.94*k,z,1.16,5.46,glass,sand,.73)
        hip(m,*front.xy(t,-2.18),22.32,7.63,6.07,3.31,slate)
    for j in range(-1,2):
        s = c+j*6.18
        for k,col in enumerate([sand,trim,"8a4d33",glass]):
            front.arch(s,2.05,6.07-.51*k,9.61-.34*k,col,.21+.16*k)
        for v in (-2.71,2.71):
            pillar(m,*front.xy(s+v,.79),2.06,6.47,.29,sand,trim)
        m.light(*front.xy(s,2.11),4.51,6.06,"f3ac70")
    steps(front,c,2.06,21.71,5.67,2.94,"c49172",count=13,out=.84,rails=.49)
    roundel(front,c,17.73,5.01,glass,sand,.34,.57,24)
    if m.detail:
        for j in range(12):
            a = j*pi/6
            m.beam(front.pt(c,17.73,.52),front.pt(c+4.51*cos(a),17.73+4.51*sin(a),.52),.107,trim)
    # Drum and ribbed copper hemisphere.
    x,y = -8.77,2.63
    m.column(x,y,18.06,12.74,16.13,red,24)
    m.column(x,y,34.19,13.37,1.32,sand,24)
    for w in m.walls(circle(x,y,12.74,24)):
        w.arch(w.length/2,26.04,2.12,7.46,glass,.12,6)
        w.box(.12,25.66,.51,.71,8.53,sand,.26)
    m.dome(x,y,35.51,13.03,14.91,copper,32 if m.detail else 16,10 if m.detail else 6)
    if m.detail:
        for u,v in circle(0,0,13.06,16):
            m.rail([(x+u*cos(a),y+v*cos(a),35.51+14.98*sin(a)) for a in
                    (k*pi/20 for k in range(11))],.14,"99a394")
    m.column(x,y,50.29,1.49,1.84,gold,10)
    m.dome(x,y,52.13,1.55,1.26,copper,12,4)
    m.column(x,y,53.39,.163,4.51,gold,7)
    m.box(x,y,56.36,2.71,.24,.28,gold)
