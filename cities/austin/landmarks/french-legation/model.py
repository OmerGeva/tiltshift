"""French Legation State Historic Site · Austin, Texas."""
from math import sin
from art import ashlar, brick, lit_stone, rectangle, shingle, standing_seam, warm
from details import bench, hip, sash, shrub

PLACE = {'name': 'French Legation State Historic Site',
 'at': [-97.73180222, 30.26735323],
 'angle': -11.06,
 'group': 'attraction',
 'order': 56,
 'view': [0.07, -0.41, 3.59, 20.106, 46, 62.06],
 'detail': 67,
 'replace': [[1.64, 1.78, 3, 3]],
 'clear': [[4.8, -1.89, 17, 24], [-6, 4, 12, 14]],
 'anchor': [5.43, -3, 8.19]}


def gable(m,x,y,z,w,d,rise,roof,wall,*,over=.32,across=True):
    """Pair of pitches and end walls on a rectangular plan."""
    def p(u,v,h):
        return (x+u,y+v,z+h) if across else (x-v,y+u,z+h)
    a,b=(w/2,d/2) if across else (d/2,w/2)
    for s in (-1,1):
        m.tri(p(a*s,-b,0),p(a*s,b,0),p(a*s,0,rise),wall)
        k=a+over
        d0=(b+over)*s
        m.quad(p(-k,0,rise),p(k,0,rise),p(k,d0,-over*rise/b),p(-k,d0,-over*rise/b),roof)


def pickets(m,wall,z,h,color,spacing=1.98,*,base=True):
    """Return rail, top rail and slim metal uprights."""
    wall.box(wall.length/2,z+h-.09,wall.length,.09,.105,color)
    if base:
        wall.box(wall.length/2,z+.18,wall.length,.064,.074,color)
    n=round(wall.length/spacing) if m.detail else 2
    for j in range(max(n,1)+1):
        wall.box(j*wall.length/max(n,1),z,.084,.084,h,color)


def build(m):
    chalk=lit_stone("fff7de")
    white="fff6d9"
    brickwork=brick("ad6246")
    slate=shingle("59595a")
    tin=standing_seam("849397")
    green="265541"
    pane=warm("385b64")
    plinth=ashlar("c7b392")
    m.box(5.54,-3.1,-1.43,8.11,12.91,2.27,plinth)
    m.box(5.54,-3.1,.84,8.11,12.91,3.42,chalk,top=False)
    hip(m,5.54,-3.1,4.25,8.72,13.72,3.03,slate,8.3)
    m.box(5.54,-3.1,7.26,.17,8.38,.12,"454847")
    # Dormers face the shaded gallery.
    for y in (-6.78,-3.13,.53):
        m.box(3.43,y,4.87,2.24,1.65,1.37,chalk,top=False)
        gable(m,3.44,y,6.24,2.61,1.74,.71,slate,chalk,across=False,over=.13)
        f=m.wall((2.298,y+.83),(2.298,y-.83))
        sash(f,.83,5.16,.78,1,pane,white,arched=False)
    for y in (-7,1.02):
        m.box(7.26,y,4.11,1.04,.84,3.91,brickwork)
        m.box(7.26,y,7.71,1.26,1.06,.18,plinth)
        m.box(7.26,y,8.02,1.18,.97,.16,brickwork)
    # Tin porch and paler steps.
    m.box(.11,-3.11,.49,3.33,12.96,.35,plinth,top="af9474")
    m.quad((-1.97,-9.81,3.84),(1.81,-9.81,4.42),(1.81,3.66,4.42),(-1.97,3.66,3.84),tin)
    m.box(-1.93,-3.07,3.6,.16,13.56,.26,white)
    for y in [-9.23+j*2.45 for j in range(6)]:
        m.box(-1.36,y,.84,.18,.2,2.89,white)
        m.box(-1.36,y,3.31,.32,.33,.28,chalk)
        m.box(-1.36,y,.84,.27,.28,.51,chalk)
    for y in (-9.24,-6.77,-1.9,.58):
        pickets(m,m.wall((-1.36,y),(-1.36,y+2.45)),.84,.98,white,.21)
    for i in range(5):
        m.box(-1.71-i*.34,-3.13,-.91,.5,2.39,1.67-.154*i,white,top="cdb494")
    for k,f in enumerate(m.walls(rectangle(5.54,-3.1,8.11,12.91))):
        n=5 if k%2 else 3
        for i in range(n):
            s=f.length*(i+.5)/n
            if k==3 and i==2:
                f.box(s,.85,1.55,.16,2.57,green)
                f.panel(s,2.83,1.33,.42,pane,.1)
                continue
            sash(f,s,1.53,.91,1.87,pane,white,arched=False)
            for sign in (-1,1):
                f.box(s+sign*.756,1.56,.36,.13,1.83,green,.072)
        if m.detail:
            for i in range(15):
                f.box(f.length/2,1.11+i*.201,f.length,.039,.027,"dbcdb5",.008)
    m.box(3.61,6.45,-1.04,6.42,5.92,4.9,chalk,top=False)
    gable(m,3.61,6.45,3.86,6.47,5.99,1.95,slate,chalk)
    # Smaller stone kitchen.
    m.box(-6.26,4.91,-1.02,6.22,9.12,4.38,plinth,top=False)
    gable(m,-6.26,4.91,3.36,6.36,9.2,2.31,slate,plinth,across=False)
    m.box(-6.71,9.13,2.98,1.23,1.35,3.43,plinth)
    m.box(-6.71,9.13,6.41,1.47,1.51,.21,brickwork)
    for f in m.walls(rectangle(-6.26,4.91,6.22,9.12)):
        for i in range(2):
            sash(f,f.length*(.31+i*.38),1.19,.94,1.51,pane,green,arched=False)
    for x,y in [(-1.92,-7.88),(-1.92,1.18),(-5.21,-.37),(4.78,-10.41)]:
        m.light(x,y,2.57,4.32,"ffd48b",True)
    with m.drape():
        m.cap(rectangle(.98,-.87,23.05,24.18),.12,"98b167")
        for x,y,h in [(-10.32,-7.76,7.66),(12,-11,9.76),(9,9.8,9.51),(-12,8.12,7.21)]:
            m.tree(x,y,.2,h,"oak")
        if m.detail:
            for i in range(13):
                shrub(m,1.71+i*.72,-10.36,.18,.53+.14*sin(i*3.94),"688543")
            bench(m,-7.18,-6.11,.18,2.6)
