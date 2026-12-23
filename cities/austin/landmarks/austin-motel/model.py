"""Austin Motel · Austin, Texas."""
from math import cos, sin, tau
from art import ceramic, clay, lit, lit_stone, metal, pavers, scale, washed, water, window
from details import hip
from lofts import canvas

PLACE = {'name': 'Austin Motel',
 'at': [-97.74920972, 30.25161557],
 'angle': -17.8,
 'group': 'attraction',
 'order': 29,
 'view': [-8.3, 5, 4.6, 18.965, 51, -91.2],
 'detail': 67,
 'replace': [[0.36, -2.37, 3, 3],
             [-18.46, -10.6, 3, 3],
             [-26.14, 26.29, 3, 3],
             [-31.9, -10.77, 3, 3]],
 'anchor': [8.75, 20, 9.8],
 'clear': [[-5, 27, 28, 24], [6, 4, 8, 44], [-25, -5, 16, 60]]}


def awning(m, face, s, z, w, depth, fall, canvas, stripe=None, count=12):
    """Sloped fabric roof with a short valance."""
    n=count if stripe and m.detail else 1
    for j in range(n):
        a,b=s+w*(j/n-.5),s+w*((j+1)/n-.5)
        paint=canvas if j%2==0 else stripe
        u,v=face.pt(a,z-fall,depth),face.pt(b,z-fall,depth)
        m.quad(u,v,face.pt(b,z),face.pt(a,z),paint)
        m.quad(face.pt(a,z-fall-.28,depth),face.pt(b,z-fall-.28,depth),v,u,paint)
    for x in (s-w*.5,s+w*.5):
        m.tri(face.pt(x,z),face.pt(x,z-fall,depth),face.pt(x,z-fall),canvas)


def pickets(m,wall,z,h,color,spacing=1.98,*,base=True):
    """Return rail, top rail and slim metal uprights."""
    wall.box(wall.length/2,z+h-.09,wall.length,.09,.105,color)
    if base:
        wall.box(wall.length/2,z+.18,wall.length,.064,.074,color)
    n=round(wall.length/spacing) if m.detail else 2
    for j in range(max(n,1)+1):
        wall.box(j*wall.length/max(n,1),z,.084,.084,h,color)


