"""Hunter's Point South, north tower. Local west faces Center Boulevard."""
from art import glass, metal, window, rectangle

PLACE = dict(name="52-03 Center Boulevard", at=[-73.9595, 40.742], angle=-15,
             group="building", view=[-8, 0, 83, 17.35, 59, 72],
             detail=105, replace=[[-2, -2, 34, 28]])

silver = metal("d8d7cc")
slate = metal("39434d")
sash = metal("94a9b1")
blue = glass("547384")
roof = "929994"


def facade(m, wall, base, count, rise, side, first):
    length = wall.length
    bays = round(length / 3.15)
    pitch = length / bays
    height = rise * count
    podium = first == 0
    # Narrow graphite recesses divide the silver window grids.
    slots = {bays//3, bays-1-bays//3}
    if side == 3:
        slots = {i for i in range(bays) if i % 3 == 2}
    if podium:
        slots = set()
    for j in range(count):
        z = base + j*rise
        wall.panel(length/2, z, length, .82 if podium else .59, "879397", .058)
        if podium or (m.detail and (first+j) % 3 == 0):
            wall.panel(length/2, z, length, .48 if podium else .22, silver, .113)
        if m.detail:
            wall.panel(length/2, z+rise-.52, length, .085, sash, .095)
    for i in range(bays):
        x = pitch*(i+.5)
        dark = i in slots
        if dark:
            wall.panel(x, base, pitch, height, slate, .15)
        elif m.detail:
            wall.panel(x, base, .103, height, sash, .136)
        for j in range(count):
            seed = ((first+j)*8941 + i*4729 + side*701 + 17)**2 % 997
            occupied = seed < (235 if podium else 155)
            if occupied or (m.detail and (dark or seed > 720)):
                tint = window("7896a0") if occupied else glass("446273" if dark else "658595")
                width = pitch * (.55 if dark else .84)
                if occupied and not dark:
                    width = pitch*.4
                dx = pitch*.235*(1 if seed%2 else -1) if occupied and not dark else 0
                wall.panel(x+dx, base+j*rise+(.94 if podium else .68), width,
                           rise-(1.32 if podium else .98), tint, .21 if dark else .08)
        if i == 0 or i in slots or i-1 in slots or i%2 == 0 or podium:
            edge = max(.13, i*pitch)
            if m.detail:
                wall.box(edge, base, .45 if podium else .26, .32, height,
                         silver, .13)
            else:
                wall.panel(edge, base, .33, height, silver, .235)
        elif m.detail:
            wall.panel(i*pitch, base, .13, height, sash, .14)


def build(m):
    # Successive terraces recede from the courtyard and 2nd Street.
    tiers = [
        (-37.4, 33.6, -21.7, 18.9, 2, 9.9),
        (-37.4, 29, -20.5, 18.9, 10, 39.9),
        (-37.4, 20, -16.5, 18.9, 9, 66.9),
        (-37.4, 13, -13, 18.9, 13, 105.9),
        (-37.4, 5, -8.3, 18.9, 22, 171.9),
    ]
    first, base = 0, 0
    for left, right, front, back, floors, top in tiers:
        x, y = (left+right)/2, (front+back)/2
        w, d = right-left, back-front
        ring = rectangle(x, y, w, d, 0)
        m.prism(ring, base, top, blue, cap=False)
        for side, wall in enumerate(m.walls(ring)):
            facade(m, wall, base, floors, (top-base)/floors, side, first)
        m.box(x, y, top-.36, w+.82, d+.82, .36, silver, top=roof)
        if m.detail:
            for side, wall in enumerate(m.walls(ring)):
                if side < 2 or top == 171.9:
                    wall.box(wall.length/2, top, wall.length, .16, .86, sash)
                    wall.box(wall.length/2, top+.86, wall.length, .22, .1, silver)
        base, first = top, first+floors

    # Projecting waterfront bays, with smaller panes in the intervening slots.
    for y in [-19, -10.5, -.8, 9.2, 16.2]:
        top = 39.9 if y < -16 else 105.9 if y < -8 else 171.9
        depth = 4.7 if y != 16.2 else 4.2
        m.box(-37.98, y, 0, 1.6, depth, top+.08, silver, bottom=False)
        wall = m.wall((-38.78, y+depth/2), (-38.78, y-depth/2))
        wall.panel(depth/2, .3, depth-.38, top-.6, blue, .06)
        for j in range(round((top-9.9)/3)):
            z = 9.9+3*j
            wall.panel(depth/2, z, depth-.32, .55, silver if j%3 == 0 else sash, .12)
            if (j*37+int(y*11))**2 % 131 < 22:
                wall.panel(depth*.28, z+.64, depth*.36, 2, window("7896a0"), .13)
        if m.detail:
            for f in [.34, .66]:
                wall.panel(depth*f, .3, .1, top-.6, silver, .18)

    m.box(-27, -23.85, 0, 21, 4.3, 9.9, slate, bottom=False)
    m.wall((-37.5,-26),(-16.5,-26)).row(7, .5, 8.8, 2.65, blue)
    m.box(-39.8, 4, 4.3, 4, 10, .47, slate)
    m.box(-39.8, 4, 4.77, 4.1, 10.1, .13, silver)
    if m.detail:
        for y in (-.45, 8.45):
            m.box(-41, y, 0, .25, .25, 4.3, slate)
        m.light(-40, 4, 3.9, 7, "ffcf94", True)

    m.box(-16, 5, 171.9, 28, 14, 5.2, slate, top="626d72", bottom=False)
    m.box(-19, 6, 177.1, 12, 7, 1.8, metal("50585c"), bottom=False)
    if m.detail:
        for i in range(7):
            m.box(-16, 5, 172.3+i*.67, 28.22, 14.22, .12, metal("687782"))
        for x in [-10, -6]:
            m.column(x, 4, 177.1, 1.55, 1.1, sash, 12)
            m.column(x, 4, 178.2, 1.24, .12, slate, 12)
