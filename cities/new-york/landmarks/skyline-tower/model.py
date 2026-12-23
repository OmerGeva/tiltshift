"""Skyline Tower, Court Square. Local south follows 44th Drive."""
from art import glass, metal, silvered, window, warm, floodlit, curtain

PLACE = dict(name="Skyline Tower", at=[-73.94444983, 40.74797784], angle=-14.15,
             group="tower", view=[-3, 0, 123, 16.88, 56, 52], detail=84,
             replace=[[0, 0, 10, 10]])

RIM = metal("adc1c6")
DECK = "889197"
STEP = 3.24


def podium(m):
    m.box(0, 0, 0, 57.6, 59.2, 6, glass("284659"), bottom=False, top=False)
    m.box(0, 0, 6, 58.7, 60.3, 10.2, curtain("436c83"), bottom=True, top=DECK)
    for w in m.walls([(-28.8,-29.6), (28.8,-29.6), (28.8,29.6), (-28.8,29.6)]):
        for i in range(20):
            s = (i+.5)*w.length/20
            if i in (2, 3, 9, 11, 16):
                w.panel(s, .35, 2.65, 4.3, warm("557789"), .08)
            if m.detail:
                w.box(s, 0, .23, .45, 6, RIM, .18)
                if 5 <= i <= 15:
                    for j in range(-2, 3):
                        w.panel(s+j*.53, .25, .17, 5.7, metal("bba98b"), .47)
        if m.detail:
            for i in range(1, 25):
                w.panel(i*w.length/25, 6, .14, 10.2, metal("314755"), .65)
            for z in (9.4, 12.8, 15.98):
                w.panel(w.length/2, z, w.length+1, .2, RIM, .7)
    m.box(-18, -30.5, 4.65, 15, 3.2, .35, metal("697981"))
    m.box(-29.4, -19, 4.65, 2.6, 12, .35, metal("697981"))
    for x in (-26, 25):
        for y in (-21, 0, 21):
            m.box(x, y, 16.2, 3, 12, .55, "bab5a7", top="638474", bottom=False)


def shaft(m, ring, start, stop):
    base, top = 16.2+STEP*start, 16.2+STEP*stop
    m.cap(ring, top, DECK)
    for face, w in enumerate(m.walls(ring)):
        width = w.length
        bays = max(1, round(width/2.05))
        pitch = width/bays
        tint = "6293ae" if width >= 22 else "568097" if width >= 10 else "355971"
        w.panel(width/2, base, width, top-base, silvered(tint), 0)
        if m.detail:
            for j in range(bays):
                w.panel(.07+j*pitch, base, .105, top-base, metal("36566a"), .095)
        for k in range(start, stop):
            z = 16.2+k*STEP
            if k == 31 and width > 10:
                w.panel(width/2, z+.48, width*.88, 1.95, metal("314656"), .07)
                continue
            if m.detail:
                w.panel(width/2, z, width, .48, metal("7798a7"), .055)
            for j in range(bays):
                # A stable mix of single panes and neighboring occupied rooms.
                seed = (k*3413 + face*137 + j*59 + (j//2)*283 + 71)
                n = (seed*seed*17 + seed*29) % 997
                if n < 144:
                    paint = warm(tint) if n < 48 else window(tint)
                elif m.detail and n < 330:
                    paint = glass("456d84")
                else:
                    continue
                w.panel((j+.5)*pitch, z+.61, pitch-.22, 2.33, paint, .12)


def crown(m, x, y, z, width, depth, height):
    m.box(x, y, z, width, depth, height, floodlit("baada1"), top="727d83", bottom=False)
    for w in m.walls([(x-width/2,y-depth/2), (x+width/2,y-depth/2),
                      (x+width/2,y+depth/2), (x-width/2,y+depth/2)]):
        count = round(w.length/1.6)
        if m.detail:
            w.row(count, z, height, .19, RIM, out=.12)
        w.panel(w.length/2, z+height-.28, w.length, .25, RIM, .07)
    if m.detail:
        for offset in (-.24, .24):
            m.box(x, y+offset*depth, z+height, width*.58, depth*.32, .18,
                  metal("47555d"), bottom=False)


def build(m):
    podium(m)
    # Cross plan with successive retreats on the east side.
    for start, stop, east, shoulder in [(0, 54, 17, 16), (54, 59, 13, 14),
                                        (59, 63, 9, 12), (63, 65, 3, 12)]:
        shaft(m, [(-21,-16), (-16,-16), (-16,-20), (3,-20),
                  (3,-shoulder), (east,-shoulder), (east,shoulder),
                  (3,shoulder), (3,20), (-16,20), (-16,16), (-21,16)]
              if east > 3 else [(-21,-16), (-16,-16), (-16,-20),
                                (3,-20), (3,20), (-16,20), (-16,16), (-21,16)],
              start, stop)

    # Paired outdoor rooms set into the west re-entrants.
    for sign in (-1, 1):
        for k in range(48):
            if k in (30, 31):
                continue
            z = 16.2+k*STEP
            m.box(-18.5, sign*18, z, 5, 4, .28, RIM)
            if m.detail:
                m.box(-18.5, sign*18, z+.28, 4.96, 3.96, .89,
                      glass("365364"), top=RIM, bottom=False)
    crown(m, -7, 0, 226.8, 16, 29, 10.3)
    crown(m, 5.9, 0, 220.32, 5.4, 19, 11.33)
