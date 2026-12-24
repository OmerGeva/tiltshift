"""Belo Center for New Media · University of Texas at Austin.

Local axes follow the municipal outline. +X runs along Dean Keeton Street,
-Y faces it, and -X faces Guadalupe Street. Levels are about 4.5 m apart.
"""
from art import brick, clear_glass, glass, metal, rectangle, warm

PLACE = {'name': 'Belo Center for New Media',
 'at': [-97.740775, 30.290169],
 'angle': -4.742,
 'group': 'attraction',
 'order': 79,
 'view': [-2, -8, 9, 18.9, 49, 34],
 'detail': 67,
 'replace': [[-3, 4.6, 3, 3]],
 'anchor': [-2, 4, 30]}

FLOORS = (6.1, 10.55, 15.05, 19.5)
ROOF = 24.1
BUFF = brick("c39670")
STONE = "e2dbcd"
BRONZE = metal("4c4542")
PANEL = metal("5c5250")
WHITE = "e4e2dc"
DARK = glass("34454d")
GREEN = glass("82ab9a")
DEEP = glass("35564f")
STEEL = metal("e3e5e3")


def occupied(i, j, k, share=3):
    """The same scattered rooms stay lit at both levels of detail."""
    return (i*7+j*5+k*11+(i*j+k) % 4) % 10 < share


def shaded(m, w, s, width, z, top, k, *, blades=5, reach=.62):
    """Tall window group in the brick, crossed by dark sunshades."""
    w.panel(s, z, width, top-z, DARK, .06)
    rows = max(1, round((top-z)/4.5))
    rise = (top-z)/rows
    for j in range(rows):
        for i in range(3):
            if occupied(i, j, k, 4):
                w.panel(s+(i-1)*width/3, z+j*rise+.95, width/3-.16, rise-1.2,
                        warm("50636b"), .1)
        if m.detail:
            w.panel(s, z+j*rise+.05, width, .75, glass("2c3b57"), .11)
    for side in (-1, 1):
        w.box(s+side*width/2, z-.1, .2, .5, top-z+.2, BRONZE, .2)
    for j in range(blades+1):
        w.box(s, z+(top-z)*j/blades-.07, width+.7, reach, .14, BRONZE, reach/2)
    if m.detail:
        for i in (-.5, .5):
            w.panel(s+i*width/3, z, .1, top-z, BRONZE, .14)


def punched(m, w, columns, levels, k, width=2.1):
    for i, s in enumerate(columns):
        for j, z in enumerate(levels):
            pane = warm("52656c") if occupied(i, j, k, 2) else DARK
            w.panel(s, z+1.05, width, 2.35, pane, .06)
            if m.detail:
                w.box(s, z+3.4, width+.35, .55, .12, BRONZE, .27)
                w.panel(s, z+1.05, .08, 2.35, BRONZE, .1)
                w.panel(s, z+.9, width+.2, .15, STONE, .1)


def brick_block(m):
    ring = [(-34.5, -5.3), (-13.4, -5.3), (-13.4, 3.55), (39.6, 3.55), (39.6, 23.5), (-34.5, 23.5)]
    m.prism(ring, -3, ROOF, BUFF, WHITE)
    south, _, recess, east, north, west = m.walls(ring)
    for w in m.walls(ring):
        w.box(w.length/2, ROOF-.1, w.length+.36, .44, .9, BRONZE)
    for s, k in ((7.0, 1), (15.7, 2)):
        shaded(m, south, s, 5.7, 11.7, 22.7, k)
    # Guadalupe Street window, divided by four deep vertical blades.
    # The west wall runs from north to south.
    a, b = 6.5, 19.5
    west.panel((a+b)/2, 11.4, b-a, 11.5, DARK, .06)
    for j, z in enumerate((11.4, 15.2, 19.0)):
        for i in range(5):
            if occupied(i, j, 5, 3):
                west.panel(a+(i+.5)*(b-a)/5, z+.75, (b-a)/5-.3, 2.8, warm("50636b"), .1)
        west.panel((a+b)/2, z, b-a, .55, BRONZE, .12)
    for i in range(6):
        west.box(a+i*(b-a)/5, 11.1, .24, 1.05, 12.1, BRONZE, .52)
    west.box((a+b)/2, 23.0, b-a+.24, 1.05, .22, BRONZE, .52)
    # Quieter end and service elevations, partly estimated.
    punched(m, recess, (50.6,), FLOORS, 2)
    punched(m, east, (2.7, 7.6, 12.5, 17.4), FLOORS, 3)
    punched(m, north, [2.6+4.35*i for i in range(9)], FLOORS[1:], 4)
    punched(m, north, (56.0, 60.4, 64.8, 69.2), FLOORS[1:], 6)


