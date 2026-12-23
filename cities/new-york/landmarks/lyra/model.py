"""Lyra, looking up Eleventh Avenue from West 38th."""
from random import Random
from art import glass, metal, window, ashlar

PLACE = dict(name="Lyra", at=[-73.99963, 40.75848], angle=-29,
             group="building", view=[0, 0, 85, 17.45, 60, 65],
             detail=110, replace=[[0, 0, 16, 42]])

ink = metal("283849")
steel = metal("637887")
silver = metal("c3cdd0")
stone = ashlar("eee9dd")
blue = glass("59819c")
smoke = glass("416379")
room = window("84a3b6")
plan = [(-10.7,-25.5),(12.7,-25.5),(12.7,1),(6.5,1),(6.5,28.5),(-10.7,28.5)]


def podium(m):
    m.prism(plan, -.8, 18, smoke, cap=steel)
    for a, b in zip(plan, plan[1:]+plan[:1]):
        w = m.wall(a, b)
        n = round(w.length/2)
        step = w.length/n
        for j in range(n):
            s = step*(j+.5)
            if j % 5 == 2:
                w.panel(s, 11, step-.24, 5.7, room, .09)
            if m.detail:
                w.box(s-step/2, 0, .13, .22, 17.9, silver if a == plan[0] else ink, .1)
        for z in (4.9, 8.1, 11.2, 14.4, 17.7):
            w.panel(w.length/2, z, w.length, .28, ink, .14)
    m.box(-10.85, 9, -.5, .55, 38, 6, stone)
    for i in range(10):
        m.box(-11.16, 1+i*1.55, 0, .1, .54, 4.9, steel)
    for x in (-2.2, 4.2):
        m.box(x, -25.88, -.4, .7, 1.4, 6.6, stone)
    m.box(1, -25.88, 6.2, 7.1, 1.4, .72, stone)
    m.box(1, -26.6, 4, 5.75, 2.45, .18, ink)
    for x in (-.4, 2.4):
        m.box(x, -25.76, 0, 2.68, .16, 3.9, room, bottom=False)


def wing(m, tall, bounds, roof, floors):
    # The two slabs incline in opposite directions along the avenue.
    x0, y0, x1, y1 = bounds
    def ring(t):
        west = x0 + (1.65 if tall else -.85)*t
        east = x1 - (1.55 if tall else -.65)*t
        return [(west,y0),(east,y0),(east,y1),(west,y1)]

    pitch = (roof-18)/floors
    low, high = ring(0), ring(1)
    m.prism(low, 18, roof, blue if tall else smoke, cap=steel, roof=high)
    for side in range(4):
        bottom = m.wall(low[side], low[(side+1)%4])
        top = m.wall(high[side], high[(side+1)%4])
        bays = 8 if side%2 else 6
        framed = not tall or side%2 == 0

        def point(u, z, depth):
            t = (z-18)/(roof-18)
            a, b = bottom.xy(bottom.length*u, depth), top.xy(top.length*u, depth)
            return (a[0]+t*(b[0]-a[0]), a[1]+t*(b[1]-a[1]), z)

        def panel(u, v, z, h, depth, paint):
            m.quad(point(u,z,depth), point(v,z,depth),
                   point(v,z+h,depth), point(u,z+h,depth), paint)

        rooms = Random(555 + side + 38*tall)
        for i in range(floors):
            z = 18+i*pitch
            major = (floors-i)%5 == 0
            if major or m.detail or not framed:
                panel(0, 1, z, .43 if major and framed else .21, .14, ink)
            if m.detail:
                panel(0, 1, z+.88, .085, .13, steel)
            for j in range(bays):
                seed = rooms.randrange(100)
                if seed < 15 or (m.detail and seed > 75):
                    panel((j+.14)/bays, (j+.86)/bays, z+.56, pitch-.95,
                          .075, room if seed < 15 else glass("476d89"))
        for j in range(bays+1):
            u = j/bays
            width = (.16 if framed else .075)/bottom.length
            panel(max(0,u-width), min(1,u+width), 18, roof-18, .19, ink)
            if m.detail and j < bays:
                panel(u+.48/bays, u+.52/bays, 18, roof-18, .18, steel)
        panel(0, 1, roof-.52, .52, .15, ink)
    return high


def build(m):
    podium(m)
    short = wing(m, False, (-10.65,1,6.45,28.4), 101, 26)
    main = wing(m, True, (-8.65,-25.4,12.65,-.7), 165, 47)
    m.box(-1, .15, 18, 12, 1.78, 82, ink)
    # Roof garden parapets and service core.
    for a,b in zip(short, short[1:]+short[:1]):
        w = m.wall(a,b)
        w.box(w.length/2, 101, w.length, .23, 1.1, blue)
    m.box(-2, 9, 101, 10, 9, 3.25, steel)
    if m.detail:
        for x in (-8, 4):
            m.box(x, 20, 101, 1.7, 12, .7, stone)
            m.box(x, 20, 101.7, 1.45, 11.8, .6, "597657")
    m.prism(main, 165, 173.32, metal("8296a2"), cap=steel)
    if m.detail:
        m.box(2, -13, 173.32, 16, 20, .12, ink)
        for x in (-2, 6):
            for y in (-19, -13, -7):
                m.box(x, y, 173.44, 6.5, 5, .15, steel)
                m.column(x, y, 173.59, 1.85, .14, ink, 12)
    for a,b in zip(main, main[1:]+main[:1]):
        w = m.wall(a,b)
        n = round(w.length/1.5)
        for j in range(n):
            w.panel((j+.5)*w.length/n, 165, .14, 8.32, silver, .13)
        for j in range(1, 7 if m.detail else 3):
            w.panel(w.length/2, 165+j*8.32/(7 if m.detail else 3),
                    w.length, .12, ink, .07)
        w.panel(w.length/2, 172.96, w.length, .36, silver, .17)
