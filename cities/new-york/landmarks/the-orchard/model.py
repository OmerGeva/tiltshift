"""The Orchard, Queens. Local north faces Jackson Avenue."""
from art import brick, glass, lit, metal, silvered, window

PLACE = dict(name="The Orchard", at=[-73.939196, 40.747978], angle=25.6,
             group="tower", view=[0, 0, 130, 16.94, 56, 117], detail=84,
             replace=[[0, 0, 55, 25]])

FRAME = metal("394450")
ZINC = metal("8695a1")
SLATE = metal("526273")


def ring(left, right, south, north):
    return [(left, south), (right, south), (right, north), (left, north)]


def build(m):
    base = ring(-30, 30, -14.5, 14.5)
    m.prism(base, 0, 22, brick("554949"), cap="9a9691")
    for side, wall in enumerate(m.walls(base)):
        n = (10, 5, 10, 5)[side]
        pitch = wall.length / n
        for floor in range(5):
            z = (0, 6, 10, 14, 18)[floor]
            for bay in range(n):
                s = pitch * (bay + .5)
                pane = window if (bay*3 + side + floor*2) % 7 == 1 else glass
                wall.panel(s, z+.25, pitch-.56, 5.35 if not floor else 3, pane("608092"), .12)
                if m.detail:
                    for dx in (-1.3, 0, 1.3):
                        wall.panel(s+dx, z+.25, .13, 5.35 if not floor else 3, FRAME, .24)
        wall.box(wall.length/2, 21.6, wall.length, .42, .6, FRAME)
    # Recessed lobby lighting beneath the projecting bronze canopy.
    m.box(-31.5, -4, 5.1, 3.2, 13, .48, metal("926e51"))
    for y in (-9, 1):
        m.box(-32.6, y, 0, .4, .4, 5.1, FRAME)
    for y in (-8, -4, 0):
        m.box(-31.6, y, 4.94, 1.8, .26, .16, lit("ffd696"))

    # Staggered glass wings share a core. The shorter wing stops at
    # the sky terrace, leaving the final eight floors exposed on all sides.
    tall = ring(-28, 6, -11, 13)
    low = ring(6, 28, -13, 10)
    step = 3.32
    terrace = 22 + 56*step
    shoulder = terrace + 8*step
    m.cap(tall, shoulder, "9ba6aa")
    m.cap(low, terrace, "b6b3ac")
    m.wall((6, 10), (6, 13)).panel(1.5, 22, 3, terrace-22, silvered("608096"), 0)
    m.wall((6, -11), (6, -13)).panel(1, 22, 2, terrace-22, silvered("537189"), 0)
    for wing, outline in enumerate((tall, low)):
        for side, wall in enumerate(m.walls(outline)):
            if wing and side == 3:
                continue
            start = 56 if not wing and side == 1 else 0
            stop = 56 if wing else 64
            count = round(wall.length / 3.55)
            pitch = wall.length / count
            middle = wall.length / 2
            wall.panel(middle, 22+start*step, wall.length, (stop-start)*step,
                       silvered("537189" if wing else "608096"), 0)
            for floor in range(start, stop):
                z = 22 + floor*step
                if floor in (30, 31, 55):
                    wall.panel(middle, z, wall.length, step, SLATE, .14)
                    if m.detail:
                        for j in range(5):
                            wall.panel(middle, z+.36+j*.59, wall.length, .18, FRAME, .26)
                    continue
                wall.panel(middle, z, wall.length, .55, FRAME, .13)
                for bay in range(count):
                    code = (floor*131 + bay*43 + side*79 + wing*57 + floor*bay*7 + bay*bay*19) % 101
                    if code < 16:
                        wall.panel((bay+.5)*pitch, z+.7, pitch-.45, 2.26, window("8fa9b7"), .14)
                    elif m.detail and code < 46:
                        wall.panel((bay+.5)*pitch, z+.7, pitch-.45, 2.26, glass("486579"), .14)
            height = (stop-start)*step
            for i in range(count+1):
                s = .2 + (wall.length-.4)*i/count
                if i % 2 == 0 or i == count:
                    wall.box(s, 22+start*step, .38, .54, height, FRAME, .13)
                elif m.detail:
                    wall.panel(s, 22+start*step, .17, height, ZINC, .32)
            if m.detail:
                for i in range(count):
                    wall.panel((i+.5)*pitch, 22+start*step, .1, height, SLATE, .29)

    # Paired balcony stacks on the garden elevation.
    for x, y in ((-2, -11), (10, -13)):
        for floor in range(1, 55):
            if floor in (30, 31):
                continue
            z = 22 + floor*step
            if not m.detail:
                m.wall((x-3, y), (x+3, y)).panel(3, z, 6, .36, ZINC, 1.79)
            else:
                m.box(x, y-.86, z, 6, 1.86, .24, ZINC)
                m.box(x, y-1.74, z+.24, 6, .13, 1, glass("7497a5"), bottom=False)

    m.box(17, -1, terrace, 14, 14, 2.2, SLATE)
    m.box(-11, 1, shoulder, 32, 22, 242-shoulder, glass("9baeb7"))
    for wall in m.walls(ring(-27, 5, -10, 12)):
        n = round(wall.length / 5)
        pitch = wall.length/n
        for i in range(n):
            wall.panel((i+.5)*pitch, 236, pitch-.36, 5.7, lit("51c4d9"), .15)
            wall.box((i+.5)*pitch, shoulder, .24, .48, 242-shoulder, ZINC, .24)
    m.box(-11, 1, 242, 32.4, 22.4, .45, FRAME)
    m.box(-11, 1, 242.45, 16, 11, 4, SLATE)
    m.box(-7, 2, 246.45, 6, 7, 4.35, FRAME)
