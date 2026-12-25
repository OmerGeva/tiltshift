"""Amazon Apollo, a twelve-story office building at 325 9th Avenue North, Seattle."""
from art import glass, metal, warm, washed, window

# True north is +Y. 9th Avenue North runs along the +X side, Harrison Street
# is north and the public plaza faces Thomas Street to the south.
PODIUM = [(-15.8, -53.4), (2.5, -53.4), (2.5, -50), (17, -50), (17.2, -43), (18, -32),
          (18.6, -22), (19.5, -14), (20.1, -6.8), (20.1, 10), (20.1, 34), (16.9, 34),
          (16.8, 42.8), (9, 44.4), (0, 44.9), (-15.8, 44.9)]
TOWER = [(-16.8, -36.3), (-2, -36.3), (-2, -34.9), (3.2, -34.9), (3.2, -37.6), (14.5, -37.6),
         (15.9, -23), (16.8, -12), (17.35, 0), (17, 12), (16.2, 22), (15.2, 33.4),
         (4.1, 34.3), (4.1, 32.3), (-1.6, 32.3), (-1.6, 34.7), (-16.7, 34.7), (-16.7, 10),
         (-16.1, 10), (-16.1, -9), (-16.8, -9)]
SCREEN = [(-12.5, -29.8), (11.1, -29.8), (12.2, -15), (13, -5), (13.1, 6), (12.2, 17),
          (11.2, 26.8), (-12.5, 26.8)]

PLACE = dict(name="Amazon Apollo", at=[-122.34016446, 47.62154694], angle=0,
             group="attraction", view=[0, -4, 21, 18.22, 60, -38], detail=62,
             replace=[PODIUM],
             lot=dict(ground=[[-16.4, -60], [18.2, -60], [19.2, -32], [21.1, -8], [21.1, 35],
                              [17.9, 35], [17.9, 43.8], [9.2, 45.4], [0, 45.9], [-16.4, 45.9]], surface="plaza"))

TERRACE, SOFFIT, ROOF, PARAPET = 13.9, 17.7, 49.1, 49.75
FLOOR = (ROOF-SOFFIT)/8

WHITE = "e4e5e1"
EDGE = "f0f0ec"
SILVER = metal("b3bcc0")
GRAY = metal("6e7478")
SLATE = metal("51585d")
LOUVER = metal("7e868a")
BLUE = glass("41637f")
DEEP = glass("304a60")
PALE = glass("6d8b9b")
CLAY = "a64f35"
CLAY_DARK = "8a3e2b"
GOLD = metal("d3a83c")
GOLD_LIT = washed("e3b64a")
ROOM = window("e9d6a8")
ROOM_COOL = window("d8dcc6")
MEMBRANE = "d4d6d3"
SEDUM = "7f9150"
MEADOW = "6d7d47"
SOIL = "7f6a4c"


def busy(*key):
    """A fixed scatter of occupied rooms, shared by both levels of detail."""
    n = 17
    for k in key:
        n = (n*31+k*k*7+k*13+5) % 1009
    return n % 100


def skin(m, a, b, z, top, tint):
    w = m.wall(a, b)
    w.panel(w.length/2, z, w.length, top-z, tint, 0)
    return w


def ribbon(m, w, s, z, width, h, seed, tint=DEEP, out=.06, chance=13):
    """One band of glazing with separate rooms and thin mullions."""
    w.panel(s, z, width, h, tint, out)
    n = max(1, round(width/3))
    step = width/n
    for i in range(n):
        if busy(seed, i, int(z*3)) < chance:
            w.panel(s-width/2+(i+.5)*step, z+.12, step-.34, h-.24,
                    ROOM if (i+seed) % 3 else ROOM_COOL, out+.035)
    if m.detail:
        k = max(1, round(width/1.5))
        for i in range(k+1):
            w.panel(s-width/2+i*width/k, z, .09, h, SILVER, out+.075)


