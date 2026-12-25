"""222 East 41st Street. Local south faces East 40th, west faces Tunnel Exit Street."""
from art import ashlar, glass, metal, window, warm

PLACE = dict(name="222 East 41st Street", at=[-73.9740741, 40.7493278],
             angle=-28.84, group="tower", detail=84, anchor=[2, 0, 113],
             view=[1, -3, 53, 17.8, 57, 34], replace=[[0, 0, 6, 6]])

STONE = ashlar("ded3bd")
TRIM = "e9e0cd"
ROOF = "aaa496"
GREEN = [glass(c) for c in ("47766d", "3e6b64", "528379")]
PUNCHED = [glass(c) for c in ("3d5753", "34494a", "4b6a65")]
SPANDREL = "2f5a50"
STEEL = metal("a9b1ae")
LOUVER = metal("7d8583")
DARK = glass("263634")
ROOM = window("8d9c8e")
WARM = warm("9b8a6c")


def occupied(seed, floor, bay):
    return (floor*37 + bay*23 + seed*41 + floor*bay*7 + bay*bay*11) % 97 < 15


def pane(paints, seed, floor, bay):
    if occupied(seed, floor, bay):
        return ROOM if (floor+bay) % 3 else WARM
    return paints[(floor*5 + bay*3 + seed) % 3]


def punched(m, w, lo, hi, floors, a, b, n, seed, wide=None):
    """Limestone wall with one opening per bay. `wide` is an end bay."""
    rise = (hi-lo)/floors
    spots = []
    if wide == "start":
        spots.append((a+3.7, 4.5))
        a += 6.5
    elif wide == "end":
        spots.append((b-3.7, 4.5))
        b -= 6.5
    pitch = (b-a)/n
    spots += [(a+(i+.5)*pitch, min(1.95, pitch*.57)) for i in range(n)]
    for f in range(floors):
        z = lo+f*rise+.95
        h = rise*.57
        for i, (s, width) in enumerate(spots):
            w.panel(s, z, width, h, pane(PUNCHED, seed, f, i), .06)
            if m.detail:
                w.panel(s, z, width, .42, SPANDREL, .1)
                for k in range(1, 4 if width > 3 else 2):
                    w.panel(s-width/2+k*width/(4 if width > 3 else 2), z, .09, h, STEEL, .13)


def curtain_wall(m, w, lo, hi, floors, a, b, seed):
    """Green ribbon glazing. Dark panes merge; occupied rooms stay separate."""
    rise = (hi-lo)/floors
    mid, width = (a+b)/2, b-a
    n = max(1, round(width/3.1))
    pitch = width/n
    for f in range(floors):
        z = lo+f*rise
        w.panel(mid, z+1.05, width, rise-1.05, GREEN[(f+seed) % 3], .06)
        w.panel(mid, z, width, 1.05, SPANDREL, .06)
        for i in range(n):
            if occupied(seed, f, i):
                w.panel(a+(i+.5)*pitch, z+1.2, pitch*.88, rise-1.4,
                        pane(GREEN, seed, f, i), .1)
        if m.detail:
            w.panel(mid, z+1.0, width, .1, STEEL, .16)
    if m.detail:
        for i in range(2*n+1):
            s = min(b-.05, max(a+.05, a+i*pitch/2))
            w.panel(s, lo, .1 if i % 2 else .16, hi-lo, STEEL, .14)


def parapet(m, ring, z, h=.7):
    for w in m.walls(ring):
        w.box(w.length/2, z, w.length, .36, h, TRIM, -.18)


def base(m, w, n, side):
    """Double-height stone piers, louvres and glazing below the office floors."""
    pitch = w.length/n
    for i in range(n):
        s = (i+.5)*pitch
        width = pitch-1.35
        lobby = side == "north" and i in (2, 3, 4)
        w.panel(s, .55 if not lobby else .15, width, 10.1, DARK, .05)
        w.panel(s, 7.0, width, 3.5, GREEN[i % 3], .1)
        if lobby:
            # Three small lobby bays read as rooms, divided by steel frames.
            w.panel(s, .3, width*.9, 4.7, WARM, .1)
        elif side == "south" and i == 3:
            w.panel(s, .1, width, 4.3, "353b3b", .1)
        elif side == "south":
            w.panel(s, .6, width, 5.6, LOUVER, .1)
        else:
            w.panel(s, 4.3, width, 2.1, LOUVER, .1)
        if m.detail:
            w.panel(s, 6.55, width, .3, STEEL, .16)
            for k in range(1, 4):
                w.panel(s-width/2+k*width/4, 7, .1, 3.5, STEEL, .16)
            if lobby:
                for k in range(4):
                    w.panel(s-width/2+k*width/3, .15, .15, 6.4, STEEL, .16)
            else:
                z0, z1 = (.8, 6.1) if side == "south" and i != 3 else (4.45, 6.3)
                for k in range(int((z1-z0)/.42)):
                    w.panel(s, z0+k*.42, width, .1, "565f5d", .14)
    if m.detail:
        for i in range(n+1):
            s = min(w.length-.65, max(.65, i*pitch))
            w.box(s, 0, 1.3, .3, 10.9, STONE, .13)
            w.box(s, 0, 1.36, .42, .75, "8d8879", .16)


