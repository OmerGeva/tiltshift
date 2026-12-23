"""Eventi and the Beatrice, with two offset slabs above the through-block base."""
from random import Random

from art import glass, metal, window

PLACE = dict(name="The Eventi", at=[-73.9901523, 40.747103], angle=-29.1,
             group="building", view=[0, 0, 93, 17.32, 59, -38],
             detail=120, replace=[[0, 0, 25, 56]])

stone = "ded5c4"
frame = metal("aec2c5")
steel = metal("414f57")
blue = glass("40728a")
smoke = glass("365266")
lit_room = window("79939e")


def block(m, left, right, front, back, low, high, paint):
    m.box((left+right)/2, (front+back)/2, low, right-left, back-front,
          high-low, paint, bottom=False)
    return m.walls([(left, front), (right, front), (right, back), (left, back)])


def occupied(i, floor, face):
    return Random(face*10000 + floor*100 + i).random() < .17


def tower_face(m, wall, face, low, high):
    span = wall.length
    broad = span > 30
    bays = 12 if broad else 3
    pitch = span/bays
    # The side walls of the hotel have a largely solid central pier.
    for i in range(bays):
        s = (i+.5)*pitch
        if not broad and i == 1:
            continue
        if not m.detail:
            wall.panel(s, low+.35, pitch*.74, 80-low-.8, smoke)
        for j in range(18):
            step = (80-low)/18
            on = occupied(i, j, face)
            if m.detail or on:
                width = pitch*(.6 if (i+j//3)%5 == 1 else .81)
                wall.panel(s, low+j*step+.35, width, step-.65,
                           lit_room if on else smoke, .075)
        if m.detail:
            wall.panel(s, low, .095, 80-low, frame, .13)
    if broad:
        # Full-height glass inset toward one end of each hotel elevation.
        for i in range(4):
            wall.panel((i+2)*pitch, low, pitch*.36, 80-low, blue, .1)
    wall.box(span/2, 79.8, span+.3, .65, .6, steel)
    floors = 30
    step = (high-80)/floors
    for j in range(floors):
        z = 80+j*step
        wall.panel(span/2, z, span, .32, steel, .06)
        if m.detail:
            wall.panel(span/2, z+.32, span, .11, frame, .09)
        for i in range(bays):
            if occupied(i, j+18, face):
                wall.panel((i+.5)*pitch, z+.48, pitch-.65, step-.82, lit_room, .07)
    for i in range(bays*2+1):
        s = i*pitch/2
        if m.detail and i%4 == 0:
            wall.box(s, 80, .16, .37, high-79.55, frame, .14)
        elif m.detail or i%2 == 0:
            wall.panel(s, 80, .105, high-80, frame, .14)
    wall.box(span/2, high-.45, span+.2, .42, .5, frame)


def build(m):
    # Glazed shops beneath the two street walls.
    shops = block(m, -13.8, 14.9, -30.6, 29.3, 0, 4.6, smoke)
    for face, wall in enumerate(shops):
        n = round(wall.length/3)
        for i in range(n):
            s = (i+.5)*wall.length/n
            if (i+face)%3 == 0:
                wall.panel(s, .4, 2.5, 3.6, window("a98d69"))
            if m.detail:
                wall.box(s-1.4, 0, .16, .23, 4.6, steel)
    block(m, -13.8, 0, -30.6, 29.3, 4.6, 11, glass("7199a4"))
    block(m, -9.4, 0, -30.6, -21.1, 11, 18.1, stone)
    base = block(m, 0, 14.9, -30.6, 29.3, 4.6, 22.5, stone)
    for side in range(3):
        wall = base[side]
        n = 17 if side == 1 else 4
        for j in range(3):
            wall.row(n, 5.5+j*5.5, 4.5, 1.85, smoke)
            if m.detail:
                wall.panel(wall.length/2, 5+j*5.5, wall.length, .13, "a39484")
                for i in range(n):
                    wall.panel((i+.5)*wall.length/n+.51, 5.5+j*5.5, .1, 4.5, frame, .1)
    base[1].box(29.95, 4.4, 60, 2.2, .32, steel, .98)
    base[1].box(34, 4.15, 9, 4, .5, steel, 2)
    if m.detail:
        for i in range(12):
            base[1].box(30+i*.72, 4, .14, 3.8, .15, window("f5b574"), 2)
        shops[3].row(24, 4.6, 6.4, .14, frame)
        for y in (-19, -9, 1, 11, 21):
            m.box(13.7, y, 22.5, 1, 6, .75, "577756")

    # Split at the party wall so only exposed elevations receive windows.
    for k, (x, X, y, Y, roof, side) in enumerate([
            (0, 10.5, -17, 24, 184.2, 1), (-9.4, 0, -21.1, 20.4, 179.7, 3)]):
        low = 22.5 if k == 0 else 11
        block(m, x, X, y, Y, low, 80, stone)
        walls = block(m, x, X, y, Y, 80, roof-4.5, blue)
        for i in (0, side, 2):
            tower_face(m, walls[i], k*4+i, low, roof-4.5)
        # Small exposed returns where the two halves slide past each other.
        end = m.wall((0, -21.1), (0, -17)) if k else m.wall((0, 24), (0, 20.4))
        for j in range(30):
            end.panel(end.length/2, 80+j*(roof-84.5)/30, end.length, .32, steel)
        end.panel(end.length/2, 80, .13, roof-84.5, frame, .1)
        inset = 3 if k else .45
        cap = block(m, x+inset, X-.3, y+.25, Y-.25, roof-4.5, roof, smoke)
        for wall in cap:
            wall.row(round(wall.length/1.5), roof-4.5, 4.5, .14, frame)
    # Staggered equipment screens and the raised lift overrun.
    for a, b, c, d in [(-.4, 4.6, -11.2, 16.7), (-2.8, -.4, -11.8, -2.8),
                       (-2.8, -.4, 6.8, 14.5), (4.6, 5.5, 7.6, 15.4)]:
        walls = block(m, a, b, c, d, 179.7, 190.8, metal("81949b"))
        if m.detail:
            for wall in walls:
                for j in range(8):
                    wall.panel(wall.length/2, 185+j*.65, wall.length, .23, steel)