def ground_floor(m):
    # Glass storefronts sit back under the clay volume.
    base = [(-15.6, -53.2), (2.3, -53.2), (2.3, -49.2), (15.9, -49.2), (16.2, -43), (17, -32),
            (17.6, -22), (18.5, -14), (18.9, -6.6), (13.2, -6.6), (13.2, 9.8), (18.9, 9.8),
            (18.9, 33), (15.7, 33), (15.6, 41.7), (9, 43.2), (0, 43.7), (-15.6, 43.7)]
    for i, (a, b) in enumerate(zip(base, base[1:]+base[:1])):
        alley = i == len(base)-1
        w = skin(m, a, b, 0, 4.55, GRAY if alley or i == 0 else DEEP)
        if alley:
            # Two wide openings serve the loading dock and garage.
            for y, width in ((-20, 9.5), (-8.5, 9.5), (16, 6.4)):
                w.panel(43.7-y, .05, width, 3.9, SLATE, .07)
                if m.detail:
                    for j in range(5):
                        w.panel(43.7-y, .65+j*.68, width-.3, .07, GRAY, .11)
            continue
        if i in (0, 9, 11):
            continue
        n = max(1, round(w.length/3.2))
        for j in range(n):
            s = (j+.5)*w.length/n
            if busy(i, j, 4) < 38:
                w.panel(s, .5, w.length/n-.5, 3.2, warm("e8c993"), .05)
            if m.detail:
                w.panel(j*w.length/n, 0, .12, 4.5, SILVER, .1)
        w.panel(w.length/2, 0, w.length, .42, SLATE, .08)
        if m.detail:
            w.panel(w.length/2, 3.75, w.length, .1, SILVER, .1)
    for x, y in ((19.3, 12.6), (19.3, 21), (19.3, 29.5), (18.9, -13), (18, -23), (17.4, -33),
                 (14.4, 42.7), (7.5, 44.1), (-1, 44.3), (-9, 44.3)):
        m.column(x, y, 0, .36, 4.55, "aaa79f", 8 if m.detail else 4, cap=False)


def fins(m, w, z, top):
    """Closely spaced upright ribs over the clay panels."""
    if not m.detail:
        return
    n = max(1, round(w.length/1.35))
    for i in range(n+1):
        s = min(max(i*w.length/n, .1), w.length-.1)
        w.box(s, z+.1, .09, .22, top-z-.15, "b8674b", .11)


def clay(m, w, seed, z, top, rows):
    """Clay cladding interrupted by staggered ribbon windows."""
    for row, spans in rows:
        for j, (s, width) in enumerate(spans):
            ribbon(m, w, s, row, width, 2.15, seed+j, out=.07, chance=20)
            if m.detail:
                for h in (.35, 1.8):
                    w.panel(s, row+h, width, .08, CLAY, .2)
    if m.detail:
        for h in (z+.72, top-.5):
            w.panel(w.length/2, h, w.length, .06, CLAY_DARK, .04)


def podium(m):
    ground_floor(m)
    # The entry cuts through the second floor on 9th Avenue.
    middle = PODIUM[:9]+[(13.2, -6.8), (13.2, 10)]+PODIUM[9:]
    m.cap(middle[::-1], 4.55, SILVER)
    for ring, z, top in ((middle, 4.55, 9.1), (PODIUM, 9.1, 14.25)):
        n = len(ring)
        for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
            if i == n-1:
                tint = GRAY
            elif i in (0, 1):
                tint = WHITE
            elif z < 9 and i in (8, 9, 10):
                tint = GOLD_LIT if i != 9 else DEEP
            else:
                tint = CLAY
            w = skin(m, a, b, z, top, tint)
            if tint == CLAY and w.length > 2:
                long = w.length
                row = 5.75 if z < 9 else 10.55
                if long > 20:
                    spans = [(4.2, 5.4), (12.7, 8.6), (20.7, 4.7)] if z < 9 else \
                            [(5.4, 8.1), (15.2, 8.4), (21.9, 2.5)]
                elif long > 14:
                    spans = [(4.2, 6.1), (11.5, 6)] if z < 9 else [(3.3, 4), (9.6, 6.8)]
                else:
                    spans = [(long/2, long-1.9)]
                # The southeast corner has only the upper clay band.
                if z > 9 or i not in (2, 3):
                    clay(m, w, i*7+int(z), z, top, [(row, spans)])
                    fins(m, w, z, top)
            elif i == 9 and z < 9:
                ribbon(m, w, w.length/2, 4.7, w.length-.4, 4.1, 71, PALE, chance=62)
            elif tint == GRAY:
                # Long horizontal windows and seams on the alley.
                for s, width in ((19, 30), (54, 32), (81, 13)):
                    ribbon(m, w, s, 5.8 if z < 9 else 10.6, width, 1.75, i+int(s), out=.07, chance=9)
                if m.detail:
                    for h in (.25, .75, 3.6, 4.2):
                        w.panel(w.length/2, z+h, w.length, .055, SLATE, .05)
    m.cap(PODIUM, TERRACE, "c9c7c0")
    # A solid coping gives the terrace edge its thickness.
    for a, b in zip(PODIUM, PODIUM[1:]+PODIUM[:1]):
        w = m.wall(a, b)
        tint = GRAY if a[0] < -15 and b[0] < -15 else WHITE if a[1] < -50 or b[1] < -52 else CLAY_DARK
        m.box(*w.xy(w.length/2, -.16), 14.0, w.length, .32, .29, tint, w.angle, bottom=False)


