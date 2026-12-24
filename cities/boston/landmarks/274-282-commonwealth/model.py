"""274-282 Commonwealth Avenue, five Back Bay rowhouses joined as one condominium.

Local X runs east along Commonwealth, +Y faces the avenue. Zero is the front
sidewalk. Outlines follow the Boston 3D survey and levels follow USGS returns.
Openings, trim and ironwork are simplified interpretations.
"""
from zlib import crc32
from art import ashlar, brick, glass, metal, rectangle, shingle, standing_seam, window, along
from architecture import steps

PLACE = dict(name="274–282 Commonwealth Avenue", at=[-71.0840897, 42.3498478], angle=20.35,
             group="building", view=[-1, 2, 8.5, 19.15, 58, 138], detail=60,
             # Three survey records: the row, its rear terrace and the garage.
             replace=[[-.3, 0, 36, 15], [.9, -11.2, 5, 3], [-16.3, -18.9, 6, 5]])

MAUVE = ashlar("a47069")
MAUVE_TRIM = "8d5d57"
BROWN = ashlar("80594b")
BROWN_TRIM = "5d4439"
SANDSTONE = ashlar("aa6452")
TAN = brick("ba8658")
RED = brick("b56653")
REAR = brick("a56a58")
STONE = "694a3f"
BASE = ashlar("65493f")
COPPER = metal("7db8a2")
COPPER_ROOF = standing_seam("7fbfa8")
SLATE = shingle("a5716a")
ROOF = "666c70"
DECK = "d6d3c9"
SIDING = "72675f"
IRON = "2a2d2e"
FRAME = "3d3431"
PANE = glass("40535f")
SHADE = glass("7d8a8e")
ROOM = window("c8ae86")
WHITE = "d9d9d2"


def pane(key):
    n = crc32(key.encode()) % 100
    return ROOM if n < 19 else SHADE if n < 42 else PANE


def win(w, s, z, width, h, trim, key, arch=False):
    """A sash window. The same room is lit at both levels of detail."""
    shape = w.arch if arch else w.panel
    extra = dict(n=6) if arch else {}
    if not w.model.detail:
        w.panel(s, z, width, h-(width*.14 if arch else 0), pane(key), .1)
        return
    shape(s, z-.05, width+.2, h+.15, FRAME, .05, **extra)
    shape(s, z+.03, width, h-.03, pane(key), .09, **extra)
    w.panel(s, z+h*.49, width, .07, FRAME, .12)
    w.box(s, z-.2, width+.42, .26, .16, trim, .08)
    if not arch:
        w.box(s, z+h+.09, width+.42, .2, .24, trim, .05)


def belt(m, ring, z, h, depth, tint, skip=()):
    for i, w in enumerate(m.walls(ring)):
        if i not in skip:
            w.box(w.length/2, z, w.length+depth*.7, depth, h, tint)


BREAKS = (0, .09, .31, .38, .62, .69, .91, 1)


def bow(a, b, depth):
    """Curved bay from a to b. Faces 1, 3 and 5 take windows."""
    w = Bare(a, b)
    return [w.xy(t, depth*(1-abs(2*t-1)**2.6)) for t in BREAKS]


class Bare:
    def __init__(self, a, b):
        self.a, self.b = a, b
        dx, dy = b[0]-a[0], b[1]-a[1]
        n = (dx*dx+dy*dy)**.5
        self.nx, self.ny = dy/n, -dx/n

    def xy(self, t, out):
        x, y = along(self.a, self.b, t)
        return x+self.nx*out, y+self.ny*out


def balcony(w, s, z, width, depth=.95):
    """Iron fire balcony with a thin deck and open rails."""
    m = w.model
    if not m.detail:
        return
    w.box(s, z, width, depth, .09, IRON, depth/2+.03)
    a, b = s-width/2, s+width/2
    for h in (.5, .98):
        m.rail([w.pt(a, z+h, .1), w.pt(a, z+h, depth), w.pt(b, z+h, depth), w.pt(b, z+h, .1)], .025, IRON, 3)
    n = max(2, round(width/.75))
    for i in range(n+1):
        x = a+width*i/n
        m.beam(w.pt(x, z, depth), w.pt(x, z+.98, depth), .018, IRON, 3)


def balustrade(m, path, z):
    """Stone rail. Short turned posts read as narrow square balusters."""
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        if m.detail:
            w.box(w.length/2, z, w.length, .3, .14, STONE)
            w.box(w.length/2, z+.86, w.length+.12, .34, .18, STONE)
            n = max(1, round(w.length/.42))
            for i in range(n):
                m.box(*w.xy(w.length*(i+.5)/n), z+.13, .17, .17, .74, "7a574a", w.angle, top=False, bottom=False)
        else:
            w.box(w.length/2, z, w.length, .24, 1.04, STONE)


