"""Four-story school over a garage, faced in black stone with steel ribbon frames."""
from art import ashlar, brick, glass, lit, metal, warm, window

# Local -Y faces East 43rd Street. The outline is the surveyed 25.5 x 30.4 m lot.
PLACE = dict(name="225 East 43rd Street", at=[-73.9724063, 40.7510444],
             angle=-28.8, group="building", detail=60, replace=[[0, 0, 8, 8]],
             anchor=[0, 0, 22], view=[0, -3, 12, 19.35, 33, 18])

W, D = 12.74, 15.2          # half frontage, half depth
REAR = 12.1                 # main rear wall, behind it a low terrace
TOP, DECK, PLAY = 19.69, 19.0, 18.0
TERRACE = 9.9
GROUND = 4.55
STONE = ashlar("30343a")
STONE_TOP = ashlar("454a50")
STEEL = "8b8f91"
SASH = "7c8285"
PARTY = brick("8b8780")
REAR_BRICK = brick("a39a8b")
PANE = glass("60757f")
SHOP = glass("4c5557")
ROOF = "5b5c5b"
MAT = "46504e"
UNIT = "a3a49f"
DARK = "24272a"

# Window bays between the round columns, west to east.
GROUPS = (5, 9, 5)
BANDS = ((6.35, 2.3), (10.3, 2.2), (14.25, 2.2))
GARAGE = (.9, 11.3)         # open vehicle bay, along the frontage from the west


def occupied(floor, bay, side=0):
    return (bay*13 + floor*17 + side*7 + bay*bay*floor*3) % 19 < 5


def ribbon(w, z, h, floor):
    """One projecting steel surround, with two round columns between the bays."""
    m = w.model
    x0, x1 = 1.25, w.length-1.25
    s = (x0+x1)/2
    w.box(s, z-.2, x1-x0+.4, .5, .2, STEEL, .25)
    w.box(s, z+h, x1-x0+.4, .5, .2, STEEL, .25)
    for x in (x0-.1, x1+.1):
        w.box(x, z, .2, .5, h, STEEL, .25)
    column = .62
    pitch = (x1-x0-2*column)/sum(GROUPS)
    at, bay = x0, 0
    for g, n in enumerate(GROUPS):
        w.panel(at+n*pitch/2, z, n*pitch, h, PANE, .08)
        for i in range(n):
            if occupied(floor, bay):
                w.panel(at+(i+.5)*pitch, z+.1, pitch-.1, h-.2, window("71828a"), .18)
            bay += 1
        if m.detail:
            for i in range(n+1):
                w.panel(at+i*pitch, z, .09, h, SASH, .24)
            w.panel(at+n*pitch/2, z+h*.48, n*pitch, .1, SASH, .27)
        at += n*pitch
        if g < 2:
            w.panel(at+column/2, z, column, h, STONE, .05)
            m.column(*w.xy(at+column/2, .12), z, .27, h, STEEL,
                     10 if m.detail else 6, cap=False)
            at += column


def street(w):
    m = w.model
    # Continuous steel ledge between the shopfronts and the school floors.
    w.box(w.length/2, GROUND, w.length, .62, .3, STEEL, .31)
    # Rental office, school entrance and lobby, with their dark piers between.
    for s, width, z, h, bays, entry in ((12.95, 1.9, .1, 3.4, 2, False),
                                        (16.65, 3.9, .1, 3.85, 4, True),
                                        (21.95, 4.9, .35, 3.6, 4, False)):
        w.panel(s, z, width, h, STEEL if width > 2 else metal("3a3d40"), .05)
        w.panel(s, z+.08, width-.16, h-.16, SHOP, .09)
        lobby = warm("80684c") if width > 2 else window("77705f")
        w.panel(s, 2.95, width-.3, .8 if width > 2 else .4, lobby, .13)
        if m.detail:
            for i in range(1, bays):
                w.panel(s+width*(i/bays-.5), z, .08, h, SASH, .18)
            for q in (1.45, 2.75):
                w.panel(s, q, width, .15 if q > 2 else .07, SASH, .2)
            if entry:
                w.box(s, 2.6, width, .2, .2, STEEL, .16)
                for dx in (-.16, .16):
                    w.panel(s+dx, 1, .05, .8, STEEL, .24)
    # Blank sign panels, a vehicle bay and its central post.
    w.box(12.95, 3.55, 1.9, .16, .55, "a92f34", .1)
    w.box(sum(GARAGE)/2, 4.9, 7.8, .2, 1.15, "a92f34", .12)
    w.box(6.1, 0, .55, .5, GROUND, STONE, -.26)
    if m.detail:
        for s in (.45, 11.65, 14.35, 19.05, 24.95):
            w.box(s, 0, .34, .24, .75, DARK, .12)
        for s in (3.5, 8.7):
            w.panel(s, 3.6, 4.6, .65, metal("51565a"), -.35)