def corner_rooms(m):
    # White frame around tall glazing at the plaza.
    south = m.wall((-15.8, -53.4), (2.5, -53.4))
    east = m.wall((2.5, -53.4), (2.5, -50))
    for w, s, width, seed in ((south, 11, 14.6, 81), (east, 1.7, 3.4, 84)):
        w.panel(s, .7, width, 12.2, PALE, .08)
        n = round(width/2.45)
        for f in range(3):
            for j in range(n):
                if busy(seed, f, j) < 34:
                    w.panel(s-width/2+(j+.5)*width/n, 1+f*4.1, width/n-.25, 2.8, ROOM, .12)
        for j in range(12 if m.detail else 4):
            z = 1.2+j*(1.03 if m.detail else 3.5)
            if m.detail:
                w.box(s, z, width, .3, .11, EDGE, .22)
            else:
                w.panel(s, z, width, .18, EDGE, .2)
        if m.detail:
            for j in range(n+1):
                w.panel(s-width/2+j*width/n, .7, .1, 12.2, SILVER, .16)
    # A lower glass room wraps the Thomas Street corner.
    ring = [(3.6, -51.8), (18.3, -51.8), (18.3, -43.4), (17.1, -43.4), (17.1, -49.9), (3.6, -49.9)]
    m.prism(ring, 4.3, 8.35, PALE, SILVER)
    for i, (a, b) in enumerate(zip(ring[:3], ring[1:4])):
        w = m.wall(a, b)
        ribbon(m, w, w.length/2, 4.7, w.length-.1, 3.1, 90+i, PALE, chance=42)
        w.panel(w.length/2, 7.85, w.length, .5, WHITE, .09)
        if m.detail:
            for z in (5.3, 6.1, 6.9, 7.6):
                w.box(w.length/2, z, w.length+.2, .32, .08, EDGE, .25)
    m.prism([(4.6, -53.1), (18.6, -53.1), (19.8, -51.8), (19.8, -43.9), (17.6, -43.9),
             (17.6, -50.4), (4.6, -50.4)], 4.05, 4.32, EDGE, bottom=True)


