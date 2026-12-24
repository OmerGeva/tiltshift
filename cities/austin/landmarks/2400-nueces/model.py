"""2400 Nueces, West Campus, Austin. An S of coloured slabs over a screened garage.

Local x runs along 24th Street and y up Nueces. Main volumes follow the 2017
USGS returns and the 2023 city outline. Openings and colours are interpreted.
"""
from zlib import crc32
from art import (ashlar, clear_glass, curtain, glass, metal, pavers, rectangle, turf,
                 warm, water, window)

PLACE = dict(name="2400 Nueces", at=[-97.7434436, 30.2884246], angle=-5.2,
             group="building", view=[0, -2, 24, 18.15, 58, -38], detail=60,
             replace=[[0, 0, 3, 3]], anchor=[0, 0, 60],
             clear=[[0, 4, 57, 89], [1.2, -45.5, 46.6, 11]])

WHITE, RED, GOLD, TAUPE = "d3d8da", "8f3d35", "bd8f3f", "a08c6c"
BRONZE, SILVER = metal("a58a62"), metal("93989a")
CONCRETE, SLAB, TAN = "c9c5ba", "b3afa5", "cdb98d"
STONE = ashlar("d3b782")
ROOF, FRAME = "cfccc3", "e9ebe9"
PANE, SHADE, BAY = glass("44596a"), "2f3336", glass("6f9aa6")
FINS = ["c79a45", "6b2f35", "d8dadb", "5f8fbd", "7c7365", "54382f", "a9a59b", "8f3d35"]
DECK, RISE = 17.2, 3.1


def pick(*key):
    """A repeatable value from 0 to 1, shared by both detail levels."""
    return (crc32("/".join(map(str, key)).encode()) & 0xffff) / 65536


def room(*key):
    r = pick("lamp", *key)
    return warm("a08a68") if r < .08 else window("7f8b92") if r < .15 else None


def balcony(m, w, s, z, width, deep=1.65):
    if not m.detail:
        w.panel(s, z-.12, width, .55, SLAB, deep*.6)
        return
    w.box(s, z-.12, width, deep, .22, SLAB, deep/2)
    w.panel(s, z+.1, width, .95, clear_glass("bcc8cb"), deep-.04)
    w.panel(s, z+1.02, width, .09, FRAME, deep)
    for e in (-1, 1):
        x = s+e*(width/2-.03)
        a, b = (0, deep) if e < 0 else (deep, 0)
        m.quad(w.pt(x, z+.1, b), w.pt(x, z+.1, a), w.pt(x, z+1.1, a), w.pt(x, z+1.1, b),
               clear_glass("bcc8cb"))


def bay(m, w, s, z, floors, width, tag, slabs=True):
    """Glazed living rooms behind a stack of balconies."""
    w.panel(s, z, width, floors*RISE, BAY, .05)
    for j in range(floors):
        low = z+j*RISE
        for k in range(2):
            tint = room(tag, "bay", j, k)
            if tint:
                w.panel(s+(k-.5)*width/2, low+.35, width*.42, 2.3, tint, .09)
        if m.detail:
            w.panel(s, low-.1, width, .3, FRAME, .11)
        if slabs and j:
            # Neighbours pair up on alternate floors, as on the long elevations.
            size = width+.5 if j % 2 else width*.78
            balcony(m, w, s+(0 if j % 2 else width*.13), low, size)
    if m.detail:
        for k in range(4):
            w.panel(s-width/2+width*k/3, z, .1, floors*RISE, FRAME, .12)


