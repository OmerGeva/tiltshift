"""22 Myrtle Street, a small brick row house on Beacon Hill, Boston.

The outline is the city survey's. Roof heights and the roof deck layout come
from 2021 USGS lidar. Window, door and trim positions are estimates.
"""
from art import brick, ashlar, glass, warm, metal, lit, edges
from details import shrub

# City survey outline, counterclockwise, metres from PLACE["at"]. The street
# front (north) is wider than the rear, which leaves a slot on each side.
RING = [(-3.98, 1.40), (-3.34, 1.40), (-3.14, -3.68), (3.38, -3.48),
        (3.18, 1.48), (4.06, 1.48), (3.98, 3.28), (-4.14, 3.32)]
PLACE = dict(name="22 Myrtle Street", at=[-71.0653554, 42.3592683], angle=0,
             group="building", view=[0, 1.6, 7, 20.75, 26, 214], detail=60,
             replace=[[0, -.2, 5.6, 5.8]])

ROOF = 10.9          # lidar
WALL = brick("b4705b")
SIDE = brick("ad705d")
STONE = ashlar("d8c8b2")
TRIM = "e9e2d4"
DARK = glass("35454f")
CORNICE = metal("4a4f4d")
MEMBRANE = "a9adab"
DECK = "cbc3b5"
CEDAR = "c08a72"
IRON = metal("2f3536")


def opening(w, s, z, width, h, lamp=False):
    """A flat-arched sash. Pane, sill and lintel stay in the overview."""
    pane = warm("ffc983") if lamp else DARK
    w.panel(s, z-.17, width+.34, .17, STONE, .06)
    w.panel(s, z+h, width+.34, .24, STONE, .06)
    if not w.model.detail:
        w.panel(s, z, width, h, pane, .06)
        return
    w.panel(s, z, width, h, TRIM, .05)
    w.panel(s, z+.07, width-.14, h-.14, pane, .09)
    w.panel(s, z+h*.5-.04, width-.14, .08, TRIM, .13)
    for k in (.27, .77):
        w.panel(s, z+h*k-.02, width-.14, .04, TRIM, .13)
    w.panel(s, z+.07, .045, h-.14, TRIM, .125)
    w.box(s, z-.17, width+.34, .2, .14, STONE, .06)


def door(w, s, width, paint):
    w.panel(s, -.3, width+.36, 3.02, STONE, .05)
    w.panel(s, .2, width, 2.02, paint, .09)
    w.panel(s, 2.28, width, .3, warm("ffd59a") if width > .95 else DARK, .09)
    w.box(s, -.4, width+.3, .6, .58, STONE, .25)
    if w.model.detail:
        for z in (.36, 1.2):
            for d in (-.22, .22):
                w.panel(s+d*width, z, width*.32, .7 if z < 1 else .84, "26373a", .115)
        w.box(s+width*.36, 1.12, .06, .08, .07, metal("c9a75f"), .13)


def front(m):
    # Runs east to west, so s = 0 is the corner beside number 20.
    w = m.wall(RING[6], RING[7])
    w.box(w.length/2, -.6, w.length+.02, .1, 1.0, STONE, .02)
    door(w, 1.15, 1.0, "2d4442")
    door(w, 7.1, .9, "2d4442")
    for i, s in enumerate((3.2, 5.1)):
        opening(w, s, .98, 1.0, 1.66, i == 1)
    for row, (z, h) in enumerate(((4.35, 1.8), (7.75, 1.62))):
        for bay, s in enumerate((1.4, 4.06, 6.72)):
            opening(w, s, z, 1.02, h, (row, bay) in ((0, 0), (1, 2)))
    w.box(w.length/2, 3.52, w.length, .12, .16, STONE, .04)
    # Cornice, with its top level with the roof.
    w.box(w.length/2, 10.18, w.length+.06, .16, .3, CORNICE, .06)
    w.box(w.length/2, 10.48, w.length+.16, .46, .42, CORNICE, .16, top=CORNICE)
    if m.detail:
        for i in range(12):
            w.box(.34+i*(w.length-.68)/11, 10.22, .15, .2, .26, CORNICE, .23)
        x = w.length-.14
        w.box(x, .1, .09, .09, 10.1, IRON, .1)


def rear(m):
    w = m.wall(RING[2], RING[3])
    for row, z in enumerate((4.9, 7.95)):
        for bay, s in enumerate((1.75, 4.75)):
            opening(w, s, z, .95, 1.5, (row, bay) == (1, 0))
    w.box(w.length/2, ROOF-.06, w.length, .24, .16, "e4dfd5", -.1)


def rail(m, path, z, h):
    m.rail([(*p, z+h) for p in path], .035, IRON, 4)
    if m.detail:
        m.rail([(*p, z+.12) for p in path], .02, IRON, 4)
        for (x, y), (u, v) in zip(path, path[1:]):
            n = max(1, round(((u-x)**2+(v-y)**2)**.5/.32))
            for i in range(n+1):
                t = i/n
                p = x+(u-x)*t, y+(v-y)*t
                m.beam((*p, z), (*p, z+h), .016, IRON, 4)


def roof(m):
    m.box(-.5, -1.25, ROOF, 4.6, 4.15, .1, DECK, bottom=False)
    z = ROOF+.1
    # Cedar-coloured seating wraps the deck on the north and west.
    m.box(-1.05, .6, z, 3.5, .42, .82, CEDAR, bottom=False)
    m.box(-2.5, -1.3, z, .6, 3.38, .8, CEDAR, bottom=False)
    m.box(-1.3, -.75, z, .95, 1.0, .42, "81664f", bottom=False)
    # Chimney on the west wall. Lidar puts its top 1.7 m above the roof.
    m.box(-3.0, -1.15, ROOF, .42, 1.55, 1.58, SIDE, top=False, bottom=False)
    m.box(-3.0, -1.15, ROOF+1.58, .52, 1.65, .12, STONE)
    # Roof hatch with a dark glazed top.
    m.box(2.7, -1.05, ROOF, .95, 2.2, 1.36, metal("878f92"), top=metal("a0a8aa"), bottom=False)
    m.box(2.7, -1.05, ROOF+1.36, .68, 1.15, .06, DARK, bottom=False)
    rail(m, [(.85, .78), (1.75, .78), (1.75, -3.22), (-2.1, -3.22)], z, .95)
    shrub(m, 1.25, 1.12, ROOF+.42, .32, "56784a", 7 if m.detail else 5)
    shrub(m, 1.35, -2.75, z+.45, .38, "4e7347", 7 if m.detail else 5)
    if m.detail:
        for y in (1.12, -2.75):
            m.column(1.25 if y > 0 else 1.35, y, ROOF, .19, .4, "8d5b45", 8, .24)
        for i in range(1, 12):
            m.box(-.05, -3.3+i*.32, z+.004, 3.65, .025, .012, "aaa194", bottom=False) \
                if i < 6 else m.box(.45, -3.3+i*.32, z+.004, 2.5, .025, .012, "aaa194", bottom=False)


def build(m):
    for i, (a, b) in enumerate(edges(RING)):
        m.quad((*a, -.8), (*b, -.8), (*b, ROOF), (*a, ROOF), WALL if i in (2, 6) else SIDE)
    m.cap(RING, ROOF, MEMBRANE)
    front(m)
    rear(m)
    roof(m)
