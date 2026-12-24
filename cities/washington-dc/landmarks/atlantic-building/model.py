"""Atlantic Building, 950 F Street NW. New offices behind an 1887 front and rowhouses."""
from zlib import crc32
from art import (rectangle, brick, glass, window, metal, ashlar, standing_seam,
                 shingle, washed, along, edges)

PLACE = dict(
    name='Atlantic Building',
    at=[-77.025422, 38.8970189],
    angle=0,
    group='building',
    detail=62,
    replace=[[0, 0, 14, 14]],
    view=[-3, 2, 15, 18.75, 55, 142],
)

# Storey lines of the 2006 block. Index 0 is the street, index 10 the main roof.
F = [0]+[4.6+3.4444*i for i in range(10)]
BASE = -2.5

tan = brick("d3a67c")
stone = ashlar("aaa29c")
lime = "ddd0b8"
steel = metal("8d9a9f")
gravel = "c0b096"
deck = "cbc5b8"
red = brick("98463a")
brown = ashlar("93503f")
terra = "8a3b30"
slate = shingle("727c8a")
zinc = "a3adb8"
dark = glass("56717d")
room = window("5c7480")


def pane(*key, every=5):
    """The same rooms are occupied in the near and far versions."""
    return room if crc32(repr(key).encode()) % every == 0 else dark


def sash(w, key, s, z, width, h, trim=lime, frame="59645f", halves=2, out=.06):
    w.panel(s, z, width, h, pane(key, round(s, 1), round(z, 1)), out)
    if w.model.detail:
        w.panel(s, z+h, width+.3, .3, trim, out)
        w.panel(s, z-.16, width+.2, .16, trim, out+.03)
        for i in range(1, halves):
            w.panel(s+width*(i/halves-.5), z, .11, h, frame, out+.04)


def rows(w, key, a, b, n, floors, width=2.1, h=2.05):
    """Paired office windows between two distances along a wall."""
    for k in floors:
        for i in range(n):
            sash(w, key, a+(b-a)*(i+.5)/n, F[k]+.75, width, h)


def glazing(w, key, a, b, floors, n, out=.1):
    """A metal framed vertical strip or a glazed top storey."""
    low, high = F[floors[0]], F[floors[-1]+1]
    width = (b-a)/n
    w.panel((a+b)/2, low, b-a, high-low, dark, out)
    for k in floors:
        for i in range(n):
            if pane(key, k, i, every=6) is room:
                w.panel(a+width*(i+.5), F[k]+.55, width-.14, 2.6, room, out+.05)
        if w.model.detail:
            w.panel((a+b)/2, F[k], b-a, .34, steel, out+.1)
    if w.model.detail:
        for i in range(n+1):
            s = min(b-.05, max(a+.05, a+width*i))
            w.panel(s, low, .1, high-low, steel, out+.13)


def rim(m, ring, z, h, tint, sides, width=.32):
    walls = m.walls(ring)
    for i in sides:
        w = walls[i]
        w.box(w.length/2, z, w.length, width, h, tint, -width/2)


def hooded(w, key, s, z, width, h, trim, arch=True, out=.05):
    """A rowhouse window with a pale hood or a flat cornice."""
    if w.model.detail:
        if arch:
            w.arch(s, z-.12, width+.46, h+.42, trim, out, 6)
        else:
            w.panel(s, z-.14, width+.3, h+.24, trim, out)
            w.box(s, z+h+.08, width+.62, .26, .24, trim, .13)
    p = pane(key, round(s, 1), round(z, 1))
    if arch:
        w.arch(s, z, width, h, p, out+.05, 6 if w.model.detail else 3)
    else:
        w.panel(s, z, width, h, p, out+.05)
    if w.model.detail:
        w.panel(s, z+h*.47, width, .08, trim, out+.09)


def shop(w, key, a, b, n, top, frame, sill=.5):
    step = (b-a)/n
    w.panel((a+b)/2, 0, b-a, top, frame, .05)
    for i in range(n):
        w.panel(a+step*(i+.5), sill, step-.38, top-sill-.6,
                pane(key, "shop", i, every=3), .1)


def dormer(m, w, s, z, width, h, key, paint=zinc, setback=0):
    depth = 1.5
    w.box(s, z, width, depth, h, paint, -setback-depth/2)
    w.box(s, z+h, width+.3, depth+.15, .2, paint, -setback-depth/2)
    w.arch(s, z+.25, width*.66, h-.4, pane(key, s), .05-setback, 6 if m.detail else 3)


