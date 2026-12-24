"""Paramount Tower, with folded ribbons of windows above a through-block base."""
from art import ashlar, brick, glass, metal, warm, window

PLACE = dict(name="Paramount Tower", at=[-73.97475561, 40.74795964],
             angle=-28.935, group="tower", detail=105,
             view=[13, 6, 83, 17.48, 54, -91], anchor=[12, 1, 170],
             replace=[[0, 0, 5, 5]])

# Follow the two offset wings clockwise around the recesses, CCW overall.
PLAN = [(1,-9), (1,-15.4), (2.5,-16.7), (8,-16.7), (9,-14.6),
        (15.5,-14.6), (16.5,-16.4), (22,-16.4), (23,-15), (23,-9.3),
        (25.7,-8), (25.7,4.5), (29.4,4.5), (29.4,29.6), (28,31),
        (9,31), (7.7,29.6), (7.7,4.2), (-.7,4.2), (-2,3),
        (-2,-8)]
ROSE = brick("d9a997")
STONE = ashlar("ead4b8")
COPING = metal("efdece")
SLATE = metal("857e79")
FRAME = metal("433a3a")
DARK = glass("405565")


def folded_plan():
    ring = []
    for i, p in enumerate(PLAN):
        ring.append(p)
        # Shallow angled oriels on the long runs, with flat masonry between.
        for x, y in {10: [(25.7,-5),(26.6,-4),(26.6,-1),(25.7,0)],
                     12: [(29.4,10),(30.3,11),(30.3,15),(29.4,16),
                          (29.4,21),(30.3,22),(30.3,25),(29.4,26)],
                     14: [(23,31),(22,31.9),(16,31.9),(15,31)],
                     16: [(7.7,24),(6.8,23),(6.8,19),(7.7,18),
                          (7.7,12),(6.8,11),(6.8,8),(7.7,7)]
                     }.get(i, []):
            ring.append((x,y))
    return ring


def apartments(m, ring):
    for i, w in enumerate(m.walls(ring)):
        n = max(1, round(w.length/3.25))
        step = w.length/n
        narrow = step < 2
        width = step - (.13 if narrow else .48)
        if not m.detail:
            w.row(n, 7.55, 149, width, glass("777780"), 0, .035)
        for floor in range(50):
            z = 7.55 + 3*floor
            for j in range(n):
                s = (j+.5)*step
                seed = (i*131 + j*47 + floor*73 + floor*floor*11 + floor*i*5) % 103
                occupied = seed < 17
                pane = (warm("977664") if seed < 8 else window("73808a")) if occupied else DARK
                if m.detail or occupied:
                    w.panel(s, z, width, 1.99, pane, .11)
                if m.detail and not narrow:
                    w.panel(s, z+.06, .105, 1.92, FRAME, .14)
                    w.panel(s, z-.57, width*.55, .38, metal("785f56"), .07)



def podium(m):
    west = [(-38,-8),(-16,-8),(-16,-16), (1,-16),(1,-9),(-2,-8),
            (-2,3),(-.7,4.2),(-38,4.2)]
    low = [(-34,-22.5),(-10,-22.5),(-10,-16),(-16,-16),(-16,-8),(-34,-8)]
    apron = [(-4,-17.4),(25.4,-18),(25.4,-8.4),(23,-9.3),(23,-15),
             (22,-16.4),(16.5,-16.4),(15.5,-14.6),(9,-14.6),(8,-16.7),
             (2.5,-16.7),(1,-15.4),(1,-16),(-4,-16)]
    for ring, h in [(west,10.7),(low,5.8),(apron,6.2)]:
        m.prism(ring,-.5,h-.35,STONE,False)
        m.prism(ring,h-.35,h,COPING,SLATE)
    for a,b,h in [((-34,-22.5),(-10,-22.5),5.8), ((-.7,4.2),(-38,4.2),10.7),
                  ((-38,4.2),(-38,-8),10.7), ((-4,-17.4),(25.4,-18),6.2)]:
        w = m.wall(a,b)
        n = round(w.length/4)
        w.row(n,.6,3.9,w.length/n-.6,DARK,.0,.09)
        if h>7:
            w.row(n,6,3.2,w.length/n-.6,glass("66717a"),0,.09)
    # Recessed porte cochere on the 39th Street side.
    m.box(18.5,17.05,0,20,20.9,7.1,STONE,top=False)
    w = m.wall((28.5,27.5),(8.5,27.5))
    w.row(7,.15,5.8,2.6,lambda i: warm("ae8860") if 2<=i<=4 else DARK,0,.1)
    for x in (9.5,14,23,27.5):
        m.column(x,30,0,.58,6.7,STONE,8)
        if m.detail:
            m.column(x,30,0,.76,.8,SLATE,8)
            m.column(x,30,6,.77,.7,COPING,8)
    m.box(18.5,29.6,6.6,20.5,4.4,.5,COPING)
    for x in (14,23):
        m.light(x,29,4,6,"ffca89")


def build(m):
    ring = folded_plan()
    podium(m)
    foot = PLAN[:13] + [(29.4,6.6),(7.7,6.6)] + PLAN[17:]
    m.prism(foot,-.5,7,STONE,False)
    m.prism(ring,7,157.1,ROSE,False,bottom=True)
    apartments(m,ring)
    m.prism(ring,157.1,157.7,COPING,SLATE)
    for x,y,w,d,h in [(12,-9.4,18,9,161.7),(19,20.5,13.5,11.7,161.8),
                      (12.2,.8,14.6,11.3,169.9)]:
        m.box(x,y,157.7,w,d,h-158.2,ROSE,top=False,bottom=False)
        m.box(x,y,h-.5,w+.35,d+.35,.5,COPING,top=SLATE)
        if m.detail:
            for side in (-1,1):
                m.box(x+side*w/2,y,h-3.4,.22,d*.65,2.5,FRAME)
                for j in range(6):
                    m.box(x+side*(w/2+.14),y,h-3.3+j*.42,.16,d*.67,.14,SLATE)
            for side in (-1,1):
                for j in range(5):
                    m.box(x,y+side*d/2,h-3.2+j*.46,w*.68,.24,.32,FRAME)
