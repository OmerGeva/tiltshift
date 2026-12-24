"""225 Broadway. Local east faces Broadway, north faces Barclay."""
from art import ashlar, brick, glass, metal, window

PLACE = dict(name="Transportation Building", at=[-74.00865374, 40.71200081],
             angle=-32.22, group="tower", detail=84, replace=[[0, 0, 6, 6]],
             anchor=[2.7, -.5, 166.1], view=[2, 0, 87, 17.55, 53, -89])

BUFF = brick("c4a58a")
STONE = ashlar("d9c6ac")
TRIM = "ebd6b4"
SHADE = "96775f"
ROOF = "756e66"
PANE = glass("35495a")
LIGHT = window("ffd598")


def block(w, e, s, n, cut=0):
    if not cut:
        return [(w,s), (e,s), (e,n), (w,n)]
    return [(w+cut,s), (e-cut,s), (e,s+cut), (e,n-cut),
            (e-cut,n), (w+cut,n), (w,n-cut), (w,s+cut)]


def offices(m, wall, face, low, high, floors, bays, arched=False, crown=False):
    step = (high-low)/floors
    pitch = wall.length/bays
    for bay in range(bays):
        center = pitch*(bay+.5)
        count = 3 if crown and bay == bays//2 else 2
        gap = min(1.7, pitch*.86/count)
        width = gap*.76
        for row in range(floors):
            z = low+row*step+.73
            h = min(2.18, step*.55)
            lit = ((row*13 + bay*7 + face*17 + int(low)*3 + row*bay*3) % 31 < 5)
            if not m.detail and not lit:
                wall.panel(center, z, gap*(count-1)+width, h, PANE, .09)
                continue
            for k in range(count):
                x = center+gap*(k-(count-1)/2)
                color = LIGHT if lit and k == (row+bay+face)%count else PANE
                if m.detail and arched and row == floors-1:
                    wall.arch(x, z-.1, width+.32, h+.65, TRIM, .075, 6)
                    wall.arch(x, z, width, h+.4, color, .14, 6)
                else:
                    wall.panel(x, z, width, h, color, .12)
                if m.detail:
                    wall.panel(x, z+h*.52, width, .105, "252e35", .19)
                    wall.panel(x, z-.14, width+.24, .15, TRIM, .17)


def cornice(m, ring, top):
    for wall in m.walls(ring):
        mid = wall.length/2
        wall.box(mid, top-.32, wall.length+.14, .42, .34, TRIM)
        if m.detail:
            wall.panel(mid, top-.54, wall.length, .19, SHADE, .08)
            if wall.length > 4 and top != 160.6:
                n = round(wall.length/1.46)
                for j in range(n):
                    x = wall.length*(j+.5)/n
                    wall.arch(x, top-1.14, .99, .74, SHADE, .06, 5)
                    wall.arch(x, top-1.15, .79, .6, BUFF, .14, 5)


def build(m):
    base = block(-23.65, 24.8, -15.9, 14.5)
    m.prism(base, 0, 14.8, STONE, ROOF)
    for face, wall in enumerate(m.walls(base)):
        if face not in (1, 2):
            continue
        bays = 5 if face == 1 else 8
        pitch = wall.length/bays
        for j in range(bays):
            x = (j+.5)*pitch
            wall.panel(x, .15, 4.55, 4.25, PANE, .1)
            wall.panel(x, 4.8, 3.95, 3.35, PANE, .1)
            if m.detail:
                for dx in (-1, 0, 1):
                    wall.panel(x+dx, .15, .14, 8, metal("756550"), .18)
                wall.box(x, 4.2, 4.7, .84, .36, "304845", .32)
                wall.box(x, 8, 4.16, .86, .45, "29514b", .3)
        offices(m, wall, face, 8.45, 14.8, 2, bays)
        wall.box(wall.length/2, 11.4, wall.length, .55, .27, TRIM)
        wall.box(wall.length/2, 14.45, wall.length, .62, .35, SHADE)

    # Rear annex steps down twice towards the adjoining lot.
    annex = block(-23.65, -18.1, -4.7, 14.5)
    m.prism(annex, 14.8, 59.4, BUFF, ROOF)
    walls = m.walls(annex)
    offices(m, walls[2], 2, 14.8, 59.4, 12, 1)
    offices(m, walls[3], 3, 14.8, 59.4, 12, 3)

    shaft = block(-18.1, 24.8, -15.9, 14.5)
    m.prism(shaft, 14.8, 84.5, BUFF, ROOF)
    for side, wall in enumerate(m.walls(shaft)):
        if side == 3:
            offices(m, wall, side, 59.4, 84.5, 7, 5, True)
        else:
            offices(m, wall, side, 14.8, 84.5, 19, (7,5,7)[side], True)
        wall.box(wall.length/2, 80.45, wall.length, .38, .28, TRIM)
    cornice(m, shaft, 84.5)

    # Deep corner piers flank recessed window fields at the first two terraces.
    for low, high, w, e, s, n, inset, pier in [
        (84.5, 91.6, -18.1, 24.8, -15.9, 14.5, 1.8, 6.7),
        (91.6, 104.6, -15.3, 21.9, -13.4, 11.5, 1.5, 4.8)
    ]:
        inner = block(w+inset, e-inset, s+inset, n-inset)
        m.prism(inner, low, high, BUFF, ROOF)
        for side, wall in enumerate(m.walls(inner)):
            a = pier-inset
            field = m.wall(wall.xy(a), wall.xy(wall.length-a))
            offices(m, field, side, low, high, 2 if low < 90 else 4,
                    5 if side%2 == 0 else 3)
        for x in (w, e-pier):
            for y in (s, n-pier):
                cap = (88.5 if y == s or x == w else 91.6) if low < 90 else high
                corner = block(x, x+pier, y, y+pier)
                m.prism(corner, low, cap, BUFF, False)
                # Cap only the L outside the recessed block.
                ox = x if x == w else e
                oy = y if y == s else n
                dx = 1 if x == w else -1
                dy = 1 if y == s else -1
                ledge = [(ox+dx*u, oy+dy*v) for u,v in
                         [(0,0),(pier,0),(pier,inset),(inset,inset),(inset,pier),(0,pier)]]
                m.cap(ledge[::dx*dy], cap, ROOF)
                walls = m.walls(corner)
                for side in (0 if y == s else 2, 3 if x == w else 1):
                    offices(m, walls[side], side, low, cap, round((cap-low)/3.5), 1)
                    walls[side].box(pier/2, cap-.34, pier+.15, .45, .35, TRIM)

    for ring, low, high, rows, bays in [
        (block(-12,18.9,-10.6,9), 104.6,112.5,2,(5,3)),
        (block(-8.3,13.8,-8.8,7.7,1.7), 112.5,160.6,12,(4,3)),
        (block(-7.95,13.45,-8.45,7.35,1.7), 160.6,166.1,1,(5,3))
    ]:
        m.prism(ring, low, high, BUFF, ROOF)
        for i, wall in enumerate(m.walls(ring)):
            if wall.length < 3:
                continue
            side = i if len(ring)==4 else i//2
            offices(m, wall, side, low, high, rows, bays[side%2], True, rows == 1)
        cornice(m, ring, high)
    if m.detail:
        m.box(1, -1, 166.1, 5, 4, .72, metal("90877a"))
        m.column(-2, 2, 166.1, 1.12, 2.1, SHADE, 8, cap=ROOF)