def studio(m):
    """The low metal radio studio on the corner, with green glass along Guadalupe."""
    ring = [(-35.05, -24.93), (-31.7, -24.93), (-31.7, -25.63), (-20.8, -25.63),
            (-20.8, -24.93), (-12.25, -24.93), (-12.25, -5.3), (-35.05, -5.3)]
    m.prism(ring, -3, 10.25, PANEL, "8d827e")
    walls = m.walls(ring)
    for i in (0, 1, 2, 3, 4, 5, 7):
        w = walls[i]
        w.box(w.length/2, 10.15, w.length+.1, .3, .45, BRONZE)
    # Same green base continues beneath the brick volume.
    m.box(-34.78, 9.1, -3, .55, 28.8, 13.45, PANEL, top=BRONZE)
    w = m.wall((-35.05, 23.5), (-35.05, -24.93))
    n = 30
    step = w.length/n
    w.panel(w.length/2, .35, w.length, 9.8, DEEP, .05)
    for i in range(n):
        s = (i+.5)*step
        for j, (z, h) in enumerate(((.5, 4.7), (6.1, 3.9))):
            if (i*5+j*3) % 7 < 5:
                pane = warm("82a898") if occupied(i, j, 8, 2) else GREEN
                w.panel(s, z, step-.34, h, pane, .09)
    for i in range(n+1):
        if m.detail or i % 2 == 0:
            w.box(i*step, .2, .13, .36, 10.35, BRONZE, .17)
    # Studio window with thin horizontal sunshades.
    w = walls[2]
    a = w.length
    w.panel(a/2, .5, a-.4, 9.4, DARK, .06)
    for j in range(4):
        for i in range(5):
            if occupied(i, j, 3, 4):
                w.panel(.2+(i+.5)*(a-.4)/5, .75+j*2.35, (a-.4)/5-.2, 1.95, warm("6b7568"), .1)
    for j in range(9 if m.detail else 5):
        w.box(a/2, .5+j*9.4/(8 if m.detail else 4), a+.5, .5, .12, BRONZE, .25)
    if m.detail:
        for i in range(1, 5):
            w.panel(.2+i*(a-.4)/5, .5, .11, 9.4, BRONZE, .13)
        for i, count in ((0, 2), (4, 6)):
            for j in range(1, count):
                walls[i].panel(j*walls[i].length/count, -1, .08, 11.1, BRONZE, .03)
    ribs = 12 if m.detail else 6
    for j in range(ribs+1):
        walls[5].box(j*walls[5].length/ribs, 6.7, .14, .34, 3.9, BRONZE, .16)
    # Plain banners. All lettering is left out.
    for x, tint in ((-30.4, "d9643b"), (-26.4, "3295aa"), (-22.4, "87478d")):
        m.column(x-.85, -26.45, -1, .1, 11.8, BRONZE, 6)
        m.box(x, -26.45, 4.6, 1.5, .07, 5.6, tint)