def offices(m):
    # Ten storeys. The rear diagonal follows the surveyed alley edge.
    main = [(-30, -12.94), (5.47, -19.06), (5.47, -26.25), (31.5, -26.2),
            (31.5, 5), (.2, 5), (.2, 10.6), (-30, 10.6)]
    m.prism(main, BASE, F[10], tan, gravel)
    rim(m, main, F[10], .55, lime, range(8))
    diag, notch, south, east, north2, _, north, west = m.walls(main)
    # The glazed corner and top storey look toward 10th Street.
    L = west.length
    rows(west, "w", 3.5, 7.2, 1, [6, 7, 8])
    rows(west, "w", 7.2, L-.8, 4, [7, 8])
    rows(west, "w", .8, 3.5, 1, [])
    glazing(west, "wt", .15, L-.3, [9], 9, .14)
    glazing(west, "wc", .15, 3.3, range(4, 9), 2)
    west.box(L/2, F[10]+.1, L+1, 1.3, .3, steel, .35)
    L = north.length
    glazing(north, "nc", L-3, L-.15, range(4, 9), 2)
    glazing(north, "nt", L-3, L-.15, [9], 2, .14)
    rows(north, "n", L-12.6, L-3.3, 3, range(4, 10))
    rows(north, "n", .6, L-13, 5, [9])
    rows(north2, "n2", .5, north2.length-.5, 9, [9])
    rows(east, "e", .6, east.length-.6, 9, [9])
    rows(south, "s", .5, south.length-.5, 7, range(1, 10))
    south.panel(9, 0, 7, 3.9, "59605f", .06)
    south.panel(19, 0, 5, 3.9, "59605f", .06)
    rows(notch, "sw", .4, notch.length-.4, 2, range(1, 10))
    # The west end of the diagonal disappears behind the 10th Street wing.
    rows(diag, "d", .8, 19.4, 5, [7, 8, 9])
    rows(diag, "d", 20.6, diag.length-.6, 4, range(1, 10))

    # Nine storey shoulder, wrapping behind the preserved fronts.
    ring = [(31, -25.95), (35.13, -25.93), (35.13, -22.43), (36.35, -21.41),
            (36.1, 8.82), (34.8, 10.6), (13.9, 10.6), (13.9, 12.4), (.2, 12.4),
            (.2, 20.5), (-9.6, 22.02), (-17.1, 22.02), (-17.1, 9), (0, 0), (31, 0)]
    m.prism(ring, BASE, F[9], tan, gravel)
    walls = m.walls(ring)
    rim(m, ring, F[9], .5, lime, [0, 1, 2, 3, 4, 5, 6, 7])
    rows(walls[0], "e0", .3, 3.8, 1, range(1, 9))
    rows(walls[3], "e1", .8, walls[3].length-.5, 8, range(1, 9))
    walls[3].panel(walls[3].length/2, 0, walls[3].length, F[1], stone, .05)
    w = walls[5]
    rows(w, "ne", .5, w.length-3.4, 5, range(4, 9))
    glazing(w, "ng", w.length-3.1, w.length-.2, range(4, 9), 2)

    # Entrance bay. Its brick skin stops below a bent glass storey.
    box = [(-17.3, 9), (.2, 9), (.2, 22.3), (-17.3, 22.3)]
    m.prism(box, F[2], F[8], tan, deck)
    m.prism([(-17.35, 9), (.2, 9), (.2, 22.38), (-17.35, 22.38)], BASE, F[2]+.15,
            stone, lime)
    front, side = m.walls(box)[2:]
    for i in (9, 10, 11):
        g = walls[i]
        glazing(g, "g%d" % i, .05, g.length-.05, [8], max(1, round(g.length/1.9)))
        g.box(g.length/2, F[9], g.length+.7, 1.3, .3, steel, .2)
    side_floor = range(4, 8)
    rows(side, "es", .9, 11, 3, side_floor)
    # From Atlantic Building to the corner: a single bay, three wide bays and glass.
    for k in range(2, 8):
        sash(front, "f", 1.25, F[k]+.75, 1.0, 2.05, halves=1)
    for i in range(3):
        s = 3.75+i*3.05
        for a in (2, 4):
            h = F[a+2]-F[a]-1.05
            front.panel(s, F[a]+.65, 2.25, h, dark, .06)
            for k in (a, a+1):
                if pane("fd", i, k) is room:
                    front.panel(s, F[k]+.75, 2.05, 2.2, room, .09)
            if m.detail:
                front.panel(s, F[a+1]-.2, 2.25, .7, steel, .12)
                front.panel(s, F[a]+.65, .12, h, steel, .15)
                front.panel(s, F[a+2]-.4, 2.6, .32, lime, .1)
                front.panel(s, F[a]+.48, 2.5, .17, lime, .1)
        for k in (6, 7):
            sash(front, "f", s, F[k]+.75, 2.1, 1.95)
    glazing(front, "ft", 12.1, 15.9, range(2, 8), 3, .16)
    front.box(6, F[7]+.12, 12, .3, .3, lime, .08)
    front.box(8.75, F[2]-.15, 17.6, .34, .34, lime, .2)
    # Metal posts close the glazed corners.
    m.box(-17.08, 22.0, F[8], .5, .5, F[9]-F[8], steel)
    m.box(-29.98, 10.58, F[4], .5, .5, F[10]-F[4], steel)
    # Stone entrance and the surveyed glass canopy, with blank fascia.
    for s, wide in ((4.2, 4.9), (9.2, 4.0), (14.1, 3.6)):
        front.panel(s, F[1]+.75, wide, 2.1, pane("lobby", s, every=2), .15)
        front.panel(s, .1, wide, 3.75, pane("door", s, every=2), .15)
        if m.detail:
            for d in (-.33, 0, .33):
                front.panel(s+wide*d, .1, .13, 3.75, steel, .2)
                front.panel(s+wide*d, F[1]+.75, .13, 2.1, steel, .2)
    m.box(-6.47, 23.63, 4.25, 12.6, 2.5, .38, steel, top=glass("8aa2a6"))
    if m.detail:
        for x in (-11.8, -8.2, -4.7, -1.1):
            m.beam((x, 24.7, 4.6), (x, 22.4, 7.4), .05, steel, 4)
        for x in (-9.5, -3.4):
            m.light(x, 23.6, 4.1, 4, "ffce91")