def face(m, a, b, top, tint, floors, tag, stacks=(), z=DECK, base=None):
    """One clad elevation, with ribbons of windows between balcony stacks."""
    w = m.wall(a, b)
    low = z if base is None else base
    w.panel(w.length/2, low, w.length, top-low, tint, 0)
    edges = [0.]
    for s, width, slabs in sorted(stacks):
        bay(m, w, s, z, floors, width, f"{tag}{s}", slabs)
        edges += [s-width/2, s+width/2]
    edges.append(w.length)
    for c, (lo, hi) in enumerate(zip(edges[::2], edges[1::2])):
        lo, hi = lo+.55, hi-.55
        for j in range(floors):
            # Three floor layouts repeat up the slab. Rooms are lit separately.
            row = j % 3
            s = lo+.6*int(3*pick(tag, c, row))
            i = 0
            while hi-s > 1.4:
                run = min(hi-s, 1.5*(2+int(3*pick(tag, c, row, i))))
                sill = z+j*RISE+1.02
                w.panel(s+run/2, sill, run, 1.36, FRAME if m.detail else PANE, .04)
                if m.detail:
                    w.panel(s+run/2, sill+.08, run-.16, 1.2, PANE, .07)
                n = max(1, round(run/1.5))
                for k in range(n):
                    x, width = s+run*(k+.5)/n, run/n-.12
                    lamp = room(tag, c, j, i, k)
                    tile = pick("tile", tag, c, row, i, k)
                    if m.detail and (lamp or tile < .19):
                        fill = ("8d969b" if tile < .15 else "a5553c" if tile < .19 else PANE)
                        w.panel(x, sill+.08, width, 1.2, lamp or fill, .1)
                    elif lamp:
                        w.panel(x, sill+.08, width, 1.2, lamp, .075)
                s += run+1.2+.6*int(4*pick("gap", tag, c, row, i))
                i += 1
    return w


def gallery(m, a, b, top, tint, floors, deep, tag):
    """Open access corridor on the courtyard side of a connecting slab."""
    w = m.wall(a, b)
    w.panel(w.length/2, DECK, w.length, top-DECK, tint, 0)
    for j in range(floors+1):
        z = DECK+j*RISE
        if j:
            w.box(w.length/2, z-.2, w.length, deep, .28, SLAB, deep/2)
        if j < floors:
            if j and m.detail:
                w.panel(w.length/2, z+.95, w.length, .1, FRAME, deep)
                w.panel(w.length/2, z+.08, w.length, .87, clear_glass("c9b7ae"), deep-.03)
            for k in range(4):
                if m.detail:
                    w.panel(w.length*(k+.5)/4, z+.1, 1.05, 2.2,
                            ("b5482e", "d09a4a", "5d4238")[(j+k) % 3], .05)
            k = int(4*pick(tag, j))
            w.panel(w.length*(k+.5)/4+1.3, z+1.9, .5, .4, warm("ffd090"), .06)
    for q in (.33, .67):
        x, y = w.xy(w.length*q, deep-.35)
        m.column(x, y, DECK, .32, floors*RISE, CONCRETE, 7 if m.detail else 4, cap=False)


def roof(m, ring, z):
    m.cap(ring, z, ROOF)
    if m.detail:
        for w in m.walls(ring):
            w.box(w.length/2, z, w.length, .3, .42, "d5d6d2", -.15)


def stair(m, x0, x1, y0, y1, top, skin, glazed, side):
    """Windowless metal shaft. A narrow lit landing joins it to its slab."""
    m.box((x0+x1)/2, (y0+y1)/2, -1.5, x1-x0, y1-y0, top+1.5, skin, top=ROOF, bottom=False)
    g0, g1 = glazed
    m.box((g0+g1)/2, (y0+y1)/2, 0, g1-g0, y1-y0-.7, top-1.2, curtain("5f7d84"), top=ROOF,
          bottom=False)
    w = m.wall((x1, y0), (x1, y1)) if side > 0 else m.wall((x0, y1), (x0, y0))
    for j in range(int(top/RISE)-1):
        z = 4.3+j*RISE
        if m.detail:
            w.panel(w.length*.27, z-.09, 2.38, .68, FRAME, .035)
            for v in (y0+.35, y1-.35):
                m.box((g0+g1)/2, v, z-.1, g1-g0, .16, .2, FRAME)
        w.panel(w.length*.27, z, 2.2, .5, PANE, .07)


