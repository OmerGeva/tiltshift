"""Rafael Viñoly's poured concrete lattice. The windbreaks are open
through the model, with the service core set back in the middle."""
from art import rectangle, glass, warm, washed, curtain, metal, glow, masonry, window
from details import planter

PLACE=dict(name="432 Park Avenue", at=[-73.97178658,40.76150742], angle=-28.71,
           group="tower", order=36, replace=[[0,0,22,22],[-30.4,14.6,6,31]],
           view=[-10,6.45,235,16.18,62,156], anchor=[-10,6.45,428], detail=27)
CONCRETE="f1e5cd"
FRAME="b9ad9c"
TRIM=metal("d5d9d7")
SHADE=glass("416774")
GLASS=glass("689396")
STEEL=metal("4d5759")
WARM=glow("ffddb3")
CENTER=(-10.03,6.44)
SIDE=28.48


def base(m):
    wing=[(-34,-6),(-26,-6),(-26,21.1),(3.55,21.1),(3.55,38),(-34,38)]
    m.prism(wing,-1,29.5,masonry("d5ccbc"),cap="a4a4a1")
    m.box(7.8,-15.5,-.7,83,15,.84,"d3c8af")
    for x,y,w,d,h in [(-26,-15.5,15.6,15,17),(37,-13.1,24.1,19.6,12)]:
        m.box(x,y,.14,w,d,h,glass("607788"),top=STEEL)
        m.box(x,y,h+.11,w+.23,d+.18,.61,TRIM)
        if m.detail:
            for wall in m.walls(rectangle(x,y,w,d)):
                n=round(wall.length/3)
                wall.row(n,1,h-1.3,wall.length/n-.21,warm("5e7780"))
    if m.detail:
        for i in range(5):
            planter(m,12+2.43*i,-21.1,.15,.73)
            m.tree(-6+6.1*i,-17.36,.16,6.3,"honeylocust")


def build(m):
    base(m)
    x,y=CENTER
    n=90
    dz=425.5/n
    vents={19+14*i for i in range(5)}
    # A square 3.05 m opening in each 4.75 m module. A pair of
    # spandrels always frames each windbreak, even in the far mesh.
    ring=rectangle(x,y,SIDE,SIDE)
    m.box(x,y,-1,9.14,9.14,426.39,washed("fdf1df"),top="7d7f80")
    for wi,w in enumerate(m.walls(ring)):
        for j in range(7):
            width=.85 if j in (0,6) else 1.7
            s=SIDE*j/6+(.425 if not j else -.425 if j==6 else 0)
            if m.detail:w.box(s,-.93,width,.83,426.43,CONCRETE,-.41)
            else:w.panel(s,-.9,width,426.4,CONCRETE)
        for i in range(n):
            z=i*dz
            vent=i in vents or i-1 in vents
            depth=.81 if vent else .56
            if m.detail:
                w.box(SIDE*.5,z,SIDE-.06,depth,dz-3.05,CONCRETE,-depth*.5+.018)
            else:w.panel(SIDE*.5,z,SIDE,dz-3.05,CONCRETE,.022)
            if vent:
                if m.detail:
                    for a in range(6):
                        s=(a+.5)*SIDE/6
                        w.box(s,z+dz-3.14,3.05,.62,.15,WARM,-.51)
                    w.box(SIDE*.5,z+.68,SIDE,.7,1.06,washed("ffedd8"),-1.6)
                    m.light(*w.xy(SIDE*.5,-7),z+2.51,13,"ffe6c9")
                else:w.panel(SIDE*.5,z+dz-3.05,SIDE,3.05,WARM,-1.46)
            elif m.detail:
                for j in range(6):
                    r=(73*wi+(j//2)*31+i*41+i**2*9+wi*i*79)%101
                    tint=window("607d89") if r<11 else warm("789ca3") if r<19 else GLASS if r>64 else SHADE
                    w.panel((j+.5)*SIDE/6,z+dz-3.08,3.13,3.14,tint,-.35)
            else:
                w.panel(SIDE*.5,z+dz-3.06,SIDE,3.1,warm("638892") if i%5==1 else SHADE,-.21)
    m.box(x,y,424.66,SIDE+.03,SIDE+.03,.84,CONCRETE,top="b9b8b1")
    if m.detail:
        for i in (-1,1):
            m.light(x+i*13,y-i*13,425.66,4.21,"ff523f",True)
        m.box(x,y,425.4,13,9,.38,"a2a19c")
        m.box(-10.03,-10.52,5.2,10.76,5.73,.59,STEEL)
        m.light(-10.03,-9.93,4.84,11,"ffcf82")
