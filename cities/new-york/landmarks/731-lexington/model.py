"""Bloomberg Tower, Beacon Court and the lower Third Avenue wing."""
from art import curtain, glass, metal, rectangle, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="731 Lexington Avenue", at=[-73.96763161, 40.7615927], angle=-29.060,
             group="tower", order=155, detail=84, view=[-38, -1, 134, 16.64, 54.0, -94],
             anchor=[-38, -1, 286], replace=[[-0.81, 0.73, 9, 9]])


def build(m):
    trim, line = metal("c1ced1"), metal("73919f")
    left = [(-63,-30),(-1,-30),(1,-17),(-2.5,-10),(-2.5,-1),(1,6.6),
            (7,9.2),(7,23.8),(.8,23.8),(.8,30),(-63,30)]
    right = [(14,-16.7),(15,-28),(20,-28),(20,-30),(63,-30),(63,30),
             (14,30),(14,23.8),(7,23.8),(7,9.2),(13,7),(17.5,-1),(17,-11)]
    for plan in (left,right):
        arcade(m, plan, 8, "7f908f", warm("465d6b"), bay=5, margin=.12)
        facade(m, plan, 8, 26, curtain("69939c"), line, bay=2.8, floors=4, belt=.61)
    # A glazed drum embraces the oval entry drive and unites the blocks.
    drum = [(-9,-22),(1,-22),(1.6,-17),(-2,-9),(-2,-2),(2,6),(7,8.4),(14,6),
            (18,-2),(18,-10),(14,-17),(15,-22),(24,-21),(24,20),(8,23.5),(-9,20)]
    facade(m, drum, 26, 35, glass("5a8087"), trim, bay=2.2, floors=3)
    facade(m, rectangle(42,-1,36,49), 26, 43, curtain("6e929d"), trim, floors=4, bay=2.4)
    mechanical(m,42,-1,43,23,37,9.8,"93a0a1",vents=4)
    z = 26
    for width,depth,x,up,n in ((50,49,-34,50,5),(43,40,-33,145,22),
                               (37.6,32,-37,208,15),(37.3,25,-38,239,8)):
        plan = rectangle(x,-1,width,depth)
        facade(m, plan, z, up, curtain("6e99a9"), line, bay=2.1, pier=.14,
               floors=n, belt=1.04, rail=trim, crown=trim)
        z = up
    top = rectangle(-38,-1,37.3,25)
    facade(m, top, z, 246, washed("77c2cb"), trim, bay=2.17, floors=6, belt=.26, cap="94adb6")
    m.column(-39,-1,246,.83,15,trim,8,upper=.54)
    m.column(-39,-1,261,.51,25,metal("768b94"),7,upper=.18)
    m.light(-39,-1,286,6,"ff977a",True)