def screen(m, a, b, tag, low=6.7):
    """Garage decks behind three staggered courses of coloured metal strips."""
    w = m.wall(a, b)
    w.panel(w.length/2, low, w.length, DECK+.2-low, SHADE, 0)
    rise = (DECK-low)/3
    for j in range(4):
        w.panel(w.length/2, low+j*rise-(.45 if j == 3 else 0), w.length, .62, CONCRETE, .06)
    step = 1.05 if m.detail else 3.15
    for j in range(3):
        n = round(w.length/step)
        for i in range(n):
            r = pick(tag, j, i if m.detail else i*3)
            if r < .26 and m.detail:
                continue
            tint = FINS[int(pick("fin", tag, j, i)*len(FINS))]
            w.panel(w.length*(i+.5)/n, low+j*rise-.15+.75*(i % 2), step*(.42+.3*r),
                    rise+.1-.5*(i % 2)*(j == 2), tint, .2)
    return w


def streetwall(m, a, b, tag, back, low=6.7):
    """Two recessed lower floors and the round columns that carry the garage."""
    w = m.wall(a, b)
    m.quad(w.pt(0, low, -back), w.pt(w.length, low, -back), w.pt(w.length, low, 0),
           w.pt(0, low, 0), SLAB)
    w.panel(w.length/2, -1.5, w.length, low+1.5, TAN, -back)
    n = max(1, round(w.length/7.4))
    for i in range(n):
        s = w.length*(i+.5)/n
        for z, h, kind in ((.45, 2.35, 0), (4.3, 1.25, 1)):
            w.panel(s, z, 4.7, h, FRAME if m.detail else PANE, .04-back)
            for k in range(3):
                lamp = warm("f3cd8f") if pick(tag, i, kind, k) < .3 else None
                if m.detail or lamp:
                    w.panel(s+(k-1)*1.55, z+.08, 1.42, h-.16, lamp or PANE, .08-back)
    for i in range(n+1):
        x, y = w.xy(.6+(w.length-1.2)*i/n, -.55)
        m.column(x, y, -1.5, .42, low+1.5, CONCRETE, 9 if m.detail else 4, cap=False)


def podium(m):
    x0, x1, y0, y1 = -28.2, 28.2, -40.4, 48.3
    # The south slab owns its own footprint, so the terrace stops at its wall.
    m.cap([(x0, -34.5), (-22, -34.5), (-22, -33.6), (24.4, -33.6), (24.4, -41.5),
           (x1, -41.5), (x1, y1), (x0, y1)], DECK, pavers("c8bfae"))
    for a, b in (((x0, y1), (x0, -34.5)), ((x1, -41.5), (x1, y1)), ((x1, y1), (x0, y1))):
        m.wall(a, b).box(m.wall(a, b).length/2, DECK, m.wall(a, b).length, .3, .95, CONCRETE, -.15)
    # Seton side.
    screen(m, (x0, 44), (x0, -34.5), "seton")
    streetwall(m, (x0, 44), (x0, -34.5), "seton", 2.6)
    # Nueces side, interrupted by the bronze stair and closed by limestone.
    screen(m, (x1, -21), (x1, 23.4), "nueces", 5.6)
    streetwall(m, (x1, -21), (x1, 23.4), "nueces", 2.2, 5.6)
    screen(m, (x1, 31.8), (x1, 41), "garage", 5.6)
    drive = m.wall((x1, 31.8), (x1, 41))
    drive.panel(4.6, -1.5, 9.2, 7.1, SHADE, 0)
    ring = [(24.4, -41.5), (x1+.25, -41.5), (x1+.25, -21), (24.4, -21)]
    m.prism(ring, -1.5, DECK+.95, STONE, cap="d6c9aa")
    s = m.wall(ring[1], ring[2])
    for u, z, width, h in ((3.2, 6.4, 1.6, 8.6), (9.2, 9.4, .9, 6), (11.4, 9.4, .9, 6),
                           (15.4, 9.4, .9, 6), (17.6, 9.4, .9, 6)):
        s.panel(u, z, width, h, PANE, .06)
        if m.detail:
            s.panel(u, z+h*.5, width, .14, FRAME, .1)
    for u in (4.4, 9.8, 15.2):
        s.panel(u, .1, 3.6, 3.3, SHADE, .06)
        s.panel(u, .2, 3.1, 2.7, warm("e8c792") if u == 9.8 else PANE, .1)
    s.box(10, 3.65, 17, 1.7, .22, CONCRETE, .85)
    # Precast corner and the four broken courses above the northern lot.
    for a, b, tag in (((x1, 41), (x1, y1), "ne"), ((x1, y1), (x0, y1), "north"),
                      ((x0, y1), (x0, 44), "nw")):
        w = m.wall(a, b)
        w.panel(w.length/2, -1.5, w.length, DECK+1.5, "b5a78f", 0)
        n = max(2, round(w.length/(1.5 if m.detail else 4.5)))
        for j in range(4):
            z = 1+j*4.05
            if m.detail:
                w.panel(w.length/2, z-.16, w.length, .16, "ddd7ca", .06)
            for i in range(n):
                r = pick(tag, j, i)
                x, size = w.length*(i+.5)/n, w.length/n
                if r < .42:
                    w.panel(x, z, size*.96, 3.86, "8d8a84", .04)
                if m.detail and r > .76 or m.detail and r < .1:
                    w.panel(x, z+1.05, size*.55, 1.75, SHADE, .08)


