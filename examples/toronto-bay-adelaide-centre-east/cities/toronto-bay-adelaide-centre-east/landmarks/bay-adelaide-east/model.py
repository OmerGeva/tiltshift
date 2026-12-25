"""Bay Adelaide Centre East and its Yonge Street podium, Toronto."""
from art import ashlar, clear_glass, glass, metal, rectangle, turf, warm

W, D = 45.3, 52.9                 # tower plan, City massing
FIRST, STOREY, FLOORS = 10.5, 4.0, 42
CROWN = FIRST + STOREY*FLOORS     # last office floor, below the open screen
TOP = 185.8                       # City massing, overall
# Unsurveyed steps, stacked from the published 4 m floor height and storey counts.
DECK = CROWN+4.5                  # white roof, about a plant storey over the offices
RAISED = DECK+1.8
TERRACE = 8.5+4*STOREY            # double-height shops and four office floors
GREEN = TERRACE+STOREY+.4         # seventh storey and its roof edge
PLANT = GREEN+3.6
OUTLINE = [(-22.65, -26.45), (70.1, -26.45), (70.1, 2), (22.65, 2), (22.65, 26.45), (-22.65, 26.45)]

PLACE = dict(name="Bay Adelaide Centre East", at=[-79.379514, 43.65053], angle=16.89,
             group="attraction", view=[14, -4, 84, 17.0, 58, -84], detail=60,
             replace=[OUTLINE],
             lot=dict(ground=[(-TERRACE, -27.5), (71.1, -27.5), (71.1, 2.4), (TERRACE, 2.4),
                              (TERRACE, 27.5), (-TERRACE, 27.5)], surface="plaza"))

PANE = glass("9db5bd")
SPANDREL = glass("b9cbd0")
PODIUM = glass("8ba5a4")
LINE = metal("dce4e7")
MULLION = metal("a3b5bb")
FRAME = metal("cbd5d8")
SCREEN = clear_glass("b9dbe6")
WHITE = "e9ebe8"
ROOF = "d3d1c9"
STONE = ashlar("c9c4b9")
MARBLE = ashlar("e4ded2")
WOOD = metal("94704f")
DARK = metal("4b555b")
ROOMS = [warm("e8d3a6"), warm("d9d8c6"), warm("efc98d")]


def room(face, floor, bay):
    """The same scattered offices at both scales, in short runs."""
    k = (floor*7919 + bay*104729 + face*1299709) ^ (floor*bay*193 + face*31)
    return (k*2654435761 >> 9) % 100


def skin(m, ring, z, storey, floors, tint, faces, salt=0, share=7):
    """Flush curtain wall: pale slab lines, 1.5 m modules, a few lit offices."""
    m.prism(ring, z, z+storey*floors, tint, cap=False)
    for j, wall in enumerate(m.walls(ring)):
        if j not in faces:
            continue
        n = max(1, round(wall.length/3))
        bay = wall.length/n
        for f in range(floors):
            base = z+f*storey
            wall.panel(wall.length/2, base+.02, wall.length, .3, LINE, .11)
            if m.detail:
                wall.panel(wall.length/2, base+.32, wall.length, .72, SPANDREL, .04)
            for i in range(n):
                k = room(j+salt, f, i)
                if k < share:
                    wall.panel((i+.5)*bay, base+1.08, bay-.2, storey-1.18, ROOMS[k % 3], .05)
        if m.detail:
            for i in range(1, 2*n):
                wall.panel(i*bay/2, z, .1, storey*floors, MULLION, .08)


