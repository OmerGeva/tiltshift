"""A residential infill facade. Heights and offsets follow the eight CityGML
roof faces, aligned to the current OTI footprint. The two wings are unequal."""
from art import brick, masonry, glass, window, warm, lit

PLACE = dict(name="22 Chelsea", group="detail", order=80, at=[-73.99561331,40.74301872],
             angle=-29.12, view=[0,5.5,24,19.35,50,-149],
             replace=[[0,0,12,19]],detail=24)
BRICK="b46350"
TRIM="d78466"
COPING="f0cfad"
GLASS=glass("698797")
STEEL="484246"


def build(m):
    # Dimensions in the Manhattan grid, positive y toward the street.
    m.box(0,-.685,.05,14.86,13.27,43.36,brick(BRICK) if m.detail else masonry(BRICK),top="c9beb0")
    wings=[(-3.62,8.105,7.62,4.31,31.89),(3.81,8.105,7.24,4.31,33.92),
           (-3.70,-8.79,7.46,2.94,34.21),(3.73,-8.79,7.4,2.94,31.32)]
    for x,y,w,d,h in wings:
        m.box(x,y,0,w,d,h,brick(BRICK) if m.detail else masonry(BRICK),top="cbbcaa")
        m.box(x,y,h-.08,w+.09,d+.09,.15,COPING)
    m.box(.17,-1.1,43.41,6.19,3.03,2.48,"945e51",top="c3bdb2")
    m.box(-5.64,-.52,43.41,3.57,3.95,3.87,"a6614b",top="d4cbba")
    if not m.detail:
        return
    # Street-facing bays and canopy, seen from the north.
    f=m.wall((7.43,10.275),(-7.43,10.275))
    for x in (.18,4.32,9.3,9.77,10.24,14.66):
        f.box(x,3.9,.11,.14,(33.76 if x<7.24 else 31.78)-3.9,TRIM,.055)
    for j,x in enumerate([2.15,6.87,12.42]):
        for i in range(9):
            z=4.76+i*3.10
            if i==8 and j==1:
                for d in [-.93,.93]:
                    pane(f,x+d,z,1.13,1.7,GLASS)
            else:
                pane(f,x,z,(3.07,3.43,2.78)[j],1.69,
                     window("87a5b1") if (i*7+j*3)%8<3 else GLASS)
            f.panel(x,z-.78,1.26,.40,"673e39",.045)
            for a in range(3):
                f.panel(x,z-.72+.10*a,1.12,.035,"906459",.072)
    pane(f,2.15,32.13,2.68,1.22,GLASS)
    for x in (2.24,4.37,6.50,8.63):
        pane(f,x,.88,1.13,2.38,warm("485d66"))
        f.box(x,.78,1.39,.28,.13,COPING,.135)
    f.panel(.65,.08,1.13,3.4,"774034")
    f.panel(12.37,.06,4.28,3.63,warm("34494e"),.14)
    for x in (10.43,11.31,12.39,13.48,14.32):
        f.panel(x,.09,.067,3.48,"e6e1d2",.21)
    for z in (1.02,1.82,2.66,3.5):
        f.panel(12.37,z,4.08,.064,"eee1ca",.22)
    f.box(12.41,3.48,4.77,2.68,.58,"413c3b",1.24)
    for u in (10.76,14.06):
        for z in (3.68,3.78): f.panel(u,z,1.06,.036,"e1d4b8",2.591)
    for u in (10.03,14.79):
        m.beam(f.pt(u,4.04,2.51),f.pt(u,5.27,.11),.042,"464342",5)
    m.light(*f.xy(12.41,1.32),3.44,5.85,"ffd9a1")
    for i in range(7):
        for j in range(3):
            f.box(9.4+.19*j,.99+i*.275,.156,.13,.222,TRIM if (i+j)%2 else BRICK,.09)
    for x in (10.47,11.49,12.51,13.53,14.38):
        m.column(*f.xy(x,2.18),3.428,.10,.07,lit("ffe3ad"),8)
    # Recessed penthouse and open terraces.
    for a,b in [((7.43,5.96),(-7.43,5.96)),((-7.43,-7.33),(7.43,-7.33))]:
        wall=m.wall(a,b)
        for j in range(5):
            for i in range(3):
                pane(wall,1.6+j*2.92,34.21+3.13*i,2.24,2.31,
                     window("7593a2") if (j+i*2)%5<2 else GLASS)
    rear=m.wall((-7.43,-10.27),(7.43,-10.27))
    for i in range(10):
        rear.row(5,.96+3.07*i,1.72,1.78,lambda j: GLASS if (i+j)%3 else window("667c87"))
    for x,y,w,d,h in wings:
        for wall in m.walls([(x-w*.5,y-d*.5),(x+w*.5,y-d*.5),(x+w*.5,y+d*.5),(x-w*.5,y+d*.5)]):
            wall.box(wall.length/2,h+1.08,wall.length,.047,.06,STEEL)
            for i in range(6):
                wall.box(i*wall.length/6,h,.042,.042,1.09,STEEL)
    for x in (-7.39,7.39):
        m.box(x,-.65,43.41,.16,13.27,.53,TRIM)
    for y in (-7.28,5.94):
        m.box(0,y,43.41,14.86,.12,.51,TRIM)


def pane(w,s,z,width,h,tint):
    w.panel(s,z-.055,width+.13,h+.13,"743c33",.02)
    w.panel(s,z,width,h,"e2dacc",.059)
    w.panel(s,z+.065,width-.145,h-.14,tint,.091)
    if width>=2.2:
        for x in (-width*.245,width*.245):
            w.panel(s+x,z,.058,h,"e2dacc",.132)
