"""Progressively recessed glass floors, with a continuous ascending terrace."""
from art import curtain, glass, metal, rectangle, turf, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="The Spiral", at=[-73.99952545, 40.7552442], angle=-29.604,
             group="tower", order=94, detail=79, view=[0, 0, 169.6, 16.6, 58.0, 143],
             anchor=[0, 0, 314], replace=[[0.25, -0.68, 9, 9]])


def build(m):
    glasswall = curtain("78a0ae")
    zinc = metal("acbdc2")
    garden = turf("6c925a")
    plate = rectangle(0,-.5,92,51.8)
    arcade(m,plate,11,metal("818d91"),warm("567181"),bay=7.1,margin=.1)
    facade(m,plate,11,32,glasswall,zinc,bay=2.85,pier=.14,floors=4)
    # Work along one edge at a time. After a full run the short return
    # vanishes and the next edge starts from the newly recessed corner.
    z = 32
    rise = 4.53
    for k,count in enumerate((10,6,10,6,9,5,9,5)):
        side = k%4
        wall = m.walls(plate)[side]
        step = wall.length/count
        depth = 3.15 if side%2==0 else 5.1
        a,b,c,d = (plate[(side+i)%4] for i in range(4))
        inside = wall.xy(0,-depth)
        for j in range(count):
            u = (j+1)*step
            lip = wall.xy(u,-depth)
            ring = [inside,lip]
            if j+1<count:
                ring.extend((wall.xy(u),b))
            ring.extend((c,d))
            m.prism(ring,z,z+rise,glasswall,cap=False)
            # Terrace floor, outer planting bed and metal fascia.
            mid = u-step*.5
            wall.box(mid,z-.23,step,depth,.24,"b4bfc1",-depth*.5,top="bdb4a2")
            wall.box(mid,z,step,1.28,.68,"526751",-.66,top=garden)
            wall.panel(mid,z-.48,step,.5,zinc,.09)
            if m.detail:
                m.tree(*wall.xy(mid,-.75),z+.68,2.2+.38*(j%4),"oak")
                wall.panel(mid,z+.08,step,.99,glass("6998a3"),.055)
                wall.panel(mid,z+1.07,step,.085,zinc,.08)
                for w in m.walls(ring):
                    w.panel(w.length/2,z+rise-.24,w.length,.24,"708d9a",.075)
            z += rise
        plate[side] = inside
        plate[(side+1)%4] = lip
    facade(m,plate,z,314,glass("80a7b2"),zinc,bay=2.6,crown=washed("bce1de"),cap=False)
    m.cap(plate,307,"87999e")
    mechanical(m,0,-.5,307,45,19,5.7,"a2aaab",vents=6)
