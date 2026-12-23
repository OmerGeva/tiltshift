"""John Bremond Jr. House · Austin, Texas."""
from math import cos, sin, sqrt, tau
from art import ashlar, glass, leaf, lit_stone, metal, rectangle, shingle, warm
from details import hip, pediment, roundel, sash, shrub

PLACE = {'name': 'John Bremond Jr. House',
 'at': [-97.7461364, 30.27039882],
 'angle': -22.23,
 'group': 'attraction',
 'order': 69,
 'view': [0.44, -0.44, 7.39, 20.185, 43, -53.77],
 'detail': 67,
 'replace': [[-0.07, 0.57, 3, 3]],
 'anchor': [-0.4, 0.37, 17.32]}


def pickets(m,wall,z,h,color,spacing=1.98,*,base=True,end=True):
    """Return rail, top rail and slim metal uprights."""
    wall.box(wall.length/2,z+h-.09,wall.length,.09,.105,color)
    if base:
        wall.box(wall.length/2,z+.18,wall.length,.064,.074,color)
    n=round(wall.length/spacing) if m.detail else 2
    # End shared runs with a single post at the junction.
    for j in range(max(n,1)+int(end)):
        wall.box(j*wall.length/max(n,1),z,.084,.084,h,color)


def flowerbed(m,x,y,z,rx,ry,bloom,seed=0,*,mulch="638644",curb="c8ad86"):
    """An oval bed with clusters of color raised above the leaf plane."""
    n=16 if m.detail else 9
    ring=[(x+rx*cos(i*tau/n),y+ry*sin(i*tau/n)) for i in range(n)]
    m.prism(ring,z-.21,z+.19,curb,mulch)
    if m.detail:
        for j in range(min(19,round(rx*ry*2)+2)):
            a=j*2.39996+seed
            r=.85*sqrt((j+1)/(min(19,round(rx*ry*2)+2)))
            u,v=x+r*rx*cos(a),y+r*ry*sin(a)
            w=.24+.16*abs(sin(a*3))
            m.dome(u,v,z+.16,w,.39,leaf(mulch),5,2)
            m.dome(u+w*.13,v,z+.45,w*.8,.22,bloom if j%3 else "ffd889",5,2)


