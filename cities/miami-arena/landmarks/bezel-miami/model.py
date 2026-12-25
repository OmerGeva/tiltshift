"""Bezel Miami. A white portal frame holds the east front of a grey residential slab."""
from art import glass, metal, pavers, warm, washed

PLACE = dict(name="Bezel Miami", at=[-80.19089826, 25.7807664], group="attraction", angle=1.65,
             view=[0, 0, 72, 17.85, 62, -38], detail=70,
             replace=[[-22.5, -15.6, 22.45, 14.15]])

WHITE = "f0eeea"
STUCCO = "aaa8ae"
SLATE = "5d6068"
BASE = "565860"
SEAM = "464850"
SCREEN = metal("7d8286")
ROOF = "c9c8c4"
PLANT = metal("a9adae")
DARK = metal("33373b")
PANE = glass("3f6468")
TEAL = glass("7fa5a6")
SMOKE = glass("3b5054")
SHOP = glass("4b656c")

# Heights above local ground. Floor levels follow the laser returns.
FRAME, CROWN, DECK, PARAPET = 15.5, 147.27, 137.3, 138.1
LOW = [18.5, 21.4, 24.4, 27.3, 30.3, 33.2]
CLUB, MEZZ = 36.9, 41.8
HOMES = [46+2.944*i for i in range(27)]+[126.2, 129.8, 133.5]
BANDS = [30.3]+[HOMES[i] for i in range(0, 30, 5)]
TIPS = [-17.7, -9.3, -.9, 7.5]
WEST, SPLIT, EAST = -22.5, 11.3, 22.45
HALF, WIDE = 13.55, 14.15


def solid(m, x0, y0, x1, y1, z0, z1, tint, top=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, tint, top=top, bottom=bottom)


def occupied(floor, bay):
    return (((floor+3)*73856093 ^ (bay+5)*19349663) >> 7) % 100 < 19


def amber(floor, bay):
    return warm(("8f8168", "857a68", "93805f")[(floor+bay) % 3])


def balcony(m, face, path, z, rail, slab=WHITE):
    """An angled concrete tray. `path` lists distance along the wall and projection."""
    if not m.detail and len(path) == 4:
        path = [(path[0][0], path[1][1]), (path[3][0], path[1][1])]
    for (a, p), (b, q) in zip(path, path[1:]):
        m.quad(face.pt(a, z-.26, p), face.pt(b, z-.26, q), face.pt(b, z, q), face.pt(a, z, p), slab)
        if not m.detail and len(path) == 3:
            continue
        m.quad(face.pt(a, z, p-.04), face.pt(b, z, q-.04),
               face.pt(b, z+1.02, q-.04), face.pt(a, z+1.02, p-.04), rail)
    if m.detail:
        ring = [face.xy(s, p) for s, p in path]
        m.cap(ring, z, ROOF)
        for i in range(1, len(ring)-1):
            m.tri((*ring[0], z-.26), (*ring[i+1], z-.26), (*ring[i], z-.26), slab)


def long_side(m, face, place, side):
    """Four recessed slots. Each has a flush glass strip beside its balconies."""
    slots = sorted(sorted((place(t-2.6), place(t+1.5))) for t in TIPS)
    ends = [0]+[s for slot in slots for s in slot]+[face.length]
    for a, b in zip(ends[::2], ends[1::2]):
        face.box((a+b)/2, FRAME, b-a, 1.4, PARAPET-FRAME, STUCCO, -.7)
        for z in BANDS:
            if m.detail:
                face.box((a+b)/2, z-.26, b-a, .3, .28, WHITE, .15)
            else:
                face.panel((a+b)/2, z-.26, b-a, .28, WHITE, .12)
    for bay, t in enumerate(TIPS):
        tip = place(t)
        a, b = sorted((place(t-1.3), place(t+1.5)))
        strip, room = place(t-1.95), (a+b)/2
        mid, width = place(t-.55), 4.1
        # Solid heads close the slot over the roof line and around the club floor.
        for z0, z1 in ((FRAME, 16.6), (34.9, CLUB), (43.6, HOMES[0]-.26), (136.4, PARAPET)):
            face.box(mid, z0, width, 1.4, z1-z0, STUCCO, -.7)
        for z0, z1 in ((16.6, 34.9), (HOMES[0], 136.4)):
            face.box(strip, z0, 1.3, .3, z1-z0, PANE, -.3)
        face.panel(mid, CLUB, width, 1.0, TEAL, -.2)
        if m.detail:
            face.panel(mid, MEZZ-.2, width, .3, DARK, -1.33)
            face.panel(mid, CLUB, .14, 6.7, DARK, -1.32)
        if bay % 2:
            face.panel(mid, CLUB+1.1, width-.5, 3.3, warm("8b7d68"), -1.34)
        for i, z in enumerate(LOW+HOMES):
            low = z < CLUB
            if low:
                face.panel(room, z-.2, 2.8, 1.2, SMOKE, -.12)
                if m.detail:
                    face.panel(room, z-.42, 2.8, .22, WHITE, -.1)
            else:
                balcony(m, face, [(a, 0), (tip, 1.4), (b, 0)], z, SMOKE)
            if occupied(i, bay+side*5):
                face.panel(room, z+.1, 2.3, 2.05, amber(i, bay), -1.35)
            if m.detail:
                face.panel(strip, z-.24, 1.3, .24, DARK, -.12)