def ground_floor(m):
    a, b = (-W+x for x in GARAGE)
    inner = -D+5
    ring = [(-W, -D), (a, -D), (a, inner), (b, inner), (b, -D), (W, -D), (W, D), (-W, D)]
    paints = [STONE, "6a6a65", "77756e", "6a6a65", STONE, PARTY, REAR_BRICK, PARTY]
    for (p, q), paint in zip(zip(ring, ring[1:]+ring[:1]), paints):
        m.quad((*p, -.8), (*q, -.8), (*q, GROUND), (*p, GROUND), paint)
    m.quad((a, -D, .22), (b, -D, .22), (b, inner, .22), (a, inner, .22), "4b4d4d")
    m.quad((a, inner, GROUND), (b, inner, GROUND), (b, -D, GROUND), (a, -D, GROUND), "77756e")
    # Three separate ceiling fixtures keep the bay readable after dark.
    for x in (a+1.8, (a+b)/2, b-1.8):
        m.box(x, -D+2.7, GROUND-.15, 1.5, .22, .1, lit("ffe0ae"), top=False)


def shell(m):
    faces = [((-W, -D), (W, -D), STONE), ((W, -D), (W, REAR), PARTY),
             ((W, REAR), (-W, REAR), REAR_BRICK), ((-W, REAR), (-W, -D), PARTY)]
    for a, b, paint in faces:
        low = TERRACE if a[1] == b[1] == REAR else GROUND
        m.quad((*a, low), (*b, low), (*b, TOP), (*a, TOP), paint)
    # The first two floors continue to the rear lot line.
    for a, b, paint in (((W, REAR), (W, D), PARTY), ((W, D), (-W, D), REAR_BRICK),
                        ((-W, D), (-W, REAR), PARTY)):
        m.quad((*a, GROUND), (*b, GROUND), (*b, TERRACE), (*a, TERRACE), paint)
    m.cap([(-W, REAR), (W, REAR), (W, D), (-W, D)], TERRACE, ROOF)
    m.box(0, D-.12, TERRACE, 2*W, .24, .7, REAR_BRICK, bottom=False)


def roof(m):
    t = .32
    # Parapet inner faces and one coping face for each side.
    outer = [(-W, -D), (W, -D), (W, REAR), (-W, REAR)]
    inner = [(-W+t, -D+t), (W-t, -D+t), (W-t, REAR-t), (-W+t, REAR-t)]
    for i in range(4):
        j = (i+1) % 4
        m.quad((*outer[i], TOP), (*outer[j], TOP), (*inner[j], TOP), (*inner[i], TOP),
               "85888a")
        m.quad((*inner[j], PLAY), (*inner[i], PLAY), (*inner[i], TOP), (*inner[j], TOP), PARTY)
    x0, x1, y0, y1 = -W+t, W-t, -D+t, REAR-t
    # Raised front roof steps back beside the lower rubber-surfaced deck.
    m.cap([(x0, y0), (x1, y0), (x1, .4), (-1.8, .4), (-1.8, -2.4), (x0, -2.4)], DECK, ROOF)
    m.cap([(x0, -2.4), (-1.8, -2.4), (-1.8, .4), (x1, .4), (x1, y1), (x0, y1)], PLAY, MAT)
    for a, b in (((-1.8, -2.4), (x0, -2.4)), ((-1.8, .4), (-1.8, -2.4)), ((x1, .4), (-1.8, .4))):
        m.quad((*a, PLAY), (*b, PLAY), (*b, DECK), (*a, DECK), "77756f")
    # Walled plant court on the east side of the rear deck.
    for x, y, w, d in ((5.7, 7.1, 12, .2), (-.2, 3.8, .2, 6.4)):
        m.box(x, y, PLAY, w, d, 1.15, "85837c", bottom=False)
    # Stair bulkhead near the southeast corner, with its door facing west.
    m.box(8.2, -8.2, DECK, 3.4, 4.5, 2.4, PARTY, top="74726b", bottom=False)
    # Packaged equipment. The largest unit sits beside the change in level.
    units = [(3, -2, DECK, 3, 2.4, 1.7), (-9.2, -8.1, DECK, 1.4, 2.1, 1.2),
             (-1.1, -11.1, DECK, 1.2, 1.7, 1.1), (1.3, 5.3, PLAY, 1.7, 1.5, 1.35),
             (1.3, 2.9, PLAY, 1.7, 1.5, 1.35), (6.6, 2.4, PLAY, 1.7, 1.2, 1.1),
             (9.9, 5.2, PLAY, 1.5, 1.8, 1.3), (5.5, 13.6, TERRACE, 1.8, 1, 1.3),
             (8.2, 13.6, TERRACE, 1.8, 1, 1.3)]
    for x, y, z, w, d, h in units:
        m.box(x, y, z, w, d, h, UNIT, bottom=False)
        if m.detail:
            fans = (-.7, .7) if w > 2 else (0,)
            for dx in fans:
                m.column(x+dx, y, z+h, .43, .1, DARK, 10)
            m.box(x, y-d/2-.02, z+.25, w*.76, .04, h*.5, metal("747b7d"), bottom=False)
    if m.detail:
        w = m.wall((6.5, -5.95), (6.5, -10.45))
        w.panel(2.25, DECK+.05, 1, 2.05, DARK, .04)
        for x, y in ((-6.2, -6.8), (1.6, -10.2), (-.5, -1.2), (4.9, -6)):
            m.column(x, y, DECK, .2, .5, metal("c3c5c2"), 8)
    fence(m)



