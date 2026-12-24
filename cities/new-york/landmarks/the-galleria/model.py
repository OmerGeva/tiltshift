"""The Galleria, with the through-block entrance facing local south."""
from art import glass, metal, window

PLACE = dict(name="The Galleria", at=[-73.9697572, 40.7617109], angle=-29,
             group="building", view=[0, 9, 95, 17.55, 59, 15], detail=105,
             replace=[[1.7, 0, 16, 58], [-1.65, 15.7, 33, 20]])

bronze = metal("886d5e")
sash = metal("473e3e")
trim = metal("ceb99d")
stone = "d4c3ab"
deck = "ad9583"
panes = [glass(c) for c in ("779499", "657e88", "90a5aa", "617681")]
rooms = [window(c) for c in ("a39a83", "899295")]


def bands(m, wall, side, start, stop, rows):
    w = wall.length
    bays = max(1, round(w / 2.05))
    pitch = (stop - start) / rows
    step = (w - .36) / bays
    for i in range(rows):
        z = start + pitch * i + .46
        h = pitch - .92
        wall.panel(w/2, z, w-.24, h, panes[side % 4], .06)
        for j in range(bays):
            k = (i*37 + j*71 + side*17 + i*j*3 + i*i*7) % 101
            if k < 15 or (m.detail and k < 46):
                paint = rooms[k % 2] if k < 15 else panes[k % 4]
                wall.panel(.18 + step*(j+.5), z, step-.12, h, paint, .11)
        if m.detail:
            wall.panel(w/2, z-.12, w-.14, .11, trim, .13)
    if m.detail:
        for j in range(bays+1):
            wall.panel(.18+j*step, start, .092, stop-start, sash, .16)


def entrance(m):
    # Low west wing and taller portal with a deep, open forecourt.
    m.box(-4.55, -19, 0, 5.9, 30.8, 18.4, stone)
    m.box(4.65, -14.6, 0, 12.5, 22, 25.4, bronze, top=deck)
    m.box(4.65, -30, 18, 12.5, 8.8, 7.4, stone)
    for x in (-.95, 10.25):
        m.box(x, -30, 0, 1.3, 8.8, 18, stone)
    for x, y, w, h in [(-4.55, -34.4, 5.9, 18.4), (4.65, -25.6, 12.5, 18)]:
        wall = m.wall((x-w/2, y), (x+w/2, y))
        bands(m, wall, 3, 0, h, 4)
    front = m.wall((-1.6, -34.4), (10.9, -34.4))
    front.panel(6.25, 20.5, 10.1, 3, sash)
    m.box(4.65, -27.9, 4.1, 9, 4.7, .27, trim)
    if m.detail:
        for j in range(25):
            front.panel(1.45+j*.4, 20.5, .1, 3, bronze, .1)
        for y in (-27, -30, -33):
            m.box(4.65, y, 17.5, 10, .45, .5, sash)
        m.light(4.6, -30, 5, 10, "ffdca5", True)


def build(m):
    entrance(m)
    plan = [(-7.5,-3.6), (-3,-3.6), (-3,-1.5), (6.5,-1.5),
            (6.5,-3.6), (10.9,-3.6), (10.9,5.1), (15.3,5.1),
            (15.3,26.35), (-18.6,26.35), (-18.6,5.1), (-7.5,5.1)]
    m.prism(plan, 0, 153, bronze, cap=deck)
    for side, wall in enumerate(m.walls(plan)):
        if side in (1, 3):
            continue
        base = 26 if side in (0, 2, 4) else 0
        bands(m, wall, side, base, 153, 43 if base else 51)
    # Double-height winter gardens, with a projecting pale lip and glazing.
    for i in range(19):
        z = 26 + (4+2*i)*127/43
        m.box(1.75, -2.9, z, 9.48, 2.84, .47, stone)
        # Faceted glass returns turn up into the recessed facade.
        profile = [(-4.22, .47), (-4.22, 1.95), (-3.98, 2.54),
                   (-3.4, 2.95), (-1.5, 3.18)]
        for part, ((y, a), (v, b)) in enumerate(zip(profile, profile[1:])):
            m.quad((-2.99,y,z+a), (6.49,y,z+a), (6.49,v,z+b), (-2.99,v,z+b),
                   glass(("85a3ac", "a0bac2", "bbcfcd", "829a9e")[part]))
        if m.detail:
            m.box(1.75, -4.23, z+1.36, 9.5, .19, .10, trim)
            for x in (-2.9, -.57, 1.75, 4.07, 6.4):
                m.box(x, -4.24, z+.47, .08, .17, 1.48, sash)

    # Terraces flank a tall north bar and the narrower penthouse above the stem.
    for index, (x, y, w, d, top, rows) in enumerate([
            (1.7, 22.15, 27.2, 8.4, 167.5, 5),
            (1.55, 7.2, 18.6, 21.5, 156, 1),
            (1.55, 7.2, 15.1, 21.5, 159.5, 1),
            (1.55, 7.2, 12.9, 21.5, 164, 1)]):
        base = (153, 153, 156, 159.5)[index]
        m.box(x, y, base, w, d, top-base-.26, bronze, top=False, bottom=index == 1)
        ring = [(x-w/2,y-d/2),(x+w/2,y-d/2),(x+w/2,y+d/2),(x-w/2,y+d/2)]
        for side, wall in enumerate(m.walls(ring)):
            if index and side == 2:
                continue
            bands(m, wall, side+index, base, top, rows)
        m.box(x, y, top-.26, w+.32, d+.32, .26, trim, top=deck)
    if m.detail:
        for x in (-7, 10):
            m.box(x, 22, 167.5, 4.8, 3.2, .38, sash)
            for j in range(6):
                m.box(x, 20.75+j*.5, 167.88, 4.6, .19, .12, trim)
        for y in (18.25, 25.98):
            m.box(1.7, y, 167.5, 27, .2, .6, stone)
        for x in (-11.7, 15.1):
            m.box(x, 22.1, 167.5, .2, 7.55, .6, stone)
        for i in range(3):
            m.box(1.55, 1+i*4, 164, 7, 3, .32, trim, top=panes[1])
    for x in (-15.2, 13.1):
        width = 6.4 if x < 0 else 4
        for y in (5.4, 17.65):
            m.box(x, y, 153, width, .18, 1, trim)
        if m.detail:
            for y in (8, 11, 14):
                m.box(x, y, 153, 1.6, 2.3, .55, stone)
                m.box(x, y, 153.55, 1.35, 2, .6, "607658")
