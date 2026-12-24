"""Continental Bank, between New and Broad streets."""
from art import ashlar, brick, glass, metal, window

PLACE = dict(name="Continental Bank Building", at=[-74.01165493, 40.70628823],
             angle=-29.74, group="tower", detail=85, replace=[[0, 0, 7, 7]],
             anchor=[4, -6, 176.7], view=[3, -4, 108, 17.55, 49, -96])

# South party wall first, then Broad Street, Exchange Place and New Street.
SITE = [(-19.94, -13), (23.18, -13), (20.77, 12.76), (-24, 12.76)]
TIERS = [
    (56.2, 13, SITE, (0, 9, 17, 10)),
    (74.3, 5, [(-17.4, -13), (23.18, -13), (20.77, 12.76), (-21.7, 12.76)], (0, 9, 16, 10)),
    (81.7, 2, [(-15.9, -13), (21.6, -13), (19.1, 11.9), (-19.95, 11.9)], (0, 9, 15, 9)),
    (92.7, 3, [(-14.1, -13), (19.45, -13), (17.15, 9.55), (-17.7, 9.55)], (0, 8, 14, 9)),
    (171.9, 23, [(-10.9, -13), (17.2, -13), (17.2, 2.1), (-10.9, 2.1)], (12, 6, 12, 6)),
]
STONE = ashlar("d9cbb7")
PIER = brick("c8af96")
PANE = glass("465968")
SASH = metal("423e3a")


def storefront(w, n, broad):
    pitch = w.length / n
    for i in range(n):
        s = (i + .5) * pitch
        entry = broad and i == 4
        width = pitch * (.92 if entry else .71)
        w.panel(s, .2, width, 8.6, SASH, .08)
        w.panel(s, .35, width - .26, 4, window("836c51") if entry else PANE, .16)
        w.panel(s, 5.25, width - .26, 3.3, PANE, .16)
        if w.model.detail:
            w.box(s, .3, .11, .13, 8.35, SASH, .22)
            if entry:
                w.box(s, 4.48, pitch + .6, 1.8, .32, metal("846a48"), .86)
                for sign in (-1, 1):
                    w.box(s + sign * pitch * .52, 0, .34, .62, 9, STONE, .21)
    w.box(w.length / 2, 9.25, w.length, .45, .52, STONE)


def offices(w, n, side, z, top, rows, floor, tower):
    pitch = (top - z) / rows
    unit = (w.length - .84) / (n + (.48 if side == 1 and not tower else 0))
    for i in range(n):
        span = unit * (1.48 if side == 1 and not tower and i == n-1 else 1)
        s = .42 + i * unit + span / 2
        width = span * .56
        end = top - 9 if tower else top
        w.panel(s, z, width + .18, end - z, brick("975f4b"), .07)
        if w.model.detail:
            w.box(s - span / 2, z, .33, .32, top - z, PIER, .08)
        for j in range(rows):
            f = floor + j
            occupied = (i * 17 + f * 23 + side * 11 + i*i*3 + i*f + f*f) % 31 < 5
            pane = window("566571") if occupied else PANE
            h = pitch * .55
            sill = z + pitch*j + .81
            if tower and j == rows-1:
                pane = SASH
                h = 2.17
            w.panel(s, sill, width, h, pane, .15)
            if w.model.detail:
                w.panel(s, sill + h*.52, width, .11, SASH, .22)


def build(m):
    m.prism(SITE, 0, 9.8, STONE, cap=False)
    for side, w in enumerate(m.walls(SITE)):
        if side:
            storefront(w, (0, 9, 15, 9)[side], side == 1)

    z, floor = 9.8, 2
    for top, rows, ring, counts in TIERS:
        tower = top == 171.9
        m.prism(ring, z, top, PIER, cap="88827b")
        for side, w in enumerate(m.walls(ring)):
            if counts[side]:
                offices(w, counts[side], side, z, top, rows, floor, tower)
            if tower:
                w.panel(w.length/2, top-9, w.length, 9, STONE, .065)
                w.box(w.length/2, top-.45, w.length, .62, .45, STONE)
        z, floor = top, floor + rows

    m.box(8.8, -7.4, z, 6, 4.4, 4.8, metal("716d65"), bottom=False)
    m.box(-2.6, -4, z, 8, 3, 2.1, metal("99958c"), bottom=False)
    if m.detail:
        for x in (-5, -2.6, -.2):
            m.column(x, -4, z+2.1, .98, .27, SASH, 12)
        for i in range(6):
            m.box(8.8, -5.16, z+.65+i*.6, 5.4, .18, .28, SASH)