def tenth_street(m):
    # Six brick storeys below a skewed glass floor and a south terrace.
    low = [(-36.3, -21.25), (-10.64, -21.25), (-10.64, -10), (-29, 3.4), (-36.3, 3.4)]
    m.prism(low, BASE, F[6], tan, deck)
    rim(m, low, F[6], .5, lime, [0, 1, 4])
    south, back, _, _, west = m.walls(low)
    rows(west, "ts", 1, 19.6, 6, range(1, 6))
    glazing(west, "tg", 20.4, 23.9, range(1, 6), 2)
    west.box(12.32, BASE, 24.66, .24, F[1]-BASE, stone, .05)
    shop(west, "tenth", 1, 23.6, 6, 3.9, "4c5654", .4)
    west.box(12.32, F[1], 24.7, .4, .3, lime, .14)
    rows(south, "tb", 1, 25, 6, [5])
    rows(back, "tr", .5, 7.5, 2, range(1, 6))
    m.box(-37.8, -11.65, 4.1, 3, 17.2, .35, steel, top=glass("8aa2a6"))
    ring = [(-35.4, -14.2), (-10.7, -18.45), (-10.7, -10), (-28, 3.4), (-31.6, 3.4),
            (-34.4, -7.7)]
    m.prism(ring, F[6], F[7], tan, deck)
    walls = m.walls(ring)
    for i in (0, 1, 4, 5):
        w = walls[i]
        if i != 1:
            glazing(w, "u%d" % i, .05, w.length-.05, [6], max(2, round(w.length/2)))
        w.box(w.length/2, F[7], w.length+.4, .8, .3, steel, .1)


