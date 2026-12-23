"""Everton, Hudson Exchange. Local north follows Marin Boulevard."""
from art import glass, metal, pavers, rectangle, turf, water, window

PLACE = dict(name="Everton", at=[-74.039956, 40.724142], angle=-6.4,
             group="tower", anchor=[16,-36,193], detail=86,
             view=[9,-22,92,16.97,58,-38],
             replace=[[0,0,80,118], [22,-61,50,13], [-41,-39,5,6]],
             clear=[[0,0,77,108]])

BASE = [(-39,-59),(39,-59),(39,45),(-5,59),(-39,59)]
DECK = [(-39,-59),(39,-59),(39,26),(33,27),(33,40),(12,47),(-39,47)]
POST = metal("54433b")
FIN = metal("a48062")
FRAME = metal("354554")
PAVING = pavers("d7c7ad")


def podium(m):
    m.prism(BASE, -.6, 5.8, glass("47616a"), cap=False)
    m.prism(BASE, 5.8, 14.9, metal("685044"), PAVING)
    m.prism(DECK, 14.9, 25.3, metal("735749"), PAVING)
    for tier, (ring, z, height) in enumerate(((BASE,5.8,9.1),(DECK,14.9,10.4))):
        for side, w in enumerate(m.walls(ring)):
            n = round(w.length/3.2)
            step = w.length/n
            w.panel(w.length/2, z, w.length, .36, POST, .12)
            w.panel(w.length/2, z+height-.32, w.length, .32, FIN, .12)
            for i in range(n):
                s = (i+.5)*step
                w.panel(s, z+.4, step*.75, height-.8,
                        metal(("806658","91715b","765d50")[(i+side)%3]), .09)
                if m.detail:
                    w.box(i*step, z, .23, .56, height, POST, .24)
                    w.panel(i*step, z, .14, height, FIN, .56)
                    w.panel(s+.22*step, z+.4, .08, height-.8, POST, .18)
                if tier == 0:
                    if (i+side)%4 in (0,1):
                        w.panel(s, .65, step-.42, 3.55, window("739393"), .11)
                    if m.detail:
                        w.box(i*step, 0, .26, .46, 5.8, POST, .16)
                        w.panel(s, 4.25, step, .16, FRAME, .18)
    # Two bronze-edged marquees above the storefronts.
    for side, s in ((0,56),(1,28)):
        w = m.walls(BASE)[side]
        w.box(s, 4.7, 17, 3.2, .45, POST, 1.5)
        w.panel(s, 4.75, 17, .22, FIN, 3.15)
        for dx in (-6,0,6):
            w.box(s+dx, 0, .36, .36, 4.7, FIN, 2.6)
            if m.detail:
                m.light(*w.xy(s+dx,1.8),4.3,6,"ffca88",True)


def terrace(m):
    for x,y,w,d in [(-33,-7,7,96),(-4,41,47,6),(31,5,7,36),(-14,8,16,34)]:
        m.box(x,y,25.3,w,d,.52,POST,top=turf("739054"),bottom=False)
        for i in range(int(max(w,d)//8)):
            a = i*8-max(w,d)/2+4
            m.tree(x+(a if w>d else 0),y+(a if d>w else 0),25.82,4+i%3)
    m.box(10,10,25.3,13,27,.25,"f1e3ce",bottom=False)
    m.box(10,10,25.55,11,25,.1,water("44b9c2"),bottom=False)
    if m.detail:
        for i in range(9):
            m.box(20,3*i-2,25.3,2.3,1.1,.38,"f7eee0")
        for w in m.walls(DECK):
            w.box(w.length/2,25.3,w.length,.28,1,metal("887563"))
        for i in range(6):
            m.box(-22,-50+i*8,25.3,9,5,.45,metal("968377"),top=turf("96aa67"))


def tower(m):
    ring = rectangle(16,-35,40,44)
    step = (178.3-25.3)/54
    m.prism(ring,25.3,192,glass("57788c"),metal("83949b"))
    for side,w in enumerate(m.walls(ring)):
        pitch = w.length/12
        for i in range(12):
            s = (i+.5)*pitch
            if i in (0,5,6,11):
                w.panel(s,25.3,pitch,166.7,glass("39576c"),.08)
            if m.detail:
                w.panel(s,25.3,.11,166.7,FRAME,.31)
                w.box(i*pitch,25.3,.29,.45,166.7,FRAME,.22)
            else:
                w.panel(i*pitch+.13,25.3,.26,166.7,FRAME,.27)
            if i%3 == 0:
                w.panel(i*pitch+.12,25.3,.21,166.7,FIN,.49)
            for floor in range(54):
                # Disperse the occupied rooms identically at either scale.
                seed = (floor*197 + side*619 + i*47 + 1)*2654435761
                if ((seed ^ (seed >> 13)) % 13) < 2:
                    w.panel(s,25.66+step*floor,pitch-.54,2.08,
                            window("7796a5"),.22)
        for floor in range(55):
            major = floor%3 == 0
            w.panel(w.length/2,25.3+step*floor,w.length,
                    .32 if major else .16,FRAME if major else metal("84969e"),.18)
        for h in (179,183,187,191.5):
            w.panel(w.length/2,h,w.length,.42,FRAME,.17)
    m.box(16,-35,192,24,26,1.2,FRAME,top=metal("a6b0af"),bottom=False)
    if m.detail:
        for x in (9,16,23):
            for y in (-43,-35,-27):
                m.box(x,y,193.2,5,6,.46,metal("70828b"),bottom=False)
                m.column(x,y,193.66,1.9,.14,FRAME,10)


def build(m):
    podium(m)
    terrace(m)
    tower(m)