def chimney(m, x, y, z, w, d, h, tint, pots=3):
    m.box(x, y, z, w, d, h, tint, bottom=False)
    m.box(x, y, z+h, w+.24, d+.24, .2, STONE)
    if m.detail:
        for i in range(pots):
            t = (i+.5)/pots-.5
            m.column(x+(w*t if w > d else 0), y+(d*t if d >= w else 0), z+h+.2, .15, .55, "a5694d", 7, .12)


def rear_rooms(w, spots, levels, trim, key):
    for f, (z, h) in enumerate(levels):
        for j, s in enumerate(spots):
            win(w, s, z, 1.02, h, trim, f"{key}/{f}/{j}")


def door(w, s, z, width, h, leaf, trim, arch=False):
    shape = w.arch if arch else w.panel
    shape(s, z, width+.55, h+.3, trim, .06)
    shape(s, z, width, h, FRAME, .1)
    w.panel(s, z, width-.16, h*.7, leaf, .14)
    if w.model.detail:
        w.panel(s, z, .06, h*.7, FRAME, .17)
        for j in (-1, 1):
            w.panel(s+j*width*.22, z+h*.34, width*.26, h*.28, PANE, .17)
        w.model.light(*w.pt(s, z+h*.82, .6), 3.2, "ffc98c")


# 274 and 276, a matched mauve brownstone pair with an octagonal bay and a tower.

