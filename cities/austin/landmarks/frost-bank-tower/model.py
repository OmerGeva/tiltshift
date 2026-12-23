"""Frost Bank Tower · Austin, Texas."""
from math import cos, pi, sin
from art import (
    along, ashlar, curtain, floodlit, glass, lit_stone, metal, mirror, rectangle, washed,
    window,
)
from architecture import arcade, facade, mechanical

PLACE = {'name': 'Frost Bank Tower',
 'at': [-97.74263626, 30.26646017],
 'angle': -17.77,
 'group': 'building',
 'order': 6,
 'view': [-11, -9, 68, 17.411, 48, 84.77],
 'detail': 67,
 'replace': [[-0.25, -0.08, 3, 3]],
 'anchor': [-15, -13, 158.6]}


def corners(x,y,w,d,k):
    """Bevel the four corners of a rectangular floor plate."""
    a,b=w/2,d/2
    return [(x+u,y+v) for u,v in [(-a+k,-b),(a-k,-b),(a,-b+k),(a,b-k),
                                   (a-k,b),(-a+k,b),(-a,b-k),(-a,-b+k)]]


def fascia(m,plan,z,h,tint,out=.10):
    for face in m.walls(plan):
        face.panel(face.length/2,z,face.length,h,tint,out)


def build(m):
    limestone=ashlar("d9c69a")
    gold=lit_stone("eadbbe")
    frame=metal("aec7d1")
    silver=washed("e1f3f4")
    stone="b2a585"
    blue=mirror("42799a")
    dark=metal("365264")
    # The city traces a complete block. Keep the low roofs along Fifth.
    for x,width,depth,height in [(-27.2,49.4,13.6,14.7),(28,47,28,13.27)]:
        plan=rectangle(x,43.2-depth/2,width,depth)
        arcade(m,plan,5.1,stone,window("45413e"),sides=[1,2,3])
        facade(m,plan,5.1,height,glass("756e66"),limestone,bay=4.8,pier=1.24,
               floors=2,rail=gold,belt=1.26,crown=gold)
    garage=[(-35,-40),(49,-40),(49,14.4),(-3.6,14.4),(-3.6,29.3),(-35,29.3)]
    arcade(m,garage,7.7,limestone,glass("355468"),bay=6)
    facade(m,garage,7.7,33.7,window("504f4b"),limestone,bay=6.45,pier=1.41,
           floors=9,belt=1.52,rail=limestone,crown=gold,cap="b4afa2")
    for z in (8.15,30.17,32.93):
        fascia(m,garage,z,.54,gold,.21)
    for j in range(2):
        mechanical(m,30,3-j*31,33.7,16.4,9.5,3.0,stone)
    # Double order on the west steps out over a glazed arcade.
    plan=[(-51,-20),(-43,-38),(4,-38),(10,-33.3),(10,10.8),(-40,10.8),(-51,3)]
    facade(m,plan,-4,10.6,glass("37617a"),frame,bay=3,pier=.23,floors=3)
    for i in range(10):
        y=-31.7+6.23*i
        m.box(-50.1,y,-2.8,1.81,1.52,13.45,limestone,top=False,bottom=False)
    m.box(-44.7,-3.45,10.65,14.35,58.69,9.64,limestone,bottom=False,top=stone)
    w=m.wall((-51.96,25.9),(-51.96,-32.79))
    w.row(10,12.62,5.69,3.71,window("414e56"),.34)
    w.box(29.34,18.55,59,1.18,.86,gold,.21)
    # Three orders of facets set back at different elevations.
    x,y=-15.12,-13.32
    for z,h,w,d,k,n,color in [(10.6,32.76,53.3,52.1,9.1,6,blue),
                              (32.76,95.75,49.3,49.1,8.58,14,mirror("386d91")),
                              (95.75,125.94,44.61,44.44,7.18,7,blue),
                              (125.94,134.05,40,39.8,9.21,2,curtain("6191ad"))]:
        plan=corners(x,y,w,d,k)
        facade(m,plan,z,h,color,frame,bay=3.8,pier=.17,floors=n,belt=.37,rail=dark,crown=frame)
        for j,(a,b) in enumerate(plan):
            if not j%2:
                m.box(a,b,z,.78,.82,h-z,frame,bottom=False)
        if z<100:
            for i in range(4):
                a=i*pi/2
                dx,dy=cos(a),sin(a)
                depth=(w if i%2==0 else d)/2
                m.box(x+dx*depth,y+dy*depth,z,1.06,12.8,h-z,curtain("487fa1"),a,bottom=False)
                for q in (-1,1):
                    u=x+dx*(depth+.62)-q*dy*6.41
                    v=y+dy*(depth+.62)+q*dx*6.41
                    m.box(u,v,z,.54,.6,h-z,frame,bottom=False)
    # The crown is open at the edges. Each pair of fins folds toward the axis.
    for j,(z,r,half,peak) in enumerate([(126,20.44,11.96,141.5),(133.3,14.43,9.43,150.2),(140,8.18,6.44,158.35)]):
        tint=[glass("7da8c0"),washed("9dc7db"),floodlit("d3edf0")][j]
        spin=pi/4 if j==1 else 0
        for i in range(4):
            a=i*pi/2+spin
            ca,sa=cos(a),sin(a)
            def pt(u,v,h):
                return (x+u*ca-v*sa,y+u*sa+v*ca,h)
            apex=pt(r-2.12,0,peak)
            ridge=pt(r+1.34,0,z)
            for sign in (-1,1):
                base=pt(r-2,sign*half,z)
                tip=pt(r-3.7,sign*half*.92,peak-7.48)
                m.quad(base,ridge,apex,tip,tint)
                m.wire(tip,apex,.295,silver)
                m.wire(base,tip,.21,silver)
                if m.detail:
                    for k in range(1,4):
                        m.wire(along(base,ridge,k/4),along(tip,apex,k/4),.132,frame)
            m.wire(ridge,apex,.35,silver)
            m.light(*pt(r+1,0,peak-7),8.5,"bde4ff")
    m.column(x,y,134.05,8.73,15.37,washed("b0d6e1"),8,3.34)
    m.column(x,y,149.42,3.34,8.54,silver,8,.91)
    for y in (-26,-11,4,19):
        m.light(-52,y,7.4,14,"ffcf89")