def street_front(m):
    # The white second-floor bay follows the south part of 9th Avenue.
    ring = [(17.4, -38.9), (19.1, -38.9), (20.6, -15.5), (19, -15.5)]
    m.prism(ring, 4.5, 9.25, WHITE, bottom=True)
    w = m.wall(ring[1], ring[2])
    ribbon(m, w, w.length/2, 5.3, w.length-1, 3.15, 101, PALE, chance=26)
    if m.detail:
        for z in (5.7, 6.5, 7.3, 8.1):
            w.box(w.length/2, z, w.length-1, .22, .07, EDGE, .2)
    # Entry portal, a white edge with a warm gold interior.
    m.box(17.55, 1.6, 8.32, 8.7, 17.4, .5, GOLD_LIT, top=SILVER)
    front = m.wall((21.9, -7.1), (21.9, 10.3))
    front.box(8.7, 8.2, 17.4, .22, .72, EDGE, .05)
    for y in (-6.95, 10.15):
        m.box(20.9, y, 4.1, 2, .3, 4.2, GOLD_LIT)
        m.box(21.95, y, 4.1, .22, .42, 4.8, EDGE)
    # The entrance hall and its three pairs of doors.
    hall = m.wall((13.3, -6.5), (13.3, 9.7))
    hall.panel(8.1, .1, 16, 4.4, PALE, .05)
    for i in range(6):
        if i not in (1, 4):
            hall.panel(1.5+i*2.65, .3, 2.2, 3.9, warm("eac888"), .1)
    hall.box(8.1, 0, 7.6, 1.6, 3.1, SILVER, .85)
    for i in range(3):
        hall.panel(5.7+i*2.4, .08, 1.95, 2.5, warm("ecd7ad"), 1.69)
        if m.detail:
            hall.panel(5.7+i*2.4, .08, .09, 2.5, SLATE, 1.73)
    if m.detail:
        for i in range(7):
            hall.panel(.2+i*2.62, .1, .12, 8.1, SILVER, .16)
            m.box(17.7, -5.5+i*2.35, 8.27, 2.5, .13, .05, warm("fff0c9"))
        m.column(15.3, -3.4, 0, .45, 8.3, "b0aca2", 10, cap=False)
        m.column(15.3, 6.9, 0, .45, 8.3, "b0aca2", 10, cap=False)
    m.light(18, 1.6, 4.4, 10.5, "ffc968")
    m.light(20.8, 1.6, 1.1, 7, "ffd58e")
    # Thin canopies above the remaining sidewalk frontage.
    for ring, z in (([(18.7, 10.4), (21.6, 10.4), (21.6, 37.3), (17, 37.3), (17, 33.8), (18.7, 33.8)], 4.12),
                    ([(-15.8, 43.2), (8.5, 43), (15.4, 41.4), (15.4, 44.2), (9.2, 45.6), (0, 46.1), (-15.8, 46.1)], 3.45)):
        m.prism(ring, z, z+.28, EDGE, bottom=True)


def terrace(m):
    # Sedum along 9th Avenue, meadow mounds to the north, beds to the south.
    m.cap([(16.8, -36), (17.5, -32), (18.2, -22), (19.1, -14), (19.6, -6), (19.6, 33.4),
           (16.2, 33.4), (16.6, 22), (17.4, 12), (17.7, 0), (17.2, -12), (16.4, -23)], 13.98, SEDUM)
    for ring, center, h in (
        ([(-15, 37), (-9, 36), (-3.4, 37), (-2.4, 39.5), (-6, 41.6), (-12, 42.4), (-15, 41.4)], (-9, 39), 1),
        ([(1, 40.4), (5, 37), (10, 36.4), (15.4, 36), (15.7, 41.3), (9, 42.6), (3, 43)], (8.7, 39.7), .7),
        ([(-1.2, -39.2), (3.6, -41.6), (8.6, -41.8), (10.8, -46.6), (14.6, -47.4), (16.2, -44.6),
          (16.2, -39), (8, -38.4)], (11.5, -41.6), .35),
        ([(-14.4, -51.8), (.6, -51.8), (1.2, -49.6), (-2.6, -47.4), (-8, -48.2), (-12.5, -49)], (-6, -50), .45)):
        upper = [(center[0]+(x-center[0])*.58, center[1]+(y-center[1])*.58) for x, y in ring]
        m.prism(ring, TERRACE, 14+h, MEADOW if h > .5 else SOIL, SEDUM if h > .5 else MEADOW, roof=upper)
    # Glass pavilion with a planted roof below the southwest wing.
    ring = [(-15.5, -44.8), (-2, -44.8), (-2, -35.8), (-15.5, -35.8)]
    m.prism(ring, TERRACE, 17.45, PALE, WHITE)
    for i in range(2):
        w = m.wall(ring[i], ring[i+1])
        ribbon(m, w, w.length/2, 14.1, w.length-.2, 2.9, 120+i, PALE, chance=30)
    m.box(-8.75, -40.3, 17.4, 13.9, 9.3, .5, EDGE, top=WHITE)
    m.box(-8.75, -40.3, 17.9, 12.6, 8, .1, SEDUM)
    for x, y, h in ((-8.8, -50.2, 3.2), (-4.6, -49.4, 4.3), (-1, -49.4, 4), (2.2, -40, 3.8),
                    (6.3, -40, 4.2), (10.8, -40.5, 4), (13.8, -41.8, 4.1), (12.5, -45.4, 3.4)):
        m.tree(x, y, 14.1, h, "maple")
    if m.detail:
        # A slim guard rail follows the open terrace edge.
        path = [(-15.4, -53), (2.2, -53), (2.2, -49.6), (16.6, -49.6), (16.8, -43), (17.5, -33)]
        for a, b in zip(path, path[1:]):
            m.wire((*a, 15.2), (*b, 15.2), .035, SILVER)


