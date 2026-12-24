"""Hawthorn Park. Local north faces West 62nd Street."""
from art import ashlar, brick, glass, metal, window, rectangle

PLACE = dict(name="Hawthorn Park", at=[-73.9860604, 40.7719602],
             angle=-28.95, group="building", view=[-2, 0, 92, 17.36, 58, 174],
             detail=52, replace=[[-1.6, -.3, 8, 8]])

PLAN = [(-16.6, -14), (13.9, -14), (13.9, 0), (12.55, 0),
        (12.55, 4), (11.4, 4), (11.4, 13.4), (-16.6, 13.4)]
STONE = ashlar("ead7ba")
PIER = brick("d6b597")
BLUE = glass("476583")
FRAME = metal("94a1ac")
DARK = metal("435468")


def build(m):
    # Two-story plinth and recessed bronze-framed lobby.
    m.prism(PLAN, -.7, 9, ashlar("c4a384"), cap=False)
    walls = m.walls(PLAN)
    for side, w in enumerate(walls):
        count = (6, 3, 0, 1, 0, 2, 6, 6)[side]
        if not count:
            continue
        step = w.length / count
        for i in range(count):
            x = (i+.5)*step
            w.panel(x, .42, step-.72, 4.6, BLUE, .11)
            w.panel(x, 5.55, step-.72, 2.8, BLUE, .11)
            if m.detail:
                w.panel(x, .42, .13, 7.95, DARK, .18)
                w.panel(x, 3.6, step-.72, .14, FRAME, .2)
        w.box(w.length/2, 8.54, w.length, .62, .46, STONE)
    lobby = walls[6]
    lobby.box(14, 4.1, 9.1, 3.6, .38, DARK, 1.64)
    lobby.box(14, 4.48, 9.2, 3.7, .16, FRAME, 1.64)
    for x in (10, 18):
        lobby.box(x, 0, .27, .27, 4.1, metal("aa8760"), 2.94)
        if m.detail:
            m.light(*lobby.xy(x, 2), 3.6, 5, "ffcb91")

    m.prism(PLAN, 9, 169.2, BLUE, cap=metal("9ca5ac"))
    # Continuous piers and glass corners. Leave narrow east returns dark.
    pitch = (158.7-9)/49
    for side, w in enumerate(walls):
        n = (6, 3, 0, 1, 0, 2, 6, 7)[side]
        if not n:
            continue
        bay = w.length/n
        for i in range(1, n):
            width = 1.02 if side != 7 else .86
            w.box(i*bay, 9, width, .53, 149.7, PIER)
            if m.detail:
                w.panel(i*bay, 9, width-.17, 149.7, STONE, .29)
        for i in range(n):
            x = (i+.5)*bay
            if m.detail:
                for dx in (-.14, .14):
                    w.panel(x+dx*bay, 9, .085, 159.6, FRAME, .14)
            for floor in range(49):
                z = 9+floor*pitch
                seed = (floor*37+i*61+side*19+floor*i*7+floor**2*3) % 101
                if seed < 21:
                    w.panel(x, z+.63, bay*.58, 2.15, window("708699"), .09)
                elif m.detail and seed < 53:
                    w.panel(x, z+.63, bay*.58, 2.15, glass("567797"), .09)
        for floor in range(49):
            z = 9+floor*pitch
            if m.detail or side in (7, 0, 6):
                w.panel(w.length/2, z, w.length, .59 if side == 7 else .41,
                        PIER if side == 7 else FRAME, .17)
            if m.detail:
                w.panel(w.length/2, z+2.31, w.length, .086, FRAME, .12)
        for z in (108, 137, 158.7, 168.4):
            w.box(w.length/2, z, w.length, .78, .8, STONE)
        for i in range(1, n):
            w.box(i*bay, 159.5, .44, .58, 8.9, STONE)
        for z in (162.25, 165.35):
            w.panel(w.length/2, z, w.length, .3, FRAME, .19)

    # Projecting ribs frame the stack of terraces on the north face.
    for x in (-7.26, -2.6, 2.06):
        m.box(x, 13.74, 9, .82, .88, 160.4, STONE)
    for x in (-11.92, 6.72):
        for z in (158.7, 162, 165.3, 168.9):
            m.box(x, 14.43, z, 8.64, 2.2, .3, STONE)
            if z < 168:
                m.box(x, 15.46, z+.3, 8.58, .12, .82, glass("7290a2"))

    # East penthouse wing and taller inset mechanical enclosure.
    wing = [(-1, -13.1), (13.45, -13.1), (13.45, -.7), (12.2, -.7),
            (12.2, 3.3), (4.9, 3.3), (4.9, -9.3), (-1, -9.3)]
    m.prism(wing, 169.2, 177.1, PIER, cap="9a958c")
    for w in m.walls(wing)[:4]:
        for z in (169.6, 173.3):
            if w.length > 2:
                w.panel(w.length/2, z, w.length-.84, 3.2, BLUE, .08)
    m.box(-2.85, -11.2, 169.2, 3.7, 3.7, 2.3, FRAME)
    core = rectangle(-4.05, 0, 17.9, 18.6)
    m.prism(core, 169.2, 179.6, PIER, cap=DARK)
    for side, w in enumerate(m.walls(core)):
        bay = w.length/4
        for i in range(4):
            x = (i+.5)*bay
            w.box(x, 179.6, bay, .52, 2.3, STONE)
            w.panel(x, 169.65, bay-.83, 11.97, DARK if side else PIER, .32)
            if m.detail:
                for j in range(22):
                    w.panel(x, 169.88+j*.53, bay-.86, .085, FRAME, .39)
    m.box(-9.94, -4.65, 179.6, 5.4, 8.65, 2.3, metal("aaa59b"))
    m.box(-5.06, -1.3, 179.6, 3.1, 8.3, 2.3, FRAME)