def build(m):
    plaster=lit_stone("f8ecd6")
    coral=washed("d93935")
    red="cd3732"
    trim=metal("cc805d")
    shade=window("386665")
    clay=ceramic("bd6643")
    # The two motel wings are at different levels on the uphill parcel.
    for x,y,w,d,z,f in [(-31.86,-10.8,5.66,51.4,3.72,2),(-18.54,-10.61,5.4,51.24,2.62,1),
                        (-25.67,26.61,16.15,20.16,3.66,1),(-4.18,-6.23,8.82,33.6,1.56,1)]:
        h=z+f*3.05
        m.box(x,y,-3.15,w,d,h+3.15,plaster,top="bbb6a2")
        hip(m,x,y,h,w+.64,d+.65,1.08,clay)
        face=m.wall((x+w/2,y-d/2),(x+w/2,y+d/2))
        back=m.wall((x-w/2,y+d/2),(x-w/2,y-d/2))
        for j in range(f):
            back.row(round(d/4.47),z+1.07+j*3.05,1.01,1.31,shade)
        n=round(d/4.55)
        for i in range(f):
            for j in range(n):
                s=(j+.5)*d/n
                face.panel(s-1,z+i*3.05,1.01,2.36,coral,.066)
                face.panel(s+.72,z+i*3.05+.74,1.59,1.57,shade,.082)
                if m.detail:
                    face.panel(s+.72,z+i*3.05+.71,.08,1.59,plaster,.14)
                    face.box(s+.72,z+i*3.05+2.36,2,.68,.13,red,.33)
            face.box(d/2,z+i*3.05-.27,d,1.4,.29,plaster,.68)
            if i:
                pickets(m,m.wall(face.xy(0,1.32),face.xy(d,1.32)),z+i*3.05,1,coral)
    with m.drape():
        for x in (-27.45,-22.7,-14,-10.14):
            for i in range(9):
                m.box(x,-31+i*4.8,.08,.093,4.1,.063,"f9e7d7")
        for x in (-28.66,-15.36):
            for y in (-28,-9,6):
                m.tree(x,y,.12,4.1,"palm")
    # South Congress frontage and lobby.
    m.box(4.15,.04,-2.25,8.77,47.86,5.73,plaster,top="c5b89d")
    east=m.wall((8.54,-23.88),(8.54,23.96))
    east.box(23.9,3.39,48.41,1.36,.49,clay,.22)
    for j in range(13):
        u=(j+.5)*3.67
        east.arch(u,-.36,2.77,3.53,shade,.074,8)
        if m.detail:
            east.panel(u,0,.12,2.78,plaster,.117)
            east.panel(u,1.79,2.73,.12,plaster,.142)
    awning(m,east,42.76,3.38,8.11,1.81,.62,coral,plaster,18)
    # Surveyed freeform pool within the terrace.
    pool=[(2,31.7),(.3,37),(-1.4,38.5),(-3.5,39.5),(-4.5,39.3),(-5.6,37.8),
          (-5.1,33.5),(-6.3,32.4),(-9.9,31.3),(-10.2,28.3),(-8.7,24.4),
          (-6.2,23.4),(-4.7,23.4),(-.8,25.4),(1.2,27.9)]
    m.box(-5.22,30.89,-2,21.55,19.11,3.74,"ddbea0",top=pavers("ebc8ac"))
    m.prism(scale(pool,1.076,-4,31),1.74,1.97,plaster)
    m.cap(pool,2,water("49bfc9"))
    m.box(-13.88,30,1.76,2.6,12,1.32,coral)
    m.box(-13.88,30,4.72,4.4,12.6,.29,plaster)
    for y in range(25,37,2):
        m.box(-12.32,y,1.74,.13,.12,3.02,red)
        m.box(-12.55,y,1.76,.15,.7,1.27,plaster)
    for x,y in [(-8.8,35.1),(-1.34,22.69),(3.45,26.45),(3.54,35.27)]:
        m.column(x,y,1.74,.061,2.59,"e9e5df",6)
        n=12
        for j in range(n):
            def at(i):
                return x+1.54*cos(i*tau/n),y+1.54*sin(i*tau/n),4
            m.tri(at(j),at(j+1),(x,y,4.66),plaster if j%2 else red)
        if m.detail:
            for side in (-1,1):
                m.box(x-.11,y+1.13*side,1.74,2.02,.71,.31,red,.22)
                m.box(x+.65,y+1.13*side+.13,2.04,.48,.68,.23,plaster,.22)
    # Unlettered neon pylon.
    m.box(9.44,19.37,-2.6,1.14,.84,9.7,coral)
    m.box(9.44,19.37,4.2,6.28,.58,2.57,coral)
    m.box(9.44,19.37,6.76,2.2,.51,2.34,coral)
    m.ellipsoid(9.44,19.37,9.07,1.09,.26,1.24,coral,14,7)
    for s in (-1,1):
        for z in (4.39,6.54):
            m.box(9.44,19.37+s*.318,z,5.99,.086,.122,lit("ffdf87"))
        m.box(9.44+s*.93,19.37,6.76,.136,.56,2.23,lit("ffb96e"))
        m.light(9.54,19.37+s*1.2,6.48,5.53,"ff5c40")
    for x,y in [(-14,17),(-12,39),(4,30),(-9,-22),(-26,15),(-24,-14)]:
        with m.drape():
            m.tree(x,y,.07,9.1,"palm")
    m.light(-4,29,3.12,8.1,"85edf4")
    for j in range(7):
        m.light(9.34,-21+j*6.93,2.74,4.26,"ffc88b",True)
