"""Thompson Austin at 5th & Brazos · Austin, Texas."""
from zlib import crc32
from art import brick, clear_glass, glass, metal, pavers, rectangle, turf, warm, water, window

PLACE = {'name': 'Thompson Austin',
 'at': [-97.7411872, 30.2668771],
 'angle': -17.9,
 'group': 'building',
 'order': 97,
 'view': [0, -3, 47, 18.1, 58, -24],
 'detail': 67,
 'replace': [[-1, 1, 3, 3]],
 'anchor': [-4, 6, 109.6]}

# Shared levels: podium terrace, first hotel room, top of the hotel, roof.
DECK, ROOMS, SPLIT, ROOF = 13.5, 18.9, 49.4, 104.3
WEST, CORE = 106.9, 108.85
FLOOR = (ROOF-SPLIT)/18
DARK = metal("3a434d")
PANEL = metal("545f6b")
SKIN = glass("6d8fa8")
PALE = glass("86a5b9")
ROOM_GLASS = glass("8dabbb")
FRAME = metal("a8bac6")
RAIL = glass("7f9dac")
TAN = brick("c58a5c")
RED = brick("9c6250")
BLACK = metal("2f3336")
PANE = glass("3e5866")
WARM = warm("6d5a45")
WOOD = "b57a45"


def soffit(m, x0, y0, x1, y1, z, tint=DARK):
    m.quad((x0, y0, z), (x0, y1, z), (x1, y1, z), (x1, y0, z), tint)


def lines(m, ring, z, top, n, tint=FRAME):
    """Slab-edge joints, only close to."""
    if m.detail:
        for w in m.walls(ring):
            if w.length > 1:
                for j in range(1, n):
                    w.panel(w.length/2, z+(top-z)*j/n-.05, w.length, .1, tint, .06)


def rooms(wall, z, top, n, spans, seed, width=1.45, rate=9):
    """Individual occupied rooms, identical in the near and far meshes."""
    h = (top-z)/n
    for a, b in spans:
        count = max(1, int((b-a)/3.1))
        for i in range(count):
            s = a+(b-a)*(i+.5)/count
            for j in range(n):
                k = crc32(f"{seed}/{i}/{j}/{round(a)}".encode())
                if k % rate == 0:
                    tint = window("6f8fa5") if k % 5 == 1 else warm("6f8b9b")
                    wall.panel(s, z+j*h+.35, width, h-.75, tint, .05)


def stripes(m, wall, z, top, seed=0):
    """Uneven upright ribbons of glass between flat grey metal panels."""
    widths = (1.75, 1.3, 2.25, 1.3, 1.75, 1.75)
    s, i = .75, seed
    while s < wall.length-.7:
        w = min(widths[i % 6], wall.length-.45-s)
        if w > .5:
            wall.panel(s+w/2, z, w, top-z, PALE if i % 3 else SKIN, .035)
            if w > 1.2:
                rooms(wall, ROOMS, SPLIT, 10, [(s-.65, s+w+.65)], seed*7+i, w-.12, 8)
            if m.detail and w > 1.5:
                wall.panel(s+w*.5, z, .07, top-z, FRAME, .055)
        s += w+(1.15 if i % 2 else 1.5)
        i += 1


def slotted(x0, x1, y, cuts, side, deep=1.7, wide=2.3):
    """One long edge with upright balcony slots. Side is the inward sign."""
    out = [(x0, y)]
    step = 1 if x1 > x0 else -1
    for c in sorted(cuts, reverse=step < 0):
        a, b = c-step*wide/2, c+step*wide/2
        out += [(a, y), (a, y+side*deep), (b, y+side*deep), (b, y)]
    return out+[(x1, y)]