def office_front(m):
    """Eight by two bays of concrete, a glass stair and the covered top terrace."""
    x0, x1, y0, y1 = -7.3, 30.0, -5.85, 3.55
    n, bay = 8, (x1-x0)/8
    top = FLOORS[-1]
    # Glass sits well inside the frame. The entry level is set back further.
    m.box((x0+x1)/2, -.2, -3, x1-x0-2.2, 7.5, 9.1, glass("3b4d52"), top=False)
    m.box((x0+x1)/2, -.68, 6.1, x1-x0-.9, 8.46, top-6.1, DARK, top="c9c5ba")
    front = m.wall((x0, y0), (x1, y0))
    side = m.wall((x1, y0), (x1, y1))
    for w, count, k in ((front, n, 1), (side, 2, 7)):
        step = w.length/count
        for i in range(count+1):
            w.box(i*step, -1, .78, 1, top+1.4, STONE, -.42)
        for z in FLOORS:
            w.box(w.length/2, z-.42, w.length+.78, 1, .84, STONE, -.42)
        for i in range(count):
            s = (i+.5)*step
            for j, z in enumerate(FLOORS[:-1]):
                if occupied(i, j, k, 4):
                    w.panel(s, z+.45, step-.8, 3.55, warm("4b5d65"), -.86 if w is front else -.36)
                if m.detail:
                    out = -.8 if w is front else -.3
                    w.panel(s, z+.45, .1, 3.55, BRONZE, out)
                    w.panel(s, z+1.4, step-.8, .1, BRONZE, out)
            if m.detail and w is front:
                lobby = warm("6c7770") if i % 3 == 1 else glass("52666a")
                w.panel(s, .2, step-.5, 4.8, lobby, -1.86)
                w.panel(s, .2, .1, 4.8, BRONZE, -1.8)
    m.light(4, -7.2, 3.6, 7, "ffd9a0")
    m.light(20, -7.2, 3.6, 7, "ffd9a0")
    # Top floor behind the terrace, below a deep metal sunshade.
    m.box((x0+29.6)/2, .6, top, 29.6-x0, 5.8, 3.2, DARK, top=False, bottom=False)
    w = m.wall((x0, -2.3), (29.6, -2.3))
    for i in range(16):
        s = (i+.5)*w.length/16
        if occupied(i, 1, 2, 5):
            w.panel(s, top+.55, w.length/16-.16, 2.5, warm("697d82"), .06)
        if m.detail:
            w.panel(i*w.length/16+.06, top+.3, .1, 2.9, BRONZE, .1)
    m.prism(rectangle((29.6-13.4)/2, .6, 43, 5.8), 22.65, 24.2, BRONZE, WHITE)
    if m.detail:
        front.box(front.length/2, top+.42, front.length, .05, .95, clear_glass("a8cdd2"), -.3)
        side.box(side.length/2, top+.42, side.length, .05, .95, clear_glass("a8cdd2"), -.3)
    # Canopy: solid rim, cross beams and long slats over the open strip.
    z, h = 22.65, .45
    m.box(9.75, -6.3, z, 46.3, .7, h, BRONZE)
    m.box(9.75, -2.65, z, 46.3, .7, h, BRONZE)
    m.box(-9.2, -4.47, z, 8.4, 2.95, h, BRONZE)
    m.box(29.95, -4.47, z, 5.9, 2.95, h, BRONZE)
    m.box(31.25, .65, z, 3.3, 5.9, h, BRONZE)
    if m.detail:
        for i in range(1, 9):
            m.box(-5+i*32/9, -4.47, z, .55, 2.95, h, BRONZE)
        for j in range(5):
            m.box(11, -5.6+j*.565, z+.14, 32, .2, .16, metal("a8a5a0"))
    else:
        m.box(11, -4.47, z+.14, 32, 2.95, .16, metal("85827f"))
    # Clear stair and entry between brick and concrete.
    m.box(-10.35, -.55, -3, 6.1, 8.2, 25.65, glass("6f8d96"), top=False)
    w = m.wall((-13.4, -4.65), (-7.3, -4.65))
    levels = (0,)+FLOORS+(22.6,)
    for j, (a, b) in enumerate(zip(levels, levels[1:])):
        for i in range(3):
            if occupied(i, j, 6, 5):
                w.panel((i+.5)*w.length/3, a+.5, w.length/3-.14, b-a-.75, warm("839a9d"), .05)
        w.panel(w.length/2, b-.32, w.length, .42, BRONZE, .1)
    if m.detail:
        for i in range(4):
            w.panel(.08+i*(w.length-.16)/3, .1, .11, 22.5, BRONZE, .12)
    w.box(w.length/2+.2, 3.1, 5.4, 2.1, .2, BRONZE, 1.05)
    m.light(-10.3, -6.6, 2.9, 6, "ffd9a0")


def roof(m):
    # North stair and elevator tower, with a separate low metal service range.
    m.prism(rectangle(-8.48, 20.6, 8.95, 15.0), -3, 27.75, BUFF, WHITE)
    for w in m.walls(rectangle(-8.48, 20.6, 8.95, 15.0)):
        w.box(w.length/2, 27.55, w.length+.2, .3, .5, BRONZE)
    m.box(-8.45, 19.3, 27.75, 4.2, 12.3, 1.65, "aaa7a1", top=WHITE)
    m.box(-24.0, 24.75, -3, 21.5, 2.5, 13.5, PANEL, top="8d827e")
    m.box(.75, 24.75, -3, 9.4, 2.5, 13.5, PANEL, top="8d827e")
    m.box(13.4, 25.1, 5.0, 11.8, 3.2, .4, BRONZE, top="8d827e")
    if m.detail:
        for i in range(3):
            m.box(9.4+i*4, 23.58, .1, 3.2, .16, 3.9, "77797a")
    # Round cooling enclosure and square screened plant beside it.
    n = 24 if m.detail else 12
    m.lathe(-8.5, 9.0, [(3.65, ROOF), (3.65, 28.0), (3.3, 28.0), (3.3, 27.2), (0, 27.2)], metal("8b8d8d"), n)
    m.column(-8.5, 9.0, 27.2, .8, .55, "5b6163", 10)
    m.box(-1.9, 8.7, ROOF, 6.4, 6.2, 5.2, metal("77787a"), top="c9c8c4")
    if m.detail:
        for w in m.walls(rectangle(-1.9, 8.7, 6.4, 6.2)):
            for j in range(1, 6):
                w.panel(w.length/2, ROOF+.85*j, w.length, .14, metal("a5a6a6"), .05)


