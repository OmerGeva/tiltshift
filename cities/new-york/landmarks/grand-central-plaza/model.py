"""Grand Central Plaza, Third Avenue and East 40th Street."""
from art import rectangle, metal, glass, window

PLACE = dict(name="Grand Central Plaza", at=[-73.975954, 40.750123],
             angle=-29, group="building", view=[0, 0, 81, 17.5, 45, 65],
             detail=115, replace=[[0, 0, 26, 49]])

steel = metal("424956")
edge = metal("788493")
slate = metal("535e6b")
roof = "84878a"
panes = [glass(c) for c in ("567185", "607d90", "49647b", "718797")]
lights = [window(c) for c in ("859396", "9b9b92", "728693")]


def offices(wall, side, count, floors, fine):
    length = wall.length
    pitch = length / count
    for level in range(floors):
        z = 8.9 + level * 3.84
        service = level in (10, 29)
        wall.panel(length/2, z+.54, length-.34, 2.36,
                   glass("273546") if service else panes[(side+level//4) % 3], .06)
        if fine:
            wall.panel(length/2, z+.27, length, .15, edge, .1)
            wall.panel(length/2, z+2.91, length, .18, steel, .11)
        for bay in range(count):
            seed = (level*197 + side*137 + bay*47 + level*bay*13 + bay*bay*17) % 397
            if not service and (fine or seed % 11 < 2):
                tint = lights[seed % 3] if seed % 11 < 2 else panes[seed % 4]
                wall.panel((bay+.5)*pitch, z+.55, pitch-.23, 2.33, tint, .12)
    for i in range(count+1):
        s = i*pitch
        if i % 4 == 0:
            s = min(length-.24, max(.24, s))
            wall.box(s, 0, .48, .43, 8.9+floors*3.84, steel, .11)
            if fine:
                wall.panel(s, 8.9, .13, floors*3.84, edge, .36)
        elif fine:
            wall.panel(s, 8.9, .115, floors*3.84, steel, .17)


def build(m):
    tower = rectangle(0, 0, 33, 60)
    west = rectangle(-28.2, 12.9, 23.4, 17.6)
    shop = [(16.5,-30), (59.8,-30), (59.8,-16.4), (48.4,-16.4),
            (48.4,-13.6), (29.7,-13.6), (16.5,-14.2)]
    for ring, height in [(tower,155.2), (west,46.9), (shop,7.6)]:
        m.prism(ring, -1, 4.9, glass("263849"), False)
        m.prism(ring, 4.9, 6, metal("b1b5b4"), False)
        m.prism(ring, 6, height, slate, roof)
        for side, w in enumerate(m.walls(ring)):
            if (ring is west and side == 1) or (ring is shop and side == 6):
                continue
            length = w.length
            if ring is not shop:
                offices(w, side + (4 if ring is west else 0),
                        ([16,32,16,32] if ring is tower else [12,8,12,8])[side],
                        38 if ring is tower else 10, m.detail)
                w.panel(length/2, 6, length-.4, 2.6, panes[0], .09)
            w.box(length/2, height-.38, length, .26, .38, edge, .04)
            bays = max(1, round(length/3.6))
            for i in range(bays):
                s = (i+.5)*length/bays
                if (i+side)%5 == 1:
                    w.panel(s, .42, length/bays-.3, 4, lights[1], .08)
                if m.detail:
                    w.box(s-length/bays/2, 0, .18, .25, 4.9, steel, .09)
    # Projecting glass entrance hoods at the two cross streets.
    for sign in (-1, 1):
        m.box(0, sign*31.5, 4.1, 10, 3.4, .34, metal("b6b8ad"))
        m.box(0, sign*31.5, 4.44, 9.6, 3.2, .27, glass("78a6ab"))
        for x in (-4.5,4.5):
            m.column(x, sign*32.7, 0, .16, 4.1, steel, 8)
    # Open chamfered screen around the mechanical deck.
    outer = [(-8.5,-25.2),(8.5,-25.2),(12.1,-21.4),(12.1,21.4),
             (8.5,25.2),(-8.5,25.2),(-12.1,21.4),(-12.1,-21.4)]
    inner = [(x-(.6 if x>0 else -.6), y-(.6 if y>0 else -.6)) for x,y in outer]
    m.sides(outer,155.2,outer,164,steel)
    m.sides(inner[::-1],155.2,inner[::-1],164,slate)
    m.cap(outer,164,edge,[inner])
    m.box(1.9,4.4,155.2,9.1,17.7,9.3,slate,top="acb0ae",bottom=False)
    if m.detail:
        for w in m.walls(outer):
            for i in range(12):
                w.panel(w.length/2,155.6+i*.69,w.length,.19,edge,.06)
        for x in (-6,5):
            for y in (-17,-10):
                m.box(x,y,155.2,6,6,2.5,edge,bottom=False)
                m.column(x,y,157.7,2.3,.35,steel,12)
                m.column(x,y,158.05,.56,.17,edge,8)