def tower(m):
    # Setback fourth floor and its perimeter columns.
    core = [(-15, -35.2), (13, -35.2), (15.2, -12), (15.7, 0), (15.4, 12), (13.6, 31.4), (-15, 31.4)]
    for i, (a, b) in enumerate(zip(core, core[1:]+core[:1])):
        w = skin(m, a, b, TERRACE, SOFFIT, DEEP)
        ribbon(m, w, w.length/2, 14.2, w.length-.4, 2.9, 130+i, DEEP, .05, 17)
    for x, y in ((-15.7, 33.5), (-9, 33.5), (-3, 33.5), (5.2, 33), (13.9, 32.2), (16.1, 11), (16.4, 0),
                 (15.9, -12), (15, -23), (13.6, -36.4), (5, -36.4)):
        m.column(x, y, TERRACE, .38, SOFFIT-TERRACE, WHITE, 8 if m.detail else 4, cap=False)
    m.cap(TOWER[::-1], SOFFIT, EDGE)
    m.cap(TOWER, ROOF, MEMBRANE)
    for i, (a, b) in enumerate(zip(TOWER, TOWER[1:]+TOWER[:1])):
        w = skin(m, a, b, SOFFIT, PARAPET, WHITE)
        inner = m.wall(b, a)
        inner.panel(w.length/2, ROOF, w.length, PARAPET-ROOF, WHITE, .45)
        m.quad(w.pt(0, PARAPET), w.pt(w.length, PARAPET), w.pt(w.length, PARAPET, -.45),
               w.pt(0, PARAPET, -.45), EDGE)
        L = w.length
        if L < .7:
            continue
        notch = i in (2, 12, 13, 14) or i in (1, 3)
        if notch:
            # Continuous glass in the end slots, with narrow gold cheeks.
            side = i in (1, 3, 12, 14)
            w.panel(L/2, SOFFIT+.3, L-.1, ROOF-SOFFIT-.7, GOLD if i == 3 else WHITE if side else PALE, .04)
            if not side:
                for f in range(8):
                    z = SOFFIT+f*FLOOR
                    w.panel(L/2, z, L-.1, .5, SILVER, .08)
                    for j in range(3):
                        if busy(i, f, j) < 14:
                            w.panel((j+.5)*L/3, z+.7, L/3-.2, 2.8, ROOM_COOL, .09)
                if m.detail:
                    for j in range(1, 6):
                        w.panel(j*L/6, SOFFIT, .09, ROOF-SOFFIT, SILVER, .11)
            continue
        west, east = i in (16, 18, 20), 5 <= i <= 10
        middle = i == 18
        # White end posts frame each pair of slabs. The bowed front runs on.
        left = .16 if east and i != 5 else .75
        right = .16 if east and i != 10 else .75
        if middle:
            left = right = .35
        width, s = L-left-right, left+(L-left-right)/2
        for f in range(8):
            z = SOFFIT+f*FLOOR+.92
            tint = PALE if middle else BLUE if (f+i) % 3 else DEEP
            ribbon(m, w, s, z, width, 2.62, i*9+f, tint, .05, 12)
            if m.detail:
                # Slab edges and sunshades cast a fine horizontal shadow.
                w.box(s, z-.27, width, .24, .17, EDGE, .12)
                if west:
                    for h in ((.55, 1.15, 1.75, 2.35) if middle else (1.75, 2.3)):
                        w.box(s, z+h, width, .3, .08, EDGE, .26)
            elif middle:
                w.panel(s, z+1.1, width, .22, EDGE, .16)
        if i in (6, 9):
            # Two dark vertical slots divide the long 9th Avenue facade.
            w.panel(L*.5, SOFFIT+.9, .95, ROOF-SOFFIT-1.2, SLATE, .16)
            w.panel(L*.5+.6, SOFFIT+.9, .22, ROOF-SOFFIT-1.2, GOLD, .19)
        if i == 10:
            # Gold return at the north end of the bowed front.
            w.panel(L-.24, SOFFIT, .46, PARAPET-SOFFIT-.1, GOLD, .08)
        if i == 20:
            w.panel(1.2, SOFFIT+.9, 1.1, ROOF-SOFFIT-1.2, SLATE, .16)


