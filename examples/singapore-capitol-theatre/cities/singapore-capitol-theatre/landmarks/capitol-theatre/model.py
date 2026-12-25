"""Capitol Theatre, 17 Stamford Road. +X runs southeast along the auditorium.

The entrance corner is at +X, -Y, facing the plaza off North Bridge Road.
"""
from math import cos, sin, pi
from art import (brass, clear_glass, glass, lit, metal, pavers,
                 standing_seam, warm, washed)

X, Y, CUT = 23.5, 13.5, 1.7
WEST, REAR = -32.5, -23.5       # rear wing, then the back of the stage house
STAGE, SHOULDER = -13.2, 10.2      # ends of the stage house and of the entrance block
EAVE, SIDE, CREST, FLY, TIP, WING = 16.4, 15.2, 18.5, 19.5, 21.2, 12.2
BODY = [(WEST, -Y), (X-CUT, -Y), (X, -Y+CUT), (X, Y), (WEST, Y)]

PLACE = dict(name="Capitol Theatre", at=[103.8513587, 1.2934872], angle=-31.5,
             group="attraction", view=[-1, -2, 8, 18.7, 57, -8], detail=62,
             replace=[BODY],
             lot=dict(ground=[(WEST-1, -Y-1), (X-14, -Y-5.2), (X+5.2, -Y-5.2),
                              (X+5.2, -Y+12), (X+1, Y+1), (WEST-1, Y+1)],
                      surface="plaza"))

WHITE = "efede6"               # smooth painted plaster
TRIM = "f9f6ee"
SHADE = "d2d0c8"
ROOF = standing_seam("a3a8a8")
FLAT = metal("b9bab4")
GLASS = glass("3c4649")
LAMP = warm("a58f69")
BRONZE = brass("8a6b42")
DARK = metal("393735")
SIGN = metal("a4977f")
TUBE = metal("9c8e76")
NEON = lit("d5eef0")
SOFFIT = washed("f1c4a0")


def window(m, face, s, z, w, h, on=False):
    if m.detail:
        face.panel(s, z-.12, w+.34, h+.26, SHADE, .05)
        face.box(s, z-.25, w+.5, .3, .16, TRIM, .1)
    face.panel(s, z, w, h, LAMP if on else GLASS, .1)
    if m.detail:
        for i in (1, 2):
            face.panel(s-w/2+w*i/3, z, .06, h, DARK, .13)
        face.panel(s, z+h*.5, w, .07, DARK, .13)


def slab(m, face, outline, out, tint):
    """A flat relief in elevation, given as counterclockwise (along, height) points."""
    front = [face.pt(s, z, out) for s, z in outline]
    back = [face.pt(s, z, 0) for s, z in outline]
    for i in range(1, len(front)-1):
        m.tri(front[0], front[i], front[i+1], tint)
    for i in range(len(front)):
        j = (i+1) % len(front)
        m.quad(back[i], back[j], front[j], front[i], tint)


def vault(m):
    """Segmental roof along the hall, ending in a shallow gable to the southeast."""
    n = 14 if m.detail else 8
    half, low = Y-1.3, EAVE-.75
    arc = [(-half+2*half*i/n, low+(CREST-low)*(1-((2*i/n)-1)**2)) for i in range(n+1)]
    a, b = STAGE, X-1.3
    for (y1, z1), (y2, z2) in zip(arc, arc[1:]):
        m.quad((a, y1, z1), (b, y1, z1), (b, y2, z2), (a, y2, z2), ROOF)
        m.quad((b, y1, low-.6), (b, y2, low-.6), (b, y2, z2), (b, y1, z1), WHITE)
        if m.detail:
            m.beam((b, y1, z1), (b, y2, z2), .13, TRIM, 4)
    m.box((STAGE+X)/2-1, 0, CREST-.12, 23, 1.1, .3, FLAT, bottom=False)
    if m.detail:
        for i in range(9):
            x = -9+i*3.4
            m.wire((x, .45, CREST), (x, .45, CREST+1), .035, DARK)
        m.wire((-9, .45, CREST+1), (18.2, .45, CREST+1), .035, DARK)
    for x, y, w, d, h in ((-9.5, 8.4, 3.6, 2.4, 1.5), (-4.6, 8.4, 2.8, 2.2, 1.2)):
        m.box(x, y, EAVE-.6, w, d, h+.6, FLAT, bottom=False)


