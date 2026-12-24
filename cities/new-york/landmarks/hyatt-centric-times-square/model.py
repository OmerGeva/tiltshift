from art import glass, metal, window

PLACE = dict(name="Hyatt Centric Times Square New York", group="building",
             at=[-73.98402558, 40.75757815], angle=-27.8,
             replace=[[0, 0, 27.8, 16]], view=[0, 0, 96, 17.68, 46, 10])

silver = metal("ced8db")
steel = metal("728494")
graphite = metal("394959")
concrete = "b7b5ac"
blue = glass("496888")
rail = glass("80acbc")
panes = [glass(c) for c in ("537799", "688ba4", "456484", "587e9a")]
rooms = [window(c) for c in ("7997aa", "628399", "8aa3b5")]


def curtain_wall(m, wall, start, end, count, first, rear=False):
    width = wall.length
    pitch = (end-start)/count
    bay = width/10
    wall.panel(width/2, start, width, end-start, blue, .04)
    for j in range(count):
        z = start+j*pitch
        floor = first+j
        wall.panel(width/2, z, width, .39, steel, .09)
        wall.panel(width/2, z+.34, width, .105, silver, .13)
        if m.detail:
            wall.panel(width/2, z+pitch-.55, width, .08, silver, .12)
        for i in range(10):
            seed = (floor*73+i*37+i*floor*13+i*i*19+rear*113+floor**2*7) % 101
            if seed < 18 or m.detail:
                paint = rooms[seed % 3] if seed < 18 else panes[seed % 4]
                wall.panel((i+.5)*bay, z+.47, bay-.16, pitch-.55, paint, .08)
    for i in range(21):
        if i%2 and not m.detail:
            continue
        wall.panel(.09+(width-.18)*i/20, start, .15 if i%2 == 0 else .065,
                   end-start, silver, .17)


def balcony(m, y, z, width, depth):
    m.box(0, y-depth/2, z-.32, width, depth, .32, graphite, top="ac9884")
    m.box(0, y-depth, z, width, .09, 1.05, rail)
    m.box(0, y-depth, z+1.05, width+.08, .13, .09, silver)
    for side in (-1, 1):
        m.box(side*(width/2-.04), y-depth/2, z, .08, depth-.1, 1.05, rail)
    if m.detail:
        for i in range(11):
            m.box(width*(i/10-.5), y-depth-.06, z, .06, .06, 1.05, steel)


def build(m):
    # West 45th is the negative Y face. The flanks follow the setbacks.
    w, back = 14.15, 8.18
    for y, low, high, count, first in [(-8.18, 0, 122.9, 38, 0),
                                       (-6.6, 122.9, 165.2, 13, 38),
                                       (-4.1, 165.2, 171.8, 2, 51)]:
        m.box(0, (back+y)/2, low, 2*w, back-y, high-low, concrete,
              top="878988", bottom=False)
        front = m.wall((-w, y), (w, y))
        curtain_wall(m, front, low, high, count, first)
        for side in (-1, 1):
            flank = m.wall((side*w, y), (side*w, back))
            for i in range(count):
                z = low+i*(high-low)/count
                flank.panel(flank.length/2, z, flank.length, .095,
                            "989a98", side*.045)
            for edge in (y+.11, back-.11):
                m.box(side*w, edge, low, .17, .28, high-low, silver, bottom=False)
    curtain_wall(m, m.wall((w, back), (-w, back)), 0, 171.8, 53, 0, True)
    for y, z in [(-8.18, 80.86), (-6.6, 122.9), (-4.1, 165.2)]:
        balcony(m, y, z, 11.5, 1.9 if z < 160 else 3.35)

    # Open-topped mechanical screen and the taller eastern service room.
    for y in (-3.8, 7.99):
        m.box(0, y, 171.8, 28.3, .38, 6.8, "e0e1da", top=silver, bottom=False)
        if m.detail:
            for i in range(1, 20):
                m.box(-w+i*1.415, y, 171.8, .055, .43, 6.76, "c2c7c6", bottom=False)
    for x in (-13.96, 13.96):
        m.box(x, 2.095, 171.8, .38, 11.41, 6.8, concrete, bottom=False)
    m.box(11.03, 2.1, 171.8, 5.4, 11.3, 4.5, steel, top="b5bfc2", bottom=False)
    for x in (-10, -4, 2):
        m.box(x, 3, 171.8, 4.7, 6, 1.9, steel, top="b0baba", bottom=False)
        if m.detail:
            for y in (1.6, 4.4):
                m.column(x, y, 173.7, 1.15, .18, graphite, 12)
                m.column(x, y, 173.88, .34, .12, steel, 8)

    m.box(0, -9.5, 4.75, 16, 2.6, .42, silver)
    m.box(0, -10.82, 4.77, 15.95, .09, .16, graphite)
    if m.detail:
        for x in (-6, -2, 2, 6):
            m.box(x, -8.55, 0, 3.9, .3, 4.7, graphite)
            for dx in (-.89, .89):
                m.box(x+dx, -8.74, .16, 1.65, .1, 3.6, glass("94b1bb"))
            m.light(x, -9.5, 4.5, 4, "ffc98b", True)