def balcony_stack(m, wall, s, width, z, n, deep=1.9):
    for j in range(n):
        b = z+j*FLOOR
        if m.detail:
            wall.box(s, b, width, deep, .24, "9ba5aa", deep/2)
            wall.panel(s, b+.24, width, 1.03, RAIL, deep)
            for t in (-1, 1):
                x = s+t*width/2
                p = [wall.pt(x, b+.24, 0), wall.pt(x, b+.24, deep),
                     wall.pt(x, b+1.27, deep), wall.pt(x, b+1.27, 0)]
                m.quad(*(p if t > 0 else p[::-1]), RAIL)
        else:
            wall.panel(s, b, width, .8, "8f9ca4", deep)
            m.quad(*[wall.pt(u, b+.8, o) for u, o in ((s-width/2, deep), (s+width/2, deep), (s+width/2, 0), (s-width/2, 0))], "8f9ca4")


def podium_bays(m, wall, start, end, z, h, louvre=False, ground=False, seed=0):
    """Wide and narrow openings alternate between solid brick piers."""
    rhythm = (4.1, 1.65, 4.1, 1.65, 1.65)
    s, k = start, seed
    while s < end-1.2:
        w = min(rhythm[k % 5], end-.95-s)
        if end-.95-(s+w) < 2.2:
            w = end-.95-s
        c = s+w/2
        lit = (k*7+seed) % 5 in (0, 3) if ground else (k*5+seed) % 11 == 2
        wall.panel(c, z, w, h, WARM if lit else PANE, .04)
        wall.box(s+w+.475, z, .95, .42, h, TAN, .21)
        if m.detail:
            n = 3 if w > 3 else 1
            for i in range(1, n):
                wall.panel(s+w*i/n, z, .08, h, BLACK, .08)
            wall.panel(c, z+h*(.7 if ground else .47), w, .13, BLACK, .09)
            if louvre:
                for i in range(7):
                    wall.box(c, z+h*.53+i*h*.066, w, .2, .09, "59605f", .27)
        s += w+.95
        k += 1


def podium(m):
    ring = [(-42.4, -18.4), (40.8, -18.4), (40.8, 20.2), (18.7, 20.2),
            (18.7, 18.4), (-17.9, 18.4), (-17.9, 16.2), (-42.4, 16.2)]
    m.prism(ring, -2.5, DECK, TAN, pavers("c9bfae"))
    walls = m.walls(ring)
    south, east, north, west = walls[0], walls[1], walls[2], walls[7]
    front = m.wall(west.xy(20.3), west.xy(west.length))
    for f, seed in ((south, 0), (east, 2), (front, 1)):
        f.box(.475, 0, .95, .42, DECK-.6, TAN, .21)
        podium_bays(m, f, .95, f.length if f is not east else 24.5, .1, 4.95, ground=True, seed=seed)
        podium_bays(m, f, .95, f.length, 6.05, 6.35, louvre=True, seed=seed)
        f.box(f.length/2, 5.05, f.length+.5, .5, 1, RED, .25)
        f.box(f.length/2, 12.4, f.length+.5, .5, 1.1, RED, .25)
        f.panel(f.length/2, DECK, f.length, 1.05, clear_glass("a9c5c8"), -.25)
    # Taller brick room at the north half of San Jacinto.
    raised = [(22, -1), (40.8, -1), (40.8, 20.2), (22, 20.2)]
    m.prism(raised, DECK, ROOMS, TAN, "b9b7b0")
    e, s = m.walls(raised)[1], m.walls(raised)[0]
    podium_bays(m, e, .95, e.length, DECK+.25, 4.15, seed=1)
    e.box(.475, DECK, .95, .42, 4.4, TAN, .21)
    e.box(e.length/2, ROOMS-1, e.length+.5, .5, 1, RED, .25)
    s.panel(16.75, DECK+.25, 3.5, 4.15, PANE)
    s.box(16.6, ROOMS-1, 4.4, .5, 1, RED, .25)
    # Hotel porch, open brick screen and the second small door.
    east.panel(20.3, .1, 5, 4.6, WARM, .47)
    east.box(20.3, 4.55, 6.2, 3, 1, BLACK, 1.75, top="4b4d4c")
    m.light(*east.pt(20.3, 4.1, 2), 6.5, "ffc987")
    if m.detail:
        for i in range(1, 5):
            east.panel(17.8+i, .1, .09, 4.5, BLACK, .5)
        east.panel(20.3, 2.6, 5, .1, BLACK, .5)
        for j in range(9):
            for i in range(26):
                u = 25.1+i*.5+(j % 2)*.25
                if not (28.7 < u < 31.6 and j < 6) and not (33.6 < u < 36.6 and 1 < j < 6):
                    east.panel(u, .4+j*.5, .23, .2, "4d3a31", .03)
    east.panel(30.1, .1, 2.6, 3.1, "8a5436", .05)
    east.panel(35.1, 1.1, 2.7, 2.1, WARM, .05)
    # Thin sunshade over the shops on Fifth.
    for c in (11, 29.5, 48, 66.5):
        south.box(c, 4.15, 13.4, 1.9, .2, BLACK, 1.36)
        m.light(*south.pt(c, 3.7, 1.5), 5.5, "ffc98d")
    if m.detail:
        for i in range(5):
            north.panel(2.8+i*4, 6.2, 2.4, 3.6, PANE)