def west_front(m, face):
    centre = face.length/2
    for s in (.95, face.length-.95):
        face.panel(s, 25, 1.15, 111.4, PANE, .05)
    face.panel(centre, 47, 4.6, 89.4, PANE, .05)
    for i, z in enumerate(LOW+HOMES):
        if z >= HOMES[0]:
            balcony(m, face, [(centre-3.05, 0), (centre-2.2, 1.5), (centre+2.2, 1.5), (centre+3.05, 0)], z, SMOKE)
            if occupied(i, 13):
                face.panel(centre-1.1, z+.1, 2.1, 2.2, amber(i, 1), .1)
        if z >= HOMES[0]:
            for k, s in enumerate((-5.6, 5.6)):
                on = occupied(i, 14+k)
                if m.detail or on:
                    face.panel(centre+s, z+.75, 1.5, 1.55, amber(i, k) if on else PANE, .06)
        if m.detail and z > 25:
            for s in (.95, face.length-.95):
                face.panel(s, z-.2, 1.15, .24, DARK, .1)
    for z in BANDS[1:]:
        for s in (centre-8.3, centre+8.3):
            if m.detail:
                face.box(s, z-.26, 10.5, .3, .28, WHITE, .15)
            else:
                face.panel(s, z-.26, 10.5, .28, WHITE, .12)


def east_front(m, face):
    """Three glazed bays deep inside the frame, one wide on each side of a narrow bay."""
    centre = face.length/2
    bays = [(centre-8.4, 7.7), (centre, 5.2), (centre+8.4, 7.7)]
    for s, w in bays:
        for z0, z1 in ((16.7, 36.2), (CLUB, 43.9), (46, 136.3)):
            face.panel(s, z0, w, z1-z0, PANE, .05)
        if m.detail:
            for t in (-w/4, 0, w/4):
                face.panel(s+t, 16.7, .12, 119.6, DARK, .09)
            face.panel(s, MEZZ-.15, w, .3, SLATE, .1)
    # The club floor has one continuous terrace and tall glass.
    face.box(centre, CLUB-.3, face.length, 1.55, .3, WHITE, .78)
    face.panel(centre, CLUB, face.length, 1.05, TEAL, 1.5)
    face.panel(bays[0][0], CLUB+1.1, 3.6, 3.4, warm("8b7d68"), .08)
    for i, z in enumerate(LOW+HOMES):
        for k, (s, w) in enumerate(bays):
            balcony(m, face, [(s-w/2, .05), (s-w/2+.65, 1.5), (s+w/2-.65, 1.5), (s+w/2, .05)], z, TEAL, "dcdcda")
            for j, t in enumerate((-w/4, w/4)):
                if occupied(i, 16+k*2+j):
                    face.panel(s+t, z+.1, w/2-.35, 2.1, amber(i, j), .08)


def frame(m):
    """The eponymous surround. It is open below its top slab and has a slit in each cheek."""
    solid(m, SPLIT, -13.3, 20.7, 13.3, FRAME, PARAPET, SLATE, ROOF)
    solid(m, SPLIT, -WIDE, EAST, WIDE, 145.7, CROWN, WHITE, bottom=True)
    solid(m, SPLIT, -WIDE, EAST, WIDE, FRAME, 16.6, WHITE, bottom=True)
    for sign in (-1, 1):
        y0, y1 = sorted((sign*13.3, sign*WIDE))
        solid(m, SPLIT, y0, EAST, y1, 16.6, 139.4, WHITE, top=False)
        solid(m, SPLIT, y0, 12.5, y1, 139.4, 145.7, WHITE, top=False)
        solid(m, 14.6, y0, EAST, y1, 139.4, 145.7, WHITE, top=False)
        solid(m, 12.5, y0, 14.6, y1, 139.35, 139.4, WHITE)
        face = m.wall((SPLIT, -WIDE), (EAST, -WIDE)) if sign < 0 else m.wall((EAST, WIDE), (SPLIT, WIDE))
        s = 2.45 if sign < 0 else face.length-2.45
        for i, z in enumerate(LOW+HOMES):
            on = occupied(i, 23+sign)
            if m.detail or on:
                face.panel(s, z+.7, 1.95, 1.6, amber(i, 0) if on else PANE, .05)
            elif not m.detail and i % 2 == 0 and z < 130:
                face.panel(s, z+.7, 1.95, 1.6, PANE, .05)
        face.panel(s, CLUB+.6, 1.95, 6, PANE, .06)


