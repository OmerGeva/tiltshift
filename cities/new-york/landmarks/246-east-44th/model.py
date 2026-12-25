"""246 East 44th Street, four homes above a restaurant on one narrow lot."""
from art import brick, glass, metal, warm, window

PLACE = dict(name="246 East 44th Street", at=[-73.9718166, 40.7511485],
             angle=-28.8, group="building", view=[0, 4, 7.6, 20.7, 51, 200],
             anchor=[0, 0, 20], replace=[[0, 0, 4, 8]])

# Surveyed plan and roof. Everything inside the outline is interpretive.
W, E, S, N = -3.5, 3.49, -11.54, 11.48
ROOF = 17.61
RIM = ROOF + .75
SHOP = 4.25
FLOOR = (ROOF - .3 - SHOP) / 4

BRICK = brick("946253")
PARTY = brick("80594d")
STONE = "d0c6b3"
TRIM = metal("302f30")
DECK = "85878a"
PANE = glass("46545d")
LIT = window("82796d")
HOMES = {(0, 2), (2, 0), (2, 1)}  # occupied rooms, floor then bay from the east


def upper(m, wall):
    for floor in range(4):
        z = SHOP + floor * FLOOR + .8
        for bay in range(3):
            s = wall.length * (bay + .5) / 3
            on = (floor, bay) in HOMES
            if m.detail:
                wall.panel(s, z-.05, 1.36, 1.98, TRIM, .03)
                wall.box(s, z-.19, 1.62, .2, .15, STONE, .08)
                wall.box(s, z+1.93, 1.62, .14, .24, STONE, .05)
            wall.panel(s, z, 1.24, 1.88, LIT if on else PANE, .06)
            if m.detail:
                wall.panel(s, z+.92, 1.24, .07, TRIM, .09)


def shop(m, wall):
    n = wall.length
    wall.panel(n/2, 0, n, SHOP-.45, TRIM, .04)
    # Restaurant glazing, with the door to the homes at the west end.
    for s, w, paint in ((1.25, 1.6, warm("c89560")), (3.0, 1.6, PANE),
                        (4.55, 1.1, warm("b98a5c")), (6.15, 1.0, PANE)):
        low = .1 if w < 1.5 else .6
        wall.panel(s, low, w, 2.95-low, paint, .09)
        if m.detail:
            wall.panel(s, 2.35, w, .07, TRIM, .13)
    wall.box(n/2, SHOP-.45, n, .32, .45, STONE, .1)
    # A plain canvas slope over the restaurant only.
    a, b = .3, 5.25
    top, lip = 3.7, 3.02
    p, q = wall.pt(a, top, .1), wall.pt(b, top, .1)
    r, t = wall.pt(b, lip, 1.05), wall.pt(a, lip, 1.05)
    red = "7c3034"
    m.quad(t, r, q, p, red)
    m.quad(p, q, r, t, "54272a")
    if m.detail:
        wall.panel((a+b)/2, lip-.24, b-a, .24, red, 1.05)
        for s in (.33, 5.35):
            wall.box(s, 0, .16, .16, SHOP-.45, STONE, .1)
        m.light(*wall.xy(3, .9), 2.8, 3.6, "ffc585")


def roof(m):
    # Low parapets surround one membrane roof. The street coping is pale.
    t = .28
    y, d = (S+N)/2, N-S
    m.box(W+t/2, y, ROOF, t, d, .48, PARTY, top="a9a49a", bottom=False)
    m.box(E-t/2, y, ROOF, t, d, .48, PARTY, top="a9a49a", bottom=False)
    m.box((W+E)/2, S+t/2, ROOF, E-W-2*t, t, .48, PARTY,
          top="a9a49a", bottom=False)
    m.box((W+E)/2, N-.2, ROOF, E-W, .4, .75, BRICK, top=STONE, bottom=False)
    # Shallow projecting cornice
    m.box((W+E)/2, N+.14, ROOF-.12, E-W, .5, .42, STONE)
    # Small bulkhead against the west party wall
    m.box(-2.05, -2.1, ROOF, 2.2, 3.1, 2.45, "8b8b88", top="aaa9a4", bottom=False)
    if m.detail:
        m.box(-.92, -2.4, ROOF+.05, .06, .9, 2, TRIM)
        for k in range(1, 8):  # membrane seams
            m.box(0, S+k*2.85, ROOF+.012, E-W-2*t, .055, .012, "74777a", bottom=False)
        m.box(1.5, -7.1, ROOF, 1.25, 1, .85, metal("a2a6a7"), bottom=False)
        m.column(1.5, -7.1, ROOF+.85, .38, .08, TRIM, 10)
        m.column(-1.9, 4.8, ROOF, .13, 1.0, metal("777a7c"), 8)
        m.column(2.1, 2.2, ROOF, .13, .8, metal("777a7c"), 8)


def build(m):
    ring = [(W, S), (E, S), (E, N), (W, N)]
    south, east, north, west = m.walls(ring)
    for wall, paint in ((south, PARTY), (east, PARTY), (north, BRICK), (west, PARTY)):
        m.quad(wall.pt(0, -.5), wall.pt(wall.length, -.5),
               wall.pt(wall.length, ROOF), wall.pt(0, ROOF), paint)
    m.cap(ring, ROOF, DECK)
    shop(m, north)
    upper(m, north)
    roof(m)