def terraces(m):
    # Pool, spa and shade frame open west. The quiet court opens to Nueces.
    for x, y, w, d in ((-11.5, -23.6, 13.5, 5.2), (3.3, -23.6, 4.6, 4.6)):
        m.box(x, y, DECK, w+.9, d+.9, .16, "e4dfd2", bottom=False)
        m.quad(*[(*p, DECK+.2) for p in rectangle(x, y, w, d)], water("3f93a6"))
        m.light(x, y, DECK+.8, 7, "70cfe0")
    for y in (-28.6, -18.4):
        for x in (-27.2, -22.4):
            m.box(x, y, DECK, .24, .24, 3.35, "6f5a45")
    if m.detail:
        for i in range(9):
            m.box(-27.5+i*.67, -23.5, DECK+3.35, .16, 11.6, .2, "a5673c")
        for i in range(7):
            for y in (-29.3, -18.1):
                m.box(-18+i*3, y, DECK+.28, .75, 1.95, .16, "f0efe9")
        for x, y in ((-2, -28.5), (-2, -18.9), (8.6, -28.5), (8.6, -18.9)):
            m.box(x, y, DECK, 2.6, 1.3, .8, "7c4630", top=turf("70874c"), bottom=False)
    else:
        m.quad(*[(*p, DECK+3.5) for p in rectangle(-24.8, -23.5, 5.4, 11.6)], "a5673c")
    for x, y, w, d in ((-6, 14, 5.4, 3.6), (4.5, 12.4, 4, 5.4), (14.2, 15.5, 5.4, 2.4)):
        m.box(x, y, DECK, w, d, .55, CONCRETE, top=turf("70874c"), bottom=False)
        m.tree(x, y, DECK+.5, 3.6, "oak")
    m.box(24.6, 20.6, DECK+3.2, 5.6, 4.2, .25, "d5d6d2")
    for x in (22.3, 26.9):
        m.box(x, 19, DECK, .2, .2, 3.2, SLAB)
    for x, y in ((-7, 9), (8, 18.5), (20, 9), (-19, -19), (-4, -18.6)):
        m.light(x, y, DECK+2.6, 6, "ffc98a")


