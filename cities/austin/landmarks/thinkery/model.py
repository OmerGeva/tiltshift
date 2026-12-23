"""Thinkery · Austin, Texas."""
from art import brass, metal, pavers, scale, warm, washed
from bridges import girder

PLACE = {'name': 'Thinkery',
 'at': [-97.70491879, 30.2975983],
 'angle': -29.35,
 'group': 'attraction',
 'order': 53,
 'view': [0, 0, 5.9, 19.074, 46, 83.35],
 'detail': 67,
 'replace': [[2.61, -2.58, 3, 3], [-12.98, 11.2, 3, 3]],
 'clear': [[0, -16, 51, 24], [-14, 9, 17, 30]],
 'anchor': [-11.7, -18, 16.34]}


def canopy(m,face,s,z,w,d,trim,soffit, *, posts=True):
    """A lit overhang with an edge beam and optional streetfront posts."""
    face.box(s,z,w,d,.31,trim,d/2,top=soffit)
    if posts:
        for side in (-1,1):
            u=s+(w/2-.27)*side
            x,y=face.xy(u,d-.28)
            m.column(x,y,-.54,.135,z+.54,trim,6)
            if m.detail:
                m.column(x,y,-.54,.21,1.56,trim,8)
    if m.detail:
        n=max(1,round(w/3))
        for j in range(n):
            u=s+w*((j+.5)/n-.5)
            x,y=face.xy(u,d*.57)
            m.light(x,y,z-.23,min(6,d*1.9),"ffbd76",True)


def storefront(m, wall, s, z, w, h, count, trim, pane, *, entry=(), out=.075):
    """Transomed front with recessed double doors in selected bays."""
    bay=w/count
    for i in range(count):
        x=s-w/2+bay*(i+.5)
        sill=.08 if i in entry else .39
        wall.panel(x,z+sill,bay-.16,h-sill,pane,out)
        if i in entry or m.detail:
            wall.panel(x,z+sill,.099,h-sill,trim,out+.067)
            wall.panel(x,z+h*.77,bay-.093,.113,trim,out+.074)
        if i in entry and m.detail:
            for sign in (-1,1):
                wall.box(x+sign*.129,z+.95,.05,.09,.52,brass("cfb974"),out+.158)
    for j in range(count+1):
        wall.box(s-w/2+j*bay,z,.161,.19,h+.12,trim,out+.089)
    wall.box(s,z+h,w+.19,.32,.13,trim,out+.057)


def pickets(m,wall,z,h,color,spacing=1.98,*,base=True):
    """Return rail, top rail and slim metal uprights."""
    wall.box(wall.length/2,z+h-.09,wall.length,.09,.105,color)
    if base:
        wall.box(wall.length/2,z+.18,wall.length,.064,.074,color)
    n=round(wall.length/spacing) if m.detail else 2
    for j in range(max(n,1)+1):
        wall.box(j*wall.length/max(n,1),z,.084,.084,h,color)


def build(m):
    vermilion=washed("ee3c27")
    ruby="b9201a"
    steel=metal("4f5b5c")
    pale=metal("e4e5d9")
    gray="948e83"
    panes=warm("387080")
    m.box(-14.74,6.99,-1.48,13.22,34.71,1.81,gray,top=pavers("d4ba88"))
    m.box(-.61,-18.16,-1.64,45.59,16.21,6.03,panes,top=False)
    m.box(5.78,.33,-2.01,28.74,52.01,12.53,gray,top="cacbc0")
    m.box(17.51,5.2,-1.94,11.79,42.37,12.49,gray,top="cdccc0")
    m.box(17.51,14.44,4.32,12.14,7.34,6.73,pale,top=steel)
    for x,y,w,d in [(5.69,18.33,10.67,7.3),(8.3,1.37,10.81,14.01)]:
        m.box(x,y,10.58,w,d,1.21,pale,top=steel)
        if m.detail:
            for j in range(3):
                m.column(x,y-d/3+j*d/3,11.81,1.17,.42,"858d8e",12,cap=gray)
    # Bright steel veil wraps an angled landmark at the entrance.
    plan=[(-23.42,-25.97),(-21.71,-26.51),(-.67,-26.51),(-1.68,-10.16),
          (-18.62,-10.16),(-23.42,-11.61)]
    m.prism(plan,4.42,14.58,vermilion,cap=False,bottom=True)
    inner=scale(plan,.961,-12,-18)
    m.sides(plan,14.58,inner,14.65,"fb5540")
    m.sides(inner,14.65,inner,11.03,ruby)
    m.cap(inner,11.03,steel)
    m.box(9.79,-18.24,4.32,21.12,16.62,6.47,ruby,top="acb1a8")
    for f in m.walls(plan):
        n=max(1,round(f.length/.42))
        if m.detail:
            for j in range(n):
                f.box((j+.5)*f.length/n,4.52,.05,.095,9.97,"d0291a",.045)
    lobby=m.wall((-23.46,-26.29),(19.97,-26.29))
    storefront(m,lobby,21.75,.49,43.2,3.89,18,pale,panes,entry=[4,5,6])
    canopy(m,lobby,13.11,3.71,15.27,2.96,steel,pale,posts=False)
    right=m.wall((-.69,-26.57),(20.2,-26.57))
    for s in (2,6.51,11.03,15.55):
        right.box(s,5.01,3.95,.17,3.34,steel,.19)
        right.panel(s,5.31,3.58,2.77,panes,.31)
    court=m.wall((-8.67,26.29),(-8.67,-10.23))
    storefront(m,court,18.28,.47,35.77,4.39,12,steel,panes,entry=[2,9])
    court.box(18.28,4.69,35.86,.41,.48,vermilion,.16)
    court.row(12,5.33,3.28,2.37,panes,.41)
    rear=m.wall((23.4,26.49),(-8.7,26.49))
    for z in (1.18,5.55):
        rear.row(9,z,3.41,2.84,panes,.78)
    for f in (m.wall((20.21,-26.42),(20.21,-15.84)),m.wall((23.49,-15.83),(23.49,26.49))):
        for z in (1,5.68):
            f.row(max(2,round(f.length/3.8)),z,2.86,1.98,panes)
        f.box(f.length/2,9.64,f.length,.51,1,vermilion,.18)
    for j in range(19):
        m.box(-14.91,8-j*.48,.34+.243*j,2.06,.52,.28,"f85736")
    for x in (-15.92,-13.91):
        girder(m,(x,8,1.32),(x,-1.11,5.84),.14,.14,vermilion)
    m.box(-12.41,-1.83,4.61,7.26,2.1,.36,ruby)
    for y in (-6.37,13.43,21.1):
        m.tree(-17.68,y,.34,6.46,"elm")
    for x in (-21.32,2.04,14.63):
        m.tree(x,-29.73,.17,5.76,"oak")
        m.light(x,-27.53,3.8,6.12,"ffbd78",True)
    if m.detail:
        for i in range(11):
            x=-11.67-1.43*(i%5)
            y=15.11+1.36*(i//5)
            m.column(x,y,.34,.57,.54+.28*(i%4),["f6b844","7fa659","319399"][i%3],9)
        for y in (-5,9,22):
            m.light(-8.93,y,3.73,5.86,"ffc271")
        pickets(m,m.wall((-21.12,23.42),(-21.12,-9.74)),.33,1.98,steel,.33)