def lobby(m):
    # Tall recessed glass room below the office floors, columns at the edge.
    m.box(0, 0, 0, W, D, .12, STONE, bottom=False)
    m.box(0, 0, .12, 25, 30, 9.68, MARBLE, top=False, bottom=False)
    for j, wall in enumerate(m.walls(rectangle(0, 0, 25, 30))):
        if j != 1:                     # marble and walnut bays, separately lit
            for i in range(4):
                wall.panel(wall.length*(i+.5)/4, .6, wall.length/4-1.3, 8.2, ROOMS[(i+j) % 3], .06)
    ring = rectangle(0, 0, W-7, D-7)
    m.prism(ring, .12, FIRST-.7, SCREEN, cap=False)
    m.quad(*[(*p, FIRST-.7) for p in rectangle(0, 0, W, D)[::-1]], WOOD)
    m.prism(rectangle(0, 0, W, D), FIRST-.7, FIRST, DARK, cap=False)
    for x in (-20.7, -7, 7, 20.7):
        for y in (-24.4, 24.4):
            m.box(x, y, .12, 1.4, 1.4, FIRST-.82, STONE, top=False, bottom=False)
    for y in (-12.2, 0, 12.2):
        m.column(-20.7, y, .12, .7, FIRST-.82, DARK, 12 if m.detail else 6, cap=False)
    for j, wall in enumerate(m.walls(ring)):
        if j == 1:
            continue
        if m.detail:
            for i in range(1, 13):
                wall.panel(wall.length*i/13, .12, .12, FIRST-.82, FRAME, .06)
            wall.box(wall.length/2, 4, wall.length-2, 1.5, .22, metal("5b4f43"), .8)
            for t in (-2.2, 0, 2.2):       # entrance doors
                wall.panel(wall.length/2+t, .15, 1.7, 2.8, DARK, .1)
        for t in (.25, .75):
            m.light(*wall.xy(wall.length*t, 1.8), 4, 9, "ffd9a0")


def crown(m):
    ring = rectangle(0, 0, W, D)
    m.cap(ring, CROWN, "aeb7b9")           # perimeter maintenance well
    m.box(0, 0, CROWN, 36.4, 44, DECK-CROWN, "c4cccd", top=WHITE, bottom=False)
    m.box(0, 0, DECK, 23.2, 24.8, RAISED-DECK, "c2c9ca", top="f0f1ee", bottom=False)
    for wall in m.walls(ring):
        m.quad(wall.pt(0, CROWN), wall.pt(wall.length, CROWN), wall.pt(wall.length, TOP),
               wall.pt(0, TOP), SCREEN)
        s = wall.length/2
        wall.box(s, TOP-.38, wall.length, .3, .38, FRAME, -.1)
        for z in (CROWN+.02, CROWN+3.6):
            wall.box(s, z, wall.length, .22, .3, LINE, 0)
        n = round(wall.length/(3 if m.detail else 15))
        for i in range(n+1):
            t = min(max(wall.length*i/n, .15), wall.length-.15)
            wall.box(t, CROWN, .2, .3, TOP-CROWN-.38, FRAME, -.1)
            if 5 < t < wall.length-5:
                # Outriggers from the roof edge carry the glass screen.
                wall.box(t, DECK-.45, .22, 4.3, .25, FRAME, -2.2)
    # Sunken equipment slots on each side of the raised roof.
    for x in (-9.9, 10):
        m.box(x, 0, RAISED, 2.4, 22.6, .06, "a1aaac", bottom=False)
    if m.detail:
        for i in range(7):
            m.box(-10.2, -8.4+i*2.8, RAISED+.06, 2, .35, .2, WHITE, bottom=False)
        for x, y in ((-15, 18), (15, 18), (-15, -18), (15, -18), (0, 18), (0, -18)):
            m.box(x, y, DECK, .5, .5, .35, "a9b0b0", bottom=False)
        m.box(6, 9, RAISED, 1.4, 1.4, .3, "bcc3c4", bottom=False)
    # Window-washing carriage, parked low in the east well.
    m.box(20.4, 15, CROWN, 1.7, 3.6, 5.6, metal("a9b2b5"), bottom=False)
    # Blank tenant panel, east face. No lettering.
    m.wall((W/2, -D/2), (W/2, D/2)).box(8.3, 181.7, 12.4, .25, 2.3, metal("5d7480"), .3)