def twin(m, east, west, bay, rear, tower, top, key):
    front, back = 9.4, -9.72
    plan = [(west, back), rear[0], rear[1], rear[2], rear[3], (east, back),
            (east, front), bay[0], bay[1], bay[2], bay[3], (west, front)]
    m.prism(plan, -1.6, top, REAR, cap=ROOF)
    # Brownstone skin across the avenue front, with a rough basement course.
    skin = [(east, front), *bay, (west, front)]
    for a, b in zip(skin, skin[1:]):
        w = m.wall(a, b)
        if w.length < .15:
            continue
        w.panel(w.length/2, -1.6, w.length, 3.4, ashlar("765049"), .025)
        w.panel(w.length/2, 1.8, w.length, top-1.8, MAUVE, .025)
        for z, h, d in ((1.75, .16, .2), (6.05, .42, .24), (9.8, .42, .24), (13.2, .24, .42)):
            if m.detail or z > 13:
                w.box(w.length/2, z, w.length+d*.5, d, h, MAUVE_TRIM)
        if m.detail:
            w.panel(w.length/2, 12.72, w.length, .42, "986760", .06)
    floors = ((2.65, 2.75), (7.0, 2.45), (10.65, 2.2), (13.85, 2.45))
    for j in range(3):
        w = m.wall(bay[j], bay[j+1])
        wide = 1.18 if j == 1 else .78
        for f, (z, h) in enumerate(floors):
            win(w, w.length/2, z, wide, h, MAUVE_TRIM, f"{key}/bay/{f}/{j}", f == 3 and j == 1)
        win(w, w.length/2, .45, wide, .95, MAUVE_TRIM, f"{key}/base/{j}")
    # The octagon rises past the flat roof and carries a slate cone.
    x0, x1 = bay[3][0], bay[0][0]
    ring = [(x0, 7.7), (x0+1.25, 6.2), (x1-1.05, 6.2), (x1, 7.5), *bay]
    m.prism(ring, top-.1, 17.4, MAUVE, cap=False)
    cx, cy = (x0+x1)/2, 8.65
    eave = [(cx+(x-cx)*1.07, cy+(y-cy)*1.07) for x, y in ring]
    m.prism(eave, 17.25, 17.62, COPPER, cap=False, bottom=True)
    for a, b in zip(eave, eave[1:]+eave[:1]):
        m.tri((*a, 17.62), (*b, 17.62), (cx, cy, 19.2), SLATE)
        if m.detail:
            m.beam((*a, 17.64), (cx, cy, 19.24), .05, "c39a91", 3)
    w = m.wall(bay[1], bay[2])
    m.tri(w.pt(-.05, 17.6, .2), w.pt(w.length+.05, 17.6, .2), w.pt(w.length/2, 18.95, .2), COPPER)
    m.tri(w.pt(w.length+.05, 17.6, .2), w.pt(w.length/2, 18.95, -1.55), w.pt(w.length/2, 18.95, .2), SLATE)
    m.tri(w.pt(-.05, 17.6, .2), w.pt(w.length/2, 18.95, .2), w.pt(w.length/2, 18.95, -1.55), SLATE)
    if m.detail:
        for j in range(1, 6):
            m.beam(w.pt(w.length/2, 17.67, .23), w.pt(w.length*j/6, 17.72+1.12*(1-abs(j-3)/3), .23), .025, "5f9e8a", 3)
        m.rail([w.pt(-.05, 17.64, .22), w.pt(w.length/2, 19, .22), w.pt(w.length+.05, 17.64, .22)], .06, COPPER, 4)
    # Entry stack and its square tower.
    tw, te = tower
    mid = (tw+te)/2
    box = [(tw, 6.95), (te, 6.95), (te, front+.06), (tw, front+.06)]
    m.prism(box, top-.1, 19.75, MAUVE, cap=False)
    m.prism([(x+(.14 if x > mid else -.14), y+(.14 if y > 8 else -.14)) for x, y in box],
            19.65, 20.1, COPPER, bottom=True)
    lid = rectangle(mid, 8.2, te-tw+.1, 2.65)
    if key == "274":
        m.prism(lid, 20.1, 21.05, SLATE, cap=COPPER, roof=rectangle(mid, 8.2, 1.5, 1.45))
    else:
        half = rectangle(mid, 8.2, 1.75, 1.75)
        m.prism(lid, 20.1, 21.15, SLATE, cap=False, roof=half)
        m.prism(half, 21.15, 21.8, SLATE, cap=False, roof=rectangle(mid, 8.2, .55, .55))
        m.prism(rectangle(mid, 8.2, .62, .62), 21.75, 22.15, COPPER, cap=False, roof=rectangle(mid, 8.2, .06, .06))
    w = m.wall((te, front), (tw, front))
    c = w.length/2
    for f, (z, h) in enumerate(((7.0, 2.3), (10.6, 2.1), (13.9, 2.0), (17.55, 1.75))):
        win(w, c, z, 1.12, h, MAUVE_TRIM, f"{key}/stack/{f}")
        if m.detail and f > 1:
            w.panel(c, z, .13, h, MAUVE_TRIM, .14)
    if m.detail:
        w.box(c, 16.45, 2.0, .22, .55, MAUVE_TRIM, .06)
        w.box(c, 5.95, 2.35, .7, .3, MAUVE_TRIM, .25)
    door(w, c, 2.0, 1.55, 3.2, "7c4a2c" if key == "274" else "98675f", MAUVE_TRIM)
    steps(w, c, 2.0, 2.0, 3.0, 2.0, "75463d" if key == "274" else "8b7168", count=9, out=.05, base=-.4, rails=.3)
    # Rear angled bay and the plain bay beside it.
    for j, (a, b) in enumerate(zip(rear, rear[1:])):
        w = m.wall(a, b)
        for f, z in enumerate((.6, 4.1, 7.4, 10.6, 13.6)):
            win(w, w.length/2, z, 1.15 if j == 1 else .72, 1.85, STONE, f"{key}/rear/{f}/{j}")
    w = m.wall(rear[3], (east, back))
    for f, z in enumerate((.6, 4.1, 7.4, 10.6, 13.6)):
        win(w, w.length/2, z, 1.0, 1.85, STONE, f"{key}/rear/{f}/3")
    m.rail([(west+.1, back+.1, top+.08), (rear[0][0], back+.1, top+.08), (rear[1][0], rear[1][1]+.1, top+.08),
            (rear[2][0], rear[2][1]+.1, top+.08), (rear[3][0], back+.1, top+.08), (east-.1, back+.1, top+.08)],
           .09, "b7c0bd", 4)


