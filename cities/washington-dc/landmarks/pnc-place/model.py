"""The glass office block at 800 17th Street NW, with its planted roof."""
from art import silvered, glass, warm, metal
from details import flag, planter, shrub

PLACE = dict(
    name='PNC Place',
    at=[-77.0400147, 38.9008478],
    angle=0,
    group='building',
    order=96,
    detail=62,
    # One survey polygon joins this block to the Brawner Building and the
    # houses on I Street. Clip only the L-shaped block south of the party wall.
    buildingCut=[[11.55, -26.7, 41.9, 62.4], [19.0, 10.57, 26.9, 12.16]],
    view=[13, -20, 18, 17.95, 52, -48],
)

WEST, EAST, SOUTH, NORTH = -9.0, 31.9, -56.3, 16.65
STEP_X, STEP_Y = 5.8, 3.5          # alley notch in the northwest corner
BAY_S, BAY_N, BACK = -20.9, 9.3, 27.6   # upper terrace on 17th Street
FIRST, ROOF = 4.3, 38.9
STOREY = (ROOF-FIRST)/11
LEVEL = [0]+[FIRST+STOREY*i for i in range(12)]
LOBBY, TERRACE = LEVEL[2], LEVEL[10]

pane = silvered("55788f")
dark = glass("33434d")
lobby = glass("5f7376")
steel = "87949a"
line = "2d363b"
fin = "9db3ba"
pale = "d8dad5"
panel = "b5bbbb"
sedum = "728557"
russet = "7d7658"
wood = "a27a5e"
room = warm("66899f")
shop = warm("6d7674")


def rooms(w, side, low, high):
    """Occupied rooms on a fixed, scattered pattern. Same at both scales."""
    n = max(1, round(w.length/4.6))
    step = w.length/n
    for k in range(low, high):
        for i in range(n):
            code = (i*37+k*61+side*29+i*k*17+k*k*7) % 101
            if code < 17:
                # One or two of the three panes in a bay, never a full run.
                wide = 1+(code % 2)
                s = step*i+step*(wide/2+(code % 3 if wide == 1 else code % 2))/3
                w.panel(s, LEVEL[k]+.42, step*wide/3-.16, STOREY-.75, room, .05)


def skin(m, w, side, low, high):
    """Slab edges, bay fins and close mullions over a continuous curtain."""
    if w.length < 2:
        return
    c = w.length/2
    z, top = LEVEL[low], LEVEL[high]
    for k in range(low, high):
        w.panel(c, LEVEL[k]-.02, w.length, .34, steel, .11)
        if m.detail:
            w.panel(c, LEVEL[k]+.32, w.length, .09, line, .11)
    n = max(1, round(w.length/4.6))
    for i in range(n+1):
        if m.detail:
            s = min(max(w.length*i/n, .06), w.length-.06)
            w.box(s, z, .09, .36, top-z, fin, .17)
    if m.detail:
        for i in range(n*3):
            if i % 3:
                w.panel(w.length*i/(n*3), z, .07, top-z, line, .08)
    rooms(w, side, low, high)


