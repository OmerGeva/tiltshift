"""A reskinned glass slab over a long glazed block raised toward Seventh Avenue."""
from art import clear_glass, curtain, leaf, metal, rectangle, warm, washed
from architecture import arcade, facade

# Local +X faces Seventh Avenue and +Y runs toward 33rd Street.
PLACE = dict(name="Penn 2", at=[-73.992183, 40.749978], angle=-29.032,
             group="tower", order=166, detail=84, view=[10, 0, 48, 17.15, 52.0, -28],
             anchor=[0, 0, 132.4], replace=[[-0.54, 0.09, 9, 9], [35.7, 0.14, 9, 9]])

DECK = 121.0


def build(m):
    white = metal("dfe3e2")
    silver = metal("b4c1c7")
    dark = metal("46535f")
    glass = curtain("759cb4")
    lit = washed("ffe6bd")

    # Office slab, with the plant floors showing as a band of white piers.
    plan = rectangle(0, 0, 42.3, 107.5)
    arcade(m, plan, 11, "c9c9c3", warm("56707c"), bay=6.2, margin=.12)
    facade(m, plan, 11, 40, glass, silver, bay=3.1, pier=.16, floors=7, belt=.34, cap=False)
    facade(m, plan, 40, 48.5, metal("56626c"), white, bay=3.1, pier=1.05, cap=False)
    facade(m, plan, 48.5, DECK, glass, silver, bay=3.1, pier=.16, floors=18, belt=.34,
           cap="a9aca6")
    # Narrow dark loggias notch each corner of the glass.
    for x in (-19.9, 19.9):
        for y in (-52.5, 52.5):
            m.box(x, y, 48.5, 2.8, 2.8, DECK-48.5, dark, top=False, bottom=False)

    # The open colonnade around the roof garden.
    for w in m.walls(plan):
        n = round(w.length/5.3)
        for i in range(n+1):
            s = .45+(w.length-.9)*i/n
            w.box(s, DECK, .9, .9, 10, white, -.45)
        w.box(w.length/2, DECK+9.3, w.length, 1.1, 1.4, white, -.5)
        w.panel(w.length/2, DECK, w.length, .5, lit, .06)
    m.box(-.2, 1, DECK, 12.8, 48.5, 11, metal("77838b"), top="969c9b", bottom=False)
    for y in (-39, -29, 34, 44):
        m.box(-8, y, DECK, 12, 7, .5, leaf("66854f"), bottom=False)
        if m.detail:
            for x in (-11, -5):
                m.tree(x, y, DECK+.5, 3.4)
    m.box(12, -36, DECK, 9, 17, 3.6, warm("7d929b"), top="d5d6d0", bottom=False)

    # The block over the sidewalk: four glass floors and a planted terrace.
    front = rectangle(29.1, 0, 15.9, 131)
    m.prism(front, 11, 27, curtain("8fb2bd"), cap="d8d5ca", bottom=True)
    for i, w in enumerate(m.walls(front)):
        if i == 3:  # the back face sits against the tower
            continue
        for z in (11, 15, 19, 23):
            w.panel(w.length/2, z, w.length, .48, white, .16)
        w.panel(w.length/2, 26.2, w.length, .8, white, .24)
        w.panel(w.length/2, 11.5, w.length, .22, lit, .12)
        n = round(w.length/8.2)
        for j in range(n+1):
            s = .2+(w.length-.4)*j/n
            w.panel(s, 11, .4, 15.2, white, .2)
        if m.detail:
            # Exposed steel bracing behind the glass.
            for j in range(n):
                a, b = w.length*j/n, w.length*(j+1)/n
                low, high = (15, 23) if j % 2 else (23, 15)
                m.beam(w.pt(a, low, .22), w.pt(b, high, .22), .17, "d5dcdd", 4)
        w.panel(w.length/2, 27, w.length, 1.15, clear_glass("b9d8dc"), -.15)

    # Paired raking columns carry the outer edge above the pavement.
    for y in (-60, -36, -12, 12, 36, 60):
        for dy in (-7, 7):
            m.beam((31.5, y, -3), (35.8, y+dy, 11), .62, white, 6, .46)

    # Terrace planting and two small pavilions.
    for y in (-58, -43, -24, -7, 10, 27, 46, 59):
        m.box(33, y, 27, 6.4, 8.4, .65, leaf("668a4c"), bottom=False)
        if m.detail:
            for dy in (-2.3, 2.3):
                m.tree(33.2, y+dy, 27.6, 4.2)
    for y in (-33, 36):
        m.box(25.2, y, 27, 7, 14, 4.2, warm("75919a"), top="dcddd8", bottom=False)

    # Glass station entrance below the middle of the block.
    m.quad((21.2, -11, 9.6), (36.4, -11, 6.4), (36.4, 11, 6.4), (21.2, 11, 9.6),
           clear_glass("a9cfdb"))
    if m.detail:
        for y in (-11, -3.7, 3.7, 11):
            m.beam((21.2, y, 9.6), (36.4, y, 6.4), .16, white, 4)
    for y in (-10.6, 10.6):
        m.box(35.8, y, -3, .4, .4, 9.5, white)
    m.box(21.4, 0, -3, .3, 20, 10, warm("5b7b87"), top=False, bottom=False)