def house_278(m):
    e, w0, front = 4.9, -2.8, 9.4
    body = [(w0, -8.9), (e, -8.9), (e, front), (w0, front)]
    m.prism(body, -1.6, 13.0, REAR, cap=False)
    m.prism([(w0, -8.9), (e, -8.9), (e, 8.75), (w0, 8.75)], 13.0, 16.75, REAR, cap=ROOF)
    m.quad((e, front, 13.0), (w0, front, 13.0), (w0, 8.75, 16.75), (e, 8.75, 16.75), SLATE)
    w = m.wall((e, front), (w0, front))
    L = w.length
    w.panel(L/2, -1.6, L, 14.6, BROWN, .025)
    w.box(L/2, 12.7, L, .5, .3, BROWN_TRIM, .1)
    w.box(L/2, 13.0, L, .58, .1, COPPER, .12)
    if m.detail:
        for z, h in ((1.7, .16), (6.15, .4), (9.75, .16), (11.95, .15)):
            w.box(L/2, z, L, .18, h, BROWN_TRIM)
    # Stone gable with four lights in front of the pink slate slope.
    c = L/2
    w.box(c, 13.1, 5.0, .75, 2.75, ashlar("66503f"), -.3)
    a, b, top = w.pt(c-2.95, 15.75, .15), w.pt(c+2.95, 15.75, .15), w.pt(c, 17.15, .15)
    ra, rb, rt = w.pt(c-2.95, 15.75, -.9), w.pt(c+2.95, 15.75, -.9), w.pt(c, 17.15, -.9)
    m.tri(a, b, top, "54443a")
    m.quad(b, rb, rt, top, "6f5a4c")
    m.quad(a, top, rt, ra, "6f5a4c")
    m.quad(ra, rb, b, a, BROWN_TRIM)
    m.rail([a, top, b], .1, "7a6252", 4)
    m.column(*w.xy(c), 17.1, .17, .35, BROWN_TRIM, 7)
    m.ellipsoid(*w.xy(c), 17.45, .27, .27, .28, "6c574a", 8, 4)
    for j in range(4):
        win(w, c+(j-1.5)*1.05, 13.45, .66, 1.95, BROWN_TRIM, f"278/3/{j}")
    # Entry to the east, curved bay to the west.
    for j, s in enumerate((1.75, 4.0, 5.15, 6.3)):
        win(w, s, 10.15, .72, 1.75, BROWN_TRIM, f"278/2/{j}", True)
    win(w, 1.75, 6.95, .95, 2.35, BROWN_TRIM, "278/1/east")
    door(w, 1.75, 2.0, 1.65, 3.3, "2d3a41", BROWN_TRIM, True)
    steps(w, 1.75, 2.0, 1.9, 2.7, 2.0, "80604f", count=9, out=.05, base=-.4, rails=.28)
    arc = bow((1.4, front), (-2.45, front), 1.5)
    m.prism(arc, -1.4, 9.4, BROWN, cap=ROOF)
    for z, h in ((6.0, .42), (9.2, .28)):
        belt(m, arc, z, h, .22, BROWN_TRIM, (len(arc)-1,))
    for j in (1, 3, 5):
        q = m.wall(arc[j], arc[j+1])
        for f, (z, h) in enumerate(((.4, .95), (2.65, 2.75), (6.85, 2.2))):
            win(q, q.length/2, z, q.length-.12, h, BROWN_TRIM, f"278/bow/{f}/{j}")
    # A low rear wing with the planted terrace on top.
    wing = [(-2.74, -13.25), (2.16, -13.25), (2.16, -14.5), (4.46, -14.5), (4.46, -8.9), (-2.74, -8.9)]
    m.prism(wing, -1.6, 6.05, REAR, cap="a4715c")
    m.rail([(-2.6, -9.0, 6.95), (-2.6, -13.1, 6.95), (2.3, -13.1, 6.95), (2.3, -14.35, 6.95),
            (4.3, -14.35, 6.95), (4.3, -9.0, 6.95)], .035, IRON, 3)
    if m.detail:
        for x, y in ((-2.3, -10.5), (-2.3, -12), (-.8, -12.7), (.7, -12.7), (3.9, -11), (3.9, -13.4)):
            m.box(x, y, 6.05, .8, .5, .42, "7e5b49")
            m.ellipsoid(x, y, 6.4, .45, .3, .35, "64814f", 6, 4)
    for a, b, spots in (((-2.74, -13.25), (2.16, -13.25), (1.2, 3.5)), ((2.16, -14.5), (4.46, -14.5), (1.15,))):
        q = m.wall(a, b)
        rear_rooms(q, spots, ((.5, 1.7), (3.5, 1.7)), STONE, f"278/wing{a[0]}")
    rear_rooms(m.wall((w0, -8.9), (e, -8.9)), (1.3, 3.8, 6.3), ((6.9, 2.1), (10.3, 1.9), (13.5, 1.8)), STONE, "278/rear")