def tower(m):
    # Hotel floors, with the southeast wing standing over the terrace.
    hotel = [(-24, -3.5), (17.5, -3.5), (17.5, -13.5), (36.5, -13.5),
             (36.5, 18.45), (18, 18.45), (18, 16.3), (-24, 16.3)]
    base = [(-24, -3.5), (36.5, -3.5), (36.5, 18.35), (18, 18.35), (18, 16.3), (-24, 16.3)]
    m.prism(base, DECK, ROOMS, DARK, cap=False)
    m.prism(hotel, ROOMS, SPLIT, PANEL, pavers("bdb6a8"))
    for i, w in enumerate(m.walls(hotel)):
        if w.length > 3:
            stripes(m, w, DECK if i in (0, 7) else ROOMS, SPLIT-.7, i)
    lines(m, hotel, ROOMS, SPLIT, 10, metal("7f8e99"))
    lounge = m.wall((-24, -3.5), (17.5, -3.5))
    for i in range(10):
        lounge.panel(2.8+i*4, DECK+.1, 3.3, 3.9, WARM if i in (1, 4, 5, 8) else PANE, .06)
    soffit(m, 17.5, -13.5, 36.5, -3.5, ROOMS)
    for x in (18.2, 27, 35.8):
        for y in (-12.8, -7.6):
            m.box(x, y, DECK, .95, .95, ROOMS-DECK, DARK, top=False, bottom=False)
    m.light(27, -8.5, 17.2, 8, "ffc67f")

    # Apartments: one glazed block sliding past the hotel on three sides.
    south = (-17.8, -4.5, 12, 28.5)
    north = (-14, -6.5, 7, 20, 32)
    x0, x1, y0, y1 = -24, 40.6, -5.5, 18.5
    ring = (slotted(x0, x1, y0, south, 1) + slotted(x1, -18, y1, north, -1)
            + [(-18, 16.3), (x0, 16.3)])
    whole = [(x0, y0), (x1, y0), (x1, y1), (-18, y1), (-18, 16.3), (x0, 16.3)]
    head = ROOF-2.6
    for w in m.walls(ring):
        hidden = abs(w.length-1.7) < .01 or abs(w.length-2.3) < .01
        m.quad(w.pt(0, SPLIT), w.pt(w.length, SPLIT), w.pt(w.length, head), w.pt(0, head),
               glass("2c3a45") if hidden else ROOM_GLASS)
    m.sides(whole, head, whole, ROOF, ROOM_GLASS)
    m.cap(whole, ROOF-1, "d9dad4")
    inner = [(x0+.4, y0+.4), (x1-.4, y0+.4), (x1-.4, y1-.4), (-18+.4, y1-.4),
             (-18+.4, 15.9), (x0+.4, 15.9)]
    m.sides(inner[::-1], ROOF-1, inner[::-1], ROOF, "b9c0c0")
    for a, b in zip(range(6), (1, 2, 3, 4, 5, 0)):
        m.quad((*whole[a], ROOF), (*whole[b], ROOF), (*inner[b], ROOF), (*inner[a], ROOF), FRAME)
    # Undersides, where the block passes the hotel walls.
    soffit(m, x0, y0, 17.5, -3.5, SPLIT)
    soffit(m, 36.5, y0, x1, y1, SPLIT)
    soffit(m, -18, 16.3, 18, y1, SPLIT)
    sw, ew = m.wall((x0, y0), (x1, y0)), m.wall((x1, y0), (x1, y1))
    nw = m.wall((x1, y1), (-18, y1))
    for w in (sw, ew, nw):
        w.panel(w.length/2, SPLIT, w.length, .75, DARK, .07)
        w.panel(w.length/2, ROOF-.3, w.length, .3, FRAME, .07)
    for face, cuts, at in ((sw, south, lambda x: x-x0), (nw, north, lambda x: x1-x)):
        for k, x in enumerate(cuts):
            s = at(x)
            # Slot ceilings and the balcony in every room.
            p, q = face.xy(s-1.15), face.xy(s+1.15)
            a, b = face.xy(s-1.15, -1.7), face.xy(s+1.15, -1.7)
            m.quad((*p, head), (*a, head), (*b, head), (*q, head), DARK)
            for j in range(18):
                z = SPLIT+.02+j*FLOOR
                if z+1.2 > head:
                    continue
                if m.detail:
                    face.panel(s, z, 2.3, .26, "8b979e", -.02)
                    face.panel(s, z+.26, 2.3, .95, RAIL, -.05)
                    m.quad((*p, z+.26), (*q, z+.26), (*b, z+.26), (*a, z+.26), "8b979e")
                    if (j*7+k*5) % 9 == 1:
                        face.panel(s, z+.3, 1.9, 2.1, warm("c79a68"), -1.62)
                elif j % 2 == 0:
                    face.panel(s, z, 2.3, 1.1, RAIL, -.05)
            if face is nw or k == 0:
                face.panel(s+(1.7 if face is nw else -1.7), SPLIT, .8, ROOF-SPLIT, PANEL, .05)
    for q, (face, cuts, at) in enumerate(((sw, south, lambda x: x-x0), (nw, north, lambda x: x1-x), (ew, (), None))):
        spans, last = [], 0
        for s in sorted(at(x) for x in cuts):
            spans.append((last, s-1.15))
            last = s+1.15
        spans.append((last, face.length))
        rooms(face, SPLIT, ROOF, 18, spans, q+3)
        if not m.detail:
            continue
        for a, b in spans:
            for j in range(1, 18):
                face.panel((a+b)/2, SPLIT+j*FLOOR-.04, b-a, .09, FRAME, .06)
            n = max(1, round((b-a)/1.55))
            for i in range(n):
                face.panel(a+(b-a)*i/n+.04, SPLIT, .07, ROOF-SPLIT, FRAME, .064)
        # Small dark vents stitched up the blank glass.
        c = (42, 27.5, 13)[q]
        for j in range(17):
            face.panel(c, SPLIT+(j+.72)*FLOOR, .75, .3, BLACK, .075)


