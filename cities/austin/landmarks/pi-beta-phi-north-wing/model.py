"""Flat-roofed north wing of the Pi Beta Phi house · Austin, Texas."""
from art import brick, glass, metal, warm
from details import sash

PLACE = dict(name='Pi Beta Phi House North Wing', at=[-97.7430396, 30.2870675], angle=-4.7,
             group='building', view=[-.4, .6, 3.9, 20.05, 53, 146], detail=60,
             anchor=[-.4, 0, 11.2], replace=[[0, 0, 3, 3]])

ROOF = 7.58  # 2017 survey deck, above 179.5 m NAVD88
# The south edge meets the pitched-roof main house without entering its volume.
PLAN = [(-13.38, -5.3), (.62, -5.3), (.62, -7.49), (12.35, -7.73), (12.31, 6.33), (-13.38, 6.33)]
LINK = [(-7.6, -8.22), (-6.56, -8.22), (-6.56, -7.34), (.62, -7.48), (.62, -5.3), (-7.6, -5.3)]
SILLS = (.95, 4.35)
# Occupied rooms as (face, floor, bay). The same rooms stay lit at a distance.
LIT = {('north', 0, 1), ('north', 0, 5), ('north', 1, 2), ('north', 1, 6), ('north', 1, 7),
       ('east', 0, 2), ('east', 1, 0), ('west', 1, 1), ('south', 1, 1)}


def build(m):
    wall = brick('d3c9b7')
    trim = 'e4ddcf'
    base = 'b9afa0'
    deck = 'b1afa8'
    dark = glass('3c4b54')
    lamp = warm('6b5a45')
    steel = metal('a9aeac')
    door = '4d5552'

    m.prism(PLAN, -.9, ROOF, wall, cap=False)
    # A shallow raised curb holds the pale membrane roof.
    inner = [(-13.1, -5.02), (.9, -5.02), (.9, -7.2), (12.07, -7.44), (12.03, 6.05), (-13.1, 6.05)]
    top = ROOF+.22
    m.cap(inner, ROOF, deck)
    m.cap(PLAN, top, trim, holes=[inner[::-1]])
    m.sides(PLAN, ROOF, PLAN, top, trim)
    m.sides(inner[::-1], ROOF, inner[::-1], top, trim)
    m.prism(LINK, -.9, 4.16, wall, deck)

    faces = [('north', m.wall((12.31, 6.33), (-13.38, 6.33)), 8),
             ('east', m.wall((12.35, -7.73), (12.31, 6.33)), 4),
             ('west', m.wall((-13.38, 6.33), (-13.38, -5.3)), 3),
             ('south', m.wall((-13.38, -5.3), (.62, -5.3)), 4)]
    for name, face, count in faces:
        bay = face.length/count
        for floor, sill in enumerate(SILLS):
            for j in range(count):
                s = (j+.5)*bay
                if name == 'south' and floor == 0 and j:
                    continue  # behind the low connection
                if (name, floor, j) in (('north', 0, 2), ('west', 0, 2)):
                    face.panel(s, .02, 1.34, 2.42, trim, .06)
                    face.panel(s, .06, 1.06, 2.22, door, .1)
                    continue
                pane = lamp if (name, floor, j) in LIT else dark
                sash(face, s, sill, 1.26, 1.72, pane, trim, arched=False)
        if m.detail:
            s = face.length/2
            if name != 'south':
                face.box(s, -.9, face.length, .1, 1.18, base, .05)
            if name != 'south':
                face.box(s, 3.62, face.length, .1, .16, trim, .05)

    # Low porch roof along the parking side. Its posts are estimated.
    m.box(5.75, 7.42, 3.45, 8.2, 2.14, .2, trim, top=deck)
    for x in (1.95, 5.75, 9.55):
        m.box(x, 8.26, -.6, .2, .2, 4.05, trim, top=False, bottom=False)
    m.light(5.75, 7.3, 3.2, 4.6, 'ffc98e', True)

    # Central roof room, with the access door on the west side.
    m.box(-.3, -.02, ROOF, 4.4, 3.5, 2.26, wall, top=False, bottom=False)
    m.box(-.3, -.02, 9.84, 4.62, 3.72, .14, trim, top=deck)
    west = m.wall((-2.5, 1.73), (-2.5, -1.77))
    west.panel(1.05, ROOF+.08, .94, 1.94, door, .05)
    north = m.wall((1.9, 1.73), (-2.5, 1.73))
    north.panel(2.2, ROOF+.75, 2.1, 1.0, '7f8785', .05)
    # Survey returns locate the larger condensers and ducts around it.
    for x, y, w, d, h in [(-6.75, -.95, 1.15, .95, .68), (-6.65, .98, 1.3, 1.05, .92),
                          (-1.2, 2.72, 1.9, .7, .8), (-3.2, 3.0, .75, .85, .82),
                          (-1.35, -4.6, 1.0, .75, .74)]:
        m.box(x, y, ROOF, w, d, h, steel, bottom=False)
        if m.detail and w > 1.1 and x < -5:
            m.column(x, y, ROOF+h, .36, .09, '596468', 10)
    if m.detail:
        for j in range(1, 5):
            north.box(2.2, ROOF+.75+j*.2, 2.1, .06, .06, trim, .09)
        for x, y in [(-10.4, 3.4), (-9.5, -2.7), (4.7, 3.1), (6.1, -4.7), (9.2, 1.1), (10.1, -3.4)]:
            m.column(x, y, ROOF, .11, .5, steel, 6)
        m.wire((-13.1, -1.2, ROOF+.05), (-7.4, -1.0, ROOF+.05), .035, '7f8785')
    # Crowns recorded by the survey at the parking corner and beside the street.
    with m.drape():
        m.tree(5.9, 12.6, 0, 12.4, 'oak')
        m.tree(16.9, -5.6, 0, 10.2, 'oak')