def atlantic(m):
    # The 1887 red front: three storeys of brownstone and five of brick.
    x0, x1, y0, y1 = .2, 13.9, 12, 22.4
    top = F[8]+.2
    plan = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(plan, BASE, top+.9, red, gravel)
    w = m.walls(plan)[2]
    mid = w.length/2
    w.box(mid, BASE, w.length, .3, 11.75-BASE, brown, .1)
    # Columns between the shopfronts and doorway.
    shop(m.wall(w.xy(0, .25), w.xy(w.length, .25)), "atl", .5, w.length-.5, 3, 4.3, "573a30")
    for s in (.42, 5.35, 8.35, w.length-.42):
        w.box(s, 0, .8, .35, 4.3, "8d3f2f", .4)
    w.box(mid, 4.25, w.length+.1, .55, .5, "8d3f2f", .4)
    bays = ((2.95, 3.5), (mid, 1.65), (w.length-2.95, 3.5))
    for s, wide in bays:
        n = 3 if wide > 2 else 1
        mull = "6b7067"
        # Lower and upper pairs of great arches.
        for z, floors, out in ((5.0, 1, .3), (12.35, 2, .06)):
            for j in range(floors):
                h = 2.45
                w.panel(s, z+j*3.45, wide, h, pane("atl", s, z, j), out)
                if m.detail:
                    w.panel(s, z+j*3.45+h, wide+.3, .75, terra, out+.03)
                    for q in range(1, n):
                        w.panel(s+wide*(q/n-.5), z+j*3.45, .16, h, mull, out+.05)
            z += floors*3.45
            rise = 3.0
            arch = max(0, rise-wide/2)
            w.panel(s, z, wide, arch, pane("atl", s, z), out)
            if m.detail:
                w.arch(s, z+arch-.02, wide+1.2, wide/2+.62, terra, out-.02, 12)
            w.arch(s, z, wide, rise, pane("atl", s, z), out+.03, 12 if m.detail else 5)
            if m.detail:
                for q in range(1, n):
                    w.panel(s+wide*(q/n-.5), z, .16, rise*.88, mull, out+.08)
        # A row of small arches, then the attic windows.
        for q in range(n):
            u = s+(q-(n-1)/2)*1.27
            if m.detail:
                w.arch(u, 22.55, 1.2, 2.45, terra, .04, 7)
            w.arch(u, 22.6, .86, 2.1, pane("atl7", s, q), .08, 6 if m.detail else 3)
            wide8 = .86 if n > 1 else 1.7
            w.panel(u, 26.15, wide8, 2.05, pane("atl8", s, q), .08)
            if m.detail:
                w.panel(u, 27.1, wide8, .09, mull, .12)
    # Brick piers and bands divide the middle storeys.
    for s in (.5, 5.2, w.length-5.2, w.length-.5):
        w.box(s, 11.95, .72, .2, 7.3, red, .08)
        if m.detail:
            for z in (14.3, 17.7):
                w.panel(s, z, .72, .4, "ad6955", .2)
            w.box(s, 19.1, .95, .3, .42, terra, .13)
    for z, depth in ((11.7, .5), (22.0, .32), (25.35, .5), (28.75, .36)):
        w.box(mid, z, w.length+.12, depth, .34, terra, .15)
    # Pierced parapet and raised name panel, without its date.
    w.box(mid, top+.9, w.length, .5, .85, red, -.2)
    w.box(mid, top+.3, 3.7, .7, 1.95, terra, -.05)
    for s in (.45, w.length-.45):
        w.box(s, top+.3, .9, .7, 1.75, terra, -.02)
    if m.detail:
        for side in (3.0, w.length-3.0):
            for q in range(7):
                w.panel(side+(q-3)*.58, top+.75, .36, .7, "51241f", .09)
    m.box(1.0, 14.2, top+.9, 1.2, 2.2, 1.9, red)


