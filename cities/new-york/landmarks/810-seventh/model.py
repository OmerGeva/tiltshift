"""810 Seventh Avenue. Local north faces West 53rd Street."""
from art import curtain, glass, metal, lit, rectangle

PLACE = dict(name="810 Seventh Avenue", at=[-73.9825247, 40.762913],
             angle=-28.6, group="tower", detail=84, view=[0, 0, 89, 17.28, 57, -123],
             anchor=[0, 0, 164], replace=[[-1, -3, 8, 8]])

steel = metal("343438")
edge = metal("686364")
roof = "858481"
pane = curtain("486079")


def build(m):
    # Continuous street wall, then the east and west corner bays drop away.
    for level, (base, top) in enumerate([(-1, 19.6), (19.6, 51.3), (51.3, 154)]):
        west = [(-24, -15.46), (-27, 15)] if level < 2 else [
            (-15.5, -15.46), (-15.5, -8), (-24.74, -8),
            (-26.25, 7.75), (-8.5, 7.75), (-8.5, 15)]
        east = [(24, -15.46), (24, 15)] if not level else [
            (14.35, -15.46), (14.35, -8), (24, -8),
            (24, 7.6), (7, 7.6), (7, 15)]
        ring = [west[0], (-6.65, -15.46), (4.65, -15.46)] + east + west[:0:-1]
        m.prism(ring, base, top, pane, cap=roof if level<2 else False)
        for w in m.walls(ring):
            if w.a == (-6.65, -15.46):
                continue
            length = w.length
            mid = length/2
            if not level:
                w.panel(mid, 0, length, 6.6, glass("293746"), .07)
                w.box(mid, 6.6, length, .34, .64, steel)
            w.box(mid, top-.48, length, .36, .48, steel)
            if m.detail:
                n = max(2, round(length/1.55))
                for i in range(n):
                    w.panel(i*length/n, base, .21 if i%5==0 else .095,
                            top-base, steel, .14)
                for floor in range(40):
                    z = 7.35+floor*3.69
                    if base <= z < top-.85:
                        w.panel(mid, z, length, .72, steel, .09)
                w.panel(mid, top-.13, length, .11, edge, .2)
    # Recessed mechanical roof between the two wings and forward projection.
    m.prism(ring, 154, 158.2, steel, cap=roof)
    crown = [
        ([(-24.74,-8),(-8.4,-8),(-8.4,7.75),(-26.25,7.75)],161.5),
        ([(6.3,-8),(24,-8),(24,7.6),(6.3,7.6)],161.5),
        ([(-8.5,7.75),(-5.6,7.75),(-5.6,10.2),(-4.9,10.9),
          (3.4,10.9),(4,10.2),(4,7.75),(7,7.75),(7,15),(-8.5,15)],161.5),
        (rectangle(-11.95,-11.73,7.1,7.46),164.5),
        (rectangle(10.325,-11.73,8.05,7.46),164.4)]
    for outline, height in crown:
        m.prism(outline, 158.2, height, steel, cap=roof)
        for w in m.walls(outline):
            w.box(w.length/2, height-.24, w.length, .26, .24, edge)
            if m.detail:
                n = round(w.length/1.1)
                for j in range(n):
                    w.panel((j+.5)*w.length/n, 158.2, .14, height-158.45, edge, .16)
    # Blind service stack to the south with a recessed equipment well.
    m.box(-1,-24.475,-1,11.3,18.03,32.6,edge,top=roof)
    core = rectangle(-1,-21.94,11.3,12.96)
    m.prism(core,31.6,162.6,metal("595457"),cap="44474a")
    for w in m.walls(core):
        w.box(w.length/2,162.6,w.length,.5,4.9,steel,-.25,top=edge)
        if m.detail:
            for i in range(1,6):
                w.panel(i*w.length/6,31.6,.12,131,edge,.08)
    for x in (-3.5,1.5):
        m.box(x,-22,162.6,4,9,2,edge,top=roof)
        for y in (-24,-20):
            m.column(x,y,164.6,1.55,.4,steel,12)
    # Glass canopy over the Seventh Avenue lobby.
    m.box(26.15,0,4.6,4.5,10,.24,glass("93b0b5"))
    m.box(28.39,0,4.55,.17,10,.18,lit("ffe1af"))
    if m.detail:
        for y in (-5,-1.67,1.67,5):
            m.box(26.2,y,4.29,4.7,.2,.31,edge)
        for y in (-4.9,4.9):
            m.column(24.22,y,0,.29,6.6,edge,10)
        for y in (-2.2,2.2):
            m.column(24.16,y,0,1.13,3.2,glass("37434a"),12)
            m.column(24.16,y,3.2,1.2,.23,edge,12)
