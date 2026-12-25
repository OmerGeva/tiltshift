"""Pink granite ribs, dark corner slots and an open glass crown above Sixth Avenue."""
from art import ashlar, curtain, glass, metal, rectangle, warm
from architecture import outline

PLACE = dict(name="Americas Tower", at=[-73.98294443, 40.75728291], angle=-28.232,
             group="tower", order=179, detail=84, view=[8, -1, 113.9, 17.06, 51.0, -12],
             anchor=[8, -1, 210.9], replace=[[5.78, 3.42, 9, 9]])

SITE = [(-6.0, -27.4), (29.6, -27.4), (29.6, 27.4), (-29.6, 27.4), (-29.6, 6.4), (-6.0, 6.4)]
LOW = [(-5.4,-25),(21.8,-25),(21.8,-20.9),(25.2,-20.9),(25.2,18.6),(22.4,18.6),
       (22.4,23.9),(-27.8,23.9),(-27.8,6.5),(-5.4,6.5)]
STONE, RED = ashlar("bda89d"), ashlar("97766d")
ROOF, SPANDREL, STEEL = "b7aea5", "565a5f", metal("b9c2c5")
OFFICE, SLOT, SILVER = curtain("53616c"), glass("35434d"), curtain("8da3af")


def rib(w, s, z, top, width, depth):
    """A pier straddling the wall line, so its head stands free of the roof."""
    w.model.box(*w.xy(s), z, width, depth, top-z, STONE, w.angle, bottom=False)


def ribbed(w, z, top, floors, bay, *, centre=0, head=1.1, depth=.7, width=1.5):
    """Continuous vertical piers. Dark spandrels stay behind them."""
    m, n = w.model, w.length
    w.panel(n/2, z, n, top-z, OFFICE, 0)
    w.panel(n/2, top-.85, n, .85, RED, .1)
    if m.detail:
        h = (top-z)/floors
        for j in range(1, floors):
            w.panel(n/2, z+j*h-.55, n, 1.1, SPANDREL, .06)
    span = (n-centre)/2 if centre else n
    count = max(1, round(span/bay))
    width = min(width, span/count*.45)
    # Ribs end flush with the corner. The wide avenue bay sits between two of them.
    for start in ((0, n-span) if centre else (0,)):
        for j in range(count+1):
            rib(w, start+width/2+(span-width)*j/count, z, top+head, width, depth)
    if centre:
        for s in (-.17, .17) if m.detail else (0,):
            w.panel(n/2+s*centre, z, .2 if m.detail else .5, top-z-.85, STEEL, .16)


def slot(w, z, top, paint, floors):
    """Glazed corner between the outer ribs."""
    n = w.length
    w.panel(n/2, z, n, top-z, paint, 0)
    if w.model.detail:
        for j in range(1, floors+1):
            w.panel(n/2, z+(top-z)*j/floors-.3, n, .3, SPANDREL, .05)


def podium(w, bays, entrance=0):
    """Two tall window tiers over shops, tied by red granite spandrels."""
    m, n = w.model, w.length
    step = (n-2.1)/bays
    middle = (bays-1)/2
    for j in range(bays):
        s = 1.05+step*(j+.5)
        entry = abs(j-middle) < entrance/2
        for z, top in ((.35,5.7),(7,16.6),(18.1,27.3)):
            if entry and top < 17:
                continue
            shop = z < 1
            w.panel(s, z, step, top-z, glass("38434b") if shop else OFFICE, 0)
            if shop and (j*5+bays)%7 in (1,4,5):
                w.panel(s, z+.4, step-2.7, 3.5, warm("8a705a"), .06)
            if m.detail:
                for k in (-.13,.13):
                    w.panel(s+k*step, z, .16, top-z, SPANDREL, .09)
                if not shop:
                    for k in (1,2):
                        w.panel(s, z+(top-z)*k/3-.2, step, .4, SPANDREL, .075)
        for z, top in ((5.7,7),(16.6,18.1),(27.3,29.8)):
            if not entry or z > 16:
                w.panel(s, z, step, top-z, RED, .12)
    for j in range(bays+1):
        if entrance and abs(j-bays/2) < entrance/2:
            rib(w, 1.05+step*j, 16.6, 30.7, 1.9, .9)
        else:
            rib(w, 1.05+step*j, -3.4, 30.7, 2.1, .9)
    for s in (.525, n-.525):
        w.panel(s, .35, 1.05, 29.45, STONE, 0)
    if entrance:
        a, b, back = n/2-step*entrance/2, n/2+step*entrance/2, -3.6
        m.wall(w.xy(a), w.xy(a,back)).panel(-back/2, .35, -back, 16.25, STONE, 0)
        m.wall(w.xy(b,back), w.xy(b)).panel(-back/2, .35, -back, 16.25, STONE, 0)
        floor = [w.xy(a,back), w.xy(a), w.xy(b), w.xy(b,back)]
        m.cap(floor, .35, "aaa29b")
        m.quad(*[(*p,16.6) for p in floor[::-1]], RED)
        w.panel(n/2, .35, b-a, 16.25, glass("38434b"), back)
        w.panel(n/2, 5.7, b-a, 1.3, RED, back+.1)
        for k in (-1,0,1):
            w.panel(n/2+k*(b-a)*.31, .5, 2.1, 4.2, warm("8a705a"), back+.12)
        for k in (-.5,.5):
            w.box(n/2+k*(b-a)*.31, .35, .8, .8, 16.25, STONE, back+.8)
        m.light(*w.xy(n/2,-1), 4.6, 6, "ffc587")