def plant(m):
    """Lift heads and equipment enclosures recorded above the two roof levels."""
    for x, y, w, d, z, top in ((-.3, -3.8, 23, 4.6, 52.3, 59.2), (0, -8.8, 6.6, 5, 52.3, 56.6),
                               (15, -8.5, 5.4, 12.4, 52.3, 55.2), (.4, 32.6, 4.8, 6.4, 52.3, 55.9),
                               (-12, 28.6, 4, 5.6, 52.3, 55.2), (-18.4, 3.6, 4.2, 9, 52.3, 55.9),
                               (6, -42.6, 15.6, 3, 46.3, 49.2)):
        m.box(x, y, z, w, d, top-z, "c9ccca", top="dedcd3", bottom=False)
        if m.detail and w > 12:
            f = m.wall((x-w/2, y-d/2), (x+w/2, y-d/2))
            for k in range(1, 4):
                f.panel(w/2, z+(top-z)*k/4, w, .12, "9da3a3", .05)
            for k in (-1, 1):
                m.column(x+k*w*.27, y, top, 1.25, .3, "5a6265", 12)
    if m.detail:
        for i in range(11):
            south = i > 6
            x = -19+i*5.6 if not south else -17+(i-7)*8.6
            y = 38.6 if not south else -38
            m.box(x, y, 46.3 if south else 52.3, 1.5, 1.1, .9, "b9bdbb", bottom=False)