def house_280(m):
    e, w0, front = -2.8, -11.4, 9.6
    m.prism([(w0, -9.5), (e, -9.5), (e, front), (w0, front)], -1.6, 14.4, REAR, cap=False)
    m.prism([(w0, -9.5), (e, -9.5), (e, 8.45), (w0, 8.45)], 14.4, 16.1, REAR, cap=ROOF)
    m.quad((e, front, 14.4), (w0, front, 14.4), (w0, 8.45, 16.3), (e, 8.45, 16.3), COPPER_ROOF)
    w = m.wall((e, front), (w0, front))
    L = w.length
    w.panel(L/2, -1.6, L, 7.8, SANDSTONE, .025)
    w.panel(L/2, 6.2, L, 8.2, TAN, .025)
    w.box(L/2, 14.15, L, .5, .3, STONE, .1)
    w.panel(L/2, 13.3, L, .75, "87483a", .06)
    w.box(L/2, 6.1, L, .2, .2, STONE)
    if m.detail:
        for j in range(15):
            q = L*(j+.5)/15
            m.tri(w.pt(q-.24, 13.4, .1), w.pt(q+.24, 13.4, .1), w.pt(q, 13.93, .1), "b06450")
        for q in (L*j/16 for j in range(1, 16)):
            m.beam(w.pt(q, 14.45, .04), w.pt(q, 16.3, -1.11), .025, "9ed1bf", 3)
    # Five lights between red columns, under a copper-edged lintel.
    c = L/2
    w.panel(c, 9.55, 7.3, 3.0, SANDSTONE, .04)
    w.box(c, 12.5, 7.6, .34, .16, COPPER, .1)
    for j in range(5):
        win(w, c+(j-2)*1.38, 9.75, 1.02, 2.2, "91493a", f"280/2/{j}")
        if m.detail and j < 4:
            m.column(*w.xy(c+(j-1.5)*1.38, .18), 9.65, .13, 2.35, "a25a49", 7)
    for j in (-1, 1):
        s = c+j*2.45
        w.box(s, 14.5, 1.3, 1.3, 1.65, COPPER, -.72)
        win(w, s, 14.8, .85, 1.05, COPPER, f"280/3/{j}")
    win(w, 2.05, 6.9, 1.1, 2.15, STONE, "280/1/east")
    door(w, 2.05, .3, 1.65, 4.2, "8d5a32", "7f3d31", True)
    w.box(2.05, -.4, 2.9, 1.2, .62, "87483a", .6)
    arc = bow((-6.4, front), (-11.0, front), 1.55)
    m.prism(arc, -1.4, 5.95, SANDSTONE, cap=False)
    m.prism(arc, 5.95, 9.05, TAN, cap=ROOF)
    for z, h, d in ((5.9, .22, .18), (8.65, .5, .3)):
        belt(m, arc, z, h, d, "87402f", (len(arc)-1,))
    for j in (1, 3, 5):
        q = m.wall(arc[j], arc[j+1])
        for f, (z, h) in enumerate(((.4, .95), (2.6, 2.75), (6.5, 1.95))):
            win(q, q.length/2, z, q.length-.12, h, STONE, f"280/bow/{f}/{j}")
    # Rear: lower rooms in the yard and two copper-clad oriels.
    m.prism([(-11.3, -12.6), (-5.5, -12.6), (-5.5, -9.5), (-11.3, -9.5)], -1.6, 2.05, REAR, cap=ROOF)
    m.prism([(-5.5, -12.4), (-2.8, -12.4), (-2.8, -9.5), (-5.5, -9.5)], -1.6, 5.4, REAR, cap=ROOF)
    for j, (x0, x1) in enumerate(((-10.7, -6.7), (-5.4, -3.1))):
        ring = [(x0, -9.5), (x0+.55, -10.45), (x1-.55, -10.45), (x1, -9.5)]
        m.prism(ring, 5.5, 8.9, metal("577b6e"), cap="5b6865", bottom=True)
        for k, (a, b) in enumerate(zip(ring, ring[1:])):
            q = m.wall(a, b)
            win(q, q.length/2, 6.35, q.length*.68, 1.95, metal("6fa08e"), f"280/oriel/{j}/{k}")
    rear_rooms(m.wall((w0, -9.5), (e, -9.5)), (1.2, 3.2, 5.2, 7.3), ((9.8, 1.95), (13.0, 1.9)), STONE, "280/rear")
    rear_rooms(m.wall((w0, -9.5), (-5.5, -9.5)), (1.3, 3.1, 4.9), ((2.9, 1.7),), STONE, "280/first")