def corner_house(m):
    # Red three storey corner with a slate mansard on both streets.
    plan = [(-36.45, 3.4), (-30.1, 3.4), (-30.1, 22.55), (-34.9, 22.55), (-36.45, 21.0)]
    paint = brick("a5473f")
    pale = "d9d4c9"
    m.prism(plan, BASE, 12, paint, False)
    crown = [(-35.05, 3.4), (-30.1, 3.4), (-30.1, 21.15), (-34.35, 21.15), (-35.05, 20.45)]
    m.prism(plan, 12.25, 15.9, slate, "7f8587", crown)
    walls = m.walls(plan)
    north, cut, west = walls[2:]
    for w in (north, cut, west):
        w.box(w.length/2, 11.75, w.length+.35, .75, .55, zinc, .2)
    for w in m.walls(crown)[2:]:
        w.box(w.length/2, 15.8, w.length+.1, .4, .25, zinc)
        if m.detail:
            for i in range(max(2, round(w.length/.7))):
                m.beam(w.pt((i+.5)*w.length/max(2, round(w.length/.7)), 16.05),
                       w.pt((i+.5)*w.length/max(2, round(w.length/.7)), 16.55), .035, "4e5963", 3)
    for z in (5.0, 8.4):
        hooded(north, "cn", 2.4, z, 2.4, 2.55, pale, False)
        hooded(cut, "cc", cut.length/2, z, 1.05, 2.6, pale)
        for i, s in enumerate((1.7, 4.3, 6.9, 9.9, 11.8, 14.7, 16.4)):
            hooded(west, "cw", s, z, 1.1, 2.6, pale)
    dormer(m, north, 2.4, 12.4, 2.5, 2.7, "dn", setback=.25)
    for s in (1.9, 5.0, 8.0, 14.9, 16.6):
        dormer(m, west, s, 12.4, 1.45, 2.6, "dw", setback=.25)
    # Projecting mansard pavilion above the surveyed 10th Street bay.
    west.box(10.85, BASE, 4.1, .8, 14.75, paint, .3)
    outer = m.wall(west.xy(0, .7), west.xy(west.length, .7))
    for z in (5.0, 8.4):
        for s in (9.9, 11.8):
            hooded(outer, "cp", s, z, 1.1, 2.6, pale)
    m.prism(rectangle(-35.6, 10.5, 3, 4.1), 12.25, 16.5, slate, "7f8587",
            rectangle(-35.2, 10.5, 1.7, 2.8))
    outer.box(10.85, 11.75, 4.4, .6, .55, zinc, .15)
    dormer(m, outer, 10.85, 12.4, 1.9, 2.8, "dp", setback=.05)
    # The clipped corner has its own taller cap.
    cap = [(-36.3, 20.0), (-33.6, 20.0), (-33.6, 22.4), (-34.9, 22.4), (-36.3, 21.0)]
    m.prism(cap, 12.25, 16.8, slate, zinc,
            [(-35.4, 20.2), (-34.1, 20.2), (-34.1, 21.5), (-34.8, 21.5), (-35.4, 20.9)])
    dormer(m, cut, cut.length/2, 12.4, 1.25, 2.8, "dc", setback=.05)
    for y in (6.0, 14.3):
        m.box(-34.2, y, 13, .9, 1.5, 4.6, paint, top="6d3b35")
    # Blank storefronts below green awnings.
    green = "3f6455"
    for w, a, b, n in ((north, .3, 4.6, 2), (cut, .2, 2, 1), (west, .8, 8.7, 3),
                       (west, 13.2, 17.3, 2)):
        shop(w, "corner", a, b, n, 4.1, "59666a")
        if w is not cut:
            p, q = w.pt(a, 4.0, .15), w.pt(b, 4.0, .15)
            u, v = w.pt(a, 3.05, 1.35), w.pt(b, 3.05, 1.35)
            m.quad(u, v, q, p, green)
            m.quad(v, u, p, q, green)
    outer.panel(10.85, .4, 3.2, 3.2, pane("bay"), .06)


def rowhouse(m, a, b, top, paint, trim, key, *, n=3, arch=False, back=10.4, y=22.35,
             floors=(5.0, 8.5), pediment=0, cap="77736d"):
    plan = [(a, back), (b, back), (b, y), (a, y)]
    m.prism(plan, BASE, top, paint, cap)
    w = m.walls(plan)[2]
    c, L = w.length/2, w.length
    for z in floors:
        for i in range(n):
            hooded(w, key, .5+(L-1)*(i+.5)/n, z, 1.15, 2.3, trim, arch)
    shop(w, key, .25, L-.25, 3, 4.0, trim)
    w.box(c, 4.0, L-.1, .5, .38, trim, .2)
    w.box(c, top-.75, L-.1, .65, .85, trim, .2)
    if pediment:
        # Low crest with a broken curve, solid front to back.
        for wide, rise in ((.62, pediment*.55), (.36, pediment)):
            w.box(c, top+.1, L*wide, .5, rise, trim, .1)
    if m.detail:
        for i in range(round(L/.8)):
            w.box((i+.5)*L/round(L/.8), top-1.15, .2, .45, .42, trim, .16)
    return w


