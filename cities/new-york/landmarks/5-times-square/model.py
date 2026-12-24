"""Five Times Square, looking down Seventh Avenue."""
from art import curtain, display, glass, metal, lit

PLACE = dict(name="Five Times Square", at=[-73.98759357, 40.755852], angle=-28.95,
             group="tower", view=[0, 0, 94, 17.36, 43, -132], detail=88,
             anchor=[8, 2, 171.5], replace=[[0, 0, 7, 7]])

# The perimeter of each deck runs counterclockwise. Shared edges expose
# only the difference in height between adjacent decks.
A, B, C = (-15.8, -30.3), (20.3, -30.3), (20.3, 6)
D, E, F = (18.9, 6), (18, -27.6), (-7, -29.5)
G, H, I = (20.3, 28.4), (11, 27), (9.6, -18)
J, K, L = (-6.5, -17.5), (-6.2, -11.8), (-15.8, -11.8)
M, N, O = (10.2, .5), (-5.7, .5), (-4.8, 25)
P, Q, R = (1, 25.8), (1, 29), (-15.8, 29)
S, T = (-15.8, 23.8), (-15.8, -1)
U, V, W, X = (-23, 23.8), (-20.2, -1), (-24.5, 23.8), (-24.5, -1)
DECKS = [
    (106, [A, B, C, D, E, F]),
    (171.5, [F, E, D, G, H, M, I, J]),
    (162.9, [A, F, J, K, L]),
    (167.4, [J, I, M, N, K]),
    (159, [N, M, H, P, O]),
    (159, [L, K, N, O, P, Q, R, S, T]),
    (142.2, [V, T, S, U]),
    (37.5, [X, V, U, W]),
]
steel = metal("c0d0d8")
slate = metal("364857")


def skin(m, a, b, base, top):
    w = m.wall(a, b)
    width = w.length
    mid = width / 2
    blue = "49738c" if top == 171.5 else "53788b" if top == 159 else "456275"
    w.panel(mid, base, width, top-base, curtain(blue), 0)
    w.panel(mid, top-.85, width, .85, steel, .11)
    if top >= 159:
        w.panel(mid, top-.44, width, .22, lit("abddef"), .16)
    if base == 0:
        w.panel(mid, 0, width, 5.6, glass("203949"), .09)
        if m.detail:
            w.row(max(1, round(width/3)), 0, 5.6, .24, steel, out=.15)
    if top > 160:
        w.panel(mid, max(159, base), width, top-max(159, base)-1, metal("607885"), .06)
        if m.detail:
            for i in range(1, int((top-max(159, base)-1)*2)):
                w.panel(mid, top-1-i*.5, width, .16, slate, .12)
    if base > 150 or width < 2:
        return
    if m.detail:
        n = round(width/2.1)
        for i in range(n):
            w.panel(i*width/n+.08, base, .105, min(top-1, 159)-base, slate, .045)
    # Stagger the ends of the ribbed spandrels across the curtain wall.
    for floor in range(38):
        z = 6 + 4.04*floor
        if z < base or z+2 > top-1:
            continue
        if m.detail:
            w.panel(mid, z, width, .34, slate, .07)
        if a == B:
            start = 18 - .52*floor
        elif a == Q:
            start = max(0, 12-.38*floor)
        elif top in (142.2, 162.9):
            start = 0
        else:
            continue
        if m.detail:
            for j in range(3):
                s = start - .15*j
                w.panel((width+s)/2, z+j*.46, width-s, .33, steel, .14)
        else:
            w.panel((width+start)/2, z, width-start, 1.08, steel, .14)


def build(m):
    edges = {(a, b): h for h, ring in DECKS
             for a, b in zip(ring, ring[1:]+ring[:1])}
    for h, ring in DECKS:
        m.cap(ring, h, metal("86959d"))
    for (a, b), h in edges.items():
        low = edges.get((b, a), 0)
        if low < h:
            skin(m, a, b, low, h)

    # Recessed ventilation grilles along the long leg of the crown.
    for y in (-20, -10, 0, 10, 20):
        m.box(14.5, y, 171.5, 5.6, 8, .16, slate, bottom=False)
        if m.detail:
            for j in range(10):
                m.box(14.5, y-3.6+j*.8, 171.66, 5.4, .3, .13, steel, bottom=False)
    # Thin raised return around the north mechanical deck.
    for a, b in [(N, M), (O, N), (P, O)]:
        w = m.wall(a, b)
        w.box(w.length/2, 159, w.length, .76, 12.5, metal("688292"))
    for x in (-1, 5):
        m.box(x, 12, 159, 5, 15, 3.6, slate)
        for y in (7, 12, 17):
            m.column(x, y, 162.6, 2, .55, steel, 12)
            m.column(x, y, 163.15, 1.65, .15, slate, 12)
    # Blank displays and aluminum trim above the glazed street frontage.
    for a, b, color in [(B, C, "408dcc"), (D, G, "cc546b"),
                        (G, H, "ef9554"), (Q, R, "7969c2"), (A, B, "b74654")]:
        w = m.wall(a, b)
        height = 21 if a in (D, G) else 11
        n = 2 if w.length > 30 else 1
        span = w.length/n
        for i in range(n):
            s = (i+.5)*span
            w.box(s, 5.5, span-.3, .88, height, slate, .52)
            w.panel(s, 6, span-1, height-1, display(color if not i else "41b1ac"), 1.02)
    m.box(21.9, 0, 4.9, 3.4, 13, .52, steel)
    m.box(22, 0, 4.7, 3, 12, .2, lit("ffdb9e"))
    # Projecting sign blade on the edge of the lower slab.
    m.box(21.3, 6, 16, 3.6, 1.55, 91, slate)
    for side in (-1, 1):
        m.box(21.3, 6+side*.83, 18, 2.8, .16, 87, glass("273949"))
        m.box(22.5, 6+side*.96, 18, .23, .16, 87, lit("ff6856"))
        if m.detail:
            for i in range(22):
                m.box(21.3, 6+side*.97, 18+i*4, 3, .18, .22, steel)