def rooftop(m):
    # Tall equipment screen with open bracing, as seen on the long sides.
    for a, b in zip(SCREEN, SCREEN[1:]+SCREEN[:1]):
        w = skin(m, a, b, ROOF, 51.7, LOUVER)
        m.wall(b, a).panel(w.length/2, ROOF, w.length, 51.7-ROOF, SILVER, .22)
        m.quad(w.pt(0, 51.7), w.pt(w.length, 51.7), w.pt(w.length, 51.7, -.22), w.pt(0, 51.7, -.22), EDGE)
        if m.detail:
            for z in (49.65, 50.15, 50.65, 51.15):
                w.panel(w.length/2, z, w.length, .07, SILVER, .05)
            for i in range(1, round(w.length/3)):
                s = i*w.length/round(w.length/3)
                m.wire(w.pt(s, 51.6, -.3), w.pt(s, ROOF, -1.4), .06, SILVER)
    for x, y, w, d, top, tint in (
        (-7.75, 10.3, 6.5, 19.4, 53.8, SILVER), (-8, -19.3, 6.8, 19.4, 53.8, SILVER),
        (1.75, 15.8, 10.5, 8.8, 52.9, WHITE), (1.75, 6, 10.5, 10.8, 56.1, SILVER),
        (3, -12.1, 7.8, 10.3, 52.2, SILVER), (-2.8, -14.8, 3.6, 3.4, 53.5, GRAY),
        (2.8, -2.7, 4.2, 5, 53.6, GRAY), (7.1, -2.4, 3.6, 3.4, 53.3, GRAY)):
        m.box(x, y, ROOF, w, d, top-ROOF, tint, top=EDGE if top < 53 or top > 55 else SILVER, bottom=False)
    if m.detail:
        for x, y in ((-7.75, 10.3), (-8, -19.3)):
            for i in range(8):
                m.box(x, y-8.4+i*2.4, 53.8, 6.2, .14, .09, GRAY, bottom=False)
            for side in (-1, 1):
                w = m.wall((x+side*3.42, y-side*9), (x+side*3.42, y+side*9))
                for j in range(6):
                    w.panel(1.6+j*2.95, 50, 2.2, 2.6, LOUVER, .02)
        for x, y in ((1.8, -1.4), (1.8, -4), (3.9, -1.4), (3.9, -4), (7.1, -2.4)):
            m.column(x, y, 53.6 if x < 6 else 53.3, .75, .2, SLATE, 10)
        # Curving duct runs reduced to straight, low boxes.
        m.box(3.7, -21, ROOF+.3, .8, 7.4, .9, SILVER)
        m.box(6, -24.4, ROOF+.3, 5.2, .8, .9, SILVER)
        for y in (8.8, 2.5):
            m.box(9.6, y, ROOF+.3, 5, 1.2, 1, SILVER)
        m.box(1.75, .52, 49.1, 1.1, .1, 2.2, SLATE)


def plaza(m):
    """Planting and low walls on private ground south of the building."""
    m.box(-13.2, -56.7, 0, 5.6, 5.2, .12, MEADOW, bottom=False)
    m.box(-3.5, -58.2, 0, 11, 2.2, .12, MEADOW, bottom=False)
    for x, y, h in ((-14.6, -58, 6.4), (-12.2, -57.2, 7), (-14, -55.4, 6.2), (-11.2, -58.3, 5.8)):
        m.tree(x, y, .1, h, "maple")
    for x, y, w, d in ((-13.2, -53.9, 5.8, .3), (-10.25, -56.6, .3, 5), (-3.5, -57, 11.2, .3)):
        m.box(x, y, 0, w, d, .45, SLATE)
    m.light(-1, -56, .6, 6, "ffcf8a")


def build(m):
    podium(m)
    corner_rooms(m)
    street_front(m)
    terrace(m)
    tower(m)
    rooftop(m)
    plaza(m)