def hall(m):
    main = [(REAR, -Y)] + BODY[1:4] + [(REAR, Y)]
    m.prism(main, 0, SIDE-.6, WHITE, FLAT)
    # Lower back-of-house wing.
    c, w = (WEST+REAR)/2, REAR-WEST
    m.box(c, 0, 0, w, 2*Y, WING, WHITE, top=FLAT, bottom=False)
    for y in (-Y, Y):
        m.box(c, y, WING-.2, w, .4, .8, TRIM, bottom=False)
    m.box(WEST, 0, WING-.2, .4, 2*Y+.4, .8, TRIM, bottom=False)
    for y, d in ((-6.5, 3.2), (-1.5, 3.2), (6, 4.6)):
        m.box(c-.4, y, WING, 3.4, d, 1.5, FLAT, bottom=False)
    # Entrance block, one storey step above the long side cornice.
    head = [(SHOULDER, -Y), (X-CUT, -Y), (X, -Y+CUT), (X, Y), (SHOULDER, Y)]
    inner = [(SHOULDER+.4, -Y+.4), (X-CUT-.2, -Y+.4), (X-.4, -Y+CUT+.2), (X-.4, Y-.4), (SHOULDER+.4, Y-.4)]
    m.sides(head, SIDE-.6, head, EAVE, WHITE)
    m.sides(inner[::-1], SIDE-.6, inner[::-1], EAVE, WHITE)
    m.cap(head, EAVE, TRIM, [inner[::-1]])
    # Stage house at the far end.
    m.box((STAGE+REAR)/2, 0, SIDE-.6, STAGE-REAR, 2*Y, FLY-SIDE+.6, WHITE, top=FLAT, bottom=False)
    m.box((STAGE+REAR)/2, 0, FLY, STAGE-REAR+.5, 2*Y+.5, .35, TRIM, top=FLAT)
    m.box((STAGE+REAR)/2+1, 3.5, FLY+.35, 3.2, 4.4, 1.1, FLAT, bottom=False)


def long_side(m, face, plaza):
    """Pilasters, attic grilles and small high windows. s runs along the wall."""
    def at(x):
        return x-WEST if plaza else X-x
    mid, span = at((STAGE+SHOULDER)/2), SHOULDER-STAGE
    face.box(mid, 11.9, span, 1.1, .75, TRIM, .2)
    face.box(mid, SIDE-.6, span, .7, .6, TRIM, -.1)
    if m.detail:
        face.box(mid, 11.45, span, .6, .45, SHADE, .12)
    for i in range(6):
        x = STAGE+.7+i*(span-1.4)/5
        face.box(at(x), 1.2, .95, .5, 10.3, TRIM, .05)
        if m.detail:
            face.box(at(x), 10.7, 1.25, .75, .5, TRIM, .1)
    for i in range(5):
        x = STAGE+.7+(i+.5)*(span-1.4)/5
        window(m, face, at(x), 9, 1.25, 1.15, plaza and i == 3)
        if m.detail:
            face.panel(at(x), 13.05, 2.5, 1.05, SHADE, .05)
            for k in (-.75, 0, .75):
                face.panel(at(x)+k, 13.2, .42, .72, DARK, .09)
    if not plaza:
        return
    # Raised scroll block where the auditorium meets the taller entrance block.
    face.box(at(SHOULDER), EAVE-.2, 2.1, .7, 1.05, TRIM, -.25)
    if m.detail:
        face.box(at(SHOULDER), EAVE+.85, 2.5, .9, .2, TRIM, -.25)
        face.box(at(SHOULDER), 5.6, .55, .35, 10.6, TRIM, .05)


def entrance_block(m, side, gable):
    for face, a, b in ((side, SHOULDER-WEST, X-CUT-WEST), (gable, 0, gable.length)):
        face.box((a+b)/2, EAVE-.3, b-a, .75, .45, TRIM, .12)
        if m.detail:
            face.box((a+b)/2, 12.55, b-a, .25, .22, TRIM, .05)
    # Two unequal columns of steel windows on the plaza side.
    for z, h in ((6.1, 2.1), (9.9, 1.9)):
        window(m, side, SHOULDER-WEST+5.4, z, 1.35, h, z > 9)
        window(m, side, SHOULDER-WEST+3.1, z, 1.1, 1.1)
    for s in (2.6, 5):
        side.panel(SHOULDER-WEST+s, 13.2, 1.45, 1.75, SHADE, .07)
    for i, s in enumerate((7.9, 12.6, 17.3, 22)):
        for j, z in enumerate((6.1, 9.8, 13.2)):
            window(m, gable, s, z, 1.55, 1.85, (i, j) in ((0, 1), (2, 0), (3, 2)))


