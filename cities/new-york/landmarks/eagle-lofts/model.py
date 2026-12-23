"""Eagle Electric factory conversion and tower, Queens."""
from art import glass, metal, rectangle, window

PLACE = dict(name="Eagle Lofts", at=[-73.9396359, 40.7470064], angle=25.3,
             group="tower", detail=84, view=[9, 14, 81, 17.35, 51, -64],
             anchor=[19.8, 28.7, 183], replace=[[1, 3, 57, 91]])

frame = metal("334854")
silver = metal("acbfc4")
stone = "d8d5ca"
pane = glass("638799")
room = window("7796a3")
deck = 24


def occupied(side, floor, bay):
    return (side*53 + floor*37 + bay*71 + floor*bay*9 + bay*bay*5) % 101 < 15


def tower(m):
    ring = rectangle(19.8, 28.7, 22.8, 44)
    m.prism(ring, 0, 174, frame, "778890")
    for side, w in enumerate(m.walls(ring)):
        width = w.length
        if side == 2:
            # Solid end wall with glazed returns.
            w.panel(11.4, 0, 17.4, 174, "b3b5b4", .11)
            if m.detail:
                for i in range(12):
                    w.panel(3.15+i*1.5, 0, .17, 174, silver, .17)
        count = 10 if side % 2 == 0 else 20
        step = width/count
        for f in range(54):
            z = f*4 if f < 6 else deck+(f-6)*3.125
            h = 4 if f < 6 else 3.125
            if not m.detail:
                w.panel(width/2, z+.37, width, h-.55, pane, .03)
            for i in range(count):
                if side == 2 and 0 < i < 9:
                    continue
                if f < 6 and ((side == 0 and i > 0) or (side == 3 and i < 7)):
                    continue
                on = occupied(side, f, i)
                if on or m.detail:
                    tint = room if on else (pane, glass("7697a6"), glass("547587"))[(i*i+f*3+i*f)%7%3]
                    w.panel(step*(i+.5), z+.45, step-.13, h-.65, tint, .07)
            if m.detail:
                w.panel(width/2, z+.08, width, .12, silver, .085)
        if m.detail:
            for i in range(1,count):
                if side != 2:
                    w.panel(i*step, 0, .06, 174, silver, .1)
        w.box(width/2, 174, width, .32, 1.1, frame)

    m.box(19.8, 29, 174, 17, 30, 8.27, metal("82939a"), top="c5ccca")
    for w in m.walls(rectangle(19.8, 29, 17, 30)):
        w.panel(w.length/2, 175, w.length-2, 6, frame)
        if m.detail:
            for i in range(13):
                w.panel(w.length/2, 175+i*.45, w.length-2, .16, silver, .08)


def factory(m):
    # Walk from the tower around the street walls, then back along the court.
    ring = [(8.4,50.7),(-29.2,50.7),(-29.2,-43.5),(-21.9,-43.5),
            (-21.9,-48.1),(1,-48.1),(1,-43.5),(31.2,-43.5),(31.2,6.7),
            (11.7,6.7),(11.7,-29.7),(-9.8,-29.7),(-9.8,36.7),(8.4,36.7)]
    m.prism(ring, 0, deck, stone, "b7b4a8")
    for side,w in enumerate(m.walls(ring)):
        if side in (8,13):
            continue
        L = w.length
        n = max(1, round(L/5.2))
        bay = L/n
        w.box(L/2, deck, L, .38, .83, stone)
        for f in range(6):
            for i in range(n):
                s = bay*(i+.5)
                z = f*4+.72
                tint = room if occupied(side+4,f,i) else glass("435762")
                w.panel(s,z,bay-.86,2.78,tint)
                if m.detail:
                    for dx in (-.24,0,.24):
                        w.panel(s+dx*(bay-.86),z,.085,2.78,frame,.09)
                    w.panel(s,z+1.94,bay-.86,.1,frame,.1)
                    w.panel(s,z-.14,bay-.7,.15,"f3efe2",.09)
        if m.detail:
            for i in range(1,n):
                w.box(i*bay,0,.52,.24,23.6,"e5e2d7",.06)
            w.box(L/2,23.5,L,.48,.34,"f1ede0",.12)
    m.box(-30.8, 1, 3.65, 4, 11, .4, frame)
    m.box(-29.4, 1, 0, .55, 9, 3.65, glass("263b42"))
    for y in (-3,5):
        m.column(-32.3,y,0,.11,3.65,frame,6)


def garden(m):
    for x,y,a,b in [(-19,18,12,33),(-19,-21,11,16),(21,-26,13,23),
                    (-5,-37,25,8),(-11,43,26,7)]:
        m.box(x,y,deck,a,b,.24,"879768")
        if m.detail:
            for i in range(5):
                m.box(x-a*.4,y+b*(i-2)/5,deck+.24,1.6,b*.17,.6,"627d54")
    m.box(21,-4,deck,16,18,.18,"decdb5")
    # Restored square water tower above the terrace.
    m.box(16,-6,deck+.18,6,6,12,stone)
    for w in m.walls(rectangle(16,-6,6,6)):
        for i in range(3):
            for z,h in [(25,5),(31,2.7)]:
                w.panel(1.4+i*1.6,z,1.03,h,glass("39484d"))
        if m.detail:
            for i in range(4):
                w.box(.6+i*1.6,24.2,.32,.28,10.3,"eee9dd",.1)
    for z in (30.3,34.4,36.18):
        m.box(16,-6,z,6.5,6.5,.32,"b6b1a4")


def build(m):
    factory(m)
    garden(m)
    tower(m)
