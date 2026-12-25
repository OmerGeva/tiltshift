"""1540 Broadway. Local west faces Times Square, local south faces 45th Street."""
from art import curtain, display, glass, metal, window

PLACE = dict(name="Bertelsmann Building", at=[-73.98482, 40.75806],
             angle=-28.25, group="building", view=[-3, 0, 111, 17.32, 44, 54],
             anchor=[-10, -4, 185], detail=52, replace=[[-1.6, .9, 12, 12]])

steel = metal("a9b8c1")
silver = metal("c3cdd1")
iron = metal("2f3a4d")
indigo = "535d76"          # opaque spandrels and piers of the blue skin
dark = "262d3b"
stone = "a3a09c"
deck = "a7a49b"
blue = curtain("4a74ad")
jade = curtain("64a89c")
pale = metal("a4ccc0")     # light green spandrels
F = 4.07                   # storey, matched to the lit rows of the glazing
BASE = 18.5
SHAFT, WING, CROWN, PROW = 167.8, 131.9, 175.9, 187.7


def storeys(low, high):
    return [k*F for k in range(int(low/F)+1, int(high/F)+1) if k*F < high-.8]


def indigo_skin(wall, a, b, low, high, out=0):
    """Blue windows in pairs behind a flat grid of dark indigo panels."""
    w = b-a
    n = max(1, round(w/3.15))
    step = w/n
    for i in range(n):
        s = a+(i+.5)*step
        wall.panel(s, low, step-.95, high-low, blue, out+.05)
        if wall.model.detail:
            wall.panel(s, low, .1, high-low, iron, out+.16)
    for z in storeys(low, high):
        wall.panel((a+b)/2, z-.8, w, 1.6, indigo, out+.11)


def green_skin(wall, a, b, low, high, out=0, band=pale, height=.95):
    """Green glass with silver mullions and pale spandrels."""
    w = b-a
    wall.panel((a+b)/2, low, w, high-low, jade, out+.05)
    for z in storeys(low, high):
        wall.panel((a+b)/2, z-height/2, w, height, band, out+.11)
    if wall.model.detail:
        n = max(1, round(w/1.55))
        for i in range(n+1):
            wall.panel(a+.06+i*(w-.12)/n, low, .12, high-low, steel, out+.16)


def green_floors(first, count, low=BASE, high=SHAFT):
    """Three-storey windows on a four-storey module, clipped to the shaft."""
    out = []
    k = first
    while k*F < high:
        z, top = max(low, k*F), min(high, (k+count)*F)
        if top-z > F*.8:
            out.append((z, top))
        k += 4
    return out


def recessed(wall, a, b, openings, low, high, depth):
    """Blue skin fills the gaps. Its solid returns frame real recesses."""
    z = low
    for bottom, top in openings+[(high, high)]:
        if bottom-z > .3:
            wall.box((a+b)/2, z, b-a, depth, bottom-z, indigo, depth/2)
            wall.panel((a+b)/2, z+(bottom-z)*.22, b-a-.9, (bottom-z)*.56, blue, depth+.05)
        if top > bottom:
            green_skin(wall, a, b, bottom, top)
        z = top