def rows_on_f(m):
    rowhouse(m, -30.1, -23.7, 12.5, brick("8d4236"), "6f3d30", "r2", pediment=.95)
    rowhouse(m, -23.7, -17.35, 12.1, brick("943f38"), "aaa9a2", "r3", arch=True, pediment=.8)
    rowhouse(m, 13.9, 20.8, 12.7, brick("a04a3e"), "7e3f35", "r4", arch=True)
    # Two more preserved fronts: a slate roofed house and a pale stone one.
    w = rowhouse(m, 20.8, 28.9, 10.9, brick("a75c4b"), "d5cab6", "r5", n=4,
                 floors=(4.9, 7.6))
    m.prism([(20.8, 14.5), (28.9, 14.5), (28.9, 22.3), (20.8, 22.3)], 11, 14, slate,
            "7b8082", [(20.8, 15), (28.9, 15), (28.9, 20.6), (20.8, 20.6)])
    for s in (2.7, 6.0):
        dormer(m, w, s, 11.05, 1.5, 2.1, "r5d", "d3cfc4", .2)
    rowhouse(m, 28.9, 35.7, 12.9, ashlar("cfc09f"), "e0d5bb", "r6", back=9)


def roof(m):
    z = F[10]
    top = 39.5
    buff = "cdb996"
    plan = [(-13, -9.5), (10.5, -13.6), (10.5, -16.6), (27, -16.6), (27, -.6),
            (.4, -.6), (.4, 3), (-13, 3)]
    m.prism(plan, z, top, buff, gravel)
    rim(m, plan, top, .3, "e6e0d2", range(8), .3)
    # Louvered plant room and the open well for two pairs of cooling fans.
    m.box(-15.8, -2.9, z, 5.6, 11.8, 2.7, standing_seam("8b9294"))
    for x, y, wide, deep in ((10.65, -20.8, .3, 8.4), (26.85, -20.8, .3, 8.4),
                             (18.75, -24.85, 15.9, .3)):
        m.box(x, y, z, wide, deep, top-z+.3, buff, top="e6e0d2")
    m.box(18.75, -20.7, z+.05, 15.8, 8, .12, "464c4f")
    for x, size in ((13.1, 3.1), (22.2, 5.8)):
        m.box(x, -20.7, z+.2, size, 6.8, 2.6, metal("9aabb2"))
        for y in (-22.4, -19):
            m.column(x, y, z+2.8, size*.24 if size > 4 else 1.15, .35, "37434a", 12 if m.detail else 6)
    m.box(17.1, -20.4, z+.2, 1.4, 3.4, 3, "d8caa8")
    # The surveyed maximum belongs to slim rooftop equipment.
    for x, y, h in ((-2.2, -5.2, 2.2), (.4, -5.5, 3.2), (2.6, -5.3, 2.4),
                    (5.3, -5.8, 2.8), (8.2, -5.9, 2)):
        m.box(x, y, top, 1.1, .8, .8, "747d80")
        m.beam((x, y, top+.6), (x, y, top+h), .09, "646e72", 4)
    m.box(23, -5.6, top, 1, 1, .5, "9d5548")
    for x in (18.2, 21.2, 25.6):
        m.box(x, -1.5, top, .9, .9, .7, "a4aaa9")
    # West roof terrace above the street corner.
    m.box(-24.2, -.9, z+.02, 10.8, 21.8, .13, deck, bottom=False)
    for x in (-26.8, -23.3):
        for y in (-3.3, .1):
            m.column(x, y, z+2.05, 1.35, .55, "46566a", 8 if m.detail else 5, .1)
            if m.detail:
                m.column(x, y, z+.15, .05, 2, "56605f", 4)
                m.column(x, y, z+.8, .55, .08, "8d8170", 8)
    for x, y in ((-28.6, 9.1), (-20.5, 9.1), (-28.6, -10.7), (-21.4, -10.2)):
        m.box(x, y, z+.15, 1.7, .7, .7, "6c6358", top="66864f")
    if m.detail:
        for path in ([(-29.2, -11.6), (-29.2, 9.8), (-19.2, 9.8)],
                     ):
            m.rail([(*p, z+1.1) for p in path], .035, steel, 3)
        for path in ([(-16.4, 16.6), (-1, 16.6)], [(14.4, 10), (35, 10)],
                     [(35.5, 8), (35.7, -21)]):
            m.rail([(*p, F[9]+1.1) for p in path], .035, steel, 3)
        m.rail([(-35.8, -20.7, F[6]+1.1), (-11.2, -20.7, F[6]+1.1)], .035, steel, 3)
    # Paving on the lower terraces, clear of the gravel edge.
    m.box(-8.4, 13.7, F[9]+.02, 16.6, 5.6, .12, deck, bottom=False)
    m.box(17, 7.7, F[9]+.02, 32.8, 4.8, .12, deck, bottom=False)


def build(m):
    offices(m)
    tenth_street(m)
    atlantic(m)
    corner_house(m)
    rows_on_f(m)
    roof(m)