def roof(m):
    # The grey screen stands inside the parapet and opens to the portal on the east.
    solid(m, WEST, -HALF, SPLIT, HALF, DECK-.1, DECK, ROOF)
    for x0, y0, x1, y1 in ((WEST, -11.95, SPLIT, -11.55), (WEST, 11.25, SPLIT, 11.65), (WEST, -11.55, -22.1, 11.25)):
        solid(m, x0, y0, x1, y1, DECK, 144.2, SCREEN)
    solid(m, WEST, -HALF, -22.2, HALF, DECK, PARAPET, STUCCO)
    solid(m, -12.2, 3.9, 10.8, 10.9, DECK, 140.9, WHITE, ROOF)
    solid(m, 5, -4.1, 10.8, 3.9, DECK, 141, WHITE, ROOF)
    solid(m, -13, -4.1, 5, 3.9, DECK, 143.5, "dddcd8", ROOF)
    solid(m, -20, -1, -15.5, 9.2, DECK, 144.1, "dddcd8", ROOF)
    for x, y, w, d, h in ((-9.3, -7, 5.2, 4, 2.4), (-.6, -6, 4.4, 5, 2.1), (6.5, -6.2, 3.2, 5, 1.8)):
        m.box(x, y, DECK, w, d, h, PLANT, bottom=False)
        if m.detail:
            for t in (-w/4, w/4):
                m.column(x+t, y, DECK+h, .75, .25, DARK, 10)
    if m.detail:
        for x in (-10, -5, 0):
            m.box(x, 0, 143.5, 1.6, 2.2, .7, PLANT, bottom=False)
        for sign in (-1, 1):
            for x in range(-20, 11, 5):
                m.box(x, sign*11.8 if sign < 0 else 11.45, 137.3, .16, .55, 6.7, DARK, bottom=False)


def base(m):
    solid(m, WEST, -12.4, 20, HALF, 0, FRAME, BASE)
    solid(m, WEST, -15.6, 12, -12.15, 0, 24.4, BASE, SEAM)
    solid(m, 12, -15.4, 21.6, -12.15, 0, 16, SLATE, SEAM)
    # Pale piers carry the frame at both street corners.
    for y in (-13.4, 13.4):
        m.box(21.5, y, 0, 1.7, 1.4, FRAME, WHITE, bottom=False)
    lobby = m.wall((20, -12.1), (20, 12.6))
    for i in range(6):
        s = 2.3+i*4.02
        lobby.panel(s, .35, 3.55, 4.6, warm("95866d") if i in (1, 3) else SHOP, .06)
        lobby.panel(s, 6.8, 3.55, 7.2, SHOP, .06)
        if m.detail:
            lobby.panel(s, .35, .1, 4.6, DARK, .1)
            lobby.panel(s, 10.2, 3.55, .22, DARK, .1)
    lobby.box(8.6, 2.75+2.4, 11, 1.7, .35, WHITE, .85)
    # A blank sign field.
    lobby.panel(20.5, 5.35, 5, 1, DARK, .1)
    north = m.wall((20, HALF), (WEST, HALF))
    for i in range(8):
        s = 3+i*5.2
        north.panel(s, .35, 4.3, 4.3, warm("8d8069") if i in (0, 2, 5) else SHOP, .06)
        if m.detail:
            for t in (-1.08, 1.08):
                north.panel(s+t, .35, .1, 4.3, DARK, .1)
            north.panel(s, 6.6, .32, 8, "878991", .06)
    north.box(20.5, 4.85, 40, 1.5, .28, DARK, .75)
    south = m.wall((WEST, -15.6), (12, -15.6))
    for i in range(6):
        s = 3.2+i*5.6
        if i % 2:
            south.panel(s, 5.6, 1.5, 15.5, "8a8c93", .06)
            south.panel(s, 5.9, .9, 14.9, washed("d8d3c4"), .1)
        south.panel(s, .35, 4.2, 3.7, warm("8d8069") if i == 4 else SHOP, .06)
        if m.detail:
            south.panel(s+2.75, .3, .12, 23.8, SEAM, .05)
    corner = m.wall((12, -15.4), (21.6, -15.4))
    corner.panel(4.8, .35, 7.8, 4, SHOP, .06)
    corner.panel(7.6, 6, .9, 8.6, washed("d8d3c4"), .08)
    for x, y in ((21.5, -4), (21.5, 6), (4, 15), (-12, 15), (16, -16.2)):
        m.light(x, y, 1.2, 7, "ffcf95")


def build(m):
    solid(m, -23.4, -16.6, 23.45, 15.15, 0, .06, pavers("c3bfb6"))
    base(m)
    solid(m, -21.1, -12.15, SPLIT, 12.15, FRAME, DECK-.1, PANE)
    solid(m, WEST, -12.15, -21.1, 12.15, FRAME, PARAPET, STUCCO)
    long_side(m, m.wall((WEST, -HALF), (SPLIT, -HALF)), lambda x: x-WEST, 0)
    long_side(m, m.wall((SPLIT, HALF), (WEST, HALF)), lambda x: SPLIT-x, 1)
    west_front(m, m.wall((WEST, HALF), (WEST, -HALF)))
    frame(m)
    east_front(m, m.wall((20.7, -13.3), (20.7, 13.3)))
    roof(m)
    # A soft wash under the open crown.
    for y in (-7, 7):
        m.light(17, y, 144.9, 6, "ffe0b4")