def podium(m):
    x0, x1, y0, y1 = 22.75, 70.1, -26.45, 2.
    # Recessed shops below the cantilevered office floors.
    m.box(46.4, -12.25, 0, 47.4, 28.4, .12, STONE, bottom=False)
    shop = [(x0, -23.5), (67.2, -23.5), (67.2, y1), (x0, y1)]
    m.prism(shop, .12, 8.1, glass("71868c"), cap=False)
    for j, wall in enumerate(m.walls(shop)[:2]):
        n = 10 if j == 0 else 6
        for i in range(n):
            s = wall.length*(i+.5)/n
            wall.panel(s, .5, wall.length/n-.45, 3.5, ROOMS[(i+j) % 3] if i % 3 != 1 else DARK, .06)
            if m.detail:
                wall.panel(wall.length*i/n+.1, .12, .2, 7.9, FRAME, .1)
        wall.box(wall.length/2, 4.35, wall.length, .5, .7, metal("77878e"), .1)
        m.light(*wall.xy(wall.length/2, 1.3), 3.6, 10, "ffd9a0")
    for x in (32, 44.5, 57, 68.8):
        m.box(x, -25.2, .12, .8, .8, 8, STONE, top=False, bottom=False)
    for y in (-13, -1):
        m.box(68.8, y, .12, .8, .8, 8, STONE, top=False, bottom=False)

    body = [(25.7, y0), (x1, y0), (x1, y1), (25.7, y1)]
    m.quad(*[(*p, 8.1) for p in body[::-1]], WOOD)
    m.prism(body, 8.1, 8.5, DARK, cap=False)
    skin(m, body, 8.5, STOREY, 4, PODIUM, (0, 1, 2), 7, 16)
    m.cap(body, TERRACE, "b9b8b0")
    # Dark joint where the lower building meets the tower.
    m.box(24.2, -10.75, 8.1, 3., 25.5, TERRACE-8.1, glass("4c626c"), top="b9b8b0")
    for wall in m.walls(body)[:3]:
        wall.box(wall.length/2, TERRACE, wall.length, .5, .35, WHITE, -.25)
        m.quad(wall.pt(0, TERRACE+.35, -.4), wall.pt(wall.length, TERRACE+.35, -.4),
               wall.pt(wall.length, TERRACE+1.2, -.4), wall.pt(0, TERRACE+1.2, -.4), SCREEN)

    # The set-back top floor leaves an L-shaped terrace at the corner.
    pavilion = [(x0, -23.5), (58.7, -23.5), (58.7, -9), (67.2, -9), (67.2, 1.7), (x0, 1.7)]
    m.prism(pavilion, TERRACE, GREEN-.5, PODIUM, cap=False)
    m.prism(pavilion, GREEN-.5, GREEN, WHITE, cap=ROOF)
    for j, wall in enumerate(m.walls(pavilion)[:5]):
        n = max(2, round(wall.length/3))
        for i in range(n):
            if room(j+20, 1, i) < 20:
                wall.panel(wall.length*(i+.5)/n, TERRACE+.2, wall.length/n-.2, 3.3, ROOMS[i % 3], .05)
            if m.detail:
                wall.panel(wall.length*i/n+.06, TERRACE, .12, 4, FRAME, .08)
    m.quad(*[(*p, GREEN+.08) for p in rectangle(40, -18.1, 33.2, 7.7)], turf("71864f"))
    # Raised plant enclosure, north, with a glass roof tucked against it.
    plant = [(42.2, -13.9), (55.9, -13.9), (55.9, -5.6), (60.3, -5.6), (60.3, 1.4), (28, 1.4),
             (28, -5.6), (42.2, -5.6)]
    m.prism(plant, GREEN, PLANT, metal("bdc2bf"), cap=ROOF)
    m.box(35, -9.75, GREEN, 13.6, 8, .5, WHITE, top=glass("86aeb4"), bottom=False)
    if m.detail:
        for i in range(1, 7):
            m.box(28.2+i*13.6/7, -9.75, GREEN+.5, .1, 8, .06, FRAME, bottom=False)
        for i in range(1, 4):
            m.box(35, -13.75+i*2, GREEN+.5, 13.6, .1, .06, FRAME, bottom=False)
        for i in range(8):                 # terrace tables and planters
            m.column(30+i*4.8, -24.7, TERRACE, .5, .75, WHITE, 8)
        for y in (-20, -16, -12):
            m.box(63, y, TERRACE, 4.4, 1.1, .7, "8f8d84", top=turf("7c8c55"), bottom=False)
        for x in (33, 47, 54):
            m.box(x, -1.8, PLANT, 1.5, 1.5, .6, "aeb3b1", bottom=False)


def build(m):
    lobby(m)
    skin(m, rectangle(0, 0, W, D), FIRST, STOREY, FLOORS, PANE, (0, 1, 2, 3))
    crown(m)
    podium(m)
