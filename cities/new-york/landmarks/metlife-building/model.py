"""Park Avenue's octagonal wall of offices, behind Grand Central Terminal."""
from art import glass, metal, warm, curtain, lit, window, masonry, rectangle, scale
from architecture import ribbon, fins

PLACE=dict(name="MetLife Building",group="tower",at=[-73.97665286,40.7535219],
           angle=-29.11,order=29,replace=[[0,0,73,91]],detail=44,frame=401,
           view=[.4,-14,140,16.84,64,27])
RING=[(-45.4,-26.6),(-17.1,-34.3),(17.6,-34.3),(45.4,-26.1),
      (45.4,1.1),(19.1,8.7),(-17.1,8.7),(-45.4,.8)]
LIME="e5d3bb"
PEARL="f9ecd7"
SLATE="585e6b"
TRUSS=metal("a1a6a8")
SASH=glass("394b5f")


def build(m):
    a=rectangle(.07,0,90.28,112.3)
    m.prism(a,-.56,30.63,masonry("c8b6a5"),cap="aca8a2")
    b=rectangle(.28,1.86,78.48,80.39)
    m.prism(b,30.62,38.15,masonry("c3b1a3"),cap="a6a29b")
    m.prism(RING,38.14,233.1,curtain("505865") if not m.detail else SASH,cap=SLATE)
    fins(m,RING,RING,38.11,233.1,SLATE,.48)
    ribbon(m,RING,RING,38.14,233.09,49,LIME,1.28,.18,far=2)
    m.prism(RING,233.09,242.43,"333947",cap="c9c7bb")
    m.prism(scale(RING,1.017,0,-13),242.28,242.91,SLATE,cap="c9c7be")
    for z in (81.73,185.33):
        m.prism(scale(RING,1.029,0,-13),z,z+6.16,"313949",cap="c5bbac")
    for k,w in enumerate(m.walls(RING)):
        n=round(w.length/1.53)
        d=w.length/n
        if not m.detail:continue
        for j in range(n):
            s=(j+.5)*d
            if k not in (1,5):w.panel(s,233,.4,9.2,SLATE,.42)
            for i in range(49):
                if i in (11,37):continue
                v=((i*19+j//3*31+k*213+1)**3+3*j+(i*11)%17)%53
                c=warm("42474c") if v<7 else window("596466") if v<11 else glass("485566") if v<39 else SASH
                w.panel(s,38.95+i*3.978,d*.81,2.49,c,.051)
            w.panel(s-.5*d,38.13,d*.134,194.99,"87776c",.097)
        for z in (81.72,185.32):
            for j in range(0,n,3):
                w.box((j+.5)*d,z,.87,.84,6.67,LIME,.74)
        w.box(w.length/2,232.62,w.length+.41,.84,1.02,LIME,.32)
        for j in (0,1):
            m.light(*w.xy(w.length*(j+.5)/2,3.4),242,15,"ded7c9")
    if m.detail:
        m.box(2,-13.3,242.86,36,32,.63,PEARL)
        for side in (-1,1):
            for y in (-20,-14,-8):
                m.box(32*side,y,242.87,11.04,5.2,1.44,TRUSS)
                for x in (29.4,34.5):m.column(x*side,y,244.27,1.77,.22,"647382",12)
        for x in range(-35,42,5):m.box(x,49.4,30.63,4.78,6.9,2.59,TRUSS)
