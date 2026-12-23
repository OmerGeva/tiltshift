"""The Grand Madison, facing Madison Square Park."""
from art import ashlar, brick, glass, metal, window

OUTLINE = [(-23.65, -29.91), (-7.35, -29.94), (-7.36, -28.98),
           (24.10, -29.04), (24.02, 29.18), (-23.72, 29.28)]
COURT = [(-7.69, 2.09), (12.76, 2.54), (13.16, -13.16), (-7.30, -13.61)]
PLACE = dict(name="The Grand Madison · 225 Fifth Avenue", at=[-73.987568, 40.743593],
             angle=-29.05, group="building", view=[0, 0, 23, 18.65, 55, 59],
             detail=86, replace=[OUTLINE])

STONE = ashlar("d5c3a7")
BRICK = brick("985640")
CORNICE = metal("897c69")
PANE = glass("647980")
LAMP = window("969687")


def facade(m, wall, bays):
    span = wall.length / bays
    mid = wall.length / 2
    for z, depth, height, paint in [(8.7, .66, .48, STONE), (12.3, .45, .28, STONE),
                                    (38.6, 1.35, .48, STONE), (45.5, .8, .52, STONE),
                                    (46.02, 1.65, .64, CORNICE)]:
        wall.box(mid, z, wall.length, depth, height, paint)
    for bay in range(bays):
        s = (bay + .5) * span
        wall.panel(s, .45, span * .76, 3.95, PANE)
        wall.panel(s, 5.05, span * .72, 3.1, PANE)
        for story in range(2, 11):
            z = 9.55 + (story - 2) * 3.51
            pane = LAMP if (bay + 2 * story) % 5 < 2 else PANE
            if story in (7, 8):
                wall.panel(s, z - .16, span * .77, 2.86, STONE, .045)
            wall.panel(s, z, span * .65, 2.48, pane, .09)
            if m.detail:
                wall.panel(s, z, .19, 2.48, BRICK, .14)
                wall.panel(s, z - .13, span * .71, .14, STONE, .14)
        wall.arch(s, 41.15, span * .73, 3.97, STONE, .06, n=8)
        wall.arch(s, 41.27, span * .61, 3.58, PANE, .12, n=8)
        if m.detail:
            wall.panel(s, 41.27, .19, 3.58, STONE, .17)
            wall.box(s, 38.15, .32, .9, .45, STONE)
            if bay % 3 == 1:
                wall.box(s, 26.7, span * .9, 1.08, .42, STONE)
    if m.detail:
        for i in range(1, bays):
            wall.box(i * span, 0, .74, .36, 8.7, STONE)


def build(m):
    m.sides(OUTLINE, 0, OUTLINE, 9.2, STONE)
    m.sides(OUTLINE, 9.2, OUTLINE, 46.58, BRICK)
    m.sides(COURT, 0, COURT, 46.58, brick("b58c70"))
    m.cap(OUTLINE, 46.58, "8d8881", holes=[COURT])
    m.cap(COURT[::-1], .2, "8f927d")
    for wall in m.walls(COURT):
        for floor in range(1, 12):
            wall.row(5, 1.2 + floor * 3.65, 1.95, 1.3, PANE)
    # East 26th has a shallow jog. Keep the window rhythm along the whole street.
    for a, b, bays in [(OUTLINE[0], OUTLINE[1], 3),
                                      (OUTLINE[2], OUTLINE[3], 6),
                                      (OUTLINE[4], OUTLINE[5], 9),
                                      (OUTLINE[5], OUTLINE[0], 11)]:
        facade(m, m.wall(a, b), bays)
    fifth = m.wall(OUTLINE[5], OUTLINE[0])
    fifth.box(fifth.length / 2, 4.35, 5.3, 2.6, .28, metal("667779"), out=1.08)
    # Recessed residential roof story around the open light court.
    upper = [(-19, -25), (20, -25), (20, 24), (-19, 24)]
    inner = [(-9.5, 4), (15.1, 4.5), (15.5, -15), (-9.1, -15.5)]
    for ring in (upper, inner):
        m.sides(ring, 46.58, ring, 49.99, ashlar("baac97"))
        for wall in m.walls(ring):
            wall.row(max(3, round(wall.length / 3.8)), 47.15, 2.05, 2.35, PANE)
    m.cap(upper, 49.99, "9b968c", holes=[inner])
