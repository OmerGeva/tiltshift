"""Stone piers, side setbacks and pointed upper windows opposite the terminal."""
from art import ashlar, masonry, rectangle, warm
from architecture import arcade, facade, mechanical

PLACE = dict(name="One Grand Central Place", at=[-73.9789452, 40.75220355], angle=-29.055,
             group="tower", order=176, detail=84, view=[20, 2, 111.8, 17.06, 51.0, 10],
             anchor=[20, 2, 207], replace=[[12.42, -1.69, 9, 9]])

SITE = [(45.1, 30.0), (-4.1, 30.0), (-4.1, -0.1), (-45.1, -0.1), (-45.1, -15.0), (-9.4, -14.2),
        (-9.4, -28.9), (-3.9, -28.9), (-3.9, -30.0), (45.1, -30.0)]


def build(m):
    cream, stone = ashlar("dac8ad"), ashlar("aa917c")
    arcade(m,SITE,11.6,cream,warm("615c53"),bay=5.7,margin=.32,arch=True)
    facade(m,SITE,11.6,17.2,masonry("d5bea1"),cream,bay=4.6,crown=cream)
    for x,w,z,up in ((-24.6,39.6,17.2,60),(-21.4,33.2,60,82),(-18.7,28.1,82,92.8)):
        facade(m,rectangle(x,-7.5,w,14),z,up,masonry("a79080"),stone,bay=3.5,pier=.46,crown=stone)
    z = 17.2
    for depth,y,up in ((59.8,0,46),(53,2,71),(42,1.5,93),(32,2,115),(20,2,178)):
        plan = rectangle(20.5,y,48.6,depth)
        facade(m,plan,z,up,masonry("af9683"),stone,bay=4.2,pier=.88,crown="ceaf8d")
        z = up
    facade(m,plan,178,200.7,stone,cream,bay=6,pier=.51,crown=cream)
    for w in m.walls(plan):
        n = round(w.length/6)
        for k in range(n):
            u = w.length*(k+.5)/n
            a = .31*w.length/n
            color = warm("524e4a")
            w.panel(u,180,2*a,13,color,.15)
            m.tri(w.pt(u-a,193,.15),w.pt(u+a,193,.15),w.pt(u,197.3,.15),color)
            if m.detail:
                w.panel(u,180,.28,15.8,cream,.24)
                for side in (-1,1):
                    m.beam(w.pt(u+a*side,193,.24),w.pt(u,197.3,.24),.18,cream,4)
    mechanical(m,20.3,2,200.7,37.4,13.8,6.3,"a28d7b",vents=4)
