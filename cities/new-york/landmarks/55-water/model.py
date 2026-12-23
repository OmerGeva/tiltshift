"""Long office slab, low northern annex and the raised waterfront lawn."""
from art import ashlar, curtain, masonry, pavers, rectangle, turf, warm
from architecture import arcade, facade, mechanical

PLACE = dict(name="55 Water Street", at=[-74.00906401, 40.70323067], angle=41.334,
             group="tower", order=183, detail=84, view=[-33, -8, 117.0, 16.7, 53.0, -38],
             anchor=[-33, -8, 216.7], replace=[[-0.13, -0.09, 9, 9]])

SITE = [(58.4, 46.8), (6.3, 46.8), (6.3, 38.1), (-7.3, 38.1), (-7.3, 54.0), (-58.4, 54.0), (-58.4,
        -45.3), (-25.1, -45.3), (-25.1, -49.0), (5.5, -49.0), (5.5, -51.6), (50.5, -51.6), (50.5,
        -54.0), (58.4, -54.0)]


def build(m):
    pier, ledge = ashlar("c9c5b6"), ashlar("ddd9c9")
    arcade(m, SITE, 10.3, "b8afa0", warm("535d64"), bay=6.7, margin=.3, cap=pavers("ccc8bb"))
    main = rectangle(-33, 4.35, 50.9, 99.2)
    upper = rectangle(-33, -10.65, 50.9, 69.2)
    north = rectangle(32, 31.4, 51.9, 30.1)
    for plan,z,top,n in ((main,10.3,198.2,48),(upper,198.2,208.5,3),(north,10.3,62.5,13)):
        facade(m, plan, z, top, curtain("687b80"), pier, bay=3.16, pier=1.16, floors=n,
               belt=.87, crown=ledge, cap="b5b4ac")
        for w in m.walls(plan):
            for f in (1,w.length-1):
                w.panel(f,z,1.92,top-z,ledge,.27)
    m.box(-.6,28,10.3,14.2,19.2,45.8,masonry("b6ad9c"),bottom=False)
    mechanical(m,-33,-12,208.5,28,29.6,8.2,"9a9e9e",vents=5)
    mechanical(m,-32,10,208.5,20,12,3.5,"acaba5",vents=3)
    for x in (25,39):
        mechanical(m,x,20,62.5,9,6,5.1,"999c9b",vents=1)
    # Looking over the East River, the terrace sits on the base rather than at grade.
    m.box(25,-20,10.3,37,32,.22,"aaab96",top=turf("6cb36e"))
    for j in range(6):
        m.box(23, -37-j*1.07, 10.3, 29+j*1.27, 1.07, .3+.35*j, "afa492", top="d4ccb9")
    for j in range(7):
        x,y = 51-j%2*2,-40+j*7.2
        m.box(x,y,10.3,7.6,6.7,.52,"978774",top=turf("4b9160"))
        m.tree(x,y,10.82,5.4+j%3,"oak")
    if m.detail:
        for j in range(8):
            m.tree(3.6+j*5.4,5.6+j%2*2,10.3,5.6+j%4*.53,"oak")
            m.box(3+j*5.6,.5,10.3,3.3,.71,.52,"987559")
