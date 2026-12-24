"""Riverside Boulevard courtyard block and drum-crowned tower."""
from art import glass, window, metal, circle

PLACE = dict(name="Trump Place – 220 Riverside Boulevard", group="building",
             at=[-73.9872756, 40.7797499], angle=-29,
             view=[-7, -12, 80, 17.12, 59, 147], detail=88,
             replace=[[-7, -8, 16, 16]])

stone = "d8c4a5"
trim = "eee2ce"
roof = "978e80"
pane = glass("486478")
silver = metal("c6c7be")
blue = glass("698da1")


def build(m):
    # Separate roof plates leave the east side of the court open.
    def block(ring, base, top, rows, seed, paint=stone, skip=()):
        m.prism(ring, base, top, paint, cap=roof)
        step = (top-base-.55)/rows
        for side, w in enumerate(m.walls(ring)):
            if side in skip or w.length < 2:
                continue
            n = max(1, round(w.length/3.84))
            pitch = w.length/n
            w.panel(w.length/2, top-.48, w.length, .44, trim, .09)
            for i in range(n):
                s = (i+.5)*pitch
                corner = i in (0, n-1)
                width = pitch*(.82 if corner else .64)
                if not m.detail:
                    w.panel(s, base+.45, width, step*rows-.78, glass("677d87"), .08)
                for j in range(rows):
                    key = (seed+side*37+i*13+j*71+i*j*7+j*j*3) % 103
                    occupied = key < 17
                    if not (occupied or m.detail):
                        continue
                    tint = window("647886") if occupied else (blue if key > 85 else pane)
                    z = base+step*j+.48
                    w.panel(s, z, width, step*.7, tint, .09 if m.detail else .17)
                    if m.detail:
                        w.panel(s, z, .095, step*.7, silver, .17)
                        w.panel(s, z-.15, width, .15, "928979", .12)
            if not m.detail:
                for j in range(1, rows):
                    w.panel(w.length/2, base+j*step-.32, w.length, .78, paint, .18)
            if m.detail and rows > 4:
                w.box(w.length/2, top-.49, w.length, .42, .21, trim)
                for j in range(4, rows, 5):
                    w.panel(w.length/2, base+j*step, w.length, .16, trim, .08)

    podium = [(-32.3,-33.8), (-10,-33.8), (-10,-36.6), (24,-36.6),
              (17,-8.5), (-15.5,-8.5), (-15.5,13.7), (19.5,13.7),
              (18,24.3), (-34.8,24.3)]
    block(podium, -.6, 13, 4, 1, trim, (3,))
    block([(17,-8.5),(24,-36.6),(29,-36.6),(24.8,-8.5)], 0,8.3,2,6,trim,(0,))
    block([(-10,-36.6),(24,-36.6),(23.3,-33.8),(-10,-33.8)],13,19.6,2,7)
    block([(-3,13.7),(19.5,13.7),(18,24.3),(-3,24.3)],13,28.6,5,8,trim,(3,))
    m.box(12.7,17,28.6,4.2,6.4,3.4,roof)
    lower = [(-32.3,-33.8),(-13,-33.8),(-13,-8.5),(-15.5,-8.5),
             (-15.5,13.7),(-3,13.7),(-3,24.3),(-34.8,24.3)]
    block(lower,13,47.1,11,12,skip=(1,))
    upper = [(-31.1,-32.2),(-29.4,-32.2),(-29.4,-9.6),(-15.5,-9.6),
             (-15.5,13.7),(-6.5,13.7),(-6.5,20),(-24,20),(-24,22.7),(-33.1,22.7)]
    block(upper,47.1,63.2,5,21,skip=(1,2))
    block([(-29.4,-32.2),(-13,-32.2),(-13,-9.6),(-29.4,-9.6)],
          47.1,85,12,32,skip=(1,))
    # Glazed gallery over the river-facing shoulder.
    gallery = [(-28,-30),(-13,-30),(-13,-11.7),(-28,-11.7)]
    m.prism(gallery,85,92.7,pane,cap=roof)
    for w in m.walls(gallery):
        w.row(10,85,7.7,.16,silver,out=.12)
        w.panel(w.length/2,88.6,w.length,.24,silver,.1)
    # The west wall emerges above the gallery.
    tower = [(-13,-33.8),(13,-33.8),(13,-8.5),(-13,-8.5)]
    block(tower,13,154.2,44,47,skip=(3,))
    west = m.wall((-13,-8.5),(-13,-33.8))
    for i in range(6):
        s = (i+.5)*4.21
        for j in range(19):
            tint = window("647886") if (i*19+j*23+j*i)%51 < 9 else pane
            west.panel(s,93+j*3.19,2.85,2.32,tint,.09)
            if m.detail:
                west.panel(s,93+j*3.19,.12,2.32,silver,.18)
    for x in (-13,13):
        m.box(x,-21.15,154.2,.5,4.6,6.9,blue)
    m.box(0,-21.15,154.2,25.85,24.9,6.9,stone,top=roof)
    for y in (-33.65,-8.65):
        for x in (-9,-5,5,9):
            m.box(x,y,154.2,.4,.38,6.9,trim)
    # Open mechanical screen, with a recessed roof inside the ring.
    count = 36 if m.detail else 20
    outer = circle(0,-20.9,11.35,count)
    inner = circle(0,-20.9,9.5,count)
    m.sides(outer,161.1,outer,167.9,blue)
    m.sides(inner[::-1],161.1,inner[::-1],167.9,pane)
    m.cap(outer,167.9,silver,[inner])
    for w in m.walls(outer):
        w.panel(.08,161.1,.16,6.8,silver,.08)
        if m.detail:
            for z in (163.2,165.5,167.6):
                w.panel(w.length/2,z,w.length,.14,silver,.08)
    # Boulevard entrance
    m.box(-35.7,-4,4.2,5,10,.55,metal("675c4d"))
    for y in (-8,0):
        m.column(-37.5,y,0,.19,4.2,silver,8)