def house_282(m):
    e, w0, front, back = -11.4, -19.6, 9.65, -9.4
    side = bow((w0, 2.95), (w0, -2.35), 1.12)
    plan = [(w0, back), (e, back), (e, front), (w0, front), *side]
    m.prism(plan, -1.6, 1.85, BASE, cap=False)
    m.prism(plan, 1.85, 14.0, RED, cap=ROOF)
    party = (1,)
    belt(m, plan, 1.8, .2, .24, STONE, party)
    belt(m, plan, 13.75, .34, .62, STONE, party)
    if m.detail:
        for z in (5.75, 9.25, 12.45):
            belt(m, plan, z, .15, .16, STONE, party)
    walls = m.walls(plan)
    for i, w in enumerate(walls):
        if i in party:
            continue
        if m.detail:
            n = max(1, round(w.length/.76))
            cell = w.length/n/2
            for row in range(3):
                for j in range(n):
                    w.panel(cell*(2*j+.5+row % 2), 12.65+row*.36, cell, .36, "70463b", .035)
        else:
            w.panel(w.length/2, 12.6, w.length, 1.1, "8a4a3c", .05)
    # Avenue front with a round-arched door and curved stone bay.
    w = walls[2]
    for f, (z, h) in enumerate(((6.75, 1.95), (9.55, 2.35))):
        win(w, 1.65, z, .8, h, STONE, f"282/entry/{f}", f == 0)
    for j, s in enumerate((4.65, 6.5)):
        win(w, s, 9.55, 1.08, 2.4, STONE, f"282/2/{j}")
    door(w, 1.65, 2.0, 1.7, 3.35, "343b3f", STONE, True)
    steps(w, 1.65, 2.0, 2.0, 2.9, 2.0, "76564a", count=9, out=.05, base=-.4, rails=.3)
    arc = bow((-14.2, front), (-18.95, front), 1.6)
    m.prism(arc, -1.4, 1.85, BASE, cap=False)
    m.prism(arc, 1.85, 9.0, ashlar("8b5748"), cap=ROOF)
    for z, h, d in ((1.8, .2, .2), (5.75, .3, .2), (8.7, .32, .36)):
        belt(m, arc, z, h, d, STONE, (len(arc)-1,))
    for j in (1, 3, 5):
        q = m.wall(arc[j], arc[j+1])
        for f, (z, h) in enumerate(((.4, .95), (2.45, 2.95), (6.5, 2.0))):
            win(q, q.length/2, z, q.length-.12, h, STONE, f"282/bow/{f}/{j}")
    balustrade(m, arc, 9.02)
    # Gloucester Street: paired chimney breasts frame the long curved bay.
    n = m.wall((w0, front), (w0, 2.95))
    s = m.wall((w0, -2.35), (w0, back))
    for name, w, spots in (("n", n, (1.65, 6.15)), ("s", s, (.65, 5.55))):
        for j, x in enumerate(spots):
            slim = .78 if x in (6.15, .65) else 1.0
            win(w, x, .4, slim, .95, STONE, f"282/{name}/base/{j}")
            for f, (z, h) in enumerate(((2.4, 2.8), (6.45, 2.25), (9.65, 2.15))):
                win(w, x, z, slim, h, STONE, f"282/{name}/{f}/{j}", f == 1 and slim < 1)
    for j in (1, 3, 5):
        q = m.wall(side[j], side[j+1])
        for f, (z, h) in enumerate(((.4, .95), (2.4, 2.8), (6.45, 2.25), (9.65, 2.15))):
            if j == 3 and f == 3:
                q.panel(q.length/2, 10.0, 1.05, 1.15, "6f4438", .06)
                continue
            win(q, q.length/2, z, q.length-.1, h, STONE, f"282/side/{f}/{j}")
    for y in (5.05, -4.95):
        m.box(w0+.02, y, -1.6, 1.35, 2.15, 3.45, BASE, bottom=False)
        m.box(w0+.02, y, 1.85, 1.3, 2.1, 10.6, RED, bottom=False)
        chimney(m, w0+.02, y, 12.45, 1.12, 1.95, 5.5, RED, 4)
        if m.detail:
            q = m.wall((w0-.54, y+.97), (w0-.54, y-.97))
            for j in range(3):
                q.panel(.97+(j-1)*.55, 13.1, .13, 4.3, "854033", .02)
    # The balcony line, interrupted by the two stacks.
    lip = 14.08
    balustrade(m, [(e-.3, front-.05), (w0+.05, front-.05), (w0+.05, 6.1)], lip)
    balustrade(m, [(w0+.05, 4.0), *[(x+.06, y) for x, y in side], (w0+.05, -3.9)], lip)
    balustrade(m, [(w0+.05, -6.0), (w0+.05, back+.05), (e-.2, back+.05)], lip)
    for x, y in ((w0+.05, front-.05), (w0+.05, back+.05)):
        m.column(x, y, lip, .27, 1.15, "7b5749", 8)
        m.ellipsoid(x, y, lip+1.1, .27, .27, .33, "7b5749", 8, 4)
    # Set-back siding attic with a faceted end over the bay.
    attic = [(-18.85, -7.3), (e, -7.3), (e, 7.65), (-18.85, 7.65), (-18.85, 2.0), (-19.5, 1.3), (-19.5, -1.35), (-18.85, -2.1)]
    m.prism(attic, 14.0, 17.05, SIDING, cap=ROOF)
    m.edge(attic, 17.05, .08, "8c857c", 4)
    for i, spots in ((2, (2, 5.4)), (3, (4.5,)), (4, (.48,)), (5, (.7, 1.95)), (6, (.48,)), (0, (1.7, 4.1, 6.4))):
        w = m.walls(attic)[i]
        for j, x in enumerate(spots):
            win(w, x, 14.95, .72, 1.4, "837a71", f"282/attic/{i}/{j}")
    # Painted wood oriel, wide first-floor window and escape at the rear.
    m.box(-15.0, back-.5, 5.3, 6.6, 1.05, 3.85, "9a9890")
    m.box(-15.0, back-.52, 9.12, 6.9, 1.3, .2, "aeb0a8")
    w = m.wall((-18.3, back-1.03), (-11.7, back-1.03))
    for j, x in enumerate((1.75, 2.65, 3.55, 5.6)):
        win(w, x, 6.35, .68, 2.0, "aeaca3", f"282/oriel/{j}")
    w = walls[0]
    for j, x in enumerate((2.05, 3.0, 3.95)):
        win(w, x, 2.6, .85, 2.3, "857669", f"282/rear/0/{j}")
    win(w, 6.75, 2.4, .95, 2.2, STONE, "282/rear/0/3")
    for j, x in enumerate((2.4, 5.9)):
        win(w, x, 10.0, 1.25 if j == 0 else .85, 2.0, STONE, f"282/rear/2/{j}")
        win(w, x, .3, 1, 1, STONE, f"282/rear/base/{j}")
    balcony(w, 4.1, 9.35, 8.0, 1.35)
    balcony(s, 3.7, 9.35, 6.5, 1.35)
    balcony(s, 3.7, 5.95, 6.5, 1.35)


