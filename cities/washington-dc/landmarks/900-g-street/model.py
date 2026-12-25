"""900 G Street. A sheer blue glass box projecting over a two-storey base."""
from art import glass, metal, pavers, warm, window
from details import shrub

PLACE = dict(
    name='900 G Street',
    at=[-77.0244308, 38.898106],
    angle=0,
    group='building',
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[2, 0, 16, 18.35, 55, -142],
)

BASE, PODIUM, ROOF, RIM = -2.2, 8.3, 33.4, 34.3
STOREY = (ROOF-PODIUM)/7

blue = glass("6fa8d0")
green = glass("5f8f94")
shop = glass("3c4c52")
spandrel = "86b6d6"
sage = "8fb3a8"
line = "3d566a"
panel = "c9ccca"
steel = metal("c3c8c9")
coping = "e6e8e5"
white = "eceae4"
grey = "a9aeae"
cedar = "a98a6c"

# Counterclockwise survey outline above the base, with the lower rear yard cut away.
BODY = [(-28, -4), (-22, -4), (-22, -11.1), (27.03, -11.1), (27.03, 2.1),
        (28.38, 2.1), (28.38, 11.1), (-20.93, 11.1), (-20.93, 10.35), (-28, 10.35)]
FOOT = [(-28, -4), (-22, -4), (-22, -11.1), (26.75, -11.1), (26.75, 1.75),
        (27.85, 1.75), (27.85, 10.55), (-20.93, 10.55), (-20.93, 9.95), (-28, 9.95)]


def occupied(face, floor, room):
    """A fixed scatter of rooms in use, shared by both detail levels."""
    return (face*29+floor*37+room*53+(floor*room*11) % 17) % 23 < (3 if face in (3, 5) else 5)


