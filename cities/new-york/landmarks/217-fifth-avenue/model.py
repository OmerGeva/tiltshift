"""Five-story mixed-use row building on Fifth Avenue in Park Slope."""
from art import ashlar, brick, glass, metal, window

PLACE = dict(name="217 Fifth Avenue", at=[-73.98047738, 40.67599286],
             angle=63.2, group="building", view=[0, 4, 9, 20.25, 59, 109],
             detail=52, replace=[[0, 0, 4.7, 18]])

WIDTH, DEPTH, ROOF = 6.62, 19.8, 17.55
FRONT = DEPTH / 2


def build(m):
    stone = ashlar("b99e89")
    trim = metal("534c46")
    m.box(0, 0, 0, WIDTH, DEPTH, ROOF, brick("965e49"))
    m.box(0, 0, ROOF, WIDTH, DEPTH, .12, "706c66")
    for x in (-WIDTH / 2 + .09, WIDTH / 2 - .09):
        m.box(x, 0, ROOF + .12, .18, DEPTH, .26, stone)
    m.box(0, FRONT, ROOF - .18, WIDTH + .1, .45, .55, stone)
    m.box(0, FRONT + .05, ROOF + .37, WIDTH + .12, .56, .14, trim)
    m.box(0, FRONT + .04, 0, WIDTH - .22, .12, 3.53, trim)
    for x, width in ((-2.43, .95), (-.55, 2.42), (1.8, 1.78)):
        m.box(x, FRONT + .12, .22, width, .08, 2.62, glass("78979a"))
    m.box(0, FRONT + .11, 3.51, WIDTH, .32, .21, stone)

    for floor in range(4):
        sill = 4.44 + 3.17 * floor
        for bay, x in enumerate((-2, 0, 2)):
            pane = window("9a9988") if (bay + floor) % 3 else glass("708889")
            for face in (-1, 1):
                m.box(x, face * (FRONT + .04), sill, 1.19, .09, 1.97, pane)
                if m.detail and face == 1:
                    m.box(x, FRONT + .09, sill - .10, 1.43, .24, .13, stone)
                    m.box(x, FRONT + .08, sill + 1.97, 1.42, .18, .16, stone)
                    m.box(x, FRONT + .11, sill + 1.02, 1.19, .06, .075, trim)
    if m.detail:
        for x in (-2.8, -2.1, -1.4, -.7, 0, .7, 1.4, 2.1, 2.8):
            m.box(x, FRONT + .11, ROOF - .41, .21, .25, .25, stone)
