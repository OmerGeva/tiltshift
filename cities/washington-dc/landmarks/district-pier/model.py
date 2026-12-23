"""District Pier and the glass Dockmaster Building."""
from art import rectangle, metal, glass, lit, pavers
from architecture import facade
from details import lamp, bench

PLACE = dict(
    name='The Wharf · District Pier',
    at=[-77.0262264, 38.8792701],
    angle=44.15,
    group='attraction',
    order=83,
    detail=62,
    replace=[[-66.71, -2.24, 4, 4]],
    pierCut=[[-17.4, -1.61, 138.63, 21.28]],
    view=[-17.4, -1.73, 4.3, 18.157, 59, -25.15],
)


oak = "a78462"
steel = metal("485761")
white = "eee7da"
pane = glass("6894a7")


def build(m):
    def center(x):
        return -1.57+.012*x
    ring = [(-86.08,-5.71),(-83.28,-11.63),(51.27,-10.21),(51.02,8.42),
            (-59.11,6.67),(-83.21,6.63),(-86.04,.82)]
    m.prism(ring,1.26,2.2,"746458",pavers("b89472"),bottom=True)
    for sign in (-1,1):
        m.beam((-83.47,center(-83.47)+sign*8.88,2.3),
               (49.64,center(49.64)+sign*8.88,2.3),.18,steel,5)
        for k in range(18):
            x = -83.47+k*7.83
            y = center(x)+sign*8.88
            m.column(x,y,-2,.67,4.41,"695646",8)
            m.column(x,y,2.41,.57,.26,steel,8)
            if k<17:
                m.wire((x,y,3.47),(x+7.83,y+.094,3.47),.063,steel)
            m.box(x,y,2.41,.139,.17,1.11,steel)
            if k%3==0 and k>3:
                lamp(m,x,y-1.26*sign,2.21,5.72)
                if m.detail:
                    bench(m,x+4.17,y-1.82*sign,2.21,3.74)
            if k%4==1:
                m.column(x,y+1.26*sign,-1,.61,4.47,"383c42",8)
        if m.detail:
            for j in range(44):
                x = -82.3+j*3.06
                m.box(x,center(x)+sign*4.29,2.19,.07,8.56,.052,"8a7057")
    # Low glass room and sheltered terrace at the head of the pier.
    facade(m,rectangle(-66.7,-2.24,26.21,12.77),2.21,8.11,pane,steel,bay=2.33,pier=.21,cap=oak)
    m.box(-66.74,-2.07,8.11,28.51,15.28,.63,white,top="737b7b")
    m.box(-67.04,-2.17,8.74,16.61,5.21,.56,steel,top=pane)
    for j in range(7):
        x = -78.78+4.02*j
        m.column(x,5.87,2.21,.19,5.27,white,6)
        m.box(x,4.96,7.46,.24,3.01,.29,white)
    for k in range(6):
        m.box(-66.73,3.47+.52*k,7.69,25.08,.37,.19,white)
    m.light(-66.73,4.49,5.18,12.43,"ffce8d")
    # Suspended strings of white bulbs above the central promenade.
    for x in (-40.17,-16.17,7.83,31.83):
        for side in (-1,1):
            m.column(x,center(x)+side*7.57,2.19,.15,7.87,steel,6)
        if m.detail:
            for j in range(-6,6):
                def pt(i):
                    return (x,center(x)+i*7.57/6,8.69+1.37*(i/6)**2)
                m.wire(pt(j),pt(j+1),.029,steel)
                m.column(*pt(j),.149,.19,lit("ffdc94"),5)
