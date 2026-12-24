"""Broadway tower with bowed window bays and an open limestone skyline."""
from art import ashlar, glass, metal, window

PLACE = dict(name="15 Central Park West (Tower)", at=[-73.98163675, 40.77000088],
             angle=-27.9, group="building", view=[8, -5, 84, 17.48, 61, -82],
             detail=105, replace=[[0, 0, 30, 34]])

stone = ashlar("e2d4be")
trim = "f5e9d3"
roof = "948d80"
bronze = metal("544f48")
dark = glass("547084")
light = window("8297a0")


def build(m):
    def block(x, y, w, d, bottom, top, color=stone):
        m.box(x, y, bottom, w, d, top-bottom, color, top=roof, bottom=False)

    def pane(side, floor, bay):
        seed = floor*37 + bay*19 + side*71 + (floor+3)*(bay+7)*13
        return light if seed % 53 < 9 else dark

    def row(wall, side, floor, z, count, height=2.55, shop=False):
        step = (wall.length-.8)/count
        for i in range(count):
            s = .4 + (i+.5)*step
            wide = shop or (side == 1 and i in (2, 7))
            width = step*(.85 if wide else .62)
            h = height + (.6 if wide and not shop else 0)
            wall.panel(s, z, width, h, pane(side, floor, i), .085)
            if m.detail:
                wall.panel(s, z+h*.73, width, .09, trim, .15)
                if width > 1.85:
                    wall.panel(s, z, .09, h, trim, .16)
                if wide:
                    wall.panel(s, z-.14, width+.15, .14, bronze, .14)

    # Broadway changes direction relative to the Manhattan street grid.
    base = [(-1,-35.3),(20,-35.3),(20,26.2),(-35.3,26.2),
            (-25.7,9.6),(-23.5,10.9),(-16,-2.1),(-18.6,-3.5)]
    m.prism(base, -.6, 25.4, stone, cap=roof)
    for k, wall in enumerate(m.walls(base)):
        if wall.length < 4:
            continue
        for j, (z, h) in enumerate([(0.5,6.4),(8,4.7),(14,3.8),(19.5,3.8)]):
            row(wall, k+10, j, z, round(wall.length/4), h, j < 2)
        for z in ((7.2,13.2,24.6) if m.detail else (24.6,)):
            wall.box(wall.length/2, z, wall.length, .62, .45, trim)
        if k >= 3:
            wall.box(wall.length/2, 5.4, wall.length-.7, 1.8, .34, bronze, .8)

    # Straight shaft, with a faceted oriel at either end of the park front.
    shaft = [(1,-29.6),(20,-29.6),(20,-28.6),(21,-27.4),(21,-24),
             (20,-22.7),(20,11),(21,12.2),(21,15.7),(20,17),(20,18.3),
             (-2.5,18.3),(-2.5,8.3),(-5,8.3),(-5,-2),(-3.3,-2),
             (-3.3,-19.6),(-2.4,-19.6),(-2.4,-23.3),(1,-23.3)]
    m.prism(shaft, 25.4, 139.2, stone, cap=roof)
    walls = m.walls(shaft)
    for k, count in [(0,6),(5,10),(10,7),(11,3),(13,3),(15,5),(19,2)]:
        wall = walls[k]
        for j in range(28):
            row(wall, 1 if k == 5 else k+2, j+4, 26.15+4*j, count)
        for z in ((26, 128.9, 138.4) if m.detail else (128.9,)):
            wall.box(wall.length/2, z, wall.length, .84, .48, trim)
        if m.detail and k == 5:
            for i in (2,3,7,8):
                wall.box(.4+i*(wall.length-.8)/10, 26.5, .32, .48, 102, trim)

    for k in (2,3,4,6,7,8):
        wall = walls[k]
        for j in range(28):
            z = 25.85+4*j
            wall.panel(wall.length/2, z, wall.length-.16, 3.32, pane(23, j, k), .08)
            if m.detail:
                wall.panel(wall.length/2, z+2.57, wall.length, .11, trim, .15)
                if wall.length > 3:
                    for s in (1,2.35):
                        wall.panel(s, z, .11, 3.32, trim, .16)
        if m.detail:
            wall.box(wall.length/2, 129.4, wall.length, .7, .5, trim)

    # Terraced penthouses and the chamfered southern pavilion.
    def penthouse(ring, low, high, floors):
        m.prism(ring, low, high, stone, cap=roof)
        for i, wall in enumerate(m.walls(ring)):
            for j in range(floors):
                row(wall, i+34, j+int(low), low+.75+j*(high-low)/floors,
                    max(1, round(wall.length/3.6)), 3)
            if m.detail:
                wall.box(wall.length/2, high-.5, wall.length, .58, .35, trim)

    penthouse([(3,-24.7),(6,-27.9),(11,-27.9),(14,-24.7),(14,-20.2),(3,-20.2)],
              139.2,148.9,2)
    block(8.5,-22.6,7,4.8,148.9,154.1)
    penthouse([(-2.5,11.4),(17.3,11.4),(17.3,18.2),(-2.5,18.2)],139.2,144.4,1)
    penthouse([(-5,-2),(1.4,-2),(1.4,11.3),(-2.5,11.3),(-2.5,8),(-5,8)],
              139.2,149.2,2)
    penthouse([(1.4,-20.2),(16.3,-20.2),(16.3,1.6),(1.4,1.6)],139.2,154.2,3)
    penthouse([(1.4,1.6),(20,1.6),(20,11.3),(1.4,11.3)],139.2,159.7,4)

    # Hollow parapets, with a four-opening loggia on each long elevation.
    for x in (2.25,15.45):
        for y in (-13,-9.6,-6.2,-2.8,.6):
            block(x,y,1.65,.85,154.2,162.95)
        block(x,-6.2,1.7,14.5,162.95,163.55,trim)
    for x,y,w,d,z,h in [(8.85,-16.9,14.9,6.6,154.2,164.5),
                         (10.7,6.45,18.6,9.7,159.7,167.4)]:
        for sign in (-1,1):
            block(x,y+sign*(d-.65)/2,w,.65,z,h)
            xx = x+sign*(w-.65)/2
            block(xx,y,.65,d-1.3,z,h)
            wall = m.wall((xx+sign*.325,y-sign*d/2),(xx+sign*.325,y+sign*d/2))
            wall.row(3 if d>8 else 1,z+1.5,h-z-3,.96,dark,out=.11)
        if m.detail:
            block(x,y,w-3,d-3,z,z+1.4,bronze)