def west_end(m):
    ring = [(-43, -4), (-24, -4), (-24, 16.3), (-43, 16.3)]
    m.prism(ring, -2.5, WEST, ROOM_GLASS, cap=False)
    s, _, n, w = m.walls(ring)
    lines(m, ring, 5.8, WEST, 33)
    for face, spots in ((w, (.55, 6.2, 12.3, 19.7)), (n, (3.4, 6.7, 9.9, 13.1, 18.4)), (s, (.55, 4.3, 7.8, 11.6))):
        rooms(face, 5.8, WEST, 33, [(1.2, face.length-.4)], len(spots)+round(face.length), 1.3, 10)
        for q in spots:
            face.panel(q, 0, 1.1, WEST, PANEL, .08)
        if m.detail:
            k = round(face.length/1.55)
            for i in range(1, k):
                face.panel(face.length*i/k, 5.8, .07, WEST-5.8, FRAME, .065)
        face.panel(face.length/2, 4.7, face.length, 1.1, DARK, .1)
        face.panel(face.length/2, WEST-.35, face.length, .35, FRAME, .1)
    w.panel(10, .1, 12.5, 4.5, WARM, .11)
    m.light(*w.pt(10, 3.4, 1.4), 5, "ffc98d")
    # Projecting balconies face both Fifth and Sixth.
    balcony_stack(m, m.wall((-18, 16.3), (-36.5, 16.3)), 9.25, 18.3, SPLIT, 16)
    balcony_stack(m, m.wall((-42, -4), (-32, -4)), 5, 9.6, SPLIT-FLOOR, 17)
    # Stair and lift core, the highest piece.
    m.box(-27.2, -1.2, DECK, 5.6, 8, CORE-DECK, DARK, top="d3d5d0", bottom=False)
    if m.detail:
        f = m.wall((-30, -5.2), (-24.4, -5.2))
        for j in range(1, 30):
            f.panel(2.8, DECK+j*3.18, 5.6, .07, "56616b", .04)
        for j in range(24):
            f.panel(1.2, 22+j*FLOOR, .55, 1.1, SKIN, .05)
    # Open plant well between the white roof and the core.
    roof, floor = WEST-.8, ROOF-3
    hole = rectangle(-29.7, 9.3, 9.6, 9)
    m.cap(ring, roof, "dedfd9", holes=[hole])
    m.sides(hole[::-1], floor, hole[::-1], roof, "77818a")
    m.cap(hole, floor, "5b636a")
    lip = rectangle(-33.5, 6.15, 18.4, 19.7)
    m.sides(lip[::-1], roof, lip[::-1], WEST, "b9c0c0")
    for a, b in zip(range(4), (1, 2, 3, 0)):
        m.quad((*ring[a], WEST), (*ring[b], WEST), (*lip[b], WEST), (*lip[a], WEST), FRAME)
    for x in (-32, -27.5):
        for y in (7.2, 11.4):
            m.box(x, y, floor, 3.8, 3.4, 2.1, "aeb6b8", bottom=False)
            m.column(x, y, floor+2.1, 1.25, .28, "4a5359", 12 if m.detail else 6)


