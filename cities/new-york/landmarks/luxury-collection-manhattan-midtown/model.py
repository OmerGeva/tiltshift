"""151 West 54th Street. The entrance faces local south."""
from art import glass, metal, warm, window, leaf, brass

PLACE = dict(name="The Luxury Collection Hotel Manhattan Midtown",
             at=[-73.98051693, 40.7634523], angle=-28.94, group="building",
             view=[0, 0, 96, 17.54, 59, -167], detail=95,
             replace=[[0, 1, 58, 26]])

STONE = "dec4aa"
TRIM = "f1dcc1"
ROOF = "998e83"
DARK = glass("374554")


def plan(tier):
    # Trace the eastern half from the street oriel to the rear service spine.
    front = 9.5 if tier < 4 else 7.4
    p = [(2.7, -front), (3.3, -front-.65), (7.9, -front-.65),
         (10.6, -7.4)]
    if tier < 5:
        y = -7.4 if tier < 3 else -5.3
        if tier >= 3:
            p.append((10.6, y))
        p += [(14, y), (15, y-1), (17, y-1), (18, y)]
        if tier < 3:
            p += [(21.9, y)]
            if tier == 0:
                p += [(22.8, -8.5), (24.8, -8.5), (26, y), (29.5, y), (30.3, -6.6)]
            else:
                p += [(21.9, -2.9 if tier == 1 else -1.3),
                      (29.4, -2.9 if tier == 1 else -1.3),
                      (30.3, -2 if tier == 1 else -.4)]
            p += [(30.3, 5.5), (29.1, 6.6), (25.6, 6.6), (24.7, 7.45),
                  (22.7, 7.45), (21.7, 6.6)]
        else:
            p += [(21, y), (21.9, y+.9), (21.9, 1), (23.2, 2.3),
                  (23.2, 5.3), (21.9, 6.6)]
        p += [(18, 6.6), (17, 7.5), (15, 7.5), (14, 6.6), (10, 6.6)]
    else:
        p += [(13.9, -3), (13.9, 3), (10, 6.6)]
    p += [(9.3, 7.5), (7.1, 7.5), (6.5, 6.7), (5.9, 6.7),
          (5.3, 7.5), (2.8, 7.5), (1, 5.2)]
    return p + [(-x, y) for x, y in reversed(p)]


def rooms(m, ring, bottom, top, tier):
    for wall in m.walls(ring):
        w = wall.length
        x, y = wall.xy(w/2)
        if w < 1.15 or (y > 0 and abs(x) < 7) or (abs(x) > 30):
            continue
        if abs(x) > 21.8 and y < 0 and tier in (1, 2):
            continue
        n = 2 if w > 4.4 else 1
        for i in range(n):
            s = (i+.5)*w/n
            width = min(2.14, w/n*.79)
            seed = round(41*x+73*y)+i*31
            if not m.detail:
                wall.panel(s, bottom, width, top-bottom, glass("887872"))
            for row in range(50):
                z = 10.7 + row*3.01
                if not bottom <= z+.9 < top:
                    continue
                code = (seed*79 + row*37 + row*seed*13 + row**2*3) % 101
                occupied = code < 19
                if not (occupied or m.detail):
                    continue
                pane = (warm("78675a") if code < 13 else window("66717b")) if occupied else DARK
                if not occupied and code > 70:
                    pane = glass("576474")
                wall.panel(s, z, width, 1.84, pane, .075)
                if m.detail:
                    wall.panel(s, z-.12, width+.17, .12, TRIM, .09)
                    if width > 1.35:
                        wall.panel(s, z, .095, 1.84, "b9a595", .15)


def build(m):
    # Narrow passage reaches the next street behind the low rear wing.
    m.box(27.5, 33.4, 0, 4.5, 33.8, 9, "ab8d78", top=ROOF)
    m.box(0, 13.15, 0, 60.6, 6.7, 9, "bc9c84", top=ROOF)
    m.box(0, 7.7, 0, 60.3, 4.2, 12.7, "c6a78f", top=ROOF)
    m.box(0, -4.1, 0, 60.7, 19.2, 10, "bb927a", top=ROOF)
    for wall in (m.wall((-30,-13.7), (30,-13.7)), m.wall((30,16.5),(-30,16.5))):
        for i in range(15):
            s = 2+4*i
            wall.panel(s, .35, 3.35, 3.85, warm("685446") if i%3 == 1 else DARK, .09)
            wall.panel(s, 5, 3.35, 3.2, DARK, .09)
    m.box(0,-13.84,9.5,60.6,.55,.45,TRIM)
    m.box(0,-15,4.05,20,3.6,.38,metal("33363a"))
    m.box(0,-14.87,4.43,19.8,3.23,.22,glass("60777d"))
    m.box(0,-16.82,4.13,20,.09,.09,brass("d6ac6d"))
    for x in (-7.9, 0, 7.9):
        m.box(x,-14,5.2,6,.8,3,leaf("345849"))
        if m.detail:
            m.light(x,-16,3.9,5,"ffbc75",True)
    if m.detail:
        for x in range(-9,10):
            m.box(x,-14.9,4.65,.1,3.35,.09,metal("474342"))
        for x in (-6,-2,2,6):
            m.box(x,-14,0,.55,.68,4.05,brass("a78157"))

    heights = [10, 82.2, 108.3, 123, 135.4, 162, 171.6]
    for tier,(base,top) in enumerate(zip(heights,heights[1:])):
        ring = plan(tier)
        m.prism(ring,base,top,STONE,cap=ROOF)
        if tier < 5:
            rooms(m,ring,base,top,tier)
        else:
            for wall in m.walls(ring):
                wall.panel(wall.length/2,170.9,wall.length,.35,TRIM,.06)
    if m.detail:
        # Recessed vertical vents below the upper drums.
        for wall in m.walls(plan(5)):
            if wall.length > 3:
                wall.panel(wall.length/2, 162.2, .65, 8.55, metal("756659"), .08)
        for side in (-1, 1):
            for floor in range(1, 24):
                m.wall((30.3*side,-5*side),(30.3*side,5*side)).panel(
                    5, 10+floor*3.01, 10, .19, "c6a48c", .07)
    # Twin octagonal drums with deep radial slots and a recessed connector.
    m.box(0,0,171.6,5,5.7,7.8,"bca68e",top=ROOF)
    for cx in (-5.65,5.65):
        quarter = [(5.5,.55),(5.5,2.4),(4.3,3.6),(3.55,3.25),
                   (3.25,3.55),(3.6,4.3),(2.4,5.5),(.55,5.5),
                   (.4,4.65),(-.4,4.65)]
        if not m.detail:
            quarter = [(5.5, 2.4), (2.4, 5.5)]
        ring = []
        for _ in range(4):
            ring.extend((cx+x,y) for x,y in quarter)
            quarter = [(-y,x) for x,y in quarter]
        m.prism(ring,171.6,181.6,TRIM,cap=ROOF)
        for wall in m.walls(ring):
            if wall.length < 1:
                wall.panel(wall.length/2,171.65,wall.length,9.9,"907968",.04)
        if not m.detail:
            continue
        m.column(cx,0,181.6,3.85,.16,metal("716e6c"),8)