def street(m):
    # The corner lobby sits two storeys high behind the overhanging floors.
    plan = [(WEST, -52.7), (29.7, -52.7), (29.7, -22.2), (EAST, -22.2),
            (EAST, NORTH), (STEP_X, NORTH), (STEP_X, STEP_Y), (WEST, STEP_Y)]
    m.prism(plan, -2.5, LOBBY, lobby, cap=False)
    walls = m.walls(plan)
    # Underside of the overhang, seen from the pavement.
    for x0, y0, x1, y1 in ((WEST, SOUTH, EAST, -52.7), (29.7, -52.7, EAST, -22.2)):
        m.quad((x0, y1, LOBBY), (x1, y1, LOBBY), (x1, y0, LOBBY), (x0, y0, LOBBY), "77807f")
    for i, bays, bright in ((0, 9, (4, 6, 7)), (1, 8, (0, 1, 3, 4, 6))):
        w = walls[i]
        step = w.length/bays
        for j in range(bays):
            if i == 0 and j < 3:
                w.panel(step*(j+.5), -.5, step, LOBBY+.5, "c2b9a5", .04)
            elif j in bright:
                w.panel(step*(j+.5), .5, step-.35, LOBBY-1.1, shop, .04)
            if j % 2 and j > 2 or i and j % 2:
                w.panel(step*j, .1, .72, LOBBY-.3, "ced5d5", .09)
            if m.detail and (i or j > 2):
                w.panel(step*j, .1, .08, LOBBY-.1, line, .12)
        w.panel(w.length/2, -.5, w.length, .8, line, .07)
        if m.detail:
            w.panel(w.length/2, 3.5, w.length, .1, line, .13)
    w = walls[1]
    # Entrance on 17th Street, near the north end of the lobby.
    w.box(24.7, 2.9, 4.6, 1.5, .2, metal("cbbd9f"), .55)
    w.panel(24.7, .1, 3.9, 2.8, shop, .16)
    if m.detail:
        for k in range(5):
            w.panel(22.75+k*.975, .1, .1, 2.8, metal("a99b80"), .2)
    m.box(30.8, -22.0, -2.5, 2.2, .45, LOBBY+2.5, pale)
    # Shops fill the rest of the 17th Street frontage.
    w = walls[3]
    n = 8
    step = w.length/n
    for j in range(n):
        w.panel(step*(j+.5), .45, step-.5, 2.95, shop if j in (1, 2, 5) else dark, .05)
        w.box(step*j+.12, -.6, .24, .3, FIRST+.6, steel, .08)
    w.panel(w.length/2, 3.5, w.length, .5, steel, .13)
    w.panel(w.length/2, -.6, w.length, 1, line, .1)
    w.panel(w.length/2, FIRST, w.length, STOREY, pane, .02)
    skin(m, w, 1, 1, 2)
    # Plain service walls line the alley.
    for i in (5, 6, 7):
        w = walls[i]
        w.panel(w.length/2, -2, w.length, FIRST+1.7, "969b98", .04)
        w.panel(w.length/2, FIRST, w.length, STOREY, pane, .02)
        w.panel(w.length/2, FIRST-.02, w.length, .34, steel, .11)
        if i == 7:
            for s in (9, 16, 34):
                w.panel(s, -.4, 4.6, 3.6, "565e61", .09)
        rooms(w, i, 1, 2)
    for y in (-49, -41, -33, -26):
        m.light(30.9, y, 1.6, 4.3, "ffd19b")
    for x in (10, 19, 28):
        m.light(x, -54.6, 1.6, 4.3, "ffd19b")


def sunscreen(m):
    """Open metal walkways stand off the H Street glass at every floor."""
    mid, wide = (WEST+EAST)/2, EAST-WEST
    for k in range(2, 13):
        m.box(mid, SOUTH-.68, LEVEL[k]-.06, wide+.5, .92, .13, steel)
        if m.detail and k < 12:
            for h in (.85, 1.35, 1.85, 2.35):
                m.box(mid, SOUTH-1.1, LEVEL[k]+h, wide+.3, .05, .1, fin, bottom=False)
    n = 13
    for i in range(n+1):
        x = WEST+.1+(wide-.2)*i/n
        if m.detail:
            m.box(x, SOUTH-1.0, LOBBY, .08, .34, ROOF+.35-LOBBY, fin)
            m.box(x, SOUTH+.9, ROOF+.28, .13, 4.1, .24, panel)


def terrace(m):
    """Cut out of the two upper floors, under a louvred edge at roof level."""
    m.quad((BACK, BAY_S, TERRACE), (EAST, BAY_S, TERRACE),
           (EAST, BAY_N, TERRACE), (BACK, BAY_N, TERRACE), pale)
    c, long = (BAY_S+BAY_N)/2, BAY_N-BAY_S
    m.box(EAST-.08, c, TERRACE, .09, long, 1.05, glass("8fa9b2"))
    m.box(28.55, c, ROOF-.35, 1.9, long, .36, pale)
    m.box(EAST-.13, c, ROOF-.3, .26, long, .3, steel)
    n = 7
    for i in range(1, n):
        m.box(30.65, BAY_S+long*i/n, ROOF-.3, 2.35, .2, .29, steel)
    for i in range(1, 7 if m.detail else 4):
        x = 29.5+2.2*i/(7 if m.detail else 4)
        m.box(x, c, ROOF-.2, .13 if m.detail else .3, long, .1, panel)
    if m.detail:
        for i in range(1, 4):
            planter(m, 30.9, BAY_S+long*i/4, TERRACE, .6, "535c60")