def build(m):
    body=ashlar("d2b59a")
    trim=lit_stone("f4e3c9")
    stone="f7ebd9"
    slate=shingle("596675")
    accent=shingle("916454")
    iron=metal("3e4948")
    pane=warm("415864")
    pine="86513b"
    core=rectangle(-.82,1.01,14.9,15.66)
    m.prism(core,-2.31,10.18,body)
    for z in (1.41,5.63,9.81):
        for f in m.walls(core):
            f.box(f.length/2,z,f.length+.46,.45,.29,trim)
    for k,f in enumerate(m.walls(core)):
        n=4 if k%2 else 3
        for j in range(n):
            u=f.length*(j+.5)/n
            for z in (2.09,6.35):
                if k==1 and j==1 and z<4:
                    f.arch(u,1.68,2.63,3.65,trim)
                    f.arch(u,1.68,2.23,3.39,pane,.11)
                    f.panel(u,1.68,2.12,2.43,pine,.19)
                    f.panel(u,1.68,.1,2.43,trim,.23)
                else:
                    sash(f,u,z,1.57,2.94,pane,stone)
                    if m.detail:
                        for sign in (-1,1):
                            f.panel(u+sign*1.22,z+.17,.52,2.59,iron,.11)
        if m.detail:
            for j in range(13):
                f.box((j+.5)*f.length/13,9.52,.19,.56,.39,stone,.14)
    # Double gallery following the obtuse corner.
    deck=[(-6.26,-8.91),(7.42,-8.91),(9.54,-6.95),(9.54,6.13),(6.54,6.13),(6.54,-6.77),(-6.26,-6.77)]
    m.prism(deck,-1.63,1.65,body,cap="e2cdb1")
    m.prism(deck,5.69,5.93,trim,cap="dcc9b4",bottom=True)
    m.prism(deck,9.86,10.26,trim,cap=slate,bottom=True)
    for k,f in enumerate(m.walls(deck)[:3]):
        count=(4,1,4)[k]
        pitch=f.length/count
        for i in range(count+(1 if k==2 else 0)):
            s=i*pitch
            f.box(s,1.65,.161,.166,8.21,iron,-.14)
            for z in (1.65,5.93):
                f.box(s,z,.32,.33,.41,iron,-.14)
                f.box(s,z+3.59,.36,.34,.18,iron,-.14)
                if m.detail:
                    for side in (-1,1):
                        if (side>0 and i==count) or (side<0 and i==0):
                            continue
                        m.wire(f.pt(s,z+3.05,-.13),f.pt(s+side*.67,z+3.88,-.13),.061,iron)
                        roundel(f,s+side*.24,z+3.54,.139,"a8947a",iron,-.07,.071,8)
        for z in (1.65,5.93):
            for i in range(count):
                if z<3 and i==1 and k==2:
                    continue
                a=i*pitch
                b=a+pitch
                g=m.wall(f.xy(a,-.13),f.xy(b,-.13))
                pickets(m,g,z,1.05,iron,.51,end=i==count-1 or (k==2 and i==0 and z<3))
                if m.detail:
                    for j in range(5):
                        u=(j+.5)*pitch/5
                        for t in (-1,1):
                            m.wire(g.pt(u+t*.235,z+.89),g.pt(u-t*.235,z+.28),.036,iron)
        f.box(f.length/2,9.57,f.length,.16,.32,iron,-.1)
    for j in range(9):
        m.box(9.69+.339*j,-2.12,-1.23,.414,3.31+j*.13,2.78-.194*j,body,top=stone)
    # Faceted two-pitch mansard with a slate stripe and a narrow crest.
    x,y=-.2,.53
    lower=rectangle(x,y,16.99,18.19)
    mid=rectangle(x,y,15.91,17.11)
    band=rectangle(x,y,15.62,16.82)
    high=rectangle(x,y,14.78,15.95)
    m.prism(lower,10.19,12.09,slate,roof=mid,cap=False,bottom=True)
    m.prism(mid,12.09,12.48,accent,roof=band,cap=False)
    m.prism(band,12.48,14.37,slate,roof=high,cap="777977")
    for f in m.walls(high):
        f.box(f.length/2,14.24,f.length+.21,.28,.26,trim)
        pickets(m,f,14.47,.61,iron,.73,end=False)
    for k,f in enumerate(m.walls(lower)):
        for j in range(3):
            s=f.length*(j+.5)/3
            size=2.57 if j==1 else 1.94
            h=3.59 if j==1 else 3.07
            f.box(s,10.37,size,1.69,h,trim,-.58)
            sash(f,s,10.56,size*.63,h-.44,pane,stone,.32)
            pediment(f,s,10.43+h,size+.48,.93,trim,iron,.36)
            for sign in (-1,1):
                f.box(s+sign*(size/2-.09),10.4,.21,.34,h,stone,.33)
    for x,y in [(-5.78,-4.03),(-5.38,5.21),(4.71,5.63)]:
        m.box(x,y,13.96,1.21,1.31,2,body)
        m.box(x,y,15.96,1.52,1.57,.29,trim,top="79746f")
    m.box(.07,.74,14.37,4.78,4.14,.4,iron)
    hip(m,.07,.74,14.77,4.75,4.11,1.09,glass("92b5bd"))
    m.light(8.9,-2.11,4.47,4.52,"ffcc86",True)
    m.light(2.55,-8.06,4.09,4.49,"ffc186")
    if m.detail:
        with m.drape():
            for j in range(12):
                shrub(m,-4.77+1.04*j,-9.74,.19,.71,"647b4e")
            for v in (-6.1,2.89):
                flowerbed(m,11.24,v,.19,1.08,2.16,"e2ab70",int(v))
