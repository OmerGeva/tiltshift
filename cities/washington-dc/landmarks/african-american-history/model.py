"""Three flared tiers of bronze over a glazed lobby."""
from art import rectangle, edges, along, metal, curtain, glass, warm, brass, washed
from architecture import facade

PLACE = dict(
    name='National Museum of African American History and Culture',
    at=[-77.03272153, 38.89101512],
    angle=1.07,
    group='museum',
    order=16,
    detail=62,
    replace=[[0.04, 0.44, 4, 4]],
    clear=[[0, 0, 61, 73]],
    view=[0.0, -1.92, 14.67, 18.279, 56, -34.07],
)


bronze = metal("9a6445")
shadow = "402c2a"
gold = brass("bb8356")


def corona(m,z):
    lower = rectangle(0,4.2,56.26,54.9)
    upper = rectangle(0,4.2,64.46,63.1)
    m.prism(lower,z,z+8.38,washed("83553b"),cap="473839",roof=upper,bottom=True)
    for (a,b),(c,d) in zip(edges(lower),edges(upper)):
        def pt(u,t):
            x,y = along(along(a,b,u),along(c,d,u),t)
            return x*1.003,4.2+(y-4.2)*1.003,z+t*8.38
        count = 24 if m.detail else 12
        for i in range(count):
            s,e = (i+.09)/count,(i+.91)/count
            m.quad(pt(s,.05),pt(e,.05),pt(e,.949),pt(s,.949),
                   warm("51392c") if (i*5)%7<3 else shadow)
            if m.detail:
                # An original repeating trellis, deliberately abstract.
                for k in range(3):
                    v,w = (.05+k*.30),(.05+(k+1)*.30)
                    for side in (-1,1):
                        s0,s1 = (s,e) if side<0 else (e,s)
                        a1,b1 = pt(s0,v),pt(s1,w)
                        m.wire((a1[0]*1.003,a1[1]*1.003,a1[2]),(b1[0]*1.003,b1[1]*1.003,b1[2]),
                               .152,gold if not k%2 else bronze)
        for a0,b0 in ((.008,.04),(.957,.998)):
            m.quad(pt(0,a0),pt(1,a0),pt(1,b0),pt(0,b0),bronze)


def build(m):
    m.box(0,4,-4,63,62,4.64,"63544a")
    facade(m,rectangle(0,4.2,54,52.6),.64,6.7,curtain("536d76"),"302c27",
           bay=2.74,pier=.29,floors=1,cap="443632")
    for j in range(3):
        corona(m,6.7+8.6*j)
        if j<2:
            m.box(0,4.2,15.08+8.6*j,55.1,54.2,.22,glass("475662"))
    m.box(0,4.2,32.28,59,57,.21,"66594f",top="928a7e")
    m.box(0,5,32.49,32.1,23,.68,bronze,top="80776d")
    for x in (-10,10):
        m.box(x,7,33.17,10,11.5,1.77,"766a60",top="a89b8b")
    for x in (-23,23):
        m.box(x,-31.5,-3,1.6,12.4,9.1,"47392e")
    # Low porch extending toward the Mall.
    m.box(0,-30.46,5.97,56,17.9,.63,bronze,top="534235")
    m.box(0,-31.5,-3.84,59,16.37,4.13,"b0a797")
    for x in (-20,-10,0,10,20):
        m.light(x,-34,4.71,9,"ffbd70")
    if m.detail:
        for x in range(-24,25,2):
            m.box(x,-30.82,5.83,.21,16.9,.19,gold)
        for x in (-26.2,26.2):
            m.box(x,4.2,32.5,.49,52,.48,bronze)