def crown(m, plan, z, top):
    """A glass drum around an open well with exposed steel framing."""
    for i, w in enumerate(m.walls(plan)):
        w.panel(w.length/2, z, w.length, top-z, SILVER, 0)
        w.panel(w.length/2, top-.5, w.length, .5, STEEL, .1)
        if i % 2:
            count = 5 if w.length > 8 else 2
            for j in range(count+1):
                rib(w, .3+(w.length-.6)*j/count, z, top, .6, .5)
    well = outline(rectangle(8,-1,13.2,5.2), 1.4)
    m.cap(plan, top, ROOF, [well])
    m.sides(well[::-1], top-4.4, well[::-1], top, "777d80")
    m.cap(well, top-4.4, "596166")
    for x in (4.2,8,11.8):
        m.box(x, -1, top-1.4, .4, 5.2, .5, STEEL)
    if m.detail:
        m.box(8, -1, top-1.35, 13.2, .3, .35, STEEL)


def build(m):
    # The west and inner sides stand on lot lines, against neighbouring buildings.
    m.sides(SITE, -3.4, SITE, .35, STONE)
    for i, w in enumerate(m.walls(SITE)):
        if i < 3:
            podium(w, (6,10,10)[i], 2 if i == 1 else 0)
        else:
            w.panel(w.length/2, .35, w.length, 29.45, STONE, 0)
    m.cap(SITE, 29.8, "d5d0c7")

    for i, w in enumerate(m.walls(LOW)):
        if i in (1,2,4,5):
            slot(w, 29.8, 124.2, SLOT, 23)
        else:
            ribbed(w, 29.8, 124.2, 23, 4.4 if i in (0,6,8) else 3.8,
                   centre=6.6 if i == 3 else 0, depth=.2 if i == 8 else .7)
    m.cap(LOW, 124.2, ROOF)
    # Five parallel units fill the plant roof over the west wing.
    m.box(-16, 14, 124.2, 15.4, 10, 4.5, "97897d", bottom=False)
    for j in range(5):
        x = -21.6+2.8*j
        m.box(x, 14, 128.7, 1.9, 8.2, .6, "c0c3c1", bottom=False)
        if m.detail:
            for y in (11.3,14,16.7):
                m.box(x, y, 129.3, 1.4, 1.9, .03, "59636a", bottom=False)

    z = 124.2
    for w, d, h, n in ((27,42,167,10),(25,36,183,4),(24,29,195,3),
                       (23.8,18,201,2),(22.8,12,205,1)):
        plan = outline(rectangle(8,-1,w,d), 2.7)
        for i, wall in enumerate(m.walls(plan)):
            if i % 2 == 0:
                slot(wall, z, h, SLOT if h < 170 else SILVER, n)
            else:
                ribbed(wall, z, h, n, 3.8 if i in (3,7) else 4.4,
                       centre=6.6 if i == 3 and d > 20 else 0)
        m.cap(plan, h, ROOF)
        z = h
    crown(m, outline(rectangle(8,-1,18.4,9.7), 2.7), z, 210.9)