def roofscape(m):
    z = ROOF-1
    for x in (3, 10.5):
        for y in (6.3, 11.3):
            m.box(x, y, z+.35, 5.8, 2.5, 1.7, "a9afae", top="6d7577", bottom=False)
            if m.detail:
                for i in range(5):
                    m.column(x-2.2+i*1.1, y, z+2.05, .42, .14, "3f474b", 8)
    m.box(-11, 4.2, z, 7.4, 2.7, 2, "b7bbb6", bottom=False)
    m.box(-9.5, 10.8, z, 4.4, 3.2, 1.5, "c3c5bf", bottom=False)
    m.box(16.5, .8, z, 3.1, 2.3, 1.6, "8f979a", bottom=False)
    if m.detail:
        for x, y in ((-18, 0), (-3, -1), (8, -1.5), (22, 4), (29, 10), (31, 0), (25, 14.5)):
            m.column(x, y, z, .45, .9, "9aa1a2", 8)
            m.column(x, y, z+.9, .62, .22, "747c7f", 8)
        m.box(33.7, 6.5, z, .35, 19, .22, "aeb2ae", bottom=False)


def pergola(m, x, y, z, w, d, h, post, slat, n):
    for a in (-1, 1):
        for b in (-1, 1):
            m.box(x+a*(w/2-.12), y+b*(d/2-.12), z, .2, .2, h, post, top=False, bottom=False)
        m.box(x, y+a*(d/2-.12), z+h, w, .2, .24, post)
    if m.detail:
        for i in range(n):
            m.box(x-w/2+w*(i+.5)/n, y, z+h+.24, w/n*.42, d, .16, slat)
    else:
        m.quad(*[(*p, z+h+.4) for p in rectangle(x, y, w, d)], slat)


