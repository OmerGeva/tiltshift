"""A bronze sawtooth front steps down into planted terraces on Fifth Avenue."""
from art import curtain, glass, metal, rectangle, turf, warm
from architecture import arcade, facade, mechanical

PLACE = dict(name="Trump Tower", at=[-73.97387767, 40.76232789], angle=-28.900,
             group="tower", order=178, detail=84, view=[0, 0, 109.8, 17.07, 48.0, -110],
             anchor=[0, 0, 203.3], replace=[[-0.9, -0.72, 9, 9]])

SITE = [(11.2, 17.7), (-26.2, 17.7), (-26.2, -17.7), (26.2, -17.7), (26.2, 12.0), (11.2, 12.0)]


def build(m):
    bronze, trim = metal("997357"), metal("645850")
    arcade(m,SITE,8.2,bronze,warm("5e5143"),bay=4.2,margin=.16)
    facade(m,SITE,8.2,15.9,glass("5a5049"),bronze,bay=2.5,floors=2)
    east = rectangle(21.5,1.4,8.7,20)
    facade(m,east,15.9,29.4,curtain("56504b"),trim,bay=2,floors=4)
    plan = [(-25.6,16.9),(-25.6,7.4)]
    for j in range(1,7):
        x = -25.6+3.8*j
        plan.extend([(x,7.4-4.16*(j-1)),(x,7.4-4.16*j)])
    plan.extend([(10,-17.56),(10,-14),(13.6,-14),(13.6,-9.9),(17.2,-9.9),(17.2,5.2),
                 (13.7,5.2),(13.7,10.8),(10,10.8),(10,16.9)])
    facade(m,plan,15.9,201.5,curtain("444851"),trim,bay=1.93,pier=.16,
           floors=54,belt=.41,rail=bronze,cap="65686b",crown=bronze)
    # Terraces meet the receding corner one bay at a time.
    for j in range(6):
        width = 22.8-j*3.8
        y = -17.56+4.16*j
        up = 21.2+4.36*j
        m.box(-25.6+width/2,y+2.08,15.9,width,4.16,up-15.9,glass("65544a"),
              top=turf("748257"),bottom=False)
        m.tree(-23.7,y+2.08,up,4+j%3*.78,"oak")
        if m.detail and j<4:
            m.tree(-26.9+width,y+2.08,up,3.4,"oak")
    mechanical(m,.4,-2.5,201.5,10,14,1.8,"645f58")