def crown(m, side, corner, gable):
    """Blank vertical sign on the clipped corner, with stepped fins on both walls."""
    c = corner.length/2
    for s, w, out in ((c, 2.3, .55), (c, 1.55, 1.15)):
        corner.box(s, 5.3, w, 2*out, TIP-1.35-5.3, TRIM, 0)
    corner.panel(c, 6.4, 1.05, 12.7, SIGN, 1.2)
    corner.box(c, TIP-1.35, 2.15, 2.9, .95, TRIM, 0)
    corner.box(c, TIP-.4, 2.55, 3.3, .4, TRIM, 0)
    if m.detail:
        for k in range(6):
            corner.panel(c-.9+k*.36, TIP-1.3, .1, .85, SHADE, 1.49)
    for s in (c-.7, c+.7):
        m.wire(corner.pt(s, 5.8, 1.24), corner.pt(s, TIP-1.5, 1.24), .075, NEON)
    for face, sign, start in ((side, -1, side.length), (gable, 1, 0)):
        for reach, top, out in ((1.5, 16.1, .62), (2.8, 12.2, .42), (4, 8.9, .24)):
            def p(d, z):
                return start+sign*d, z
            edge = [p(reach, 5.3), p(reach, top-1.9), p(reach-.22, top-1.2),
                    p(reach-.62, top-.75), p(reach-.72, top)]
            # A tan trough sits beside each glass tube, clear of its light.
            band = [face.pt(s-sign*.24, z, out+.03) for s, z in edge]
            shape = [p(0, 5.3)] + edge + [p(0, top)]
            slab(m, face, shape if sign > 0 else shape[::-1], out, TRIM)
            line = [face.pt(s, z, out+.07) for s, z in edge]
            for a, b in (zip(line, line[1:]) if m.detail else [(line[0], line[1]), (line[1], line[-1])]):
                m.wire(a, b, .065, NEON)
            for a, b in (zip(band, band[1:]) if m.detail else [(band[0], band[1]), (band[1], band[-1])]):
                m.wire(a, b, .13, TUBE)
            if m.detail:
                s, z = p(reach-.62, 5.3)
                face.panel(s, z, .1, top-2.7-5.3, SHADE, out+.03)


def canopy(m, side, corner, gable):
    n = 10 if m.detail else 5
    # One continuous rounded sheet, wrapping the clipped corner.
    r = 6.2
    curve = [(X+4-r+r*sin(pi/2*i/n), -Y-4+r-r*cos(pi/2*i/n)) for i in range(n+1)]
    sheet = [(X-13, -Y), (X-13, -Y-4)] + curve + [(X+4, -Y+11), (X, -Y+11), (X, -Y+CUT), (X-CUT, -Y)]
    m.prism(sheet, 4.42, 5.28, SOFFIT, FLAT, bottom=True)
    rim = [(X-13, -Y-4)] + curve + [(X+4, -Y+11)]
    for (x1, y1), (x2, y2) in zip(rim, rim[1:]):
        wall = m.wall((x1, y1), (x2, y2))
        s = wall.length/2
        wall.panel(s, 5.0, wall.length, .5, TRIM, .12)
        if m.detail:
            wall.panel(s, 4.36, wall.length, .16, TRIM, .1)
    for x, y in ((X-11.8, -Y-2.9), (X-5.4, -Y-2.9), (X+2.4, -Y-1.6), (X+2.9, -Y+4.4), (X+2.9, -Y+10)):
        m.box(x, y, .1, .75, .75, 4.32, WHITE, top=False, bottom=False)
    # Entry doors and a blank display bay beneath the canopy.
    side.panel(side.length-8.2, .12, 5.2, 3.3, SHADE, .05)
    if m.detail:
        for k in range(4):
            side.panel(side.length-10.1+k*1.25, .2, 1.1, 2.7, WHITE, .1)
    gable.panel(6.3, .35, 6.6, 3.5, BRONZE, .06)
    gable.panel(6.3, .8, 6.1, 2.6, DARK, .11)
    for s in (13.6, 16.8):
        gable.panel(s, .3, 2.1, 3.1, BRONZE, .06)
        if m.detail:
            for k in (-.5, .5):
                gable.panel(s+k, .45, .85, 2.8, DARK, .1)
    m.light(X-3, -Y-2.2, 4.1, 5.5, "ffc99c")
    m.light(X+2, -Y+5.5, 4.1, 5.5, "ffc99c")


def service_end(m, side, back):
    """Plain stage walls, with the small escape landing beside the plaza."""
    for s, z in ((2.8, 3), (2.8, 7.2), (6.3, 7.2), (12, 6.4), (15.7, 6.4), (12, 10.2)):
        window(m, side, s, z, 1.05, 1.5)
    for s in (5, 13.5, 22):
        for z in (3, 7.2):
            window(m, back, s, z, 1.2, 1.6, s == 22 and z > 4)
    side.box(13.7, 4.6, 6.4, 1.7, .22, TRIM, .85)
    side.panel(15.4, 4.82, 1.1, 2.1, DARK, .08)
    if m.detail:
        side.panel(13.7, 4.82, 6.4, 1, clear_glass("a9c9c4"), 1.68)
        for s in (10.8, 16.6):
            side.box(s, 0, .3, .3, 4.6, TRIM, 1.5)


def build(m):
    ground = PLACE["lot"]["ground"]
    m.cap(ground, .05, pavers("8b8c89"))
    side, corner, gable, north, back = m.walls(BODY)
    hall(m)
    vault(m)
    long_side(m, side, True)
    long_side(m, north, False)
    entrance_block(m, side, gable)
    for i, s in enumerate((3.4, 7.2, 10.8)):
        for z in (6.1, 9.8, 13.2):
            window(m, north, s, z, 1.4, 1.7, i == 1 and z < 7)
    crown(m, side, corner, gable)
    canopy(m, side, corner, gable)
    service_end(m, side, back)