def fence(m):
    """Open railings on the street front and behind the former play deck."""
    rail = metal("50565b")
    height = 1.05
    for y in (-D+.16, REAR-.16):
        if m.detail:
            for i in range(11):
                x = -W+.2+(2*W-.4)*i/10
                m.box(x, y, TOP, .1, .16, height+.18, rail, bottom=False)
            for z in (.18, height-.08):
                m.box(0, y, TOP+z, 2*W-.4, .06, .08, rail)
            for i in range(80):
                x = -W+.35+(2*W-.7)*i/79
                m.wire((x, y, TOP+.24), (x, y, TOP+height-.08), .014, "50565b")
        else:
            m.box(0, y, TOP+height-.1, 2*W-.4, .08, .1, rail)


def rear(m):
    for y, floors in ((REAR, (2, 3)), (D, (1,))):
        w = m.wall((W, y), (-W, y))
        for floor in floors:
            z, h = BANDS[floor-1]
            z += .15
            for i in range(8):
                s = 1.8+(w.length-3.6)*(i+.5)/8
                paint = window("6d7c82") if occupied(floor, i, 1) else PANE
                w.panel(s, z, 2, 1.75, paint, .05)
                if m.detail:
                    w.panel(s, z, .08, 1.75, SASH, .1)
                    w.box(s, z-.14, 2.2, .18, .14, "b5ada0", .09)


def build(m):
    ground_floor(m)
    shell(m)
    front = m.wall((-W, -D), (W, -D))
    street(front)
    for floor, (z, h) in enumerate(BANDS, 1):
        ribbon(front, z, h, floor)
    # Slightly weathered upper stone, its joint marked by small steel diamonds.
    front.panel(front.length/2, 17, front.length, TOP-17, STONE_TOP, .04)
    if m.detail:
        front.panel(front.length/2, 18.1, front.length, .035, DARK, .07)
        for i in range(14):
            s = front.length*(i+.5)/14
            m.quad(front.pt(s-.13, 18.12, .1), front.pt(s, 17.99, .1),
                   front.pt(s+.13, 18.12, .1), front.pt(s, 18.25, .1), STEEL)
            front.panel(s, 17, .025, TOP-17, DARK, .06)
        # Fine joints on the two broad polished spandrels.
        for z, top in ((8.88, 10.07), (12.73, 14.02)):
            for i in range(1, 14):
                front.panel(front.length*i/14, z, .025, top-z, "202429", .035)
    # Plain blue vertical banner on two short brackets, without lettering.
    m.box(W-.55, -D-.75, 7.1, .08, 1.1, 5.2, "2f73ae")
    if m.detail:
        for z in (7, 12.35):
            m.beam((W-.55, -D, z), (W-.55, -D-1.4, z), .055, STEEL, 6)
    roof(m)
    rear(m)