def roof(m):
    # Party walls and piers divide the row at its historic house lines.
    for x, y0, y1, z, top in ((-11.4, 7.7, 9.55, 14, 17.0), (-11.4, -9.4, -7.4, 14, 16.4),
                              (-2.8, -9.2, 8.7, 16, 17.25), (4.9, -9.6, 8.9, 16, 17.35), (12.2, -9.6, 6.9, 16, 16.85)):
        m.box(x, (y0+y1)/2, z, .32, y1-y0, top-z, REAR, top="a9b0ae", bottom=False)
    for x in (-2.8, 4.9):
        m.box(x, 9.32, 12.4, .52, .72, 5.15, BROWN)
        m.box(x, 9.32, 17.55, .66, .86, .18, BROWN_TRIM)
    for x, y, w, d, h in ((-2.75, 6.4, .72, 1.8, 18.3), (4.95, -5.5, .85, 2.3, 19.6), (12.2, -5.7, .85, 2.3, 20.5),
                          (12.25, 6.3, .8, 1.7, 19.5), (-11.4, -6.2, .7, 1.6, 17.7), (-11.6, 7.2, .7, 1.2, 18.4)):
        chimney(m, x, y, 14, w, d, h-14, RED, 3)
    m.box(-12.2, -.65, 17, 1.4, 2.3, 2.55, "7d8184", bottom=False)
    # Pale timber and membrane roof decks. The L follows the survey.
    left = [(-11.2, -3.45), (-3.05, -3.45), (-3.05, -1.35), (-7.15, -1.35), (-7.15, 4.7), (-11.2, 4.7)]
    right = [(-2.5, -7.35), (4.35, -7.35), (4.35, -2.9), (1.85, -2.9), (1.85, .25), (-2.5, .25)]
    for ring in (left, right):
        m.prism(ring, 16.05, 17.02, "8d8880", cap=DECK)
        if m.detail:
            m.rail([(*p, 17.95) for p in ring], .03, IRON, 3, True)
            for x, y in ring:
                m.beam((x, y, 17.0), (x, y, 17.95), .03, IRON, 3)
    # Front terrace behind 274's towers.
    m.box(15.8, 3.95, 16.7, 6.3, 5.8, .32, DECK, bottom=False)
    # Two glazed roof lights beside the party walls, and one on the deck of 278.
    for x, y, w, d in ((17.55, -.75, 3.0, 3.1), (10.4, -.3, 2.8, 3.1), (3.25, -1.2, 1.9, 2.2)):
        m.box(x, y, 16.2, w, d, .95, WHITE, bottom=False, top=False)
        a, b = rectangle(x, y, w, d), rectangle(x, y, .12, .12)
        m.prism(a, 17.15, 17.75, glass("a5b7bb"), cap=False, roof=b)
        if m.detail:
            for p in a:
                m.beam((*p, 17.17), (x, y, 17.8), .045, WHITE, 3)
            m.edge(a, 17.16, .05, WHITE, 4)
    # Condensers sit in short rows on every roof.
    if m.detail:
        for x, y, z, n in ((-15.8, 1.3, 17.05, 3), (-15.6, .1, 17.05, 2), (-5.6, 3.3, 16.1, 3), (-5.7, .6, 16.1, 3),
                           (.4, 6.2, 16.75, 3), (-.1, 1.6, 16.75, 4), (7.6, 2.9, 16.55, 4), (6.6, -.5, 16.55, 3), (16.8, -3.3, 16.35, 3)):
            for j in range(n):
                m.box(x+j*1.0, y, z, .7, .55, .72, "a7aaa8", bottom=False)
                m.box(x+j*1.0, y, z+.73, .5, .4, .02, "4d5253", bottom=False)
    for x, y, z in ((-12.8, 3.3, 17.05), (1.8, 4.2, 16.75), (10.6, 4.8, 16.55), (14.2, -1.8, 16.35), (18.2, -5, 16.35), (-6.5, 2, 16.1)):
        m.box(x, y, z, 1.1, 1.1, .32, "cfd2cd", bottom=False)