def shaft(m):
    D = .75
    # Inner volume. South and east cladding stands proud of the green bays.
    plan = [(-14.8,-22.5+D),(22.8-D,-22.5+D),(22.8-D,10.9),(-6,10.9),
            (-6,12.1),(-14.8,12.1)]
    m.prism(plan, BASE, SHAFT, indigo, deck)
    south = m.wall((-14.8,-22.5+D), (22.8,-22.5+D))
    # The top corner is wholly green, then narrows to one window bay.
    corner = 39*F
    strip = green_floors(4, 3, BASE, corner)
    wide = green_floors(5, 3)
    for a, b, high in ((0,6.1,corner),(10.1,19.2,SHAFT),(28.7,37.6,SHAFT)):
        south.box((a+b)/2, BASE, b-a, D, high-BASE, indigo, D/2)
        indigo_skin(south, a, b, BASE, high, D)
    recessed(south, 6.1, 10.1, strip, BASE, corner, D)
    recessed(south, 19.2, 28.7, wide, BASE, SHAFT, D)
    south.box(5.05, corner, 10.1, D, SHAFT-corner, jade, D/2, deck)
    green_skin(south, 0, 10.1, corner, SHAFT, D)

    east = m.wall((22.8-D,-22.5+D), (22.8-D,10.9))
    for a, b, low in ((0,12.6,BASE),(19,22.2,BASE),(22.2,32.65,WING)):
        east.box((a+b)/2, low, b-a, D, SHAFT-low, indigo, D/2)
        indigo_skin(east, a, b, low, SHAFT, D)
    recessed(east, 12.6, 19, wide, BASE, SHAFT, D)

    north = m.wall((22.8,10.9), (-6,10.9))
    indigo_skin(north, 0, north.length, WING, SHAFT)
    shoulder = m.wall((-6,12.1), (-14.8,12.1))
    indigo_skin(shoulder, 0, 3.3, WING, corner)
    indigo_skin(shoulder, 3.3, shoulder.length, BASE, corner)
    green_skin(shoulder, 0, shoulder.length, corner, SHAFT)
    # Broadway returns either side of the prow, with the same green corner.
    for wall, inner in ((m.wall((-14.8,-14.3),(-14.8,-22.5+D)), 0),
                        (m.wall((-14.8,12.1),(-14.8,2.7)), 1)):
        n = wall.length
        a, b = (3.1, n) if not inner else (0, n-3.1)
        indigo_skin(wall, a, b, BASE, corner)
        g = (0, 3.1) if not inner else (n-3.1, n)
        for bottom, top in strip:
            green_skin(wall, *g, bottom, top)
        green_skin(wall, 0, n, corner, SHAFT)


def wing(m):
    plan = [(-9.3,12.1),(-6,12.1),(-6,10.9),(22.8,10.9),(22.8,.5),(33.8,.5),
            (33.8,24.4),(-9.3,24.4)]
    m.prism(plan, BASE, WING, jade, deck)
    walls = m.walls(plan)
    for i in (4, 5, 6, 7):
        green_skin(walls[i], 0, walls[i].length, BASE, WING,
                   band=silver if i == 7 else pale, height=1.25 if i == 7 else .95)
    for i in (4, 5, 6, 7):
        w = walls[i]
        w.box(w.length/2, WING, w.length, .35, .9, steel, -.18)


def crown(m):
    """Solid blue piers with open louvred notches, and a sunken roof."""
    m.prism([(-5.4,-21.9),(22.2,-21.9),(22.2,10.3),(-5.4,10.3)],
            SHAFT, 172.3, indigo, deck)
    for a, b, piers in (
        ((-6,-22.5),(22.8,-22.5),[(0,3.4),(7.6,10.7),(19.6,22.7),(25.8,28.8)]),
        ((22.8,-22.5),(22.8,10.9),[(0,12.8),(19,33.4)]),
        ((22.8,10.9),(-6,10.9),[(0,3.4),(7.6,10.7),(19.6,22.7),(25.8,28.8)])):
        wall = m.wall(a, b)
        n = wall.length
        wall.box(n/2, SHAFT, n, .6, 4.2, indigo, -.3)
        wall.panel(n/2, SHAFT+1.1, n-.8, 1.9, glass("48648c"), .06)
        for lo, hi in piers:
            wall.box((lo+hi)/2, SHAFT, hi-lo, 1, CROWN-SHAFT, indigo, -.45)
        for (_, lo), (hi, _) in zip(piers, piers[1:]):
            wall.box((lo+hi)/2, 172, hi-lo, .3, 2.7, dark, -.85)
            wall.box((lo+hi)/2, 174.7, hi-lo, .7, .6, silver, -.45)
            if m.detail:
                wall.box((lo+hi)/2, 173.3, hi-lo, .2, .25, steel, -.6)
    # Stepped plant room and one row of six cooling fans behind the 45th St wall.
    m.box(3.2,-2.5,172.3,14,10.5,3.9,"d2d0c8")
    m.box(6.2,-4.6,176.2,6.6,4.6,2.9,"bebfba")
    m.box(8.6,-15.2,172.3,22,7,5.4,steel)
    for i in range(6):
        x = -.4+i*3.6
        m.column(x,-15.2,177.7,1.5,.5,iron,12 if m.detail else 6)
        if m.detail:
            m.column(x,-15.2,178.2,.45,.12,silver,8)
    if m.detail:
        m.column(1.2,-1.2,176.2,.25,1.1,steel,6)
        m.column(1.2,-1.2,177.3,.35,.6,"e2e2dc",12,1.5)
        for i in range(5):
            m.box(4+i*1.1,-4.6,179.1,.3,4.2,.35,iron)