def roof(m):
    # Open plant well behind the raised western screen, as in the survey.
    screen = [(-6.6, .94), (1.75, .94), (1.75, 21.7), (-6.6, 21.7)]
    for i, w in enumerate(m.walls(screen)):
        if i == 1:
            # Its southern part is already owned by the solid penthouse.
            w = m.wall((1.75, 14.01), (1.75, 21.7))
        w.box(w.length/2, 103.3, w.length, .4, 7.7, STONE, -.2, top=TRIM)
    m.box(-2.4, 11.7, 103.35, 4.2, 12.5, 3.1, "4b5253", top="363e40", bottom=False)
    for x in (-3.5, -1.3):
        m.column(x, 19.4, 103.35, .82, 4.0, metal("8d9593"), 10, cap="394143")
    if m.detail:
        for i in range(5):
            m.box(-2.4, 6.6+i*2.5, 106.45, 4.4, .18, .18, STEEL, bottom=False)
        m.box(-2.4, 3, 103.35, 5.8, 2.2, .3, STEEL, bottom=False)
    # Low equipment on the penthouse and the southern terrace.
    m.box(4.9, -9.8, 110.35, 4.8, 3.7, 1.15, "d6d7d0", bottom=False)
    m.box(7.7, -13.0, 110.35, 1.8, 2.6, .85, STEEL, bottom=False)
    m.box(8.7, -17.0, 103.3, 2.0, 3.4, 1.9, STEEL, bottom=False)
    m.box(-1.6, -12.8, 103.3, 1.7, 1.7, 1.8, STEEL, bottom=False)
    if m.detail:
        for i in range(6):
            m.box(2.9+i*.8, -9.8, 111.5, .09, 3.6, .07, "aeb2ad", bottom=False)
        for x, y in ((6, 2), (9, 4), (8, -2)):
            m.box(x, y, 110.35, 1.1, 1.6, .7, STEEL, bottom=False)


def build(m):
    def ring(x, south, north):
        return [(x, south), (18.3, south), (18.3, -5.8), (13.26, -5.8),
                (13.26, north), (x, north)]
    podium = ring(-14.36, -29.38, 30.35)
    middle = ring(-10.85, -25.57, 26.4)
    tower = ring(-6.6, -21.1, 21.7)

    m.prism(podium, 0, 27.4, STONE, ROOF)
    m.prism(middle, 27.4, 48.2, STONE, ROOF)
    m.prism(tower, 48.2, 103.3, STONE, ROOF)
    parapet(m, podium, 27.4)
    parapet(m, middle, 48.2)
    parapet(m, tower, 103.3)

    south, east, step, back, north, west = m.walls(podium)
    base(m, south, 5, "south")
    base(m, north, 5, "north")
    base(m, west, 11, "west")
    base(m, east, 4, "east")
    for w in (south, east, north, west):
        w.box(w.length/2, 10.95, w.length, .3, .4, TRIM, .1)
    punched(m, south, 11.4, 27.3, 4, 0, 19.4, 4, 1, "start")
    curtain_wall(m, south, 11.5, 27.2, 4, 19.6, south.length-.15, 2)
    curtain_wall(m, east, 11.5, 27.2, 4, .15, east.length-.15, 3)
    punched(m, back, 11.4, 27.3, 4, 1, back.length-1, 7, 4)
    curtain_wall(m, north, 11.5, 27.2, 4, .15, north.length-.15, 5)
    curtain_wall(m, west, 11.5, 27.2, 4, .15, 23.6, 6)
    punched(m, west, 11.4, 27.3, 4, 23.8, west.length, 9, 7, "end")

    south, east, step, back, north, west = m.walls(middle)
    punched(m, south, 27.9, 48.1, 5, 0, 15.6, 3, 8, "start")
    curtain_wall(m, south, 28.1, 48.0, 5, 15.8, south.length-.15, 9)
    curtain_wall(m, east, 28.1, 48.0, 5, .15, east.length-.15, 10)
    punched(m, back, 27.9, 48.1, 5, 1, back.length-1, 7, 11)
    curtain_wall(m, north, 28.1, 48.0, 5, .15, north.length-.15, 12)
    punched(m, west, 27.9, 48.1, 5, 1, west.length, 13, 13, "end")

    south, east, step, back, north, west = m.walls(tower)
    punched(m, south, 48.8, 103.1, 13, .7, 11.0, 4, 14)
    curtain_wall(m, south, 48.9, 102.9, 13, 11.2, south.length-.15, 15)
    curtain_wall(m, east, 48.9, 102.9, 13, .15, east.length-.15, 16)
    punched(m, back, 48.8, 103.1, 13, 1, back.length-1, 6, 17)
    curtain_wall(m, north, 48.9, 102.9, 13, .15, north.length-.15, 18)
    punched(m, west, 48.8, 103.1, 13, .7, west.length-.7, 14, 19)

    # The two surveyed housings rise together to the 111 m rim.
    house = [(-6.6, -4.34), (-.23, -4.34), (-.23, -15.1), (13.26, -15.1),
             (13.26, 14.01), (1.75, 14.01), (1.75, .94), (-6.6, .94)]
    m.prism(house, 103.3, 110.35, STONE, ROOF)
    parapet(m, house, 110.35, .65)
    for i in (1, 2, 3):
        w = m.wall(house[i], house[i+1])
        w.panel(w.length/2, 105.2, w.length*.6, 3.4, LOUVER, .06)
        if m.detail:
            for k in range(8):
                w.panel(w.length/2, 105.35+k*.42, w.length*.6, .1, "565f5d", .1)
    roof(m)

    # Steel entrance canopy near the Tunnel Exit Street corner.
    m.box(-7.6, 32.2, 6.15, 12.2, 3.7, .42, STEEL)
    if m.detail:
        m.box(-7.6, 32.2, 6.57, 11.6, 3.1, .08, "cfd3cc", bottom=False)
        for x in (-11, -7.6, -4.2):
            m.light(x, 32.2, 5.9, 5, "ffd3a0", False)