def skybridge(m):
    """Cable-stayed crossing. Pylons, heights and cable ends follow the laser survey."""
    def deck(y):
        return 6.1-.5*max(0, -46-y)/43
    ends = [-4.65, -46, -89.2]
    a, b = -12.2, -7.52
    for p, q in zip(ends, ends[1:]):
        u, v = deck(p), deck(q)
        m.quad((a, q, v), (b, q, v), (b, p, u), (a, p, u), "cfccc3")
        m.quad((a, p, u-.62), (b, p, u-.62), (b, q, v-.62), (a, q, v-.62), "bdbbb4")
        m.quad((b, q, v-.62), (b, p, u-.62), (b, p, u+.08), (b, q, v+.08), STEEL)
        m.quad((a, p, u-.62), (a, q, v-.62), (a, q, v+.08), (a, p, u+.08), STEEL)
        for x in (a+.12, b-.12):
            m.beam((x, p, u+1.1), (x, q, v+1.1), .06, STEEL, 4)
            if m.detail:
                m.beam((x, p, u+.6), (x, q, v+.6), .03, STEEL, 4)
    if m.detail:
        for i in range(43):
            y = -5.5-i*83/42
            for x in (a+.12, b-.12):
                m.box(x, y, deck(y), .06, .06, 1.1, STEEL, bottom=False)
    pylons = [(-17.2, 13.4), (-30.9, 16.1), (-46.1, 18.9), (-61.1, 15.9), (-74.5, 13.3)]
    feet = [-7.4]+[y for y, _ in pylons]+[-83.4]
    for i, (y, top) in enumerate(pylons):
        for x in (a-.1, b+.1):
            m.column(x, y, -2.5, .2, top+2.5, STEEL, 8 if m.detail else 5, .15)
            for foot in (feet[i], feet[i+2]):
                m.beam((x, y, top-.25), (x, foot, deck(foot)+.45), .055, STEEL, 4)
        m.beam((a-.1, y, top-.95), (b+.1, y, top-.95), .13, STEEL, 5)
        m.beam((a-.1, y, deck(y)-.75), (b+.1, y, deck(y)-.75), .2, STEEL, 5)


def garden(m):
    with m.drape():
        # The survey surface has a gap in the walk and roadway under the bridge.
        for y0, y1, z, tint in ((-32.0, -29.1, .14, "e8ded2"), (-37.85, -32.0, .13, "98a2a7"),
                                (-56.45, -48.05, .13, "98a2a7")):
            m.quad((-12.26, y0, z), (-7.48, y0, z), (-7.48, y1, z), (-12.26, y1, z), tint)
        # Limestone street wall and courtyard seats.
        for x, y, w, d in ((-25.6, -27.1, 25.4, .45), (14, -21.2, 24, .5), (4, -10.6, 10, .5)):
            m.box(x, y, -.3, w, d, .95 if y < -25 else .75, STONE)
        for x, y, h in ((-2.5, -25, 7.5), (4, -25.2, 8), (10.5, -24.8, 8.6), (17, -25.2, 8), (23.5, -25, 7.2)):
            m.tree(x, y, 0, h, "Elm")
        for x, y, h in ((2, -15.5, 6.2), (9.5, -14.5, 6.6)):
            m.tree(x, y, 0, h, "Mesquite")
        for x, y, h in ((-40.2, -14, 7.2), (-40, -5, 7.4), (-40, 7, 7.6), (-40.2, 16, 7)):
            m.tree(x, y, 0, h, "Live Oak")


def build(m):
    brick_block(m)
    studio(m)
    office_front(m)
    roof(m)
    skybridge(m)
    garden(m)