def prow(m):
    """The bow tower: blue flanks, a green nose and an open framed top."""
    x0, x1, y0, y1 = -19.3, -5, -14.3, 2.7
    ring = [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    m.prism(ring, BASE, 172.3, indigo, deck)
    nose = [(x0,-1),(-20.8,-1),(-23.4,-5.2),(-23.4,-6.4),(-20.8,-10.6),(x0,-10.6)]
    m.prism(nose, BASE, 168, jade, deck)
    for i, wall in enumerate(m.walls(nose)[:5]):
        n = wall.length
        if i == 2:
            wall.panel(n/2, BASE, n, 168-BASE, silver, .07)
            continue
        green_skin(wall, 0, n, BASE, 168)
        # One single-storey strip then a three-storey group, between grey bands.
        for k in range(5, 41, 4):
            for j in (k, k+1):
                if j*F < 167:
                    wall.panel(n/2, j*F-.75, n, 1.5, silver, .2)
    for y in (-5.2,-6.4):
        m.box(-23.4, y, BASE, .4, .4, 168-BASE, silver)
    south, _, north, west = m.walls(ring)
    for wall, visible in ((south, (0, 4.5)), (north, (9.8, 14.3))):
        indigo_skin(wall, *visible, BASE, 172.3)
        # Two solid ends, a sill and a high beam leave a real opening.
        ends = [(0,4.5),(12.2,14.3)] if wall is south else [(0,2.1),(9.8,14.3)]
        for a, b in ends:
            wall.box((a+b)/2, 172.3, b-a, .8, PROW-172.3, indigo, -.4)
        indigo_skin(wall, *visible, 172.3, PROW-4)
        a, b = ends[0][1], ends[1][0]
        wall.box((a+b)/2, 172.3, b-a, .7, 7.2, indigo, -.4)
        wall.panel((a+b)/2, 173.7, b-a-.8, 4.4, glass("48648c"), 0)
        wall.box((a+b)/2, 186.4, b-a, .8, .9, silver, -.4)
        wall.box((a+b)/2, 183.2, b-a, .4, .45, steel, -.4)
        for t in (.33,.67) if m.detail else ():
            wall.box(a+t*(b-a), 179.5, .35, .4, 6.9, iron, -.4)
    for a, b in ((0,3.7),(13.3,17)):
        west.box((a+b)/2, 172.3, b-a, .8, PROW-172.3, indigo, -.4)
        indigo_skin(west, a, b, BASE, PROW-4)
    for z in (179, 183, 186.6):
        m.box(x1-.4, (y0+y1)/2, z, .7, y1-y0-1.6, .8, silver if z > 186 else steel)
    if m.detail:
        for x in (-15.6,-12.2,-8.8):
            m.box(x, (y0+y1)/2, 186.6, .3, y1-y0-1.6, .4, steel)
    spire(m)


def spire(m):
    """A mast on the bow with two sloping trusses folding back to the tower."""
    mast = (-22.6,-5.8)
    south, north = (-18.6,-10.1), (-18.6,-1.5)
    back = (-9.5,-5.8)
    levels = [168+i*8.2 for i in range(6)]      # last at 209
    # This upright is the highest feature in both versions, at the reported tip.
    m.column(*mast, 168, .55, 55, silver, 8 if m.detail else 5, .3)
    for foot in (south, north):
        m.column(*foot, 168, .42, 41, iron, 6 if m.detail else 4)
        m.beam((*foot,209), (*mast,222), .34, iron, 4)
        m.beam((*foot,209), (*back,183), .36, iron, 4)
        # Paired pale bars run between the mast and each outer post.
        for i, z in enumerate(levels):
            for dz in ((0, 2.3) if m.detail else (1.1,)) if i else (.6,):
                if z+dz > 210:
                    continue
                m.beam((*foot,z+dz), (*mast,z+dz), .42, silver, 4)
        for z, up in zip(levels, levels[1:]):
            m.beam((*foot,z+2.3), (*mast,up), .24, iron, 4 if m.detail else 3)
            if m.detail:
                m.beam((*mast,z+2.3), (*foot,up), .2, iron, 4)
    for z, up in zip(levels, levels[1:]):
        if m.detail:
            m.beam((*south,z), (*north,z), .26, iron, 4)
            m.beam((*south,z), (*north,up), .2, iron, 4)
            m.beam((*north,z), (*south,up), .2, iron, 4)
    m.beam((*south,209), (*north,209), .3, iron, 4)
    m.beam((*mast,222), (*back,184), .34, iron, 4)
    m.column(*back, 172.3, .4, 11.7, iron, 5)
    if m.detail:
        # Bracing on the inclined back, plus ladder rungs on the bow.
        for t in (.25,.5,.75):
            row = [tuple(p+(q-p)*t for p, q in zip((*foot,209),(*back,183)))
                   for foot in (south, north)]
            m.beam(*row, .2, iron, 4)
            m.beam(row[0], (row[0][0],row[0][1],172.3), .22, iron, 4)
            m.beam(row[1], (row[1][0],row[1][1],172.3), .22, iron, 4)
        for i in range(18):
            z = 170+i*2.8
            m.box(mast[0]-.7, mast[1], z, .9, .16, .16, silver)


def podium(m):
    plan = [(-33.7,-29.3),(22.8,-29.3),(22.8,.5),(33.8,.5),
            (33.8,31.2),(-2.1,31.2),(-2.1,25.3),(-33.7,25.3)]
    m.prism(plan, 0, BASE, dark, "8b8984")
    walls = m.walls(plan)
    south, north, west = walls[0], walls[4], walls[7]
    # Dark two-storey retail base with separate shop windows.
    for wall, length in ((west, west.length), (south, 32), (north, north.length)):
        n = round(length/5.2)
        step = length/n
        for i in range(n):
            s = (i+.5)*step
            wall.panel(s, .5, step-1.1, 3.9, (window if i%4 == 1 else glass)("6d8f9d"), .1)
            wall.panel(s, 5, step-1.1, 2.5, (window if i%5 == 3 else glass)("58758a"), .1)
        if m.detail:
            wall.box(length/2, 4.45, length, .3, .4, iron, .15)
    for i in range(3 if m.detail else 0):
        north.panel(north.length/2, 9.2+i*3, north.length-1.2, 1.9, glass("58758a"), .1)
    # Continuous billboard belt round the 45th Street corner, unlettered.
    def screen(wall, a, b, z, h, color, out):
        wall.box((a+b)/2, z, b-a, .8, h, iron, out-.45)
        wall.panel((a+b)/2, z+.3, b-a-.5, h-.6, display(color), out)
    for wall, spans in (
        (west, [(0,14,"b34a58"),(14,34,"35558f"),(34,54.6,"6a4a90")]),
        (south, [(0,10.5,"6a4a90"),(10.5,21.5,"3f7f98"),(21.5,32,"c98556")])):
        for a, b, color in spans:
            screen(wall, a, b, 8.6, 11, color, 1.3)
        end = spans[-1][1]
        wall.box(end/2, 19.7, end, 1.3, .35, silver, .75)
    # Measured upper signs stand on the podium edge behind a pale lit shelf.
    screen(west, 38, 54.6, 21.8, 15, "2c78ab", .1)
    screen(south, 0, 12, 21.8, 15, "39455f", .1)
    screen(west, 10, 32, 22.5, 12.2, "a8465f", .1)
    for wall, spans in ((west,[(38,54.6),(10,32)]), (south,[(0,12)])):
        for a, b in spans:
            count = 5 if m.detail else 2
            for i in range(count):
                s = a+1+(b-a-2)*i/(count-1)
                wall.box(s, BASE, .3, .3, 15, steel, -1.4)
                if m.detail:
                    m.beam(wall.pt(s,33,-1.4), wall.pt(s,BASE,-4.6), .14, steel, 4)
    # Office entrance on 45th: metal portal, glass wall and split glass canopy.
    for s in (33.4, 45.2):
        south.box(s, 0, 1.5, 1.2, BASE, steel, .3)
    south.panel(39.3, .2, 10.3, 5.3, window("d9a86c"), .1)
    south.panel(39.3, 5.9, 10.3, 10, glass("7f8b92"), .1)
    south.box(39.3, 5.5, 10.3, .4, .4, steel, .2)
    for a, b, za, zb in ((34.1,38.8,14.4,15.8),(39.8,44.5,15.8,14.4)):
        q = [south.pt(a,za,.1),south.pt(a,za,4.4),south.pt(b,zb,4.4),south.pt(b,zb,.1)]
        m.quad(q[3],q[2],q[1],q[0], steel)
        m.quad(*q, steel)
        m.beam(q[1], q[2], .3, silver, 4)
    green_skin(south, 34.2, 44.4, 15.9, BASE, .1)
    # Granite service bay beside the Lyceum, with its high window and drive.
    south.panel(51.2, 0, 10.6, BASE, stone, .08)
    south.panel(49.4, .1, 6.2, 5.4, dark, .14)
    south.panel(49.4, 7.6, 5.4, 4.2, glass("5f6c78"), .14)
    south.box(49.4, 12.1, 6.4, .5, 1.1, steel, .25)
    if m.detail:
        for i in range(1, 6):
            south.panel(34.1+i*1.73, .2, .14, 12.9, iron, .18)
        for z in (6.4, 12.4, 15.4):
            south.panel(54.5, z, 4, .1, "85837f", .12)
        south.panel(49.4, 7.6, .16, 4.2, iron, .19)
        for s in (32.9, 45.9):
            m.beam(south.pt(s,9.4,.9), south.pt(s,15.4,3), .09, silver, 5)
            m.quad(south.pt(s,10,1.1),south.pt(s,8.4,2.6),south.pt(s,14.9,2.8),south.pt(s,15,2.85),"5a4258")
            m.quad(south.pt(s,15,2.85),south.pt(s,14.9,2.8),south.pt(s,8.4,2.6),south.pt(s,10,1.1),"5a4258")
    # Low plant on the retail roof, seen between the signs.
    for x, y, w, d, h in ((-27,-21,5,8,2.6),(-26,-3,4,9,2),(-24,14,7,7,2.8),(-18,19,5,5,1.8)):
        m.box(x, y, BASE, w, d, h, "b4b2aa")
        if m.detail:
            m.box(x, y, BASE+h, w-1, d-1, .3, iron)


def build(m):
    podium(m)
    wing(m)
    shaft(m)
    crown(m)
    prow(m)