def terraces(m):
    z = DECK
    # Long narrow pool with timber cabanas on its street side.
    m.box(-18.5, -11.3, z, 25, 5.4, .22, "e4dccb", bottom=False)
    m.box(-18.5, -11.3, z+.22, 23.4, 3.9, .06, water("4db9c4"), bottom=False)
    m.light(-18.5, -11.3, z+1.2, 8, "75dce0")
    for i in range(7):
        pergola(m, -28.3+i*3.3, -15.7, z, 2.9, 2.2, 2.35, WOOD, WOOD, 6)
        if m.detail:
            m.box(-28.3+i*3.3, -16, z, 2.3, 1.2, .5, "3e6f8a", bottom=False)
            m.box(-28.3+i*3.3, -7.6, z, .75, 1.9, .4, "efe9dc", bottom=False)
            m.box(-26.7+i*3.3, -7.6, z, .75, 1.9, .4, "efe9dc", bottom=False)
    for i in range(5):
        x = -27.5+i*4.4
        m.column(x, -6.7, z, .05, 2.4, "6e6459", 5, cap=False)
        m.column(x, -6.7, z+2.3, 1.5, .55, "f1ebdc", 8, upper=.05)
    # Shaded corner lounge at Brazos.
    for y in (-14.6, -8.6):
        pergola(m, -37.4, y, z, 7, 4.4, 2.9, BLACK, WOOD, 12)
    # Garden terrace and its covered walk, between pool and wing.
    pergola(m, 5.5, -5.6, z, 19, 2.8, 3, BLACK, WOOD, 26)
    for x, y, w, d in ((1.2, -10, 7, 2.4), (10.5, -10, 7.5, 2.4), (5.8, -16.2, 19, 1.7),
                       (26.5, -16.5, 19, 1.4), (39, -9, 1.4, 13)):
        m.box(x, y, z, w, d, .65, "51493f", top=turf("849a58"), bottom=False)
        if m.detail:
            n = max(2, round(max(w, d)/3.4))
            for i in range(n):
                q = (i+.5)/n-.5
                m.tree(x+(q*w if w > d else 0), y+(q*d if d > w else 0), z+.6, 1.9+(i*5) % 3*.4, "oak")
    # Sky terrace over the hotel wing.
    t = SPLIT
    for a, b in (((17.6, -5.5), (17.6, -13.4)), ((17.6, -13.4), (36.4, -13.4)), ((36.4, -13.4), (36.4, -5.5))):
        w = m.wall(a, b)
        w.panel(w.length/2, t, w.length, 1.15, RAIL, 0)
        w.box(w.length/2, t+1.15, w.length, .14, .09, FRAME)
    m.box(27, -11.6, t, 11, 2, .7, "3d3a37", top=turf("83965c"), bottom=False)
    pergola(m, 32.9, -9.3, t, 5, 4, 2.9, WOOD, WOOD, 10)
    m.light(29, -8.4, t+2.4, 7, "ffc987")
    if m.detail:
        for x in (23, 26.5, 30):
            m.tree(x, -11.6, t+.65, 2.6, "oak")
        for x in (20.4, 24.2):
            m.box(x, -8.2, t, 2.3, 1.1, .75, WOOD, bottom=False)


def build(m):
    podium(m)
    tower(m)
    west_end(m)
    roofscape(m)
    terraces(m)