def roof(m):
    z = ROOF+.02
    # Planted beds inside the pale paved edge.
    m.prism([(19.2, -42), (29.8, -42), (29.8, -22.3), (26.2, -22.3), (26.2, 14.8),
             (7.7, 14.8), (7.7, -.9), (17.9, -.9), (17.9, -22.3), (19.2, -22.3)],
            z, z+.17, "b9bbb4", sedum)
    m.prism([(-7.2, -52.4), (-4.1, -52.4), (-4.1, -.9), (5.9, -.9), (5.9, 1.8),
             (-7.2, 1.8)], z, z+.17, "b9bbb4", sedum)
    m.box(14.4, .2, z+.17, 13.2, .9, .16, pale)
    for i in range(6):
        m.box(18.4, 3.1+2.05*i, z+.17, 13.6, .72, .28, "655442",
              top="a1774c" if i in (2, 3) else "546f42")
    # Timber terrace facing the White House, with its steel shade roof.
    m.box(12.9, -47.4, z, 33.6, 9.9, .12, wood)
    m.box(18.55, -32.3, z, 1.1, 19.3, .12, wood)
    m.box(11.3, -44.8, z+2.95, 28.4, 4.2, .2, "8e999b")
    for i in range(8):
        x = -2.5+27.6*i/7
        m.box(x, -46.7, z+.1, .16, .16, 2.9, steel)
        if m.detail:
            m.box(x, -44.8, z+3.15, .13, 4.4, .14, panel)
    if m.detail:
        for a, b in (((-4, -52.3), (29.7, -52.3)), ((29.7, -52.3), (29.7, -42.5))):
            for h in (.55, 1.05):
                m.beam((*a, z+h), (*b, z+h), .035, steel, 4)
            for i in range(9):
                x, y = (a[0]+(b[0]-a[0])*i/8, a[1]+(b[1]-a[1])*i/8)
                m.box(x, y, z+.1, .07, .07, .97, steel, bottom=False)
        for i in range(6):
            x = 1+4.9*i
            m.box(x, -49.8, z+.12, 1.5, 1.1, .75, "4c5558")
            shrub(m, x, -49.8, z+.85, .62, "8c4a4e" if i % 3 == 1 else "598149", 7)
        for x in (3.5, 18.2):
            m.column(x, -48.9, z+.12, .6, .42, "cfccc3", 10, cap="514b48")
            for dx, dy in ((-1.3, 0), (1.3, 0), (0, -1.3), (0, 1.3)):
                m.box(x+dx, -48.9+dy, z+.12, .7, .7, .55, "7f94a6")

    # Mechanical storey: planted lid, open cooling well in its northwest corner.
    top = 45.0
    plan = [(-3.1, -42.4), (17.5, -42.4), (17.5, -2), (9.2, -2), (9.2, -14.6),
            (6.6, -14.6), (6.6, -17.2), (-3.1, -17.2)]
    m.prism(plan, ROOF, top, panel, pale)
    m.prism([(-1.6, -40.9), (16, -40.9), (16, -3.5), (10.7, -3.5), (10.7, -16.1),
             (8.1, -16.1), (8.1, -18.7), (-1.6, -18.7)], top, top+.15, pale, russet)
    m.box(6.8, -27, top+.15, 3.2, 2.7, .4, "666257")
    m.box(-2.95, -9.6, ROOF, .3, 15.2, 5.9, panel, top=pale)
    m.box(3.2, -2.15, ROOF, 12, .3, 5.9, panel, top=pale)
    m.box(1.1, -9.4, ROOF, 5.6, 12.6, 4.4, "7d888a", top="aab2b1")
    for i in range(4):
        y = -14.1+3.1*i
        m.column(1.1, y, ROOF+4.4, 1.25, .5, "c5cbca", 14 if m.detail else 8, cap="3c4548")
        if m.detail:
            for a in range(3):
                m.box(1.1, y, ROOF+4.92, 2.2, .24, .05, "d0d5d3", a*1.047, bottom=False)
    if m.detail:
        m.beam((5.4, -14, ROOF+3.2), (5.4, -3.5, ROOF+3.2), .28, "b2b9b6", 6)
        m.beam((7.2, -13, ROOF+2.5), (7.2, -3.5, ROOF+2.5), .22, "b2b9b6", 6)
        for w in m.walls(plan)[:3]+m.walls(plan)[7:]:
            for h in range(1, 6):
                w.panel(w.length/2, ROOF+h*1.02, w.length, .1, "8c9697", .05)
    flag(m, 27.1, -7, ROOF, 7.6, 1.1)


def build(m):
    street(m)
    body = [(WEST, SOUTH), (EAST, SOUTH), (EAST, NORTH), (STEP_X, NORTH),
            (STEP_X, STEP_Y), (WEST, STEP_Y)]
    m.prism(body, LOBBY, TERRACE, pane, cap=False)
    for i, w in enumerate(m.walls(body)):
        skin(m, w, i, 2, 10)
    upper = [(WEST, SOUTH), (EAST, SOUTH), (EAST, BAY_S), (BACK, BAY_S),
             (BACK, BAY_N), (EAST, BAY_N), (EAST, NORTH), (STEP_X, NORTH),
             (STEP_X, STEP_Y), (WEST, STEP_Y)]
    m.prism(upper, TERRACE, ROOF, pane, pale)
    for i, w in enumerate(m.walls(upper)):
        skin(m, w, i+3, 10, 12)
        # A low metal coping closes the roof edge.
        if i not in (2, 3, 4):
            w.box(w.length/2, ROOF-.3, w.length, .3, .5, steel, -.05, top=pale)
    sunscreen(m)
    terrace(m)
    roof(m)