def curtain_wall(m, k, w, paint, band, bays, tint):
    """Floor-height panes, pale slab edges behind the glass and slim joints."""
    step = w.length/bays
    w.panel(w.length/2, PODIUM, w.length, ROOF-PODIUM, paint, 0)
    for f in range(7):
        z = PODIUM+f*STOREY
        for r in range(bays//2):
            if occupied(k, f, r):
                w.panel((2*r+1)*step, z+.22, 2*step-.2, STOREY-.95, tint(f+r), .05)
        if m.detail:
            w.panel(w.length/2, z+STOREY-.62, w.length, .5, band, .05)
        w.panel(w.length/2, z-.02, w.length, .17, line, .1)
    if m.detail:
        for j in range(1, bays):
            w.panel(j*step, PODIUM, .085, RIM-PODIUM, line, .13)


def upper(m):
    cool = lambda n: warm("6f9fba") if n % 3 else window("7ba9c2")
    calm = lambda n: warm("6f9693") if n % 2 else window("7a9f9f")
    m.cap(FOOT, PODIUM-.04, panel)
    m.cap(BODY, PODIUM, panel)
    m.cap(BODY, ROOF, "76894f")
    for k, w in enumerate(m.walls(BODY)):
        mid = w.length/2
        if k in (5, 6):
            curtain_wall(m, k, w, blue, spandrel, 6 if k == 5 else 32, cool)
            skin = blue
        elif k in (3, 8):
            curtain_wall(m, k, w, green, sage, 8 if k == 3 else 4, calm)
            skin = green
        elif k in (4, 7):
            w.panel(mid, PODIUM, w.length, ROOF-PODIUM, blue, 0)
            skin = blue
        else:
            w.panel(mid, PODIUM, w.length, ROOF-PODIUM, panel, 0)
            skin = panel
        w.box(mid, ROOF, w.length, .34, RIM-ROOF, skin, -.17, top=coping)
        if k == 2:
            rear(m, w)


def rear(m, w):
    """Plain service elevation, interrupted by the stair and lift core."""
    for f in range(7):
        z = PODIUM+f*STOREY
        for j in range(10):
            if j in (5, 6):
                continue
            on = occupied(2, f, j)
            w.panel(2.45+j*4.9, z+.95, 3.3, 1.85, warm("71878d") if on else shop, .05)
            if m.detail:
                w.panel(2.45+j*4.9, z+.95, .1, 1.85, grey, .1)
        if m.detail:
            w.panel(w.length/2, z-.05, w.length, .1, grey, .04)


def base(m):
    walls = m.walls(FOOT)
    for k, w in enumerate(walls):
        glazed = k in (3, 4, 5, 6, 8)
        w.panel(w.length/2, BASE, w.length, PODIUM-BASE, shop if glazed else panel, 0)
    # Shopfronts between broad metal-clad piers, with a pale green transom.
    for k, count, first in ((5, 1, 0), (6, 6, 0), (8, 1, 0)):
        w = walls[k]
        step = w.length/count
        for j in range(count):
            s = (j+.5)*step
            for z, h, lift in ((.35, 3.65, 0), (4.95, 3.0, 1)):
                for r in range(2):
                    if (j*5+r*3+lift*2+k) % 7 < 2:
                        w.panel(s+(r-.5)*step*.42, z, step*.38, h, warm("6b6a5c"), .05)
            w.panel(s, 4.12, step, .72, sage, .1)
            w.panel(s, BASE, step, .3-BASE, grey, .09)
            if m.detail:
                for i in range(1, 6):
                    w.panel(s+step*(i/6-.5), .3, .08, PODIUM-.3, line, .14)
        for j in range(count+1):
            if k == 6 or (k == 5 and j == 0):
                s = min(max(j*step, .5), w.length-.5)
                w.box(s, BASE, 1.05, .72, PODIUM-BASE-.04, steel, .16, top=False)
    # Double-height lobby on 9th Street, beside a tall metal pier.
    w = walls[3]
    step = 11.4/7
    for j in range(7):
        s = .35+(j+.5)*step
        for z, h, lift in ((.25, 3.5, 0), (4.0, 3.9, 1)):
            if (j+lift*2) % 3:
                w.panel(s, z, step-.12, h, warm("a58f74"), .05)
        if m.detail:
            w.panel(s-step/2, BASE, .08, PODIUM-BASE, line, .1)
    if m.detail:
        w.panel(6.05, 3.82, 11.4, .1, line, .1)
    w.box(12.4, BASE, 1.15, .5, PODIUM-BASE-.04, steel, .2, top=False)
    # The surveyed entrance canopy sits near the middle of the lobby.
    w.box(5.75, 3.35, 2.77, 1.85, .22, steel, .92)
    if m.detail:
        for side in (-1, 1):
            w.panel(5.75+side*.5, .1, .92, 2.55, glass("52666b"), .17)
            w.panel(5.75+side*.1, 1.0, .05, .7, steel, .22)
    m.light(*w.xy(5.75, 1.6), 3.1, 6, "ffcf9a")
    for j in (1, 3, 5):
        m.light(*walls[6].xy((j+.5)*walls[6].length/6, 1.2), 3.6, 5, "ffd3a0")
    # Alley doors and the lower service yard behind the neighbour.
    w = walls[2]
    for s, width in ((6, 6.2), (14.5, 3.6), (37, 3.6)):
        w.panel(s, BASE, width, 4.1-BASE, grey, .06)
        if m.detail:
            for i in range(1, 6):
                w.panel(s, i*.68, width, .07, "80888a", .1)
    m.box(-25, -7.55, BASE, 5.98, 7.08, 4.6-BASE, panel, top="6f7475")


def rooftop(m):
    top = ROOF+.06
    deck = pavers("d3cfc5")
    m.box(18.45, 7.5, ROOF, 18.9, 6.2, top-ROOF, deck, bottom=False)
    m.box(22.75, -1.2, ROOF, 6.5, 11.2, top-ROOF, deck, bottom=False)
    # Mechanical storey with an open cooling-tower well at its west end.
    m.box(4.75, .45, ROOF, 18.5, 10.1, 5.55, white)
    m.box(-10.5, -2.65, ROOF, 12, 3.9, 5.55, white)
    m.box(-10.5, 2.4, ROOF, 12, 6.2, .5, "8a7461")
    m.box(-10.5, 5.33, ROOF, 12, .34, 5.55, white)
    m.box(-16.33, 2.23, ROOF, .34, 5.86, 5.55, white)
    m.box(-12.7, 2.0, ROOF+.5, 5.6, 4.6, 3.7, "9ba3a5")
    for x in (-14.1, -11.3):
        m.column(x, 1.6, ROOF+4.2, 1.18, .45, "c5cbcb", 14, cap="37444b")
        if m.detail:
            for a in (0, 1.05, 2.09):
                m.box(x, 1.6, ROOF+4.66, 2.1, .2, .05, "bfc6c7", a)
    # Stair and lift cores rise directly from the rear wall.
    m.box(-1.6, -7.65, ROOF, 12.8, 6.1, 3.9, white)
    m.box(8, -6.85, ROOF, 6.4, 7.7, 6.2, white)
    m.box(13.9, -7.65, ROOF, 5.4, 6.1, 3.5, white)
    # Glazed terrace room under a thin white roof.
    m.box(16.65, -.05, ROOF, 5.1, 8.4, 3.35, glass("587784"), top=False)
    m.box(16.75, -.05, ROOF+3.35, 5.6, 8.9, .35, white)
    room = m.wall((19.2, -4.25), (19.2, 4.15))
    for j in (0, 3):
        room.panel(1.05+2.1*j, ROOF+.15, 1.95, 2.9, warm("7e8c84"), .05)
    # Timber-slatted pergola on slim white posts.
    for x in (19.9, 23.2):
        m.box(x, -.9, ROOF+3.05, .16, 12.8, .24, white)
    if m.detail:
        for j in range(27):
            m.box(21.55, -7.1+j*.477, ROOF+3.29, 3.7, .13, .12, cedar)
        for x in (19.9, 23.2):
            for y in (-7.1, -3, 1.1, 5.2):
                m.box(x, y, top, .15, .15, 3, white, top=False, bottom=False)
        for j in range(4):
            room.panel(2.1*j, ROOF, .1, 3.35, grey, .1)
        # Roof hatches, small plant and curbs seen in the overhead photos.
        for x, y, w, d, h in ((-12.2, -3, 2.2, 1.8, .8), (.4, -3.2, 2.5, 1.6, .7),
                              (7, 1.8, 1.5, 2.4, 1.3), (11.6, 4.4, 1, .9, .3),
                              (13.4, 4.4, 1, .9, .3)):
            m.box(x, y, ROOF+5.55, w, d, h, grey, top="cfd3d2")
        m.box(-4, -1.35, ROOF+5.55, 9, .35, .35, coping)
        m.box(11, .45, ROOF+5.55, .3, 10.1, .4, coping)
        for x in (-7.85, -5.2):
            m.box(x, -7.65, ROOF+3.9, .25, 6.1, .3, coping)
        # Planters, seats and a dining table on the corner terrace.
        for x in (3.1, 6.1, 9.0):
            m.box(x, 9.2, ROOF, 1.5, 1.5, .75, grey, top="5a5140")
            shrub(m, x, 9.2, ROOF+.75, .6, "6b8a4a", 7)
        m.box(22.2, 9.3, top, 5.9, 2, .35, grey, top="76894f")
        for x in (20.8, 23.6):
            shrub(m, x, 9.3, top+.35, .65, "6b8a4a", 7)
        m.box(15.2, 8.2, top, 2, .8, .5, "77736b")
        for x in (13.1, 17.2):
            m.box(x, 8.9, top, .8, .8, .55, "77736b")
        m.box(24.6, -1.6, top+.68, .9, 2.8, .1, cedar)
        for y in (-2.5, -.7):
            m.box(24.6, y, top, .15, .15, .68, grey, top=False, bottom=False)
        for x in (23.8, 25.4):
            m.box(x, -1.6, top, .4, 2.5, .42, cedar)
        # Terrace guard beside the planted strip.
        for a, b in (((25.95, -6.7), (25.95, 1.9)), ((23.4, -6.7), (25.95, -6.7))):
            m.beam((*a, top+1.05), (*b, top+1.05), .045, steel, 4)
            for j in range(6):
                p = [a[i]+(b[i]-a[i])*j/5 for i in (0, 1)]
                m.beam((*p, top), (*p, top+1.05), .03, steel, 4)
    m.light(21.5, 7.6, ROOF+2.4, 5, "ffcb91")


def build(m):
    base(m)
    upper(m)
    rooftop(m)