def yard(m):
    # Two-car brick garage on Gloucester Street, a separate survey record.
    m.prism([(-20.32, -22.0), (-12.3, -22.0), (-12.3, -15.8), (-20.32, -15.8)], -1.6, 2.8, RED, cap="7b7974")
    w = m.wall((-20.32, -15.8), (-20.32, -22.0))
    w.box(w.length/2, 2.65, w.length+.1, .35, .22, "4f4a45")
    for s in (1.75, 4.45):
        w.panel(s, -.4, 2.35, 2.55, "4d3022", .05)
        if m.detail:
            for j in range(1, 4):
                w.panel(s, -.4+j*.62, 2.35, .06, "2f1e16", .08)
    if not m.detail:
        return
    # Front garden plots, low iron rails and clipped shrubs between the stoops.
    for x0, x1 in ((12.4, 15.4), (5.1, 8.2), (-2.4, 1.4), (-10.7, -5.7), (-19.8, -14.6)):
        y0, y1 = 9.5, 15.2
        m.box((x0+x1)/2, (y0+y1)/2, -.5, x1-x0, y1-y0, .68, "5e5148", top="5b6b42", bottom=False)
        path = [(x0, y0+.1), (x1, y0+.1), (x1, y1), (x0, y1)]
        rail = [path[1], path[2], path[3], path[0]]
        for z in (.45, .95):
            m.rail([(*p, z) for p in rail], .025, IRON, 3)
        for a, b in zip(rail, rail[1:]):
            q = m.wall(a, b)
            n = round(q.length/.62)
            for j in range(n):
                m.beam(q.pt(q.length*j/n, .15), q.pt(q.length*j/n, 1.05), .018, IRON, 3)
        for j in range(4):
            m.ellipsoid(x0+.5+(x1-x0-1)*j/3, y1-.55, .1, .48, .4, .45, ("5f7f49", "6d8950")[j % 2], 7, 4)


def build(m):
    twin(m, 19.4, 12.2, [(16.75, 9.4), (15.83, 11.18), (13.61, 11.18), (12.52, 9.4)],
         [(12.58, -9.72), (13.31, -11.28), (15.94, -11.28), (16.78, -9.72)], (16.85, 19.38), 16.3, "274")
    twin(m, 12.2, 4.9, [(9.47, 9.4), (8.49, 11.2), (6.29, 11.2), (5.24, 9.4)],
         [(5.27, -9.72), (6.0, -11.22), (8.63, -11.22), (9.44, -9.72)], (9.55, 12.1), 16.5, "276")
    house_278(m)
    house_280(m)
    house_282(m)
    w = m.wall((12.1, 9.4), (9.5, 9.4))
    for z in (6.5, 10.15, 13.45):
        balcony(w, w.length/2, z, 3.5, 1.0)
    roof(m)
    yard(m)