def build(m):
    podium(m)
    hi, lo = 52.3, 46.3
    # North group, eleven floors above the terrace.
    face(m, (-24.5, 43.6), (-24.5, 4.8), hi, RED, 11, "w",
         [(1.7, 3.2, False), (20.4, 4.8, True), (36.8, 3.6, True)])
    face(m, (-14.3, 43.6), (-24.5, 43.6), hi, RED, 11, "nw", [(8.2, 3.8, False)])
    m.wall((-14.3, 42.6), (-14.3, 43.6)).panel(.5, DECK, 1, hi-DECK, RED, 0)
    face(m, (23.9, 42.6), (-14.3, 42.6), hi, WHITE, 11, "n",
         [(2, 3.6, True), (18.3, 6.4, True), (32.6, 4.2, True)])
    face(m, (23.9, 31.4), (23.9, 42.6), hi, WHITE, 11, "ne", [(9.6, 3, False)])
    face(m, (-14.3, 23.2), (23.9, 23.2), hi, TAUPE, 11, "nc", [(7, 5, True), (22, 5, True)])
    gallery(m, (-14.3, 4.8), (-14.3, 23.2), hi, "a3432f", 11, 1.8, "red")
    face(m, (24.6, 4.8), (-14.3, 4.8), hi, GOLD, 11, "gn", [(2.1, 4, False), (24, 5, True)])
    face(m, (24.6, -6.8), (24.6, 4.8), hi, GOLD, 11, "ge", [(9, 5, False)])
    face(m, (-25.3, 4.8), (-25.3, -15.5), hi, GOLD, 11, "gw", [(2, 3.8, False)])
    m.quad((-24.5, 4.8, DECK), (-25.3, 4.8, DECK), (-25.3, 4.8, hi), (-24.5, 4.8, hi), GOLD)
    face(m, (-25.3, -15.5), (14.2, -15.5), hi, GOLD, 11, "gs", [(9, 5, True), (27.5, 5, True)])
    for a, b in (((14.2, -15.5), (18, -15.5)), ((18, -15.5), (18, -6.8)), ((18, -6.8), (24.6, -6.8))):
        w = m.wall(a, b)
        w.panel(w.length/2, lo, w.length, hi-lo, GOLD, 0)
    roof(m, [(-24.5, 4.8), (-14.3, 4.8), (-14.3, 23.2), (23.9, 23.2), (23.9, 42.6),
             (-14.3, 42.6), (-14.3, 43.6), (-24.5, 43.6)], hi)
    roof(m, [(-25.3, -15.5), (18, -15.5), (18, -6.8), (24.6, -6.8), (24.6, 4.8), (-25.3, 4.8)], hi)
    # South group, nine floors above the terrace, with red meeting white at 24th.
    face(m, (24.6, -50.9), (24.6, -6.8), lo, WHITE, 9, "e",
         [(1.7, 3.2, False), (13.6, 4.4, True), (28.8, 4.8, True)])
    gallery(m, (14.2, -15.5), (14.2, -33.6), lo, "bd8236", 9, 1.8, "gold")
    face(m, (14.2, -33.6), (-22, -33.6), lo, TAUPE, 9, "sn", [(10, 5, True), (26, 5, True)])
    for a, b, tint, tag, stacks in (
            ((-22, -50.9), (15.6, -50.9), RED, "s", [(1.9, 3.6, True), (18.4, 5.4, True), (35.4, 4.2, True)]),
            ((15.6, -50.9), (24.6, -50.9), WHITE, "se", [(7.4, 3, False)]),
            ((-22, -42), (-22, -50.9), RED, "sw", [(7.3, 3, False)])):
        # Clad lower floors continue from the slab to a glazed ground storey.
        face(m, a, b, lo, tint, 9, tag, stacks, base=4.5)
        face(m, a, b, DECK, tint, 4, tag+"low", (), z=4.8, base=4.5)
        w = m.wall(a, b)
        w.panel(w.length/2, -1.5, w.length, 6, SHADE, -1.5)
        m.quad(w.pt(0, 4.5, -1.5), w.pt(w.length, 4.5, -1.5), w.pt(w.length, 4.5, 0), w.pt(0, 4.5, 0), SLAB)
        n = max(1, round(w.length/5.4))
        for i in range(n):
            s = w.length*(i+.5)/n
            lamp = warm("f0ca8b") if pick(tag, "shop", i) < .4 else BAY
            w.panel(s, .2, w.length/n-.5, 3.8, lamp, -1.44)
            if m.detail:
                w.panel(s, 2.9, w.length/n-.5, .12, FRAME, -1.4)
                w.panel(s, .2, .1, 3.8, FRAME, -1.4)
        for i in range(n+1):
            w.box(.35+(w.length-.7)*i/n, -1.5, .55, .55, 6, CONCRETE, -.35)
    m.wall((24.6, -50.9), (24.6, -41.5)).panel(4.7, 4.5, 9.4, DECK-4.5, WHITE, 0)
    m.wall((24.6, -50.9), (24.6, -41.5)).panel(4.7, -1.5, 9.4, 6, BAY, -.3)
    roof(m, [(-22, -50.9), (24.6, -50.9), (24.6, -6.8), (18, -6.8), (18, -15.5),
             (14.2, -15.5), (14.2, -33.6), (-22, -33.6)], lo)
    # Close the slab ends behind the narrow glazed joints.
    for a, b, top, tint in (((23.9, 23.2), (23.9, 31.4), hi, WHITE), ((-22, -33.6), (-22, -42), lo, RED)):
        w = m.wall(a, b)
        w.panel(w.length/2, -1.5, w.length, top+1.5, tint, 0)
    stair(m, 25.1, 28.7, 23.4, 31.8, 53.8, BRONZE, (23.8, 25.1), 1)
    stair(m, -28.5, -23.4, -42.4, -34.5, 47.8, SILVER, (-23.4, -21.9), -1)
    terraces(m)
    plant(m)
    # Crowns seen in the returns: the old corner oak, then younger street trees.
    m.tree(29.5, -53.5, -.4, 13, "oak")
    for x, y, h in ((-17, -55.5, 6.5), (-6, -55.5, 7), (5, -55.5, 7), (15, -55.5, 7),
                    (-33, 21, 6.5), (-33, 14, 6.5), (-33, 7, 6.5), (-33, -19, 6.5), (-33, -31, 6)):
        m.tree(x, y, -.2, h, "elm")
    for x, y in ((-12, -53), (4, -53), (18, -53), (30, -36), (30, -10), (30, 14), (-30, -20), (-30, 12)):
        m.light(x, y, 3.4, 7, "ffc27c")
